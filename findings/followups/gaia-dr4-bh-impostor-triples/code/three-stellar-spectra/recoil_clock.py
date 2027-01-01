"""Measure eclipse centers from the TESS light curves and fit the timing orbit."""

from types import SimpleNamespace
import numpy as np
from astropy.io import fits
from astropy.time import Time
from astropy.utils import iers
from numpy.polynomial.legendre import leggauss
from scipy.optimize import least_squares

iers.conf.auto_download = False
C = 299792.458
SECONDS = 86400.0
PERIOD = 1 / 0.2821161956579219
EPOCH = 2707.281641321092 + 0.72547644 * PERIOD
SEASONS = ((18,), (24, 25), (58, 59), (78, 79), (85, 86))
# Period in days, eccentricity, periastron in TCB days from JD 2455197.5.
STARTS = (
    [1459.7282804241229, 0.3954986361086108, 2739.375 - 338.05238207904176],
    [1506.459958316228, 0.4699171610896394, 2373.91517684145],
)


def overlap(u, impact, shape):
    """Fractional occultation of equal discs with an empirical curvature adjustment."""
    d = np.sqrt(impact**2 + (1 - impact**2) * np.minimum(1.0, u**2))

    def area(x):
        return np.arccos(x) - x * np.sqrt(np.maximum(0.0, 1 - x**2))

    return area(d) / area(impact) * (1 + shape * (d**2 - impact**2))


def center(t, y, duration, fixed=False):
    points, weights = leggauss(11 if duration > 0.01 else 3)
    x = t[:, None] + 0.5 * duration * points
    position = np.mean(t[y < 0.91]) if any(y < 0.91) else 0
    start = [np.clip(position, -0.025, 0.025), 1.0, 0.0, 0.0, 0.135, 0.145, 0.42, -0.3]
    lo = [-0.05, 0.90, -0.3, -1.0, 0.04, 0.10, 0.03, -0.9]
    hi = [0.05, 1.10, 0.3, 1.0, 0.24, 0.19, 0.85, 0.9]
    size = 5 if fixed else 8

    def residual(p):
        shift, b0, b1, b2, depth = p[:5]
        width, b, shape = (0.146, 0.40, -0.2) if fixed else p[5:]
        curve = overlap((x - shift) / width, b, shape) @ (0.5 * weights)
        return b0 + b1 * t + b2 * t * t - depth * curve - y

    fit = least_squares(
        residual,
        start[:size],
        bounds=(lo[:size], hi[:size]),
        loss="soft_l1",
        f_scale=0.002,
        max_nfev=160,
        x_scale="jac",
    )
    rms = np.std(fit.fun)
    sigma = np.sqrt(np.linalg.pinv(fit.jac.T @ fit.jac)[0, 0]) * rms * SECONDS
    return SimpleNamespace(
        shift=fit.x[0] * SECONDS, sigma=sigma, depth=fit.x[4], rms=rms, ok=fit.success
    )


def midpoint(t, flux):
    """Average the two wing crossings at each of seven depths, then take the median."""
    outer = abs(t) > 0.195
    depth = np.polyval(np.polyfit(t[outer], flux[outer], 1), t) - flux
    bottom = t[depth.argmax()]
    centers = []
    for level in np.linspace(0.024, 0.108, 7):
        pair = []
        for sign in (-1, 1):
            wing = (sign * (t - bottom) > 0) & (abs(t) < 0.185)
            x, d = t[wing], depth[wing]
            crossings = np.where((d[1:] - level) * (d[:-1] - level) < 0)[0]
            if not len(crossings):
                break
            j = crossings[-1] if sign == -1 else crossings[0]
            if x[j + 1] - x[j] > 0.027:
                break
            pair.append(x[j] + (x[j + 1] - x[j]) * (level - d[j]) / (d[j + 1] - d[j]))
        if len(pair) == 2:
            centers.append(0.5 * sum(pair))
    return np.median(centers) * SECONDS if len(centers) >= 4 else np.nan


def measure(files):
    events = []
    for season, sectors in enumerate(SEASONS):
        for sector in sectors:
            with fits.open(files[sector], memmap=False) as hd:
                info, header = hd[0].header, hd[1].header
                if int(info["SECTOR"]) != sector or int(info["TICID"]) != 368334842:
                    raise ValueError(
                        f"Incorrect target or sector in {files[sector].name}"
                    )
                if (
                    header["TIMESYS"] != "TDB"
                    or header["BJDREFI"] != 2457000
                    or header["TIMEUNIT"] != "d"
                ):
                    raise ValueError("Unexpected TESS time convention")
                data = hd[1].data
                dates = Time(
                    np.full(len(data), 2457000.0),
                    data.TIME.astype(float),
                    format="jd",
                    scale="tdb",
                ).tcb
                t = dates.jd1 - 2455197.5 + dates.jd2
                y = data.SAP_FLUX.astype(float)
                alt = data["KSPSAP_FLUX" if sector < 50 else "DET_FLUX"].astype(float)
                quality = (data.QUALITY == 0) & np.isfinite(t + y)
                cadence = header["TIMEDEL"]
            n = np.rint((t - EPOCH) * 2 / PERIOD).astype(int)
            dt = t - (EPOCH + n * PERIOD / 2)
            for k in np.unique(n[quality]):
                keep = quality & (n == k) & (abs(dt) < 0.34)
                a, f = dt[keep], y[keep]
                row = dict(
                    sector=sector,
                    season=season,
                    cycle=k // 2,
                    phase=(k % 2) / 2,
                    predicted=EPOCH + k * PERIOD / 2,
                    samples=len(a),
                    status="gap",
                )
                events.append(row)
                wing = min(
                    sum((sgn * a > 0.032) & (sgn * a < 0.133)) for sgn in (-1, 1)
                )
                edge = min(sum(sgn * a > 0.19) for sgn in (-1, 1))
                if wing < max(2, 0.035 / cadence) or edge < max(3, 0.05 / cadence):
                    continue
                q = center(a, f, cadence)
                good = (
                    q.ok
                    and q.rms < 0.01
                    and 0.10 < q.depth < 0.19
                    and abs(q.shift) < 3600
                    and q.sigma < 300
                )
                other = (
                    center(a, alt[keep], cadence).shift
                    if np.isfinite(alt[keep]).all()
                    else np.nan
                )
                row.update(
                    status="ok" if good else "poor",
                    center=row["predicted"] + q.shift / SECONDS,
                    offset_s=q.shift,
                    sigma_s=q.sigma,
                    depth=q.depth,
                    alternate_s=other,
                    fixed_s=center(a, f, cadence, fixed=True).shift,
                    midpoint_s=midpoint(a, f),
                )
    return events


def ellipse(t, period, e, periastron):
    m = np.asarray((t - periastron) / period) * 2 * np.pi
    eccentric = m + e * np.sin(m)
    for _ in range(10):
        eccentric -= (eccentric - e * np.sin(eccentric) - m) / (
            1 - e * np.cos(eccentric)
        )
    return np.cos(eccentric) - e, np.sqrt(1 - e * e) * np.sin(eccentric)


def orbit(t, fit):
    """Return A's unit velocity, the opposite light-time delay, and total timing shift."""
    x, y = ellipse(t, fit["period"], fit["e"], fit["periastron"])
    w = np.deg2rad(fit["omega_deg"])
    g = (x * np.cos(w) - y * np.sin(w)) / np.hypot(x, y) + fit["e"] * np.cos(w)
    delay = -fit["light_s"] * (x * np.sin(w) + y * np.cos(w))
    offset = delay + fit["zero_s"] + fit["rate_s"] * (t - 4500.0) / 1000
    return g, delay, offset


class Timing:
    def __init__(
        self, events, metric="offset_s", error="cluster", side=None, drop=None
    ):
        rows = [
            r
            for r in events
            if r["status"] == "ok"
            and np.isfinite(r[metric])
            and (side is None or r["phase"] == side)
            and r["season"] != drop
        ]

        def column(key):
            return np.array([r[key] for r in rows])

        self.t, self.y = column("predicted"), column(metric)
        self.kind, self.sector, self.season = (
            2 * column("phase"),
            column("sector"),
            column("season"),
        )
        self.base = np.column_stack(
            [np.ones(len(rows)), self.kind, (self.t - 4500.0) / 1000]
        )
        same = self.sector[:, None] == self.sector
        related = (self.season[:, None] == self.season) & (
            self.kind[:, None] == self.kind
        )
        covariance = np.diag(np.maximum(column("sigma_s"), 18.0) ** 2 + 15**2)
        covariance += same * 10**2 + related * 12**2
        if error == "flat":
            covariance = np.eye(len(rows)) * 30**2
        if error == "pessimistic":
            covariance += same * 70**2
        self.W = np.linalg.inv(np.linalg.cholesky(covariance))

    def residual(self, trial, summary=False):
        period, e, periastron = trial
        x, y = ellipse(self.t, *trial)
        matrix = np.column_stack([self.base, x, y])
        coeff = np.linalg.lstsq(self.W @ matrix, self.W @ self.y, rcond=None)[0]
        diff = self.y - matrix @ coeff
        if not summary:
            return self.W @ diff
        # A single eclipse type identifies only its own epoch. Collapse the two
        # intercept columns before using that epoch for spectroscopic phases.
        if np.ptp(self.kind) == 0:
            coeff[0] += self.kind[0] * coeff[1]
            coeff[1] = 0.0
        w = np.degrees(np.arctan2(-coeff[-2], -coeff[-1])) % 360
        light = np.hypot(*coeff[-2:])
        H = light * 2 * np.pi * C / (period * SECONDS * np.sqrt(1 - e * e))
        return dict(
            n=len(self.y),
            period=period,
            e=e,
            periastron=periastron,
            omega_deg=w,
            H=H,
            light_s=light,
            zero_s=coeff[0],
            secondary_s=coeff[1],
            rate_s=coeff[2],
            rms_s=np.std(diff),
            loss=np.sum((self.W @ diff) ** 2),
        )

    def fit(self):
        candidates = []
        for start in STARTS:
            result = least_squares(
                self.residual,
                start,
                bounds=([1000, 0.01, 2000], [2100, 0.90, 2800]),
                max_nfev=300,
                x_scale=[90.0, 0.1, 100.0],
            )
            candidates.append(self.residual(result.x, True))
        return min(candidates, key=lambda row: row["loss"])

    def profile(self, period):
        def fn(pair):
            return self.residual([period, *pair])

        candidates = []
        for e in (0.15, 0.60):
            for phase in np.arange(-0.5, 0.5, 0.125):
                start = [e, 2400 + period * phase]
                bounds = ([0.0001, 2400 - period], [0.85, 2400 + period])
                result = least_squares(
                    fn, start, bounds=bounds, max_nfev=100, x_scale=[0.3, 100.0]
                )
                candidates.append(self.residual([period, *result.x], True))
        return min(candidates, key=lambda row: row["loss"])

    def polynomial(self, degree):
        matrix = np.column_stack(
            [self.base] + [self.base[:, 2] ** n for n in range(2, degree + 1)]
        )

        def fit(keep):
            p = np.linalg.lstsq(matrix[keep], self.y[keep], rcond=None)[0]
            return self.y - matrix @ p

        residual = fit(np.ones(len(self.y), bool))
        predicted = np.zeros_like(residual)
        for group in np.unique(self.season):
            held = self.season == group
            predicted[held] = fit(~held)[held]
        return dict(
            degree=degree,
            rms_s=np.mean(residual**2) ** 0.5,
            season_cv_s=np.mean(predicted**2) ** 0.5,
        )


def timing_analysis(files):
    events = measure(files)
    main = Timing(events)
    scenarios = [
        ("all", main),
        ("primary", Timing(events, side=0.0)),
        ("secondary", Timing(events, side=0.5)),
        ("flat", Timing(events, error="flat")),
        ("large_sector_error", Timing(events, error="pessimistic")),
    ]
    scenarios += [
        (name, Timing(events, metric=name + "_s"))
        for name in ("fixed", "alternate", "midpoint")
    ]
    scenarios += [
        (f"exclude_season_{s}", Timing(events, drop=s)) for s in range(len(SEASONS))
    ]
    estimates = [dict(method=name, **model.fit()) for name, model in scenarios]
    best = estimates[0]
    for row in events:
        if row["status"] == "ok":
            _, light, shift = orbit(row["predicted"], best)
            omitted = estimates[-len(SEASONS) + row["season"]]
            _, _, predicted = orbit(row["predicted"], omitted)
            row.update(
                light_s=light,
                residual_s=row["offset_s"]
                - shift
                - 2 * row["phase"] * best["secondary_s"],
                omitted_s=row["offset_s"]
                - predicted
                - 2 * row["phase"] * omitted["secondary_s"],
            )
    for model in [best, *estimates[-len(SEASONS) :]]:
        sample = [
            r["omitted_s"]
            for r in events
            if r["status"] == "ok"
            and (model is best or model["method"] == f'exclude_season_{r["season"]}')
        ]
        model["season_cv_s"] = np.sqrt(np.mean(np.square(sample)))
    tables = {
        "events": events,
        "timing": estimates,
        "polynomials": [main.polynomial(deg) for deg in range(1, 5)],
    }
    return best, tables, main

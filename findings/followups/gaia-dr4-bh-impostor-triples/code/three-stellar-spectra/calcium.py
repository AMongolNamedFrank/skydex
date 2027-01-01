"""Blind calcium-line replay for TIC 445479192, HD 333425 and a comparison.

Train only in the 854 nm window. Predict 850 and 866 nm and challenge
each track against flexible spectra following the two alternatives.
"""

import csv, gzip, hashlib, argparse
from copy import copy
from scipy.ndimage import gaussian_filter1d
from pathlib import Path
import numpy as np
from scipy.optimize import least_squares

HERE = Path(__file__).resolve().parent
INP = Path("spectra")
CA = np.array([850.035, 854.444, 866.452])
C = 299792.458
WL = 846 + 0.025 * np.arange(961)
SIDS = {39: "4798442676906990976", 40: "505476629519002112", 41: "2029399505107197952"}


def metadata(row):
    with (HERE / "orbits.csv").open() as f:
        d = next(t for t in csv.DictReader(f) if t["sid"] == SIDS[row])
    return d, d


def phases(row, t, delta=0, rfreq=1):
    d, b = metadata(row)
    e = float(d["eccentricity"])
    om = np.deg2rad(float(d["arg_periastron"]))
    n = 2 * np.pi * (t - (float(d["t_periastron"]) + 2739.375)) / float(d["period"])
    E = n.copy()
    for _ in range(14):
        E -= (E - e * np.sin(E) - n) / (1 - e * np.cos(E))
    assert np.max(np.abs(E - e * np.sin(E) - n)) < 1e-10
    f = np.arctan2(np.sqrt(1 - e * e) * np.sin(E), np.cos(E) - e)
    u = np.cos(f + om) + e * np.cos(om)
    ph = (t - float(b["reference_time"])) * float(b["frequency"]) - float(
        b["derived_primary_ecl_phase"]
    )
    s = np.sin(2 * np.pi * (ph * rfreq + delta))
    return u, s, ph % 1, float(d["s"]), float(d["K"])


def fileid(j):
    return INP / (("4345775217221821312" if j == -1 else SIDS[j]) + ".csv.gz")


def groups(t):
    assert (np.diff(t) >= 0).all()
    return np.cumsum(np.r_[False, np.diff(t) > 0.5])


def nuisance(x, degree=2):
    return np.linalg.qr(np.vander(x / 450.0, degree + 1))[0]


def resid(y, Q):
    return y - (y @ Q) @ Q.T


def kinematics(p, u, s):
    ga, ka, gb, h, kb, kc = p[:6]
    return np.array([ga + ka * u, gb - h * u + kb * s, gb - h * u - kc * s])


def geometry(u, s):
    n = len(u)
    J = np.zeros((3, n, 6))
    J[0, :, 0] = 1
    J[0, :, 1] = u
    J[1:, :, 2] = 1
    J[1:, :, 3] = -u
    J[1, :, 4] = s
    J[2, :, 5] = -s
    return J


def signtest(ss, seed=2713001):
    # Independent random signs between gap-defined groups.
    rng = np.random.default_rng(seed)
    n = len(ss)
    exact = n <= 19
    tot = 1 << n if exact else 199999
    obs = ss.sum()
    run = 0
    for st in range(0, tot, 4096):
        end = min(st + 4096, tot)
        mat = (
            2 * ((np.arange(st, end)[:, None] >> np.arange(n)) % 2) - 1
            if exact
            else 2 * rng.integers(2, size=(end - st, n), dtype=np.int8) - 1
        )
        run += np.sum(mat @ ss >= obs - 1e-10 * max(1, abs(obs)))
    return (run + int(not exact)) / (tot + int(not exact))


class Source:
    def __init__(self, j, show=False):
        file = fileid(j)
        with gzip.open(file, "rt") as f:
            rows = list(csv.DictReader(f))
        assert set(k["source_id"] for k in rows) == {file.name.split(".")[0]}
        t0 = np.array([float(k["obs_time_rv"]) for k in rows])
        inds = np.argsort(t0)
        rows = [rows[i] for i in inds]
        self.j = j
        self.t = t0[inds]
        self.ids = np.array([int(k["transit_id"]) for k in rows])
        assert len(set(self.ids)) == len(self.t)
        self.groups = groups(self.t)
        self.quality = np.array(
            [
                k["is_contaminated"] == "false"
                and float(k["deblended_ccds"]) == 0
                and float(k["combined_ccds"]) > 0
                for k in rows
            ]
        )
        self.F, self.E = (
            np.array([np.fromstring(k[col].strip("()"), sep=",") for k in rows])
            for col in ("flux", "flux_error")
        )
        assert self.F.shape == self.E.shape == (len(rows), 961)
        if show:
            print(j, file, hashlib.sha256(file.read_bytes()).hexdigest())
            print(
                "n",
                len(rows),
                "groups",
                self.groups.max() + 1,
                "quality ok",
                self.quality.sum(),
                "span",
                self.t[[0, -1]],
                "unique solution_ids",
                np.unique([k["solution_id"] for k in rows]),
            )
            for col in (
                "normalisation_method",
                "is_contaminated",
                "deblended_ccds",
                "combined_ccds",
            ):
                print(col, np.unique([k[col] for k in rows], return_counts=True))

    def line(self, i, g=0, cut=450, degree=2):
        return Line(self, i, g, cut, degree)


class Line:
    def __init__(self, src, i, g, cut, degree=2):
        v = C * np.log(WL / CA[i])
        use = np.where(abs(v - g) < cut)[0]
        self.i = i
        self.x = v[use]
        self.f = f = src.F[:, use]
        self.err = e = src.E[:, use]
        self.y = 1 - f
        self.mask = mask = (
            np.isfinite(f) & np.isfinite(e) & (e > 0) & (f >= -0.5) & (f <= 1.65)
        )
        with np.errstate(invalid="ignore"):
            self.noise = np.nanmedian(np.where(mask, e, np.nan), axis=1)
        self.use = (
            src.quality
            & (mask.mean(1) > 0.8)
            & np.isfinite(self.noise)
            & (self.noise > 0)
        )
        self.noise = np.where(
            self.use,
            np.clip(
                self.noise, *np.nanmedian(self.noise[self.use]) * np.array([0.5, 4])
            ),
            np.inf,
        )
        self.deg = degree
        self.Q = nuisance(self.x - g, degree)
        # Exact projection with missing pixels by generalized inverse.
        self.mQ = mask[:, :, None] * self.Q
        self.proj = np.linalg.pinv(self.mQ)
        self.Y = self.project(np.nan_to_num(self.y))

    def project(self, y):
        ym = np.where(self.mask, y, 0.0)
        return ym - (self.mQ @ (self.proj @ ym[..., None]))[..., 0]


# Approximate 18 Sco profile fit (calibrate.py). Gaussian cores and broader
# wing components are convolved with a common excess Gaussian broadening.
D = np.array([0.0, 24.0, 64.0, 145.0])
M = np.array(
    [
        [0.221, 0.544, 0.218, 0.017],
        [0.236, 0.191, 0.392, 0.181],
        [0.247, 0.255, 0.401, 0.097],
    ]
)
R = np.array([0.78, 1.0, 0.98])


def profile(w, dx, i, mixture=M):
    wi = np.broadcast_to(np.asarray(w, dtype=float), dx.shape)
    out = np.zeros_like(dx)
    dv = np.zeros_like(dx)
    dw = np.zeros_like(dx)
    for d, fac in zip(D, mixture[i]):
        var = d * d + wi * wi
        G = (fac * np.sqrt((d * d + 11**2) / var)) * np.exp(-0.5 * dx * dx / var)
        out += G
        dv += G * dx / var
        dw += G * (dx * dx / var - 1) * wi / var
    return out, dv, dw


class OrbitFit:
    def __init__(
        self, src, row, lines=(1,), delta=0, rfreq=1, mask=None, pars=None, mixture=M
    ):
        self.src = src
        self.row = row
        self.u, self.s, self.ph, self.g, self.k = (
            phases(row, src.t, delta, rfreq) if pars is None else pars
        )
        self.J = geometry(self.u, self.s)
        self.lines = [src.line(i, self.g) if isinstance(i, int) else i for i in lines]
        self.mask = 1.0 if mask is None else mask[:, None]
        self.mixture = mixture
        self.ba = self.bounds()
        self.last = None

    def bounds(self):
        g, k = self.g, self.k
        km = 2 * k + 20
        return np.array(
            [
                g - 40,
                0,
                g - 80,
                -km,
                45,
                45,
                *([10.0] * 3),
                *([0.0] * 3 * len(self.lines)),
            ]
        ), np.array(
            [
                g + 40,
                km,
                g + 80,
                km,
                250,
                250,
                *([70.0] * 3),
                *([1.2] * 3 * len(self.lines)),
            ]
        )

    def model(self, p):
        if self.last is not None and np.array_equal(self.last[0], p):
            return self.last[1:]
        v = kinematics(p, self.u, self.s)
        w = p[6:9, None, None]
        yy, jj = [], []
        for n, l in enumerate(self.lines):
            a = p[9 + 3 * n : 12 + 3 * n, None, None]
            P, V, W = profile(w, l.x[None, None, :] - v[:, :, None], l.i, self.mixture)
            Y = l.project((P * a).sum(0)) - l.Y
            J = np.zeros((len(p), *Y.shape))
            J[:6] = np.einsum("btx,btk->ktx", V * a, self.J)
            J[6:9] = W * a
            J[9 + 3 * n : 12 + 3 * n] = P
            wt = self.mask / l.noise[:, None]
            yy.append((Y * wt).ravel())
            jj.append((l.project(J) * wt).reshape(len(p), -1).T)
        self.last = (p.copy(), np.concatenate(yy), np.concatenate(jj))
        return self.last[1:]

    def refine(self, p0, fixed=None, max_nfev=60, tol=3e-7):
        lo, hi = self.ba
        free = np.ones_like(p0, dtype=bool)
        init = np.clip(p0, lo + 0.00001, hi - 0.00001)
        if fixed is not None:
            for i, z in fixed.items():
                free[i] = False
                init[i] = z

        def call(z):
            p = init.copy()
            p[free] = z
            return self.model(p)

        res = least_squares(
            lambda z: call(z)[0],
            init[free],
            jac=lambda z: call(z)[1][:, free],
            bounds=(lo[free], hi[free]),
            max_nfev=max_nfev,
            ftol=tol,
            xtol=tol,
            x_scale="jac",
        )
        self.evals = res.nfev
        p = init.copy()
        p[free] = res.x
        return res.cost * 2, p

    def start(
        self, a=None, h=None, kb=120, kc=125, wb=22, wc=22, wa=30, ga=None, gb=None
    ):
        g, k = self.g, self.k
        ix = np.array(
            [
                g if ga is None else ga,
                k if a is None else a,
                g if gb is None else gb,
                0.8 * k if h is None else h,
                kb,
                kc,
                wa,
                wb,
                wc,
            ]
        )
        return np.r_[
            ix, np.ravel([R[l.i] * np.array([0.3, 0.14, 0.12]) for l in self.lines])
        ]

    def search(self, extra=6, show=False, fixed=None):
        g, k = self.g, self.k
        rng = np.random.default_rng(2713001 + self.row)
        init = [
            self.start(),
            self.start(kb=90, kc=150, h=0),
            self.start(kb=145, kc=100, wb=32, wc=30, wa=18),
            self.start(kb=75, kc=75, wb=15, wc=15, wa=20),
            self.start(kb=165, kc=165, wb=18, wc=18, wa=45),
        ]
        for j in range(extra):
            init.append(
                self.start(
                    kb=rng.uniform(65, 200),
                    kc=rng.uniform(65, 200),
                    wb=rng.uniform(15, 48),
                    wc=rng.uniform(15, 48),
                    wa=rng.uniform(12, 55),
                    gb=g + rng.uniform(-50, 50),
                    h=rng.uniform(-1.5 * k, 1.8 * k),
                )
            )
        sols = []
        for j, p in enumerate(init):
            c, b = self.refine(p, fixed=fixed)
            sols.append((c, b))
            if show:
                print("start", j, self.evals, "chi2", round(c, 4), b, flush=True)
        return self.refine(
            min(sols, key=lambda q: q[0])[1], fixed=fixed, max_nfev=150, tol=1e-10
        )

    def validate(self, p, lines=(0, 2), show=True, **kw):
        return validation(
            self.src,
            kinematics(p, self.u, self.s),
            p[6:9],
            self.g,
            self.row,
            lines,
            show,
            **kw,
        )


def score_line(l, v, w, mixture=M, include_dw=False, extra=None):
    """Fixed-prediction score after projection of nuisance continuum,
    amplitudes and velocity derivatives of *both* comparison stars."""
    P, V, W = profile(
        np.array(w)[:, None, None], l.x[None, None, :] - v[:, :, None], l.i, mixture
    )
    n = len(w)
    scores = []
    info = []
    for j in range(n):
        X = [l.mQ]
        for k in range(n):
            if k != j:
                X.extend([P[k, :, :, None], V[k, :, :, None]])
                if include_dw:
                    X.append(W[k, :, :, None])
        if extra is not None:
            X.append(extra)
        X = np.concatenate(X, axis=2) * l.mask[:, :, None]
        pred = P[j] * l.mask
        pr = pred - (X @ (np.linalg.pinv(X) @ pred[:, :, None]))[:, :, 0]
        scores.append((pr * l.Y).sum(1) / l.noise**2)
        info.append((pr * pr).sum(1) / l.noise**2)
    return np.array(scores), np.array(info)


def validation(src, v, w, g, row, lines=(0, 2), show=True, **kw):
    sc = []
    fs = []
    rel = []
    for i in lines:
        l = src.line(i, g) if isinstance(i, int) else i
        a, b = score_line(l, v, w, **kw)
        sc.append(a)
        fs.append(b)
        rel.append(R[l.i])
        if show:
            print(
                "holdout",
                l.i,
                "usable",
                l.use.sum(),
                "err median",
                np.median(l.noise[l.use]),
                "amps",
                a.sum(1) / b.sum(1),
            )
    out = []
    for j in range(len(w)):
        s = np.bincount(src.groups, weights=np.asarray(rel) @ np.array(sc)[:, j, :])
        f = np.bincount(
            src.groups, weights=np.asarray(rel) ** 2 @ np.array(fs)[:, j, :]
        )
        amp = s.sum() / f.sum()
        leave = (s.sum() - s) / (f.sum() - f)
        se = np.sqrt(((leave - leave.mean()) ** 2).sum() * (len(f) - 1) / len(f))
        p = signtest(s, 2713001 + row)
        ok = bool(
            p <= 0.05 / 9
            and (np.sum(np.array(sc)[:, j, :], axis=1) > 0).all()
            and min(leave) > 0
        )
        out.append(
            dict(
                amp=amp,
                jackse=se,
                z=amp / se,
                p=p,
                loo_min=min(leave),
                passed=ok,
                noise_se=1 / np.sqrt(f.sum()),
                pos=int(np.sum(s > 0)),
                ng=len(s),
            )
        )
        if show:
            print(
                "ABC"[j],
                " ".join(
                    "%s=%s" % (k, ("%.7g" % x) if type(x) != bool else str(x))
                    for k, x in out[-1].items()
                ),
            )
    return out


def nonparam(l, v, w, j, order=30, period=1280.0, mask=None):
    if mask is None:
        mask = np.ones(len(l.use), bool)
    sel = mask & l.use
    y = l.Y[sel]
    noise = l.noise[sel, None]
    dx = l.x[None, None, :] - v[:, sel, None]
    p, dv, _ = profile(np.array(w)[:, None, None], dx, l.i)
    Q = l.mQ[sel]
    others = [k for k in range(len(v)) if k != j]
    nuisance_cols = (
        np.concatenate(
            [
                Q,
                *[p[k, :, :, None] for k in others],
                *[dv[k, :, :, None] for k in others],
            ],
            axis=2,
        )
        * l.mask[sel, :, None]
    )
    proj = np.linalg.pinv(nuisance_cols)

    def clean(x):
        xm = np.where(l.mask[sel, :, None], x, 0.0)
        return ((xm - nuisance_cols @ (proj @ xm)) / noise[:, :, None]).reshape(
            -1, x.shape[-1]
        )

    y = clean(y[:, :, None])[:, 0]
    t = clean(p[j, :, :, None])[:, 0]
    fields = []
    for k in others:
        phase = dx[k, :, :, None] * (2 * np.pi * np.arange(1, order + 1) / period)
        fields.append(np.cos(phase))
        fields.append(np.sin(phase))
    design = clean(np.concatenate(fields, axis=2))
    ans = np.column_stack([y, t])
    b = np.linalg.lstsq(design, ans, rcond=1e-5)[0]
    yr, tr = (ans - design @ b).T
    score = np.zeros(len(sel))
    info = score.copy()
    score[sel] = (yr * tr).reshape(sel.sum(), -1).sum(axis=1)
    info[sel] = (tr * tr).reshape(sel.sum(), -1).sum(axis=1)
    return score, info


def contrast(orb, p, show=True, lines=(0, 2), **kw):
    src = orb.src
    v = kinematics(p, orb.u, orb.s)
    w = p[6:9]
    out = []
    for j in range(len(v)):
        rows = np.array([nonparam(src.line(i, orb.g), v, w, j, **kw) for i in lines])
        sl = rows[:, 0, :]
        fl = rows[:, 1, :]
        per = sl.sum(1) / fl.sum(1)
        s = np.bincount(src.groups, weights=R[list(lines)] @ sl)
        f = np.bincount(src.groups, weights=(R[list(lines)] ** 2) @ fl)
        amp = s.sum() / f.sum()
        leave = (s.sum() - s) / (f.sum() - f)
        se = np.sqrt(((leave - leave.mean()) ** 2).sum() * (len(f) - 1) / len(f))
        if show:
            print(
                "ABC"[j],
                "line depths",
                per,
                "depth/SE",
                round(amp, 4),
                round(se, 4),
                "z",
                round(amp / se, 3),
            )
        out.append((amp, se, amp / se, per))
    return out


def exact(s):
    s = np.asarray(s)
    s = s[s != 0.0]

    def sums(x):
        a = np.array([0.0])
        for b in x:
            a = np.r_[a + b, a - b]
        return a

    first = sums(s[: len(s) // 2])
    second = np.sort(sums(s[len(s) // 2 :]))
    cutoff = sum(s) - first - 1e-10 * max(1, abs(s.sum()))
    return (len(second) - np.searchsorted(second, cutoff)).sum() / 2 ** len(s)


def plant(src, sol, p, row, fractions, rng, noise=0.075, base=11.84):
    syn = copy(src)
    u, s, *_ = phases(row, src.t)
    rv = kinematics(p, u, s)
    flux = np.nanmedian(sol.F, axis=0)
    flux = np.where(np.isfinite(flux), flux, 1.0)
    syn.F = np.zeros_like(src.F)
    for k, a in enumerate(fractions):
        if a == 0:
            continue
        temp = gaussian_filter1d(
            flux, max(0.01, np.sqrt(max(0, p[6 + k] ** 2 - 11**2)) / 8.75)
        )
        for e, v in enumerate(rv[k]):
            syn.F[e] += a * np.interp(WL * np.exp((base - v) / C), WL, temp)
    nr = rng.normal(size=src.F.shape)
    nr = (nr + 0.43 * np.roll(nr, 1, axis=1)) / np.hypot(1, 0.43)
    syn.E = noise * np.ones_like(src.E)
    syn.F += nr * syn.E
    syn.F[~np.isfinite(src.F)] = np.nan
    return syn


PARAMS = {
    39: [16.0, 11.0, 145.0, 106.0, 13.0, 25.0, 23.0],
    40: [72.0, 44.0, 130.0, 130.0, 25.0, 24.0, 22.0],
    41: [15.0, 10.0, 106.0, 104.0, 14.0, 14.0, 15.0],
}


def simulate(repeats):
    sol = Source(-1)
    rng = np.random.default_rng(202701010606)
    stars = {j: Source(j) for j in SIDS}
    cases = []
    for it in range(repeats):
        for row in SIDS:
            src = stars[row]
            *_, g, k = phases(row, src.t)
            ka, h, kb, kc, wa, wb, wc = PARAMS[row]
            p = np.array([g, ka, g, h, kb, kc, wa, wb, wc])
            for fb, fc in [
                (0, 0),
                (0.23, 0),
                (0, 0.23),
                (0.08, 0.23),
                (0.16, 0.18),
                (0.22, 0.22),
            ]:
                fractions = [1 - fb - fc, fb, fc]
                syn = plant(src, sol, p, row, fractions, rng, noise=0.88 * src.E)
                syn.E = src.E
                orb = OrbitFit(syn, row)
                c, b = orb.search(extra=6)
                out = orb.validate(b, show=False)
                veto = contrast(orb, b, show=False)
                valid = [
                    int(v[2] >= 3 and min(v[-1]) > 0 and t["passed"])
                    for t, v in zip(out, veto)
                ]

                cases.append(
                    [it, row, fb, fc, out[1]["passed"], out[2]["passed"], *valid[1:]]
                )
        print("Completed mixtures", len(cases), flush=True)
    data = np.asarray(cases)
    for stage in (4, 6):
        absent = data[:, 2:4] == 0.0
        print(
            "Failed to reject absent tracks",
            int(data[:, stage : stage + 2][absent].sum()),
            "out of",
            int(absent.sum()),
        )
    for r in stars:
        for x in (0.08, 0.16, 0.22):
            section = data[(data[:, 1] == r) & (data[:, 2] == x)]
            print(
                SIDS[r],
                x,
                "pairs recovered",
                int(np.prod(section[:, 6:8], axis=1).sum()),
                "out of",
                len(section),
            )


def test(row):
    src = Source(row)
    orb = OrbitFit(src, row)
    c, p = orb.search(extra=6)
    print(
        "Gaia",
        SIDS[row],
        "854 nm fit loss",
        round(c, 4),
        "velocity amplitudes in km/s",
        p[[1, 4, 5]],
    )
    v = kinematics(p, orb.u, orb.s)
    rows = orb.validate(p, show=False)
    extra = contrast(orb, p, show=False)
    passes = []
    for j in range(3):
        q = np.array([score_line(src.line(i, orb.g), v, p[6:9])[0][j] for i in [0, 2]])
        tail = exact(np.bincount(src.groups, weights=R[[0, 2]] @ q))
        a, se, z, per = extra[j]
        ok = bool(rows[j]["passed"] and np.all(per > 0) and z >= 3.0)
        print(
            "ABC"[j],
            "amplitude %.5f +/- %.5f, exact sign fraction %.8f, contrast ratio %.3f, retained %s"
            % (rows[j]["amp"], rows[j]["jackse"], tail, z, ok),
        )
        passes.append(ok)
    # Check against the original blind run only after measuring the spectra.
    results = {
        39: (1331.0565, [True, False, True]),
        40: (2847.50843, [True, True, True]),
        41: (1853.5219405641321, [True, True, True]),
    }
    value, expected = results[row]
    if not np.isclose(c, value, rtol=0.00001) or expected != passes:
        raise ValueError(f"Check data and numerical convergence for {SIDS[row]}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--spectra", type=Path, required=True)
    parser.add_argument(
        "--comparison",
        action="store_true",
        help="Include HD 273514, retrieved by replay.py --download --all-tests",
    )
    parser.add_argument(
        "--controls",
        action="store_true",
        help="Run 288 simulated cases on all three cadences",
    )
    args = parser.parse_args()
    INP = args.spectra
    for row in ([39, 40, 41] if args.comparison else [40, 41]):
        test(row)
    if args.controls:
        simulate(16)

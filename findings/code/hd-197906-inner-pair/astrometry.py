"""Replay the fixed HD 197906 astrometric test on a local Gaia DR4 CSV."""

import argparse
import csv
from pathlib import Path
from typing import NamedTuple

import numpy as np
from scipy.linalg import cholesky, solve_triangular
from scipy.optimize import least_squares
from scipy.stats import f as f_distribution


SOURCE = 6454667205379624704
REFERENCE_DAY = 2457936.875 - 2455197.5
PARALLAX = 3.264108034319769
OUTER_AXIS = 1.3916432807001629
OUTER = (1231.1020430119363, REFERENCE_DAY + 482.80526434600824, 0.5151795294295015)
ANGLES = (121.73536491000458, 34.041665940537534, 11.42858146221723)
CLOCK = (6.1050990438355495, 0.6191562896627136)
EARLY_CLOCK = (6.105243506756882, 0.6215042091643642)
FIELDS = ("source_id", "transit_id", "ra0", "dec0", "obs_time_bary_corr",
          "parallax_factor_al", "obs_time_tcb", "scan_pos_angle", "centroid_pos_al",
          "centroid_pos_error_al", "used_by_agis_al")


def number(text):
    return np.nan if text.upper() in ("", "NULL", "NAN", "NONE", "--") else float(text)


def vector(text):
    if not text.strip():
        return [""] * 10
    elements = [x.strip() for x in text.strip().strip("()[]").split(",")]
    if len(elements) != 10:
        raise ValueError("Expected ten CCD entries per vector.")
    return elements


def read_transits(path):
    """Select the astrometric fields and form one weighted position per transit."""
    with path.open(encoding="utf-8-sig", newline="") as stream:
        table = csv.reader(stream)
        header = next(table, [])
        columns = [header.index(key) for key in FIELDS]
        rows = [[row[k] for k in columns] for row in table if row]
    if len(rows) != 135 or any(int(row[0]) != SOURCE for row in rows):
        raise ValueError("Expected 135 rows for Gaia DR4 source 6454667205379624704.")
    if len({int(row[1]) for row in rows}) != len(rows):
        raise ValueError("Duplicate transit identifier.")
    if any(np.ptp([float(row[k]) for row in rows]) > 1e-10 for k in (2, 3)):
        raise ValueError("Multiple reference positions.")

    accepted = []
    for row in rows:
        transit = int(row[1])
        field = 1 + ((transit >> 15) & 3)
        correction, parallax = map(number, row[4:6])
        if not np.isfinite(parallax + correction):
            continue
        if field not in (1, 2) or abs(parallax) > 1.1 or abs(correction) > 5e11:
            raise ValueError("Unexpected field, parallax factor or time units.")
        time, scan, position, error, used = map(vector, row[6:])
        ccd = []
        for j in range(1, 10):  # Exclude Sky Mapper.
            if used[j].lower() not in ("1", "true", "t"):
                continue
            t, a, y, s = map(number, (time[j], scan[j], position[j], error[j]))
            day = (t + correction) / 86400e9
            if np.isfinite(t + a + y + s) and 1600 < day < 3800 and s > 0 and abs(y) < 1000:
                ccd.append((day, np.deg2rad(a), y, s))
        if len(ccd) < 5:
            continue
        values = np.asarray(ccd)
        keep = abs(values[:, 2] - np.median(values[:, 2])) <= 3 * values[:, 3]
        if keep.sum() < 5:
            continue
        day, angle, y, s = values[keep].T
        w = 1 / s**2
        norm = w / w.sum()
        scan_angle = np.arctan2(norm @ np.sin(angle), norm @ np.cos(angle))
        mean = norm @ y
        scatter = np.sqrt(np.sum(w * (y - mean)**2) / (len(w) - 1))
        sigma = (scatter if scatter > 1.1 else 1.) / np.sqrt(w.sum())
        accepted.append((transit, norm @ day, scan_angle, parallax, 3 - 2 * field,
                         sigma, mean, len(w), len(values) - len(w)))

    if len(accepted) < 32:
        raise ValueError("Too few usable transits.")
    names = "transit,day,angle,parallax,fov,error,position,nccd,clipped,group"
    ordered = sorted(accepted, key=lambda row: row[1])
    columns = list(zip(*ordered))
    block = np.r_[0, np.cumsum(np.diff(columns[1]) >= 4)]
    return np.rec.fromarrays([*columns, block], names=names)


def timing_check(data):
    """The 47 Gaia RVS transit IDs and barycentric dates are used only for timing."""
    spectroscopy = {
        19352159315846244: 1746.8188959651186, 27393109967292000: 1892.2321411184896,
        33404724385596925: 2000.9560706322275, 33414465187235123: 2001.1322329492534,
        33428298392560845: 2001.382408048826, 42249309496334204: 2160.8987480314245,
        51171814982467711: 2322.2625993168454, 57889742026232450: 2443.753798819261,
        59392280395937235: 2470.92457041434, 63208634816718134: 2539.936791558921,
        63591826008196404: 2546.86634576714, 66287462053101804: 2595.6154540947095,
        66300373022827492: 2595.8489495200984, 66549353687840509: 2600.3517877908193,
        66553445919814618: 2600.4257965168654, 66567278976747023: 2600.6759683251385,
        72006371111233376: 2699.0456582106876, 78710469392225012: 2820.2853158021317,
        78714561680295078: 2820.3593175358537, 81709307054281062: 2874.513760878942,
        81713399334225740: 2874.587762566041, 91449629276173024: 3050.66616880906,
        92832120418522531: 3075.6693681098477, 96560555652707140: 3143.0971529099083,
        96574388974412694: 3143.347314499218, 96578481308365690: 3143.421320419625,
        96588222228747088: 3143.5974747165296, 96592314540679944: 3143.6714806829345,
        96602055421477489: 3143.847633334465, 96606147718337016: 3143.921638345932,
        96619980836749387: 3144.1717956381717, 96633813905622499: 3144.4219526962684,
        96855140795204237: 3148.4244100891447, 96878714752352591: 3148.8507181195787,
        96882807057998966: 3148.924751558666, 96892547955839306: 3149.100876098151,
        96896640284161083: 3149.174910374625, 96906381231546486: 3149.351036165629,
        101341918159721941: 3229.5602587431413, 102465677082936306: 3249.881476515863,
        107652237076091884: 3343.677048305782, 110516305415815397: 3395.4757798013675,
        112529575635742886: 3431.887301321598, 112533667973493830: 3431.96131428084,
        113653784539750717: 3452.219082262019, 117959394685239642: 3530.083382708251,
        118849206479935041: 3546.1742317369526,
    }
    lag = [(spectroscopy[t] - day) * 86400 for t, day in zip(data.transit, data.day)
           if t in spectroscopy]
    if len(lag) < 20 or not 0 <= np.median(lag) <= 120 or np.max(np.abs(lag)) >= 180:
        raise ValueError("The spectroscopic timing check failed.")
    return len(lag), np.median(lag)


def orbit(day, parameters):
    period, tau, ecc = parameters
    mean = (day - tau) * 2 * np.pi / period
    anomaly = mean.copy()
    for _ in range(12):
        anomaly -= (anomaly - ecc * np.sin(anomaly) - mean) / (1 - ecc * np.cos(anomaly))
    return np.array([np.cos(anomaly) - ecc, np.sqrt(1 - ecc**2) * np.sin(anomaly)])


def outer_projection(data, parameters):
    inclination, omega, node = np.deg2rad(ANGLES)
    axes = np.array([[np.sin(node), np.cos(node)], [np.cos(node), -np.sin(node)]])
    rotation = np.array([[np.cos(omega), -np.sin(omega)], [np.sin(omega), np.cos(omega)]])
    matrix = OUTER_AXIS * axes @ np.diag([1., np.cos(inclination)]) @ rotation
    east, north = matrix @ orbit(data.day, parameters)
    return np.sin(data.angle) * east + np.cos(data.angle) * north


def nuisance(data, variant):
    """Fit position, motion, parallax, four outer coefficients and local derivatives."""
    e, n = np.sin(data.angle), np.cos(data.angle)
    x, y = orbit(data.day, OUTER)
    years = (data.day - REFERENCE_DAY) / 365.25
    columns = [e, n, e * years, n * years, data.parallax, x * e, x * n, y * e, y * n]
    if variant != "fixed":
        for step in np.diag([0.01, 0.01, 1e-5]):
            difference = outer_projection(data, OUTER + step) - outer_projection(data, OUTER - step)
            columns.append(difference / (2 * step.sum()))
    if variant == "scan":
        columns.extend([np.ones(len(data)), data.fov, np.cos(3 * data.angle), np.sin(3 * data.angle)])
    return np.array(columns).T


def inner(data, hand, clock):
    """The two handed projections share a known inclination. Hand zero frees the ellipse."""
    u = 2 * np.pi * (data.day - 2600.) / clock[0] + clock[1]
    c, s = np.cos(u), np.sin(u)
    e, n = np.sin(data.angle), np.cos(data.angle)
    if hand == 0:
        return np.c_[e * c, n * c, e * s, n * s]
    factor = hand * np.cos(np.deg2rad(57.594668))
    return np.c_[e * c + factor * n * s, n * c - factor * e * s]


def whitening(data, variant):
    same_visit = np.equal.outer(data.group, data.group)
    cov = np.diag(data.error**2 + 0.040**2) + 0.030**2 * same_visit
    if variant == "scan":
        granule = np.floor(data.day / 63.)
        cov += 0.025**2 * np.outer(data.fov, data.fov) * np.equal.outer(granule, granule)
    return solve_triangular(cholesky(cov, lower=True), np.eye(len(data)), lower=True)


def factorize(design):
    """Return orthogonal columns, left inverse and the scaled condition number."""
    scale = np.linalg.norm(design, axis=0)
    if scale.min() <= 0 or not np.isfinite(scale).all():
        raise ValueError("Invalid design column.")
    normalized = design / scale
    condition = np.linalg.cond(normalized)
    if condition > 1e6 or not np.isfinite(condition):
        raise ValueError("Ill-conditioned fit.")
    q, r = np.linalg.qr(normalized, mode="reduced")
    return q, (np.linalg.inv(r) / scale[:, None]) @ q.T, condition


class Signal(NamedTuple):
    columns: np.ndarray
    q: np.ndarray
    inverse: np.ndarray
    df: int
    residual: np.ndarray
    largest_error: float


class Fit:
    """Generalized least squares for a single fixed spectroscopic forecast."""

    def __init__(self, data, variant="base"):
        self.data = data
        self.visits = np.unique(data.group)
        self.nuisance = nuisance(data, variant)
        self.white = whitening(data, variant)
        q, self.inverse, self.condition = factorize(self.white @ self.nuisance)
        self.null = np.eye(len(data)) - q @ q.T
        self.signals = {}
        for hand in (1, -1, 0):
            columns = self.white @ inner(data, hand, EARLY_CLOCK if variant == "early" else CLOCK)
            basis, inverse, _ = factorize(self.null @ columns)
            df = len(data) - q.shape[1] - basis.shape[1]
            self.signals[hand] = Signal(columns, basis, inverse, df,
                                        self.null - basis @ basis.T, np.linalg.norm(inverse, ord=2))
        self.y = self.white @ data.position

    def statistic(self, y, hand):
        """Return the reduction per new coefficient divided by a guarded residual variance."""
        signal = self.signals[hand]
        residual = y @ self.null
        projection = residual @ signal.q
        gain = np.sum(projection**2, axis=-1)
        full = residual - projection @ signal.q.T
        variance = np.sum(full**2, axis=-1) / signal.df
        return gain / signal.q.shape[1] / np.maximum(1., variance), variance

    def maximum(self, y):
        return np.maximum(self.statistic(y, 1)[0], self.statistic(y, -1)[0])

    def probability(self, y):
        # Bonferroni correction for the two possible senses of motion.
        return np.minimum(1., 2 * f_distribution.sf(self.maximum(y), 2, self.signals[1].df))

    def coefficients(self, y, hand):
        return (y @ self.null) @ self.signals[hand].inverse.T

    def amplitude(self, y, hand):
        beta = self.coefficients(y, hand)
        if hand == 0:
            return np.linalg.norm(beta.reshape(beta.shape[:-1] + (2, 2)), axis=(-2, -1), ord=2)
        return np.linalg.norm(beta, axis=-1)

    def upper(self, y, hand, bootstrap_radius=0.):
        """Enclose the simultaneous coefficient region with an amplitude bound."""
        signal = self.signals[hand]
        count = signal.q.shape[1]
        probability = 0.95 if hand == 0 else 0.975
        radius = np.sqrt(count * f_distribution.ppf(probability, count, signal.df))
        scale = np.sqrt(np.maximum(1., self.statistic(y, hand)[1]))
        error = signal.largest_error * np.maximum(radius, bootstrap_radius) * scale
        return self.amplitude(y, hand) + error

    def limits(self, radii=None):
        radii = {} if radii is None else radii
        bounds = [self.upper(self.y, h, radii.get(h, 0.)) for h in (1, -1, 0)]
        return np.array([max(bounds[:2]), bounds[2]])

    def adjusted_residual(self, hand=None):
        """Leverage correction uses the inverse square root of each visit block."""
        matrix = self.null if hand is None else self.signals[hand].residual
        result = matrix @ self.y
        for group in self.visits:
            selected = self.data.group == group
            values, vectors = np.linalg.eigh(matrix[np.ix_(selected, selected)])
            if values.min() < 1e-7:
                raise ValueError("Visit leverage too large.")
            result[selected] = vectors @ ((vectors.T @ result[selected]) / np.sqrt(values))
        return result

    def bootstrap(self):
        """Use the restricted model for the null and full models for error radii."""
        rng = np.random.default_rng(6519706)
        restricted = self.adjusted_residual()
        full = {h: self.adjusted_residual(h) for h in self.signals}
        lengths = {h: [] for h in self.signals}
        observed = self.maximum(self.y)
        trials, exceed = 65536, 0
        for _ in range(trials // 2048):
            signs = rng.integers(2, size=(2048, len(self.visits))) * 2. - 1.
            signs = signs[:, np.searchsorted(self.visits, self.data.group)]
            exceed += int(np.sum(self.maximum(restricted * signs) >= observed - 1e-10))
            for hand, residual in full.items():
                stat = self.statistic(residual * signs, hand)[0]
                lengths[hand].extend(np.sqrt(self.signals[hand].q.shape[1] * stat))
        radii = {h: np.quantile(draws, 0.95 if h == 0 else 0.975, method="higher")
                 for h, draws in lengths.items()}
        return exceed, (exceed + 1.) / (trials + 1.), radii


def nonlinear(fit, hand):
    """Profile the slow orbit within five published errors of its nominal value."""
    data = fit.data
    extra = inner(data, hand, CLOCK) if hand else np.empty((len(data), 0))
    scale = np.array([3.1758056, 5.872878, 0.018965265])
    e, n = np.sin(data.angle), np.cos(data.angle)

    def profile(offset):
        x, y = orbit(data.day, OUTER + offset * scale)
        design = fit.white @ np.c_[fit.nuisance[:, :5], x * e, x * n, y * e, y * n, extra]
        coefficients = np.linalg.lstsq(design, fit.y, rcond=None)[0]
        return fit.y - design @ coefficients, coefficients

    result = least_squares(lambda delta: profile(delta)[0], np.zeros(3), bounds=(-5., 5.),
                           xtol=1e-11, ftol=1e-11, gtol=1e-11)
    if not result.success:
        raise ValueError("Nonlinear check did not converge.")
    residual, coefficients = profile(result.x)
    return np.sum(residual**2), coefficients, result.x


def sensitivities(fit, hand, primary):
    """Return all adverse variants and one-visit deletions without choosing among them."""
    def measure(model):
        return [model.probability(model.y), model.amplitude(model.y, hand), *model.limits()]

    variants = [measure(Fit(fit.data, name)) for name in ("fixed", "early", "scan")]
    omitted = [measure(Fit(fit.data[fit.data.group != k])) for k in fit.visits]
    envelope = np.max(np.vstack([primary, np.array(variants + omitted)[:, 2:]]), axis=0)
    return np.array(variants), np.array(omitted), envelope


def power(fit, stress):
    """Fixed-period screen power before the additional detection criteria."""
    rng = np.random.default_rng(19790613)
    draws = 8192
    noise = rng.normal(size=(draws, len(fit.data)))
    if stress:
        group = np.unique(fit.data.group, return_inverse=True)[1]
        epoch = np.unique(np.floor(fit.data.day / 63.), return_inverse=True)[1]
        offsets = 0.025 * rng.normal(size=(draws, epoch.max() + 1))[:, epoch] * fit.data.fov
        offsets += 0.020 * rng.standard_t(5, size=(draws, group.max() + 1))[:, group]
        noise += offsets @ fit.white.T
    orientation = rng.uniform(-np.pi, np.pi, draws)
    vector = np.c_[np.cos(orientation), np.sin(orientation)]
    reverse = rng.choice([1, -1], draws) < 0
    signal = vector @ fit.signals[1].columns.T
    signal[reverse] = vector[reverse] @ fit.signals[-1].columns.T
    output = []
    for amplitude in (0., 0.011, 0.021, 0.035, 0.05, 0.075, 0.10, 0.125, 0.15, 0.20, 0.25, 0.30, 0.40):
        y = noise + amplitude * signal
        probability = fit.probability(y)
        paired = np.maximum(fit.upper(y, 1), fit.upper(y, -1))
        general = fit.upper(y, 0)
        output.append([amplitude, np.mean(probability <= 0.01), np.mean(paired >= amplitude),
                       np.mean(general >= amplitude), np.median(paired), np.median(general)])
    return np.array(output)


def power_report(fit):
    regular, stress = power(fit, False), power(fit, True)
    print("\nGaussian screen before extra criteria, 8,192 trials at each amplitude")
    print("               Screen passes         Coverage of physical and free bounds")
    print("Axis (mas)    Gaussian   Stress       Gaussian           Stress")
    for a, b in zip(regular, stress):
        print(f"  {a[0]:.3f}        {a[1]:.5f}  {b[1]:.5f}      "
              f"{a[2]:.5f} {a[3]:.5f}    {b[2]:.5f} {b[3]:.5f}")
    # Reference counts check the simulation independently of the tolerance gates.
    expected = [[38, 150, 761, 3406, 6594, 8098, 8192, 8192, 8192, 8192, 8192, 8192, 8192],
                [140, 277, 867, 2899, 5792, 7859, 8175, 8191, 8191, 8191, 8192, 8192, 8192]]
    compare("screen counts", np.array([regular[:, 1], stress[:, 1]]) * 8192, expected, 0)
    return bool(regular[0, 1] <= 0.015 and stress[0, 1] <= 0.035
                and regular[:, 2:4].min() >= 0.94 and stress[:, 2:4].min() >= 0.92
                and regular[-1, 1] >= 0.90)


def compare(label, measured, reference, tolerance=1e-6):
    if not np.allclose(measured, reference, atol=tolerance, rtol=0):
        raise ValueError(f"{label} differs from the original result. Measured {measured}.")


def report(data, full):
    joins, lag = timing_check(data)
    fit = Fit(data)
    y = fit.y
    print("HD 197906    Gaia DR4 along-scan astrometry    6.10509904 days")
    print(f"{len(data)} usable transits of 135    {data.nccd.sum()} CCD positions    "
          f"{len(fit.visits)} four-day groups")
    print(f"{joins} RVS time matches    median RVS delay {lag:.3f} seconds")
    compare("sample", [len(data), data.nccd.sum(), data.clipped.sum(), len(fit.visits), joins],
            [118, 1009, 32, 40, 44], 0)
    compare("timing", lag, 55.66656, 1e-4)

    residual = fit.signals[0].residual
    hat = np.eye(len(data)) - residual
    masks = [data.group == group for group in fit.visits]
    leverage = max(np.linalg.eigvalsh(hat[np.ix_(mask, mask)]).max() for mask in masks)
    variance = fit.statistic(y, 0)[1]
    max_error = np.max(abs(residual @ y) / np.sqrt(np.diag(residual))) / np.sqrt(max(1., variance))
    null = fit.inverse @ y
    axis = np.linalg.norm(null[5:9].reshape(2, 2), ord=2)
    print(f"Recovered long-orbit axis {axis:.6f} mas    parallax {null[4]:.6f} mas")
    if (len(fit.visits) < 16 or fit.signals[0].df < 14 or fit.condition >= 1e4
            or leverage >= 0.995 or abs(null[4] - PARALLAX) > 0.12 or abs(axis - OUTER_AXIS) > 0.12):
        raise ValueError("The sampling or outer-orbit check failed.")
    compare("null fit", [axis, null[4], leverage, max_error], [1.39764045, 3.25711987, 0.78671913, 2.54600116])

    print("\nModel             Semimajor axis (mas)      F        Nominal limit (mas)")
    measures = []
    for hand, label in [(1, "Sense 1"), (-1, "Sense 2"), (0, "Free ellipse")]:
        amplitude = fit.amplitude(y, hand)
        statistic = fit.statistic(y, hand)[0]
        bound = fit.upper(y, hand)
        measures.append([amplitude, statistic, bound])
        print(f"{label:16s}         {amplitude:.7f}      {statistic:.5f}      {bound:.7f}")
    compare("orbit fits", measures, [[0.01970880, 1.31705673, 0.05654673],
                                     [0.01112741, 0.62406504, 0.05655643],
                                     [0.02160199, 0.79457541, 0.08770642]])
    hand = max((1, -1), key=lambda h: fit.statistic(y, h)[0])
    amplitude = fit.amplitude(y, hand)
    probability = fit.probability(y)
    exceed, wild, radii = fit.bootstrap()
    primary = fit.limits(radii)
    print(f"\nTwo-sense adjusted p {probability:.7f}    wild p {wild:.7f}    "
          f"{exceed}/65536 trials at least as large")
    compare("wild count", exceed, 29700, 0)
    compare("probabilities", [probability, wild], [0.54470728, 0.45319438])
    compare("primary limits", primary, [0.05655643, 0.08770642])

    versions, deleted, envelope = sensitivities(fit, hand, primary)
    print("Alternative p values for fixed outer elements, early clock and scan nuisance")
    print("  ".join(f"{p:.6f}" for p in versions[:, 0]))
    print(f"Delete-one-group p range {deleted[:, 0].min():.6f} to {deleted[:, 0].max():.6f}")
    compare("sensitivity", versions[:, 0], [0.67975511, 0.54373737, 0.65333594])
    compare("upper envelope", envelope, [0.06958831, 0.10111591])
    no_inner = nonlinear(fit, 0)[0]
    with_inner, beta, shift = nonlinear(fit, hand)
    distance = np.linalg.norm(beta[-2:] - fit.coefficients(y, hand))
    compare("nonlinear fit", [no_inner - with_inner, distance], [2.64507625, 0.00007729], 1e-5)
    print(f"Nonlinear slow-orbit check    change in fitted vector {distance:.7f} mas")

    quality = max_error < 6 and abs(shift).max() < 4.99 and distance <= 0.015
    if full:
        calibrated = power_report(fit)
        print(f"Simulation checks passed    {calibrated}")
        quality = quality and calibrated
    else:
        print("Use --full to repeat the power and coverage simulations.")
    if not quality:
        raise ValueError("A data quality or calibration test failed.")
    supported = bool(probability <= 0.01 and wild <= 0.01 and amplitude <= 0.16
                     and versions[:, 0].max() <= 0.05 and deleted[:, 1].min() >= 0.5 * amplitude)
    print("\nConditional 95% upper bounds in mas    fixed geometry / free ellipse")
    print(f"Primary fit             {primary[0]:.7f} / {primary[1]:.7f}")
    print(f"Sensitivity envelope    {envelope[0]:.7f} / {envelope[1]:.7f}")
    print(f"Coherent 0.30 mas benchmark conditionally excluded    {bool(envelope[1] < 0.30)}")
    print(f"Inner orbit independently confirmed by astrometry    {supported}")
    print("The replay agrees with the archived numerical results.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv", type=Path, help="Local extracted EPOCH_ASTROMETRY CSV")
    parser.add_argument("--full", action="store_true", help="Repeat the injection and null simulations")
    args = parser.parse_args()
    if not args.csv.is_file():
        parser.error("Supply a local CSV file.")
    try:
        report(read_transits(args.csv), args.full)
    except (ValueError, IndexError, OSError, csv.Error, np.linalg.LinAlgError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()

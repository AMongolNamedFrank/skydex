"""Spectral model and diagnostics for the independent HD 197906 analysis.

Times are Gaia obs_time_rv in days. Wavelengths are in nm. Velocities and
widths are in km/s. Rows of a velocity array are ordered slow A, fast B, fast C.
"""

from typing import NamedTuple

import numpy as np
from scipy.interpolate import CubicSpline
from scipy.ndimage import gaussian_filter1d
from scipy.optimize import minimize

SOURCE_ID = 6454667205379624704
NPIX = 961
WAVE = 846.0 + 0.025 * np.arange(NPIX)
LIGHT = 299792.458
ORIGIN = 25.0
CALCIUM = np.array([850.036, 854.444, 866.452])
WEAK = np.array([847.085, 851.640, 855.915, 860.125, 865.090, 867.720, 869.100])
LOG_WAVE = np.exp(np.linspace(np.log(WAVE[0]), np.log(WAVE[-1]), NPIX))
PIXEL_SPEED = LIGHT * np.log(LOG_WAVE[1] / LOG_WAVE[0])
FREQUENCY = 2 * np.pi * np.fft.rfftfreq(NPIX, d=PIXEL_SPEED)


def groups(t):
    """Visits split at consecutive gaps strictly greater than two days."""
    return np.r_[0, np.cumsum(np.diff(t) > 2)]


def phase(t, p):
    return (t - 2600) * 2 * np.pi / p[6] + p[7]


def velocities(t, p):
    """Keplerian slow motion and a circular fast pair on the same velocity scale."""
    period, epoch, ecc, angle, amplitude, ratio = p[:6]
    mean = (t - epoch) * 2 * np.pi / period
    anomaly = mean.copy()
    for _ in range(10):
        anomaly -= (anomaly - ecc * np.sin(anomaly) - mean) / (1 - ecc * np.cos(anomaly))
    numerator = np.cos(angle) * (np.cos(anomaly) - ecc) - np.sin(angle) * np.sqrt(
        1 - ecc * ecc
    ) * np.sin(anomaly)
    slow = amplitude * (numerator / (1 - ecc * np.cos(anomaly)) + ecc * np.cos(angle))
    fast = np.cos(phase(t, p))
    return ORIGIN + np.array(
        [slow, -ratio * slow + p[8] * fast, -ratio * slow - p[9] * fast]
    )


class Lines(NamedTuple):
    depth: np.ndarray
    scale: np.ndarray
    cluster_error: np.ndarray
    per_line: np.ndarray
    per_visit: np.ndarray
    operator: np.ndarray
    pixels: np.ndarray


def line_test(t, flux, v, weak):
    """Estimate three simultaneous absorption depths for each fixed feature.

    Remove an affine continuum per transit and a stationary spectrum per pixel
    from both the regressors and data. A visit gets unit total weight. The
    returned linear operator also propagates perturbations in the simulations.
    """
    if weak:
        centers, widths, shifts = WEAK, [11.5, 14.0, 14.0], [-1.0, 2.0, -2.0]
    else:
        centers, widths, shifts = CALCIUM, [19.0, 27.0, 27.0], [0.0, 0.0, 0.0]
    width = np.array(widths)[:, None, None]
    offset = np.array(shifts)[:, None, None]
    group = groups(t)
    count = np.bincount(group)
    wt = 1 / count[group]
    kernels, samples, indices, depths, residuals = [], [], [], [], []

    for center in centers:
        speed = LIGHT * np.log(WAVE / center)
        use = (abs(speed - ORIGIN) < 132) & np.isfinite(flux).all(0)
        z = speed[use]
        baseline = np.c_[np.ones(len(z)), z - ORIGIN]
        projector = np.eye(len(z)) - baseline @ np.linalg.pinv(baseline)

        def remove_background(a):
            local = a @ projector
            return local - np.average(local, axis=-2, weights=wt)[..., None, :]

        y = remove_background(1.0 - flux[:, use])
        design = remove_background(
            np.exp(-0.5 * ((z - v[:, :, None] - offset) / width) ** 2)
        )
        gram = np.einsum("itp,jtp,t->ij", design, design, wt)
        kernel = np.einsum("ij,jtp->itp", np.linalg.inv(gram), design) * wt[None, :, None]
        depth = np.einsum("itp,tp->i", kernel, y)
        residuals.append(y - np.einsum("i,itp->tp", depth, design))
        kernels.append(kernel)
        indices.append(np.flatnonzero(use))
        samples.append(y)
        depths.append(depth)

    weights = np.concatenate(kernels, axis=2) / len(centers)

    def visit_contributions(rows):
        by_epoch = np.einsum("itp,tp->it", weights, np.concatenate(rows, axis=1))
        return np.array([np.bincount(group, weights=row) for row in by_epoch])

    errors = visit_contributions(residuals)
    cluster = np.sqrt(np.sum(errors**2, axis=1) * len(count) / (len(count) - 1))
    scale = 0.04 * np.linalg.norm(weights, axis=(1, 2))
    return Lines(
        np.mean(depths, 0),
        scale,
        cluster,
        np.array(depths),
        visit_contributions(samples),
        weights,
        np.concatenate(indices),
    )


def three_spectra(t, flux, p):
    """HC uses a conjunction of calcium, weak-line, and visit sign criteria."""
    v = velocities(t, p)
    ca, weak = (line_test(t, flux, v, flag) for flag in [False, True])
    scores = np.minimum(ca.depth / ca.scale / 1.5, weak.depth / weak.scale)
    passed = (
        (scores >= 5)
        & ((ca.per_line > 0).sum(0) >= 2)
        & ((weak.per_line > 0).sum(0) >= 5)
        & ((weak.per_visit > 0).sum(1) >= 8)
    )
    return scores, passed, ca, weak


class Fourier(NamedTuple):
    omega: np.ndarray
    observations: np.ndarray
    penalty: np.ndarray
    weight: np.ndarray
    band: slice


def resample(flux):
    """Fill missing pixels only on the Fourier path and interpolate in log wavelength."""
    x = flux.copy()
    for row in x:
        ok = np.isfinite(row)
        index = np.arange(NPIX)
        row[~ok] = np.interp(index[~ok], index[ok], row[ok])
    return 1.0 - CubicSpline(WAVE, x, axis=1)(LOG_WAVE)


def fourier(flux, low=16, high=185, reg=0.24, region="all", stationary=False):
    data = resample(flux)
    data -= np.median(data, axis=1)[:, None]
    if region != "all":
        speed = LIGHT * np.log(LOG_WAVE[None, :] / CALCIUM[:, None])
        distance = np.min(abs(speed - ORIGIN), axis=0)

        def ramp(radius, width):
            return (1 - np.cos(np.pi * np.clip((distance - radius) / width, 0, 1))) / 2

        data *= (1 - ramp(210, 160)) if region == "ca" else ramp(240, 130)
    band = slice(low, high + 1)
    omega = FREQUENCY[band]
    spectrum = np.fft.rfft(data, axis=1).T[band] / np.sqrt(NPIX)
    if stationary:
        spectrum -= spectrum.mean(1, keepdims=True)
    penalty = reg * (0.025 + (omega / 0.058) ** 4) * np.exp(0.5 * (omega * 10) ** 2)
    weight = 1 / (
        0.036**2
        * (1 + 0.45 * np.cos(omega * PIXEL_SPEED) + 0.18 * np.cos(2 * omega * PIXEL_SPEED))
    )
    return Fourier(omega, spectrum, penalty, weight, band)


def shift_matrix(v, omega, amplitude=None, variance=None, stationary=False):
    """Fourier shift at each frequency, exposure, and component."""
    design = np.exp(-1j * omega[:, None, None] * v.T[None, :, :])
    if amplitude is not None:
        design *= amplitude.T[None, :, :]
    if variance is not None:
        design *= np.exp(-0.5 * omega[:, None, None] ** 2 * variance.T[None, :, :])
    if stationary:
        design -= design.mean(1, keepdims=True)
    return design


def decompose(data, design, project_first=False):
    """Solve the regularized complex regression at each Fourier frequency."""
    transpose = design.transpose(0, 2, 1).conj()
    gram = transpose @ design + data.penalty[:, None, None] * np.eye(design.shape[2])
    y = data.observations[:, :, None]
    if project_first:
        coeff = np.linalg.solve(gram, transpose) @ y
    else:
        coeff = np.linalg.solve(gram, transpose @ y)
    residual = data.observations - (design @ coeff)[:, :, 0]
    coeff = coeff[:, :, 0]
    cost = (
        (abs(residual) ** 2).sum(1) + (abs(coeff) ** 2).sum(1) * data.penalty
    ) @ data.weight
    return coeff, residual, cost


def templates(t, flux, p, **settings):
    """Learn all spectral shapes from the early data."""
    data = fourier(flux, **settings)
    design = shift_matrix(velocities(t, p), data.omega)
    result = np.zeros((len(FREQUENCY), 3), complex)
    result[data.band] = decompose(data, design)[0]
    return result


def fit_visit(t, data, shapes, p, phase_free):
    """Optimize A and pair center, optionally also the fast phase."""
    omega, y, _, weight, band = data
    if len(omega) != 170:
        raise ValueError("The fixed visit fit requires Fourier modes 16 through 185.")

    def model(params):
        a, center = params[:2] * 20 + ORIGIN
        theta = phase(t, p) + (params[2] if phase_free else 0)
        v = np.array(
            [
                np.full_like(t, a),
                center + p[8] * np.cos(theta),
                center - p[9] * np.cos(theta),
            ]
        )
        derivative = np.array(
            [np.zeros_like(t), -p[8] * np.sin(theta), p[9] * np.sin(theta)]
        )
        return v, derivative

    def objective(params):
        v, derivative = model(params)
        components = shift_matrix(v, omega) * shapes[band, None, :]
        residual = y - components.sum(2)
        value = np.sum(abs(residual) ** 2 * weight[:, None])
        gain = ((weight[:, None] * residual.conj())[:, :, None] * components).imag
        gradient = -2 * np.einsum("kij,k->ji", gain, omega)
        result = [gradient[0].sum() * 20, gradient[1:].sum() * 20]
        if phase_free:
            result.append(np.sum(gradient * derivative))
        return value, np.array(result)

    bases = [[-0.5, 0], [1.1, -0.5]]
    bounds = [(-2.75, 3.25)] * 2
    if phase_free:
        # Absolute initial phases are uniform and independent of the forecast.
        offsets = (
            2 * np.pi * np.arange(8) / 8 - (t[0] - 2600) * 2 * np.pi / p[6] - p[7] + np.pi
        ) % (2 * np.pi) - np.pi
        starts = [base + [offset] for offset in offsets for base in bases]
        bounds.append((None, None))
    else:
        starts = bases + [[0.5, 0.5], [-0.7, -0.7], [1.5, 0.5]]
    fits = [
        minimize(
            objective,
            start,
            jac=True,
            method="L-BFGS-B",
            bounds=bounds,
            options={"ftol": 1e-10, "gtol": 0.0005},
        )
        for start in starts
    ]
    best = min(fits, key=lambda fit: fit.fun)
    if not best.success:
        raise RuntimeError(f"Visit fit at day {t[0]:.4f} did not converge.")
    a, center = best.x[:2] * 20 + ORIGIN
    offset = (best.x[2] + np.pi) % (2 * np.pi) - np.pi if phase_free else 0.0
    return a, center, offset, best.fun, model(best.x)[0]


def rms(values):
    return np.mean(np.square(values), axis=0) ** 0.5


def tracks(t, flux, shapes, p, phase_free):
    """Recover visit velocities, then compare to forecasts with equal visit weights."""
    ids = groups(t)
    data = fourier(flux)
    predicted = velocities(t, p)
    pair_center = (predicted[1] * p[9] + predicted[2] * p[8]) / (p[8] + p[9])
    estimates = np.zeros_like(predicted)
    rows = []
    for group in np.unique(ids):
        selected = ids == group
        block = data._replace(observations=data.observations[:, selected])
        a, center, offset, cost, v = fit_visit(t[selected], block, shapes, p, phase_free)
        estimates[:, selected] = v
        delta = v[1] - v[2]
        forecast = predicted[1, selected] - predicted[2, selected]
        rows.append(
            [
                t[selected].mean(),
                selected.sum(),
                a,
                center,
                offset,
                cost,
                predicted[0, selected].mean(),
                pair_center[selected].mean(),
                rms(abs(delta) - abs(forecast)),
                rms(delta - forecast),
            ]
        )
    return np.array(rows), estimates


def phase_null(t, p, estimated):
    """HI randomization over independent visit phases, retaining internal timing."""
    group = groups(t)
    n = len(np.unique(group))
    weight = 1 / np.bincount(group)[group] / n
    gap = abs(estimated[1] - estimated[2])
    base = phase(t, p)
    amplitude = p[8] + p[9]
    observed = np.sqrt(np.sum((gap - amplitude * abs(np.cos(base))) ** 2 * weight))
    rng = np.random.default_rng(145362)
    trials = 262144
    count = 0
    for _ in range(trials // 4096):
        shift = rng.uniform(-np.pi, np.pi, size=(4096, n))
        trial_gap = amplitude * abs(np.cos(shift[:, group] + base))
        count += int(
            np.sum(np.sqrt(((trial_gap - gap[None, :]) ** 2) @ weight) <= observed)
        )
    return count, trials, (count + 1) / (trials + 1)


def outer_test(fixed):
    """HO compares per-visit estimates with the trained slow-motion forecast."""
    a, center = fixed[:, 2], fixed[:, 3]
    early = fixed[:, 0] < 3300
    contrast = [x[early].mean() - x[~early].mean() for x in [a, center]]
    corr = np.corrcoef(a, center)[0, 1]
    slope = np.polyfit(a, center, 1)[0]
    skip = [np.polyfit(np.delete(a, j), np.delete(center, j), 1)[0] for j in range(len(a))]
    stderr = np.std(skip) * np.sqrt(len(a) - 1)
    da, dc = rms(fixed[:, 2:4] - fixed[:, 6:8])
    passed = (
        da <= 12
        and dc <= 7
        and corr <= -0.65
        and -0.8 <= slope <= -0.2
        and contrast[0] > 18
        and contrast[1] < -6
    )
    return np.array([da, dc, corr, slope, stderr, *contrast]), passed


def refit_orbit(t, flux, start):
    """Repeat the regularized early fit, or a separately labeled pooled refit."""
    lower = [800, 1850, 0.01, -1, 5, -0.4, 6.102, -0.5, 35, 35]
    upper = [1900, 2180, 0.90, 2.1, 50, 0.95, 6.108, 1.5, 85, 85]
    scale = np.array([25, 15, 0.07, 0.07, 2, 0.1, 0.0003, 0.018, 2, 2])
    bounds = list(zip((lower - start) / scale, (upper - start) / scale))
    data = fourier(flux, low=5, high=190, reg=0.16)
    steps = 0.0001 * np.eye(len(start))

    def orbit(x):
        return velocities(t, x * scale + start)

    def loss(x):
        design = shift_matrix(orbit(x), data.omega)
        coeff, residual, cost = decompose(data, design)
        derivative = design * coeff[:, None, :] * (-1j * data.omega)[:, None, None]
        weighted = (data.weight[:, None] * residual.conj())[:, :, None]
        gradient = -2 * np.real(np.sum(derivative * weighted, axis=0)).T
        orbit_slope = np.array([(orbit(x + h) - orbit(x - h)) / 0.0002 for h in steps])
        return cost, np.einsum("ijk,jk->i", orbit_slope, gradient)

    result = minimize(
        loss,
        np.zeros_like(start),
        method="L-BFGS-B",
        jac=True,
        bounds=bounds,
        options={"ftol": 1e-12, "gtol": 0.0001, "maxiter": 400},
    )
    if not result.success:
        raise RuntimeError("The optional orbit refit did not converge.")
    return result.x * scale + start


def repeat_training(t, flux, forecast, omitted, compare):
    """Check that the preselected period neighborhood reproduces the saved forecast."""
    start = np.array([1278, 1997, 0.54, 0.66, 19, 0.28, 6.105, 0.631, 60, 65])
    fitted = refit_orbit(t, flux, start)
    ids = groups(t)
    jack = np.array(
        [refit_orbit(t[ids != j], flux[ids != j], fitted) for j in np.unique(ids)]
    )
    uncertainty = jack.std(0) * np.sqrt(len(jack) - 1)
    # Absolute scales for comparing optimizers on different numerical libraries.
    tolerance = np.array([0.1, 0.1, 2e-4, 2e-4, 0.01, 2e-4, 2e-6, 2e-4, 0.01, 0.01])
    compare.check("early refit", (fitted - forecast) / tolerance, np.zeros_like(fitted), 1)
    compare.check("early omissions", (jack - omitted) / tolerance, np.zeros_like(jack), 1)
    print("\nEarly refit from the original local search region")
    print(
        f"Period and visit jackknife scale in days   inner {fitted[6]:.8f} "
        f"+/- {uncertainty[6]:.6f}    outer {fitted[0]:.4f} +/- {uncertainty[0]:.2f}"
    )


def shifted_profiles(speeds, shapes):
    waves = shapes.T[:, None, :] * np.exp(
        -1j * FREQUENCY[None, None, :] * speeds[:, :, None]
    )
    return np.fft.irfft(waves, n=NPIX, axis=2) * np.sqrt(NPIX)


def to_linear(spectra, wave):
    return np.array([np.interp(wave, LOG_WAVE, row) for row in spectra])


def training_noise(t, flux, p, shapes):
    residual = resample(flux) - shifted_profiles(velocities(t, p), shapes).sum(0)
    residual -= residual.mean(0, keepdims=True)
    residual -= gaussian_filter1d(residual, 24, axis=1)
    return to_linear(residual, WAVE)


def injection_grid(t, p, shapes, weak):
    """Map trial positions and broadenings to each line statistic before sampling.

    The simulation used only validation times. Its line windows assume a full
    pixel grid. The actual line test separately drops incomplete pixel columns.
    """
    lines = line_test(t, np.ones((len(t), NPIX)), velocities(t, p), weak)
    speeds = np.arange(-120.0, 161.0)
    response = np.empty((3, len(t), 3, 3, len(speeds)))
    for index, blur in enumerate([0.0, 5.0, 9.0]):
        blurred = shapes * np.exp(-0.5 * FREQUENCY[:, None] ** 2 * blur**2)
        shifted = shifted_profiles(np.broadcast_to(speeds, (3, len(speeds))), blurred)
        features = np.array(
            [to_linear(component, WAVE[lines.pixels]) for component in shifted]
        )
        kernel = lines.operator.reshape(3 * len(t), -1)
        projection = kernel @ features.reshape(3 * len(speeds), -1).T
        response[:, :, :, index, :] = projection.reshape(3, len(t), 3, -1)
    return lines, speeds, response


def calibrate(t, p, factor, noise, shapes, scores, reference, compare):
    """Conditional simulations using the same random draws in both band sets."""
    rng = np.random.default_rng(19790647)
    trials = 8192
    visit = groups(t)
    n = 1 + visit.max()
    # Fixed orientation of the saved jackknife covariance factor avoids SVD
    # sign changes in otherwise equivalent Gaussian draws.
    parameters = rng.standard_normal((trials, len(p))) @ factor + p
    parameters[:, 2] = np.clip(parameters[:, 2], 0.01, 0.85)
    speed = np.array([velocities(t, q) for q in parameters])
    speed += rng.normal(0, 1.3, size=(trials, 1, len(t))) + rng.normal(
        0, 1.4, size=(trials, 3, len(t))
    )
    amplitude = rng.normal(1.0, 0.07, size=(trials, 3, n))[:, :, visit]
    blur = rng.choice(3, p=[0.55, 0.30, 0.15], size=(trials, 3, n))[:, :, visit]
    offset = rng.integers(NPIX, size=(trials, n))[:, visit]
    row = rng.integers(len(noise), size=(trials, len(t)))

    def simulate(weak):
        lines, grid, response = injection_grid(t, p, shapes, weak)
        background = np.zeros((trials, 3))
        signal = np.zeros((trials, 3, 3))
        for j in range(len(t)):
            col = (lines.pixels + offset[:, j, None]) % NPIX
            background += 1.38 * (noise[row[:, j, None], col] @ lines.operator[:, j].T)
        for k in range(3):
            for j in range(len(t)):
                v = speed[:, k, j]
                lo = np.clip(np.searchsorted(grid, v) - 1, 0, len(grid) - 2)
                fraction = np.clip(v - grid[lo], 0, 1)[:, None]
                at = response[:, j, k]
                lifted = (1 - fraction) * at[:, blur[:, k, j], lo].T + fraction * at[
                    :, blur[:, k, j], lo + 1
                ].T
                signal[:, :, k] += amplitude[:, k, j, None] * lifted
        complete = background + signal.sum(2)
        omitted = complete - np.diagonal(signal, axis1=1, axis2=2)
        return omitted / lines.scale, complete / lines.scale

    ca, weak = simulate(False), simulate(True)
    null, triple = (np.minimum(a / 1.5, b) for a, b in zip(ca, weak))
    measured = {
        "omitted_threshold": (null >= 5).sum(0),
        "omitted_observed": (null >= scores).sum(0),
        "calcium_only": (ca[0] >= 5).sum(0),
        "triple_threshold": (triple >= 5).sum(0),
        "triple_all": (triple >= 5).all(1).sum(),
        "median_null": np.median(null, axis=0),
        "median_positive": np.median(triple, axis=0),
    }
    for key, result in measured.items():
        compare.check("simulation " + key, result, reference[key], 1e-5)
    print(f"\nHC conditional calibration   {trials} simulations per omitted spectrum")
    print("Omission score >= 5 in A, B, C order    ", measured["omitted_threshold"])
    print("Ca statistic >= 5 alone                 ", measured["calcium_only"])
    print("Omission score >= observed              ", measured["omitted_observed"])
    print(
        "Threefold adjusted plus-one estimates   ",
        3 * (measured["omitted_observed"] + 1) / (trials + 1),
    )
    print(f"All triple scores >= 5 before sign rules   {measured['triple_all']}/{trials}")


def clock_examples(t, p, shapes, wide, noise, reference, compare):
    """Single simulated cases that originally checked failure modes before validation."""
    rng = np.random.default_rng(19790206)
    ids = groups(t)
    rows = []
    print("\nIllustrative controls   one realization per case")
    print("Case              HC scores (A B C)       gap RMS   within 20   HO alone")
    for case in [
        "triple",
        "phase shift",
        "other period",
        "static A",
        "omit C",
        "omit B",
        "omit A",
        "noise only",
    ]:
        v = velocities(t, p)
        if case == "phase shift":
            shifts = rng.uniform(-np.pi, np.pi, ids.max() + 1)[ids]
            center = ORIGIN - p[5] * (v[0] - ORIGIN)
            v[1] = center + p[8] * np.cos(phase(t, p) + shifts)
            v[2] = center - p[9] * np.cos(phase(t, p) + shifts)
        if case == "other period":
            alt = p.copy()
            alt[6] = 7.5682
            v = velocities(t, alt)
        if case == "static A":
            v[0] = ORIGIN
        pattern = shifted_profiles(v, wide)
        if case.startswith("omit"):
            pattern["ABC".index(case[-1])] = 0
        if case == "noise only":
            pattern *= 0
        synthetic = 1 - to_linear(pattern.sum(0), WAVE)
        for row in synthetic:
            row -= np.roll(noise[rng.integers(len(noise))], rng.integers(NPIX)) * 1.38
        scores = three_spectra(t, synthetic, p)[0]
        free = tracks(t, synthetic, shapes, p, phase_free=True)[0]
        fixed = tracks(t, synthetic, shapes, p, phase_free=False)[0]
        slow_pass = outer_test(fixed)[1]
        error = rms(free[:, 8])
        wins = (free[:, 8] <= 20).sum()
        print(
            f"{case:15s}  {scores[0]:6.2f} {scores[1]:6.2f} {scores[2]:6.2f}   "
            f"{error:8.2f}      {wins:2d}/12      {bool(slow_pass)}"
        )
        rows.append([*scores, error, wins, slow_pass])
    compare.check("illustrative controls", rows, reference["clock_examples"], 0.01)


def approximate_sky():
    """Center of the order-12 nested sky cell encoded in the source identifier."""
    nside = 4096
    pixel = SOURCE_ID >> 35
    face = pixel // nside**2
    col = sum(((pixel >> (2 * j)) & 1) << j for j in range(12))
    row = sum(((pixel >> (2 * j + 1)) & 1) << j for j in range(12))
    ring = (2 + face // 4) * nside - col - row - 1
    radius = min(ring, nside, 4 * nside - ring)
    if radius == nside:
        z = (2 * nside - ring) * 2 / (3 * nside)
    else:
        z = np.sign(2 * nside - ring) * (1 - radius * radius / (3 * nside**2))
    base = 2 * (face % 4) + (1 if face // 4 != 1 else 0)
    azimuth = base * radius + col - row
    return (azimuth * np.pi / (4 * radius)) % (2 * np.pi), np.arcsin(z)


def scan_directions(t):
    """Approximate solar geometry, with either allowed branch per visit."""
    ra, dec = approximate_sky()
    day = t + 3652.5
    mean = np.deg2rad(357.528 + 0.9856003 * day)
    lon = np.deg2rad(
        280.461
        + 0.9856474 * day
        + 1.915 * np.sin(mean)
        + 0.020 * np.sin(2 * mean)
        - 0.01397 * day / 365.25
    )
    obliquity = np.deg2rad(23.4393)
    sun = np.array(
        [np.cos(lon), np.sin(lon) * np.cos(obliquity), np.sin(lon) * np.sin(obliquity)]
    ).T
    east = [-np.sin(ra), np.cos(ra), 0]
    north = [-np.sin(dec) * np.cos(ra), -np.sin(dec) * np.sin(ra), np.cos(dec)]
    projected = sun @ np.array([east, north]).T
    norm = np.linalg.norm(projected, axis=1)
    unit = projected / norm[:, None]
    angle = np.arccos(np.clip(np.cos(np.pi / 4) / norm, -1, 1))
    pa = (
        np.arctan2(unit[:, 1], unit[:, 0])[:, None]
        + angle[:, None] * np.array([[-1, 1]])
        - np.pi / 2
    )
    return np.stack((np.cos(pa), np.sin(pa)), axis=-1)


def scan_rms(t, y, drift):
    """Try 16,384 branch assignments with ten alternating least-squares updates."""
    xy = scan_directions(t)
    if drift:
        xy = np.concatenate((xy, xy * ((t - t.mean()) / 365.25)[:, None, None]), axis=2)
    design = np.concatenate((np.ones((len(t), 2, 1)), xy), axis=2)
    branch = np.random.default_rng(19790).integers(2, size=(16384, len(t)))
    best = np.inf
    for _ in range(10):
        matrix = design[np.arange(len(t))[None, :], branch]
        transpose = matrix.transpose(0, 2, 1)
        fit = np.linalg.solve(transpose @ matrix, (transpose @ y)[:, :, None])[:, :, 0]
        errors = np.einsum("tij,kj->kti", design, fit) - y[None, :, None]
        branch = np.argmin(abs(errors), axis=2)
        best = min(best, np.mean(np.min(errors**2, axis=2), axis=1).min())
    return np.sqrt(best)


def two_starts(v):
    """The seven original starts for the two-shift alternative."""
    a, b, c = v
    return [
        v[[0, 1]],
        v[[0, 2]],
        v[[1, 2]],
        np.array([a, np.where(abs(b - a) > abs(c - a), b, c)]),
        np.array([v.min(0), v.max(0)]),
        np.array([(a + b) / 2, c]),
        np.array([(a + c) / 2, b]),
    ]


class Alternative(NamedTuple):
    cost: float
    speed: np.ndarray
    amplitude: object
    variance: object
    iterations: int


def free_binary(data, initial, flexible):
    """Fit two arbitrary spectra with independently varying epoch velocities.

    Each trial also has a wavelength-dependent stationary spectrum removed by
    centering. The flexible version frees amplitude and excess broadening.
    """
    shape = (3 if flexible else 1, *initial.shape)
    omega = data.omega

    def unpack(x):
        trial = x.reshape(shape)
        speed = trial[0] * 15 + initial
        if flexible:
            return speed, 1.0 + trial[1] * 0.25, trial[2] * 180
        return speed, None, None

    def objective(x):
        v, amplitude, variance = unpack(x)
        raw = shift_matrix(v, omega, amplitude, variance)
        design = raw - raw.mean(1, keepdims=True)
        coeff, residual, cost = decompose(data, design, project_first=True)
        derivative = (
            -2
            * (data.weight[:, None] * residual.conj())[:, :, None]
            * raw
            * coeff[:, None, :]
        )
        gradient = [np.einsum("kij,k->ji", derivative.imag, omega) * 15]
        if flexible:
            gradient.append(derivative.real.sum(0).T * 0.25 / amplitude)
            gradient.append(
                np.einsum("kij,k->ji", derivative.real, -(omega**2) * 0.5) * 180
            )
        return cost, np.array(gradient).ravel()

    low, high = np.zeros(shape), np.zeros(shape)
    low[0] = (-145 - initial) / 15
    high[0] = (185 - initial) / 15
    if flexible:
        low[1], high[1], high[2] = -2, 2, 8
    fit = minimize(
        objective,
        np.zeros(shape).ravel(),
        method="L-BFGS-B",
        jac=True,
        bounds=list(zip(low.ravel(), high.ravel())),
        options={"ftol": 1e-10, "gtol": 0.001, "maxiter": 600},
    )
    return Alternative(fit.fun, *unpack(fit.x), fit.nit)


def best_binary(data, v, flexible=True):
    trials = [free_binary(data, start, flexible) for start in two_starts(v)]
    best = min(trials, key=lambda fit: fit.cost)
    limits = sum(fit.iterations >= 600 for fit in trials)
    return best, limits


def binary_design(fit, omega):
    return shift_matrix(fit.speed, omega, fit.amplitude, fit.variance, stationary=True)


def leave_visit_loss(data, design, ids):
    """Post-test diagnostic. Velocities and widths remain fitted to all visits."""
    residual = np.zeros_like(data.observations)
    for group in np.unique(ids):
        keep = ids != group
        columns = design - design[:, keep].mean(1, keepdims=True)
        observed = data.observations - data.observations[:, keep].mean(1, keepdims=True)
        train = data._replace(observations=observed[:, keep])
        coeff = decompose(train, columns[:, keep], project_first=True)[0]
        residual[:, ~keep] = (
            observed[:, ~keep] - (columns[:, ~keep] @ coeff[:, :, None])[:, :, 0]
        )
    return (abs(residual) ** 2 * data.weight[:, None]).sum(0)


def test_alternatives(t, flux, p, reference, compare, pooled):
    """Frozen comparison of two free shifts with three forecast shifts."""
    label = "pooled" if pooled else "late"
    v = velocities(t, p)
    data = fourier(flux, reg=0.08, stationary=True)
    design = shift_matrix(v, data.omega, stationary=True)
    forecast = decompose(data, design, project_first=True)[2]
    print(f"\nSpectral alternatives, {label}   forecast cost {forecast:.4f}", flush=True)
    results = [forecast]
    for flexible, variant in [(False, "fixed shapes"), (True, "free depth and width")]:
        best, limits = best_binary(data, v, flexible)
        delta = best.cost - forecast
        results.append(delta)
        print(
            f"Two shifts with {variant}   Q2 - Q3 {delta:+.4f}    "
            f"{limits}/7 starts at the iteration cap",
            flush=True,
        )
    compare.check(label + " alternatives", results, reference[label], 0.2)
    if pooled:
        refined = refit_orbit(t, flux, p)
        updated = shift_matrix(velocities(t, refined), data.omega, stationary=True)
        cost = decompose(data, updated, project_first=True)[2]
        print(
            f"Pooled refit   inner {refined[6]:.8f} d   outer {refined[0]:.4f} d   "
            f"Q2 flexible - Q3 refit {best.cost - cost:+.4f}"
        )
        compare.check("refined gap", best.cost - cost, reference["refit_difference"], 0.2)
        compare.check("pooled orbit", refined, reference["pooled_refit"], 0.05)
    return best


def exploratory_transfer(t, flux, p, full_binary, reference, compare, pooled):
    """Cross-region challenge added after validation. Negative favors two shifts."""
    label = "pooled" if pooled else "late"
    v = velocities(t, p)
    ids = groups(t)
    design = shift_matrix(v, FREQUENCY[16:186], stationary=True)
    tie = np.zeros((3, 2))
    tie[0, 0] = 1
    tie[1:, 1] = np.array([0.7, 1.0]) / np.linalg.norm([0.7, 1.0])
    contrasts = []
    print(f"\nExploratory transfer, {label}   leave one visit out of template fitting")
    for train, test in [("ca", "weak"), ("weak", "ca"), ("all", "all")]:
        if train == "all":
            best = full_binary
        else:
            fit_data = fourier(flux, reg=0.08, region=train, stationary=True)
            best, _ = best_binary(fit_data, v)
        test_data = fourier(flux, reg=0.08, region=test, stationary=True)
        two = leave_visit_loss(test_data, binary_design(best, test_data.omega), ids)
        three = leave_visit_loss(test_data, design, ids)
        tied = leave_visit_loss(test_data, design @ tie, ids)
        delta = (two - three).sum()
        contrasts.append([delta, (two - tied).sum()])
        strongest = np.bincount(ids, weights=two - three).min()
        print(
            f"{train:4s} to {test:4s}   Q2 - Q3 {delta:+.2f}    "
            f"Q2 - tied Q3 {(two - tied).sum():+.2f}    "
            f"lowest visit Q2 - Q3 {strongest:+.2f}",
            flush=True,
        )
    compare.check(
        label + " cross-region loss",
        contrasts,
        reference["exploratory_" + label + "_transfer"],
        1.0,
    )


def extended_report(time, flux, p, fixed, scores, reference, compare):
    early = time < 3000
    late = ~early
    t, x = time[early], flux[early]
    omitted = np.array(reference["training_omit_visit"])
    factor = np.array(reference["gaussian_factor"])
    covariance = np.cov(omitted.T) * (len(omitted) - 1) ** 2 / len(omitted)
    compare.check("factor covariance", factor.T @ factor, covariance, 1e-8)
    repeat_training(t, x, p, omitted, compare)
    wide = templates(t, x, p, low=5, high=218, reg=0.16)
    noise = training_noise(t, x, p, wide)
    calibration = reference["calibration"]
    calibrate(time[late], p, factor, noise, wide, scores, calibration, compare)

    shapes = templates(t, x, p)
    clock_examples(time[late], p, shapes, wide, noise, calibration, compare)
    train_tracks = tracks(t, x, shapes, p, phase_free=False)[0]
    both = np.vstack([train_tracks, fixed])
    relative = both[:, 2] - both[:, 3]
    prediction = both[:, 6] - both[:, 7]
    outcomes = [
        rms(relative - prediction),
        scan_rms(both[:, 0], relative, False),
        scan_rms(both[:, 0], relative, True),
    ]
    print("\nPooled relative-velocity RMS in km/s, orbit and two approximate scan models")
    print(
        f"Forecast {outcomes[0]:.4f}    static {outcomes[1]:.4f}    linear drift {outcomes[2]:.4f}"
    )
    compare.check("scan models", outcomes, calibration["scan_rms"], 0.001)

    alternatives = reference["alternatives"]
    samples = [(time[late], flux[late], False), (time, flux, True)]
    best = [
        test_alternatives(tt, xx, p, alternatives, compare, pooled)
        for tt, xx, pooled in samples
    ]
    print(
        "\nPost-test diagnostics use the same observations. Negative differences favor two shifts."
    )
    for (tt, xx, pooled), model in zip(samples, best):
        exploratory_transfer(tt, xx, p, model, alternatives, compare, pooled)

"""Visit-resampled nuisance tests and planted velocity controls."""

import numpy as np
from scipy.ndimage import gaussian_filter1d
from recoil_rvs import Triple


def sign_test(x, no_motion):
    """Project the derivative in H off the fitted nuisance directions at H zero."""
    step = 0.0002
    z = no_motion.x / x.scale
    gradients = []
    for vec in np.eye(len(z)):
        upper = x.residual((z + vec * step) * x.scale)[0]
        lower = x.residual((z - vec * step) * x.scale)[0]
        gradients.append((upper - lower) / (2 * step))
    g = np.sqrt(x.w0[:, None]) * np.array(gradients)
    vectors = np.concatenate([g.real, g.imag], axis=2).reshape(len(z), -1)
    target, nuisance = vectors[3], np.delete(vectors, 3, axis=0)
    projection = np.linalg.lstsq(nuisance.T, target, rcond=1e-10)[0]
    direction = (target - nuisance.T @ projection).reshape(x.n, -1)
    err = x.residual(no_motion.x)[0] * np.sqrt(x.w0[:, None])
    by_epoch = -np.sum(direction * np.c_[err.real, err.imag], axis=1)
    scores = np.bincount(x.d.visit, weights=by_epoch)
    rng = np.random.default_rng(451925)
    null = rng.choice([-1.0, 1.0], size=(65535, len(scores))) @ scores
    return dict(
        contribution=scores.sum(),
        positive_visits=int(sum(scores > 0)),
        visits=len(scores),
        scale=np.linalg.norm(scores),
        draws=len(null),
        exceedances=int(sum(null >= scores.sum())),
        rank=(1 + sum(null >= scores.sum())) / (1 + len(null)),
    )


def design(x, velocity):
    return x.eclipse[None, :, :] * np.exp(
        -1j * x.omega[:, None, None] * velocity[None, :, :]
    )


def synthetic(x, velocity, spectra):
    return (design(x, velocity) @ spectra.T[:, :, None])[:, :, 0].T


def profiles(x, fit):
    """Estimate empirical departures from the reference with a smoothed spectral power prior."""
    velocity = x.D @ fit.x
    templates = []
    for j in range(3):
        variance, ca, other = fit.x[6 + 3 * j : 9 + 3 * j]
        templates.append(
            np.exp(-0.5 * variance * x.omega**2) * (ca * x.F[0] + other * x.F[1])
        )
    templates = np.array(templates)
    mat = design(x, velocity)
    adjoint = mat.conj().transpose(0, 2, 1) * x.w0[None, None, :]
    gram = adjoint @ mat
    power = gaussian_filter1d(abs(templates) ** 2, 7.0, axis=1).T
    k = np.arange(3)
    gram[:, k, k] += 1 / np.maximum(0.65**2 * power, 1e-10)
    r = (x.Y - synthetic(x, velocity, templates)).T
    delta = np.linalg.solve(gram, adjoint @ r[:, :, None])[:, :, 0].T
    return velocity, templates, templates + delta


def calibrate(data, repeats=160):
    rng = np.random.default_rng(2701014502)
    x = Triple(data)
    fitted = x.fit()
    no_motion = x.fit(fitted.x, H=0.0)
    observed = fitted.v["H"]
    gain = no_motion.loss - fitted.loss
    velocity, reference, empirical = profiles(x, fitted)
    noise = x.Y - synthetic(x, velocity, empirical)
    rows, summary = [], []
    for label, injected in (
        ("matched", 0.0),
        ("empirical", 0.0),
        ("variable", 0.0),
        ("planted", data.H),
    ):
        print(f"Testing {repeats} {label} realizations", flush=True)
        v = velocity.copy()
        v[:, 1:] += (observed - injected) * data.g[:, None]
        spectra = reference if label == "matched" else empirical
        baseline = synthetic(x, v, spectra)
        if label == "variable":
            parts = (design(x, v) * spectra.T[:, None, :]).transpose(1, 2, 0)
        for rep in range(repeats):
            if label == "variable":
                shift = rng.normal(size=(x.n, 1, 1)) * 1.5
                strength = np.clip(1 + 0.1 * rng.normal(size=(x.n, 3, 1)), 0.7, 1.3)
                variance = rng.normal(0.0, 35.0, size=(x.n, 3, 1))
                freq = x.omega[None, None, :]
                jitter = np.exp(-1j * shift * freq - 0.5 * variance * freq**2)
                baseline = np.sum(parts * strength * jitter, axis=1)
            signs = rng.choice([-1.0, 1.0], size=data.visit.max() + 1)[data.visit]
            x.Y = baseline + signs[:, None] * noise
            fit = x.fit(start=fitted.x)
            zero = x.fit(start=fit.x, H=0.0)
            rows.append(
                dict(
                    model=label,
                    trial=rep,
                    input_H=injected,
                    H=fit.v["H"],
                    K=fit.v["K"],
                    gain=zero.loss - fit.loss,
                )
            )
        sample = rows[-repeats:]
        h = np.array([s["H"] for s in sample])
        cost = np.array([s["gain"] for s in sample])
        summary.append(
            dict(
                model=label,
                n=repeats,
                input_H=injected,
                mean_H=h.mean(),
                sd_H=h.std(ddof=1),
                p99_H=np.quantile(h, 0.99),
                p99_gain=np.quantile(cost, 0.99),
                count_H=int(sum(h >= observed)),
                count_gain=int(sum((h > 0) & (cost >= gain))),
            )
        )
    return summary, rows

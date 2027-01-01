"""Predict independent visits with free rest spectra and alternative velocity models."""

import numpy as np
from scipy.ndimage import gaussian_filter1d
from scipy.optimize import minimize, minimize_scalar, nnls


def rest_fit(y, design, weights, power):
    # Solve one ridge problem for each spatial frequency.
    adjoint = design.conj().transpose(0, 2, 1) * weights[None, None, :]
    gram = adjoint @ design
    diag = np.arange(design.shape[2])
    gram[:, diag, diag] += 1 / power
    return np.linalg.solve(gram, adjoint @ y[:, :, None])[:, :, 0]


def prior(y, design, weights, solar):
    # Use the training data to set the scale of the power penalty for each component.
    trial = design * solar[:, None, :]
    gram = np.einsum("fnj,fnk,n->jk", trial.conj(), trial, weights, optimize=True).real
    rhs = np.einsum("fnj,fn,n->j", trial.conj(), y, weights, optimize=True).real
    lower = np.linalg.cholesky(gram + 1e-8 * np.eye(len(rhs)))
    scale = nnls(lower.T, np.linalg.solve(lower, rhs))[0]
    power = gaussian_filter1d(abs(solar) ** 2, 7.0, axis=0)
    return np.maximum(power, 1e-10) * np.clip(scale, 0.03, 2.0) ** 2


def predict(design, spectra):
    return (design @ spectra[:, :, None])[:, :, 0]


def forward(data, r, solar, dv, edge, row, early):
    """Fit free rest profiles to earlier data and predict the entire later block."""
    freq = np.fft.rfftfreq(len(edge), dv)
    keep = (freq >= 1 / 450) & (freq <= 1 / 40)
    omega = 2 * np.pi * freq[keep]
    window = np.sin(np.clip((edge - 16.0) / 32.0, 0.0, 1.0) * np.pi / 2) ** 2

    def transform(flux):
        return np.fft.rfft(flux * window, axis=-1, norm="ortho")[..., keep]

    y = transform(data.y).T
    width = 0.0 if np.isnan(r.vbroad) else 0.5 * r.vbroad
    split = np.arange(len(data.t)) < early
    if data.visit[early] == data.visit[early - 1]:
        raise ValueError("Block boundary splits a visit")
    far = ~split & (abs(data.x) > 0.52)
    q, kp, km, wp, wm = (float(row[s]) for s in ("b", "kp", "km", "wp", "wm"))
    mid = -(1 + q) * data.u
    paths = dict(
        A=np.zeros_like(data.u), B=mid - km * data.x, C=mid + kp * data.x, S=-data.u
    )
    widths = dict(A=width, B=wm, C=wp, S=width)
    losses = {}
    for lab in ("A", "AB", "AC", "BC", "SBC", "BCzero", "ABC"):
        stars = lab.removesuffix("zero")
        vel = np.column_stack([paths[k] for k in stars])
        if lab == "BCzero":
            vel += q * data.u[:, None]
        design = np.exp(-1j * omega[:, None, None] * vel[None, :, :])
        reference = np.column_stack([transform(solar(widths[k])) for k in stars])
        train = (y[:, split], design[:, split], data.w[split])
        fitted = rest_fit(*train, prior(*train, reference))
        losses[lab] = 2 * data.w * np.sum(abs(y - predict(design, fitted)) ** 2, axis=0)
    for label, loss in losses.items():
        if label == "ABC":
            continue
        gain = loss - losses["ABC"]
        yield dict(
            tic=r.tic,
            comparison=label,
            early=int(early),
            later=int(sum(~split)),
            separated=int(sum(far)),
            later_gain=gain[~split].sum(),
            separated_gain=gain[far].sum(),
        )


def compare(data, r, tracks, solar, dv, edge):
    weight = data.w
    basis = np.column_stack([data.u / r.K, data.x])
    freq = np.fft.rfftfreq(len(edge), dv)
    keep = (freq >= 1 / 450) & (freq <= 1 / 40)
    omega = 2 * np.pi * freq[keep]
    window = np.sin(np.clip((edge - 16.0) / 32.0, 0.0, 1.0) * np.pi / 2) ** 2

    def transform(flux):
        return np.fft.rfft(flux * window, axis=-1, norm="ortho")[..., keep]

    def design(velocity):
        return np.exp(-1j * omega[:, None, None] * velocity[None, :, :])

    def flexible(start, train, power):
        # Both orbital basis coefficients can vary independently for each spectrum.
        wt, yt = weight[train], y[:, train]
        units = basis[train]

        def objective(coef):
            vel = units @ coef.reshape(-1, 2).T - data.u[train, None]
            mat = design(vel)
            fit = rest_fit(yt, mat, wt, power)
            residual = yt - predict(mat, fit)
            loss = np.sum(wt * abs(residual) ** 2) + np.sum(abs(fit) ** 2 / power)
            delta = (
                (residual.conj() * omega[:, None])[:, :, None] * mat * fit[:, None, :]
            )
            gradient = -2 * delta.imag.sum(axis=0) * wt[:, None]
            return loss, (gradient.T @ units).ravel()

        fit = minimize(
            objective,
            start.ravel(),
            jac=True,
            method="L-BFGS-B",
            bounds=[(-125, 125), (-245, 245)] * len(start),
            options=dict(ftol=1e-10, gtol=0.0005, maxiter=120),
        )
        if not fit.success:
            raise RuntimeError(fit.message)
        return design(basis @ fit.x.reshape(-1, 2).T - data.u[:, None])

    y = transform(data.y).T
    width = 0.0 if np.isnan(r.vbroad) else 0.5 * r.vbroad
    tracks["A"] = (np.zeros_like(data.u), width, r.K, 0.0)
    tracks["S"] = (-data.u, width, 0.0, 0.0)
    raw = {}
    for family, labels in (
        ("fixed", ["A", "AB", "AC", "BC", "SBC", "BCzero", "ABC"]),
        ("flexible", ["AB", "AC", "BC", "ABC"]),
    ):
        losses = {}
        for label in labels:
            stars = label.removesuffix("zero")
            velocity = np.column_stack([tracks[s][0] for s in stars])
            start = np.array([tracks[s][2:] for s in stars])
            if label == "BCzero":
                velocity -= basis[:, 0, None] * start[None, :, 0]
            standard = np.column_stack([transform(solar(tracks[s][1])) for s in stars])
            base = design(velocity)
            if family == "fixed" and label == "ABC":
                profile_design, profile_solar = base, standard
            scores = np.empty(len(weight))
            for fold in range(5):
                test = data.visit % 5 == fold
                train = ~test
                power = prior(y[:, train], base[:, train], weight[train], standard)
                mat = base if family == "fixed" else flexible(start, train, power)
                spectrum = rest_fit(y[:, train], mat[:, train], weight[train], power)
                diff = y[:, test] - predict(mat[:, test], spectrum)
                scores[test] = 2 * weight[test] * np.sum(abs(diff) ** 2, axis=0)
            losses[label] = scores
        raw[family] = losses

    comparisons = []
    for family, scores in raw.items():
        for label, score in scores.items():
            if label == "ABC":
                continue
            gain = np.bincount(data.visit, weights=score - scores["ABC"])
            comparisons.append(
                dict(
                    tic=r.tic,
                    family=family,
                    alternative=label,
                    gain=gain.sum(),
                    visit_scatter=gain.std(ddof=1) * np.sqrt(len(gain)),
                    improved_visits=int(sum(gain > 0)),
                    visits=len(gain),
                    min_omitting_one=gain.sum() - gain.max(),
                )
            )

    # Check A on the fixed three-track solution, keeping the other velocities in place.
    power = prior(y, profile_design, weight, profile_solar)
    fit = rest_fit(y, profile_design, weight, power)
    speeds = np.arange(-100.0, 101.0, 2.0)
    corr = np.exp(1j * omega[:, None] * speeds) * transform(solar(0.0)).conj()[:, None]
    peaks = speeds[np.argmax((fit.T @ corr).real, axis=1)]

    def profile(amplitude, use):
        mat = profile_design[:, use].copy()
        mat[:, :, 0] = np.exp(
            -1j * omega[:, None] * basis[None, use, 0] * (amplitude - r.K)
        )
        spectra = rest_fit(y[:, use], mat, weight[use], power)
        diff = y[:, use] - predict(mat, spectra)
        return 2 * (
            np.sum(weight[use] * abs(diff) ** 2) + np.sum(abs(spectra) ** 2 / power)
        )

    all_rows = np.ones(len(weight), bool)
    grid = np.linspace(-r.K, 2 * r.K, 49)
    peak = grid[np.argmin([profile(a, all_rows) for a in grid])]

    def best(use):
        return minimize_scalar(
            profile,
            bounds=(peak - 0.5 * r.K, peak + 0.5 * r.K),
            method="bounded",
            args=(use,),
            options=dict(xatol=0.03),
        ).x

    deleted = [best(data.visit != v) for v in np.unique(data.visit)]
    summary = dict(
        tic=r.tic,
        K_input=r.K,
        K_fit=best(all_rows),
        K_jackknife=np.std(deleted) * np.sqrt(len(deleted) - 1),
        center_A=peaks[0],
        center_B=peaks[1],
        center_C=peaks[2],
    )
    return comparisons, summary

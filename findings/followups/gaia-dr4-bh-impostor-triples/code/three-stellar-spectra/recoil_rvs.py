"""Fit three moving spectra at the geometry inferred from eclipse times."""

from types import SimpleNamespace
import numpy as np
from scipy.ndimage import gaussian_filter1d
from scipy.optimize import minimize
from recoil_clock import C, PERIOD, SECONDS, orbit

LINEAR = 846 + 0.025 * np.arange(961)
WAVE = np.exp(np.linspace(np.log(846), np.log(870), 961))
V = C * np.log(WAVE / 858)
DV = (V[-1] - V[0]) / (len(V) - 1)
EDGE = np.minimum(np.arange(len(V)), np.arange(len(V))[::-1])
CALCIUM = np.min(
    abs(C * np.log(WAVE[:, None] / np.array([850.035, 854.444, 866.452]))), axis=1
)
GAMMA = -43.93542079400584


def highpass(flux, v):
    y = np.array([1 - np.interp(WAVE * np.exp(v / C), LINEAR, row) for row in flux])
    return y - gaussian_filter1d(y, 170.0 / DV, axis=-1, mode="reflect")


def prepare(data, reference, aux, clock):
    data.y = highpass(data.flux, GAMMA)
    data.solar = np.median(highpass(reference.flux, 11.6), axis=0)
    data.g, _, offset = orbit(data.t, clock)
    phase = ((data.t - 2707.281641321092) / PERIOD - 0.72547644) % 1
    data.phase = 2 * np.pi * phase
    data.corrected = data.phase - 2 * np.pi * offset / (SECONDS * PERIOD)
    data.H = clock["H"]
    data.mass_factor = 1.036149e-7 * clock["period"] * (1 - clock["e"] ** 2) ** 1.5
    data.aux = aux
    return data


class Triple:
    """The first six parameters specify two velocity zero points and four orbital amplitudes."""

    def __init__(self, data, mode="main"):
        self.d = data
        self.mode = mode
        self.w0 = data.w.copy()
        self.w = self.w0
        self.n = len(data.t)
        self.initial = np.array(
            [
                0.0,
                3.0,
                21.0,
                10.0,
                92.0,
                90.0,
                80.0,
                0.40,
                0.40,
                210.0,
                0.28,
                0.25,
                195.0,
                0.32,
                0.25,
            ]
        )
        self.scale = np.array(
            [15.0, 15.0, 12.0, 12.0, 20.0, 20.0] + [400.0, 0.3, 0.3] * 3
        )
        self.bounds = np.array(
            [
                [-35.0, 35.0],
                [-35.0, 35.0],
                [0.0, 60.0],
                [-40.0, 60.0],
                [45.0, 150.0],
                [45.0, 150.0],
            ]
            + [[0.0, 3600.0], [0.0, 1.4], [0.0, 1.4]] * 3
        )
        self.setup_velocities()
        self.setup_spectra()

    def setup_velocities(self):
        d, mode = self.d, self.mode
        phase = d.phase if mode == "linear_clock" else d.corrected
        x, g = np.sin(phase), d.g
        self.eclipse = np.ones((self.n, 3))
        if mode not in ("no_dimming", "outside"):
            # Correct the hidden component and renormalize by the remaining total flux.
            primary = np.cos(phase) > 0
            self.eclipse[np.arange(self.n), np.where(primary, 1, 2)] -= d.aux.dip / 0.30
            self.eclipse /= 1 - d.aux.dip[:, None]
        if mode == "outside":
            self.w0[(d.aux.dip > 0) | (abs(x) < 0.28)] = 0.0
        if mode == "separated":
            # Post-fit cut on distance from A in km/s, using rounded full-sample amplitudes.
            close = (abs(-31.87 * g - 94.85 * x) < 42) | (
                abs(-31.87 * g + 90.4 * x) < 42
            )
            self.w0[close] = 0.0
        if mode == "quadrature":
            self.w0[abs(x) < 0.70] = 0.0

        # D maps parameters to the three epoch velocities in the adopted systemic frame.
        D = np.zeros((self.n, 3, 15))
        D[:, 0, 0] = 1.0
        D[:, 1:, 1] = 1.0
        D[:, 0, 2] = g
        D[:, 1:, 3] = -g[:, None]
        D[:, 1, 4], D[:, 2, 5] = -x, x
        if mode == "common_center":
            D[:, 1:, 0], D[:, 1:, 1] = 1.0, 0.0
            self.bounds[1] = 0.0
        if mode == "split_response":
            # Opposite differences in center and long amplitude for B and C.
            extra = np.zeros((self.n, 3, 2))
            extra[:, 1, 0], extra[:, 2, 0] = 1.0, -1.0
            extra[:, 1, 1], extra[:, 2, 1] = -g, g
            D = np.concatenate([D, extra], axis=2)
            self.extend([20.0, 30.0])
        if mode in ("scan", "scan_motion"):
            angle = np.deg2rad(d.aux.angle_deg)
            shape = np.c_[np.sin(angle), np.cos(angle)]
            if mode == "scan_motion":
                shape = np.c_[
                    shape,
                    shape * (d.t[:, None] - 2739.375) / 365.25,
                    d.aux.parallax_factor,
                ]
            usable = np.isfinite(shape).all(axis=1)
            self.w0[~usable] = 0.0
            shape[~usable] = 0.0
            n = shape.shape[1]
            extra = np.zeros((self.n, 3, 2 * n))
            extra[:, 0, :n] = shape
            extra[:, 1:, n:] = shape[:, None, :]
            D = np.concatenate([D, extra], axis=2)
            self.extend([55.0] * (2 * n))
        self.D = D

    def extend(self, limits):
        self.initial = np.r_[self.initial, np.zeros(len(limits))]
        self.scale = np.r_[self.scale, np.full(len(limits), 10.0)]
        self.bounds = np.r_[self.bounds, [[-b, b] for b in limits]]

    def setup_spectra(self):
        f = np.fft.rfftfreq(len(V), DV)
        lo, hi = (
            (1 / 200.0, 1 / 55.0)
            if self.mode == "narrow_band"
            else (1 / 450.0, 1 / 35.0)
        )
        include = (f >= lo) & (f <= hi)
        self.omega = 2 * np.pi * f[include]
        window = np.sin(np.clip((EDGE - 16.0) / 32.0, 0.0, 1.0) * np.pi / 2) ** 2
        window *= np.sin(np.clip((EDGE - 16.0) / 16.0, 0.0, 1.0) * np.pi / 2) ** 2
        if self.mode == "calcium":
            window *= CALCIUM <= 360.0
        if self.mode == "other_lines":
            window *= CALCIUM >= 400.0

        def transform(y):
            return np.fft.rfft(y * window, norm="ortho", axis=-1)[:, include]

        self.Y = transform(self.d.y)
        outer = np.clip((CALCIUM - 110.0) / 50.0, 0.0, 1.0)
        self.F = transform(np.array([self.d.solar * (1 - outer), self.d.solar * outer]))

    def residual(self, params):
        velocity = self.D @ params
        model = np.zeros_like(self.Y)
        terms = []
        for j in range(3):
            variance, ca, other = params[6 + 3 * j : 9 + 3 * j]
            factor = self.eclipse[:, j, None] * np.exp(
                -0.5 * variance * self.omega**2 - 1j * velocity[:, j, None] * self.omega
            )
            y = factor * (ca * self.F[0] + other * self.F[1])
            model += y
            terms.append((y, factor))
        error = model - self.Y
        if self.mode == "remove_stationary":
            error -= np.average(error, weights=self.w, axis=0)
        return error, terms

    def objective(self, scaled):
        error, terms = self.residual(scaled * self.scale)
        loss = 2 * np.sum(self.w[:, None] * abs(error) ** 2)
        G = 4 * self.w[:, None] * error.conj()
        grad = np.zeros_like(scaled)
        for j, (component, factor) in enumerate(terms):
            z = G * component
            dv = np.imag(z @ self.omega.astype(complex))
            grad += dv @ self.D[:, j, :]
            grad[6 + 3 * j] = -0.5 * (z.real.sum(axis=0) @ (self.omega**2))
            grad[7 + 3 * j : 9 + 3 * j] = np.real(self.F @ (G * factor).sum(axis=0))
        return loss, grad * self.scale

    def check_gradient(self):
        z = self.initial / self.scale
        grad = self.objective(z)[1]
        fd = [
            (self.objective(z + u)[0] - self.objective(z - u)[0]) / 2e-5
            for u in np.eye(len(z)) * 1e-5
        ]
        np.testing.assert_allclose(grad, fd, rtol=2e-5, atol=0.0002)

    def fit(self, start=None, omit=None, H=None, K=None):
        self.w = self.w0.copy()
        if omit is not None:
            self.w[omit] = 0.0
        bounds = self.bounds.copy()
        if K is not None:
            bounds[2] = K
        if H is not None:
            bounds[3] = H
            if self.mode == "split_response":
                bounds[16] = 0.0
        init = self.initial if start is None else start
        result = minimize(
            self.objective,
            init / self.scale,
            method="L-BFGS-B",
            jac=True,
            bounds=bounds / self.scale[:, None],
            options=dict(ftol=5e-12, gtol=0.0002, maxiter=180),
        )
        if not result.success:
            raise RuntimeError(result.message)
        z = result.x * self.scale
        a, b, k, h, kb, kc = z[:6]
        delta = z[16] if self.mode == "split_response" else 0.0
        v = dict(
            K=k,
            H=h,
            H_B=h + delta,
            H_C=h - delta,
            B=kb,
            C=kc,
            gamma_diff=0.0 if self.mode == "common_center" else b - a,
        )
        v["pair_inner"] = 1.036149e-7 * PERIOD * (kb + kc) ** 3
        v["pair_outer"] = self.d.mass_factor * (k + h) ** 2 * k
        v["wide_star"] = self.d.mass_factor * (k + h) ** 2 * h
        scores = 2 * self.w0 * np.sum(abs(self.residual(z)[0]) ** 2, axis=1)
        return SimpleNamespace(loss=result.fun, x=z, v=v, scores=scores)


def assess(d):
    fits, deleted, epochs = [], [], []
    for mode in (
        "main",
        "split_response",
        "outside",
        "separated",
        "quadrature",
        "common_center",
        "no_dimming",
        "linear_clock",
        "calcium",
        "other_lines",
        "narrow_band",
        "remove_stationary",
        "scan",
        "scan_motion",
    ):
        x = Triple(d, mode)
        x.check_gradient()
        fit = x.fit()
        no_A = x.fit(fit.x, K=0.0)
        no_H = x.fit(fit.x, H=0.0)
        expected = x.fit(fit.x, H=d.H)
        row = dict(
            model=mode,
            n=sum(x.w0 > 0),
            **fit.v,
            loss=fit.loss,
            cost_no_K=no_A.loss - fit.loss,
            cost_no_H=no_H.loss - fit.loss,
            cost_expected=expected.loss - fit.loss
        )
        visits = np.unique(d.visit[x.w0 > 0])
        if mode in (
            "main",
            "split_response",
            "outside",
            "separated",
            "quadrature",
            "scan",
            "scan_motion",
        ):
            jack = [dict(visit=j, **x.fit(fit.x, omit=d.visit == j).v) for j in visits]
            for key in fit.v:
                row["se_" + key] = np.std([v[key] for v in jack]) * np.sqrt(
                    len(visits) - 1
                )
        fits.append(row)
        if mode == "main":
            deleted = jack
            speeds = x.D @ fit.x + GAMMA
            for i, tid in enumerate(d.ids):
                epochs.append(
                    dict(
                        transit_id=tid,
                        visit=d.visit[i],
                        time_tcb=d.t[i],
                        phase=d.corrected[i] / (2 * np.pi) % 1,
                        g=d.g[i],
                        model_A=speeds[i, 0],
                        model_B=speeds[i, 1],
                        model_C=speeds[i, 2],
                    )
                )
    return dict(fits=fits, deleted=deleted, spectra=epochs)


def cross_validate(d):
    rows = []
    splits = [
        ("interleaved", d.visit % 5),
        ("chronological", np.floor(d.visit * 5 / (1 + d.visit.max()))),
        ("halves", d.visit > np.median(d.visit)),
    ]
    for label, assignment in splits:
        for j in np.unique(assignment):
            test = assignment == j
            row = dict(split=label, fold=int(j), n=sum(test))
            for model, h, k in [
                ("free", None, None),
                ("expected", d.H, None),
                ("common", d.H, None),
                ("no_pair_motion", 0.0, None),
                ("no_wide_motion", None, 0.0),
            ]:
                x = Triple(d, "common_center" if model == "common" else "main")
                fitted = x.fit(omit=test, H=h, K=k)
                row[model] = fitted.scores[test].sum()
            row["gain"] = row["no_pair_motion"] - row["expected"]
            rows.append(row)
    return rows


def timing_sensitivity(data, estimates):
    """Propagate each photometric orbit separately, including whole-season deletions."""
    from copy import copy

    rows = []
    for q in estimates:
        d = copy(data)
        d.g, _, offset = orbit(d.t, q)
        d.corrected = d.phase - 2 * np.pi * offset / (SECONDS * PERIOD)
        d.H = q["H"]
        d.mass_factor = 1.036149e-7 * q["period"] * (1 - q["e"] ** 2) ** 1.5
        model = Triple(d)
        fit = model.fit()
        no_H = model.fit(fit.x, H=0.0)
        predicted = model.fit(fit.x, H=q["H"])
        rows.append(
            dict(
                method=q["method"],
                period=q["period"],
                timing_H=q["H"],
                K=fit.v["K"],
                H=fit.v["H"],
                gamma_diff=fit.v["gamma_diff"],
                pair_inner=fit.v["pair_inner"],
                pair_outer=fit.v["pair_outer"],
                loss=fit.loss,
                cost_no_H=no_H.loss - fit.loss,
                cost_expected=predicted.loss - fit.loss,
            )
        )
    return rows

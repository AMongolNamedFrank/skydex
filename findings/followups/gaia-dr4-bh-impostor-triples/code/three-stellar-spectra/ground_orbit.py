"""Post-selection diagnostic. Fit the sky-survey timings alone, without holding the orbital elements fixed."""

import numpy as np
import pandas as pd
from pathlib import Path
from scipy.optimize import least_squares
from ground import Model, prepare, HERE
from ground_predict import predict


# Survey time zero points and slope are fitted. The model's orbital
# elements supply no prior, only local optimization starting positions.
def estimate(d, alt=False, start=None, fixed=None, curvature=False, slack=False):
    m = Model(85, d, alt)
    t = m.d.epoch.to_numpy()
    j = m.j
    w = (t - 4400.0) / 1.0e3
    if start is None:
        start = pd.read_csv(HERE / "ground_parameters.csv").iloc[1, 1:].to_numpy()
    p0 = np.r_[start, 0.0, 0.0]
    if fixed is not None:
        p0[0] = fixed
    scales = np.array([250.0, 0.12, 180.0, 24.0, 2.0, 400.0, 180.0, 250.0, 0.035, 90.0])
    sel = np.array(
        ([0] if fixed is None else [])
        + [1, 2, 3, 4, 5]
        + ([6] if len(set(j)) > 1 else [])
        + [7]
        + ([8] if slack else [])
        + ([9] if curvature else [])
    )
    n = m.cols
    ini = np.r_[np.zeros(n), np.full(n, 0.216), p0[sel]]
    lo = np.r_[
        np.full(n, -0.2),
        np.full(n, 0.01),
        np.array(
            [
                1500.0,
                0.001,
                1700.0,
                -180.0,
                0.4,
                -6500.0,
                -2800.0,
                -2600.0,
                -0.18,
                -750.0,
            ]
        )[sel],
    ]
    hi = np.r_[
        np.full(n, 0.2),
        np.full(n, 0.5),
        np.array(
            [6000.0, 0.91, 3500.0, 260.0, 40.0, 6500.0, 2800.0, 2600.0, 0.18, 750.0]
        )[sel],
    ]

    def parameters(a):
        p = p0.copy()
        p[sel] = a[n * 2 :]
        return p

    def span(p):
        return (m.x - predict(t, j, p[:8]) - p[9] * w * w) / (1.0 + p[8])

    def fun(a, jac=False):
        p = parameters(a)
        u = span(p)
        shape = m.xy(u)
        dep = m.mask @ a[n : n * 2]
        if not jac:
            return (m.mask @ a[:n] - dep * shape - m.y) / m.s
        grad = -dep * m.xy(u, True) * np.sign(u)
        derivative = []
        for k in sel:
            delta = np.zeros(len(p))
            delta[k] = 1.0e-5 * scales[k]
            derivative.append(
                grad * (span(p + delta) - span(p - delta)) / (2 * delta[k])
            )
        return (
            np.column_stack([m.mask, -shape[:, None] * m.mask, *derivative])
            / m.s[:, None]
        )

    sol = least_squares(
        fun,
        ini,
        jac=lambda z: fun(z, True),
        x_scale=np.r_[np.full(2 * n, 0.03), scales[sel]],
        loss="soft_l1",
        f_scale=1.5,
        max_nfev=100,
        bounds=(lo, hi),
    )
    q = parameters(sol.x)
    a = sol.x
    J = fun(a, True)
    r = fun(a)
    u = 1.0 / np.sqrt(1.0 + (r / 1.5) ** 2)
    H = np.linalg.pinv(J.T @ (u[:, None] ** 3 * J))
    scores = (u * r)[:, None] * (J @ H)[:, n * 2 :]

    def err(bins):
        h = np.unique(bins, return_inverse=True)[1]
        sig = np.array([np.linalg.norm(np.bincount(h, weights=x)) for x in scores.T])
        z = np.zeros(10)
        z[sel] = sig
        return z

    uncertainty = np.maximum.reduce(
        [err(m.d[k]) for k in ["night", "year", "camera", "chunk"]]
    )
    names = [
        "period",
        "ecc",
        "periastron",
        "omega",
        "K",
        "zero",
        "phase",
        "slope",
        "width",
        "curve",
    ]
    return dict(
        loss=2 * sol.cost,
        n=len(t),
        success=sol.success,
        nfev=sol.nfev,
        **dict(zip(names, q)),
        **dict(zip(["err_" + k for k in names], uncertainty))
    )


def runs():
    a = prepare(85, "sub_ref")
    b = prepare(85, "default")
    for label, d in [("sub_ref", a), ("default", b)]:
        yield dict(test=label, **estimate(d))
        yield dict(test=label + "_width", **estimate(d, slack=True))
        yield dict(test=label + "_curve", **estimate(d, curvature=True))
        yield dict(test=label + "_shape", **estimate(d, alt=True))
        for j in [0, 1]:
            yield dict(test=label + "_eclipse" + str(j), **estimate(d[d.j == j]))
    for value in [
        2278.309,
        2750.0,
        3009.0,
        3100.0,
        3175.0,
        3225.0,
        3257.0,
        3287.381,
        3332.0,
        3400.0,
        3450.0,
        3500.0,
        3600.0,
        4000.0,
    ]:
        yield dict(test="fixed", **estimate(a, fixed=value))
    for k in sorted(a.year.unique()):
        yield dict(test="omit_" + str(k), **estimate(a[a.year != k]))


if __name__ == "__main__":
    import sys

    rows = []
    for q in runs():
        print(
            q["test"],
            q["success"],
            q["nfev"],
            *(
                round(q[k], 3)
                for k in [
                    "loss",
                    "period",
                    "err_period",
                    "ecc",
                    "periastron",
                    "omega",
                    "K",
                    "err_K",
                    "width",
                    "curve",
                ]
            ),
            flush=True
        )
        rows.append(q)
    out = pd.DataFrame(rows)
    if len(sys.argv) > 1:
        out.to_csv(sys.argv[1], index=False)

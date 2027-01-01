"""Empirical line separation in the Fourier domain. Units days and km/s."""

import argparse
import template_check as tc
from pathlib import Path
import numpy as np
from scipy.optimize import minimize
from scipy.interpolate import CubicSpline
from scipy.signal.windows import tukey
import pandas as pd

C = 299792.458
SID = 1868150077570725504
p0 = np.array(
    [
        3.053455,
        2.23206,
        53.27075,
        0.42062,
        73.41,
        86.70,
        25.89,
        49.56,
        -0.17157,
        0.17773,
    ]
)
sc = np.array([0.00010, 0.04, 0.05, 0.06, 3, 3, 3, 3, 0.04, 0.04])


def load(stage):
    from template_check import read

    d, f, e = read(SID, stage)
    time = d.obs_time_rv.to_numpy()
    assert np.all(np.diff(time) >= 0)
    good = (
        np.isfinite(f)
        & np.isfinite(e)
        & (e > 0)
        & (e < 3 * np.nanmedian(e, axis=1)[:, None])
        & (abs(f - 1) < 1)
    )
    w = 846 + 0.025 * np.arange(961)
    y = np.stack([np.interp(w, w[m], 1 - r[m]) for m, r in zip(good, f)])
    return time, y, np.nanmedian(e, axis=1), w


def vel(p, t):
    a, b, c, g, k, m, u, q, x, y = p
    ecc = np.hypot(x, y)
    omega = np.arctan2(y, x)
    M = 2 * np.pi * (t - 2400.0) / c + g - omega
    E = M.copy()
    for _ in range(7):
        E -= (E - ecc * np.sin(E) - M) / (1 - ecc * np.cos(E))
    cosnu = (np.cos(E) - ecc) / (1 - ecc * np.cos(E))
    sinnu = np.sqrt(1 - ecc**2) * np.sin(E) / (1 - ecc * np.cos(E))
    z = cosnu * np.cos(omega) - sinnu * np.sin(omega) + x
    v = np.cos(2 * np.pi * (t - 2400.0) / a + b)
    return np.column_stack([k * v - u * z, -m * v - u * z, q * z])


def fft(y, w, band="all"):
    intervals = {
        "all": [(846, 870)],
        "ca": [(848.1, 851.65), (852.65, 856.25), (864.7, 868.2)],
        "weak": [(846, 849.16), (850.88, 853.61), (855.35, 865.56), (867.4, 870.0)],
    }
    out = []
    om = []
    spline = CubicSpline(w, y, axis=1)
    for l, r in intervals[band]:
        n = int(round((r - l) / 0.025))
        L = C * np.log(r / l)
        m = np.fft.rfftfreq(n, L / n)
        sel = (m > 1 / 465) & (m < 1 / 41)
        lam = l * np.exp(np.arange(n) * L / (n * C))
        ys = spline(lam)
        ys = (ys - ys.mean(axis=1, keepdims=True)) * tukey(n, min(0.45, 360 / L))
        F = np.fft.rfft(ys, axis=1, norm="ortho")[:, sel]
        out.append(F.T)
        om.append(2 * np.pi * m[sel])
    return np.concatenate(om), np.concatenate(out)


def phases(v, om):
    return np.exp(-1j * om[:, None, None] * v[None, :, :])


def fit(v, om, Y, coef=None):
    D = phases(v, om)
    if coef is None:
        H = D.conj().transpose(0, 2, 1)
        coef = np.linalg.solve(H @ D + 0.00003 * np.eye(v.shape[1]), H @ Y[:, :, None])
    X = D * coef.transpose(0, 2, 1)
    R = X.sum(2) - Y
    loss = (abs(R) ** 2).sum(axis=0)
    dR = np.einsum("ij,ijk->jk", -2j * om[:, None] * R.conj(), X).real
    return loss, dR, coef


def physical(t, om, Y, init=p0):
    def cost(x):
        p = init + x * sc
        v = vel(p, t)
        loss, grad, _ = fit(v, om, Y)
        J = np.array([(vel(p + delta, t) - v) / 1e-5 for delta in np.diag(sc * 1e-5)])
        return loss.sum(), np.einsum("ijk,jk->i", J, grad)

    r = minimize(
        cost,
        np.zeros(10),
        jac=True,
        method="L-BFGS-B",
        bounds=[(-7, 7)] * 10,
        options={"ftol": 1e-12, "gtol": 1.0e-8},
    )
    return init + sc * r.x, r.fun, r.success


def free(v, om, Y):
    def cost(x):
        a, b, _ = fit(x.reshape(v.shape), om, Y)
        return a.sum(), b.ravel()

    r = minimize(
        cost,
        v.ravel(),
        jac=True,
        method="L-BFGS-B",
        options={"maxiter": 160, "ftol": 1.0e-9},
    )
    return r.fun, r.x.reshape(v.shape)


def biprof(v, om, Y, reps=2):
    # initializations for two stars at arbitrary velocities. Permit component switches.
    runs = []
    for seed in range(3 + reps):
        if seed < 3:
            W = v[:, [j for j in range(3) if j != seed]].copy()
        else:
            r = np.random.default_rng(seed)
            A = np.array([r.choice(3, 2, replace=False) for x in v])
            W = np.take_along_axis(v, A, axis=1)
        loss, W = free(W, om, Y)
        for _ in range(3):
            D = fit(W, om, Y)[2][:, :, 0]
            g = np.arange(-161, 162, 4)
            GG = np.exp(-1j * om[:, None] * g)
            a, b = (D[:, :, None] * GG[:, None, :]).transpose(1, 2, 0)
            ab = (a.conj() @ b.T).real
            AC = -(a.conj() @ Y).real
            BC = -(b.conj() @ Y).real
            cost = ab[:, :, None] + AC[:, None, :] + BC[None, :, :]
            x, y = np.unravel_index(cost.reshape(-1, len(W)).argmin(axis=0), ab.shape)
            l, V = free(np.column_stack([g[x], g[y]]).astype(float), om, Y)
            if l >= loss - 1e-7:
                break
            loss, W = l, V
        runs.append((loss, W))
    return min(runs, key=lambda z: z[0])


def twomatch(coef, om, Y):
    g = np.arange(-200.0, 201.0, 3)
    T = coef[:, :, 0]
    Z = np.exp(-1j * om[:, None] * g[None, :])
    A, B = (T[:, :, None] * Z[:, None, :]).transpose(1, 2, 0)
    r = (
        (A.conj() @ B.T).real[:, :, None]
        - (A.conj() @ Y).real[:, None, :]
        - (B.conj() @ Y).real[None, :, :]
    )
    x, y = np.unravel_index(r.reshape(-1, r.shape[-1]).argmin(0), r.shape[:2])
    v = np.column_stack([g[x], g[y]])

    def loss(x):
        l, j, _ = fit(x.reshape(v.shape), om, Y, coef)
        return l.sum(), j.ravel()

    opt = minimize(loss, v.ravel(), jac=True, method="L-BFGS-B")
    V = opt.x.reshape(v.shape)
    return fit(V, om, Y, coef)[0], V


def bench(b, randomstarts=7):
    t, y, e, w = load("discover")
    om, Y = fft(y, w, b)
    t2, y2, e2, _ = load("confirm")
    _, Y2 = fft(y2, w, b)
    group = np.cumsum(np.r_[0, np.diff(t2) > 1.0])
    p, L, ok = physical(t, om, Y)
    print("fit", p, "success", ok)
    coeff = fit(vel(p, t), om, Y)[2]
    v = vel(p, t)
    u = vel(p, t2)
    train = fit(v, om, Y, coeff)[0]
    a = fit(u, om, Y2, coeff)[0]
    l0, v2 = biprof(v, om, Y, randomstarts)
    profiles = fit(v2, om, Y)[2]
    c, V = twomatch(profiles, om, Y2)
    out = pd.DataFrame(
        {"time": t2, "group": group, "pred3": a, "best2": c, "gain": c - a}
    )
    z = out.groupby("group").gain.sum()
    print(
        b,
        "train frozen",
        train.sum(),
        "train free2",
        l0,
        "test frozen3",
        a.sum(),
        "test free2",
        c.sum(),
        "delta",
        sum(z),
        "groups+",
        sum(z > 0),
        "of",
        len(z),
        "drop one",
        min(z.sum() - z),
        "exp",
        sum(c > a),
        flush=True,
    )
    if b != "ca":
        ref = pd.read_csv(tc.HERE / ("cv_" + b + ".csv"))
        print(
            "Largest absolute loss change from saved reference",
            np.max(abs((ref - out).to_numpy())),
        )
    # Stress test. Let the two-star model learn the line shapes from later spectra.
    loss2, W = biprof(u, om, Y2, 5)
    print(
        "If two shapes are refitted on later data",
        loss2,
        "and three shapes refitted",
        fit(u, om, Y2)[0].sum(),
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--spectra", type=Path, required=True)
    tc.RAW = parser.parse_args().spectra
    for band in ["all", "ca", "weak"]:
        bench(band)

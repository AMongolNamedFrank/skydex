"""Fit three moving photospheres using the time split of the original search."""

from pathlib import Path
import json
from functools import lru_cache
import numpy as np
import pandas as pd
from scipy.interpolate import CubicSpline
from scipy.ndimage import gaussian_filter1d
from scipy.optimize import least_squares
from archive import HERE

C = 299792.458
lam = np.array([850.035, 854.444, 866.452])
w = 846 + 0.025 * np.arange(961)
early = json.loads((HERE / "solution.json").read_text())
z = np.array(early["z"])
names = early["names"]


def filt(y):
    return y - gaussian_filter1d(y, 7.0, axis=-1)


def template(d):
    y = 1 - np.nanmedian(d["f"], axis=0).astype(float)
    v0 = []
    for l in lam:
        v = C * np.log(w / l)
        m = abs(v - 12.0) < 105.0
        x = v[m]

        def obj(p):
            return (
                p[0]
                + p[1] * x
                + p[2] * np.exp(-0.5 * ((x - p[3]) / p[4]) ** 2)
                + p[5] * np.exp(-0.5 * ((x - p[3]) / p[6]) ** 2)
            ) - y[m]

        z = least_squares(obj, [0.03, 0.0, 0.45, 12.0, 15.0, 0.2, 55.0])
        v0.append(z.x[3])
    ok = np.isfinite(y)
    y = np.interp(w, w[ok], y[ok])
    return y, np.mean(v0)


def mask(reg):
    edge = (w > 846.6) & (w < 869.4)
    d = abs(C * np.log(w[None, :] / lam[:, None]))
    ca = d.min(0) < 251.0
    met = (d.min(0) > 285.0) & (abs(w - 862.3) > 0.27)
    if reg == "met":
        return edge & met
    if reg == "ca":
        return edge & ca
    if reg == "all":
        return edge & (met | ca)
    if reg in [0, 1, 2]:
        return edge & (d[reg] < 251.0)
    raise KeyError(reg)


def init():
    p = pd.Series(
        {
            "soft": 2.780893793599206,
            "cost": 9.796268774761671,
            "freq": 0.1637843926133478,
            "phi": 0.1312017900010107,
            "K": 64.2321801946868,
            "P": 6.105587864899549,
            "t0": 2571.240899930925,
        }
    )
    o = pd.Series(
        {
            "cost": 93.68241100469164,
            "g": 24.822633959446065,
            "KA": 20.224066416889716,
            "KBC": 10.090826186396477,
            "P": 1321.7207671046633,
            "tp": 1991.3714529552367,
            "ecc": 0.5819456166313475,
            "omega": 40.04191686061329,
        }
    )
    theta = ((2300.0 - p.t0) / p.P + p.phi - 0.25) % 1.0 * 2.0 * np.pi
    return np.array(
        [
            o.g,
            o.KA,
            o.KBC,
            p.P,
            theta,
            p.K,
            p.K / 0.96,
            0.0,
            0.0,
            o.P,
            o.tp,
            o.ecc,
            o.omega,
            0.515,
            0.27,
            0.215,
            0.2,
            0.3,
            0.3,
        ]
    )


def velocities(t, z, rotate=0.0):
    g, ka, kbc, pin, ph, kb, kc, h2, c2, P, tp, ec, omega = z[:13]
    M = 2 * np.pi * (t - (tp)) / P
    E = M.copy()
    for j in range(8):
        E -= (E - ec * np.sin(E) - M) / (1.0 - ec * np.cos(E))
    q = np.sqrt(1.0 - ec**2)
    nu = np.arctan2(q * np.sin(E), np.cos(E) - ec)
    omega = np.deg2rad(omega)
    h = np.cos(nu + omega) + ec * np.cos(omega)
    # z_BC positive away from observer, delay is in days. First order in v/c.
    delay = (
        -kbc
        * P
        * q
        / (2 * np.pi * C)
        * ((np.cos(E) - ec) * np.sin(omega) + q * np.sin(E) * np.cos(omega))
    )
    theta = 2 * np.pi * ((t - delay - 2300.0) / pin + rotate) + ph
    s = np.cos(theta) + h2 * np.cos(2.0 * theta) + c2 * np.sin(2.0 * theta)
    return np.column_stack([g + ka * h, g - kbc * h + kb * s, g - kbc * h - kc * s])


def inner_exact(t, z, rotate=0.0):
    g, ka, kbc, pin, ph, kb, kc, h, c, P, tp, ec, omega = z[:13]
    M = 2 * np.pi * (t - tp) / P
    E = M.copy()
    for j in range(10):
        E -= (E - ec * np.sin(E) - M) / (1.0 - ec * np.cos(E))
    q = np.sqrt(1.0 - ec**2)
    nu = np.arctan2(q * np.sin(E), np.cos(E) - ec)
    omega = np.deg2rad(omega)
    u = np.cos(nu + omega) + ec * np.cos(omega)
    delay = (
        -kbc
        * P
        * q
        / (2 * np.pi * C)
        * ((np.cos(E) - ec) * np.sin(omega) + q * np.sin(E) * np.cos(omega))
    )
    theta = 2 * np.pi * ((t - delay - 2300.0) / pin + rotate) + ph
    e = np.hypot(h, c)
    w0 = np.arctan2(c, h)
    m = theta - w0
    ea = m.copy()
    for j in range(6):
        ea -= (ea - e * np.sin(ea) - m) / (1.0 - e * np.cos(ea))
    ni = np.arctan2(np.sqrt(1.0 - e**2) * np.sin(ea), np.cos(ea) - e)
    s = np.cos(ni + w0) + e * np.cos(w0)
    return np.column_stack([g + ka * u, g - kbc * u + kb * s, g - kbc * u - kc * s])


X = C * np.log(w / w[0])


def setup(d):
    global T, vs, T0
    T0, vs = template(d)
    if abs(vs - early["vs"]) > 1e-5:
        raise ValueError("Check the 18 Sco wavelength scale")
    T = CubicSpline(
        X,
        np.stack([filt(T0), filt(gaussian_filter1d(T0, 10.0 / 8.75)) - filt(T0)], axis=1),
        extrapolate=False,
    )


def profile(v, b2, reg="all"):
    x = X[mask(reg)][None, None, :] - v[:, :, None] + vs
    t = T(x)
    return t[..., 0] + t[..., 1] * b2[None, :, None]


def dataprep(f, e, reg="all"):
    s = np.nanmedian(e, axis=1)
    q = (
        np.isfinite(f)
        & np.isfinite(e)
        & (e > 0)
        & (e < 3 * s[:, None])
        & (abs(f - 1.0) < np.maximum(1.0, s[:, None] * 6.0))
    )
    y = filt(np.stack([np.interp(w, w[b], 1 - a[b]) for a, b in zip(f, q)]))
    return y[:, mask(reg)], q[:, mask(reg)] / s[:, None]


def fitmodel(dt, start, velocities, reg="all", mode="free"):
    t, f, e = dt["t"], dt["f"].astype(float), dt["e"].astype(float)
    y, W = dataprep(f, e, reg)
    it = np.arange(len(start))
    if mode == "fixed":
        it = np.setdiff1d(it, [9, 10, 11, 12])
    if mode == "circle":
        it = np.setdiff1d(it, [7, 8])

    def extend(x):
        z = start.copy()
        z[it] = x
        return z

    def err(z):
        v = velocities(t, z)
        yhat = np.einsum("ijk,j->ik", profile(v, z[16:19], reg), z[13:16])
        return (yhat - y) * W

    def fun(x):
        return err(extend(x)).ravel()

    def jac(x):
        z = extend(x)
        vv = velocities(t, z)
        delta = 1.0e-7 * np.maximum(1.0, abs(z))
        dvdz = np.stack(
            [
                (velocities(t, z + dz) - vv) / delta[j]
                for j, dz in enumerate(np.diag(delta)[:13])
            ],
            axis=-1,
        )
        coord = X[mask(reg)][None, None, :] - vv[:, :, None] + vs
        u = T(coord)
        D = T(coord, 1)
        Jv = -(D[..., 0] + D[..., 1] * z[None, 16:19, None]) * z[None, 13:16, None]
        colV = np.einsum("ijk,ijl->ikl", Jv, dvdz)
        colA = (u[..., 0] + u[..., 1] * z[None, 16:19, None]).transpose((0, 2, 1))
        colB = (u[..., 1] * z[None, 13:16, None]).transpose((0, 2, 1))
        return (
            np.concatenate([colV, colA, colB], axis=2)[:, :, it] * W[:, :, None]
        ).reshape(-1, len(it))

    bounds = np.tile(np.array([[-np.inf, np.inf]]), (len(start), 1))
    bounds[16:] = [0.0, 1.4]
    bounds[9] = [800.0, 3000.0]
    bounds[11] = [0.0, 0.9]
    mat = least_squares(
        fun, start[it], jac=jac, bounds=bounds[it].T, x_scale="jac", max_nfev=35
    )
    z = extend(mat.x)
    blocks = np.cumsum(np.r_[0, np.diff(t) > 2.0])
    J = mat.jac
    B = np.linalg.pinv(J, rcond=1e-10)
    U = np.stack(
        [
            ((B * mat.fun[None, :]).reshape(len(it), len(t), -1)[:, blocks == j, :]).sum(
                axis=(1, 2)
            )
            for j in np.unique(blocks)
        ]
    )
    V = U.T @ U * len(U) / (len(U) - 1)
    cov = np.zeros((len(z), len(z)))
    cov[np.ix_(it, it)] = V
    print(
        reg,
        mode,
        "fit",
        mat.success,
        "n",
        len(t),
        "blocks",
        len(U),
        "rms",
        np.sqrt(np.mean(mat.fun**2)),
    )
    if not mat.success:
        raise RuntimeError("Model fit did not converge")
    return z, cov


def forecast(t, z, cov):
    v = velocities(t, z)
    delta = 1.0e-7 * np.maximum(1.0, abs(z))
    jac = np.stack(
        [(velocities(t, z + dz) - v) / delta[j] for j, dz in enumerate(np.diag(delta))],
        axis=-1,
    )
    se = np.sqrt(np.einsum("ijk,kl,ijl->ij", jac, cov, jac))
    return pd.DataFrame(
        dict(
            t=t,
            A=v[:, 0],
            B=v[:, 1],
            C=v[:, 2],
            sA=se[:, 0],
            sB=se[:, 1],
            sC=se[:, 2],
            sep=np.diff(np.sort(v, axis=1), axis=1).min(1),
        )
    )


def assess(a, z):
    # Gaia DR4 J2017.5 Julian year, TCB. t in JD-2455197.5.
    ref = 2451545.0 + 17.5 * 365.25 - 2455197.5
    td = (ref + a.t_periastron - z[10] + a.period / 2) % a.period - a.period / 2
    od = (a.arg_periastron - z[12] + 90.0) % 180.0 - 90.0
    dif = np.array([a.period - z[9], td, a.eccentricity - z[11], od])
    lim = [100.0, 60.0, 0.14, 20.0]
    print("long-period, Tperi[d], ecc, omega[deg mod 180] differences", dif)
    print("Astrometry agreement", np.all(abs(dif) <= lim))
    if not np.all(abs(dif) <= lim):
        raise ValueError("Orbital test failed")
    return dif

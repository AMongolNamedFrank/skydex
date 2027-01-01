"""HD 27562 prospective forecast, two time partitions. No orbit refitting."""

import numpy as np
import pandas as pd
from scipy.optimize import least_squares
from scipy.ndimage import gaussian_filter1d
from archive import HERE, TARGET, STANDARD
from scipy.ndimage import gaussian_filter1d as gs
from functools import lru_cache

w = 846 + 0.025 * np.arange(961)
C = 299792.458
lam = np.array([850.035, 854.444, 866.452])
g = np.arange(-98.0, 124.0, 3.0)
amp = np.array([0.46, 0.29, 0.23])


def mask(r):
    edge = (w > 846.6) & (w < 869.4)
    d = abs(C * np.log(w[None, :] / lam[:, None]))
    ca = d.min(0) < 251.0
    met = (d.min(0) > 285.0) & (abs(w - 862.3) > 0.27)
    return edge & {"met": met, "ca": ca, "all": met | ca}[r]


def filt(y):
    return y - gs(y, 7.0, axis=-1)


def model(v):
    y, v0 = template()
    return filt(np.interp(w[None, :] * np.exp((v0 - v[:, None]) / C), w, y))


@lru_cache(None)
def bank():
    return model(g)


def pred(t, angle):
    x = np.loadtxt(HERE / "orbit.csv", skiprows=1, delimiter=",")
    z = (t - 2200) * (2 * np.pi / x[0])
    h = x[1] * np.sin(z) + x[2] * np.cos(z)
    return np.array(
        [x[3] + h, x[3] - h / x[4], 18.0 - 73 * np.cos(np.deg2rad(angle - 291.0))]
    )


def free(d, q):
    X = bank()[:, q]
    G = X @ X.T
    o = X @ d[q]
    A, B, E = amp
    H = A * o[:, None, None] + B * o[None, :, None] + E * o[None, None, :]
    L = (
        (
            A**2 * G.diagonal()[:, None, None]
            + B**2 * G.diagonal()[None, :, None]
            + E**2 * G.diagonal()[None, None, :]
        )
        + 2 * A * B * G[:, :, None]
        + 2 * A * E * G[:, None, :]
        + 2 * B * E * G[None, :, :]
    )
    score = H / np.sqrt(L)
    return g[np.array(np.unravel_index(score.argmax(), score.shape))]


def data(f, e):
    s = np.nanmedian(e)
    q = (
        np.isfinite(f)
        & np.isfinite(e)
        & (e > 0)
        & (e < 3 * s)
        & (abs(f - 1.0) < max(1.0, s * 6))
    )
    z = np.interp(w, w[q], 1 - f[q])
    return filt(z) * q, q, s


def projections(d, q, s, z, r):
    M = mask(r) & q
    X = model(z)[:, M].T
    G = np.linalg.pinv(X.T @ X)
    b = G @ (X.T @ d[M])
    err = max(s, np.std(X @ b - d[M])) * np.sqrt(np.diag(G))
    return b, b / err


def run(a):
    out = []
    for t, tid, pa, f, e, db, ct in zip(
        *(a[z] for z in ["t", "tid", "pa", "f", "e", "db", "ct"])
    ):
        z = pred(t, pa)
        d, q, s = data(f, e)
        sep = min(np.diff(np.sort(z))) if np.isfinite(pa) else np.nan
        ok = q.sum() > 780 and not ct and sep >= 30
        row = {
            "tid": tid,
            "t": t,
            "pa": pa,
            "db": db,
            "ct": ct,
            "s": s,
            "n": q.sum(),
            "sep": sep,
            "eligible": ok,
        }
        for label, v in zip("abc", z):
            row[label] = v
        for r in ["all", "ca", "met"]:
            a1 = free(d, mask(r) & q)
            for label, v in zip("123", a1):
                row[r + label] = v
            if np.isfinite(pa):
                row[r + "err"] = max(abs(np.sort(z) - np.sort(a1)))
                b, e0 = projections(d, q, s, z, r)
                row[r + "min"] = b.min()
                row[r + "score"] = e0.min()
        if ok:
            row["pass"] = (
                row["allerr"] <= 12
                and row["allmin"] >= 0.09
                and row["cascore"] >= 3
                and row["metscore"] >= 3
            )
        out.append(row)
    return pd.DataFrame(out)


def gettheta(st):
    a = np.array(
        [
            (
                float(i)
                if i.strip().lower() not in ("", "nan", "none", "null", "--")
                else np.nan
            )
            for i in st.strip().strip("()[]").split(",")
        ]
    )
    if len(a) == 1 and not np.isfinite(a[0]):
        return np.nan
    assert len(a) == 10, st
    h = np.deg2rad(a[1:])
    h = h[np.isfinite(h)]
    if not len(h):
        return np.nan
    m = np.angle(np.mean(np.exp(1j * h)))
    assert np.max(abs(np.angle(np.exp(1j * (h - m))))) < np.pi / 180
    return m


def read(root, sid):
    p = root / ("target.csv" if sid == TARGET else "reference.csv")
    a = pd.read_csv(p)
    if not (a.source_id == sid).all() or not a.transit_id.is_unique:
        raise ValueError("Gaia source/transit mismatch")
    if sid == TARGET:
        b = pd.read_csv(
            root / "angles.csv",
            keep_default_na=False,
            usecols=["source_id", "transit_id", "scan_pos_angle"],
        )
        a = a.merge(
            b, on=["source_id", "transit_id"], how="left", validate="one_to_one"
        )
        a["pa"] = a.scan_pos_angle.fillna("").map(gettheta) * 180 / np.pi
    a = a.sort_values("obs_time_rv")

    def ar(x):
        z = np.stack(
            [
                np.fromstring(v[1:-1].replace("null", "nan"), sep=",", dtype="f")
                for v in x
            ]
        )
        if z.shape[1] != 961:
            raise ValueError("Check RVS wavelength sampling")
        return z

    return dict(
        t=a.obs_time_rv.values,
        tid=a.transit_id.values,
        f=ar(a.flux),
        e=ar(a.flux_error),
        db=a.deblended_ccds.values,
        ct=a.is_contaminated.values,
        pa=a.pa.values if sid == TARGET else np.zeros(len(a)),
    )


def parts(root):
    global ref
    ref = read(root, STANDARD)
    template.cache_clear()
    bank.cache_clear()
    a = read(root, TARGET)
    return [{k: v[m] for k, v in a.items()} for m in [a["t"] < 3000, a["t"] >= 3000]]


@lru_cache(None)
def template():
    f, e = ref["f"], ref["e"]
    ok = (np.isfinite(f) & np.isfinite(e) & (e > 0)).sum(1) > 780
    keep = ok & (ref["t"] < 3000) & (~ref["ct"]) & (ref["db"] == 0)
    y = 1 - np.nanmedian(f[keep], axis=0).astype(float)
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


def genfits(a):
    y, v0 = template()
    tm = [gaussian_filter1d(y, sv / 8.75) if sv else y for sv in [5, 4, 0]]

    def m(vx):
        return np.array(
            [filt(np.interp(w * np.exp((v0 - v) / C), w, l)) for l, v in zip(tm, vx)]
        )

    out = []
    for t, f, e, db, pa in zip(a["t"], a["f"], a["e"], a["db"], a["pa"]):
        d, q, s = data(f, e)
        M = mask("all") & q
        wv = 18.0 - 73 * np.cos((pa - 291) * np.pi / 180)
        vx = np.arange(-56, 102, 5.0)
        ym = [
            filt(np.interp(w[None, :] * np.exp((v0 - j[:, None]) / C), w, l))[:, M]
            for l, j in zip(tm, [vx, (21 * 1.9 - vx) / 0.9, np.full(len(vx), wv)])
        ]
        R = (np.array([0.47, 0.26, 0.23])[:, None, None] * np.stack(ym)).sum(0) - d[
            None, :
        ][:, M]
        hope = vx[((R * R).sum(1)).argmin()]

        def func(x):
            v, w23 = x[0], x[1]
            p = m(x[:3])[:, M]
            e = (x[3:] @ p - d[M]) / s
            return np.r_[
                e,
                (x[3:] - [0.47, 0.24, 0.22]) / [0.12, 0.10, 0.10],
                (x[2] - wv) / 7,
                ((v + 0.9 * w23) / 1.9 - 21) / 5,
            ]

        sol = least_squares(
            func,
            [hope, (21 * 1.9 - hope) / 0.9, wv, 0.47, 0.24, 0.22],
            bounds=([-100] * 3 + [0] * 3, [150] * 3 + [1.5] * 3),
        )
        z = sol.x
        sig = np.sqrt(np.diag(np.linalg.pinv(sol.jac.T @ sol.jac)))
        out.append([t, db, *z, wv, sol.cost, *sig[:3], (z[0] + 0.9 * z[1]) / 1.9, pa])
    return pd.DataFrame(
        out, columns="t db a b c x y z wc cost ea eb ec gamma pa".split()
    )

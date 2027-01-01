"""Reproduce the unsuccessful single-transit blind peak test. Supply the cache path and optionally --controls."""

import os, sys, hashlib
import numpy as np, pandas as pd
from pathlib import Path
from scipy.ndimage import gaussian_filter1d as gs
from scipy.signal import find_peaks
from scipy.interpolate import CubicSpline
from scipy.optimize import least_squares

C = 299792.458
lam = 846.0 + 0.025 * np.arange(961)
ca = np.array([850.035, 854.444, 866.452])
dv = C * np.log(lam[None, :] / ca[:, None])
d = np.abs(dv).min(0)
m = (d > 310) & (lam > 846.5) & (lam < 869.6) & (np.abs(lam - 862.3) > 0.32)
target = 1868150077570725504


def load(id, early=True):
    fn = Path(sys.argv[1])
    p = fn / (str(id) + ".csv.gz")
    s = pd.read_csv(p)
    assert s.transit_id.is_unique and (s.source_id == id).all()
    if early is not None:
        s = s[(s.obs_time_rv < 3000) == early]
    s = s[(s.deblended_ccds == 0) & (~s.is_contaminated)]

    def read(k):
        return np.stack(
            [np.fromstring(q[1:-1].replace("null", "nan"), sep=",") for q in s[k]]
        )

    Y = 1 - read("flux")
    E = read("flux_error")
    mask = np.isfinite(Y * E) & (E > 0)
    for i, a in enumerate(mask):
        if a.any():
            Y[i, ~a] = np.interp(lam[~a], lam[a], Y[i, a])
    ok = mask.sum(1) > 780
    print(
        id,
        early,
        str(hashlib.sha256(p.read_bytes()).hexdigest()),
        len(s),
        ok.sum(),
        flush=True,
    )
    return Y[ok], E[ok], s.obs_time_rv.values[ok], s.transit_id.values[ok], mask[ok]


def hp(y):
    return y - gs(y, 6.3, axis=-1)


base = load(4345775217221821312, None)
template = np.nanmedian(base[0], 0)
tpl = CubicSpline(lam, template)
vref = 11.46
vel = np.arange(-220.0, 222.0, 2.0)
models = hp(tpl(lam[None, :] * np.exp((vref - vel[:, None]) / C)))


def stat(y, e, ma):
    q = hp(y)
    s = np.nanmedian(e)
    grid = np.arange(-240, 241, 1)
    tracks = np.stack([CubicSpline(x, q)(grid) for x in dv])
    curve = gs(np.average(tracks, axis=0, weights=[0.8, 1, 1]), 5.0)
    ix, meta = find_peaks(curve, distance=34, prominence=0.001)
    ix = ix[(abs(grid[ix]) <= 210) & (curve[ix] > 0)]
    ix = ix[np.argsort(-curve[ix])]
    vv = grid[ix[:3]]
    if len(vv) < 3:
        return {}

    def sub(vv, k):
        A = hp(tpl(lam[None, :] * np.exp((vref - vv[:, None]) / C)))[:, k]
        beta = np.linalg.lstsq(A.T, q[k], rcond=None)[0]
        resid = q[k] - beta @ A
        err = np.sqrt(np.diag(np.linalg.inv(A @ A.T))) * max(s, np.std(resid))
        return beta, beta / err

    def search(k):
        qk = q[k]
        A = models[:, k]
        B = A @ qk / np.linalg.norm(A, axis=1)
        sel = find_peaks(B, distance=17)[0]
        sel = sel[np.argsort(-B[sel])[:3]]
        return (list(vel[sel]) + [999] * 3)[:3]

    k = ma & m
    b, z = sub(vv, k)
    c, cz = sub(vv, ma & (d < 250))
    mv = np.array(search(k))
    test = np.amin(abs(vv[:, None] - mv[None, :]), axis=1)
    a = tracks[:, ix[:3]]
    return dict(
        v1=vv[0],
        v2=vv[1],
        v3=vv[2],
        sep=np.diff(np.sort(vv)).min(),
        ca_3=a[:, 2].min() / s,
        ca_min=a.min() / s,
        w_z=z.min(),
        c_z=cz.min(),
        w_a=b.min(),
        c_a=c.min(),
        z3=z[2],
        dz=test.max(),
        m1=mv[0],
        m2=mv[1],
        m3=mv[2],
    )


def run(id, early, tag):
    Y, E, t, tid, M = load(id, early)
    rows = []
    for y, e, h, n, a in zip(Y, E, t, tid, M):
        rows.append(dict(t=h, tid=n, noise=np.nanmedian(e), **stat(y, e, a)))
    r = pd.DataFrame(rows).sort_values("t")

    return r


def gate(r):
    r = r.reindex(columns=["c_z", "c_a", "w_z", "dz", "sep"])
    c = r.c_z.ge(5.5) & r.c_a.gt(0.07)
    return len(r), sum(c), sum(c & r.w_z.ge(2.65) & r.dz.le(13)), r[c].w_z.median()


for k in ("early", "late"):
    print(k, gate(run(target, k == "early", k)))
if "--controls" not in sys.argv:
    sys.exit(0)
rng = np.random.default_rng(7452)
from functools import lru_cache


@lru_cache(None)
def prep(k):
    y = base[0][k]
    return CubicSpline(lam, y)


for third in [0, 0.08, 0.14, 0.21]:
    rows = []
    for j in range(500):
        u = rng.uniform(-50, 30)
        sep = rng.uniform(42, 109)
        v1, v2, v3 = u - sep, u + sep * rng.uniform(0.8, 1.2), u + rng.uniform(-35, 35)
        depth = rng.uniform(0.35, 0.68)
        y = np.zeros_like(lam)
        for v, c in zip(
            [v1, v2, v3], [depth * (1 - third), (1 - depth) * (1 - third), third]
        ):
            y += c * gs(
                prep(int(rng.integers(len(base[0]))))(lam * np.exp((vref - v) / C)),
                rng.uniform(0.24, 1.6),
            )
        sig = 0.016
        y += rng.normal(0, sig, len(lam))
        rows.append(
            dict(
                v1i=v1, v2i=v2, v3i=v3, **stat(y, np.full_like(y, sig), np.isfinite(y))
            )
        )
    r = pd.DataFrame(rows)

    print(third, gate(r), flush=True)

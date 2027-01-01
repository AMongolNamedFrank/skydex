"""Three-template spectroscopy on public Gaia DR4 epoch spectra.

Time is BJD(TCB) minus 2455197.5. Wavelengths are vacuum nm. Speeds are km/s.
Use replay.py for the fixed tests. Use verify.py for the independent method.
"""

from pathlib import Path
from functools import lru_cache
import numpy as np
import pandas as pd
from scipy.interpolate import CubicSpline
from scipy.ndimage import gaussian_filter1d
from scipy.optimize import least_squares, minimize

SPECTRA = Path("spectra")


def read(sid, stage="discover", path=None):
    if path is None:
        path = SPECTRA
    sid = int(sid)
    p = path / ("%d.csv.gz" % sid)
    if not p.exists():
        raise FileNotFoundError(p)
    d = pd.read_csv(p)
    assert (d.source_id == sid).all() and d.transit_id.is_unique
    d = d.sort_values("obs_time_rv")
    t = np.array(d.obs_time_rv)
    g = np.cumsum(np.r_[0, np.diff(t) > 1.0])
    n = int(g[-1]) + 1
    if stage == "discover":
        d = d[g < (n + 1) // 2]
    elif stage == "confirm":
        d = d[g >= (n + 1) // 2]
    elif stage == "benchmark":
        assert sid in [
            4345775217221821312,
            4618008180223988352,
            6243302076522733056,
            4755117967402573056,
            45788547559850496,
        ]
    else:
        raise ValueError(stage)
    if not len(d):
        return None

    def ary(x):
        return np.array(
            [np.fromstring(z[1:-1].replace("null", "nan"), sep=",") for z in x]
        )

    f = ary(d.flux)
    e = ary(d.flux_error)
    assert f.shape == e.shape and f.shape[1] == 961
    ok = np.isfinite(f) & np.isfinite(e) & (e > 0)
    good = (
        (ok.sum(axis=1) > 780)
        & (~d.is_contaminated.values.astype(bool))
        & (d.deblended_ccds.values == 0)
    )
    return (
        d[good].drop(columns=["flux", "flux_error"]).reset_index(drop=True),
        f[good],
        e[good],
    )


c = 299792.458
lam = np.array([850.035, 854.444, 866.452])
w = 846 + 0.025 * np.arange(961)
dv = c * np.log(w[-1] / w[0]) / 960.0
u = c * np.log(w / w[0])
y = np.arange(961) * dv
ww = w[0] * np.exp(y / c)


def hp(x, scale=7.0):
    return x - gaussian_filter1d(x, scale, axis=-1)


def shape(t, r):
    m = np.remainder((t - 2739.375 - r.t_periastron) / r.period, 1.0) * np.pi * 2.0
    e = 0 if not np.isfinite(r.eccentricity) else r.eccentricity
    om = np.radians(r.arg_periastron if np.isfinite(r.arg_periastron) else 0.0)
    E = m + e * np.sin(m)
    for k in range(10):
        E -= (E - e * np.sin(E) - m) / (1.0 - e * np.cos(E))
    nu = np.arctan2(np.sqrt(1.0 - e * e) * np.sin(E), np.cos(E) - e)
    return np.cos(nu + om) + e * np.cos(om)


@lru_cache(maxsize=1)
def templ():
    d, f, e = read(4345775217221821312, "benchmark")
    z = 1.0 - np.nanmedian(f, axis=0)
    mu = []
    for l in lam:
        v = c * np.log(w / l)
        k = abs(v - 12.0) < 105.0
        x = v[k]

        def obj(p):
            return (
                p[0]
                + p[1] * x
                + p[2] * np.exp(-0.5 * ((x - p[3]) / p[4]) ** 2)
                + p[5] * np.exp(-0.5 * ((x - p[3]) / p[6]) ** 2)
            ) - z[k]

        m = least_squares(obj, [0.03, 0.0, 0.45, 12.0, 15.0, 0.2, 55.0])
        mu.append(m.x[3])
    v0 = np.mean(mu)
    return np.interp(y + v0, u, z), v0


def mask(reg):
    q = (ww > 847.0) & (ww < 869.0)
    dist = np.min(abs(c * np.log(ww[:, None] / lam)), axis=1)
    if reg == "all":
        return q
    if reg == "metal":
        return q & (dist > 350.0)
    if reg == "ca":
        return q & (dist < 300.0)
    if reg == "m0":
        return q & (ww < 858) & (dist > 350)
    if reg == "m1":
        return q & (ww >= 858) & (dist > 350)
    return q & (abs(c * np.log(ww / lam[int(reg)])) < 320.0)


@lru_cache(maxsize=10)
def bank(sig, vlim=440.0, step=4.0):
    z, v0 = templ()
    if sig:
        z = gaussian_filter1d(z, sig / dv)
    v = np.arange(-vlim, vlim + 0.1, step)
    lib = CubicSpline(y, z)(np.clip(y[None, :] - v[:, None], 0, y[-1]))
    return v, hp(lib)


def prep(f, e):
    s = np.nanmedian(e, axis=1)
    ok = (
        np.isfinite(f)
        & np.isfinite(e)
        & (e > 0)
        & (e < 3.2 * s[:, None])
        & (abs(f - 1.0) < np.maximum(1.0, 6 * s[:, None]))
    )
    z = np.stack([np.interp(u, u[k], 1.0 - a[k]) for k, a in zip(ok, f)])
    return z, s, ok


def ccf(f, e, reg="all", sigs=(0.0, 12.0, 25.0, 42.0)):
    z, s, ok = prep(f, e)
    zz = np.stack([np.interp(y, u, a) for a in z])
    zz = hp(zz) * ok
    vals = []
    for sig in sigs:
        v, lib = bank(sig)
        L = lib * mask(reg)
        num = zz @ L.T
        den = ok.astype("d") @ (L**2).T
        sn = (num / np.sqrt(den)) / s[:, None]
        j = sn.argmax(1)
        ix = np.arange(len(j))
        k = j.clip(1, len(v) - 2)
        a = sn[ix, k - 1]
        b = sn[ix, k]
        d = sn[ix, k + 1]
        pos = v[k] + 0.5 * (v[1] - v[0]) * np.clip(
            (a - d) / np.minimum(-1e-10, a + d - 2 * b), -1.0, 1.0
        )
        vals.append(
            np.array([pos, sn[ix, j], num[ix, j] / den[ix, j], np.full(len(j), sig)]).T
        )
    st = np.array(vals)
    return st[st[:, :, 1].argmax(0), np.arange(len(z))]


def position(r, t):
    x = shape(t, r)
    return r.s + r.K * x


def phase(r, t):
    phase0 = r.derived_primary_ecl_phase
    if not np.isfinite(phase0):
        phase0 = r.geom_model_cosine_half_period_phase
    return np.remainder((t - r.reference_time) * r.frequency - phase0, 1.0)


def blocks(t):
    return np.cumsum(np.r_[0, np.diff(t) > 1.0])


def shift(data, offset):
    # Each row samples the vector at y_j - offset_i.
    return CubicSpline(y, data)(
        np.clip(y[None, :] - np.array(offset)[:, None], 0, y[-1])
    )


def broaden(sig):
    z = templ()[0]
    if sig > 0.0:
        z = gaussian_filter1d(z, sig / dv)
    return z


def binary_orbit(r, t, K2):
    return r.s - K2 * shape(t, r)


def skip_duplicate(t, dmax=0.01):
    return np.r_[True, np.diff(t) > dmax]


def prob_plus(signals):
    # Conditional block sign-flip stress test about a fitted null, not an unconditional FAP.
    observed = sum(signals)
    n = len(signals)
    if n <= 19:
        a = np.zeros(1)
        for v in signals:
            a = np.r_[a + v, a - v]
        return (a >= observed - 1e-8).mean()
    else:
        g = np.random.default_rng(20270101)
        a = g.choice((-1, 1), size=(100000, n)) @ signals
        return ((a >= observed - 1e-8).sum() + 1) / (len(a) + 1)


class Profiles:
    def __init__(self, r, d, reg="all", mode="nss", scale=7.0, strength=True, sub=None):
        meta, f, e = d
        t = meta.obs_time_rv.to_numpy()
        ix = skip_duplicate(t)
        if sub is not None:
            ix = ix & sub
        self.t = t = t[ix]
        self.r = r
        self.tid = meta.transit_id.to_numpy()[ix]
        f = f[ix]
        e = e[ix]
        self.g = blocks(t)
        self.proposed = va = position(r, t)
        if not np.all(np.isfinite(va)):
            raise ValueError("missing center")
        self.reg = reg
        self.scale = scale
        self.primary = h = ccf(f, e)
        v1 = va.copy()
        if mode == "ccf":
            v1 = np.where(abs(h[:, 0] - va) < 8.0, h[:, 0], va)
        self.v1 = v1
        z, s, ok = prep(f, e)
        Y = []
        B = []
        for l, o, v in zip(z, ok, v1):
            x = y + v
            Y.append(CubicSpline(u, l)(x.clip(0, u[-1])))
            B.append(np.interp(x, u, o.astype(float)) >= 0.998)
        Y = hp(np.array(Y), scale)
        B = np.array(B)
        W = np.minimum(1 / s**2, np.median(1 / s**2) * 4)

        def center(Y, b):
            return np.sum((W[:, None] * b) * Y, axis=0) / np.maximum(
                1e-10, np.sum(W[:, None] * b, axis=0)
            )

        res = Y - center(Y, B)
        B = B & (abs(res) < np.maximum(7 * s[:, None], 0.14))
        P = center(Y, B)
        chosen = (np.mean(B, axis=0) >= 0.65) & mask(reg)
        self.mask = chosen
        self.W = W
        self.B = B[:, chosen]
        self.s = s
        self.J = W[:, None] * self.B
        self.S = self.J.sum(axis=0).clip(min=1e-9)
        self.P = P
        # nuisance basis per spectrum: depth and first two derivatives of common primary
        pc = np.stack([P, np.gradient(P), np.gradient(np.gradient(P))], axis=1)[chosen]
        pc = pc if strength else pc[:, 1:]
        self.pc = np.linalg.qr(pc)[0]
        self.yy = Y[:, chosen]
        self.res = self.proj(self.yy)
        self.JR = self.res * self.J

    def proj(self, m):
        # Alternating projections handle sparse missing bins without changing source ID or dates.
        m = m.copy()
        for i in range(4):
            m *= self.B
            m -= np.sum(self.J * m, axis=0) / self.S
            m *= self.B
            m -= (m @ self.pc) @ self.pc.T
        return m * self.B

    def template(self, v2, sig):
        p = hp(shift(broaden(sig), v2 - self.v1), self.scale)[:, self.mask]
        return self.proj(p)

    def test(self, v2, sig):
        x = self.template(v2, sig)
        num = (self.JR * x).sum(axis=1)
        den = (self.J * x * x).sum(axis=1)
        return num, den

    def score(self, v2, sig):
        num, den = self.test(v2, sig)
        return num.sum() / np.sqrt(den.sum()), num.sum() / den.sum()

    def profile(self, V, sig, step=2.0, lim=430.0):
        # Fast approximate interpolation for scanning and wrong-clock comparisons.
        v, lib = bank(sig, lim, step)
        assert self.scale == 7.0
        L = lib[:, self.mask]
        L = L - L @ self.pc @ self.pc.T
        G = L @ L.T
        a = np.clip(
            np.rint(((V - self.v1[None, :]) - v[0]) / step).astype(int), 0, len(v) - 1
        )
        W = self.W
        num = (self.JR @ L.T)[np.arange(len(W))[None, :], a].sum(axis=1)
        y2 = G.diagonal()[a] @ W
        w = W / W.sum()
        sub = np.zeros(len(a))
        for i in range(len(w)):
            sub += W[i] * (G[a[:, i, None], a[:, : i + 1]] @ np.r_[2 * w[:i], w[i]])
        den = (y2 - sub).clip(min=1e-8)
        return num / np.sqrt(den), num / den


def trans(r, t, b, k1, k2, phi=0, gamma=0, spin=1):
    a = r.s - b * r.K * shape(t, r) + gamma
    x = np.sin(2 * np.pi * (phase(r, t) * spin + phi))
    return np.array([a + k1 * x, a - k2 * x])


def joint(p, ls):
    M = np.array([p.template(v, s) for v, s in ls]).reshape(len(ls), -1)
    G = (M * p.J.ravel()[None, :]) @ M.T
    num = M @ p.JR.ravel()
    inv = np.linalg.pinv(G)
    a = inv @ num
    z = a / np.sqrt(inv.diagonal())
    return num @ a, a, z


def show(p, b, k1, k2, s1, s2, phi=0, gamma=0):
    v = trans(p.r, p.t, b, k1, k2, phi, gamma)
    return joint(p, list(zip(v, [s1, s2])))


def best(p, x0=[0.70, 125.0, 140.0, 36.0, 36.0], fixed=False):
    lim = [(0.08, 2.4), (45, 200), (45, 200), (8, 73), (8, 73)]

    def f(z):
        return -show(p, *z)[0]

    res = minimize(
        f,
        x0,
        method="Nelder-Mead",
        bounds=lim[: len(x0)],
        options={"maxiter": 600, "xatol": 0.1},
    )
    return res.x, -res.fun


def full(r):
    a = read(r.sid, "discover")
    b = read(r.sid, "confirm")
    return (
        pd.concat([a[0], b[0]], ignore_index=True),
        np.vstack([a[1], b[1]]),
        np.vstack([a[2], b[2]]),
    )


# Each object is tested separately. The code used a single mutable array
# of five fixed numbers, set before a trial and held fixed within it.
PAR = [0.0] * 5


def data_one(p, config=PAR):
    b, k1, k2, s1, s2 = config
    v = trans(p.r, p.t, b, k1, k2)
    return np.stack([p.template(x, s) for x, s in zip(v, [s1, s2])])


def metrics(p, config=PAR):
    b, k1, k2, s1, s2 = config
    X = data_one(p, config)
    m = X.sum(0)
    num = (m * p.JR).sum(1)
    den = (m * m * p.J).sum(1)
    g = np.bincount(p.g, weights=num)
    ww = np.bincount(p.g, weights=den)
    c, a, z = show(p, *config)
    return dict(
        n=len(num),
        ng=len(g),
        nplus=sum(g > 0),
        score=num.sum() / np.sqrt(den.sum()),
        chi=c,
        a1=a[0],
        a2=a[1],
        z1=z[0],
        z2=z[1],
        leave=np.min((g.sum() - g) / np.sqrt((ww.sum() - ww).clip(min=1e-8))),
        sp=prob_plus(g),
    )


def trialscore(p, vv, s1=8.0, s2=8.0):
    # Table lookup of two equal-template-weight tracks. Approximate numerator + exact
    # weighted-mean subtraction denominator neglecting occasional masked pixels, common to null and real.
    v0, LL = bank(s1)
    v0, MM = bank(s2)
    L = np.vstack([LL, MM])[:, p.mask]
    L = L - L @ p.pc @ p.pc.T
    G = L @ L.T
    npts = len(p.t)
    a = np.clip(
        np.rint(((vv - p.v1[None, None, :]) - v0[0]) / (v0[1] - v0[0])).astype(int),
        0,
        len(v0) - 1,
    )
    a[:, 1] += len(v0)
    W = p.W
    num = (p.JR @ L.T)[np.arange(npts)[None, None, :], a].sum(axis=(1, 2))
    y2 = (G.diagonal()[a].sum(1) + 2 * G[a[:, 0, :], a[:, 1, :]]) @ W
    w = np.tile(W, 2)
    a = a.reshape((len(vv), -1))
    sub = np.zeros(len(vv))
    for i in range(len(w)):
        sub += (
            w[i] * (G[a[:, i, None], a[:, : i + 1]] @ np.r_[2 * w[:i], w[i]]) / W.sum()
        )
    den = (y2 - sub).clip(min=1e-8)
    return num / np.sqrt(den)


def nulltest(p, n=19999):
    r = p.r
    t = p.t
    rng = np.random.default_rng(int(r.nullseed))
    f = r.frequency * rng.uniform(0.55, 1.55, n * 2)
    f = f[abs(f - r.frequency) * np.ptp(t) > 1.5][:n]
    off = rng.uniform(0.0, 1.0, n)
    ph = (t[None, :] - r.reference_time) * f[:, None] + off[:, None]
    xx = np.sin(2 * np.pi * np.vstack([phase(r, t), ph]))
    v = r.s - PAR[0] * r.K * shape(t, r)
    vv = np.stack([v + PAR[1] * xx, v - PAR[2] * xx], axis=1)
    score = trialscore(p, vv, *PAR[3:])
    s0 = (abs(xx[0]) > 0.52).sum()
    sel = np.sum(abs(xx) > 0.52, axis=1) >= max(1, s0 - 1)
    return dict(
        wrong_far=np.mean(score[sel] >= score[0] - 1e-8),
        nfarclock=sel.sum(),
        nullp=np.mean(score >= score[0] - 1e-8),
        z0=score[0],
        zmax=np.max(score[1:]),
        zstd=np.std(score[1:]),
    )


def alt(p):
    r = p.r
    t = p.t
    # One additional star at one orbital phase sign, at a constant offset or sharing outer motion.
    q = np.arange(-1.0, 2.01, 0.2)
    k = np.arange(-230.0, 231.0, 5.0)
    s = np.sin(2 * np.pi * phase(r, t))
    b, K = np.meshgrid(q, k)
    b = b.ravel()
    K = K.ravel()
    v = r.s - b[:, None] * r.K * shape(t, r) + K[:, None] * s
    sta = r.s + np.arange(-230.0, 231.0, 5.0)[:, None] * np.ones((1, len(t)))
    v = np.vstack([v, sta])
    top = []
    for w in [0.0, 8.0, 12.0, 24.0, 34.0, 42.0, 58.0, 72.0]:
        zz, aa = p.profile(v, w)
        for i in np.argsort(zz)[-4:]:
            top.append((p.score(v[i], w)[0], w, i))
    z, sig, i = max(top)
    return dict(
        zsingle=z, widthsingle=sig, single_delta=metrics(p)["score"] ** 2 - z * z
    )


def multi(r, d):
    p = Profiles(r, d)
    out = metrics(p)
    out.update(alt(p))
    out.update(nulltest(p))
    for reg in ["metal", "ca", "0", "1", "2"]:
        pp = Profiles(r, d, reg)
        out.update(
            {
                reg + "_" + k: x
                for k, x in metrics(pp).items()
                if k in ["score", "z1", "z2"]
            }
        )
    out["ccf"] = metrics(Profiles(r, d, mode="ccf"))["score"]
    xx = np.abs(np.sin(2 * np.pi * phase(r, p.t)))
    out["far_n"] = np.sum(xx > 0.52)
    if not np.all(skip_duplicate(d[0].obs_time_rv.to_numpy())):
        xx = abs(np.sin(2 * np.pi * phase(r, d[0].obs_time_rv.to_numpy())))
    out["far_z"] = (
        metrics(Profiles(r, d, sub=xx > 0.52))["score"] if out["far_n"] >= 3 else np.nan
    )
    for q in [0.0, -1.0]:
        out["outer" + str(q)] = metrics(p, config=[q] + PAR[1:])["score"]
    xx = np.sin(2 * np.pi * phase(r, p.t))
    for g, s in [("left", -1), ("right", 1)]:
        out[g] = (xx * s > 0.52).sum()
    # Same inner model with zero drift but varying systemic offsets
    bias = np.arange(-125, 126, 2.5)
    for q in [0.0, PAR[0], -1.0]:
        fits = [show(p, q, *PAR[1:], gamma=z) for z in bias]
        g = np.array([v[0] if min(v[1]) > 0 else 0.0 for v in fits])
        out["freegamma_" + str(q)] = np.max(g)
        out["gmax_" + str(q)] = bias[np.argmax(g)]
    out["driftgain"] = out["chi"] - out["freegamma_0.0"]
    m, v = best(p, PAR)
    out.update(
        dict(
            bfit=m[0],
            k1fit=m[1],
            k2fit=m[2],
            w1fit=m[3],
            w2fit=m[4],
            mfit=1.036149e-7 * sum(m[1:3]) ** 3 / r.frequency,
        )
    )
    return out


def gates(h):
    cond = [
        (
            "coverage",
            h["n"] >= 7
            and h["ng"] >= 5
            and h["far_n"] >= 4
            and min(h["left"], h["right"]) >= 1,
        ),
        (
            "both",
            h["score"] >= 5.5
            and min(h["z1"], h["z2"]) >= 3
            and h["leave"] >= 3.5
            and h["sp"] <= 0.05,
        ),
        (
            "wrong",
            h["nullp"] <= 0.001 and h["wrong_far"] <= 0.003 and h["nfarclock"] >= 500,
        ),
        ("single", h["single_delta"] >= 10.0),
        (
            "bands",
            h["metal_score"] >= 1.8
            and min(h["metal_z1"], h["metal_z2"]) > 0
            and h["ca_score"] >= 3.0
            and min(h["ca_z1"], h["ca_z2"]) >= 1
            and sum(h[k + "_score"] > 0 for k in ["0", "1", "2"]) >= 2,
        ),
        ("primary", h["ccf"] >= 4.0 and h.get("far_z", 0.0) >= 3.0),
        ("match", max(abs(h["k1fit"] - PAR[1]), abs(h["k2fit"] - PAR[2])) <= 20),
    ]
    binding = [
        (
            "drift",
            h["driftgain"] >= 9
            and h["score"] > h["outer-1.0"]
            and h["bfit"] > 0.1
            and h["bfit"] < 1.6
            and abs(h["gmax_" + str(PAR[0])]) <= 10,
        )
    ]
    return [
        ",".join(k for k, v in x if not v) or "pass" for x in [cond, cond + binding]
    ]


def simul(r, d, n=70):
    p = Profiles(r, d)
    t = p.t
    meta, f, e = d
    ix = skip_duplicate(meta.obs_time_rv.to_numpy())
    meta = meta[ix].reset_index(drop=True)
    f = f[ix]
    e = e[ix]
    rng = np.random.default_rng(int(r.calseed))
    v1 = position(r, t)
    v = trans(r, t, *PAR[:3])
    a = broaden(5.0)
    b = broaden(PAR[3])
    h = broaden(PAR[4])
    out = []

    def spec(L, v):
        return CubicSpline(y, L)(np.clip(u[None, :] - v[:, None], 0, y[-1]))

    for i in range(n):
        eps = rng.normal(size=f.shape)
        eps = (
            eps + 0.15 * np.roll(eps, -1, axis=1) + 0.15 * np.roll(eps, 1, axis=1)
        ) / np.sqrt(1.045)
        eps = eps * p.s[:, None]
        drift = rng.normal(scale=0.9, size=len(t))
        prim = spec(a, v1 + drift) * (0.83 + 0.04 * rng.normal(size=(len(t), 1)))
        stat = np.interp(u - rng.uniform(-50.0, 50.0), y, a)
        B = spec(b, v[0] + rng.normal(scale=4, size=len(t)))
        C = spec(h, v[1] + rng.normal(scale=4, size=len(t)))
        off = rng.uniform(-15.0, 15.0)
        field = trans(r, t, 0.0, *PAR[1:3], gamma=off)
        bc = spec(b, field[0]) + spec(h, field[1])
        for name, extra in [
            ("single", 0.0),
            ("blend", 0.10 * stat),
            ("one_orbit", 0.17 * B),
            ("inner10", 0.10 * (B + C)),
            ("inner20", 0.20 * (B + C)),
            ("inner30", 0.30 * (B + C)),
            ("field17", 0.17 * bc),
        ]:
            pp = Profiles(r, (meta, 1.0 - prim - extra + eps, e))
            z = metrics(pp)
            z0 = (
                show(pp, 0.0, *PAR[1:], gamma=off)[0]
                if name == "field17"
                else show(pp, 0.0, *PAR[1:])[0]
            )
            out.append(
                [i, name, z["score"], z["z1"], z["z2"], z["leave"], z["chi"] - z0]
            )
    return pd.DataFrame(out, columns="trial type score z1 z2 leave driftgain".split())


def legacy_calibration(r, d, n=200):
    p = Profiles(r, d)
    t = p.t
    meta, f, e = d
    rng = np.random.default_rng(29677793)
    v1 = position(r, t)
    v = trans(r, t, *PAR[:3])
    a = broaden(5.0)
    b = broaden(9.0)
    h = broaden(9.0)
    out = []

    def spec(L, v):
        return CubicSpline(y, L)(np.clip(u[None, :] - v[:, None], 0, y[-1]))

    for i in range(n):
        eps = rng.normal(size=f.shape)
        eps = (
            eps + 0.15 * np.roll(eps, -1, axis=1) + 0.15 * np.roll(eps, 1, axis=1)
        ) / np.sqrt(1.045)
        eps = eps * p.s[:, None]
        drift = rng.normal(scale=0.9, size=len(t))
        prim = spec(a, v1 + drift) * (0.83 + 0.04 * rng.normal(size=(len(t), 1)))
        stat = np.interp(u - rng.uniform(-50.0, 50.0), y, a)
        B = spec(b, v[0] + rng.normal(scale=4, size=len(t)))
        C = spec(h, v[1] + rng.normal(scale=4, size=len(t)))
        off = rng.uniform(-15.0, 15.0)
        field = trans(r, t, 0.0, *PAR[1:3], gamma=off)
        bc = spec(b, field[0]) + spec(h, field[1])
        for name, extra in [
            ("single", 0.0),
            ("blend", 0.10 * stat),
            ("one_orbit", 0.17 * B),
            ("inner07", 0.07 * (B + C)),
            ("inner12", 0.12 * (B + C)),
            ("inner17", 0.17 * (B + C)),
            ("field17", 0.17 * bc),
        ]:
            pp = Profiles(r, (meta, 1.0 - prim - extra + eps, e))
            z = metrics(pp)
            z0 = (
                show(pp, 0.0, *PAR[1:], gamma=off)[0]
                if name == "field17"
                else show(pp, 0.0, *PAR[1:])[0]
            )
            out.append(
                [i, name, z["score"], z["z1"], z["z2"], z["leave"], z["chi"] - z0]
            )
    return pd.DataFrame(out, columns="trial type score z1 z2 leave driftgain".split())

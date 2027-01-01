"""Optical velocity profiles and the fixed two- versus three-template test."""

from pathlib import Path
import functools
from math import comb
from scipy.fft import rfftfreq
from scipy.optimize import minimize
import numpy as np
from scipy.ndimage import gaussian_filter1d as gs
from scipy.signal import find_peaks
from scipy.fft import rfft, irfft
from astropy.io import fits

C = 299792.458
cache = None
dv = 1.5
L = 2400
v = np.arange(-L // 2, L // 2) * dv
# each 3600 km/s strip is well-separated, with strong telluric bands and hydrogen lines avoided
bands = np.array(
    [
        4320,
        4380,
        4450,
        4520,
        4590,
        4660,
        4730,
        4910,
        4980,
        5050,
        5120,
        5200,
        5380,
        5460,
        5585,
        5670,
        5750,
        5985,
        6070,
        6150,
        6395,
        6620,
        6710,
    ]
)
waves = bands[:, None] * np.exp(dv * np.arange(L)[None, :] / C)
assert all((waves[1:, 0] - waves[:-1, -1]) > 1)


def fromfile(p, r=None):
    with fits.open(p, memmap=False) as t:
        h = t[0].header
        if r is not None:
            assert (
                h["SPECSYS"] == "BARYCENT"
                and abs(h["MJD-OBS"] - r.t_min) < 0.001
                and h["PROG_ID"] == r.proposal_id
            )
            assert abs(h["RA"] - r.s_ra) < 0.0002 and abs(h["DEC"] - r.s_dec) < 0.0002
        assert t[1].columns["WAVE"].unit.lower() == "angstrom"
        w, y = (np.array(t[1].data[k][0], float) for k in ("WAVE", "FLUX"))
        assert np.all(np.diff(w) > 0) and w[0] < 4300 < w[-1]
        return w, y, h


def transform(w, f, model=False):
    y = np.interp(waves, w, f, left=np.nan, right=np.nan)
    good = np.isfinite(y) & (y > 0)
    for j in np.flatnonzero(~good.all(axis=1)):
        mask = good[j]
        if mask.sum() < 0.96 * L:
            y[j] = 1
        else:
            y[j] = np.interp(waves[j], waves[j][mask], y[j][mask])
    if model:
        y = gs(y, 1.8 / dv, axis=1)
    # correct slow blaze and remove continuum shape
    med = np.median(y, axis=1, keepdims=True)
    y = np.clip(y / med, 0, 2.1)
    y = np.clip(y / gs(y, 108.0 / dv, axis=1, truncate=3), 0, 1.32)
    s = gs(y, 53.0 / dv, axis=1, truncate=3) - y
    s[:, :75] = s[:, -75:] = 0.0
    return s


@functools.lru_cache(maxsize=3)
def model(temp=5400):
    x = fits.getdata(cache / "phwave.fits").astype(float)
    y = fits.getdata(cache / ("ph%d.fits" % temp)).astype(float)
    pick = (x > 4200) & (x < 7000)
    x = x[pick]
    y = y[pick]
    s = (1.0e4 / x) ** 2
    w = x / (1 + 0.0000834254 + 0.02406147 / (130 - s) + 0.00015998 / (38.9 - s))
    return transform(w, y, True)


def ccf(Y, M=None):
    if M is None:
        M = model()
    F = rfft(Y, axis=1) * rfft(M, axis=1).conj()
    return np.roll(irfft(F, axis=1), L // 2, axis=1) / (M**2).sum(axis=1, keepdims=True)


def toplines(S, limit=400):
    # Standardize each band by outlying response. Save distinct local maxima, with per-band and distant-lag diagnostics.
    side = (abs(v) > 600) & (abs(v) < 1570)
    sig = S[:, side].std(axis=1)
    wt = (sig > 1e-8) / np.maximum(0.55 * np.median(sig[sig > 0]), sig) ** 1.5
    wt /= wt.sum()
    y = S - (S[:, side].mean(axis=1, keepdims=True))
    F = wt @ y
    noise = F[side].std()
    peaks = find_peaks(F, distance=8, prominence=max(noise * 2, 0.0015))[0]
    peaks = peaks[abs(v[peaks]) < limit]
    rows = []
    for j in peaks[np.argsort(-F[peaks])[:6]]:
        V = v[j] + dv * 0.5 * (F[j - 1] - F[j + 1]) / (F[j - 1] + F[j + 1] - 2 * F[j])
        n = (y[:, j] > 0).sum()
        rows.append([V, F[j], F[j] / noise, n])
    return np.array(rows)


def analyze(p):
    w, f, h = fromfile(p)
    y = transform(w, f)
    return ccf(y), y, h


freq = (rfftfreq(L, dv) * 2 * np.pi)[None, :]


@functools.lru_cache(maxsize=12)
def basis(temp):
    return rfft(model(temp), axis=1)


def shifted(temp, rv, std):
    return irfft(
        basis(temp) * np.exp(-0.5 * (freq * std) ** 2 - 1j * freq * rv), axis=1
    )


def fit(Y, rvs, temps, widths=None, radius=8):
    if widths is None:
        widths = [10.0] * len(rvs)
    p = np.c_[rvs, widths, np.full(len(rvs), 0.35)].ravel()
    bounds = []
    for rv in rvs:
        bounds.extend([(rv - radius, rv + radius), (1.3, 52.0), (0.001, 2)])
    Yf = rfft(Y, axis=1) / np.sqrt(L)
    # avoid edges in Fourier inner products
    Yf[:, 0] = Yf[:, -1] = 0
    bases = np.array([basis(t) for t in temps]) / np.sqrt(L)
    bases[:, :, 0] = 0
    bases[:, :, -1] = 0
    # inner products per pair, summed over spectral tiles
    xy = (Yf[None, :, :] * bases.conj()).sum(axis=1)
    xx = np.einsum("ijk,ljk->ilk", bases.conj(), bases)

    def loss(p):
        u, w, a = p.reshape(-1, 3).T
        G = np.exp(-0.5 * (w[:, None] * freq) ** 2 - 1j * u[:, None] * freq)
        Z = a[:, None] * G
        yz = (xy * Z.conj()).real.sum()
        q = (xx * Z[:, None, :].conj() * Z[None, :, :]).sum(axis=1)
        f = q.real.sum() - 2 * yz
        err = 2 * (q - xy * Z.conj())
        grad = np.column_stack(
            (
                (1j * freq * err).real.sum(axis=1),
                (-(freq**2) * err).real.sum(axis=1) * w,
                err.real.sum(axis=1) / a,
            )
        )
        return f, grad.ravel()

    opt = minimize(
        loss,
        p,
        jac=True,
        bounds=bounds,
        method="L-BFGS-B",
        options={"ftol": 1e-10, "gtol": 1.0e-7, "maxiter": 160},
    )
    pars = opt.x.reshape(-1, 3)
    T = np.stack([shifted(t, *d[:2]) for t, d in zip(temps, pars)], axis=-1)
    # independent amplitude for each velocity per band to project out chromatic response
    R = np.array([y - X @ np.linalg.lstsq(X, y, rcond=None)[0] for y, X in zip(Y, T)])
    return pars, R


def signature(X, vc, radius=7):
    # distant lag side RMS, local residual maximum, split-band support, half-order recovery
    side = (abs(v) > 350) & (abs(v) < 1570)
    sig = X[:, side].std(axis=1)
    wt = (sig > 1e-8) / np.maximum(0.55 * np.median(sig[sig > 0]), sig) ** 1.5
    wt /= wt.sum()
    y = X - X[:, side].mean(axis=1, keepdims=True)
    Z = wt @ y
    noise = Z[side].std()
    near = abs(v - vc) <= radius
    k = np.flatnonzero(near)[np.argmax(Z[near])]
    rv = v[k] + dv * 0.5 * (Z[k - 1] - Z[k + 1]) / (Z[k - 1] + Z[k + 1] - 2 * Z[k])
    pieces = []
    for ind in [
        np.arange(0, 11),
        np.arange(11, 23),
        np.arange(0, 23, 2),
        np.arange(1, 23, 2),
    ]:
        z = wt[ind] @ y[ind]
        j = np.flatnonzero(near)[np.argmax(z[near])]
        pieces.extend([v[j], z[j] / z[side].std()])
    t = wt * y[:, k]
    return np.array(
        [
            rv,
            Z[k],
            Z[k] / noise,
            (t > 0).sum(),
            np.sqrt(len(t)) * t.mean() / t.std(ddof=1),
            Z[side].max() / noise,
            *pieces,
        ]
    )


def one(r, Y):
    vc = r.vc
    rt = 8.0
    rp = 18.0
    T = [6200, 5400]
    P, R = fit(Y, [r.va, r.vb], T, widths=[13.0, 7.0], radius=rp)
    X = ccf(R, model(5400))
    sig = signature(X, vc, radius=rt)
    peak, amp, z, n, ratio, side, bv, bz, rv, rz = sig[:10]
    # require distinct photospheric lines, far enough from expected A/B peaks
    sep = min(abs(P[0, 0] - peak), abs(P[1, 0] - peak))
    Q, U = fit(
        Y,
        list(P[:, 0]) + [peak],
        list(T) + [5000],
        widths=list(P[:, 1]) + [4.0],
        radius=5.0,
    )
    ok = (
        abs(peak - vc) <= rt
        and amp >= 0.010
        and z >= 9
        and n >= 20
        and ratio >= 5.0
        and bz >= 5.0
        and rz >= 5.0
        and abs(bv - rv) <= 4.5
        and sep >= 24.0
        and np.min(P[:, 2]) > 0.025
        and abs(P[0, 0] - P[1, 0]) >= 55
        and Q[2, 2] >= 0.013
        and abs(Q[2, 0] - peak) <= 3.0
        and Q[2, 1] < 10.0
    )
    # pre-defined one-sided per-band sign diagnostic; includes search over every allowed velocity grid point.
    p = sum(comb(23, i) for i in range(int(n), 24)) / 2**23
    ntrials = 18 * np.sum(abs(v + 9.0) <= 8.0)
    # standardized controls at 52 offset locations outside the binary and third velocity zones
    ctrl = []
    for shift in np.r_[np.arange(-1250, -249, 40), np.arange(250, 1251, 40)]:
        test = signature(X, vc + shift, radius=rt)
        ctrl.append(test)
    ctrl = np.array(ctrl)
    summary = dict(
        peak=peak,
        amp=amp,
        z=z,
        npos=int(n),
        ratio=ratio,
        side=side,
        bv=bv,
        bz=bz,
        rv=rv,
        rz=rz,
        sep=sep,
        p_raw=p,
        ntrials=ntrials,
        p_bonf=min(1.0, p * ntrials),
        v1=Q[0, 0],
        v2=Q[1, 0],
        v3=Q[2, 0],
        s1=Q[0, 1],
        s2=Q[1, 1],
        s3=Q[2, 1],
        f1=Q[0, 2],
        f2=Q[1, 2],
        f3=Q[2, 2],
        ctrl_max=np.max(ctrl[:, 2]),
        ctrl_npos=np.max(ctrl[:, 3]),
        ok=ok,
    )
    return summary, ctrl


import pandas as pd


def controls(raw, n=3):
    rng = np.random.default_rng(130466)
    a = analyze(raw / "ADP.2018-02-27T01:03:13.327.fits")
    b = analyze(raw / "ADP.2019-12-10T01:12:08.994.fits")
    rv1 = toplines(a[0])[0, 0]
    rv2 = toplines(b[0])[0, 0]

    def empirical(std, vel, ref=0):
        t, vr = (b, rv2) if ref else (a, rv1)
        return gs(np.roll(t[1], round((vel - vr) / dv), axis=1), std / dv, axis=1)

    d = pd.read_csv(Path(__file__).with_name("forecast.csv")).query(
        "use=='reserve' and margin>=38 and snr>=30"
    )
    out = []
    for r in d.itertuples():
        for j in range(n):
            v1 = r.va + rng.uniform(-2, 2) * 3.5
            v2 = r.vb + rng.uniform(-2, 2) * 3.5
            v3 = r.vc + rng.uniform(-2, 2) * 3.0
            w1, w2 = rng.uniform(-1.5, 1.5, size=2) + [7.7, 5.8]
            w3 = rng.uniform(1, 4)
            m1, m2 = [0.63, 0.21]
            ref3 = j % 2
            # preserve empirical relative line strengths, add independent noise at archived S/N scale
            Y = (
                empirical(w1, v1) * m1
                + empirical(w2, v2, 1) * m2
                + rng.standard_normal(a[1].shape) / r.snr
            )
            Z = empirical(w3, v3, ref3)
            for f in [0.0, 0.025, 0.05, 0.062]:
                vals, _ = one(r, Y + f * Z)
                vals.update(
                    target_name=r.target_name,
                    dp_id=r.dp_id,
                    rep=j,
                    f=f,
                    vi1=v1,
                    vi2=v2,
                    vi3=v3,
                    wi1=w1,
                    wi2=w2,
                    wi3=w3,
                    template=ref3,
                    rec=vals["ok"] and abs(vals["v3"] - v3) < 4.0,
                )
                out.append(vals)

    return pd.DataFrame(out)


def evaluate(r, raw):
    """Evaluate one ESO exposure, keeping the failed tests and all offset windows."""
    w, f, h = fromfile(raw / (r.dp_id + ".fits"), r)
    assert h.get("OBJECT") == r.target_name
    B = h.get("ESO DRS BARYCORR", h.get("ESO DRS BERV", -999))
    assert abs(B - r.berv) < 0.35
    val, off = one(r, transform(w, f))
    passed = (
        bool(val["ok"])
        and val["z"] > val["ctrl_max"]
        and min(abs(val["v1"] - val["v3"]), abs(val["v2"] - val["v3"])) >= 24
    )
    val.update(dp_id=r.dp_id, berv=B, pass_all=passed)
    return val, off


def measure(raw):
    global cache
    cache = raw
    model.cache_clear()
    basis.cache_clear()
    d = pd.read_csv(Path(__file__).with_name("forecast.csv"))
    values = []
    windows = []
    for r in d.itertuples():
        v, x = evaluate(r, raw)
        values.append(v)
        windows.extend([[r.dp_id, k, *t[:10]] for k, t in enumerate(x)])
    return pd.DataFrame(values), pd.DataFrame(
        windows, columns="dp_id group v amp z npos ratio side bv bz rv rz".split()
    )

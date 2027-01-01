"""Optical velocity profiles and the fixed two- versus three-template test."""

from pathlib import Path
import functools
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


def measure(root):
    from archive import FEROS

    global cache
    cache = root
    S, Y, h = analyze(root / FEROS)
    if (
        h["OBJECT"] != "HD-27562"
        or h["SPECSYS"] != "BARYCENT"
        or abs(h["MJD-OBS"] - 56284.1423096) > 0.00001
    ):
        raise ValueError("Wrong ESO spectrum or wavelength frame")
    Q = toplines(S)[:3]
    P, R = fit(
        Y, [-6.4, 52.4, 17.6], [5800, 5400, 5000], widths=[5.0, 4.0, 3.0], radius=4.0
    )
    return np.column_stack([Q, P])

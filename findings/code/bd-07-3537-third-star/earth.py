"""Leave-one-exposure-out spectral separation at fixed independently measured velocities.

Include a terrestrial competitor and two follow-up tests chosen after seeing FEROS.
"""

import numpy as np
import pandas as pd
from scipy.signal.windows import tukey
from scipy.ndimage import gaussian_filter1d, maximum_filter1d
from astropy.io import fits

C = 299792.458
N = 4096

f = np.fft.rfftfreq(N)
sel = (f >= 1 / 100) & (f <= 1 / 6)
lags = np.arange(-100, 101)
edge = tukey(N, 0.15)
windows = []
w0 = 4380.0
while True:
    g = w0 * np.exp(np.arange(N) / C)
    if g[-1] > 6500:
        break
    if all(
        (lo > g[-1] or hi < g[0])
        for lo, hi in [(4800, 4920), (5260, 5340), (5840, 5980), (6250, 6370)]
    ):
        windows.append(g)
    w0 *= np.exp(N / C)
wv = np.array(windows)


def norm(z):
    return z / np.percentile(z, 90, axis=-1, keepdims=True)


def load_spectra(raw, visits, mask_spikes=False):
    data = {}
    for d in visits.itertuples():
        with fits.open(raw / (d.dp_id + ".fits"), memmap=False) as t:
            h = t[0].header
            berv = float(h.get("ESO DRS BERV", h.get("ESO DRS BARYCORR")))
            y = t[1].data["FLUX"].ravel().astype(float)
            w = t[1].data["WAVE"].ravel().astype(float)
            good = np.isfinite(y) & (y > 0)
            z = norm(np.interp(wv, w[good], y[good]))
            frac = np.mean(np.interp(wv, w, good.astype(float)) < 0.5, axis=1)
            assert max(frac) < 0.03
            if mask_spikes:
                bad = maximum_filter1d(z > 1.15, size=17, axis=-1, mode="nearest")
                for j, mask in enumerate(bad):
                    z[j, mask] = np.interp(
                        np.flatnonzero(mask), np.flatnonzero(~mask), z[j, ~mask]
                    )
            z = np.clip(z, 0, 1.3)
            z -= gaussian_filter1d(z, 80, axis=-1)
            data[d.m] = (z, berv)
    return data


def reference(T, t=5000):
    x = T / "phwave.fits"
    w = np.array(fits.getdata(x), float)
    k = (w > 4320) & (w < 6560)
    w = w[k]
    sig = (1e4 / w) ** 2
    w /= 1 + 1e-8 * (8342.13 + 2406030.0 / (130.0 - sig) + 15997.0 / (38.9 - sig))
    y = T / f"ph{t}.fits"

    z = norm(np.interp(wv, w, np.asarray(fits.getdata(y), float)[k]))
    return z - gaussian_filter1d(z, 80, axis=-1)


def operator(vel):
    # k by t by p. k is Fourier frequency, t time, p star index.
    a = np.exp(-2j * np.pi * f[sel, None, None] * vel[None, :, :])
    # Small ridge limits extrapolation when remaining epochs have similar shifts.
    ah = a.transpose(0, 2, 1).conj()
    p = np.linalg.solve(ah @ a + np.eye(a.shape[2]) * 0.05, ah)
    h = a @ p
    loo = (np.eye(a.shape[1]) - h) / (1 - h.diagonal(axis1=1, axis2=2))[:, :, None]
    return p, loo


def evaluate(target, regs, ref):
    Y = np.fft.rfft(target * edge)[..., sel].transpose(2, 0, 1)
    results = {}
    for name, (p, loo) in regs.items():
        err = loo @ Y
        results[name] = np.sum(np.abs(err) ** 2, axis=0)
        if name == "ABC":
            rest = p @ Y
    cross = np.zeros((3, len(wv), N // 2 + 1), complex)
    cross[:, :, sel] = (
        rest.transpose(1, 2, 0) * np.fft.rfft(ref * edge)[None, :, sel].conj()
    )
    cc = np.fft.irfft(cross)[..., lags]
    return results, cc


def run(raw, visits, peaks):
    ref = reference(raw)
    tab = visits.merge(peaks).query("usable").sort_values("mjd")
    assert len(tab) == 17
    results = []
    state = {}
    for clipped in (False, True):
        data = load_spectra(raw, visits, mask_spikes=clipped)
        for inst in ["FEROS", "HARPS"]:
            r = tab[tab.instrument == inst]
            ids = r.m.to_list()
            vel = r[["va", "vb", "vc"]].to_numpy()
            b = np.array([data[i][1] for i in ids])
            target = np.array([data[i][0] for i in ids])
            abt = operator(np.column_stack([vel[:, :2], b]))
            regs = dict(
                AB=operator(vel[:, :2]),
                ABC=operator(vel),
                ABearth=abt,
                ABstatic=operator(np.column_stack([vel[:, :2], np.zeros(len(b))])),
            )
            tests, cc = evaluate(target, regs, ref)
            if not clipped:
                abtc = operator(np.column_stack([vel[:, :2], b, vel[:, 2]]))
                Y = np.fft.rfft(target * edge)[..., sel].transpose(2, 0, 1)
                state[inst] = (ids, Y, abt[1], b, vel[:, 2], abtc[0] @ Y)
            for k, grid in enumerate(wv):
                results.append(
                    dict(
                        instrument=inst,
                        mask_spikes=clipped,
                        wave=grid[0],
                        lag_C=lags[cc[2, k].argmax()],
                        **{name: ss[:, k].sum() for name, ss in tests.items()},
                    )
                )
    return pd.DataFrame(results), transfer(state)


def transfer(state):
    """Predict C from the other instrument. Both models retain the terrestrial component."""
    rows = []
    for inst, (ids, Y, loo, b, vc, rest) in state.items():
        other = "HARPS" if inst == "FEROS" else "FEROS"
        learned = state[other][-1]
        freq = f[sel]

        def prediction(column, v, sig=0):
            return (
                np.exp(
                    -2j * np.pi * freq[:, None, None] * v[None, :, None]
                    - 2 * np.pi**2 * freq[:, None, None] ** 2 * sig**2
                )
                * learned[:, column : column + 1, :]
            )

        smooth = 2 if inst == "FEROS" else 0
        pred = dict(
            base=0,
            C=prediction(3, vc, smooth),
            static=prediction(3, np.full_like(vc, np.median(vc)), smooth),
            C_as_T=prediction(3, b, smooth),
            T_as_C=prediction(2, vc, smooth),
        )
        errors = {
            n: np.sum(np.abs(loo @ (Y - z)) ** 2, axis=0) for n, z in pred.items()
        }
        for k, g in enumerate(wv):
            rows.append(
                dict(
                    instrument=inst,
                    wave=g[0],
                    **{n: a[:, k].sum() for n, a in errors.items()},
                )
            )
    return pd.DataFrame(rows)

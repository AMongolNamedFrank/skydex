"""Median stacks at stellar line positions. Independent of profile deconvolution."""

import numpy as np
import pandas as pd
from scipy import signal
from scipy.ndimage import gaussian_filter1d as gauss
import blind
import spectra
from blind import C, BLOCKS


def sparse_mask(temp=5800):
    # Sparse direct shift-stack, no deconvolution.
    w, ph = blind.synth_grid([temp])
    masks = []
    for lo in BLOCKS:
        x = np.arange(0, C * np.log1p(40 / lo), 0.5)
        wave = lo * np.exp(x / C)
        y = gauss(np.interp(wave, w, ph[temp]), 2.0)
        yy = 1.0 - y / np.percentile(y, 98)
        ii, props = signal.find_peaks(yy, height=0.18, prominence=0.10, distance=20)
        for k, i in enumerate(ii):
            if min(x[i], x[-1] - x[i]) < 180:
                continue
            # Minimum depth isolation: no other strong neighbor within ±10 km/s,
            # and limit strongest saturated wings.
            if yy[i] > 0.9:
                continue
            bb = yy[i - 20 : i + 21]
            if len(signal.find_peaks(bb, prominence=0.06)[0]) > 1:
                continue
            y0, y1, y2 = yy[i - 1 : i + 2]
            off = 0.25 * (y0 - y2) / (y0 + y2 - 2 * y1)
            masks.append((wave[i] * np.exp(off / C), props["prominences"][k], lo))
    return np.array(masks)


def shifts(obs, mask):
    # Normalize slowly varying continuum and align sparse line locations in raw flux.
    w, y = obs
    cut = (w >= 3970) & (w <= 6840)
    w = w[cut]
    y = y[cut]
    valid = np.isfinite(y) & (y > 0)

    med = np.nanmedian(y[valid])
    if not np.isfinite(med):
        raise ValueError()
    v = np.arange(-155, 156, 1.0)
    lines = mask[:, 0, None] * np.exp(v[None, :] / C)
    raw = np.interp(lines.ravel(), w, y).reshape(lines.shape)
    ok = np.isfinite(raw) & (raw > 0)
    good = ok.mean(axis=1) > 0.97
    raw[~ok] = np.nan
    raw = raw[good, :]
    # Normalize independently for each line. Clip bright/hot pixels to a modest level.
    q = np.nanpercentile(raw, 95, axis=1)
    z = 1.0 - np.clip(raw / q[:, None], 0, 1.15)
    waves = mask[good, 0]
    profiles = []
    for cut in [
        np.ones(len(waves), bool),
        waves < 4900,
        (waves >= 4900) & (waves < 5700),
        waves >= 5700,
    ]:
        mat = z[cut]
        prof = np.nanmedian(mat, axis=0)
        profiles.append((v, prof, len(mat)))
    return profiles


def run(raw, visits, peaks):
    blind.S = raw
    mask = sparse_mask()
    assert len(mask) == 1920
    out = []
    for r in visits.merge(peaks).query("usable").itertuples():
        observation = spectra.fromfile(raw / (r.dp_id + ".fits"))[:2]
        profiles = shifts(observation, mask)
        for k, (v, p, n) in enumerate(profiles):
            pp = gauss(p, 1.5)
            ids = signal.find_peaks(pp)[0]
            closest = ids[np.argmin(abs(v[ids] - r.vc))]
            i = int(round(r.vc)) + 155
            core = np.mean(pp[i - 1 : i + 2])
            wings = np.r_[pp[i - 16 : i - 9], pp[i + 10 : i + 17]].mean()
            out.append(
                dict(
                    m=r.m,
                    region=["all", "blue", "middle", "red"][k],
                    lines=n,
                    vc=r.vc,
                    peak=v[closest],
                    core=core,
                    wings=wings,
                    contrast=core - wings,
                )
            )
    return pd.DataFrame(out)

"""Seeded single-feature controls and paired signal-recovery experiments."""

import io
from functools import lru_cache

from astropy.io import fits
import numpy as np
from scipy.ndimage import gaussian_filter1d

from optical_fits import blocks, design, source
from optical_stats import C, CENTRE, DELTA, LOW, gates, metrics, tail

N_TRIALS = 128
SIMPLE = ("A", "merged", "red", "double", "P.025", "P.04", "P.08", "P.15", "P.25")
STRESS = SIMPLE[:4] + ("still_red", "moon") + SIMPLE[5:]
COLUMNS = ("coef", "jk", "z", "arms", "least", "peak", "p_or_one", "passes")


class Atmospheres:
    """Five solar-metallicity synthetic atmospheres for the mismatch challenge."""

    def __init__(self, folder, download):
        self.wave = fits.getdata(io.BytesIO(source(folder, "wave", download))).astype(
            float
        )
        self.flux = {}
        for t in (5400, 5800, 6200, 6600, 7000):
            self.flux[t] = fits.getdata(io.BytesIO(source(folder, str(t), download)))

    @lru_cache(maxsize=40)
    def grid(self, temperature, sigma, arm):
        lo, hi = (5000, 5360) if arm == "B" else (6320, 6800)
        use = (self.wave > lo) & (self.wave < hi)
        w, y = self.wave[use], self.flux[temperature][use].astype(float)
        q = np.array([np.quantile(b, 0.995) for b in np.array_split(y, 24)])
        x = np.array([b.mean() for b in np.array_split(w, 24)])
        continuum = np.polyval(np.polyfit(x - x.mean(), q, 3), w - x.mean())
        t = C * np.log(w)
        g = np.arange(t[0], t[-1], 1.0)
        return g, gaussian_filter1d(np.interp(g, t, 1 - y / continuum), sigma)


def synthetic_grid(f, visit, stress):
    for i in np.flatnonzero(f["visit"] == visit):
        for arm, lo, hi in (("B", 5028.0, 5331.0), ("R", 6349.0, 6772.0)):
            if stress:
                wl = 10.0 ** np.arange(np.log10(lo), np.log10(hi), 0.00001)
            else:
                wl = np.exp(np.arange(np.log(lo), np.log(hi), 0.00002))
            yield from blocks(
                wl,
                np.ones_like(wl),
                np.full_like(wl, f["SNR" + arm][i] ** 2),
                np.ones(len(wl), bool),
                i,
                arm,
            )


def simulate(visit, sample, f, atlas, models=None):
    """Preserve the order of the original random draws and exposure blocks."""
    stress = models is not None
    cases = STRESS if stress else SIMPLE
    n = N_TRIALS * len(cases)
    category = np.arange(n) // N_TRIALS
    rng = np.random.default_rng((515125 if stress else 692823) + visit - 1)
    shifts = rng.normal(0, 5, n)[:, None] + rng.normal(size=(n, 3)) * [4.0, 7.0, 7.0]
    widths = (23.0, 30.0, 37.0, 44.0) if stress else (23.0, 27.0, 32.0, 37.0, 42.0)
    width = rng.choice(widths, (n, 3))
    strength = np.zeros((n, 3))
    strength[:, 2] = np.array(
        [float(c[1:]) if c.startswith("P") else 0 for c in cases]
    )[category]
    if stress:
        temp = np.column_stack(
            [rng.choice([6200, 6600, 7000], n), rng.choice([5400, 5800, 6200], (n, 2))]
        )
    else:
        temp = np.zeros((n, 3), dtype=int)
        strength[:, 0] = rng.uniform(0.35, 0.68, n)
    strength[:, 1] = rng.uniform(0.12, 0.27, n) * (category >= 1)
    if stress:
        strength[:, 0] = np.minimum(0.78, 1 - strength[:, 1] - strength[:, 2])
        moon = rng.uniform(-30.0, 30.0, n)
    limits = (0.9, 1.1) if stress else (0.85, 1.15)
    variable = rng.uniform(*limits, size=(len(LOW), n, 3, 6))
    ripple = rng.normal(0, 0.0015, (len(LOW), n, 2))
    S, F = np.zeros((2, n, len(LOW)))
    SP, FP = np.zeros((2, n, len(DELTA)))
    order = "ACB" if visit == 2 else "ABC"
    for b in sample:
        z, norm = design(b, f, atlas)
        row = f[b.exposure]
        x = C * np.log(b.wl)
        q = (b.wl - LOW[b.index]) / 20
        g = rng.normal(size=(n, len(x) + 2))
        y = (
            (0.28 * g[:, :-2] + g[:, 1:-1] + 0.28 * g[:, 2:])
            / np.sqrt(1 + 2 * 0.28**2)
            / np.sqrt(b.w)
        )
        y += ripple[b.index] @ np.array([np.sin(5 * np.pi * q), np.cos(5 * np.pi * q)])
        # Share velocity errors and strengths across both arms of each visit.
        grid = np.arange(x[0] - 400, x[-1] + 401.0)
        for k, key in enumerate(order):
            v = np.full(n, row[key])
            if k == 1:
                v[category == 2] = row["redca"]
                v[category == 3] = row["doubleca"]
                if stress:
                    v[category == 4] = row["Bstill"]
                    v[category == 5] = moon[category == 5]
            v += shifts[:, k]
            for sigma in widths:
                for t in np.unique(temp[:, k]):
                    ids = np.flatnonzero(
                        (temp[:, k] == t)
                        & (width[:, k] == sigma)
                        & (strength[:, k] != 0)
                    )
                    if not len(ids):
                        continue
                    flux = (
                        np.interp(grid, *models.grid(t, sigma, b.arm))
                        if stress
                        else atlas(grid, 0.0, sigma)
                    )
                    signal = np.interp(x - v[ids, None], grid, flux)
                    var = variable[b.index, ids, k][:, (q * 6).astype(int)]
                    y[ids] += strength[ids, k, None] * var * signal
        med = np.median(1 - y, axis=1)
        # Re-normalization multiplies the cross-product by med and norm by med².
        s = (y @ z.T) * med[:, None]
        w = norm * med[:, None] ** 2
        S[:, b.index] += s[:, CENTRE]
        F[:, b.index] += w[:, CENTRE]
        SP += s
        FP += w
    coef, jk, z, arms, leave = metrics(S, F)
    peak = DELTA[np.argmax(SP / np.sqrt(FP), axis=1)]
    candidate = gates(z, arms, leave, peak, 0.0)
    # Skip Monte Carlo for trials that already fail another condition.
    p = np.ones(n)
    for i in range(0, n, N_TRIALS):
        ids = np.flatnonzero(candidate[i : i + N_TRIALS]) + i
        if ids.size:
            p[ids] = tail(S[ids])
    passed = gates(z, arms, leave, peak, p)
    return np.column_stack([coef, jk, z, arms, leave, peak, p, passed])


def run_trials(mode, visits, f, atlas, models=None):
    stress = mode == "phoenix"
    cases = STRESS if stress else SIMPLE
    result = []
    for visit in (2, 3):
        sample = (
            visits[visit] if mode == "observed" else synthetic_grid(f, visit, stress)
        )
        result.append(simulate(visit, sample, f, atlas, models))
    for j, row in enumerate(np.column_stack(result)):
        yield mode, cases[j // N_TRIALS], 1 + j % N_TRIALS, *row

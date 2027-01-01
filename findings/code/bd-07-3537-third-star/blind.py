"""Independent broadening function analysis without orbit or binary subtraction at detection."""

import math

import pandas as pd
import numpy as np
from scipy import linalg as la, signal
from scipy.ndimage import gaussian_filter1d as gauss
from astropy.io import fits

S = None
C = 299792.458
DV = 2
MAX = 500
VEL = np.arange(-MAX, MAX + 1, DV)
TEMP = [4400, 5800, 8000]
SCALES = [2, 6, 18, 54]
MASK = [
    (4080, 4120),
    (4300, 4370),
    (4820, 4900),
    (5850, 5970),
    (6240, 6370),
    (6500, 6610),
]
BLOCKS = [
    lo
    for lo in range(4000, 6800, 40)
    if not any((lo < hi and lo + 40 > l) for l, hi in MASK)
]
SEED = 131327


def vac_air(w):
    # Standard air, wavelength in Angstrom. This approximation suffices for optical lines.
    s2 = (1.0e4 / w) ** 2
    return w / (
        1.0 + 1.0e-8 * (8342.13 + 2406030.0 / (130.0 - s2) + 15997.0 / (38.9 - s2))
    )


def synth_grid(tlist):
    w = fits.getdata(S / "phwave.fits")
    a, b = w.searchsorted([3900, 6950])
    w = vac_air(np.array(w[a:b], float))
    d = {}
    for t in tlist:
        y = fits.getdata(S / f"ph{t}.fits")
        d[t] = np.array(y[a:b], float)
    assert np.all(np.diff(w) > 0)
    return w, d


def target_input(paths):
    assert len(paths) == 20
    obs = []
    for p in paths:
        with fits.open(p, memmap=False) as hd:
            assert (
                hd[0].header.get("SPECSYS", hd[1].header.get("SPECSYS")) == "BARYCENT"
            )
            w = np.asarray(hd[1].data["WAVE"].ravel(), float)
            y = np.asarray(hd[1].data["FLUX"].ravel(), float)
            assert (
                np.all(np.diff(w) > 0)
                and hd[1].columns["WAVE"].unit.lower() == "angstrom"
            )
            obs.append((w, y))
    return obs


def rotation(vrot, dv):
    if vrot <= dv:
        return np.ones(1)
    n = int(math.ceil(vrot / dv))
    x = np.arange(-n, n + 1) * dv / vrot
    z = np.maximum(0, 1 - x * x)
    u = 0.6
    k = 2 * (1 - u) * np.sqrt(z) + 0.5 * np.pi * u * z
    return k / k.sum()


def setup_controls():
    # tuple is (temperature, velocity, v sin i, relative continuum), S/N per resampled 2 km/s pixel
    # Deliberately use none of the analysis temperatures to generate mock observations.
    cold = (5000, 63.4, 4.0, 1.0)
    hot = (7400, -72.6, 9.0, 1.0)
    prim = (6200, -61.7, 8.0, 0.62)
    sec = (5000, 71.5, 6.0, 0.38)
    ctls = []
    for r in [48000, 115000]:
        ctls.extend(
            [
                (r, 100, [cold]),
                (r, 50, [hot]),
                (r, 100, [(6500, 41.7, 84.0, 1.0)]),
                (r, 100, [prim, sec]),
                (r, 50, [(6800, -131.1, 43.0, 0.7), (5400, 108.7, 32.0, 0.3)]),
                (r, 75, [(5400, 18.3, 3.0, 0.5), (5400, 27.7, 3.0, 0.5)]),
                (r, 45, [(5400, 63.4, 9.0, 0.6), (6500, -72.6, 50.0, 0.4)]),
            ]
        )
        for frac in [0.01, 0.03, 0.10, 0.30]:
            ctls.append(
                (
                    r,
                    100,
                    [(t, v, z, o * (1 - frac)) for t, v, z, o in [prim, sec]]
                    + [(5400, 1.3, 3.0, frac)],
                )
            )
        ctls.extend(
            [
                (
                    r,
                    45,
                    [
                        (6200, -112.2, 38.0, 0.50),
                        (6500, 89.3, 31.0, 0.35),
                        (4000, 12.4, 7.0, 0.15),
                    ],
                ),
                (
                    r,
                    50,
                    [
                        (6500, 0.3, 3.0, 0.45),
                        (5400, -52.7, 9.0, 0.25),
                        (4000, 68.1, 6.0, 0.2),
                        (5000, 120.8, 5.0, 0.1),
                    ],
                ),
                (
                    r,
                    50,
                    [
                        (6200, 0.3, 11.0, 0.45),
                        (6500, 11.3, 9.0, 0.25),
                        (4000, 28.1, 6.0, 0.2),
                        (5000, -35.8, 5.0, 0.1),
                    ],
                ),
            ]
        )
    return ctls


def regrid_target(obs, lo, grid):
    out = []
    coverage = []
    for w0, y0 in obs:
        a, b = w0.searchsorted([lo, lo + 40])
        w = w0[a:b]
        y = y0[a:b]
        ok = np.isfinite(y) & (y != 0)
        cov = ok.sum() / max(1, len(y))
        coverage.append(cov)
        if cov < 0.9 or len(y) < 2:
            out.append(np.full(len(grid), np.nan))
            continue
        y = y.copy()
        p95 = np.percentile(y[ok], 95)
        y[~ok] = np.interp(w[~ok], w[ok], y[ok])
        y = np.clip(y / p95, -0.05, 1.18)
        # anti-alias HARPS oversampling without using any data outside the block
        dv = C * np.median(np.diff(w)) / np.median(w)
        if dv < 1.0:
            y = gauss(y, 0.70 / dv, mode="nearest")
        out.append(np.interp(grid, w, y))
    return np.array(out), np.array(coverage)


def normalize(y):
    # Remove slow trends inside the actual window, favor equal fractional line depths.
    yy = np.clip(y / np.percentile(y, 95, axis=-1, keepdims=True), -0.05, 1.18)
    return gauss(yy, 180 / DV, axis=-1) - yy


def simulated_inputs(w, ph, grid, ctls, rng):
    # Generate with finer sampling and integrated instrumental/rotational kernel.
    dd = 0.5
    x = np.arange(-230, (len(grid) - 1) * DV + 230 + dd, dd)
    cache = {}
    out = []
    for r, snr, stars in ctls:
        res = np.zeros(len(grid))
        for t, v, z, coef in stars:
            key = (t, v, z, r)
            if key not in cache:
                wave = grid[0] * np.exp((x - v) / C)
                y = np.interp(wave, w, ph[t])
                y /= np.percentile(y, 97)
                conv = signal.fftconvolve(y, rotation(z, dd), mode="same")
                conv = gauss(conv, C / (r * 2.35482 * dd))
                cache[key] = conv[460:-460:4]
            res += coef * cache[key]
        res += rng.normal(0, 1 / snr, size=len(grid))
        out.append(res)
    return np.array(out)


def design(w, flux, lo, n):
    # Keep an extra 250 px for smoothing. Each row is the rest template at x - v.
    nshift = int(MAX / DV)
    extra = 250
    m = nshift + extra
    x = np.arange(-m, n + m)
    fine = np.arange(-4 * m, 4 * (n + m), 1)
    y0 = np.interp(lo * np.exp(fine * (DV / 4) / C), w, flux)
    y = gauss(y0, 0.8 / (DV / 4))[::4]
    y = normalize(y)[extra:-extra]
    M = np.ascontiguousarray(np.lib.stride_tricks.sliding_window_view(y, n)[::-1])
    assert M.shape == (len(VEL), n)
    return M


def estimate(obs, ctls):
    ts = set(TEMP)
    ts.update(star[0] for _, _, stars in ctls for star in stars)
    w, ph = synth_grid(ts)
    rng = np.random.default_rng(SEED)
    nobs = len(obs) + len(ctls)
    bf = np.full((nobs, len(TEMP), len(BLOCKS), len(VEL)), np.nan, dtype=np.float32)
    coverage = np.ones((len(obs), len(BLOCKS)))
    for i, lo in enumerate(BLOCKS):
        n = int(np.floor(C * np.log1p(40 / lo) / DV))
        grid = lo * np.exp(np.arange(n) * DV / C)
        ys = []
        if obs:
            oy, cov = regrid_target(obs, lo, grid)
            coverage[:, i] = cov
            ys.append(oy)
        if ctls:
            ys.append(simulated_inputs(w, ph, grid, ctls, rng))
        ys = normalize(np.vstack(ys))
        use = np.flatnonzero(np.isfinite(ys).all(axis=1))
        for j, t in enumerate(TEMP):
            G = design(w, ph[t], lo, n)
            K = G @ G.T
            ridge = 0.10 * np.median(K.diagonal())
            K.flat[:: len(K) + 1] += ridge
            proj = G @ ys[use].T
            sol = la.solve(K, proj, assume_a="pos", check_finite=False).T
            bf[use, j, i, :] = sol

    return bf, coverage


def scaled(b):
    # b has shape blocks x velocities for one template and one wavelength half.
    b = b[np.isfinite(b).all(axis=1)].astype(float)
    if not len(b):
        raise ValueError("no valid blocks")
    mad = np.median(np.abs(b - np.median(b, axis=1, keepdims=True)), axis=1)
    factor = np.maximum(1, mad / (3 * np.median(mad)))
    return b / factor[:, None]


def subset_sums(y):
    z = np.zeros(1)
    for x in y:
        z = np.concatenate([z, z + x])
    return z


def exact_p(y):
    # sum(s_i*y_i) >= sum(y_i) iff sum(flipped y_i) <= 0.
    # Enumerate exactly by sorting all half-subsets, including equality, no random null simulation.
    n = len(y)
    a = subset_sums(y[: n // 2])
    b = np.sort(subset_sums(y[n // 2 :]))
    return np.searchsorted(b, -a, side="right").sum() / (1 << n)


def quadratic(y, i):
    a, b, c = y[i - 1 : i + 2]
    if b <= a or b <= c:
        return float(VEL[i])
    return VEL[i] + DV * 0.5 * (a - c) / (a + c - 2 * b)


def nearest(y, i, tol):
    peaks = signal.find_peaks(y, height=0)[0]
    peaks = peaks[np.abs(peaks - i) * DV <= tol]
    return peaks[np.argmin(abs(peaks - i))] if len(peaks) else -1


def run_tests(bf):
    rows = []
    for m, bb in enumerate(bf):
        for j, t in enumerate(TEMP):
            a = scaled(bb[j, ::2])
            b = scaled(bb[j, 1::2])
            for sigma in SCALES:
                za = gauss(a, sigma / DV, axis=1)
                zb = gauss(b, sigma / DV, axis=1)
                ca = za - gauss(a, sigma * 3 / DV, axis=1)
                cb = zb - gauss(b, sigma * 3 / DV, axis=1)
                aa = za.mean(axis=0)
                ba = zb.mean(axis=0)
                cma = ca.mean(axis=0)
                joint = (za.sum(axis=0) + zb.sum(axis=0)) / (len(a) + len(b))
                pks, props = signal.find_peaks(
                    aa, height=0, prominence=0, distance=2 * sigma / DV
                )
                ok = (abs(VEL[pks]) <= 330) & (cma[pks] > 0)
                pks = pks[ok]
                prominences = props["prominences"][ok]
                # Rank by height with a preference for genuine prominence.
                rank = np.argsort(aa[pks] + 0.25 * prominences)[::-1][:4]
                for k, idx in enumerate(rank):
                    i = pks[idx]
                    p = exact_p(cb[:, i])
                    tol = max(sigma, 4)
                    z = nearest(ba, i, tol)
                    q = nearest(joint, i, tol)
                    row = dict(
                        m=m,
                        t=t,
                        s=sigma,
                        rank=k + 1,
                        na=len(a),
                        nb=len(b),
                        va0=VEL[i],
                        va=quadratic(aa, i),
                        a=aa[i],
                        proma=prominences[idx],
                        ca=cma[i],
                        b=ba[i],
                        cb=cb[:, i].mean(),
                        nbpos=int((cb[:, i] > 0).sum()),
                        p=p,
                        vb=quadratic(ba, z) if z >= 0 else np.nan,
                        v=quadratic(joint, q) if q >= 0 else np.nan,
                        h=joint[q] if q >= 0 else np.nan,
                        zca=cma[i]
                        / max(1.0e-12, np.std(ca[:, i], ddof=1) / np.sqrt(len(a))),
                        zcb=cb[:, i].mean()
                        / max(1.0e-12, np.std(cb[:, i], ddof=1) / np.sqrt(len(b))),
                    )
                    rows.append(row)
    for r in rows:
        r["padj"] = min(1, r["p"] * len(rows))
        r["sig"] = int(
            r["padj"] <= 0.05
            and r["b"] > 0
            and np.isfinite(r["vb"])
            and np.isfinite(r["v"])
        )
    return rows


def summarize(bf, tests):
    """Use the 5800 K, 2 km/s profile. Only assign A,B,C by height after the search."""
    rng = np.random.default_rng(SEED)
    keep = np.abs(VEL) <= 170
    curves = {"velocity": VEL[keep]}
    found = []
    for m in range(len(bf)):
        z = np.vstack([scaled(bf[m, 1, k::2]) for k in range(2)])
        sm = gauss(z, 2 / DV, axis=1)
        profile = sm.mean(axis=0)
        curves["spec%02d" % m] = profile[keep]
        rr = sorted(
            [
                r
                for r in tests
                if r["m"] == m and r["t"] == 5800 and r["s"] == 2 and r["sig"]
            ],
            key=lambda r: r["v"],
        )
        idx = np.array([np.argmin(abs(VEL - r["v"])) for r in rr])
        dips = [
            1 - profile[a : b + 1].min() / min(profile[a], profile[b])
            for a, b in zip(idx, idx[1:])
        ]
        sep = min(np.diff([r["v"] for r in rr]), default=np.nan)
        depth = min(dips, default=np.nan)
        row = {
            "m": m,
            "n": len(rr),
            "sep": sep,
            "trough": depth,
            "usable": len(rr) == 3 and sep >= 20 and depth >= 0.15,
        }
        if rr:
            sample = rng.integers(0, len(z), (2000, len(z)))
        if row["usable"]:
            for k, r in zip("abc", sorted(rr, key=lambda r: -r["h"])):
                i = np.argmin(abs(VEL - r["v"]))
                ys = sm[:, i - 3 : i + 4][sample].mean(axis=1)
                q = ys[:, 1:6].argmax(axis=1) + 1
                a, b, c = np.array([ys[np.arange(len(ys)), q + h] for h in [-1, 0, 1]])
                use = (a < b) & (b > c)
                vx = VEL[i] + DV * (q - 3 + 0.5 * (a - c) / (a + c - 2 * b))
                row.update(
                    {
                        "v" + k: r["v"],
                        "sd" + k: np.std(vx[use], ddof=1),
                        "h" + k: r["h"],
                        "fwhm"
                        + k: DV
                        * signal.peak_widths(profile, [i], rel_height=0.5)[0][0],
                    }
                )
        found.append(row)
    return pd.DataFrame(found), pd.DataFrame(curves)


def measure(raw, forecast):
    global S
    S = raw
    paths = [raw / (k + ".fits") for k in sorted(forecast["dp_id"])]
    bf, cov = estimate(target_input(paths), [])
    tests = run_tests(bf)
    summary, profiles = summarize(bf, tests)
    return summary, profiles, pd.DataFrame(tests)


def controls(raw):
    global S
    S = raw
    cases = setup_controls()
    bf, _ = estimate([], cases)
    rows = run_tests(bf)
    numbers = []
    for i, (r, s, stars) in enumerate(cases):
        hits = [
            k
            for k in rows
            if k["m"] == i and k["t"] == 5800 and k["s"] == 2 and k["sig"]
        ]
        numbers.append(
            {
                "m": i,
                "resolution": r,
                "snr": s,
                "n_true": len(stars),
                "n_found": len(hits),
                "speeds": "[" + " ".join(str(x[1]) for x in stars) + "]",
                "peaks": "[" + " ".join(f"{h['v']:.3f}" for h in hits) + "]",
            }
        )
    return pd.DataFrame(numbers), pd.DataFrame(rows)

"""Offline cross-checks on the same BD-07 3537 spectra.

Run python3 frames.py --archive DIRECTORY after the main archive retrieval.
The 510-line comparison uses observed standards. The infrared calcium test
failed. The weaker infrared line test was chosen after seeing that failure.
Neither the offset controls nor the simulations measure a survey false-alarm rate.
"""

import argparse
import csv
import hashlib
from pathlib import Path
import re
from types import SimpleNamespace

import numpy as np
from astropy.io import fits
from scipy.ndimage import gaussian_filter1d as smooth, maximum_filter1d
from scipy.signal import find_peaks

HERE = Path(__file__).resolve().parent
C = 299792.458  # km/s. Every logarithmic grid below has a 1 km/s step.
VC = -9
CA = np.array([8498.02, 8542.09, 8662.14])  # Angstrom in air
OFF = np.r_[-np.arange(250, 1476, 25), np.arange(250, 1476, 25)]
SCAN = np.arange(-140, 141)
CONTROL = VC + OFF[:, None] + np.arange(-4, 5)
LAGS = np.unique(np.r_[np.arange(-180, 181), CONTROL.ravel()])
# HARPS February and April, then FEROS negative and positive Earth corrections.
GROUPS = [[0, 3, 4], [5, 6], [9, 10, 11, 12, 13, 16, 17, 18, 19], [14]]
MAIN = sorted(sum(GROUPS, []))
FEROS = [m for m in MAIN if m >= 9]
DEPTHS = [0, 0.01, 0.02, 0.04, 0.08, 0.12]


def table(name):
    with (HERE / (name + ".csv")).open(encoding="utf-8") as f:
        return list(csv.DictReader(f))


def inputs(directory):
    manifest = {r["file"]: r for r in table("inputs")}

    def checked(name):
        p = directory / name
        data = p.read_bytes()
        assert len(data) == int(manifest[name]["bytes"])
        # ESO can replace a single retrieval timestamp on download.
        i = data.find(b"COMMENT processed by hotfly version ", 0, 500000)
        if i >= 0:
            assert i % 80 == 0 and re.fullmatch(
                rb"COMMENT processed by hotfly version [0-9.]+ on [0-9T:.-]+ UT *",
                data[i : i + 80],
            )
            data = data[:i] + b" " * 80 + data[i + 80 :]
        if hashlib.sha256(data).hexdigest() != manifest[name]["stable_sha256"]:
            raise ValueError(f"Unexpected input: {name}")
        return p

    def spectrum(name, obj):
        with fits.open(checked(name), mode="readonly", memmap=False) as t:
            h = t[0].header
            assert h["OBJECT"] == obj and h["SPECSYS"] == "BARYCENT"
            assert t[1].columns["WAVE"].unit.lower() == "angstrom"
            w, y = (t[1].data[k][0].astype(float) for k in ("WAVE", "FLUX"))
            assert np.all(np.diff(w) > 0)
            return w, y, h

    visits = sorted(table("visits"), key=lambda r: int(r["m"]))
    f = {r["dp_id"]: r for r in table("forecast")}
    moon = {int(r["m"]): r for r in table("moon")}
    assert len(visits) == len(f) == len(moon) == 20
    assert {v["dp_id"] for v in visits} == set(f)
    assert [i for i, v in enumerate(visits) if f[v["dp_id"]]["use"] == "screen"] == [
        14,
        19,
    ]
    ab = np.array([[float(f[v["dp_id"]][k]) for k in ("va", "vb")] for v in visits])
    sn = np.array([float(v["snr"]) for v in visits])
    assert (
        np.flatnonzero((abs(ab - VC).min(axis=1) >= 38) & (sn >= 30)).tolist() == MAIN
    )
    raw, earth = [], []
    for m, v in enumerate(visits):
        w, y, h = spectrum(v["dp_id"] + ".fits", "A130406")
        assert int(v["m"]) == m and h["PROG_ID"] == v["progid"]
        assert abs(h["MJD-OBS"] - float(v["mjd"])) < 0.0001
        assert h["INSTRUME"] == ("HARPS" if m < 9 else "FEROS")
        raw.append((w, y))
        earth.append(h.get("ESO DRS BERV", h.get("ESO DRS BARYCORR")))
    np.testing.assert_allclose(
        earth, [float(moon[m]["berv"]) for m in range(20)], atol=0.001
    )
    solar = np.array([float(moon[m]["sunref_rv"]) for m in range(20)])
    names = sorted(n for n, r in manifest.items() if r["role"] == "standard")
    standards = [
        spectrum(n, obj)[:2]
        for n, obj in zip(names, ["HIP79672", "HD10700"], strict=True)
    ]
    model = [
        fits.getdata(checked(n)).astype(float) for n in ("phwave.fits", "ph5000.fits")
    ]
    return SimpleNamespace(
        raw=raw,
        earth=np.array(earth),
        solar=solar,
        ab=ab,
        sn=sn,
        standards=standards,
        model=model,
    )


def grid(lo, hi, pad):
    return lo * np.exp(np.arange(-pad, np.ceil(C * np.log(hi / lo)) + pad + 1) / C)


def normalize(x, y):
    """Use a local 90th percentile in each 50 Angstrom band."""
    bins = np.flatnonzero(np.diff(x // 50)) + 1
    return np.concatenate([a / np.quantile(a, 0.9) for a in np.split(y, bins)]).clip(
        0, 1.3
    )


def contrast(y):
    """The mean of both wings 10 to 14 km/s away, minus the central flux."""
    # The outer 14 samples of each padded spectrum are never used.
    return (
        sum(np.roll(y, j, axis=-1) + np.roll(y, -j, axis=-1) for j in range(10, 15))
        / 10
        - y
    )


def binary_peaks(profile, velocities, expected, threshold):
    peaks = velocities[find_peaks(profile, height=threshold)[0]]
    return all(np.any(abs(peaks - x) <= 12) for x in expected)


def frames(p, data, groups=GROUPS):
    """For each offset take the weakest group average in the proposed frame."""

    def score(motion):
        idx = np.searchsorted(LAGS, SCAN + np.rint(motion).astype(int)[:, None])
        q = p[np.arange(20)[:, None], idx]
        return np.minimum.reduce([q[g].mean(axis=0) for g in groups])

    return [score(v) for v in (np.zeros(20), data.earth, data.solar)]


def optical_rule(p, data, report=False):
    star, earth, moon = frames(p, data)
    fixed = star[VC + 140]
    worst = np.minimum.reduce([p[g].mean(axis=0) for g in GROUPS])
    shifted = worst[np.searchsorted(LAGS, CONTROL)].max(axis=1)
    profiles = p[:, np.searchsorted(LAGS, SCAN)]
    positive = sum(profiles[m, VC + 140] > 0 for m in MAIN)
    near = sum(np.any(abs(SCAN[find_peaks(profiles[m])[0]] - VC) <= 4) for m in MAIN)
    pair = sum(binary_peaks(profiles[m], SCAN, data.ab[m], 0.006) for m in MAIN)
    best = SCAN[star.argmax()]
    if report:
        print(
            "The 15 optical visits include the two used to choose the target (m=14, 19)."
        )
        print(
            f"{positive}/15 positive at -9, {near}/15 nearby maxima, {pair}/15 binary pairs"
        )
        print(
            f"Weakest group score at -9 is {fixed:.8f}. Best common velocity is {best} km/s."
        )
        print(f"{sum(shifted >= fixed)}/100 displaced controls reach the fixed score.")
        print(
            "Subset                         fixed -9     Earth max  offset    Moon max  offset"
        )
        for label, groups in [
            ("All 15 including selectors", GROUPS),
            ("13 originally reserved", GROUPS[:2] + [GROUPS[2][:-1]]),
            ("HARPS", GROUPS[:2]),
            ("FEROS", GROUPS[2:]),
            ("8 reserved FEROS only", [GROUPS[2][:-1]]),
        ]:
            s, e, r = frames(p, data, groups)
            print(
                f"{label:27} {s[VC+140]:.8f}   {e.max():.8f} {SCAN[e.argmax()]:5}"
                f"    {r.max():.8f} {SCAN[r.argmax()]:5}"
            )
        # The last row has one group. Check whether the maximizing Earth offset
        # lands on A or B in these eight spectra. This is a sensitivity check.
        assert e.max() > s[VC + 140] and SCAN[e.argmax()] == -66
        print(
            "The eight reserved FEROS visits form one group. There Earth scores higher at -66 km/s."
        )
        np.testing.assert_allclose(
            [fixed, earth.max(), moon.max(), shifted.max()],
            [0.025726006, 0.000850946, 0.000978695, 0.001450477],
            atol=2e-8,
        )
        assert positive == near == pair == 15 and best == -8
    return (
        fixed >= 0.004
        and fixed > max(earth.max(), moon.max(), shifted.max())
        and abs(best - VC) <= 4
        and positive >= 13
        and near >= 12
        and pair >= 12
    )


def ranked_peaks(p, data):
    """Descriptive check after testing. No fitted spectra or removal of A or B."""
    v = np.arange(-180, 181)
    n = overlap = 0
    print(
        "Three largest separated peaks, labeled by velocity order after detection (km/s)"
    )
    print(" m    A    B    C   D(-9)")
    for m in MAIN:
        q = p[m, np.searchsorted(LAGS, v)]
        loc = find_peaks(q, distance=20)[0]
        loc = loc[abs(v[loc]) <= 140]
        target = np.r_[data.ab[m], VC]
        best = np.sort(v[loc[np.argsort(-q[loc])[:3]]])
        abc = best[np.argsort(np.argsort(target))]
        n += int(np.all(abs(abc - target) <= [12, 12, 4]))
        if m in GROUPS[2][:-1]:
            trial = round(data.earth[m]) - 66
            overlap += int(np.min(abs(abc[:2] - trial)) <= 3)
        print(f"{m:2} {abc[0]:4} {abc[1]:4} {abc[2]:4}   {q[180+VC]:.6f}")
    print(
        f"Ranked matches {n}/15. The -66 offset falls within 3 km/s of A or B in {overlap}/8."
    )
    assert n == 15 and overlap == 5


def bootstrap(sums, counts, data):
    """Conditional sensitivity. Resample 50 Angstrom blocks jointly for all visits."""
    rng = np.random.default_rng(270101)
    size = len(counts)
    draws = rng.integers(size, size=(2000, size))
    weights = np.array([np.bincount(r, minlength=size) for r in draws])
    weights = weights / (weights @ counts)[:, None]

    def weakest(motion):
        idx = np.searchsorted(LAGS, SCAN + np.rint(motion).astype(int)[:, None])
        q = np.take_along_axis(sums, idx[:, None, :], axis=2)
        return np.minimum.reduce([weights @ q[g].mean(axis=0) for g in GROUPS])

    fixed = weakest(np.zeros(20))[:, VC + 140]
    print(f"Conditional 2.5/50/97.5 percentiles from 2,000 resamples of {size} blocks")
    for label, motion in [
        ("Fixed score", None),
        ("Gap above Earth", data.earth),
        ("Gap above Moon", data.solar),
    ]:
        a = fixed if motion is None else fixed - weakest(motion).max(axis=1)
        print(label, np.quantile(a, [0.025, 0.5, 0.975]).round(6).tolist())


def calibrate(data, standards, sample):
    """Use the same binary and noise in each of seven scenarios per draw."""
    rng = np.random.default_rng(270102)
    x = np.arange(len(standards[0]))
    counts = np.zeros(7, dtype=int)
    for _ in range(12):
        trials = np.zeros((7, 20, len(LAGS)))
        for m in MAIN:

            def at(star, velocity, width):
                z = smooth(standards[star], np.hypot(width, 2.4 if m >= 9 else 0))
                return np.interp(x - velocity, x, z)

            a, b = data.ab[m] + rng.uniform(-6, 6, 2)
            noise = smooth(rng.standard_normal(len(x)), 0.8)
            noise /= noise.std() * data.sn[m]
            base = 0.65 * at(0, a, 8) + 0.25 * at(1, b, 6) + 0.10 + noise
            c = at(0, VC, 2) - 1
            extra = [c * f for f in (0, 0.025, 0.05, 0.075, 0.10)]
            extra += [(at(0, v[m], 2) - 1) * 0.10 for v in (data.earth, data.solar)]
            for k, added in enumerate(extra):
                trials[k, m] = sample((base + added).clip(0, 1.3)).mean(axis=0)
        counts += np.array([optical_rule(p, data) for p in trials], dtype=int)
    print(
        "Passes in 12 trials each (AB, C at .025/.050/.075/.100, Earth, Moon)",
        counts.tolist(),
    )
    assert counts.tolist() == [0, 5, 10, 12, 12, 0, 0]


def optical(data):
    x = grid(4380, 5240, 2000)

    def flux(spectrum, velocity=0):
        w, y = spectrum
        z = np.interp(x, w * np.exp(-velocity / C), y)
        assert np.all(np.isfinite(z) & (z > 0))
        return normalize(x, z)

    # Nominal shifts of the standards to their approximate rest wavelengths.
    standards = [flux(s, v) for s, v in zip(data.standards, (12, -17))]
    hip, hd = smooth(np.array(standards), 1.5, axis=-1)
    k = find_peaks(-hip, prominence=0.20, distance=30)[0]
    region = ((x >= 4380) & (x < 4790)) | ((x >= 4930) & (x < 5240))
    k = k[region[k] & (contrast(hip)[k] >= 0.16) & (contrast(hd)[k] >= 0.10)]
    assert len(k) == 510
    print(f"The two standards share {len(k)} selected line positions.")
    loc = k[:, None] + LAGS

    def sample(y):
        return contrast(smooth(y, 1.5)).clip(-0.15, 0.15)[loc]

    calibrate(data, standards, sample)
    _, starts, counts = np.unique(x[k] // 50, return_index=True, return_counts=True)
    sums = np.stack(
        [np.add.reduceat(sample(flux(s)), starts, axis=0) for s in data.raw]
    )
    p = sums.sum(axis=1) / counts.sum()
    passed = optical_rule(p, data, report=True)
    assert passed
    ranked_peaks(p, data)
    bootstrap(sums, counts, data)
    # Positive control at the terrestrial oxygen band. Sign is second minus first.
    wave = grid(6868, 6895, 0)[:-1]
    lags = np.arange(-50, 51)
    for i, j in [(0, 6), (14, 18)]:

        def band(m, lag):
            z = np.interp(wave * np.exp(lag / C), *data.raw[m])
            z -= z.mean()
            return z / np.linalg.norm(z)

        ref = band(i, 0)
        shift = lags[np.argmax([ref @ band(j, lag) for lag in lags])]
        expected = data.earth[j] - data.earth[i]
        print(
            f"Oxygen from m={i} to {j} shifted by {shift} km/s, expected {expected:.2f} km/s."
        )
        assert abs(shift - expected) <= 2


def calcium(data):
    """Fixed triplet wavelengths. Normalize each line within +/-220 km/s."""
    v = np.arange(-220, 221)
    shifts = np.r_[0, OFF]
    wave = CA[None, :, None] * np.exp((v + shifts[:, None])[:, None, :] / C)
    lines, gaps = [], []
    for m in FEROS:
        w, y = data.raw[m]
        good = np.isfinite(y) & (y > 0)
        # Interpolate for the original test, but also check the gap at 8542 A.
        z = np.interp(wave, w[good], y[good])
        lines.append((z / np.quantile(z, 0.90, axis=-1, keepdims=True)).clip(0, 1.3))
        gaps.append(np.min(abs(C * np.log(w[~good] / CA[1]) - VC)))
    print(
        f"In the 8542 line, the nearest gap is {min(gaps):.2f} km/s from the tested center."
    )
    # Axes are visit, shift, line, velocity. Do not clip signed calcium contrasts.
    delta = np.arange(-6, 7)
    d = contrast(smooth(np.array(lines), 1.5, axis=-1))[..., 220 + VC + delta]
    measured = d[:, 0, :, 6]
    fixed = measured.mean()
    positive = sum(measured.mean(axis=1) > 0)
    avg = d.mean(axis=(0, 2))
    stronger = sum(avg[1:, 2:11].max(axis=1) >= fixed)
    print("Calcium line means at -9", measured.mean(axis=0).round(7).tolist())
    print(
        f"Calcium mean {fixed:.8f}, positive {positive}/10, controls at least as large {stronger}/100"
    )
    passed = (
        np.all(measured.mean(axis=0) > 0)
        and positive >= 7
        and fixed >= 0.01
        and find_peaks(avg[0])[0].size > 0
        and stronger <= 5
    )
    assert not passed and positive == 4 and stronger == 94
    np.testing.assert_allclose(fixed, -0.007986728, atol=2e-8)
    print("FAILED the calcium test.")
    # Sensitivity to an ideal Gaussian dip, before the comparison to other controls.
    pulse = -contrast(smooth(np.exp(-0.5 * ((v - VC) / 4) ** 2), 1.5))[220 + VC + delta]
    hits = []
    for depth in DEPTHS:
        z = d[:, 1:] + depth * pulse
        center = z[..., 6]
        local = np.array([find_peaks(a)[0].size > 0 for a in z.mean(axis=(0, 2))])
        ok = (center.mean(axis=0).min(axis=1) > 0) & (
            (center.mean(axis=2) > 0).sum(axis=0) >= 7
        )
        hits.append(int(sum(ok & local & (center.mean(axis=(0, 2)) >= 0.01))))
    print(f"Calcium injection recoveries per 100 offsets at depths {DEPTHS} are {hits}")
    assert hits == [1, 31, 81, 93, 98, 100]


def weak_lines(data):
    """Post-failure comparison outside +/-500 km/s of each triplet line."""
    x = grid(8000, 8900, 1900)
    vacuum, model = data.model
    sel = (vacuum > 7800) & (vacuum < 9100)
    w = vacuum[sel]
    s = (1e4 / w) ** 2
    air = w / (1 + 1e-8 * (8342.13 + 2406030.0 / (130 - s) + 15997.0 / (38.9 - s)))
    template = smooth(normalize(x, np.interp(x, air, model[sel])), 3)
    k = find_peaks(-template, prominence=0.12, distance=35)[0]
    k = k[(x[k] >= 8000) & (x[k] < 8900) & (contrast(template)[k] >= 0.10)]
    k = k[abs(C * np.log(x[k, None] / CA)).min(axis=1) > 500]
    assert len(k) == 125
    bad = np.zeros(len(x), bool)
    profiles = []
    for m in range(9, 20):  # Coverage must be good on all eleven FEROS visits.
        w, y = data.raw[m]
        good = np.isfinite(y) & (y > 0)
        bad |= np.interp(x, w, (~good).astype(float)) > 0
        if m in FEROS:
            z = normalize(x, np.interp(x, w[good], y[good]))
            profiles.append(contrast(smooth(z, 1.5)))
    k = k[~maximum_filter1d(bad, size=361)[k]]
    assert len(k) == 120
    v = np.arange(-150, 151)
    d = np.array(profiles)
    p = d[:, k[:, None] + v].clip(-0.15, 0.15).mean(axis=1)
    avg = p.mean(axis=0)
    fixed = avg[150 + VC]
    peaks = v[find_peaks(avg)[0]]
    near = peaks[np.argmin(abs(peaks - VC))]
    positive = sum(p[:, 150 + VC] > 0)
    pairs = sum(binary_peaks(row, v, data.ab[m], 0.004) for row, m in zip(p, FEROS))
    delta = np.arange(-5, 6)
    pulse = -contrast(smooth(np.exp(-0.5 * (v / 4) ** 2), 1.5))[150 + delta]
    reject = maximum_filter1d(bad, size=49)
    hits = np.zeros(len(DEPTHS), int)
    stronger = 0
    for offset in OFF:
        idx = k + VC + offset
        idx = idx[~reject[idx]]
        assert len(idx) >= 30
        controls = d[:, idx[:, None] + delta]
        for j, depth in enumerate(DEPTHS):
            z = (controls + depth * pulse).clip(-0.15, 0.15).mean(axis=1)
            mean = z.mean(axis=0)
            if depth == 0:
                stronger += int(mean[1:-1].max() >= fixed)
            if mean[5] >= 0.005 and sum(z[:, 5] > 0) >= 8 and find_peaks(mean)[0].size:
                hits[j] += 1
    print(
        "Post-failure check with 120 of 125 weaker PHOENIX lines, 8000 to 8900 Angstrom"
    )
    print(
        f"Mean at -9 is {fixed:.8f}, nearby maximum {near} km/s, positive {positive}/10"
    )
    print(f"Binary pairs {pairs}/10, controls at least as large {stronger}/100")
    print(
        f"Weak-line injection recoveries per 100 offsets at depths {DEPTHS} are {hits.tolist()}"
    )
    passed = (
        fixed >= 0.005
        and positive >= 8
        and abs(near - VC) <= 4
        and stronger <= 5
        and pairs >= 7
    )
    assert passed and positive == pairs == 10 and stronger == 0 and near == -7
    np.testing.assert_allclose(fixed, 0.015242916, atol=2e-8)
    assert hits.tolist() == [0, 96, 100, 100, 100, 100]


def main():
    if not __debug__:
        raise RuntimeError("Run without -O so numerical checks are active.")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--archive",
        required=True,
        type=Path,
        help="directory with the verified FITS files",
    )
    data = inputs(parser.parse_args().archive)
    optical(data)
    calcium(data)
    weak_lines(data)
    print("These checks reuse the same spectra. The calcium failure stands.")


if __name__ == "__main__":
    main()

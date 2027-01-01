"""Diagnostic of a failed held-spectrum comparison in HD 333425.
Only the line profiles use a strict early and late split here. The ground clock
and this test were chosen after the failure was seen.
"""

import argparse
from pathlib import Path
import numpy as np
from scipy.ndimage import gaussian_filter1d
from verify import read_spectra, REFERENCE, targets, rest, waveform, EDGE, DV
from verify_fourier import rest_fit, prior, predict
from ground import prepare
from ground_orbit import estimate
from ground_predict import predict as delay


def periastron(t, clock):
    p, e, t0, w, h = clock[:5]
    m = (t - t0) * 2 * np.pi / p
    E = m + e * np.sin(m)
    for _ in range(10):
        E -= (E - e * np.sin(E) - m) / (1 - e * np.cos(E))
    a = np.arctan2(np.sqrt(1 - e * e) * np.sin(E), np.cos(E) - e)
    return np.cos(a + np.radians(w)) + e * np.cos(np.radians(w))


def fit(kind):
    a = estimate(prepare(85, kind))
    assert a["success"]
    return [
        a[k]
        for k in ("period", "ecc", "periastron", "omega", "K", "zero", "phase", "slope")
    ]


def main(folder, n):
    r = next(r for r in targets() if r.tic == "244286141")
    d = read_spectra(folder, r.source_id)
    u, x = waveform(d.t, r)
    assert len(d.t) == 26
    early = np.arange(len(d.t)) < 13
    far = ~early & (abs(x) > 0.52)
    assert sum(far) == 5
    ref = read_spectra(folder, REFERENCE)
    sun = np.median(rest(ref, np.full(len(ref.t), 11.6)), axis=0)
    freq = np.fft.rfftfreq(len(EDGE), DV)
    keep = (freq >= 1 / 450) & (freq <= 1 / 40)
    omega = 2 * np.pi * freq[keep]
    window = np.sin(np.clip((EDGE - 16.0) / 32.0, 0.0, 1.0) * np.pi / 2) ** 2

    def transform(flux):
        return np.fft.rfft(flux * window, axis=-1, norm="ortho")[..., keep]

    def fmt(width):
        return transform(gaussian_filter1d(sun, width / DV))

    def problem(cl=None, K=r.K, alt=False, zero=False):
        if cl is None:
            primary, spin, B = u, x, -0.72 * u
        else:
            v = periastron(d.t, cl)
            primary = K * v
            B = -cl[4] * v
            ph = (
                d.t - r.reference_time - delay(d.t, 0, cl) / 86400
            ) * r.frequency - r.derived_primary_ecl_phase
            spin = np.sin(2 * np.pi * ph)
        if zero:
            B = np.zeros_like(u)
        kp, km, wp, wm = (100, 100, 12, 12) if alt else (89, 101, 20, 9)
        Y = transform(rest(d, primary + r.gamma)).T
        speeds = np.column_stack([primary, B - km * spin, B + kp * spin])
        solar = np.column_stack([fmt(r.vbroad / 2), fmt(wm), fmt(wp)])
        design = np.exp(
            -1j * omega[:, None, None] * (speeds - primary[:, None])[None, :, :]
        )
        return Y, design, solar, primary

    def pred(y, design, solar, mask, cols):
        D = design[:, :, cols]
        train = (y[:, mask], D[:, mask], d.w[mask])
        P = prior(*train, solar[:, cols])
        sp = rest_fit(*train, P)
        return predict(D, sp)

    def assess(pro):
        y, design, solar, primary = pro
        losses = np.array(
            [
                2
                * d.w
                * np.sum(abs(y - pred(y, design, solar, early, col)) ** 2, axis=0)
                for col in ([0, 1], [0, 2], [0, 1, 2])
            ]
        )
        change = losses[:2] - losses[2]
        late = change[:, ~early].sum(1)
        v = change[:, far].sum(1)
        omit = (v[:, None] - change[:, far] > 0).sum(1)
        return np.r_[late, v, omit], bool(
            np.all(late > 0) & np.all(v > 0) & np.all(omit >= 4)
        )

    orig = problem()
    old, _ = assess(orig)
    np.testing.assert_allclose(
        old[:4], [29.733959, 7.382328, -7.172421, -4.635337], atol=0.0002
    )
    print("Model, (ABC vs AB, AC) all later, separated, positive deletions, pass")
    for label, cl in (
        ("catalogue", None),
        ("sub_ref", fit("sub_ref")),
        ("default", fit("default")),
    ):
        print(label, None if cl is None else list(map(float, cl)))
        for K in ([r.K] if cl is None else [r.K, *range(12, 20)]):
            for alt in (False, True):
                for zero in (False, True):
                    g, ok = assess(problem(cl, K, alt, zero))
                    print(
                        label,
                        round(K, 2),
                        "equal" if alt else "early",
                        "zero" if zero else "moving",
                        *np.round(g, 3),
                        ok
                    )
    if n == 0:
        return
    rng = np.random.default_rng(333425)
    now = problem(fit("sub_ref"))
    y, D, S, a = now
    # Retain empirical noise structure within each visit, drawing visits with
    # replacement among ones with equal numbers of spectra and randomizing signs.
    res = (y - pred(y, D, S, np.ones_like(early), [0, 1, 2])) * np.sqrt(d.w)
    blocks = [np.where(d.visit == k)[0] for k in np.unique(d.visit)]
    pool = {
        l: np.array([b for b in blocks if len(b) == l]) for l in set(map(len, blocks))
    }
    adj = np.exp(-1j * omega[:, None] * (a - u)[None, :])
    for amps in (
        [0.5, 0.18, 0],
        [0.5, 0, 0.18],
        [0.5, 0.08, 0.08],
        [0.5, 0.15, 0.15],
        [0.5, 0.25, 0.25],
    ):
        planted = np.sum(D * (S * np.array(amps)[None, :])[:, None, :], axis=2)
        trials = []
        for j in range(n):
            z = np.empty_like(res)
            for b in blocks:
                ix = pool[len(b)]
                z[:, b] = res[:, ix[rng.integers(len(ix))]] * rng.choice([-1, 1])
            z = z / np.sqrt(d.w) + planted
            trials.append(
                [assess((v, *pr[1:]))[1] for v, pr in [(z * adj, orig), (z, now)]]
            )
        print(
            "planted",
            amps,
            "N",
            n,
            "pass catalogue,ground",
            np.sum(trials, axis=0),
            flush=True,
        )


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--spectra", type=Path, required=True)
    p.add_argument("--trials", type=int, default=0)
    opt = p.parse_args()
    main(opt.spectra, opt.trials)

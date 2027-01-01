"""Audit BD-07 3537 from the attached tables, or refit the public spectra.

The default mode is offline. See README.md for raw-data and figure options.
"""

import argparse
import os

for var in (
    "OPENBLAS_NUM_THREADS",
    "MKL_NUM_THREADS",
    "OMP_NUM_THREADS",
    "BLIS_NUM_THREADS",
):
    os.environ[var] = "1"
from pathlib import Path
import numpy as np
import pandas as pd
import orbit

HERE = Path(__file__).resolve().parent


def read(name):
    return pd.read_csv(HERE / (name + ".csv"))


def compare(frame, name, atol=2e-6):
    ref = read(name)
    assert frame.shape == ref.shape, (name, frame.shape, ref.shape)
    for k in ref.columns:
        if np.issubdtype(ref[k].dtype, np.number):
            np.testing.assert_allclose(
                frame[k],
                ref[k],
                rtol=3e-6,
                atol=atol,
                equal_nan=True,
                err_msg=name + " / " + k,
            )
        else:
            assert (
                frame[k].fillna("").astype(str).to_list()
                == ref[k].fillna("").astype(str).to_list()
            ), (name, k)
    print("Compared", name, len(ref), "rows", flush=True)


def decision(d):
    """Fixed rule for each reserved exposure. The two screening spectra are never counted here."""
    return (
        (d.peak - d.vc).abs().le(8)
        & (d.amp >= 0.010)
        & (d.z >= 9)
        & (d.npos >= 20)
        & (d.ratio >= 5)
        & (d.bz >= 5)
        & (d.rz >= 5)
        & ((d.bv - d.rv).abs() <= 4.5)
        & (d.sep >= 24)
        & (d.f3 >= 0.013)
        & ((d.v3 - d.peak).abs() <= 3)
        & (d.s3 < 10)
        & d.ok
        & (d.z > d.ctrl_max)
        & ((d.v1 - d.v3).abs() >= 24)
        & ((d.v2 - d.v3).abs() >= 24)
    )


def confirm():
    f = read("forecast")
    assert set(f.sid) == {3628057800913942016} and f.dp_id.nunique() == len(f) == 20
    assert (f.use == "reserve").sum() == 18
    pred = orbit.reconstruct(f)
    cols = "va vb vc berv malt phase margin".split()
    np.testing.assert_allclose(f[cols], pred[cols], rtol=0, atol=0.002)
    v = read("visits")
    assert v.dp_id.tolist() == sorted(f.dp_id)
    m = read("measurements")
    g = f.merge(m, on="dp_id", validate="one_to_one", suffixes=("_pred", "")).merge(
        v[["m", "dp_id", "date_obs"]], on="dp_id", validate="one_to_one"
    )
    assert len(g) == 20 and (g.berv - g.berv_pred).abs().max() < 0.35
    offsets = read("offsets")
    assert (offsets.groupby("dp_id").size() == 52).all() and len(offsets) == 1040
    np.testing.assert_allclose(
        g.ctrl_max, g.dp_id.map(offsets.groupby("dp_id").z.max())
    )
    assert np.array_equal(decision(g), g.pass_all)
    d = g.query('use=="reserve"').copy()
    d["eligible"] = (d.margin >= 38) & (d.snr >= 30)
    d["clear"] = (
        ((d.v3 - d.berv).abs() > 9)
        & (d.v3.abs() > 4)
        & ((d.phase < 0.5) | (d.malt < 0))
    )
    assert d.eligible.sum() == 13
    for name in ["FEROS", "HARPS"]:
        r = d[d.ins == name]
        primary = r[r.eligible]
        passed = primary[primary.pass_all]
        assert len(r) == 9
        assert len(passed) >= (6 if name == "FEROS" else 4)
        assert (
            passed.night.nunique() >= 4
            and passed.loc[passed.clear, "night"].nunique() >= 2
        )
        assert passed.v1.min() < -45 and passed.v1.max() > 20
        assert (
            abs(passed.v3.median() + 9.0) <= 5
            and passed.v3.max() - passed.v3.min() <= 10
        )
        assert passed.f3.median() >= 0.025 and passed.z.median() >= 12
        print(
            name,
            "passed",
            len(passed),
            "of",
            len(primary),
            "selected on",
            passed.night.nunique(),
            "nights",
        )
    assert d.loc[d.eligible, "pass_all"].all()
    assert d.loc[~d.eligible, "pass_all"].sum() == 2
    print(
        "Other reserved exposures passing:",
        d.loc[~d.eligible, "pass_all"].sum(),
        "of 5",
    )
    c = read("calibration")
    assert c.groupby("f").rec.sum().tolist() == [0, 8, 35, 39]
    print("Injected recoveries per 39 cases:", c.groupby("f").rec.sum().to_dict())
    return f, v, g


def independent(g):
    trials = read("trials")
    assert len(trials) == 689
    p = read("blind_peaks")
    sig = trials[(trials.t == 5800) & (trials.s == 2) & (trials.sig == 1)]
    assert np.array_equal(p.n, sig.groupby("m").size().reindex(p.m, fill_value=0))
    assert np.array_equal(p.usable, (p.n == 3) & (p.sep >= 20) & (p.trough >= 0.15))
    obs = g.rename(columns={"va": "ga", "vb": "gb", "vc": "gc"}).merge(
        p, on="m", validate="one_to_one"
    )
    assert set(obs.loc[obs.usable, "dp_id"]) == set(g.loc[g.pass_all, "dp_id"])
    t = obs.loc[obs.usable].merge(
        read("moon")[["m", "sunref_rv"]], on="m", validate="one_to_one"
    )
    assert len(t) == 17 and t.night.nunique() == 15
    for r in t.itertuples():
        found = sig.loc[sig.m == r.m].sort_values("h", ascending=False)
        np.testing.assert_allclose(found.v, [r.va, r.vb, r.vc])
    print(
        "Blind recovery:",
        t.groupby("ins").size().to_dict(),
        "over",
        t.night.nunique(),
        "observing nights",
    )
    print("Third velocities (km/s):", t.vc.min(), t.vc.max())
    print("Median difference between methods (km/s):", (t.vc - t.v3).abs().median())
    print(
        "Maximum errors against binary forecast (km/s):",
        (t.va - t.ga).abs().max(),
        (t.vb - t.gb).abs().max(),
    )
    assert (t.va - t.ga).abs().max() < 7.44 and (t.vb - t.gb).abs().max() < 7.64
    assert (t.vc - t.v3).abs().max() < 0.52
    assert (t.vc - t.sunref_rv).abs().min() > 8.25
    lines = read("lines")
    assert len(lines) == 68 and set(lines.m) == set(t.m) and lines.contrast.min() > 0
    np.testing.assert_allclose(lines.core - lines.wings, lines.contrast)
    old = t.merge(read("previous"), on="m", validate="one_to_one")
    assert len(old) == 6 and old.vc.between(old.low, old.high).all()
    assert (
        not old.va.between(old.low, old.high).any()
        and not old.vb.between(old.low, old.high).any()
    )
    assert (
        min((old.drs_kms - old.va).abs().min(), (old.drs_kms - old.vb).abs().min())
        > 33.0
    )
    print(
        "HARPS pipeline vs C, maximum difference (km/s):",
        (old.drs_kms - old.vc).abs().max(),
    )
    assert (old.drs_kms - old.vc).abs().max() < 0.304
    syn = read("blind_controls")
    assert (syn.n_true <= 2).sum() == 14 and not (
        (syn.n_true <= 2) & (syn.n_found > syn.n_true)
    ).any()
    for (instrument, clipped), a in read("earth").groupby(
        ["instrument", "mask_spikes"]
    ):
        assert len(a) == 19 and a.lag_C.abs().max() <= 1
        score = a.ABC.sum() / a.AB.sum()
        earth = a.ABearth.sum() / a.AB.sum()
        print(
            instrument,
            "masked" if clipped else "as observed",
            "ABC and AB+Earth relative error",
            round(score, 5),
            round(earth, 5),
        )
        if instrument == "FEROS" and not clipped:
            assert earth < score
            print("FAILED planned FEROS comparison. AB+Earth has less pooled error.")
        else:
            assert score < earth
    for instrument, a in read("transfer").groupby("instrument"):
        print(
            instrument,
            "cross-instrument error reduction (%)",
            round(100 * (1 - a.C.sum() / a.base.sum()), 2),
            "improved bands",
            int((a.C < a.base).sum()),
        )
        assert a.C.sum() < a.base.sum() and a.C_as_T.sum() >= a.base.sum()


def refit(raw, f, visits):
    import spectra, blind, earth, lines

    values, off = spectra.measure(raw)
    compare(values, "measurements", 0.003)
    compare(off, "offsets", 0.003)
    compare(spectra.controls(raw), "calibration", 0.008)
    compare(orbit.reflected(visits, raw), "moon", 0.002)
    peaks, profiles, trials = blind.measure(raw, f)
    compare(peaks, "blind_peaks")
    compare(profiles, "profiles")
    compare(trials, "trials")
    cases, _ = blind.controls(raw)
    compare(cases, "blind_controls")
    compare(lines.run(raw, visits, peaks), "lines")
    s, t = earth.run(raw, visits, peaks)
    compare(s, "earth")
    compare(t, "transfer")
    print("Archive measurements reproduced.")


def main():
    if not __debug__:
        raise RuntimeError("Run Python without -O so checks are active.")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--archive", type=Path, help="directory for the ESO spectra and PHOENIX models"
    )
    parser.add_argument(
        "--download",
        action="store_true",
        help="fetch missing inputs into the archive directory",
    )
    parser.add_argument(
        "--history",
        action="store_true",
        help="also check HARPS-RVBank against the original ESO files",
    )
    parser.add_argument("--figure", type=Path, help="write the figure as a WebP")
    args = parser.parse_args()
    if (args.download or args.history) and not args.archive:
        parser.error("Pass --archive DIRECTORY for a raw-data check")
    f, visits, g = confirm()
    independent(g)
    if args.archive:
        import archive

        archive.verify(args.archive, args.download, args.history)
        if args.history:
            archive.check_windows(args.archive)
        refit(args.archive, f, visits)
    if args.figure:
        from figure import draw

        draw(args.figure)
    print("Checks complete. See TESTS.md for limitations.")


if __name__ == "__main__":
    main()

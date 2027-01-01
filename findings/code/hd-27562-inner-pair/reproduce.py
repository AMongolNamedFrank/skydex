"""Reproduce the HD 27562 report at table or raw-spectra level."""

import argparse
from pathlib import Path
import numpy as np
import pandas as pd
from archive import HERE, verify
import clockfit, gaia, feros


def check(tag, out):
    p = pd.read_csv(HERE / (tag + "Result.csv"))
    if not np.array_equal(p.tid.values, out.tid.values):
        raise ValueError("Transit mismatch")
    z = np.stack([gaia.pred(t, a) for t, a in zip(out.t, out.pa)])
    np.testing.assert_allclose(z, p[["a", "b", "c"]], atol=1.0e-6, rtol=0.0)
    sep = np.diff(np.sort(z, axis=1), axis=1).min(axis=1)
    mask = (~out.ct) & (out.n > 780) & (sep >= 30)
    np.testing.assert_array_equal(mask, p.eligible)
    for r in ["ca", "met", "all"]:
        v = out[[r + str(j) for j in [1, 2, 3]]].values
        errors = abs(np.sort(v, axis=1) - np.sort(z, axis=1)).max(axis=1)
        np.testing.assert_allclose(errors, p[r + "err"], atol=1.0e-5, rtol=0.0)
        np.testing.assert_allclose(
            out[r + "score"], p[r + "score"], atol=0.002, rtol=0.0
        )
        np.testing.assert_allclose(out[r + "min"], p[r + "min"], atol=0.0002, rtol=0.0)
    hits = (
        (out.allerr <= 12)
        & (out.allmin >= 0.09)
        & (out.cascore >= 3)
        & (out.metscore >= 3)
        & mask
    )
    np.testing.assert_array_equal(hits, p["pass"].eq(True))
    times = out.t[hits].values
    print(
        tag,
        "pass",
        sum(hits),
        "eligible",
        sum(mask),
        "of",
        len(out),
        "total; groups >=1 d apart",
        1 + sum(np.diff(times) >= 1),
        "max error",
        out.allerr[mask].max(),
    )
    if tag == "late":
        if (
            3 * sum(hits) < 2 * sum(mask)
            or not np.any(np.diff(times) >= 1)
            or not np.any(hits & (out.db == 0))
        ):
            raise ValueError("Holdout criteria failed")


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--cache", type=Path, help="Directory for local raw data")
    p.add_argument(
        "--download", action="store_true", help="Retrieve missing public inputs"
    )
    p.add_argument(
        "--controls", action="store_true", help="Repeat conditional injection checks"
    )
    args = p.parse_args()
    if (args.download or args.controls) and args.cache is None:
        p.error("--cache required")
    y = pd.read_csv(HERE / "feros.csv").values
    d = pd.read_csv(HERE / "earlyFits.csv")
    results = [pd.read_csv(HERE / (tag + "Result.csv")) for tag in ["early", "late"]]
    if args.cache is not None:
        verify(args.cache, args.download)
        m = feros.measure(args.cache)
        np.testing.assert_allclose(m, y, rtol=0, atol=0.002)
        y = m
        a = gaia.parts(args.cache)
        k = gaia.genfits(a[0])
        np.testing.assert_allclose(k, d, rtol=0, atol=0.005)
        d = k
        results = [gaia.run(v) for v in a]
    else:
        print("Table replay only. Supply --cache for raw observations.")
    print("FEROS three-component fitted RVs (km/s)", y[:, 4])
    t = d.t.values
    z = clockfit.run(t, d.a.values, d.b.values)
    print(
        "Gaia early only, projected FEROS primary (km/s)",
        z[3]
        + z[1] * np.sin((clockfit.ft - 2200) * 2 * np.pi / z[0])
        + z[2] * np.cos((clockfit.ft - 2200) * 2 * np.pi / z[0]),
    )
    x = clockfit.run(
        np.r_[t, clockfit.ft],
        np.r_[d.a, round(y[0, 4], 3)],
        np.r_[d.b, round(y[1, 4], 3)],
    )
    np.testing.assert_allclose(
        x, np.loadtxt(HERE / "orbit.csv", skiprows=1, delimiter=","), rtol=0, atol=0.001
    )
    np.testing.assert_allclose(x[0], 5.16872166, rtol=0, atol=0.000001)
    for tag, out in zip(["early", "late"], results):
        check(tag, out)
    if args.controls:
        import controls

        for tag, v in [("late", a[1]), ("early", a[0])]:
            c = controls.simulate(tag, v)
            b = pd.read_csv(HERE / ("sim" + tag + ".csv"))
            pd.testing.assert_frame_equal(c, b, check_exact=False)
            print(tag, c.groupby(["index", "strength"])[["n", "passes"]].sum())
    print("Replay passed.")


if __name__ == "__main__":
    main()

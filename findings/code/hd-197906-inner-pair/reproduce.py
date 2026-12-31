"""Replay the HD 197906 finding using the bundled measurements or the Gaia archive."""

import argparse
from pathlib import Path
from itertools import permutations
import numpy as np
import pandas as pd
import model
from archive import HERE, load, query, sid


def read(name, root=HERE):
    return pd.read_csv(root / (name + ".csv"), float_precision="round_trip")


def same(measured, expected, tolerance=1e-5):
    pd.testing.assert_frame_equal(
        measured, expected, rtol=tolerance, atol=tolerance, check_dtype=False
    )


def summary(fitted):
    import checks

    q = read("published")
    assert len(q) == 41 and (q.source_id == sid).all() and q.rv_assumed_sb2.all()
    assert q.rv_validity_flag_primary.all() and q.rv_validity_flag_secondary.all()
    assert set(q.transit_id) <= set(read("epochs").transit_id)
    v = model.inner_exact(q.obs_time_rv.to_numpy(), fitted)
    obs = q[["radial_velocity_primary", "radial_velocity_secondary"]].to_numpy()
    comb = list(permutations(range(3), 2))
    ij = np.asarray(comb)[
        np.argmin(np.sum(abs(v[:, np.asarray(comb)] - obs[:, None, :]), axis=2), axis=1)
    ]
    pairs = ["".join(sorted("ABC"[k] for k in row)) for row in ij]
    assert pairs.count("AB") == 33 and pairs.count("AC") == 8
    print(
        "Closest distinct assignments in the pooled model",
        pd.Series(pairs).value_counts().to_dict(),
    )
    p = read("predictions")
    dates = read("epochs")
    assert (dates.source_id == sid).all() and dates.transit_id.is_unique
    assert np.array_equal(dates[dates.obs_time_rv >= 3000].transit_id, p.tid)
    assert np.allclose(
        p[["A", "B", "C"]], model.velocities(p.t.to_numpy(), model.z), atol=1.0e-6, rtol=0.0
    )
    assert np.allclose(
        p.sep, np.diff(np.sort(p[["A", "B", "C"]].to_numpy(), axis=1), axis=1).min(1)
    )
    u = read("auto_confirm")
    assert set(u.tid) == set(p[p.clean_hint].tid)
    t = u[u.sep >= 35.0]
    assert (t.ok == ((t[["dA", "dB", "dC"]].abs() <= 10.0).all(axis=1))).all()
    assert len(t) == 7 and t.ok.sum() == 4 and len(u) == 25
    print("All three blind peaks within 10 km/s", t.ok.sum(), "of", len(t))
    assert all(checks.evaluate("confirm", HERE).values())
    orbital = read("sky").iloc[0]
    assert int(orbital.source_id) == sid and orbital.solution_type == "Orbital"
    assert np.all(abs(model.assess(orbital, model.z)) <= [100, 60, 0.14, 20])
    b = read("binary_confirm").query("reg=='all'")
    assert len(b) == 7 and (b.Dfree > 0).all()
    print(
        "Pair minus three spectra, fixed and fitted depths", b.Dfixed.sum(), b.Dfree.sum()
    )
    print("Early periods", model.z[[3, 9]], "days")
    print("All clean spectra, exploratory fit", fitted[[3, 9]], "days")


def fits(first, last, standard, out, refit):
    import checks

    model.setup(standard)
    checks.configure(first, last)
    z, cov = model.fitmodel(first, model.init(), model.velocities)
    np.testing.assert_allclose(z, model.z, rtol=3.0e-5, atol=1.0e-5)
    np.testing.assert_allclose(
        np.diag(cov), np.diag(model.early["cov"]), rtol=0.002, atol=1e-8
    )
    checks.validate("confirm", out)
    checks.compare("confirm", out)
    checks.sims(out)
    assert all(checks.evaluate("confirm", out).values())
    for name in (
        "auto_confirm",
        "results_confirm",
        "binary_confirm",
        "calibration",
        "proj_confirm",
    ):
        same(read(name, out), read(name))
    print("Regenerated all measurements from the two input spectra series.")
    joined = {
        k: (first[k] if k == "sid" else np.concatenate([first[k], last[k]])) for k in first
    }
    zz, cc = model.fitmodel(joined, model.z, model.velocities)
    vv, vc = model.fitmodel(joined, zz, model.inner_exact)
    np.testing.assert_allclose(vv, refit, rtol=1.0e-4, atol=1.0e-4)
    print("Post-test inner period and formal internal error", vv[3], np.sqrt(vc[3, 3]))
    return vv


def run():
    if not __debug__:
        raise RuntimeError("Run without -O")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--archive", type=Path, help="Directory containing both Gaia downloads"
    )
    parser.add_argument(
        "--download", action="store_true", help="Fetch missing files in --archive"
    )
    parser.add_argument(
        "--out", type=Path, help="New directory for outputs, including the figure"
    )
    args = parser.parse_args()
    if args.download and not args.archive:
        parser.error("--download requires --archive")
    if args.archive and not args.out:
        parser.error("Provide a new --out directory for the archive analysis")
    if args.out:
        args.out.mkdir(parents=True, exist_ok=False)
    refit = read("refit").value.to_numpy()
    summary(refit)
    if args.out:
        from figure import draw, profiles

        table = read("profiles")
        rows = read("predictions")
        rows = rows[rows.clean_hint].reset_index(drop=True)
        if args.archive:
            if args.download:
                query(args.archive)
            a, b, s = load(args.archive)
            fits(a, b, s, args.out, refit)
            _, v, u = profiles(a, b, s)
            current = pd.DataFrame(u.T, columns=rows.tid.astype(str).tolist())
            current.insert(0, "km_s", v)
            same(current, table)
            current.to_csv(args.out / "profiles.csv", index=False)
            table = current
        assert table.columns[1:].tolist() == rows.tid.astype(str).tolist()
        draw(
            rows,
            table.km_s.to_numpy(),
            table.iloc[:, 1:].to_numpy().T,
            args.out / "velocities.webp",
        )
    print("All requested checks passed.")


if __name__ == "__main__":
    run()

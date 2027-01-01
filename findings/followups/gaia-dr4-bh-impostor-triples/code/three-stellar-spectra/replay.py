"""Recalculate the chronological spectral tests using exactly the archived Gaia IDs."""

import argparse
from pathlib import Path
import numpy as np
import pandas as pd
import archive
import lines as l

HERE = Path(__file__).resolve().parent
MAIN = (445479192, 368334842, 244286141)


def sources():
    return pd.read_csv(HERE / "orbits.csv", dtype={"tic": "Int64"})


def use(r):
    l.PAR[:] = [r.b, r.kp, r.km, r.wp, r.wm]


def trials(r, stage):
    use(r)
    d = l.read(r.sid, stage)
    if len(d[0]) < 3:
        return dict(n=len(d[0]), verdict="insufficient observations")
    a = l.multi(r, d)
    a["pair"], a["assoc"] = l.gates(a)
    for k in ("gmax_", "freegamma_"):
        a[k + "locked"] = a.pop(k + str(l.PAR[0]))
    return a


def test(r, stage, ref):
    a = trials(r, stage)
    print(
        r.sid,
        stage,
        "usable",
        a["n"],
        "test",
        a.get("pair", a.get("verdict")),
        flush=True,
    )
    for k, v in a.items():
        expected = ref[k]
        if k in ["pair", "assoc", "verdict"]:
            if expected != v:
                raise ValueError((r.sid, stage, k, v, expected))
        else:
            # The derivative-free refit can differ at its final simplex.
            atol = (
                0.3
                if k in ["bfit", "k1fit", "k2fit", "w1fit", "w2fit", "mfit"]
                else 2e-6
            )
            if not np.isclose(v, expected, equal_nan=True, rtol=2e-7, atol=atol):
                raise ValueError((r.sid, stage, k, v, expected))


def calibrate(r, expected):
    use(r)
    fn = l.legacy_calibration if r.sid == 3400004726944300544 else l.simul
    sim = fn(r, l.read(r.sid, "discover"))
    paired = (sim.score >= 5.5) & (sim.z1 >= 3) & (sim.z2 >= 3) & (sim.leave >= 3.5)
    for kind, g in sim.groupby("type"):
        found = paired[g.index]
        z = expected.loc[(r.sid, kind)]
        v = (len(g), found.sum(), (found & (g.driftgain >= 9)).sum())
        if not np.array_equal(v, z[["n", "paired", "drift"]].values):
            raise ValueError((r.sid, kind, v, z.to_dict()))
    print(r.sid, "recovered archived injection counts", len(sim), flush=True)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--spectra", type=Path, default=Path("spectra"))
    ap.add_argument(
        "--download", action="store_true", help="Fetch missing Gaia files to --spectra"
    )
    ap.add_argument(
        "--all-tests",
        action="store_true",
        help="Also run nine comparison or rejected tests",
    )
    ap.add_argument(
        "--controls", action="store_true", help="Regenerate the injection experiments"
    )
    opt = ap.parse_args()
    sel = sources()
    if not opt.all_tests:
        sel = sel[sel.tic.isin(MAIN)]
    l.SPECTRA = opt.spectra
    archive.ensure(l.SPECTRA, [4345775217221821312, *sel.sid], opt.download)
    a = pd.read_csv(HERE / "tests.csv").set_index(["sid", "stage"])
    c = pd.read_csv(HERE / "injections.csv").set_index(["sid", "kind"])
    for r in sel.itertuples():
        for stage in ["discover", "confirm"]:
            test(r, stage, a.loc[(r.sid, stage)])
        if opt.controls:
            calibrate(r, c)
    print("Chronological RVS checks passed. Failures are part of the expected output.")


if __name__ == "__main__":
    main()

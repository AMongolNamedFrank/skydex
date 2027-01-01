"""Replay the optical velocity test for TIC 445479192. See OPTICAL.md."""

import argparse
import hashlib
import os
from pathlib import Path
import sys

if __name__ == "__main__":
    sys.dont_write_bytecode = True
    for name in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS"):
        os.environ[name] = "1"

import numpy as np

from optical_stats import (
    BLUE,
    CENTRE,
    DELTA,
    HERE,
    LOW,
    VELOCITY,
    coarsen,
    exact_tail,
    gates,
    require,
    subset,
    summarize,
    table,
    verify_forecasts,
)

CHECKSUMS = {
    "inputs": "d28ecfdac7c69c63357dcc1dc52da68ba5fc9c1fa657bc921a08249d13de6e4e",
    "forecast": "b7f5ca6701c20d2b55ad41a74652684eaab3ac0976a73288177a15dfdebaf848",
    "blocks": "e69d211ef90657d1c8fa7f7f0e5dbff14cf0f01e57dcef63653bca20f4b8ef0c",
    "changes": "112eebb6ce6272e19a442f2c0b19b0659365f29c714c7f848b47c91e8c744091",
    "checks": "99818f2609e92a4df6eca299eea6be702b95bccddbcbd3b910b2754f2770f2fd",
    "subsets": "63671f2b61d0bc9c4f2adb9d5a126c76988b84b4f553f71a4b63e6a8824450fb",
    "profiles": "19356c8a8bda280002d6dd9311199921792f7671e139b49d851a4b2171992cc6",
    "lines": "f665111954ad7cb69b4210020af0d375ec9dd688d36c6f861f792254ccdb35d2",
    "trials": "e5e458b35e85a9160c7efbe019ad4a2784eb176ba17109de3ecc5a283768b089",
}


def stored_tables():
    for key, expected in CHECKSUMS.items():
        path = HERE / f"optical_{key}.csv"
        raw = path.read_bytes().replace(b"\r\n", b"\n")
        require(
            hashlib.sha256(raw).hexdigest() == expected,
            f"Check SHA-256 for {path.name}",
        )
    return {k: table(k) for k in CHECKSUMS if k != "inputs"}


def check_measurements(data):
    verify_forecasts(data["forecast"])
    curves, lines = data["profiles"], data["lines"]
    require(
        len(lines) == 3093 and np.all(lines["effective_sigma"] > 0),
        "Check line samples and weights",
    )
    for v in (1, 2, 3):
        q = curves[curves["visit"] == v]
        np.testing.assert_array_equal(q["velocity_kms"], VELOCITY)
        for key, frac in (("minus_A", "fraction_A"), ("residual", "fraction_residual")):
            require(np.all((q[frac] >= 0) & (q[frac] <= 1)), "Unexpected template norm")
            np.testing.assert_allclose(
                q["ccf_" + key], q[key] * np.sqrt(q[frac]), rtol=2e-9
            )
        peaks = [VELOCITY[np.argmax(q[k])] for k in ("raw", "minus_A", "ccf_minus_A")]
        print(
            f"Visit {v}   raw peak {peaks[0]:+.0f} km/s   after removing A   "
            f"partial {peaks[1]:+.0f}   display CCF {peaks[2]:+.0f} km/s"
        )
    trends = data["changes"]
    np.testing.assert_allclose(
        trends["v3"] - trends["v1"], trends["change"], atol=1e-10
    )
    for v, target in ((2, "B"), (3, "C")):
        b = data["blocks"][data["blocks"]["visit"] == v]
        np.testing.assert_array_equal(b["lo_A"], np.repeat(LOW, len(DELTA)))
        np.testing.assert_array_equal(b["offset_kms"], np.tile(DELTA, len(LOW)))
        S, F = (b[k].reshape(len(LOW), -1) for k in ("S", "F"))
        q = summarize(S, F)
        checks = data["checks"]
        (fit,) = checks[(checks["visit"] == v) & (checks["fit"] == "primary")]
        np.testing.assert_allclose(list(q.values()), [fit[k] for k in q], rtol=1e-11)
        parts = data["subsets"]
        for name, mask in (
            ("blue", BLUE),
            ("red", ~BLUE),
            ("omit_mg", (LOW < 5150) | (LOW >= 5210)),
        ):
            (a,) = parts[(parts["visit"] == v) & (parts["sample"] == name)]
            np.testing.assert_allclose(
                subset(S, F, mask), [a["coef"], a["jk"], a["offset_kms"]]
            )
        require(q["passes"], f"Visit {v} fails a locked condition")
        print(
            f"Visit {v}   {target} coefficient {q['coef']:.5f} +/- {q['jk']:.5f}   "
            f"ratio {q['z']:.2f}   peak offset {q['offset_kms']:+d} km/s   "
            f"sign tail {q['p']:.6f}   PASS"
        )
        counts = [exact_tail(coarsen(S[:, CENTRE], n)) for n in (1, 3, 5)]
        print(
            "  Exact sign tails for 20, 60 and 100 angstrom groups  "
            + "  ".join(f"{n}/{d}" for n, d in counts)
        )


def check_trials(rows):
    for v in ("2", "3"):
        z, arms, leave, peak, p = (
            rows[k + v] for k in ("z", "arms", "least", "peak", "p_or_one")
        )
        np.testing.assert_allclose(rows["coef" + v] / rows["jk" + v], z, rtol=2e-6)
        np.testing.assert_array_equal(
            gates(z, arms.astype(bool), leave, peak, p), rows["passes" + v]
        )
    print("Paired recoveries per 128 trials")
    for grid in ("design", "observed", "phoenix"):
        group = rows[rows["grid"] == grid]
        counts = {}
        for case in dict.fromkeys(group["model"]):
            trial = group[group["model"] == case]
            np.testing.assert_array_equal(trial["trial"], np.arange(1, 129))
            a, b = trial["passes2"], trial["passes3"]
            counts[case] = int(sum(a * b))
            if case in ("A", "merged", "moon"):
                require(max(a.mean(), b.mean()) <= 0.02, f"False alarms for {case}")
            elif case in ("red", "double", "still_red"):
                # The red-side impostor can produce a real visit 2 signal.
                require(b.mean() <= 0.02, f"False blue detections for {case}")
        require(counts["P.25"] / 128 >= 0.7, f"Insufficient recovery for {grid}")
        print(f"  {grid:9s}  " + "  ".join(f"{k}={n}" for k, n in counts.items()))


def compare(expected, columns, rows, precision=2e-8):
    """Check all columns, allowing for CSV rounding and numerical libraries."""
    require(
        tuple(columns) == expected.dtype.names and len(rows) == len(expected),
        "Table shape or column order differs",
    )
    for key, actual in zip(columns, zip(*rows)):
        saved = expected[key]
        if saved.dtype.kind in "USiu":
            np.testing.assert_array_equal(saved, actual, err_msg=key)
        else:
            np.testing.assert_allclose(
                saved, actual, rtol=precision, atol=2e-8, err_msg=key
            )


def full_replay(folder, download, atmospheres, data):
    from optical_fits import load, reduce_visits
    from optical_controls import Atmospheres, COLUMNS, run_trials

    f = data["forecast"]
    visits, atlas = load(folder, f, download)
    for name, (columns, rows) in reduce_visits(visits, f, atlas).items():
        compare(data[name], columns, rows)
        print(f"Reproduced {len(rows)} rows of optical_{name}.csv", flush=True)
    names = ("grid", "model", "trial", *(f"{k}{v}" for v in (2, 3) for k in COLUMNS))
    modes = ["design", "observed"] + (["phoenix"] if atmospheres else [])
    for grid in modes:
        models = Atmospheres(folder, download) if grid == "phoenix" else None
        rows = list(run_trials(grid, visits, f, atlas, models))
        compare(
            data["trials"][data["trials"]["grid"] == grid], names, rows, precision=1e-6
        )
        print(f"Reproduced {len(rows)} paired trials on the {grid} grid", flush=True)


def chart(out):
    import pandas as pd

    d = pd.read_csv(HERE / "optical_profiles.csv")
    data = d.pivot(index="velocity_kms", columns="visit", values="ccf_minus_A")
    data = data.loc[-280:280].rename(columns=lambda v: f"v{v}")
    if data.shape != (281, 3) or data.isna().any().any():
        raise ValueError("Check coverage")
    print("Peak velocities in km/s", data.idxmax().to_dict())
    data.to_csv(out, float_format="%.8f")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--spectra",
        type=Path,
        help="Local directory of the three MRS files and solar atlas",
    )
    parser.add_argument(
        "--download",
        action="store_true",
        help="Retrieve missing inputs without replacing files",
    )
    parser.add_argument(
        "--atmospheres",
        action="store_true",
        help="Repeat the additional PHOENIX mismatch test",
    )
    parser.add_argument(
        "--chart", type=Path, help="Save measured residual correlations for the chart"
    )
    args = parser.parse_args()
    if args.spectra is None and (args.download or args.atmospheres):
        parser.error("--download and --atmospheres each require --spectra DIRECTORY")
    data = stored_tables()
    check_measurements(data)
    check_trials(data["trials"])
    if args.chart is not None:
        chart(args.chart)
    if args.spectra is not None:
        full_replay(args.spectra, args.download, args.atmospheres, data)
        print("Full observational replay passed")
    else:
        print(
            "Offline table checks passed. Use --spectra DIRECTORY to remeasure the spectra."
        )


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, AssertionError) as error:
        raise SystemExit(f"Optical replay failed. {error}") from None

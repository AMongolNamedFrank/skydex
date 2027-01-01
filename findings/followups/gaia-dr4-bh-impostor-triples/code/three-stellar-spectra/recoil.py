"""Offline replay of the eclipse timing and spectroscopic recoil in TIC 368334842."""

import argparse
import os
from pathlib import Path

for key in ("OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "OMP_NUM_THREADS"):
    os.environ[key] = "1"

from recoil_io import (
    HERE,
    REFERENCE,
    SOURCE,
    auxiliary,
    load_files,
    output_table,
    spectra,
)
from recoil_clock import timing_analysis
from recoil_rvs import Triple, assess, cross_validate, prepare, timing_sensitivity
from recoil_null import calibrate, sign_test


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--spectra", required=True, type=Path)
    parser.add_argument("--photometry", required=True, type=Path)
    parser.add_argument(
        "--output",
        type=Path,
        help="Write tables instead of checking the supplied results",
    )
    parser.add_argument(
        "--quick",
        action="store_true",
        help="Skip the period grid and 640 planted and null fits",
    )
    args = parser.parse_args()
    if args.output is not None and args.output.resolve() == HERE:
        parser.error("Choose an output directory separate from the reference tables")

    def record(name, rows):
        output_table(name, rows, args.output)

    curves, raw = load_files(args.spectra, args.photometry)
    print("Validated the input hashes. Measuring TESS eclipse centers", flush=True)
    clock, tables, timing = timing_analysis(curves)
    for name, rows in tables.items():
        record(name, rows)
    print(
        f"Timing gives {clock['n']} centers, period {clock['period']:.1f} days, H {clock['H']:.2f} km/s"
    )
    data = spectra(raw[SOURCE])
    companion = spectra(raw[REFERENCE])
    aux_rows, aux = auxiliary(raw, data.ids)
    missing = [k for k in ("photometry", "astrometry") if k not in raw]
    if missing:
        print("Using the supplied auxiliary table for Gaia " + " and ".join(missing))
    if args.output is not None or len(missing) < 2:
        record("aux", aux_rows)
    prepare(data, companion, aux, clock)
    print("Fitting the moving spectra and deleting one visit at a time", flush=True)
    spectra_tables = assess(data)
    for name, rows in spectra_tables.items():
        record(name, rows)
    best = spectra_tables["fits"][0]
    print(
        f"Spectra give K {best['K']:.2f} and H {best['H']:.2f} ± {best['se_H']:.2f} km/s"
    )
    record("forecast", timing_sensitivity(data, tables["timing"]))
    record("prediction", cross_validate(data))
    model = Triple(data)
    null = model.fit(model.fit().x, H=0.0)
    record("signs", [sign_test(model, null)])
    if args.quick:
        print(
            "Quick run complete. The broad period grid and injection controls were skipped."
        )
        return
    print("Checking the broad period grid", flush=True)
    profile = [timing.profile(float(p)) for p in range(120, 3210, 30)]
    record("periods", profile)
    summary, trials = calibrate(data)
    record("controls", summary)
    record("trials", trials)
    print("Full replay complete.")


if __name__ == "__main__":
    main()

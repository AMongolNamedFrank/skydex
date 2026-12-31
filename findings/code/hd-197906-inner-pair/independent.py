"""Offline replay of the independent HD 197906 three-spectrum validation."""

import argparse
import hashlib
import json
from pathlib import Path

import numpy as np
from astropy.io import fits

import independent_model as model


def read_spectra(path):
    """Read the single-source Gaia DR4 DataLink FITS file and sort by observing time."""
    required = {
        "solution_id": ">i8",
        "source_id": ">i8",
        "transit_id": ">i8",
        "obs_time_rv": ">f8",
        "combined_ccds": ">i4",
        "deblended_ccds": ">i4",
        "normalisation_method": ">i2",
        "is_contaminated": "u1",
        "flux": ">f4",
        "flux_error": ">f4",
    }
    fields = {}
    with path.open("rb") as stream, fits.open(stream, memmap=False) as hdus:
        table = hdus[1]
        if table.header.get("COLLECT") != "Gaia DR4":
            raise ValueError("Expected the Gaia DR4 DataLink FITS product.")
        if len(table.data) != 47:
            raise ValueError("Expected 47 transit rows.")
        for name in required:
            column = table.data[name]
            if name in {"flux", "flux_error"}:
                column = np.stack(column)
                if column.shape != (47, model.NPIX):
                    raise ValueError("Expected 961 samples per transit.")
            fields[name] = np.array(column, copy=True)

    for name in ["source_id", "transit_id", "solution_id"]:
        if fields[name].dtype.kind not in "iu":
            raise ValueError("Identifiers must use integer storage.")
    if not np.all(fields["source_id"] == model.SOURCE_ID):
        raise ValueError("Expected Gaia source 6454667205379624704 only.")
    if np.unique(fields["transit_id"]).size != 47:
        raise ValueError("Duplicate transit identifier.")
    order = np.argsort(fields["obs_time_rv"])
    digest = hashlib.sha256()
    for name, dtype in required.items():
        fields[name] = fields[name][order]
        canonical = fields[name].astype(dtype, copy=True)
        if canonical.dtype.kind == "f":
            canonical[np.isnan(canonical)] = np.nan
        digest.update(canonical.tobytes(order="C"))
    return fields, digest.hexdigest()


def values(x, places=4):
    return " ".join(f"{z:.{places}f}" for z in np.atleast_1d(x))


class Comparison:
    """Compare measured values with archived outputs after the fits."""

    def __init__(self):
        self.failures = []

    def check(self, label, actual, expected, tolerance=0.0):
        a = np.asarray(actual, dtype=float)
        b = np.asarray(expected, dtype=float)
        if a.shape != b.shape or not np.allclose(a, b, atol=tolerance, rtol=0):
            self.failures.append(label)
            print(f"  MISMATCH {label}   expected {b}   observed {a}")


def line_report(t, flux, keep, p, reference, compare):
    scores, passed, ca, weak = model.three_spectra(t, flux, p)
    print("\nHC   Absorption along three forecast trajectories")
    print("System  Ca depth   weak depth   weak SE   Ca+  weak+  visits+  score   pass")
    for j, name in enumerate("ABC"):
        print(
            f"  {name}      {ca.depth[j]:.5f}     {weak.depth[j]:.5f}      "
            f"{weak.cluster_error[j]:.5f}    {(ca.per_line[:, j] > 0).sum()}/3   "
            f"{(weak.per_line[:, j] > 0).sum()}/7    {(weak.per_visit[j] > 0).sum():2d}/12"
            f"    {scores[j]:6.3f}   {bool(passed[j])}"
        )
    for key, result in [("ca", ca), ("weak", weak)]:
        compare.check(key + " mean depth", result.depth, reference[key + "_depth"], 0.00006)
        compare.check(
            key + " group error",
            result.cluster_error,
            reference[key + "_cluster_error"],
            0.00006,
        )
        compare.check(
            key + " line signs", (result.per_line > 0).sum(0), reference[key + "_positive"]
        )
    compare.check(
        "weak visit signs", (weak.per_visit > 0).sum(1), reference["weak_visit_positive"]
    )
    compare.check("HC score", scores, reference["scores"], 0.00001)
    compare.check("HC outcome", passed, reference["HC"])
    strict = model.three_spectra(t[keep], flux[keep], p)[0]
    group = model.groups(t)
    omitted = np.array(
        [
            model.three_spectra(t[group != j], flux[group != j], p)[0]
            for j in np.unique(group)
        ]
    )
    print(f"Clean three-CCD subset ({keep.sum()} transits)    {values(strict)}")
    print(f"Lowest score after omitting a visit      {values(omitted.min(0))}")
    compare.check("clean subset", strict, reference["clean_scores"], 0.00001)
    compare.check("delete-one scores", omitted, reference["deleted_scores"], 0.0051)
    return bool(passed.all()), scores


def motion_report(t, flux, shapes, p, reference, compare):
    free, estimated = model.tracks(t, flux, shapes, p, phase_free=True)
    fixed, fixed_v = model.tracks(t, flux, shapes, p, phase_free=False)
    count, trials, probability = model.phase_null(t, p, estimated)
    unsigned, signed = model.rms(free[:, 8:10])
    wins = (free[:, 8] <= 20).sum()
    signed_wins = (free[:, 9] <= 20).sum()
    forecast = model.velocities(t, p)
    reversed_sign = (estimated[1] - estimated[2]) * (forecast[1] - forecast[2]) < 0
    hi = unsigned <= 18 and wins >= 9 and probability <= 0.001
    outer, ho = model.outer_test(fixed)

    print("\nHI   Fast-pair separation with free phase")
    print("Velocity units are km/s. Last four columns use fixed phase for HO.")
    print("Mean day   N  gap RMS  signed RMS   A fit   A pred   center fit   center pred")
    for row, slow in zip(free, fixed):
        print(
            f"{row[0]:8.2f} {int(row[1]):3d} {row[8]:8.2f}  {row[9]:9.2f} "
            f"{slow[2]:8.2f} {slow[6]:8.2f} {slow[3]:11.2f} {slow[7]:13.2f}"
        )
    print(f"Absolute gap RMS {unsigned:.5f}   {wins}/{len(free)} visits within 20")
    print(f"Signed gap RMS   {signed:.5f}   {signed_wins}/{len(free)} visits within 20")
    print(f"Transits with opposite signed order, day    {values(t[reversed_sign], 2)}")
    print(
        f"Independent visit phases   {count}/{trials} as close   plus-one p {probability:.9g}"
    )
    print("\nHO   Slow motion with fixed fast phase")
    print(f"A and center RMS    {values(outer[:2])} km/s")
    print(
        f"Correlation {outer[2]:.5f}    slope {outer[3]:.5f}    jackknife SE {outer[4]:.5f}"
    )
    print(f"Mean before day 3300 minus mean after    {values(outer[5:])} km/s")
    compare.check("free-phase visits", free, reference["free_visits"], 0.002)
    compare.check("fixed-phase visits", fixed, reference["fixed_visits"], 0.002)
    compare.check("free-phase velocities", estimated, reference["free_kms"], 0.002)
    compare.check("fixed-phase velocities", fixed_v, reference["fixed_kms"], 0.002)
    compare.check("wrong signed order", t[reversed_sign], reference["order_misses"], 1e-6)
    compare.check("phase count", count, reference["count"])
    compare.check("gap success counts", [wins, signed_wins], reference["visits_within_20"])
    compare.check("outer summary", outer, reference["outer"], 0.0001)
    compare.check("HI outcome", hi, reference["HI"])
    compare.check("HO outcome", ho, reference["HO"])
    return bool(hi), bool(ho), fixed


def run(path, full):
    reference = json.loads(
        Path(__file__).with_name("independent_reference.json").read_text(encoding="utf-8")
    )
    data, fingerprint = read_spectra(path)
    if fingerprint != reference["data_sha256"]:
        raise ValueError("Science columns differ from the original 47-transit product.")
    print("HD 197906   Gaia DR4 RVS   source 6454667205379624704")
    print(f"Verified science columns   {fingerprint}")
    time = data["obs_time_rv"].astype(float)
    flux = data["flux"].astype(float)
    error = data["flux_error"].astype(float)
    early = time < 3000
    late = ~early
    t, x = time[late], flux[late]
    visits = len(np.unique(model.groups(t)))
    if (early.sum(), late.sum(), visits) != (21, 26, 12):
        raise ValueError("Unexpected time split.")
    keep = (data["combined_ccds"][late] == 3) & (data["deblended_ccds"][late] == 0)
    print(f"Training 21 transits   validation 26 transits in {visits} visits")
    print(
        f"Late median formal error {np.nanmedian(error[late]):.5f}    "
        f"minimum finite pixels {np.isfinite(x).sum(1).min()}"
    )
    p = np.array(reference["forecast"])
    print(f"Frozen periods in days   inner {p[6]:.8f}   outer {p[0]:.5f}")
    shapes = model.templates(time[early], flux[early], p)
    compare = Comparison()
    saved = reference["validation"]
    hc, scores = line_report(t, x, keep, p, saved, compare)
    hi, ho, fixed = motion_report(t, x, shapes, p, saved, compare)
    print(f"\nNested outcomes   HC {hc}   HI {hc and hi}   HO {hc and hi and ho}")
    print("The phase probability is conditional on this forecast and selection.")
    print("Two similar spectra can exchange labels. The locked test uses absolute gaps.")
    if full:
        model.extended_report(time, flux, p, fixed, scores, reference, compare)
    else:
        print("Use --full to replay the simulations, scan check and spectral alternatives.")
    if compare.failures:
        print("Reference differences in " + ", ".join(compare.failures))
        return 1
    print("All requested numerical checks agree with their archived references.")
    return 0


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("fits", type=Path, help="Local Gaia DR4 epoch RVS FITS file")
    parser.add_argument(
        "--full", action="store_true", help="Include slower calibration and model checks"
    )
    args = parser.parse_args()
    if not args.fits.is_file():
        parser.error("Supply the local FITS file.")
    try:
        return run(args.fits, args.full)
    except (ValueError, KeyError, OSError, IndexError, RuntimeError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    raise SystemExit(main())

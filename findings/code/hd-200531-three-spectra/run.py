"""Verify the HD 200531 tables. Optionally reproduce the observations from ESA."""

import argparse
from pathlib import Path
import gzip
import hashlib
from subprocess import run
import sys
import urllib.parse
import urllib.request
import numpy as np
import pandas as pd
import template_check as tc

root = Path(__file__).resolve().parent


def tables():
    t = pd.read_csv(root / "template_visits.csv")
    early, late = t[t.stage == "discover"], t[t.stage == "confirm"]
    f = pd.read_csv(root / "template_fits.csv", float_precision="round_trip")
    x = f.loc[f["mode"] == "frozen"].iloc[0, 2:].to_numpy(dtype=float)
    np.testing.assert_allclose(
        tc.vel(x, t.t.to_numpy()), t[["vA", "vB", "vC"]], atol=0.001
    )
    assert (len(early), len(late), late.group.nunique()) == (40, 20, 15)
    sep = late[late.gap >= 43]
    recovered = sep[sep.recover]
    assert (len(sep), len(recovered), recovered.group.nunique()) == (5, 3, 2)
    assert (sep.gain > 0).sum() == 3 and sep.gain.sum() > 0
    print("Inner and outer periods in early fit (days)", x[0], x[2])
    print("Freely recovered triples in five separated late visits", len(recovered))
    clocks = pd.read_csv(root / "template_clocks.csv")
    print(
        clocks[clocks.stage == "confirm"][["which", "mode", "beat", "nt"]].to_string(
            index=False
        )
    )
    assert clocks[clocks.stage == "confirm"].beat.tolist() == [0, 0, 26, 13]
    print("Full outer-period test missed the original threshold.")
    for band in ["all", "weak"]:
        a = pd.read_csv(root / f"cv_{band}.csv")
        np.testing.assert_allclose(a.time, late.t, atol=0.00001)
        assert np.allclose(a.best2 - a.pred3, a.gain)
        print(
            band,
            "squared Fourier errors for three, two",
            a.pred3.sum(),
            a.best2.sum(),
            "groups favoring three",
            sum(a.groupby("group").gain.sum() > 0),
        )


def fetch(cache):
    cache.mkdir(parents=True, exist_ok=True)
    for k, h in tc.HASHES.items():
        p = cache / f"{k}.csv.gz"
        if p.exists():
            continue
        query = urllib.parse.urlencode(
            dict(
                ID=k,
                RELEASE="Gaia DR4",
                RETRIEVAL_TYPE="EPOCH_SPECTRUM_RVS",
                DATA_STRUCTURE="DATAMODEL_GAIA",
                FORMAT="csv",
            )
        )
        with urllib.request.urlopen(
            "https://gea.esac.esa.int/data-server/data?" + query, timeout=100
        ) as response:
            data = response.read(12_000_000)
        if data.startswith(b"\x1f\x8b"):
            data = gzip.decompress(data)
        raw = b"\n".join(l for l in data.splitlines() if l.strip()) + b"\n"
        if hashlib.sha256(raw).hexdigest() != h:
            raise ValueError(
                f"Unexpected archive response for {k}. See template_notes.md."
            )
        p.write_bytes(gzip.compress(raw, mtime=0))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--cache",
        type=Path,
        help="Local directory containing both compressed Gaia files",
    )
    parser.add_argument(
        "--download", action="store_true", help="Fetch missing data into cache"
    )
    parser.add_argument(
        "--controls",
        action="store_true",
        help="Repeat component removal and additional fits",
    )
    args = parser.parse_args()
    tables()
    if args.cache:
        cache = args.cache.resolve()
        if args.download:
            fetch(cache)
        extra = ["--diagnostics", "--controls"] if args.controls else []
        for script, opts in [
            ("template_check.py", extra),
            ("line_check.py", []),
            ("fourier.py", []),
            ("figure.py", ["--verify"]),
        ]:
            run(
                [sys.executable, str(root / script), "--spectra", str(cache), *opts],
                check=True,
            )
    elif args.controls or args.download:
        parser.error("Supply --cache for raw checks")
    else:
        print("Table checks only. See README.md for raw checks.")

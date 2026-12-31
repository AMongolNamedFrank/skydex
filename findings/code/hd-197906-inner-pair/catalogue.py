"""Verify the comparison tables against two small, versioned Gaia DR4 files."""

import argparse
import hashlib
from pathlib import Path
import time
import pandas as pd
import requests
import pyarrow.parquet as pq
from archive import HERE, sid

ROOT = "https://cdn.gea.esac.esa.int/Gaia/gdr4/"
INPUTS = [
    (
        "sky",
        "Non-single_stars/NssTwoBodyOrbit/data/region=B030/sector_001/NssTwoBodyOrbit_B030_001_001.parquet",
        "ae9b5bf276d5403aac51798039c6f92c8920c23e40f9997965968e7ac9133f89",
    ),
    (
        "published",
        "Spectroscopy/RvsEpochParametersDouble/data/region=B030/sector_001/RvsEpochParametersDouble_B030_001_001.parquet",
        "18913f3fef46ccba3724547369e0b08ba85964e578e080f791540954bf278050",
    ),
]


def run(cache, download):
    cache.mkdir(parents=True, exist_ok=True)
    for name, remote, digest in INPUTS:
        path = cache / remote.split("/")[-1]
        if download and not path.exists():
            r = requests.get(ROOT + remote, timeout=90)
            r.raise_for_status()
            if hashlib.sha256(r.content).hexdigest() != digest:
                raise ValueError("Check catalogue revision")
            with path.open("xb") as f:
                f.write(r.content)
            time.sleep(2)
        if hashlib.sha256(path.read_bytes()).hexdigest() != digest:
            raise ValueError("File digest changed")
        ref = pd.read_csv(HERE / (name + ".csv"), float_precision="round_trip")
        cols = list(ref.columns)
        data = (
            pq.ParquetFile(path)
            .read(columns=cols, use_threads=False)
            .to_pandas(use_threads=False)
        )
        row = data[data.source_id == sid].copy()
        if name == "published":
            row.sort_values("obs_time_rv", inplace=True)
        for k in cols:
            ref[k] = ref[k].astype(row[k].dtype)
        pd.testing.assert_frame_equal(
            row[cols].reset_index(drop=True), ref, check_exact=True
        )
        print(name, len(row), "verified")


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("cache", type=Path)
    p.add_argument("--download", action="store_true", help="Fetch missing files from ESA")
    args = p.parse_args()
    run(args.cache, args.download)

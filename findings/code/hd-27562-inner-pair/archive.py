"""Public inputs to the HD 27562 analysis. No network use without --download."""

import csv
import hashlib
import io
import re
import time
import zipfile
from pathlib import Path
import pandas as pd
import requests

HERE = Path(__file__).resolve().parent
FEROS = "ADP.2016-09-27T07:02:45.422.fits"
TARGET = 3285079167403507584
STANDARD = 4345775217221821312
MODEL = "PHOENIX-ACES-AGSS-COND-2011"


def sources(name):
    if name == FEROS:
        return ["https://dataportal.eso.org/dataPortal/file/" + FEROS[:-5]]
    if name in ["target.csv", "reference.csv", "angles.csv"]:
        uri = "https://gea.esac.esa.int/data-server/data"
        kind = "EPOCH_ASTROMETRY" if name == "angles.csv" else "EPOCH_SPECTRUM_RVS"
        sid = STANDARD if name == "reference.csv" else TARGET
        return [
            f"{uri}?ID={sid}&RELEASE=Gaia+DR4&RETRIEVAL_TYPE={kind}&DATA_STRUCTURE=DATAMODEL_GAIA&FORMAT=csv"
        ]
    if name == "phwave.fits":
        path = f"WAVE_{MODEL}.fits"
    elif name in ["ph5400.fits", "ph5000.fits", "ph5800.fits"]:
        t = int(name[2:6])
        path = f"{MODEL}/Z-0.0/lte{t:05d}-4.50-0.0.{MODEL}-HiRes.fits"
    else:
        raise ValueError(f"Unknown input {name}")
    return [
        base + path
        for base in [
            "https://phoenix.astro.physik.uni-goettingen.de/data/v1.0/HiResFITS/",
            "https://ftp.gwdg.de/pub/misc/phoenix/v1.0/HiResFITS/",
        ]
    ]


def digest(name, data):
    if name == FEROS:
        prefix = b"COMMENT processed by hotfly version "
        i = data.find(prefix, 0, 500000)
        if i >= 0:
            card = data[i : i + 80]
            if i % 80 or not re.fullmatch(
                rb"COMMENT processed by hotfly version [0-9.]+ on [0-9T:.-]+ UT *", card
            ):
                raise ValueError("Unexpected ESO COMMENT format")
            data = data[:i] + b" " * 80 + data[i + 80 :]
    if name.endswith(".csv"):
        cols = ["source_id", "transit_id"]
        if name == "angles.csv":
            cols += ["ra0", "dec0", "scan_pos_angle"]
        else:
            cols += [
                "obs_time_rv",
                "is_contaminated",
                "combined_ccds",
                "deblended_ccds",
                "flux",
                "flux_error",
            ]
        d = pd.read_csv(
            io.BytesIO(data), keep_default_na=False, usecols=cols, dtype=str
        )
        if (
            not d.transit_id.is_unique
            or not d.source_id.eq(
                str(STANDARD if name == "reference.csv" else TARGET)
            ).all()
        ):
            raise ValueError("Unexpected source or duplicate transit")
        data = (
            d[cols]
            .sort_values("transit_id")
            .to_csv(index=False, lineterminator="\n")
            .encode()
        )
    return hashlib.sha256(data).hexdigest()


def fetch(name, expected):
    errors = []
    for url in sources(name):
        try:
            with requests.get(url, timeout=(15, 180), stream=True) as resp:
                if resp.status_code == 429:
                    raise RuntimeError("Archive rate limit. Retry later.")
                resp.raise_for_status()
                buf = bytearray()
                for b in resp.iter_content(65536):
                    buf.extend(b)
                    if len(buf) > 16000000:
                        raise ValueError("Overlong archive response")
            data = bytes(buf)
            if name.endswith(".csv") and data.startswith(b"PK"):
                with zipfile.ZipFile(io.BytesIO(data)) as z:
                    rows = [
                        m for m in z.infolist() if m.filename.lower().endswith(".csv")
                    ]
                    if len(rows) != 1 or rows[0].file_size > 8000000:
                        raise ValueError("Unexpected Gaia response")
                    data = z.read(rows[0])
            if digest(name, data) != expected:
                raise ValueError("Archive content changed")
            return data
        except (requests.RequestException, ValueError) as e:
            errors.append(str(e))
    raise IOError(f"Could not retrieve {name}, {errors}")


def verify(root, download=False):
    if download:
        root.mkdir(parents=True, exist_ok=True)
    with (HERE / "inputs.csv").open() as f:
        for rec in csv.DictReader(f):
            name = rec["file"]
            sources(name)
            path = root / name
            if download and not path.exists():
                print("Fetching", name, flush=True)
                payload = fetch(name, rec["stable_sha256"])
                with path.open("xb") as target:
                    target.write(payload)
                time.sleep(1.5)
            if digest(name, path.read_bytes()) != rec["stable_sha256"]:
                raise ValueError(f"Input mismatch {path}")
    print("All eight inputs verified.")

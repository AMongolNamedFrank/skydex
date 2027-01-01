"""Verify ESO products, PHOENIX models and HARPS-RVBank rows. Network access is opt-in."""

import csv
import hashlib
import io
import re
import tarfile
import time
from pathlib import Path
from astropy.io import fits
import numpy as np
import requests

HERE = Path(__file__).resolve().parent
ESO = "https://dataportal.eso.org/dataPortal/file/"
BANK = "https://exo-restart.com/wp-content/uploads/Stellar_parameters/Ver_02/BD-073537_RVs/BD-073537_HARPS_RVBank_ver02.csv"
BANK_SHA = "2ad42c8d85dfd5beff6ef85be47aed29e22f712f7976e466440125534f26c0a6"
MODEL = "PHOENIX-ACES-AGSS-COND-2011"
BASES = [
    "https://phoenix.astro.physik.uni-goettingen.de/data/v1.0/HiResFITS/",
    "https://ftp.gwdg.de/pub/misc/phoenix/v1.0/HiResFITS/",
]


def sources(name):
    if re.fullmatch(r"ADP\.\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d\.\d{3}\.(?:fits|tar)", name):
        return [ESO + name.rsplit(".", 1)[0]]
    if name == "phwave.fits":
        path = f"WAVE_{MODEL}.fits"
    elif re.fullmatch(r"ph[4-8]\d{3}\.fits", name):
        t = int(name[2:6])
        gravity = 4.0 if t > 6000 else 4.5
        path = f"{MODEL}/Z-0.0/lte{t:05d}-{gravity:.2f}-0.0.{MODEL}-HiRes.fits"
    elif name == "rvbank.csv":
        return [BANK]
    else:
        raise ValueError(f"Unrecognized input {name}")
    return [base + path for base in BASES]


def stable_sha(data):
    """Blank the single dated ESO download comment, only if present in the primary header."""
    if data.startswith(b"SIMPLE  "):
        prefix = b"COMMENT processed by hotfly version "
        i = data.find(prefix, 0, 500000)
        if i >= 0:
            card = data[i : i + 80]
            if i % 80 or not re.fullmatch(
                rb"COMMENT processed by hotfly version [0-9.]+ on [0-9T:.-]+ UT *", card
            ):
                raise ValueError("Unexpected ESO COMMENT format")
            data = data[:i] + b" " * 80 + data[i + 80 :]
    return hashlib.sha256(data).hexdigest()


def manifest(history=False):
    with (HERE / "inputs.csv").open() as f:
        for row in csv.DictReader(f):
            yield row["file"], int(row["bytes"]), row["stable_sha256"]
    if history:
        with (HERE / "previous.csv").open() as f:
            for row in csv.DictReader(f):
                yield row["tar_id"] + ".tar", int(row["bytes"]), row["sha256"]
        yield "rvbank.csv", 5623, BANK_SHA


def fetch(urls, size, digest):
    if not 0 < size < 25_000_000:
        raise ValueError(size)
    errors = []
    for url in urls:
        try:
            with requests.get(url, timeout=(15, 100), stream=True) as resp:
                if resp.status_code == 429:
                    raise RuntimeError("Archive rate limit reached. Retry later.")
                resp.raise_for_status()
                b = bytearray()
                for chunk in resp.iter_content(65536):
                    b.extend(chunk)
                    if len(b) > size:
                        raise ValueError("oversize reply")
                if len(b) != size or stable_sha(b) != digest:
                    raise ValueError("release hash changed")
                return bytes(b)
        except (requests.RequestException, ValueError) as err:
            errors.append(str(err))
    raise IOError(f"Could not verify {urls[0]} ({errors})")


def verify(root, download=False, history=False):
    if download:
        root.mkdir(parents=True, exist_ok=True)
    for name, n, digest in manifest(history):
        urls = sources(name)
        p = root / name
        if not p.exists() and download:
            print("Fetching", name, flush=True)
            data = fetch(urls, n, digest)
            with p.open("xb") as f:
                f.write(data)
            time.sleep(1)
        if not p.is_file():
            raise FileNotFoundError(f"{p} is missing. See README.md.")
        if p.stat().st_size != n or stable_sha(p.read_bytes()) != digest:
            raise ValueError(f"Input checksum mismatch for {p}")
    print("Verified input sizes and checksums.")


def check_windows(root):
    """Check original CCF range and corrected velocities without extracting any archive to disk."""
    with (root / "rvbank.csv").open() as f:
        old = {r["TIMEID"]: r for r in csv.DictReader(f)}
    assert len(old) == 9
    with (HERE / "previous.csv").open() as f:
        for r in csv.DictReader(f):
            with tarfile.open(root / (r["tar_id"] + ".tar"), mode="r:") as tar:
                files = [
                    m for m in tar if m.isfile() and m.name.endswith("_ccf_K5_A.fits")
                ]
                assert len(files) == 1 and files[0].size < 4_000_000
                h = fits.getheader(io.BytesIO(tar.extractfile(files[0]).read()))
            lo = h["CRVAL1"] + (1 - h.get("CRPIX1", 1)) * h["CDELT1"]
            hi = lo + h["CDELT1"] * (h["NAXIS1"] - 1)
            rec = old[r["timeid"]]
            assert (
                rec["target"] == "BD-073537"
                and rec["MASK"] == "K5"
                and rec["TIMEID"][:19] in files[0].name
            )
            rv = float(rec["RV_drs"]) / 1000.0
            np.testing.assert_allclose(
                [
                    lo,
                    hi,
                    h["ESO TEL TARG RADVEL"],
                    float(rec["RVGUESS"]),
                    rv,
                    h["ESO DRS CCF RVC"],
                ],
                [
                    float(r[k])
                    for k in ("low", "high", "guess", "guess", "drs_kms", "drs_kms")
                ],
                atol=2e-6,
                rtol=0.0,
            )
    print(
        "Verified nine HARPS pipeline windows and matching velocities in HARPS-RVBank."
    )

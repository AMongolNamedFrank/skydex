"""Read local transits or retrieve the same public Gaia DR4 RVS observations."""

from pathlib import Path
import hashlib
import gzip
import io
import csv
from urllib.parse import urlencode
from urllib.request import urlopen
from zipfile import ZipFile

HERE = Path(__file__).resolve().parent
API = "https://gea.esac.esa.int/data-server/data"


def manifest():
    with (HERE / "manifest.csv").open(newline="", encoding="utf-8") as f:
        return {r["sid"]: r for r in csv.DictReader(f)}


def url(sid):
    if str(sid) not in manifest():
        raise ValueError("ID outside the study")
    return (
        API
        + "?"
        + urlencode(
            dict(
                ID=str(sid),
                RELEASE="Gaia DR4",
                RETRIEVAL_TYPE="EPOCH_SPECTRUM_RVS",
                DATA_STRUCTURE="DATAMODEL_GAIA",
                FORMAT="csv",
            )
        )
    )


def fetch(sid):
    with urlopen(url(sid), timeout=240) as r:
        data = r.read(128_000_001)
    if len(data) > 128_000_000:
        raise ValueError("Unexpected response size")
    if data[:2] == b"PK":
        with ZipFile(io.BytesIO(data)) as z:
            files = [n for n in z.namelist() if n.lower().endswith(".csv")]
            if len(files) != 1 or z.getinfo(files[0]).file_size > 128_000_000:
                raise ValueError("Check ESA archive format")
            data = z.read(files[0])
    lines = data.splitlines()
    if not lines or not lines[0].startswith(b"solution_id,source_id,transit_id,"):
        raise ValueError("No Gaia epoch spectra returned")
    bodies = [line for line in lines[1:] if line.strip()]
    if not bodies or any(
        line.split(b",", 2)[1] != str(sid).encode("ascii") for line in bodies
    ):
        raise ValueError("Source ID mismatch")
    return b"\n".join([lines[0]] + bodies) + b"\n"


def ensure(folder, ids, download=False):
    meta = manifest()
    for sid in map(str, ids):
        r = meta[sid]
        p = folder / f"{sid}.csv.gz"
        if p.is_file():
            raw = gzip.decompress(p.read_bytes())
        elif download:
            raw = fetch(sid)
        else:
            raise FileNotFoundError(
                f"Missing {p}. Pass --download to retrieve public transits."
            )
        digest = hashlib.sha256(raw).hexdigest()
        if digest != r["sha256"] or len(raw.splitlines()) != int(r["n"]) + 1:
            raise ValueError(
                f'Check version or row order for {sid}. Got SHA-256 {digest}. Expected {r["sha256"]}.'
            )
        if not p.exists():
            folder.mkdir(exist_ok=True, parents=True)
            with p.open("xb") as f:
                f.write(gzip.compress(raw, compresslevel=2, mtime=0))
        print(f'Verified {sid} with {r["n"]} rows', flush=True)

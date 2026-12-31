"""Read the two public Gaia RVS series and verify archive identity."""

import gzip, io, hashlib, zipfile
from pathlib import Path
import numpy as np
import pandas as pd
from astropy.io import fits

HERE = Path(__file__).resolve().parent
sid = 6454667205379624704
std = 4345775217221821312
BASE = "https://gea.esac.esa.int/data-server/data"
P = [
    "source_id",
    "transit_id",
    "obs_time_rv",
    "is_contaminated",
    "combined_ccds",
    "deblended_ccds",
]


def unpack(b):
    if b.startswith(b"PK"):
        with zipfile.ZipFile(io.BytesIO(b)) as z:
            fields = [nm for nm in z.namelist() if not nm.endswith("/")]
            if len(fields) != 1:
                raise ValueError("Expected one Gaia table")
            return unpack(z.read(fields[0]))
    if b.startswith(b"\x1f\x8b"):
        return unpack(gzip.decompress(b))
    return b


def query(dest):
    import requests, time

    dest.mkdir(exist_ok=True, parents=True)
    for k, n, fmt in [(sid, "hd197906.fits", "fits"), (std, "18sco.csv.gz", "csv")]:
        p = dest / n
        if p.exists():
            continue
        r = requests.get(
            BASE,
            params=dict(
                ID=str(k),
                RELEASE="Gaia DR4",
                RETRIEVAL_TYPE="EPOCH_SPECTRUM_RVS",
                DATA_STRUCTURE="DATAMODEL_GAIA",
                FORMAT=fmt,
            ),
            timeout=120,
        )
        r.raise_for_status()
        d = unpack(r.content)
        if fmt == "fits":
            if not d.startswith(b"SIMPLE"):
                raise ValueError("Expected a FITS file")
            read_target(d)
        else:
            if not d.startswith(b"solution_id,"):
                raise ValueError("Expected a CSV")
            read_standard(d)
            d = gzip.compress(d, mtime=0)
        with p.open("xb") as f:
            f.write(d)
        print("Downloaded", n)
        time.sleep(2)


def select(a, sid, early):
    assert np.all(a["source_id"] == sid)
    assert (
        len(np.unique(a["transit_id"])) == len(a["transit_id"])
        and a["source_id"].dtype.kind == "i"
    )
    f = a["flux"]
    e = a["flux_error"]
    assert f.shape == e.shape and f.shape[1] == 961
    ok = np.isfinite(f) & np.isfinite(e) & (e > 0)
    good = (
        (ok.sum(1) > 780)
        & (~a["is_contaminated"].astype(bool))
        & (a["deblended_ccds"] == 0)
    )
    j = np.flatnonzero(good & ((a["obs_time_rv"] < 3000) == early))
    j = j[np.argsort(a["obs_time_rv"][j])]
    d = np.diff(a["obs_time_rv"][j]) < 0.005
    if sid != std:
        j = j[~(np.r_[False, d] | np.r_[d, False])]
    return dict(
        sid=np.int64(sid),
        tid=a["transit_id"][j].astype(np.int64),
        t=a["obs_time_rv"][j].astype(np.float64),
        nccd=a["combined_ccds"][j].astype("i1"),
        f=f[j].astype("f"),
        e=e[j].astype("f"),
    )


def read_standard(raw):
    a = pd.read_csv(io.BytesIO(raw))
    cols = {c: a[c].to_numpy() for c in P}
    for c in ["flux", "flux_error"]:
        cols[c] = np.stack(
            [
                np.fromstring(s[1:-1].replace("null", "nan"), sep=",", dtype="f")
                for s in a[c]
            ]
        )
    return select(cols, std, True)


def read_target(raw):
    with fits.open(io.BytesIO(raw), memmap=False) as z:
        (a,) = [
            h.data
            for h in z[1:]
            if h.data is not None and "obs_time_rv" in {c.lower() for c in h.columns.names}
        ]
        t = {c: np.asarray(a[c], dtype=a[c].dtype.newbyteorder("=")) for c in P}
        for c in ["flux", "flux_error"]:
            t[c] = np.stack([a[j][c] for j in range(len(a))]).astype("f")
    check = (
        pd.DataFrame({p: t[p] for p in P}).sort_values("obs_time_rv").reset_index(drop=True)
    )
    ref = pd.read_csv(HERE / "epochs.csv", float_precision="round_trip")
    pd.testing.assert_frame_equal(check, ref, check_dtype=False, check_exact=True)
    return select(t, sid, True), select(t, sid, False)


def digest(x):
    h = hashlib.sha256()
    for col, dtype in [
        ("tid", "<i8"),
        ("t", "<f8"),
        ("nccd", "i1"),
        ("f", "<f4"),
        ("e", "<f4"),
    ]:
        u = x[col].astype(dtype, copy=True)
        if u.dtype.kind == "f":
            u[np.isnan(u)] = np.nan
        h.update(u.tobytes())
    return h.hexdigest()


def load(dest):
    if not __debug__:
        raise RuntimeError("Run Python without -O so all checks are enabled.")
    first, last = read_target(unpack((dest / "hd197906.fits").read_bytes()))
    template = read_standard(unpack((dest / "18sco.csv.gz").read_bytes()))
    actual = tuple(digest(x) for x in (first, last, template))
    expected = (
        "808f3140fbef7a1190672a5eb6af8fb99d32f200baed1980a435a9d9f746404d",
        "f5d8e29b6514fad63b75fa8e4a5f86438daea76c11aeeb6337c78222f89bd2ce",
        "da4c6e5faee1b08cbdb267ef5b566fd8011cc6ffa25dada56593b9b4413d1f20",
    )
    if actual != expected:
        raise ValueError("Selected Gaia values differ from the original extraction")
    return first, last, template

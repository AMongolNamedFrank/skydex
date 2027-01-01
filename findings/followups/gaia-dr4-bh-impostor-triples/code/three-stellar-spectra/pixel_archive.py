"""Verify the TESSCut images and recover two time axes for the same frames."""

from dataclasses import dataclass
from hashlib import sha256
from io import BytesIO
from pathlib import Path
from urllib.request import urlopen
from zipfile import ZipFile

import numpy as np
import pandas as pd
from astropy import units as u
from astropy.constants import c
from astropy.coordinates import SkyCoord, get_body_barycentric
from astropy.io import fits
from astropy.time import Time
from astropy.utils import iers
from astropy.wcs import WCS

iers.conf.auto_download = False
HERE = Path(__file__).resolve().parent
TIC = 445479192
POINT = (29.585809, 58.015471)
DAY = 86400.0
MAX_BYTES = 64_000_000


def verify(test, message):
    if not test:
        raise ValueError(message)


def table(name):
    return pd.read_csv(HERE / name, float_precision="round_trip")


def image_digest(frames):
    """I hash the analyzed arrays in a fixed order and byte order."""
    digest = sha256()
    for key, dtype in (
        ("TIME", "<f8"),
        ("TIMECORR", "<f4"),
        ("QUALITY", "<i4"),
        ("CADENCENO", "<i8"),
        ("FLUX", "<f4"),
        ("FFI_FILE", "S38"),
    ):
        digest.update(np.asarray(frames[key], dtype=dtype).tobytes())
    return digest.hexdigest()


def cutout(record, folder, download):
    sec = record.sec
    name = f"tic{TIC}_s{sec:04d}.zip"
    url = (
        "https://mast.stsci.edu/tesscut/api/v0.1/astrocut?"
        f"ra={POINT[0]}&dec={POINT[1]}&y=11&x=11&units=px&sector={sec}"
    )
    verify(
        (record.zip_name, record.tesscut_url) == (name, url),
        "Check the cutout manifest",
    )
    path = folder / name
    fetch = download and not path.exists()
    if fetch:
        with urlopen(url, timeout=240) as response:
            data = response.read(MAX_BYTES + 1)
    else:
        if not path.is_file():
            raise FileNotFoundError(
                f"Missing {name}. Supply its ZIP or use --download."
            )
        verify(path.stat().st_size <= MAX_BYTES, "Unexpected ZIP size")
        data = path.read_bytes()
    verify(len(data) <= MAX_BYTES, "Unexpected response size")
    with ZipFile(BytesIO(data)) as archive:
        members = [
            x for x in archive.infolist() if x.filename.lower().endswith(".fits")
        ]
        verify(
            len(members) == 1 and members[0].file_size <= MAX_BYTES,
            "Check the ZIP contents",
        )
        payload = archive.read(members[0])
    with fits.open(BytesIO(payload), memmap=False) as hdus:
        h, g = hdus[0].header, hdus[1].header
        frames = hdus[1].data.copy()
        wcs = WCS(hdus[2].header)
    for header, expected in (
        (
            h,
            dict(
                TELESCOP="TESS", FFI_TYPE="SPOC", SECTOR=sec, CAMERA=2, CCD=record.ccd
            ),
        ),
        (
            g,
            dict(
                TIMESYS="TDB",
                TIMEUNIT="d",
                TIMEREF="SOLARSYSTEM",
                TIMEPIXR=0.5,
                BJDREFI=2457000,
                BJDREFF=0.0,
            ),
        ),
    ):
        for key, value in expected.items():
            verify(header[key] == value, f"Unexpected {key} in sector {sec}")
    verify(abs(g["TIMEDEL"] - record.cad_days) * DAY < 1e-6, "Cadence changed")
    verify(frames.FLUX.shape == (record.n, 11, 11), "Image count or shape changed")
    verify(
        (frames.TIME.itemsize, frames.TIMECORR.itemsize, frames.FLUX.itemsize)
        == (8, 4, 4),
        "Check pixel data types",
    )
    verify(
        image_digest(frames) == record.arrays_sha256,
        f"Pixel or time data changed in sector {sec}",
    )
    xy = wcs.all_world2pix([POINT], 0)[0]
    verify(np.linalg.norm(xy - [record.x, record.y]) < 1e-6, "Target WCS changed")
    matrix = np.array([[record.m11, record.m12], [record.m21, record.m22]])
    verify(
        np.max(abs(wcs.pixel_scale_matrix - matrix)) < 1e-10,
        "Plate scale or orientation changed",
    )
    if sha256(data).hexdigest() != record.zip_sha256:
        print(
            f"Sector {sec} ZIP bytes differ. Verified the analyzed arrays and target WCS."
        )
    if sha256(payload).hexdigest() != record.fits_sha256:
        print(
            f"Sector {sec} FITS bytes differ. Verified the analyzed arrays and target WCS."
        )
    if fetch:
        folder.mkdir(parents=True, exist_ok=True)
        with path.open("xb") as f:
            f.write(data)
    return frames, wcs, xy


def get_qlp(record, folder, raw):
    """I reconstruct flags and cadence numbers exactly and interpolate only the QLP delay."""
    a = table("pixel_schedule.csv")
    a = a[a.sec == record.sec]
    k = a.row.to_numpy()
    idx = np.arange(len(raw))
    verify(
        k[0] == 0 and k[-1] == len(raw) - 1 and np.all(np.diff(k) > 0),
        "Incomplete anchors",
    )
    j = np.searchsorted(k, idx, side="right") - 1
    cad = a.cad.to_numpy()[j] + idx - k[j]
    good = a.good.to_numpy(bool)[j]
    qtime = raw + np.interp(idx, k, a.qlp_btjd.to_numpy() - raw[k])
    verify(
        np.all(np.diff(cad) > 0) and np.all(np.diff(qtime) > 0), "QLP row order changed"
    )
    if folder is None:
        return cad, good, qtime, None
    name = record.qlp_url.rsplit("/", 1)[-1]
    data = (folder / name).read_bytes()
    verify(sha256(data).hexdigest() == record.qlp_sha256, "QLP file version changed")
    with fits.open(BytesIO(data), memmap=False) as hdus:
        header, q = hdus[1].header, hdus[1].data
        verify(
            header["TICID"] == TIC and hdus[0].header["SECTOR"] == record.sec,
            "Wrong QLP source",
        )
        verify(
            np.array_equal(cad, q.CADENCENO) and np.array_equal(good, q.QUALITY == 0),
            "Cadence or quality mismatch",
        )
        err = np.max(abs(qtime - q.TIME)) * DAY
        verify(err < record.max_interp_s + 1e-6, "QLP interpolation changed")
        print(
            f"Sector {record.sec} QLP verified. Maximum interpolation error {err:.6f} s"
        )
        key = "DET_FLUX" if "DET_FLUX" in q.names else "KSPSAP_FLUX"
        return cad, good, q.TIME.astype(float), q[key].astype(float)


@dataclass
class Visit:
    sec: int
    cad_days: float
    wcs: WCS
    xy: np.ndarray
    flux: np.ndarray
    native: np.ndarray
    joint: np.ndarray
    qgood: np.ndarray
    qtime: np.ndarray
    earth: np.ndarray
    qflux: np.ndarray | None


def read_visit(record, args):
    frames, wcs, xy = cutout(record, args.pixels, args.download)
    raw = frames.TIME.astype(float) - frames.TIMECORR.astype(float)
    native = (frames.QUALITY == 0) & np.isfinite(frames.FLUX).all((1, 2))
    cad, good, qtime, qflux = get_qlp(record, args.qlp, raw)
    joint = native & good
    elapsed = np.diff(raw) * DAY
    nominal = np.diff(cad) * record.cad_days * DAY
    error = np.max(abs(elapsed - nominal))
    verify(error < 0.05, "Native elapsed times disagree with cadence numbers")
    t = Time(2457000.0, raw, format="jd", scale="tdb")
    direction = SkyCoord(*POINT, unit=u.deg).cartesian.xyz.value
    xyz = (
        get_body_barycentric("earth", t, ephemeris="builtin").xyz.to_value(u.m)
        / c.value
    )
    earth = raw + (direction @ xyz) / DAY
    qdelay = (qtime - raw) * DAY
    delta = (qtime - earth) * DAY
    jumps = np.flatnonzero(abs(np.diff(delta)) > 50.0)
    half = int(np.sum(abs(frames.TIME - qtime) >= record.cad_days / 2))
    print(
        f"Sector {record.sec} joint frames {joint.sum()} of {len(raw)}. "
        f"Worst cadence step error {error:.5f} s. Half-cadence disagreements {half}."
    )
    for i in jumps:
        print(
            f"Clock alert between QLP cadences {cad[i]} and {cad[i+1]}. "
            f"Native elapsed {elapsed[i]:.4f} s, QLP elapsed {(qtime[i+1]-qtime[i])*DAY:.4f} s, "
            f"QLP delay change {qdelay[i+1]-qdelay[i]:.4f} s."
        )
    edges = np.r_[0, jumps + 1, len(raw)]
    audit = []
    for lo, hi in zip(edges, edges[1:]):
        z = delta[lo:hi]
        sample = np.unique(np.linspace(lo, hi - 1, 4, dtype=int))
        stamps = [s[4:17] for s in frames.FFI_FILE[sample]]
        starts = Time(
            [":".join([s[:4], s[4:7], s[7:9], s[9:11], s[11:13]]) for s in stamps],
            format="yday",
            scale="utc",
        )
        half_error = np.max(abs((t[sample] - starts).sec - record.cad_days * DAY / 2.0))
        audit.append(
            dict(
                sec=record.sec,
                start_row=lo,
                end_row=hi - 1,
                n=hi - lo,
                cadence_start=cad[lo],
                cadence_end=cad[hi - 1],
                native_start=raw[lo],
                native_end=raw[hi - 1],
                qlp_start=qtime[lo],
                qlp_end=qtime[hi - 1],
                qlp_delay_start_s=qdelay[lo],
                qlp_delay_end_s=qdelay[hi - 1],
                qlp_minus_earth_min_s=z.min(),
                qlp_minus_earth_max_s=z.max(),
                qlp_good=good[lo:hi].sum(),
                joint=joint[lo:hi].sum(),
                max_step_error_s=error,
                sector_half_cadence_count=half,
                sampled_ffi_max_error_s=half_error,
                clock_alert_after=hi < len(raw),
            )
        )
        print(
            f"  Rows {lo} to {hi-1} QLP minus Earth {z.min():+.2f} to {z.max():+.2f} s. "
            f"Sampled FFI start check within {half_error:.3f} s"
        )
    if record.sec == 85:
        g = qtime[joint]
        i = np.argmax(np.diff(g))
        print(f"  Largest joint gap {g[i]:.6f} to {g[i+1]:.6f} BTJD")
    visit = Visit(
        record.sec,
        record.cad_days,
        wcs,
        xy,
        frames.FLUX,
        native,
        joint,
        good,
        qtime,
        earth,
        qflux,
    )
    return visit, audit

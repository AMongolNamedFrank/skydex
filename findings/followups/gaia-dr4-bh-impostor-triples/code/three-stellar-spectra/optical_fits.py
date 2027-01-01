"""Retrieve, check and measure the three public LAMOST DR8 v1.0 visits."""

import csv
import gzip
import hashlib
import io
from dataclasses import dataclass
from functools import lru_cache

import numpy as np
from astropy.coordinates import SkyCoord
from astropy.io import fits
from astropy.time import Time
from scipy.linalg import lstsq
from scipy.ndimage import gaussian_filter1d

from optical_stats import (
    BLUE,
    C,
    CENTRE,
    DELTA,
    HERE,
    LOW,
    VELOCITY,
    require,
    subset,
    summarize,
    verify_forecasts,
)


def manifest():
    # Only the ten source URLs in the original manifest may be requested.
    raw = (HERE / "optical_inputs.csv").read_bytes().replace(b"\r\n", b"\n")
    expected = "d28ecfdac7c69c63357dcc1dc52da68ba5fc9c1fa657bc921a08249d13de6e4e"
    require(hashlib.sha256(raw).hexdigest() == expected, "Source manifest changed")
    return {r["key"]: r for r in csv.DictReader(io.StringIO(raw.decode("utf-8")))}


def source(folder, key, download):
    """Read an existing file or save a missing one using exclusive creation."""
    item = manifest()[key]
    path = folder / item["filename"]
    size = int(item["bytes"])
    present = path.exists()
    if present:
        require(path.is_file() and path.stat().st_size == size, f"Check size of {path}")
        data = path.read_bytes()
    elif download:
        print(f"Retrieving {item['filename']}", flush=True)
        import requests

        with requests.get(item["url"], timeout=(12, 180), stream=True) as response:
            response.raise_for_status()
            data = response.raw.read(size + 1, decode_content=True)
    else:
        raise FileNotFoundError(f"Missing {path}. Supply this file or use --download.")
    digest = hashlib.sha256(data).hexdigest()
    require(
        len(data) == size and digest == item["sha256"],
        f"Check release or file for {path.name}. Got SHA-256 {digest}",
    )
    if not present:
        folder.mkdir(parents=True, exist_ok=True)
        with path.open("xb") as stream:
            stream.write(data)
    print(f"Verified {path.name}", flush=True)
    return data


class Atlas:
    """Solar absorption interpolated on a 1 km/s log wavelength grid."""

    def __init__(self, raw):
        with fits.open(io.BytesIO(raw)) as hd:
            wl = 1e8 / hd[1].data["v"][::-1].astype(float)
            flux = hd[1].data["s"][::-1].astype(float)
        keep = (
            np.isfinite(wl)
            & np.isfinite(flux)
            & (((wl > 5005) & (wl < 5380)) | ((wl > 6270) & (wl < 6830)))
        )
        x = C * np.log(wl[keep])
        require(np.all(np.diff(x) > 0) and len(x) == 179233, "Unexpected solar grid")
        self.grid = np.arange(x[0], x[-1], 1.0)
        self.lines = np.interp(self.grid, x, 1 - flux[keep])

    @lru_cache(maxsize=10)
    def smooth(self, sigma):
        return gaussian_filter1d(self.lines, float(sigma))

    def __call__(self, x, velocity, sigma=32.0):
        return np.interp(
            x - np.asarray(velocity)[..., None], self.grid, self.smooth(sigma)
        )


@dataclass
class Block:
    wl: np.ndarray
    y: np.ndarray
    w: np.ndarray
    exposure: int
    arm: str
    index: int


def blocks(wl, flux, ivar, good, i, arm):
    valid = good & np.isfinite(wl) & np.isfinite(flux) & np.isfinite(ivar) & (ivar > 0)
    for j in np.flatnonzero(BLUE == (arm == "B")):
        m = valid & (wl >= LOW[j]) & (wl < LOW[j] + 20)
        if m.sum() < 30:
            continue
        med = np.median(flux[m])
        if med <= 0:
            continue
        w = ivar[m] * med * med
        yield Block(
            wl[m], 1 - flux[m] / med, np.minimum(w, 2 * np.median(w)), i, arm, j
        )


def load_visit(raw, visit, f):
    """Use only the six named single-exposure extensions, omitting both coadds."""
    rows = np.flatnonzero(f["visit"] == visit)
    out, seen = [], set()
    with fits.open(io.BytesIO(gzip.decompress(raw))) as hd:
        h = hd[0].header
        for key, name in (
            ("OBSID", "ObsID"),
            ("PLANID", "planid"),
            ("SPID", "spid"),
            ("FIBERID", "fiber"),
        ):
            require(np.all(f[name][rows] == h[key]), f"Identity mismatch in {key}")
        star = SkyCoord(29.58580946131423, 58.01547055584551, unit="deg")
        point = SkyCoord(h["RA"], h["DEC"], unit="deg")
        require(
            point.separation(star).arcsec < 1 and h["HELIO"] and h["VACUUM"],
            "Unexpected pointing or wavelength frame",
        )
        for ext in hd[1:]:
            if not ext.name.startswith(("B-", "R-")):
                continue
            arm, lmjm = ext.name.split("-")
            (i,) = rows[f["LMJM"][rows] == int(lmjm)]
            require(
                int(ext.header["LMJM"]) == int(lmjm) and (i, arm) not in seen,
                "Duplicate exposure or ambiguous extension",
            )
            seen.add((i, arm))
            flux, ivar, logwl, mask = (
                ext.data[k].astype(float) for k in ("FLUX", "IVAR", "LOGLAM", "PIXMASK")
            )
            wl = 10.0**logwl
            if np.all(np.diff(wl) < 0):
                wl, flux, ivar, mask = (a[::-1] for a in (wl, flux, ivar, mask))
            require(np.all(np.diff(wl) > 0), "Nonmonotone native wavelengths")
            wl *= np.exp(f["zp" + arm][i] / C)
            out.extend(blocks(wl, flux, ivar, mask == 0, i, arm))
    require(len(seen) == 6 and len(out) == 99, "Incomplete exposure or block coverage")
    return out


def load(folder, f, download):
    t = Time(f["BJDmid"], scale="tdb", format="jd").tcb.jd - 2455197.5
    np.testing.assert_allclose(t, f["tTCB"], rtol=0, atol=5.1e-7)
    verify_forecasts(f, exact_epochs=t)
    visits = {
        v: load_visit(source(folder, f"visit{v}", download), v, f) for v in (1, 2, 3)
    }
    return visits, Atlas(source(folder, "solar", download))


def design(
    block, f, atlas, sigma=32.0, degree=2, spread=25.0, kind="", zero=0, sky=False
):
    """Return weighted residualized target templates and their squared norms."""
    row = f[block.exposure]
    order = "ACB" if row["visit"] == 2 else "ABC"
    v = np.array([row[k + kind] for k in order]) + zero * row["zp" + block.arm]
    x = C * np.log(block.wl)
    n = (block.wl - LOW[block.index]) / 10 - 1
    other = (v[:2, None] + np.array([-spread, 0.0, spread])).ravel()
    if sky:
        other = np.r_[other, -25.0, 0.0, 25.0]
    w = np.sqrt(block.w)
    basis = np.vstack((np.vander(n, degree + 1).T, atlas(x, other, sigma))) * w
    u, s, _ = np.linalg.svd(basis.T, full_matrices=False)
    Q = u[:, s > s[0] * 1.0e-10]
    test = atlas(x, v[2] + DELTA, sigma) * w
    r = test - (test @ Q) @ Q.T
    return r * w, np.sum(r * r, axis=1)


def scores(visit_blocks, f, atlas, **options):
    S, F = np.zeros((2, len(LOW), len(DELTA)))
    for b in visit_blocks:
        a, norm = design(b, f, atlas, **options)
        S[b.index] += a @ b.y
        F[b.index] += norm
    return S, F


def qr_check(visit_blocks, f, atlas, S, F):
    """Independently project the data and template via pivoted QR in reverse order."""
    s, norm = np.zeros((2, len(LOW)))
    for b in visit_blocks:
        row = f[b.exposure]
        order = "ACB" if row["visit"] == 2 else "ABC"
        x = C * np.log(b.wl[::-1])
        q = b.wl[::-1] - LOW[b.index] - 10.0
        lines = [atlas(x, row[k] + dv) for k in order[:2] for dv in (0, -25, 25)]
        X = np.array([np.ones(len(q)), q, q * q, *lines]).T
        Y = np.column_stack([b.y[::-1], atlas(x, row[order[2]])])
        w = np.sqrt(b.w[::-1, None])
        beta = lstsq(w * X, w * Y, lapack_driver="gelsy")[0]
        u, v = (w * (Y - X @ beta)).T
        s[b.index] += u @ v
        norm[b.index] += v @ v
    np.testing.assert_allclose(s, S[:, CENTRE], atol=2e-8, rtol=1e-10)
    np.testing.assert_allclose(norm, F[:, CENTRE], atol=2e-8, rtol=1e-10)


def line_samples(visit_blocks, f):
    """Two 20 Å windows of corrected measured flux for the figure."""
    for b in visit_blocks:
        if LOW[b.index] in (5150, 5170):
            row = f[b.exposure]
            for wl, flux, err in zip(b.wl, 1 - b.y, 1 / np.sqrt(b.w)):
                yield row["visit"], row["LMJM"], LOW[b.index], wl, flux, err


def profiles(visit_blocks, f, atlas):
    """Broad fixed-velocity scan for display, independent of the detection decision."""
    S, F = np.zeros((2, 3, 2, len(VELOCITY)))
    D = np.zeros((3, 2, 1))
    for b in visit_blocks:
        row = f[b.exposure]
        visit = row["visit"]
        arm = int(b.arm == "R")
        v0 = row["A"]
        v1 = {1: 0.5 * (row["B"] + row["C"]), 2: row["C"], 3: row["B"]}[visit]
        x = C * np.log(b.wl)
        w = np.sqrt(b.w)
        base = np.vander((b.wl - LOW[b.index] - 10.0) / 10.0, 3).T
        lines = atlas(x, [v0 - 25, v0, v0 + 25, v1 - 25, v1, v1 + 25])
        template = atlas(x, VELOCITY) * w
        y = b.y * w
        for k in range(3):
            X = np.vstack((base, lines[: 3 * k])) * w
            Q = np.linalg.qr(X.T)[0]
            r = template - (template @ Q) @ Q.T
            a = y - Q @ (Q.T @ y)
            S[k, arm] += r @ y
            F[k, arm] += np.sum(r * r, axis=1)
            D[k, arm] += a @ a
    score = S.sum(axis=1) / np.sqrt(F.sum(axis=1))
    normalized = score / np.sqrt(D.sum(axis=1))
    by_arm = S[2] / np.sqrt(F[2] * D[2])
    # At projected velocities the residual template can be almost zero. For
    # display also correlate residual data against a continuum-only template.
    fraction = F[1:].sum(axis=1) / F[0].sum(axis=0)
    display = normalized[1:] * np.sqrt(fraction)
    return np.column_stack(
        [
            np.full(len(VELOCITY), visit),
            VELOCITY,
            normalized.T,
            by_arm.T,
            score.T,
            display.T,
            fraction.T,
        ]
    )


def local_peaks(grid, score):
    """Parabolic peaks for all three exposures and all block deletions."""
    i = np.argmax(score, axis=-1)
    j = np.clip(i, 1, len(grid) - 2)
    a, b, c = np.moveaxis(
        np.take_along_axis(score, j[..., None] + np.array([-1, 0, 1]), axis=-1), -1, 0
    )
    correction = np.clip(0.5 * (a - c) / np.minimum(a - 2 * b + c, -1e-10), -0.5, 0.5)
    return np.where(i == j, grid[j] + 0.5 * correction, grid[i])


def changes(bb, f, atlas, scan):
    """Exploratory exposure-to-exposure changes around the observed visit peaks."""
    visit = int(scan[0, 0])
    centres = [scan[np.argmax(scan[:, j]), 1] for j in (2, 3, 3)]
    grids = np.asarray(centres)[:, None] + np.arange(-44.0, 44.01, 0.5)
    for sigma in (32, 23, 44):
        sf = np.zeros((2, 3, 3, len(LOW), grids.shape[1]))
        for b in bb:
            row = f[b.exposure]
            x = C * np.log(b.wl)
            w = np.sqrt(b.w)
            columns = list(np.vander((b.wl - LOW[b.index] - 10.0) / 10.0, 3).T)
            for k, key in enumerate(("", "A", "B" if visit == 3 else "C")):
                if k == 1 or (k == 2 and visit > 1):
                    columns.extend(atlas(x, row[key] + np.array([-25, 0, 25]), sigma))
                Q = np.linalg.qr((np.asarray(columns) * w).T)[0]
                T = atlas(x, grids[k], sigma) * w
                r = T - (T @ Q) @ Q.T
                sf[:, k, b.exposure % 3, b.index] = r @ (b.y * w), np.sum(r * r, axis=1)
        for label, mask in (
            ("all", LOW > 0),
            ("blue", BLUE),
            ("red", ~BLUE),
            ("omit_mg", (LOW < 5150) | (LOW >= 5210)),
        ):
            if sigma != 32 and label != "all":
                continue
            x = sf[:, :, :, mask]
            total = x.sum(axis=3, keepdims=True)
            s, norm = np.concatenate((total, total - x), axis=3)
            v = [local_peaks(g, y) for g, y in zip(grids, s / np.sqrt(norm))]
            for k in (1, 2):
                if visit == 1 and k == 2:
                    continue
                for target, y in (
                    ("raw", v[0]),
                    ("residual", v[k]),
                    ("difference", v[k] - v[0]),
                ):
                    z = np.vstack((y, y[2] - y[0]))
                    err = z[:, 1:].std(axis=1) * np.sqrt(z.shape[1] - 2)
                    yield visit, sigma, k, label, target, *z[:, 0], *err


# All variants and broad profiles are diagnostics. Only primary enters the decision.
VARIANTS = {
    "primary": {},
    "flat": {"kind": "flat"},
    "calcium": {"kind": "ca"},
    "sigma23": {"sigma": 23.0},
    "sigma44": {"sigma": 44.0},
    "spread40": {"spread": 40.0},
    "degree1": {"degree": 1},
    "degree4": {"degree": 4},
    "zp_minus": {"zero": -1},
    "zp_plus": {"zero": 1},
    "sky": {"sky": True},
}


def reduce_visits(visits, f, atlas):
    windows, scans, samples, checks, parts, trends = [], [], [], [], [], []
    for visit, bb in visits.items():
        scan = profiles(bb, f, atlas)
        scans.extend(scan)
        trends.extend(changes(bb, f, atlas, scan))
        samples.extend(line_samples(bb, f))
        if visit == 1:
            continue
        for label, options in VARIANTS.items():
            S, F = scores(bb, f, atlas, **options)
            result = summarize(S, F)
            checks.append((visit, label, *result.values()))
            if label != "primary":
                continue
            qr_check(bb, f, atlas, S, F)
            for j, lower in enumerate(LOW):
                windows.extend(
                    (visit, int(lower), int(delta), s, norm)
                    for delta, s, norm in zip(DELTA, S[j], F[j])
                )
            for name, mask in (
                ("blue", BLUE),
                ("red", ~BLUE),
                ("omit_mg", (LOW < 5150) | (LOW >= 5210)),
            ):
                parts.append((visit, name, *subset(S, F, mask)))
            for i in np.flatnonzero(f["visit"] == visit):
                s, norm = scores([b for b in bb if b.exposure == i], f, atlas)
                parts.append((visit, str(f["LMJM"][i]), *subset(s, norm, LOW > 0)))
    return {
        "blocks": (("visit", "lo_A", "offset_kms", "S", "F"), windows),
        "checks": (("visit", "fit", *result), checks),
        "changes": (
            (
                "visit",
                "sigma",
                "projected",
                "sample",
                "peak",
                "v1",
                "v2",
                "v3",
                "change",
                "jk1",
                "jk2",
                "jk3",
                "jk_change",
            ),
            trends,
        ),
        "subsets": (("visit", "sample", "coef", "jk", "offset_kms"), parts),
        "profiles": (
            (
                "visit",
                "velocity_kms",
                "raw",
                "minus_A",
                "residual",
                "residual_blue",
                "residual_red",
                "score_raw",
                "score_minus_A",
                "score_residual",
                "ccf_minus_A",
                "ccf_residual",
                "fraction_A",
                "fraction_residual",
            ),
            scans,
        ),
        "lines": (
            ("visit", "LMJM", "lo_A", "wave_A", "flux_ratio", "effective_sigma"),
            samples,
        ),
    }

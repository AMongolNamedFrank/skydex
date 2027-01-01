"""Validate the supplied data and read the spectra, eclipse attenuation and scan directions."""

import csv
import json
import gzip
import hashlib
import io
from pathlib import Path
from types import SimpleNamespace
import numpy as np

HERE = Path(__file__).resolve().parent
SOURCE = "536205054631910784"
REFERENCE = "4345775217221821312"


def load_files(spectra, photometry):
    curves, data = {}, {}
    with (HERE / "recoil_inputs.csv").open() as f:
        manifest = list(csv.DictReader(f))
    for item in manifest:
        name, role = item["filename"], item["role"]
        if role == "spectra":
            path = spectra / name
            if not path.exists():
                path = path.with_suffix("")
            payload = path.read_bytes()
            if payload.startswith(b"\x1f\x8b"):
                payload = gzip.decompress(payload)
            payload = b"\n".join(line for line in payload.splitlines() if line) + b"\n"
        else:
            path = photometry / name
            if role == "tess":
                sector = int(item["sector"])
                if not path.exists():
                    path = photometry / f"E0_368334842_{sector}.raw"
                curves[sector] = path
            else:
                if not path.exists():
                    path = photometry / (
                        "al4_ep_0.raw" if role == "photometry" else "al4_ast_0.raw"
                    )
                if not path.exists():
                    continue
            payload = path.read_bytes()
        if hashlib.sha256(payload).hexdigest() != item["sha256"]:
            if role == "tess":
                raise ValueError(
                    f"Different SHA-256 for {name}. Check the data version."
                )
            header, *body = payload.splitlines()
            ordered = (
                b"\n".join([header, *sorted(line for line in body if line)]) + b"\n"
            )
            if hashlib.sha256(ordered).hexdigest() != item["sorted_csv_sha256"]:
                raise ValueError(
                    f"Different data in {name}. Check the Gaia release and format."
                )
            print(f"Matched {name} after sorting CSV records")
        if role != "tess":
            sid = name.split(".")[0] if role == "spectra" else SOURCE
            rows = list(csv.DictReader(io.StringIO(payload.decode())))
            if not rows or any(row["source_id"] != sid for row in rows):
                raise ValueError(f"Missing or mismatched source in {name}")
            if len({row["transit_id"] for row in rows}) != len(rows):
                raise ValueError(f"Repeated transit in {name}")
            data[sid if role == "spectra" else role] = rows
    return curves, data


def vector(row, name):
    return np.fromstring(row[name].strip("()[]").replace("null", "nan"), sep=",")


def spectra(rows):
    t, identifiers, flux, noise = [], [], [], []
    for row in sorted(rows, key=lambda a: float(a["obs_time_rv"])):
        if (
            row["is_contaminated"].lower() != "false"
            or int(row["deblended_ccds"])
            or int(row["combined_ccds"]) < 1
        ):
            continue
        r, s = vector(row, "flux"), vector(row, "flux_error")
        if len(r) != 961 or len(s) != 961:
            raise ValueError("Invalid spectral length")
        good = np.isfinite(r)
        if good.mean() < 0.90:
            continue
        r[~good] = np.interp(np.flatnonzero(~good), np.flatnonzero(good), r[good])
        t.append(float(row["obs_time_rv"]))
        identifiers.append(row["transit_id"])
        flux.append(np.clip(r, -0.2, 1.8))
        noise.append(np.nanmedian(np.where(s > 0, s, np.nan)))
    weight = 1 / np.square(noise)
    weight = np.clip(weight, 0.25 * np.median(weight), 2.5 * np.median(weight))
    if not np.all(np.isfinite(weight)):
        raise ValueError("Invalid uncertainties")
    return SimpleNamespace(
        t=np.array(t),
        ids=identifiers,
        flux=np.array(flux),
        w=weight,
        visit=np.r_[0, np.cumsum(np.diff(t) > 1.0)],
    )


def auxiliary(data, ids):
    supplied = {}
    if "photometry" in data:
        rows = data["photometry"]
        base = np.nanmedian(
            [float(r["g_flux"] or "nan") for r in rows if int(r["g_n_obs"]) >= 6]
        )
        flux = {r["transit_id"]: float(r["g_flux"] or base) for r in rows}
        dip = 1 - np.array([flux.get(i, base) for i in ids]) / base
        supplied["dip"] = np.where(dip > 0.015, dip, 0.0)
    if "astrometry" in data:
        rows = {r["transit_id"]: r for r in data["astrometry"]}
        angles = [vector(rows[i], "scan_pos_angle") for i in ids]
        supplied["angle_deg"] = np.array(
            [np.nanmedian(a) if np.isfinite(a).any() else np.nan for a in angles]
        )
        supplied["parallax_factor"] = np.array(
            [float(rows[i]["parallax_factor_al"] or "nan") for i in ids]
        )
    if len(supplied) < 3:
        with (HERE / "recoil_aux.csv").open() as f:
            saved = {r["transit_id"]: r for r in csv.DictReader(f)}
        for key in ("dip", "angle_deg", "parallax_factor"):
            if key not in supplied:
                supplied[key] = np.array([float(saved[i][key] or "nan") for i in ids])
    rows = [
        dict(transit_id=tid, **{k: v[i] for k, v in supplied.items()})
        for i, tid in enumerate(ids)
    ]
    return rows, SimpleNamespace(**supplied)


def formatted(value, key):
    if isinstance(value, (float, np.floating)):
        if not np.isfinite(value):
            return ""
        if key in ("predicted", "center", "time_tcb"):
            return format(value, ".9f")
        if key in ("angle_deg", "dip", "parallax_factor"):
            return format(value, ".14g")
        return format(value, ".8g")
    return str(value)


def output_table(name, rows, out):
    filename = f"recoil_{name}.csv"
    keys = list(dict.fromkeys(k for row in rows for k in row))
    if out is not None:
        out.mkdir(parents=True, exist_ok=True)
        with (out / filename).open("w", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=keys, lineterminator="\n")
            writer.writeheader()
            for row in rows:
                writer.writerow({k: formatted(v, k) for k, v in row.items()})
        return
    if name == "aux":
        with (HERE / filename).open() as f:
            expected = list(csv.DictReader(f))
    else:
        with (HERE / "recoil_reference.json").open() as f:
            expected = json.load(f)[filename]
    if len(rows) != len(expected) or set(expected[0]) != set(keys):
        raise ValueError(f"Table size changed in {filename}")
    for i, (actual, supplied) in enumerate(zip(rows, expected)):
        for key, original in supplied.items():
            value = actual.get(key, "")
            if formatted(value, key) == original:
                continue
            if isinstance(value, (float, np.floating)) and original:
                if key in (
                    "center",
                    "predicted",
                    "time_tcb",
                    "phase",
                    "rank",
                    "dip",
                    "angle_deg",
                    "parallax_factor",
                ):
                    near = abs(value - float(original)) < 1e-6
                else:
                    near = np.isclose(value, float(original), rtol=0.0005, atol=0.003)
                if near:
                    continue
            raise ValueError(f"Mismatch in {filename} row {i + 1} column {key}")
    print(f"Matched {filename}", flush=True)

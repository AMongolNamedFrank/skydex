"""Measure TESS eclipse times in the images and test the location of the missing light."""

import argparse
from hashlib import sha256
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.optimize import least_squares

from pixel_archive import DAY, HERE, TIC, read_visit, table, verify
from pixel_maps import localize

# Gaia DR4 VariEclipsingBinary, source 505476629519002112
P = 1.0 / 0.8708406937657577
EPOCH = 2738.4881133551944 + P * np.array([0.24269842, 0.741562])
KEY = ["sec", "cyc", "ecl"]
CONTROLS = ["linear", "no_tweak", "fixed_long", "ltte", "rev", "refine"]
FORECAST_SHA = "523ea15d706ef5a8f942506f85e30188c591cd795aea21b031a1b2c32db6903b"


def tcb(btjd):
    """I express BTJD in days of TCB since JD 2455197.5 using IAU 2006 B3."""
    rate = 1.550519768e-8
    return (
        btjd
        + 1802.5
        + (rate * (btjd + (2457000.0 - 2443144.5003725)) + 6.55e-5 / DAY) / (1.0 - rate)
    )


def overlap(z):
    z = np.clip(z, 0.0, 1.0)
    return np.arccos(z) - z * np.sqrt(1.0 - z * z)


def fit_disk(u, y, cadence):
    """I integrate a symmetric two-disk profile over each exposure."""
    out = abs(u) > 0.110
    a, b = np.polynomial.polynomial.polyfit(u[out], y[out], 1)
    deficit = np.maximum(a + b * u - y, 0.0)
    core = abs(u) < 0.097
    mid = np.sum((u * deficit)[core]) / max(np.sum(deficit[core]), 0.025)
    initial = [
        np.clip(mid, -0.029, 0.029),
        0.086,
        0.20,
        0.16,
        np.clip(a, 0.931, 1.069),
        np.clip(b, -0.45, 0.45),
        0.0,
    ]
    bounds = (
        [-0.042, 0.055, 0.001, 0.04, 0.90, -0.55, -2.0],
        [0.042, 0.130, 0.850, 0.39, 1.1, 0.55, 2.0],
    )
    samples = (np.arange(11) - 5.0) * cadence / 11.0
    w = 2 * np.pi / P

    def residual(params):
        t, d, h, depth, a, b, c = params
        z = np.sin((u[:, None] - t + samples) * w) / np.sin(w * d)
        loss = overlap(np.sqrt(h * h + (1.0 - h * h) * z * z)).mean(1) / overlap(h)
        return a + b * u + c * u * u - depth * loss - y

    fit = least_squares(
        residual,
        initial,
        bounds=bounds,
        loss="huber",
        f_scale=0.0035,
        x_scale="jac",
        max_nfev=100,
    )
    t, d, h, depth = fit.x[:4]
    return dict(
        seconds=t * DAY,
        depth=depth,
        half_duration_days=d,
        impact=h,
        success=fit.success,
        active_bounds=" ".join(map(str, np.flatnonzero(fit.active_mask))),
    )


def measure(visit, btjd, flux, valid, normalized=False):
    """I test cadence coverage at the nominal phases without using predicted delays."""
    t = tcb(btjd)
    valid = valid & np.isfinite(flux) & (flux > 0)
    rows = []
    for ecl, epoch in enumerate(EPOCH):
        first = int(np.ceil((t[0] - epoch - 0.10) / P))
        last = int(np.floor((t[-1] - epoch + 0.10) / P))
        for cyc in range(first, last + 1):
            pred = epoch + P * cyc
            dt = t - pred
            picked = valid & (abs(dt) <= 0.200)
            u = dt[picked]
            nwing = min(np.sum((s * u > 0.005) & (s * u < 0.065)) for s in (-1, 1))
            nbase = min(np.sum(s * u > 0.11) for s in (-1, 1))
            ncore = np.sum(abs(u) < 0.04)
            ok = nwing >= 2 and nbase >= 2 and ncore >= 2 and len(u) >= 12
            row = dict(
                sec=visit.sec,
                cyc=cyc,
                ecl=ecl,
                pred=pred,
                n=len(u),
                wing=nwing,
                flank=nbase,
                core=ncore,
                covered=ok,
            )
            if ok:
                f = flux[picked]
                if not normalized:
                    f = f / np.median(f[abs(u) > 0.11])
                row.update(fit_disk(u, f, visit.cad_days))
            rows.append(row)
    return pd.DataFrame(rows)


def alignment(v, archive):
    centers = archive[archive.sec == v.sec].copy()
    if v.qflux is not None:
        fit = measure(v, v.qtime, v.qflux, v.qgood, normalized=True)
        test = fit[fit.covered].merge(
            centers, on=KEY, how="outer", validate="one_to_one"
        )
        error = abs(test.seconds_x - test.seconds_y)
        verify(
            error.notna().all() and error.max() < 0.5, "Check the QLP alignment fits"
        )
        print(
            f"  Regenerated {len(test)} QLP disk times. Maximum difference {error.max():.4f} s"
        )
    shift = np.interp(
        centers.pred + centers.seconds / DAY, tcb(v.qtime), (v.earth - v.qtime) * DAY
    )
    centers["qlp_earth_s"] = centers.seconds + shift
    return centers


def rms(x):
    return np.sqrt(np.mean(np.asarray(x) ** 2))


def shape(x, times, labels):
    basis = np.column_stack([np.ones(len(times)), labels, times - times.mean()])
    return x - basis @ np.linalg.lstsq(basis, x, rcond=None)[0]


def score(d):
    t = d.pred.to_numpy()
    a = d.ecl.to_numpy()
    y = d.seconds.to_numpy()
    p = d.prev.to_numpy()
    verify(np.isfinite(y + p).all(), "An observed time lacks a forecast")
    r = dict(
        primary=int(sum(a == 0)),
        secondary=int(sum(a == 1)),
        before=int(sum(d.phase < 0)),
        after=int(sum(d.phase >= 0)),
        forecast_s=rms(y - p),
        mean_s=np.mean(y - p),
        shape_s=rms(shape(y - p, t, a)),
    )
    for column in CONTROLS:
        r[column + "_s"] = rms(y - d[column].to_numpy())
    for i, label in enumerate(["primary", "secondary"]):
        k = a == i
        x = shape(p[k], t[k], a[k])
        z = shape(y[k], t[k], a[k])
        r[label + "_response"] = x @ z / (x @ x)
        r[label + "_s"] = rms((y - p)[k])
    r["meets_numeric_cut"] = (
        min(r["primary"], r["secondary"]) >= 10
        and min(r["before"], r["after"]) >= 8
        and r["forecast_s"] < 180.0
        and r["forecast_s"] < 0.5 * min(r["linear_s"], r["no_tweak_s"])
        and r["shape_s"] < 115.0
    )
    return r


def timing(v, centers, forecasts):
    yy, xx = np.indices(v.flux.shape[1:])
    rr = np.hypot(xx - v.xy[0], yy - v.xy[1])
    flux = v.flux.astype(float)
    sky = flux[:, (rr >= 3.0) & (rr <= 5.0)]
    median = np.median(sky, axis=1)
    times, summary = [], []
    for method, radius in (
        ("main", 1.6),
        ("sky25", 1.6),
        ("small", 1.2),
        ("large", 2.1),
        ("native", 1.6),
        ("qlp_clock", 1.6),
    ):
        bg = np.quantile(sky, 0.25, axis=1) if method == "sky25" else median
        ap = rr <= radius
        phot = flux[:, ap].sum(1) - ap.sum() * bg
        keep = v.native if method == "native" else v.joint
        btjd = v.qtime if method == "qlp_clock" else v.earth
        measured = measure(v, btjd, phot, keep)
        measured["method"] = method
        measured = measured.merge(
            centers[KEY + ["qlp_earth_s"]], on=KEY, how="left", validate="one_to_one"
        )
        if v.sec == 85:
            measured = measured.merge(
                forecasts, on=KEY, how="left", validate="one_to_one"
            )
            verify(
                len(measured) == 45 and measured.prev.notna().all(),
                "Forecast grid changed",
            )
            measured["error_s"] = measured.seconds - measured.prev
        times.append(measured)
        d = measured[measured.covered]
        verify(d.success.all(), "Inspect a disk fit that did not converge")
        delta = (d.seconds - d.qlp_earth_s).dropna()
        row = dict(
            sec=v.sec,
            method=method,
            radius=radius,
            n=len(d),
            matched=len(delta),
            rms_vs_qlp_earth_s=rms(delta),
            mean_depth=d.depth.mean(),
        )
        if v.sec == 85:
            row.update(score(d))
        summary.append(row)
    return pd.concat(times), pd.DataFrame(summary)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--pixels", type=Path, required=True, help="directory of three cutout ZIPs"
    )
    parser.add_argument(
        "--download", action="store_true", help="retrieve missing ZIPs from TESSCut"
    )
    parser.add_argument(
        "--qlp",
        type=Path,
        help="optionally verify against the three original QLP FITS files",
    )
    parser.add_argument("--out", type=Path, help="save result CSVs to a new directory")
    args = parser.parse_args()
    if args.out is not None:
        verify(not args.out.exists(), "Use a new output directory")
        verify(
            args.out.resolve() != args.pixels.resolve(),
            "Use a separate output directory",
        )
    src = table("pixel_sources.csv")
    verify(src.sec.tolist() == [18, 58, 85], "Expected three source records")
    verify(
        sha256((HERE / "forecast_main.csv").read_bytes()).hexdigest() == FORECAST_SHA,
        "Check the frozen forecast file",
    )
    f = table("forecast_main.csv")
    forecasts = f.loc[f.sec == 85, KEY + ["prev", "phase"] + CONTROLS]
    archive = table("pixel_alignment.csv")
    verify(
        len(forecasts) == 45 and len(archive) == 109,
        "Incomplete forecast or alignment table",
    )
    for events in [f[f.sec == 85], archive]:
        nominal = EPOCH[events.ecl.to_numpy()] + events.cyc.to_numpy() * P
        verify(
            np.max(abs(events.pred - nominal)) * DAY < 1e-5,
            "Nominal eclipse grid changed",
        )
    catalog = table("pixel_field.csv")
    catalog["ratio"] = 10.0 ** (-0.4 * (catalog.Tmag - 11.218))
    nearby = catalog[(catalog.arcsec <= 42.0) & (catalog.TIC != TIC)]
    print(
        f"{len(nearby)} other catalog entries within 42 arcsec. "
        f"T flux relative to target {nearby.ratio.sum():.5f}, largest {nearby.ratio.max():.5f}."
    )
    bright = catalog[(catalog.ratio >= 0.1) & (catalog.TIC != TIC)]
    print(
        f"Nearest other catalog source above 10 percent of target T flux "
        f"at {bright.arcsec.min():.3f} arcsec."
    )
    rng = np.random.default_rng(TIC)
    tables = {}
    audit = []
    for record in src.itertuples():
        v, rows = read_visit(record, args)
        audit.extend(rows)
        centers = alignment(v, archive)
        measured, summary = timing(v, centers, forecasts)
        maps, controls, field = localize(v, centers, catalog, tcb(v.qtime), P, rng)
        for name, result in (
            ("times", measured),
            ("summary", summary),
            ("positions", maps),
            ("injections", controls),
            ("registration", field),
        ):
            tables.setdefault(name, []).append(result)
    tables = {k: pd.concat(parts, ignore_index=True) for k, parts in tables.items()}
    tables["audit"] = pd.DataFrame(audit)
    d = tables["summary"]
    cols = [
        "method",
        "n",
        "forecast_s",
        "linear_s",
        "no_tweak_s",
        "fixed_long_s",
        "shape_s",
        "meets_numeric_cut",
    ]
    print("Sector 85 RMS errors in seconds. Only the main row is the direct test.")
    print(d.loc[d.sec == 85, cols].round(3).to_string(index=False))
    positions = tables["positions"]
    default = positions[
        (positions.method == "median") & (positions.radius == 2.2) & (positions.ecl < 2)
    ]
    print("Difference image shifts in pixels")
    print(
        default[["sec", "ecl", "n", "profile", "moment", "wcs", "field"]]
        .round(4)
        .to_string(index=False)
    )
    close = default.groupby("sec").within.all()
    print("Relative position criterion met", bool(close.sum() >= 2 and close.loc[85]))
    print(
        "Relative timing jump above 50 s", bool(tables["audit"].clock_alert_after.any())
    )
    print("The eclipse positions cannot exclude unresolved blends.")
    if args.out is not None:
        args.out.mkdir(parents=True, exist_ok=False)
        for key, result in tables.items():
            result.to_csv(args.out / f"pixel_{key}.csv", index=False, mode="x")


if __name__ == "__main__":
    main()

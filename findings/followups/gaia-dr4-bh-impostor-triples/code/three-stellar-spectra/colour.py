"""Test the first-order effect of changing colour on HD 333425.
Read the same official release files as linked.py --gaia.
"""

import csv
from pathlib import Path
import numpy as np
import pandas as pd
from linked import observe, estimate, prepare, orbit, fit, read_raw


def nu(c):
    return 1.76 - 1.61 / np.pi * np.arctan(0.531 * c)


def coefs(folder, strict):
    sid = "2029399505107197952"

    def vec(row, key):
        choices = {"": np.nan, "null": np.nan, "true": 1.0, "false": 0.0}
        return np.array(
            [
                choices.get(a.strip().lower(), a)
                for a in row[key].strip("()").split(",")
            ],
            float,
        )

    with open(folder / (sid + "_epoch_photometry.csv")) as f:
        phot = {r["transit_id"]: r for r in csv.DictReader(f) if r["source_id"] == sid}
    out = []
    with open(folder / (sid + "_epoch_astrometry.csv")) as f:
        for r in csv.DictReader(f):
            tid = r["transit_id"]
            assert r["source_id"] == sid
            x, e, ang, u, t, factor, gates = [
                vec(r, k)
                for k in (
                    "centroid_pos_al",
                    "centroid_pos_error_al",
                    "scan_pos_angle",
                    "used_by_agis_al",
                    "obs_time_tcb",
                    "colour_factor_al",
                    "gates",
                )
            ]
            t[t < 1e16] = np.nan
            t = (t + float(r["obs_time_bary_corr"] or np.nan)) / 86400.0 / 1.0e9
            take = np.isfinite(x + e + ang + t) & (e > 0) & (abs(x) < 100.0)
            take[0] = False
            if strict:
                take &= u == 1.0
            a = phot.get(tid, {})

            def num(k):
                return float(a.get(k) or np.nan)

            def mean(v):
                return np.mean(v[take]) if np.any(take) else np.nan

            out.append(
                (
                    int(tid),
                    take.sum(),
                    mean(factor),
                    mean(gates),
                    float(r["nu_eff_used_in_astrometry"] or np.nan),
                    num("bp_mag") - num("rp_mag"),
                )
            )
    return pd.DataFrame(out, columns=["tid", "nraw", "factor", "gate", "nu", "colour"])


def rows(folder, strict=True, clean=False):
    a = observe(strict, clean).merge(
        coefs(folder, strict), on="tid", validate="1:1", how="left"
    )
    assert np.all(a.n == a.nraw)
    return a


def arm(a, p, floor):
    r = fit(a, p, floor)
    t = a.t.to_numpy()
    theta = np.radians(a.angle)
    E, N = np.sin(theta), np.cos(theta)
    dt = (t - 2739.375) / 365.25
    A = np.column_stack([E, N, E * dt, N * dt, a.pf])
    u, v = orbit(t, p)
    Q = (
        u * np.cos(theta - np.radians(r["node"]))
        + v * np.sin(theta - np.radians(r["node"])) * np.cos(np.radians(r["inc"]))
    ).to_numpy()
    out = (~a.near).to_numpy()
    test = (a.W > 0).to_numpy()
    e = np.hypot(a.err.to_numpy(), floor)
    al = a.al.to_numpy() - r["alpha"] * Q
    target = (
        al - A @ np.linalg.lstsq(A[out] / e[out, None], al[out] / e[out], rcond=None)[0]
    )[test]
    np.testing.assert_allclose(np.mean(target**2) ** 0.5, r["raw_rms"], atol=1.0e-6)
    return target, e[test], r


def free(target, unc, c):
    x = c / unc
    w = (target / unc) @ x / (x @ x)
    return w, np.mean((target - w * c) ** 2) ** 0.5


def check(a, p, reference, floor):
    t = (a.W > 0).to_numpy()
    z = a.colour[~a.near].median()
    n0 = a.nu if reference == "agis" else nu(z)
    delta = (a.factor * (nu(a.colour) - n0)).to_numpy()
    assert np.all(np.isfinite(delta))
    target, e, x = arm(a, p, floor)
    coeff, rest = free(target, e, delta[t])
    for s in (-3.0, 1.0, 3.0):
        np.testing.assert_allclose(free(s * delta[t], e, delta[t]), (s, 0), atol=1e-9)
    assert np.allclose((nu(a.colour) - nu(a.colour)) * a.factor, 0)
    out = []
    for mult in [0, -1, 1, -3, 3]:
        b = fit(a.assign(al=a.al + mult * delta), p, floor)
        out.append(
            dict(
                mult=mult,
                nu_source=reference,
                floor=floor,
                N=int(t.sum()),
                groups=a.grp[t].nunique(),
                normcolor=z,
                absmax_colour=np.max(np.abs(a.colour[t] - z)),
                chrom_rms=np.mean(delta[t] ** 2) ** 0.5,
                chrom_absmax=np.max(np.abs(delta[t])),
                colour_fitted=coeff,
                colour_only_rms=rest,
                orig=x["raw_rms"],
                effect=np.mean(delta[t] ** 2) ** 0.5 / x["raw_rms"],
                rel=abs(b["observed"] / x["observed"] - 1),
                reduction=1.0 - b["held_rms"] / b["raw_rms"],
                **b
            )
        )
    return out


def run(folder):
    samples = {
        "nominal": rows(folder),
        "clean": rows(folder, clean=True),
        "no_filter": rows(folder, strict=False),
    }
    out = []
    for key in ["sub_ref", "default"]:
        z = estimate(prepare(85, key))
        p = [z[t] for t in ["period", "ecc", "periastron", "omega", "K"]]
        for name, a in samples.items():
            ok = np.isfinite(a.colour + a.factor + a.nu)
            print(
                key,
                name,
                "missing colour or factor",
                sum(~ok),
                "missing in eclipse",
                sum((a.W > 0) & ~ok),
            )
            d = a[ok]
            for ref in ["median", "agis"]:
                for floor in [0.065, 0.10]:
                    out.extend(
                        dict(mode=name, curve=key, drop=-1, **row)
                        for row in check(d, p, ref, floor)
                    )
            if name == "nominal" and key == "sub_ref":
                for group in np.unique(d.grp):
                    for ref in ["median", "agis"]:
                        out.extend(
                            dict(mode=name, curve=key, drop=group, **row)
                            for row in check(d[d.grp != group], p, ref, 0.065)
                        )
    d = pd.DataFrame(out)
    q = d[
        (d["drop"] == -1)
        & (d.curve == "sub_ref")
        & (d["mode"] == "nominal")
        & (d.floor == 0.065)
    ]
    print(
        q[
            [
                "nu_source",
                "mult",
                "N",
                "groups",
                "normcolor",
                "absmax_colour",
                "chrom_rms",
                "chrom_absmax",
                "effect",
                "colour_fitted",
                "colour_only_rms",
                "rel",
                "reduction",
                "expected",
                "observed",
                "raw_rms",
                "held_rms",
            ]
        ]
        .round(5)
        .to_string(index=False)
    )
    good = (d.N >= 14) & (d.groups >= 10)
    print("adequate", good.sum(), len(good))
    for label, v in [("all", d), ("enough", d[good]), ("primary", q)]:
        print(
            label,
            "max fraction",
            v.effect.max(),
            "max change",
            v.rel.max(),
            "min reduction",
            v.reduction.min(),
            "B range",
            v.observed.min(),
            v.observed.max(),
        )
    return d


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--gaia", type=Path, required=True)
    parser.add_argument("--save", type=Path)
    opt = parser.parse_args()
    for strict in (0, 1):
        read_raw(opt.gaia, strict)
    d = run(opt.gaia)
    if opt.save:
        d.to_csv(opt.save, index=False)

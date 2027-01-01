"""Does the eclipse move the image in the direction predicted from timing?

The ground timing fit and out-of-eclipse centroid define the prediction.
This is a post hoc test on data already examined in the orbital analysis.
"""

from pathlib import Path
import numpy as np
import pandas as pd
from scipy.optimize import least_squares
from ground import prepare
from ground_orbit import estimate

ROOT = Path(__file__).resolve().parent


def orbit(t, p):
    P, e, T, w, H = p
    w = np.radians(w)
    m = (t - T) * 2.0 * np.pi / P
    E = m + e * np.sin(m)
    for _ in range(10):
        E -= (E - e * np.sin(E) - m) / (1 - e * np.cos(E))
    x = np.cos(E) - e
    z = np.sin(E) * np.sqrt(1.0 - e**2)
    return x * np.cos(w) - z * np.sin(w), x * np.sin(w) + z * np.cos(w)


def observe(strict=True, clean=False):
    d = pd.read_csv(ROOT / "linked_positions.csv")
    d = d[d.strict == int(strict)].copy()
    d = d[(d.n >= 3) & np.isfinite(d.angle + d.al + d.pf + d.t + d.err)]
    if clean:
        d = d[(~d.multi) & (~d.blend) & (d.n >= 5)]
    r = (
        pd.read_csv(ROOT / "orbits.csv", dtype={"tic": "Int64"})
        .set_index("tic")
        .loc[244286141]
    )
    x = (d.t - r.reference_time) * r.frequency - r.derived_primary_ecl_phase
    dist = abs(x * 2 - np.rint(x * 2)) * 0.5
    d["grp"] = np.cumsum(np.r_[0, np.diff(d.t) > 1.0])
    d["depth"] = 1.0 - d.g / d.g[(d.ng >= 3) & (dist > 0.125)].median()
    d["near"] = dist < 0.09
    d["W"] = np.where(
        d.near & (d.ng >= 3) & d.depth.between(0.01, 0.7),
        d.depth / (1.0 - d.depth),
        0.0,
    )
    return d.reset_index(drop=True)


def fit(d, p, floor=0.065, useall=False):
    sky = np.radians(d.angle.to_numpy())
    E, N = np.sin(sky), np.cos(sky)
    T = d.t.to_numpy()
    P, e, T0, w, H = p
    A = (T - 2739.375) / 365.25
    X = np.column_stack([E, N, A * E, A * N, d.pf])
    W = d.W.to_numpy()
    ca = W > 0.0
    tr = (~ca) if useall else ~d.near.to_numpy()
    a, z = orbit(T, p)
    err = np.hypot(d.err.to_numpy(), floor)
    y = d.al.to_numpy()
    # Rectilinear parallax and proper motion are projected out outside eclipse.
    R = np.linalg.pinv(X[tr] / err[tr, None])

    def model(h):
        node, inc, alpha = h
        node, inc = np.radians([node, inc])
        q = a * (E * np.sin(node) + N * np.cos(node)) + z * np.cos(inc) * (
            E * np.cos(node) - N * np.sin(node)
        )
        b = R @ ((y[tr] - alpha * q[tr]) / err[tr])
        m = alpha * q + X @ b
        return m, b, q

    def residual(h):
        m, b, q = model(h)
        return ((y - m) / err)[tr]

    best = min(
        [
            least_squares(
                residual,
                [start, 95.0, 1.5],
                bounds=([-540.0, 5.0, 0.0], [540.0, 175.0, 20.0]),
                x_scale=[45.0, 20.0, 2.0],
            )
            for start in [-160.0, 25.0]
        ],
        key=lambda s: s.cost,
    )
    node, inc, alpha = best.x
    m, b, q = model(best.x)
    # The photometric path scale is a projected radius. Convert to mas.
    parallax = b[-1]
    beta = (
        H
        * 86400.0
        * P
        * np.sqrt(1.0 - e**2)
        * parallax
        / (2.0 * np.pi * 149597870.7 * np.sin(np.radians(inc)))
    )
    expected = alpha + beta
    # Ratios of light lost to remaining light scale the separation
    # between the photocenter and the source of the missing light.
    base = (y - m)[ca]
    dip = W[ca]
    psi = q[ca] * dip
    r = base - expected * psi
    den = err[ca]
    G = d.grp.to_numpy()[ca]
    design = X[ca] * dip[:, None]
    yr = base / den
    vv = psi / den
    U = design / den[:, None]

    def profile(t):
        B = U[:, :t]
        proj = lambda x: x - B @ np.linalg.lstsq(B, x, rcond=None)[0] if t else x
        u = proj(yr)
        v = proj(vv)
        return u @ v / (v @ v), 1.0 / np.linalg.norm(v)

    simple, noise = profile(0)
    free, sfree = profile(5)

    def square(v):
        return v @ v

    def sep(z):
        return square(z / den)

    B = yr - alpha * vv
    separate = square(B - U @ np.linalg.lstsq(U, B, rcond=None)[0])
    return dict(
        n=len(d),
        train=int(tr.sum()),
        test=int(ca.sum()),
        visits=len(np.unique(G)),
        alpha=alpha,
        beta=beta,
        inc=inc,
        node=node,
        parallax=parallax,
        angle=np.degrees(
            np.arccos(
                np.clip(vv @ yr / np.linalg.norm(yr) / np.linalg.norm(vv), -1.0, 1.0)
            )
        ),
        expected=expected,
        observed=simple,
        formal=noise,
        free=free,
        sfree=sfree,
        raw=sep(base),
        joint=sep(r),
        mixed=separate,
        gain=separate - sep(r),
        alrms=np.sqrt(np.mean((m[tr] - y[tr]) ** 2)),
        raw_rms=np.sqrt(np.mean(base**2)),
        held_rms=np.sqrt(np.mean(r**2)),
    )


def run():
    a = observe()
    rows = []
    for k in ["sub_ref", "default"]:
        d = prepare(85, k)
        z = estimate(d)
        p = [z[t] for t in ["period", "ecc", "periastron", "omega", "K"]]
        print("Timing only", k, [round(t, 4) for t in p])
        for label, b in [
            ("main", a),
            ("clean", observe(clean=True)),
            ("no_filter", observe(False)),
        ]:
            q = fit(b, p)
            rows.append(dict(kind=k, mode=label, **q))
        for label, kwargs in [
            ("all", dict(useall=True)),
            ("high_floor", dict(floor=0.100)),
        ]:
            rows.append(dict(kind=k, mode=label, **fit(a, p, **kwargs)))
        for j in np.unique(a.grp):
            out = fit(a[a.grp != j], p)
            rows.append(dict(kind=k, mode="omit", grp=j, **out))
    f = pd.DataFrame(rows)
    print(f[f["mode"] != "omit"].round(3).to_string(index=False))
    print(
        f[f["mode"] == "omit"]
        .groupby("kind")[
            ["observed", "expected", "free", "raw_rms", "held_rms", "gain"]
        ]
        .agg(["min", "max"])
        .round(3)
        .to_string()
    )
    return f


def read_raw(folder, strict, sid="2029399505107197952"):
    import csv

    def vec(r, k):
        return np.array(
            [
                {"true": 1.0, "false": 0.0, "null": np.nan, "": np.nan}.get(
                    q.strip().lower(), q
                )
                for q in r[k].strip("()").split(",")
            ],
            float,
        )

    out = []
    with open(folder / (sid + "_epoch_photometry.csv")) as f:
        p = {v["transit_id"]: v for v in csv.DictReader(f) if v["source_id"] == sid}
    with open(folder / (sid + "_epoch_astrometry.csv")) as f:
        for a in csv.DictReader(f):
            assert a["source_id"] == sid
            tid = a["transit_id"]
            x, e, theta, u, time = [
                vec(a, k)
                for k in (
                    "centroid_pos_al",
                    "centroid_pos_error_al",
                    "scan_pos_angle",
                    "used_by_agis_al",
                    "obs_time_tcb",
                )
            ]
            time[time < 1.0e16] = np.nan
            time = (time + float(a["obs_time_bary_corr"] or np.nan)) / 86400.0 / 1.0e9
            g = np.isfinite(x + e + theta + time) & (e > 0) & (abs(x) < 100.0)
            g[0] = False
            if strict:
                g &= u == 1.0

            def avg(y):
                return np.mean(y[g]) if g.sum() else np.nan

            z = p.get(tid, {})

            def ph(k):
                return float(z.get(k) or np.nan)

            out.append(
                dict(
                    tid=int(tid),
                    n=g.sum(),
                    angle=avg(theta),
                    t=avg(time),
                    multi=a["multipeak"].lower() == "true",
                    blend=a["blended"].lower() == "true",
                    al=avg(x),
                    sd=np.std(x[g]) if g.sum() else np.nan,
                    pf=float(a["parallax_factor_al"] or np.nan),
                    err=np.sqrt(avg(e**2) / max(1, g.sum())),
                    g=ph("g_flux"),
                    eg=ph("g_flux_error"),
                    gt=ph("g_obs_time"),
                    ng=ph("g_n_obs"),
                    bp=ph("bp_flux"),
                    rp=ph("rp_flux"),
                )
            )
    actual = pd.DataFrame(out).set_index("tid").sort_index()
    if sid == "536205054631910784":
        return actual.sort_values("t").reset_index()
    ref = pd.read_csv(ROOT / "linked_positions.csv")
    ref = ref[ref.strict == strict].set_index("tid").sort_index()
    assert ref.index.equals(actual.index)
    for c in actual.columns:
        np.testing.assert_allclose(
            actual[c], ref[c], rtol=1.0e-10, atol=1.0e-8, equal_nan=True
        )
    print("Matched Gaia input positions", len(ref), "strict", strict)


def supplement_geometry(d, kind, floor, s, q, r, fixed_speed=False):
    sky = np.radians(d.angle.to_numpy())
    E, N = np.sin(sky), np.cos(sky)
    T = d.t.to_numpy()
    A = (T - 2739.375) / 365.25
    X = np.column_stack([E, N, A * E, A * N, d.pf])
    W = d.W.to_numpy()
    ca = W > 0.0
    tr = ~d.near.to_numpy()
    err = np.hypot(d.err.to_numpy(), floor)
    y = d.al.to_numpy()
    opts = {
        "sup": (
            s.period,
            s.eccentricity,
            s.t_periastron + 2739.375,
            s.arg_periastron,
            q.H,
        ),
        "timing": (q.period, q.e, q.periastron, q.omega_deg, q.H),
        "main": (
            r.period,
            r.eccentricity,
            r.t_periastron + 2739.375,
            r.arg_periastron,
            q.H,
        ),
    }
    p = opts[kind]
    a, z = orbit(T, p)
    R = np.linalg.pinv(X[tr] / err[tr, None])

    def model(h):
        node, inc, alpha = h
        node, inc = np.radians([node, inc])
        ax = a * (E * np.sin(node) + N * np.cos(node)) + z * np.cos(inc) * (
            E * np.cos(node) - N * np.sin(node)
        )
        b = R @ ((y[tr] - alpha * ax[tr]) / err[tr])
        m = alpha * ax + X @ b
        return m, b, ax

    def residual(h):
        m, b, ax = model(h)
        return ((y - m) / err)[tr]

    if kind == "sup":
        node, inc, alpha = s.pos_ascending_node, s.inclination, s.semi_major_axis
    else:
        best = min(
            [
                least_squares(
                    residual,
                    [start, 85.0, 0.08],
                    bounds=([-540.0, 5.0, 0.0], [540.0, 175.0, 20.0]),
                    x_scale=[45.0, 20.0, 0.1],
                )
                for start in [-50.0, 130.0]
            ],
            key=lambda k: k.cost,
        )
        node, inc, alpha = best.x
    m, b, ax = model([node, inc, alpha])
    parallax = b[-1]
    light = (
        q.H * p[0] * 86400.0 * np.sqrt(1.0 - p[1] ** 2) / (2 * np.pi * 299792.458)
        if fixed_speed
        else q.light_s
    )
    beta = light * parallax / (499.00478384 * np.sin(np.radians(inc)))
    ka = (
        s.semi_amplitude_primary
        if kind == "sup"
        else 22.38 if kind == "timing" else r.K
    )
    hk = 2.0 * np.pi * 299792.458 * light / (86400.0 * p[0] * np.sqrt(1.0 - p[1] ** 2))
    sep = beta * (ka + hk) / hk
    response = (y - m)[ca]
    psi = W[ca] * ax[ca]
    G = d.grp.to_numpy()[ca]
    errc = err[ca]
    pred = W[ca, None] * X[ca]
    y0 = response / errc
    x0 = psi / errc
    U = pred / errc[:, None]

    def profile(j):
        Z = U[:, :j]
        v = x0 - Z @ np.linalg.lstsq(Z, x0, rcond=None)[0]
        return y0 @ v / (v @ v), 1.0 / np.linalg.norm(v)

    obs, noise = profile(0)
    free, sfree = profile(5)

    def mean(x):
        return np.sqrt(np.mean(x * x))

    aux = d[ca].copy()
    aux["y"] = response
    aux["proj"] = psi
    aux["errc"] = errc
    aux["exp1"] = psi * (alpha + beta)
    aux["exp2"] = psi * (alpha - beta)
    rows = []
    for sign in [1, -1]:
        expected = alpha + beta * sign
        r1 = response - expected * psi
        raw = y0**2
        score = (r1 / errc) ** 2
        j = np.array([np.sum((raw - score)[G == g]) for g in np.unique(G)])
        se = np.std(j, ddof=1) * np.sqrt(len(j))
        gmin = j.sum() - np.max(j)
        gmax = j.sum() - np.min(j)
        z = y0 - alpha * x0
        b0 = z - U @ np.linalg.lstsq(U, z, rcond=None)[0]
        rows.append(
            dict(
                kind=kind,
                sign=sign,
                n=len(d),
                train=int(tr.sum()),
                test=int(ca.sum()),
                visits=len(np.unique(G)),
                alpha=alpha,
                beta=beta,
                inc=inc,
                node=node,
                parallax=parallax,
                fA=(beta + sign * alpha) / sep,
                expected=expected,
                observed=obs,
                formal=noise,
                free=free,
                sfree=sfree,
                raw=raw.sum(),
                testloss=score.sum(),
                unbound=b0 @ b0,
                gain=j.sum(),
                se=se,
                gmin=gmin,
                gmax=gmax,
                alrms=mean((y - m)[tr]),
                raw_rms=mean(response),
                pred_rms=mean(psi * expected),
                held_rms=mean(r1),
            )
        )
    return rows, aux


def supplement_data(d, r):
    d = d[
        (d.n >= 5)
        & np.isfinite(d.angle + d.al + d.pf + d.t + d.err)
        & ~d.multi
        & ~d.blend
    ].copy()
    d = d.sort_values("t").reset_index(drop=True)
    x = (d.t - r.reference_time) * r.frequency - r.derived_primary_ecl_phase
    dist = abs(x * 2 - np.rint(x * 2)) * 0.5
    d["grp"] = np.cumsum(np.r_[0, np.diff(d.t) > 1.0])
    d["depth"] = 1.0 - d.g / d.g[(d.ng >= 3) & (dist > 0.125)].median()
    d["near"] = dist < 0.09
    d["W"] = np.where(
        d.near & (d.ng >= 3) & d.depth.between(0.01, 0.7),
        d.depth / (1.0 - d.depth),
        0.0,
    )
    return d


def compare_delay(d, P, e, T, w):
    t = d.predicted.to_numpy()
    n = 2 * np.pi * (t - T) / P
    E = n.copy()
    for _ in range(13):
        E -= (E - e * np.sin(E) - n) / (1.0 - e * np.cos(E))
    angle = np.radians(w)
    # Delay in s for a one km/s amplitude of the inner pair.
    s = (
        -(
            (np.cos(E) - e) * np.sin(angle)
            + np.sqrt(1.0 - e**2) * np.sin(E) * np.cos(angle)
        )
        * P
        * 86400.0
        * np.sqrt(1 - e * e)
        / (2 * np.pi * 299792.458)
    )
    B = np.stack(
        [np.ones(len(t)), d.phase.to_numpy() * 2, (t - 4500.0) / 1000.0], axis=1
    )
    err = np.maximum(18.0, d.sigma_s.to_numpy())
    group = d.season.to_numpy()
    cam = d.sector.to_numpy()
    c = (
        np.diag(err**2 + 15.0**2)
        + 100.0 * (cam[:, None] == cam)
        + 144.0 * ((group[:, None] == group) & (B[:, 1, None] == B[:, 1]))
    )

    def rms(y):
        return np.sqrt(np.mean(y * y))

    for ykey in ["offset_s", "alternate_s", "fixed_s", "midpoint_s"]:
        y = d[ykey].to_numpy()
        if not np.all(np.isfinite(y)):
            continue
        for H in [0.0, 9.49, 11.13, None]:
            z = y.copy() if H is None else y - H * s
            X = np.column_stack([B, s]) if H is None else B
            outside = np.zeros_like(y)
            samples = []
            for j in np.r_[-1, np.unique(group)]:
                fit = group != j
                W = np.linalg.cholesky(c[np.ix_(fit, fit)])
                coeff = np.linalg.lstsq(
                    np.linalg.solve(W, X[fit]), np.linalg.solve(W, z[fit]), rcond=None
                )[0]
                diff = z - X @ coeff
                if j < 0:
                    overall = rms(diff)
                    h = coeff[-1] if H is None else H
                else:
                    outside[~fit] = diff[~fit]
                    samples.append(coeff[-1] if H is None else H)
            yield dict(
                period=P,
                method=ykey,
                fixed=H != None,
                H=h,
                minH=min(samples),
                maxH=max(samples),
                rms=overall,
                omitted_rms=rms(outside),
            )


def supplement(folder):
    import json
    from types import SimpleNamespace

    tables = json.loads((ROOT / "recoil_reference.json").read_text())
    q = pd.DataFrame(tables["recoil_timing.csv"]).iloc[0].drop("method").astype(float)
    r = (
        pd.read_csv(ROOT / "orbits.csv", dtype={"sid": str})
        .query('sid=="536205054631910784"')
        .iloc[0]
    )
    s = SimpleNamespace(
        period=1502.6700,
        eccentricity=0.523255,
        t_periastron=-372.292804,
        arg_periastron=110.217504,
        pos_ascending_node=133.388693,
        inclination=86.490641,
        semi_major_axis=0.082311,
        semi_amplitude_primary=21.474537,
    )
    d = (
        pd.DataFrame(tables["recoil_events.csv"])
        .query('status=="ok"')
        .drop(columns="status")
        .replace("", np.nan)
        .astype(float)
    )
    assert len(d) == 100
    a = [
        (s.period, s.eccentricity, s.t_periastron + 2739.375, s.arg_periastron),
        (r.period, r.eccentricity, r.t_periastron + 2739.375, r.arg_periastron),
    ]
    rows = pd.DataFrame([row for params in a for row in compare_delay(d, *params)])
    print(rows[rows.method == "offset_s"].round(3).to_string(index=False))
    if not folder:
        return
    rows = []
    for strict in (1, 0):
        d = supplement_data(read_raw(folder, strict, "536205054631910784"), r)
        for k in ["sup", "timing", "main"]:
            for floor in [0.03, 0.06, 0.10]:
                for fixed in [False, True]:
                    out, aux = supplement_geometry(d, k, floor, s, q, r, fixed)
                    rows.extend(
                        [
                            dict(strict=strict, floor=floor, fixed_speed=fixed, **row)
                            for row in out
                        ]
                    )
    print(pd.DataFrame(rows).round(3).to_string(index=False))


if __name__ == "__main__":
    import argparse

    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--gaia", type=Path)
    ap.add_argument("--save", type=Path)
    ap.add_argument(
        "--supplement",
        action="store_true",
        help="Check the second Gaia catalogue solution for TIC 368334842",
    )
    args = ap.parse_args()
    if args.supplement:
        supplement(args.gaia)
        raise SystemExit(0)
    if args.gaia:
        for strict in [0, 1]:
            read_raw(args.gaia, strict)
    f = run()
    main = f[(f["mode"] == "main") & (f["kind"] == "sub_ref")].iloc[0]
    np.testing.assert_allclose([main.train, main.test, main.visits], [71, 18, 14])
    np.testing.assert_allclose(
        [main.expected, main.observed, main.raw_rms, main.held_rms],
        [5.896, 6.024, 0.493, 0.109],
        atol=0.006,
    )
    if args.save:
        f.to_csv(args.save, index=False)

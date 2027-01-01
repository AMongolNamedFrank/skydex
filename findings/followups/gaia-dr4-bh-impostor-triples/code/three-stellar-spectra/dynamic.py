"""Check the eclipse forecast for TIC 445479192 on a later TESS season."""

from pathlib import Path
import numpy as np, pandas as pd, io, zipfile, hashlib, argparse
from astropy.time import Time
from astropy.io import fits
from scipy.interpolate import CubicHermiteSpline
from scipy.ndimage import gaussian_filter1d
from scipy.optimize import least_squares

c = 299792.458
ROOT = Path(__file__).resolve().parent


def read(n):
    return pd.read_csv(ROOT / (n + ".csv"), float_precision="round_trip")


def parameters():
    return (
        pd.read_csv(ROOT / "orbits.csv", dtype={"tic": "Int64"})
        .set_index("tic")
        .loc[445479192]
    )


def eventfit(u, z, power=2, degree=2):
    good = np.isfinite(z) & (z > 0)
    u = u[good]
    z = z[good]
    if len(u) < 14:
        return dict(ok=False, reason="sparse", n=len(u))
    step = np.median(np.diff(u))

    def shape(j):
        ofs, slope, quad, dep, cen, w = j
        x = u - cen
        return (
            ofs
            + slope * x
            + quad * (x * x if degree == 2 else 0)
            - dep * np.exp(-0.5 * abs(x / w) ** power)
        )

    x = np.where(abs(u) < 0.15)[0]
    if len(x) < 6:
        return dict(ok=False, reason="gap", n=len(u))
    b = np.median(z)
    smooth = gaussian_filter1d(z, 2.0)
    c0 = u[x[np.argmin(smooth[x])]]
    scatter = 1.4826 * np.median(abs(np.diff(z))) / np.sqrt(2.0)
    loss_sigma = max(scatter * 2, 0.00035)
    start = np.array([b, 0.0, 0.0, 0.14, c0, 0.032])

    def resid(j):
        return shape(j) - z

    lim = (
        [b - 0.12, -0.65, -3.0, 0.0, -0.14, 0.010],
        [b + 0.12, 0.65, 3.0, 0.72, 0.14, 0.08],
    )
    fit = least_squares(
        resid, start, bounds=lim, loss="soft_l1", f_scale=loss_sigma, max_nfev=200
    )
    j = fit.x
    dep, cen, w = j[-3:]
    e = resid(j)
    noise = 1.4826 * np.median(abs(e - np.median(e)))
    err = np.sqrt(max(0.0, np.linalg.pinv(fit.jac.T @ fit.jac)[4, 4])) * noise
    t = u - cen
    nfull = min([((sgn * t > 0) & (sgn * t < 2 * w)).sum() for sgn in [-1, 1]])
    nbase = min([(sgn * t > 3 * w).sum() for sgn in [-1, 1]])
    gates = [
        ("fit", fit.success),
        ("wing", nfull >= 2),
        ("baseline", nbase >= 2),
        ("signal", dep >= 5 * noise),
        ("depth", 0.005 <= dep <= 0.52),
        ("bound", abs(cen) < 0.13995),
    ]
    return dict(
        n=len(t),
        nwing=nfull,
        nbase=nbase,
        center=cen,
        seconds=cen * 86400,
        dep=dep,
        width=w,
        noise=noise,
        e0=err * 86400,
        cad=step * 86400,
        ok=all(v for _, v in gates),
        reason=",".join(k for k, v in gates if not v),
    )


def terms(
    t,
    r,
    corr=0.0,
    peri0=0.0,
    b=0.6,
    ec=None,
    omega0=None,
    node=0.0,
    frac=1.0,
    psid=None,
):
    ps = r.period if psid is None else psid
    T0 = 2739.375 + r.t_periastron + peri0
    Pa = ps + corr
    N = (t - T0) / Pa
    w = (
        np.radians(r.arg_periastron if omega0 is None else omega0)
        + 2 * np.pi * N * corr / ps
    )
    m = (N - np.rint(N)) * np.pi * 2.0
    e = ec if ec is not None else r.eccentricity
    x = m + e * np.sin(m)
    for k in range(10):
        x -= (x - e * np.sin(x) - m) / (1.0 - e * np.cos(x))
    nu = np.arctan2(np.sqrt(1.0 - e * e) * np.sin(x), np.cos(x) - e)
    M = nu - m + e * np.sin(nu)
    A = 86400 / (2 * np.pi) * b / (1.0 + b) / r.frequency**2 / Pa / (1.0 - e * e) ** 1.5
    lt = (
        -b
        * r.K
        * np.sqrt(1 - e * e)
        * Pa
        * 86400
        / (2 * np.pi * c)
        * ((np.cos(x) - e) * np.sin(w) + np.sqrt(1 - e * e) * np.sin(x) * np.cos(w))
    )
    vr = np.cos(nu + w) + e * np.cos(w)
    return np.column_stack([A * M * frac, lt, vr, np.degrees(w), N])


def fit_proj(d, v, mode="linear", offset=True):
    t = d.pred.to_numpy()
    A = np.stack([np.ones(len(t)), d.ecl.values, (t - 4400) / 1000.0], axis=1)
    if mode == "quad":
        A = np.column_stack([A, A[:, -1] ** 2])
    if mode == "bent":
        A = np.column_stack([A, A[:, -1] ** 2, A[:, -1] ** 3])
    if mode == "seasons":
        A = np.column_stack([A, A[:, -1] * (d.sec == 58).values])
    w = d.e0.fillna(100.0).to_numpy().clip(18.0, 120.0)
    y = d.seconds.to_numpy() - v
    sel = d.ok.values & (d.sec.values != 85)
    coeff = np.linalg.lstsq(A[sel] / w[sel, None], y[sel] / w[sel], rcond=None)[0]
    yhat = A @ coeff + v
    return yhat, d.seconds.to_numpy() - yhat, coeff, w


def shape_project(d, V):
    P = d.pred.to_numpy()
    B = np.column_stack([np.ones(len(d)), d.ecl, P - P.mean()])
    return V - B @ np.linalg.lstsq(B, V, rcond=None)[0]


def summary(test, aux=False):
    # Inputs are restricted to times passing quality gates, paired to the frozen table by cycle and ecl.
    a = (
        test.ok.to_numpy()
        & np.isfinite(test.seconds.to_numpy())
        & np.isfinite(test.prev.to_numpy())
    )
    d = test[a].reset_index(drop=True)
    n = len(d)
    t = d.pred.to_numpy()
    z = d.seconds.to_numpy()
    if n == 0:
        return dict(n=0, passed=False)
    out = dict(
        n=n,
        before=np.sum(d.phase.values < 0),
        after=np.sum(d.phase.values >= 0),
        countA=np.sum(d.ecl.values == 0),
        countB=np.sum(d.ecl.values == 1),
    )
    oz = shape_project(d, z)
    out["bend"] = np.std(oz)
    for tag in [
        "linear",
        "quad",
        "bent",
        "no_tweak",
        "offset",
        "prev",
        "refine",
        "rev",
        "ltte",
        "qref",
        "fixed_long",
    ]:
        e = z - d[tag].values
        out[tag] = np.sqrt(np.mean(e**2))
        out[tag + "_shape"] = np.std(shape_project(d, e))
        out[tag + "_mean"] = np.mean(e)
    x = shape_project(d, d.prev.values)
    out["scale"] = oz @ x / (x @ x)
    for j in [0, 1]:
        sub = d[d.ecl == j].copy()
        x = shape_project(sub, sub.prev.values)
        out["scale" + str(j)] = (
            (shape_project(sub, sub.seconds.values) @ x) / (x @ x)
            if len(sub) > 4
            else np.nan
        )
        out["err" + str(j)] = np.mean(sub.seconds - sub.prev)
    return out


def check(h):
    if h["n"] == 0:
        return False
    return bool(
        min(h["countA"], h["countB"]) >= 12
        and min(h["before"], h["after"]) >= 9
        and h["prev"] < 160.0
        and abs(h["prev_mean"]) <= 125.0
        and h["prev_shape"] < 115.0
        and h["prev_shape"] < 0.52 * h["bend"]
        and h["prev"] < 0.4 * min(h[k] for k in ["linear", "no_tweak", "rev", "ltte"])
        and min(h["scale0"], h["scale1"]) > 0.53
        and max(h["scale0"], h["scale1"]) < 1.53
    )


def phase_d(t, T, p):
    n = np.rint((t - T) / p)
    return ((t - T) - n * p), n


def scan(d, r):
    dd = d.copy()
    fit = (d.sec != 85) & d.ok

    def calc(par):
        a = terms(dd.pred.to_numpy(), r, corr=par[0], ec=par[1], b=par[2])[:, :2].sum(1)
        return fit_proj(dd, a)

    def cost(q):
        _, err, _, w = calc(q)
        return np.r_[
            err[fit] / w[fit], (q[1] - r.eccentricity) / 0.032, (q[2] - 0.60) / 0.08
        ]

    par = least_squares(
        cost,
        [0.12, 0.62, 0.60],
        bounds=([-0.4, 0.3, 0.2], [0.6, 0.88, 1.3]),
        loss="soft_l1",
        f_scale=1.5,
    ).x
    y, err, coef, w = calc(par)
    rms = np.sqrt(np.mean(err[fit] ** 2))
    print("Rebuilt prediction with", sum(fit), "centers. Training RMS (s)", rms)
    print("Period offset, eccentricity, mass ratio", par)
    np.testing.assert_allclose(rms, 25.96164, rtol=0.0, atol=0.2)
    np.testing.assert_allclose(y[~fit], d.prev.values[~fit], rtol=0.0, atol=2.0)
    np.testing.assert_allclose(fit_proj(d, 0.0)[0], d.linear, rtol=0.0, atol=1.0)
    return y


def native(sec, qlp, pixels):
    row = read("dynamic_inputs")
    x = row[(row.sec == sec) & (row.type == "qlp")].iloc[0]
    f = qlp / x.file
    if hashlib.sha256(f.read_bytes()).hexdigest() != x.sha256:
        raise ValueError("Different QLP file")
    with fits.open(f) as h:
        hdr = h[0].header + h[1].header
        a = h[1].data
        flux = a["KSPSAP_FLUX" if "KSPSAP_FLUX" in a.names else "DET_FLUX"].astype(
            float
        )
        t = a.TIME.astype(float)
        cad = a.CADENCENO.astype(int)
        ok = (a.QUALITY == 0) & np.isfinite(t) & (flux > 0) & np.isfinite(flux)
        t0 = (
            Time(
                t[ok] + hdr["BJDREFI"] + hdr.get("BJDREFF", 0.0),
                format="jd",
                scale="tdb",
            ).tcb.jd
            - 2455197.5
        )
        flux = flux[ok] / np.median(flux[ok])
    yield t0, flux
    if sec != 85 or pixels is None:
        return
    with zipfile.ZipFile(pixels / "tic445479192_s0085.zip") as z:
        with fits.open(
            io.BytesIO(z.read([k for k in z.namelist() if k.endswith(".fits")][0]))
        ) as y:
            a = y[1].data
            wall = a.TIME.astype(float) - a.TIMECORR.astype(float)
    assert len(t) == len(wall) and np.nanmax(abs(t - wall)) < 0.007
    assert np.max(np.abs(np.diff(wall) * 86400.0 - np.diff(cad) * 200)) < 1.0
    v = read("dynamic_vectors").to_numpy()
    fn = CubicHermiteSpline(
        v[:, 0] - 2457000.0, v[:, 1:4], v[:, 4:] * 86400.0, extrapolate=False
    )
    ra, dec = np.radians([hdr["RA_OBJ"], hdr["DEC_OBJ"]])
    n = np.array([np.cos(ra) * np.cos(dec), np.sin(ra) * np.cos(dec), np.sin(dec)])
    bt = wall + (fn(wall) @ n) / c / 86400
    x = (bt - t) * 86400
    print(
        "Median clock updates in each half (s)",
        np.nanmedian(x[:5388]),
        np.nanmedian(x[5388:]),
    )
    yield Time(2457000.0, bt[ok], format="jd", scale="tdb").tcb.jd - 2455197.5, flux


def measure(r, t, flux, sec):
    rows = []
    for j, ep in enumerate(
        [r.derived_primary_ecl_phase, r.derived_secondary_ecl_phase]
    ):
        t0 = r.reference_time + ep / r.frequency
        dt, n = phase_d(t, t0, 1 / r.frequency)
        for cyc in np.unique(n[abs(dt) < 0.235]):
            q = (n == cyc) & (abs(dt) < 0.235)
            try:
                z = eventfit(dt[q], flux[q])
            except ValueError as ex:
                if (sec, j, int(cyc)) != (85, 0, 2340) or "outside" not in str(ex):
                    raise
                z = {"ok": False}
            if z["ok"]:
                rows.append([sec, int(cyc), j, z["seconds"], z["e0"]])
    return pd.DataFrame(rows, columns=["sec", "cyc", "ecl", "seconds", "e0"])


def events(table, g):
    k = ["sec", "cyc", "ecl"]
    f = table[table.ok].merge(
        g, on=k, validate="1:1", how="left", suffixes=["", "_new"]
    )
    assert len(g) == len(f) and not f.seconds_new.isna().any()
    np.testing.assert_allclose(f.seconds, f.seconds_new, rtol=0.0, atol=0.25)
    return f


def report(label, d):
    s = summary(d)
    print(
        label,
        {
            k: round(float(s[k]), 4)
            for k in [
                "n",
                "prev",
                "linear",
                "no_tweak",
                "fixed_long",
                "scale0",
                "scale1",
            ]
        },
    )
    assert s["n"] == 29 and check(s)
    np.testing.assert_allclose(
        s["prev"], 97.55 if label == "QLP" else 30.038, rtol=0.0, atol=0.3
    )


def run(qlp, pixels):
    r = parameters()
    d = read("forecast_main")
    accepted = d[d.ok]
    last = d[d.sec == 85]
    p = read("past_modern")
    train = accepted.merge(
        p[["sec", "cyc", "ecl", "e0"]], on=["sec", "cyc", "ecl"], validate="1:1"
    )
    tab = pd.concat([train, last], ignore_index=True)
    scan(tab, r)
    native_hold = read("main_holdout")
    space_hold = read("space_main_holdout")
    report("QLP", native_hold)
    report("Rebuilt", space_hold)
    if qlp is not None:
        old = []
        for sec in [18, 58, 85]:
            for jj, (t, f) in enumerate(native(sec, qlp, pixels)):
                obs = measure(r, t, f, sec)
                if sec != 85:
                    old.append(obs)
                    continue
                h = [native_hold, space_hold][jj]
                label = ["QLP", "Rebuilt"][jj]
                ev = events(h, obs)
                ev["seconds"] = ev.seconds_new
                report(label, ev)
                if jj == 0:
                    e = events(train, pd.concat(old))
                    e["seconds"] = e.seconds_new
                    e["e0"] = e.e0_new
                    scan(pd.concat([e, last], ignore_index=True), r)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--qlp", type=Path)
    parser.add_argument("--pixels", type=Path)
    args = parser.parse_args()
    run(args.qlp, args.pixels)

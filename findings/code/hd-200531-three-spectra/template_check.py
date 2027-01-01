"""Checks for HD 200531 using a reference spectrum of 18 Sco.

Read Gaia DR4 RVS transits, fit the initial spectra, and compare the
predictions with the fixed and freely located lines in the later spectra.
See template_notes.md for selection, units and the failed clock criterion.
"""

import argparse
import gzip
import hashlib
import io
import os
from pathlib import Path
from functools import lru_cache
from itertools import permutations

for key in ["OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS"]:
    os.environ[key] = "1"

import numpy as np
import pandas as pd
from scipy.ndimage import gaussian_filter1d
from scipy.optimize import least_squares, nnls

HERE = Path(__file__).resolve().parent
RAW = HERE / "raw"
sid = 1868150077570725504
REF = 4345775217221821312
HASHES = {
    sid: "e23658659662b07c4f8f89f5d93743dcb8e37ffb574c06bd34e0b392f21c0fbe",
    REF: "cd0c79ef0e02bbfd620f119e31b1be88584e77c867ca95f8e46b306c7cce3096",
}


def raw_data(number):
    if number not in HASHES:
        raise ValueError("Unexpected Gaia source")
    raw = gzip.open(RAW / f"{number}.csv.gz", "rb").read()
    raw = b"\n".join(l for l in raw.splitlines() if l.strip()) + b"\n"
    if hashlib.sha256(raw).hexdigest() != HASHES[number]:
        raise ValueError(f"Check the archived CSV for {number}. Content mismatch.")
    return pd.read_csv(io.BytesIO(raw))


C = 299792.458
lam = np.array([850.035, 854.444, 866.452])
w = 846 + 0.025 * np.arange(961)


def read(sid, stage="discover"):
    d = raw_data(sid)
    assert (d.source_id == int(sid)).all() and d.transit_id.is_unique
    if stage == "discover":
        d = d[d.obs_time_rv < 3000.0]
    elif stage == "confirm":
        d = d[d.obs_time_rv >= 3000.0]
    elif stage == "standard":
        assert sid == REF
    else:
        raise ValueError(stage)
    d = d.sort_values("obs_time_rv")

    def ary(x):
        return np.array(
            [np.fromstring(z[1:-1].replace("null", "nan"), sep=",") for z in x]
        )

    f = ary(d.flux)
    e = ary(d.flux_error)
    assert f.shape == e.shape and f.shape[1] == 961
    ok = np.isfinite(f) & np.isfinite(e) & (e > 0)
    good = (
        (ok.sum(axis=1) > 780)
        & (~d.is_contaminated.values.astype(bool))
        & (d.deblended_ccds.values == 0)
    )
    return (
        d[good].drop(columns=["flux", "flux_error"]).reset_index(drop=True),
        f[good],
        e[good],
    )


def template():
    d, f, e = read(4345775217221821312, "standard")
    y = 1 - np.nanmedian(f, axis=0)
    pars = []
    for l in lam:
        v = C * np.log(w / l)
        k = abs(v - 12.0) < 110.0
        x = v[k]

        def obj(p):
            return (
                p[0]
                + p[1] * x
                + p[2] * np.exp(-0.5 * ((x - p[3]) / p[4]) ** 2)
                + p[5] * np.exp(-0.5 * ((x - p[3]) / p[6]) ** 2)
            ) - y[k]

        z = least_squares(obj, [0.03, 0.0, 0.45, 12.0, 15.0, 0.2, 55.0])
        pars.append(z.x)
    return y, np.mean([p[3] for p in pars])


def filt(y):
    return y - gaussian_filter1d(y, 7.0, axis=-1)


def mask(reg):
    if reg == "all":
        return (w > 846.6) & (w < 869.4)
    d = abs(C * np.log(w[None, :] / lam[:, None]))
    if reg == "metal":
        return mask("all") & (d.min(0) > 285.0)
    if reg == "ca":
        return mask("all") & (d.min(0) < 245.0)
    return d[int(reg)] < 245.0


def lib(reg, sd=[0.0, 10.0, 20.0, 32.0], v=np.arange(-210.0, 211.0, 3.0)):
    y, v0 = template()
    L = []
    ids = []
    for s in sd:
        z = gaussian_filter1d(y, s / 8.75) if s else y
        a = np.interp(w[None, :] * np.exp((v0 - v[:, None]) / C), w, z)
        L.append(filt(a)[:, mask(reg)])
        ids += [(k, s) for k in v]
    return np.stack(L).reshape(-1, L[0].shape[-1]), np.array(ids)


def init(stage="discover"):
    d, f, e = read(sid, stage)
    t = d.obs_time_rv.to_numpy()

    valid = (
        np.isfinite(f)
        & np.isfinite(e)
        & (e > 0)
        & (e < 3 * np.nanmedian(e))
        & (abs(f - 1.0) < 1.0)
    )
    rows = np.array([np.interp(w, w[q], 1 - y[q]) for q, y in zip(valid, f)])
    return t, rows, valid


@lru_cache(maxsize=1)
def tpl():
    y, mu = template()
    return y, mu


def vel(p, t):
    a, b, c, g, k, m, u, q, v, z, ec, es = p[:12]
    # Mean longitude equals mean anomaly plus periastron angle.
    L = (t - 2400.0) * (2.0 * np.pi / c) + g
    D = np.hypot(ec, es)
    om = np.arctan2(es, ec)
    M = L - om
    E = M.copy()
    for _ in range(10):
        E -= (E - D * np.sin(E) - M) / (1.0 - D * np.cos(E))
    nu = np.arctan2(np.sqrt(1.0 - D * D) * np.sin(E), np.cos(E) - D)
    Y = np.cos(nu + om) + ec
    X = np.cos((t - 2400.0) * (2.0 * np.pi / a) + b)
    return np.column_stack([z - v * Y + k * X, z - v * Y - m * X, z + q * Y + u])


def prepare(stage, reg="all"):
    t, rows, valid = init(stage)
    h = mask(reg)
    return t, filt(rows)[:, h], valid[:, h], h


def shifted(v, width):
    y, mu = tpl()
    z = gaussian_filter1d(y, width / 8.75) if width > 0.5 else y
    m = np.interp(w[None, :] * np.exp((mu - v[:, None]) / C), w, z)
    return filt(m)


def fitmod(p, t, h):
    V = vel(p, t)
    return np.stack(
        [shifted(v, width)[:, h] * a for v, width, a in zip(V.T, p[12:15], p[15:18])],
        axis=-1,
    )


def res(p, t, rows, valid, h):
    return ((fitmod(p, t, h).sum(-1) - rows) * valid).ravel()


p = np.array(
    [
        3.0534,
        2.2149,
        53.263,
        0.3775,
        69.0,
        86.0,
        0.0,
        48.0,
        24.0,
        -20.0,
        -0.22,
        0.28,
        17.0,
        14.0,
        14.0,
        0.43,
        0.2,
        0.29,
    ]
)
low = np.array(
    [
        3.05,
        1.0,
        52.0,
        -1.0,
        38.0,
        55.0,
        -8.0,
        16.0,
        6.0,
        -40.0,
        -0.62,
        -0.62,
        1.0,
        1.0,
        1.0,
        0.07,
        0.07,
        0.07,
    ]
)
high = np.array(
    [
        3.06,
        4.0,
        55.0,
        2.0,
        94.0,
        120.0,
        8.0,
        80.0,
        43.0,
        0.0,
        0.62,
        0.62,
        39.0,
        39.0,
        39.0,
        0.8,
        0.8,
        0.8,
    ]
)


def approach(p, t, rows, valid, h, stage):
    v = vel(p, t)
    dd = np.diff(np.sort(v), axis=1).min(1)
    reg = "all"
    cols = np.array([0.0, 8.0, 16.0, 24.0, 32.0, 44.0])
    grid = np.arange(-174.0, 148.0, 3.0)
    V, A = lib(reg, sd=cols, v=grid)
    tt = fitmod(p, t, h)
    cm = mask("metal")[h]

    def free2(y, M):
        H = V * M
        G = H @ H.T
        d = np.sqrt(G.diagonal())
        w = H @ y / d
        R = G / d[:, None] / d[None, :]
        W = np.maximum(w, 0.0) ** 2
        score = (
            w[:, None] ** 2 + w[None, :] ** 2 - 2 * w[:, None] * w[None, :] * R
        ) / np.maximum(1.0 - R * R, 1.0e-7)
        valid2 = w[:, None] > R * w[None, :]
        score = np.where(valid2 & valid2.T, score, np.maximum(W[:, None], W[None, :]))
        i, j = np.unravel_index(score.argmax(), score.shape)
        return y @ y - score[i, j], i, j

    def init3(y, M):
        L = V * M
        S = L @ L.T
        ys = L @ y
        d = np.diag(S)
        peaks = []

        def add(z, prior=None):
            if len(z):
                C = S[z]
                q = np.linalg.solve(C[:, z], C)
                c = (ys - ys[z] @ q) / np.sqrt(np.maximum(1.0e-9, d - (q * C).sum(0)))
                for i in z:
                    c[abs(A[i, 0] - A[:, 0]) < 34] = -1.0e4
            else:
                c = ys / np.sqrt(d)
            if prior is not None:
                c[abs(A[prior, 0] - A[:, 0]) > 25] = -1.0e4
            return c.argmax()

        for k in range(3):
            peaks.append(add(peaks))
            for _ in range(4):
                was = peaks.copy()
                for j in range(len(peaks)):
                    peaks[j] = add(peaks[:j] + peaks[j + 1 :], peaks[j])
                if peaks == was:
                    break
        amp, err = nnls(L[peaks].T, y)
        return A[peaks, 0], amp

    result = []
    for i, ti in enumerate(t):
        M = valid[i]
        yy = rows[i] * M
        T = tt[i] * M[:, None]
        fit3 = yy - T.sum(1)
        g, j, k = free2(yy, M)
        peaks, amps = init3(yy, M)
        best = min(
            permutations(list(range(3))),
            key=lambda ix: np.max(abs(v[i] - peaks[list(ix)])),
        )
        err = np.max(abs(v[i] - peaks[list(best)]))
        line = [
            ti,
            *v[i],
            dd[i],
            g,
            fit3 @ fit3,
            g - fit3 @ fit3,
            A[j, 0],
            A[k, 0],
            *peaks[list(best)],
            *amps[list(best)],
            err,
        ]
        for e in [np.ones(len(cm), bool), cm]:
            a = T[e].copy()
            for l in range(3):
                ax = a[:, [u for u in range(3) if u != l]]
                re = a[:, l] - ax @ np.linalg.lstsq(ax, a[:, l], rcond=None)[0]
                line.extend([re @ yy[e], re @ re])
        result.append(line)
    df = pd.DataFrame(
        result,
        columns="t vA vB vC gap rss2 rss3 gain two1 two2 freeA freeB freeC ampA ampB ampC worst crossA normA crossB normB crossC normC metA mnA metB mnB metC mnC".split(),
    )
    df["group"] = np.cumsum(np.r_[0, np.diff(t) > 1.0])
    df["good"] = df.gap >= 43
    df["recover"] = (df.worst <= 14) & (
        df[["ampA", "ampB", "ampC"]].min(axis=1) > 0.055
    )
    return df


def alter(p, t, rows, valid, h, stage, n=19999):
    # Forecast A/B pair and C vs independent wrong clocks of similar frequency.
    rows = rows * valid
    G = np.arange(-200.0, 161.0, 1.0)
    rng = np.random.default_rng(885001)
    dv = rng.uniform(-0.12, 0.12, (n, 2))
    dv[np.abs(dv) < 0.003] = np.sign(dv[np.abs(dv) < 0.003]) * 0.003
    v = vel(p, t)
    ii = np.arange(len(t))[None, :]
    allres = []
    for j in [0, 1]:
        trial = np.repeat(p[None, :], n + 1, axis=0)
        trial[1:, 2 * j] /= 1 + dv[:, j]
        trial[1:, 2 * j + 1] = rng.uniform(0, 2 * np.pi, n)
        tau = (t[None, :] - 2400.0) * (2.0 * np.pi / trial[:, 2 * j, None]) + trial[
            :, 2 * j + 1, None
        ]
        if j == 0:
            dz = np.cos(tau) - np.cos(tau[0])
            dvv = [p[4] * dz, -p[5] * dz, 0.0 * dz]
        else:
            om = np.arctan2(p[11], p[10])
            e = np.hypot(*p[10:12])
            M = tau - om
            E = M.copy()
            for _ in range(7):
                E -= (E - e * np.sin(E) - M) / (1.0 - e * np.cos(E))
            X = np.cos(np.arctan2(np.sqrt(1.0 - e * e) * np.sin(E), np.cos(E) - e) + om)
            dz = X - X[0]
            dvv = [-p[8] * dz, -p[8] * dz, p[7] * dz]
        idx = [
            np.clip(np.rint(v[None, :, l] + dvv[l] - G[0]).astype(int), 0, len(G) - 1)
            for l in range(3)
        ]
        L = [shifted(G, p[12 + l])[:, h] * p[15 + l] for l in range(3)]
        for mode in ("full", "metal"):
            M = mask("metal")[h] if mode == "metal" else np.ones(h.sum(), dtype=bool)
            l = [k[:, M] for k in L]
            gr = [[a @ b.T for b in l] for a in l]
            Y = [a @ rows[:, M].T for a in l]
            score = np.zeros_like(dz)
            for k in range(3):
                score += 2 * Y[k][idx[k], ii] - gr[k][k][idx[k], idx[k]]
                for m in range(k):
                    score -= 2 * gr[k][m][idx[k], idx[m]]
            s = score.sum(1)
            superior = trial[s > s[0], 2 * j]
            amin = superior.min() if len(superior) else np.nan
            amax = superior.max() if len(superior) else np.nan
            allres.append(
                [j, mode, s[0], s[1:].max(), (s[1:] >= s[0]).sum(), n, amin, amax]
            )
    return pd.DataFrame(
        allres,
        columns="which mode observed best_alt beat nt min_period_ahead max_period_ahead".split(),
    )


def both(reg="all"):
    a = prepare("discover", reg)
    b = prepare("confirm", reg)
    return tuple(np.concatenate(x) for x in zip(a[:-1], b[:-1])) + (a[-1],)


def refit(P, batch, mask=None):
    p = P.copy()
    j = np.arange(len(p)) if mask is None else mask

    def f(x):
        p[j] = x
        return res(p, *batch)

    fit = least_squares(
        f, P[j], bounds=(low[j], high[j]), x_scale="jac", max_nfev=70, ftol=1.0e-7
    )
    p[j] = fit.x
    return p, fit


def summary(df):
    a = df.loc[df.good]
    print(len(df), "observations in", df.group.nunique(), "groups")
    print(len(a), "well separated in", a.group.nunique(), "groups")
    print(
        "Recovered", int(a.recover.sum()), "in", a[a.recover].group.nunique(), "groups"
    )
    print("Positive gain", int((a.gain > 0).sum()), "total", float(a.gain.sum()))
    checks = []
    for component in "ABC":
        for label, column in [("cross", "norm"), ("met", "mn")]:
            y = df[label + component]
            x = df[column + component]
            remain = (y.sum() - y.groupby(df.group).sum()) / (
                x.sum() - x.groupby(df.group).sum()
            )
            checks.append(float(remain.min()))
            print(
                label,
                component,
                "ratio",
                round(y.sum() / x.sum(), 4),
                "lowest with a group excluded",
                round(remain.min(), 4),
            )
    return min(checks)


def controls(fixed):
    t, rows, valid, h = prepare("discover")
    T = fitmod(fixed, t, h)
    v = vel(fixed, t)
    sel = np.diff(np.sort(v), axis=1).min(1) >= 43
    s = rows - T.sum(-1)
    rng = np.random.default_rng(5768)
    for l in [3, 0, 1, 2]:
        # Shift actual errors away from their original wavelengths.
        ids = np.tile(np.flatnonzero(sel), 5)
        syn = T[ids].sum(-1)
        if l < 3:
            syn -= T[ids, :, l]
        noise = np.stack(
            [
                np.roll(s[rng.integers(len(s))], rng.integers(100, 700))
                * rng.choice([-1, 1])
                for _ in ids
            ]
        )
        df = approach(fixed, t[ids], syn + noise, valid[ids], h, "synthetic")
        print(
            "Missing",
            ["A", "B", "C", "none"][l],
            "N",
            len(df),
            "free",
            df.recover.sum(),
            "positive gain",
            (df.gain > 0).sum(),
            "joint",
            ((df.gain > 0) & df.recover).sum(),
        )


def check(args):
    table = pd.read_csv(HERE / "template_fits.csv", float_precision="round_trip")
    visits = pd.read_csv(HERE / "template_visits.csv")
    clocks = pd.read_csv(HERE / "template_clocks.csv")
    fixed = table.loc[table["mode"] == "frozen"].iloc[0, 2:].to_numpy(dtype=float)
    initial = least_squares(
        res,
        p,
        args=prepare("discover"),
        bounds=(low, high),
        x_scale="jac",
        max_nfev=100,
        ftol=1.0e-7,
    )
    np.testing.assert_allclose(initial.x, fixed, atol=0.003, rtol=0.00005)
    print("Initial model reproduced. Using archived forecast for comparisons.")
    for stage in ["discover", "confirm"]:
        batch = prepare(stage)
        ex = visits[visits.stage == stage]
        df = approach(fixed, *batch, stage)
        for col in df.columns:
            np.testing.assert_allclose(df[col], ex[col], atol=0.00002, rtol=0.0001)
        lo = summary(df)
        result = alter(fixed, *batch, stage)
        prior = clocks[clocks.stage == stage]
        print(result.to_string(index=False))
        for col in result.columns:
            if col == "mode":
                continue
            np.testing.assert_allclose(
                result[col], prior[col], atol=0.000002, rtol=0.00001, equal_nan=True
            )
        if stage == "confirm":
            g1 = df.group.nunique() >= 6 and lo > 0.30 and (result.beat < 20).all()
            a = df.loc[df.good]
            g2 = (
                a.group.nunique() >= 3
                and a[a.recover].group.nunique() >= 2
                and a.gain.sum() > 0
                and (a.gain > 0).mean() > 0.5
            )
            print("All-spectra criterion", bool(g1), "resolved criterion", bool(g2))
    if args.diagnostics:
        for _, row in table.iloc[:-1].iterrows():
            band, mode = row["reg"], row["mode"]
            batch = both(band) if mode == "both" else prepare(mode, band)
            vals, _ = refit(fixed, batch)
            np.testing.assert_allclose(
                vals, row.iloc[2:].to_numpy(dtype=float), atol=0.006, rtol=0.0001
            )
            print("Diagnostic fit", band, mode, "periods", vals[0], vals[2])
    if args.controls:
        controls(fixed)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--spectra",
        type=Path,
        default=RAW,
        help="Directory with two source_id.csv.gz files",
    )
    parser.add_argument(
        "--diagnostics", action="store_true", help="Repeat post-test orbit fits"
    )
    parser.add_argument(
        "--controls", action="store_true", help="Repeat early line-removal tests"
    )
    args = parser.parse_args()
    RAW = args.spectra
    check(args)

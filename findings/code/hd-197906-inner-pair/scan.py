"""Fit a velocity clock and scan projections to the published pair separations.
This test is separate from the initial spectral experiment.
"""

import argparse
from pathlib import Path
import numpy as np, pandas as pd
from scipy.optimize import differential_evolution

r = np.random.default_rng(19790643)
c = Path(__file__).resolve().parent
q = pd.read_csv(c / "published.csv", float_precision="round_trip").sort_values(
    "obs_time_rv"
)
g = pd.read_csv(c / "sky.csv", float_precision="round_trip").iloc[0]
assert len(q) == 41 and q.transit_id.is_unique and q.source_id.eq(6454667205379624704).all()


def gettheta(st):
    a = np.array(
        [
            (
                float(i)
                if i.strip().lower() not in ("", "nan", "none", "null", "--")
                else np.nan
            )
            for i in st.strip().strip("()[]").split(",")
        ]
    )
    if len(a) == 1 and not np.isfinite(a[0]):
        return np.nan
    assert len(a) == 10, st
    h = np.deg2rad(a[1:])
    h = h[np.isfinite(h)]
    if not len(h):
        return np.nan
    m = np.angle(np.mean(np.exp(1j * h)))
    assert np.max(abs(np.angle(np.exp(1j * (h - m))))) < np.pi / 180
    return m


def groups(t):
    return np.r_[0, np.cumsum(np.diff(t) >= 4)]


def skyfactor(t):
    T = g.t_periastron + 2451545 + 17.5 * 365.25 - 2455197.5
    e = g.eccentricity
    w = np.deg2rad(g.arg_periastron)
    M = (t - T) * 2 * np.pi / g.period
    E = M.copy()
    for _ in range(12):
        E -= (E - e * np.sin(E) - M) / (1 - e * np.cos(E))
    assert np.max(abs(M - (E - e * np.sin(E)))) < 1e-10
    nu = np.arctan2(np.sqrt(1 - e * e) * np.sin(E), np.cos(E) - e)
    return np.cos(w + nu) + e * np.cos(w)


def build(epochs):
    angles = pd.read_csv(c / "scan_angles.csv", float_precision="round_trip")
    assert len(angles) == 40 and angles.transit_id.is_unique
    data = q.merge(angles, on="transit_id", how="left", validate="one_to_one")
    if epochs is not None:
        raw = pd.read_csv(
            epochs,
            usecols=["source_id", "transit_id", "scan_pos_angle"],
            keep_default_na=False,
        )
        assert raw.source_id.eq(6454667205379624704).all() and raw.transit_id.is_unique
        raw["check_rad"] = raw.scan_pos_angle.map(gettheta)
        data = data.merge(
            raw[["transit_id", "check_rad"]],
            on="transit_id",
            how="left",
            validate="one_to_one",
        )
        np.testing.assert_allclose(
            data.angle_rad, data.check_rad, rtol=0, atol=1.0e-10, equal_nan=True
        )
        print("Scan angles verified against the supplied archive.")
    print("Missing angles", data.transit_id[data.angle_rad.isna()].tolist())
    data = data[data.angle_rad.notna()].sort_values("obs_time_rv").copy()
    h = data.angle_rad.to_numpy()
    t = data.obs_time_rv.to_numpy()
    x = (t - 2600.0) / 365.25
    f = skyfactor(t)
    y = abs(
        data.radial_velocity_primary.to_numpy() - data.radial_velocity_secondary.to_numpy()
    )
    assert (
        len(t) >= 35
        and sum(t < 3000) >= 13
        and sum(t >= 3000) >= 15
        and len(set(groups(t[t >= 3000]))) >= 8
    )
    u = 2 * np.pi * (t - 2600) / 6.105
    A = np.c_[np.ones_like(t), f]
    V = np.c_[np.sin(h), np.cos(h)]
    H = np.c_[
        A,
        V,
        np.sin(2 * h),
        np.cos(2 * h),
        np.sin(3 * h),
        np.cos(3 * h),
        V * x[:, None],
        np.sin(2 * h) * x,
        np.cos(2 * h) * x,
    ]
    models = {
        "clock": (np.c_[A, np.cos(u), np.sin(u)], "two"),
        "static": (np.c_[A, V], "one"),
        "motion": (np.c_[A, V, V * x[:, None]], "one"),
        "staticsplit": (np.c_[A, V], "two"),
        "motionsplit": (np.c_[A, V, V * x[:, None]], "two"),
        "harmonics": (H, "linear"),
    }
    return t, y, h, models


def predicted(X, b, kind):
    if kind == "one":
        return abs(X @ b)
    if kind == "two":
        return abs(X[:, :2] @ b[:2]) + abs(X[:, 2:] @ b[2:])
    return X @ b


def rms(t):
    return np.sqrt(np.mean(t**2, axis=0))


def sgn(t):
    return np.where(t < 0, -1.0, 1.0)


def starts(X, kind, n=4000):
    # Return unique piecewise linear initial designs. For d=2 any maximal open angular cell has a midpoint.
    def cell(V):
        if V.shape[1] == 2:
            breaks = np.unique(np.arctan2(-V[:, 0], V[:, 1]) % np.pi)
            mid = (breaks + np.r_[breaks[1:], breaks[0] + np.pi]) * 0.5
            B = np.stack([np.cos(mid), np.sin(mid)])
        else:
            B = r.normal(size=(V.shape[1], n))
        s = sgn(V @ B)
        return np.unique((s * s[0, :]).T, axis=0)

    if kind == "linear":
        return X[None]
    if kind == "one":
        return cell(X)[:, :, None] * X
    a = cell(X[:, :2])
    b = cell(X[:, 2:])
    if len(a) * len(b) <= 3000:
        i, j = np.indices((len(a), len(b))).reshape(2, -1)
    else:
        i, j = r.integers(len(a), size=n), r.integers(len(b), size=n)
    return np.concatenate([a[i, :, None] * X[:, :2], b[j, :, None] * X[:, 2:]], axis=2)


def fit(X, y, kind, gl=False):
    arr = starts(X, kind)
    err = np.inf
    for _ in range(12):
        bb = np.einsum("ijk,k->ji", np.linalg.pinv(arr), y)
        cost = rms(predicted(X, bb, kind) - y[:, None])
        k = cost.argmin()
        if cost[k] < err:
            err = cost[k]
            best = bb[:, k].copy()
        if kind == "linear":
            break
        if kind == "one":
            u = sgn(X @ bb)
            u *= u[0, :]
            key = u.T
        else:
            u = sgn(X[:, :2] @ bb[:2])
            v = sgn(X[:, 2:] @ bb[2:])
            u *= u[0, :]
            v *= v[0, :]
            key = np.hstack([u.T, v.T])
        if _ >= 1 and np.array_equal(key, key2):
            break
        key2 = key
        key = np.unique(key, axis=0)
        if kind == "one":
            arr = key[:, :, None] * X
        else:
            arr = np.concatenate(
                [key[:, : len(X), None] * X[:, :2], key[:, len(X) :, None] * X[:, 2:]],
                axis=2,
            )
    if gl and kind != "linear":
        lim = (np.linalg.norm(y) + np.sqrt(len(y)) * err) / np.linalg.svd(
            X, compute_uv=False
        )[-1] + 1
        check = differential_evolution(
            lambda b: rms(predicted(X, b, kind) - y),
            [(-lim, lim)] * len(best),
            x0=best,
            seed=109234,
            popsize=22,
            tol=1e-9,
            polish=True,
        )
        print("    DE check", round(err, 6), round(check.fun, 6), check.success, check.nfev)
        if check.fun < err:
            err = check.fun
            best = check.x
    return best


def evaluate(t, y, h, models):
    late = t >= 3000
    G = groups(t[late])
    L = len(set(G))
    print("coverage total early late groups", len(t), sum(~late), late.sum(), L)
    tested = []
    for name, (X, kind) in models.items():
        for label, valid in [("early", ~late), ("all", t > 0), ("late", late)]:
            if name == "clock" and label != "early":
                continue
            if name == "harmonics" and label == "late" and late.sum() < 18:
                continue
            print(name, label, "rank", np.linalg.matrix_rank(X[valid]), flush=True)
            b = fit(X[valid], y[valid], kind, label == "late")
            v = predicted(X, b, kind)
            key = name + "_" + label
            errors = v[late] - y[late]
            gs = np.array([rms(errors[G == j]) for j in range(L)])
            score = rms(errors)
            tested.append((score, rms(gs), key, gs))
            print(
                "   late, balanced, beta",
                round(score, 4),
                round(rms(gs), 4),
                np.round(b, 4),
            )
    a = tested[0]
    for label, valid in [
        ("primary", lambda k: True),
        ("physical", lambda k: not k.startswith("harmonics")),
        ("forecasts", lambda k: k.endswith("_early")),
    ]:
        b = min((u for u in tested[1:] if valid(u[2])), key=lambda row: row[0])
        wins = sum(a[3] < b[3])
        print("clock vs best by group", np.c_[a[3], b[3]].round(3))
        passed = a[0] < 10 and 2 * a[0] < b[0] and a[1] < b[1] and wins * 3 >= 2 * L
        if label == "primary":
            ok = passed
        print(
            "Gate result",
            label,
            passed,
            "clock RMS",
            a[0],
            "best scan",
            b[:3],
            "group wins",
            wins,
            "of",
            L,
            flush=True,
        )
    valid = np.triu(abs(t[:, None] - t) < 1.5, k=1)
    i, j = np.unravel_index((abs(y[:, None] - y) * valid).argmax(), valid.shape)
    f = skyfactor(t)
    b0 = fit(models["clock"][0][~late], y[~late], "two")
    angle = abs(np.angle(np.exp(1j * (h[i] - h[j]))))
    drift = abs(f[i] - f[j]) * abs(b0[1])
    print(
        "short pair t, y, angles deg, delta d, angle diff deg, slow change, conditional static offset mas",
        t[[i, j]],
        y[[i, j]],
        np.rad2deg(h[[i, j]]),
        t[j] - t[i],
        np.rad2deg(angle),
        drift,
        (abs(y[i] - y[j]) - drift) / (0.145 * 2 * np.sin(angle / 2)),
    )
    np.testing.assert_allclose(a[0], 4.9543922, atol=0.002)
    assert not ok, "The original comparison did not meet its strict criterion."
    print("Reproduced the unsuccessful primary scan challenge.")


def many(X, y, kind, xout):
    # Fast calibration, updates from best cell for each trial, compare to the selected signs.
    arr = starts(X, kind, 1200)
    inv = np.linalg.pinv(arr)
    out = []
    for j in range(0, y.shape[1], 20):
        sub = y[:, j : j + 20]
        d = sub.shape[1]
        bb = (inv @ sub).transpose(1, 0, 2).reshape((X.shape[1], -1))
        v = predicted(X, bb, kind).reshape(len(X), len(inv), d)
        loss = np.mean((v - sub[:, None, :]) ** 2, axis=0)
        pick = loss.argmin(0)
        b = bb[:, pick * d + np.arange(d)]
        for _ in range(7):
            if kind == "linear":
                break
            if kind == "one":
                a = sgn(X @ b).T[:, :, None] * X
            else:
                a = np.concatenate(
                    [
                        sgn(X[:, :2] @ b[:2]).T[:, :, None] * X[:, :2],
                        sgn(X[:, 2:] @ b[2:]).T[:, :, None] * X[:, 2:],
                    ],
                    axis=2,
                )
            new = np.einsum("ijk,ki->ji", np.linalg.pinv(a), sub)
            improve = (
                rms(predicted(X, new, kind) - sub)
                < rms(predicted(X, b, kind) - sub) - 1e-10
            )
            if not np.any(improve):
                break
            b[:, improve] = new[:, improve]
        out.append(predicted(xout, b, kind))
    return np.concatenate(out, axis=1)


def calibrate(t, models):
    seed = 247534
    rng = np.random.default_rng(seed)
    n = 501
    late = t >= 3000
    G = groups(t[late])
    for name, pars in [
        ("static", [7.0, 26.0, 56.0, 42.0]),
        ("clock", [1.0, 26.0, 58.0, -38.0]),
    ]:
        X, kind = models[name]
        phase = rng.uniform(-np.pi, np.pi, n)
        a = np.array(pars)[:, None] * np.ones(n)
        a[2:] = 69 * np.vstack([np.cos(phase), np.sin(phase)])
        a[:, 0] = pars
        data = predicted(X, a, kind) + rng.normal(size=(len(t), n)) * 4.0
        data[:, 0] = predicted(X, a[:, 0], kind)
        data = abs(data)
        results = []
        labels = []
        for fam, (x, k) in models.items():
            for label, ids in [("early", ~late), ("all", t > 0), ("late", late)]:
                if fam == "clock" and label != "early":
                    continue
                if fam == "harmonics" and label == "late" and late.sum() < 18:
                    continue
                pred = many(x[ids], data[ids], k, x[late])
                e = pred - data[late]
                gr = np.array([rms(e[G == i]) for i in np.unique(G)])
                score = rms(e)
                if fam == name and label == "early":
                    print("noise-free", name, score[0], flush=True)
                    assert score[0] < 1.0e-6
                results.append((score, rms(gr), gr))
                labels.append(fam + "_" + label)
        for subtest, valid in [
            ("primary", lambda k: True),
            ("physical", lambda k: not k.startswith("harmonics")),
            ("forecasts", lambda k: k.endswith("_early")),
        ]:
            eligible = [q for q, lab in zip(results, labels) if valid(lab)]
            i = np.argmin([item[0] for item in eligible[1:]], axis=0) + 1
            score, bal, gr = eligible[0]
            best = np.array([eligible[ind][0][j] for j, ind in enumerate(i)])
            better = np.array([eligible[ind][1][j] for j, ind in enumerate(i)])
            other = np.stack([eligible[ind][2][:, j] for j, ind in enumerate(i)], axis=1)
            passcrit = (
                (score < 10)
                & (score * 2 < best)
                & (bal < better)
                & (((gr < other).sum(0) * 3) >= 2 * len(gr))
            )
            print(
                "calibration",
                subtest,
                name,
                "noiseless passes",
                bool(passcrit[0]),
                "noisy passes",
                sum(passcrit[1:]),
                "of",
                n - 1,
                "med rms clock/geometric",
                np.median(score[1:]),
                np.median(best[1:]),
                flush=True,
            )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--full",
        action="store_true",
        help="Include 1,000 noisy trials and two noiseless examples",
    )
    parser.add_argument(
        "--epochs",
        type=Path,
        help="Optional single-source epoch astrometry CSV extracted from Gaia DataLink",
    )
    args = parser.parse_args()
    items = build(args.epochs)
    evaluate(*items)
    if args.full:
        calibrate(items[0], items[3])

"""Replay the separate Gaia RVS weak-line challenge, including the two failed predictions."""

import os

for var in (
    "OPENBLAS_NUM_THREADS",
    "MKL_NUM_THREADS",
    "OMP_NUM_THREADS",
    "BLIS_NUM_THREADS",
):
    os.environ[var] = "1"
import numpy as np
from pathlib import Path
from scipy.sparse import csr_matrix, hstack, eye, diags, block_diag
from scipy.sparse.linalg import splu
from scipy.ndimage import gaussian_filter1d
from scipy.interpolate import CubicSpline
from functools import lru_cache
import csv, io, hashlib, argparse
import requests

HERE = Path(__file__).resolve().parent
cache = {}
C = 299792.458
lam = 846.0 + 0.025 * np.arange(961)
q = C * np.log(lam / 858.0)
CALAM = np.array([850.035, 854.444, 866.452])
dv = C * np.log(lam[None, :] / CALAM[:, None])
ca = np.min(abs(dv), axis=0) <= 350
weak = np.min(abs(dv), axis=0) >= 420

sid = {"ref": "4345775217221821312", "t": "3628057800913942016"}
digests = {
    "ref": "cd0c79ef0e02bbfd620f119e31b1be88584e77c867ca95f8e46b306c7cce3096",
    "t": "29e8ca17ad770d3907cb6b62e68cd623186c328dcf0bc833107739e24210f5f2",
}


def load(root, download):
    for kind, source in sid.items():
        fn = root / (source + ".csv")
        if not fn.exists() and download:
            r = requests.get(
                "https://gea.esac.esa.int/data-server/data",
                params=dict(
                    ID=source,
                    RELEASE="Gaia DR4",
                    RETRIEVAL_TYPE="EPOCH_SPECTRUM_RVS",
                    DATA_STRUCTURE="DATAMODEL_GAIA",
                    FORMAT="csv",
                ),
                timeout=50,
            )
            r.raise_for_status()
            if hashlib.sha256(r.content).hexdigest() != digests[kind]:
                raise ValueError(f"Unexpected Gaia release for {source}")
            root.mkdir(exist_ok=True, parents=True)
            with fn.open("xb") as f:
                f.write(r.content)
        b = fn.read_bytes()
        if hashlib.sha256(b).hexdigest() != digests[kind]:
            raise ValueError(f"Unexpected Gaia input {source}")
        cache[kind] = b.decode("utf-8-sig")


def getdata(star, part="ca"):
    with io.StringIO(cache[star]) as fi:
        rows = sorted(list(csv.DictReader(fi)), key=lambda a: float(a["obs_time_rv"]))
    assert all(r["source_id"] == sid[star] for r in rows)
    t = np.array([float(r["obs_time_rv"]) for r in rows])
    tid = [r["transit_id"] for r in rows]
    valid = np.array(
        [
            r["is_contaminated"] == "false" and tid.index(r["transit_id"]) == k
            for k, r in enumerate(rows)
        ]
    )
    keep = dict(ca=ca, weak=weak, all=np.ones_like(ca))[part]

    def dat(c):
        arr = np.full((len(t), len(lam)), np.nan)
        for i, r in enumerate(rows):
            fields = r[c].strip("()").split(",")
            assert len(fields) == len(lam)
            arr[i, keep] = [
                float(fields[j].strip() or "nan") for j in np.flatnonzero(keep)
            ]
        return arr

    return (
        t,
        dat("flux"),
        dat("flux_error"),
        valid,
        [{k: v for k, v in r.items() if k not in ["flux", "flux_error"]} for r in rows],
    )


def loopsplit(t):
    return np.cumsum(np.r_[0, np.diff(t) > 1])


def make_spline(q, v, step=9):
    # matrix evaluates unknown spline for samples shifted by v
    x = (q[None, :] - v[:, None]).ravel()
    u = (x - x.min()) / step
    k = np.floor(u).astype(int)
    f = u - k
    mats = (
        np.column_stack(
            (
                (1 - f) ** 3,
                4 - 6 * f * f + 3 * f**3,
                1 + 3 * f + 3 * f * f - 3 * f**3,
                f**3,
            )
        )
        / 6.0
    )
    return csr_matrix(
        (
            mats.ravel(),
            (
                (np.arange(len(x))[:, None] + np.zeros((1, 4), int)).ravel(),
                (k[:, None] + np.arange(4)[None, :]).ravel(),
            ),
        ),
        shape=(len(x), int(k.max() + 4)),
    )


def poly(t, q, deg):
    x = 2 * (q - q.min()) / (q.max() - q.min()) - 1
    M = np.polynomial.legendre.legvander(x, deg)
    from scipy.sparse import kron

    return kron(eye(len(t), format="csr"), M, format="csr")


REFV = 11.73
# 5 disjoint blocks. Boundary near the centre of the released RVS span.
maskq = (lam >= 846.2) & (lam <= 869.8) & weak
inds = np.flatnonzero(maskq)
blocks = np.split(
    inds, np.flatnonzero((np.diff(inds) > 1) | (lam[inds[1:]] == 858)) + 1
)


@lru_cache(maxsize=1)
def refmed():
    _, F, E, v, _ = getdata("ref", "all")
    return 1 - np.nanmedian(F[v], axis=0)


@lru_cache(maxsize=50)
def refcurve(sigma, deriv=False):
    depth = refmed()
    # use unmasked reference outside triplet, smoothly suppress cores
    gate = np.clip((np.min(np.abs(dv), axis=0) - 160) / 120, 0, 1)
    spec = (depth - gaussian_filter1d(depth, 11)) * gate
    if sigma > 0:
        spec = gaussian_filter1d(spec, sigma / np.median(np.diff(q)))
    if deriv:
        spec = np.gradient(spec, q) * 14.0
    return CubicSpline(q - REFV, spec, extrapolate=False)


def refshift(xx, v, sigma=10, deriv=False):
    return np.nan_to_num(refcurve(sigma, deriv)(xx[None, :] - np.asarray(v)[:, None]))


def weighted(X, w, ridge=1e-6):
    W = diags(w.ravel()) @ X
    norms = np.maximum(np.sqrt(W.power(2).sum(axis=0)).A.ravel(), 1.0e-10)
    W = W @ diags(1 / norms)
    M = W.T @ W
    S = splu((M + eye(M.shape[0]) * ridge).tocsc())

    def P(b):
        return b - W @ S.solve(W.T @ b)

    return P


def analysis(v, w, xx, stationary=False, step=9.0, nuis=True):
    # combine entirely free SB2 rest wavelength spectra with smooth per-visit continua
    # and independent amplitude, width, velocity-derivative columns per visit
    V = np.column_stack([v, np.zeros(len(v))]) if stationary else v
    Z = [poly(v, xx, max(2, int(np.ptp(xx) / 285)))] + [
        make_spline(xx, s, step) for s in V.T
    ]
    if nuis:
        B = np.stack(
            [
                refshift(xx, s, j, drv)
                for s in v.T
                for j, drv in [(0, False), (19, False), (11, True)]
            ],
            2,
        )
        Z.append(block_diag(list(B), format="csr"))
    X = hstack(Z, format="csr")
    return weighted(X, w)


def getstats(
    t,
    F,
    E,
    v,
    pred,
    stationary=False,
    offsets=np.array([0]),
    width=9,
    nuis=True,
    step=9.0,
    save=False,
):
    stats = []
    response = []
    for i, ix in enumerate(blocks):
        xx = q[ix]
        y = 1 - F[:, ix]
        sigma = np.where(E[:, ix] > 0, E[:, ix], np.nan)
        covered = np.isfinite(sigma).any(axis=1)
        en = np.full(len(sigma), np.nan)
        en[covered] = np.nanmedian(sigma[covered], axis=1)
        w = np.where(
            np.isfinite(y)
            & np.isfinite(E[:, ix])
            & (E[:, ix] > 0)
            & (E[:, ix] < 3 * en[:, None]),
            1.0 / en[:, None],
            0,
        )
        w = np.nan_to_num(w)
        y = np.nan_to_num(y)
        P = analysis(v, w, xx, stationary=stationary, nuis=nuis, step=step)
        r = P((y * w).ravel()).reshape(y.shape)
        B = np.stack([refshift(xx, pred + off, width) for off in offsets], 2)
        G = P((w[:, :, None] * B).reshape(-1, len(offsets))).reshape(B.shape)
        a = np.einsum("tij,ti->tj", G, r)
        b = np.einsum("tij,tij->tj", G, G)
        stats.append([a, b])
        if save:
            response.append(
                dict(
                    ix=ix,
                    w=w,
                    y=y,
                    P=P,
                    r=r,
                    G=G[:, :, int(np.argmin(abs(offsets)))],
                    B=B[:, :, int(np.argmin(abs(offsets)))],
                )
            )
    a, b = np.swapaxes(np.array(stats), 0, 1)
    z = a.sum((0, 1)) / np.sqrt(b.sum((0, 1)))
    return a, b, z, response


@lru_cache(maxsize=1)
def weakbase():
    xx = refmed()
    gate = np.clip((np.min(np.abs(dv), axis=0) - 160) / 120, 0, 1)
    return (xx - gaussian_filter1d(xx, 11)) * gate


def simulated_stars(
    rng, v, n, widthgrid=(3.0, 9.0, 15.0, 21.0), mismatch=True, matched=False
):
    """Fixed rest template within each simulation with flexible depth, extra features and velocity jitter."""
    nt = len(v)
    npix = len(q)
    result = np.zeros((n, nt, npix))
    for k, s in enumerate(v.T):
        depth = weakbase()[None, :]
        if mismatch:
            perturb = gaussian_filter1d(rng.standard_normal((n, npix)), 1.6, axis=1)
            depth = depth * np.clip(1.0 + 1.2 * perturb, 0.15, 2.25)
            extra = (rng.random((n, npix)) < 0.037) * rng.exponential(
                0.060, size=(n, npix)
            )
            depth = (
                depth
                + gaussian_filter1d(extra, 1.3, axis=1)
                - gaussian_filter1d(extra, 11, axis=1)
            )
            width = rng.integers(len(widthgrid), size=n)
            for u, sd in enumerate(widthgrid):
                depth[width == u] = gaussian_filter1d(
                    depth[width == u], sd / 8.75, axis=1
                )
            shift = (
                rng.standard_normal((n, nt)) * [4.0, 8.0, 5.0][k]
                + rng.standard_normal((n, 1)) * 2.0
            )
            scale = ([0.66, 0.34, 0.17][k] if v.shape[1] > 1 else 0.65) * np.clip(
                rng.normal(1.0, 0.07, size=(n, nt)), 0.7, 1.3
            )
            for i in range(nt):
                grid = q[None, :] - s[i] - shift[:, i, None] + REFV
                u = np.interp(grid, q, np.arange(npix))
                j = np.minimum(u.astype(int), npix - 2)
                f = u - j
                result[:, i, :] += scale[:, i, None] * (
                    (1 - f) * np.take_along_axis(depth, j, axis=1)
                    + f * np.take_along_axis(depth, j + 1, axis=1)
                )
        else:
            result += refshift(q, s, 9)[None, :, :] * [0.66, 0.34, 0.17][k]
    return result


def nuisance(rng, n, stationary):
    # static low-level narrow calibration floor plus one broad absorption band
    rr = gaussian_filter1d(rng.standard_normal((n, len(q))), 1.2, axis=1) * 0.006
    rr += np.exp(-0.5 * ((lam - 862.3) / 0.19) ** 2)[None, :] * 0.02
    if stationary:
        rr += 0.20 * refshift(q, [-34], 5)
    return rr


def response_maps(resp):
    P = resp["P"]
    G = resp["G"]
    n, m = G.shape
    # adjoints give contributions from projection on all epochs to each reported epoch.
    maps = (G[:, :, None] * np.eye(n)[:, None, :]).reshape(n * m, n)
    return P(maps)


def trials(t, v, p, st, res, N=1999, seed=4801, batch=32):
    rng = np.random.default_rng(seed)
    maps = [response_maps(u) for u in res]
    nois = []
    sys = []
    art = []
    emp = []
    days = loopsplit(t)
    nt = len(t)
    nd = 1 + int(days.max())
    for lo in range(0, N, batch):
        n = min(N - lo, batch)
        stars = simulated_stars(rng, v, n)
        arte = nuisance(rng, n, st)
        components = [[], [], [], []]
        for j, (d, H) in enumerate(zip(res, maps)):
            ix = d["ix"]
            w = d["w"]
            # one lag MA dependence, daily common residual, t6 normalized to unit SD
            U = rng.standard_t(6, (n, nt, len(ix) + 1)) * np.sqrt(4.0 / 6.0)
            U = (
                0.15 * rng.standard_normal((n, nd, len(ix) + 1))[:, days, :]
                + np.sqrt(1 - 0.15**2) * U
            )
            U = (U[:, :, 1:] + 0.18 * U[:, :, :-1]) / np.sqrt(1 + 0.18**2)
            offset = rng.integers(0, len(ix), size=(n, nd))[:, days]
            emp_pix = (np.arange(len(ix))[None, None, :] + offset[:, :, None]) % len(ix)
            pseudo = d["r"][np.arange(nt)[None, :, None], emp_pix]
            for i, c in enumerate(
                [
                    U,
                    stars[:, :, ix] * w[None, ...],
                    arte[:, None, ix] * w[None, ...],
                    pseudo,
                ]
            ):
                components[i].append(c.reshape(n, -1) @ H)
        for out, Z in zip((nois, sys, art, emp), components):
            out.append(np.stack(Z, axis=1))
    noise, mismatch, fixed, reroll = [np.concatenate(z) for z in [nois, sys, art, emp]]
    return {
        "noise": noise,
        "mismatch": noise + mismatch,
        "fixed": noise + mismatch + fixed,
        "rolled": reroll,
    }


def signal_response(res, p, sd=5, err=0):
    out = []
    for d in res:
        y = refshift(q[d["ix"]], p + err, sd) * d["w"]
        out.append(y.ravel() @ response_maps(d))
    return np.array(out)


def stat(a, b):
    return a.sum(axis=(-2, -1)) / np.sqrt(b.sum())


def signcheck(a):
    return (
        (a[..., :3, :].sum(axis=(-2, -1)) > 0)
        & (a[..., 3:, :].sum(axis=(-2, -1)) > 0)
        & ((a.sum(axis=-2) > 0).sum(axis=-1) * 3 >= 2 * a.shape[-1])
    )


def calibrate(t, v, p, st, res, a, b, N=1999, seed=4801):
    assert np.allclose(
        b.sum(), signal_response(res, p, 5).sum(), rtol=1.0e-6
    ), "signal projection uses wrong velocity offset"
    S = stat(a, b)
    empirical = trials(t, v, p, st, res, N=N, seed=seed)
    summary = {}
    for key, u in empirical.items():
        h = stat(u, b)
        sd = np.std(h, ddof=1)
        p0 = (1 + np.sum(h >= S)) / (1 + N)
        summary[key] = [
            float(np.mean(h)),
            float(sd),
            float(p0),
            float(np.quantile(h, 0.9975)),
            int(np.sum((h >= 4) & signcheck(u))),
        ]
    sig = max(x[1] for x in summary.values())
    mean = max(0.0, max(x[0] for x in summary.values()))
    s90 = 1.644854 * sig
    threshold = max(4.0, 4 * sig + mean, max(x[3] for x in summary.values()))
    out = dict(
        conditional_z=float((S - mean) / sig),
        p4=min(1.0, 4 * max(x[2] for x in summary.values())),
        threshold=float(threshold),
        noise_sigma=float(sig),
        upper95_scale=float((max(S, 0) + s90) / np.sqrt(b.sum())),
        simsummary=summary,
    )
    # P({z exceeds threshold, independent sign gates pass} | fixed predictions).
    trials0 = empirical["fixed"]
    power = {}
    for sd, err in [(5, 0.0), (5, 12.0), (20, 0.0)]:
        sigline = signal_response(res, p, sd, err)
        grid = np.array(
            [
                0.025,
                0.05,
                0.075,
                0.10,
                0.125,
                0.15,
                0.175,
                0.20,
                0.25,
                0.3,
                0.4,
                0.5,
                0.75,
                1.0,
            ]
        )
        Z = [trials0 + sigline * value for value in grid]
        power["sd%d_offset%d" % (sd, err)] = {
            str(value): float(np.mean((stat(x, b) >= threshold) & signcheck(x)))
            for value, x in zip(grid, Z)
        }
    out["recovery"] = power
    return out


def replay():
    t, F, E, valid, meta = getdata("t", "weak")
    ar = np.loadtxt(HERE / "gaia_forecast.csv", skiprows=1, delimiter=",")
    v = ar[:, 2:4]
    assert len(t) == len(ar) == 24 and valid.all()
    np.testing.assert_allclose(t, ar[:, 1], atol=1.0e-7, rtol=0.0)
    pair = np.abs(v[:, 0] - v[:, 1]) >= 30
    present = ar[:, 5].astype(bool)
    tests = [
        ("A", pair, v[:, 0], v[:, 1:], False),
        ("B", pair, v[:, 1], v[:, :1], False),
        ("C", present, ar[:, 4], v, False),
        ("M", ar[:, 7].astype(bool), ar[:, 6], v, True),
    ]
    with (HERE / "gaia_tests.csv").open() as fo:
        rows = list(csv.DictReader(fo))
    assert len(rows) == len(tests)
    for i, (name, mask, p, w, stationary) in enumerate(tests):
        dt = t[mask]
        a, b, z, res = getstats(
            dt,
            F[mask],
            E[mask],
            w[mask],
            p[mask],
            stationary=stationary,
            width=5,
            save=True,
        )
        u, d = a[:, :, 0], b[:, :, 0]
        sim = calibrate(
            dt, w[mask], p[mask], stationary, res, u, d, N=1999, seed=6100 + i
        )
        n = len(dt)
        ng = 1 + int(loopsplit(dt).max())
        positive = int((u.sum(0) > 0).sum())
        passed = bool(
            n >= 4
            and ng >= 3
            and signcheck(u)
            and sim["conditional_z"] >= 4
            and z[0] >= 4
            and sim["p4"] <= 0.01
        )
        print(
            name,
            positive,
            "of",
            n,
            "positive, raw score",
            round(z[0], 3),
            "adjusted tail",
            sim["p4"],
            "pass",
            passed,
            flush=True,
        )
        r = rows[i]
        assert r["case"] == name and str(passed) == r["criterion"]
        np.testing.assert_allclose(
            [n, ng, positive, z[0], sim["conditional_z"], sim["p4"]],
            [
                float(r[k])
                for k in ("n", "ngroups", "npositive", "z", "conditional_z", "p4")
            ],
            rtol=1.0e-5,
            atol=0.0002,
        )


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--archive", required=True, type=Path)
    parser.add_argument("--download", action="store_true")
    args = parser.parse_args()
    load(args.archive, args.download)
    replay()

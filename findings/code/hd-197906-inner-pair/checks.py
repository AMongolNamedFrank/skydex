"""Blind peak search, conditional third-template tests and free two-star fits."""

from functools import lru_cache
import numpy as np
import pandas as pd
from scipy.optimize import least_squares, linear_sum_assignment, nnls
from scipy.interpolate import RectBivariateSpline
from scipy.ndimage import gaussian_filter1d
import model
from model import X, C, w, z, mask, filt, profile, dataprep, velocities
from archive import HERE

regs = ["all", "met", "ca", 0, 1, 2]


def configure(first, last):
    global training, validation
    training = first
    validation = last
    dense.cache_clear()


def template():
    return model.T0, model.vs


def data(stage):
    assert stage in ("discover", "confirm")
    d = training if stage == "discover" else validation
    t = d["t"]
    f = d["f"].astype(float)
    e = d["e"].astype(float)
    v = velocities(t, z)
    a = pd.DataFrame(
        dict(
            t=t,
            tid=d["tid"],
            A=v[:, 0],
            B=v[:, 1],
            C=v[:, 2],
            sep=np.diff(np.sort(v, axis=1), axis=1).min(1),
            block=np.cumsum(np.r_[0, np.diff(t) > 2.0]),
        )
    )
    if stage == "confirm":
        u = (
            pd.read_csv(HERE / "predictions.csv", float_precision="round_trip")
            .set_index("tid")
            .loc[a.tid]
        )
        assert (
            np.max(abs(a[["A", "B", "C"]].to_numpy() - u[["A", "B", "C"]].to_numpy()))
            < 1e-5
        )
        assert u.clean_hint.all() and np.array_equal(a.t.values, u.t.values)
        a["block"] = u.block.to_numpy()
    return a, f, e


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


def pursuit(f, e, L, ids, reg="all", power=4):
    s = np.nanmedian(e)
    q = (
        np.isfinite(f)
        & np.isfinite(e)
        & (e > 0)
        & (e < 3 * s)
        & (abs(f - 1.0) < max(1.0, s * 6))
    )
    z = np.interp(w, w[q], 1 - f[q])
    y = filt(z)[mask(reg)] * q[mask(reg)]
    k = L * q[mask(reg)]
    wgt = np.maximum(np.linalg.norm(k, axis=1), 1.0e-6)
    sel = []
    res = y
    for i in range(power):
        corr = (k @ res) / wgt
        if sel:
            corr[(abs(ids[:, 0, None] - ids[None, sel, 0]) < 34).any(1)] = 0
        j = np.argmax(corr)
        if corr[j] < max(0.025, s * 2.0):
            break
        sel.append(j)
        for it in range(3):
            for t, j in enumerate(sel):
                others = [si for si in sel if si != j]
                kr = k[others] if others else None
                if not others:
                    res = y
                    wn = wgt
                else:
                    Q = np.linalg.qr(kr.T, mode="reduced")[0]
                    res = y - Q @ (Q.T @ y)
                    wn = np.sqrt(
                        np.clip(wgt**2 - ((k @ Q) ** 2).sum(axis=1), 1.0e-10, None)
                    )
                score = (k @ res) / wn
                score[abs(ids[:, 0] - ids[j, 0]) > 24] = 0
                if others:
                    score[(abs(ids[:, 0, None] - ids[None, others, 0]) < 34).any(1)] = 0
                sel[t] = np.argmax(score)
        co = np.linalg.lstsq(k[sel].T, y, rcond=None)[0]
        res = y - co @ k[sel]
    if len(sel) == 0:
        return []
    se = np.sqrt(np.diag(np.linalg.pinv(k[sel] @ k[sel].T))) * s
    return [
        (int(ids[j, 0]), int(ids[j, 1]), round(float(a), 3), round(float(a / u), 1))
        for j, a, u in zip(sel, co, se)
    ]


def automatic(a, f, e):
    L, ids = lib("all")
    d = []
    for star, g, h in zip(a.itertuples(), f, e):
        ps = pursuit(g, h, L, ids, "all")
        ps = np.asarray([u for u in ps if u[2] > 0.085 and u[3] > 4.0]).reshape(-1, 4)
        t = np.array([star.A, star.B, star.C])
        measurements = np.full((3, 4), np.nan)
        ii, jj = linear_sum_assignment(abs(t[:, None] - ps[None, :, 0]))
        measurements[ii] = ps[jj]
        err = measurements[:, 0] - t
        ok = (abs(err) <= 10.0).all()
        d.append(
            dict(
                vA=measurements[0, 0],
                vB=measurements[1, 0],
                vC=measurements[2, 0],
                dA=err[0],
                dB=err[1],
                dC=err[2],
                ampC=measurements[2, 2],
                zC=measurements[2, 3],
                ok=ok,
            )
        )
    b = pd.concat([a, pd.DataFrame(d)], axis=1)
    s = b[b.sep >= 35.0]
    print("automatic sep>=35", len(s), "visits", s.block.nunique(), "blocks")
    print(s.drop(columns=["tid"]).round(2).to_string(index=False))
    print(
        "passing visits",
        s.ok.sum(),
        "blocks",
        s[s.ok].block.nunique(),
        "C signs",
        np.unique(np.sign(s[s.ok].C - s[s.ok].B)),
    )
    return b


def basis(v, reg):
    # flexible A and B depths, broadening templates and small velocity errors.
    u = X[mask(reg)][None, None, :] - v[:, :, None] + model.vs
    p = model.T(u)
    d = model.T(u, 1)
    B = z[None, 16:19, None]
    L = p[..., 0] + B * p[..., 1]
    D = d[..., 0] + B * d[..., 1]
    J = np.concatenate(
        [L[:, :2, :], D[:, :2, :], p[:, :2, :, 1], np.ones_like(L[:, :1, :])], axis=1
    )
    return J, L[:, 2, :]


def project(y, W, J, cc):
    ww = W[:, None, :]
    Q = np.linalg.qr((J * ww).transpose(0, 2, 1), mode="reduced")[0]
    k = cc * ww
    k -= np.einsum("ipj,irj->irp", Q, np.einsum("ipj,irp->irj", Q, k))
    return np.einsum("irp,ip->ir", k, y * W), np.sum(k * k, axis=2), k * ww


def testreg(a, f, e, reg):
    v = a[["A", "B", "C"]].to_numpy()
    t = a.t.to_numpy()
    y, W = dataprep(f, e, reg)
    J, L = basis(v, reg)
    offsets = np.arange(-65.0, 66.0)
    alt = v[:, 2:3] + offsets
    rot = np.arange(1, 100) / 100.0
    trial = np.column_stack([velocities(t, z, q)[:, 2] for q in rot])
    cc = profile(
        np.column_stack([alt, trial]), np.full(len(offsets) + len(rot), z[18]), reg
    )
    num, den, _ = project(y, W, J, cc)
    j = 65
    snr = num / np.sqrt(den)
    per = pd.DataFrame(
        dict(
            reg=reg,
            tid=a.tid,
            block=a.block,
            sep=a.sep,
            amp=num[:, j] / den[:, j],
            snr=snr[:, j],
            offset=offsets[np.argmax(snr[:, : len(offsets)], axis=1)],
            num=num[:, j],
            den=den[:, j],
        )
    )
    rows = []
    for group, keep in [
        ("sep35", a.sep.to_numpy() >= 35.0),
        ("all", np.ones(len(t), bool)),
    ]:
        n = num[keep].sum(0)
        d = den[keep].sum(0)
        zc = n / np.sqrt(d)
        ip = np.argmax(zc[: len(offsets)])
        rotzc = zc[len(offsets) :]
        decoy = rotzc[(rot >= 0.1) & (rot <= 0.9)]
        groups = per[keep].groupby("block").sum(numeric_only=True)
        stats = groups.num / groups.den**0.5
        robust = groups.num / groups.den
        ss = robust.std() / np.sqrt(len(robust))
        rows.append(
            dict(
                reg=reg,
                group=group,
                n=keep.sum(),
                blocks=len(stats),
                amp=n[j] / d[j],
                snr=zc[j],
                ideal_se=1.0 / np.sqrt(d[j]),
                equal_block_amp=robust.mean(),
                block_se=ss,
                sign=(stats > 0).sum(),
                strong=(stats > 4.0).sum(),
                maxoffset=offsets[ip],
                snrpeak=zc[ip],
                bestdecoy=decoy.max(),
                diff=zc[j] - decoy.max(),
            )
        )
    return per, pd.DataFrame(rows)


def validate(stage, dest):
    a, f, e = data(stage)
    auto = automatic(a, f, e)
    auto.to_csv(dest / f"auto_{stage}.csv", index=False)
    rr = [testreg(a, f, e, reg) for reg in regs]
    df = pd.concat([r[0] for r in rr])
    rs = pd.concat([r[1] for r in rr])
    df.to_csv(dest / f"proj_{stage}.csv", index=False)
    rs.to_csv(dest / f"results_{stage}.csv", index=False)
    print(rs.round(4).to_string(index=False))
    print(
        df[df.reg == "all"][["tid", "block", "sep", "amp", "snr", "offset"]]
        .round(2)
        .to_string(index=False)
    )


@lru_cache(None)
def dense(reg):
    y, rv = template()
    sd = np.array([0.0, 6.0, 10.0, 16.0, 25.0, 38.0, 55.0])
    grids = np.stack([filt(gaussian_filter1d(y, k / 8.75) if k else y) for k in sd])
    bank = RectBivariateSpline(sd**2, X, grids)
    vel = np.arange(-204.0, 205.0, 4.0)
    V = np.tile(vel, len(sd))
    S = np.repeat(sd**2, len(vel))
    x = X[mask(reg)]
    L = np.stack([bank.ev(s, x - v + rv) for s, v in zip(S, V)])
    return bank, rv, x, V, S, L


def binary(y, wgt, reg):
    bank, rv, x, V, S, L = dense(reg)
    yw = y * wgt
    m = L * wgt[None, :]
    norm = np.linalg.norm(m, axis=1)
    U = m / np.maximum(norm[:, None], 1e-8)
    a = U @ yw
    g = U @ U.T
    cc = (a[None, :] - g * a[:, None]) / np.maximum(1.0 - g * g, 1.0e-10)
    score = cc * a[None, :] + cc.T * a[:, None]
    score[np.tril_indices(len(a))] = -np.inf
    score[(cc <= 0) | (cc.T <= 0)] = -np.inf

    def fit_model(par):
        v = par[:2]
        s = par[2:4]
        return bank.ev(s[:, None], x[None, :] - v[:, None] + rv)

    def residual(par):
        return (par[4:] @ fit_model(par) - y) * wgt

    def jac(par):
        v = par[:2]
        s = par[2:4]
        c = par[4:]
        xc = x[None, :] - v[:, None] + rv
        gv = -bank.ev(s[:, None], xc, dy=1) * c[:, None]
        gs = bank.ev(s[:, None], xc, dx=1) * c[:, None]
        return (np.vstack([gv, gs, fit_model(par)]) * wgt).T

    bounds = ([-204.0, -204.0, 0.0, 0.0, 0.0, 0.0], [204.0, 204.0, 55**2, 55**2, 2.0, 2.0])
    best = np.inf
    for k in range(3):
        i, j = np.unravel_index(score.argmax(), score.shape)
        if not np.isfinite(score[i, j]):
            break
        q = np.array([i, j])
        v = V[q]
        s = S[q]
        c = np.array([cc[j, i] / norm[i], cc[i, j] / norm[j]]).clip(min=1e-5, max=1.99)
        z0 = np.r_[v, s, c]
        res = least_squares(
            residual, z0, jac=jac, bounds=bounds, x_scale="jac", max_nfev=50
        )
        if 2 * res.cost < best:
            best = 2 * res.cost
            opt = res.x.copy()
        close = np.abs(v[:, None] - V[None, :]) < 18.0
        score[
            (close[0, None, :] & close[1, :, None])
            | (close[1, None, :] & close[0, :, None])
        ] = -np.inf
    return best, opt


def compare(stage, dest):
    a, f, e = data(stage)
    a = a[a.sep >= 35.0]
    r = []
    for reg in ["all", "ca", "met"]:
        y, W = dataprep(f, e, reg)
        v = a[["A", "B", "C"]].to_numpy()
        M = profile(v, z[16:], reg)
        for i, (ix, w) in enumerate(a.iterrows()):
            Y = y[ix]
            Q = W[ix]
            cost, p = binary(Y, Q, reg)
            fixed = (z[13:16] @ M[i] - Y) * Q
            fixed = fixed @ fixed
            alpha, chi = nnls((M[i] * Q).T, Y * Q)
            r.append(
                [
                    reg,
                    int(a.loc[ix, "tid"]),
                    int(w.block),
                    w.sep,
                    cost,
                    fixed,
                    chi**2,
                    cost - fixed,
                    cost - chi**2,
                    *p[:2],
                    *np.sqrt(p[2:4]),
                    *p[4:],
                    *alpha,
                ]
            )
    print(
        "per epoch 2-star vs 3-star forecast chi differences. Fixed = all depths fixed, free = 3 per-epoch nonnegative depths.",
        flush=True,
    )
    x = pd.DataFrame(
        r,
        columns="reg tid block sep null2 fixed free Dfixed Dfree v1 v2 sd1 sd2 a1 a2 aA aB aC".split(),
    )
    x.to_csv(dest / f"binary_{stage}.csv", index=False)
    print(
        x[x.reg == "all"][
            [
                "block",
                "sep",
                "Dfixed",
                "Dfree",
                "v1",
                "v2",
                "sd1",
                "sd2",
                "a1",
                "a2",
                "aA",
                "aB",
                "aC",
            ]
        ]
        .round(2)
        .to_string(index=False),
        flush=True,
    )
    for reg, w in x.groupby("reg"):
        print(
            reg,
            "Dfixed",
            w.Dfixed.sum(),
            "Dfree",
            w.Dfree.sum(),
            "wins",
            sum(w.Dfree > 0.0),
            "blocks",
            w[w.Dfree > 0].block.nunique(),
            flush=True,
        )


def sims(dest, n=10000):
    d, f, e = data("discover")
    q = pd.read_csv(HERE / "predictions.csv")
    q = q[q.clean_hint & (q.sep >= 35.0)].reset_index(drop=True)
    v = q[["A", "B", "C"]].to_numpy()
    vd = d[["A", "B", "C"]].to_numpy()
    nblk = np.unique(q.block)
    b = np.searchsorted(nblk, q.block.to_numpy())
    # One residual per predicted independent block, repeated within block, preserves pixel covariance.
    # One Gaussian template miscentring at 3 km/s per component and block.
    rng = np.random.default_rng(31122014)
    ids = rng.integers(len(d), size=(n, len(nblk)))
    shifts = rng.normal(size=(n, len(nblk), 3)) * 3.0
    byreg = {}
    for reg in ["all", "met", "ca"]:
        Y, W = dataprep(f, e, reg)
        residual = Y - np.einsum("ijk,j->ik", profile(vd, z[16:], reg), z[13:16])
        J, K = basis(v, reg)
        s = np.median(np.nanmedian(e, axis=1))
        wgt = np.ones((len(q), Y.shape[1])) / s
        _, den, F = project(K, wgt, J, K[:, None, :])
        den = den.sum()
        F = F[:, 0, :]
        rp = F @ residual.T
        rv = rp[np.arange(len(v))[None, :], ids[:, b]].sum(axis=1)
        grid = np.arange(-22.0, 22.01, 0.25)
        for j in [0, 1, 2]:
            gp = profile(v[:, j, None] + grid[None, :], np.full(len(grid), z[16 + j]), reg)
            pre = np.einsum("ivp,ip->iv", gp, F)
            a = np.sum(
                [np.interp(shifts[:, b[i], j], grid, pre[i]) for i in range(len(v))], axis=0
            )
            if j < 2:
                rv += a * z[13 + j]
            else:
                byreg[reg] = (rv, a, den)
        print(
            reg,
            "n",
            n,
            "null fitted c",
            np.percentile(rv / den, [0.1, 50, 99, 99.9, 100]),
            "ideal SE",
            1 / np.sqrt(den),
            "scatter",
            rv.std() / den,
        )
    rows = []
    for depth in [0, 0.025, 0.05, 0.075, 0.10, 0.125, 0.15, z[15], 0.225]:
        passed = np.ones(n, dtype=bool)
        for reg in ["all", "met", "ca"]:
            rv, a, den = byreg[reg]
            amp = (rv + a * depth) / den
            cut = 10 if reg == "all" else 6
            passed &= amp * np.sqrt(den) > cut
            if reg == "all":
                passed &= (amp > 0.10) & (amp < 0.30)
        rows.append(dict(depth=depth, n=n, passed=passed.sum(), rate=passed.mean()))
    u = pd.DataFrame(rows)
    print("Subset: all, metallic, and Ca nominal SNR and amplitude gates alone")
    print(u.to_string(index=False))
    u.to_csv(dest / "calibration.csv", index=False)


def evaluate(stage, dest):
    df = pd.read_csv(dest / f"auto_{stage}.csv")
    proj = pd.read_csv(dest / f"proj_{stage}.csv", dtype={"reg": str})
    x = pd.read_csv(dest / f"results_{stage}.csv", dtype={"reg": str}).set_index(
        ["reg", "group"]
    )
    b = pd.read_csv(dest / f"binary_{stage}.csv")
    q = df[df.sep >= 35.0]
    ok = q[q.ok]
    y = (
        proj[(proj.reg == "all") & (proj.sep >= 35.0)]
        .groupby("block")
        .sum(numeric_only=True)
    )
    y = y.num / np.sqrt(y.den)
    a = x.loc["all", "sep35"]
    z = x.loc["all", "all"]
    gates = {}
    gates["visits"] = q.block.nunique() >= 5 and df.block.nunique() >= 8 and len(df) >= 15
    gates["blind_peaks"] = (
        ok.block.nunique() >= 3 and (ok.C < ok.B).any() and (ok.C > ok.B).any()
    )
    gates["C_separated"] = (
        0.10 < a.amp < 0.30 and a.snr > 10 and abs(a.maxoffset) <= 7 and sum(y > 3.0) >= 4
    )
    gates["masks"] = (
        min(x.loc[t, "sep35"].snr for t in ["met", "ca"]) > 6
        and sum(x.loc[t, "sep35"].snr > 3.0 for t in ["0", "1", "2"]) >= 2
    )
    gates["all_visits"] = z.snr > 10 and abs(z.maxoffset) <= 7 and z["diff"] > 0
    primary = b[b.reg == "all"]
    assert set(primary.tid) == set(q.tid)
    gates["binary"] = (
        primary.Dfree.sum() > 25 and primary[primary.Dfree > 0].block.nunique() >= 4
    )
    print(stage, "prespecified gates", pd.Series(gates).to_string(), sep="\n")
    print("Joint result", all(gates.values()), "separated scores", y.round(2).values)
    return gates

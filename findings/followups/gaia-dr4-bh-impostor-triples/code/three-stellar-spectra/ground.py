"""Fit fixed eclipse clocks to ASAS-SN Sky Patrol V3 data.
Default inputs are normalized in-window measurements. --raw DIR starts
from a directory of original downloads named as in ground_sources.csv.
"""

from pathlib import Path
from functools import lru_cache
import argparse, hashlib
import numpy as np
import pandas as pd
from scipy.optimize import least_squares
from astropy.time import Time

HERE = Path(__file__).resolve().parent
PI = np.pi
P = 2.8515866449999043
NIGHT = 86400.0
SUR = {0: 9872439, 85: 30110733, 84: 9016652}
WIDE = {0: 0.245, 85: 0.215, 84: 0.17}


def circle(r, s, d):
    # Area common to two circular disks, handles partial or complete overlap.
    d = np.maximum(d, 1.0e-9)
    u = (d * d + r * r - s * s) / (2 * d * r)
    v = (d * d + s * s - r * r) / (2 * d * s)
    return (
        r * r * np.arccos(np.clip(u, -1, 1))
        + s * s * np.arccos(np.clip(v, -1, 1))
        - 0.5
        * np.sqrt(np.maximum(0, (r + s + d) * (r + s - d) * (r - s + d) * (-r + s + d)))
    )


def occult(k, d, ul=0.52, n=60):
    # Area-weighted limb darkening via nested rings.
    r = np.linspace(0, 1, n + 1)
    m = 1.0 - ul + ul * np.sqrt(1.0 - (0.5 * (r[:-1] ** 2 + r[1:] ** 2)))
    weights = m - np.r_[m[1:], 0.0]
    den = np.dot(weights, PI * r[1:] ** 2)
    return (
        np.dot(weights, circle(r[1:, None], k, np.ravel(d)[None, :])).reshape(d.shape)
        / den
    )


def profile(d, off, limb=0.18):
    # Circular overlapping disks. Allow speed asymmetry measured in TESS.
    rsum, k, ci, v = 0.2285581888, 1.1050654937, 0.0, 0.0033926221
    j = d.kind.to_numpy()
    rr = np.array([rsum / (1 + k), rsum * k / (1 + k)])
    y = np.zeros((len(d), 2))
    use = np.abs(d.x.to_numpy() - off) < 15000.0
    for i in [0, 1]:
        w = (j == i) & use
        dt = (d.x.to_numpy() - off)[w] / 86400.0
        a = abs(np.sin(dt * (1 + v * (2 * i - 1)) * 2 * np.pi / P)) / rr[i]
        y[w, i] = occult(rr[1 - i] / rr[i], a, limb)
    return y


def grid(ld=0.6):
    z = np.arange(0.0, 13201.0, 10.0)
    ph = z / 86400.0 * 2 * np.pi / 1.1483156530911773
    sep = 5.86 * np.sqrt(
        np.sin(ph) ** 2 + np.cos(ph) ** 2 * np.cos(np.deg2rad(95.35)) ** 2
    )
    full = []
    for r, s in [(1.256665, 1.220741), (1.220741, 1.256665)]:
        v = occult(s / r, sep / r, ld)
        full.append(v / v[0])
    return z, np.stack(full)


def forecast(i):
    d = pd.read_csv(HERE / f"ground_{SUR[i]}_epochs.csv")
    d["zero"] = 0.0
    return d


def prepare(i, key, raw=None):
    name = f"{SUR[i]}_{key}"
    p = forecast(i)
    snap = pd.read_csv(HERE / f"ground_{name}.csv")
    if raw is None:
        d = snap.merge(p, on="ix", how="left", validate="m:1")
        d["x"] = (d.t - d.epoch) * NIGHT
        d["night"] = np.floor(d.t).astype(int)
        d["year"] = np.floor(d.t / 365.25).astype(int)
        d["chunk"] = (
            d.camera.astype(str) + "_" + d.field.astype(str) + "_" + d.year.astype(str)
        )
        d["use"] = True
        d["group"] = (d.band == "g").astype(int) * 2 + d.j
        if d.clock.isna().any():
            raise ValueError("Missing predicted epoch")
        return d
    path = raw / (name + ".csv")
    sources = pd.read_csv(HERE / "ground_sources.csv").set_index("file")
    if (
        hashlib.sha256(path.read_bytes()).hexdigest()
        != sources.loc[path.name, "sha256"]
    ):
        print("Archive bytes have changed. Checking numerical match.", path.name)
    d = pd.read_csv(path, comment="#").rename(columns={"curve": "archive_curve"})
    if key == "sub_ref":
        assert d.source_id.nunique() == 1 and int(d.source_id.iloc[0]) == SUR[i]
        d["flux"] = d.flux_mjy
        d["flux_err"] = d.flux_err_mjy
        ok = (d.native_quality == 0) & (d.good_image == 1)
    else:
        ok = ((d.quality & 1559) == 0) & (d.detected == 1)
    d = d[
        ok
        & np.isfinite(d.bjd)
        & np.isfinite(d.flux)
        & np.isfinite(d.flux_err)
        & (d.flux_err > 0)
    ].copy()
    d = d.drop_duplicates(["bjd", "camera"]).sort_values("bjd").reset_index(drop=True)
    d["t"] = Time(d.bjd, scale="tdb", format="jd").tcb.jd - 2455197.5

    tic = {85: 244286141, 84: 445479192, 0: 368334842}[i]
    r = (
        pd.read_csv(HERE / "orbits.csv", dtype={"tic": "Int64"})
        .set_index("tic")
        .loc[tic]
    )
    phases = [r.derived_primary_ecl_phase, r.derived_secondary_ecl_phase]
    if i == 0:
        phases[1] = phases[0] + 0.5
    epoch = (
        r.reference_time + (np.arange(-2100, 3700)[:, None] + phases) / r.frequency
    ).ravel()
    keep = (epoch >= 850) & (epoch < 6550)
    j = np.arange(len(epoch))[keep] % 2
    epoch = epoch[keep]
    ix = np.searchsorted(0.5 * (epoch[:-1] + epoch[1:]), d.t)
    d["epoch"] = epoch[ix]
    d["j"] = j[ix]
    d["x"] = (d.t - d.epoch) * NIGHT
    d = d[abs(d.x) < 1.9 * NIGHT].copy()
    d["night"] = np.floor(d.t).astype(int)
    d["year"] = np.floor(d.t / 365.25).astype(int)
    d["chunk"] = (
        d.camera.astype(str) + "_" + d.field.astype(str) + "_" + d.year.astype(str)
    )
    d["fb"] = d.camera.astype(str) + "_" + d.field.astype(str)
    d["outside"] = d.flux.where(abs(d.x) > WIDE[i] * NIGHT)
    for fld, sel in [("chunk", 12), ("fb", 22)]:
        g = d.groupby(fld).outside
        d["base_" + fld] = g.transform("median").where(g.transform("count") >= sel)
    d["base"] = d.base_chunk.fillna(d.base_fb)
    d["y"] = d.flux / d.base
    d["sig"] = d.flux_err / d.base
    d = d[
        d.y.between(0.4, 1.4) & d.sig.between(0.0001, 0.05) & d.band.isin(["g", "V"])
    ].copy()
    d["use"] = abs(d.x) < WIDE[i] * NIGHT
    d["group"] = (d.band == "g").astype(int) * 2 + d.j

    d = d[d.use].copy()
    d["ix"] = np.rint(d.epoch * 1000.0).astype(int)
    d = d.reset_index(drop=True).merge(
        p.drop(columns=["epoch", "j"]), on="ix", how="left", validate="m:1"
    )
    assert np.array_equal(d.j, d.ix.map(p.set_index("ix").j))
    for name in ["camera", "field", "band"]:
        if list(d[name]) != list(snap[name]):
            raise ValueError("Selected visits differ")
    for name in ["t", "ix", "y", "sig"]:
        np.testing.assert_allclose(d[name], snap[name], rtol=0.0, atol=1.0e-8)
    return d


@lru_cache(maxsize=12)
def templates(i, alt=False):
    z = np.arange(0.0, 26001.0, 10.0)
    if i == 0:
        b, ld, w = (0.4, -0.2, 0.146) if alt else (0.53, -0.29, 0.1368)
        d = np.sqrt(b * b + (1 - b * b) * np.minimum(1.0, (z / NIGHT / w) ** 2))
        lens = lambda v: np.arccos(v) - v * np.sqrt(np.maximum(0.0, 1.0 - v * v))
        y = lens(d) / lens(b) * (1 + ld * (d * d - b * b))
        f = np.stack([y, y])
    if i == 84:
        x, h = grid(0.35 if alt else 0.60)
        f = np.stack([np.interp(z, x, q, right=0.0) for q in h])
    if i == 85:
        d = pd.DataFrame(dict(kind=np.repeat([0, 1], len(z)), x=np.tile(z, 2)))
        f = (
            profile(d, np.zeros(len(d)), limb=0.35 if alt else 0.58)
            .sum(1)
            .reshape(2, -1)
        )
        f /= f[:, 0:1]
    assert abs(f[:, -1]).max() < 1.0e-6
    return z, f


class Model:
    def __init__(self, i, d, alt=False):
        self.i = i
        self.d = d = d[d.use].reset_index(drop=True).copy()
        self.alt = alt
        self.y = d.y.to_numpy() - 1.0
        self.s = np.hypot(0.016, d.sig.to_numpy())
        self.mask = np.eye(4)[d.group.astype(int).to_numpy()]
        self.m = np.flatnonzero(self.mask.sum(0) > 0)
        self.mask = self.mask[:, self.m]
        self.z = templates(i, alt)[0]
        self.sh = templates(i, alt)[1]
        self.dsh = np.gradient(self.sh, 10.0, axis=1)
        self.x = d.x.to_numpy()
        self.j = d.j.to_numpy().astype(int)
        tm = (d.t.to_numpy() - 3550.0) / 2000.0
        c = d.clock.to_numpy()
        a = np.column_stack([np.ones(len(d)), self.j - 0.5, tm])
        self.A = a
        self.cf = a @ np.linalg.lstsq(a, c, rcond=None)[0]
        self.Ch = c - self.cf
        self.v = tm
        self.cols = len(self.m)
        self.g = np.unique(d.night, return_inverse=True)[1]
        self.ng = self.g.max() + 1

    def xy(self, x, der=False):
        k = np.minimum(len(self.z) - 2, (abs(x) / 10.0).astype(int))
        dx = abs(x) / 10.0 - k
        a = self.dsh if der else self.sh
        return a[self.j, k] * (1 - dx) + a[self.j, k + 1] * dx

    def fit(self, key, y=None):
        d = self.d
        if y is None:
            y = self.y
        if key in ["aff", "amp", "quad", "aq", "cubic", "quartic"]:
            offset = self.cf
            a = self.A * 600.0
            if len(np.unique(self.j)) == 1:
                a = a[:, [0, 2]]
            if key in ["quad", "aq", "cubic", "quartic"]:
                a = np.column_stack([a, 600.0 * self.v**2])
            if key in ["cubic", "quartic"]:
                a = np.column_stack([a, 600.0 * self.v**3])
            if key == "quartic":
                a = np.column_stack([a, 600.0 * self.v**4])
            if key in ["amp", "aq"]:
                a = np.column_stack([a, self.Ch])
        else:
            offset = d[key].to_numpy()
            a = np.zeros((len(d), 0))
        m = self.cols

        def model(q, jac=False):
            depth = self.mask @ q[m : 2 * m]
            x = self.x - (offset + a @ q[2 * m :])
            fx = self.xy(x)
            if jac:
                da = depth * np.sign(x) * self.xy(x, True)
                return (
                    np.column_stack(
                        [self.mask, -fx[:, None] * self.mask, da[:, None] * a]
                    )
                    / self.s[:, None]
                )
            return ((self.mask @ q[:m]) - depth * fx - y) / self.s

        q0 = np.r_[np.zeros(m), np.ones(m) * 0.165, np.zeros(a.shape[1])]
        if key in ["amp", "aq"]:
            q0[-1] = 1.0
        sol = least_squares(
            model,
            q0,
            jac=lambda q: model(q, True),
            x_scale="jac",
            loss="soft_l1",
            f_scale=1.5,
            max_nfev=65,
            ftol=1.0e-9,
        )
        q = sol.x
        J = model(q, True)
        r = model(q)
        u = 1.0 / np.sqrt(1.0 + (r / 1.5) ** 2)
        rho = 2.0 * 1.5**2 * (1.0 / u - 1.0)
        S = np.linalg.pinv(J.T @ (u[:, None] ** 3 * J))
        score = (J @ S[:, -1]) * (u * r)
        group = lambda ids: np.sqrt(
            np.sum(
                np.bincount(np.unique(ids, return_inverse=True)[1], weights=score) ** 2
            )
        )
        ng = np.bincount(self.g, weights=score)
        return dict(
            loss=rho.sum(),
            success=bool(sol.success),
            am=q[-1],
            ne=group(self.g),
            ye=group(d.year),
            ce=group(d.camera),
            ch=group(d.chunk),
            depths=q[m : 2 * m],
            delay=offset + a @ q[2 * m :],
            rho=rho,
            res=r,
            eff=np.sum(ng**2) ** 2 / max(1e-12, np.sum(ng**4)),
        )

    def run(self, y=None, full=False):
        ks = "clock line challenge aff quad amp".split()
        if full:
            ks += "zero curve aq cubic quartic".split() + (
                {
                    85: ["reviewer", "timing", "noG", "out", "poly3", "poly4", "poly5"],
                    0: [],
                    84: ["long", "short"],
                }[self.i]
            )
        return {k: self.fit(k, y) for k in ks}

    def summary(self, r):
        q = r["amp"]
        p = r["clock"]
        s = max(q["ne"], q["ye"], q["ce"], q["ch"])
        ratios = {k: round(r[k]["loss"] - p["loss"], 4) for k in r}
        gshift = np.sqrt(np.mean((q["delay"] - p["delay"]) ** 2))
        z = q["am"] / max(0.000001, s)
        ok = (
            len(self.m) == 4
            and all(w["success"] for w in r.values())
            and np.all((p["depths"] > 0.04) & (p["depths"] < 0.38))
        )
        row = dict(
            i=self.i,
            n=len(self.d),
            nights=self.ng,
            minDepth=min(p["depths"]),
            maxDepth=max(p["depths"]),
            lambda0=q["am"],
            se=s,
            z=z,
            ns=q["ne"],
            ys=q["ye"],
            cs=q["ce"],
            chs=q["ch"],
            eff=q["eff"],
            err=gshift,
            ok=ok,
            **ratios,
        )
        return row


def guard(x):
    return bool(
        x["ok"]
        and x["n"] > 220
        and x["nights"] >= 50
        and x["line"] >= 12
        and x["aff"] >= 8
        and x["quad"] >= 6
        and 0.5 < x["lambda0"] < 1.6
        and x["z"] >= 3.0
        and x["err"] < 415
    )


def replay(raw=None):
    scores = pd.read_csv(HERE / "ground_scores.csv")
    for i in [85, 0, 84]:
        metrics = []
        for key, alt in [("sub_ref", False), ("default", False), ("sub_ref", True)]:
            d = prepare(i, key, raw)
            m = Model(i, d, alt)
            r = m.run(full=True)
            q = m.summary(r)
            q["pass_basic"] = guard(q)
            code = key + ("_alt" if alt else "")
            target = scores[(scores.i == i) & (scores.kind == code)].iloc[0]
            for k in ["n", "nights", "pass_basic"]:
                if q[k] != target[k]:
                    raise ValueError((i, code, k, q[k], target[k]))
            for k in [
                "lambda0",
                "se",
                "minDepth",
                "maxDepth",
                "err",
                "clock",
                "line",
                "challenge",
                "aff",
                "quad",
                "amp",
                "cubic",
                "quartic",
            ]:
                atol = (
                    0.1
                    if k == "err"
                    else (
                        0.0005
                        if k in ["lambda0", "se", "minDepth", "maxDepth"]
                        else 0.02
                    )
                )
                np.testing.assert_allclose(
                    q[k], target[k], rtol=0.0, atol=atol, err_msg=f"{i} {code} {k}"
                )
            if code == "sub_ref":
                g = pd.DataFrame(
                    {"j": m.d.j, "gain": r["aff"]["rho"] - r["clock"]["rho"]}
                )
                both = np.all(g.groupby("j").gain.sum() > 0)
            metrics.append(q)
            print(
                SUR[i],
                code,
                q["n"],
                q["nights"],
                round(q["lambda0"], 4),
                round(q["se"], 4),
                round(q["aff"], 2),
                round(q["quad"], 2),
            )
        a, b, u = metrics
        passes = (
            a["pass_basic"]
            and b["aff"] > 0
            and b["lambda0"] > 0.25
            and u["aff"] > 0
            and both
        )
        prefer = passes and a["challenge"] >= 6 and b["challenge"] > 0
        assert passes == target.pass_main and prefer == target.pass_prefer
        print(SUR[i], "broad", passes, "preferred", prefer)


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--raw", type=Path)
    replay(ap.parse_args().raw)

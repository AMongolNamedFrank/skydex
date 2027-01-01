"""Can the RVS observations identify which star fades at each eclipse?
Negative control and calibration for a post-selection experiment.
"""

import argparse
from pathlib import Path
import numpy as np
import pandas as pd
from scipy.optimize import nnls
from scipy.interpolate import CubicSpline
from scipy.ndimage import gaussian_filter1d
import lines
from lines import read, blocks, prob_plus, prep, hp, shape, w, c, u, y, lam, dv, templ

co = Path(__file__).resolve().parent
a0 = pd.read_csv(co / "orbits.csv", dtype={"tic": "Int64"})
ids = {-84: 445479192, 0: 368334842, -85: 244286141}


def tplate(v, s):
    L = templ()[0]
    h = gaussian_filter1d(L, s / dv) if s else L
    z = CubicSpline(y, h)(np.clip(u[None, :] - np.asarray(v)[:, None], 0, y[-1]))
    return hp(z, 7.0)


def transform(x, v):
    return np.array([np.interp(u - r, u, b, left=0, right=0) for b, r in zip(x, v)])


class Dim:
    def __init__(self, j):
        r = next(a0[a0.tic == ids[j]].itertuples())
        self.label = ids[j]
        m, f, e = [
            pd.concat(k, ignore_index=True) if i == 0 else np.concatenate(k)
            for i, k in enumerate(
                zip(*(read(r.sid, stage) for stage in ["discover", "confirm"]))
            )
        ]
        a = pd.read_csv(
            opts.photometry / (str(r.sid) + "_epoch_photometry.csv")
        ).rename(
            columns={
                "g_flux": "g",
                "transit_id": "tid",
                "g_obs_time": "gt",
                "g_n_obs": "ng",
            }
        )
        assert (a.source_id == r.sid).all() and a.tid.is_unique

        def phase(t):
            return (
                np.remainder(
                    (t - r.reference_time) * r.frequency
                    - r.derived_primary_ecl_phase
                    + 0.25,
                    1.0,
                )
                - 0.25
            )

        def dist(p):
            return abs(2 * p - np.rint(2 * p)) / 2.0

        gp = phase(a["gt"])
        med = a.g[(a.ng >= 3) & (dist(gp) > 0.125)].median()
        g = a.set_index("tid").loc[m.transit_id]
        assert np.all(np.abs(m.obs_time_rv.to_numpy() - g["gt"].to_numpy()) < 0.005)
        depth = 1.0 - g.g.to_numpy() / med
        t = m.obs_time_rv.to_numpy()
        P = phase(t)
        self.out = (dist(P) > 0.1) & (g.ng.to_numpy() >= 3)
        take = (
            (dist(P) <= 0.09) & (depth >= 0.02) & (depth < 0.6) & (g.ng.to_numpy() >= 3)
        )
        self.take = take
        self.W = (depth / (1 - depth))[take]
        self.groups = blocks(t[take])
        self.second = P[take] > 0.25
        self.offset = P[take] - 0.5 * self.second

        self.note = dict(
            tic=ids[j],
            n=len(m),
            train=int(self.out.sum()),
            test=sum(take),
            groups=max(self.groups) + 1,
            secondary=self.second.sum(),
        )
        z, self.noise, self.ok = prep(f, e)
        self.Z = hp(z, 7.0)
        self.kind = np.min(abs(c * np.log(w[:, None] / lam)), axis=1)
        self.ok &= (w > 847.0) & (w < 869.0)
        self.a = r.s + r.K * shape(t, r)
        base = r.s - r.b * r.K * shape(t, r)
        x = np.sin(2 * np.pi * P)
        self.vpos = base + r.kp * x
        self.vneg = base - r.km * x
        self.wp, self.wm = r.wp, r.wm
        self.Wnoise = self.ok.astype(float) / self.noise[:, None]
        F = self.Wnoise * self.out[:, None]
        zz = (F * self.Z).ravel()
        self.grids = []
        for sa in (0, 10, 20, 30, 45):
            L = np.stack(
                [
                    tplate(v, s)
                    for v, s in zip([self.a, self.vpos, self.vneg], [sa, r.wp, r.wm])
                ]
            )
            amp, dif = nnls((F[None, :, :] * L).reshape(3, -1).T, zz)
            self.grids.append((dif, sa, amp, L))
        _, self.sa, self.amp, self.L = min(self.grids, key=lambda t: t[0])
        self.mean = np.einsum("i,ijk->jk", self.amp, self.L)
        self.note.update(
            sa=self.sa, ampA=self.amp[0], ampP=self.amp[1], ampM=self.amp[2]
        )
        J = F**2
        # Residual sky basis in the star A rest frame. No eclipse data.
        stack = transform((self.Z - self.mean) * J, -self.a).sum(0) / transform(
            J, -self.a
        ).sum(0).clip(min=1.0e-9)
        self.offsetA = transform(np.broadcast_to(stack, F.shape), self.a)

    def prep(self, stack=True, freescale=False, profile=1.0, rot=0.0, reg="all"):
        T = self.take
        D = self.mean[T] + (self.offsetA[T] if stack else 0.0)
        field = self.Wnoise[T].copy()
        if reg == "ca":
            field *= self.kind < 300.0
        if reg == "metal":
            field *= self.kind > 350.0

        def weight(x):
            z = x * field
            if freescale:
                v = D * field
                z -= v * ((z * v).sum(1) / (v * v).sum(1).clip(min=1.0e-9))[:, None]
            return z

        self.diff = weight(self.Z[T] - D)

        def take_track(v, s):
            return tplate(
                v[T] + rot * s * np.clip(self.offset / 0.06, -1.0, 1.0), s * profile
            )

        P, M = take_track(self.vpos, self.wp), take_track(self.vneg, self.wm)
        U = np.where(self.second[:, None], P, M)
        J = np.where(self.second[:, None], M, P)
        A = self.L[0, T]
        self.X = np.stack([weight(self.W[:, None] * (D - V)) for V in [U, J, A]])
        # Sufficient statistics for testing each visit.
        self.num = np.einsum("kij,ij->ki", self.X, self.diff)
        self.mat = np.einsum("kij,lij->kli", self.X, self.X)
        self.den = np.einsum("kki->ki", self.mat)
        assert np.all(self.den > 0)

    def summary(self):
        num = self.num.sum(1)
        den = self.den.sum(1)
        gain = 2 * num - den
        g = np.bincount(self.groups, weights=2 * self.num[0] - self.den[0])
        q = np.bincount(self.groups, weights=self.num[0])
        score = num / np.sqrt(den)
        return dict(
            level=num[0] / den[0],
            ideal_sd=1.0 / np.sqrt(den[0]),
            snr=score[0],
            delta=gain[0],
            opposite=gain[1],
            A=gain[2],
            prim=(2 * self.num[0] - self.den[0])[~self.second].sum(),
            sec=(2 * self.num[0] - self.den[0])[self.second].sum(),
            leave=g.sum() - g.max(),
            p=prob_plus(q),
            free_gain=max(0.0, score[0]) ** 2,
            snr_wrong=score[1],
            snrA=score[2],
            sep_snr=(den[0] + den[1] - 2 * self.mat[0, 1].sum()) ** 0.5,
        )


def test(d, Z):
    T = d.take
    F = d.Wnoise * d.out[:, None]
    J = F**2
    best = []
    for _, sa, amp, L in d.grids:
        am, dif = nnls((F[None, :, :] * L).reshape(3, -1).T, (F * Z).ravel())
        best.append((dif, sa, np.einsum("i,ijk->jk", am, L)))
    _, sa, D = min(best, key=lambda t: t[0])
    P = tplate(d.vpos[T], d.wp)
    M = tplate(d.vneg[T], d.wm)
    U = np.where(d.second[:, None], P, M)
    off = transform((Z - D) * J, -d.a).sum(0) / transform(J, -d.a).sum(0).clip(
        min=1.0e-9
    )
    shift = transform(np.broadcast_to(off, D.shape), d.a)
    out = {}
    for name, predict, template in [
        ("stack", D + shift, D + shift),
        ("raw", D, D),
        ("noise_held", D + shift, D),
        ("oracle", d.mean, d.mean),
    ]:
        delta = (Z - predict)[T] * d.Wnoise[T]
        x = (template[T] - U) * d.W[:, None] * d.Wnoise[T]
        score = (x * delta).sum() / np.linalg.norm(x)
        out[name] = score
    return out


def run(n):
    out = []
    for j in ids:
        d = Dim(j)
        T = d.take
        obs = test(d, d.Z)
        d.prep()
        np.testing.assert_allclose(d.summary()["snr"], obs["stack"])
        d.prep(stack=False)
        np.testing.assert_allclose(d.summary()["snr"], obs["raw"])
        exact = d.mean.copy()
        U = np.where(
            d.second[:, None], tplate(d.vpos[T], d.wp), tplate(d.vneg[T], d.wm)
        )
        exact[T] += (d.mean[T] - U) * d.W[:, None]
        rng = np.random.default_rng(20270101 + d.label)
        print(d.label, "spectra, visits", T.sum(), max(d.groups) + 1)
        for name, args in [
            ("stack", {}),
            ("calcium", dict(reg="ca")),
            ("metals", dict(reg="metal")),
            ("raw", dict(stack=False)),
            ("free", dict(freescale=True)),
            ("wide", dict(profile=1.5)),
            ("narrow", dict(profile=0.5)),
            ("spin-", dict(rot=-1.0)),
            ("spin+", dict(rot=1.0)),
        ]:
            d.prep(**args)
            v = d.summary()
            print(
                name,
                "score, sign fraction, squared error gain, ideal score SD in template units",
                np.round([v[k] for k in ["snr", "p", "delta", "ideal_sd"]], 4),
            )
        # Here the oracle is used only on simulations. It assumes the true reference is known.
        for it in range(n):
            noise = hp(rng.normal(size=exact.shape)) * d.noise[:, None]
            for h, data in enumerate((d.mean, exact)):
                v = test(d, data + noise)
                out.append(dict(tic=d.label, trial=it, inj=h, **v))
        for h in (0, 1):
            a = pd.DataFrame([x for x in out if x["tic"] == d.label and x["inj"] == h])[
                list(obs)
            ]
            print(
                h, "mean", a.mean().round(3).to_dict(), "sd", a.std().round(3).to_dict()
            )
    return pd.DataFrame(out)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--photometry", type=Path, required=True)
    parser.add_argument("--spectra", type=Path, default=Path("spectra"))
    parser.add_argument("--trials", type=int, default=384)
    parser.add_argument("--save", type=Path)
    opts = parser.parse_args()
    if opts.trials < 2:
        parser.error("Use at least two trials.")
    lines.SPECTRA = opts.spectra
    out = run(opts.trials)
    if opts.save:
        out.to_csv(opts.save, index=False)

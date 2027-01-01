"""Short-pair velocity scale outside eclipse. Conditional diagnostics on selected stars.
These fits do not supply a new detection statistic or an independent estimate of binding.
"""

import argparse
from pathlib import Path
import numpy as np
import pandas as pd
from scipy.fft import rfft, irfft, rfftfreq
from scipy.optimize import minimize
import lines as l

ROOT = Path(__file__).resolve().parent
GM = 1.3271244e11  # IAU 2015 nominal solar mass parameter in km^3/s^2
TICS = (445479192, 368334842, 244286141)


def projected(P, kp, km):
    a = abs(kp)
    b = abs(km)
    factor = 86400.0 * P * (a + b) ** 2 / (2 * np.pi * GM)
    return np.array([b * factor, a * factor])


def control():
    P = 2.3
    r = (GM * 2 * (P * 86400 / (2 * np.pi)) ** 2) ** (1 / 3)
    v = np.pi * r / (P * 86400)
    np.testing.assert_allclose(projected(P, v, -v), [1.0, 1.0], rtol=1.0e-10)
    np.testing.assert_allclose(
        projected(P, v / 2, -v / 2), [0.125, 0.125], rtol=1.0e-10
    )
    np.testing.assert_allclose(
        projected(P, v, -2 * v)[0] / projected(P, v, -2 * v)[1], 2.0
    )


class Orbits:
    def __init__(self, r):
        self.r = r
        a, b = (l.read(r.sid, k) for k in ("discover", "confirm"))
        self.t = np.r_[a[0].obs_time_rv, b[0].obs_time_rv]
        self.g = l.blocks(self.t)
        self.x = np.sin(2 * np.pi * l.phase(r, self.t))
        self.long = l.shape(self.t, r)
        z, self.noise, ok = l.prep(
            np.concatenate([a[1], b[1]]), np.concatenate([a[2], b[2]])
        )
        self.y = l.hp(np.stack([np.interp(l.y, l.u, row) for row in z]))
        ok = ok[:, np.argmin(abs(l.u[None, :] - l.y[:, None]), axis=1)]
        self.w = ok * l.mask("all")[None, :] / self.noise[:, None]
        # The wavelength limits are far inside the padded template.
        self.z = rfft(l.hp(l.templ()[0]), 1024)
        self.f = 2.0 * np.pi * rfftfreq(1024, d=l.dv)
        self.s = np.array([5, 12, 12, 12, 18, 18, 20, 20, 20, 0.25, 0.25, 0.25, 15.0])
        self.p0 = np.array(
            [
                0.0,
                0.0,
                0.0,
                r.K,
                r.kp,
                -r.km,
                22.0,
                r.wp,
                r.wm,
                0.48,
                0.2,
                0.2,
                r.K * r.b,
            ]
        )

    def bank(self, p, ii):
        # Three independent line offsets. Signed speeds are unrestricted within ±225 km/s.
        g = self.long[ii]
        x = self.x[ii]
        v = (
            self.r.s
            + p[:3, None]
            + np.array([p[3] * g, p[4] * x - p[12] * g, p[5] * x - p[12] * g])
        )
        wave = self.z[None, :] * np.exp(-0.5 * (self.f[None, :] * p[6:9, None]) ** 2)
        return np.exp(-1j * (v[:, :, None] * self.f)) * wave[:, None, :]

    def model(self, p, ii):
        return irfft(np.tensordot(p[9:12], self.bank(p, ii), axes=(0, 0)), 1024)[
            :, :961
        ]

    def func(self, q, ii):
        p = q * self.s
        g = self.long[ii]
        x = self.x[ii]
        B = self.bank(p, ii)
        model = irfft(np.tensordot(p[9:12], B, axes=(0, 0)), 1024)[:, :961]
        v = (model - self.y[ii]) * self.w[ii]
        err = rfft(2 * v * self.w[ii], 1024).conj() / 1024
        err[:, 1:-1] *= 2.0
        tmp = B * err[None, :, :]
        a = tmp.real.sum(axis=(1, 2))
        velocity = (tmp.imag @ self.f) * p[9:12, None]
        width = -(tmp.real.sum(axis=1) @ (self.f**2)) * p[6:9] * p[9:12]
        derivative = np.r_[
            velocity.sum(axis=1),
            velocity[0] @ g,
            velocity[1:] @ x,
            width,
            a,
            -(velocity[1] + velocity[2]) @ g,
        ]
        return np.sum(v * v), derivative * self.s

    def test_gradient(self):
        w = self.p0 / self.s
        ii = abs(self.x) > 0.6
        f, J = self.func(w, ii)
        step = 0.00002
        num = [
            (self.func(w + b, ii)[0] - self.func(w - b, ii)[0]) / (2 * step)
            for b in np.eye(len(w)) * step
        ]
        np.testing.assert_allclose(J, num, atol=0.00002, rtol=2e-6)

    def fit(self, ii, H, initial=None, omit=None, widths=False):
        p = (self.p0 if initial is None else initial).copy()
        low = np.array(
            [-35.0] * 3 + [0.0, -225.0, -225.0] + [1.0] * 3 + [0.0] * 3 + [-110.0]
        )
        high = np.array(
            [35.0] * 3 + [130.0, 225.0, 225.0] + [90.0] * 3 + [1.8] * 3 + [110.0]
        )
        if H is not None:
            low[12] = high[12] = p[12] = H
        if widths:
            low[7:9] = high[7:9] = p[7:9] = self.p0[7:9]
        if omit is not None:
            for k in (omit, 3 + omit, 6 + omit, 9 + omit):
                low[k] = high[k] = p[k] = 0 if k == 9 + omit else p[k]
        r = minimize(
            self.func,
            p / self.s,
            args=(ii,),
            jac=True,
            bounds=list(zip(low / self.s, high / self.s)),
            method="L-BFGS-B",
            options=dict(ftol=5.0e-12, gtol=1.0e-5, maxiter=300),
        )
        p = r.x * self.s
        if omit is None and p[4] < p[5]:
            p[[1, 2, 4, 5, 7, 8, 10, 11]] = p[[2, 1, 5, 4, 8, 7, 11, 10]]
        return r.fun, p, r.status

    def starts(self):
        p = self.p0.copy()
        yield p.copy()
        p[4:6] = p[4:6][::-1].copy()
        yield p.copy()
        p = self.p0.copy()
        p[4:6] *= 0.78
        p[6:9] = [34.0, 16.0, 12.0]
        yield p.copy()
        p = self.p0.copy()
        p[4:6] *= 1.16
        p[6:9] = [14.0, 30.0, 27.0]
        yield p

    def report(self, ii, H, mode, do_omit=False, widths=False):
        fits = [self.fit(ii, H, p, widths=widths) for p in self.starts()]
        f, p, status = min(fits, key=lambda z: z[0])
        chk = [a[1][4:6] for a in fits]
        # A missing line has no measured velocity. A one-track control cannot yield a pair mass.
        measurable = (
            mode not in ("no_pos", "no_neg")
            and p[4] > 0 > p[5]
            and np.min(p[10:12]) > 1.0e-6
        )
        m = (
            projected(1.0 / self.r.frequency, *p[4:6])
            if measurable
            else [np.nan, np.nan]
        )
        out = dict(
            tic=self.r.tic,
            mode=mode,
            n=ii.sum(),
            groups=len(np.unique(self.g[ii])),
            loss=f,
            status=status,
            failures=sum(k[-1] != 0 for k in fits),
            spread=np.max(np.ptp(chk, axis=0)),
            same=sum(a[0] < f + 1.0 for a in fits),
            K_A=p[3],
            H=p[12],
            K_pos=p[4],
            K_neg=p[5],
            depthA=p[9],
            depth_pos=p[10],
            depth_neg=p[11],
            sigmaA=p[6],
            sigma_pos=p[7],
            sigma_neg=p[8],
            M_pos=m[0],
            M_neg=m[1],
        )
        if do_omit:
            for k in (0, 1, 2):
                lo = [self.fit(ii, H, s, omit=k) for s in [p, *self.starts()]]
                out["drop" + str(k)] = min(z[0] for z in lo) - f
                out["alerts" + str(k)] = sum(z[-1] != 0 for z in lo)
        return out, p

    def exercise(self):
        s = abs(self.x)
        q = self.p0[-1]
        ix = s > 0.6
        yield self.report(ix, q, "main", True)[0]
        for label, mask, H, fw in [
            ("widths", ix, q, True),
            ("all", s >= 0, q, False),
            ("low", s > 0.45, q, False),
            ("far", s > 0.75, q, False),
            ("flat", ix, 0.0, False),
            ("free", ix, None, False),
        ]:
            yield self.report(mask, H, label, widths=fw)[0]
        for g in np.unique(self.g[ix]):
            yield self.report(ix & (self.g != g), q, "omit" + str(g))[0]
        truth = self.p0.copy()
        truth[4:6] *= np.array([1.13, 0.91])
        truth[6:9] = [21.0, 17.0, 22.0]
        truth[9:12] = [0.55, 0.18, 0.17]
        origin = self.y
        for case in ["plant", "no_pos", "no_neg"]:
            p = truth.copy()
            if case != "plant":
                p[10 + (case == "no_neg")] = 0.0
            self.y = self.model(p, np.ones(len(self.t), bool))
            out, pars = self.report(ix, q, case, True)
            if case == "plant":
                np.testing.assert_allclose(pars[4:6], p[4:6], atol=0.01)
            else:
                assert out["loss"] < 0.001
                assert np.isnan([out["M_pos"], out["M_neg"]]).all()
            yield out
        self.y = origin


def run():
    control()
    allfits = []
    for r in pd.read_csv(ROOT / "orbits.csv", dtype={"tic": "Int64"}).itertuples():
        if pd.isna(r.tic) or r.tic not in TICS:
            continue
        d = Orbits(r)
        d.test_gradient()
        rows = []
        for a in d.exercise():
            rows.append(a)
            if a["mode"] == "main":
                print(
                    "main",
                    r.tic,
                    a["n"],
                    *[
                        round(a[k], 2)
                        for k in [
                            "K_pos",
                            "K_neg",
                            "M_pos",
                            "M_neg",
                            "drop0",
                            "drop1",
                            "drop2",
                        ]
                    ],
                    flush=True
                )
        a = pd.DataFrame(rows)
        print(
            a.iloc[:7][
                [
                    "mode",
                    "n",
                    "groups",
                    "status",
                    "same",
                    "H",
                    "K_pos",
                    "K_neg",
                    "M_pos",
                    "M_neg",
                ]
            ]
            .round(2)
            .to_string(index=False),
            flush=True,
        )
        print(
            "single group deletions",
            a[a["mode"].str.startswith("omit")][
                ["K_pos", "K_neg", "M_pos", "M_neg", "status"]
            ]
            .agg(["min", "max"])
            .round(2)
            .to_string(),
            flush=True,
        )
        print(
            "noiseless controls",
            a.iloc[-3:][["mode", "loss", "depth_pos", "depth_neg", "drop1", "drop2"]]
            .round(3)
            .to_string(index=False),
            flush=True,
        )
        allfits += rows
    return pd.DataFrame(allfits)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--spectra", type=Path, default=Path("spectra"))
    parser.add_argument("--save", type=Path)
    opt = parser.parse_args()
    l.SPECTRA = opt.spectra
    df = run()
    if opt.save:
        df.to_csv(opt.save, index=False)

"""Independent spectral cross-checks for HD 27562, offline.
The optical mask analysis preceded inspection of the lead analyst's velocities.
The Gaia test uses the lead analyst's predictions after unblinding.
"""

import argparse
from pathlib import Path
import numpy as np
import pandas as pd
from astropy.io import fits
from scipy.ndimage import gaussian_filter1d
from scipy.optimize import least_squares
from scipy.signal import correlate, find_peaks
from scipy.signal.windows import tukey

c = 299792.458
FEROS = "ADP.2016-09-27T07:02:45.422.fits"
HERE = Path(__file__).resolve().parent


def feros(F):
    with fits.open(F) as h:
        w, y, e = [h[1].data[k][0].astype(float) for k in ("WAVE", "FLUX", "ERR")]
        q = np.isfinite(y) & (y > 0) & np.isfinite(w) & (w > 4010) & (w < 6740)
        return w[q], y[q], e[q]


def band(y, scale=50, b=2):
    n = gaussian_filter1d(y, scale)
    z = y / np.maximum(n, 0.01)
    h = np.clip(1.0 - z, -0.24, 0.65)
    return gaussian_filter1d(h, b) - gaussian_filter1d(h, scale)


def split(w, y, scale=50, b=2):
    grid = np.arange(0, np.log(6720.0 / 4020) * c)
    wg = 4020.0 * np.exp(grid / c)
    h = band(np.interp(wg, w, y), scale, b)
    m = (wg > 4060) & (wg < 6700) & (~((wg > 6240) & (wg < 6350)))
    for L, D in [
        (4102, 28),
        (4341, 26),
        (4861, 28),
        (6563, 40),
        (5893, 21),
        (6277, 20),
        (5172, 28),
        (4300, 15),
    ]:
        m &= abs(wg - L) > D
    return wg, h, m


def acf(yy):
    a = correlate(yy, yy, method="fft")
    f = a[len(yy) - 1 : len(yy) + 261] / a[len(yy) - 1]
    p = find_peaks(f, distance=11)[0]
    p = p[p > 11]
    p = p[np.argsort(-f[p])]
    return [(int(i), round(float(f[i]), 4)) for i in p[:8]], f


# Approximate air wavelengths of prominent optical stellar lines, Angstrom.
air = np.array(
    [
        4045.812,
        4063.594,
        4071.738,
        4077.709,
        4132.058,
        4134.678,
        4143.868,
        4147.67,
        4175.636,
        4181.755,
        4199.095,
        4202.029,
        4226.728,
        4250.787,
        4260.474,
        4271.761,
        4307.902,
        4325.762,
        4383.545,
        4404.750,
        4415.122,
        4430.614,
        4454.779,
        4466.552,
        4481.228,
        4494.563,
        4528.614,
        4531.148,
        4549.474,
        4554.029,
        4583.837,
        4602.941,
        4647.434,
        4668.134,
        4702.991,
        4736.773,
        4871.318,
        4891.492,
        4923.927,
        4957.597,
        4966.089,
        5001.864,
        5018.440,
        5041.756,
        5049.820,
        5068.766,
        5079.740,
        5110.413,
        5123.720,
        5133.688,
        5167.321,
        5169.033,
        5172.684,
        5183.604,
        5192.344,
        5194.942,
        5206.038,
        5208.419,
        5216.274,
        5227.190,
        5232.940,
        5269.537,
        5270.356,
        5328.039,
        5328.532,
        5367.466,
        5371.489,
        5397.128,
        5405.775,
        5415.199,
        5429.697,
        5434.523,
        5446.917,
        5455.609,
        5497.516,
        5501.465,
        5506.779,
        5528.405,
        5569.618,
        5572.842,
        5586.756,
        5588.749,
        5590.114,
        5601.277,
        5615.644,
        5638.262,
        5701.544,
        5711.088,
        5778.453,
        5853.668,
        5857.451,
        5889.951,
        5895.924,
        6003.012,
        6024.058,
        6065.482,
        6102.723,
        6122.217,
        6136.615,
        6137.691,
        6141.713,
        6149.258,
        6162.173,
        6165.360,
        6173.334,
        6200.313,
        6213.43,
        6219.28,
        6230.722,
        6246.318,
        6252.555,
        6265.134,
        6393.601,
        6400.001,
        6411.649,
        6439.075,
        6462.567,
        6493.781,
        6496.897,
        6498.939,
        6546.239,
        6593.871,
        6677.987,
        6717.681,
    ]
)
# Remove strong interstellar/telluric and hydrogen wings near optical lines
bad = [4102, 4341, 4861, 5893, 6277, 6563]
air = air[np.all(np.abs(air[:, None] - np.array(bad)[None, :]) > 21, axis=1)]
vel = np.arange(-170.0, 171.0)


def profile(w, y, v=vel, s=25):
    wg = 4020.0 * np.exp(np.arange(0, np.log(6723.0 / 4020) * c) / c)
    h = band(np.interp(wg, w, y), s, 2)
    loc = air[:, None] * np.exp(v / c)
    return np.interp(loc, wg, h)


cuts = [(4000, 6760), (4000, 4550), (4550, 5150), (5150, 5650), (5650, 6760)]


def gaussian_profile(p, t):
    a, b = p[:2]
    v, s, d = p[2:].reshape(-1, 3).T
    return (
        a
        + b * (t - 20.0) / 100
        + (d * np.exp(-0.5 * ((t[:, None] - v) / s) ** 2)).sum(1)
    )


def gaussian_fit(t, y):
    def model(n):
        lo = np.array([-0.24, -0.12, -20.0, 3.0, 0.0, 40.0, 3.0, 0.0, 8.0, 3.0, 0.0])[
            : 2 + 3 * n
        ]
        hi = np.array(
            [0.15, 0.12, 3.0, 22.0, 0.60, 72.0, 22.0, 0.60, 34.0, 21.0, 0.50]
        )[: 2 + 3 * n]
        p = np.array([-0.03, 0.0, -6, 9, 0.16, 52.0, 8.0, 0.13, 18.0, 7.0, 0.07])[
            : 2 + 3 * n
        ]
        r = least_squares(lambda p: (gaussian_profile(p, t) - y), p, bounds=(lo, hi))
        return r.x, r.cost

    p, j = model(2)
    q, k = model(3)
    return p, q, j, k


def gaussian_test(w, y, z, save):
    d = (vel >= -45) & (vel <= 96)
    v = vel[d]
    rng = np.random.default_rng(20270101)
    out = []
    for a, b in cuts:
        i = np.flatnonzero((air >= a) & (air < b))
        avg = z[i].mean(0)[d]
        p, q, j, k = gaussian_fit(v, avg)

        print(
            a, b, "2", p.round(3), "3", q.round(3), round(j, 5), round(k, 5), flush=True
        )
        out.append([a, b, len(i), *p, *q, j, k])
    table = pd.DataFrame(
        out,
        columns="lo hi n c2 s2 A2 wA2 dA2 B2 wB2 dB2 c3 s3 A3 wA3 dA3 B3 wB3 dB3 C3 wC3 dC3 rss2over2 rss3over2".split(),
    )
    if save:
        table.to_csv(save / "profiles_gaussian.csv", index=False)
    # curvature and scrambled offsets
    vv = np.arange(-900.0, 901.0)
    z = profile(w, y, v=vv, s=35)
    # trim highly correlated mask transitions
    keep = np.flatnonzero(
        np.min(
            abs(c * np.log(air[:, None] / air[None, :])) + 1.0e7 * np.eye(len(air)),
            axis=0,
        )
        > 220
    )
    for ids in [np.arange(len(air)), keep]:
        for s in [9, 12]:
            score = z[:, s:-s] - 0.5 * (z[:, : -2 * s] + z[:, 2 * s :])
            vel0 = vv[s:-s]
            picks = np.flatnonzero((vel0 >= 11) & (vel0 <= 30))
            q = score[ids].mean(0)
            k = picks[np.argmax(q[picks])]
            resid = score[ids, k]
            rnd = rng.choice(np.flatnonzero(abs(vel0) > 160), size=(30000, len(ids)))
            null = score[ids[None, :], rnd].mean(1)
            boots = np.mean(rng.choice(resid, (15000, len(ids))), axis=1)
            print(
                "curvature",
                len(ids),
                s,
                "peak",
                vel0[k],
                "score",
                q[k],
                "individual positives",
                (resid > 0).sum(),
                "random >=",
                np.sum(null >= q[k]),
                np.std(null),
                "bootstrap",
                np.quantile(boots, [0.005, 0.995]),
                flush=True,
            )
            if len(ids) == len(air) and s == 9:
                for a, b in cuts[1:]:
                    select = ids[(air[ids] >= a) & (air[ids] < b)]
                    print(
                        a,
                        b,
                        np.round(score[select, k].mean(), 4),
                        int((score[select, k] > 0).sum()),
                        len(select),
                        flush=True,
                    )


def rotation_profile(p, t):
    a, b, d = p[:3]
    v, s, rot, amp = p[3:].reshape(-1, 4).T
    u = np.linspace(-0.999, 0.999, 31)
    wt = 0.8 * np.sqrt(1 - u**2) + 0.3 * np.pi * (1 - u**2)
    wt /= wt.sum()
    optical = (
        np.exp(
            -0.5
            * (
                (
                    t[:, None, None]
                    - v[None, :, None]
                    - rot[None, :, None] * u[None, None, :]
                )
                / s[None, :, None]
            )
            ** 2
        )
        @ wt
    ) * amp
    return a + b * (t - 20.0) / 100 + d * ((t - 20.0) / 100) ** 2 + optical.sum(1)


def rotation_fit(t, y):
    def model(n):
        lo = np.array(
            [
                -0.24,
                -0.24,
                -0.24,
                -20.0,
                2.5,
                0.0,
                0.0,
                40.0,
                2.5,
                0.0,
                0.0,
                8.0,
                2.5,
                0.0,
                0.0,
            ]
        )[: 3 + 4 * n]
        hi = np.array(
            [
                0.15,
                0.24,
                0.24,
                3.0,
                22.0,
                40.0,
                1.0,
                72.0,
                22.0,
                40.0,
                1.0,
                34.0,
                18.0,
                25.0,
                1.0,
            ]
        )[: 3 + 4 * n]
        best = None
        for s, r in [(6.0, 5.0), (3.0, 11.0), (8.0, 18.0)]:
            p = np.array(
                [
                    -0.03,
                    0.0,
                    0.0,
                    -6,
                    s,
                    r,
                    0.22,
                    52.0,
                    s,
                    r,
                    0.16,
                    18.0,
                    4.0,
                    5.0,
                    0.075,
                ]
            )[: 3 + 4 * n]
            res = least_squares(
                lambda p: (rotation_profile(p, t) - y),
                p,
                bounds=(lo, hi),
                ftol=1.0e-6,
                max_nfev=100,
            )
            if best is None or res.cost < best.cost:
                best = res
        return best.x, best.cost

    p, j = model(2)
    q, k = model(3)
    return p, q, j, k


def free_test(t, y):
    best = None
    lo = np.array([-0.5] * 3 + [-80.0, 2.0, 0.0, 0.0] * 2)
    hi = np.array([0.5] * 3 + [128.0, 32.0, 90.0, 2.0] * 2)
    for v1, v2 in [
        (-6.0, 52.0),
        (-6.0, 18.0),
        (18.0, 52.0),
        (4.0, 38.0),
        (35.0, 69.0),
        (-25.0, 3.0),
    ]:
        p = np.array([-0.03, 0.0, 0.0, v1, 6.0, 6.0, 0.2, v2, 5.0, 9.0, 0.16])
        res = least_squares(
            lambda p: (rotation_profile(p, t) - y),
            p,
            bounds=(lo, hi),
            ftol=1.0e-7,
            max_nfev=100,
        )
        if best is None or res.cost < best.cost:
            best = res
    return best.x, best.cost


def rotation_test(w, y, z, save):
    d = (vel >= -45) & (vel <= 96)
    v = vel[d]
    out = []
    for a, b in cuts:
        i = np.flatnonzero((air >= a) & (air < b))
        avg = z[i].mean(0)[d]
        p, q, j, k = rotation_fit(v, avg)
        print(
            a, b, "2", p.round(3), "3", q.round(3), round(j, 5), round(k, 5), flush=True
        )
        out.append([a, b, len(i), *p, *q, j, k])
    table = pd.DataFrame(
        out,
        columns="lo hi n c2 s2 quad2 A2 wA2 rA2 dA2 B2 wB2 rB2 dB2 c3 s3 quad3 A3 wA3 rA3 dA3 B3 wB3 rB3 dB3 C3 wC3 rC3 dC3 rss2over2 rss3over2".split(),
    )
    if save:
        table.to_csv(save / "profiles_rotation.csv", index=False)

    row = table.iloc[0]
    # Added after unblinding. Let both line centroids explore all three features.
    alt, cost = free_test(v, z.mean(0)[d])
    print("Relaxed two-feature fit at", alt[[3, 7]], "half SSE", cost)
    print("Three-to-relaxed-two power ratio", row["rss3over2"] / cost)
    print("Rotation model A, B, C (km/s)", row[["A3", "B3", "C3"]].to_numpy())
    print("Three-to-two residual power ratio", row["rss3over2"] / row["rss2over2"])
    np.testing.assert_allclose(
        row[["A3", "B3", "C3"]].to_numpy(),
        [-5.997, 52.476, 17.426],
        atol=0.04,
        rtol=0.0,
    )


def project(cache, B, save):
    """Compare the early-learned Fourier templates on all late visits without refitting."""
    w = np.arange(961) * 0.025 + 846
    wv = np.exp(np.linspace(np.log(w[0]), np.log(w[-1]), w.size))
    dy = c * np.log(wv[1] / wv[0])
    d = pd.concat(
        [pd.read_csv(B / f"{name}Result.csv") for name in ("early", "late")],
        ignore_index=True,
    )
    a = pd.read_csv(cache / "target.csv").set_index("transit_id").loc[d.tid]
    if not a.source_id.eq(3285079167403507584).all() or not a.index.is_unique:
        raise ValueError("Check the input source and transits")
    np.testing.assert_allclose(
        a.obs_time_rv.to_numpy(), d.t.to_numpy(), atol=1.0e-7, rtol=0.0
    )
    f = np.stack(
        [np.fromstring(z[1:-1].replace("null", "nan"), sep=",") for z in a.flux]
    )
    y = np.stack([np.interp(wv, w[np.isfinite(z)], 1 - z[np.isfinite(z)]) for z in f])
    vel = d[["a", "b", "c"]].values
    r = []
    for mode in ["all", "clean", "other_lines"]:
        train = (d.t.values < 3000) & ~d.ct.values
        test = (d.t.values >= 3000) & ~d.ct.values
        if mode != "all":
            train &= d.db.values == 0
            test &= d.db.values == 0
        window = tukey(w.size, 0.1)
        if mode == "other_lines":
            for lam in [850.035, 854.444, 866.452, 862.3]:
                u = abs(c * np.log(wv / lam))
                window *= 0.5 - 0.5 * np.cos(np.clip((u - 245) / 190, 0, 1) * np.pi)
        spec = np.fft.rfft(
            window[None, :] * (y - gaussian_filter1d(y, 8.0, axis=1)), axis=1
        ).T
        k = np.arange(12, 191)
        obs = spec[k]
        # fit separate amplitude and phase per component and Fourier mode, early only
        for roles in [(0, 1, 2), (0, 1), (0, 2), (1, 2), (0, 1, 3)]:
            x = np.c_[vel, np.full(len(vel), 18.0)][:, roles]
            m = np.exp((-2j * np.pi / (dy * w.size)) * k[:, None, None] * x[None, :, :])
            amp = np.linalg.pinv(m[:, train]) @ obs[:, train, None]
            fit = (m @ amp)[:, :, 0]
            q = np.sum(abs(obs - fit) ** 2, axis=0)
            lab = "".join("ABCF"[j] for j in roles)
            print(
                mode,
                lab,
                train.sum(),
                test.sum(),
                round(float(q[test].sum() / (abs(obs[:, test]) ** 2).sum()), 4),
                np.round(q[test], 1),
            )
            for j in np.flatnonzero(test):
                r.append(
                    (
                        mode,
                        lab,
                        d.tid[j],
                        d.t[j],
                        d.eligible[j],
                        q[j],
                        float((abs(obs[:, j]) ** 2).sum()),
                    )
                )
    table = pd.DataFrame(
        r, columns=["mode", "model", "transit", "t", "eligible", "sse", "power"]
    )
    if save:
        table.to_csv(save / "fourier_residuals.csv", index=False)

    for mode in table["mode"].unique():
        z = table[table["mode"] == mode].pivot(
            index="transit", columns="model", values="sse"
        )
        if not z.drop(columns="ABC").gt(z.ABC, axis="index").values.all():
            raise ValueError("Late prediction ranking changed")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--cache",
        type=Path,
        required=True,
        help="Local directory with the ESO FEROS FITS and target.csv from the archive step",
    )
    parser.add_argument(
        "--tables",
        type=Path,
        default=HERE,
        help="Folder with earlyResult.csv and lateResult.csv",
    )
    parser.add_argument(
        "--save", type=Path, help="Optional new folder for output tables and profiles"
    )
    parser.add_argument(
        "--feros-only",
        action="store_true",
        help="Run the independent optical mask analysis only",
    )
    args = parser.parse_args()
    if args.save:
        args.save.mkdir(exist_ok=False)
    w, y, _ = feros(args.cache / FEROS)
    wg, h, m = split(w, y, 49, 2)
    print("FEROS principal nonzero autocorrelation lags and heights", acf(h * m)[0])
    z = profile(w, y, s=35)
    if args.save:
        np.savez(args.save / "feros_profiles.npz", air=air, vel=vel, profile=z)
    print(
        "Optical mask. Two and three Gaussian features. Costs are half the squared error."
    )
    gaussian_test(w, y, z, args.save)
    print("Two and three rotationally broadened Gaussian features.")
    rotation_test(w, y, z, args.save)
    if not args.feros_only:
        print(
            "Gaia mode, tracks, counts early/late, residual power fraction, residuals by transit"
        )
        project(args.cache, args.tables, args.save)


if __name__ == "__main__":
    main()

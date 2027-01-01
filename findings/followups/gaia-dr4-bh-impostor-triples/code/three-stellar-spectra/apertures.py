"""Three calcium lines, no reference spectrum.

Project two moving profiles out before measuring the third. The short speeds
use a common one-solar-mass approximation at the eclipse period. Systemic
velocity and slow radial motion use only the published single-line orbit.
Use --spectra to point at the files downloaded by replay.py.
"""

import argparse, csv, gzip, hashlib, io
from pathlib import Path
from types import SimpleNamespace as NS
import numpy as np
from scipy.optimize import brentq

CO = Path(__file__).resolve().parent

ID = {
    "445": ("505476629519002112", "445479192"),
    "368": ("536205054631910784", "368334842"),
    "HD": ("2029399505107197952", "244286141"),
}
C = 299792.458  # km/s
GM_SUN = 1.3271244e11  # km^3 / s^2, solar nominal mass parameter
W = 846.0 + np.arange(961) * 0.025
CALCIUM = np.array([850.035, 854.444, 866.452])
V = C * np.log(W[None, :] / CALCIUM[:, None])


def getrow(file, sid):
    with open(CO / file) as f:
        return next(r for r in csv.DictReader(f) if r["sid"] == sid)


def read(k, DL, verbose=False):
    sid, tic = ID[k]
    meta = getrow("manifest.csv", sid)
    raw = gzip.decompress((DL / (sid + ".csv.gz")).read_bytes())
    sha = hashlib.sha256(raw).hexdigest()
    assert sha == meta["sha256"]
    rows = sorted(
        csv.DictReader(io.StringIO(raw.decode())), key=lambda r: float(r["obs_time_rv"])
    )
    assert len(rows) == int(meta["n"]) and set(r["source_id"] for r in rows) == {sid}
    assert len(set(r["transit_id"] for r in rows)) == len(rows)
    t = np.array([float(r["obs_time_rv"]) for r in rows])
    assert np.all(np.diff(t) > 0)
    g = np.r_[0, np.cumsum(np.diff(t) > 1)]
    early = g < (g[-1] + 2) // 2
    f, e = (
        np.array(
            [
                np.fromstring(r[col].strip("[]()").replace("null", "nan"), sep=",")
                for r in rows
            ]
        )
        for col in ["flux", "flux_error"]
    )
    assert f.shape == e.shape == (len(rows), 961)
    valid = np.isfinite(f) & np.isfinite(e) & (e > 0)
    qual = np.array(
        [
            r["is_contaminated"].lower() == "false"
            and float(r["deblended_ccds"]) == 0
            and float(r["combined_ccds"]) >= 1
            for r in rows
        ]
    )
    keep = qual & (valid.sum(axis=1) > 780)
    if verbose:
        print(
            k,
            sid,
            sha,
            "Solution",
            np.unique([r["solution_id"] for r in rows]),
            "transits",
            len(t),
            "quality cuts",
            sum(~qual),
            "fewer good pixels only",
            sum(qual & ~keep),
            "kept",
            sum(keep),
            "chronology",
            sum(keep & early),
            sum(keep & ~early),
            "all visits",
            g[-1] + 1,
            "usable",
            len(np.unique(g[keep])),
        )
        for field in (
            "is_contaminated",
            "deblended_ccds",
            "combined_ccds",
            "normalisation_method",
        ):
            a, b = np.unique([r[field] for r in rows], return_counts=True)
            print(field, list(zip(a.tolist(), b.tolist())))
    f, e, t, g, early, valid = (a[keep] for a in [f, e, t, g, early, valid])
    g = np.unique(g, return_inverse=True)[1]
    sigma = np.nanmedian(np.where(valid, e, np.nan), axis=1)
    w = 1.0 / sigma**2
    w = np.clip(w, *np.median(w) * np.array([0.25, 2.50]))
    out = NS(
        tid=np.array([int(a["transit_id"]) for a in rows])[keep],
        k=k,
        t=t,
        f=f,
        e=e,
        y=1 - f,
        g=g,
        sigma=sigma,
        w=w,
        early=early,
        valid=valid,
    )
    p = getrow("orbits.csv", sid)
    assert p["tic"] == tic

    def val(c):
        return float(p[c])

    # Compute in radians with a scalar bracketed root, independent of Newton solvers in CO.
    ecc = val("eccentricity")
    mean = (t - 2739.375 - val("t_periastron")) * 2 * np.pi / val("period")
    E = np.array(
        [
            brentq(lambda z: z - ecc * np.sin(z) - m, m - 1.0, m + 1.0, xtol=1e-13)
            for m in mean
        ]
    )
    assert np.allclose(E - ecc * np.sin(E), mean, rtol=0, atol=2e-10)
    om = np.deg2rad(val("arg_periastron"))
    h = (
        (1 - ecc**2) * np.cos(E) * np.cos(om)
        - np.sqrt(1 - ecc**2) * np.sin(E) * np.sin(om)
    ) / (1 - ecc * np.cos(E))
    u = val("K") * h
    a = (
        2
        * np.pi
        * (
            (t - val("reference_time")) * val("frequency")
            - val("derived_primary_ecl_phase")
        )
    )
    x = np.sin(a)
    c = np.cos(a)
    period = 1.0 / val("frequency")
    K = (2 * np.pi * GM_SUN / (4 * period * 86400)) ** (1 / 3)
    out.h, out.u, out.x, out.c, out.a = h, u, x, c, a
    out.v = np.array([u, -0.5 * u + K * x, -0.5 * u - K * x])
    out.K, out.KA, out.gamma, out.period = K, val("K"), val("s"), period
    out.vel = V - out.gamma
    out.groups = np.unique(g)
    out.sub = [np.where(g == j)[0] for j in out.groups]
    return out


from scipy.interpolate import BSpline
from scipy.linalg import svd, eigh


class Region:
    def __init__(self, d, lin, rows=None, cut=410):
        self.lin = lin
        self.rows = np.where(rows)[0] if rows is not None else np.arange(len(d.t))
        self.ix = np.where(np.abs(d.vel[lin]) <= cut)[0]
        self.x = d.vel[lin, self.ix]
        self.pix = W[self.ix]
        self.v = d.v[:, self.rows]
        self.n, self.m = self.v.shape[1], len(self.ix)
        self.w = np.sqrt(d.w[self.rows])
        self.weights = np.repeat(self.w, self.m)
        self.h = d.h[self.rows]
        self.sin, self.cos = d.x[self.rows], d.c[self.rows]
        self.group = np.repeat(d.g[self.rows], self.m)
        self.groups = np.unique(self.group)
        self.d = d
        # The complete candidate windows have no missing normalized flux or uncertainty.
        assert np.all(d.valid[np.ix_(self.rows, self.ix)])
        self.P = np.linalg.qr(np.vander(self.x / 410, 3))[0]
        self.P = np.eye(self.m) - self.P @ self.P.T

    def residual(self, A):
        z = A.reshape(self.n, self.m, -1)
        return (self.P @ z).reshape(self.n * self.m, -1)

    def design(self, j, mesh=14, profile="linear", extrav=None):
        # Uniform cubic splines defined in each nuisance star's rest frame.
        cs = [np.ones(self.n)]
        if profile != "constant":
            cs.extend([self.h, self.sin])
        if profile in ("cos", "second"):
            cs.append(self.cos)
        if profile == "second":
            cs.extend([self.h**2, self.sin**2, self.h * self.sin])
        X = []
        for k in range(3):
            if k == j:
                continue
            shift = self.v[k] if extrav is None else extrav[k]
            z = (self.x[None, :] - shift[:, None]).ravel()
            knots = mesh * np.arange(
                np.floor(z.min() / mesh) - 4, np.ceil(z.max() / mesh) + 5
            )
            b = BSpline.design_matrix(z, knots, 3).toarray()
            b = self.residual(b)
            for c in cs:
                X.append(b * np.repeat(c * self.w, self.m)[:, None])
        return np.hstack(X)

    def core(self, j, delta=0, half=36):
        delta = np.atleast_1d(delta)
        center = self.v[j, :, None, None] + delta[None, None, :]
        lo = self.x + C * np.log1p(-0.0125 / self.pix)
        hi = self.x + C * np.log1p(0.0125 / self.pix)
        covered = np.minimum(hi[None, :, None], center + half) - np.maximum(
            lo[None, :, None], center - half
        )
        return (np.maximum(covered, 0) / (hi - lo)[None, :, None]).reshape(
            -1, len(delta)
        )

    def y(self):
        return self.d.y[np.ix_(self.rows, self.ix)].ravel()


def orthonormal(X, tol):
    U, s, V = svd(
        X,
        full_matrices=False,
        check_finite=False,
        overwrite_a=True,
        lapack_driver="gesdd",
    )
    take = s > (tol * s[0])
    return U[:, take], float((s[take][-1] / s[0]))


def approx_inverse(B, b, tol=1e-8):
    # The matrix can be singular when a spline is supported only in the omitted visit.
    s, U = eigh(B, check_finite=False, overwrite_a=True)
    robust = s > tol
    U = U[:, robust]
    return U @ ((U.T @ b) / s[robust, None]), int(np.sum(~robust))


def operator(
    r,
    j,
    mesh=14,
    profile="linear",
    tol=1e-7,
    half=36,
    delta=0,
    delete=True,
    extra=False,
    check=False,
    extrav=None,
):
    """Return all full-sample and omitted-visit linear contrasts for one line.
    We implement the residual-maker identity R_minus = R - R[:,g] R[g,g]^+ R[g,:].
    For unscaled data y, fitted aperture amplitude = y.T @ w / q.T @ w.
    """
    X = r.design(j, mesh, profile, extrav)
    U, c = orthonormal(X.copy() if check else X, tol)
    q = r.core(j, delta, half)
    qwt = r.residual(q) * r.weights[:, None]
    u = qwt - U @ (U.T @ qwt)
    raw = np.sum(qwt**2, axis=0)
    # Columns arranged as all offsets, then repetitions for omitted groups.
    extra_info = dict(shape=list(X.shape), rank=U.shape[1], minrel=c)
    if delete:
        corr = []
        zero = []
        bad = []
        for g in r.groups:
            use = r.group == g
            Ug = U[use]
            Rgg = np.eye(use.sum()) - Ug @ Ug.T
            z, rankloss = approx_inverse(Rgg, u[use])
            corr.append(Ug.T @ z)
            zero.append(rankloss)
            bad.append(float(np.max(np.abs(u[use] + Ug @ corr[-1] - z))))
        rm = u[:, None, :] + (U @ np.hstack(corr)).reshape(len(u), len(corr), -1)
        for i, g in enumerate(r.groups):
            rm[r.group == g, i, :] = 0.0
        columns = np.concatenate([u[:, None, :], rm], axis=1)
        extra_info.update(block_loss=max(zero), block_res=max(bad))
    else:
        columns = u[:, None, :]
    shapes = columns.shape
    wt = r.residual(columns.reshape(len(q), -1)) * r.weights[:, None]
    wt = wt.reshape(shapes)
    denom = np.einsum("nd,ngd->gd", q, wt)
    info = denom[0] / raw
    extra_info.update(info=info.tolist(), effective=denom[0].tolist())
    if check:
        # Exact synthetic profile/absence checks include all line and continuum nuisance columns.
        rng = np.random.default_rng(27010143)
        cont = np.tile(np.linspace(-1, 1, r.m), r.n)
        synth = (
            X @ rng.standard_normal(X.shape[1]) / r.weights + 0.1 + cont + 0.1 * cont**2
        )
        test0 = np.einsum("n,ngd->gd", synth, wt) / denom
        test1 = np.einsum("n,ngd->gd", synth + 0.23 * q[:, 0], wt) / denom
        extra_info.update(
            artificial_absent=float(abs(test0).max()),
            artificial_present_error=float(abs(test1 - 0.23).max()),
        )
        assert abs(test0).max() < 2e-5 and abs(test1 - 0.23).max() < 2e-5
    assert np.all(denom > 1e-7), ("no information", j, mesh, profile, denom.min())
    return wt, denom, extra_info


def jack(a):
    reps = a[..., 1:]
    return np.sqrt(reps.shape[-1] - 1) * np.std(reps, axis=-1)


class Measurement:
    def __init__(self, d, rows=None, **kwargs):
        self.d = d
        self.r = [Region(d, l, rows) for l in range(3)]
        self.kwargs = kwargs
        self.w = []
        self.denom = []
        self.info = []
        for r in self.r:
            w = []
            den = []
            inf = []
            for j in range(3):
                w1, d1, i = operator(r, j, **kwargs)
                assert w1.shape[-1] == 1
                w.append(w1[:, :, 0].T)
                den.append(d1[:, 0])
                inf.append(i)
            self.w.append(np.array(w))
            self.denom.append(np.array(den))
            self.info.append(inf)
        self.total = np.sum(self.denom, axis=0)
        self.matrix = np.concatenate(self.w, axis=2) / self.total[:, :, None]
        self.ix = np.hstack([r.ix for r in self.r])
        self.join = lambda a: np.hstack([a[:, r.ix].ravel() for r in self.r])
        self.to_ix = np.concatenate(
            [
                np.arange(len(self.ix) * len(self.r[0].rows))
                .reshape(len(self.r[0].rows), -1)[:, i0:i1]
                .ravel()
                for i0, i1 in zip(
                    np.cumsum([0] + [r.m for r in self.r])[:-1],
                    np.cumsum([r.m for r in self.r]),
                )
            ]
        )
        # Matrix for a stacked array where the last two dimensions are [time, combined pixels].
        self.raw_matrix = self.matrix[:, :, np.argsort(self.to_ix)]

    def apply(self, z):
        a = np.asarray(z)
        assert a.shape[-2:] == (len(self.r[0].rows), len(self.ix))
        b = a.reshape(-1, self.raw_matrix.shape[-1])
        out = b @ self.raw_matrix.reshape(-1, b.shape[-1]).T
        return out.reshape(a.shape[:-2] + self.raw_matrix.shape[:-1])

    def describe(self):
        line_sums = np.array([mat @ r.y() for mat, r in zip(self.w, self.r)])
        allfits = line_sums.sum(axis=0) / self.total
        raw = self.apply(self.d.y[np.ix_(self.r[0].rows, self.ix)])
        assert np.allclose(raw, allfits, atol=2e-9, rtol=0)
        line_fits = line_sums / np.array(self.denom)
        z = dict(
            depth=allfits[:, 0].tolist(),
            per_line=line_fits[:, :, 0].T.tolist(),
            sensitivity=self.total[:, 0].tolist(),
        )
        if allfits.shape[-1] > 1:
            se = jack(allfits)
            z.update(
                jk=se.tolist(),
                ratio=(allfits[:, 0] / se).tolist(),
                leave_range=np.array(
                    [allfits[:, 1:].min(1), allfits[:, 1:].max(1)]
                ).T.tolist(),
                per_line_ratio=(line_fits[:, :, 0] / jack(line_fits)).T.tolist(),
                leave=allfits[:, 1:].tolist(),
            )
        return z


def sky_checks(d):
    """Apply conservative cuts to the RVS slitless spectra using Gaia scan angles."""
    import pandas as pd

    pos = pd.read_csv(CO / "linked_positions.csv")
    f = pos[pos.strict == 0].set_index("tid").reindex(d.tid)
    angle = np.radians(f.angle.to_numpy())
    assert np.nanmax(abs((d.t - f.t.to_numpy()) * 86400.0 - 58.0)) < 15.0
    # Gaia DR4 positions and proper motions at J2017.5. Parallaxes omitted
    # here affect the projected distances by less than 0.003 arcsec.
    a, b, u, v = 300.9385323531872, 29.343309672471623, 10.29565655, 1.75390148

    def project(ra, dec, pmra, pmdec):
        dt = (d.t - 2739.375) / 365250.0
        x = (ra - a) * 3600.0 * np.cos(np.radians(b)) + (pmra - u) * dt
        y = (dec - b) * 3600.0 + (pmdec - v) * dt
        return abs(x * np.sin(angle) + y * np.cos(angle)), abs(
            -x * np.cos(angle) + y * np.sin(angle)
        )

    al, ac = project(300.9398948097778, 29.344428726356195, -3.33956067, -6.07575938)
    _, ac2 = project(300.93976722929085, 29.3435750723492, -4.00936313, -5.01985144)
    delta = C * np.log(CALCIUM[:, None] / CALCIUM[None, :])
    for width in [2.0, 3.0, 4.0]:
        sel = ac < width
        # Both field orientations and every pair of triplet wavelengths.
        # Minimum over 130 to 160 km/s per arcsecond, before an extra
        # 300 km/s allowance for velocity and calibration uncertainty.
        offset = abs(delta)[None, :, :]
        lo = 130.0 * al[sel, None, None]
        hi = 160.0 * al[sel, None, None]
        gap = np.maximum(0.0, np.maximum(lo - offset, offset - hi)).min()
        print(
            "ac below",
            width,
            "n",
            sum(sel),
            "min along",
            round(al[sel].min(), 3),
            "min gap after allowance",
            round(gap - 300.0, 1),
        )
    for label, mask in [
        ("with scan", np.isfinite(ac)),
        ("red 2", ac >= 2.0),
        ("red 3", ac >= 3.0),
        ("red 4", ac >= 4.0),
        ("both 2", np.minimum(ac, ac2) >= 2.0),
        ("both 3", np.minimum(ac, ac2) >= 3.0),
        ("later", ~d.early),
    ]:
        a1 = Measurement(d, rows=mask, check=True).describe()
        print(
            label,
            "spectra",
            sum(mask),
            "groups",
            len(np.unique(d.g[mask])),
            "ratios",
            np.round(a1["ratio"], 2),
            "depth",
            np.round(a1["depth"], 4),
        )


def red_spectrum(folder):
    """Inspect the other star's own observations. Input raw Gaia DR4 CSV or CSV.GZ."""
    import pandas as pd

    red = "2029399505107196928"

    def frame(name, digest):
        p = folder / (name + ".csv.gz")
        data = (
            gzip.decompress(p.read_bytes())
            if p.is_file()
            else (folder / (name + ".csv")).read_bytes()
        )
        if hashlib.sha256(data).hexdigest() != digest:
            raise ValueError("Check file order and Gaia version in " + name)
        tb = pd.read_csv(io.BytesIO(data), dtype={"source_id": str})
        assert set(tb.source_id) == {red}
        return tb

    p = frame(
        "EPOCH_PHOTOMETRY",
        "07442f4c18e979fd83f62b836df572a062c0e499b842779abb704e1e64ce455e",
    )
    p = p[(p.g_n_obs >= 3) & (p.g_flux > 0) & np.isfinite(p.g_obs_time)]
    row = getrow("orbits.csv", ID["HD"][0])
    clock = (p.g_obs_time - float(row["reference_time"])) * float(
        row["frequency"]
    ) - float(row["derived_primary_ecl_phase"])
    inside = abs(2.0 * clock - np.rint(2.0 * clock)) < 0.08
    print(
        "G samples",
        len(p),
        "inside",
        sum(inside),
        "median ratio",
        np.median(p.g_flux[inside]) / np.median(p.g_flux[~inside]),
    )
    r = frame(
        "EPOCH_SPECTRUM_RVS",
        "8b2aacba95987e53c244e2d11b168ee86dc1910f8b7803a7920eebfe30b3fe39",
    )
    r = r.sort_values("obs_time_rv")
    y, e = [
        np.array([np.fromstring(t.strip("()"), sep=",") for t in r[key]])
        for key in ["flux", "flux_error"]
    ]
    mask = np.isfinite(y + e) & (e > 0)
    quality = (
        (~r.is_contaminated.to_numpy())
        & (r.deblended_ccds.to_numpy() == 0)
        & (mask.sum(axis=1) > 780)
    )
    med = np.nanmedian(np.where(mask, e, np.nan), axis=1)
    t = r.obs_time_rv.to_numpy()
    groups = np.cumsum(np.r_[False, np.diff(t) > 1.0])
    # Diagnostic only. The published radial velocity has its validity flag off.
    test = np.arange(-510.0, 511.0, 2.0)
    v = np.nan_to_num(1.0 - y)
    signal = np.zeros((len(y), len(test), 3))
    for j, x in enumerate(V):
        pos = abs(x) < 600.0
        xx = x[pos]
        template = np.exp(-0.5 * ((xx[:, None] - test[None, :]) / 24.0) ** 2)
        X = np.stack([np.ones(len(xx)), xx / 600.0, (xx / 600.0) ** 2], axis=1)
        for i in range(len(y)):
            valid = mask[i, pos]
            if sum(valid) < len(xx) * 0.8:
                continue
            base = (
                template[valid]
                - X[valid] @ np.linalg.lstsq(X[valid], template[valid], rcond=None)[0]
            )
            signal[i, :, j] = v[i, pos][valid] @ base / med[i] ** 2
    for name, m in [
        ("clean", quality),
        ("all", np.isfinite(med)),
        ("deblended", ~quality & np.isfinite(med)),
    ]:
        s = signal[m].sum(axis=0)
        peak = lambda x: test[np.argmax(x)]
        omitted = [
            peak(signal[m & (groups != k)].sum(axis=(0, 2)))
            for k in np.unique(groups[m])
        ]
        print(
            name,
            sum(m),
            "peak",
            peak(s.sum(1)),
            "individual lines",
            [float(peak(x)) for x in s.T],
            "leave-one",
            min(omitted),
            max(omitted),
        )


# CYCLE diagnostics
import pandas as pd
from scipy.signal import find_peaks

IDS = ["505476629519002112", "536205054631910784", "2029399505107197952"]
CA = np.array([850.035, 854.444, 866.452])
N = 1024
M = 16


class Sample:
    def __init__(self, index, folder):
        self.sid = sid = IDS[index]
        raw = gzip.decompress((folder / (sid + ".csv.gz")).read_bytes())
        assert hashlib.sha256(raw).hexdigest() == getrow("manifest.csv", sid)["sha256"]
        a = pd.read_csv(
            CO / "orbits.csv",
            dtype={"sid": str},
            usecols=[
                "sid",
                "period",
                "t_periastron",
                "arg_periastron",
                "K",
                "s",
                "eccentricity",
            ],
        )
        src = a[a.sid == sid].iloc[0]
        r = pd.read_csv(folder / (sid + ".csv.gz"), dtype={"source_id": str})
        assert set(r.source_id) == {sid} and r.transit_id.is_unique
        r = r.sort_values("obs_time_rv")
        wave = 846.0 + 0.025 * np.arange(961)
        r["grp"] = (r.obs_time_rv.diff() > 1.0).cumsum()
        y, e = [
            np.array(
                [
                    np.fromstring(t.strip("()").replace("null", "nan"), sep=",")
                    for t in r[key]
                ]
            )
            for key in ["flux", "flux_error"]
        ]
        valid = np.isfinite(y + e) & (e > 0)
        ok = (
            (r.combined_ccds.to_numpy() > 0)
            & (r.deblended_ccds.to_numpy() == 0)
            & (~r.is_contaminated.to_numpy())
            & (valid.sum(axis=1) > 780)
        )
        self.mask = valid[ok]
        self.z = 1.0 - y[ok]
        self.sigma = np.nanmedian(np.where(self.mask, e[ok], np.nan), axis=1)
        self.w = np.clip(
            self.sigma**-2, *np.median(self.sigma**-2) * np.array([0.25, 2.50])
        )
        self.group = r.grp.values[ok]
        self.early = self.group < (r.grp.max() + 2) // 2
        self.t = t = r.obs_time_rv.values[ok]
        self.tc = (max(t) + min(t)) / 2
        self.vel = 299792.458 * np.log(wave[None, :] / CA[:, None]) - float(src.s)
        e = src.eccentricity
        w = np.radians(src.arg_periastron)
        m = (t - 2739.375 - src.t_periastron) * (2 * np.pi / src.period)
        E = np.array(
            [brentq(lambda q: q - e * np.sin(q) - b, b - 1.0, b + 1.0) for b in m]
        )
        self.u = src.K * (
            (np.cos(E) - e) * np.cos(w) - np.sqrt(1.0 - e**2) * np.sin(E) * np.sin(w)
        ) / (1.0 - e * np.cos(E)) + src.K * e * np.cos(w)
        self.chunks = []
        for i, t0 in enumerate(t):
            z = []
            for vel in self.vel:
                m = (abs(vel) < 400.0) & self.mask[i]
                v = vel[m]
                x = v - self.u[i]
                # Remove the local continuum plus primary-velocity-centered shapes and their derivatives.
                X = [np.ones(len(v)), v / 400.0, (v / 400.0) ** 2]
                for width in [16.0, 42.0, 90.0]:
                    k = np.exp(-0.5 * (x / width) ** 2)
                    X.extend([k, k * x / width])
                A = np.linalg.qr(np.array(X).T)[0]
                z.append((v + 0.5 * self.u[i], A, self.z[i, m]))
            self.chunks.append(z)

    def bank(self):
        self.templates = {}
        self.squares = {}
        for k in [90.0, 120.0, 150.0]:
            s = np.sin(np.arange(N) * np.pi / N) * k
            temp = []
            for i, parts in enumerate(self.chunks):
                cols = []
                for v, A, y in parts:
                    phi = np.exp(-0.5 * ((v[:, None] - s) / 24.0) ** 2) + np.exp(
                        -0.5 * ((v[:, None] + s) / 24.0) ** 2
                    )
                    phi -= phi.mean(1)[:, None]
                    phi -= A @ (A.T @ phi)
                    cols.append(phi)
                temp.append(np.concatenate(cols, axis=0))
            self.templates[k] = temp
            self.squares[k] = (
                np.array([np.sum(v * v, axis=0) for v in temp]) * self.w[:, None]
            )

    def waveform(self, f=None, phase=None, amp=0.1, mode="pair", rng=None, noise=None):
        result = []
        for i, parts in enumerate(self.chunks):
            if f is None:
                row = np.concatenate([y for v, A, y in parts])
            else:
                s = 120 * np.sin(2 * np.pi * ((self.t[i] - self.tc) * f + phase))
                v = np.concatenate([v for v, A, y in parts])
                pair = np.exp(-0.5 * ((v - s) / 24.0) ** 2)
                if mode == "pair":
                    pair += np.exp(-0.5 * ((v + s) / 24.0) ** 2)
                row = amp * pair
                if noise is not None:
                    row += noise[i]
            result.append(row)
        return result

    def objects(self, index, nt):
        g = np.random.default_rng(20270101 + index)
        plans = []
        waves = []
        for name, keep in [
            ("observed", self.t > 0.0),
            ("early", self.early),
            ("late", ~self.early),
        ]:
            waves.append(self.waveform())
            plans.append(dict(name=name, keep=keep))
        for j in range(nt):
            f = g.uniform(0.2, 1.98)
            phase = g.uniform(0.0, 0.5)
            noise = [
                g.normal(0.0, self.sigma[i], sum(len(v) for v, A, y in parts))
                for i, parts in enumerate(self.chunks)
            ]
            for amp in [0.0, 0.03, 0.06, 0.10, 0.15, 0.20]:
                for mode in (["pair", "single"] if amp > 0.0 else ["null"]):
                    plans.append(
                        dict(
                            name=mode,
                            trial=j,
                            amp=amp,
                            f=f,
                            phase=phase,
                            keep=self.t > 0.0,
                        )
                    )
                    waves.append(self.waveform(f, phase, amp, mode, g, noise))
        outs = {}
        for k, temp in self.templates.items():
            outs[k] = (
                np.array(
                    [
                        np.stack([v[i] for v in waves]) @ bank
                        for i, bank in enumerate(temp)
                    ]
                )
                * self.w[:, None, None]
            )
        return plans, outs

    def scan(self, index, nt):
        plans, B = self.objects(index, nt)
        span = np.ptp(self.t)
        df = 1.0 / (24.0 * span)
        grid = np.linspace(1 / 6.0, 2.0, int(np.ceil((2.0 - 1.0 / 6.0) / df)) + 1)
        results = np.full((len(plans), len(grid)), -np.inf)
        winner = np.zeros((len(plans), len(grid), 2))
        for k in B:
            for count, plan in enumerate(plans):
                m = plan["keep"]
                T = self.t[m] - self.tc
                num = B[k][m, count]
                den = self.squares[k][m]
                for start in range(0, len(grid), 8192):
                    sec = slice(start, start + 8192)
                    a = grid[sec] * 2 * N
                    top = np.zeros((len(a), M))
                    low = np.zeros_like(top)
                    off = np.arange(M) * (N // M)
                    for t, x, y in zip(T, num, den):
                        ix = (np.rint(a * t).astype(np.int32)[:, None] + off) & (N - 1)
                        top += x[ix]
                        low += y[ix]
                    vals = top / np.sqrt(np.maximum(low, 1.0e-10))
                    jp = np.argmax(vals, axis=1)
                    best = vals[np.arange(len(jp)), jp]
                    u = best > results[count, sec]
                    results[count, sec][u] = best[u]
                    winner[count, sec, 0][u] = k
                    winner[count, sec, 1][u] = jp[u] * 0.5 / M
        # The external reference clock only enters the report after maximization over all periods.
        src = (
            pd.read_csv(CO / "orbits.csv", dtype={"sid": str})
            .query("sid==@self.sid")
            .iloc[0]
        )
        compare = []
        for i, config in enumerate(plans):
            f = config.get("f", src.frequency)
            phi = config.get(
                "phase",
                (
                    (self.tc - src.reference_time) * src.frequency
                    - src.derived_primary_ecl_phase
                )
                % 0.5,
            )
            m = config["keep"]
            baseline = np.ptp(self.t[m])
            y = results[i]
            win = np.argmax(y)
            besttrue = np.argmax(
                np.where(abs((grid - f) * baseline) <= 0.25, y, -np.inf)
            )
            bestalias = np.argmax(
                np.where(abs((grid - f) * baseline) >= 1.0, y, -np.inf)
            )
            rank = find_peaks(y, distance=max(1, int(0.5 / (df * baseline))))[0]
            wrong = np.sum(
                (y[rank] > y[besttrue]) & (abs(grid[rank] - f) * baseline > 0.25)
            )
            dp = lambda v: abs((v - phi + 0.25) % 0.5 - 0.25)
            keep = (
                abs(grid[win] - f) * baseline <= 0.25 and dp(winner[i, win, 1]) <= 0.06
            )
            compare.append(
                dict(
                    sid=self.sid,
                    n=sum(m),
                    epoch=self.tc,
                    baseline=baseline,
                    case=config["name"],
                    trial=config.get("trial", -1),
                    amp=config.get("amp", np.nan),
                    bins=len(grid),
                    f0=f,
                    phi0=phi,
                    frec=grid[win],
                    period=1.0 / grid[win],
                    error=(grid[win] - f) * baseline,
                    scale=winner[i, win, 0],
                    phase=winner[i, win, 1],
                    shift=dp(winner[i, win, 1]),
                    maxscore=y[win],
                    atscore=y[besttrue],
                    atshift=dp(winner[i, besttrue, 1]),
                    alias_score=y[bestalias],
                    alias=1.0 / grid[bestalias],
                    better=int(wrong),
                    passed=keep,
                )
            )

        return pd.DataFrame(compare)


SPEEDS = np.array([60.0, 90.0, 120.0, 150.0])


def supplementary(t):
    # Gaia DR4 supplementary SB1 536205054631910784. Positive = receding.
    P = 1502.6700042443922
    e = 0.5232547607757859
    tp = 2367.082196120516
    w = np.radians(110.21750358909074)
    phase = (t - tp) * (2 * np.pi / P)
    E = phase.copy()
    for _ in range(10):
        E -= (E - e * np.sin(E) - phase) / (1.0 - e * np.cos(E))
    x = (np.cos(E) - e) * np.cos(w) - np.sqrt(1.0 - e**2) * np.sin(E) * np.sin(w)
    dv = 21.47453668671821 * (x / (1.0 - e * np.cos(E)) + e * np.cos(w))
    g = -41.336148731115046
    return g + dv, g - 0.5 * dv


def profiles(t, data, keep, sigma, a, centre, gamma):
    # Independent quadratic continua per region and exposure.
    def line(v):
        return 0.25 * np.exp(-0.5 * (v / 20.0) ** 2) + 0.75 / (1.0 + (v / 62.0) ** 2)

    wax = 846.0 + np.arange(961) * 0.025
    shift = np.sin(np.arange(N) * np.pi / N)[:, None, None] * SPEEDS[None, :, None]
    table = np.empty((len(t), N, len(SPEEDS), 3, 3))
    slow = np.empty((len(t), 3, 2))
    for j, lab in enumerate([850.035, 854.444, 866.452]):
        v = 299792.458 * np.log(wax / lab)
        mask = keep & (abs(v - gamma) < 280.0)
        v = v[mask]
        D = np.polynomial.legendre.legvander((v - gamma) / 280.0, 2)
        Q = np.eye(len(v)) - D @ np.linalg.pinv(D)
        A = (line(v - a[:, None]) @ Q) / sigma[:, None]
        Y = (data[:, mask] @ Q) / sigma[:, None]
        slow[:, j, 0] = np.sum(A * Y, axis=1)
        slow[:, j, 1] = np.sum(A * A, axis=1)
        for i in range(len(t)):
            u = v - centre[i]
            p = (line(u + shift) + line(u - shift)) @ Q / sigma[i]
            table[i, :, :, j, 0] = p @ Y[i]
            table[i, :, :, j, 1] = np.sum(p * p, axis=-1)
            table[i, :, :, j, 2] = p @ A[i]
    return table, slow


def score(table, slow):
    # Project out one constant A depth per line across all selected transits.
    # Fit an additional shared, nonnegative depth for the two moving spectra.
    k = slow.sum(axis=0)
    pA = table[..., 2] / k[:, 1]
    num = table[..., 0] - pA * k[:, 0]
    den = table[..., 1] - pA * table[..., 2]
    return np.maximum(num, 0.0) ** 2 / np.maximum(den, 1.0e-8)


def profile_search(t, table, slow, split):
    tc = 0.5 * (t.min() + t.max())
    nf = int(np.ceil((2.0 - 1.0 / 6.0) * 24 * np.ptp(t))) + 1
    grid = np.linspace(1 / 6.0, 2.0, nf)
    labels = ["all", "Ca850", "Ca854", "Ca866", "early", "late"]
    out = np.empty((len(labels), nf, 3))
    for start in range(0, nf, 256):
        sl = slice(start, start + 256)
        f = grid[sl]
        early = np.zeros((len(f), M, 4, 3, 3))
        late = np.zeros_like(early)
        off = np.arange(M) * (N // M)
        for i, dt in enumerate(t - tc):
            ix = (np.rint(dt * 2 * N * f).astype(int)[:, None] + off) % N
            acc = early if i < split else late
            acc += table[i, ix]
        x = score(early + late, slow)
        for j, v in enumerate(
            [
                x.sum(axis=-1),
                x[..., 0],
                x[..., 1],
                x[..., 2],
                score(early, slow[:split]).sum(axis=-1),
                score(late, slow[split:]).sum(axis=-1),
            ]
        ):
            v = v.reshape(len(f), -1)
            ix = np.argmax(v, axis=1)
            out[j, sl] = np.c_[v.max(axis=1), SPEEDS[ix % 4], (ix // 4) / (2 * M)]
    return grid, labels, out


def report(t, grid, labels, out, split, orbit):
    # Compare only after the global search.
    f0 = orbit.frequency
    tc = 0.5 * (t.min() + t.max())
    phi = (tc - orbit.reference_time) * f0 - orbit.derived_primary_ecl_phase
    rows = []
    for label, x in zip(labels, out):
        times = t[:split] if label == "early" else t[split:] if label == "late" else t
        diff = (grid - f0) * np.ptp(times)
        i = np.argmax(x[:, 0])
        j = np.argmax(np.where(abs(diff) > 1.0, x[:, 0], -1.0))
        rows.append(
            dict(
                sample=label,
                period=1.0 / grid[i],
                speed=x[i, 1],
                phase=x[i, 2],
                cycles=diff[i],
                dphase=abs((x[i, 2] - phi + 0.25) % 0.5 - 0.25),
                score=x[i, 0],
                rival=1.0 / grid[j],
                rival_score=x[j, 0],
            )
        )
    print(len(grid), "frequencies x", M, "phases x", len(SPEEDS), "speeds")
    print(pd.DataFrame(rows).to_string(index=False, float_format=lambda x: f"{x:.8f}"))


def period_trials(folder, trials):
    for j in range(3):
        case = Sample(j, folder)
        case.bank()
        results = case.scan(j, trials)
        print(results.iloc[:3].round(5).to_string(index=False), flush=True)
        if trials:
            print(
                results.iloc[3:].groupby(["case", "amp"]).passed.mean().to_string(),
                flush=True,
            )
        # Compare with the reviewer's less flexible line model, on the same grid.
        t = case.t
        split = int(sum(case.early))
        assert (len(t), split) == [(40, 22), (32, 18), (26, 13)][j]
        for supplemental in ([False, True] if j == 1 else [False]):
            orbit = (
                pd.read_csv(CO / "orbits.csv", dtype={"sid": str})
                .query("sid==@case.sid")
                .iloc[0]
            )
            print(case.sid, "supplementary" if supplemental else "primary", flush=True)
            a, centre, gamma = orbit.s + case.u, orbit.s - 0.5 * case.u, orbit.s
            if supplemental:
                a, centre = supplementary(t)
                gamma = -41.0
            p = profiles(t, case.z, case.mask.all(axis=0), case.sigma, a, centre, gamma)
            report(t, *profile_search(t, *p, split), split, orbit)
        check = read(("445", "368", "HD")[j], folder)
        np.testing.assert_array_equal(check.early, case.early)
        np.testing.assert_allclose(check.t, case.t, rtol=0, atol=1.0e-10)
        np.testing.assert_allclose(check.u, case.u, rtol=0, atol=1.0e-8)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--spectra", type=Path, default=Path("spectra"))
    parser.add_argument(
        "--field", action="store_true", help="Recompute HD 333425 after scan-angle cuts"
    )
    parser.add_argument(
        "--neighbor",
        type=Path,
        help="Directory containing the red neighbor's own two CSV files",
    )
    parser.add_argument(
        "--period-scan",
        action="store_true",
        help="Run both retrospective calcium period searches",
    )
    parser.add_argument(
        "--trials",
        type=int,
        default=0,
        help="Trials per injected signal in the first search (16 for the full check)",
    )
    opt = parser.parse_args()
    if opt.period_scan:
        return period_trials(opt.spectra, opt.trials)
    if opt.neighbor is not None:
        red_spectrum(opt.neighbor)
    if opt.field:
        sky_checks(read("HD", opt.spectra))
    if opt.neighbor is not None or opt.field:
        return
    reference = {
        "445": {
            "depth": [0.10037613478957784, 0.023473890861238068, 0.0446013175307428],
            "jk": [0.011930973811350156, 0.005770569691608431, 0.006911898832564815],
            "ratio": [8.413071420380469, 4.067863679971464, 6.452831358093312],
            "leave_range": [
                [0.09014538599474364, 0.10401199289679781],
                [0.019108277958778355, 0.024530178713449695],
                [0.04111154000485542, 0.04794575470172348],
            ],
            "per_line": [
                [0.07680814661786362, 0.10599840853444129, 0.11808898025215084],
                [0.008394675595968624, 0.030216681973616533, 0.031501712625499674],
                [0.043188140244518454, 0.05844189058121622, 0.032339367596648086],
            ],
        },
        "368": {
            "depth": [0.06057397079618754, 0.05998676730915584, 0.047220880281026244],
            "jk": [0.009314240596692298, 0.012482765141232538, 0.0068825995949080366],
            "ratio": [6.5033719246740045, 4.805567246555822, 6.860907659943161],
            "leave_range": [
                [0.055765297480903295, 0.06354503195125863],
                [0.051511377279308324, 0.06409798086117754],
                [0.04450403905720119, 0.050555138050700915],
            ],
            "per_line": [
                [0.06855678175241987, 0.035996085622176564, 0.07663532781723989],
                [0.07404776253014816, 0.05822686774821807, 0.047759422742007694],
                [0.039130367424380474, 0.03573944688801474, 0.06641876017400254],
            ],
        },
        "HD": {
            "depth": [0.09469993920787566, 0.0380675775171437, 0.035048765300435734],
            "jk": [0.009345533744640417, 0.006050533294124307, 0.006128516807226869],
            "ratio": [10.133176102668855, 6.291606981836007, 5.7189637236705515],
            "leave_range": [
                [0.08780803691352937, 0.09645759136790699],
                [0.03525166682860238, 0.039647916188189844],
                [0.031032745569057617, 0.037116051641470894],
            ],
            "per_line": [
                [0.1003705744153056, 0.09774506577374681, 0.08602309660886752],
                [0.020558242404442796, 0.05295091046190197, 0.04035858662771848],
                [0.04080504815741716, 0.03711447174450354, 0.027483593385852073],
            ],
        },
    }
    for k in ("445", "368", "HD"):
        d = read(k, opt.spectra)
        a = Measurement(d, check=True).describe()
        for name, value in reference[k].items():
            np.testing.assert_allclose(a[name], value, rtol=0, atol=0.0002)
        print(
            ID[k][1],
            "P, K",
            round(d.period, 6),
            round(d.K, 2),
            "responses",
            np.round(a["depth"], 4),
            "group error",
            np.round(a["jk"], 4),
            "ratios",
            np.round(a["ratio"], 2),
        )
    print("All nine calcium aperture measurements reproduced.")


if __name__ == "__main__":
    main()

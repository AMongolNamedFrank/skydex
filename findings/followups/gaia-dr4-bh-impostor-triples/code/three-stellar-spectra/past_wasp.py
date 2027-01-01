"""Independently replay the SuperWASP 2007 eclipse test for TIC 445479192.

The model is locked to modern events. Only --fetch accesses the network.
See the 2007 eclipse test in DYNAMIC.md for data descriptions and statistical limitations.
"""

import argparse
import csv
from functools import lru_cache
import hashlib
from itertools import combinations
import os
from pathlib import Path
import time
from urllib.request import urlopen

for variable in ["OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS"]:
    os.environ[variable] = "1"

import numpy as np
import pandas as pd
from scipy.interpolate import CubicSpline
from scipy.optimize import least_squares
from astropy.coordinates import get_body_barycentric, SkyCoord
from astropy.time import Time
from astropy.constants import c
from astropy.utils import iers
from astropy.io import fits
from astropy import units as u

iers.conf.auto_download = False
ROOT = Path(__file__).resolve().parent
TARGET = "J015820.59+580055.5"
TIME0 = 2455197.5
DAY = 86400.0
PERIOD = 1.1483156530911773
MANIFEST = "6d0f028ea4bf21f5270a09cdac2bd27487a7bb028d6705deac3e34c4f62900f6"


def verify(path, expect):
    if hashlib.sha256(path.read_bytes()).hexdigest() != expect:
        raise ValueError(f"Input checksum mismatch for {path.name}")


def inputs():
    path = ROOT / "past_inputs.csv"
    verify(path, MANIFEST)
    with path.open(newline="") as fp:
        rows = list(csv.DictReader(fp))
    for row in rows:
        if not row["star"]:
            verify(ROOT / row["file"], row["sha256"])
    return {row["star"]: row for row in rows if row["star"]}


FILES = inputs()


def acquire(directory, fetch):
    """Reuse previously verified originals or download each public FITS once."""
    if fetch:
        directory.mkdir(parents=True, exist_ok=True)
    paths = {}
    fetched = False
    for name, row in FILES.items():
        path = directory / row["file"]
        if not path.exists() and (directory / (name + ".fits")).exists():
            path = directory / (name + ".fits")
        if not path.exists():
            if not fetch:
                raise FileNotFoundError(
                    f"{path} missing. Use --fetch or supply --fits DIR."
                )
            if fetched:
                time.sleep(2.0)
            print("Reading", name, flush=True)
            with urlopen(row["url"], timeout=100) as response:
                data = response.read(int(row["bytes"]) + 1)
            if hashlib.sha256(data).hexdigest() != row["sha256"]:
                raise ValueError(
                    f"Archive content changed for {name}. Check the data release."
                )
            with path.open("xb") as fp:
                fp.write(data)
            fetched = True
        verify(path, row["sha256"])
        paths[name] = path
    return paths


def read(paths, name):
    path = paths[name]
    with fits.open(path, memmap=False) as ff:
        h = ff[0].header
        a = ff[1].data
        assert h["OBJNAME"] == "1SWASP " + name
        assert h["JD_REF"] == 2453005.5 and len(a) == h["NPTS"]
        d = pd.DataFrame(
            {z: a[z].astype(str if z == "IMAGEID" else float) for z in a.names}
        ).set_index("IMAGEID")
    assert d.index.is_unique
    return d[d.index.str.startswith("148")], h


def time_correction(d, h):
    # Check that the recorded seconds correspond to HJD(UTC) midpoints.
    coord = SkyCoord(float(h["RA_OBJ"]), float(h["DEC_OBJ"]), unit="deg")
    n = coord.cartesian.xyz.value
    stamp = pd.to_datetime(d.index.str[3:17], format="%Y%m%d%H%M%S")
    start = Time(stamp.to_numpy(), format="datetime64", scale="utc")
    sun = get_body_barycentric("sun", start)
    heliodelay = (n @ (get_body_barycentric("earth", start) - sun).xyz / c).to_value(
        u.s
    )
    hjd = Time(h["JD_REF"], d.TMID.values / DAY, format="jd", scale="utc")
    midpoint = (hjd - start).sec - heliodelay
    # TCB relative to 2010 Jan 1. Over a 30 s exposure the motion of the Sun
    # relative to the barycentre is negligible at the precision of the data.
    t = (hjd.tcb.jd1 - TIME0) + hjd.tcb.jd2 + (n @ sun.xyz / c).to_value(u.day)
    delta = (t - (h["JD_REF"] - TIME0)) * DAY - d.TMID.values
    print(
        "HJD minus heliocentric start in seconds, min median max",
        np.round(np.percentile(midpoint, [0, 50, 100]), 3),
    )
    print(
        "BJD(TCB) minus HJD(UTC) in seconds, min median max",
        np.round(np.percentile(delta, [0, 50, 100]), 3),
    )
    return t


def load(paths):
    f = pd.read_csv(ROOT / "past_forecast.csv")
    m = pd.read_csv(ROOT / "past_modern.csv")
    assert len(m) == 110 and set(m.sec) == {18, 58, 85}

    # Independent refit of the reference line using one common period and
    # separate intercepts. Cycle and unadjusted prediction are equivalent bases.
    def design(q):
        return np.column_stack((np.ones(len(q)), q.ecl, q.cyc))

    coef = np.linalg.lstsq(design(m), m.seconds, rcond=None)[0]
    line = design(f) @ coef
    print("Modern linear correction per cycle, s", round(coef[-1], 7))
    assert np.max(np.abs(f.bestline - line)) < 0.001

    d, h = read(paths, TARGET)
    d = d[d.FLAG == 32].copy()
    d["time"] = time_correction(d, h)
    d = d[d.time < -700].copy()
    d["night"] = np.rint(d.time).astype(int)
    # The control normalization includes all camera 148 frames for each star.
    # Only flag 32 and time-matched exposures contribute to field medians.
    for name in FILES:
        if name == TARGET:
            continue
        a, _ = read(paths, name)
        for label, col in [("tam", "TAMFLUX2"), ("raw", "FLUX2")]:
            d[label + name] = (a[col] / a[col].median()).where(a.FLAG == 32)
    d["norm"] = d.TAMFLUX2 / d.TAMFLUX2.median()
    d["raw"] = d.FLUX2 / d.FLUX2.median()
    d["sigma"] = d.TAMFLUX2_ERR / d.TAMFLUX2.median()
    d["err"] = np.hypot(d.sigma, 0.013)
    j = np.abs(d.time.values[:, None] - f.pred.values[None, :]).argmin(axis=1)
    for name in [
        "ecl",
        "pred",
        "three",
        "prev",
        "fixed_long",
        "no_tweak",
        "linear",
        "bestline",
        "cat0",
    ]:
        d[name] = f[name].values[j]
    d["dt"] = (d.time - d.pred) * DAY
    return d.sort_values("time")


def reduce_field(src, drop=()):
    d = src.copy()
    stars = [s for s in FILES if s != TARGET and s not in drop]
    tam = d[["tam" + s for s in stars]]
    raw = d[["raw" + s for s in stars]]
    cm = tam.median(axis=1)
    mad = tam.sub(cm, axis=0).abs().median(axis=1)
    d["field"] = d.norm / cm
    d["rawfield"] = d.raw / raw.median(axis=1)
    ok = (
        (tam.count(axis=1) >= 4)
        & cm.between(0.90, 1.10)
        & (mad < 0.055)
        & d.sigma.between(0.001, 0.08)
        & d.field.between(0.55, 1.35)
        & d.rawfield.between(0.45, 1.5)
    )
    d = d[ok]
    return d[d.groupby("night").time.transform("size") >= 6].copy()


@lru_cache(maxsize=12)
def templates(ld):
    """Normalized flux blocked by a circular occultor on a limb-darkened disk.

    Integrate the visible angle directly over annulus radius. This replaces
    the original piecewise intensity scheme and linear interpolation grid.
    """
    t = np.arange(0.0, 8101.0, 5.0)
    phi = 2 * np.pi * t / (DAY * PERIOD)
    inc = np.deg2rad(95.35)
    sep = 5.86 * np.sqrt(np.sin(phi) ** 2 + (np.cos(phi) * np.cos(inc)) ** 2)
    roots, wt = np.polynomial.legendre.leggauss(64)
    both = []
    for r1, r2 in [(1.256665, 1.220741), (1.220741, 1.256665)]:
        k, z = r2 / r1, sep / r1
        # Completely hidden inner annuli.
        h = np.clip(k - z, 0, 1)
        full = (1 - ld) * h * h + 2 * ld * (1 - (1 - h * h) ** 1.5) / 3
        # Partial arcs of outer annuli. A cosine mapping smooths both endpoints.
        a = np.minimum(abs(k - z), 1.0)[:, None]
        b = np.minimum(k + z, 1.0)[:, None]
        u0 = np.pi / 2 * (roots + 1.0)
        radius = a + 0.5 * (b - a) * (1.0 - np.cos(u0))
        jac = np.pi / 4 * (b - a) * np.sin(u0)
        arg = (radius**2 + z[:, None] ** 2 - k * k) / (2 * radius * z[:, None])
        intensity = 1.0 - ld + ld * np.sqrt(np.maximum(0, 1.0 - radius**2))
        part = (np.arccos(np.clip(arg, -1.0, 1.0)) * intensity * radius * jac) @ wt
        depth = full + 2.0 / np.pi * part
        both.append(CubicSpline(t, depth / depth[0], bc_type="clamped"))
    return both


class Clock:
    """Robust nonlinear fit. Night intercepts are profiled at each Newton step."""

    def __init__(self, d, flux="field", ld=0.6):
        self.days, self.n = np.unique(d.night, return_inverse=True)
        self.time = d.time.values
        self.j = d.ecl.values.astype(int)
        self.flux = 1.0 - d[flux].values
        self.err = d.err.values
        self.dt = d.dt.values
        self.pred = d.three.values
        self.line = d.bestline.values
        self.t0 = np.column_stack((1 - self.j, self.j, (self.time + 830.0) / 50.0))
        self.ori = np.linalg.lstsq(self.t0, self.pred, rcond=None)[0]
        self.resid = self.pred - self.t0 @ self.ori
        self.basis = np.column_stack((1000.0 * self.t0, self.resid))
        self.shape = templates(ld)

    def group(self, x):
        if x.ndim == 1:
            return np.bincount(self.n, x, minlength=len(self.days))
        return np.column_stack([self.group(xx) for xx in x.T])

    def evaluate(self, a, night, y, basis, base):
        clock = base + basis @ a[2:]
        dt = self.dt - clock
        z = np.minimum(8100.0, abs(dt))
        g = np.where(self.j, self.shape[1](z), self.shape[0](z))
        slopes = np.where(self.j, self.shape[1](z, 1), self.shape[0](z, 1))
        grad = -np.sign(dt) * slopes * a[self.j]
        mu = g * a[self.j] + night[self.n]
        design = np.column_stack((g * (1 - self.j), g * self.j, grad[:, None] * basis))
        error = y - mu
        root = np.hypot(1.0, error / (2.0 * self.err))
        loss = 8.0 * (root - 1.0)
        return loss, error, root, design, clock, mu

    def fit(self, rule, y=None, fixed=None, max_steps=25):
        if y is None:
            y = self.flux
        if rule == "fixed":
            basis, base = self.basis[:, :0], self.pred if fixed is None else fixed
        elif rule == "shift":
            basis, base = np.full((len(y), 1), 1000.0), self.line - 1000.0
        elif rule == "local":
            basis, base = self.basis[:, :3], self.t0 @ self.ori
        elif rule == "curve":
            basis, base = self.basis, self.t0 @ self.ori
        else:
            raise ValueError(rule)
        a = np.r_[0.15, 0.14, np.zeros(basis.shape[1])]
        night = np.zeros(len(self.days))
        result = self.evaluate(a, night, y, basis, base)
        for k in range(max_steps):
            loss, err, root, design, clock, mu = result
            score = err / (root * self.err**2)
            wt = 1.0 / (root**3 * self.err**2)
            denom = self.group(wt)
            mean = self.group(wt[:, None] * design) / denom[:, None]
            X = design - mean[self.n]
            B = np.linalg.inv(X.T @ (wt[:, None] * X))
            step = B @ (X.T @ score)
            step_night = self.group(score) / denom - mean @ step
            if max(np.max(abs(step)), np.max(abs(step_night))) < 1.0e-7:
                break
            for factor in [0.999999, 0.5, 0.25, 0.125, 0.0625, 0.03125, 0.015625, 0.0]:
                cand = a + factor * step
                prof = night + factor * step_night
                trial = self.evaluate(cand, prof, y, basis, base)
                if trial[0].sum() <= loss.sum():
                    break
            if factor == 0.0:
                break
            a, night, result = cand, prof, trial
        else:
            raise ValueError("Non-convergent fit")
        influence = self.group(score[:, None] * X) @ B
        # Finite-cluster correction only. The wild null below probes calibration.
        cov = influence.T @ influence * len(self.days) / (len(self.days) - 1)
        return dict(
            beta=a,
            se=np.sqrt(cov.diagonal()),
            loss=loss.sum(),
            pernight=self.group(loss),
            clock=clock,
            fitted=mu,
            resid=err,
            info=self.group(wt * (X @ B[:, -1]) ** 2) / B[-1, -1],
            k=k,
        )


def compare(obs, y=None):
    line = obs.fit("local", y)
    full = obs.fit("curve", y)
    fixed = obs.fit("fixed", y)
    b = full["beta"][-1]
    se = full["se"][-1]
    gain = line["loss"] - full["loss"]
    gfix = line["loss"] - fixed["loss"]
    left = gain - max(line["pernight"] - full["pernight"])
    rms = np.mean((full["clock"] - obs.pred) ** 2) ** 0.5
    return dict(
        scale=b,
        se=se,
        ratio=b / se,
        gain=gain,
        fixed_gain=gfix,
        left=left,
        rms=rms,
        n_eff=1.0 / sum(full["info"] ** 2),
    )


def report_line(name, vals):
    print(name, " ".join(f"{k}={v:.4f}" for k, v in vals.items()), flush=True)


def evaluate(d, flux="field", ld=0.6):
    obs = Clock(d, flux, ld)
    shift = obs.fit("shift")
    fixed = obs.fit("fixed")
    direct = obs.fit("fixed", fixed=obs.line)
    gain = direct["loss"] - fixed["loss"]
    rest = gain - max(direct["pernight"] - fixed["pernight"])
    result = dict(
        primary=fixed["beta"][0],
        secondary=fixed["beta"][1],
        shift_s=1000 * (shift["beta"][-1] - 1),
        shift_se=1000 * shift["se"][-1],
        absolute=gain,
        absolute_left=rest,
        **compare(obs),
    )
    report_line(f"{flux} u={ld}", result)
    return result


def leverage(src, d):
    obs = Clock(d)
    f = obs.fit("curve")
    print(
        "Night, timing information fraction, fitted scale without night, "
        "adjusted and fixed gains without night"
    )
    deleted = []
    for i, n in enumerate(obs.days):
        sub = Clock(d[d.night != n])
        v = compare(sub)
        deleted.append(v["scale"])
        if f["info"][i] > 0.002:
            print(
                n,
                round(f["info"][i], 4),
                round(v["scale"], 4),
                round(v["gain"], 3),
                round(v["fixed_gain"], 3),
            )
    g = len(deleted)
    print(
        "Delete-one-night range and jackknife error",
        round(min(deleted), 4),
        round(max(deleted), 4),
        round(np.std(deleted) * np.sqrt(g - 1), 4),
    )
    high = obs.days[np.argsort(-f["info"])[:3]]
    print(
        "Three largest contributions",
        high,
        "combined fraction",
        round(sum(sorted(f["info"])[-3:]), 4),
    )
    report_line("Without these three nights", compare(Clock(d[~d.night.isin(high)])))
    for star in FILES:
        if star == TARGET:
            continue
        sub = Clock(reduce_field(src, [star]))
        report_line("Without " + star, compare(sub))


def profile(d):
    # Independent alternatives in the same flux model. Do not select among them.
    obs = Clock(d)
    null = obs.fit("local")
    phase = (d.time.values + 830.0) / 44.88069 * 2 * np.pi
    before = obs.t0
    add = obs.resid.copy()
    year = (d.time.values + 830.0) / 50.0
    fixed = d.three.values
    print("Cost baseline", null["loss"])
    for name, v in [
        ("common", add),
        ("opposite", add * (1.0 - 2 * obs.j)),
        ("quadratic", 500.0 * year**2),
        ("cubic", np.column_stack([500.0 * year**2, 500.0 * year**3])),
        ("44.88d", 500.0 * np.column_stack([np.cos(phase), np.sin(phase)])),
        ("free both", np.column_stack([add * (1.0 - obs.j), add * obs.j])),
    ]:
        # Project off location and slope to aid numerical conditioning.
        signal = v - before @ np.linalg.lstsq(before, v, rcond=None)[0]
        obs.basis = np.column_stack((1000.0 * before, signal))
        result = obs.fit("curve", max_steps=180)
        beta, se = result["beta"], result["se"]
        print(
            name,
            "gain",
            round(null["loss"] - result["loss"], 3),
            "scales",
            np.round(beta[5:], 3),
            "se",
            np.round(se[5:], 3),
        )
    # Shift the sampled forecast by 0 to 44 days, spanning about one outer orbit.
    f = pd.read_csv(ROOT / "past_forecast.csv")
    best = []
    for delta in np.arange(0.0, 45.0, 1.0):
        pred = np.zeros(len(d))
        for t in (0, 1):
            fi = f[f.ecl == t]
            idx = d.ecl == t
            dest = d.loc[idx, "pred"].values + delta
            pred[idx] = CubicSpline(fi.pred, fi.three)(dest)
        fix = obs.fit("fixed", fixed=pred)
        alt = pred - before @ np.linalg.lstsq(before, pred, rcond=None)[0]
        obs.basis = np.column_stack((1000.0 * before, alt))
        r = obs.fit("curve", max_steps=180)
        best.append((delta, fix["loss"], r["loss"], r["beta"][-1]))
    a = pd.DataFrame(best, columns=["offset_d", "fixed", "free", "scale"])
    print("45 shifted clocks. Ordered by fixed cost")
    print(a.nsmallest(8, "fixed").round(3).to_string(index=False))
    print("45 shifted clocks. Ordered by free cost")
    print(a.nsmallest(8, "free").round(3).to_string(index=False))


class Spline:
    """A distinct symmetric eclipse profile for each eclipse, fit from WASP.
    Shape values every 1500 s are free through 6000 s, and zero beyond 7500 s.
    """

    def __init__(self, d, flux="field", slopes=False, asym=False, harmonics=2):
        x = d.reset_index(drop=True)
        self.t = x.dt.values
        self.j = x.ecl.values.astype(int)
        self.signal = 1.0 - x[flux].values
        self.noise = np.hypot(0.020, 0.45 * x.sigma.values)
        self.days, self.ix = np.unique(x.night, return_inverse=True)
        self.N = np.eye(len(self.days))[self.ix]
        self.X = self.N.copy()
        ph = (x.time.values + 830) * 2 * np.pi / PERIOD
        for k in range(1, harmonics + 1):
            self.X = np.column_stack([self.X, np.sin(ph * k), np.cos(ph * k)])
        if slopes:
            age = (x.time - x.groupby("night").time.transform("mean")).values * 10.0
            self.X = np.column_stack([self.X, self.N * age[:, None]])
        self.nx = self.X.shape[1]
        self.asym = asym
        z = x.three.values
        t = np.column_stack([1 - self.j, self.j, (x.time.values + 830) / 50.0])
        self.base = t @ np.linalg.lstsq(t, z, rcond=None)[0]
        self.timecols = np.column_stack([1000 * t, z - self.base])
        self.spl = CubicSpline(
            np.arange(6) * 1500.0, np.eye(6)[:, :5], axis=0, bc_type="clamped"
        )
        self.size = 5 + int(asym)

    def evaluate(self, p, curve):
        v = self.timecols[:, : 3 + int(curve)]
        stamp = self.t - self.base - v @ p[-v.shape[1] :]
        # Spline basis and derivative, clipped at the smooth outer boundary.
        s = np.minimum(abs(stamp), 7500.0)
        x = self.spl(s)
        dx = self.spl(s, 1) * np.sign(stamp)[:, None]
        if self.asym:
            # Allow the two eclipse types independent antisymmetric distortions.
            z = stamp / 2100.0
            u = np.exp(-0.5 * z * z)
            x = np.column_stack([x, u * z**3])
            dx = np.column_stack([dx, u * z**2 * (3.0 - z * z) / 2100.0])
        i = self.nx
        c = p[i : i + 2 * self.size].reshape(2, self.size)
        JJ = np.zeros((len(stamp), len(p)))
        JJ[:, :i] = self.X
        JJ[:, i : i + self.size] = x * (1 - self.j[:, None])
        JJ[:, i + self.size : i + 2 * self.size] = x * self.j[:, None]
        slope = np.sum(c[self.j] * dx, axis=1)
        JJ[:, -v.shape[1] :] = -v * slope[:, None]
        pred = self.X @ p[:i] + np.sum(c[self.j] * x, axis=1)
        e = (pred - self.signal) / self.noise
        return e, JJ / self.noise[:, None]

    def fit(self, curve, p0=None):
        if p0 is None:
            c = np.array([0.15, 0.119, 0.068, 0.017, 0.001])
            if self.asym:
                c = np.r_[c, 0.0]
            p0 = np.r_[np.zeros(self.nx), c, c * 0.90, np.zeros(3 + int(curve))]
        r = least_squares(
            lambda p: self.evaluate(p, curve)[0],
            p0,
            jac=lambda p: self.evaluate(p, curve)[1],
            loss="soft_l1",
            f_scale=1.0,
            x_scale="jac",
            xtol=1.0e-9,
            ftol=1.0e-9,
            max_nfev=120,
        )
        if not r.success:
            raise ValueError(r.message)
        e, J = self.evaluate(r.x, curve)
        root = np.hypot(1.0, e)
        B = np.linalg.pinv(J.T @ (J / root[:, None] ** 3))
        scores = self.N.T @ (J * (e / root)[:, None])
        influence = scores @ B
        se = np.sqrt((influence**2).sum(axis=0) * len(self.days) / (len(self.days) - 1))
        if not curve:
            k = self.evaluate(np.r_[r.x, 0.0], True)[1][:, -1]
            z = k - J @ (B @ (J.T @ (k / root**3)))
            s = self.N.T @ (z * e / root)
            rng = np.random.default_rng(1284)
            signs = rng.integers(0, 2, (65536, len(s)), dtype=np.int8) * 2 - 1
            self.p = (np.sum((signs @ s) >= -s.sum() - 1.0e-12) + 1) / 65537
        return r.x, se, r.cost * 2

    def summary(self):
        p, _, zero = self.fit(False)
        a, se, cost = self.fit(True, np.r_[p, 0.7])
        return dict(
            scale=a[-1],
            error=se[-1],
            approx_p=self.p,
            gain=zero - cost,
            primary=a[self.nx],
            secondary=a[self.nx + self.size],
        )


def stress(d):
    for col in ["field", "rawfield", "norm"]:
        for style, kw in [
            ("default", {}),
            ("slopes", dict(slopes=True)),
            ("asym", dict(asym=True)),
            ("asym+slopes", dict(asym=True, slopes=True)),
            ("no waves", dict(harmonics=0)),
        ]:
            s = Spline(d, col, **kw)
            report_line(col + " " + style, s.summary())


def combos(src):
    stars = [s for s in FILES if s != TARGET]
    for size in [2, 4]:
        out = []
        for sub in combinations(stars, size):
            q = reduce_field(src, sub)
            out.append({"n": len(q), **compare(Clock(q))})
        res = pd.DataFrame(out)
        print(
            "Drop",
            size,
            "from the eight comparison stars. Number of combinations",
            len(res),
            "nonpositive corrected / fixed gains",
            (res.gain <= 0).sum(),
            (res.fixed_gain <= 0).sum(),
        )
        print(res.quantile([0, 0.1, 0.5, 0.9, 1.0]).round(4).to_string())


def adjusted_noise(obs, fit, power, block, origin):
    """Inflate residuals for local leverage before blockwise sign changes.

    Nuisance parameters are two eclipse depths, two time intercepts and a
    common slope, after profiling out night offsets. The adjustment freezes
    the IRLS weights at the null fit. Subsequent fits update those weights.
    """
    group = np.unique(
        (obs.days - obs.days.min() + origin) // block, return_inverse=True
    )[1]
    index = group[obs.n]
    residual = fit["resid"]
    if not power:
        return residual, index
    _, _, _, design, _, _ = obs.evaluate(
        fit["beta"],
        np.zeros(len(obs.days)),
        obs.flux,
        obs.basis[:, :3],
        obs.t0 @ obs.ori,
    )
    wt = 1.0 / (np.hypot(1.0, residual / (2.0 * obs.err)) * obs.err**2)
    X = design - (obs.group(design * wt[:, None]) / obs.group(wt)[:, None])[obs.n]
    Q = np.linalg.qr(X * np.sqrt(wt)[:, None], mode="reduced")[0]
    adj = np.zeros(len(residual))
    for g in np.unique(index):
        ix = index == g
        rot, sv, _ = np.linalg.svd(Q[ix], full_matrices=False)
        z = residual[ix] * np.sqrt(wt[ix])
        factor = (1.0 - sv**2) ** (-power) - 1.0
        adj[ix] = (z + rot @ (factor * (rot.T @ z))) / np.sqrt(wt[ix])
    return adj, index


def wild(d, reps, flux="field", block=1, power=0.0, origin=0):
    """Conditional sign changes around a fitted local straight clock."""
    obs = Clock(d, flux)
    q = obs.fit("local")
    noise, index = adjusted_noise(obs, q, power, block, origin)
    rng = np.random.default_rng(955 if power else 8447)
    signs = rng.choice([-1.0, 1.0], size=(reps, index.max() + 1))
    seen = compare(obs)
    keys = ["scale", "ratio", "gain", "fixed_gain"]
    sims = []
    for sign in signs:
        y = q["fitted"] + noise * sign[index]
        sample = compare(obs, y)
        sample["gain"] *= np.sign(sample["scale"])
        sims.append([sample[k] for k in keys])
    tol = 1.0e-7 if power else 1.0e-6
    cutoff = np.array([seen[k] for k in keys]) - tol
    counts = (np.asarray(sims) >= cutoff).sum(axis=0)
    print(
        f"{flux} trials={reps} days={block} power={power} origin={origin}",
        keys,
        "exceedances",
        counts.tolist(),
        "add-one fractions",
        np.round((counts + 1) / (reps + 1), 5),
        flush=True,
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--fits",
        type=Path,
        default=Path("wasp_data"),
        help="Directory for the nine SuperWASP DR1 files",
    )
    parser.add_argument(
        "--fetch",
        action="store_true",
        help="Fetch missing FITS files from the public archive",
    )
    parser.add_argument(
        "--stress",
        action="store_true",
        help="Refit night and comparison deletions, shape and clock alternatives",
    )
    parser.add_argument(
        "--wild",
        type=int,
        default=0,
        help="Restricted wild trials per scenario, e.g. 2047",
    )
    args = parser.parse_args()
    paths = acquire(args.fits, args.fetch)
    src = load(paths)
    d = reduce_field(src)
    print(f"{len(d)} frames, {d.night.nunique()} nights retained")
    if len(d) != 1520 or d.night.nunique() != 36:
        raise ValueError("Selection disagrees with the verified sample")
    for col, ld in [
        ("field", 0.6),
        ("rawfield", 0.6),
        ("norm", 0.6),
        ("field", 0.4),
        ("field", 0.8),
    ]:
        result = evaluate(d, col, ld)
        if col == "field" and ld == 0.6:
            np.testing.assert_allclose(
                [
                    result["scale"],
                    result["absolute"],
                    result["gain"],
                    result["fixed_gain"],
                ],
                [0.8890, 313.5296, 17.8095, 14.9913],
                atol=0.002,
                rtol=0.0,
            )
    obs = Clock(d)
    for name in [
        "cat0",
        "linear",
        "bestline",
        "no_tweak",
        "fixed_long",
        "prev",
        "three",
    ]:
        result = obs.fit("fixed", fixed=d[name].values)
        print(name, "fixed timing cost", round(result["loss"], 3))
    if args.stress:
        leverage(src, d)
        combos(src)
        profile(d)
        stress(d)
    if args.wild > 0:
        for col, block in [("field", 1), ("rawfield", 1), ("norm", 1), ("field", 3)]:
            wild(d, args.wild, col, block)
        for block, power in [(1, 0.5), (3, 0.5), (1, 1.0)]:
            wild(d, args.wild, block=block, power=power)
        for block, origin in [(3, 1), (3, 2), (2, 0), (2, 1)]:
            wild(d, max(1, args.wild // 2), block=block, power=0.5, origin=origin)


if __name__ == "__main__":
    main()

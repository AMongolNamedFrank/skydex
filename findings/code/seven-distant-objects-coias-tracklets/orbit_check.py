#!/usr/bin/env python3
"""Refit each object with a two-body orbit and predict every tracklet from the others.
Usage: python3 orbit_check.py observations.txt orbits.csv      (needs numpy, scipy, astropy)
"""
import csv, math, sys, warnings
import numpy as np
from scipy.optimize import least_squares
from astropy.time import Time
from astropy.coordinates import get_body_barycentric
from astropy.utils import iers
iers.conf.auto_download = False
warnings.filterwarnings("ignore")
GM = 0.01720209895 ** 2 * 1.0013418      # Sun plus giant planets, au^3/day^2, about the barycentre
LIGHT = 173.1446327                      # au/day
LON, RCOS, RSIN = 204.5239, 0.94171, 0.33725   # Subaru Telescope, rounded


def read(path):
    obs = {}
    for l in open(path):
        day = float(l[23:32])
        t = Time(f"{l[15:19]}-{l[20:22]}-01", scale="utc").jd + day - 1
        ra = 15 * (float(l[32:34]) + float(l[35:37]) / 60 + float(l[38:44]) / 3600)
        dec = float(l[45:47]) + float(l[48:50]) / 60 + float(l[51:56]) / 3600
        obs.setdefault(l[5:12].strip(), []).append((t, math.radians(ra), math.radians(-dec if l[44] == "-" else dec)))
    return obs


def observer(t):
    p = get_body_barycentric("earth", Time(t, format="jd", scale="utc"), ephemeris="builtin").xyz.to("au").value.T
    th = np.radians((280.46061837 + 360.98564736629 * (t - 2451545.0) + LON) % 360)
    return p + np.c_[RCOS * np.cos(th), RCOS * np.sin(th), np.full_like(th, RSIN)] * 4.26352e-5


def propagate(r, v, dt):
    """Small steps are not needed: the arcs are weeks and the objects far out, so a Taylor series is exact enough."""
    r2 = r @ r; u = GM / r2 ** 1.5; p = (r @ v) / r2; q = (v @ v) / r2 - u
    f = 1 - u * dt**2 / 2 + u * p * dt**3 / 2 + u * (3 * q - 15 * p * p + u) * dt**4 / 24
    g = dt - u * dt**3 / 6 + u * p * dt**4 / 4
    return f[:, None] * r + g[:, None] * v


def sky(x, t0, t, E):
    r, v = x[:3], x[3:] / 100
    d = propagate(r, v, t - t0) - E
    d = propagate(r, v, t - t0 - np.linalg.norm(d, axis=1) / LIGHT) - E
    return np.arctan2(d[:, 1], d[:, 0]), np.arcsin(d[:, 2] / np.linalg.norm(d, axis=1))


def resid(x, t0, t, ra, dec, E):
    a, d = sky(x, t0, t, E)
    return np.r_[((a - ra + np.pi) % (2 * np.pi) - np.pi) * np.cos(dec), d - dec] * 206264.8


def fit(rows, dist):
    t, ra, dec = np.array(rows).T
    t0 = t.mean(); E = observer(t); best = None
    u = np.array([np.cos(dec[0]) * np.cos(ra[0]), np.cos(dec[0]) * np.sin(ra[0]), np.sin(dec[0])])
    for rho in dist + np.linspace(-3, 3, 7):
        # circular-like start, direction along the ecliptic
        r = E.mean(0) + rho * u; pole = np.array([0, -0.39778, 0.91748]); h = np.cross(pole, r)
        v = h / np.linalg.norm(h) * math.sqrt(GM / np.linalg.norm(r))
        # weak prior (1 au, 2 km/s radial) keeps short arcs from running away
        fun = lambda x: np.r_[resid(x, t0, t, ra, dec, E), 0.02 * (np.linalg.norm(x[:3]) - np.linalg.norm(r)),
                              0.05 * (x[:3] @ x[3:] / 100) / np.linalg.norm(x[:3]) * 1731.5]
        s = least_squares(fun, np.r_[r, v * 100], x_scale=[1, 1, 1, .1, .1, .1], xtol=1e-12, ftol=1e-12)
        if best is None or s.cost < best[0]:
            best = (s.cost, s.x)
    x = best[1]
    f = resid(x, t0, t, ra, dec, E)
    return x, t0, math.sqrt(np.mean(f ** 2))


if __name__ == "__main__":
    obs = read(sys.argv[1])
    for row in csv.DictReader(open(sys.argv[2])):
        names = row["tracklets"].split(); rows = sorted(o for n in names for o in obs[n])
        x, t0, rms = fit(rows, float(row["distance_au"]) - 0.7)
        r, v = x[:3], x[3:] / 100; a = 1 / (2 / np.linalg.norm(r) - v @ v / GM)
        print(f"{row['object']}: {len(rows)} positions, rms {rms:.2f} arcsec per axis, {np.linalg.norm(r):.1f} au from the Sun, a about {a:.0f} au")
        for n in names:
            y, tt, _ = fit(sorted(o for m in names if m != n for o in obs[m]), float(row["distance_au"]) - 0.7)
            t, ra, dec = np.array(obs[n]).T
            f = resid(y, tt, t, ra, dec, observer(t)).reshape(2, -1).mean(1)
            print(f"    {n} predicted from the others: off by {math.hypot(*f):.2f} arcsec")

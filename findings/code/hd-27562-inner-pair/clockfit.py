"""Circular clock search and joint calibration. Times use Gaia DR4 TCB days."""

import numpy as np
from scipy.optimize import least_squares
from scipy.signal import find_peaks
from astropy.coordinates import EarthLocation, SkyCoord
from astropy.time import Time
import astropy.units as u
from astropy.utils import iers

iers.conf.auto_download = False
loc = EarthLocation.from_geodetic(-70.735, -29.255, 2350 * u.m)
p = Time((56284.1423096 + 56284.15272634) / 2, format="mjd", scale="utc", location=loc)
ft = (
    p.tcb + p.light_travel_time(SkyCoord(65.3054, 6.23296, unit="deg"))
).jd - 2455197.5


def run(t, va, vb, verbose=True):
    v = (va - 0.9 * vb) / 2 - 0.05 * 21
    f = np.arange(1 / 50, 1, 1.0 / 50000)
    th = 2 * np.pi * f[:, None] * (t[None, :] - 2200)
    A = np.stack([np.sin(th), np.cos(th)], axis=2)
    B = np.linalg.solve(A.transpose(0, 2, 1) @ A, A.transpose(0, 2, 1) @ v[:, None])
    fit = (A @ B)[:, :, 0]
    rms = np.mean((fit - v) ** 2, axis=1) ** 0.5
    jj = find_peaks(-rms, distance=30)[0]
    j = jj[np.argsort(rms[jj])[:16]]
    if verbose:
        print(
            "Top 3 frequency-grid periods (d) and RMS (km/s)",
            np.c_[1 / f[j[:3]], rms[j[:3]]].round(6),
        )
    k = j[0]

    def predict(x):
        return (
            x[3]
            + x[1] * np.sin((t - 2200) * (2 * np.pi / x[0]))
            + x[2] * np.cos((t - 2200) * (2 * np.pi / x[0]))
        )

    def err(x):
        p = predict(x)
        return np.r_[p - va, x[3] - (p - x[3]) / x[4] - vb]

    z = least_squares(err, [1 / f[k], *B[k, :, 0], 21, 0.9])
    if verbose:
        print("Refined parameters", z.x)
    return z.x

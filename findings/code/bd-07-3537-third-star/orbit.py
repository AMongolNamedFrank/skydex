"""Reconstruct the published Gaia DR3 velocities and two independent sky checks."""

import json
from pathlib import Path
from types import SimpleNamespace
import numpy as np
from astropy.coordinates import (
    SkyCoord,
    EarthLocation,
    get_body,
    get_sun,
    AltAz,
    get_body_barycentric_posvel,
)
from astropy.time import Time
import astropy.units as u
from astropy.utils import iers
from astropy.io import fits
import pandas as pd

iers.conf.auto_download = False
iers.conf.auto_max_age = None
HERE = Path(__file__).resolve().parent
orbit = SimpleNamespace(**json.loads((HERE / "orbit.json").read_text()))


def binary(phase):
    """Velocity versus phase since DR3 periastron. Angles in radians, velocities in km/s."""
    a = orbit
    e = a.ecc
    w = np.deg2rad(a.omega)
    M = np.asarray(phase) * (2 * np.pi)
    E = M.copy()
    for _ in range(10):
        E -= (E - e * np.sin(E) - M) / (1 - e * np.cos(E))
    nu = np.arctan2(np.sqrt(1 - e * e) * np.sin(E), np.cos(E) - e)
    q = np.cos(nu + w) + e * np.cos(w)
    return a.Vcm + a.K1 * q, a.Vcm - a.K2 * q


def pos(d):
    o = EarthLocation.from_geodetic(-70.7333 * u.deg, -29.2583 * u.deg, 2400 * u.m)
    t = Time(
        0.5 * (d.t_min.to_numpy() + d.t_max.to_numpy()),
        format="mjd",
        scale="utc",
        location=o,
    )
    c = SkyCoord(d.s_ra.to_numpy(), d.s_dec.to_numpy(), unit="deg")
    return (t.tcb + t.light_travel_time(c, "barycentric")).jd


def reconstruct(frame):
    d = frame.copy()
    d["orb_phase"] = ((pos(d) - 2457389.0 - orbit.Tperi) / orbit.Per) % 1
    d["va"], d["vb"] = binary(d.orb_phase.to_numpy())
    d["vc"] = -9.0
    loc = EarthLocation.from_geodetic(-70.7333 * u.deg, -29.2583 * u.deg, 2400 * u.m)
    t = Time(0.5 * (d.t_min + d.t_max).values, format="mjd", scale="utc", location=loc)
    c = SkyCoord(d.s_ra.values, d.s_dec.values, unit="deg")
    d["berv"] = c.radial_velocity_correction(obstime=t).to_value(u.km / u.s)
    moon = get_body("moon", t)
    sun = get_sun(t)
    frame = AltAz(obstime=t, location=loc)
    M = moon.transform_to(frame)
    S = sun.transform_to(frame)
    d["salt"] = S.alt.deg
    d["malt"] = M.alt.deg
    d["sep"] = M.separation(c.transform_to(frame)).deg
    d["phase"] = 0.5 * (1.0 - np.cos(M.separation(S).rad))
    d["margin"] = np.minimum(abs(d.va - d.vc), abs(d.vb - d.vc))
    return d


def pv(body, t):
    p, v = get_body_barycentric_posvel(body, t, ephemeris="builtin")
    return p.xyz.to_value(u.km), v.xyz.to_value(u.km / u.s)


def unit(x):
    return x / np.linalg.norm(x)


def skyvals(mjd, lon, lat, alt, ra, dec):
    t = Time(mjd, format="mjd", scale="utc")
    loc = EarthLocation.from_geodetic(lon, lat, alt)
    dp, dv = loc.get_gcrs_posvel(t)
    earth, ve = pv("earth", t)
    obs, vo = earth + dp.xyz.to_value(u.km), ve + dv.xyz.to_value(u.km / u.s)
    moon, vm = pv("moon", t)
    sun, vs = pv("sun", t)
    # First-order Doppler shifts of sunlight reflected at Moon, plus pipeline barycentric correction externally.
    vrel = unit(moon - sun) @ (vm - vs) + unit(moon - obs) @ (vm - vo)
    r = np.radians(ra)
    d = np.radians(dec)
    target = np.array([np.cos(r) * np.cos(d), np.sin(r) * np.cos(d), np.sin(d)])
    sep = np.rad2deg(np.arccos(unit(moon - obs) @ target))
    phase = 0.5 * (1 + unit(obs - moon) @ unit(sun - moon))
    return vrel, sep, phase, vo @ target


def reflected(visits, raw):
    out = []
    for d in visits.itertuples():
        h = fits.getheader(raw / (d.dp_id + ".fits"))
        jd = float(h["MJD-OBS"]) + float(h["EXPTIME"]) / 172800
        berv = h.get("ESO DRS BERV", h.get("ESO DRS BARYCORR"))
        vrel, sep, phase, bern = skyvals(
            jd,
            *[h[f"ESO TEL GEO{k}"] for k in ["LON", "LAT", "ELEV"]],
            h["RA"],
            h["DEC"],
        )
        out.append(
            dict(
                m=d.m,
                berv=berv,
                berv_check=bern,
                sunref_rv=vrel + berv,
                moon_sep_deg=sep,
                illuminated=phase,
            )
        )
    return pd.DataFrame(out)

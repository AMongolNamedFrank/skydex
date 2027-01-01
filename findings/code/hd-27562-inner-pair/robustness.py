"""Descriptive phase and slitless-geometry checks after opening the holdout."""

import numpy as np
import pandas as pd
from archive import HERE


def wds(t, angle):
    # Preliminary visual orbit, WDS 04212+0614, IAU Commission G1 Circular 215 p. 2
    m = 2 * np.pi * (2010 + t / 365.25 - 1957.23) / 300
    e = 0.239
    E = m
    for _ in range(12):
        E = m + e * np.sin(E)
    v = np.arctan2(np.sin(E) * np.sqrt(1 - e * e), np.cos(E) - e) + np.deg2rad(60.5)
    x, y = np.cos(v), np.sin(v) * np.cos(np.deg2rad(59))
    pa = np.arctan2(y, x) + np.deg2rad(118.6)
    rho = 0.506 * (1 - e * np.cos(E)) * np.hypot(x, y)
    return 17.85 - 8.75 * rho / 0.059 * np.cos(np.deg2rad(angle) - pa)


def run():
    x = np.loadtxt(HERE / "orbit.csv", skiprows=1, delimiter=",")
    for tag in ["early", "late"]:
        p = pd.read_csv(HERE / (tag + "Result.csv"))
        p = p[p.eligible]
        obs = np.sort(p[["all1", "all2", "all3"]].values, axis=1)
        z = p[["a", "b", "c"]].values

        def err(trial):
            return np.sqrt(np.mean((obs - np.sort(trial, axis=1)) ** 2))

        print(tag, "three-velocity RMS in km/s, fixed eligible dates")
        print("forecast", round(err(z), 3))
        for label, v in [
            ("visual orbit", wds(p.t, p.pa)),
            ("no projection", np.full(len(p), 18.0)),
            ("reversed projection", 36 - p.c),
        ]:
            print(label, round(err(np.column_stack([p.a, p.b, v])), 3))
        for shift in [0.25, 0.5, 0.75]:
            phi = 2 * np.pi * ((p.t - 2200) / x[0] + shift)
            h = x[1] * np.sin(phi) + x[2] * np.cos(phi)
            print(
                "phase offset",
                shift,
                round(err(np.column_stack([x[3] + h, x[3] - h / x[4], p.c])), 3),
            )


def sensitivity():
    import clockfit

    d = pd.read_csv(HERE / "earlyFits.csv")
    y = pd.read_csv(HERE / "feros.csv").fit_velocity
    t = np.r_[clockfit.ft, d.t]
    v = np.r_[round(y[0], 3), d.a]
    u = np.r_[round(y[1], 3), d.b]
    db = np.r_[0, d.db]
    groups = np.r_[0, np.cumsum(np.diff(t) >= 1)]

    def estimate(mask):
        return clockfit.run(t[mask], v[mask], u[mask], verbose=False)

    pars = np.array([estimate(groups != j) for j in np.unique(groups)])
    print("Leave-one-date-group-out minimum", pars.min(axis=0))
    print("Leave-one-date-group-out maximum", pars.max(axis=0))
    print("Excluding deblended early transits", estimate(db == 0))


if __name__ == "__main__":
    run()
    sensitivity()

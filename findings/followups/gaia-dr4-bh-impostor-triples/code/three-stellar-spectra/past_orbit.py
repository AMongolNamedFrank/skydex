"""Check the frozen eclipse times by independent Newtonian propagation.

The inputs are trial elements, not a posterior. Times are BJD(TCB) minus
2455197.5. Positions are in AU and masses are in solar units. This test
reconstructs the trajectory from the fitted elements without refitting.
"""

from past_wasp import ROOT
import numpy as np
import pandas as pd
from scipy.integrate import DOP853
from scipy.optimize import brentq

G = 0.0002959122082855911
PI = np.pi
REFERENCE_PERIOD = 1.1483156530911773
GRID = 44.76414033898615 + 0.12267782297967594
EPOCH = 2739.375 - 3.79398 + 43.5 * GRID
ANCHOR = 4685.161839739407 + 3 * REFERENCE_PERIOD
LIGHT_SECONDS_PER_AU = 499.00478384


def state(period, mass, e, omega, inc, node, anom):
    """Osculating Jacobi state at the reference epoch."""
    n = 2 * PI / period
    a = (G * mass / n**2) ** (1 / 3)
    q = anom % (2 * PI)
    ee = brentq(lambda x: x - e * np.sin(x) - q, 0.0, 2 * PI, xtol=1.0e-14)
    s = np.sqrt(1 - e * e)
    coords = a * np.array([np.cos(ee) - e, s * np.sin(ee), 0.0])
    vel = n * a / (1.0 - e * np.cos(ee)) * np.array([-np.sin(ee), s * np.cos(ee), 0.0])

    def rotation(angle, u, v):
        mat = np.eye(3)
        mat[u, u] = mat[v, v] = np.cos(angle)
        mat[u, v] = -np.sin(angle)
        mat[v, u] = np.sin(angle)
        return mat

    rot = rotation(node, 0, 1) @ rotation(inc, 1, 2) @ rotation(omega, 0, 1)
    return rot @ coords, rot @ vel


def initialize(x):
    p, po, dt, du, e, w, b, ex, ey, ii, io, node, m, _ = x
    om = np.arctan2(ey, ex)
    ma = PI / 2.0 - om + 2.0 * PI * ((EPOCH - ANCHOR) - dt / 86400.0) / p
    ri, vi = state(p, m, np.hypot(ex, ey), om, np.deg2rad(ii), 0.0, ma)
    ro, vo = state(
        po,
        m * (1 + b),
        e,
        np.deg2rad(w),
        np.deg2rad(io),
        np.deg2rad(node),
        PI - 2.0 * PI * du / po,
    )
    return np.r_[ri, ro, vi, vo]


def rhs(x):
    """Return equations for two relative vectors and their velocities.

    The inner vector points from B to C. The outer vector points from the
    inner pair's centre of mass to A. There are no multipole approximations.
    """
    b = x[6]  # outer mass / inner total mass
    mu = G * x[-2]
    mc = x[-1] / (1.0 + x[-1])  # fraction in C
    mb = 1.0 - mc

    def force(t, y):
        # Scalar arithmetic keeps the millions of force evaluations cheap.
        ix, iy, iz, ox, oy, oz = y[0], y[1], y[2], y[3], y[4], y[5]
        cx, cy, cz = ox - mb * ix, oy - mb * iy, oz - mb * iz
        bx, by, bz = ox + mc * ix, oy + mc * iy, oz + mc * iz
        s = -mu * (ix * ix + iy * iy + iz * iz) ** (-1.5)
        rc = mu * (cx * cx + cy * cy + cz * cz) ** (-1.5)
        rb = mu * (bx * bx + by * by + bz * bz) ** (-1.5)
        u = -(1.0 + b) * mb * rb
        v = -(1.0 + b) * mc * rc
        return np.array(
            [
                y[6],
                y[7],
                y[8],
                y[9],
                y[10],
                y[11],
                s * ix + b * (rc * cx - rb * bx),
                s * iy + b * (rc * cy - rb * by),
                s * iz + b * (rc * cz - rb * bz),
                u * bx + v * cx,
                u * by + v * cy,
                u * bz + v * cz,
            ]
        )

    return force


def event(y):
    # Half the derivative of projected separation squared.
    return y[0] * y[6] + y[1] * y[7]


def check(x, d, tol=3.0e-14):
    t = d.pred.values - EPOCH
    side = d.ecl.values
    pred = np.full(len(d), np.nan)
    profiles = np.full(len(d), np.nan)
    light = np.full(len(d), np.nan)
    for sign in [1, -1]:
        idx = np.flatnonzero(t * sign >= 0.0)[::sign]
        final = t[idx[-1]] + sign * 0.15
        s = DOP853(
            rhs(x),
            0.0,
            initialize(x),
            final,
            rtol=tol,
            atol=0.01 * tol,
            first_step=0.01,
        )
        k = 0
        while s.status == "running" and k < len(idx):
            f0 = event(s.y)
            s.step()
            i = idx[k]
            if abs(s.t - t[i]) < 0.15 and f0 * sign <= 0.0 and event(s.y) * sign > 0.0:
                interp = s.dense_output()
                t0 = brentq(
                    lambda T: event(interp(T)),
                    min(s.t_old, s.t),
                    max(s.t_old, s.t),
                    xtol=1.0e-11,
                )
                r = interp(t0)
                if np.sign(r[2]) != 1 - 2 * side[i]:
                    raise RuntimeError(f"Wrong eclipse identity for event {i}")
                profiles[i] = np.hypot(r[0], r[1])
                light[i] = -LIGHT_SECONDS_PER_AU * r[5] * x[6] / (1.0 + x[6])
                pred[i] = (t0 - t[i]) * 86400.0 + light[i]
                k += 1
            elif (s.t - t[i]) * sign > 0.16:
                raise RuntimeError(f"Missed event {i} near {t[i]+EPOCH}")
        print("Direction", sign, "events", k, "force evaluations", s.nfev, flush=True)
    if not np.isfinite(pred).all():
        raise RuntimeError("Incomplete trajectory")
    return pred, light, profiles


def main():
    x = pd.read_csv(ROOT / "past_elements.csv", float_precision="round_trip").values[0]
    old = pd.read_csv(ROOT / "past_forecast.csv")
    modern = pd.read_csv(ROOT / "past_modern.csv")
    modern["three"] = modern.calc
    d = pd.concat([old, modern], ignore_index=True)
    print("Reference epoch", EPOCH, "events", len(d), flush=True)
    calc, light, profile = check(x, d)
    for label, idx in [("modern", d.pred > 0), ("archive grid", d.pred < 0)]:
        diff = calc[idx] - d.three[idx]
        print(label, "maximum absolute discrepancy in seconds", np.max(abs(diff)))
        print(
            label, "light time range in seconds", np.min(light[idx]), np.max(light[idx])
        )
        if label == "modern":
            print(
                "Observed minus calculated RMS in seconds",
                np.sqrt(np.mean((calc[idx] - d.seconds[idx]) ** 2)),
            )
        else:
            print(
                "Maximum projected separation discrepancy in solar radii",
                np.max(abs(profile[idx] * 215.0321557 - d.impact[idx])),
            )
    np.testing.assert_allclose(calc, d.three, rtol=0.0, atol=0.20)


if __name__ == "__main__":
    main()

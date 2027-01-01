"""Estimate geometric centres from the steep fall in brightness at the limb."""

import numpy as np
from scipy.optimize import least_squares
from scipy.special import expit
from pathlib import Path

names = ["Ceres", "Pallas", "Hygiea"]


def horizons(n):
    return np.array(
        [
            float(i)
            for i in Path(f"work/geo{n}_-170.txt")
            .read_text()
            .split("$$SOE")[1]
            .split("$$EOE")[0]
            .split(",")[5:10]
        ]
    )


radius, _, _, _, rate = np.array([horizons(n) for n in (1, 2, 10)]).T
radius = radius / 2
bounds = np.array([0, 0.15, 0.35, 0.65, 1, 1.4, 1.8, np.inf])
if __name__ == "__main__":
    centres = []
    for obj in range(3):
        samples = []
        initial = []
        for i in range(3 * obj, 3 * obj + 3):
            z = np.load(f"work/p{i}.npz")
            ok = z["ok"]
            a, b, d = (z[k][ok] for k in "abd")
            R = radius[i // 3]
            # First estimate, then fit a softened edge and allow a brightness gradient.
            m = d > np.percentile(d, 98)
            x, y = np.mean(a[m]), np.mean(b[m])
            keep = np.hypot(a - x, b - y) < R + 0.28
            a, b, d = [v[keep][::9] for v in (a, b, d)]
            d = d / np.percentile(d, 98)
            samples.append((a, b, d))
            initial.extend([x, y, 0.95, R, 0.04])

        def residual(t):
            scores = []
            sx, sy = t[-2:]
            for k, (a, b, d) in enumerate(samples):
                x, y, scale, rad, width = t[5 * k : 5 * k + 5]
                u, v = a - x, b - y
                scores.extend(
                    scale
                    * (1 + sx * u / R + sy * v / R)
                    * expit((rad - np.hypot(u, v)) / width)
                    - d
                )
            return np.r_[scores]

        t = least_squares(
            residual,
            initial + [0, 0],
            loss="soft_l1",
            f_scale=0.05,
            bounds=(
                [-2, -2, 0.3, R * 0.65, 0.012] * 3 + [-0.5, -0.5],
                [2, 2, 1.8, R * 1.6, 0.11] * 3 + [0.5, 0.5],
            ),
        ).x
        print(obj, np.round(t, 4))
        centres.extend(t[:-2].reshape(3, 5)[:, :2])
    np.savetxt("work/centres.txt", centres)

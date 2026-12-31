"""Period and amplitude of the star from light_curve.csv. Needs numpy and astropy."""
import csv, os
import numpy as np
from astropy.timeseries import LombScargle

here = os.path.dirname(os.path.abspath(__file__))
rows = [r for r in csv.DictReader(open(os.path.join(here, "light_curve.csv"))) if r["used"] == "1"]
t = np.array([float(r["hours_since_2026_10_20_21ut"]) for r in rows])
y = np.array([float(r["relative_flux"]) for r in rows])
f = np.linspace(0.2, 1.2, 6000)
power = LombScargle(t, y).power(f)
p = 1 / f[power.argmax()]
A = np.c_[np.ones_like(t), np.sin(2 * np.pi * t / p), np.cos(2 * np.pi * t / p)]
c = np.linalg.lstsq(A, y, rcond=None)[0]
rng = np.random.default_rng(1)
boot = []
for _ in range(400):
    j = rng.integers(0, len(t), len(t))
    boot.append(1 / f[LombScargle(t[j], y[j]).power(f).argmax()])
print(f"{len(t)} exposures over {t[-1] - t[0]:.1f} h")
print(f"period {p:.3f} +/- {np.std(boot):.3f} h, half-amplitude {100 * np.hypot(c[1], c[2]):.1f} %, explained variance {power.max():.2f}")

"""Can one steady period describe all dates? Needs numpy, pandas, astropy."""
import os
import numpy as np, pandas as pd
from astropy.timeseries import LombScargle

d = pd.read_csv(os.path.join(os.path.dirname(os.path.abspath(__file__)), "light_curve.csv"))
t = d.days_since_2026_09_20.values
y = (d.mag_change - d.groupby("filter").mag_change.transform("median")).values
q = (d.utc_date == "11 November").values
f = np.arange(0.5, 24, 0.0005)
step = np.diff(y)[(d.utc_date.values[1:] == d.utc_date.values[:-1]) & (d["filter"].values[1:] == d["filter"].values[:-1])]
print(f"{len(d)} measurements, {d.utc_date.nunique()} dates, scatter {y.std():.3f} mag")
print(f"repeat scatter within a filter {1.4826 * np.median(abs(step)) / 2 ** .5:.3f} mag")
def rng(v): return np.percentile(v, 95) - np.percentile(v, 5)
for n in (1, 2):
    L = LombScargle(t, y, nterms=n); p = L.power(f); best = f[p.argmax()]
    near = (abs(24 / f - 3.158) < 0.01); own = f[near][p[near].argmax()]
    for name, g in (("best", best), ("near 3.158 h", own)):
        s = L.model(t, g)
        print(f"{n} harmonic(s), {name}: {24 / g:.4f} h, explains {np.max(L.power(g)):.2f} of the variance, left over {np.std(y - s):.3f} mag, range on 11 November {rng(s[q]):.3f} (seen {rng(y[q]):.3f})")

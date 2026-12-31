"""Refit the eclipse period and compare alternate eclipses within each filter. Needs numpy, scipy, pandas."""
import os
import numpy as np, pandas as pd
from scipy.optimize import least_squares

here = os.path.dirname(os.path.abspath(__file__))
e = pd.read_csv(os.path.join(here, "eclipse_times.csv"))
ref = 2461359.0
X = np.c_[np.ones(len(e)), e.eclipse]; w = (86400 / e.error_s.values) ** 2; y = e.mid_bjd_tdb.values - ref
C = np.linalg.inv(X.T @ (w[:, None] * X)); b = C @ (X.T @ (w * y)); T0, P = b[0] + ref, b[1]
print(f"T0 = BJD_TDB {T0:.6f}, eclipse spacing {P * 24:.6f} +/- {C[1, 1] ** .5 * 24:.6f} h, chi2 {(w * (y - X @ b) ** 2).sum():.1f} for {len(e) - 2} degrees of freedom")

L = pd.read_csv(os.path.join(here, "light_curve.csv"))
n = np.round((L.bjd_tdb - T0) / P); dt = (L.bjd_tdb - T0 - n * P) * 1440; k = abs(dt) < 30
L, n, dt = L[k], n[k].astype(int).values, dt[k].values
base = (L["filter"] + L.program.astype(str)).values; dip = (L["filter"] + np.where(n % 2 == 0, " even", " odd")).values
B, D = sorted(set(base)), sorted(set(dip)); m = L.delta_mag.values; err = np.hypot(L.error_mag.values, 0.012)
def fit(p):
    s = np.exp(-(abs(dt) / p[0]) ** p[1])
    A = np.c_[np.array([base == q for q in B]).T, np.array([(dip == q) * s for q in D]).T] / err[:, None]
    c = np.linalg.lstsq(A, m / err, rcond=None)[0]
    return A, c, m / err - A @ c
p = least_squares(lambda q: np.clip(fit(q)[2], -5, 5), [10, 2]).x
A, c, _ = fit(p); V = np.linalg.inv(A.T @ A); depth = {q: (c[len(B) + i], V[len(B) + i, len(B) + i]) for i, q in enumerate(D)}
out = []
for q in sorted(set(L["filter"])):
    (a, va), (o, vo) = depth[q + " even"], depth[q + " odd"]; out.append((a - o, va + vo))
    print(f"{q}: even {a:.3f}, odd {o:.3f}, difference {a - o:+.3f} +/- {(va + vo) ** .5:.3f} mag")
d, v = np.array(out).T; print(f"weighted mean difference {(d / v).sum() / (1 / v).sum():.3f} +/- {(1 / v).sum() ** -.5:.3f} mag")

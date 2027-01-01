#!/usr/bin/env python3
"""J021454.30-210824.7 in WISE: split the light into a moving object and its fixed
neighbour, in three separate time slices. The moving object must be at the Roman place
(0, 0) in 2026.99. Needs numpy."""
import csv, math, os
import numpy as np
H = os.path.dirname(os.path.abspath(__file__))
R = list(csv.DictReader(open(os.path.join(H, "wise_slices.csv"))))
S = 2.0 * 1.375                    # width of the WISE point image, arcsec
NB = (-2.92, 0.93)                 # fixed neighbour, from Roman
def load(b):
    q = [r for r in R if r["band"] == b and math.hypot(float(r["east_arcsec"]) + 1.5, float(r["north_arcsec"]) - .5) < 7.6]
    return [np.array([float(r[k]) for r in q]) for k in ("year", "noise", "east_arcsec", "north_arcsec", "flux")]
def fit(b, a, d):
    t, n, e, N, f = b; u = sorted(set(t))
    g = lambda x, y: np.exp(-((e - x)**2 + (N - y)**2) / 2 / S**2)
    M = np.c_[g(a*(t - 2026.99), d*(t - 2026.99)), g(*NB), np.array([t == v for v in u]).T] / n[:, None]
    q = np.linalg.lstsq(M, f/n, rcond=None)[0]; C = np.linalg.pinv(M.T @ M)
    return ((M @ q - f/n)**2).sum(), q[:2], 1.6*np.sqrt(np.diag(C))[:2]   # 1.6: neighbouring pixels are not independent
W2, W1 = load("W2"), load("W1"); g = np.arange(-.60, .601, .02)
Z = np.array([[fit(W2, a, d)[0] for d in g] for a in g]); i, j = np.unravel_index(Z.argmin(), Z.shape); a, d = g[i], g[j]
ok = Z < Z.min() + 1.6**2
print(f"best drift from WISE alone east {a:+.2f} ({g[ok.any(1)].min():+.2f} to {g[ok.any(1)].max():+.2f}), north {d:+.2f} ({g[ok.any(0)].min():+.2f} to {g[ok.any(0)].max():+.2f}) arcsec/yr")
print(f"chi2: best {Z.min():.0f}, no drift {fit(W2, 0, 0)[0]:.0f}, neighbour alone {fit(W2, 50, 50)[0]:.0f}, pixels {len(W2[0])}")
a, d = 0.23, -0.09                # drift from the sharper DES and Roman images (fit.py)
print(f"chi2 with the DES and Roman drift: {fit(W2, a, d)[0]:.0f}")
_, q2, e2 = fit(W2, a, d); _, q1, e1 = fit(W1, a, d)
print("W2 flux, moving object %.1f +- %.1f, neighbour %.1f +- %.1f" % (q2[0], e2[0], q2[1], e2[1]))
print("W1 flux, moving object %.1f +- %.1f, neighbour %.1f +- %.1f" % (q1[0], e1[0], q1[1], e1[1]))
T2 = 15.964; w2 = T2 - 2.5*math.log10(q2[0]/q2.sum()); s = 1.086*e2[0]/q2[0]*q2[1]/q2.sum()*1.4
T1 = 17.583; w1 = T1 - 2.5*math.log10((max(q1[0], 0) + 2*e1[0])/q1.sum())
print(f"moving object: W2 {w2:.2f} +- {s:.2f}, W1 fainter than {w1:.1f} (2 sigma), W1-W2 above {w1-w2:.1f}")
for ty, M2 in (("T7", 13.15), ("T8", 13.59), ("T9", 14.10)):
    D = 10**((w2 - M2 + 5)/5); print(f"  if {ty}: {D:.0f} pc, {3.2616*D:.0f} light-years, sideways speed {4.74*math.hypot(a, d)*D:.0f} km/s")

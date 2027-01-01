#!/usr/bin/env python3
"""J021454.30-210824.7 in the Dark Energy Survey: is the spot one fixed object, or the fixed
neighbour plus a second object? Neighbour place from Roman. Needs numpy."""
import csv, os
import numpy as np
H = os.path.dirname(os.path.abspath(__file__)); R = list(csv.DictReader(open(os.path.join(H, "des_pixels.csv"))))
for b, s in (("i", .56), ("z", .53), ("Y", .48)):       # s: width of a star, arcsec
    n, e, N, f = (np.array([float(r[k]) for r in R if r["band"] == b]) for k in ("noise", "east_arcsec", "north_arcsec", "flux"))
    G = lambda x, y: np.exp(-((e - x)**2 + (N - y)**2) / 2 / s**2)
    def fit(*pl):
        M = np.array([G(*p) for p in pl] + [np.ones_like(e)]).T / n[:, None]; a = np.linalg.lstsq(M, f/n, rcond=None)[0]
        return ((M @ a - f/n)**2).sum(), a
    c0, a0 = fit((-2.92, .93)); Z = []
    for x in np.arange(-4.5, .01, .1):
        for y in np.arange(-.8, 2.6, .1):
            c, a = fit((-2.92, .93), (x, y))
            if a[0] > 0 and a[1] > 0: Z.append((c, x, y, a[0], a[1]))
    c, x, y, p, q = min(Z); k = [z for z in Z if z[0] < c + 6]
    print(f"{b}: neighbour alone chi2 {c0:.0f}; with a second object {c:.0f} ({len(f)} pixels), at east {x:+.1f} "
          f"({min(z[1] for z in k):+.1f} to {max(z[1] for z in k):+.1f}), north {y:+.1f}; second/neighbour light {q/p:.1f}")

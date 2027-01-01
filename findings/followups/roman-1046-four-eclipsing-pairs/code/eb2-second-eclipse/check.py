#!/usr/bin/env python3
"""Fold the ZTF points of EB2, measure both eclipses, and write folded.csv. Needs numpy."""
import csv, pathlib
import numpy as np
P, T0 = 6.64662, 2459306.523
here = pathlib.Path(__file__).parent
rows = list(csv.DictReader(open(here / "ztf_eb2.csv")))
t, m, e = (np.array([float(r[k]) for r in rows]) for k in ("hjd", "mag", "mag_error"))
f = np.array([r["filter"] for r in rows]); e = np.hypot(e, 0.008); d = m.copy()
ph = ((t - T0) / P) % 1
quiet = (np.abs((ph + .5) % 1 - .5) > .02) & (np.abs(ph - .49) > .02)
for b in "gr": d[f == b] -= np.median(m[(f == b) & quiet])
def depth(c, half):
    q = np.abs((ph - c + .5) % 1 - .5) * P < half; w = e[q] ** -2
    return (d[q] * w).sum() / w.sum(), w.sum() ** -.5, q.sum(), len(set(t[q].astype(int)))
for name, c, h in (("main eclipse", 0, .05), ("second eclipse", .4905, .05), ("control at 0.25", .25, .05), ("control at 0.75", .75, .05)):
    print("%s: %.3f +- %.3f mag, %d points on %d nights" % ((name,) + depth(c, h)))
c = np.arange(.05, .95, .0015); s = []
for x in c:
    a = depth(x, .05)
    s.append(a[0] / a[1] if a[2] > 4 else 0)
s = np.array(s); k = s.argmax(); far = np.abs(c - c[k]) > .02
print("blind scan between the main eclipses: deepest at phase %.4f with S/N %.1f, next best elsewhere S/N %.1f" % (c[k], s[k], s[far].max()))
edges = np.r_[np.arange(-.05, .0401, .005) - .0025, np.arange(.05, .44, .03), np.arange(.44, .5401, .005) - .0025, np.arange(.55, .95, .03)]
x = np.where(ph > .95, ph - 1, ph)
with open(here / "folded.csv", "w") as o:
    o.write("orbit_fraction,change_mag,error\n")
    for a, b in zip(edges[:-1], edges[1:]):
        q = (x >= a) & (x < b)
        if q.sum() < 3: continue
        w = e[q] ** -2; o.write("%.4f,%.4f,%.4f\n" % (np.average(x[q], weights=w), (d[q] * w).sum() / w.sum(), w.sum() ** -.5))

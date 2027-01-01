#!/usr/bin/env python3
"""Straight-line motion of each object from positions.csv. Python 3, no packages."""
import csv, math, os
H = os.path.dirname(os.path.abspath(__file__))
R = [r for r in csv.DictReader(open(os.path.join(H, "positions.csv")))]
for o in dict.fromkeys(r["object"] for r in R):
    P = [r for r in R if r["object"] == o and r["used_in_fit"] == "yes"]
    if len(P) < 2: continue
    t0, r0, d0 = (float(P[-1][k]) for k in ("year", "ra_deg", "dec_deg"))
    c = math.cos(math.radians(d0)); out = []
    chi = 0
    for ax in (0, 1):
        S = Sx = Sy = Sxx = Sxy = 0; D = []
        for p in P:
            x = float(p["year"]) - t0; w = float(p["err_arcsec"]) ** -2
            y = (float(p["ra_deg"]) - r0) * 3600 * c if ax == 0 else (float(p["dec_deg"]) - d0) * 3600
            D.append((x, y, w)); S += w; Sx += w*x; Sy += w*y; Sxx += w*x*x; Sxy += w*x*y
        k = S*Sxx - Sx*Sx; m = (S*Sxy - Sx*Sy)/k; b = (Sy - m*Sx)/S
        chi += sum(w*(y - m*x - b)**2 for x, y, w in D); out.append((m, math.sqrt(S/k)))
    (a, ea), (d, ed) = out; mu = math.hypot(a, d)
    print(f"{o}: east {a:+.3f} +- {ea:.3f}, north {d:+.3f} +- {ed:.3f}, total {mu:.3f} arcsec/yr; "
          f"{len(P)} positions, chi2 {chi:.1f} for {2*len(P)-4} degrees of freedom")

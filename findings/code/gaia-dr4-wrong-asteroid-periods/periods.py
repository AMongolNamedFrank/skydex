"""Rotation periods from the Gaia DR4 magnitudes in photometry_1.csv and photometry_2.csv (python3 periods.py; needs numpy, a few minutes).

For each asteroid: phase curve (3 terms) and a two-harmonic light curve are fitted together at every trial period between
2 and 200 h. Prints the best period, and how much of the variation it and the period listed in Gaia DR4 explain.
photometry_*.csv hold one row per Gaia transit: mean of the CCD
values of g_mag_reduced, time epoch_utc in days (JD - 2455197.5), phase angle in radians.
Use "python3 periods.py 20" to test only the first 20."""
import csv, os, sys, numpy as np
here = os.path.dirname(os.path.abspath(__file__))
F = np.arange(0.12, 12, 1e-4)                      # rotations per day
def base(a): return np.c_[np.ones(len(a)), a, np.exp(-a / 2)]
def clean(t, m, a):                                # one 3-sigma clip around the phase curve
    r = m - base(a) @ np.linalg.lstsq(base(a), m, rcond=None)[0]
    s = 1.4826 * np.median(abs(r - np.median(r))); k = abs(r - np.median(r)) < 3 * max(s, .01)
    return t[k], m[k], a[k]
def scan(t, m, a, F=F, step=4000):
    q = np.linalg.qr(base(a))[0]; y = m - m.mean(); y = y - q @ (q.T @ y); out = []
    for i in range(0, len(F), step):
        p = 2 * np.pi * ((t[:, None] * F[None, i:i + step]) % 1)
        h = np.stack([np.cos(p), np.sin(p), np.cos(2 * p), np.sin(2 * p)], -1).transpose(1, 0, 2)
        h = h - q @ (q.T @ h); b = h.transpose(0, 2, 1) @ y
        x = np.linalg.solve(h.transpose(0, 2, 1) @ h + 1e-3 * np.eye(4), b[..., None])[..., 0]
        out.append((x * b).sum(1) / (y @ y))
    return np.concatenate(out)                     # share of the variance explained at each trial frequency
if __name__ == "__main__":
    d = {}
    for r in (r for i in "12" for r in csv.DictReader(open(os.path.join(here, f"photometry_{i}.csv")))):
        d.setdefault(r["number"], []).append([float(r[k]) for k in ("days", "mag", "phase")])
    cat = list(csv.DictReader(open(os.path.join(here, "catalog.csv"))))[:int(sys.argv[1]) if len(sys.argv) > 1 else None]
    good = 0
    for r in cat:
        t, m, a = clean(*np.array(d[r["number"]]).T); R = scan(t - t.min(), m, a); f = F[R.argmax()]
        other = np.ones(len(F), bool)
        for k in (.5, 1, 2): other &= abs(F / (f * k) - 1) >= .004
        g = 24 / float(r["dr4_period_h"]); old = scan(t - t.min(), m, a, g + np.arange(-20, 21) * 1e-4 * min(1, g / .01)).max()
        margin = len(t) * np.log((1 - R[other].max()) / (1 - R.max())); same = abs(24 / f / float(r["period_h"]) - 1) < .01; good += same
        print(r["number"], f"{24 / f:.4f} h  catalog {r['period_h']} h  margin {margin:.1f}  explained {R.max():.0%}, at the DR4 period {old:.0%}", "" if same else "DIFFERENT")
    print(good, "of", len(cat), "periods reproduced")

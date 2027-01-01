"""Two eclipsed giants: depth of each eclipse, how the gas speed changes sign, lowest companion mass, and the chart data.
light_curves.csv: brightness against each instrument's normal level (ASAS-SN and ASAS-3 are medians of a few days).
gas_speeds.csv: speed of the extra hydrogen and nitrogen absorption in each Gaia DR4 visit, about the centre of mass (+ = away from us).
Run: python3 analyze.py   (Python standard library only)"""
import csv, os, statistics as st
here = os.path.dirname(os.path.abspath(__file__))
read = lambda f: list(csv.DictReader(open(os.path.join(here, f))))
L = [(int(r["star"]), r["instrument"], float(r["days_from_mid_eclipse"]), float(r["mag_fainter"])) for r in read("light_curves.csv")]
G = [(int(r["star"]), float(r["days_from_mid_eclipse"]), float(r["gas_speed_km_s"])) for r in read("gas_speeds.csv")]
orbit = {1: ("392-day star", 391.87, 55, 2, 0.11, 12), 2: ("299-day star", 299.38, 61, 1.5, 0.345, 7)}  # period, swing, error, eccentricity, half width of the bottom
for s, (name, P, K, dK, e, w) in orbit.items():
    for inst in sorted({x[1] for x in L if x[0] == s}):
        mid = [x[3] for x in L if x[0] == s and x[1] == inst and abs(x[2]) < w]
        print(f"{name}, {inst}: {st.median(mid):.2f} mag fainter in mid-eclipse ({len(mid)} points)")
    b = [v for q, d, v in G if q == s and d < -5]; a = [v for q, d, v in G if q == s and d > 5]
    print(f"  gas before the middle {min(b):+.0f} to {max(b):+.0f} km/s, after it {min(a):+.0f} to {max(a):+.0f} km/s")
    f = lambda k: 1.0361e-7 * k**3 * P * (1 - e * e) ** 1.5
    print(f"  mass function {f(K):.1f} Suns; with the swing 1.64 errors lower {f(K - 1.64 * dK):.1f} Suns (the companion cannot weigh less)")
bins = {}
for s, inst, d, m in L:
    if abs(d) <= 100: bins.setdefault((s, round(d / 2) * 2), []).append(m)
with open(os.path.join(here, "chart.csv"), "w", newline="") as h:
    w = csv.writer(h); w.writerow(["days", "star_392", "star_299"])
    for k in sorted(bins, key=lambda k: (k[1], k[0])):
        v = round(st.median(bins[k]), 3); w.writerow([k[1], v, ""] if k[0] == 1 else [k[1], "", v])
print(len(bins), "two-day medians written to chart.csv")

"""Glass I (Glass Ia + Ib together) on Harvard plates: medians of each state, and the chart data.
harvard_plates.csv holds every DASCH DR7 detection at least 0.1 mag brighter than the local plate limit (APASS calibration).
Run: python3 analyze.py   (Python standard library only)"""
import csv, os, statistics as st
here = os.path.dirname(os.path.abspath(__file__))
rows = [(float(r["year"]), float(r["blue_mag"])) for r in csv.DictReader(open(os.path.join(here, "harvard_plates.csv")))]
for name, a, b in (("1893 to mid-1905", 1890, 1905.5), ("December 1905 to April 1952", 1905.9, 1952.35), ("1953 to 1989", 1952.9, 1990)):
    m = [x for t, x in rows if a < t < b]
    print(f"{name}: {len(m)} measurements, median blue magnitude {st.median(m):.2f}")
bins = {}
stray = [r for r in rows if r[1] < 11.2]  # poor measurements (blurred images, plate edges): kept in the medians above, left off the chart
print(len(stray), "stray points left off the chart")
for t, x in rows:
    if x < 11.2:
        continue
    bins.setdefault(int(t * 12), []).append((t, x))
with open(os.path.join(here, "chart.csv"), "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["year", "blue_mag", "plates"])
    for k in sorted(bins):
        w.writerow([round(st.median(t for t, _ in bins[k]), 3), round(st.median(x for _, x in bins[k]), 3), len(bins[k])])
print(len(bins), "monthly medians written to chart.csv")

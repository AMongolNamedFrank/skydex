"""Folds the two TESS seasons of (4184) Berdyayev on 17.137 h and rewrites chart.csv (Python standard library only)."""
import csv, os, statistics as st
here = os.path.dirname(os.path.abspath(__file__))
rows = list(csv.DictReader(open(os.path.join(here, "berdyayev_tess.csv"))))
bins = {}
for r in rows:
    bins.setdefault((r["season"], min(49, int(float(r["turns_of_the_orbit"]) * 50))), []).append(float(r["relative_brightness"]))
def mid(season, k):
    v = bins.get((season, k), [])
    return round(st.median(v), 4) if len(v) > 2 else ""
with open(os.path.join(here, "chart.csv"), "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["turns", "tess_2018", "tess_2023"])
    for k in range(50):
        w.writerow([(k + 0.5) / 50, mid("2018", k), mid("2023", k)])
for s in ("2018", "2023"):
    v = [mid(s, k) for k in range(50)]
    print(s, sum(r["season"] == s for r in rows), "readings, faintest bins", sorted(x for x in v if x != "")[:3])

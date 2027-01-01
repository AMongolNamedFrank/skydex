"""HT Lup on Harvard and Bamberg plates: brightness in each period, and the chart data.
Magnitudes are blue (B), measured on plate images with our own code against nearby comparison stars.
Run: python3 analyze.py   (Python standard library only)"""
import csv, datetime, os, statistics as st
here = os.path.dirname(os.path.abspath(__file__))
read = lambda f: list(csv.DictReader(open(os.path.join(here, f))))
def year(d):
    d = datetime.date.fromisoformat(d[:10]); return d.year + (d.timetuple().tm_yday - 0.5) / 365.25
har = [(float(r["year"]), float(r["B"]), r["control_star_offset"]) for r in read("harvard_plates.csv")]
bam = [(year(r["date"]), float(r["B"])) for r in read("bamberg_plates.csv") if r["seen"] == "yes"]
for name, d, a, b in (("1889 to 1935", har, 1889, 1936), ("1941 to 1945", har, 1941, 1946), ("1947", har, 1947, 1948),
                      ("1948 to 1949", har, 1948, 1950), ("1963 to 1966, Bamberg", bam, 1963, 1967), ("1974 to 1975, Bamberg", bam, 1974, 1976)):
    m = [x[1] for x in d if a <= x[0] < b]
    c = [float(x[2]) for x in d if len(x) > 2 and a <= x[0] < b and x[2] not in ("", "nan")]
    print(f"{name}: {len(m)} plates, median B {st.median(m):.2f}" + (f"; comparison star off by {st.median(c):+.2f}" if c else ""))
print("not seen, June 1951 to April 1952, plates reaching 13.5:",
      [(r["date"], r["plate_depth_B"]) for r in read("harvard_not_seen.csv") if "1951-06" <= r["date"] < "1952-05" and float(r["plate_depth_B"]) >= 13.5])
H = read("henize_1954.csv"); diff = [float(r["henize_red_mag"]) - float(r["gaia_g_mag"]) for r in H]
print(f"Henize minus Gaia: HT Lup {diff[0]:+.2f}, the other five {st.mean(diff[1:]):+.2f}, scatter {st.stdev(diff[1:]):.2f}")
bins = {}
for col, d in ((0, har), (1, bam)):
    for x in d: bins.setdefault((col, int(x[0] * 12)), []).append((x[0], x[1]))
with open(os.path.join(here, "chart.csv"), "w", newline="") as f:
    w = csv.writer(f); w.writerow(["year", "harvard", "bamberg"])
    for k in sorted(bins, key=lambda k: (k[1], k[0])):
        v = round(st.median(x for _, x in bins[k]), 2); w.writerow([round(st.median(t for t, _ in bins[k]), 2)] + ([v, ""] if k[0] == 0 else ["", v]))
print(len(bins), "monthly medians written to chart.csv")

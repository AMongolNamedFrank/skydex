"""Recompute the 0.9 micron band depths of the outer-belt asteroids from spectra.csv and count the DR3 test in bands.csv.
python3 bands.py (standard library only)"""
import csv, os
from collections import Counter
here = os.path.dirname(os.path.abspath(__file__))
rows = lambda f: list(csv.DictReader(open(os.path.join(here, f), encoding="utf-8")))
s = {}
for r in rows("spectra.csv"):
    if r["reflectance"]:
        s.setdefault((r["number"], r["release"]), {})[int(r["wavelength_nm"])] = float(r["reflectance"])
def depth(v, band, top):
    return 1 - sum(v[w] for w in band) / len(band) / (sum(v[w] for w in top) / len(top))
print("number  depth DR3 from spectra.csv, and from bands.csv")
for r in rows("bands.csv"):
    v = s.get((r["number"], "DR3"))
    if v and all(w in v for w in (726, 770, 858, 902, 946)):
        print(r["number"], r["name"], f"{depth(v, (858, 902, 946), (726, 770)):.3f}", r["depth_dr3"])
zone = lambda a: "inner, a < 2.5" if a < 2.5 else "middle, 2.5-2.82" if a < 2.82 else "outer, a > 2.82"
for name, key in (("belt", lambda r: zone(float(r["a_au"]))), ("DR4 class", lambda r: r["dr4_class"])):
    n = Counter((key(r), r["dr3_test"]) for r in rows("bands.csv") if r["dr3_test"].startswith("band"))
    print(f"\n{name}: band seen in DR3 / tested")
    for k in sorted({a for a, _ in n}):
        a, b = n[k, "band seen"], n[k, "band not seen"]
        print(f"  {k}: {a} / {a + b} = {a / (a + b):.0%}")
print("\nSDSS colour i-z, asteroids beyond 2.5 au")
for t in ("band seen", "band not seen"):
    v = [float(r["sdss_i_z"]) for r in rows("bands.csv") if r["dr3_test"] == t and r["sdss_i_z"] and float(r["a_au"]) > 2.5]
    print(f"  {t} in DR3: {sum(x < -0.15 for x in v)} of {len(v)} below -0.15")

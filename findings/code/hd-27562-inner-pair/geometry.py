"""Substitute the measured Gaia DR4 angular separation and re-evaluate the scan shift."""

import csv, math
from pathlib import Path

root = Path(__file__).resolve().parent
z = list(csv.DictReader(open(root / "neighbor4.csv")))
x, y = z[:2]
d = (float(y["ra"]) - float(x["ra"])) * 3600 * math.cos(math.radians(6.23))
e = (float(y["dec"]) - float(x["dec"])) * 3600
sep = math.hypot(d, e)
pa = math.degrees(math.atan2(d, e))
amp = sep * 8.75 / 0.059
print(
    d,
    e,
    sep,
    pa,
    10 ** (-0.4 * (float(y["phot_g_mean_mag"]) - float(x["phot_g_mean_mag"]))),
)
for tag in ["late", "early"]:
    err = []
    for row in csv.DictReader(open(root / (tag + "Result.csv"))):
        if row["eligible"] != "True":
            continue
        est = 17.85 + amp * math.cos(math.radians(float(row["pa"]) - pa))
        ref = sorted([float(row["a"]), float(row["b"]), est])
        obs = sorted([float(row["all" + str(i)]) for i in [1, 2, 3]])
        err.extend([v - a for a, v in zip(ref, obs)])
    print(tag, amp, max(map(abs, err)), (sum(i * i for i in err) / len(err)) ** 0.5)

"""Compare the Spacewatch sightings with JPL's orbit of C/2000 A1 (fitted to data from 4 January 2000 on). Needs only Python."""
import csv, math, os, re, urllib.parse, urllib.request
from datetime import datetime
HERE = os.path.dirname(os.path.abspath(__file__)); rows = []
for l in open(os.path.join(HERE, "sightings.txt")):
    if len(l) < 78: continue
    day = float(l[23:32]); jd = datetime(int(l[15:19]), int(l[20:22]), 1).toordinal() + 1721424.5 + day - 1
    q = dict(format="text", COMMAND="'DES=C/2000 A1;CAP;NOFRAG'", EPHEM_TYPE="'OBSERVER'", CENTER="'691@399'", TLIST=f"'{jd:.6f}'",
             QUANTITIES="'1'", ANG_FORMAT="'DEG'", CSV_FORMAT="'YES'", EXTRA_PREC="'YES'")
    t = urllib.request.urlopen("https://ssd.jpl.nasa.gov/api/horizons.api?" + urllib.parse.urlencode(q), timeout=60).read().decode()
    v = re.search(r"\$\$SOE\n(.*)\n", t)[1].split(","); ra, de = float(v[3]), float(v[4])
    r = 15 * (int(l[32:34]) + int(l[35:37]) / 60 + float(l[38:44]) / 3600); d = int(l[45:47]) + int(l[48:50]) / 60 + float(l[51:56]) / 3600
    rows.append([l[5:12].strip(), l[15:32].strip(), f"{jd - 2451544.5:.3f}", f"{(r - ra) * 3600 * math.cos(math.radians(de)):.2f}", f"{(d - de) * 3600:.2f}"])
with open(os.path.join(HERE, "residuals.csv"), "w") as f:
    w = csv.writer(f, lineterminator="\n"); w.writerow("label,date_ut,days_from_2000_jan_1,ra_miss_arcsec,dec_miss_arcsec".split(",")); w.writerows(rows)
print(open(os.path.join(HERE, "residuals.csv")).read())

"""Recomputes the dips from light_curves.csv: median flux near each dip centre against the star's normal level,
and the same for the brighter neighbour (which should stay constant). Needs numpy."""
import csv, os
import numpy as np
H = os.path.dirname(os.path.abspath(__file__))
rd = lambda f: list(csv.DictReader(open(os.path.join(H, f))))
L = rd("light_curves.csv")
for d in rd("dips.csv"):
    q = np.array([[float(l["mjd_utc_mid"]), float(l["flux"]), float(l["flux_brighter_neighbour"])] for l in L if l["star"] == d["star"]])
    dt = abs(q[:, 0] - float(d["mjd_mid"])) * 24
    core = dt < 0.25 * float(d["length_h"])
    out = dt > float(d["length_h"])
    for k, n in ((1, "star"), (2, "neighbour")):
        drop = 1 - np.median(q[core, k]) / np.median(q[out, k])
        err = 1.25 * 1.4826 * np.median(abs(q[out, k] - np.median(q[out, k]))) / np.sqrt(core.sum())
        print(f'{d["star"]} {d["mjd_mid"]} {n:9s} drop {100*drop:6.1f} +- {100*err:.1f} %')

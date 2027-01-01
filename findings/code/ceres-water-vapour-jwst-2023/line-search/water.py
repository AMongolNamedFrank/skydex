"""Simple, optically thin fluorescence proxy. Wavelengths in nm."""

from centre import rate
from astropy.io import fits
import numpy as np
import glob
import collections


def velocity(obj):
    p = sorted(glob.glob("data/*nrs2*"))[3 * obj + 1]
    return rate[obj] - fits.getval(p, "VELOSYS", 1) / 1000


def lines(T=40):
    levels = collections.defaultdict(list)
    for t in open("work/h2o.par"):
        if t[67:82].strip() not in ("0 0 1", "1 0 0") or t[82:97].strip() != "0 0 0":
            continue
        wn = float(t[3:15])
        A = float(t[25:35])
        El = float(t[45:55])
        g = float(t[146:153])
        levels[t[67:82] + t[97:112]].append([wn, A, El, g])
    spec = []
    for rows in levels.values():
        wn, A, El, g = np.array(rows).T
        # Einstein rates in diluted blackbody radiation field, then branching ratios.
        pump = np.sum(g * A * np.exp(-1.43878 * El / T) / np.expm1(1.43878 * wn / 5778))
        for l, f in zip(1e7 / wn, pump * A / A.sum() * wn):
            if 2600 <= l <= 2750:
                spec.append([l, f])
    l, f = np.array(spec).T
    f /= f.sum()
    sel = np.argsort(-f)[:50]
    return l[sel], f[sel] / f[sel].sum()


if __name__ == "__main__":
    print([velocity(i) for i in range(3)])
    print(np.c_[lines()[0], lines()[1]][:20])

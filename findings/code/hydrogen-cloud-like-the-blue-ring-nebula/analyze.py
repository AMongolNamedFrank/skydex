"""Hydrogen cloud round IRAS F18187+6304: how well the SPHEREx spectrum in spectrum.csv follows hot hydrogen molecules.
spectrum.csv: light of the cloud (1.0 to 4.1 arcmin from the star) minus sky (6 to 10 arcmin), in 0.001 MJy/sr, for 97 wavelength channels.
smooth_light_removed is the smooth faint light from the same fit (star's halo, faint stars), already taken off; hydrogen_model is the fitted H2 pattern.
The errors here are channel errors only, so the sigma printed is larger than the 16 quoted in the text, which comes from 98 empty fields.
Run: python3 analyze.py   (Python standard library only)"""
import csv, os
here = os.path.dirname(os.path.abspath(__file__))
R = [tuple(map(float, r.values())) for r in csv.DictReader(open(os.path.join(here, "spectrum.csv")))]
def fit(rows):
    a = sum(v * m / e**2 for _, v, e, m, _ in rows); b = sum(m * m / e**2 for _, v, e, m, _ in rows)
    return a / b, b**-0.5
for name, lo, hi in (("all channels", 0, 9), ("1.1 to 2.4 microns", 1.1, 2.4), ("2.4 to 3.8 microns", 2.4, 3.8), ("3.8 to 5.0 microns", 3.8, 5.1)):
    rows = [r for r in R if lo < r[0] < hi]; k, s = fit(rows)
    chi = sum(((v - k * m) / e) ** 2 for _, v, e, m, _ in rows); zero = sum((v / e) ** 2 for _, v, e, m, _ in rows)
    print(f"{name}: {len(rows)} channels, hydrogen pattern x {k:.2f} +- {s:.2f}; chi-squared {chi:.0f} with hydrogen, {zero:.0f} without")

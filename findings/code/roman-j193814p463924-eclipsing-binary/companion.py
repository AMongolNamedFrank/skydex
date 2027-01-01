"""Which pairs of ordinary dwarf stars fit the Roman eclipses and colors? Estimates only, there is no spectrum.

Star table: E. Mamajek, "A Modern Mean Dwarf Stellar Color and Effective Temperature Sequence", version 2022.04.16
(Pecaut & Mamajek 2013). Dust: Schlafly & Finkbeiner 2011 via IRSA, whole line of sight, A = 0.30/0.10/0.06 mag in R/J/H.
F062, F129 and F158 are treated as R, J and H. Circular orbit, solar-like composition, spheres.
"""
import csv, os
import numpy as np
from scipy.optimize import least_squares

# type: radius, mass, V-R, V-I, V-K, J-H, H-K, M_K
S = {'K3V': (.755,.78,.537,1.013,2.40,.487,.109,4.100), 'K4V': (.713,.73,.635,1.182,2.70,.539,.123,4.247),
     'K5V': (.701,.70,.685,1.272,2.88,.568,.132,4.397), 'K6V': (.669,.69,.759,1.420,3.08,.601,.148,4.56),
     'K7V': (.630,.64,.802,1.519,3.35,.619,.164,4.81), 'M0V': (.588,.57,.889,1.766,3.65,.627,.190,5.15),
     'M1V': (.501,.50,.956,2.005,4.00,.614,.222,5.64), 'M2V': (.446,.44,1.001,2.173,4.23,.600,.234,5.98),
     'M2.5V': (.421,.40,1.041,2.306,4.43,.589,.244,6.18), 'M3V': (.361,.37,1.079,2.420,4.60,.579,.252,6.55),
     'M3.5V': (.300,.27,1.178,2.680,5.00,.558,.269,7.10), 'M4V': (.274,.23,1.241,2.831,5.25,.557,.280,7.36),
     'M5V': (.196,.162,1.446,3.278,5.95,.580,.312,8.20)}
BAND = ['R', 'I', 'J', 'H', 'K']
AB = np.array([.21, .45, .91, 1.39, 1.85])
MAP = {'F062': 0, 'F087': 1, 'F106': 2, 'F129': 2, 'F158': 3, 'F184': 3, 'F213': 4}
OBS = {'F062': 21.2, 'F129': 19.7, 'F158': 19.6}   # AB, 0.4 arcsec aperture, outside eclipse
DUST = np.array([.30, .21, .10, .06, .04])
LIMB = np.array([.60, .45, .33, .30, .22])         # linear limb darkening, assumed


def absmag(s):
    r, m, vr, vi, vk, jh, hk, k = s
    v = k + vk
    return np.array([v - vr, v - vi, k + hk + jh, k + hk, k]) + AB


names = list(S)
radii = np.array([S[n][0] for n in names]); mags = np.array([absmag(S[n]) for n in names]); masses = np.array([S[n][1] for n in names])
o = np.argsort(radii)
mag_at = lambda r: np.array([np.interp(r, radii[o], mags[o, i]) for i in range(5)])
mass_at = lambda r: np.interp(r, radii[o], masses[o])

P, T0 = 1.750528, 2461356.4112
here = os.path.dirname(os.path.abspath(__file__))
t, y, b = [], [], []
for r in csv.DictReader(open(os.path.join(here, 'roman_light_curve.csv'))):
    h = float(r['hjd']) - T0; h = (h - round(h / P) * P) * 24
    if abs(h) < 1.6 and r['filter'] in MAP:
        t.append(h); y.append(float(r['mag_change'])); b.append(MAP[r['filter']])
t, y, b = map(np.array, (t, y, b))
g = np.linspace(-1, 1, 61); X, Y = np.meshgrid(g, g); R2 = X**2 + Y**2
MU = np.sqrt(np.clip(1 - R2, 0, 1)); DISC = [np.where(R2 < 1, 1 - u * (1 - MU), 0) for u in LIMB]; DISC = [d / d.sum() for d in DISC]


def blocked(z, k, i):
    r = np.hypot(X[None] - z[:, None, None], Y[None])
    return (DISC[i][None] * np.clip((k - r) / (g[1] - g[0]) + .5, 0, 1)).sum((1, 2))


def curve(r1, m1, r2, period, imp, t0):
    a = 4.2083 * (period**2 * (m1 + mass_at(r2)))**(1 / 3) / r1
    ph = 2 * np.pi * (t - t0) / (24 * period); z = np.hypot(a * np.sin(ph), imp * np.cos(ph))
    ratio = 10**(-.4 * (mag_at(r2) - mag_at(r1))); out = np.zeros(len(t))
    for i in range(5):
        q = b == i
        if q.any(): out[q] = -2.5 * np.log10(1 - blocked(z[q], r2 / r1, i) / (1 + ratio[i]))
    return out


def fit(name, twin):
    r1, m1 = S[name][:2]; best = None
    for i0 in (.1, .5, .8, 1.1):
        for r0 in ((r1,) if twin else (.33, .5)):
            f = lambda v: curve(r1, m1, r1 if twin else np.clip(v[2], .2, r1), 2 * P if twin else P, abs(v[0]), v[1]) - y
            s = least_squares(f, [i0, 0] + ([] if twin else [r0]), x_scale=[.2, .05] + ([] if twin else [.05]), diff_step=.03)
            if best is None or s.cost < best.cost: best = s
    r2 = r1 if twin else float(np.clip(best.x[2], .2, r1)); ma, mb = mag_at(r1), mag_at(r2)
    tot = -2.5 * np.log10(10**(-.4 * ma) + 10**(-.4 * mb)); red = tot + DUST
    dm = OBS['F158'] - .1 - red[3]                              # 0.1 mag light outside the aperture, assumed
    k = r2 / r1; imp = abs(best.x[0]); frac = np.clip((1 + k - imp) / (2 * k), 0, 1); ratio = 10**(-.4 * (mb - ma))
    sec = -2.5 * np.log10(1 - ratio / (1 + ratio) * frac)
    print(f"{name:5s} {'twin, 3.5011 d' if twin else 'R2=%.2f Rsun' % r2:15s} scatter {np.sqrt(np.mean(best.fun**2)):.3f} mag | "
          f"F062-F158 {red[0]-red[3]:.2f} F129-F158 {red[2]-red[3]:.2f} | {10**(dm/5+1)*3.2616:7.0f} ly | "
          f"second dip F062 {sec[0]:.2f} F158 {sec[3]:.2f} mag")


if __name__ == '__main__':
    print(f"{len(t)} points. Observed colors: F062-F158 {OBS['F062']-OBS['F158']:.2f}, F129-F158 {OBS['F129']-OBS['F158']:.2f}")
    print('One larger and one smaller star, orbit 1.7505 d')
    for n in ('K3V', 'K4V', 'K5V', 'K6V', 'K7V', 'M0V', 'M1V'): fit(n, False)
    print('Two equal stars, orbit 3.5011 d')
    for n in ('K3V', 'K5V', 'K7V', 'M0V', 'M1V', 'M2V', 'M3V', 'M3.5V'): fit(n, True)

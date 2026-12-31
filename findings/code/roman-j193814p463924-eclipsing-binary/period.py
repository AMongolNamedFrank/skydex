"""Search ZTF and Gaia DR4 brightness data for the eclipse seen by Roman. Needs numpy and pandas; about 10 s."""
import os
import numpy as np, pandas as pd

here = os.path.dirname(os.path.abspath(__file__))
a = pd.read_csv(os.path.join(here, "archive_light_curve.csv"))
t, y, e, z = a.time_jd.values, a.relative_flux.values, a.flux_error.values, (a.source == "ZTF r").values
# mid-eclipse times and errors (days) from the three Roman dates, and the eclipse shape of 11 November
mid = np.array([2461331.9018, 2461351.1605, 2461356.4113]); err = np.array([0.0045, 0.0040, 0.0015])
dip = lambda d: 1 - 0.32 * np.exp(-(abs(d) / 0.0241) ** 2.09)

def best(n, y, e, step=4e-6):
    """Lowest chi2 change (eclipse minus no eclipse) for spacings near 1.7506 d / n."""
    out = (99.0, 0.0, 0.0); k = np.round((mid - mid[2]) / (1.7506 / n))
    for s in np.arange(1.7494, 1.7518, step) / n:
        t0 = np.average(mid - k * s, weights=err ** -2); c = (((mid - k * s - t0) / err) ** 2).sum()
        if c > 12: continue
        d = (t - t0 + s / 2) % s - s / 2; q = abs(d) < 0.07; f = lambda m: np.clip(((y[q] - m) / e[q]) ** 2, 0, 16)
        out = min(out, ((f(dip(d[q])) - f(1)).sum() + c, s, t0))
    return out

for n in (1, 2, 4, 5):
    print(f"spacing near 1.7506/{n} d: chi2 change {best(n, y, e)[0]:+.1f}")
v, p, t0 = best(1, y, e, 2e-7)
print(f"best spacing {p:.6f} d, mid-eclipse HJD {t0:.4f}, chi2 change {v:.1f}")
rng = np.random.default_rng(3); null = []
for _ in range(100):
    i = np.arange(len(t)); i[z] = rng.permutation(i[z]); i[~z] = rng.permutation(i[~z]); null.append(best(1, y[i], e[i])[0])
print(f"100 shuffled data sets: best chi2 change {min(null):.1f}, median {np.median(null):.1f}")
k = np.round((t - t0) / p); d = t - t0 - k * p
def level(m): w = e[m] ** -2.0; return f"{(y[m] * w).sum() / w.sum():.3f} +/- {w.sum() ** -.5:.3f} from {m.sum()} points"
q = abs(d) < 0.02; print("mid-eclipse", level(q)); print("  even", level(q & (k % 2 == 0))); print("  odd", level(q & (k % 2 != 0))); print("half a cycle later", level(abs(abs(d) - p / 2) < 0.02))

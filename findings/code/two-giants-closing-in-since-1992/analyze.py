"""OGLE-LMC-ECL-17185: how fast the orbit shrinks, from 61 eclipse times (1992 to 2024).
eclipse_times.csv: barycentric times of the main eclipse, one per survey and part of a season, with the count of turns.
Simple weighted fits. They leave out the slow random wandering of the clock, so the numbers differ slightly from the text, which uses a fuller model (0.00217 +- 0.00007 d a year, wandering up to about 4 hours).
Run: python3 analyze.py   (Python standard library only)"""
import csv, os
here = os.path.dirname(os.path.abspath(__file__))
R = list(csv.DictReader(open(os.path.join(here, "eclipse_times.csv"))))
T = [float(r["primary_eclipse_BJD_TDB"]) for r in R]; E = [float(r["cycle"]) for r in R]; S = [float(r["error_with_scatter_days"]) for r in R]
t0 = T[0]; scale = 1000.0
def fit(deg, keep=None):
    k = [i for i in range(len(T)) if keep is None or keep(i)]; n = deg + 1
    M = [[sum((E[i] / scale) ** (a + b) / S[i] ** 2 for i in k) for b in range(n)] + [sum((E[i] / scale) ** a * (T[i] - t0) / S[i] ** 2 for i in k)] for a in range(n)]
    for a in range(n):
        p = max(range(a, n), key=lambda q: abs(M[q][a])); M[a], M[p] = M[p], M[a]
        for q in range(n):
            if q != a:
                f = M[q][a] / M[a][a]; M[q] = [x - f * y for x, y in zip(M[q], M[a])]
    c = [M[a][n] / M[a][a] for a in range(n)]
    return c, max(abs(T[i] - t0 - sum(c[j] * (E[i] / scale) ** j for j in range(n))) for i in k)
c1, m1 = fit(1); c2, m2 = fit(2); c3, m3 = fit(3)
period = lambda c, e: sum(j * c[j] * (e / scale) ** (j - 1) for j in range(1, len(c))) / scale
year = lambda c, e: sum(j * (j - 1) * c[j] * (e / scale) ** (j - 2) for j in range(2, len(c))) / scale ** 2 / period(c, e) * 365.25
last = E[-1] if E[-1] == max(E) else max(E)
print(f"{len(T)} eclipse times over {last:.0f} turns")
print(f"orbit that never changes: P = {period(c1, 0):.4f} d, misses by up to {m1:.1f} days")
print(f"steady loss: {year(c2, last / 2):+.5f} d a year, misses by up to {m2 * 24:.1f} hours")
print(f"changing loss: {year(c3, 0):+.5f} d a year at the start, {year(c3, last):+.5f} at the end, misses by up to {m3 * 24:.1f} hours")
print(f"orbit: {period(c3, 0):.3f} d at the first eclipse, {period(c3, last):.3f} d at the last")

"""Empirical injection checks, conditional on observed mask, aperture and noise."""

from gaia import template, C, w, gs, filt, data, pred, projections, free, mask
import numpy as np
import pandas as pd

rng = np.random.default_rng(27562)


def one(f, e, p, which, strength):
    y, v0 = template()
    _, q, s = data(f, e)
    M = np.array([0.46, 0.24, 0.22])
    M *= rng.uniform(0.9, 1.1, 3)
    M[which] = strength
    M *= 0.92 / sum(M)
    r = p + rng.normal(0, [1.5, 1.5, 3.8])
    X = np.array(
        [
            np.interp(w * np.exp((v0 - v) / C), w, gs(y, width / 8.75))
            for v, width in zip(r, rng.uniform([3, 3, 1], [9, 9, 5]))
        ]
    )
    signal = M @ X
    sig = gs(rng.normal(0, s, len(w)), 0.65)
    obs = signal + sig * s / np.std(sig)
    d = filt(obs) * q
    met = projections(d, q, s, p, "met")[1].min()
    ca = projections(d, q, s, p, "ca")[1].min()
    full = projections(d, q, s, p, "all")[0].min()
    if ca < 3 or met < 3 or full < 0.09:
        return False
    r1 = free(d, mask("all") & q)
    return max(abs(np.sort(r1) - np.sort(p))) <= 12


def simulate(tag, a):
    out = []
    for t, tid, pa, f, e, db, ct in zip(
        *(a[z] for z in ["t", "tid", "pa", "f", "e", "db", "ct"])
    ):
        z = pred(t, pa)
        d, q, s = data(f, e)
        sep = min(np.diff(np.sort(z))) if np.isfinite(pa) else np.nan
        ok = q.sum() > 780 and not ct and sep >= 30
        if not ok:
            continue
        for which, strength in [(1, 0), (2, 0), (2, 0.06), (2, 0.12), (2, 0.20)]:
            n = 100 if strength == 0 else 24
            success = sum(one(f, e, z, which, strength) for _ in range(n))
            out.append([tag, t, which, strength, n, success])

    return pd.DataFrame(out, columns="tag t index strength n passes".split())

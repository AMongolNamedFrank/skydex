"""Stress check for infrared polynomial comparisons that extrapolate to another eclipse.
The original frozen clocks and operational tests remain unchanged.
"""

import numpy as np
import pandas as pd
from pathlib import Path
import ir_check as ir
import wise_visits as wise

ROOT = Path(__file__).resolve().parent


def orbit(tic):
    return (
        pd.read_csv(ROOT / "orbits.csv", dtype={"tic": "Int64"})
        .set_index("tic")
        .loc[tic]
    )


def nearest(t, offset, x, kind, degree, period, spacing):
    # Reconstruct the frozen polynomial only from its supplied predicted delays.
    # No measured brightnesses enter the calculation.
    k = np.arange(-24, 25)
    z = t - x / 86400.0

    def basis(u, types):
        return np.stack(
            [types] + [((u - 3000.0) / 3000.0) ** j for j in range(degree + 1)], axis=-1
        )

    A = basis(z, kind)
    par = np.linalg.lstsq(A, offset, rcond=None)[0]
    np.testing.assert_allclose(A @ par, offset, atol=0.0002, rtol=0.0)
    q = (kind[:, None] + k) % 2
    when = z[:, None] + period * (0.5 * k + (spacing - 0.5) * (q - kind[:, None]))
    residual = (t[:, None] - when) * 86400 - basis(when, q) @ par
    select = np.argmin(abs(residual), axis=1)
    assert np.all((select > 0) & (select < len(k) - 1))
    take = (np.arange(len(t)), select)
    return residual[take], q[take].astype(int)


def w0():
    d = pd.read_csv(ROOT / "wise_visits.csv")
    r = orbit(368334842)

    def cost(a, b, k):
        f = a[a.band == b]
        return wise.score(f, f.y.to_numpy(), f.w.to_numpy())[k][0].item()

    base = sum(cost(d, b, "clock") for b in (1, 2)) / 2.0
    for n, key in enumerate(["quad", "cubic", "quartic"], 2):
        x, j = nearest(
            d.time.to_numpy(),
            d[key].to_numpy(),
            d.x.to_numpy(),
            d.j.to_numpy(),
            n,
            1.0 / r.frequency,
            0.5,
        )
        v = d.assign(x=x, j=j, **{key: 0.0})
        change = (
            np.abs(wise.loss(v, key) - wise.loss(d, key)).max(axis=1) > 0.0001
        ).sum()
        out = [sum(cost(q, b, key) for b in (1, 2)) / 2.0 - base for q in (d, v)]
        print(
            "TIC 368334842",
            key,
            "changed",
            change,
            "gain before and after",
            np.round(out, 3),
        )


def hd():
    r = orbit(244286141)
    rows = ir.load()
    read = lambda key: np.array([a[key] for a in rows])
    use = np.array([ir.eligible(a, "primary", 0) for a in rows])

    def result(v):
        return ir.pair([ir.prepare(rows, v, b) for b in (1, 2)])

    D = ir.profiles(rows, 0.18)
    A = result(D)
    V = D.copy()
    for n in range(1, 6):
        key = "poly" + str(n)
        pos = ir.CLOCKS.index(key)
        x, j = nearest(
            read("time"),
            read(key),
            read("x"),
            read("kind"),
            n,
            1.0 / r.frequency,
            r.derived_secondary_ecl_phase - r.derived_primary_ecl_phase,
        )
        selected = [
            dict(a, x=lag, kind=kind, **{key: 0.0}) for a, lag, kind in zip(rows, x, j)
        ]
        V[:, pos] = ir.profiles(selected, 0.18)[:, pos]
        count = (abs(V[use, pos] - D[use, pos]).max(axis=1) > 0.0001).sum()
        print(
            "HD 333425",
            key,
            "changed",
            count,
            "gain before and after",
            np.round([A["gain"][pos], result(V)["gain"][pos]], 3),
        )
    assert A["clock"] and result(V)["clock"]


if __name__ == "__main__":
    w0()
    hd()

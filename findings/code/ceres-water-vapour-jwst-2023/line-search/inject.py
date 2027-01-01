"""Extra check on the linear injections. Recompute clipping, trend and weights.
Six widely separated fakes per pass. Use the original noise calibration."""

import numpy as np
from search import names, grid, sig, unit, threshold, G
from reduce import reduce


def check(obj):
    rng = np.random.default_rng(1618)
    p = np.load(f"work/results_main{obj}.npz")
    for mode in ("rings", "combined"):
        ratios = []
        hits = []
        for batch in range(16):
            waves = 2600 + 25 * np.arange(6) + rng.uniform(0, 25)

            def fake(l, j):
                strength = (
                    p["lim"][np.where(j > 0, j - 1, 0)]
                    if mode == "rings"
                    else p["lim"][7]
                )
                return (
                    strength
                    * (j > 0)
                    * sum(
                        np.exp(-0.5 * ((l - w) / sig) ** 2)
                        / (np.sqrt(2 * np.pi) * sig * unit(w))
                        for w in waves
                    )
                )

            ds = [reduce(i, inject=fake) for i in range(3 * obj, 3 * obj + 3)]

            def extend(x):
                return np.vstack([x, x.sum(axis=0)])

            f = np.stack([extend(d[0]) for d in ds])
            v = np.stack([extend(d[1]) for d in ds]).sum(axis=0)
            a = np.stack([G @ t.T for t in f]).transpose(0, 2, 1)
            z = (
                a.sum(axis=0) / np.sqrt((G.power(2) @ v.T).T) - p["zero"][:, None]
            ) / np.maximum(1, p["scale"][:, None])
            for w in waves:
                k = np.argmin(abs(grid - w))
                sel = abs(grid - w) < 0.4
                recovered = (
                    (z[:, sel] >= threshold) & (a[:, :, sel] > 0).all(axis=0)
                ).any(axis=1)
                hits.append(recovered)
                ratios.append((z[:, k] - p["z"][:, k]) * p["err"][:, k] / p["lim"])
        ids = slice(0, 7) if mode == "rings" else slice(7, None)
        print(
            names[obj],
            mode,
            "out of 96",
            np.sum(hits, axis=0)[ids],
            "gain",
            np.round(np.median(ratios, axis=0)[ids], 3),
            flush=True,
        )


if __name__ == "__main__":
    for o in range(3):
        check(o)

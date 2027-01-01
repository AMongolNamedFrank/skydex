"""Diagnostic only. Raw local fits far from the limb, without a disc template,
pixel error weights or high-pass filtering. Split by exposure and IFU slice."""

import numpy as np
from search import names, grid, sig, unit
from reduce import centres, radius
from scipy.optimize import curve_fit

test = np.array([2630.2, 2645.4, 2679.0, 2695.4, 2710.8])


def local(i, targets):
    z = np.load(f"work/p{i}.npz")
    a, b = centres[i]
    r = np.hypot(z["a"] - a, z["b"] - b)
    good = (z["q"] == 0) & z["ok"] & (r > radius[i // 3] + 0.65)
    order = np.argsort(z["l"][good])
    l, y, d, s = [z[k][good][order] for k in ("l", "y", "d", "s")]

    def fit(w):
        start, stop = np.searchsorted(l, [w - 3.2, w + 3.2])
        x = l[start:stop] - w
        row = y[start:stop]
        sig0 = np.exp(-0.5 * (x / sig) ** 2) / (np.sqrt(2 * np.pi) * sig)

        def add(v):
            return np.bincount(row, v, minlength=2048)

        n = add(x * 0 + 1)
        sx = add(x)
        sx2 = add(x * x)
        den = np.maximum(1, n * sx2 - sx**2)
        sg = add(sig0)
        sxg = add(x * sig0)
        g = (
            sig0
            - ((sg * sx2 - sx * sxg) / den)[row]
            - x * ((n * sxg - sx * sg) / den)[row]
        )
        gg = add(g * g)
        use = (n >= 11) & (gg > 1.05)
        line = add(g * d[start:stop])[use] / gg[use] * unit(w)
        parity = add(1.0 * (s[start:stop] % 2))[use] > 0
        med = np.median(line)
        clip = 4 * 1.4826 * np.median(abs(line - med))
        m = abs(line - med) < clip
        return [np.mean(line[k]) for k in (m, m & parity, m & ~parity)]

    return np.array([fit(w) for w in targets])


if __name__ == "__main__":
    targets = np.r_[grid, test]
    for obj in range(3):
        a = np.array([local(i, targets) for i in range(3 * obj, 3 * obj + 3)])
        np.save(f"work/alt{obj}.npy", a)
        for d in [*a[:, :, 0], *a.mean(axis=0).T]:
            e = 1.4826 * np.median(abs(d[:-5] - np.median(d[:-5])))
            print(
                names[obj],
                np.round(d[-5:], 1),
                "noise",
                round(e, 2),
                "z",
                np.round(d[-5:] / e, 1),
            )
        if obj == 0:
            # Observed width of the correlation, remove the 0.90 nm search kernel
            # in quadrature. Descriptive only; local baseline can also affect width.
            for w in test:
                t = abs(grid - w) <= 1.6
                h = a.mean(axis=0)[:-5, 0][t]
                params = curve_fit(
                    lambda x, A, m, s, c: c + A * np.exp(-0.5 * ((x - m) / s) ** 2),
                    grid[t],
                    h,
                    p0=[max(h) - min(h), w, 0.55, min(h)],
                )[0]
                print(
                    "fitted",
                    round(params[1], 3),
                    round(np.sqrt(max(0, (2.355 * params[2]) ** 2 - 0.9**2)), 2),
                )

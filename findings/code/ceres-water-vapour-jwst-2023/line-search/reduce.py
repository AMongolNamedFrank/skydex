"""Local continuum removal and compression, retaining the linear injection response."""

import numpy as np
import sys
from scipy.ndimage import uniform_filter1d, gaussian_filter1d
from centre import bounds, radius

step = 0.05
lam = np.arange(2565, 2785.01, step)
N = len(lam)
D = 120
centres = np.loadtxt("work/centres.txt")


def reduce(i, variant="main", inject=None):
    f = np.load(f"work/p{i}.npz")
    x, y, l, s, q, d, e, ok = (f[k] for k in ["x", "y", "l", "s", "q", "d", "e", "ok"])
    a, b = centres[i]
    r = np.hypot(f["a"] - a, f["b"] - b)
    j = np.searchsorted(bounds, r - radius[i // 3])
    if inject is not None:
        d += inject(l, j)
    if variant == "strict":
        ok &= q == 0
    if variant == "outer":
        ok &= r >= radius[i // 3] + 0.05
    # Each detector row traces a fixed slice locally. Rolling plane in x over +/-12 pixels.
    shape = (2048, np.ptp(x) + 1)
    ix = y * shape[1] + x - x.min()

    def roll(v):
        z = np.zeros(shape)
        z.ravel()[ix] = v
        return uniform_filter1d(z, 25, axis=1, mode="constant").ravel()[ix] * 25

    d = np.nan_to_num(d)
    e = np.where(ok, e, 1e6)

    def baseline(ok):
        # Centred moments avoid cancellation in a local linear fit.
        xx = x - 800.0
        h = ok * 1.0
        n = roll(h)
        sx = roll(h * xx) - n * xx
        sxx = roll(h * xx**2) - 2 * xx * sx - n * xx**2
        den = n * sxx - sx**2
        den = np.where(den > 1, den, 1)
        A = sxx / den
        B = -sx / den
        sy = roll(h * d)
        return A * sy + B * (roll(h * d * xx) - xx * sy), A, B, n

    for _ in range(2):
        c, _, _, n = baseline(ok)
        ok &= (np.abs(d - c) < 6 * np.hypot(e, 0.035 * abs(c))) | (n < 9)
    c, A, B, n = baseline(ok)
    use = ok & (n >= 16) & (A < 0.12)
    u = np.rint((l - lam[0]) / step).astype(int).clip(0, N - 1)
    # Fractional high-pass core spectrum. Smooth over sub-resolution sampling gaps.
    core = use & (r < 0.85 * radius[i // 3]) & (c > 10000)

    def smooth(v):
        return gaussian_filter1d(np.bincount(u[core], v[core], minlength=N), 4)

    corefrac = smooth((d - c) * c / e**2) / np.maximum(1, smooth(c**2 / e**2))
    corefrac = np.clip(corefrac, -0.12, 0.12)
    raw = d - c
    residual = raw - c * corefrac[u]
    # Retain conservative weights near bright, imperfectly modelled PSF gradients.
    w = use / (e**2 + (0.018 * c) ** 2)
    idx = (j - 1) * N + u

    def stack(v, mask=None):
        k = use & (j > 0)
        if mask is not None:
            k &= mask
        return np.bincount(idx[k], v[k], minlength=7 * N).reshape(7, N)

    if inject is not None:
        return stack(w * residual), stack((w * e) ** 2)
    # H is the Jacobian of the sum spectrum with respect to a uniform input
    # in the aperture, following native detector wavelengths and bad-pixel gaps.
    # Use diagonal bands (wavelength lag) to avoid a large dense matrix.
    H = np.zeros((8 * N, 2 * D + 1))
    allidx = N * 7 + u
    good = use & (j > 0)
    for h in range(-12, 13):
        # At holes in the detector region map the sample index needn't differ by dx.
        # Use detector coordinates to find the neighbour explicitly.
        if h == -12:
            ptr = np.full(shape, -1, int)
            ptr.ravel()[ix] = np.arange(len(ix))
        t = np.flatnonzero(good & (x + h >= x.min()) & (x + h <= x.max()))
        b = ptr.ravel()[ix[t] + h]
        m = (b >= 0) & ok[b] & (j[b] > 0)
        t, b = t[m], b[m]
        lag = u[b] - u[t] + D
        assert lag.min() >= 0 and lag.max() <= 2 * D
        val = w[t] * ((h == 0) - (A[t] + B[t] * h) * (1 + corefrac[u[t]]))
        np.add.at(H, (allidx[t], lag), val)
        m = j[t] == j[b]
        np.add.at(H, (idx[t[m]], lag[m]), val[m])
    band = use & (l >= 2600) & (l <= 2750)
    radii = [r[band].max()]
    med = [np.median(c[band & (j == k)]) for k in range(1, 8)]
    np.savez(
        f"work/{variant}{i}.npz",
        H=H.reshape(8, N, -1),
        W=stack(w),
        V=stack((w * e) ** 2),
        F=stack(w * residual),
        raw=stack(w * raw),
        part=stack(w * residual, s % 2 == 0),
        partW=stack(w, s % 2 == 0),
        counts=stack(use * 1.0),
        core=corefrac,
        rmax=radii,
        med=med,
    )
    print(i, np.round(med), radii, flush=True)


if __name__ == "__main__":
    for i in range(9):
        reduce(i, *sys.argv[1:])

"""Apply the fixed search and recovery criteria in PLAN.md."""

import sys
import numpy as np
from scipy.sparse import csr_matrix, diags
from scipy.stats import norm
from reduce import D, N, lam, step
from water import lines, velocity
from centre import names

grid = np.linspace(2600, 2750, 751)
sig = 0.9 / np.sqrt(8 * np.log(2))
threshold = norm.isf(0.01 / (24 * 752))


# Multiplication by unit turns MJy/sr nm into 10^-9 W/m2/sr
def unit(l):
    return 299792458 * 0.01 / l**2


def profiles(wl):
    c = np.rint((wl - lam[0]) / step).astype(int)
    row = c[:, None] + np.arange(-37, 38)
    f = np.exp(-0.5 * ((lam[row] - wl[:, None]) / sig) ** 2) / (
        np.sqrt(2 * np.pi) * sig
    )
    return csr_matrix(
        (f.ravel(), row.ravel(), np.arange(0, row.size + 1, row.shape[1])),
        shape=(len(c), N),
    )


G = profiles(grid)


def water(obj):
    wl, f = lines()
    wl = wl * (1 + velocity(obj) / 299792.458)
    band = np.flatnonzero((lam >= 2600 - 1e-4) & (lam < 2750 - 1e-4))
    pat = np.zeros(N)
    pat[band] = (f / unit(wl)) @ profiles(wl)[:, band]
    return np.array([np.roll(pat[band], k) for k in np.arange(0, len(band), 5)]), band


def stats(f, v):
    raw = f / np.sqrt(v)
    zero = np.median(raw)
    scale = 1.4826 * np.median(abs(raw - zero))
    return (raw - zero) / max(1, scale), scale, zero


def response(H):
    # H[i, D+j-i] gives the weighted residual at i for a unit input at j.
    return diags(
        [H[max(0, -k) : min(N, N - k), k + D] for k in range(-D, D + 1)],
        np.arange(-D, D + 1),
        shape=(N, N),
        format="csr",
    )


def extract(obj, variant):
    data = [np.load(f"work/{variant}{i}.npz") for i in range(obj * 3, obj * 3 + 3)]

    def read(k):
        a = np.stack([p[k] for p in data])
        return np.concatenate((a, a.sum(axis=1, keepdims=True)), axis=1)

    f, v, raw, part, W, partW, counts = [
        read(k) for k in ["F", "V", "raw", "part", "W", "partW", "counts"]
    ]
    H = sum(p["H"] for p in data)
    core = np.mean([p["core"] for p in data], axis=0)
    print(names[obj], "core range", np.percentile(core, [0.1, 99.9]))
    pat, band = water(obj)
    # Reproducible injections with random subpixel phases.
    rng = np.random.default_rng(1244)
    inj = 2600 + (np.arange(600) + rng.uniform(size=600)) * 0.25
    I = profiles(inj)
    nearby = np.abs(grid[:, None] - inj) <= 0.400001
    out = []
    for j in range(8):
        M = response(H[j])
        R = G @ M
        atten = R.multiply(G).sum(axis=1).A1
        a = (G @ f[:, j].T).T
        b = G.power(2) @ v[:, j].sum(axis=0)
        z, scale, zero = stats(a.sum(axis=0), b)
        err = np.sqrt(b) * max(1, scale) / atten * unit(grid)
        flux = err * z
        repeat = (a > 0).all(axis=0)
        pp = G @ part[:, j].sum(axis=0)
        pa = G @ partW[:, j].sum(axis=0) / (G @ W[:, j].sum(axis=0))
        zn = stats(G @ raw[:, j].sum(axis=0), b)[0]
        # Template score at fixed velocity, scatter from circular shifts.
        wa = pat @ f[:, j, band].T
        wb = (pat**2) @ v[:, j, band].sum(axis=0)
        wz, ws, w0 = stats(wa.sum(axis=1), wb)
        werr = np.sqrt(wb[0]) * max(1, ws) / (pat[0] @ (M[band][:, band] @ pat[0]))
        k = z.argmax()
        print(
            "%d  max %.1f %5.2f (%6.2f +/- %5.2f) %s  neg %5.2f mad %.2f med %.2f  water %.2f +/- %.2f z %.2f %s"
            % (
                j,
                grid[k],
                z[k],
                flux[k],
                err[k],
                repeat[k],
                z.min(),
                scale,
                zero,
                wz[0] * werr,
                werr,
                wz[0],
                np.round(wa[0] / np.sqrt(wb[0]), 2),
            )
        )
        # Linear superposition of one fake at a time; same masks, weights and noise.
        # Need all 3 individual responses for repeatability. Use stored projection
        # for each dither instead of dividing up the response by exposure length.
        gain = np.array(
            [((G @ response(p["H"][j])) @ I.T).toarray() / unit(inj) for p in data]
        )
        need = (
            (threshold - z[:, None])
            * (np.sqrt(b) * max(1, scale))[:, None]
            / np.maximum(1e-30, gain.sum(axis=0))
        )
        for t in range(3):
            need = np.maximum(need, -a[t, :, None] / np.maximum(1e-30, gain[t]))
        assert (gain[:, nearby] > 0).all()
        need = np.min(np.where(nearby, need, np.inf), axis=0).clip(0)
        lim = np.quantile(need, 0.90, method="higher")
        level = 5 * np.median(err)
        # Recovered flux at nearest grid point, without subtracting the real residual.
        g = np.abs(grid[:, None] - inj).argmin(axis=0)
        rec = flux[g] + level * gain.sum(axis=0)[g, np.arange(len(g))] / atten[
            g
        ] * unit(grid[g])
        out.append(
            dict(
                z=z,
                err=err,
                rep=repeat,
                raw=zn,
                a=a / np.sqrt(b),
                scale=scale,
                zero=zero,
                split=pp / np.sqrt(b),
                share=pa,
                wz=wz,
                werr=werr,
                wa=wa[0] / np.sqrt(wb[0]),
                lim=lim,
                need=need,
                level=level,
                rec=rec,
                core=core,
                ns=counts[:, j].sum() / 3 / len(lam) * 8,
            )
        )
    np.savez(
        f"work/results_{variant}{obj}.npz",
        **{k: np.array([r[k] for r in out]) for k in out[0]},
    )


if __name__ == "__main__":
    for i in range(3):
        extract(i, sys.argv[1] if len(sys.argv) > 1 else "main")

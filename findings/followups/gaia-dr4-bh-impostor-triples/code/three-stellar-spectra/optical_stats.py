"""Predicted velocities and wavelength-block tests for TIC 445479192."""

from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
C = 299792.458
LOW = np.r_[5030:5330:20, 6350:6530:20, 6590:6770:20]
BLUE = LOW < 5500
DELTA = np.arange(-100.0, 101.0, 2.0)
CENTRE = 50
VELOCITY = np.arange(-900.0, 901.0, 2.0)


def require(condition, message):
    if not condition:
        raise ValueError(message)


def table(name):
    return np.genfromtxt(
        HERE / f"optical_{name}.csv",
        delimiter=",",
        names=True,
        dtype=None,
        encoding="utf-8",
        comments=None,
    )


def verify_forecasts(f, exact_epochs=None):
    """Check all six-decimal forecasts at the supplied TCB epochs."""
    require(
        len(f) == 9 and np.array_equal(f["visit"], np.repeat([1, 2, 3], 3)),
        "Expected three visits of three exposures",
    )
    require(len(set(f["LMJM"])) == 9, "Duplicate exposure")
    t = f["tTCB"] if exact_epochs is None else exact_epochs
    period, e, epoch = (
        44.76414033898615,
        0.6306342767671891,
        2739.375 - 3.793978629410695,
    )
    omega = np.deg2rad(70.75693566002346)
    gamma, ka = -19.19847434662317, 72.59060321142917
    h, kb, kc = 43.023575099786, 128.98834953434076, 129.74082633304843

    def outer(correction):
        n = 2 * np.pi * (t - epoch) / (period + correction)
        E = n.copy()
        for _ in range(14):
            E -= (E - e * np.sin(E) - n) / (1 - e * np.cos(E))
        nu = np.arctan2(np.sqrt(1 - e * e) * np.sin(E), np.cos(E) - e)
        w = omega + n * correction / period
        return np.cos(nu + w) + e * np.cos(w)

    p = ((t - 2738.4881133551944) * 0.8708406937657577 - 0.24269842) % 1
    s, d = np.sin(2 * np.pi * p), np.cos(4 * np.pi * p)
    u, r = outer(0.1227), outer(0.0)
    q = dict(
        ph=p,
        sine=s,
        u0=r,
        uPrec=u,
        A=gamma + ka * u,
        B=gamma - h * u + kb * s,
        C=gamma - h * u - kc * s,
        Aflat=gamma + ka * r,
        Bflat=gamma - h * r + kb * s,
        Cflat=gamma - h * r - kc * s,
        Aca=-9.023350758701447 + 71.29194582294724 * u,
        Bca=-7.284733565611102 - h * u + kb * s,
        Cca=-7.284733565611102 - h * u - kc * s,
        Bstill=gamma + kb * s,
        Cstill=gamma - kc * s,
        red=gamma - h * u + 129.4 * abs(s),
        redca=-35.2 - 61.7 * u + 158.1 * abs(s),
        doubleca=65.6 - 58.7 * u - 72.7 * d,
        backdouble=78.6 - 76.1 * d,
    )
    for k, expected in q.items():
        # A rounded epoch differs from the original by up to 0.0432 s.
        tolerance = 4e-6 if k in ("ph", "sine", "u0", "uPrec") else 6e-4
        if exact_epochs is not None:
            tolerance = 5.1e-7
        np.testing.assert_allclose(f[k], expected, atol=tolerance, rtol=0, err_msg=k)


def metrics(S, F):
    """Compute coefficient, delete-block error, ratio, arm signs and least deletion."""
    total, norm = S.sum(axis=-1), F.sum(axis=-1)
    coef = total / norm
    leave = (total[..., None] - S) / (norm[..., None] - F)
    jk = leave.std(axis=-1) * np.sqrt(S.shape[-1] - 1)
    positive = (S[..., BLUE].sum(axis=-1) > 0) & (S[..., ~BLUE].sum(axis=-1) > 0)
    return coef, jk, coef / jk, positive, leave.min(axis=-1)


def tail(S):
    """One sign per block shared across its exposures. Include the observed score."""
    mat = np.atleast_2d(S)
    rng = np.random.default_rng(505476)
    count = np.ones(len(mat), dtype=int)
    for k in range(0, 199999, 4096):
        flips = rng.integers(0, 2, (min(4096, 199999 - k), len(LOW)), dtype=np.int8)
        count += (flips.astype(float) @ mat.T <= 0).sum(axis=0)
    return count / 200000.0


def exact_tail(s):
    """Count sign configurations at least as large as observed, including ties."""

    def sums(x):
        a = np.zeros(1)
        for k in x:
            a = np.r_[a, a + k]
        return a

    n = len(s) // 2
    a, b = sums(s[:n]), np.sort(sums(s[n:]))
    return int(np.searchsorted(b, -a, side="right").sum()), 2 ** len(s)


def coarsen(s, size):
    """Merge adjacent blocks within each of the three spectral intervals."""
    return np.array(
        [
            s[i : min(i + size, stop)].sum()
            for start, stop in ((0, 15), (15, 24), (24, 33))
            for i in range(start, stop, size)
        ]
    )


def gates(z, arms, leave, peak, p):
    return (z >= 3.5) & arms & (leave > 0) & (abs(peak) <= 35) & (p <= 0.0025)


def summarize(S, F):
    """Offset is used only as a veto. The reported amplitude uses offset zero."""
    require(S.shape == F.shape == (len(LOW), len(DELTA)), "Unexpected block dimensions")
    require(
        np.isfinite(S).all() and np.isfinite(F).all() and np.all(F > 0),
        "A block lacks a finite signal or positive template norm",
    )
    s, f = S[:, CENTRE], F[:, CENTRE]
    coef, jk, z, arms, leave = metrics(s, f)
    score = S.sum(axis=0) / np.sqrt(F.sum(axis=0))
    peak = DELTA[np.argmax(score)]
    p = tail(s)[0]
    return dict(
        coef=coef,
        jk=jk,
        z=z,
        blue=s[BLUE].sum() / f[BLUE].sum(),
        red=s[~BLUE].sum() / f[~BLUE].sum(),
        least=leave,
        positive=int(sum(s > 0)),
        offset_kms=int(peak),
        p=p,
        passes=int(gates(z, arms, leave, peak, p)),
    )


def subset(S, F, mask):
    """Diagnostic coefficient and local peak using only selected blocks."""
    a, b = S[mask], F[mask]
    s, f = a[:, CENTRE], b[:, CENTRE]
    leave = (s.sum() - s) / (f.sum() - f)
    return (
        s.sum() / f.sum(),
        leave.std() * np.sqrt(len(s) - 1),
        int(DELTA[np.argmax(a.sum(axis=0) / np.sqrt(b.sum(axis=0)))]),
    )

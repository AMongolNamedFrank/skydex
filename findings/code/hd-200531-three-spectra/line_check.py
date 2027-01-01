"""Independent line-profile checks for HD 200531. See line_notes.md."""

import os

for name in ("OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "OMP_NUM_THREADS"):
    os.environ[name] = "1"
import argparse
from pathlib import Path
import numpy as np
import pandas as pd
from scipy.optimize import least_squares, nnls
from scipy.signal import find_peaks

np.set_printoptions(suppress=True, precision=3)
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument(
    "--spectra",
    type=Path,
    default=Path("raw"),
    help="Directory containing Gaia epoch spectra for HD 200531 and 18 Sco, in CSV.gz format.",
)
args = parser.parse_args()


def load(source):
    d = pd.read_csv(args.spectra / f"{source}.csv.gz")
    if not d.source_id.eq(source).all() or not d.transit_id.is_unique:
        raise ValueError(f"Check source and transit identifiers for {source}")
    return d.loc[(~d.is_contaminated) & (d.deblended_ccds == 0)]


d = load(1868150077570725504).sort_values("obs_time_rv")
t = d.obs_time_rv.to_numpy()
g = np.cumsum(np.r_[0, np.diff(t) > 1])


def parse(arr):
    return np.stack(
        [np.fromstring(s[1:-1].replace("null", "nan"), sep=",") for s in arr]
    )


y = 1 - parse(d.flux)
err = parse(d.flux_error)
assert y.shape == (60, 961)
valid = np.isfinite(y + err) & (err > 0) & (err < 0.06)
w = 846 + 0.025 * np.arange(y.shape[1])
ca = np.array([850.035, 854.444, 866.452])
dv = 299792.458 * np.log(w / ca[:, None])
print(
    "samples",
    len(t),
    "epochs",
    len(np.unique(g)),
    "missing",
    np.sum(~valid),
    "close to Ca",
    np.sum(~valid[:, np.min(abs(dv), axis=0) < 210]),
)


def proj(xx):
    z = np.column_stack([xx**k for k in range(3)])
    return np.eye(len(xx)) - z @ np.linalg.pinv(z)


def search(data, title):
    # Least squares fractional variance explained by a sinusoid in each pixel, summed over pixels
    x = t - np.mean(t)
    fr = np.arange(0.004, 1.0, 1 / (20 * np.ptp(t)))
    Q = np.linalg.qr(np.ones((len(t), 1)))[0]
    print(title)
    for order in range(3):
        scores = []
        R = data - Q @ (Q.T @ data)
        C = R @ R.T
        for f in np.array_split(fr, 40):
            wave = np.exp(2j * np.pi * f[:, None] * x)
            A = np.stack([wave.real, wave.imag], axis=-1)
            A = A - Q @ (Q.T @ A)
            scores.extend(
                np.trace(
                    np.linalg.solve(
                        A.transpose(0, 2, 1) @ A, A.transpose(0, 2, 1) @ C @ A
                    ),
                    axis1=1,
                    axis2=2,
                )
                / np.trace(C)
            )
        j = np.argmax(scores)
        peaks = find_peaks(scores, distance=19)[0]
        best = sorted(peaks, key=lambda i: -scores[i])[:4]
        print(
            "  periods in days, in descending order of power",
            " ".join(f"{1/fr[i]:.6f}" for i in best),
        )
        wave = np.exp(2j * np.pi * fr[j] * x)
        Q = np.linalg.qr(np.column_stack([Q, wave.real, wave.imag]))[0]


# Fit independent velocities for all three stars for one calcium line at a time.
# Two sinusoids and first harmonic of longer cycle. Use earlier periods,
# phases only for seeding and ease of reading. No sign constraints.
def design(t):
    x = (t - 2400) * 2 * np.pi / 3.053455 + 2.23206
    z = (t - 2400) * 2 * np.pi / 53.27075 + 0.42062
    return np.stack(
        [
            np.ones(len(t)),
            np.cos(x),
            np.sin(x),
            np.cos(z),
            np.sin(z),
            np.cos(2 * z),
            np.sin(2 * z),
        ],
        axis=1,
    )


D = design(t)
initial = np.array(
    [
        [-22, 73, 0, -25, 0, 0, 0, 16, 0.20, 0.05],
        [-22, -86, 0, -25, 0, 0, 0, 16, 0.09, 0.02],
        [-20, 0, 0, 48, 0, 0, 0, 25, 0.14, 0.05],
    ]
)


def fit(ln, letters="ABC", subset=t < 3000, hold=None):
    choose = ["ABC".index(s) for s in letters]
    p = initial[choose].copy()
    free = np.ones_like(p, dtype=bool)
    if hold:
        for i, s in enumerate(letters):
            if s in hold:
                free[i, 3:7] = False
                p[i, 3:7] = 0
    lo = np.tile([-170] * 7 + [9, 0, 0], (len(p), 1))
    hi = np.tile([170] * 7 + [70, 0.55, 0.35], (len(p), 1))
    ix = (abs(dv[ln]) < 210) & valid.all(0)
    v = dv[ln, ix]
    H = proj(v / 210)
    obs = y[:, ix] @ H

    def ev(a, sel):
        p[free] = a
        u = D[sel] @ p[:, :7].T
        offset = v[None, None, :] - u[:, :, None]
        s, h, b = p[:, 7:, None].transpose(1, 0, 2)
        core = np.exp(-0.5 * (offset / s) ** 2)
        wing = np.exp(-0.5 * (offset / 60) ** 2)
        flux = (core * h + wing * b).sum(axis=1)
        diff = flux @ H - obs[sel]
        return diff, offset, core, wing, s, h, b

    def obj(a):
        return ev(a, subset)[0].ravel()

    def jac(a):
        _, z, c, m, s, h, b = ev(a, subset)
        df = z * (c * h / s**2 + m * b / 60**2)
        J = np.concatenate(
            [
                D[subset, None, :, None] * df[:, :, None, :],
                np.stack([c * h * z * z / s**3, c, m], axis=2),
            ],
            axis=2,
        )
        return (J[:, free] @ H).transpose(0, 2, 1).reshape(-1, free.sum())

    opt = least_squares(
        obj, p[free], jac=jac, x_scale="jac", bounds=(lo[free], hi[free]), max_nfev=100
    )
    if not opt.success:
        print("NONCONVERGED", ln, letters, hold, opt.message)
    r = ev(opt.x, np.ones_like(t, dtype=bool))[0]
    loss = (r * r).sum(1)
    return p, loss


print(
    "\nSequential frequency search. Each row removes the leading term of the previous row."
)
for name, band in [
    ("Calcium", np.min(abs(dv), axis=0) < 210),
    ("Other", np.min(abs(dv), axis=0) > 310),
]:
    mask = band & valid.all(axis=0)
    search(y[:, mask] @ proj(w[mask] - 858), name + " pixels " + str(mask.sum()))
late = t >= 3000
print(
    "\nVelocity coefficients in km/s. Rows are A, B and C. Columns give the constant, then the cosine and sine for the fast term, slow term and second harmonic of the slow term."
)
for ln in range(3):
    print("Calcium line", ca[ln], "nm")
    p, loss = fit(ln)
    for sample, subset in [
        ("Early", ~late),
        ("Late", late),
        ("Three CCDs", d.combined_ccds.values == 3),
        ("All", t > 0),
    ]:
        est, res = fit(ln, subset=subset)
        print(sample, subset.sum(), "transits")
        print(est[:, :7])
    print("Predicted late sum of squared residuals")
    print("  Three components", round(loss[late].sum(), 5))
    for label, hold in [
        ("AB", None),
        ("AC", None),
        ("BC", None),
        ("ABC", "AB"),
        ("ABC", "C"),
        ("ABC", "B"),
    ]:
        base, L = fit(ln, label, hold=hold)
        delta = np.bincount(g[late] - g[late].min(), (L - loss)[late])
        title = (
            "Two components seeded with " + label
            if hold is None
            else "No slow term for " + hold
        )
        print(
            f"  {title}  {L[late].sum():.5f}  groups favoring full model {sum(delta>0)}/{len(delta)}  minimum gain omitting one group {delta.sum()-delta.max():.5f}"
        )
print("\nWeak lines selected in 18 Sco")
R = 299792.458
s = load(4345775217221821312)
f = 1 - np.nanmedian(parse(s.flux), 0)


def refine(i):
    l, z, r = f[i - 1 : i + 2]
    return w[i] + 0.025 * 0.5 * (l - r) / (l - 2 * z + r)


broad = np.array([refine(np.argmax(f * (abs(v) < 80))) for v in dv])
offset = np.median(R * np.log(broad / ca))
pk = find_peaks(f, distance=30, prominence=0.045)[0]
lines = np.array(
    [
        refine(i) * np.exp(-offset / R)
        for i in pk
        if (abs(dv[:, i]) > 450).all() and 846.7 < w[i] < 869.3
    ]
)
print("Rest wavelengths in nm", lines)
p, _ = fit(0)
V = D @ p[:, :7].T

for a, l in enumerate("ABC"):
    far = np.min(abs(V[:, a, None] - np.delete(V, a, 1)), axis=1) > 80
    print(
        f"Component {l} was isolated by >80 km/s in {sum(far)} transits ({sum(far&late)} late)"
    )
# Fit arbitrary independent velocities, widths and depths to the first Ca line each transit.
# Minimize over pairwise combinations on wide lattice, refine 3 best distinct velocities.
v = dv[0, abs(dv[0]) < 210]
H = proj(v / 210)
x = y[:, abs(dv[0]) < 210] @ H
c, wid = [
    q.ravel()
    for q in np.meshgrid(np.arange(-168.0, 169.0, 7), [13.0, 21.0, 30.0, 44.0, 60.0])
]
G = np.exp(-0.5 * ((v[None, :] - c[:, None]) / wid[:, None]) ** 2) @ H
G /= np.linalg.norm(G, axis=1)[:, None]
r = G @ G.T
pairs = []
for yy in x:
    a = G @ yy
    A = a[:, None]
    B = a[None, :]
    z = (A * A + B * B - 2 * r * A * B) / np.maximum(1 - r * r, 1e-8)
    z[(A <= r * B) | (B <= r * A)] = -np.inf

    def obj(p):
        m = p.reshape(2, 3)
        return (
            m[:, 2] @ np.exp(-0.5 * ((v[None, :] - m[:, :1]) / m[:, 1:2]) ** 2) @ H - yy
        )

    cand = []
    for attempt in range(3):
        i, j = np.unravel_index(z.argmax(), z.shape)
        start = np.array([[c[k], wid[k], 0.15] for k in (i, j)]).ravel()
        sol = least_squares(obj, start, bounds=([-200, 9, 0] * 2, [200, 80, 0.65] * 2))
        if not sol.success:
            print("Fit did not converge", sol.message)
        cand.append((sol.cost, sol.x.reshape(2, 3)))
        z[(abs(c[:, None] - c[i]) < 24) & (abs(c[None, :] - c[j]) < 24)] = -np.inf
        z[(abs(c[:, None] - c[j]) < 24) & (abs(c[None, :] - c[i]) < 24)] = -np.inf
    pair = min(cand, key=lambda q: q[0])[1]
    pairs.append(pair[pair[:, 2].argsort()[::-1]])
pairs = np.array(pairs)

xp = R * np.log(w / lines[:, None])
iv = [abs(vv) < 190 for vv in xp]
late = t >= 3000
group = g[late] - g[late].min()
# Use nonnegative strengths fit on each line separately, early spectra only.


def test(U, width):
    lp = []
    shape = []
    for j, mask in enumerate(iv):
        xx = []
        yy = []
        for i in range(len(t)):
            h = mask & valid[i]
            xxv = xp[j, h]
            pr = proj(xxv / 190)
            xx.append(pr @ np.exp(-0.5 * ((xxv[:, None] - U[i]) / width[i]) ** 2))
            yy.append(pr @ y[i, h])
        coeff = nnls(
            np.concatenate(xx[: sum(~late)]), np.concatenate(yy[: sum(~late)])
        )[0]
        loss = np.array([np.sum((a @ coeff - b) ** 2) for a, b in zip(xx, yy)])
        lp.append(loss)
        shape.append(coeff)
    return np.array(lp), np.array(shape)


U2 = pairs[:, :, 0]
W2 = pairs[:, :, 1]
W3 = np.tile([22, 24, 31], (len(t), 1))
l3, k3 = test(V, W3)
print("Line depths fitted on early transits, in thousandths, for A, B and C", k3 * 1e3)
print("Three components, late loss", round(l3[:, late].sum(), 5))


def compare(name, U, W):
    l, k = test(U, W)
    delta = np.bincount(group, (l - l3)[:, late].sum(0))
    print(
        f"{name}, late loss {l[:,late].sum():.5f}, gain {delta.sum():.5f}, groups favoring three {sum(delta>0)}/{len(delta)}, minimum gain omitting one group {delta.sum()-delta.max():.5f}"
    )


compare("Ca binary free widths", U2, W2)
compare("Ca binary common widths", U2, W3[:, [0, 2]])
for pair in [[0, 1], [0, 2], [1, 2]]:
    compare("Using only " + "".join("ABC"[k] for k in pair), V[:, pair], W3[:, pair])


# A generous comparison learns each line's depth separately for BOTH stars PER EXPOSURE.
# Compare to three independently refitted amplitudes, and to early-fixed three.
def oracle(U, W):
    loss = np.zeros(len(t))
    for j, mask in enumerate(iv):
        for i in np.flatnonzero(late):
            h = mask & valid[i]
            xxv = xp[j, h]
            pr = proj(xxv / 190)
            X = pr @ np.exp(-0.5 * ((xxv[:, None] - U[i]) / W[i]) ** 2)
            loss[i] += nnls(X, pr @ y[i, h])[1] ** 2
    return loss


a = oracle(U2, W2)
b = oracle(U2, W3[:, [0, 2]])
c3 = oracle(V, W3)
print(
    f"Line depths refitted for every later spectrum. Two components with free widths {a.sum():.5f}, with fixed widths {b.sum():.5f}, three components {c3.sum():.5f}."
)

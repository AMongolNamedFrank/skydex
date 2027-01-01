"""Recheck the weak WISE timing test on TIC 368334842."""

from pathlib import Path
import numpy as np
import pandas as pd
from ground_predict import predict

ROOT = Path(__file__).resolve().parent


def loss(d, col, ld=-0.08):
    b = 0.53
    u = (d.x.values - d[col].values) / 86400.0 / 0.1368
    y = np.sqrt(b * b + (1 - b * b) * np.minimum(1.0, u * u))
    lens = lambda v: np.arccos(v) - v * np.sqrt(np.maximum(0.0, 1.0 - v * v))
    return (lens(y) / lens(b) * (1 + ld * (y * y - b * b)))[:, None] * np.eye(2)[
        d.j.to_numpy()
    ]


NMS = "clock cat line quad cubic quartic unshifted".split()


def score(d, y, w, ld=-0.08, detail=False):
    # A held WISE visit receives no fitted depth from any of its own measurements.
    # Remove the per-visit flux zero point from both data and predictions.
    u, g = np.unique(d.g, return_inverse=True)
    Z = np.arange(len(u))[:, None] == g
    center = lambda q: q - ((Z * w).dot(q) / (Z @ w)[:, None])[g]
    y = y.reshape(len(d), -1)
    y = center(y)
    ans = {}
    for k in NMS + ["flat"]:
        model = np.zeros((len(d), 2)) if k == "flat" else center(loss(d, k, ld))
        M = (model.T * w) @ model
        V = (model.T * w) @ y
        rec = np.zeros_like(y)
        for mask in Z:
            a = model[mask]
            b = a.T * w[mask]
            dep = np.linalg.pinv(M - b @ a) @ (V - b @ y[mask])
            rec[mask] = a @ dep
        cost = (y - rec) ** 2 * w[:, None]
        ans[k] = [cost.sum(0), np.linalg.pinv(M) @ V, Z @ cost]
    return ans


def combined(s, t):
    return {k: 0.5 * (s[k][0] - s["clock"][0] + t[k][0] - t["clock"][0]) for k in s}


def gate(s, t):
    g = combined(s, t)
    d = -np.vstack([s["clock"][1], t["clock"][1]])
    return (
        (d.min(0) > 0.055)
        & (d.max(0) < 0.24)
        & (g["line"] >= 5)
        & (g["unshifted"] >= 4)
        & (g["flat"] > 45)
        & (g["quad"] >= 6)
        & (g["cat"] >= -4)
        & (s["line"][0] > s["clock"][0])
        & (t["line"][0] > t["clock"][0])
    )


def run():
    frame = pd.read_csv(ROOT / "wise_visits.csv")
    pars = pd.read_csv(ROOT / "ground_parameters.csv")
    q = pars.loc[pars.source == 9872439].iloc[0, 1:].to_numpy()
    t = predict(frame.pred, frame.j, q)
    np.testing.assert_allclose(frame.clock, t, atol=0.00005, rtol=0.0)

    def analyze(ld=-0.08, drop=None):
        ans = []
        for b in [1, 2]:
            d = frame[frame.band == b]
            if drop is not None:
                d = d[d.g != drop]
            idx = loss(d, "clock", ld)
            assert (
                d.g.nunique() >= 13 and len(d) >= 225 and min((idx > 0.10).sum(0)) >= 10
            )
            s = score(d, d.y.to_numpy(), d.w.to_numpy(), ld)
            ans.append(s)
            if drop is None:
                print("W" + str(b), "depths", -s["clock"][1].ravel())
        a, b = ans
        g = combined(a, b)
        return dict(
            omit=drop,
            ld=ld,
            passed=gate(a, b).item(),
            **{k: v.item() for k, v in g.items()}
        )

    rows = [analyze(ld) for ld in [-0.08, -0.29, 0.10]]
    assert (
        rows[0]["passed"]
        and abs(rows[0]["line"] - 6.40) < 0.01
        and rows[0]["cat"] < 4.0
    )
    print(pd.DataFrame(rows).round(2).to_string(index=False))
    om = pd.DataFrame([analyze(drop=k) for k in range(24)])
    print(om[["line", "cat", "flat", "unshifted", "quad"]].agg(["min", "max"]).round(2))


if __name__ == "__main__":
    run()

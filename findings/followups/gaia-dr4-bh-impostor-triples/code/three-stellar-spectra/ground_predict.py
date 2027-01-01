"""Independent check of the actual eclipse predictions used by ground.py.

The inputs are trial elements determined from observations before access
to the Sky Patrol fluxes. No ground measurements are used to set them.
"""

from pathlib import Path
import numpy as np
import pandas as pd
import argparse

ROOT = Path(__file__).resolve().parent


def predict(t, j, q):
    p, e, t0, w, h, a, b, c = q
    f = (t - t0) / p
    m = (f - np.rint(f)) * 2 * np.pi
    E = m + e * np.sin(m)
    for _ in range(10):
        E -= (E - e * np.sin(E) - m) / (1.0 - e * np.cos(E))
    w = np.deg2rad(w)
    y = np.sin(w) * (np.cos(E) - e) + np.cos(w) * np.sqrt(1.0 - e**2) * np.sin(E)
    return (
        -p * 86400 * h * np.sqrt(1.0 - e**2) / (2 * np.pi * 299792.458) * y
        + a
        + b * j
        + c * (t - 4400.0) / 1000.0
    )


def check(f, p):
    est = predict(f.epoch, f.j, p)
    print(len(f), "epochs, peak difference (s)", np.max(abs(f.clock - est)))
    np.testing.assert_allclose(f.clock, est, rtol=0.0, atol=0.0002)


def run(dynamic=True):
    for row in pd.read_csv(ROOT / "ground_parameters.csv").itertuples(index=False):
        f = pd.read_csv(ROOT / f"ground_{row.source}_epochs.csv")
        print(row.source, end=" ")
        check(f, row[1:])
    if dynamic:
        from past_orbit import check as integrate

        d = pd.read_csv(ROOT / "ground_9016652_epochs.csv").rename(
            columns={"epoch": "pred", "j": "ecl"}
        )
        x = pd.read_csv(
            ROOT / "past_elements.csv", float_precision="round_trip"
        ).values[0]
        calc, _, _ = integrate(x, d)
        print(
            9016652, len(d), "epochs, peak difference (s)", np.max(abs(d.clock - calc))
        )
        np.testing.assert_allclose(calc, d.clock, rtol=0.0, atol=0.2)


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--skip-integration", action="store_true")
    run(not p.parse_args().skip_integration)

"""Plot three calcium profiles. No model is subtracted from the data."""

import argparse
from datetime import datetime, timedelta
from pathlib import Path
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy.ndimage import gaussian_filter1d
import template_check as tc

root = tc.HERE
peaks = pd.read_csv(root / "template_visits.csv")
examples = [12, 48, 55]
v = np.arange(-170.0, 131.0)


def profiles():
    flux = np.vstack([tc.read(tc.sid, tag)[1] for tag in ("discover", "confirm")])
    d = {"rv": v}
    for i in examples:
        y = flux[i]
        ok = np.isfinite(y)
        stack = [
            np.interp(l * np.exp(np.arange(-350.0, 311.0) / tc.C), tc.w[ok], 1 - y[ok])
            for l in tc.lam
        ]
        mean = np.mean(stack, axis=0)
        d[f"visit{i}"] = (gaussian_filter1d(mean, 5) - gaussian_filter1d(mean, 37))[
            180:481
        ]
    return pd.DataFrame(d)


def draw(df, output):
    bg = "#0b1621"
    ink = "#eff6fa"
    faint = "#a4bbcb"
    colors = ["#73dbea", "#ffb96b", "#eb98c2"]
    fig = plt.figure(figsize=(10.8, 6.45), facecolor=bg)
    fig.text(0.055, 0.907, "HD 200531", color=ink, weight="bold", size=21)
    fig.text(0.947, 0.917, "Gaia DR4   /   RVS", color=faint, ha="right", size=12)
    fig.text(
        0.055,
        0.838,
        "Three stars leave their marks in the calcium lines",
        color=ink,
        size=15,
    )
    for k, j in enumerate(["A", "B", "C"]):
        fig.text(
            0.703 + 0.093 * k, 0.838, "●  " + j, color=colors[k], weight="bold", size=13
        )
    for n, i in enumerate(examples):
        row = peaks.iloc[i]
        y = df[f"visit{i}"]
        ax = fig.add_axes([0.245, 0.613 - n * 0.202, 0.70, 0.18], facecolor="none")
        ax.set_xlim(-170, 130)
        ax.set_ylim(-0.052, 0.105)
        for t in range(-150, 121, 50):
            ax.axvline(t, color="#243646", lw=0.72)
        ax.axhline(0, color="#436077", lw=0.8)
        ax.fill_between(v, 0, y, color="#274358", alpha=0.74)
        ax.plot(v, y, color=ink, lw=1.65)
        for vel, c, l in zip(row[["vA", "vB", "vC"]], colors, "ABC"):
            ax.plot([vel, vel], [-0.047, 0.07], color=c, linestyle=(0, (2, 2)), lw=1.45)
            ax.text(
                vel, 0.074, l, ha="center", va="bottom", size=11, color=c, weight="bold"
            )
        ax.spines[:].set_visible(False)
        ax.spines["bottom"].set_visible(True)
        ax.spines["bottom"].set_color("#577082")
        ax.tick_params(length=0, colors=faint, labelsize=10, pad=7)
        ax.set_xticks(np.arange(-150, 121, 50))
        ax.set_yticks([])
        if n < 2:
            ax.set_xticklabels([])
        dt = datetime(2010, 1, 1) + timedelta(days=float(row.t))
        fig.text(
            0.055,
            0.702 - n * 0.202,
            dt.strftime("%d %b %Y"),
            color=ink,
            weight="bold",
            size=13,
        )
        fig.text(
            0.055,
            0.656 - n * 0.202,
            "Early fit" if not n else "Later test",
            color=faint,
            size=11,
        )
    fig.text(0.6, 0.11, "Radial velocity  (km/s)", color=ink, ha="center", size=11)
    fig.text(
        0.055,
        0.04,
        "White curves show filtered absorption. Dashes mark the velocities from the early model.",
        color=faint,
        size=11,
    )
    fig.savefig(output, dpi=160, pil_kwargs={"quality": 95})
    plt.close(fig)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--spectra", type=Path)
    parser.add_argument("--verify", action="store_true")
    parser.add_argument("--output", default="calcium.webp")
    args = parser.parse_args()
    if args.spectra:
        tc.RAW = args.spectra
        df = profiles()
        if args.verify:
            np.testing.assert_allclose(
                df, pd.read_csv(root / "calcium.csv"), atol=1.0e-7
            )
            print("Observed calcium profiles reproduced.")
        else:
            df.to_csv(root / "calcium.csv", index=False, float_format="%.9g")
    else:
        df = pd.read_csv(root / "calcium.csv")
    if not args.verify:
        draw(df, args.output)

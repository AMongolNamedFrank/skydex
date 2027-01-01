"""Make the velocity figure from measured profiles, original CCF bounds and the Gaia DR3 orbit."""

from pathlib import Path
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
import numpy as np
from PIL import Image
import pandas as pd
import orbit

HERE = Path(__file__).resolve().parent
PAPER = "#FCFBF7"
INK = "#1B2939"
DIM = "#465667"
RULE = "#CBD0D1"
COLORS = ["#006886", "#6D4BA3", "#B4480B"]


def draw(destination):
    plt.rcParams.update(
        {
            "axes.facecolor": PAPER,
            "figure.facecolor": PAPER,
            "font.family": "DejaVu Sans",
            "font.size": 12,
            "axes.labelcolor": INK,
            "text.color": INK,
            "xtick.color": DIM,
            "ytick.color": DIM,
            "axes.edgecolor": RULE,
            "axes.spines.top": False,
            "axes.spines.right": False,
            "axes.spines.left": False,
            "axes.linewidth": 0.8,
            "xtick.direction": "out",
            "ytick.major.size": 0,
            "xtick.major.size": 3,
            "xtick.labelsize": 11.5,
            "ytick.labelsize": 11.5,
            "xtick.major.pad": 5,
            "ytick.major.pad": 6,
            "axes.labelpad": 6,
        }
    )

    def read(name):
        return pd.read_csv(HERE / (name + ".csv"))

    raw = read("profiles")
    obs = (
        read("visits")
        .merge(read("blind_peaks"))
        .merge(orbit.reconstruct(read("forecast"))[["dp_id", "orb_phase"]])
    )
    old = read("previous").set_index("m")
    fig = plt.figure(figsize=(9.2, 8.35), dpi=170)
    legend = [
        Line2D([], [], color=c, linestyle="none", marker=mk, ms=8, label=label)
        for c, mk, label in zip(
            COLORS, ("o", "s", "D"), ("Star A", "Star B", "Third star (C)")
        )
    ]
    fig.legend(
        handles=legend,
        frameon=False,
        ncol=3,
        loc="upper center",
        bbox_to_anchor=(0.526, 0.992),
        handlelength=0.98,
        handletextpad=0.43,
        columnspacing=2.1,
        fontsize=13.0,
    )
    for k, m in enumerate([0, 5]):
        ax = fig.add_axes([0.125, 0.741 - 0.172 * k, 0.84, 0.159])
        d = obs.set_index("m").loc[m]
        x = raw.velocity.to_numpy()
        y = raw["spec%02d" % m].to_numpy() * 100
        ax.set(
            xlim=(-145, 110),
            ylim=(-0.53, 6.7),
            xticks=[-120, -80, -40, 0, 40, 80],
            yticks=[0, 2, 4],
        )
        ax.spines["bottom"].set_visible(k == 1)
        ax.tick_params(axis="x", bottom=k == 1, labelbottom=k == 1)
        ax.axvspan(old.loc[m, "low"], old.loc[m, "high"], color="#F5E5CE", lw=0)
        ax.axhline(0, color=RULE, lw=0.8)
        ax.plot(x, y, color=INK, lw=1.6, solid_joinstyle="round")
        ax.text(
            0.985,
            0.965,
            "HARPS\n" + ("14 Feb 2015" if k == 0 else "8 Apr 2015"),
            color=DIM,
            transform=ax.transAxes,
            ha="right",
            va="top",
            fontsize=10.9,
            linespacing=1.35,
        )
        for c, key in zip(COLORS, "abc"):
            v = d["v" + key]
            ax.text(
                v,
                100 * d["h" + key] + 0.31,
                key.upper(),
                ha="center",
                va="bottom",
                color=c,
                weight="bold",
                fontsize=12,
            )
        if k == 0:
            ax.text(
                old.loc[m, "guess"],
                6.43,
                "2015 window",
                ha="center",
                va="top",
                color="#835122",
                fontsize=10.4,
            )
        if k == 1:
            ax.set_xlabel("Radial velocity (km/s)")
    fig.text(
        0.038,
        0.733,
        "Profile strength (×10⁻²)",
        ha="center",
        va="center",
        rotation=90,
        fontsize=12.4,
    )
    ax = fig.add_axes([0.125, 0.116, 0.84, 0.321])
    ax.set(
        xlim=(0, 1),
        ylim=(-126, 89),
        yticks=[-100, -50, 0, 50],
        xticks=np.linspace(0, 1, 6),
    )
    ax.set_xlabel("Phase of the 4.62-day orbit")
    ax.set_ylabel("Radial velocity (km/s)", fontsize=12.4)
    ax.grid(which="major", axis="y", color=RULE, lw=0.6)
    fine = np.linspace(0, 1, 1001)
    for y, c in zip(orbit.binary(fine), COLORS):
        ax.plot(fine, y, color=c, lw=1.6, alpha=0.83, zorder=2)
    d = obs.loc[obs.usable]
    for c, key, mk in zip(COLORS, "abc", "osD"):
        ax.scatter(
            d.orb_phase,
            d["v" + key],
            color=c,
            marker=mk,
            s=41 if key != "c" else 43,
            edgecolor=PAPER,
            linewidth=0.7,
            zorder=3,
        )
    fig.text(
        0.125,
        0.465,
        "FEROS and HARPS",
        fontsize=11.4,
        weight="bold",
        color=INK,
        va="bottom",
    )
    fig.text(
        0.965,
        0.465,
        "17 exposures on 15 nights",
        fontsize=11.4,
        color=DIM,
        ha="right",
        va="bottom",
    )
    fig.text(
        0.545,
        0.018,
        "Lines show the Gaia DR3 orbit. Each symbol marks a measured peak.",
        fontsize=10.6,
        color=DIM,
        ha="center",
        va="bottom",
    )
    fig.canvas.draw()
    img = Image.fromarray(np.asarray(fig.canvas.buffer_rgba())).convert("RGB")
    img.save(destination, format="WEBP", method=6, quality=94)
    plt.close(fig)


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser()
    parser.add_argument("output", nargs="?", type=Path, default=Path("velocities.webp"))
    draw(parser.parse_args().output)

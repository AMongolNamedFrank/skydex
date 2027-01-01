"""Plot measured line depths and the radial velocities of the 5.169-day pair."""

from pathlib import Path
import argparse
import numpy as np
import pandas as pd
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

root = Path(__file__).resolve().parent


def read(name):
    return pd.read_csv(root / (name + ".csv"))


def stack(cache):
    from spectral_review import FEROS, feros, vel, profile

    w, y, _ = feros(cache / FEROS)
    z = profile(w, y, s=35)
    assert z.shape == (118, 341)
    return pd.DataFrame({"velocity": vel, "mean": z.mean(axis=0)})


def draw(data, output):
    bg, grid, ink, faint = "#0b1621", "#283c4c", "#f0f5f8", "#acbfce"
    colors = ["#73dbea", "#ffb96b", "#eb98c2"]
    fig = plt.figure(figsize=(11, 6.45), facecolor=bg)
    text = fig.text
    text(0.056, 0.903, "HD 27562", size=22, color=ink, weight="bold")
    text(
        0.946,
        0.916,
        "ESO  /  FEROS     +     Gaia  /  RVS",
        ha="right",
        size=11,
        color=faint,
    )
    text(
        0.056,
        0.827,
        "Three stars in the spectrum of a visual double",
        size=16,
        color=ink,
    )

    def axes(left):
        ax = fig.add_axes([left, 0.243, 0.39, 0.423], facecolor="none")
        ax.spines[:].set_visible(False)
        ax.tick_params(colors=faint, length=0, labelsize=10, pad=7)
        ax.set_axisbelow(True)
        ax.grid(axis="y", color=grid, linewidth=0.8)
        return ax

    x = axes(0.086)
    y = axes(0.555)
    text(0.056, 0.727, "23 December 2012", color=ink, weight="bold", size=13)
    text(0.516, 0.727, "One orbit of the close pair", color=ink, weight="bold", size=13)
    v = data.velocity.to_numpy()
    a = data["mean"].to_numpy()
    x.set_xlim(-45, 90)
    x.set_ylim(-0.085, 0.237)
    x.set_xticks(np.arange(-40, 90, 20))
    x.set_yticks([-0.05, 0, 0.05, 0.1, 0.15, 0.2])
    x.axhline(0, color="#688094", lw=0.8)
    x.fill_between(v, 0, a, color="#244358")
    x.plot(v, a, color=ink, lw=2.0)
    for k, j in enumerate(read("feros").fit_velocity):
        peak = max(a[abs(v - j) < 4])
        x.plot([j, j], [peak + 0.009, peak + 0.03], color=colors[k], lw=1.6)
        x.text(
            j,
            peak + 0.036,
            "ABC"[k],
            color=colors[k],
            weight="bold",
            ha="center",
            size=12,
        )
    x.set_xlabel("Radial velocity  (km/s)", color=faint, labelpad=9, size=11)
    text(
        0.056, 0.093, "FEROS   /   Average of 118 absorption lines", color=ink, size=11
    )
    text(
        0.056,
        0.044,
        "Filtered depth, in units of the local continuum",
        color=faint,
        size=10,
    )
    p, s, c, g, q = read("orbit").to_numpy()[0]
    grid_t = np.linspace(0, p, 500)

    def orbit(d):
        return s * np.sin(d * 2 * np.pi / p) + c * np.cos(d * 2 * np.pi / p)

    early = read("earlyFits")
    late = read("lateResult").query("eligible")
    # Associate sorted independent measurements with sorted predictions only after the fit.
    expected = late[["a", "b", "c"]].to_numpy()
    ranks = expected.argsort(1).argsort(1)
    measured = np.take_along_axis(
        np.sort(late[["all1", "all2", "all3"]].to_numpy(), axis=1), ranks, axis=1
    )
    for k, j in enumerate(["a", "b"]):
        col = colors[k]
        y.plot(grid_t, g + orbit(grid_t) * [1, -1 / q][k], lw=1.9, color=col)
        y.scatter(
            (early.t - 2200) % p,
            early[j],
            s=42,
            zorder=4,
            edgecolors=bg,
            color=col,
            linewidths=0.9,
        )
        y.scatter(
            (late.t - 2200) % p,
            measured[:, k],
            color=bg,
            s=60,
            zorder=5,
            edgecolors=col,
            linewidths=1.7,
            marker="D",
        )
        y.text(
            2.54,
            [-62, 105][k],
            j.upper(),
            color=col,
            ha="center",
            size=12,
            weight="bold",
        )
    y.set_xlim(-0.12, p + 0.12)
    y.set_ylim(-70, 118)
    y.set_xticks(range(6))
    y.set_yticks([-50, -25, 0, 25, 50, 75, 100])
    y.set_xlabel("Days into the 5.169-day cycle", size=11, color=faint, labelpad=9)
    text(0.516, 0.093, "Gaia   /   Radial velocity in km/s", color=ink, size=11)
    text(
        0.516,
        0.044,
        "●  12 early visits       ◇  4 separated test visits",
        size=10,
        color=faint,
    )
    fig.savefig(output, dpi=160, pil_kwargs={"quality": 95})
    plt.close(fig)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cache", type=Path)
    parser.add_argument("--output", default="pair.webp")
    args = parser.parse_args()
    if args.cache:
        d = stack(args.cache)
        if (root / "profile.csv").exists():
            np.testing.assert_allclose(d, read("profile"), atol=1.0e-7)
        else:
            d.to_csv(root / "profile.csv", index=False, float_format="%.9g")
    else:
        d = read("profile")
    draw(d, args.output)

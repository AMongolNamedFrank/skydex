"""Single figure for RESULT.md."""

from search import grid, threshold, names
import matplotlib

matplotlib.use("Agg")
from matplotlib import pyplot as plt
import numpy as np

plt.rcParams.update(
    {
        "font.size": 10.5,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "axes.labelcolor": "#263745",
        "axes.edgecolor": "#acbac5",
        "text.color": "#182b39",
        "xtick.color": "#415565",
        "ytick.color": "#415565",
        "font.family": "DejaVu Sans",
    }
)
col = ["#006b72", "#ab4a1a", "#63539d"]
ds = [dict(np.load(f"work/results_main{o}.npz")) for o in range(3)]
fig = plt.figure(figsize=(12.5, 9.3))
gs = fig.add_gridspec(
    3,
    1,
    left=0.084,
    right=0.965,
    top=0.892,
    bottom=0.507,
    hspace=0.15,
    height_ratios=[1.75, 1, 1],
)
fig.text(
    0.084, 0.956, "Five narrow peaks in the light around Ceres", weight="bold", size=20
)
fig.text(
    0.084,
    0.921,
    "Combined off-disc spectra   /   Dashes mark the 4.87σ search threshold. Labels give the peak wavelengths in nm.",
    size=11,
    color="#455865",
)
for i, d in enumerate(ds):
    ax = fig.add_subplot(gs[i])
    ax.set_xlim(2600, 2750)
    ax.set_ylim(-3.8, 16 if not i else 7.4)
    ax.axhline(0, c="#c2cfd7", lw=0.85)
    ax.axhline(threshold, c="#59666f", ls=(0, (4, 4)), lw=0.9)
    ax.plot(grid, d["z"][7], color=col[i], lw=1.4)
    ax.set_xticks(np.arange(2600, 2751, 10))
    ax.set_yticks([0, 5, 10, 15] if i == 0 else [0, 5])
    ax.text(
        0.008,
        0.81,
        names[i],
        color=col[i],
        transform=ax.transAxes,
        weight="bold",
        size=12,
        bbox=dict(fc="white", ec="none", pad=1.5),
    )
    if i != 2:
        ax.tick_params(labelbottom=False)
    if i == 0:
        for w in [2630.2, 2645.4, 2679.0, 2695.4, 2710.8]:
            z = d["z"][7, np.argmin(abs(grid - w))]
            ax.scatter(w, z, s=20, c=col[0])
            ax.text(w, z + 1.05, f"{w:.1f}", ha="center", weight="bold", fontsize=10)
    if i == 2:
        ax.set_xlabel("Wavelength in the calibrated files (nm)", labelpad=6)
fig.text(
    0.024,
    0.69,
    "Line strength / local error (σ)",
    rotation=90,
    ha="center",
    va="center",
    size=12,
)
gs = fig.add_gridspec(
    1, 2, left=0.084, right=0.965, bottom=0.127, top=0.374, wspace=0.24
)
ax, bx = [fig.add_subplot(g) for g in gs[0, :].subgridspec(1, 2, wspace=0.23)]
ix = np.arange(7)
for t, title in zip(
    (ax, bx), ["Ceres line brightness", "Single line needed for 90% recovery"]
):
    t.set_title(title, loc="left", fontsize=13, fontweight="bold", pad=10)
    t.set_xticks(
        ix,
        ["0–.15", ".15–.35", ".35–.65", ".65–1", "1–1.4", "1.4–1.8", "1.8+"],
        fontsize=9,
    )
    t.set_xlim(-0.47, 6.47)
    t.grid(axis="y", c="#e0e6e9")
    t.set_axisbelow(True)
    t.set_xlabel("Distance beyond the limb (arcsec)", labelpad=7)
    t.set_ylabel("nW m⁻² sr⁻¹")
for w, off, c, m in [(2679.0, -0.08, col[0], "o"), (2710.8, 0.08, "#b17015", "s")]:
    k = np.argmin(abs(grid - w))
    d = ds[0]
    e = d["err"][:7, k]
    ax.errorbar(
        ix + off,
        e * d["z"][:7, k],
        yerr=e,
        marker=m,
        ms=5,
        lw=1.4,
        c=c,
        capsize=3,
        label=f"{w:.1f} nm",
    )
ax.set_ylim(0, 60)
ax.legend(frameon=False, loc="upper right")
for i, d in enumerate(ds):
    bx.plot(
        ix,
        d["lim"][:7],
        lw=1.5,
        c=col[i],
        marker=["o", "s", "^"][i],
        ms=5,
        label=names[i],
    )
bx.set_yscale("log")
bx.set_ylim(5, 130)
bx.set_yticks([5, 10, 20, 40, 80, 120], ["5", "10", "20", "40", "80", "120"])
bx.minorticks_off()
bx.legend(frameon=False, loc="upper right")
fig.text(
    0.084,
    0.036,
    "Points at fixed wavelengths include subthreshold measurements. Bars show 1σ. The last ring extends to the sampled field corners.",
    size=10,
    color="#455865",
)
fig.savefig("lines.png", dpi=160)

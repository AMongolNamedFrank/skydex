"""Plot measured line profiles for HD 197906 with the early predictions."""

from pathlib import Path
import numpy as np
import pandas as pd
from scipy.optimize import nnls
from scipy.ndimage import gaussian_filter1d
import model as m
from archive import HERE, load

from datetime import datetime, timedelta
from io import BytesIO
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from PIL import Image


def profiles(first, last, std, reg="all", sigma=8):
    """Blind, nonnegative, many-velocity deconvolution for display only."""
    m.setup(std)
    vel = np.arange(-180.0, 201.0, 3.0)
    response = np.interp(m.w[None, :] * np.exp((m.vs - vel[:, None]) / m.C), m.w, m.T0)
    design = m.filt(response)[:, m.mask(reg)].T
    y, weights = m.dataprep(last["f"].astype(float), last["e"].astype(float), reg)
    rows = []
    for obs, wt in zip(y, weights):
        coef, _ = nnls(design * wt[:, None], obs * wt)
        rows.append(gaussian_filter1d(coef, sigma / 3.0, mode="constant"))
    p = pd.read_csv(HERE / "predictions.csv")
    p = p[p.clean_hint].reset_index(drop=True)
    assert np.array_equal(p.tid, last["tid"])
    return p, vel, np.stack(rows)


def draw(p, v, u, path):

    fg = "#182835"
    quiet = "#4e606e"
    rule = "#dde4e9"
    ink = "#223847"
    paper = "#f9faf9"
    colors = ["#495067", "#007a83", "#bc4b20"]
    plt.rcParams.update(
        {
            "font.family": "DejaVu Sans",
            "font.size": 11,
            "mathtext.default": "regular",
            "axes.unicode_minus": True,
        }
    )
    fig = plt.figure(figsize=(9.4, 7.65), facecolor=paper)

    def tx(x, y, s, size=11, weight=400, color=fg, **kw):
        return fig.text(
            x,
            y,
            s,
            color=color,
            fontsize=size,
            fontweight=weight,
            ha=kw.pop("ha", "left"),
            va="center",
            **kw
        )

    ax = fig.add_axes([0.211, 0.116, 0.74, 0.774], facecolor=paper)
    ax.set_xlim(-104, 139)
    sel = p[p.sep >= 35.0]
    assert len(sel) == 7
    ax.set_ylim(-0.05, 7.02)
    for i, sp in enumerate(ax.spines.values()):
        sp.set_visible(False)
    ax.set_yticks([])
    ax.set_xticks(np.arange(-100, 126, 25))
    ax.tick_params(axis="x", colors=quiet, labelsize=9.6, length=3, pad=6)
    ax.xaxis.set_tick_params(color="#98a6af")
    ax.grid(which="major", axis="x", color=rule, linewidth=0.7)
    ax.set_axisbelow(True)
    ax.set_xlabel("Radial velocity (km/s)", fontsize=11, labelpad=9, color=fg)
    ax.axvline(0, color="#c1cbd2", lw=1)
    trans = ax.get_yaxis_transform()
    for row, (i, item) in enumerate(sel.iterrows()):
        off = 6 - row
        y = u[i] * 9.3
        d = datetime(2010, 1, 1) + timedelta(days=float(item.t))
        ax.text(
            -0.238,
            off + 0.40,
            d.strftime("%d %b %Y"),
            ha="left",
            va="center",
            color=fg,
            fontsize=10.4,
            transform=trans,
        )
        ax.axhline(off, lw=0.7, color="#bdcbd3")
        ax.fill_between(v, off, off + y, facecolor="#dce6ed", alpha=0.8, linewidth=0)
        ax.plot(v, off + y, color=ink, lw=1.5)
        for star, color in zip("ABC", colors):
            speed = item[star]
            y0 = np.interp(speed, v, y)
            ax.plot(
                [speed, speed],
                [off + y0 + 0.045, off + 0.762],
                lw=0.95,
                color=color,
                alpha=0.78,
            )
            ax.text(
                speed,
                off + 0.87,
                star,
                color=color,
                va="center",
                ha="center",
                fontsize=10.4,
                fontweight=700,
            )
    tx(0.036, 0.952, "Predictions", 10.3, 600, quiet)
    for x, label, col in zip(
        [0.208, 0.46, 0.704], ["A   Long orbit", "B   Inner pair", "C   Inner pair"], colors
    ):
        tx(x, 0.952, label, 10.6, 700, col)
    buffer = BytesIO()
    fig.savefig(buffer, format="png", dpi=166, facecolor=paper)
    plt.close(fig)
    with Image.open(buffer) as img:
        img.convert("RGB").save(path, format="WEBP", quality=94, method=6, exact=True)


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("cache", type=Path)
    parser.add_argument("figure", type=Path)
    par = parser.parse_args()
    draw(*profiles(*load(par.cache)), par.figure)

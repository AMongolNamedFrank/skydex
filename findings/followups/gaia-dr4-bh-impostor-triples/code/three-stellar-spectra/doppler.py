"""Two-dimensional Doppler maps after removing the dominant stellar spectrum.

The common color scale is a correlation score. It is not a detection probability.
The independent template tests are in verify.py and optical.py.
"""

import argparse
from pathlib import Path
import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
LABELS = {
    445479192: "TIC 445479192",
    368334842: "TIC 368334842",
    244286141: "HD 333425",
}


def compute(folder):
    import archive
    import lines as l
    from replay import sources

    d = sources()
    l.SPECTRA = folder
    archive.ensure(folder, [4345775217221821312, *d[d.tic.isin(LABELS)].sid], False)
    amp = np.arange(-204, 205, 2)
    y = np.arange(100, -101, -4)
    velocities = np.tile(amp, len(y))
    centers = np.repeat(y, len(amp))
    rows = []
    for t in LABELS:
        r = d[d.tic == t].iloc[0]
        spec = l.Profiles(r, l.full(r))
        phase = np.sin(2 * np.pi * l.phase(r, spec.t))
        clock = r.s - r.K * r.b * l.shape(spec.t, r)
        V = clock[None, :] + centers[:, None] + velocities[:, None] * phase[None, :]
        score, _ = spec.profile(V, (r.wp + r.wm) * 0.5, step=2.0, lim=520.0)
        block = score.reshape(len(y), -1)
        for s in [-1, 1]:
            j = np.argmax(block * (np.sign(amp) == s))
            a, b = np.unravel_index(j, block.shape)
            print(t, len(spec.t), amp[b], y[a], round(block[a, b], 3))
        tab = pd.DataFrame(block, columns=list(map(str, amp)))
        tab.insert(0, "offset", y)
        tab.insert(0, "tic", t)
        rows.append(tab)
    return pd.concat(rows, ignore_index=True)


def render(path, d):
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    fg = plt.figure(figsize=(9.45, 7.26), dpi=150)
    color = "#192333"
    ax = fg.add_axes([0.19, 0.228, 0.678, 0.75])
    block = np.vstack([d[d.tic == i].iloc[:, 2:].to_numpy() for i in LABELS])
    im = ax.imshow(
        block,
        aspect="auto",
        origin="upper",
        extent=(-205, 205, 153, 0),
        cmap="inferno",
        interpolation="nearest",
        vmin=-4,
        vmax=8,
    )
    for i in (1, 2):
        ax.axhline(51 * i, color="white", linewidth=2)
    ax.set_xticks(np.arange(-200, 201, 50))
    ax.set_xlabel(
        "Signed velocity amplitude (km/s)", fontsize=12, labelpad=9, color=color
    )
    ax.set_yticks(51 * np.arange(3) + 25.5, labels=list(LABELS.values()))
    ax.tick_params(axis="y", length=0, pad=10, labelsize=11, colors=color)
    ax.tick_params(axis="x", labelsize=10, colors=color)
    for sp in ax.spines.values():
        sp.set_visible(False)
    b = ax.twinx()
    b.set_ylim(ax.get_ylim())
    b.set_yticks(
        [51 * j + i for j in range(3) for i in (5.5, 25.5, 45.5)],
        labels=["+80", "0", "−80"] * 3,
    )
    b.set_ylabel("Velocity offset (km/s)", color=color, labelpad=7, fontsize=11)
    b.tick_params(axis="y", colors=color, labelsize=9, length=3)
    for sp in b.spines.values():
        sp.set_visible(False)
    bar = fg.colorbar(
        im, cax=fg.add_axes([0.19, 0.083, 0.678, 0.019]), orientation="horizontal"
    )
    bar.set_label("Match score", fontsize=10, color=color, labelpad=1)
    bar.outline.set_visible(False)
    bar.set_ticks([-4, -2, 0, 2, 4, 6, 8])
    bar.ax.tick_params(labelsize=8, colors=color, length=2, pad=2)
    fg.savefig(path, pil_kwargs=dict(lossless=True, method=6))
    plt.close(fg)


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--spectra", type=Path)
    ap.add_argument("--csv", type=Path, default=HERE / "doppler.csv")
    ap.add_argument("--out", type=Path, default=Path("doppler.webp"))
    opt = ap.parse_args()
    if opt.spectra:
        b = compute(opt.spectra)
        if opt.csv.exists():
            d = pd.read_csv(opt.csv)
            np.testing.assert_allclose(b.to_numpy(), d.to_numpy(), rtol=0, atol=0.00006)
        else:
            b.to_csv(opt.csv, index=False, float_format="%.4f")
    render(opt.out, pd.read_csv(opt.csv))

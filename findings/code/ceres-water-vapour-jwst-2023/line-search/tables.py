"""Machine-readable scores and a compact summary for each aperture."""

import csv
import numpy as np
from search import names, grid, threshold
from centre import bounds
from scipy.signal import find_peaks

with open("work/scan.csv", "w") as raw, open("work/apertures.csv", "w") as short:
    rows = csv.writer(raw)
    summary = csv.writer(short)
    rows.writerow(
        [
            "body",
            "inner_arcsec",
            "outer_arcsec",
            "nm",
            "nW_m-2_sr-1",
            "sigma_nW_m-2_sr-1",
            "score",
            "all_positive",
            "detected_peak",
        ]
    )
    summary.writerow(
        [
            "body",
            "inner_arcsec",
            "outer_arcsec",
            "strongest_nm",
            "strongest_score",
            "water_score",
            "water_pass",
            "median_sigma",
            "recover50",
            "recover90",
            "inject5sigma",
            "fraction5sigma",
            "fraction7sigma",
        ]
    )
    for i, name in enumerate(names):
        p = dict(np.load(f"work/results_main{i}.npz"))
        for j in range(8):
            region = [name, *((bounds[j], bounds[j + 1]) if j < 7 else (0, "all"))]
            z, err, rep, need, lev = [
                p[t][j] for t in ("z", "err", "rep", "need", "level")
            ]
            peaks = find_peaks(z, distance=5, height=threshold)[0]
            for k, w in enumerate(grid):
                rows.writerow(
                    [
                        *region,
                        round(w, 1),
                        z[k] * err[k],
                        err[k],
                        z[k],
                        int(rep[k]),
                        int(k in peaks and rep[k]),
                    ]
                )
            water = p["wz"][j, 0]
            summary.writerow(
                [
                    *region,
                    grid[z.argmax()],
                    z.max(),
                    water,
                    int(water > threshold and min(p["wa"][j]) > 0),
                    np.median(err),
                    np.median(need),
                    p["lim"][j],
                    lev,
                    np.mean(need <= lev),
                    np.mean(need <= 1.4 * lev),
                ]
            )

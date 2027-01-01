import numpy as np
from search import names, grid, threshold, step, lines, velocity
from scipy.signal import find_peaks

for obj in range(3):
    p = np.load(f"work/results_main{obj}.npz")
    z = p["z"]
    for j in range(8):
        k = find_peaks(z[j], height=threshold, distance=5)[0]
        print(
            names[obj],
            j,
            "#spax",
            round(p["ns"][j]),
            "5/90/rec",
            np.round(
                [
                    p["level"][j],
                    p["lim"][j],
                    np.mean(p["need"][j] <= p["level"][j]),
                    np.median(p["rec"][j] / p["level"][j]),
                ],
                3,
            ),
            [
                (float(grid[h]), round(float(z[j, h]), 2), bool(p["rep"][j, h]))
                for h in k
            ],
        )
    if obj == 0:
        for h in find_peaks(z[7], height=2.7, distance=5)[0]:
            wl, f = lines()
            wl *= 1 + velocity(obj) / 299792.458
            k = np.argmin(abs(wl - grid[h]))
            print(
                "%6.1f z%5.1f %5.1f ±%4.1f raw%.1f water %.3f %.3f"
                % (
                    grid[h],
                    z[7, h],
                    z[7, h] * p["err"][7, h],
                    p["err"][7, h],
                    p["raw"][7, h],
                    wl[k],
                    f[k],
                ),
                np.round(p["a"][7, :, h], 1),
            )
    cc = p["core"][0, 800:-800]
    c0 = np.load("work/results_main0.npz")["core"][0, 800:-800]
    print(
        "core lag",
        step * (np.argmax(np.correlate(cc, c0, mode="full")) - len(cc) + 1),
        "water shift: max null",
        np.max(p["wz"][7, 5:-4]),
        "min",
        np.min(p["wz"][7]),
    )

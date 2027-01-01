"""Compare TESS difference images with the local source and with the TIC field."""

import numpy as np
import pandas as pd
from scipy.ndimage import shift
from scipy.optimize import least_squares
from scipy.special import ndtr

from pixel_archive import DAY


def dominant(image, center):
    """I locate the strongest nearby image before selecting eclipse windows."""
    yy, xx = np.indices(image.shape)
    near = np.hypot(xx - center[0], yy - center[1]) < 2.6
    iy, ix = np.unravel_index(np.argmax(np.where(near, image, -np.inf)), image.shape)
    wt = (np.hypot(xx - ix, yy - iy) <= 1.85) * np.maximum(
        image - np.median(image), 0.0
    )
    return np.array([np.sum(wt * xx), np.sum(wt * yy)]) / np.sum(wt)


def register(image, visit, catalog):
    """I use field stars to diagnose WCS offsets. This fit never moves the timing aperture."""
    t = catalog[(catalog.arcsec > 10.0) & (catalog.Tmag < 17.0)].sort_values("Tmag")
    years = {18: 19.88, 58: 22.88, 85: 24.88}[visit.sec]
    ra = t.RAJ2000 + t.pmRA.fillna(0) * years / (3.6e6 * np.cos(np.radians(t.DEJ2000)))
    dec = t.DEJ2000 + t.pmDE.fillna(0) * years / 3.6e6
    stars = visit.wcs.all_world2pix(np.column_stack([ra, dec]), 0)
    weights = t.ratio.to_numpy()
    yy, xx = np.indices(image.shape)
    dx, dy = xx - visit.xy[0], yy - visit.xy[1]
    use = np.hypot(dx, dy) > 3.0
    planes = np.stack([np.ones_like(dx), dx, dy], axis=-1)[use]
    grid = np.arange(image.shape[0], dtype=float)[:, None]

    def footprint(center, width):
        return ndtr((grid + 0.5 - center) / width) - ndtr((grid - 0.5 - center) / width)

    def residual(params, omit=-1):
        x, y, width = params
        j = np.arange(len(stars)) != omit
        px = footprint(stars[j, 0] + x, width)
        py = footprint(stars[j, 1] + y, width)
        sky = (py * weights[j]) @ px.T
        design = np.column_stack([planes, sky[use]])
        coeff = np.linalg.lstsq(design, image[use], rcond=None)[0]
        return design @ coeff - image[use]

    spans = np.arange(-2.0, 2.1, 0.25)
    seed = min(
        ([x, y, 0.7] for x in spans for y in spans), key=lambda p: sum(residual(p) ** 2)
    )
    bounds = ([-2.5, -2.5, 0.38], [2.5, 2.5, 1.3])
    rows = []
    for omit in range(-1, 5):
        solution = least_squares(
            residual, seed, args=(omit,), bounds=bounds, loss="soft_l1", f_scale=90.0
        )
        fit_xy = visit.xy + solution.x[:2]
        if omit == -1:
            default = fit_xy
        rows.append(
            dict(
                sec=visit.sec,
                omitted_tic="" if omit < 0 else t.TIC.iloc[omit],
                wcs_x=visit.xy[0],
                wcs_y=visit.xy[1],
                fit_x=fit_xy[0],
                fit_y=fit_xy[1],
                width=solution.x[2],
                scatter=np.std(solution.fun),
            )
        )
    return default, pd.DataFrame(rows)


def stacks(v, centers, xy, q_tcb, method, offset=0.0):
    """I interpolate the flanking baselines at each in-eclipse mean time."""
    flux = v.flux.astype(float)
    yy, xx = np.indices(flux.shape[1:])
    rr = np.hypot(xx - xy[0], yy - xy[1])
    sky = (rr >= 3.0) & (rr <= 5.0)
    bg = np.quantile(flux[:, sky], 0.25 if method == "sky25" else 0.50, axis=1)
    flux -= bg[:, None, None]
    stat = np.mean if method == "mean" else np.median
    keys, bases, differences = [], [], []
    for event in centers.itertuples():
        u = q_tcb - (event.pred + event.seconds / DAY + offset)
        valid = v.joint & (abs(u) < 0.190)
        groups = [valid & (abs(u) < 0.028), valid & (u < -0.105), valid & (u > 0.105)]
        if min(np.sum(group) for group in groups) < 2:
            continue
        mid, early, late = [np.mean(u[g]) for g in groups]
        inside, left, right = [stat(flux[g], axis=0) for g in groups]
        out = left + (right - left) * (mid - early) / (late - early)
        keys.append((event.ecl, event.cyc))
        bases.append(out)
        differences.append(out - inside)
    return np.array(keys), np.stack(bases), np.stack(differences)


def move(a, x, y):
    return shift(a, [y, x], order=3, mode="nearest", prefilter=True)


class Profile:
    def __init__(self, base, center, radius):
        self.base = base
        self.center = center
        y, x = np.indices(base.shape)
        x, y = x - center[0], y - center[1]
        self.mask = np.hypot(x, y) <= radius
        self.plane = np.stack([np.ones_like(x), x, y], axis=-1)[self.mask]

    def moment(self, image):
        weights = np.maximum(image[self.mask], 0.0)
        return self.center + weights @ self.plane[:, 1:] / weights.sum()

    def fit(self, image):
        data = image[self.mask]

        def residual(p):
            x = move(self.base, *p)[self.mask]
            design = np.column_stack([x, self.plane])
            c = np.linalg.lstsq(design, data, rcond=None)[0]
            return design @ c - data, c[0]

        fit = least_squares(
            lambda p: residual(p)[0], np.zeros(2), bounds=(-1.5, 1.5), max_nfev=100
        )
        err, depth = residual(fit.x)
        return fit.x, depth, np.linalg.norm(err) / np.linalg.norm(data)

    def bootstrap(self, xy, diffs, cycles, rng):
        """I condition on the reference and linearize at the fitted shift."""
        x, y = xy
        b = move(self.base, x, y)[self.mask]
        dx = (move(self.base, x + 0.01, y) - move(self.base, x - 0.01, y))[
            self.mask
        ] / 0.02
        dy = (move(self.base, x, y + 0.01) - move(self.base, x, y - 0.01))[
            self.mask
        ] / 0.02
        inv = np.linalg.pinv(np.column_stack([b, dx, dy, self.plane]))
        ids = np.unique(cycles)
        blocks = {k: np.flatnonzero(cycles == k) for k in ids}
        draws = rng.choice(ids, size=(1000, len(ids)), replace=True)
        estimates = []
        subset = diffs[:, self.mask]
        for draw in draws:
            indices = np.concatenate([blocks[k] for k in draw])
            a = inv @ np.median(subset[indices], axis=0)
            estimates.append(xy + a[1:3] / a[0])
        return np.quantile(estimates, [0.025, 0.975], axis=0)


def injections(profile, controls, sec):
    base = profile.base
    design = np.column_stack([base[profile.mask], profile.plane])
    ctrl = np.linalg.pinv(design) @ np.median(controls, axis=0)[profile.mask]
    rows = []
    for x, y in ((0.0, 0.0), (0.5, 0.0), (-0.5, 0.0), (0.0, 0.5), (0.0, -0.5)):
        artificial = 0.13 * move(base, x, y) + controls
        xy, depth, error = profile.fit(np.median(artificial, axis=0))
        rows.append(
            dict(
                sec=sec,
                n=len(controls),
                quarter_amplitude=ctrl[0],
                injected_x=x,
                injected_y=y,
                fit_x=xy[0],
                fit_y=xy[1],
                distance=np.linalg.norm(xy - [x, y]),
                depth=depth,
                residual=error,
            )
        )
    return pd.DataFrame(rows)


def localize(visit, centers, catalog, q_tcb, period, rng):
    ref = np.median(visit.flux[visit.joint], axis=0)
    xy = dominant(ref, visit.xy)
    field, registration = register(ref, visit, catalog)
    registration["source_x"], registration["source_y"] = xy
    rows = []
    for method, radii in (
        ("median", [2.2, 1.8, 2.6]),
        ("mean", [2.2]),
        ("sky25", [2.2]),
    ):
        keys, bases, diffs = stacks(visit, centers, xy, q_tcb, method)
        for radius in radii:
            for label in (0, 1, 2):
                use = (keys[:, 0] == label) if label < 2 else np.ones(len(keys), bool)
                base = np.median(bases[use], axis=0)
                diff = np.median(diffs[use], axis=0)
                profile = Profile(base, xy, radius)
                pos, depth, error = profile.fit(diff)
                center = profile.moment(diff)
                moment = center - profile.moment(base)
                dp, dm = np.linalg.norm(pos), np.linalg.norm(moment)
                row = dict(
                    sec=visit.sec,
                    method=method,
                    radius=radius,
                    ecl=label,
                    n=sum(use),
                    dx=pos[0],
                    dy=pos[1],
                    profile=dp,
                    moment_x=moment[0],
                    moment_y=moment[1],
                    moment=dm,
                    depth=depth,
                    residual=error,
                    wcs=np.linalg.norm(center - visit.xy),
                    field=np.linalg.norm(center - field),
                    within=max(dp, dm) < 0.25,
                )
                if method == "median" and radius == 2.2:
                    lo, hi = profile.bootstrap(pos, diffs[use], keys[use, 1], rng)
                    row.update(lo_x=lo[0], lo_y=lo[1], hi_x=hi[0], hi_y=hi[1])
                    if label == 2:
                        ctrl = stacks(visit, centers, xy, q_tcb, method, period / 4)[2]
                        checks = injections(profile, ctrl, visit.sec)
                rows.append(row)
    return pd.DataFrame(rows), checks, registration

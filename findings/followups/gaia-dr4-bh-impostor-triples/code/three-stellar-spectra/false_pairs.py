"""Stress-test three calcium tracks with simulated one- and two-profile spectra.

Run beside apertures.py, lines.py, manifest.csv and orbits.csv. The only other
inputs are the compressed epoch tables in --spectra. No network access.
All velocities and Gaussian widths are in km/s. Time is in days. Trial and
grid indices start at zero. The test concerns only spectra.
"""

import argparse
import csv
import gzip
import hashlib
import io
import itertools
import json
from pathlib import Path
import sys
from types import SimpleNamespace

import numpy as np
import pandas as pd
from scipy.ndimage import gaussian_filter1d

import apertures as ap
import lines

# Keep IDs as decimal strings. The order fixes the independent random streams.
TARGETS = (
    ("505476629519002112", "TIC 445479192"),
    ("536205054631910784", "TIC 368334842"),
    ("2029399505107197952", "HD 333425"),
)
STANDARD = "4345775217221821312"
PROFILES = (STANDARD, "4279566578376993024", "4798442676906990976")
DONORS = (
    "2966142798743567616",
    "6569828099065592192",
    "5311887291108314496",
    "6707074809812258304",
    "6121371695897002240",
    "4282099642700691200",
)
# This comparison source is checked against the manifest but supplies no noise.
CHECK_ONLY = "3400004726944300544"
SEED = 270101872
FAMILIES = ("A", "AB", "AC", "A2P", "AhalfP", "BC")
BLOCK_SIZE = 64
BLOCKS = 256
PIXELS = np.arange(961)
LOG_SPEED = ap.C * np.log(ap.W / 846)
WIDTHS = (0.0, 6.0, 14.0, 24.0, 10.0, 18.0, 30.0, 40.0)


def read_table(directory, sid, manifest, orbit):
    """Check the archived bytes before parsing the source and transit IDs."""
    raw = gzip.decompress((directory / (sid + ".csv.gz")).read_bytes())
    if hashlib.sha256(raw).hexdigest() != manifest["sha256"]:
        raise ValueError(f"{sid} does not match the archived digest")
    rows = sorted(
        csv.DictReader(io.StringIO(raw.decode())), key=lambda r: float(r["obs_time_rv"])
    )
    if len(rows) != int(manifest["n"]) or {r["source_id"] for r in rows} != {sid}:
        raise ValueError(f"Unexpected observations for {sid}")
    times = np.array([float(r["obs_time_rv"]) for r in rows])
    transit = np.array([r["transit_id"] for r in rows])
    if len(set(transit)) != len(rows) or np.any(np.diff(times) <= 0):
        raise ValueError(f"Duplicate transit or time for {sid}")

    def vectors(key):
        return np.stack(
            [
                np.fromstring(r[key].strip("[]()").replace("null", "nan"), sep=",")
                for r in rows
            ]
        )

    flux, errors = vectors("flux"), vectors("flux_error")
    if flux.shape != (len(rows), len(PIXELS)) or errors.shape != flux.shape:
        raise ValueError(f"Unexpected sampling for {sid}")
    valid = np.isfinite(flux) & np.isfinite(errors) & (errors > 0)
    quality = np.array(
        [
            r["is_contaminated"].lower() == "false"
            and float(r["deblended_ccds"]) == 0
            and float(r["combined_ccds"]) >= 1
            for r in rows
        ]
    )
    # Split the visit sequence before filtering transits.
    visits = np.r_[0, np.cumsum(np.diff(times) > 1)]
    early = visits < (visits.max() + 2) // 2
    gamma = 11.6 if sid == STANDARD else float(orbit["s"])
    window = (abs(ap.V - gamma) <= 410).any(axis=0)
    use = quality & (valid.sum(axis=1) > 780) & valid[:, window].all(axis=1)
    groups = np.unique(visits[use], return_inverse=True)[1]
    sigma = np.nanmedian(np.where(valid[use], errors[use], np.nan), axis=1)
    weights = 1 / sigma**2
    weights = np.clip(weights, *np.median(weights) * np.array([0.25, 2.50]))
    d = SimpleNamespace(
        sid=sid,
        t=times[use],
        tid=transit[use],
        g=groups,
        groups=np.unique(groups),
        y=1 - flux[use],
        e=errors[use],
        valid=valid[use],
        early=early[use],
        sigma=sigma,
        w=weights,
        gamma=gamma,
        vel=ap.V - gamma,
    )
    if sid == STANDARD:
        d.u = np.zeros_like(d.t)
        return d
    d.p = SimpleNamespace(
        **{
            key: float(value) if value else np.nan
            for key, value in orbit.items()
            if key not in ("sid", "tic")
        }
    )
    set_tracks(d)
    return d


def set_tracks(d):
    """Slow single-line orbit plus two equal-mass trial tracks at the eclipse period."""
    p = d.p
    m = 2 * np.pi * np.remainder((d.t - 2739.375 - p.t_periastron) / p.period, 1)
    e = p.eccentricity
    omega = np.deg2rad(p.arg_periastron)
    eccentric = m.copy()
    for _ in range(18):
        eccentric -= (eccentric - e * np.sin(eccentric) - m) / (
            1 - e * np.cos(eccentric)
        )
    if np.max(abs(eccentric - e * np.sin(eccentric) - m)) >= 1e-10:
        raise ArithmeticError("Orbit solver failed")
    nu = np.arctan2(np.sqrt(1 - e * e) * np.sin(eccentric), np.cos(eccentric) - e)
    d.h = np.cos(nu + omega) + e * np.cos(omega)
    d.u = p.K * d.h
    d.a = (
        2
        * np.pi
        * ((d.t - p.reference_time) * p.frequency - p.derived_primary_ecl_phase)
    )
    d.x, d.c = np.sin(d.a), np.cos(d.a)
    d.K = (2 * np.pi * ap.GM_SUN / (4 * (1 / p.frequency) * 86400)) ** (1 / 3)
    d.v = np.stack([d.u, -d.u / 2 + d.K * d.x, -d.u / 2 - d.K * d.x])


def load_inputs(directory):
    def index(filename):
        with (Path(ap.__file__).resolve().parent / filename).open() as stream:
            return {r["sid"]: r for r in csv.DictReader(stream)}

    manifest = index("manifest.csv")
    orbits = index("orbits.csv")
    allowed = tuple(sid for sid, _ in TARGETS) + PROFILES + DONORS + (CHECK_ONLY,)
    if set(manifest) != set(allowed) or set(orbits) != set(allowed) - {STANDARD}:
        raise ValueError("Expected the thirteen-source archive and twelve orbit rows")
    return {
        sid: read_table(directory, sid, manifest[sid], orbits.get(sid))
        for sid in allowed
    }


def rest_frames(d):
    """Observed absorption spectra interpolated to the slow star's rest frame."""
    return np.array(
        [
            np.interp(LOG_SPEED + shift, LOG_SPEED[good], y[good])
            for y, good, shift in zip(d.y, d.valid, d.gamma + d.u)
        ]
    )


def residuals(d):
    """Subtract a leave-one-visit-out average and scale by propagated noise."""
    rest = rest_frames(d)
    result = np.empty_like(rest)
    for group in d.groups:
        held = d.g == group
        w = d.w[~held] / d.w[~held].sum()
        noise2 = np.sum(w**2 * d.sigma[~held] ** 2)
        prediction = w @ rest[~held]
        for i in np.flatnonzero(held):
            shifted = np.interp(LOG_SPEED - d.gamma - d.u[i], LOG_SPEED, prediction)
            result[i] = (d.y[i] - shifted) / np.sqrt(noise2 + d.sigma[i] ** 2)
    return result


def library(stars):
    """Keep individual standard exposures and three median companion profiles."""
    standard = rest_frames(stars[STANDARD])
    medians = [np.median(rest_frames(stars[s]), axis=0) for s in PROFILES]
    profiles = np.vstack([standard, medians])
    step = np.median(np.diff(LOG_SPEED))
    broadened = np.stack(
        [
            gaussian_filter1d(profiles, width / step, axis=-1) if width else profiles
            for width in WIDTHS
        ]
    )
    return broadened.ravel(), len(standard), len(profiles)


class Calcium:
    """Combine the three projected aperture operators into one batch product."""

    def __init__(self, d):
        measurement = ap.Measurement(d)
        self.ix = measurement.ix
        nt, npix = len(d.t), len(self.ix)
        # Add each individual line's signed contribution to the joint estimator.
        raw = measurement.raw_matrix
        edges = np.r_[0, np.cumsum([region.m for region in measurement.r])]
        per_line = np.zeros((3, 3, nt, npix))
        for line in range(3):
            part = slice(edges[line], edges[line + 1])
            per_line[:, line, :, part] = raw[:, 0].reshape(3, nt, npix)[:, :, part]
        self.matrix = np.vstack(
            [raw.reshape(-1, nt * npix), per_line.reshape(9, -1)]
        ).T.copy()
        self.observed = self.evaluate(d.y[None, :, self.ix])
        check = measurement.describe()
        for key in ("ratio", "depth"):
            np.testing.assert_allclose(self.observed[key][0], check[key], atol=2e-8)

    def evaluate(self, y):
        values = y.reshape(len(y), -1) @ self.matrix
        fits = values[:, :-9].reshape(len(y), 3, -1)
        ratio = fits[:, :, 0] / ap.jack(fits)
        positive = (values[:, -9:].reshape(-1, 3, 3) > 0).sum(axis=-1)
        leave = fits[:, :, 1:].min(axis=-1)
        ok = (ratio >= 3.5) & (leave > 0) & (positive >= 2)
        return dict(
            depth=fits[:, :, 0],
            ratio=ratio,
            leave_min=leave,
            npositive=positive,
            passed=ok.all(axis=-1),
        )


class Simulation:
    """Separate the random draws from rendering so hits replay on all 961 pixels."""

    def __init__(self, stars, d, ix):
        self.d = d
        self.ix = ix
        self.lib, self.n_standard, self.n_profiles = library(stars)
        self.pools = {}
        self.visits = {}
        self.windows = {}
        counts = np.bincount(d.g)
        donors = [(stars[sid], residuals(stars[sid])) for sid in DONORS]
        for k in np.unique(counts):
            self.visits[k] = np.stack(
                [np.flatnonzero(d.g == g) for g in d.groups if counts[g] == k]
            )
            pieces = []
            for donor, source in donors:
                for g in donor.groups:
                    band = source[donor.g == g]
                    for i in range(len(band) - k + 1):
                        sample = band[i : i + k].copy()
                        if not np.isfinite(sample[:, ix]).all():
                            continue
                        # Fill only outside the windows used for initial selection.
                        for row in sample:
                            good = np.isfinite(row)
                            row[~good] = np.interp(
                                LOG_SPEED[~good], LOG_SPEED[good], row[good]
                            )
                        pieces.append(sample)
            self.pools[k] = np.stack(pieces)
            self.windows[k] = np.ascontiguousarray(self.pools[k][:, :, ix])

    def draw(self, rng, family):
        d = self.d
        n = BLOCK_SIZE
        draws = {
            k: rng.integers(len(pool), size=(n, len(self.visits[k])))
            for k, pool in self.pools.items()
        }

        def uniform(low, high):
            return rng.uniform(low, high, (n, 1))

        def integer(low, high):
            return rng.integers(low, high, size=(n, 1))

        def visit_noise():
            return rng.normal(size=(n, len(d.groups)))[:, d.g]

        def transit_noise():
            return rng.normal(size=(n, len(d.t)))

        def jitter(scale):
            return scale * visit_noise() + transit_noise()

        stars = []
        if family != "BC":
            # Cycle through real standard exposures in either time direction.
            start = integer(0, self.n_standard)
            direction = integer(0, 2) * 2 - 1
            row = (start + direction * np.arange(len(d.t))[None, :]) % self.n_standard
            amp = uniform(0.4, 0.8) * (
                1 + 0.06 * visit_noise() + 0.02 * transit_noise()
            )
            speed = d.u * uniform(0.91, 1.09) + jitter(uniform(0.3, 4)) + uniform(-4, 4)
            stars.append((row, integer(0, 4), speed, amp))
        if family == "A":
            return draws, stars
        if family in ("AB", "AC"):
            turns = 1.0
            signs = [1 if family == "AB" else -1]
        elif family in ("A2P", "AhalfP"):
            turns = 0.5 if family == "A2P" else 2.0
            signs = [integer(0, 2) * 2 - 1]
        elif family == "BC":
            turns = 1.0
            signs = [1, -1]
        else:
            raise ValueError(family)
        drift = uniform(-0.5, 0.5) if family == "BC" else uniform(0.1, 1.0)
        phase, center = uniform(-0.02, 0.02), uniform(-12, 12)
        velocity = d.K * turns ** (1 / 3) * np.sin(turns * d.a + 2 * np.pi * phase)
        for sign in signs:
            amp = uniform(0.25, 0.55) if family == "BC" else uniform(0.13, 0.38)
            scale, width = uniform(0.7, 1.3), integer(4, 8)
            eclipse = np.exp(-0.5 * (np.sin(turns * d.a) / 0.19) ** 2)
            amp = amp * (
                1
                + 0.08 * visit_noise()
                + 0.025 * transit_noise()
                - uniform(0.05, 0.4) * eclipse
            )
            speed = (
                center - drift * d.u + sign * scale * velocity + jitter(uniform(0.5, 4))
            )
            row = self.n_standard + np.maximum(0, integer(0, 4) - 1)
            stars.append((row, width, speed, amp))
        return draws, stars

    def render(self, parameters, selected=None):
        draws, stars = parameters
        if selected is None:
            rows, pixels, pools = np.arange(BLOCK_SIZE), self.ix, self.windows
        else:
            rows, pixels, pools = selected, PIXELS, self.pools
        y = np.empty((len(rows), len(self.d.t), len(pixels)))
        for k, pool in pools.items():
            y[:, self.visits[k], :] = pool[draws[k][rows]]
        y *= self.d.sigma[None, :, None]
        pixel = (846 / 0.025 + pixels)[None, None, :]
        for row, width, offset, amplitude in stars:
            shifts = -(self.d.gamma + offset[rows])[:, :, None] / ap.C
            x = np.clip(pixel * np.exp(shifts) - 846 / 0.025, 0, 959.9999999)
            ix = x.astype(np.int32)
            fraction = x - ix
            base = ((row[rows] + width[rows] * self.n_profiles) * 961).astype(np.int32)
            j = ix + base[:, :, None]
            profile = self.lib[j] * (1 - fraction) + self.lib[j + 1] * fraction
            y += amplitude[rows, :, None] * profile
        return y


# Each track can have a separate amplitude scale and width. Its drift coefficient
# q must be the same as the opposite track's, giving 3 * 9 * 9 allowed pairs.
GRID = list(
    itertools.product((1, -1), (0.0, 0.5, 1.0), (0.8, 1.0, 1.2), (10.0, 24.0, 40.0))
)
PAIRS = np.array(
    [
        (i, j)
        for i, left in enumerate(GRID)
        for j, right in enumerate(GRID)
        if left[0] == 1 and right[0] == -1 and left[1] == right[1]
    ]
)


def dataset(d, y, keep):
    meta = pd.DataFrame(dict(obs_time_rv=d.t[keep], transit_id=d.tid[keep]))
    return meta, 1 - y[keep], d.e[keep]


def select_early(d, y):
    """Choose one pair maximizing the weaker conditional score on earlier data."""
    p = lines.Profiles(d.p, dataset(d, y, d.early))
    early = d.early
    profiles = np.stack(
        [
            p.template(
                d.gamma - q * d.u[early] + sign * k * d.K * d.x[early], w
            ).ravel()
            for sign, q, k, w in GRID
        ]
    )
    gram = (profiles * p.J.ravel()[None, :]) @ profiles.T
    weights = profiles @ p.JR.ravel()
    norms = np.sqrt(np.diag(gram))
    z = weights / norms
    i, j = PAIRS.T
    corr = gram[i, j] / norms[i] / norms[j]
    pair = np.column_stack([z[i] - corr * z[j], z[j] - corr * z[i]])
    pair /= np.sqrt(1 - corr**2)[:, None]
    pick = pair.min(axis=1).argmax()
    (_, q, k1, w1), (_, _, k2, w2) = [GRID[k] for k in PAIRS[pick]]
    config = [q, d.K * k1, d.K * k2, w1, w2]
    np.testing.assert_allclose(pair[pick], lines.show(p, *config)[-1], atol=2e-6)
    return config, pair[pick]


def pair_test(orbit, later, config):
    """Apply the unaltered later-time pair predicate. Ignore association tests."""
    previous = lines.PAR.copy()
    try:
        lines.PAR[:] = config
        scores = lines.multi(orbit, later)
        decision = lines.gates(scores)[0]
    finally:
        lines.PAR[:] = previous
    keys = (
        "score",
        "z1",
        "z2",
        "leave",
        "sp",
        "nullp",
        "wrong_far",
        "single_delta",
        "metal_score",
        "ca_score",
        "ccf",
        "far_z",
        "k1fit",
        "k2fit",
    )
    return dict(
        config=config,
        decision=decision,
        **{k: scores[k] if np.isfinite(scores[k]) else None for k in keys},
    )


def audit(d, y, screening, row):
    fixed = [d.p.b, d.p.kp, d.p.km, d.p.wp, d.p.wm]
    selected, early_z = select_early(d, y)
    later = dataset(d, y, ~d.early)
    peak = lines.ccf(1 - y, d.e)[:, 0]
    delta = abs(peak - d.gamma - d.u)
    return dict(
        calcium={name: values[row] for name, values in screening.items()},
        strongest_near_A=np.count_nonzero(delta <= 15),
        n_transits=len(d.t),
        median_distance_A=np.median(delta),
        fixed=pair_test(d.p, later, fixed),
        early_z=early_z,
        selected=pair_test(d.p, later, selected),
    )


def screen(simulation, calcium, target_index, family_index, demo):
    """Generate the trial family and retain every passing spectrum in memory."""
    family = FAMILIES[family_index]
    rng = np.random.default_rng([SEED, target_index, family_index])
    first, end = (74, 75) if demo else (0, BLOCKS)
    hits = []
    for block in range(end):
        parameters = simulation.draw(rng, family)
        if block < first:
            continue
        windows = simulation.render(parameters)
        result = calcium.evaluate(windows)
        rows = np.flatnonzero(result["passed"])
        if not len(rows):
            continue
        full = simulation.render(parameters, selected=rows)
        np.testing.assert_allclose(
            full[:, :, calcium.ix], windows[rows], atol=1e-12, rtol=0
        )
        for row, y in zip(rows, full):
            trial = block * BLOCK_SIZE + int(row)
            hits.append((family, trial, y, result, row))
    return (end - first) * BLOCK_SIZE, hits


def run(directory, demo):
    stars = load_inputs(directory)
    lines.SPECTRA = directory
    report = dict(
        mode="selected demonstration block" if demo else "full",
        seed=SEED,
        block_size=BLOCK_SIZE,
        families=FAMILIES,
        trials=0,
        calcium_hits=0,
        fixed_passes=0,
        selected_passes=0,
        targets=[],
    )
    for ti, (sid, name) in enumerate(TARGETS):
        if demo and ti != 1:
            continue
        d = stars[sid]
        calcium = Calcium(d)
        simulation = Simulation(stars, d, calcium.ix)
        cases = []
        target = dict(
            name=name,
            sid=sid,
            counts={},
            hits=[],
            donor_blocks={str(k): len(v) for k, v in simulation.pools.items()},
        )
        for fi, family in enumerate(FAMILIES):
            if demo and family != "BC":
                continue
            n, hits = screen(simulation, calcium, ti, fi, demo)
            target["counts"][family] = dict(trials=n, hits=len(hits))
            cases.extend(hits)
            report["trials"] += n
            report["calcium_hits"] += len(hits)
            print(
                f"{name} {family}  {len(hits)} / {n} calcium hits",
                file=sys.stderr,
                flush=True,
            )

        target["observed"] = audit(d, d.y, calcium.observed, 0)
        for family, trial, y, result, row in cases:
            checked = audit(d, y, result, row)
            missing = [k for k in "ABC" if k not in family]
            checked.update(family=family, trial=trial, missing=missing)
            for key in ("fixed", "selected"):
                report[key + "_passes"] += int(checked[key]["decision"] == "pass")
            target["hits"].append(checked)
            fixed, selected = (
                checked["fixed"]["decision"],
                checked["selected"]["decision"],
            )
            print(
                f"{name} {family} {trial}  fixed={fixed} selected={selected}",
                file=sys.stderr,
                flush=True,
            )
        report["targets"].append(target)
    return report


def json_value(value):
    if isinstance(value, np.ndarray):
        return value.tolist()
    if isinstance(value, np.generic):
        return value.item()
    raise TypeError(type(value).__name__)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--spectra",
        type=Path,
        default=Path("spectra"),
        metavar="DIRECTORY",
        help="Directory of archived source_id.csv.gz tables (default spectra)",
    )
    parser.add_argument(
        "--demo",
        action="store_true",
        help="Run one selected 64-trial BC block for TIC 368334842",
    )
    parser.add_argument(
        "--output",
        type=Path,
        metavar="FILE",
        help="Create this new JSON file instead of writing to stdout",
    )
    args = parser.parse_args()
    if args.output is not None and args.output.exists():
        parser.error("--output must be a new file")
    report = run(args.spectra, args.demo)
    document = json.dumps(report, indent=2, allow_nan=False, default=json_value)
    if args.output is None:
        print(document)
    else:
        with args.output.open("x", encoding="utf-8") as stream:
            print(document, file=stream)


if __name__ == "__main__":
    main()

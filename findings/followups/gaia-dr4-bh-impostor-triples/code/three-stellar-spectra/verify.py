"""Recompute the signed spectral searches and held-out predictions for two systems."""

import argparse
import csv
import json
import gzip
import os
from pathlib import Path
from types import SimpleNamespace

for key in ("OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "OMP_NUM_THREADS"):
    os.environ[key] = "1"

import numpy as np
from scipy.ndimage import gaussian_filter1d
from verify_fourier import compare, forward

HERE = Path(__file__).resolve().parent
REFERENCE = "4345775217221821312"
C = 299792.458
LINEAR = 846 + 0.025 * np.arange(961)
WAVE = np.exp(np.linspace(np.log(846), np.log(870), 961))
V = C * np.log(WAVE / 858)
DV = (V[-1] - V[0]) / (len(V) - 1)
EDGE = np.minimum(np.arange(len(V)), np.arange(len(V))[::-1])
TAPER = np.sin(np.pi / 2 * np.clip((EDGE - 16) / 16, 0, 1)) ** 2
CA = C * np.log(WAVE[:, None] / np.array([850.035, 854.444, 866.452]))
ZONES = [np.min(abs(CA), axis=1) <= 360, np.min(abs(CA), axis=1) >= 400]
ZONES.extend(abs(line) <= 360 for line in CA.T)
SHIFTS = np.arange(-440.0, 441.0, 2.0)
WIDTHS = np.array([0.0, 14.0, 30.0, 50.0])
BASES = np.array(
    [(d, q) for d in (-18.0, 0.0, 18.0) for q in (0.0, 0.5, 1.0, 1.5, 2.0)]
)
AMPS = np.arange(40.0, 201.0, 10.0)
NCTRL = 4095


def read_spectra(folder, sid):
    path = folder / (sid + ".csv.gz")
    with gzip.open(path, "rt") as stream:
        rows = sorted(csv.DictReader(stream), key=lambda r: float(r["obs_time_rv"]))
    if not rows or any(r["source_id"] != sid for r in rows):
        raise ValueError(f"Missing or mismatched source {sid}")
    if len({r["transit_id"] for r in rows}) != len(rows):
        raise ValueError(f"Repeated transit for source {sid}")
    time, flux, error = [], [], []
    for row in rows:
        if (
            row["is_contaminated"].lower() != "false"
            or int(row["deblended_ccds"])
            or int(row["combined_ccds"]) < 1
        ):
            continue
        f, e = (
            np.fromstring(row[k].strip("()[]"), sep=",") for k in ("flux", "flux_error")
        )
        if len(f) != len(V) or len(e) != len(V):
            raise ValueError(f"Invalid wavelength array for {sid}")
        good = np.isfinite(f)
        if good.mean() < 0.9:
            continue
        f[~good] = np.interp(LINEAR[~good], LINEAR[good], f[good])
        flux.append(np.clip(f, -0.2, 1.8))
        error.append(np.nanmedian(np.where(e > 0, e, np.nan)))
        time.append(float(row["obs_time_rv"]))
    t, f, e = map(np.array, (time, flux, error))
    if len(t) == 0 or not np.isfinite(t + e).all():
        raise ValueError(f"No usable data or invalid time or uncertainty for {sid}")
    w = 1 / e**2
    w = np.clip(w, 0.25 * np.median(w), 2.5 * np.median(w))
    visits = np.r_[0, np.cumsum(np.diff(t) > 1)]
    return SimpleNamespace(t=t, flux=f, err=e, w=w, visit=visits)


def highpass(y):
    return y - gaussian_filter1d(y, 170 / DV, axis=-1, mode="reflect")


def rest(data, velocity):
    return highpass(
        np.array(
            [
                1 - np.interp(WAVE * np.exp(v / C), LINEAR, row)
                for row, v in zip(data.flux, velocity)
            ]
        )
    )


def shifted(profile, speed):
    return np.array([np.interp(V - v, V, profile, left=0, right=0) for v in speed])


def waveform(t, r):
    e = r.eccentricity
    m = 2 * np.pi * (((t - 2739.375 - r.t_periastron) / r.period) % 1)
    E = m.copy()
    for _ in range(10):
        E -= (E - e * np.sin(E) - m) / (1 - e * np.cos(E))
    nu = np.arctan2(np.sqrt(1 - e * e) * np.sin(E), np.cos(E) - e)
    omega = np.deg2rad(r.arg_periastron)
    u = r.K * (np.cos(nu + omega) + e * np.cos(omega))
    phase = ((t - r.reference_time) * r.frequency - r.derived_primary_ecl_phase) % 1
    return u, np.sin(2 * np.pi * phase)


def control_clocks(data, r):
    rng = np.random.default_rng(r.seed)
    f = r.frequency
    freq = rng.uniform(0.65 * f, 1.35 * f, 2 * NCTRL)
    freq = freq[abs(freq - f) > 3 / np.ptp(data.t)][:NCTRL]
    dt = data.t - r.reference_time
    trials = np.sin(2 * np.pi * (freq[:, None] * dt - rng.uniform(size=NCTRL)[:, None]))
    aliases = np.array([abs(f - 1), f + 1, 4 - f, 4 + f, 0.5 * f, 2 * f])
    alternate = np.sin(
        2 * np.pi * (aliases[:, None, None] * dt - np.arange(40)[None, :, None] / 40)
    )
    return np.vstack([data.x, trials]), alternate.reshape(-1, len(dt))


class Residuals:
    """Remove the mean spectrum, its scaling and two derivatives in each wavelength mask."""

    def __init__(self, data, bank, mask):
        self.w = data.w
        self.mask = mask
        mean = np.average(data.y, axis=0, weights=self.w)
        basis = np.column_stack(
            [mean, np.gradient(mean), np.gradient(np.gradient(mean))]
        )
        self.Q = np.linalg.qr(basis * mask[:, None], mode="reduced")[0]
        self.y = self.project(data.y)
        self.bank = bank
        self.norm = np.linalg.norm(bank[:, len(SHIFTS) // 2, :] * mask[:, None], axis=0)
        self.norm *= np.sqrt(self.w.sum())

    def project(self, y):
        r = (y - np.average(y, axis=0, weights=self.w)) * self.mask
        return r - (r @ self.Q) @ self.Q.T

    def remove(self, profile, v):
        template = self.project(shifted(profile, v))
        weighted = self.w[:, None] * template
        a = max(0.0, np.sum(weighted * self.y) / np.sum(weighted * template))
        return self.y - a * template

    def tabulate(self, residual, width=None):
        y = self.w[:, None] * residual * self.mask
        if width is not None:
            return y @ self.bank[:, :, width] / self.norm[width]
        scores = y @ self.bank.reshape(len(V), -1)
        return scores.reshape(len(y), len(SHIFTS), len(WIDTHS)) / self.norm


def unpack(index):
    i, j, k = np.unravel_index(index, (len(BASES), len(AMPS), len(WIDTHS)))
    return (*BASES[i], AMPS[j], k)


def relative(p, u, x, sign):
    d, q, k, _ = p
    return d - (1 + q) * u + sign * k * x


def scan(table, u, clocks, sign):
    """Interpolate all velocity paths in small batches, maximizing over 1020 choices per clock."""
    base = BASES[:, 0, None] - (1 + BASES[:, 1, None]) * u
    step = SHIFTS[1] - SHIFTS[0]
    offset = np.arange(len(u)) * len(SHIFTS)
    tab = table.reshape(-1, len(WIDTHS))
    slope = np.diff(tab, axis=0)
    maxima = np.empty(len(clocks))
    best = None
    for start in range(0, len(clocks), 24):
        x = clocks[start : start + 24]
        vel = (
            base[None, :, None, :]
            + sign * AMPS[None, None, :, None] * x[:, None, None, :]
        )
        pix = (vel - SHIFTS[0]) / step
        if pix.min() < 0 or pix.max() >= len(SHIFTS) - 1:
            raise ValueError("Velocity grid too narrow")
        idx = pix.astype(int)
        frac = pix - idx
        idx += offset
        scores = np.take(slope, idx, axis=0)
        scores *= frac[..., None]
        scores += np.take(tab, idx, axis=0)
        total = scores.sum(axis=-2).reshape(len(x), -1)
        maxima[start : start + len(x)] = total.max(axis=1)
        if start == 0:
            best = unpack(total[0].argmax())
    return maxima, best


def at_velocity(table, v):
    p = (v - SHIFTS[0]) / 2
    j = np.floor(p).astype(int)
    i = np.arange(table.shape[0])
    return table[i, j] + (p - j) * (table[i, j + 1] - table[i, j])


def rank(scores):
    return (1 + np.count_nonzero(scores[1:] >= scores[0])) / len(scores)


def transfer(data, r, solar, bank):
    """Choose the two velocity paths in only one region, evaluate the other."""
    clocks, _ = control_clocks(data, r)
    rows = []
    for sign, label in ((-1, "B"), (1, "C")):
        for i, area in enumerate(("Ca", "other")):
            source = Residuals(data, bank, TAPER * ZONES[i])
            hold = Residuals(data, bank, TAPER * ZONES[1 - i])
            _, opp = scan(source.tabulate(source.y), data.u, clocks[:1], -sign)
            vo = relative(opp, data.u, data.x, -sign)
            profile = solar(WIDTHS[opp[3]])
            removed = source.remove(profile, vo)
            _, par = scan(source.tabulate(removed), data.u, clocks[:1], sign)
            trial = relative(par, data.u, clocks, sign)
            tab = hold.tabulate(hold.remove(profile, vo), par[3])
            scores = at_velocity(tab, trial).sum(axis=1)
            rows.append(
                dict(
                    tic=r.tic,
                    branch=label,
                    training=area,
                    other_K=opp[2],
                    K=par[2],
                    score=scores[0],
                    rank=rank(scores),
                )
            )
    return rows


def investigate(case, data, r, solar, bank):
    clocks, alternate = control_clocks(data, r)
    main = Residuals(data, bank, TAPER)
    raw = main.tabulate(main.y)
    peaks = {s: scan(raw, data.u, clocks, s) for s in (-1, 1)}
    records, tracks = [], {}
    for sign, label in ((-1, "B"), (1, "C")):
        opposite = peaks[-sign][1]
        opp_v = relative(opposite, data.u, data.x, -sign)
        profile = solar(WIDTHS[opposite[3]])
        table = main.tabulate(main.remove(profile, opp_v))
        values, p = scan(table, data.u, clocks, sign)
        vel = relative(p, data.u, clocks, sign)
        tracks[label] = (vel[0], WIDTHS[p[3]], -p[1] * r.K, sign * p[2])
        per_epoch = at_velocity(table[:, :, p[3]], vel[0])
        np.testing.assert_allclose(per_epoch.sum(), values[0], atol=1e-8)
        line_scores = []
        for mask in ZONES:
            sub = Residuals(data, bank, TAPER * mask)
            subtable = sub.tabulate(sub.remove(profile, opp_v), p[3])
            line_scores.append(at_velocity(subtable, vel).sum(axis=1))
        ca, other = (rank(v) for v in line_scores[:2])
        cores = sum(int(v[0] > 0) for v in line_scores[2:])
        middle = len(data.t) // 2
        early, late = per_epoch[:middle].sum(), per_epoch[middle:].sum()
        by_visit = np.bincount(data.visit, weights=per_epoch)
        share = (
            by_visit.max() / np.maximum(0.0, by_visit).sum()
            if by_visit.max() > 0
            else 1.0
        )
        sides = [data.x > 0.4, data.x < -0.4]
        plus, minus = [per_epoch[q].sum() for q in sides]
        min_visits = min(len(np.unique(data.visit[q])) for q in sides)
        passed = (
            rank(values) <= 0.005
            and max(ca, other) <= 0.05
            and cores >= 2
            and min(early, late, plus, minus) > 0
            and min_visits >= 2
            and share < 0.5
        )
        aliases = scan(table, data.u, alternate, sign)[0].reshape(6, 40).max(axis=1)
        prior = peaks[sign][0]
        records.append(
            dict(
                case=case,
                branch=label,
                epochs=len(data.t),
                visits=len(by_visit),
                raw_score=prior[0],
                raw_rank=rank(prior),
                score=values[0],
                cutoff=np.sort(values[1:])[-20],
                rank=rank(values),
                adjusted=min(1.0, 10 * rank(values)),
                accepted=int(passed),
                offset=p[0],
                ratio=p[1],
                amplitude=p[2],
                width=WIDTHS[p[3]],
                calcium_rank=ca,
                other_rank=other,
                positive_cores=cores,
                early=early,
                late=late,
                positive_side=plus,
                negative_side=minus,
                min_side_visits=min_visits,
                largest_share=share,
                daily_alias=max(aliases[:4]),
                double_period=aliases[4],
                half_period=aliases[5],
            )
        )
    return records, tracks


def synthetic(reference, solar, r, both):
    """Inject a known moving spectrum, optionally adding its opposite at the same clock."""
    data = SimpleNamespace(**vars(reference))
    data.u, data.x = waveform(data.t, r)
    rng = np.random.default_rng(r.seed + 80)
    noise = rng.normal(size=data.y.shape)
    data.w = 1 / (data.err**2 + 0.018**2)
    a, b = 0.18, 0.12 if both else 0.0
    plus = shifted(solar(20.0), -1.5 * data.u + 100 * data.x)
    minus = shifted(solar(20.0), -1.5 * data.u - 120 * data.x)
    data.y = (1 - a - b) * data.y + a * plus + b * minus
    data.y += 0.018 * highpass(0.88 * noise + 0.28 * np.roll(noise, 1, axis=1))
    return data


def targets():
    with (HERE / "verify_targets.csv").open() as f:
        for row in csv.DictReader(f):
            yield SimpleNamespace(
                **{
                    key: (
                        value
                        if key in ("tic", "source_id")
                        else int(value) if key == "seed" else float(value or "nan")
                    )
                    for key, value in row.items()
                }
            )


def record(name, rows, out):
    if out is not None:
        out.mkdir(parents=True, exist_ok=True)
        with (out / name).open("w", newline="") as stream:
            writer = csv.DictWriter(stream, fieldnames=rows[0], lineterminator="\n")
            writer.writeheader()
            for row in rows:
                writer.writerow(
                    {
                        k: (
                            format(v, ".10g")
                            if isinstance(v, (float, np.floating))
                            else v
                        )
                        for k, v in row.items()
                    }
                )
        return
    with (HERE / "verify_reference.json").open() as stream:
        expected = json.load(stream)[name]
    if len(expected) != len(rows):
        raise ValueError(f"Changed row count in {name}")
    for ours, original in zip(rows, expected):
        for key, value in ours.items():
            if isinstance(value, str):
                if original[key] != value:
                    raise ValueError(f"Different identifier in {name}")
            else:
                np.testing.assert_allclose(
                    value,
                    float(original[key]),
                    rtol=5e-5,
                    atol=1e-5,
                    err_msg=f"{name} {key}",
                )
    print(f"Matched {name}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--spectra", required=True, type=Path)
    parser.add_argument(
        "--output",
        type=Path,
        help="Write new tables instead of comparing to the supplied tables",
    )
    args = parser.parse_args()
    if args.output is not None and args.output.resolve() == HERE:
        parser.error("Choose an output directory separate from the reference tables")
    ref = read_spectra(args.spectra, REFERENCE)
    ref.y = rest(ref, np.full(len(ref.t), 11.6))
    median = np.median(ref.y, axis=0)

    def solar(width):
        return median if width == 0 else gaussian_filter1d(median, width / DV)

    bank = np.stack([shifted(solar(width), SHIFTS).T for width in WIDTHS], axis=2)
    records, comparisons, profiles, bands = [], [], [], []
    chronology = []
    with (HERE / "orbits.csv").open() as h:
        settings = {row["sid"]: row for row in csv.DictReader(h)}
    with (HERE / "tests.csv").open() as h:
        earlier = {
            row["sid"]: int(float(row["n"]))
            for row in csv.DictReader(h)
            if row["stage"] == "discover"
        }
    systems = list(targets())
    for r in systems:
        d = read_spectra(args.spectra, r.source_id)
        d.u, d.x = waveform(d.t, r)
        d.y = rest(d, d.u + r.gamma)
        print(f"Testing TIC {r.tic}", flush=True)
        rows, tracks = investigate(r.tic, d, r, solar, bank)
        records.extend(rows)
        bands.extend(transfer(d, r, solar, bank))
        chronology.extend(
            forward(d, r, solar, DV, EDGE, settings[r.source_id], earlier[r.source_id])
        )
        losses, profile = compare(d, r, tracks, solar, DV, EDGE)
        comparisons.extend(losses)
        profiles.append(profile)
    injection_clock = next(target for target in systems if target.tic == "368334842")
    for label, both in [("positive_only", False), ("both_signs", True)]:
        print(f"Testing control {label}", flush=True)
        sample = synthetic(ref, solar, injection_clock, both)
        records.extend(investigate(label, sample, injection_clock, solar, bank)[0])
    record("verify_forward.csv", chronology, args.output)
    record("verify_transfer.csv", bands, args.output)
    record("verify_branches.csv", records, args.output)
    record("verify_predictions.csv", comparisons, args.output)
    record("verify_profiles.csv", profiles, args.output)


if __name__ == "__main__":
    main()

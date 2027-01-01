"""Offline IR85 replay from the HD 333425 image photometry and locked forecasts.

Run python ir_check.py for scores, --json for all diagnostics, --urls to print
the IRSA locations, or --archive DIRECTORY to check the original FITS bytes.
The calculation uses Python and NumPy. No network access or file writes.
"""

import argparse
import csv
import hashlib
import json
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent
DIGESTS = {
    "ir_photometry.csv": "e5d9c1de2d4058b46f79cc810aae2ea858d4e1b6769862720c1440a07f34f1ef",
    "ir_schedule.csv": "84c827522607759adff8cbc6f03131f22453378d3ceb5c4c7d64f8a14503ebf3",
}
CLOCKS = (
    "all",
    "noG",
    "out",
    "timing",
    "minimal",
    "poly1",
    "poly2",
    "poly3",
    "poly4",
    "poly5",
    "gaia0",
)
STARS = (0, 1, 56, 93, 152, 287, 443, 602)
DEPTH = np.array([0.22, 0.28])
BASE = "https://irsa.ipac.caltech.edu/ibe/data/wise/"
CUT = "?center=300.938532353,29.343309672deg&size=160pix"


def table(name):
    data = (ROOT / name).read_bytes().replace(b"\r\n", b"\n")
    if hashlib.sha256(data).hexdigest() != DIGESTS[name]:
        raise ValueError(f"{name} has changed")
    for row in csv.DictReader(data.decode("ascii").splitlines()):
        yield {
            key: (
                val
                if key in {"frameid", "utc", "sha256", "cc_flags", "ph"}
                else float(val or "nan")
            )
            for key, val in row.items()
        }


def load():
    dates = {r["frameid"]: r for r in table("ir_schedule.csv")}
    assert len(dates) == 418 and sum(t["extra"] == 0 for t in dates.values()) == 379
    expected = set()
    for key, t in dates.items():
        g = int(t["grp"])
        t["gaia0"] = 0.0
        old = g in (0, 1)
        for band in (1, 2):
            flag = (
                t["q"] > 0
                and t["saa_sep"] > 5
                and t["cc_flags"][band - 1] == "0"
                and (old or t["ph"][band - 1] in ("A", "B"))
            )
            assert flag == bool(int(t["valid"]) & band)
            if old and band == 2:
                assert t["cc_flags"][1] == "d"
            if g not in (-1, 2) and (flag or (old and band == 2)):
                expected.add((key, band))
    rows = []
    for p in table("ir_photometry.csv"):
        key, band = p["frameid"], int(p["b"])
        expected.remove((key, band))
        r = {**dates[key], **p}
        r["flag"] = bool(int(r["valid"]) & band)
        good = (
            r["f0"] > 0
            and 0 < 1.08574 * r["e0"] < 0.12 * r["f0"]
            and np.hypot(r["cx"], r["cy"]) < 2
            and r["chi"] < 5
            and r["chic"] < 5
            and r["cov"] > 0.63
            and r["core"] > 0.030
            and r["nc"] >= 8
            and r["mad"] < 0.05
            and 0.8 < r["zp"] < 1.2
        )
        assert good == bool(int(r["ok"]) & 1), key
        rows.append(r)
    assert not expected and len(rows) == 675
    assert (
        sum(r[prod + "_n"] for r in rows for prod in ("int", "msk", "unc")) == 122257811
    )
    return sorted(rows, key=lambda a: (a["mjd"], a["b"]))


def products(row):
    """The archive files used .fits.gz locally even for compressed intensity."""
    frame = row["frameid"]
    scan, number = frame[:-3], frame[-3:]
    release = {0: "allsky/4band_p1bm_frm", 1: "postcryo/2band_p1bm_frm"}.get(
        int(row["grp"]), "neowiser/p1bm_frm"
    )
    prefix = f"{BASE}{release}/{scan[-2:]}/{scan}/{number}/"
    for prod in ("int", "msk", "unc"):
        name = f"{frame}-w{int(row['b'])}-{prod}-1b.fits"
        url = prefix + name + ("" if prod == "int" else ".gz") + CUT
        yield name + ".gz", url, int(row[prod + "_n"])


def verify_archive(rows, path):
    checked = 0
    for r in rows:
        digest = hashlib.sha256()
        for name, _, size in products(r):
            payload = (path / name).read_bytes()
            if len(payload) != size:
                raise ValueError(f"Byte count changed in {name}")
            digest.update(payload)
            checked += 1
        if digest.hexdigest() != r["sha256"]:
            raise ValueError(f"Cutouts changed at {r['frameid']} W{int(r['b'])}")
    return checked


def eclipse(d, k, limb):
    """Fraction of the eclipsed disc blocked. Integrate 60 radial annuli."""
    r = np.linspace(0, 1, 61)
    intensity = 1 - limb + limb * np.sqrt(1 - (r[:-1] ** 2 + r[1:] ** 2) / 2)
    weight = intensity - np.r_[intensity[1:], 0.0]
    a = r[1:, None]
    d = np.maximum(1e-10, d[None, :])
    u = (d * d + a * a - k * k) / (2 * d * a)
    v = (d * d + k * k - a * a) / (2 * d * k)
    product = (a + k + d) * (a + k - d) * (a - k + d) * (-a + k + d)
    area = (
        a * a * np.arccos(np.clip(u, -1, 1))
        + k * k * np.arccos(np.clip(v, -1, 1))
        - 0.5 * np.sqrt(np.maximum(0.0, product))
    )
    return (weight @ area) / (weight @ (np.pi * r[1:] ** 2))


def profiles(rows, limb):
    """One template per band measurement, candidate clock and eclipse type."""
    lag = np.array([[r["x"] - r[c] for c in CLOCKS] for r in rows])
    kinds = np.array([r["kind"] for r in rows])
    radii = 0.2285581888 * np.array([1.0, 1.1050654937]) / (1 + 1.1050654937)
    result = np.zeros((*lag.shape, 2))
    for j in (0, 1):
        m, n = np.where((kinds[:, None] == j) & (np.abs(lag) < 15000))
        phase = (
            lag[m, n]
            * (2 * np.pi * 0.35068196218180625 / 86400)
            * (1 + 0.0033926221 * (2 * j - 1))
        )
        d = np.abs(np.sin(phase)) / radii[j]
        result[m, n, j] = eclipse(d, radii[1 - j] / radii[j], limb)
    return result


def eligible(row, mode, star):
    if mode == "extension":
        return row["flag"] and row["ok10"] == 1
    if row["extra"] or not (row["flag"] or mode == "2010flag"):
        return False
    if mode == "strict" and row["sep"] >= 2:
        return False
    return bool(int(row["ok"]) & (1 << STARS.index(star)))


def prepare(rows, design, b, mode="primary", star=0, nominal=None):
    idx = [i for i, r in enumerate(rows) if r["b"] == b and eligible(r, mode, star)]

    def col(key):
        return np.array([rows[i][key] for i in idx])

    g = col("grp").astype(int)
    assert np.array_equal(g < 5, col("time") < 2000)
    X = design[idx].copy()
    f, err = col(f"f{star}"), col(f"e{star}")
    if mode == "extension":
        ratio = col("zp") / col("zp10")
        f *= ratio
        err *= ratio
    flux = f.copy()
    if mode in ("alt", "near", "far"):
        flux = col(mode)
    if mode == "native":
        flux *= col("zp")
    pred = X[:, 0] @ DEPTH if nominal is None else nominal[idx]
    if mode == "injection":
        flux *= 1 - pred
    y = np.zeros(len(idx))
    sigma = np.zeros(len(idx))
    for h in np.unique(g):
        k = g == h
        ref, med = np.median(f[k]), np.median(flux[k])
        u = np.maximum(0.021 if b == 1 else 0.026, np.hypot(0.010, err[k] / ref))
        if mode in ("near", "far"):
            u = np.maximum(u, u * ref / med)
        sigma[k] = u
        y[k] = 1 - flux[k] / med
        # The held visit has its own intercept. Its depths come from other visits.
        w = u**-2
        y[k] -= np.average(y[k], weights=w)
        X[k] -= np.average(X[k], axis=0, weights=w)
    assert np.isfinite(y + sigma).all() and (sigma > 0).all()
    return g, X / sigma[:, None, None], y / sigma, sigma, pred


def fit_band(data, omit=None):
    """Refit both depths on every fold by a fresh least-squares solve."""
    g, X, y, sigma, pred = data
    use = np.ones(len(g), dtype=bool) if omit is None else ~np.isin(g, omit)
    visits = np.unique(g[use])
    loss = np.zeros((len(CLOCKS), 23))
    amp = np.empty((len(CLOCKS), 2))
    residual = np.zeros(len(g))
    for i, clock in enumerate(CLOCKS):
        model = X[:, i, :]
        amp[i] = np.linalg.lstsq(model[use], y[use], rcond=None)[0]
        for h in visits:
            train, test = use & (g != h), g == h
            depths = np.linalg.lstsq(model[train], y[train], rcond=None)[0]
            e = y[test] - model[test] @ depths
            loss[i, h] = e @ e
            if i == 0:
                residual[test] = e * sigma[test]
    delta = loss - loss[0]
    gain = delta.sum(axis=1)
    err = residual[use]
    return dict(
        loss=loss.sum(axis=1),
        gain=gain,
        early=delta[:, :5].sum(axis=1),
        leave=gain - delta.max(axis=1),
        amp=amp,
        n=int(use.sum()),
        visits=len(visits),
        events=int((pred[use] > 0.01).sum()),
        rms=err.std(ddof=1),
        mad=1.4826 * np.median(np.abs(err - np.median(err))),
    )


def pair(data, omit=None):
    bands = [fit_band(part, omit) for part in data]
    stats = {
        k: (bands[0][k] + bands[1][k]) / 2 for k in ("loss", "gain", "early", "leave")
    }
    gains = stats["gain"]
    amps = np.array([one["amp"][0] for one in bands])
    checks = dict(
        polynomials=min(gains[5:10]) > 12,
        published=gains[10] > 12,
        minimal=gains[4] > 8,
        leave=min(stats["leave"][5:10]) > 0,
        early_line=stats["early"][5] > 0,
        early_high=min(stats["early"][6:10]) > 8,
        noG=min(gains[5:10]) > gains[1],
        line_by_band=min(v["gain"][5] for v in bands) > 0,
        physical=(amps.min() >= 0.05 and amps.max() <= 0.50),
    )
    return dict(**stats, bands=bands, tests=checks, clock=all(checks.values()))


def contrasts(data):
    """Conditional paired sign diagnostic, with the nuisance fit held fixed."""

    def sums(x):
        values = np.zeros(1)
        for v in x:
            values = np.r_[values + v, values - v]
        return values

    out = {}
    for i in [5, 6, 7, 8, 9, 10, 4]:
        score = np.zeros(23)
        length = 0
        for g, X, y, _, _ in data:
            base = X[:, i]
            direction = (X[:, 0] - base) @ DEPTH
            direction -= base @ np.linalg.lstsq(base, direction, rcond=None)[0]
            resid = y - base @ np.linalg.lstsq(base, y, rcond=None)[0]
            score += np.bincount(g, weights=direction * resid, minlength=23)
            length += direction @ direction
        active = score[np.abs(score) > 1e-8]
        mid = len(active) // 2
        a, b = sums(active[:mid]), np.sort(sums(active[mid:]))
        count = int((len(b) - np.searchsorted(b, active.sum() - a - 1e-9)).sum())
        total = len(a) * len(b)
        out[CLOCKS[i]] = dict(
            scale=score.sum() / length,
            active=len(active),
            positive=int((active > 0).sum()),
            extreme=count,
            signs=total,
            rank=count / total,
            rank7=min(1.0, 7 * count / total),
            maxfrac=np.abs(score).max() / np.abs(score).sum(),
        )
    return out


def evaluate(rows):
    designs = {u: profiles(rows, u) for u in (0.18, 0.0, 0.45)}

    nominal = designs[0.18][:, 0] @ DEPTH

    def prep(mode="primary", star=0, limb=0.18):
        return [prepare(rows, designs[limb], b, mode, star, nominal) for b in (1, 2)]

    def coverage(p):
        return min(b["n"] for b in p["bands"])

    data = prep()
    primary = pair(data)
    criteria = dict(clock=primary["clock"], size=coverage(primary) >= 220)
    omitted, amplitudes = {}, []
    for h in sorted(set(np.concatenate([v[0] for v in data]))):
        q = pair(data, h)
        omitted[int(h)] = q["gain"]
        amplitudes.append([v["amp"][0] for v in q["bands"]])
    jack = np.std(amplitudes, axis=0) * np.sqrt(len(omitted) - 1)
    criteria["literal_omission"] = np.min(np.array(list(omitted.values()))[:, 5:10]) > 0
    modes = (
        "alt",
        "near",
        "far",
        "native",
        "strict",
        "extension",
        "2010flag",
        "ld0",
        "ld45",
    )
    variants = {
        m: pair(prep(m, limb={"ld0": 0.0, "ld45": 0.45}.get(m, 0.18))) for m in modes
    }
    for mode in ("alt", "strict", "extension"):
        criteria[mode + "_line"] = variants[mode]["gain"][5] > 0
    red = pair(prep("neighbour", 1))
    criteria["neighbour"] = (
        coverage(red) >= 160
        and max(np.max(np.abs(b["amp"][0])) for b in red["bands"]) < 0.05
    )
    controls, plants = {}, {}
    for star in STARS[2:]:
        c = pair(prep("check", star))
        if coverage(c) >= 160:
            controls[star] = c
            plants[star] = pair(prep("injection", star))
    scatter = np.median(
        [[v["mad"] for v in c["bands"]] for c in controls.values()], axis=0
    )
    criteria["control_count"] = len(controls) >= 3
    criteria["control_gate"] = not any(c["clock"] for c in controls.values())
    criteria["plant_recovery"] = 2 * sum(c["clock"] for c in plants.values()) >= len(
        controls
    )
    criteria["control_scatter"] = np.all(scatter < 0.03)
    return dict(
        clocks=CLOCKS,
        primary=primary,
        omitted=omitted,
        jackknife=jack,
        without_2010=pair(data, (0, 1)),
        contrasts=contrasts(data),
        variants=variants,
        red=red,
        controls=controls,
        injections=plants,
        scatter=scatter,
        criteria=criteria,
        decision=all(criteria.values()),
    )


def show(results):
    p = results["primary"]
    print("HD 333425   IR85   WISE and NEOWISE image photometry")
    print(
        "Positive gain favours the locked nonlinear clock. Loss is weighted squared error."
    )
    print("clock          loss      gain     early     leave        W1        W2")
    for i, name in enumerate(CLOCKS):
        values = [p[k][i] for k in ("loss", "gain", "early", "leave")]
        values.extend(b["gain"][i] for b in p["bands"])
        print(f"{name:9s}" + "".join(f"{z:10.4f}" for z in values))
    print(
        "Mode          n1   n2      p1      s1      p2      s2   line gain   clock gate"
    )
    groups = {"primary": p, **results["variants"], "red": results["red"]}
    for label, key in [("check", "controls"), ("plant", "injections")]:
        groups.update({label + str(i): v for i, v in results[key].items()})
    for mode, q in groups.items():
        a, b = q["bands"]
        nums = list(a["amp"][0]) + list(b["amp"][0])
        print(
            f"{mode:12s}{a['n']:4d} {b['n']:4d}"
            + "".join(f"{x:8.4f}" for x in nums)
            + f"  {q['gain'][5]:9.4f}    {q['clock']}"
        )
    print(
        "Minimum polynomial gain after deleting and refitting each visit",
        np.round(np.min(list(results["omitted"].values()), axis=0)[5:10], 4),
    )
    print(
        "Exploratory gains without 2010, in clock order",
        np.round(results["without_2010"]["gain"], 4),
    )
    print("Depth visit jackknife errors W1 then W2", np.round(results["jackknife"], 5))
    print(
        "Eligible controls, raw passes, planted recoveries",
        len(results["controls"]),
        sum(v["clock"] for v in results["controls"].values()),
        sum(v["clock"] for v in results["injections"].values()),
    )
    print("Median control scatter", np.round(results["scatter"], 5))
    print("Conditional paired signs, extreme / total, then sevenfold adjusted fraction")
    for name, v in results["contrasts"].items():
        print(f"{name:9s} {v['extreme']:5d} / {v['signs']:8d}    {v['rank7']:.7f}")
    print(
        "Primary conditions",
        ", ".join(f"{k}={bool(v)}" for k, v in results["criteria"].items()),
    )
    print("IR85", "PASS" if results["decision"] else "FAIL")
    print(
        "The strict centroid subset is inconclusive. The physical association remains open."
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    modes = parser.add_mutually_exclusive_group()
    modes.add_argument(
        "--json", action="store_true", help="print every score and diagnostic"
    )
    modes.add_argument("--urls", action="store_true", help="print the 2025 source URLs")
    modes.add_argument("--archive", type=Path, help="check the downloaded FITS files")
    args = parser.parse_args()
    rows = load()
    if args.urls:
        for row in rows:
            for _, url, _ in products(row):
                print(url)
    elif args.archive:
        print("Verified products", verify_archive(rows, args.archive))
    else:
        results = evaluate(rows)
        if args.json:
            print(json.dumps(results, default=lambda v: v.tolist(), allow_nan=False))
        else:
            show(results)


if __name__ == "__main__":
    main()

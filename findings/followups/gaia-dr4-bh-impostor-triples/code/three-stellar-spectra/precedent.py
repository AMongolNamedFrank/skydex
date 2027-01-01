"""Check the closest LAMOST literature by position, plate, fibre and exposure.

Read the Li et al. (2025) MRT, Wang et al. (2025) CSVs and corrected Han et al. (2026) MRT.
No spectra or fitted velocities are needed as input.
"""

from pathlib import Path
import argparse, csv, hashlib
from urllib.request import Request, urlopen
import numpy as np
from astropy.coordinates import SkyCoord

HERE = Path(__file__).resolve().parent
BASE = "https://content.cld.iop.org/journals/0067-0049/"
TARGETS = (445479192, 368334842, 244286141)
TABLES = {
    "apjsadf2a0t5_mrt.csv": "d443baae09ef70ef1c6bfca0736ae4199477ddc1ea5ed0a873528809cee7683f",
    "apjsadf2a0t6_mrt.csv": "c768e37113b20421c3b8ebd5e3a9b1c0e88f6768bbe406cc8ae78109d1bcac34",
    "apjsad9010t3_mrt.txt": "3a61a761b74de0b7c8b227c7a83cb8ac5d8e85f64969321158e2f1bfc0354d6f",
    "apjsad9010t4_mrt.txt": "d2600dd372f0258b01f57cf100a705094e20d791c7a4484ea31ec4863f505d82",
    "apjsaeac2dt3_mrt.txt": "4ac042d9b21d42bd712ceb5b31b9be3969063874736f468515ddca932a728833",
    "apjsaeac2dt4_mrt.txt": "8aee08d4cc63ccdb4f10142bdd2865ef3cab3ee092a7d06fdc6df3850ed39108",
    "apjsaeac2dt5_mrt.txt": "f95a485e2105e1ada05200564fc7ee054cc2dd9848b1f2897f0ff0ac43d7a0bd",
    "apjsaeac2dt6_mrt.txt": "9a071832049e8b17504d4ae8fa02be4633aebc7203f146b6dba6ad9681c6ccd2",
    "apjsaeac2dt7_mrt.txt": "c4399a2abab305c78bd49ca326c7c448d2833dcf33ebef4dc9bc4b8a69fff010",
}


def publisher_table(name):
    """Resolve the current public MRT link on the publisher's article."""
    from html.parser import HTMLParser
    from urllib.parse import urlsplit

    class Links(HTMLParser):
        selected = None

        def handle_starttag(self, tag, attributes):
            if tag != "a":
                return
            href = dict(attributes).get("href") or ""
            p = urlsplit(href)
            if p.scheme != "https" or p.netloc not in (
                "cfn-live-content-bucket-iop-org.s3.eu-west-1.amazonaws.com",
                "content.cld.iop.org",
            ):
                return
            if p.path == "/journals/0067-0049/280/1/37/revision1/" + name:
                self.selected = href

    reader = Links()
    article = "https://iopscience.iop.org/article/10.3847/1538-4365/adf2a0"
    headers = {
        "User-Agent": "StellarCatalogueReview/1.0 (small academic literature queries)"
    }
    with urlopen(Request(article, headers=headers), timeout=60) as h:
        reader.feed(h.read(4000000).decode("utf-8", "replace"))
    if not reader.selected:
        raise ValueError(f"Download {name} via the article for Wang et al. 2025.")
    try:
        with urlopen(Request(reader.selected, headers=headers), timeout=80) as h:
            return h.read(5000000)
    except OSError:
        raise ValueError(
            f"Place the published Wang table {name} in the table directory."
        ) from None


def table(path, download):
    han = path.name.startswith("apjsae")
    sub = "286/2/80/revision7/" if han else "276/1/11/revision1/"
    if path.is_file():
        data = path.read_bytes()
    elif download and path.suffix == ".csv":
        data = publisher_table(path.name)
    elif download:
        with urlopen(BASE + sub + path.name, timeout=80) as h:
            data = h.read(10000000)
    else:
        raise FileNotFoundError(path)
    if hashlib.sha256(data).hexdigest() != TABLES[path.name]:
        raise ValueError(f"Check version of {path.name}")
    if not path.exists():
        path.parent.mkdir(parents=True, exist_ok=True)
        with path.open("xb") as f:
            f.write(data)
    rows = data.decode("utf-8").splitlines()
    if path.suffix == ".csv":
        body = list(csv.DictReader(rows))
        v = [(float(row["R.A.(deg)"]), float(row["Decl.(deg)"])) for row in body]
        return body, SkyCoord(*np.asarray(v).T, unit="deg")
    n = max(i for i, row in enumerate(rows) if row.startswith("------"))
    body = [row for row in rows[n + 1 :] if row.strip()]
    v = [
        (
            (float(row[16:26]), float(row[27:36]))
            if han
            else (float(row[:10]), float(row[11:20]))
        )
        for row in body
    ]
    return body, SkyCoord(*np.asarray(v).T, unit="deg")


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--tables", type=Path, default=Path("papers"))
    ap.add_argument("--download", action="store_true")
    opt = ap.parse_args()
    with (HERE / "orbits.csv").open() as h:
        pos = {
            int(r["tic"]): SkyCoord(float(r["ra"]), float(r["dec"]), unit="deg")
            for r in csv.DictReader(h)
            if r["tic"]
        }
    with (HERE / "optical_forecast.csv").open() as h:
        exp = {r["LMJM"]: r for r in csv.DictReader(h)}
    for f in TABLES:
        rows, tab = table(opt.tables / f, opt.download)
        print(f, len(rows), "data rows")
        for tic in TARGETS:
            d = pos[tic].separation(tab).arcsec
            ix = np.flatnonzero(d < 10)
            print(tic, len(ix), "within 10 arcsec. Nearest (arcsec)", round(min(d), 3))
            if f.endswith(".csv"):
                nmatch = (2 if "t5_" in f else 1) if tic == 445479192 else 0
                assert len(ix) == nmatch
                for i in ix:
                    row = rows[i]
                    assert row["Gaia_Source_ID"] == "505476629519002112"
                    if "t5_" in f:
                        visits = {
                            v["visit"]
                            for v in exp.values()
                            if (v["planid"], int(v["spid"]), int(v["fiber"]))
                            == (row["Planid"], int(row["Spid"]), int(row["Fiberid"]))
                        }
                        assert len(visits) == 1 and row["Coadd"] == "*"
                        print(
                            " Row",
                            i + 1,
                            "visit",
                            visits.pop(),
                            row["RV1(km/s)"],
                            row["RV2(km/s)"],
                            "km/s",
                        )
                    else:
                        assert row["Uid"] == "G16869845133045" and not row["P(day)"]
                        print(" Row", i + 1, row["Uid"], "without a period")
            elif tic == 445479192 and f == "apjsaeac2dt3_mrt.txt":
                if len(ix) != 8:
                    raise ValueError("Check SB2 crossmatch")
                for i in ix:
                    r = rows[i]
                    lmjm = r[80:88].strip()
                    obs = exp[lmjm]
                    plate = f"{obs['planid']}_sp{int(obs['spid']):02d}-{int(obs['fiber']):03d}.fits"
                    if not r[37:79].strip().endswith(plate):
                        raise ValueError("Fibre mismatch")
                    print(
                        " Visit",
                        obs["visit"],
                        lmjm,
                        r[:15],
                        float(r[108:115]),
                        float(r[123:130]),
                        "km/s",
                    )
            elif len(ix):
                raise ValueError("Unexpected additional match")
            if tic == 445479192 and f == "apjsaeac2dt4_mrt.txt":
                print(" Nearest triple entry:", rows[int(np.argmin(d))][:88])


if __name__ == "__main__":
    main()

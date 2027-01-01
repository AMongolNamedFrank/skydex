"""Public GET requests only, JPL Horizons observer tables at visit times."""

import subprocess
import urllib.parse
import urllib.request
import pathlib

for obj, date in zip(
    [1, 2, 10], ["2023-01-18 22:32", "2022-10-01 15:26", "2022-08-01 03:25"]
):
    for origin in ["-170", "@0"]:
        path = pathlib.Path(f"work/geo{obj}_{origin}.txt")
        if path.exists():
            continue
        params = dict(
            COMMAND=f"{obj};",
            CENTER="500@-170" if origin == "-170" else "500@0",
            TLIST=date,
            QUANTITIES="1,13,19,20",
            CSV_FORMAT="YES",
            EXTRA_PREC="YES",
        )
        url = (
            "https://ssd.jpl.nasa.gov/api/horizons.api?format=text&"
            + urllib.parse.urlencode({k: "'" + v + "'" for k, v in params.items()})
        )
        try:
            s = subprocess.check_output(
                ["curl", "-fsS", "--max-time", "20", url]
            ).decode()
            if "$$SOE" not in s:
                print(s[:1300])
                continue
            path.write_text(s)
            print(s.split("$$EOE")[0][-550:])
        except Exception as e:
            print(e)

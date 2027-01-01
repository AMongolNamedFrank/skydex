"""Reconstitute the local public HITRAN line list if needed. No API keys."""

import subprocess
from pathlib import Path
import hashlib

target = Path("work/h2o.par")
if not target.exists():
    request = subprocess.run(
        [
            "curl",
            "-fsSL",
            "--max-time",
            "60",
            "https://hitran.org/lbl/api?iso_ids_list=1&numin=3400&numax=4000",
        ],
        stdout=subprocess.PIPE,
    )
    # Some HTTP relays convert CRLF to LF while retaining the old Content-Length.
    # Accept only the exact observed catalogue when a transfer is reported short.
    raw = request.stdout.replace(b"\r\n", b"\n")
    if (
        request.returncode
        and hashlib.sha256(raw).hexdigest()
        != "eda9d276ef0544ed46966bc86ff485be104b27e6ace1d78f863d5b2a76ae22f9"
    ):
        request.check_returncode()
    target.write_bytes(raw)
rows = target.read_text().splitlines()
assert all(len(t) == 160 and t[:3] == " 11" for t in rows)
assert float(rows[0][3:15]) < 3401 and float(rows[-1][3:15]) > 3999
print(len(rows), "water transitions")

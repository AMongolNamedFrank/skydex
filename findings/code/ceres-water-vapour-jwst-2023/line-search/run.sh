#!/bin/bash
set -eo pipefail
mkdir -p .cache work
if [ ! -d .venv ]; then
    TMPDIR="$PWD/.cache" python3 -m venv .venv
    source env.sh
    python -m pip install -r requirements.txt
fi
source env.sh
python geometry.py
python reference.py
python inspectw.py
python extract.py | tee work/extract.log
python centre.py
python reduce.py | tee work/reduce.log
python search.py | tee work/search.log
python check.py
python inject.py | tee work/inject96.log
python independent.py | tee work/alt.log
python tables.py
python figure.py

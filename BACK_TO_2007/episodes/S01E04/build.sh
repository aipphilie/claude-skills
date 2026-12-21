#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/../.."
d=episodes/S01E04
export PYTHONPATH=.:episodes/S01E01:episodes/S01E02:episodes/S01E03:$d
if ! test -x .venv/bin/python; then python3 -m venv .venv; fi
py=.venv/bin/python
if ! "$py" -c 'import numpy,skia,PIL' 2>/dev/null; then "$py" -m pip install -r requirements.txt; fi
"$py" "$d/soundtrack.py"
"$py" "$d/render.py"
"$py" "$d/bonus.py"
"$py" "$d/check.py"

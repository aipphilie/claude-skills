#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/../.."
export PYTHONPATH=.:episodes/S01E01:episodes/S01E02
if [[ ! -x .venv/bin/python ]]; then python3 -m venv .venv; fi
if ! .venv/bin/python -c 'import skia,numpy,PIL' 2>/dev/null; then .venv/bin/python -m pip install -r requirements.txt; fi
if [[ ! -f work/e2/subs.json ]]; then .venv/bin/python episodes/S01E02/mix.py; fi
.venv/bin/python episodes/S01E03/recap.py
ffmpeg -v error -xerror -i episodes/S01E03/recap.mp4 -f null -

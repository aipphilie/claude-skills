#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/../.."
d=episodes/S01E01
export PYTHONPATH=.
if [[ ! -x .venv/bin/python ]]; then python3 -m venv .venv; fi
py=.venv/bin/python
if ! "$py" -c 'import numpy, skia, PIL' 2>/dev/null; then
    "$py" -m pip install -r requirements.txt
fi
"$py" "$d/edit.py"
"$py" "$d/film.py"
ffmpeg -v error -y -i "$d/S01E01.mp4" -vf scale=540:960:flags=lanczos -c:v libx264 -preset veryfast -profile:v baseline -level 3.1 -crf 19 -threads 2 -c:a copy -movflags +faststart "$d/mobile.mp4"
"$py" "$d/covers.py"
"$py" "$d/check.py"

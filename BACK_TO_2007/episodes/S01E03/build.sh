#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/../.."
d=episodes/S01E03
export PYTHONPATH=.:episodes/S01E01:episodes/S01E02
if [[ ! -x .venv/bin/python ]]; then python3 -m venv .venv; fi
py=.venv/bin/python
if ! "$py" -c 'import numpy, skia, PIL' 2>/dev/null; then
    "$py" -m pip install -r requirements.txt
fi
"$py" "$d/mix.py"
"$py" "$d/film.py"
bash "$d/recap.sh"
ffmpeg -v error -y -i "$d/S01E03.mp4" -vf scale=540:960:flags=lanczos -c:v libx264 -preset veryfast -profile:v high -level 3.1 -crf 26 -threads 2 -c:a aac -ac 1 -b:a 96k -movflags +faststart "$d/mobile.mp4"
"$py" "$d/covers.py"
"$py" "$d/check.py"

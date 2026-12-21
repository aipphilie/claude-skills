#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
command -v ffmpeg >/dev/null
command -v ffprobe >/dev/null
if [[ ! -x .venv/bin/python ]]; then
    python3 -m venv .venv
fi
if ! .venv/bin/python -c 'import numpy, skia, PIL' 2>/dev/null; then
    .venv/bin/python -m pip install --no-cache-dir -r requirements.txt
fi
.venv/bin/python build.py
.venv/bin/python tools/check.py --render out/ACTING_18s.mp4
.venv/bin/python verify.py
.venv/bin/python likeness.py
ffmpeg -v error -y -i out/ACTING_18s.mp4 -vf scale=540:960:flags=lanczos \
    -c:v libx264 -threads 1 -profile:v baseline -level:v 3.1 -crf 19 -pix_fmt yuv420p \
    -movflags +faststart -c:a copy out/ACTING_mobile.mp4
.venv/bin/python mobile_check.py

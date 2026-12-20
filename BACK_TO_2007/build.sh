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

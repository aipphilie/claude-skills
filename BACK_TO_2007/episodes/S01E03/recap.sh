#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/../.."
d=episodes/S01E03
python3 "$d/recap.py"
ffmpeg -v error -xerror -i "$d/recap.mp4" -f null -

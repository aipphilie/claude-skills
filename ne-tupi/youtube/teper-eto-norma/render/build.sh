#!/usr/bin/env bash
set -euo pipefail

here=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)
root=$(cd "$here/../../.." && pwd)
export NETUPI_WORK=${NETUPI_WORK:-/tmp/netupi-norma-work}
output=${NETUPI_OUTPUT:-/tmp/netupi-norma-out}
mkdir -p "$NETUPI_WORK" "$output"
export NETUPI_POSES=${NETUPI_POSES:-$NETUPI_WORK/kadry}
export PYTHONDONTWRITEBYTECODE=1

python "$here/tts.py"
if [[ ! -s "$NETUPI_POSES/idle/000.png" ]]; then
    cp "$root/render/divan/kod/3d/index.html" "$NETUPI_WORK/model.html"
    if [[ ! -s "$NETUPI_WORK/three.module.js" ]]; then
        curl -fsSL https://cdn.jsdelivr.net/npm/three@0.160.0/build/three.module.js -o "$NETUPI_WORK/three.module.js"
    fi
    python "$here/poses.py"
    node "$here/poses.cjs"
fi
python "$here/film.py" --preview "$NETUPI_WORK/preview"
python "$here/mix.py" "$NETUPI_WORK/mix.m4a" "$NETUPI_WORK/chapters.ffmeta"
python "$here/film.py" --output "$NETUPI_WORK/video.mp4"
ffmpeg -y -v error -i "$NETUPI_WORK/video.mp4" -i "$NETUPI_WORK/mix.m4a" \
    -f ffmetadata -i "$NETUPI_WORK/chapters.ffmeta" -map 0:v:0 -map 1:a:0 \
    -map_metadata 2 -map_chapters 2 -c copy -movflags +faststart "$output/teper-eto-norma.mp4"
cp "$NETUPI_WORK/preview/cover.jpg" "$output/teper-eto-norma-oblozhka.jpg"

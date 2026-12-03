#!/usr/bin/env bash
set -euo pipefail

here=$(cd -- "$(dirname -- "$0")" && pwd)
export PYTHONDONTWRITEBYTECODE=1
work=$1
poses=$2
three=$3
out=$4
export NETUPI_WORK="$work" NETUPI_POSES="$poses"
mkdir -p "$work" "$out"

python "$here/tts.py"
node "$here/render-kassa.cjs" "$three" "$work/kassa.mp4"
ffmpeg -v error -y -i "$work/kassa.mp4" "$work/kassa-%03d.jpg"
python "$here/film.py" --audio "$work/mix.m4a" --covers "$out"
frames=$(python "$here/film.py" --count)
mid=$((frames / 2))
python "$here/film.py" --end "$mid" --video "$work/part1.mp4" &
first=$!
python "$here/film.py" --start "$mid" --video "$work/part2.mp4" &
second=$!
wait "$first"
wait "$second"
printf "file 'part1.mp4'\nfile 'part2.mp4'\n" > "$work/parts.txt"
ffmpeg -v error -y -f concat -safe 0 -i "$work/parts.txt" -i "$work/mix.m4a" \
    -map 0:v:0 -map 1:a:0 -c copy -movflags +faststart "$out/ne-tupi-dolgi-reels.mp4"
cp "$here/opisanie.txt" "$out/ne-tupi-dolgi-opisanie.txt"

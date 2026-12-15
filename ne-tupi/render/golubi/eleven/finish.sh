#!/bin/bash
set -eo pipefail
test "$(ffprobe -v error -select_streams v -show_entries stream=nb_frames -of default=nw=1:nk=1 ad.video.mp4)" = 1800
ffmpeg -y -loglevel error -i ad.video.mp4 -i mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -metadata title="Не тупи · Голуби · Eleven v4" -movflags +faststart Golubi-Eleven-v4-1080p.mp4

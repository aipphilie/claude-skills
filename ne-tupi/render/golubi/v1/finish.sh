#!/bin/bash
set -eo pipefail
for ver in ${@:-clean ad}; do
 title=Golubi
 if [ "$ver" = ad ]; then title=Golubi-NE; fi
 test "$(ffprobe -v error -select_streams v -show_entries stream=nb_frames -of default=nw=1:nk=1 "$ver.video.mp4")" = 1860
 ffmpeg -y -loglevel error -i "$ver.video.mp4" -i "$ver.wav" -map 0:v -map 1:a -c:v copy -af volume=-1.6dB -c:a aac -b:a 192k -metadata title="Не тупи · Голуби — детёныши самолётов?!" -movflags +faststart "$title-1080p.mp4"
done

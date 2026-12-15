#!/bin/bash
set -eo pipefail
for ver in ${@:-clean ad}; do
 node native.cjs "$ver" | ffmpeg -y -loglevel error -threads 2 -f image2pipe -framerate 30 -vcodec mjpeg -i pipe:0 -vf 'scale=1080:1920:in_range=full:out_range=tv,format=yuv420p' -threads 3 -c:v libx264 -preset veryfast -crf 16 -an -progress "/tmp/gol-$ver" "$ver.video.mp4"
done

#!/usr/bin/env bash
set -eu
out=${1:-.}
ffmpeg -v error -framerate 30 -i frames/%04d.jpg -i mix.wav -filter_complex "[0:v]scale=1080:1920:in_range=full:out_range=tv,format=yuv420p,split=2[hd][a];[a]scale=720:1280[mob]" -map '[hd]' -map 1:a -c:a aac -b:a 160k -c:v libx264 -threads 3 -crf 17 -preset veryfast -movflags +faststart "$out/dvor-full-hd.mp4" -map '[mob]' -map 1:a -c:a aac -b:a 128k -c:v libx264 -threads 2 -crf 19 -preset veryfast -profile:v baseline -level 3.1 -movflags +faststart "$out/dvor-full.mp4"

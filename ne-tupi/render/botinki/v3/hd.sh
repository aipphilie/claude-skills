#!/usr/bin/env bash
set -eu
ffmpeg -v error -framerate 30 -i frames/%04d.jpg -i mix.wav -map 0:v -map 1:a -vf "scale=1080:1920:in_range=full:out_range=tv,format=yuv420p" -c:v libx264 -crf 16 -threads 4 -preset veryfast -c:a aac -b:a 192k -movflags +faststart Seven-NE-1080p.mp4

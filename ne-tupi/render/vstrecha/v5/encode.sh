#!/usr/bin/env bash
set -eu
out=${1:-.}
ffmpeg -v error -framerate 30 -i frames/%04d.jpg -filter_complex "[0:v]scale=1080:1920:in_range=full:out_range=tv,format=yuv420p,split=2[hd][a];[a]scale=720:1280[mob]" -map '[hd]' -frames:v 600 -c:v libx264 -threads 3 -crf 17 -preset fast -movflags +faststart -an "$out/ne-vpn-shelter-hd.mp4" -map '[mob]' -frames:v 600 -c:v libx264 -threads 2 -crf 19 -preset veryfast -profile:v baseline -level 3.1 -movflags +faststart -an "$out/ne-vpn-shelter.mp4"

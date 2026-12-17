#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
ffmpeg -v error -y -threads 2 -i Zavtra-Onyx.mp4 -map 0:v:0 -map 0:a:0 -filter_threads 1 -vf 'scale=720:1280:flags=lanczos' -c:v libx264 -preset veryfast -crf 20 -maxrate 2900k -bufsize 4400k -threads 3 -profile:v high -level 4.0 -g 60 -pix_fmt yuv420p -c:a copy -metadata 'title=Завтра · NightFabel' -movflags +faststart Zavtra-Onyx-phone.mp4

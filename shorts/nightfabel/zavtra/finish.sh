#!/bin/bash
set -eu
cd "${CACHE:-/tmp/zv}"
printf "file '0.mp4'\nfile '24.mp4'\n" > playlist
ffmpeg -v error -y -f concat -i playlist -i mix.wav -vf 'setpts=N/(30*TB)' \
  -r 30 -fps_mode cfr -threads 3 -c:v libx264 -preset veryfast -crf 21 -maxrate 3300k -bufsize 5800k \
  -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart -metadata title="Завтра · Духless" Zavtra.mp4
ffmpeg -v error -y -i Zavtra.mp4 -vf scale=432:768:flags=lanczos -threads 3 -c:v libx264 -preset veryfast -crf 22 -maxrate 1100k -bufsize 2000k -pix_fmt yuv420p -c:a aac -b:a 128k -movflags +faststart Zavtra-phone.mp4

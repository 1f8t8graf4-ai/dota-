#!/bin/bash
set -euo pipefail
out="${OUT:-../shared}"
mkdir -p "$out"
g++ -std=c++17 -O3 -march=native -ffast-math smooth.cpp -o smooth
for v in "$@"; do
 while [[ ! -s hd$v/120.png ]] || ! grep -q '^WALL' hd$v.log; do sleep 2; done
 ffmpeg -threads 1 -filter_threads 1 -hide_banner -v error -framerate 30 -start_number 1 -i "hd$v/%03d.png" -frames:v 120 -pix_fmt rgb24 -f rawvideo - | ./smooth 1080 1920 | \
 ffmpeg -hide_banner -v error -y -threads 1 -filter_threads 1 -f rawvideo -pixel_format rgb24 -video_size 1080x1920 -framerate 30 -i - \
   -vf 'scale=iw:ih:out_color_matrix=bt709:out_range=tv,format=yuv420p' -c:v libx264 -preset fast -crf 15 -threads 2 -profile:v high -level:v 4.1 \
   -color_primaries bt709 -color_trc bt709 -colorspace bt709 -movflags +faststart -an "$out/Boss-$v.mp4"
 ffprobe -v error -select_streams v -show_entries stream=codec_name,width,height,nb_frames,duration,pix_fmt,r_frame_rate -of csv=p=0 "$out/Boss-$v.mp4"
done

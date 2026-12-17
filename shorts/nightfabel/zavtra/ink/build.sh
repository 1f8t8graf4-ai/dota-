#!/usr/bin/env bash
# Usage: bash build.sh [/scratch/location]
set -euo pipefail
cd "$(dirname "$0")"
work=$(mktemp -d "${1:-${TMPDIR:-/tmp}}/ink.XXXXXXXX")
export DUET="$work" PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
echo "Ink • $DUET"
g++ -O3 -std=c++17 -shared -fPIC ../../estates/raster.cpp -o "$DUET/raster.so"
python edit.py
ffmpeg -v error -y -threads 2 -i Zavtra-Ink.mp4 -map 0:v:0 -map 0:a:0 -filter_threads 1 -vf 'scale=720:1280:flags=lanczos' -c:v libx264 -preset fast -crf 19 -maxrate 1960k -bufsize 2950k -threads 3 -profile:v high -level 4.0 -g 60 -pix_fmt yuv420p -c:a copy -metadata 'title=Завтра · Вадим · NightFabel' -movflags +faststart Zavtra-Ink-phone.mp4
python review_ink.py
echo "Proofs • $DUET"

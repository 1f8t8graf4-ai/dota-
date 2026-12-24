#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
dst="${1:-$PWD/out}"
cache=$(mktemp -d)
mkdir -p "$dst" "$cache/fonts"
echo "$cache"
export XDG_CACHE_HOME="$cache/fonts"
python3 performance.py "$cache" $(seq 0 2 194) &
pid=$!
python3 performance.py "$cache" $(seq 1 2 193)
wait "$pid"
enc=(-an -c:v libx264 -pix_fmt yuv420p -crf 15 -threads 2 -preset fast -movflags +faststart)
for letter in A B; do
    ffmpeg -y -v error -framerate 30 -i "$cache/$letter%03d.png" "${enc[@]}" "$dst/Boss-Scene-$letter.mp4"
done
font=../../../tools/tt_demo_fonts/Montserrat-700.ttf
filter="[0:v][1:v]hstack=inputs=2,pad=1440:1360:0:80:0x101a2a,drawbox=x=718:y=80:w=4:h=1280:color=0x101a2a:t=fill,drawtext=fontfile=$font:text='A    Объём и свет':fontsize=32:fontcolor=0xffdbac:x=(720-tw)/2:y=27,drawtext=fontfile=$font:text='B    Простой рисунок':fontsize=32:fontcolor=0xffdbac:x=720+(720-tw)/2:y=27"
ffmpeg -v error -y -i "$dst/Boss-Scene-A.mp4" -i "$dst/Boss-Scene-B.mp4" -filter_complex "$filter" "${enc[@]}" "$dst/Boss-Scene-AB.mp4"
ffmpeg -v error -y -ss 1.17 -i "$dst/Boss-Scene-AB.mp4" -vf 'crop=1440:814:0:0,scale=1080:-2' -frames:v 1 -q:v 2 "$dst/Boss-Scene-AB.jpg"
python3 check_acting.py "$dst"

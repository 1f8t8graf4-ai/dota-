#!/usr/bin/env bash
# All arguments go into this shot only. Render individual looks with cast_movies.py.
set -euo pipefail
cd "$(dirname "$0")"
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
dst="${1:-$PWD/out}"
mkdir -p "$dst"
export XDG_CACHE_HOME=$(mktemp -d)
if [[ "${2:-}" != --compare-only ]]; then
    python3 cast_movies.py "$dst" 0 1 3 6 2 4 5 7 8
fi
enc=(-an -c:v libx264 -pix_fmt yuv420p -crf 15 -threads 2 -preset veryfast -movflags +faststart)
font=../../../tools/tt_demo_fonts/Montserrat-700.ttf
filter="[0:v][1:v]hstack=inputs=2,pad=1440:1360:0:80:0x101a2a,drawbox=x=718:y=80:w=4:h=1280:color=0x101a2a:t=fill,drawtext=fontfile=$font:text='01    Полутона':fontsize=32:fontcolor=0xffdbac:x=(720-tw)/2:y=27,drawtext=fontfile=$font:text='03    Минимализм':fontsize=32:fontcolor=0xffdbac:x=720+(720-tw)/2:y=27"
ffmpeg -v error -y -i "$dst/Boss-01.mp4" -i "$dst/Boss-03.mp4" -filter_complex "$filter" "${enc[@]}" "$dst/Boss-01-03.mp4"
# Each set of four gets a full 6.5 seconds. Restore numerical order after cropping.
ffmpeg -v error -y -i "$dst/Boss-08-Faces.mp4" -filter_complex "[0:v]split=4[a][b][c][d];[a]crop=800:418:0:0[a1];[b]crop=800:418:800:0[b1];[c]crop=800:418:0:418[c1];[d]crop=800:418:800:418[d1];[a1][b1]vstack=2[t];[c1][d1]vstack=2[u];[t][u]concat=n=2:v=1:a=0" "${enc[@]}" "$dst/Boss-Phone.mp4"
python3 joint_sheet.py "$dst"
python3 check_cast.py "$dst"

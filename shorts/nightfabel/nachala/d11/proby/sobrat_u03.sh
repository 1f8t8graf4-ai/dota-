#!/bin/bash
# bash sobrat_u03.sh папка [масштаб] — проба «Я всё потерял», 6,4 с: просчёт, звук, титры. Нужна папка ZAP с записями
set -e
P=$(cd "$(dirname "$0")" && pwd); o=$(mkdir -p "$1" && cd "$1" && pwd); z=${2:-0.6667}; . "$P/okr.sh"; export NOCAP=1; cd "$D11"
# быстрые падения и удар печати считаются 14 проходами, иначе двоятся; остальное — 3–5
i=0; for k in "0 2.2 2 3" "2.2 2.3334 14 14" "2.3334 3.3667 2 5" "3.3667 3.8334 14 14" "3.8334 6.4 2 4"; do set -- $k; i=$((i+1))
  NMIN=$3 NMAX=$4 CRF=12 python schet.py видео u03 "$o/k$i.mp4" $z $1 $2 4; echo "file k$i.mp4"; done | tee "$o/log.txt" | grep --line-buffered -v "^file"
grep "^file" "$o/log.txt" > "$o/spisok.txt"; ffmpeg -v error -y -f concat -safe 0 -i "$o/spisok.txt" -c copy "$o/nemoe.mp4"
python "$P/zvuk_u03.py" "$o/zvuk.wav"
python "$P/titry_proba.py" "$o/nemoe.mp4" "$o/zvuk.wav" "$o/proba.mp4" "$P/u03-slova.json" "$P/u03-titry.txt"

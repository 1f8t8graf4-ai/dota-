#!/bin/bash
# bash sobrat_u05.sh папка [масштаб] — сцены 6–7, 9,5 с: просчёт, звук, титры. Нужна папка ZAP с записями. На 4 ядрах около получаса
set -e
P=$(cd "$(dirname "$0")" && pwd); o=$(mkdir -p "$1" && cd "$1" && pwd); z=${2:-0.6667}; . "$P/okr.sh"; export NOCAP=1; cd "$D11"
# кадры «от, до (не входит), проходов»: взгляд вверх — 14, иначе двоятся; остальное — 4–6
i=10; for k in "0 63 4" "63 112 5" "112 150 6" "150 224 4" "224 243 6" "243 252 14" "252 285 4"; do set -- $k; i=$((i+1))
  NMIN=$3 NMAX=$3 CRF=12 python schet.py видео u05 "$o/k$i.mp4" $z $(python -c "print(f'{max(0, $1/30-0.0005):.5f} {$2/30-0.001:.5f}')") 4; echo "file k$i.mp4"; done | tee "$o/log.txt" | grep --line-buffered -v "^file"
grep "^file" "$o/log.txt" > "$o/spisok.txt"; ffmpeg -v error -y -f concat -safe 0 -i "$o/spisok.txt" -c copy "$o/nemoe.mp4"
python "$P/zvuk_u05.py" "$o/zvuk.wav"
python "$P/titry_proba.py" "$o/nemoe.mp4" "$o/zvuk.wav" "$o/proba.mp4" "$P/u05-slova.json" "$P/u05-titry.txt"

#!/bin/bash
# bash sobrat_u00.sh папка [масштаб] — сцены 1–3, 13,6 с: просчёт, звук, титры. Нужна папка ZAP с записями. На 4 ядрах около получаса.
# Готовые куски не пересчитываются: правишь кадр — удали его кусок k*.mp4 и запусти снова
set -e
P=$(cd "$(dirname "$0")" && pwd); o=$(mkdir -p "$1" && cd "$1" && pwd); z=${2:-0.6667}; . "$P/okr.sh"; export NOCAP=1; cd "$D11"
# кадры «от, до (не входит), проходов»: взгляд, отлёт, за плечом, бег, сумка (поворот отдельно), руль (удары отдельно), зеркало, утро, пачки, пустая дорога
i=10; : > "$o/spisok.txt"
for k in "0 45 3" "45 66 9" "66 99 3" "99 159 3" "159 167 6" "167 182 5" "182 215 3" "215 226 6" "226 264 7" "264 300 4" "300 332 3" "332 339 5" "339 362 3" "362 408 3"; do set -- $k; i=$((i+1))
  [ -s "$o/k$i.mp4" ] || { NMIN=$3 NMAX=$3 CRF=12 python schet.py видео u00 "$o/v$i.mp4" $z $(python -c "print(f'{max(0, $1/30-0.0005):.5f} {$2/30-0.001:.5f}')") 4 && mv "$o/v$i.mp4" "$o/k$i.mp4"; }
  echo "file k$i.mp4" >> "$o/spisok.txt"; done
ffmpeg -v error -y -f concat -safe 0 -i "$o/spisok.txt" -c copy "$o/nemoe.mp4"
python "$P/zvuk_u00.py" "$o/zvuk.wav"
python "$P/titry_proba.py" "$o/nemoe.mp4" "$o/zvuk.wav" "$o/proba.mp4" "$P/u00-slova.json" "$P/u00-titry.txt"

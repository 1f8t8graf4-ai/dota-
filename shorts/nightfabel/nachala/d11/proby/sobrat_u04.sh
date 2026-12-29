#!/bin/bash
# bash sobrat_u04.sh папка [масштаб] — сцены 4–5, 9,5 с: просчёт, звук, титры. Нужна папка ZAP с записями. На 4 ядрах около получаса
set -e
P=$(cd "$(dirname "$0")" && pwd); o=$(mkdir -p "$1" && cd "$1" && pwd); z=${2:-0.6667}; . "$P/okr.sh"; export NOCAP=1; cd "$D11"
# кадры «от, до (не входит), проходов»: падения — 14, иначе двоятся; остальное — 4–6
i=10; for k in "0 66 4" "66 70 14" "70 101 6" "101 115 14" "115 125 6" "125 129 6" "129 142 6" "142 151 4" "151 193 4" "193 203 6" "203 236 4" "236 242 6" "242 250 6" "250 285 4"; do set -- $k; i=$((i+1))
  NMIN=$3 NMAX=$3 CRF=12 python schet.py видео u04 "$o/k$i.mp4" $z $(python -c "print(f'{max(0, $1/30-0.0005):.5f} {$2/30-0.001:.5f}')") 4; echo "file k$i.mp4"; done | tee "$o/log.txt" | grep --line-buffered -v "^file"
grep "^file" "$o/log.txt" > "$o/spisok.txt"; ffmpeg -v error -y -f concat -safe 0 -i "$o/spisok.txt" -c copy "$o/nemoe.mp4"
python "$P/zvuk_u04.py" "$o/zvuk.wav"
python "$P/titry_proba.py" "$o/nemoe.mp4" "$o/zvuk.wav" "$o/proba.mp4" "$P/u04-slova.json" "$P/u04-titry.txt"

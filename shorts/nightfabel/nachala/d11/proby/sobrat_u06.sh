#!/bin/bash
# bash sobrat_u06.sh папка [масштаб] — сцена 8, 3,8 с: просчёт, звук, титры. Нужна папка ZAP с записями. На 4 ядрах около десяти минут
set -e
P=$(cd "$(dirname "$0")" && pwd); o=$(mkdir -p "$1" && cd "$1" && pwd); z=${2:-0.6667}; . "$P/okr.sh"; export NOCAP=1; cd "$D11"
# кадры «от, до (не входит), проходов»: удар, стакан на столе, педаль, об пол
i=10; for k in "0 31 4" "31 68 4" "68 95 4" "95 114 5"; do set -- $k; i=$((i+1))
  NMIN=$3 NMAX=$3 CRF=12 python schet.py видео u06 "$o/k$i.mp4" $z $(python -c "print(f'{max(0, $1/30-0.0005):.5f} {$2/30-0.001:.5f}')") 4; echo "file k$i.mp4"; done | tee "$o/log.txt" | grep --line-buffered -v "^file"
grep "^file" "$o/log.txt" > "$o/spisok.txt"; ffmpeg -v error -y -f concat -safe 0 -i "$o/spisok.txt" -c copy "$o/nemoe.mp4"
python "$P/zvuk_u06.py" "$o/zvuk.wav"
python "$P/titry_proba.py" "$o/nemoe.mp4" "$o/zvuk.wav" "$o/proba.mp4" "$P/u06-slova.json" "$P/u06-titry.txt"

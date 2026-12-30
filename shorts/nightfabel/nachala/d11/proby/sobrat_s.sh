#!/bin/bash
# ZAP=~/zap bash sobrat_s.sh папка [масштаб] — сцены 1–8 в новом виде от 30.12 (s00, s04, s05, s06), 37,9 с: просчёт, звук, титры, громкость.
# Готовые куски не пересчитываются: правишь кадр — удали его кусок и запусти снова.
set -e
P=$(cd "$(dirname "$0")" && pwd); o=$(mkdir -p "$1" && cd "$1" && pwd)
[ -n "$D11" ] || . "$P/okr.sh"
python "$P/lenta.py" "$o" "${2:-1.0}" s05 s06 s04 s00
for m in 00 04 05 06; do STYK=1 python "$P/zvuk_s$m.py" "$o/zvuk$m.wav"; done
python "$P/skleyka_s.py" "$o" "$P"

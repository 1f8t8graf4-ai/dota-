#!/bin/bash
# Как ../d7/pusk.sh, но сцены с людьми nightB берутся отсюда. Нужен node (рисунок лиц) и те же пакеты Python, что в d7.
#   bash pusk.sh лист kusok4p 24.2,25.5,27.9 list.jpg 0.4 3
#   bash pusk.sh черновик kusok4p ch.mp4 0.5 30 23.5 30.3 4
#   bash pusk.sh чисто kusok4p out.mp4 23.5 30.3
set -e
D9=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd); N=$(dirname "$D9"); D=$N/d7
NABOR=${NABOR:-$N/nabor}
export POD=$NABOR/pod FONTS=$NABOR/fonts SND=$NABOR/snd VOICE=$NABOR/slova CARDS=${CARDS:-$NABOR/karty} CHEL=${CHEL:-$N/d6/mesh}
export KESH=${KESH:-$NABOR/kesh} NUMBA_CACHE_DIR=${NUMBA_CACHE_DIR:-$NABOR/numba} SLOVA=${SLOVA:-$D/slova.json} PYTHONDONTWRITEBYTECODE=1
export PYTHONPATH=$D9:$D:$N/d5:$N/d6/podpis:$N/d6:$N/d4:$N/d3:$N
mkdir -p "$KESH" "$NUMBA_CACHE_DIR"
w=$1; m=$2; shift 2
abs() { case $1 in /*) echo "$1";; *) echo "$PWD/$1";; esac; }
case $w in
лист) t=$1; o=$(abs "$2"); shift 2; cd "$D9"; NMIN=${NMIN:-2} NMAX=${NMAX:-3} python "$N/d5/go.py" лист "$m" "$t" "$o" "$@";;
черновик) o=$(abs "$1"); shift; cd "$D9"; NMIN=${NMIN:-2} NMAX=${NMAX:-4} python "$D/cher.py" "$m" "$o" "$@";;
чисто) o=$(abs "$1"); shift; cd "$D9"; OUT=1080 NMIN=${NMIN:-7} NMAX=${NMAX:-20} STEP=${STEP:-5} CRF=${CRF:-14} python "$N/d5/go.py" видео "$m" "$o" 1.0 "$@";;
*) echo "лист, черновик или чисто"; exit 2;;
esac

#!/bin/bash
# Слой d11: bash pusk.sh кадры модуль ряд.jpg 0.5 3 1.2 2.4 …  |  bash pusk.sh видео модуль out.mp4 0.5 с по [процессов]
set -e
export D11=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)
N=$(dirname "$D11"); export D10=${D10:-$N/d10} D9=${D9:-$N/d9}; D=$N/d7
NABOR=${NABOR:-$N/nabor}
export POD=$NABOR/pod FONTS=$NABOR/fonts SND=$NABOR/snd VOICE=$NABOR/slova CARDS=${CARDS:-$NABOR/karty} CHEL=${CHEL:-$N/d6/mesh}
export KESH=${KESH:-$NABOR/kesh} NUMBA_CACHE_DIR=${NUMBA_CACHE_DIR:-$NABOR/numba} SLOVA=${SLOVA:-$D11/slova.json} PYTHONDONTWRITEBYTECODE=1
export PYTHONPATH=$D11:$D10:$D9:$D:$N/d5:$N/d6/podpis:$N/d6:$N/d4:$N/d3:$N
mkdir -p "$KESH" "$NUMBA_CACHE_DIR"
abs() { case $1 in /*) echo "$1";; *) echo "$PWD/$1";; esac; }
w=$1; m=$2; o=$(abs "$3"); shift 3
export NMIN=${NMIN:-2} NMAX=${NMAX:-4}
cd "$D11"; exec python schet.py "$w" "$m" "$o" "$@"

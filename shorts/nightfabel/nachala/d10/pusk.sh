#!/bin/bash
# Те же команды, что в ../d9/pusk.sh, но люди — отсюда: лица, костюмы, руки и кисти приёмом Вадима из зеркала. Сцены ../d9 не меняются.
#   bash pusk.sh кадры kusok4p 0.5 ryad.jpg 24.2 25.5 27.9 30.0      каждый кадр отдельным процессом
#   bash pusk.sh черновик kusok4p ch.mp4 0.5 30 23.5 30.3 4
#   bash pusk.sh чисто kusok4p out.mp4 23.5 30.3
#   DERZH=1 bash pusk.sh вставка out.mp4 21.5 32 ch.mp4 23.5         новый кусок в черновик 1:50 с его звуком (секунды черновика)
#   bash pusk.sh лента out.mp4 21.5 7 lenta.jpg 10
#   bash pusk.sh весь out.mp4 [папка кусков]                        весь черновик 1:50: все места с людьми и звук черновика
set -e
export D10=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)
export D9=${D9:-$(cd "$D10/../d9" && pwd)}
N=$(dirname "$D9"); D=$N/d7
NABOR=${NABOR:-$N/nabor}
export POD=$NABOR/pod FONTS=$NABOR/fonts SND=$NABOR/snd VOICE=$NABOR/slova CARDS=${CARDS:-$NABOR/karty} CHEL=${CHEL:-$N/d6/mesh}
export KESH=${KESH:-$NABOR/kesh} NUMBA_CACHE_DIR=${NUMBA_CACHE_DIR:-$NABOR/numba} SLOVA=${SLOVA:-$D/slova.json} PYTHONDONTWRITEBYTECODE=1
export PYTHONPATH=$D10:$D9:$D:$N/d5:$N/d6/podpis:$N/d6:$N/d4:$N/d3:$N
mkdir -p "$KESH" "$NUMBA_CACHE_DIR"
w=$1; m=$2; shift 2
abs() { case $1 in /*) echo "$1";; *) echo "$PWD/$1";; esac; }
case $w in
вставка) exec python "$D9/vstavka.py" "$m" "$@";;
весь) exec python "$D10/ves.py" "$m" "$@";;
лента) exec python "$D9/lenta.py" "$m" "$@";;
лист) t=$1; o=$(abs "$2"); shift 2; cd "$D9"; NMIN=${NMIN:-2} NMAX=${NMAX:-3} python "$N/d5/go.py" лист "$m" "$t" "$o" "$@";;
черновик) o=$(abs "$1"); shift; cd "$D9"; NMIN=${NMIN:-2} NMAX=${NMAX:-4} python "$D/cher.py" "$m" "$o" "$@";;
чисто) o=$(abs "$1"); shift; cd "$D9"; OUT=1080 NMIN=${NMIN:-7} NMAX=${NMAX:-20} STEP=${STEP:-5} CRF=${CRF:-14} python "$N/d5/go.py" видео "$m" "$o" 1.0 "$@";;
кадры) z=$1; o=$(abs "$2"); shift 2; T=$(mktemp -d); i=0; L=(); cd "$D9"
  for t in "$@"; do i=$((i+1)); L+=("$T/$i.jpg"); (NMIN=${NMIN:-2} NMAX=${NMAX:-3} python "$N/d5/go.py" лист "$m" "$t" "$T/$i.jpg" "$z" 1 > "$T/$i.log" 2>&1 || grep -iE "error|line" "$T/$i.log" | tail -4) & done; wait
  python "$D9/lenta.py" ряд "$o" "${L[@]}"; rm -rf "$T";;
*) echo "лист, кадры, черновик, чисто, вставка, весь или лента"; exit 2;;
esac

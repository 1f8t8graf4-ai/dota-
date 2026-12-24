#!/bin/bash
# Запуск из любой папки. NABOR — распакованный набор заготовок (pod, fonts, snd, slova, karty), есть у Андрея.
#   NABOR=/путь/nabor bash pusk.sh лист kusok 0.5,4.8,6.0 list.jpg 0.4 3     кадры в ряд: времена, файл, размер, столбцов
#   NABOR=/путь/nabor bash pusk.sh черновик kusok ch.mp4 0.36 15 0 18.35 4   в движении: размер, к/с, с, по, процессов
#   NABOR=/путь/nabor bash pusk.sh чисто kusok out.mp4 0 18.35               1080×1920, 30 к/с, около 1,2 с на кадр на 4 ядрах
#   NABOR=/путь/nabor bash pusk.sh звук zvuk7.py shum.wav
#   NABOR=/путь/nabor bash pusk.sh сцены kusok                              список планов по секундам; прежний черновик — SLOVA=$PWD/../d6/podpis/slova.json … сцены rolik
set -e
D=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd); N=$(dirname "$D")
: "${NABOR:?нужна папка набора: NABOR=/путь/nabor}"
export POD=$NABOR/pod FONTS=$NABOR/fonts SND=$NABOR/snd VOICE=$NABOR/slova CARDS=${CARDS:-$NABOR/karty} CHEL=${CHEL:-$N/d6/mesh}
export KESH=${KESH:-$NABOR/kesh} NUMBA_CACHE_DIR=${NUMBA_CACHE_DIR:-$NABOR/numba} SLOVA=${SLOVA:-$D/slova.json} PYTHONDONTWRITEBYTECODE=1
export PYTHONPATH=$D:$N/d5:$N/d6/podpis:$N/d6:$N/d4:$N/d3:$N
mkdir -p "$KESH" "$NUMBA_CACHE_DIR"
w=$1; m=$2; shift 2
abs() { case $1 in /*) echo "$1";; *) echo "$PWD/$1";; esac; }
case $w in
лист) t=$1; o=$(abs "$2"); shift 2; cd "$D"; NMIN=${NMIN:-2} NMAX=${NMAX:-3} python "$N/d5/go.py" лист "$m" "$t" "$o" "$@";;
черновик) o=$(abs "$1"); shift; cd "$D"; NMIN=${NMIN:-1} NMAX=${NMAX:-2} python cher.py "$m" "$o" "$@";;
чисто) o=$(abs "$1"); shift; cd "$D"; OUT=1080 NMIN=${NMIN:-7} NMAX=${NMAX:-20} STEP=${STEP:-5} CRF=${CRF:-14} python "$N/d5/go.py" видео "$m" "$o" 1.0 "$@";;
звук) o=$(abs "$1"); cd "$D"; python "$m" "$o";;
сцены) cd "$D"; python -m "$m";;
*) echo "лист, черновик, чисто, звук или сцены"; exit 2;;
esac

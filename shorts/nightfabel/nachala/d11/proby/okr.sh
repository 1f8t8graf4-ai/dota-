# . okr.sh — окружение слоя d11 для своих скриптов: после него python видит сцены, краску и звук
export D11=$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd); N=$(dirname "$D11"); export D10=$N/d10 D9=$N/d9; D=$N/d7
NABOR=${NABOR:-$N/nabor}
export POD=$NABOR/pod FONTS=$NABOR/fonts SND=$NABOR/snd VOICE=$NABOR/slova CARDS=${CARDS:-$NABOR/karty} CHEL=${CHEL:-$N/d6/mesh}
export KESH=${KESH:-$NABOR/kesh} NUMBA_CACHE_DIR=${NUMBA_CACHE_DIR:-$NABOR/numba} SLOVA=${SLOVA:-$D/slova.json} PYTHONDONTWRITEBYTECODE=1
export PYTHONPATH=$D11:$D10:$D9:$D:$N/d5:$N/d6/podpis:$N/d6:$N/d4:$N/d3:$N
mkdir -p "$KESH" "$NUMBA_CACHE_DIR"

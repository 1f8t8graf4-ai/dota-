#!/bin/bash
# bash py.sh скрипт.py …  — питон в окружении слоя d11
. /tmp/claude-0/s/076886112911/scratchpad/x1/env9.sh
export D11=$N/d11 D=$N/d7; NABOR=${NABOR:-$N/nabor}
export POD=$NABOR/pod FONTS=$NABOR/fonts SND=$NABOR/snd VOICE=$NABOR/slova CARDS=${CARDS:-$NABOR/karty} CHEL=${CHEL:-$N/d6/mesh}
export KESH=${KESH:-$NABOR/kesh} NUMBA_CACHE_DIR=${NUMBA_CACHE_DIR:-$NABOR/numba} SLOVA=$N/d7/slova.json PYTHONDONTWRITEBYTECODE=1
export PYTHONPATH=$D11:$D10:$D9:$D:$N/d5:$N/d6/podpis:$N/d6:$N/d4:$N/d3:$N
cd $D11; exec python "$@"

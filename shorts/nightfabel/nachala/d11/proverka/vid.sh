#!/bin/bash
# bash vid.sh имя модуль с по [масштаб] [процессов]  — быстрый кусок для проверки движения, по карте голоса, без звука
. /tmp/claude-0/s/076886112911/scratchpad/x1/env9.sh
export SLOVA=$N/d7/slova.json NMIN=${NMIN:-2} NMAX=${NMAX:-3} GOLOS=$X/k12/golos.json KARTA=$X/k12/karta.json
mkdir -p $X/k13/v; bash $N/d11/pusk.sh видео $2 $X/k13/v/$1.mp4 ${5:-0.4} $3 $4 ${6:-3} > $X/k13/v/$1.log 2>&1; grep -v Font $X/k13/v/$1.log | tail -1

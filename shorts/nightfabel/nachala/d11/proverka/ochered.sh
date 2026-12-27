#!/bin/bash
# bash ochered.sh процессов  — берёт строки из ochered.txt по очереди (модуль:с:по), кадры кладёт в $X/k13/F; «конец» — выйти
. /tmp/claude-0/s/076886112911/scratchpad/x1/env9.sh
export SLOVA=$N/d7/slova.json NMIN=3 NMAX=8 GOLOS=$X/k12/golos.json KARTA=$X/k12/karta.json
Q=$X/k13/ochered.txt; i=${2:-1}
while true; do
  s=$(sed -n "${i}p" $Q)
  if [ -z "$s" ]; then sleep 4; continue; fi
  [ "$s" = "конец" ] && break
  n=$(cat $X/k13/skolko.txt 2>/dev/null || echo $1)
  bash $X/k13/py.sh $N/d11/chist.py $X/k13/F $n $s 2>&1 | grep -v "Font\|WARN" >> $X/k13/F.log
  echo "$s — конец $(date -u +%H:%M)" >> $X/k13/F.log
  i=$((i+1))
done

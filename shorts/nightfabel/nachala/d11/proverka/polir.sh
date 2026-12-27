#!/bin/bash
# bash polir.sh процессов список.txt папка — досчёт отдельных кадров: строка «модуль:с:по:NMIN:NMAX»; готовая строка целиком переезжает в F; «конец» — выйти
. /tmp/claude-0/s/076886112911/scratchpad/x1/env9.sh
export SLOVA=$N/d7/slova.json GOLOS=$X/k12/golos.json KARTA=$X/k12/karta.json
Q=$X/k13/$2; O=$X/k13/$3; i=${4:-1}
while true; do
  s=$(sed -n "${i}p" $Q)
  if [ -z "$s" ]; then sleep 4; continue; fi
  [ "$s" = "конец" ] && break
  IFS=: read m a b n1 n2 <<< "$s"
  [ "$(cat $O/.stroka 2>/dev/null)" = "$s" ] || { rm -rf $O; mkdir -p $O; echo "$s" > $O/.stroka; }
  NMIN=$n1 NMAX=$n2 bash $X/k13/py.sh $N/d11/chist.py $O $1 $m:$a:$b 2>&1 | grep -v "Font\|WARN" >> $O.log
  c=$(ls $O/*.jpg 2>/dev/null | grep -vc "\.t\.jpg")
  if [ "$c" = "$((b-a))" ]; then mv $O/*.jpg $X/k13/F/; echo "$s — в F, $(date -u +%H:%M:%S)" >> $O.log; else echo "$s — БРАК: $c кадров" >> $O.log; fi
  i=$((i+1))
done
echo "список $2 кончился $(date -u +%H:%M:%S)" >> $O.log

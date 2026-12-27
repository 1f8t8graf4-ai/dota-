#!/bin/bash
# все формы: 3 потока; потом краска
cd "$(dirname "$0")"
for w in 0 1 2; do python3 gen.py g $w 3 > o4/g$w.log 2>&1 & done; wait
python3 meta.py > o4/meta.log 2>&1
for w in 0 1 2; do python3 gen.py t $w 3 > o4/t$w.log 2>&1 & done; wait
for w in 0 1 2; do python3 skel.py '*' $w 3 > o4/s$w.log 2>&1 & done; wait
echo готово > o4/done.txt

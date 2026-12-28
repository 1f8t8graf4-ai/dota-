#!/bin/bash
# one.sh имя размер ao_размер ao_проб [только краска]
cd /tmp/claude-0/s/453823779606/scratchpad/m3; F='^Fra|Saved|Time|^$|A module|versions|If you|downgrade|We expect|ome module|rsion|ImportError|initialise|Traceback|line 2,|raise Imp|import|NumPy|numpy|Info'
if [ -z "$5" ]; then PYTHONPATH=../bl:../bl2:. TH=${TH:-2} timeout 400 python3.11 bake.py $1 $2 $3 $4 2>&1 | grep -v -E "$F" | tail -5; python3 pack.py $1; fi
timeout 300 python3 paint.py $1 | tail -1; D=/home/user/dota-/hangar/new/m; for s in 2048 4096; do for f in col orm nrm; do [ -f out/$1/${f}_$s.webp ] && cp out/$1/${f}_$s.webp $D/$1_${f}_$s.webp; done; done; cp out/$1/$1.bin out/$1/$1.json $D/; ls -la $D | grep $1 | awk '{s+=$5} END {print "всего",s}'

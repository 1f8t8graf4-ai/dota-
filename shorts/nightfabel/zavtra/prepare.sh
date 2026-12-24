#!/bin/bash
set -eu
export CACHE=${CACHE:-/tmp/zv}
mkdir -p "$CACHE"/{a,d,s,test}
for pair in a:Vadim-A2 d:Podpis-D-Clean s:Sumka-Crossroads-clean; do
    ffmpeg -y -loglevel error -i "plates/${pair#*:}.mp4" -start_number 0 -q:v 2 "$CACHE/${pair%:*}/%d.jpg"
done
cd ../estates
WIDTH=720 python - <<'PY'
import os, vadim, cv2
for i in range(76):
    assert cv2.imwrite(f"{os.environ['CACHE']}/a/{i}.jpg",vadim.frame(i,'A',False)[:,:,::-1],[1,97])
PY

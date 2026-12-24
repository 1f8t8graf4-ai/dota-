#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
export REEL=${REEL:-/tmp/nf_inside}
export CACHE="$REEL" OPENBLAS_NUM_THREADS=1 LP_NUM_THREADS=2 MESA_SHADER_CACHE_DIR="$REEL/glcache"
mkdir -p "$REEL/glcache" "$REEL/a"
unset STILLS RINGS WIDTH CLEAN
ffmpeg -v error -y -i ../plates/Vadim-A2.mp4 -start_number 0 -q:v 2 "$REEL/a/%d.jpg"
python rain_open.py
python cabinshot.py
python bank.py
bash estate.sh
python voodoo.py
python deal.py
python site.py
python ../sound.py
python mix.py
bash export.sh
python verify.py "${DEST:-/workspace/shared/downloads}/Zavtra-Inside.mp4" Inside-phone.mp4

#!/usr/bin/env bash
# From the repository checkout. Only duet's own output files are overwritten.
set -euo pipefail
cd "$(dirname "$0")"
work=${1:-$(mktemp -d)}
mkdir -p "$work"
export DUET=$(cd "$work" && pwd)
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 LP_NUM_THREADS=2
export MESA_SHADER_CACHE_DIR="$DUET/gl"
mkdir -p "$MESA_SHADER_CACHE_DIR"
echo "Duet · $DUET"
if [[ ${EDIT_ONLY:-0} != 1 ]]; then
  (
    cd ../../estates
    g++ -O3 -std=c++17 -shared -fPIC raster.cpp -o "$DUET/raster.so"
    CACHE="$DUET" WIDTH=720 DAYLIGHT=1 python paper.py
  )
  for scene in cast coupe ride riverlight bank plots blueprint atrium ledger closing; do
    echo "$scene"
    python "$scene.py"
  done
  CACHE="$DUET" python ../sound.py
fi
ffmpeg -v error -y -i Denis.flac "$DUET/read.wav"
python mix.py
python edit.py
python export.py
python verify.py

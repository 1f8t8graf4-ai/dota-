#!/usr/bin/env bash
# The work directory holds just renders and audio from this build.
set -euo pipefail
cd "$(dirname "$0")"
work=${1:-$(mktemp -d)}
mkdir -p "$work"
DUET=$(cd "$work" && pwd)
export DUET PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 LP_NUM_THREADS=2
export MESA_SHADER_CACHE_DIR="$DUET/gl"
mkdir -p "$MESA_SHADER_CACHE_DIR"
echo "Onyx • $DUET"
(
 cd ../../estates
 g++ -O3 -std=c++17 -shared -fPIC raster.cpp -o "$DUET/raster.so"
 CACHE="$DUET" WIDTH=720 DAYLIGHT=1 python paper.py
)
CACHE="$DUET" python ../sound.py
python speech.py
python mix.py
python sets.py tower
python sets.py land
python leaves.py
python proposal.py desk
python proposal.py offer
python cabin.py
python pursuit.py
for i in 0 1 2; do python players.py "$i"; done
python moskva.py
python opera.py
python film.py
bash mobile.sh
python verify.py
python review.py

set -eu
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 CACHE="${CACHE:-$(mktemp -d)}"
out="${1:-$CACHE/out}"
mkdir -p "$CACHE/boss" "$out"
g++ -O3 -shared -fPIC raster.cpp -o "$CACHE/raster.so"
python portrait.py $(seq 0 2 82) &
pid=$!
python portrait.py $(seq 1 2 83)
wait "$pid"
ffmpeg -v error -y -framerate 30 -i "$CACHE/boss/%03d.jpg" -frames:v 84 -c:v libx264 -preset fast -crf 15 -threads 2 -pix_fmt yuv420p -movflags +faststart "$out/Boss-Portrait.mp4"

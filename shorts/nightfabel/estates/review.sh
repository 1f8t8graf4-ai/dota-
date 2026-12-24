set -eu
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 CACHE="${CACHE:-$(mktemp -d)}"
echo "$CACHE"
mkdir -p "$CACHE"/{choice,exit}
g++ -O3 -shared -fPIC raster.cpp -o "$CACHE/raster.so"
python paper.py
python choice.py $(seq 0 2 328) &
pid=$!
python choice.py $(seq 1 2 329)
wait "$pid"
python district.py
python window.py $(seq 0 86)
bash review_encode.sh "${1:-$CACHE/out}"
python review_check.py "${1:-$CACHE/out}"

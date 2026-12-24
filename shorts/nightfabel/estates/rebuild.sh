set -eu
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 CACHE="${CACHE:-$(mktemp -d)}"
echo "$CACHE"
mkdir -p "$CACHE"/{a,b,c,plates}
g++ -O3 -shared -fPIC raster.cpp -o "$CACHE/raster.so"
python paper.py
blender -b -t 2 -P cycles.py -- $(seq 66 209)
BLEND=1 blender -b -t 2 -P cycles.py
python shot.py abc $(seq 0 209)
bash deliver.sh "${1:-$CACHE/out}"
out="$(cd "${1:-$CACHE/out}" && pwd)"
bash phone.sh "$out"
bash street.sh "$out"
cp "$CACHE/Podpis.blend" "$out/"
python check.py "$out"

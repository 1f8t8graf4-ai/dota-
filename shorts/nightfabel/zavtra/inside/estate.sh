set -eu
export CACHE="${REEL:-/tmp/nf_inside}" DAYLIGHT=1
mkdir -p "$CACHE"
(cd ../../estates; g++ -O3 -shared -fPIC raster.cpp -o "$CACHE/raster.so"; python paper.py)
python contract.py

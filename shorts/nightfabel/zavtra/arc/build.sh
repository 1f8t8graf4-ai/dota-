#!/usr/bin/env bash
# Run from shorts/nightfabel/zavtra. Retain intermediate clips for shot reviews.
set -euo pipefail
export DUET="${DUET:-$(mktemp -d)}" OPENBLAS_NUM_THREADS=1 LP_NUM_THREADS=2
mkdir -p "$DUET"
export DUET="$(realpath "$DUET")"
g++ -O3 -fPIC -shared ../estates/raster.cpp -o "$DUET/raster.so"
if [[ "${1:-}" == preview ]]; then
    python arc/street.py preview
    python arc/bar.py
    python arc/listen.py preview
    python arc/deal.py
elif [[ "${1:-}" == street ]]; then
    python arc/street.py
    python arc/check.py Street 120
else
    (cd arc && python -c "from bar import *; encode(pitch,825,1044,str(cache/'Pitch'))")
    python arc/listen.py
    python arc/edit.py preview
    python arc/edit.py
    python arc/check.py Offer 603
fi
printf 'QC %s\n' "$DUET"

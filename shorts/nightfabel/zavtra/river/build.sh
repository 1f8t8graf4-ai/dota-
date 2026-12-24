#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
export OLD_REEL=${OLD_REEL:-/tmp/nf_inside}
export RIVER=${RIVER:-/tmp/nf_river}
export OPENBLAS_NUM_THREADS=1
unset STILLS RINGS WIDTH CLEAN
if [[ ! -s "$OLD_REEL/temp.wav" || ! -s "$OLD_REEL/1799.jpg" ]]; then
 REEL="$OLD_REEL" bash ../inside/build.sh
fi
mkdir -p "$RIVER"
for script in moscow offer catalog; do
 REEL="$RIVER" python "$script.py"
done
REEL="$OLD_REEL" bash export.sh

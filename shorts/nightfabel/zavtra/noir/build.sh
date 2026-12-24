#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export DUET="${DUET:-$(mktemp -d)}"
export CACHE="$DUET" OPENBLAS_NUM_THREADS=1 MESA_SHADER_CACHE_DISABLE=true LP_NUM_THREADS=2
mkdir -p "$DUET"
blender -b -t 2 -noaudio --python-exit-code 1 -P coach.py -- --save-blend
python motor.py
python quay.py
python framing.py
python film.py orbit
python film.py street
python qc.py
printf 'Model and contact sheets in %s\n' "$DUET"

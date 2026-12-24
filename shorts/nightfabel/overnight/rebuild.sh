#!/usr/bin/env bash
set -eu
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 LP_NUM_THREADS=2
CACHE="$(mktemp -d)"
export CACHE
dest="${1:-$CACHE/output}"
echo "Working directory: $CACHE"
python plates.py seat spaces road
WIDTH=1080 python edit.py "$CACHE/picture.mp4"
python sound.py "$CACHE/music.wav"
bash deliver.sh "$dest" "$CACHE/picture.mp4" "$CACHE/music.wav"
echo "Video files: $dest"

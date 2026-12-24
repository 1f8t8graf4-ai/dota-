#!/bin/bash
set -eo pipefail
export CACHE=${CACHE:-/tmp/zv}
mkdir -p "$CACHE/test"
cat film.cjs scenes.cjs second.cjs engine.cjs > "$CACHE/film.cjs"
export NODE_PATH="$PWD/node_modules:$(node -p "require('path').dirname(require('path').dirname(require('path').dirname(require.resolve('@napi-rs/canvas'))))"):$NODE_PATH"
if [ -n "$PREVIEW" ];then node "$CACHE/film.cjs" "$1" "$2";exit;fi
node "$CACHE/film.cjs" "$1" "$2" | ffmpeg -y -loglevel error -f rawvideo -video_size 720x1280 -pixel_format rgba -framerate 30 -i - -c:v libx264 -threads 2 -preset veryfast -crf 16 -pix_fmt yuv420p -g 60 "$CACHE/$1.mp4"

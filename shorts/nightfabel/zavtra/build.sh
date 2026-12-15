#!/bin/bash
set -eo pipefail
cd "$(dirname "$0")"
export CACHE=${CACHE:-/tmp/zv}
bash prepare.sh
WIDTH=720 python reflection.py
bash render.sh 0 24
bash render.sh 24 68
python blocks.py
python sound.py
bash finish.sh

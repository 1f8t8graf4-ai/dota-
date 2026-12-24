#!/bin/bash
set -euo pipefail
dest=${DEST:-/workspace/shared/downloads}
mkdir -p "$dest"
python edit.py
ffmpeg -v error -y -i Zavtra-River.mp4 -vf scale=432:768:flags=lanczos -threads 2 -preset veryfast -crf 20 -pix_fmt yuv420p -c:a aac -b:a 144k -movflags +faststart River-phone.mp4
cp River-phone.mp4 Zavtra-River.mp4 River.srt "$dest/"
bash compare.sh
python ../inside/verify.py Zavtra-River.mp4 River-phone.mp4

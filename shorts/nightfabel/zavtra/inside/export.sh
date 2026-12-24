#!/bin/bash
set -eu
dest="${DEST:-/workspace/shared/downloads}"
mkdir -p "$dest"
export OUT="$dest/Zavtra-Inside.mp4"
python finish.py
ffmpeg -v error -y -i "$OUT" -vf scale=432:768:flags=lanczos -threads 2 -preset fast -crf 20 -pix_fmt yuv420p -c:a aac -b:a 144k -movflags +faststart Inside-phone.mp4
cp Inside-phone.mp4 "$dest/"
cp Inside.srt Inside-Eleven.txt "$dest/"

#!/usr/bin/env bash
# Run from a working copy. Output to a new directory, without modifying an old cut.
set -euo pipefail
cd "$(dirname "$0")"
work=${1:-$(mktemp -d)}
mkdir -p "$work"
work=$(cd "$work" && pwd)
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 LP_NUM_THREADS=2
export MESA_SHADER_CACHE_DIR="$work/gl"
mkdir -p "$MESA_SHADER_CACHE_DIR"
echo "Ascent · $work"
if [[ ${REMIX_ONLY:-0} != 1 ]]; then
 python shot.py --width 1440 --shutter | ffmpeg -y -hide_banner -loglevel error -f rawvideo -pix_fmt bgr24 -r 30 -s 1440x2560 -i - -an -filter_threads 1 -vf 'scale=1080:1920:flags=lanczos:out_color_matrix=bt709,format=yuv420p' -threads 2 -preset veryfast -crf 15 -c:v libx264 -colorspace bt709 -color_trc bt709 -color_primaries bt709 -profile:v high -level:v 4.1 "$work/part.mp4"
 mv "$work/part.mp4" "$work/silent.mp4"
fi
if [[ -z "${SCORE:-}" ]]; then
 CACHE="$work" python ../sound.py
 SCORE="$work/score.wav"
fi
python mix.py "$SCORE" "$work/mix.wav"
ffmpeg -v error -y -i "$work/silent.mp4" -i "$work/mix.wav" -map 0:v:0 -map 1:a:0 -c:v copy -c:a aac -b:a 192k -movflags +faststart "$work/Ascent.mp4"
ffmpeg -v error -y -i "$work/Ascent.mp4" -vf 'scale=720:1280:flags=lanczos' -threads 2 -c:v libx264 -preset fast -crf 19 -c:a copy -movflags +faststart "$work/Ascent-phone.mp4"
python check.py "$work"

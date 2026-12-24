#!/usr/bin/env bash
# Run from estates/. Set CACHE to a dedicated scratch directory.
set -eu
export WIDTH=720 OPENBLAS_NUM_THREADS=1
export CACHE="${CACHE:-/tmp/nightfabel-vadim}"
out="${1:-$CACHE/out}"
mkdir -p "$CACHE" "$out"
if [ "${ENCODE_ONLY:-0}" != 1 ]; then
    g++ -O3 -fPIC -shared raster.cpp -o "$CACHE/raster.so"
    python vadim.py "$CACHE"
fi
python vadim_sound.py "$CACHE/weather.wav"
for look in A B C; do
    ffmpeg -loglevel error -y -framerate 30 -i "$CACHE/$look%03d.jpg" -i "$CACHE/weather.wav" \
      -t 6.5 -c:v libx264 -preset veryfast -crf 16 -pix_fmt yuv420p -threads 2 \
      -c:a aac -b:a 160k -movflags +faststart "$out/Vadim-$look.mp4"
done
ffmpeg -loglevel error -y -i "$out/Vadim-A.mp4" -i "$out/Vadim-B.mp4" -i "$out/Vadim-C.mp4" \
    -filter_complex "[0:v][1:v][2:v]concat=n=3:v=1:a=0,scale=540:960,drawtext=fontfile=../../../tools/tt_demo_fonts/Montserrat-700.ttf:text=A:enable='lt(t,6.5)':fontcolor=white:fontsize=24:x=33:y=62:box=1:boxborderw=9:boxcolor=0x101829@0.8,drawtext=fontfile=../../../tools/tt_demo_fonts/Montserrat-700.ttf:text=B:enable='gte(t,6.5)*lt(t,13)':fontcolor=white:fontsize=24:x=33:y=62:box=1:boxborderw=9:boxcolor=0x101829@0.8,drawtext=fontfile=../../../tools/tt_demo_fonts/Montserrat-700.ttf:text=C:enable='gte(t,13)':fontcolor=white:fontsize=24:x=33:y=62:box=1:boxborderw=9:boxcolor=0x101829@0.8[v];[0:a]atrim=duration=6.5[a0];[1:a]atrim=duration=6.5[a1];[2:a]atrim=duration=6.5[a2];[a0][a1][a2]concat=n=3:v=0:a=1[a]" \
    -map '[v]' -map '[a]' -c:v libx264 -threads 2 -crf 17 -preset veryfast -pix_fmt yuv420p \
    -c:a aac -b:a 128k -movflags +faststart "$out/Vadim-ABC.mp4"

#!/usr/bin/env bash
# From the estates directory. Optional argument 2 is the previous A master.
set -euo pipefail
export WIDTH=720 OPENBLAS_NUM_THREADS=1
export CACHE="${CACHE:-/tmp/nightfabel-A2}"
out="${1:-$CACHE/out}"
old="${2:-$CACHE/original-A.mp4}"
mkdir -p "$out" "$CACHE"
ff=(ffmpeg -v error -y)
video=(-c:v libx264 -pix_fmt yuv420p -crf 16 -threads 2 -preset veryfast -movflags +faststart)
if [[ "${ENCODE_ONLY:-0}" != 1 ]]; then
    g++ -O3 -fPIC -shared raster.cpp -o "$CACHE/raster.so"
    python vadim_run.py "$CACHE"
fi
python vadim_sound.py "$CACHE/run.wav" --run
"${ff[@]}" -framerate 30 -i "$CACHE/run%03d.jpg" -i "$CACHE/run.wav" -t 6.5 "${video[@]}" -c:a aac -b:a 160k "$out/Vadim-A2.mp4"
"${ff[@]}" -framerate 30 -start_number 76 -i "$CACHE/side%03d.jpg" -ss 2.533333 -i "$CACHE/run.wav" -t 3.966667 "${video[@]}" -c:a aac -b:a 160k "$out/Vadim-A2-Side.mp4"
if [[ ! -f "$old" ]]; then
    python vadim.py "$CACHE" A
    "${ff[@]}" -framerate 30 -i "$CACHE/A%03d.jpg" -t 6.5 "${video[@]}" "$old"
fi
font=../../../tools/tt_demo_fonts/Montserrat-700.ttf
"${ff[@]}" -i "$old" -i "$out/Vadim-A2.mp4" -filter_complex "
  [0:v]trim=start_frame=76:end_frame=195,setpts=PTS-STARTPTS,crop=720:640:0:360[a];
  [1:v]trim=start_frame=76:end_frame=195,setpts=PTS-STARTPTS,crop=720:640:0:360[b];
  [a][b]vstack=inputs=2,split[full][again];
  [again]trim=end_frame=61,setpts=2*PTS,fps=30,drawtext=fontfile=$font:text='× 0.5':fontsize=23:x=588:y=27:fontcolor=white:box=1:boxborderw=9:boxcolor=0x081323@0.9[slow];
  [full][slow]concat=n=2:v=1:a=0,drawbox=x=0:y=639:w=720:h=3:c=0x10182a:t=fill,
  drawtext=fontfile=$font:text='A   /   БЫЛО':fontsize=21:x=26:y=26:fontcolor=white:box=1:boxborderw=10:boxcolor=0x081323@0.88,
  drawtext=fontfile=$font:text='A2   /   СЕЙЧАС':fontsize=21:x=26:y=666:fontcolor=0xffdb94:box=1:boxborderw=10:boxcolor=0x081323@0.88[v]" \
  -map '[v]' -an -r 30 "${video[@]}" "$out/Vadim-Run-Compare.mp4"

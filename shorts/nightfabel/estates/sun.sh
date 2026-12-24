set -eu
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 CACHE="${CACHE:-$(mktemp -d)}" DAYLIGHT=1
out="${1:-$CACHE/out}"
mkdir -p "$CACHE"/{choice,day} "$out"
g++ -O3 -shared -fPIC raster.cpp -o "$CACHE/raster.so"
python paper.py
python review_audio.py
python sun.py short $(seq 0 209) > "$CACHE/short.log" &
pid=$!
python sun.py long $(seq 0 329) > "$CACHE/long.log"
wait "$pid"
enc=(-c:v libx264 -preset veryfast -crf 16 -pix_fmt yuv420p -threads 2 -c:a aac -b:a 192k -movflags +faststart)
ffmpeg -v error -y -framerate 30 -i "$CACHE/day/%03d.jpg" -i "$CACHE/score.wav" "${enc[@]}" "$out/Podpis-D-Daylight.mp4"
ffmpeg -v error -y -framerate 30 -i "$CACHE/choice/t%03d.jpg" -i "$CACHE/choice.wav" "${enc[@]}" -crf 18 "$out/Podpis-D-Choice.mp4"
ffmpeg -v error -y -framerate 30 -i "$CACHE/choice/%03d.jpg" -i "$CACHE/choice.wav" "${enc[@]}" "$out/Podpis-D-Clean.mp4"

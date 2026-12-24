set -eu
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 CACHE="${CACHE:-$(mktemp -d)}"
out="${1:-$CACHE/out}"
mkdir -p "$CACHE"/{comic,poster} "$out"
if [ ! -f "$out/Boss-Portrait.mp4" ]; then bash portrait.sh "$out"; fi
python drawings.py $(seq 0 83)
enc=(-c:v libx264 -preset fast -crf 15 -threads 2 -pix_fmt yuv420p -movflags +faststart)
for variant in comic poster; do
    ffmpeg -y -v error -framerate 30 -i "$CACHE/$variant/%03d.jpg" -frames:v 84 "${enc[@]}" "$out/Boss-${variant^}.mp4"
done
font=../../../tools/tt_demo_fonts/Montserrat-700.ttf
ffmpeg -v error -y -i "$out/Boss-Portrait.mp4" -i "$out/Boss-Comic.mp4" -i "$out/Boss-Poster.mp4" \
-filter_complex "[0:v][1:v][2:v]hstack=inputs=3,crop=2160:920:0:104,scale=1620:690:flags=lanczos,pad=1620:778:0:88:color=0x142232,drawtext=fontfile=$font:text='A   Объём':x=270-tw/2:y=24:fontcolor=0xeed6aa:fontsize=34,drawtext=fontfile=$font:text='B   Комикс':x=810-tw/2:y=24:fontcolor=0xeed6aa:fontsize=34,drawtext=fontfile=$font:text='C   Плакат':x=1350-tw/2:y=24:fontcolor=0xeed6aa:fontsize=34,drawbox=x=539:y=88:w=2:h=690:color=0x142232:t=fill,drawbox=x=1079:y=88:w=2:h=690:color=0x142232:t=fill[v]" \
-map '[v]' "${enc[@]}" "$out/Boss-ABC.mp4"

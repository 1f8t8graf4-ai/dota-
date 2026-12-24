set -eu
out="$1"
c="${CACHE:-/tmp/lake}"
mkdir -p "$out"
python review_audio.py
for scene in choice exit; do
    if [ "$scene" = choice ]; then n=330; base=Podpis-Choice; else n=240; base=Sumka-Crossroads; fi
    for mode in phone clean; do
        if [ "$mode" = phone ]; then p=t; crf=19; cap=7000; else p=''; crf=17; cap=13000; fi
        ffmpeg -y -v error -framerate 30 -i "$c/$scene/${p}%03d.jpg" -i "$c/$scene.wav" -frames:v "$n" -c:v libx264 -preset fast -crf "$crf" -threads 2 -maxrate "${cap}k" -bufsize "$((cap*2))k" -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart "$out/$base-$mode.mp4"
    done
done

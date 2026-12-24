set -eu
d="$1"
c="${CACHE:-/tmp/lake}"
python rain.py $(seq 0 119)
ffmpeg -v error -y -framerate 30 -i "$c/rain/%03d.jpg" -i "$c/rain.wav" -c:v libx264 -crf 19 -threads 2 -preset fast -maxrate 6200k -bufsize 9200k -pix_fmt yuv420p -c:a aac -b:a 160k -movflags +faststart "$d/Sumka-Departure.mp4"

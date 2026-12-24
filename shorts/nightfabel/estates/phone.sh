set -eu
cd "$1"
for n in A-Canvas B-Blender C-Hybrid ABC; do
  ffmpeg -y -v error -i "Podpis-$n.mp4" -t 7 -c:v libx264 -preset fast -crf 21 -threads 2 -maxrate 5000k -bufsize 7500k -c:a copy -movflags +faststart "Podpis-$n-Phone.mp4"
done

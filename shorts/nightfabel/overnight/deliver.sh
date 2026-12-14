set -eu
mkdir -p "$1"
ffmpeg -v error -y -i "$2" -i "$3" -map 0:v -map 1:a -c:v libx264 -crf 18 -maxrate 13M -bufsize 18M -pix_fmt yuv420p -threads 2 -preset fast -c:a aac -b:a 224k -movflags +faststart "$1/Sumka-Overnight.mp4"
ffmpeg -v error -y -i "$2" -i "$3" -map 0:v -map 1:a -vf scale=720:1280:flags=lanczos -c:v libx264 -crf 21 -maxrate 4M -bufsize 7M -pix_fmt yuv420p -threads 2 -preset veryfast -c:a aac -b:a 160k -movflags +faststart "$1/Sumka-Phone.mp4"

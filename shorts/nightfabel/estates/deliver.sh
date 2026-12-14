set -eu
d="$1"
c="${CACHE:-/tmp/lake}"
mkdir -p "$d"
python foley.py
enc=(-c:v libx264 -preset veryfast -crf 16 -pix_fmt yuv420p -threads 2 -c:a aac -b:a 192k -movflags +faststart)
names=(A-Canvas B-Blender C-Hybrid)
i=0
for folder in a b c; do
    ffmpeg -y -v error -framerate 30 -i "$c/$folder/%03d.jpg" -i "$c/score.wav" "${enc[@]}" "$d/Podpis-${names[$i]}.mp4"
    i=$((i+1))
done
font=../../../tools/tt_demo_fonts/Montserrat-700.ttf
ffmpeg -v error -y -i "$d/Podpis-A-Canvas.mp4" -i "$d/Podpis-B-Blender.mp4" -i "$d/Podpis-C-Hybrid.mp4" -filter_complex "[0:v][1:v][2:v]hstack=inputs=3,scale=1620:960,pad=1620:1080:0:72:color=0x10232b,drawtext=fontfile=$font:text='A    Canvas':x=270-tw/2:y=18:fontcolor=0xf5ebd6:fontsize=32,drawtext=fontfile=$font:text='B    Blender':x=810-tw/2:y=18:fontcolor=0xf5ebd6:fontsize=32,drawtext=fontfile=$font:text='C    Гибрид':x=1350-tw/2:y=18:fontcolor=0xf5ebd6:fontsize=32,drawtext=fontfile=$font:text='%{pts\\:flt} с':x=(w-tw)/2:y=1041:fontsize=24:fontcolor=0xffd698,drawbox=x=539:y=72:w=2:h=960:color=0x10232b:t=fill,drawbox=x=1079:y=72:w=2:h=960:color=0x10232b:t=fill[v]" -map '[v]' -map 0:a "${enc[@]}" "$d/Podpis-ABC.mp4"

set -eu
cd "$(dirname "$0")"
out="$1"
font=../../../tools/tt_demo_fonts/Montserrat-700.ttf
ffmpeg -v error -y -i "$out/Podpis-B-Blender.mp4" -i "$out/Podpis-C-Hybrid.mp4" -i "$out/Podpis-D-Daylight.mp4" \
-filter_complex "[0:v][1:v][2:v]hstack=inputs=3,scale=1620:960:flags=lanczos,pad=1620:1080:0:72:color=0x101f2a,drawtext=fontfile=$font:text='B   Blender':x=270-tw/2:y=18:fontcolor=0xf5ebd6:fontsize=32,drawtext=fontfile=$font:text='C   Закат':x=810-tw/2:y=18:fontcolor=0xf5ebd6:fontsize=32,drawtext=fontfile=$font:text='D   Дневной свет':x=1350-tw/2:y=18:fontcolor=0xa2e1ff:fontsize=32,drawtext=fontfile=$font:text='%{pts\\:flt} с':x=(w-tw)/2:y=1041:fontsize=24:fontcolor=0xa2e1ff,drawbox=x=539:y=72:w=2:h=960:color=0x101f2a:t=fill,drawbox=x=1079:y=72:w=2:h=960:color=0x101f2a:t=fill[v]" \
-map '[v]' -map 2:a -c:v libx264 -preset veryfast -crf 17 -threads 2 -pix_fmt yuv420p -c:a copy -movflags +faststart "$out/Podpis-BCD.mp4"

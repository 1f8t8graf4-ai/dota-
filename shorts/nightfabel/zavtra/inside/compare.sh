#!/bin/bash
set -eu
dest="${DEST:-/workspace/shared/downloads}"
prev=${1:-$dest/Minute-phone.mp4}
font=../../../../tools/tt_demo_fonts/Montserrat-700.ttf
ffmpeg -v error -y -i "$prev" -i Inside-phone.mp4 -filter_complex "
[0:v]scale=432:768,setsar=1,format=yuv420p[a];
[1:v]scale=432:768,setsar=1,format=yuv420p[b];
[a][b]hstack=inputs=2,pad=864:840:0:72:0x101524,drawbox=x=431:y=72:w=2:h=768:c=0x465269:t=fill,
drawtext=fontfile=$font:text='БЫЛО':x=32:y=24:fontsize=22:fontcolor=0xc4cadd,
drawtext=fontfile=$font:text='СЕЙЧАС':x=464:y=24:fontsize=22:fontcolor=0xffd18a,
drawtext=fontfile=$font:text='%{pts\\:hms}':x=w-tw-25:y=26:fontsize=17:fontcolor=white,
select='between(n,300,649)+between(n,840,1529)',setpts=N/30/TB[v];
[1:a]atrim=start=10:end=21.666667,asetpts=PTS-STARTPTS,afade=t=out:st=11.59:d=0.075[c];
[1:a]atrim=start=28:end=51,asetpts=PTS-STARTPTS,afade=t=out:st=22.84:d=0.15[d];
[c][d]concat=n=2:v=0:a=1[aud]" -map '[v]' -map '[aud]' -threads 2 -c:v libx264 -preset veryfast -crf 20 -pix_fmt yuv420p -c:a aac -b:a 144k -movflags +faststart "$dest/Inside-compare.mp4"

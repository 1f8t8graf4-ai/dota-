#!/bin/bash
# bash kad.sh выход.jpg столбцов ширина t1 t2 …  — кадры готового ролика по секундам
V=${V:-/tmp/claude-0/s/076886112911/scratchpad/x1/Podpis-golos-1-42.mp4}; o=$1; n=$2; w=$3; shift 3; d=$(mktemp -d); i=0
for t in "$@"; do ffmpeg -v error -ss $t -i $V -frames:v 1 -vf "scale=$w:-1,drawtext=text='$t':x=6:y=6:fontsize=20:fontcolor=white:borderw=2" $d/$(printf %03d $i).png & i=$((i+1)); [ $((i%4)) = 0 ] && wait; done; wait
ffmpeg -v error -y -framerate 1 -i $d/%03d.png -vf "tile=${n}x$(( (i+n-1)/n ))" -frames:v 1 -q:v 2 $o; rm -r $d

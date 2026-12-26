F=/tmp/claude-0/s/453823779606/scratchpad/v2/film; O=/home/user/dota-/hangar/img/clip
for d in $F/*/; do n=$(basename $d); c=$(ls $d | wc -l); [ $c -lt 60 ] && continue; [ $O/$n.mp4 -nt $d/0000.jpg ] && continue
ffmpeg -v error -y -framerate 15 -i $d/%04d.jpg -vf "eq=contrast=1.06:saturation=1.06:brightness=-0.01,fps=30" -c:v libx264 -preset slow -crf 27 -pix_fmt yuv420p -movflags +faststart -an $O/$n.mp4 </dev/null
ffmpeg -v error -y -i $d/$(printf %04d $((c*55/100))).jpg -vf "eq=contrast=1.06:saturation=1.06:brightness=-0.01" -quality 80 $O/$n.webp </dev/null; echo $n $(stat -c%s $O/$n.mp4) $(stat -c%s $O/$n.webp); done

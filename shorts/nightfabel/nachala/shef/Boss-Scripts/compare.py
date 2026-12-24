from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
import subprocess as sp
import os,sys
out=Path(os.environ.get("OUT","../shared"))
font='/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf'
inputs=sum([['-threads','1','-i',str(out/f'Boss-{k}.mp4')] for k in 'ABC'],[])
spacer=10;hh=88;w=504;h=896
bg='0x101820'
def run(fc,file):
 args=['ffmpeg','-hide_banner','-v','error','-y','-filter_complex_threads','1',*inputs,'-filter_complex',fc,'-map','[vout]','-c:v','libx264','-preset','fast','-crf','16','-r','30','-fps_mode','cfr','-profile:v','high','-level:v',('4.1' if file=='Boss-Phone.mp4' else '5.0'),'-pix_fmt','yuv420p','-color_primaries','bt709','-colorspace','bt709','-color_trc','bt709','-threads','2','-movflags','+faststart','-an',str(out/file)]
 sp.run(args,check=True)
parts=[]
for i,k in enumerate("ABC"):
 parts.append(f'[{i}:v]split=2[m{i}][z{i}]')
 parts.append(f'[m{i}]scale=504:896:flags=lanczos,setsar=1, pad=504:994:0:88:{bg}, drawtext=fontfile={font}:text={k}:fontsize=46:fontcolor=0xE7B779:x=(w-text_w)/2:y=(88-text_h)/2[b{i}]')
 parts.append(f'[z{i}]crop=614:614:232:396,scale=504:504:flags=lanczos,setsar=1[c{i}]')
 parts.append(f'[b{i}][c{i}]vstack=inputs=2[v{i}]')
parts.append(f'[v0][v1][v2]xstack=inputs=3:layout=0_0|514_0|1028_0:fill={bg}[vout]')
if '--phone' not in sys.argv:run(';'.join(parts),'Boss-Together.mp4')
parts=[]
for i,k in enumerate('ABC'):
 parts.append(f'[{i}:v]drawbox=x=44:y=50:w=84:h=84:color={bg}@0.91:t=fill,drawtext=fontfile={font}:text={k}:fontsize=44:fontcolor=0xF5D29F:x=86-text_w/2:y=92-text_h/2,setpts=PTS-STARTPTS[v{i}]')
parts.append('[v0][v1][v2]concat=n=3:v=1:a=0,settb=expr=1/30,setpts=N,setsar=1[vout]')
run(';'.join(parts),'Boss-Phone.mp4')

"""Insert two phone shots. Input master and audio remain untouched."""
import os,subprocess,sys
from pathlib import Path
import cv2 as cv
import numpy as np
os.environ['NF_RECEIVER12']='1'
import minute

base=Path(sys.argv[1])
master=base/'Zavtra-Voodoo.mp4'
target=base/'Zavtra-Receiver12.mp4'
frames=[*range(1212,1254),*range(1366,1395)]
def run(*args):
    subprocess.run(['ffmpeg','-v','error','-y',*map(str,args)],check=True)
codec=['-c:v','libx264','-preset','veryfast','-crf','15','-threads','7','-colorspace','bt709',
       '-color_trc','bt709','-color_primaries','bt709','-movflags','+faststart']
def edit():
    # Preserve the frame numbers of the original 30 fps master across the gap.
    graph=("[1:v]scale=out_color_matrix=bt709:out_range=tv,format=yuv420p,"
           "setpts='PTS+if(lt(N,42),1212,1324)'[ph];"
           "[0:v][ph]overlay=enable='between(n,1212,1253)+between(n,1366,1394)':eof_action=pass[v]")
    cmd=['ffmpeg','-v','error','-y','-i',str(master),'-f','rawvideo','-s','1080x1920','-r','30',
         '-pix_fmt','bgr24','-i','-','-filter_complex_threads','3','-filter_complex',graph,
         '-map','[v]','-map','0:a','-c:a','copy',*codec,str(target)]
    with subprocess.Popen(cmd,stdin=subprocess.PIPE) as p:
        for i in frames:p.stdin.write(memoryview(minute.frame(i)))
        p.stdin.close()
        if p.wait():raise RuntimeError('ffmpeg failed')
    run('-ss',40,'-i',target,'-t',7,*codec,'-c:a','copy',base/'Receiver12-cut.mp4')
def compare():
    # One column per version, same frames in both versions.
    pairs=[]
    for src,title in [(master,'БЫЛО'),(target,'СТАЛО')]:
        cap=cv.VideoCapture(str(src))
        assert int(cap.get(7))==1800 and abs(cap.get(5)-30)<.001
        cap.set(1,1381);ok,im=cap.read();assert ok
        h=cv.resize(im,(432,768),interpolation=cv.INTER_AREA)
        head=np.full((54,432,3),(22,18,14),np.uint8)
        minute.cut.paint(head,minute.cut.label(title+'    /    00:46.03',21,minute.cut.cream,'arialbd',0),27,1,1,216)
        pairs.append(np.vstack([head,h]))
        cap.release()
    cv.imwrite(str(base/'Receiver12-AB.png'),np.hstack(pairs))
if __name__=='__main__':
    edit()
    compare()

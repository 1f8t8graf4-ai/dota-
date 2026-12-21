"""Decode the export and check the transitions and audio, not the source frames."""
import json,sys,subprocess
from pathlib import Path
import cv2 as cv
import numpy as np
p=Path(sys.argv[1])
meta=json.loads(subprocess.check_output(['ffprobe','-v','error','-show_streams','-of','json',str(p)]))
v,a=meta['streams']
assert v['width']==1080 and v['height']==1920 and v['r_frame_rate']=='30/1'
assert v['nb_frames']=='1800' and float(v['duration'])==60 and abs(float(a['duration'])-60)<.03
sound=np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-xerror','-i',str(p),'-vn','-ar','24000','-ac','1','-f','f32le','-']),np.float32)
assert np.isfinite(sound).all() and .03<np.abs(sound).max()<1
print('Audio peak',np.abs(sound).max())
shots=[13,53,54,76,88,103,127,142,143,225,279,409,505,578,579,644,651,672,707,713,715,816,820,830,833,865,913,919,932,941,1087,1088,1111,1156,1158,1172,1205,1214,1235,1253,1254,1350,1367,1381,1413,1438,1453,1486,1487,1570,1634,1667,1697,1700,1729,1745,1746,1764,1765,1799]
cap=cv.VideoCapture(str(p));frames=[]
for i in range(1800):
    ok,img=cap.read()
    assert ok,i
    if i in shots:
        f=cv.resize(img,(108,192),interpolation=cv.INTER_AREA)
        cv.putText(f,str(i),(2,15),0,.41,(0,0,0),3,16)
        cv.putText(f,str(i),(2,15),0,.41,(235,255,255),1,16)
        frames.append(f)
assert not cap.read()[0]
cv.imwrite(str(p.with_name("proof.jpg")),np.vstack([np.hstack(frames[k:k+10]) for k in range(0,60,10)]),[1,94])
print("Decoded all frames")

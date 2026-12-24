"""Decode the delivery, test frame timing, sample the actual gesture and city."""
import cv2 as cv,numpy as np,subprocess,json,os
from pathlib import Path
out=Path(os.environ['PARALLAX'])
v2=os.environ.get('BUREAU')
if v2:out=Path(v2)
path=out/('Zavtra-Bureau-18.mp4' if v2 else 'Zavtra-Parallax-18.mp4')
if os.environ.get('REVISION'):
    out=Path(os.environ['REVISION'])
    path=out/'Zavtra-Return-18.mp4'
    # Optional source-level regression check before compression.
    if os.getenv('CHECK_LOCKED'):
        import edit
        for i in [*range(60,240),*range(420,480)]:
            cur=edit.image(i)
            edit.revision=None
            try:
                assert np.array_equal(cur,edit.image(i)),i
            finally:
                edit.revision=out
        print('Locked intervals match Bureau before encoding, 240/240')
probe=json.loads(subprocess.check_output(['ffprobe','-v','error','-show_streams','-show_packets','-show_entries','packet=stream_index,pts_time','-of','json',str(path)]))
v,a=probe['streams']
assert (v['width'],v['height'],v['avg_frame_rate'],int(v['nb_frames']))==(1080,1920,'30/1',540)
assert float(v['duration'])==float(a['duration'])==18 and a['channels']==2
ts=sorted(float(p['pts_time']) for p in probe['packets'] if not p['stream_index'])
assert np.allclose(ts,np.arange(540)/30,rtol=0,atol=.000001)
cv.setNumThreads(3)
video=cv.VideoCapture(str(path))
grids=[(0,11,14,20,27,34,41,50),(81,88,100,455),(52,55,78,82,103,107,141,144,174,197,225,249,272,277,320,369,382,389,402,414,441,459,508,530)]
if v2:
    grids[1]=(401,454,534)
    grids.append((385,389,394,407,511,518,524,533))
if os.environ.get('REVISION'):
    grids.append((263,273,277,286,300,318,329,353,372,382,389,402))
frames={}
prev=None
d=[]
for i in range(540):
    ok,img=video.read()
    assert ok
    lite=cv.resize(img,(270,480),interpolation=cv.INTER_AREA)
    if prev is not None:d.append(cv.absdiff(lite,prev).mean())
    prev=lite
    if any(i in g for g in grids):frames[i]=img
assert not video.read()[0]
print('540 frames. Consecutive frame delta percentiles',np.percentile(d,[0,10,50,95,100]),'identical',d.count(0))
for j,g in enumerate(grids):
    w=[360,450 if v2 else 360,158,360,198][j];cols=[4,3 if v2 else 4,6,4,6][j]
    seq=[cv.resize(frames[i],(w,round(w*16/9)),interpolation=cv.INTER_AREA) for i in g]
    if j==0:seq=[a[123:438] for a in seq]
    if j==3:seq=[a[376:511,50:312] for a in seq]
    sheet=np.vstack([np.hstack(seq[i:i+cols]) for i in range(0,len(seq),cols)])
    assert cv.imwrite(str(out/['Zavtra-Reach.jpg','Zavtra-Bureau.jpg' if v2 else 'Zavtra-Pedal-City.jpg','checks.jpg','Zavtra-Pens.jpg','Zavtra-Ascent.jpg'][j]),sheet,[1,97])
if v2:
    # Native resolution from the encoded film, with no interpolation.
    portraits = [frames[i][405:945,315:765] for i in (402,530)]
    assert cv.imwrite(str(out/'Zavtra-Bureau-Faces.jpg'),np.hstack(portraits),[1,98])

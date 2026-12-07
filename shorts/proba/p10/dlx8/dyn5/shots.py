# (07.12) Династия, 5 роликов: python3 shots.py <имя без .mp4> …
# Планы и движение камеры: склейки по скачку картинки, сдвиг/наезд по оптическому потоку
import sys,subprocess,json,numpy as np,cv2
def frames(p,w=144,h=256,fps=15):
    raw=subprocess.run(['ffmpeg','-v','error','-i',p,'-vf',f'fps={fps},scale={w}:{h}','-pix_fmt','gray','-f','rawvideo','-'],capture_output=True).stdout
    return np.frombuffer(raw,np.uint8).reshape(-1,h,w),fps
for n in sys.argv[1:]:
    F,fps=frames(n+'.mp4');N=len(F)
    d=np.array([0]+[np.mean(np.abs(F[i].astype(np.int16)-F[i-1])) for i in range(1,N)])
    # склейка: скачок больше 3× медианы соседей и > 12
    cuts=[0]
    for i in range(2,N-2):
        loc=np.median(np.r_[d[max(1,i-8):i-1],d[i+2:i+9]])+1
        if d[i]>max(12,3.2*loc) and d[i]>=d[i-1] and d[i]>=d[i+1] and i-cuts[-1]>=4:cuts.append(i)
    cuts.append(N)
    # движение камеры внутри плана: поток Farneback между соседними кадрами
    pan=np.zeros(N);zoom=np.zeros(N);yy,xx=np.mgrid[0:256,0:144];cx,cy=72,128;rx=(xx-cx)/72.;ry=(yy-cy)/128.;rr=np.sqrt(rx**2+ry**2)+1e-6
    cutset=set(cuts)
    for i in range(1,N):
        if i in cutset:continue
        fl=cv2.calcOpticalFlowFarneback(F[i-1],F[i],None,.5,3,15,3,5,1.2,0)
        pan[i]=np.hypot(np.median(fl[...,0]),np.median(fl[...,1]))
        zoom[i]=np.median((fl[...,0]*rx+fl[...,1]*ry)/rr)
    sh=[]
    for a,b in zip(cuts[:-1],cuts[1:]):
        dur=(b-a)/fps;p=float(np.mean(pan[a+1:b])) if b-a>1 else 0;z=float(np.mean(zoom[a+1:b])) if b-a>1 else 0
        mv=float(np.mean(d[a+1:b])) if b-a>1 else 0
        sh.append(dict(t=round(a/fps,2),dur=round(dur,2),pan=round(p,2),zoom=round(z,3),act=round(mv,1)))
    durs=np.array([s['dur'] for s in sh])
    still=np.mean([(pan[i]<.15 and abs(zoom[i])<.03) for i in range(1,N) if i not in cutset])
    json.dump(sh,open(n+'.shots.json','w'))
    print(f"{n}: {N/fps:.1f} с, планов {len(sh)}, средний {durs.mean():.2f} с, медиана {np.median(durs):.2f} с, длиннее 3 с: {np.sum(durs>3)}, кадров без движения камеры {still*100:.0f} %")

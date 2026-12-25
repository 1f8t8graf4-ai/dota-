#!/usr/bin/env python3
"""Камера и движение внутри кадра (10.12). Сравнивает ролики с Династией.
  python3 ref/cam.py "имя=ролик.mp4" ["имя2=ролик2.mp4" …]
Считает по 10 кадрам в секунду (сдвиг и масштаб между соседними кадрами, LK + RANSAC):
  камера стоит — нет ни наезда, ни проезда. У Династии 2–17 %, цель ≤ 10 %.
  наезд/отъезд — масштаб растёт или падает. У Династии 56–77 %, цель ≥ 60 %.
  скорость зума — на сколько процентов в секунду растёт кадр (медиана). У Династии 6–13, цель 6–12.
  шевелится внутри кадра — после вычета камеры что-то ещё двигается. У Династии 68–76 %, цель ≥ 65 %.
«склеек/10с» не верить: ловит вспышки и быстрые проезды. Смены картинки — tools/dyn/novelty.py."""
import sys, subprocess, numpy as np, cv2
FPS=10; W,H=144,256
def frames(v):
    raw=subprocess.run(['ffmpeg','-v','error','-i',v,'-vf',f'fps={FPS},scale={W}:{H},format=gray','-f','rawvideo','-'],capture_output=True).stdout
    return np.frombuffer(raw,np.uint8).reshape(-1,H,W)
mask=np.zeros((H,W),np.uint8); mask[int(H*.09):int(H*.52),:]=255; mask[int(H*.76):int(H*.90),:]=255
def analyse(v):
    F=frames(v); out=[]
    for i in range(1,len(F)):
        a,b=F[i-1],F[i]
        d=float(np.abs(a.astype(np.int16)-b).mean())
        p=cv2.goodFeaturesToTrack(a,200,0.01,4,mask=mask)
        s=1.0;tx=ty=0.0;inl=0.0;res=d
        if p is not None and len(p)>=12:
            q,st,_=cv2.calcOpticalFlowPyrLK(a,b,p,None,winSize=(15,15),maxLevel=3)
            ok=st.ravel()==1
            if ok.sum()>=10:
                M,inl_m=cv2.estimateAffinePartial2D(p[ok],q[ok],method=cv2.RANSAC,ransacReprojThreshold=1.0)
                if M is not None:
                    s=float(np.hypot(M[0,0],M[1,0])); tx,ty=float(M[0,2]),float(M[1,2]); inl=float(inl_m.mean())
                    wa=cv2.warpAffine(a,M,(W,H),borderMode=cv2.BORDER_REPLICATE)
                    m2=mask>0; res=float(np.abs(wa.astype(np.int16)-b)[m2].mean())
        out.append((d,s,tx,ty,inl,res))
    return np.array(out)
def summ(name,o):
    d,s,tx,ty,inl,res=o.T
    cut=(d>14)&(inl<.5)
    zin=(~cut)&(s>1.0015); zout=(~cut)&(s<0.9985)
    pan=(~cut)&(~zin)&(~zout)&(np.hypot(tx,ty)>0.35)
    still=(~cut)&(~zin)&(~zout)&(~pan)
    n=len(o); T=n/FPS
    # кадр «живёт», если после вычета камеры что-то ещё двигается
    live=(~cut)&(res>1.2)
    r=dict(name=name,sec=round(T,1),cuts_per10=round(cut.sum()/T*10,1),zoom_in=round(zin.mean()*100),zoom_out=round(zout.mean()*100),
           pan=round(pan.mean()*100),still=round(still.mean()*100),live=round(live.mean()*100),
           zspeed=round(float(np.median(np.abs(np.log(s[zin|zout])))*FPS*100) if (zin|zout).any() else 0,1))
    print(f"{name:22s} {T:6.1f}с склеек/10с {r['cuts_per10']:4.1f} | наезд {r['zoom_in']:3d}% отъезд {r['zoom_out']:3d}% проезд {r['pan']:3d}% стоит {r['still']:3d}% | внутри кадра шевелится {r['live']:3d}% | скорость зума {r['zspeed']}%/с",flush=True)
    return r
R=[]
for a in sys.argv[1:]:
    name,v=a.split('=',1)
    R.append(summ(name,analyse(v)))

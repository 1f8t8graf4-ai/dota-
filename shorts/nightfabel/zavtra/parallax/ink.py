"""Shared drawing space: 540x960, supersampled. Positions represent projected image coordinates."""
from math import *
from pathlib import Path
import cv2 as cv,numpy as np,skia,random,os,sys
from functools import lru_cache
root=Path(__file__).resolve().parents[1]
out=Path(os.environ['PARALLAX'])
sys.path.insert(0,str(root/'rush'))
import mirror as m
from mirror import P,L,R,G,X,tr,pop,glow
fontdir=root.parents[2]/'tools'/'tt_demo_fonts'
cv.setNumThreads(3)
def E(*a):m.E(*a)
def begin(scale=3):
    m.begin(int(540*scale),int(960*scale))
    m.c.scale(scale,scale)
def finish():
    return cv.cvtColor(cv.resize(m.v.C.b,(1080,1920),interpolation=cv.INTER_AREA),cv.COLOR_RGBA2BGR)
def save(i):
    assert cv.imwrite(str(out/f'art{i}.jpg'),finish(),[1,99])
def S(t,a=0,b=1):
    x=min(1,max(0,(t-a)/(b-a)))
    return x*x*(3-2*x)
def rect(col,x,y,w,h,r=0,b=0):m.c.drawRoundRect(skia.Rect.MakeXYWH(x,y,w,h),r,r,m.v.C.paint(col,b))
@lru_cache(None)
def tf(name):
    t=skia.Typeface.MakeFromFile(str(fontdir/(name+'.ttf')))
    assert t
    return t
def words(t,x,y,size,col,limit=510,face='Montserrat-700',stroke=0):
    f=skia.Font(tf(face),size);f.setSubpixel(True);f.setHinting(skia.FontHinting.kNone)
    w=f.measureText(t)
    tr(x,y,min(1,limit/max(w,.01)))
    m.c.drawString(t,-w/2,0,f,m.v.C.paint(col,stroke));pop()
def polyclip(*pts):
    m.c.save();m.c.clipPath(m.path(pts),True)
def cloth(x,y,w,h,n,seed):
    r=random.Random(seed)
    for k in range(n):
        xx=x+w*r.random();yy=y+h*r.random()
        L(r.choice(['268aaccc','24050812','19f1bb88']),.52,(xx,yy),(xx+1,yy+.7))

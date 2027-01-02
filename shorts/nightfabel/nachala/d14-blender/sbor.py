"""склейка: фон + тень на полу + фигура в тон бара"""
import cv2,numpy as np,sys,kamery
ZF=.30
def kamera(sh,w,h):
    loc,to,le,_,_=kamery.KAM[sh]; loc,to=np.array(loc),np.array(to); f=(to-loc)/np.linalg.norm(to-loc); r=np.cross(f,[0,0,1]); r/=np.linalg.norm(r); u=np.cross(r,f); k=le/36*h
    def pr(P): d=np.asarray(P)-loc; z=d@f; return np.stack([w/2+k*(d@r)/z,h/2-k*(d@u)/z],-1)
    return pr
def ten(pr,pts,w,h):
    """мягкая тень под ногами: пятна стоп и тела на полу"""
    a=np.zeros((h//2,w//2),np.float32)
    for p,rx,ry,s in pts:
        t=np.linspace(0,2*np.pi,24); P=np.stack([p[0]+rx*np.cos(t),p[1]+ry*np.sin(t),np.full(24,ZF)],-1); b=np.zeros_like(a); cv2.fillPoly(b,[np.int32(pr(P)/2)],1.); a=np.maximum(a,s*cv2.GaussianBlur(b,(0,0),max(1.,w/720*(3+rx*22))))
    return cv2.resize(a,(w,h))
def ton_(f,war=(.80,.93,1.02)):
    """фигура в тёплый свет бара: тени теплее, чуть темнее к ногам"""
    c=f[:,:,:3].astype(np.float32); return c*np.array(war,np.float32)
def kadr(bg,f,pr,pts):
    h,w=f.shape[:2]; t=ten(pr,pts,w,h)[:,:,None] if pts else 0; b=bg*(1-.72*t); a=f[:,:,3:].astype(np.float32)/255; c=ton_(f); y=np.linspace(0,1,h)[:,None,None]; c=c*(1.03-.20*np.clip((y-.45)/.5,0,1))
    ob=cv2.GaussianBlur(b.astype(np.float32),(0,0),w/720*16); kr=np.clip(1-cv2.GaussianBlur(a,(0,0),w/720*3),0,1)[:,:,None]*a; c=c+ob*kr*.55      # свет бара заходит на край
    o=b*(1-a)+c*a; gl=cv2.GaussianBlur(np.clip(o-205,0,50),(0,0),w/720*9); return np.clip(o+gl*.8,0,255)

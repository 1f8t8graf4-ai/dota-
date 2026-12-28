# Краска, швы, заклёпки, грязь. Всё считается по месту точки на машине, а не рисуется в развёртке.
import sys, json, time, numpy as np; from PIL import Image, ImageDraw, ImageFont, ImageFilter
from scipy import ndimage as nd
name=sys.argv[1]; O=f'out/{name}/'; T0=time.time(); say=lambda *a: print(*a,round(time.time()-T0),flush=True)
ids=json.load(open(O+'ids.json')); PA,MA=ids['parts'],ids['mats']
pos=np.load(O+'pos.npy'); S=pos.shape[0]; idc=np.load(O+'ids.npy'); ok=idc[...,2]>.5; V=np.flatnonzero(ok.ravel()); P=pos.reshape(-1,3)[V]; NR=np.load(O+'nor.npy').reshape(-1,3)[V]; NR/=np.linalg.norm(NR,axis=1,keepdims=True)+1e-9
pid=np.rint(idc[...,0]).astype(np.int16).ravel()[V]; mid=np.rint(idc[...,1]).astype(np.int16).ravel()[V]; del idc
def up(a): 
    a=np.asarray(Image.fromarray(a).resize((S,S),Image.BICUBIC)); return a.ravel()[V]
ao=np.clip(up(np.load(O+'ao.npy')[...,0]),0,1); edge=np.clip(up(np.load(O+'edge.npy')[...,0]),0,1); x,y,z=P.T; say('загрузил',len(V)/S/S)
def noise(f,seed,q=None,sc=(1,1,1)):
    q=P if q is None else q; r=np.random.default_rng(seed).random((32,32,32),dtype=np.float32); g=[(q[:,i]*f*sc[i]+17.3) for i in range(3)]; i=[np.floor(a).astype(np.int32) for a in g]; t=[(a-b).astype(np.float32) for a,b in zip(g,i)]; t=[a*a*(3-2*a) for a in t]; i=[a&31 for a in i]; j=[(a+1)&31 for a in i]
    l=lambda a,b,w:a+(b-a)*w; c=lambda X,Y,Z:r[X,Y,Z]
    return l(l(l(c(i[0],i[1],i[2]),c(j[0],i[1],i[2]),t[0]),l(c(i[0],j[1],i[2]),c(j[0],j[1],i[2]),t[0]),t[1]),l(l(c(i[0],i[1],j[2]),c(j[0],i[1],j[2]),t[0]),l(c(i[0],j[1],j[2]),c(j[0],j[1],j[2]),t[0]),t[1]),t[2])
def fbm(f,seed,o=4,sc=(1,1,1)):
    a=0;w=0
    for k in range(o): a=a+noise(f*2**k,seed+k,sc=sc)*.5**k; w+=.5**k
    return a/w
sm=lambda a,b,v:(lambda t:t*t*(3-2*t))(np.clip((v-a)/(b-a),0,1))
hx=lambda h:np.array([(int(h[i:i+2],16)/255) for i in(1,3,5)],np.float32)   # работаем в sRGB
isp=lambda *n: np.isin(pid,[PA.index(k) for k in n if k in PA]); ism=lambda *n: np.isin(mid,[MA.index(k) for k in n if k in MA])
C=np.zeros((len(V),3),np.float32); RO=np.full(len(V),.62,np.float32); ME=np.zeros(len(V),np.float32); H=np.zeros(len(V),np.float32)
def mix(col,m): 
    global C; m=np.asarray(m,np.float32)[:,None]; C=C*(1-m)+np.asarray(col,np.float32)*m
def setv(a,v,m): a[:]=a*(1-m)+v*m
def line(m,d,w=.0022,dep=.0016,dark=.5):
    """шов: d расстояние до линии в метрах"""
    k=np.exp(-(d/w)**2)*m; H[:]=np.minimum(H,-dep*k); global C; C*=(1-dark*k)[:,None]
def rivets(m,d,s,step=.035,off=.022,r=.0032):
    q=np.abs(np.abs(d)-off); u=np.abs((s/step)%1-.5)*step; k=(np.sqrt(q*q+u*u)<r)&m; H[k]-=.0007; global C; C[k]*=.86
FT=lambda s: ImageFont.truetype(FONT,s)
import glob; FONT=(glob.glob('/usr/share/fonts/**/DejaVuSansCondensed-Bold.ttf',recursive=True)+glob.glob('/usr/share/fonts/**/*Bold*.ttf',recursive=True))[0]
def text(s,cx,cz,h,u,w,col,m,flip,outline=None,op=.95):
    """надпись высотой h: u координата вдоль, w вверх"""
    f=FT(160); b=f.getbbox(s); W,Hh=b[2]-b[0],b[3]-b[1]; im=Image.new('L',(W+40,Hh+40),0); ImageDraw.Draw(im).text((20-b[0],20-b[1]),s,255,f); k=h/Hh
    def smp(img,uu,ww):
        a=np.asarray(img,np.float32)/255; X=((uu*(-1 if flip else 1))/k+img.width/2); Y=(-ww/k+img.height/2); q=(X>=0)&(X<img.width-1)&(Y>=0)&(Y<img.height-1); o=np.zeros(len(uu),np.float32); o[q]=a[Y[q].astype(int),X[q].astype(int)]; return o
    if outline is not None: mix(outline,smp(im.filter(ImageFilter.MaxFilter(13)),u-cx,w-cz)*m*op)
    mix(col,smp(im,u-cx,w-cz)*m*op)
def star(cu,cw,r,u,w,m,wear):
    a=np.arctan2(u-cu,w-cw); d=np.hypot(u-cu,w-cw); t=np.abs((a/(2*np.pi/5)+.5)%1-.5)*2*np.pi/5; e=d*(np.cos(t)+np.sin(t)*np.tan(np.radians(54)) if False else 1)
    k=np.pi/5; ri=.382; ex,ey=ri*np.cos(k)-1,ri*np.sin(k); dx,dy=d*np.cos(t)/r-1,d*np.sin(t)/r; s=(ex*dy-ey*dx)/np.hypot(ex,ey)   # <0 внутри
    s=-s*r; g=m&(d<r*1.35)
    mix(hx('#7c1512'),g*(s<.045*r*2)*wear); mix(hx('#d9d6cc'),g*(s<.030*r*2)*wear); mix(hx('#a01d17'),g*(s<0)*wear)
def finish(size_out,q=(80,82,84)):
    global C
    say('краска'); 
    C[:]=np.nan_to_num(C,nan=.3); RO[:]=np.nan_to_num(RO,nan=.6); ME[:]=np.nan_to_num(ME); H[:]=np.nan_to_num(H)
    a=np.full((S*S,3),0,np.float32); a[V]=np.clip(C,0,1); a=a.reshape(S,S,3)
    h=np.zeros(S*S,np.float32); h[V]=H; h=h.reshape(S,S); m=ok
    def slope(ax):
        p1,p2=np.roll(pos,-1,ax),np.roll(pos,1,ax); L=np.linalg.norm(p1-p2,axis=2); g=m&np.roll(m,1,ax)&np.roll(m,-1,ax)&(L<.05)&(L>1e-6); s=np.zeros((S,S),np.float32); s[g]=((np.roll(h,-1,ax)-np.roll(h,1,ax))[g]/L[g]); return s
    sx,sy=slope(1),slope(0); n=np.stack([-sx,-sy,np.ones_like(sx)],-1); n/=np.linalg.norm(n,axis=2,keepdims=True); del sx,sy
    r=np.zeros((S*S,3),np.float32); r[V,0]=ao; r[V,1]=np.clip(RO,.04,1); r[V,2]=np.clip(ME,0,1); r=r.reshape(S,S,3)
    # расплыв за края островов, чтобы швы развёртки не светились
    ix=nd.distance_transform_edt(~m,return_distances=False,return_indices=True); a=a[ix[0],ix[1]]; r=r[ix[0],ix[1]]; n[~m]=(0,0,1)
    sv=lambda v,fn,qq: [Image.fromarray((np.clip(v[::-1],0,1)*255+.5).astype(np.uint8)).resize((k,k),Image.LANCZOS if k<S else Image.NEAREST).save(f'{O}{fn}_{k}.webp',quality=qq,method=4) for k in size_out]
    sv(a,'col',q[0]); sv(r,'orm',q[1]); sv(n*.5+.5,'nrm',q[2]); say('сохранил')
exec(open(f'paint_{name}.py').read())

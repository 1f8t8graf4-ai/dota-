# Где на картинке земли лес, изгороди и дороги: точки для деревьев и домов. python3 tools/ground_pts.py -> img/ground.bin
import numpy as np, struct
from PIL import Image
from scipy import ndimage as nd
S=3600.; im=np.asarray(Image.open('img/ground.webp').convert('RGB')).astype(np.float32); H,W=im.shape[:2]; rng=np.random.default_rng(7)
b=nd.gaussian_filter(im,(2,2,0),mode='wrap'); r,g,bl=b[...,0],b[...,1],b[...,2]; lum=.3*r+.59*g+.11*bl
dark=(lum<84)&(g>r*1.12)&(g>bl*1.2)
def w(f,m,n):
    p=np.pad(m,32,mode='wrap'); d=nd.distance_transform_edt(~p if f else p); return ((d<=n) if f else (d>n))[32:-32,32:-32]
deep=w(0,dark,12); lab,n=nd.label(deep); sz=nd.sum(deep,lab,range(1,n+1)); deep=np.isin(lab,1+np.nonzero(sz>2500)[0]); wood=w(1,deep,9)&dark; hedge=dark&~w(1,wood,5)
road=(lum>170)&(np.abs(r-g)<34)&(r>bl*1.05)&(r-bl<66); thin=road&~w(1,w(0,road,7),9)
lb,nn=nd.label(thin,np.ones((3,3))); ob=nd.find_objects(lb); ok=[i+1 for i,o in enumerate(ob) if o and max(o[0].stop-o[0].start,o[1].stop-o[1].start)>150]; thin=np.isin(lb,ok)
print('лес %.1f%% изгороди %.1f%% дороги %.1f%%'%(wood.mean()*100,hedge.mean()*100,thin.mean()*100))
def grid(mask,step,jit):
    n=int(S/step); u=(np.stack(np.meshgrid(np.arange(n),np.arange(n)),-1).reshape(-1,2)+.5+rng.uniform(-jit,jit,(n*n,2)))*S/n
    c=(u[:,0]/S*W).astype(int)%W; rr=((1-u[:,1]/S)*H).astype(int)%H; k=mask[rr,c]; return u[k]
t=grid(wood,16.5,.42); h=grid(hedge,8.5,.45)
# дома: вдоль дорог, кучками
yy,xx=np.nonzero(thin); print('точек дорог',len(yy)); P=[]
cl=nd.gaussian_filter(rng.standard_normal((H//64,W//64)),1.0,mode='wrap'); cl=np.kron(cl,np.ones((64,64)))
thr=cl.std()*.3; idx=rng.permutation(len(yy))[:5000]; d=np.arange(-9,10); Y,X=np.meshgrid(d,d,indexing='ij')
for i in idx:
    y,x=yy[i],xx[i]
    if cl[y,x]<thr: continue
    m=thin[(y+Y)%H,(x+X)%W]
    if m.sum()<30: continue
    q=np.stack([X[m],-Y[m]],1).astype(float); q-=q.mean(0); ev,vc=np.linalg.eigh(q.T@q)
    if ev[1]<ev[0]*4: continue
    dx,dz=vc[:,1]; s=1 if rng.random()<.5 else -1; of=rng.uniform(15,24); px=(x/W*S-dz*s*of); pz=((1-y/H)*S+dx*s*of); a=np.arctan2(dz,dx)
    if any(min(abs(px-p[0]),S-abs(px-p[0]))**2+min(abs(pz-p[1]),S-abs(pz-p[1]))**2<23**2 for p in P): continue
    c=int(px/S*W)%W; rr=int((1-pz/S)*H)%H
    if wood[rr,c] or thin[rr,c]: continue
    P.append((px%S,pz%S,a%(2*np.pi)))
    if len(P)>=170: break
print('деревья',len(t),'кусты',len(h),'дома',len(P))
# 4x4 куска: порядок по кускам
A=np.concatenate([np.c_[t,rng.uniform(.75,1.25,len(t)),np.zeros(len(t))],np.c_[h,rng.uniform(.42,.72,len(h)),np.ones(len(h))]])
k=(A[:,0]//(S/4)).astype(int)+4*(A[:,1]//(S/4)).astype(int); o=np.lexsort((rng.random(len(A)),k)); A=A[o]; k=k[o]; cnt=np.bincount(k,minlength=16)
q=np.zeros((len(A),4),np.uint16); q[:,0]=A[:,0]/S*65535; q[:,1]=A[:,1]/S*65535; q[:,2]=A[:,2]/2*65535; q[:,3]=(rng.random(len(A))*.98+0)*65535
p=np.zeros((len(P),3),np.uint16); P=np.array(P); p[:,0]=P[:,0]/S*65535; p[:,1]=P[:,1]/S*65535; p[:,2]=P[:,2]/(2*np.pi)*65535
open('img/ground.bin','wb').write(struct.pack('<18I',len(A),len(p),*cnt)+q.tobytes()+p.tobytes())
import os; print(os.path.getsize('img/ground.bin'),'байт', cnt)
dbg=im.astype(np.uint8).copy()
for x,z,_s,ty in A[::1]: dbg[int((1-z/S)*H)%H,int(x/S*W)%W]=(255,60,60) if ty==0 else (60,120,255)
im2=Image.fromarray(dbg); 
from PIL import ImageDraw
d=ImageDraw.Draw(im2)
for x,z,a in P: c=(x/S*W,(1-z/S)*H); d.ellipse([c[0]-4,c[1]-4,c[0]+4,c[1]+4],fill=(255,0,255))
im2.crop((0,0,1100,1100)).save('/tmp/claude-0/s/453823779606/scratchpad/gp.png')

# Чертёж: три вида одного масштаба прямо с модели. Линия там, где меняется деталь, глубина или излом, плюс стыки листов
import sys,numpy as np,time; from chk import *; from PIL import Image; import os
Image.MAX_IMAGE_PIXELS=None
def view(v,pid,key,uv,at,D,ax,box,S):
    """ax: (ось вправо, знак, ось вверх, луч: ось, знак)"""
    a,sa,b,c,sc=ax; (a0,a1),(b0,b1)=box; W=int((a1-a0)*S); H=int((b1-b0)*S); s=scene(v); ID=np.full((H,W),-1,np.int32); Z=np.full((H,W),1e3,np.float32); N=np.zeros((H,W,3),np.float32); LN=np.full((H,W),9.,np.float32)
    n=np.cross(v[:,1]-v[:,0],v[:,2]-v[:,0]); n/=np.linalg.norm(n,axis=1,keepdims=True)+1e-12; xs=a0+(np.arange(W)+.5)/S; 
    if sa<0: xs=xs[::-1]
    for y0 in range(0,H,256):
        y1=min(H,y0+256); ys=b1-(np.arange(y0,y1)+.5)/S; X,Y=np.meshgrid(xs,ys); o=np.zeros((X.size,3),np.float32); o[:,a]=X.ravel(); o[:,b]=Y.ravel(); o[:,c]=30*sc; d=np.zeros_like(o); d[:,c]=-sc; r=s.run(o,d); t=s.run(o,d,query='DISTANCE'); k=np.where(r>=0)[0]; q=r[k]; i=np.full(len(r),-1,np.int32); i[k]=key[q]; ID[y0:y1]=i.reshape(X.shape); z=np.full(len(r),1e3,np.float32); z[k]=t[k]; Z[y0:y1]=z.reshape(X.shape); nn=np.zeros((len(r),3),np.float32); nn[k]=n[q]; N[y0:y1]=nn.reshape(*X.shape,3)
        if uv is not None:
            P=o[k]+d[k]*t[k,None]; A,B,C=v[q,0],v[q,1],v[q,2]; e0=B-A; e1=C-A; e2=P-A; d00=(e0*e0).sum(1); d01=(e0*e1).sum(1); d11=(e1*e1).sum(1); d20=(e2*e0).sum(1); d21=(e2*e1).sum(1); den=d00*d11-d01*d01+1e-20; vv=(d11*d20-d01*d21)/den; ww=(d00*d21-d01*d20)/den; U=uv[q,0]*(1-vv-ww)[:,None]+uv[q,1]*vv[:,None]+uv[q,2]*ww[:,None]; l=np.full(len(r),9.,np.float32)
            for g in(0,1):
                m=at[q]==g; u=(U[m]*4096-.5); x0=np.clip(np.floor(u).astype(int),0,4094); f=u-x0; im=D[g]; val=(im[x0[:,1],x0[:,0]]*(1-f[:,0])+im[x0[:,1],x0[:,0]+1]*f[:,0])*(1-f[:,1])+(im[x0[:,1]+1,x0[:,0]]*(1-f[:,0])+im[x0[:,1]+1,x0[:,0]+1]*f[:,0])*f[:,1]; l[k[m]]=val/255*.016
            LN[y0:y1]=l.reshape(X.shape)
    nz=np.abs(N[...,c]); ex=np.where(ID>=0,np.sqrt(np.maximum(0,1-nz*nz))/np.maximum(nz,2e-3)/S,0); E=np.zeros((H,W),bool); F=np.zeros((H,W),bool)
    for dy,dx in((0,1),(1,0)):
        a_=(slice(0,H-dy),slice(0,W-dx)); b_=(slice(dy,H),slice(dx,W)); out=(ID[a_]<0)!=(ID[b_]<0); E[a_]|=out|((ID[a_]>=0)&(ID[b_]>=0)&(np.abs(Z[a_]-Z[b_])>.05+2.2*np.minimum(ex[a_],ex[b_]))); F[a_]|=((ID[a_]!=ID[b_])&(np.minimum(nz[a_],nz[b_])>.03))|(((N[a_]*N[b_]).sum(-1)<.80)&(np.minimum(nz[a_],nz[b_])>.06)&(ID[a_]>=0)&(ID[b_]>=0))
    T=(LN<.0022)&(ID>=0); im=np.maximum(np.maximum(E*1.,F*.75),T*.42); 
    # контур чуть толще
    G=E.copy(); G[1:]|=E[:-1]; G[:,1:]|=E[:,:-1]; im=np.maximum(im,G*.95); h,w=H//2*2,W//2*2; im=im[:h,:w].reshape(h//2,2,w//2,2).mean((1,3)); f=(ID>=0)[:h,:w].reshape(h//2,2,w//2,2).mean((1,3)); return np.clip(im*1.25,0,1),f
def save(name,im,f):
    for q,g in((2,1.9),(4,3.3)):
        h,w=im.shape[0]//q*q,im.shape[1]//q*q; a=im[:h,:w].reshape(h//q,q,w//q,q).mean((1,3)); b=f[:h,:w].reshape(h//q,q,w//q,q).mean((1,3)); o=np.zeros((h//q,w//q,4),np.uint8); o[...,:3]=(214,230,240); o[...,3]=np.clip(a*g+b*.055,0,1)*255; Image.fromarray(o).save(f'site/{name}-{q if q==2 else 3}.webp',lossless=True,method=4)
    A=(np.clip(im+f*.055,0,1)*255).astype(np.uint8); o=np.zeros((*A.shape,4),np.uint8); o[...,:3]=(214,230,240); o[...,3]=A; Image.fromarray(o).save(f'site/{name}.webp',lossless=True,method=4,exact=False); print(name,A.shape[::-1],round(os.path.getsize(f'site/{name}.webp')/1e3),'КБ',flush=True)
if __name__=='__main__':
    w=sys.argv[1]; q=sys.argv[2]
    if w=='su25':
        z=L('ext'); uv=np.load('out/ext_uv.npy'); vis=np.load('out/ext_vis.npy'); at=np.where(vis,np.load('out/ext_at.npy'),-1); D=[np.array(Image.open(f'out/det{i}.png'))[...,0].astype(np.float32) for i in(0,1)]; v=z['v']; key=z['p'].astype(int); e=L('eng'); v2=[e['v'],e['v']-np.array([0,1.83,0])]; P=list(map(str,e['P'])); ok=~np.isin(e['p'],[P.index(k) for k in('duct','shield','extinguisher')]); v=np.concatenate([v,e['v'],e['v'][ok]-np.array([0,1.83,0])]).astype(np.float32); key=np.concatenate([key,e['p']+100,e['p'][ok]+200]); uv=np.concatenate([uv,np.zeros((len(key)-len(uv),3,2),np.float32)]); at=np.concatenate([at,np.full(len(key)-len(at),-1)])
        S=300; B=dict(x=(-1.0,14.5),y=(-7.25,7.25),z=(-1.08,3.3))
        if q=='side': r=view(v,None,key,uv,at,D,(0,1,2,1,1),(B['x'],B['z']),S)
        if q=='top': r=view(v,None,key,uv,at,D,(0,1,1,2,1),(B['x'],B['y']),S)
        if q=='front': r=view(v,None,key,uv,at,D,(1,1,2,0,-1),(B['y'],B['z']),S)
    else:
        z=L('x25'); P=list(map(str,z['P'])); ok=z['p']!=P.index('apu'); v=z['v'][ok].astype(np.float32); key=z['p'][ok]; S=1300; c=lambda a:(-.31,.31)
        if q=='side': r=view(v,None,key,None,None,None,(0,1,2,1,1),((-.03,3.76),(-.31,.31)),S)
        if q=='top': r=view(v,None,key,None,None,None,(0,1,1,2,1),((-.03,3.76),(-.31,.31)),S)
        if q=='front': r=view(v,None,key,None,None,None,(1,1,2,0,-1),((-.31,.31),(-.31,.31)),S)
    save(f'd-{w}-{q}',*r)

# сетка -> развёртка, карты положения/нормали/тени, свой двоичный формат
import numpy as np, math, json, gzip, struct, xatlas, numba as nb
from kit import M
GI={k:i for i,k in enumerate('prsfgkmdhobtxy')}   # материал
MAT={'p':0,'r':0,'s':0,'f':0,'g':3,'k':2,'m':1,'d':2,'h':0,'o':2,'b':2,'t':2,'x':0,'y':0}  # 0 краска 1 металл 2 матовый тёмный 3 стекло
def flat(m):
    V=np.concatenate(m.V); P=np.concatenate(m.P); D=np.concatenate(m.D).copy()
    T=[];G=[];S=[]
    for f,g,s in zip(m.F,m.G,m.S):
        for i in range(1,len(f)-1): T.append((f[0],f[i],f[i+1])); G.append(GI[g]); S.append(s)
    T=np.array(T); G=np.array(G); S=np.array(S)
    a,b,c=V[T[:,0]],V[T[:,1]],V[T[:,2]]; ar=np.linalg.norm(np.cross(b-a,c-a),axis=1); ok=ar>1e-9; return V,P,D,T[ok],G[ok],S[ok]
def split(V,P,D,T,G,S,ang=38):
    # нормали со сглаживанием по углу, вершины делим
    a,b,c=V[T[:,0]],V[T[:,1]],V[T[:,2]]; N=np.cross(b-a,c-a); A=np.linalg.norm(N,axis=1); N/=A[:,None]
    key=np.round(V*2e3).astype(np.int64); _,w=np.unique(key,axis=0,return_inverse=True); w=w.ravel()
    corners=T.ravel(); face=np.repeat(np.arange(len(T)),3); wc=w[corners]; order=np.argsort(wc,kind='stable'); st=np.r_[0,np.flatnonzero(np.diff(wc[order]))+1,len(order)]
    CN=np.zeros((len(corners),3)); ca=math.cos(math.radians(ang)); 
    for i in range(len(st)-1):
        idx=order[st[i]:st[i+1]]; f=face[idx]; n=N[f]; d=(n@n.T)>ca; d&=(G[f][:,None]==G[f][None,:]); same=(S[f][:,None]==1)&(S[f][None,:]==1); d&=same|np.eye(len(f),dtype=bool)|((n@n.T)>.995); CN[idx]=d.astype(float)@(n*A[f][:,None])
    CN/=np.maximum(np.linalg.norm(CN,axis=1),1e-12)[:,None]
    k=np.c_[corners,np.round(CN*200).astype(int),G[face]]; u,first,inv=np.unique(k,axis=0,return_index=True,return_inverse=True); inv=inv.ravel()
    return V[corners[first]],CN[first],P[corners[first]],D[corners[first]],inv.reshape(-1,3)
def unwrap(V,N,T,G,res=1024):
    at=xatlas.Atlas(); solid=G!=GI['g']; T1=T[solid]; u,inv=np.unique(T1,return_inverse=True); inv=inv.reshape(-1,3)
    co=xatlas.ChartOptions(); co.max_iterations=2; co.normal_deviation_weight=1.2; co.roundness_weight=.01; co.straightness_weight=4.; co.normal_seam_weight=2.; co.max_cost=3.5
    po=xatlas.PackOptions(); po.resolution=res; po.padding=3; po.bilinear=True; po.create_image=False; po.bruteForce=False
    at.add_mesh(V[u].astype(np.float32),inv.astype(np.uint32),N[u].astype(np.float32)); at.generate(co,po); vm,ix,uv=at[0]
    uv=np.clip(uv,0,1); src=u[vm]; ng=len(src); Tg=T[~solid]; ug,ig=np.unique(Tg,return_inverse=True); ig=ig.reshape(-1,3)
    src2=np.r_[src,ug]; UV=np.r_[uv,np.zeros((len(ug),2))]; T2=np.r_[ix.astype(int),ig+ng]; G2=np.r_[G[solid],G[~solid]]
    return src2,UV,T2,G2,(at.width,at.height,at.utilization)
@nb.njit(cache=True)
def raster(uv,T,A,res,out,tid):
    for t in range(len(T)):
        i,j,k=T[t]; x0,y0=uv[i,0]*res,uv[i,1]*res; x1,y1=uv[j,0]*res,uv[j,1]*res; x2,y2=uv[k,0]*res,uv[k,1]*res
        d=(x1-x0)*(y2-y0)-(x2-x0)*(y1-y0)
        if abs(d)<1e-12: continue
        a=max(0,int(np.floor(min(x0,x1,x2)-1))); b=min(res-1,int(np.ceil(max(x0,x1,x2)+1))); c=max(0,int(np.floor(min(y0,y1,y2)-1))); e=min(res-1,int(np.ceil(max(y0,y1,y2)+1)))
        for y in range(c,e+1):
            for x in range(a,b+1):
                px,py=x+.5,y+.5; w1=((px-x0)*(y2-y0)-(x2-x0)*(py-y0))/d; w2=((x1-x0)*(py-y0)-(px-x0)*(y1-y0))/d; w0=1-w1-w2; m=min(w0,w1,w2)
                if m<-1e-6:
                    # запас по краям, чтобы не было швов
                    if tid[y,x]>=0 or m<-.9: continue
                    dd=1.2/ max(1e-6,np.sqrt(abs(d)))
                    if m<-dd: continue
                    w0=max(0,w0);w1=max(0,w1);w2=max(0,w2);s=w0+w1+w2;w0/=s;w1/=s;w2/=s; tid[y,x]=-2-t
                else: tid[y,x]=t
                for q in range(A.shape[1]): out[y,x,q]=w0*A[i,q]+w1*A[j,q]+w2*A[k,q]
def maps(V,N,P,UV,T,G,res):
    solid=G!=GI['g']; T1=T[solid].astype(np.int64); P2=P.copy(); out=np.zeros((res,res,9),np.float32); tid=np.full((res,res),-1,np.int64)
    # угол на стыке кольца 2пи->0: сдвигаем в отдельной копии вершин
    A=np.c_[V,N,P2].astype(np.float32); w=(P2[T1][:,:,0]==1).all(1)&(np.ptp(P2[T1][:,:,2],axis=1)>math.pi); bad=np.flatnonzero(w)
    if len(bad):
        ex=T1[bad].ravel(); A2=A[ex].copy(); A2[:,8]=np.where(A2[:,8]<math.pi,A2[:,8]+2*math.pi,A2[:,8]); n=len(A); A=np.r_[A,A2]; UVx=np.r_[UV,UV[ex]]; T1=T1.copy(); T1[bad]=np.arange(n,n+len(ex)).reshape(-1,3)
    else: UVx=UV
    raster(UVx.astype(np.float64),T1,A,res,out,tid); f=np.where(tid>=0,tid,np.where(tid<=-2,-2-tid,-1)); return out,f,np.flatnonzero(solid)
def ao(V,T,pos,nrm,L,rays=72,far=.16,seed=1):
    from embreex import rtcore_scene as rs; from embreex.mesh_construction import TriangleMesh
    sc=rs.EmbreeScene(); TriangleMesh(sc,V[T].astype(np.float32)); n=len(pos); r=np.random.default_rng(seed); far*=L; occ=np.zeros(n)
    u=np.where(np.abs(nrm[:,[2]])<.9,[[0,0,1.]],[[1.,0,0]]); u=np.cross(nrm,u); u/=np.linalg.norm(u,axis=1)[:,None]; v=np.cross(nrm,u)
    O=(pos+nrm*.012).astype(np.float32)
    for k in range(rays):
        s=(k+.5)/rays; ph=k*2.399963+r.random(n)*.9; rr=math.sqrt(s); d=(u*(rr*np.cos(ph))[:,None]+v*(rr*np.sin(ph))[:,None]+nrm*math.sqrt(1-s)).astype(np.float32); q=sc.run(O,d,query='DISTANCE'); occ+=np.where(q<far,(1-np.minimum(q/far,1))**1.5,0)
    return 1-occ/rays
def build(m,res=1024,rays=72):
    V,P,D,T,G,S=flat(m); V,N,P,D,T=split(V,P,D,T,G,S); src,UV,T,G,inf=unwrap(V,N,T,G,res); V,N,P,D=V[src],N[src],P[src],D[src]; L=float(np.ptp(V[:,0])); o,f,solid=maps(V,N,P,UV,T,G,res)
    mk=f>=0; pos=o[mk][:,:3].astype(float); nr=o[mk][:,3:6].astype(float); nr/=np.maximum(np.linalg.norm(nr,axis=1),1e-9)[:,None]; so=G!=GI['g']; A=np.ones((res,res),np.float32); A[mk]=ao(V,T[so],pos,nr,L,rays); g=np.full((res,res),-1,int); g[mk]=G[solid][f[mk]]
    return dict(V=V,N=N,P=P,D=D,UV=UV,T=T,G=G,L=L,map=o,f=f,mk=mk,ao=A,g=g,info=inf,W=m.W,C=m.C,meta=getattr(m,'meta',None),pt=np.where(f>=0,D[T[solid][np.maximum(f,0)][:,:,0]],-1))
def shadow(V,T,n=96):
    # мягкая тень на полу: силуэт сверху, размыт по высоте
    import cv2
    lo,hi=V.min(0),V.max(0); c=(lo+hi)/2; R=max(hi[0]-lo[0],hi[1]-lo[1])*.62; K=8; im=np.zeros((n*K,n*K),np.float32); q=((V[:,:2]-c[:2])/R*.5+.5)*n*K; P=np.round(q[T]).astype(np.int32)
    for t in P: cv2.fillConvexPoly(im,t,1.)
    a=cv2.GaussianBlur(im,(0,0),n*K*.012)*.55+cv2.GaussianBlur(im,(0,0),n*K*.05)*.45; a=cv2.resize(a,(n,n),interpolation=cv2.INTER_AREA); return np.clip(a*255,0,255).astype(np.uint8),[float(c[0]),float(c[1]),float(R)]
def export(B,path,extra):
    # свой формат: заголовок JSON + раздельные массивы с разностями, gzip
    V,N,P,D,UV,T,G=[B[k] for k in('V','N','P','D','UV','T','G')]; mt=np.array([MAT['prsfgkmdhobtxy'[g]] for g in G]); o=np.argsort(mt,kind='stable'); T=T[o]; mt=mt[o]; gm=np.array(list('prsfgkmdhobtxy'))[G[o]]
    # порядок вершин по первому появлению
    u,fi=np.unique(T.ravel(),return_index=True); od=u[np.argsort(fi)]; rm=np.zeros(len(V),int); rm[od]=np.arange(len(od)); T=rm[T]; V,N,P,D,UV=V[od],N[od],P[od],D[od],UV[od]
    lo,hi=V.min(0),V.max(0); s=(hi-lo).max(); q=np.round((V-lo)/s*65535).astype(np.int64); n8=np.clip(np.round(N*127),-127,127).astype(np.int64); uv=np.round(UV*65535).astype(np.int64); pr=np.c_[np.round(np.clip(P[:,1]+4,0,255)*256),np.round(np.clip(P[:,2],0,7.99)*8192)].astype(np.int64)
    gc=np.array([list('prsfgkmdhobtxy').index(x) for x in 'prsfgkmdhobtxy']); 
    dl=lambda a,md: (np.diff(a,axis=0,prepend=np.zeros((1,a.shape[1]),int))%md)
    b=b''
    for a,t,md in((q,'<u2',65536),(uv,'<u2',65536),(pr,'<u2',65536)): 
        d=dl(a,md).astype(t); by=d.T.copy(order='C').tobytes(); ar=np.frombuffer(by,np.uint8).reshape(-1,2); b+=ar[:,0].tobytes()+ar[:,1].tobytes()
    b+=(dl(n8,256)).astype(np.uint8).T.copy(order='C').tobytes(); b+=(D.astype(np.uint8)|(P[:,0].astype(np.uint8)<<5)).tobytes()
    ix=T.ravel(); di=np.diff(ix,prepend=0); z=np.where(di>=0,di*2,-di*2-1).astype(np.int64); z16=(z%65536).astype('<u2'); 
    assert len(V)<32768, len(V)
    ar=np.frombuffer(z16.tobytes(),np.uint8).reshape(-1,2); b+=ar[:,0].tobytes()+ar[:,1].tobytes()
    sh,si=shadow(B['V'],B['T']); b+=np.diff(sh.astype(int),axis=1,prepend=0).astype(np.uint8).tobytes(); extra=dict(extra,sh=[round(q,3) for q in si])
    gr=[]; 
    for k in range(4):
        c=np.flatnonzero(mt==k); 
        if len(c): gr.append([k,int(c[0]*3),int(len(c)*3)])
    h=json.dumps(dict(n=len(V),i=len(ix),lo=[round(float(x),4) for x in lo],s=round(float(s),5),g=gr,**extra),ensure_ascii=False,separators=(',',':')).encode(); raw=struct.pack('<I',len(h))+h+b; open(path,'wb').write(gzip.compress(raw,9)); return len(V),len(T),len(gzip.compress(raw,9))

"""запись движения живого человека (BVH) -> матрицы костей нашего скелета. Ничего не придумываем: углы из записи, длины свои"""
import numpy as np,json
C=np.array([[1,0,0],[0,0,-1],[0,1,0]],float)
def chitat(f):
    L=open(f).read().split("\n"); N=[];O=[];PA=[];CH=[];st=[];i=0
    while "MOTION" not in L[i]:
        w=L[i].split()
        if w and w[0] in("ROOT","JOINT"): N.append(w[1]); PA.append(st[-1] if st else -1); O.append(None); CH.append([]); cur=len(N)-1
        elif w and w[0]=="End": cur=-9
        elif w and w[0]=="{": st.append(cur)
        elif w and w[0]=="}": st.pop()
        elif w and w[0]=="OFFSET" and st[-1]>=0: O[st[-1]]=[float(x) for x in w[1:4]]
        elif w and w[0]=="CHANNELS": CH[st[-1]]=w[2:]
        i+=1
    ft=float(L[i+2].split()[-1]); D=np.array([[float(x) for x in l.split()] for l in L[i+3:] if l.strip()]); return N,np.array(O),PA,CH,D,1/ft
def rot(ax,a):
    c,s=np.cos(a),np.sin(a); z=np.zeros_like(a); o=np.ones_like(a); return np.stack({"X":[o,z,z,z,c,-s,z,s,c],"Y":[c,z,s,z,o,z,-s,z,c],"Z":[c,-s,z,s,c,z,z,z,o]}[ax],-1).reshape(-1,3,3)
def glob(f):
    N,O,PA,CH,D,fps=chitat(f); G={};P={};k=0
    for j,n in enumerate(N):
        R=np.repeat(np.eye(3)[None],len(D),0); T=np.repeat(O[j][None],len(D),0).copy()
        for c in CH[j]:
            if c.endswith("position"): T[:,"XYZ".index(c[0])]+=D[:,k]
            else: R=R@rot(c[0],np.radians(D[:,k]))
            k+=1
        p=PA[j]
        if p<0: G[n],P[n]=R,T
        else: q=N[p]; G[n]=G[q]@R; P[n]=P[q]+np.einsum("tij,tj->ti",G[q],T)
    off={n:O[j] for j,n in enumerate(N)}; return G,P,off,fps
def povorot(a,b):
    a=a/np.linalg.norm(a); b=b/np.linalg.norm(b); v=np.cross(a,b); c=a@b; K=np.array([[0,-v[2],v[1]],[v[2],0,-v[0]],[-v[1],v[0],0]]); return np.eye(3)+K+K@K/(1+c)
SRC=dict(hips="Hips",spine="LowerBack",chest="Spine1",neck="Neck1",head="Head")
for s,S in(("L","Left"),("R","Right")): SRC|={"cl"+s:S+"Shoulder","up"+s:S+"Arm","fo"+s:S+"ForeArm","ha"+s:S+"Hand","th"+s:S+"UpLeg","sh"+s:S+"Leg","ft"+s:S+"Foot","to"+s:S+"ToeBase"}
SLED={"cl":"Arm","up":"ForeArm","fo":"Hand","th":"Leg","sh":"Foot","ft":"ToeBase"}
def sgl(R,sg):
    """сглаживание поворотов гауссом с возвратом в чистый поворот"""
    k=int(3*sg); w=np.exp(-.5*(np.arange(-k,k+1)/sg)**2); w/=w.sum(); Q=np.pad(R,((k,k),)+((0,0),)*(R.ndim-1),"edge"); A=sum(w[i]*Q[i:i+len(R)] for i in range(2*k+1))
    if R.ndim<3: return A
    U,_,Vt=np.linalg.svd(A); d=np.linalg.det(U@Vt); U[:,:,2]*=d[:,None]; return U@Vt
def perenos(f,fps=30,t0=0,t1=None,sg=1.6,kost="kosti.json"):
    """-> список костей, R[t,b,3,3], T[t,b,3]: x' = R x + T для точек тела в покое"""
    K=json.load(open(kost)); G,P,off,f0=glob(f); ix=np.round(np.arange(t0*f0,(t1*f0 if t1 else len(P["Hips"])-1),f0/fps)).astype(int); ix=ix[ix<len(P["Hips"])]
    H={b:np.array(K[b][0]) for b in K}; nat={b:np.array(K[b][1])-H[b] for b in K}; names=list(K); R={}
    for b in names:
        g=sgl(G[SRC[b]],sg)[ix]; g=C@g@C.T; a=np.eye(3); p=b[:-1]
        if p in SLED and p!="cl": a=povorot(nat[b],C@off[{"L":"Left","R":"Right"}[b[-1]]+SLED[p]])
        if p=="ha": a=povorot(nat["fo"+b[-1]],C@off[{"L":"Left","R":"Right"}[b[-1]]+"Hand"])
        if p=="to": a=povorot(nat["ft"+b[-1]]*[1,1,0]+[0,0,-1e-6],C@off[{"L":"Left","R":"Right"}[b[-1]]+"ToeBase"]*[1,1,0]+[0,0,-1e-6])
        if p=="ft": a=povorot(nat[b]*[1,1,0]+[0,0,-1e-6],C@off[{"L":"Left","R":"Right"}[b[-1]]+"ToeBase"]*[1,1,0]+[0,0,-1e-6])
        R[b]=g@a
    nl=lambda s:np.linalg.norm(off[s+"Leg"])+np.linalg.norm(off[s+"Foot"]); k=(np.linalg.norm(nat["thL"])+np.linalg.norm(nat["shL"]))/((nl("Left")+nl("Right"))/2)
    mid=sgl((P["LeftUpLeg"]+P["RightUpLeg"])/2,sg)[ix]@C.T*k; Hm=(H["thL"]+H["thR"])/2; T={}
    for b in names:
        p=K[b][2]; pos=mid-np.einsum("tij,j->ti",R["hips"],Hm-H["hips"]) if p is None else np.einsum("tij,j->ti",R[p],H[b])+T[p]; T[b]=pos-np.einsum("tij,j->ti",R[b],H[b])
    R=np.stack([R[b] for b in names],1); T=np.stack([T[b] for b in names],1); return names,R,T,K,ix/f0
def tochka(R,T,i,x): return np.einsum("tij,j->ti",R[:,i],np.asarray(x,float))+T[:,i]
if __name__=="__main__":
    import sys
    for f in sys.argv[1:]:
        n,R,T,K,t=perenos(f); I=n.index; lo=[]
        for s in "LR":
            k=1 if s=="L" else -1; heel=tochka(R,T,I("ft"+s),[.174*k,.10,0]); ball=tochka(R,T,I("ft"+s),[.186*k,-.049,0]); lo.append((heel,ball))
        z=np.array([[h[:,2],b[:,2]] for h,b in lo]); hp=tochka(R,T,I("hips"),K["hips"][0]); d=np.diff(hp[::10],axis=0)
        print(f,"сек",round(len(t)/30,1),"пол по стопам",np.round(np.percentile(z,[0,2,10,30]),3),"путь",np.round(hp[[0,len(hp)//3,2*len(hp)//3,-1]],2).tolist())
        for s,(h,b) in zip("LR",lo):
            fl=np.percentile(z,3); c=(b[:,2]<fl+.035); v=np.linalg.norm(np.diff(b[:,:2],axis=0),axis=1)*30; print("  ",s,"скольжение носка на полу, см/с",np.round(np.percentile(v[c[1:]],[50,80]),3)*100)

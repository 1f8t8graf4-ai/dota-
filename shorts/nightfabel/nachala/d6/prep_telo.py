"""Тело, кости, веса, одежда и волосы MakeHuman (CC0) → сжатые сетки telo.npz и c_*.npz. Нужен, только если понадобится вещь, которой нет в mesh/.

В папке CHEL должны лежать: src/ — github.com/makehumancommunity/makehuman, A/ — распакованный makehuman_system_assets_cc0.zip с files.makehumancommunity.org.
"""
import json,os,sys,glob,re,numpy as np
D=os.path.join(os.environ["CHEL"],"")
os.chdir(D)
P=D+"src/makehuman/data/"
def obj(f):
    V=[];T=[];F=[];FT=[];G=[];g="";names=[]
    for l in open(f,encoding="utf8",errors="ignore"):
        q=l.split()
        if not q: continue
        if q[0]=="v": V.append([float(x) for x in q[1:4]])
        elif q[0]=="vt": T.append([float(x) for x in q[1:3]])
        elif q[0] in("g","o") and len(q)>1: g=q[1]
        elif q[0]=="f":
            a=[x.split("/") for x in q[1:]]
            v=[int(x[0])-1 for x in a]; t=[int(x[1])-1 if len(x)>1 and x[1] else -1 for x in a]
            if len(v)==3: v.append(v[2]); t.append(t[2])
            if g not in names: names.append(g)
            F.append(v[:4]);FT.append(t[:4]);G.append(names.index(g))
    return np.array(V,"f4"),np.array(T,"f4").reshape(-1,2),np.array(F,"i4"),np.array(FT,"i4"),np.array(G,"i4"),names
V,T,F,FT,G,N=obj(P+"3dobjs/base.obj")
sk=json.load(open(P+"rigs/default.mhskel")); W=json.load(open(P+"rigs/default_weights.mhw"))["weights"]
bones=[]
def walk(b):
    bones.append(b)
    for c in sk["bones"]:
        if sk["bones"][c]["parent"]==b: walk(c)
walk([b for b in sk["bones"] if not sk["bones"][b]["parent"]][0])
par=np.array([bones.index(sk["bones"][b]["parent"]) if sk["bones"][b]["parent"] else -1 for b in bones])
J=lambda k:sk["joints"][k]
m=max(len(J(sk["bones"][b][e])) for b in bones for e in("head","tail"))
jh=np.full((len(bones),2,m),-1)
for i,b in enumerate(bones):
    for e in(0,1):
        q=J(sk["bones"][b][("head","tail")[e]]); jh[i,e,:len(q)]=q
w=np.zeros((len(V),len(bones)),"f4")
for b,L in W.items():
    for i,x in L: w[i,bones.index(b)]+=x
k=np.argsort(-w,1)[:,:4]; q=np.take_along_axis(w,k,1); s=q.sum(1,keepdims=True); q=np.where(s>0,q/np.maximum(s,1e-9),0); q[s[:,0]==0,0]=1
np.savez_compressed("telo.npz",V=V,T=T,F=F,FT=FT,G=G,groups=np.array(N),bones=np.array(bones),par=par,jh=jh,wi=k.astype("i2"),wv=q.astype("f4"))
print("тело",V.shape,F.shape,len(N),"костей",len(bones),"сумма весов<.98:",int((s[:,0]<.98).sum()))
def clo(f):
    sc=np.ones((3,3)); I=[];B=[];O=[];de=[];mode=0
    for l in open(f,encoding="utf8",errors="ignore"):
        q=l.split()
        if not q or q[0].startswith("#"): continue
        if q[0] in("x_scale","y_scale","z_scale"): sc["xyz".index(q[0][0])]=[float(x) for x in q[1:4]]; mode=0; continue
        if q[0]=="verts": mode=1; continue
        if q[0]=="delete_verts": mode=2; continue
        if not re.match(r"^-?\d",q[0]): continue
        if mode==1:
            if len(q)==1: I.append([int(q[0])]*3);B.append([1,0,0]);O.append([0,0,0])
            else: I.append([int(x) for x in q[:3]]);B.append([float(x) for x in q[3:6]]);O.append([float(x) for x in q[6:9]] if len(q)>6 else [0,0,0])
        elif mode==2:
            j=0
            while j<len(q):
                if j+2<len(q) and q[j+1]=="-": de+=list(range(int(q[j]),int(q[j+2])+1)); j+=3
                else: de.append(int(q[j])); j+=1
    return sc,np.array(I,"i4"),np.array(B,"f4"),np.array(O,"f4"),np.array(de,"i4")
out={}
for f in sorted(glob.glob(D+"A/*/*/*.mhclo")):
    n=os.path.basename(f)[:-6]; o=[x for x in open(f,encoding="utf8",errors="ignore") if x.startswith("obj_file")]
    fo=os.path.join(os.path.dirname(f),o[0].split()[1] if o else n+".obj")
    v,t,fa,ft,g,gn=obj(fo); sc,I,B,O,de=clo(f)
    if len(I)!=len(v): print("не сошлось",n,len(I),len(v)); continue
    np.savez_compressed("c_"+n+".npz",v=v,T=t,F=fa,FT=ft,G=g,sc=sc,I=I,B=B,O=O,de=de); out[n]=(len(v),len(de))
print(out)

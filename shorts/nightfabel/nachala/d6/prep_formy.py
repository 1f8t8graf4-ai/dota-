"""Все формы тела и лица MakeHuman (CC0) → один файл targets.npz: имя, номера точек, сдвиги. Папки те же, что в prep_telo.py."""
import os,sys,numpy as np
from multiprocessing import Pool
R=os.path.join(os.environ["CHEL"],"src/makehuman/data/targets/")
def one(f):
    I=[];D=[]
    for l in open(R+f,encoding="utf8",errors="ignore"):
        if l[0] in "#\n": continue
        q=l.split()
        if len(q)==4: I.append(int(q[0])); D.append([float(x) for x in q[1:]])
    return f[:-7],np.array(I,"i4"),np.array(D,"f4").reshape(-1,3)
L=[]
for d,_,F in os.walk(R):
    for f in F:
        if f.endswith(".target"):
            p=os.path.relpath(os.path.join(d,f),R)
            if any(k in p for k in ("african","/asian","genitals","/baby","-baby")): continue
            L.append(p)
print(len(L))
with Pool(4) as P: Q=P.map(one,sorted(L),chunksize=8)
n=[q[0] for q in Q]; o=np.cumsum([0]+[len(q[1]) for q in Q])
np.savez(os.path.join(os.environ["CHEL"],"targets.npz"),names=np.array(n),off=o,idx=np.concatenate([q[1] for q in Q]),d=np.concatenate([q[2] for q in Q]).astype("f4"))
print(len(n),o[-1])

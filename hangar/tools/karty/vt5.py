import pickle,numpy as np
C=pickle.load(open('vid1/Call.pkl','rb'))
T=len(C); J=1.1; K=2.3; S=[]; B=[]
def sc(c): return min(c[2],30)/30*.55+max(0,min(c[3],.5))*3.2
pv=None; hist=[]
for t in range(T):
    L=C[t]; 
    if not L: hist.append(hist[-1] if False else ([],[],[])); continue
    s=np.array([sc(c) for c in L]); XY=np.array([[c[0],c[1]] for c in L],float); b=np.full(len(L),-1)
    if pv is not None:
        tp,xp,sp=pv; dt=t-tp; d=np.hypot(XY[:,None,0]-xp[None,:,0],XY[:,None,1]-xp[None,:,1]); g=sp[None]-np.where(d<=K*dt,.03*d,J); b=g.argmax(1); s=s+g.max(1)
    hist.append((L,s,b)); pv=(t,XY,s)
P=np.full((T,5),np.nan); t=T-1
while t>=0 and not len(hist[t][0]): t-=1
i=int(np.argmax(hist[t][1]))
while t>=0:
    L,s,b=hist[t]; P[t]=[L[i][0],L[i][1],sc(L[i]),L[i][4],L[i][5]]; i=b[i]; t-=1
    while t>=0 and not len(hist[t][0]): t-=1
    if i<0: break
np.save('vid1/path2.npy',P); u=(P[:,:2]+.5-6.56)/17.74
for t in range(56,T,8): print('%d:%.2f,%.2f%s'%(t/2,u[t,0],u[t,1],'' if P[t,2]>.7 else '?'),end='  ')

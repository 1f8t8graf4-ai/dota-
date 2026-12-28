# таблицы формы для раскраски: кольца фюзеляжа и гондолы, линии лонжеронов крыла
from ext import *
def tb(B,a,b,n=720): X=np.arange(a,b+.001,.02); return X,np.stack([B.ring(float(x),0,n) for x in X])
fx,fr=tb(FB,.0,14.08); nx,nr=tb(NB,5.02,11.02); Y=np.arange(0,6.9,.01); f=np.array([[W0.at(y)[0],W0.at(y)[1],FSP(y),RSP(y),SLAT(y),FL(y) if y<4.81 else AI(y)] for y in Y]); Zv=np.arange(.55,3.22,.01); vf=np.array([VF.at(z)[:2] for z in Zv]); hy=np.arange(.12,2.32,.01); hs=np.array([HS.at(y)[:2] for y in hy])
np.savez('out/tab.npz',fx=fx,fr=fr,nx=nx,nr=nr,Y=Y,w=f,Zv=Zv,vf=vf,hy=hy,hs=hs)

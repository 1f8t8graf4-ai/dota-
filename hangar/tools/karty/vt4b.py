import numpy as np,pickle
from scipy import ndimage as N
a=np.load('vid1/mini.npy',mmap_mode='r'); cl=np.load('vid1/clean.npy').astype(np.float32).mean(2); T=len(a)
R=np.array([5,7,9,12,15,19]); A=np.arange(0,360,5)*np.pi/180; OX=np.round(np.outer(np.cos(A),R)).astype(int); OY=np.round(np.outer(np.sin(A),R)).astype(int); W=(4,7,10,13,16)
def win(c,s,n): # сумма n углов, начиная с s=0..71, по кругу
    k=np.concatenate([c,c[:,:n]],1).cumsum(1); k=np.concatenate([np.zeros((len(c),1)),k],1); return k[:,n:n+72]-k[:,:72]
C=[]
for t in range(T):
    f=np.asarray(a[t]).astype(np.float32); g=f.mean(2); mn=f.min(2); r=N.uniform_filter(g,3)/np.maximum(cl,40); w=mn-N.uniform_filter(mn,7); w[f.max(2)-mn>55]=0; w=N.gaussian_filter(w,.7); w[:9]=0; w[127:]=0; w[:,:4]=0; w[:,128:]=0
    ys,xs=np.nonzero((w==N.maximum_filter(w,5))&(w>4)); o=np.argsort(-w[ys,xs])[:30]; ys,xs=ys[o],xs[o]
    if not len(ys): C.append([]); continue
    X=xs[:,None,None]+OX; Y=ys[:,None,None]+OY; ok=(X>=7)&(X<126)&(Y>=8)&(Y<126); v=r[np.clip(Y,0,133),np.clip(X,0,133)]*ok; n=ok.sum(2); p=np.where(n>0,v.sum(2)/np.maximum(n,1),0); gd=(n>0).astype(float); best=np.full(len(ys),-9.); dr=np.zeros(len(ys)); ww=np.zeros(len(ys))
    for wd in W:
        ni=win(gd,0,wd); si=win(p,0,wd); qi=win(p*p,0,wd); L1=np.roll(win(gd,0,8),9,1),np.roll(win(p,0,8),9,1); L2=np.roll(win(gd,0,8),-wd-1,1),np.roll(win(p,0,8),-wd-1,1); no=L1[0]+L2[0]; m=si/np.maximum(ni,1); sd=np.sqrt(np.maximum(0,qi/np.maximum(ni,1)-m*m)); e=np.where((ni>=wd*.6)&(no>=5),m-(L1[1]+L2[1])/np.maximum(no,1)-.5*sd,-9); s=e.argmax(1); b=e.max(1); u=b>best; best=np.where(u,b,best); dr=np.where(u,(s+wd/2)*5,dr); ww=np.where(u,wd*5,ww)
    C.append([(int(x),int(y),float(w[y,x]),float(q),float(d),float(z)) for x,y,q,d,z in zip(xs,ys,best,dr,ww)])
pickle.dump(C,open('vid1/Call.pkl','wb')); print(T,np.mean([len(l) for l in C]))

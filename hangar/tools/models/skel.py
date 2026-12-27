# скелет для рентгена: шпангоуты, стрингеры, нервюры, лонжероны -> отрезки, свой двоичный формат
import sys,os,json,gzip,struct; sys.path.insert(0,'.'); import numpy as np; from kit import M; import types_all
from gen import key,SPEC,OUT,make
os.makedirs(OUT+'/s',exist_ok=True)
def rs(p,d):  # пересчёт ломаной с шагом d
    q=np.r_[0,np.cumsum(np.linalg.norm(np.diff(p,axis=0),axis=1))]; n=max(2,int(q[-1]/d)+1); t=np.linspace(0,q[-1],n); return np.c_[[np.interp(t,q,p[:,i]) for i in range(3)]].T
def build(ty):
    kc=0; n,m,F=make(ty); V=np.concatenate(m.V); L=np.ptp(V[:,0]); P=[];C=[]
    def pl(p,c): 
        for a,b in zip(p[:-1],p[1:]): P.append((a,b)); C.append(c+kc)
    for k,part,g,v,s in m.K:
        kc=0 if k=='l' else (4 if part in(4,5,20,21) else 2)
        if g not in 'prs' or part in(2,8,9,13,14,10,16,17,24): continue
        if k=='l':
            ln=s[-1]-s[0]; w=np.ptp(v[:,:,1],axis=1).max(); 
            if ln<.05*L or w<.10: continue
            st=max(.34,L*.021); xs=np.arange(s[0]+st*.4,s[-1],st); v2=v*1.0; c=v2.mean(1,keepdims=True); v2=c+(v2-c)*.975; seg=v.shape[1]
            for i,x in enumerate(xs):
                j=np.searchsorted(s,x); j=min(max(j,1),len(s)-1); t=(x-s[j-1])/(s[j]-s[j-1]); r=v2[j-1]*(1-t)+v2[j]*t; r=np.r_[r,r[:1]]; pl(r[::2] if seg>24 else r,0 if i%4 else 1)
                if i%4==0: c0=r[:-1].mean(0); r2=c0+(r-c0)*.86; pl(r2[::2] if seg>24 else r2,0)
            for a in range(0,seg,max(2,seg//12)): pl(rs(v2[:,a],st),0)
        else:
            sp=s[-1]-s[0]; kn=v.shape[1]
            if abs(sp)<.02*L: continue
            st=max(.30,L*.018); ys=np.arange(s[0]+st*.5*np.sign(sp),s[-1],st*np.sign(sp)); dn=(kn+2)//2
            def sec(y):
                o=np.argsort(s,kind='stable') if s[-1]<s[0] else np.arange(len(s)); S=s[o]; W=v[o]; j=min(max(np.searchsorted(S,y),1),len(S)-1); d=S[j]-S[j-1]; t=0 if abs(d)<1e-9 else (y-S[j-1])/d; return W[j-1]*(1-t)+W[j]*t
            ix=(kn-np.arange(kn))%kn; sq=lambda r:(r+r[ix])/2+(r-r[ix])/2*.80
            secs=[sq(sec(y)) for y in ys]
            for i,r in enumerate(secs):
                rr=np.r_[r,r[:1]]; pl(rr[::2] if kn>14 else rr,0 if i%3 else 1); up=r[:dn]; lo=np.r_[r[:1],r[dn:][::-1],r[dn-1:dn]]
                for q in range(2,dn-2,2): P.append((up[q],lo[min(q,len(lo)-1)])); C.append(kc)   # раскосы
            if len(secs)>1:
                A=np.array(secs)
                for f_ in(.14,.36,.62,.76):
                    t=(1-np.cos(np.linspace(0,np.pi,dn)))/2; j=int(np.argmin(abs(t-f_))); lo=(kn-j)%kn; pl(A[:,j],1); pl(A[:,lo],1); [ (P.append((A[i,j],A[i,lo])),C.append(1+kc)) for i in range(len(A)) ]
    P=np.array(P); C=np.array(C,np.uint8); 
    if len(P)>15000: keep=np.r_[np.flatnonzero(C&1),np.flatnonzero((C&1)==0)[::2]]; keep.sort(); P=P[keep]; C=C[keep]
    q=P.reshape(-1,3); lo=q.min(0); s=float(np.ptp(q,axis=0).max()); u=np.round((q-lo)/s*65535).astype(np.int64).reshape(-1,6); d=np.diff(u,axis=0,prepend=np.zeros((1,6),int))%65536; by=d.astype('<u2').T.copy(order='C').tobytes(); a=np.frombuffer(by,np.uint8).reshape(-1,2); h=json.dumps(dict(n=len(P),lo=[round(float(x),4) for x in lo],s=round(s,5))).encode(); b=gzip.compress(struct.pack('<I',len(h))+h+a[:,0].tobytes()+a[:,1].tobytes()+C.tobytes(),9); open(f'{OUT}/s/{key(ty)}.bin','wb').write(b); return len(P),len(b)
if __name__=='__main__':
    L=sorted({s['type'] for s in SPEC.values()}) if len(sys.argv)<2 or sys.argv[1]=='*' else sys.argv[1].split(',')
    if len(sys.argv)>3: L=L[int(sys.argv[2])::int(sys.argv[3])]
    t=0
    for ty in L:
        try: r=build(ty); t+=r[1]; print(ty,r) if len(L)<9 else None
        except Exception as e: print('ОШИБКА',ty,repr(e)[:200])
    print('всего',len(L),t)

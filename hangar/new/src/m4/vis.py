# что видно снаружи: лучи наружу от каждой грани
import sys; from chk import *
name=sys.argv[1]; z=L(name); v=z['v']; P=list(z['P']); M=list(z['M']); mat=z['m']; gl=np.isin(mat,[M.index(m) for m in('glass','lens2') if m in M]); X=[v[~gl]]
if name=='ext':
    for q in('eng','cab','sys','fr'): y=L(q); X.append(y['v']); X+= [y['v']-np.array([0,2*.915,0])] if q=='eng' else []
s=scene(np.concatenate(X)); n=np.cross(v[:,1]-v[:,0],v[:,2]-v[:,0]); n/=np.linalg.norm(n,axis=1,keepdims=True)+1e-12
rg=np.random.default_rng(2); see=np.zeros(len(v),bool); W=[(1/3,1/3,1/3),(.7,.15,.15),(.15,.7,.15),(.15,.15,.7)]
for w in W:
    o=(v*np.array(w)[None,:,None]).sum(1)+n*.0012
    for i in range(20):
        k=np.where(~see)[0]
        if not len(k): break
        d=rg.normal(size=(len(k),3)); d/=np.linalg.norm(d,axis=1,keepdims=True); q=np.sum(d*n[k],1); d[q<0]*=-1; ok=np.abs(q)>.06; h=s.run(o[k].astype(np.float32),d.astype(np.float32)); see[k[(h<0)&ok]]=True
see|=gl; np.save(f'out/{name}_vis.npy',see); at=np.zeros(len(v),int)
if name=='ext': B={'center','slat','wing','flap','aileron','flap_drive','pod','brake','stab','elev','pyl1','pyl2','pyl3','pyl4','pyl5','flares','scoop'}; at=np.array([1 if P[p] in B else 0 for p in z['p']])
np.save(f'out/{name}_at.npy',at); print(name,'видно',see.sum(),'из',len(v))

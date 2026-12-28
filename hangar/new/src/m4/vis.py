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
if name=='ext':   # изнанка обшивки: над ней почти во все стороны своя же обшивка
    SK={'nose','fus1','fus2','fus3','nac1','nac2','nac3','belly','center','wing','slat','flap','aileron','fin','fintip','rudder','damper','stab','elev','pod','brake','chute'}; sk=np.array([P[p] in SK for p in z['p']]); s1=scene(v[sk&~gl]); k=np.where(sk&~gl)[0]; o=(v[k].mean(1)+n[k]*.0015).astype(np.float32); hit=np.zeros(len(k)); u=np.cross(n[k],np.where(np.abs(n[k][:,:1])<.8,[[1.,0,0]],[[0,1.,0]])); u/=np.linalg.norm(u,axis=1,keepdims=True); w=np.cross(n[k],u); m=0
    for a in np.arange(0,6.28,.785):
        for r in(.35,.8): d=n[k]*np.sqrt(1-r*r)+u*r*np.cos(a)+w*r*np.sin(a); hit+=s1.run(o,d.astype(np.float32),query='DISTANCE')<3.2; m+=1
    inn=k[hit/m>.80]; print('изнанка',len(inn),'из них считались видимыми',int(see[inn].sum())); see[inn]=False; ou=np.setdiff1d(k,inn); print('лицо, раньше закрытое другими деталями',int((~see[ou]).sum())); see[ou]=True
see|=gl; np.save(f'out/{name}_vis.npy',see); at=np.zeros(len(v),int)
if name=='ext': B={'center','slat','wing','flap','aileron','flap_drive','pod','brake','stab','elev','pyl1','pyl2','pyl3','pyl4','pyl5','flares','scoop'}; at=np.array([1 if P[p] in B else 0 for p in z['p']])
np.save(f'out/{name}_at.npy',at); print(name,'видно',see.sum(),'из',len(v))

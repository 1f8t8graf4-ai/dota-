# что торчит из корпуса: лучи из каждой точки начинки, упираются ли они в обшивку
import numpy as np, time
from embreex import rtcore_scene as rs; from embreex.mesh_construction import TriangleMesh
def scene(*T): s=rs.EmbreeScene(); [TriangleMesh(s,t.astype(np.float32)) for t in T]; return s
def L(n): z=dict(np.load(f'out/{n}.npz',allow_pickle=True)); z['v']=z['v'].reshape(-1,3,3); z['n']=z['n'].reshape(-1,3,3); return z
if __name__=='__main__':
    t=time.time(); e=L('ext'); s=scene(e['v']); D=np.random.default_rng(1).normal(size=(40,3)); D/=np.linalg.norm(D,axis=1,keepdims=True); D=D.astype(np.float32)
    for n in('fr','cab','eng','sys'):
        z=L(n); v=z['v'].reshape(-1,3); q,inv=np.unique(np.round(v,3),axis=0,return_inverse=True); q=q.astype(np.float32); esc=np.zeros(len(q))
        for d in D: h=s.run(q,np.broadcast_to(d,q.shape).copy(),query='INTERSECT'); esc+=(h<0)
        esc/=len(D); E=(esc[inv.ravel()].reshape(-1,3)>.42).any(1); P=z['P']; M=z['M']
        for i,p in enumerate(P):
            k=z['p']==i; b=k&E
            if b.sum()>3: c=z['v'][b].reshape(-1,3); print(n,p,dict(zip(*np.unique(M[z['m'][b]],return_counts=True))) if p in('maingear','wframes','wiring') else '','снаружи',b.sum(),'из',k.sum(),'x',c[:,0].min().round(2),c[:,0].max().round(2),'y',c[:,1].min().round(2),c[:,1].max().round(2),'z',c[:,2].min().round(2),c[:,2].max().round(2),set(M[z['m'][b]]))
    print(round(time.time()-t))

    z=L('fr'); 

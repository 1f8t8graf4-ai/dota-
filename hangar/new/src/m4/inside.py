# что проходит сквозь баки
from chk import *
z=L('sys'); P=list(map(str,z['P'])); D=np.array([[0,0,1],[0,0,-1],[0,1,0],[0,-1,0],[1,0,0],[-1,0,0]],np.float32)
for tk in('tank1','tank2','ctank','wtank'):
    s=scene(z['v'][(z['p']==P.index(tk))])
    for g in('fr','cab','eng','sys','ext'):
        w=L(g); Q=list(map(str,w['P'])); v=w['v'].reshape(-1,3).astype(np.float32); pid=np.repeat(w['p'],3); q,i=np.unique(np.round(v,3),axis=0,return_index=True); b=s; c=np.ones(len(q),bool)
        for d in D:
            k=np.where(c)[0]; 
            if not len(k): break
            c[k]=s.run(q[k].astype(np.float32),np.tile(d,(len(k),1)))>=0
        for p in np.unique(pid[i][c]):
            if g=='sys' and Q[p] in(tk,'pumps','fuel_pipes'): continue
            m=c&(pid[i]==p); n=m.sum()
            if n>6: a=q[m]; print(tk,'<-',g,Q[p],n,'x',a[:,0].min().round(2),a[:,0].max().round(2),'y',a[:,1].min().round(2),a[:,1].max().round(2),'z',a[:,2].min().round(2),a[:,2].max().round(2))

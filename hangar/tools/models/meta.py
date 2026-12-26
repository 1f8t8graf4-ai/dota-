import sys,json; sys.path.insert(0,'.'); import numpy as np; from kit import M; import types_all
from gen import key,SPEC,OUT,make,J
import gear
MAN={'harrier':[['p',7.2,0,.05,.55]],'av8b':[['p',7.2,0,.05,.58]],'a10':[['f',13.3,1.32,1.4,.42]],'b52':[['f',20.4,9.68,-.57,.5],['f',20.4,11.12,-.57,.5],['f',26.1,17.68,-.57,.5],['f',26.1,19.12,-.57,.5]],'tu95':[['t',14.2,6.2,-.04,.6],['t',18.2,12.6,-.23,.6]],'f89':[['j',10.9,.6,-.44,.3]],'a6':[['j',9.0,.78,-.5,.3]],'yak28':[['j',13.9,2.75,-.1,.4]],'yak38':[['j',11.4,.72,-.5,.34]],'xf5u':[['s',1.9,1.3,-.05,.42,14]],'mbr2':[['v',4.6,0,2.35,.36]],'xp55':[['v',6.0,0,-.02,.44]],'narval':[['v',5.4,0,-.05,.5]],'do335':[['v',1.0,0,0,.5],['v',8.2,0,-.1,.42]],'tandem':[['s',.65,0,0,.56,14]],'p59':[]}
R={}
for ty in sorted({s['type'] for s in SPEC.values()}):
    n,m,F=make(ty); V=np.concatenate(m.V); L=float(np.ptp(V[:,0])); S=float(np.ptp(V[:,1])); H=float(np.ptp(V[:,2]))
    A=dict(types_all.A.get(n) or getattr(m,'meta',None) or {}); A={a:[round(float(q),2) for q in b] for a,b in A.items()}
    E=[[e[0]]+[round(float(q),2) for q in e[1:]] for e in (m.E or MAN.get(n,[]))]
    if n in('do335',): E=MAN[n]
    H_=[w for w in m.W if not w[3] and not w[4]]; W=[]
    if H_: W=[[round(float(q),2) for q in r[:4]] for r in max(H_,key=lambda w:sum((b[0]-a[0])*(a[2]+b[2])/2 for a,b in zip(w[2][:-1],w[2][1:])))[2]][::1]
    if len(W)>6: W=[W[0],W[len(W)//3],W[2*len(W)//3],W[-3],W[-1]]
    r2=lambda q:[r2(a) for a in q] if isinstance(q,(list,tuple)) else round(float(q),3) if isinstance(q,(float,np.floating)) else q
    G=gear.make(n,m,V,F,n in J); G={a:r2(b) for a,b in G.items() if a!='p'} if G else 0
    R[key(ty)]=dict(L=round(L,2),S=round(S,2),H=round(H,2),A=A,E=E,F=F,W=W,C=r2(m.CK),Q=r2(m.Q),Y=r2([y for y in m.Y]),P=r2([p[1:] for p in m.PR]),J={str(a):r2(max(b,key=lambda q:sum((q[i]-q[i+3])**2 for i in range(3)))) for a,b in m.HG.items()},G=G,B=gear.brakes(n,F,m))
json.dump(R,open(OUT+'/types.json','w'),ensure_ascii=False,separators=(',',':')); print(len(R),len(json.dumps(R)),[k for k,v in R.items() if not v['E']],[k for k,v in R.items() if not v['F']],[k for k,v in R.items() if not v['A']])

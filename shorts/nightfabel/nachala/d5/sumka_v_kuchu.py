"""Внутренность сумки сеткой для kucha.py: python sumka_v_kuchu.py vnutri.json"""
import json,sys,go,numpy as np
import sumka as B
u,v=np.linspace(0,2*np.pi,73)[:-1],np.linspace(0,1,13)
U,V=np.meshgrid(u,v,indexing="ij")
P=B.wall(U,V,9.0); c=np.stack([np.cos(U)*.0+P[...,0]*0,P[...,1]*0,0*U],-1)
r=np.linalg.norm(P[...,:2],axis=-1,keepdims=True)
Q=P.copy(); Q[...,0]*=0.950; Q[...,1]*=0.915
top=Q[:,-1:].copy(); top[...,2]+=0.80
bot=Q[:,:1].copy(); bot[...,2]=-0.02
Q=np.concatenate([bot,Q,top],1); n,m=Q.shape[:2]
V_=Q.reshape(-1,3).tolist(); F=[[i*m+j,((i+1)%n)*m+j,((i+1)%n)*m+j+1,i*m+j+1] for i in range(n) for j in range(m-1)]
json.dump(dict(v=V_,f=F),open(sys.argv[1],"w")); print(n,m,Q[...,1].min(),Q[...,1].max())

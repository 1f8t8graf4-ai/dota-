"""насколько стопа едет по полу: измеряем нижнюю точку подошвы, пока она на полу; замок стопы правит остаток"""
import numpy as np,mocap,sys
def kontakt(R,T,K,names,k,s,fps=30):
    I=names.index; pt={"heel":[.178*k,.095,.0],"ball":[.186*k,-.049,.0]}; o={}
    for n,x in pt.items(): p=mocap.tochka(R,T,I("ft"+s),x); v=np.r_[0,np.linalg.norm(np.diff(p[:,:2],axis=0),axis=1)*fps]; o[n]=(p,v)
    return o
for f in sys.argv[1:]:
    n,R,T,K,t=mocap.perenos(f); z=[]
    for s,k in(("L",1),("R",-1)):
        o=kontakt(R,T,K,n,k,s); a=np.minimum(o["heel"][0][:,2],o["ball"][0][:,2]); lo=np.percentile(a,4)
        for nm,(p,v) in o.items():
            c=(p[:,2]<lo+.022)&(np.r_[1,np.abs(np.diff(p[:,2]))*30]<.12); g=[]; i=0
            while i<len(c):
                if c[i]:
                    j=i
                    while j<len(c) and c[j]: j+=1
                    if j-i>=5: g.append((i,j,round(float(np.linalg.norm(p[j-1,:2]-p[i,:2])*100),1)))
                    i=j
                i+=1
            print(f,s,nm,"опора (кадры, съехала на см):",g)

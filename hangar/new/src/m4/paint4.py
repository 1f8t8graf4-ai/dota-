# Краска Су-25: место каждой точки листа, камуфляж, линии стыков и винты как расстояния, грязь
import sys,time,json,numpy as np; from numba import njit,prange; from chk import L; from PIL import Image
T=time.time(); say=lambda *a:print(*a,round(time.time()-T,1),flush=True)
@njit(cache=True)
def raster(uv,P,N,pid,S):
    pos=np.zeros((S,S,3),np.float32); nor=np.zeros((S,S,3),np.float32); ids=np.full((S,S),-1,np.int16)
    for t in range(len(uv)):
        a=uv[t]*S-.5; x0=max(0,int(np.floor(a[:,0].min()-1))); x1=min(S-1,int(np.ceil(a[:,0].max()+1))); y0=max(0,int(np.floor(a[:,1].min()-1))); y1=min(S-1,int(np.ceil(a[:,1].max()+1))); d=(a[1,0]-a[0,0])*(a[2,1]-a[0,1])-(a[2,0]-a[0,0])*(a[1,1]-a[0,1])
        if abs(d)<1e-9: continue
        for y in range(y0,y1+1):
            for x in range(x0,x1+1):
                b=((x-a[0,0])*(a[2,1]-a[0,1])-(a[2,0]-a[0,0])*(y-a[0,1]))/d; c=((a[1,0]-a[0,0])*(y-a[0,1])-(x-a[0,0])*(a[1,1]-a[0,1]))/d; e=1-b-c; m=min(b,c,e)
                if m<-.0:   # край: на точку наружу, если место свободно
                    q=.75/max(1e-6,np.sqrt(abs(d))); 
                    if m<-q or ids[y,x]>=0: continue
                    sc=-2
                else: sc=pid[t]
                if sc==-2 and ids[y,x]!=-1: continue
                for k in range(3): pos[y,x,k]=e*P[t,0,k]+b*P[t,1,k]+c*P[t,2,k]; nor[y,x,k]=e*N[t,0,k]+b*N[t,1,k]+c*N[t,2,k]
                ids[y,x]=pid[t] if sc>=0 else pid[t]
    return pos,nor,ids
@njit(cache=True)
def h3(i,j,k):
    n=(i*374761393+j*668265263+k*1274126177)&0xffffffff; n=((n^(n>>13))*1274126177)&0xffffffff; return ((n^(n>>16))&0xffff)/65535.
@njit(cache=True)
def vn(x,y,z):
    i=int(np.floor(x)); j=int(np.floor(y)); k=int(np.floor(z)); u=x-i; v=y-j; w=z-k; u=u*u*(3-2*u); v=v*v*(3-2*v); w=w*w*(3-2*w); r=0.
    for a in range(2):
        for b in range(2):
            for c in range(2): r+=h3(i+a,j+b,k+c)*(u if a else 1-u)*(v if b else 1-v)*(w if c else 1-w)
    return r
@njit(cache=True)
def fb(x,y,z,o):
    s=0.;a=.5;n=0.
    for i in range(o): s+=a*vn(x,y,z); n+=a; a*=.5; x=x*2.03+7.1; y=y*2.03+3.7; z=z*2.03+1.9
    return s/n
@njit(cache=True)
def arc(x,y,z,X,R,cz):
    """доля обхвата от верха по часовой к левому борту и обхват"""
    q=(x-X[0])/.02; i=int(min(max(q,0),len(X)-1)); r=R[i]; n=r.shape[0]; b=1e9; k=0
    for j in range(0,n,6):
        d=(r[j,0]-y)**2+(r[j,1]-z)**2
        if d<b: b=d; k=j
    for j in range(k-6,k+7):
        d=(r[j%n,0]-y)**2+(r[j%n,1]-z)**2
        if d<b: b=d; k=j%n
    p=0.
    for j in range(0,n,8): e=r[(j+8)%n]-r[j]; p+=np.sqrt((e*e).sum())
    return k/n,p,np.sqrt(b)
@njit(cache=True)
def seg(a,b,c0,c1,u,v,pitch):
    """расстояние до отрезка (a,b)-(c0,c1) и до винтов по обе стороны от него"""
    dx=c0-a; dy=c1-b; l=np.sqrt(dx*dx+dy*dy)+1e-9; t=((u-a)*dx+(v-b)*dy)/l; q=((u-a)*dy-(v-b)*dx)/l; tt=min(max(t,0.),l); d=np.sqrt((t-tt)**2+q*q); s=9.
    if pitch>0 and -.01<t<l+.01: k=np.round((t-.5*pitch)/pitch); c=min(max(k*pitch+.5*pitch,.012),l-.012); e=abs(q)-.013; s=np.sqrt((t-c)**2+e*e)
    return d,s
@njit(cache=True)
def rows(q,L0,pitch,off):
    return 0.
@njit(parallel=True,cache=True)
def paint(pos,nor,ids,kind,fx,fr,nx,nr,W,VT,HT,SF,SN,SB,SW,SV,SH,CM):
    H,w0=ids.shape; col=np.zeros((H,w0,3),np.float32); det=np.full((H,w0,3),1.,np.float32); RNG=.016
    for yy in prange(H):
        for xx in range(w0):
            p=ids[yy,xx]
            if p<0: continue
            K=kind[p]; x,y,z=pos[yy,xx]; n=nor[yy,xx]; ln=9.; sc=9.; rv=9.; ay=abs(y); up=1.
            # --- линии
            if K==0 or K==6 or K==7:     # фюзеляж
                u,per,dd=arc(x,y,z,fx,fr,0); s=u*per
                for i in range(len(SF)):
                    q=SF[i]
                    if q[5]==1 and y<0 or q[5]==2 and y>0: continue
                    a=q[1] if q[5]!=0 else q[1]; uu=u if q[5]!=0 else (u if u<.5 else 1-u); d,e=seg(q[0],q[1]*per,q[2],q[3]*per,x,uu*per,q[4]); ln=min(ln,d); sc=min(sc,e)
                g=abs(((x+.02)/.40-np.round((x+.02)/.40))*.40); t=s/.032; e=np.sqrt(g*g+((t-np.round(t))*.032)**2); rv=min(rv,e)
            elif K==1:
                u,per,dd=arc(x,ay,z,nx,nr,0); s=u*per
                for i in range(len(SN)): q=SN[i]; d,e=seg(q[0],q[1]*per,q[2],q[3]*per,x,s,q[4]); ln=min(ln,d); sc=min(sc,e)
                g=abs(((x+.1)/.42-np.round((x+.1)/.42))*.42); t=s/.032; e=np.sqrt(g*g+((t-np.round(t))*.032)**2); rv=min(rv,e)
            elif K==2:                   # крыло
                i=min(max(int(ay*100),0),len(W)-1); X0,ch,f1,f2,sl,hi=W[i]
                for i in range(len(SW)):
                    q=SW[i]
                    if q[6]==1 and n[2]<0 or q[6]==2 and n[2]>0: continue
                    # точки заданы (доля хорды, размах); переводим в метры у текущего размаха
                    j0=min(max(int(q[1]*100),0),len(W)-1); j1=min(max(int(q[3]*100),0),len(W)-1); fa=W[j0,2] if q[0]==-1 else W[j0,3] if q[0]==-2 else q[0]; fc=W[j1,2] if q[2]==-1 else W[j1,3] if q[2]==-2 else q[2]
                    d,e=seg(W[j0,0]+W[j0,1]*fa,q[1],W[j1,0]+W[j1,1]*fc,q[3],x,ay,q[4]); ln=min(ln,d); sc=min(sc,e)
                f=(x-X0)/ch
                for v in range(5):
                    fr0=f1+(f2-f1)*v/4.; g=abs(f-fr0)*ch; t=ay/.034; e=np.sqrt(g*g+((t-np.round(t))*.034)**2); rv=min(rv,e)
                g=abs((ay/.44-np.round(ay/.44))*.44); t=x/.034; e=np.sqrt(g*g+((t-np.round(t))*.034)**2); rv=min(rv,e)
            elif K==3:                   # киль: (x,z)
                for i in range(len(SV)): q=SV[i]; d,e=seg(q[0],q[1],q[2],q[3],x,z,q[4]); ln=min(ln,d); sc=min(sc,e)
                g=abs(((z+.1)/.28-np.round((z+.1)/.28))*.28); t=x/.034; e=np.sqrt(g*g+((t-np.round(t))*.034)**2); rv=min(rv,e)
            elif K==4:
                for i in range(len(SH)): q=SH[i]; d,e=seg(q[0],q[1],q[2],q[3],x,ay,q[4]); ln=min(ln,d); sc=min(sc,e)
                g=abs(((ay+.02)/.32-np.round((ay+.02)/.32))*.32); t=x/.034; e=np.sqrt(g*g+((t-np.round(t))*.034)**2); rv=min(rv,e)
            elif K==5:                   # брюхо: (x,y)
                for i in range(len(SB)): q=SB[i]; d,e=seg(q[0],q[1],q[2],q[3],x,(ay if q[5]==0 else y),q[4]); ln=min(ln,d); sc=min(sc,e)
                g=abs(((x+.1)/.42-np.round((x+.1)/.42))*.42); t=ay/.034; e=np.sqrt(g*g+((t-np.round(t))*.034)**2); rv=min(rv,e)
            # --- камуфляж: пятна по верху, голубой низ с волной
            a=fb(x*.62+3.1,y*.55+(5. if K==3 else 0.),z*.75+1.7,3); b=fb(x*.55+19.,y*.6+7.,z*.7+4.,3); wv=.10*np.sin(x*2.1+.6)+.09*np.sin(x*4.7+y)+.16*(fb(x*1.3,y*1.3,3.3,2)-.5)
            if K==0 or K==6 or K==7: zl=-.16+wv+(.0 if x<4.6 else min(.30,(x-4.6)*.10))+(0. if x<9.5 else (x-9.5)*.055)
            elif K==1: zl=.02+wv
            elif K==5: zl=9.
            elif K==3: zl=-9.
            else: zl=0.
            if K==2 or K==4: lo=1. if n[2]<-.12 else 0. if n[2]>.05 else (.05-n[2])/.17
            elif K==8: lo=1.
            else: q=(zl-z)/.022+.5; lo=min(max(q,0.),1.)
            c=np.zeros(3); e=.020
            t1=min(max((a-.53)/e+.5,0.),1.); t2=min(max((b-.635)/e+.5,0.),1.); t3=min(max((.375-a)/e+.5,0.),1.)
            for k in range(3):
                q=CM[0,k]*(1-t1)+CM[1,k]*t1; q=q*(1-t2)+CM[2,k]*t2; q=q*(1-t3)+CM[3,k]*t3; c[k]=q*(1-lo)+CM[4,k]*lo
            if K==9:
                for k in range(3): c[k]=CM[5,k]
            # --- выцветание, потёки, грязь
            f=fb(x*1.7,y*1.7,z*1.7,4); g=fb(x*9,y*22,z*22,3); m=1.+.30*(f-.5)+.12*(g-.5); st=fb(x*1.6,y*26.,z*26.,3); m*=1.-.16*max(0.,st-.56)*2.2
            dl=min(ln,.05); m*=1.-.10*np.exp(-(dl/.018)**2)
            if K==1 or K==5: q=min(max((x-8.2)/2.8,0.),1.); m*=1.-.30*q*q*(.55+.9*fb(x*1.1,y*7,z*7,3))
            if (K==0 or K==7) and x>9.4 and z<.2: q=min(max((x-9.4)/1.5,0.),1.); m*=1.-.20*q*max(0.,1-(x-10.8)/3.5)*(.4+fb(x*.9,y*6,z*6,3))
            if K==0 and y>.05 and z<-.30 and x<4.2: q=np.exp(-((z+.52)/.16)**2)*min(max((x-.62)/.1,0.),1.)*max(0.,1-(x-.7)/2.3); m*=1.-.45*q*(.55+.9*fb(x*1.5,y*8,z*10,3))
            for k in range(3): col[yy,xx,k]=c[k]*m
            # сколы краски у стыков и передних кромок
            ch=fb(x*34,y*34,z*34,3); le=1. if n[0]<-.72 else 0.; w=max(np.exp(-(dl/.007)**2)*.55,le*.8); q=1. if ch>.90-.20*w else 0.
            det[yy,xx,0]=min(ln/RNG,1.); det[yy,xx,1]=min(min(sc,rv+.0022)/RNG,1.); det[yy,xx,2]=q
    return col,det
def rect(x0,u0,x1,u1,p,side=0,r=0): return [(x0,u0,x1,u0,p,side),(x1,u0,x1,u1,p,side),(x1,u1,x0,u1,p,side),(x0,u1,x0,u0,p,side)]
s2l=lambda h:[((c/255+.055)/1.055)**2.4 if c>10 else c/255/12.92 for c in h]
def lines():
    F=[]; J=.045
    for x in(.80,1.18,2.10,4.56,5.38,6.62,7.97,10.40,11.60,12.75,13.42): F.append((x,0,x,.5,J,0))
    for a,b,u in((.42,2.1,.17),(4.12,9.1,.085),(4.56,9.1,.21),(9.1,14.05,.13),(9.1,14.05,.31),(.80,4.56,.385),(9.1,12.75,.43)): F.append((a,u,b,u,J,0))
    F+=rect(1.24,.19,2.02,.33,.04)+rect(4.16,.10,4.52,.20,.04)+rect(4.62,.03,5.32,.075,.04)+rect(5.6,.03,6.5,.075,.05)+rect(9.2,.15,9.95,.29,.04)+rect(10.5,.15,11.1,.29,.04)+rect(11.7,.17,12.6,.28,.04)+rect(12.85,.16,13.35,.28,.04)+rect(9.3,.34,10.2,.42,.045)+rect(4.16,.24,4.52,.33,.04)
    F+=rect(3.10,.245,3.42,.44,.05,1)+rect(.88,.36,1.72,.455,.05,1)+rect(1.74,.36,2.52,.455,.05,1)+rect(.88,.60,2.0,.545,.05,2)+rect(2.56,.555,3.46,.51,.06,2)+rect(3.48,.60,4.46,.51,.06,2)
    N=[]
    for x in(6.42,7.4,8.4,9.12): N.append((x,0,x,1,.05,0))
    for a,b,u in((6.05,9.96,.16),(6.05,9.96,.35),(5.15,6.02,.25)): N.append((a,u,b,u,.05,0))
    N+=rect(6.6,.20,7.25,.31,.045)+rect(7.55,.20,8.3,.31,.045)+rect(8.5,.19,9.05,.33,.045)+rect(9.2,.19,9.9,.33,.045)+rect(8.5,.37,9.05,.47,.05)+rect(9.2,.37,9.9,.47,.05)+rect(10.2,.15,10.8,.33,.045)
    B=rect(6.0,.015,7.02,.92,.05)+rect(7.05,.10,7.87,.50,.05)+rect(7.05,.53,7.87,.95,.05)+[(5.5,0,5.98,0,.05,0),(7.9,0,9.6,0,.05,0),(8.4,0,8.4,1.0,.05,0),(9.1,0,9.1,.9,.05,0)]
    W=[]; 
    for s in(-1,-2): W+=[(s,.40,s,6.86,.04,0,0)]
    for y in(.55,1.42,2.17,3.04,3.93,4.88,5.55,6.35): W.append((-1,y,-2,y,.04,0,0))
    def wr(a,y0,b,y1,side): return [(a,y0,b,y0,.035,0,side),(b,y0,b,y1,.035,0,side),(b,y1,a,y1,.035,0,side),(a,y1,a,y0,.035,0,side)]
    for y0,y1 in((1.62,2.02),(2.32,2.88),(3.2,3.78),(4.08,4.72),(5.0,5.42)): W+=wr(.30,y0,.42,y1,1)+wr(.30,y0,.52,y1,2)
    for y0,y1 in((1.6,2.0),(2.4,2.9),(3.3,3.8),(4.2,4.7)): W+=wr(.655,y0,.735,y1,1)
    V=[(11.0,.78,11.0,1.05,.04,0),(11.42,.62,12.50,2.60,.04,0),(10.95,.9,12.55,.9,.04,0),(11.25,1.4,12.56,1.4,.04,0),(11.6,1.95,12.58,1.95,.04,0)]+rect(11.75,1.0,12.2,1.3,.04)+rect(11.95,1.5,12.3,1.84,.04)
    Hh=[(12.3,.2,12.95,2.25,.04,0),(12.0,.62,13.1,.62,.04,0),(12.2,1.3,13.12,1.3,.04,0),(12.5,1.9,13.14,1.9,.04,0)]
    f=lambda L,n:np.array([tuple(q)+(0,)*(n-len(q)) for q in L],np.float64); return f(F,6),f(N,6),f(B,6),f(W,7),f(V,6),f(Hh,6)
if __name__=='__main__':
    A=int(sys.argv[1]); S=int(sys.argv[2]); z=L('ext'); P=[str(p) for p in z['P']]; uv=np.load('out/ext_uv.npy'); vis=np.load('out/ext_vis.npy'); at=np.load('out/ext_at.npy'); k=vis&(at==A); t=np.load('out/tab.npz')
    KD=dict(nose=0,fus1=0,fus2=0,fus3=0,chute=6,canopy1=7,canopy2=7,periscope=7,ant=0,pitot=0,gunfair=8,rwr=0,klen_win=0,glass1=0,glass2=0,nac1=1,nac2=1,nac3=1,lip=1,belly=5,center=2,slat=2,wing=2,flap=2,aileron=2,flap_drive=8,pod=2,brake=2,scoop=1,flares=1,fin=3,rudder=3,damper=3,fintip=9,stab=4,elev=4); kind=np.array([KD.get(p,8) for p in P],np.int64)
    pos,nor,ids=raster(uv[k].astype(np.float64),z['v'][k].astype(np.float64),z['n'][k].astype(np.float64),z['p'][k].astype(np.int64),S); nor/=np.linalg.norm(nor,axis=2,keepdims=True)+1e-9; say('точки',round(float((ids>=0).mean()),2))
    CM=np.array([s2l(c) for c in((72,80,54),(80,62,48),(112,99,74),(47,57,42),(134,156,168),(56,76,52))])   # зелёный, коричневый, песочный, тёмно-зелёный, голубой, обтекатель киля
    col,det=paint(pos,nor,ids,kind,t['fx'],t['fr'],t['nx'],t['nr'],t['w'],t['vf'],t['hs'],*lines(),CM); say('краска')
    # заполнить поля вокруг кусков
    import cv2; m=(ids>=0); 
    for _ in range(3):
        w=cv2.blur(m.astype(np.float32),(5,5)); q=(~m)&(w>0); 
        for a in(col,det): b=cv2.blur(a*m[...,None],(5,5)); a[q]=(b/np.maximum(w,1e-6)[...,None])[q]
        m=m|q
    col[~m]=np.array(CM[0]); g=np.where(col<=.0031308,col*12.92,1.055*np.maximum(col,1e-9)**(1/2.4)-.055); rg=np.random.default_rng(1); im=(np.clip(g,0,1)*255+rg.random(g.shape)-.5).round().clip(0,255).astype(np.uint8); Image.fromarray(im).save(f'out/col{A}.png'); D=(np.clip(det,0,1)*255).round().astype(np.uint8); Image.fromarray(D).save(f'out/det{A}.png'); np.save(f'out/ids{A}.npy',ids); say('готово')

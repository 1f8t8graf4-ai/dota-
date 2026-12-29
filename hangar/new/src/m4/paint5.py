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
@njit(cache=True)
def shp(q,u,v):
    """контур фигуры: 0 скруглённый прямоугольник со скосом, 1 отрезок. Возвращает: до контура, до горизонтальных сторон, до вертикальных"""
    if q[3]==1:
        dx=q[6]-q[4]; dy=q[7]-q[5]; l=np.sqrt(dx*dx+dy*dy)+1e-9; w=((u-q[4])*dx+(v-q[5])*dy)/l; e=abs(((u-q[4])*dy-(v-q[5])*dx)/l); o=max(0.,max(-w,w-l)); d=np.sqrt(e*e+o*o); g=d if o<.004 else 9.
        return d,(g if abs(dx)>=abs(dy) else 9.),(g if abs(dx)<abs(dy) else 9.)
    x=u-q[4]-q[9]*(v-q[5]); y=v-q[5]; a=abs(x)-q[6]+q[8]; b=abs(y)-q[7]+q[8]; d=np.sqrt(max(a,0.)**2+max(b,0.)**2)+min(max(a,b),0.)-q[8]; big=min(q[6],q[7])>.055
    return abs(d),(abs(abs(y)-q[7]) if big and a<0 else 9.),(abs(abs(x)-q[6]) if big and b<0 else 9.)
@njit(parallel=True,cache=True)
def paint(pos,nor,ids,kind,fx,fr,nx,nr,W,VT,HT,SF,SN,SB,SW,SV,SH,CM,SP,FR):
    H,w0=ids.shape; col=np.zeros((H,w0,3),np.float32); det=np.full((H,w0,3),1.,np.float32); RNG=.016
    for yy in prange(H):
        for xx in range(w0):
            p=ids[yy,xx]
            if p<0: continue
            K=kind[p]; x,y,z=pos[yy,xx]; n=nor[yy,xx]; ln=9.; sc=9.; rv=9.; gx=9.; gs=9.; ay=abs(y); up=1.; cell=0
            # --- линии
            if K==0 or K==6 or K==7:     # фюзеляж
                u,per,dd=arc(x,y,z,fx,fr,0); s=u*per
                for i in range(len(SF)):
                    q=SF[i]
                    if q[5]==1 and y<0 or q[5]==2 and y>0: continue
                    a=q[1] if q[5]!=0 else q[1]; uu=u if q[5]!=0 else (u if u<.5 else 1-u); d,e=seg(q[0],q[1]*per,q[2],q[3]*per,x,uu*per,q[4]); ln=min(ln,d)
                    if abs(q[2]-q[0])>abs(q[3]-q[1])*per: gx=min(gx,d)
                    else: gs=min(gs,d)
                gs=min(gs,abs(((x+.17)/.36-np.round((x+.17)/.36))*.36)); um=min(u,1-u)*per; gx=min(gx,abs((um/.30-.5-np.round(um/.30-.5))*.30))
                for i in range(len(FR)): cell+=1 if x>FR[i] else 0
                cell=cell*7+int(um/.62)+(50 if y>0 else 0)
            elif K==1:
                u,per,dd=arc(x,ay,z,nx,nr,0); s=u*per
                for i in range(len(SN)): q=SN[i]; d,e=seg(q[0],q[1]*per,q[2],q[3]*per,x,s,q[4]); ln=min(ln,d); gx=min(gx,d) if abs(q[2]-q[0])>abs(q[3]-q[1])*per else gx; gs=min(gs,d) if abs(q[2]-q[0])<=abs(q[3]-q[1])*per else gs
                gs=min(gs,abs(((x+.1)/.35-np.round((x+.1)/.35))*.35)); um=min(u,1-u)*per; gx=min(gx,abs((um/.34-.5-np.round(um/.34-.5))*.34)); cell=200+int((x-5.)/.95)*7+int(um/.7)+(50 if y>0 else 0)
            elif K==2:                   # крыло
                i=min(max(int(ay*100),0),len(W)-1); X0,ch,f1,f2,sl,hi=W[i]
                for i in range(len(SW)):
                    q=SW[i]
                    if q[6]==1 and n[2]<0 or q[6]==2 and n[2]>0: continue
                    # точки заданы (доля хорды, размах); переводим в метры у текущего размаха
                    j0=min(max(int(q[1]*100),0),len(W)-1); j1=min(max(int(q[3]*100),0),len(W)-1); fa=W[j0,2] if q[0]==-1 else W[j0,3] if q[0]==-2 else q[0]; fc=W[j1,2] if q[2]==-1 else W[j1,3] if q[2]==-2 else q[2]
                    d,e=seg(W[j0,0]+W[j0,1]*fa,q[1],W[j1,0]+W[j1,1]*fc,q[3],x,ay,q[4]); ln=min(ln,d); gx=min(gx,d) if q[1]==q[3] else gx; gs=min(gs,d) if q[1]!=q[3] else gs
                f=(x-X0)/ch
                for v in range(5):
                    fr0=f1+(f2-f1)*v/4.; g=abs(f-fr0)*ch; gs=min(gs,g)
                gx=min(gx,abs((ay/.38-np.round(ay/.38))*.38)); cell=400+int(ay/.76)*5+int(f*3.2)+(90 if y>0 else 0)+(200 if n[2]<0 else 0)
            elif K==3:                   # киль: (x,z)
                for i in range(len(SV)): q=SV[i]; d,e=seg(q[0],q[1],q[2],q[3],x,z,q[4]); ln=min(ln,d); gx=min(gx,d) if abs(q[3]-q[1])<.01 else gx; gs=min(gs,d) if abs(q[3]-q[1])>=.01 else gs
                gx=min(gx,abs(((z+.1)/.27-np.round((z+.1)/.27))*.27)); cell=700+int(z/.55)+(20 if y>0 else 0)
            elif K==4:
                for i in range(len(SH)): q=SH[i]; d,e=seg(q[0],q[1],q[2],q[3],x,ay,q[4]); ln=min(ln,d); gx=min(gx,d) if q[1]==q[3] else gx; gs=min(gs,d) if q[1]!=q[3] else gs
                gx=min(gx,abs(((ay+.02)/.30-np.round((ay+.02)/.30))*.30)); cell=800+int(ay/.6)+(20 if y>0 else 0)+(40 if n[2]<0 else 0)
            elif K==5:                   # брюхо: (x,y)
                for i in range(len(SB)): q=SB[i]; d,e=seg(q[0],q[1],q[2],q[3],x,(ay if q[5]==0 else y),q[4]); ln=min(ln,d); gx=min(gx,d) if q[1]==q[3] else gx; gs=min(gs,d) if q[1]!=q[3] else gs
                gs=min(gs,abs(((x+.1)/.40-np.round((x+.1)/.40))*.40)); gx=min(gx,abs(((ay+.1)/.36-np.round((ay+.1)/.36))*.36)); cell=900+int(x/.9)*3+int(ay/.5)
            elif K==10:                  # пилоны: (x,z)
                for X1 in(6.55,7.30,8.05): d=abs(x-X1); ln=min(ln,d); gs=min(gs,d)
                gx=min(gx,abs(z+.30)); cell=950+int(ay)
            # --- лючки, крышки и щели по чертежу
            for i in range(len(SP)):
                q=SP[i]
                if q[0]!=(0. if K==6 or K==7 else float(K)): continue
                if q[1]==0:
                    if abs(n[1])<.45: continue
                    if q[2]==1 and y<0 or q[2]==2 and y>0: continue
                    d,a0,b0=shp(q,x,z)
                else:
                    if q[1]==1 and n[2]<.45 or q[1]==2 and n[2]>-.45: continue
                    d,a0,b0=shp(q,x,ay)
                ln=min(ln,d); gx=min(gx,a0); gs=min(gs,b0)
            # --- камуфляж: пятна по верху, голубой низ с волной
            a=fb(x*.62+3.1,y*.55+(5. if K==3 else 0.),z*.75+1.7,3)+.010*(fb(x*9.,y*9.,z*9.,3)-.5); b=fb(x*.55+19.,y*.6+7.,z*.7+4.,3)+.010*(fb(x*9.+4.,y*9.,z*9.,3)-.5); wv=.10*np.sin(x*2.1+.6)+.09*np.sin(x*4.7+y)+.16*(fb(x*1.3,y*1.3,3.3,2)-.5)
            if K==0 or K==6 or K==7: zl=-.16+wv+(.0 if x<4.6 else min(.30,(x-4.6)*.10))+(0. if x<9.5 else (x-9.5)*.055)
            elif K==1: zl=.02+wv
            elif K==5: zl=9.
            elif K==3: zl=-9.
            else: zl=0.
            if K==2 or K==4: lo=1. if n[2]<-.12 else 0. if n[2]>.05 else (.05-n[2])/.17
            elif K==8 or K==10: lo=1.
            else: q=(zl+.012*(fb(x*8.,y*8.,z*8.,3)-.5)-z)/.013+.5; lo=min(max(q,0.),1.)
            c=np.zeros(3); e=.0042
            t1=min(max((a-.53)/e+.5,0.),1.); t2=min(max((b-.635)/e+.5,0.),1.); t3=min(max((.375-a)/e+.5,0.),1.)
            for k in range(3):
                q=CM[0,k]*(1-t1)+CM[1,k]*t1; q=q*(1-t2)+CM[2,k]*t2; q=q*(1-t3)+CM[3,k]*t3; c[k]=q*(1-lo)+CM[4,k]*lo
            if K==9:
                for k in range(3): c[k]=CM[5,k]
            # --- выцветание, потёки, грязь
            f=fb(x*1.7,y*1.7,z*1.7,4); g=fb(x*9,y*22,z*22,3); m=1.+.30*(f-.5)+.12*(g-.5); st=fb(x*1.6,y*26.,z*26.,3); m*=1.-.17*max(0.,st-.54)*2.2; m*=1.+.13*(h3(cell,3,11)-.5)
            dl=min(ln,.05); m*=1.-.17*np.exp(-(dl/.016)**2)*(.5+fb(x*6.,y*6.,z*6.,2))
            if K==1 or K==5: q=min(max((x-8.2)/2.8,0.),1.); m*=1.-.30*q*q*(.55+.9*fb(x*1.1,y*7,z*7,3))
            if (K==0 or K==7) and x>9.4 and z<.2: q=min(max((x-9.4)/1.5,0.),1.); m*=1.-.20*q*max(0.,1-(x-10.8)/3.5)*(.4+fb(x*.9,y*6,z*6,3))
            if K==0 and y>.05 and z<-.30 and x<4.2: q=np.exp(-((z+.52)/.16)**2)*min(max((x-.62)/.1,0.),1.)*max(0.,1-(x-.7)/2.3); m*=1.-.45*q*(.55+.9*fb(x*1.5,y*8,z*10,3))
            if K==0 and n[2]<.6 and abs(n[1])>.4: q=max(0.,fb(x*30.,3.,z*1.3,3)-.60); m*=1.-.75*q   # потёки сверху вниз
            wt=0.
            if (K==2 and n[2]>.4 and ay<2.3 and x<8.6) or (K==1 and n[2]>.45): wt=max(0.,fb(x*26.,y*11.,2.,4)-.52)*1.25*max(0.,fb(x*2.1,y*2.1,9.,2)-.30)*1.5*(1. if K==2 else .7)   # по корню крыла и гондоле ходят
            if n[0]<-.55 and (K==2 or K==4 or K==3): wt=max(wt,.35*fb(x*20.,y*20.,z*20.,3))
            gr=(c[0]+c[1]+c[2])/3.
            for k in range(3): cc=c[k]*m; col[yy,xx,k]=cc*(1-wt)+(gr*.75+.085)*wt
            det[yy,xx,0]=min(ln/RNG,1.); det[yy,xx,1]=min(gx/(2*RNG),1.); det[yy,xx,2]=min(gs/(2*RNG),1.)
    return col,det
def rect(x0,u0,x1,u1,p,side=0,r=0): return [(x0,u0,x1,u0,p,side),(x1,u0,x1,u1,p,side),(x1,u1,x0,u1,p,side),(x0,u1,x0,u0,p,side)]
s2l=lambda h:[((c/255+.055)/1.055)**2.4 if c>10 else c/255/12.92 for c in h]
def lines():
    F=[]; J=.045
    # полные кольца по чертежу и стыкам модели, продольные стыки
    for x in(.35,2.175,4.56,8.07,9.20,12.67,13.30): F.append((x,0,x,.5,J,0))
    for a,b,u in((4.56,9.1,.085),(4.12,9.1,.20),(9.1,14.05,.13),(9.1,14.05,.31)): F.append((a,u,b,u,J,0))
    N=[]
    for x in(6.04,7.2,8.54,10.15): N.append((x,0,x,1,.05,0))
    for a,b,u in((6.05,9.96,.16),(6.05,9.96,.35),(5.15,6.02,.25)): N.append((a,u,b,u,.05,0))
    B=rect(6.0,.015,7.02,.92,.05)+rect(7.05,.10,7.87,.50,.05)+rect(7.05,.53,7.87,.95,.05)+[(5.5,0,5.98,0,.05,0),(7.9,0,9.6,0,.05,0),(8.4,0,8.4,1.0,.05,0),(9.1,0,9.1,.9,.05,0)]
    W=[]; 
    for s in(-1,-2): W+=[(s,.40,s,6.86,.04,0,0)]
    for y in(.55,1.42,2.17,3.04,3.93,4.88,5.55,6.35): W.append((-1,y,-2,y,.04,0,0))
    def wr(a,y0,b,y1,side): return [(a,y0,b,y0,.035,0,side),(b,y0,b,y1,.035,0,side),(b,y1,a,y1,.035,0,side),(a,y1,a,y0,.035,0,side)]
    for y0,y1 in((1.62,2.02),(2.32,2.88),(3.2,3.78),(4.08,4.72),(5.0,5.42)): W+=wr(.30,y0,.52,y1,2)
    V=[(11.0,.78,11.0,1.05,.04,0),(11.42,.62,12.50,2.60,.04,0),(10.95,.9,12.55,.9,.04,0),(11.25,1.4,12.56,1.4,.04,0),(11.6,1.95,12.58,1.95,.04,0)]
    Hh=[(12.3,.2,12.95,2.25,.04,0),(12.0,.62,13.1,.62,.04,0),(12.2,1.3,13.12,1.3,.04,0),(12.5,1.9,13.14,1.9,.04,0)]
    f=lambda L,n:np.array([tuple(q)+(0,)*(n-len(q)) for q in L],np.float64); return f(F,6),f(N,6),f(B,6),f(W,7),f(V,6),f(Hh,6)
KD=dict(nose=0,fus1=0,fus2=0,fus3=0,chute=6,canopy1=7,canopy2=7,periscope=7,ant=0,pitot=0,gunfair=8,rwr=0,klen_win=0,glass1=0,glass2=0,nac1=1,nac2=1,nac3=1,lip=1,belly=5,center=2,slat=2,wing=2,flap=2,aileron=2,flap_drive=8,pod=2,brake=2,pyl1=10,pyl2=10,pyl3=10,pyl4=10,pyl5=10,scoop=1,flares=1,fin=3,rudder=3,damper=3,fintip=9,stab=4,elev=4)
def shapes():
    """лючки по чертежу airwar: K, плоскость (0 бок x,z; 1 верх x,|y|; 2 низ), борт (0 оба, 1 левый, 2 правый), вид, координаты, радиус, скос"""
    S=[]; bx=lambda K,pl,sd,x0,z0,x1,z1,r=.03,k=0: S.append((K,pl,sd,0,(x0+x1)/2,(z0+z1)/2,abs(x1-x0)/2,abs(z1-z0)/2,r,k)); cr=lambda K,pl,sd,x,z,R: S.append((K,pl,sd,0,x,z,R,R,R-1e-4,0)); sg=lambda K,pl,sd,a,b,c,d: S.append((K,pl,sd,1,a,b,c,d,0,0))
    # нос
    bx(0,0,0,.435,-.34,.65,-.18,.035); bx(0,0,0,.755,-.44,1.50,.05,.05); bx(0,0,0,1.52,-.44,2.165,.09,.04); sg(0,0,0,.35,-.46,3.455,-.47); sg(0,0,0,2.175,-.234,3.72,-.234); sg(0,0,0,3.455,-.30,4.97,-.30); sg(0,0,0,3.455,-.24,3.455,-.76)
    bx(0,0,0,2.19,-.68,2.83,-.485,.012); bx(0,0,0,3.12,-.68,3.445,-.485,.012); cr(0,0,0,2.255,-.345,.030)
    # за кабиной: ступенька, крышки, колпачки
    bx(0,0,0,3.40,.008,3.667,.157,.03); cr(0,0,0,3.72,.25,.022); sg(0,0,0,4.05,.90,3.71,-.234); bx(0,0,0,4.10,.20,4.55,.455,.05,.04); bx(0,0,0,4.075,-.226,4.33,.157,.03,.30); bx(0,0,0,4.13,-.055,4.26,.005,.012,.30); bx(0,0,0,3.83,-.217,3.955,-.047,.025,.30)
    cr(0,0,0,4.435,-.557,.078); cr(0,0,0,4.435,-.557,.020); cr(0,0,0,4.17,.75,.022); cr(0,0,0,5.19,.787,.022); sg(0,0,0,4.0,.69,5.85,.73); sg(0,0,0,5.85,.50,5.85,.93)
    for x in(3.99,4.62): cr(0,0,0,x,.03,.013); cr(0,0,0,x,-.12,.013)
    # хвост
    bx(0,0,0,9.22,.53,9.56,.72,.035); bx(0,0,0,10.85,.35,11.11,.52,.035); bx(0,0,0,12.18,-.025,12.49,.145,.035); bx(0,0,0,12.93,.038,13.22,.187,.045); cr(0,0,0,13.01,.112,.016); cr(0,0,0,13.14,.112,.016); bx(0,0,0,10.35,-.06,10.62,.10,.03); bx(0,0,0,11.45,.02,11.75,.18,.03)
    for x,z in((13.985,.54),(14.06,.54),(14.09,.475)): cr(0,0,0,x,z,.016)
    # мотогондола: бок
    sg(1,0,0,5.05,-.217,6.04,-.217); sg(1,0,0,5.1,.24,6.0,.24); bx(1,0,0,5.21,-.55,5.42,-.43,.025); cr(1,0,0,5.36,-.475,.014); bx(1,0,0,5.46,-.715,5.64,-.387,.075); cr(1,0,0,5.55,-.50,.060); cr(1,0,0,5.55,-.665,.032); bx(1,0,0,5.685,-.67,5.99,-.425,.03); bx(1,0,0,6.74,-.49,7.01,-.32,.05); cr(1,0,0,6.81,-.41,.018); cr(1,0,0,6.94,-.41,.018); sg(1,0,0,6.04,-.557,7.45,-.557)
    sg(1,0,0,7.73,-.36,8.54,-.36); sg(1,0,0,7.73,-.36,7.73,-.55); sg(1,0,0,7.99,-.58,7.99,-.92); sg(1,0,0,8.54,-.63,10.13,-.40); sg(1,0,0,9.25,-.53,9.25,-.95); sg(1,0,0,10.13,-.32,11.15,-.395)
    for x,z in((8.71,-.66),(9.09,-.60),(9.41,-.553),(9.915,-.48)): bx(1,0,0,x-.075,z-.032,x+.075,z+.032,.028,0); cr(1,0,0,x-.03,z,.010); cr(1,0,0,x+.03,z,.010)
    bx(1,0,0,8.75,-.43,9.0,-.29,.03)
    for x,z in((9.33,-.225),(9.10,-.225),(9.94,-.132)): cr(1,0,0,x,z,.078); cr(1,0,0,x,z,.016)
    bx(1,0,0,9.50,-.27,9.62,-.21,.025); cr(1,0,0,9.32,-.44,.026)
    # мотогондола: верх (x, |y|)
    cr(1,1,0,6.45,.83,.085); bx(1,1,0,7.21,.60,7.42,.98,.10); cr(1,1,0,7.31,.86,.045); bx(1,1,0,8.05,1.10,8.33,1.26,.03); bx(1,1,0,8.25,.90,8.47,1.20,.03); cr(1,1,0,9.25,.75,.07); cr(1,1,0,9.0,.62,.05); cr(1,1,0,8.75,.62,.05); cr(1,1,0,9.8,.75,.07); bx(1,1,0,5.3,.78,5.7,1.16,.04)
    # крыло сверху: горловины и крышки баков
    for x,y,a,b in((7.56,2.09,.105,.34),(7.80,3.27,.105,.34),(8.03,4.36,.105,.34),(8.16,5.43,.055,.12),(8.44,5.90,.065,.15),(8.57,6.45,.060,.13)): S.append((2,1,0,0,x,y,a,b,a-1e-3,.21)); cr(2,1,0,x,y,.022)
    for x,y in((7.16,2.11),(7.36,2.97),(7.59,3.85),(7.97,4.79),(8.02,2.10),(8.18,3.27),(8.36,4.36)): cr(2,1,0,x,y,.070); cr(2,1,0,x,y,.016)
    bx(2,1,0,8.55,4.55,8.67,4.72,.025)
    # крыло снизу: крышки узлов
    for x,y in((7.5,1.8),(7.7,2.6),(7.9,3.5),(8.1,4.4),(8.2,5.2),(8.7,2.6),(8.75,3.5),(8.8,4.4)): cr(2,2,0,x,y,.060); cr(2,2,0,x,y,.014)
    # киль
    bx(3,0,0,12.17,2.40,12.31,2.57,.03); bx(3,0,0,12.27,1.01,12.49,1.18,.03); bx(3,0,0,11.12,.81,11.44,.99,.04); bx(3,0,0,11.54,.783,11.68,.996,.05); cr(3,0,0,12.40,1.42,.020); bx(3,0,0,12.72,1.70,12.82,1.86,.03); bx(3,0,0,12.70,.93,12.81,1.24,.03)
    # стабилизатор
    for pl in(1,2): bx(4,pl,0,12.55,.75,12.78,.90,.03); bx(4,pl,0,12.75,1.45,12.92,1.58,.03); cr(4,pl,0,12.5,1.15,.045)
    return np.array(S,np.float64)
if __name__=='__main__':
    A=int(sys.argv[1]); S=int(sys.argv[2]); z=L('ext'); P=[str(p) for p in z['P']]; uv=np.load('out/ext_uv.npy'); vis=np.load('out/ext_vis.npy'); at=np.load('out/ext_at.npy'); k=vis&(at==A); t=np.load('out/tab.npz')
    kind=np.array([KD.get(p,8) for p in P],np.int64)
    pos,nor,ids=raster(uv[k].astype(np.float64),z['v'][k].astype(np.float64),z['n'][k].astype(np.float64),z['p'][k].astype(np.int64),S); nor/=np.linalg.norm(nor,axis=2,keepdims=True)+1e-9; say('точки',round(float((ids>=0).mean()),2))
    CM=np.array([s2l(c) for c in((72,80,54),(80,62,48),(112,99,74),(47,57,42),(134,156,168),(56,76,52))])   # зелёный, коричневый, песочный, тёмно-зелёный, голубой, обтекатель киля
    col,det=paint(pos,nor,ids,kind,t['fx'],t['fr'],t['nx'],t['nr'],t['w'],t['vf'],t['hs'],*lines(),CM,shapes(),np.array([.35,1.2,2.175,3.1,4.05,4.56,5.4,6.2,7.1,8.07,9.2,10.3,11.4,12.67,13.3,14.1])); say('краска')
    # заполнить поля вокруг кусков
    import cv2; m=(ids>=0); 
    for _ in range(3):
        w=cv2.blur(m.astype(np.float32),(5,5)); q=(~m)&(w>0); 
        for a in(col,det): b=cv2.blur(a*m[...,None],(5,5)); a[q]=(b/np.maximum(w,1e-6)[...,None])[q]
        m=m|q
    col[~m]=np.array(CM[0]); g=np.where(col<=.0031308,col*12.92,1.055*np.maximum(col,1e-9)**(1/2.4)-.055); rg=np.random.default_rng(1); im=(np.clip(g,0,1)*255+rg.random(g.shape)-.5).round().clip(0,255).astype(np.uint8); Image.fromarray(im).save(f'out/col{A}.png'); D=(np.clip(det,0,1)*255).round().astype(np.uint8); Image.fromarray(D).save(f'out/det{A}.png'); np.save(f'out/ids{A}.npy',ids); say('готово')

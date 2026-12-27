# Конструктор самолётов: сечения -> сетка. Оси: x назад (нос 0), y вправо, z вверх, метры.
import numpy as np, math
def pt(n):
    def d(f):
        def w(m,*a,**k):
            o=m.part; m.part=n if not o else o; r=f(m,*a,**k); m.part=o; return r
        return w
    return d
def pchip(x,y,q):
    x=np.asarray(x,float); y=np.asarray(y,float); q=np.asarray(q,float); n=len(x)
    if n==2: return np.interp(q,x,y)
    h=np.diff(x); d=np.diff(y)/h; m=np.zeros(n)
    for i in range(1,n-1):
        if d[i-1]*d[i]>0: w1=2*h[i]+h[i-1]; w2=h[i]+2*h[i-1]; m[i]=(w1+w2)/(w1/d[i-1]+w2/d[i])
    m[0]=((2*h[0]+h[1])*d[0]-h[0]*d[1])/(h[0]+h[1]); m[-1]=((2*h[-1]+h[-2])*d[-1]-h[-1]*d[-2])/(h[-1]+h[-2])
    for e,k in((0,0),(-1,-1)):
        if np.sign(m[e])!=np.sign(d[k]): m[e]=0
        elif abs(m[e])>3*abs(d[k]): m[e]=3*d[k]
    i=np.clip(np.searchsorted(x,q,side='right')-1,0,n-2); t=np.clip((q-x[i])/h[i],0,1); hh=h[i]
    return (1+2*t)*(1-t)**2*y[i]+t*(1-t)**2*hh*m[i]+t*t*(3-2*t)*y[i+1]+t*t*(t-1)*hh*m[i+1]
class M:
    def __init__(s): s.V=[];s.F=[];s.G=[];s.n=0;s.A={};s.S=[];s.P=[];s.D=[];s.part=0;s.W=[];s.C=[];s.K=[];s.E=[];s.km={};s.Q=[];s.CK=[];s.Y=[];s.PR=[];s.AB=0;s.roles=None;s.wi=0;s.HG={};s.env=None;s.slide=0
    def add(s,v,f,g,smooth=1,out=None,par=None,part=None):
        v=np.asarray(v,float).reshape(-1,3)
        if out is not None and f:
            T=[(q[0],q[i],q[i+1]) for q in f for i in range(1,len(q)-1)]; T=np.array(T); a,b,c=v[T[:,0]],v[T[:,1]],v[T[:,2]]; N=np.cross(b-a,c-a)
            sg=(N*((a+b+c)/3-v[np.unique(T)].mean(0))).sum()*out if np.isscalar(out) else (N@np.array(out,float)).sum()
            if sg<0: f=[q[::-1] for q in f]
        s.V.append(v); s.P.append(np.zeros((len(v),3)) if par is None else np.asarray(par,float).reshape(-1,3)); s.D.append(np.full(len(v),s.part if part is None else part,int))
        for q in f: s.F.append([int(i)+s.n for i in q]); s.G.append(g); s.S.append(smooth)
        s.n+=len(v)
    def mirror(s,start,g0):
        k0=s.km.get((start,g0))
        if k0 is not None: s.K+=[(a,b,c,d*np.array([1,-1,1]),e) for a,b,c,d,e in s.K[k0:]]
        V=np.concatenate(s.V); v=V[start:].copy(); v[:,1]*=-1; F=[f for f in s.F[g0:]]; G=s.G[g0:]; S=s.S[g0:]; off=s.n-start
        s.P.append(np.concatenate(s.P)[start:].copy()); s.D.append(np.concatenate(s.D)[start:].copy()); s.V.append(v); s.F+= [[i+off for i in f][::-1] for f in F]; s.G+=G; s.S+=S; s.n+=len(v)
    def n_seat(s,a,b): return s.env is None or any(a-.05<q<b+.05 for q in s.env.get('Q',[]))
    def mark(s):
        s.km[(s.n,len(s.F))]=len(s.K); return s.n,len(s.F)
def ring(hw,zt,zb,n,seg,zm=None,nb=None,yc=0,flat=0):
    a=np.linspace(0,2*math.pi,seg,endpoint=False)+math.pi/2; c,sn=np.cos(a),np.sin(a); zc=(zt+zb)/2 if zm is None else zm; nb=nb or n
    N=np.where(sn>=0,n,nb); y=hw*np.sign(c)*np.abs(c)**(2/N); z=np.where(sn>=0,zc+(zt-zc)*np.abs(sn)**(2/N),zc-(zc-zb)*np.abs(sn)**(2/N)); return y+yc,z
def loft(m,st,g='p',seg=36,ns=44,cap0=1,cap1=1,yc=None,rake=0,smooth=1,xs=None,skip=None):
    # st: (x,hw,zt,zb,n?,zm?,nb?,yc?)
    st=[list(q)+[None]*(8-len(q)) for q in st]; X=[q[0] for q in st]
    if xs is None:
        base=np.linspace(X[0],X[-1],ns); L=X[-1]-X[0]; xs=np.unique(np.round(np.concatenate([base,np.array(X),X[0]+L*np.array([.002,.006,.014,.028]) if st[0][1]<.12 else []]),4))
        k=[xs[0]]
        for q in xs[1:]:
            if q-k[-1]>L*.0018: k.append(q)
        xs=np.array(k)
    def P(i,dflt=None):
        v=[(q[i] if q[i] is not None else dflt) for q in st]; return pchip(X,v,xs)
    hw,zt,zb,n=P(1),P(2),P(3),P(4,2.0); zm=pchip(X,[(q[5] if q[5] is not None else (q[2]+q[3])/2) for q in st],xs); nb=pchip(X,[(q[6] or q[4] or 2.0) for q in st],xs); ycc=P(7,0.0)
    v=[]; 
    for i,x in enumerate(xs):
        y,z=ring(max(hw[i],.001),zt[i],zb[i],n[i],seg,zm[i],nb[i],ycc[i]); v.append(np.c_[np.full(seg,x)+rake*(z-zb[i]),y,z])
    m.K.append(('l',m.part,g,np.array(v),np.array(xs)))
    f=[]
    for i in range(len(xs)-1):
        for j in range(seg):
            a,b=i*seg+j,i*seg+(j+1)%seg; q=[a,b,b+seg,a+seg]
            if skip and skip(np.mean([v[i][j],v[i][(j+1)%seg],v[i+1][j],v[i+1][(j+1)%seg]],0)): continue
            f.append(q[::-1])
    an=np.arange(seg)/seg*2*math.pi; m.add(np.concatenate(v),f,g,smooth,1,np.concatenate([np.c_[np.full(seg,1.),np.full(seg,x),an] for x in xs]))
    for c,i,o in((cap0,0,0),(cap1,len(xs)-1,1)):
        if c:
            r=v[i]; ce=r.mean(0); gg=c if isinstance(c,str) else g; m.add(np.r_[r,[ce]],[([j,(j+1)%seg,seg] if o==0 else [(j+1)%seg,j,seg]) for j in range(seg)],gg,0,(2*o-1,0,0))
    return xs,hw,zt,zb
def at(st,x,i):
    st=[list(q) for q in st]; return float(np.interp(x,[q[0] for q in st],[q[i] for q in st]))
def foil(n=13,sharp=0):
    t=(1-np.cos(np.linspace(0,math.pi,n)))/2; y=5*(.2969*np.sqrt(t)-.1260*t-.3516*t**2+.2843*t**3-.1036*t**4) if not sharp else .5*np.where(t<.45,np.sin(t/.45*math.pi/2),np.cos((t-.45)/.55*math.pi/2)**.8)
    return t,np.maximum(y,0)
PID=dict(flap=18,ail=19,elev=20,rud=21,hood=24)
def wing(m,st,tc=.07,g='p',n=13,sharp=0,vert=0,yc=0,cant=0,mir=1,tip=1,ns=5,camber=0):
    # st: (span,xle,chord,z,tc?) вертикально: span=z, z=y. Рули и закрылки вырезаются настоящими кусками (роль узнаём первым проходом)
    a0=m.mark(); t,h=foil(n,sharp); role=None
    if not m.part and m.roles is not None: role=m.roles[m.wi] if m.wi<len(m.roles) else None
    if not m.part:
        m.wi+=1
        if hasattr(m,'W0'): m.W0.append((0,0,st,vert,0,yc))
    part=m.part or (role[0] if role else (4 if vert else 3)); TC=lambda a:(a[4] if len(a)>4 else tc)
    Y=[a[0] for a in st]; at_=lambda y:[float(np.interp(y,Y,[a[i] for a in st])) if Y[-1]>=Y[0] else float(np.interp(-y,[-q for q in Y],[a[i] for a in st])) for i in(1,2,3)]+[float(np.interp(y,Y,[TC(a) for a in st])) if Y[-1]>=Y[0] else TC(st[0])]
    cuts=role[1](st,at_) if role and role[1] else []      # [(имя, y0, y1, хорда руля(y))]
    ys=[]
    for a,b in zip(st[:-1],st[1:]):
        k=max(1,int(round(ns*(b[0]-a[0])/max(1e-6,(st[-1][0]-st[0][0]))))+1)
        for i in range(k): ys.append(a[0]+(b[0]-a[0])*i/k)
    ys.append(st[-1][0]); S=[]
    ev=[(y,None) for y in ys]
    for nm,y0,y1,cf in cuts: ev=[e for e in ev if abs(e[0]-y0)>.04 and abs(e[0]-y1)>.04]+[(y0,'a'),(y1,'b')]
    ev.sort(key=lambda e:e[0] if Y[-1]>=Y[0] else -e[0])
    hin=lambda y,e=0: next((1-cf(y)/max(.05,at_(y)[1]) for nm,y0,y1,cf in cuts if y0-1e-6<=y<=y1+1e-6),None)
    for y,e in ev:
        q=[y]+at_(y); hh=hin(y)
        if e=='a': S+= [q+[None],q+[hh]]
        elif e=='b': S+= [q+[hh],q+[None]]
        else: S.append(q+[hh if hh is not None and any(y0<y<y1 for _,y0,y1,_ in cuts) else None])
    if tip:
        q=S[-1]; c=q[2]; th=q[4]*c; dy=min(.5*th+.01,.08*c+.01)
        S.append([q[0]+dy*.7,q[1]+c*.02,c*.95,q[3],q[4]*.75,None]); S.append([q[0]+dy,q[1]+c*.06,c*.86,q[3],q[4]*.12,None])
    v=[]; idx=np.r_[np.arange(n),np.arange(n-2,0,-1)]; sgn=np.r_[np.ones(n),-np.ones(n-2)]; z0c=st[0][0]
    def pos(s_,xx,zz):
        if vert:
            y=yc+zz; zc=np.full(len(xx),s_)
            if cant: r=math.radians(cant); dy=(zc-z0c)*math.sin(r); zc=z0c+(zc-z0c)*math.cos(r); y=y+dy
            return np.c_[xx,y,zc]
        return np.c_[xx,np.full(len(xx),s_)+yc,zz]
    TT=[]
    for s_,xl,c,z,th,hc in S:
        tt=t[idx].copy(); zz=h[idx].copy()
        if hc is not None:
            w=tt>hc; yh=np.interp(hc,t,h); zz=np.where(w,yh*np.clip((1-tt)/(1-hc),0,1),zz); tt=np.where(w,hc,tt)
        TT.append(tt); v.append(pos(s_,xl+tt*c,z+sgn*zz*th*c+camber*c*(4*tt*(1-tt))))
    m.K.append(('w',part,g,np.array(v),np.array([q[0] for q in S]))); k=len(idx); f=[]; pr=np.concatenate([np.c_[np.full(k,3. if vert else 2.),np.full(k,q[0]),tt+(sgn<0)*2.] for q,tt in zip(S,TT)]); m.W.append((m.n,k*len(S),st,vert,m.part))
    for i in range(len(S)-1):
        for j in range(k):
            a,b=i*k+j,i*k+(j+1)%k; q=[a,b,b+k,a+k]; f.append(q if vert else q[::-1])
    m.add(np.concatenate(v),f,g,1,1,pr,part=part); r=v[-1]; sg=1 if st[-1][0]>=st[0][0] else -1; m.add(np.r_[r,[r.mean(0)]],[[j,(j+1)%k,k] for j in range(k)],g,0,(0,0,sg) if vert else (0,sg,0),part=part)
    # сами рули: свой профиль с круглым носком, зазор 14 мм
    qq=np.array([0,.025,.08,.2,.45,.75,1.]); nq=len(qq); ix=np.r_[np.arange(nq),np.arange(nq-2,0,-1)]; sq=np.r_[np.ones(nq),-np.ones(nq-2)]
    for nm,y0,y1,cf in cuts:
        gp=.016; a,b=y0+gp*np.sign(y1-y0),y1-gp*np.sign(y1-y0); yy=[a]+[y for y in ys if a+.05<y<b-.05]+[b]; vv=[]; pp=[]; hx=[]
        for y in yy:
            xl,c,z,th=at_(y); hc=1-cf(y)/c; g0=hc+gp/c; tt=g0+(1-g0)*qq[ix]; no=np.sqrt(np.clip(1-(1-np.clip(qq[ix]/.08,0,1))**2,0,1)); zz=np.interp(tt,t,h)*no*.985
            vv.append(pos(y,xl+tt*c,z+sq*zz*th*c+camber*c*(4*tt*(1-tt)))); pp.append(np.c_[np.full(len(ix),3. if vert else 2.),np.full(len(ix),y),tt+(sq<0)*2.]); rn=np.interp(g0+.08*(1-g0),t,h)*th*c; hx.append(pos(y,np.array([xl+(g0+.06*(1-g0))*c]),np.array([z+camber*c*(4*g0*(1-g0))]))[0])
        kk=len(ix); ff=[]
        for i in range(len(yy)-1):
            for j in range(kk): q=[i*kk+j,i*kk+(j+1)%kk,(i+1)*kk+(j+1)%kk,(i+1)*kk+j]; ff.append(q if vert else q[::-1])
        P_=PID[nm]; m.K.append(('w',P_,g,np.array(vv),np.array(yy))); m.add(np.concatenate(vv),ff,g,1,1,np.concatenate(pp),part=P_)
        for r,s2 in((vv[0],-1),(vv[-1],1)): m.add(np.r_[r,[r.mean(0)]],[[j,(j+1)%kk,kk] for j in range(kk)],g,0,(0,0,s2) if vert else (0,s2,0),part=P_)
        m.HG.setdefault(P_,[]).append([*map(float,hx[0]),*map(float,hx[-1])])
    if role and len(role)>2 and role[2]:   # цельноповоротная плоскость: ось поперёк
        o=role[2](st,at_); m.HG.setdefault(part,[]).append(o)
    if mir and not(vert and yc==0 and not cant): m.mirror(*a0)
def tube(m,x0,x1,r0,r1,y=0,z=0,g='m',seg=20,inner=None,ig='k',depth=None,cap=0,sq=1):
    a=np.linspace(0,2*math.pi,seg,endpoint=False); c,s=np.cos(a),np.sin(a)
    R=lambda x,r: np.c_[np.full(seg,x),y+c*r*sq,z+s*r]
    rs=[R(x0,r0),R(x1,r1)]; gs=[g]
    if inner: rs+=[R(x1,r1*inner),R(x1-(depth or (x1-x0)*.8)*np.sign(x1-x0),r1*inner*.82)]; gs+=[g,ig]
    f=[];G=[]
    for i in range(len(rs)-1):
        ff=[]
        for j in range(seg):
            a_,b=i*seg+j,i*seg+(j+1)%seg; q=[a_,b,b+seg,a_+seg]; ff.append(q if x1>x0 else q[::-1])
        f.append(ff)
    n0=0; V=np.concatenate(rs)
    dx=np.sign(x1-x0) or 1
    for ff,gg,oo in zip(f,gs,(1,(dx,0,0),-1)):
        m.add(V,ff,gg,1,oo)
    if inner: r=rs[-1]; m.add(np.r_[r,[r.mean(0)]],[[j,(j+1)%seg,seg] for j in range(seg)],ig,0,(dx,0,0))
    if cap: r=rs[-1] if not inner else rs[1]; m.add(np.r_[r,[r.mean(0)]],[[j,(j+1)%seg,seg] for j in range(seg)],g,0,(dx,0,0))
def box(m,x0,x1,y0,y1,z0,z1,g='p',sm=0):
    v=[(x,y,z) for x in(x0,x1) for y in(y0,y1) for z in(z0,z1)]; m.add(v,[[0,1,3,2],[4,6,7,5],[0,4,5,1],[2,3,7,6],[0,2,6,4],[1,5,7,3]],g,sm,1)
@pt(7)
def intake(m,x0,x1,yc,hw,zt,zb,n=4,end=None,rake=0,g='p',wall=.07,depth=1.6,seg=28,cone=0,mir=1,ns=16,zend=None):
    # воздухозаборник: губа, тёмный канал внутри, хвост сходит в фюзеляж. end=(yc,hw,zt,zb) в x1
    a0=m.mark(); e=end or (yc*.7,hw*.5,zt-.1*(zt-zb),zb+.1*(zt-zb)); st=[(x0,hw,zt,zb,n,None,None,yc),(x0+(x1-x0)*.45,hw*1.02,zt,zb,n,None,None,yc*.98+e[0]*.02),(x1,e[1],e[2],e[3],max(2.2,n*.7),None,None,e[0])]
    loft(m,st,g,seg,ns,0,1,rake=rake)
    k=1-wall/max(hw,.08); kz=1-wall/max((zt-zb)/2,.08); zc=(zt+zb)/2; H=(zt-zb)/2
    y,z=ring(hw,zt,zb,n,seg,None,None,yc); y2,z2=ring(hw*k,zc+H*kz,zc-H*kz,n,seg,None,None,yc)
    A=np.c_[np.full(seg,x0)+rake*(z-zb),y,z]; B=np.c_[np.full(seg,x0+.02)+rake*(z2-zb),y2,z2]; y3,z3=ring(hw*k*.8,zc+H*kz*.8,zc-H*kz*.8,max(2.2,n*.7),seg,None,None,yc*.95); C=np.c_[np.full(seg,x0+depth),y3,z3]
    q=lambda o:[[o+j,o+(j+1)%seg,o+seg+(j+1)%seg,o+seg+j] for j in range(seg)]
    m.add(np.r_[A,B],q(0),g,0,(-1,0,0)); m.add(np.r_[B,C],q(0),'k',1,-1); m.add(np.r_[C,[C.mean(0)]],[[j,(j+1)%seg,seg] for j in range(seg)],'k',0,(-1,0,0))
    if cone: 
        r=cone if cone>1e-3 else hw*.5; tube(m,x0-r*1.2+.0,x0+depth*.6,.01,r,yc,zc,'d',18)
    if mir: m.mirror(*a0)
@pt(6)
def nozzle(m,x,r,y=0,z=0,l=.7,r1=None,mir=0,g='m',depth=1.2,pet=0,sq=1):
    m.E.append(['j',x,y,z,r]); a0=m.mark(); tube(m,x-l,x,r,r1 or r*.86,y,z,g,28,.93,'k',depth,sq=sq)
    pet=pet or (20 if m.AB else 0); r1_=r1 or r*.86
    if pet and r>.3:
        lp=min(l*.8,r*1.05); f=[]; v=[]; k=0
        for i in range(pet):
            a0_=2*math.pi*(i+.06)/pet; a1_=2*math.pi*(i+.94)/pet; am=(a0_+a1_)/2
            for q,(x_,e) in enumerate(((x-lp,.004),(x-lp*.94,.026),(x-lp*.45,.028),(x+r*.06,.016))):
                rr=r+(r1_-r)*np.clip((x_-(x-l))/l,0,1.1)+e
                for a_,d in((a0_,-.012),(am,.006),(a1_,-.012)): v.append((x_,y+math.cos(a_)*(rr+d)*sq,z+math.sin(a_)*(rr+d)))
            for q in range(3):
                for c in range(2): o=k+q*3+c; f.append([o,o+1,o+4,o+3])
            k+=12
        V_=np.array(v); m.add(V_,f,g,0,None); 
        for i in range(pet):   # внутренние лепестки темнее
            pass
        tube(m,x-r*1.25,x-r*1.20,r*.62,r*.62,y,z,'d',22,.86,'d',.05,sq=sq)
        for i in range(6): w=2*math.pi*i/6; strut(m,(x-r*1.22,y,z),(x-r*1.22,y+math.cos(w)*r*.8*sq,z+math.sin(w)*r*.8),.018,'d',5)
    if mir: m.mirror(*a0)
@pt(9)
def spin(m,x,r,l,y=0,z=0,g='s',seg=22):
    t=np.linspace(0,1,9); st=[(x-l+l*q,max(.004,r*math.sqrt(max(0,1-(1-q)**2))**1.0),z+r*math.sqrt(max(0,1-(1-q)**2)),z-r*math.sqrt(max(0,1-(1-q)**2)),2,None,None,y) for q in t]; st[0]=(x-l,.004,z+.004,z-.004,2,None,None,y); loft(m,st,g,seg,10,0,1)
@pt(9)
def prop(m,x,R,nb,y=0,z=0,c=.22,g='b',ph=0,pit=22,hub=.12):
    m.PR.append(('p',x,y,z,R,nb))
    for i in range(nb):
        a=2*math.pi*i/nb+ph; rs=np.linspace(hub,1,9)*R; w=c*R*np.array([.35,.5,.75,.95,1,.97,.88,.68,.3])*.5; v=[]
        for j,(r,q) in enumerate(zip(rs,w)):
            tw=math.radians(pit+38*(1-r/R)); th=max(.006,.035*R*(1-r/R)*.6+.008)
            for sx,sy in((-1,0),(0,1),(1,0),(0,-1)):
                u=sx*q; h=sy*th*.5; px=-u*math.sin(tw)+h*math.cos(tw); pt=u*math.cos(tw)+h*math.sin(tw); v.append((x+px, y+r*math.cos(a)-pt*math.sin(a), z+r*math.sin(a)+pt*math.cos(a)))
        f=[]
        for j in range(8):
            for k in range(4): a_,b=j*4+k,j*4+(k+1)%4; f.append([a_,b,b+4,a_+4])
        f.append([32,33,34,35]); m.add(v,f,g,0,1,[(0,r/R,0) for r in rs for _ in range(4)])
@pt(2)
def canopy(m,x0,x1,hw,z0,h,pk=.38,fr=(),n=2.1,ws=.24,base=None,tail=1,seg=28,g='g',frw=.035,rear=0,fg='f'):
    # x0..x1, z0 линия борта (число или (перед,зад)), h высота; pk место макушки
    za,zb_=z0 if isinstance(z0,(tuple,list)) else (z0,z0); q=np.array([0,.04,.1,ws,pk,.62,.82,.94,1.0]); 
    def H(t): 
        if t<pk: return h*math.sin(min(1,(t/pk))**.72*math.pi/2)
        k=(t-pk)/(1-pk); return h*(1-(1-rear)*k**2.0) if tail else h
    def W(t): return hw*(.30+.70*min(1,(t/.26))**.6) if t<.26 else hw*(1-(.55*max(0,(t-.62)/.38)**1.6 if tail else 0))
    st=[]
    for t in q:
        z=za+(zb_-za)*t; st.append((x0+(x1-x0)*t,max(.02,W(t)),z+max(.012,H(t)),z-.10,n,z,2.2))
    big_=(x1-x0)>1.0 and tail and m.n_seat(x0,x1); xc_=x0+(x1-x0)*ws; m.C.append(st); m.CK.append([x0,x1,hw,za,zb_,h,pk,ws,n,1 if tail else 0]); 
    if big_:
        X_=[q[0] for q in st]; mid=tuple(at(st,xc_,i) for i in range(7)); mid=(xc_,)+mid[1:]
        A_=[q for q in st if q[0]<xc_-1e-6]+[mid]; B_=[(xc_+.012,)+mid[1:]]+[q for q in st if q[0]>xc_+1e-6]
        loft(m,A_,g,seg,10,1,0); o_=m.part; m.part=24; xs,hw_,zt,zb=loft(m,B_,g,seg,24,0,1); m.part=o_
        z_=zb_+.02; m.HG[24]=[[x1-.10,-hw,z_,x1-.10,hw,z_, xc_]]
    else: xs,hw_,zt,zb=loft(m,st,g,seg,30,1,1)
    big=(x1-x0)>1.0; T=list(fr); 
    if big and not any(abs(t-ws)<.06 for t in T) and tail: T.append(ws)
    for t in T:
        x=x0+(x1-x0)*t; d=frw*(.62 if abs(t-ws)<.07 else .42); S=[(xx,at(st,xx,1)*1.010+.006+e,at(st,xx,2)+.010+e,at(st,xx,3),n,za+(zb_-za)*t,2.2) for xx,e in((x-d,0),(x-d*.98,.012),(x+d*.98,.012),(x+d,0))]; o_=m.part; m.part=24 if big_ and t>ws+.03 else o_; loft(m,S,fg,seg,3,0,0,xs=np.array([q[0] for q in S])); m.part=o_
    if big:   # рельс по борту и стойки козырька
        for sd,X,pp_ in[(sd,X,pp_) for sd in(1,-1) for X,pp_ in(((np.linspace(x0+(x1-x0)*.03,xc_,6),2),(np.linspace(xc_+.012,x1-(x1-x0)*.03,13),24)) if big_ else ((np.linspace(x0+(x1-x0)*.03,x1-(x1-x0)*.03,17),2),))]:
            a=[]; 
            for x in X:
                t=(x-x0)/(x1-x0); zz=za+(zb_-za)*t; w_=at(st,x,1); a+= [(x,sd*(w_*1.012+.004),zz-.028),(x,sd*(w_*1.012+.016),zz-.018),(x,sd*(w_*1.012+.014),zz+.022),(x,sd*(w_*1.005),zz+.032)]
            f=[]; 
            for i in range(len(X)-1):
                for k in range(3): q=[i*4+k,i*4+k+1,(i+1)*4+k+1,(i+1)*4+k]; f.append(q if sd<0 else q[::-1])
            m.add(a,f,fg,1,(0,sd,0),part=pp_)
        if ws>.12 and tail and hw>.3:
            for sd in(1,-1):   # две косые стойки лобового стекла
                p=[]
                for q in np.linspace(.02,1,9):
                    x=x0+(x1-x0)*ws*q; zt_=at(st,x,2); zb0=za+(zb_-za)*ws*q; w_=at(st,x,1); an=math.radians(90-36*(.55+.45*q)); y=w_*math.cos(an)**(2/n) if math.cos(an)>0 else 0; z=zb0+(zt_-zb0)*math.sin(an)**(2/n); p.append((x,sd*y,z))
                for a,b in zip(p[:-1],p[1:]): strut(m,a,b,.016,fg,5)
    # рама по борту
    return st
@pt(2)
def seat(m,x,z,w=.24,s=1,pilot=1):
    m.Q.append([x,z,w,s])
def strut(m,a,b,r=.02,g='d',seg=8,fl=1):
    a,b=np.array(a,float),np.array(b,float); d=b-a; d/=np.linalg.norm(d); u=np.cross(d,[0,0,1.]) if abs(d[2])<.9 else np.cross(d,[1.,0,0]); u/=np.linalg.norm(u); w=np.cross(d,u); an=np.linspace(0,2*math.pi,seg,endpoint=False)
    R=np.outer(np.cos(an),u)*r+np.outer(np.sin(an),w)*r*fl; m.add(np.r_[a+R,b+R],[[j,(j+1)%seg,seg+(j+1)%seg,seg+j] for j in range(seg)],g,1,1)
@pt(13)
def wheel(m,x,y,z,r,w=.12,g='t'):
    a0=m.mark(); a=np.linspace(0,2*math.pi,20,endpoint=False); P=[(-1,.72),(-1,.9),(-.55,1),(.55,1),(1,.9),(1,.72)]; v=[]
    for p,q in P: v.append(np.c_[x+np.cos(a)*r*q,np.full(20,y+p*w/2),z+np.sin(a)*r*q])
    f=[[i*20+j,i*20+(j+1)%20,(i+1)*20+(j+1)%20,(i+1)*20+j][::-1] for i in range(5) for j in range(20)]; m.add(np.concatenate(v),f,g,1,1)
    for i in(0,5): r_=v[i]; m.add(np.r_[r_,[r_.mean(0)]],[[j,(j+1)%20,20][::(1 if i else -1)] for j in range(20)],'m',0,(0,1 if i else -1,0))

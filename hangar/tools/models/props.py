from kit import *
from jets1 import T_,T,A,ball,pitot,pylon
from jets2 import duct,pods
def ell(S,cr,ct,x,z0,z1,tc=(.14,.08),n=11,cen=.36,y0=.45,pw=2.0):
    # эллипс: хорда по дуге, ось по cen
    o=[]; xa=x+cr*cen
    for i in range(n):
        t=i/(n-1); y=y0+(S/2-y0)*math.sin(t*math.pi/2); u=(y-y0)/(S/2-y0); c=max(.26,cr*max(0,1-u**(pw+.5*min(1,ct)))**.5); o.append((y,xa-c*cen,c,z0+(z1-z0)*u,tc[0]+(tc[1]-tc[0])*u))
    return o
def trap(S,cr,ct,x,sw,z0,z1,tc=(.15,.09),y0=.45,rt=.5,gull=None):
    # трапеция со скруглённым концом; gull=(y,z) излом
    s=S/2; f=lambda y:(y-y0)/(s-y0); C=lambda y:cr+(ct-cr)*f(y); X=lambda y:x+sw*f(y); Z=lambda y:(z0+(gull[1]-z0)*(y-y0)/(gull[0]-y0) if y<gull[0] else gull[1]+(z1-gull[1])*(y-gull[0])/(s-gull[0])) if gull else z0+(z1-z0)*f(y); H=lambda y: tc[0]+(tc[1]-tc[0])*f(y)
    ys=[y0]+([gull[0]-.25,gull[0],gull[0]+.25] if gull else [])+[s-rt]; o=[(y,X(y),C(y),Z(y),H(y)) for y in ys]
    for q,k in((.35,.965),(.65,.86),(.88,.66),(1.0,.40)):
        y=s-rt+rt*q; c=C(y)*k; o.append((y,X(y)+(C(y)-c)*.42,c,Z(y),H(y)))
    return o
@pt(6)
def cowl(m,x,l,r,y=0,z=0,zk=1,hub=.16,cyl=9,flare=.0,gap=1,n=2,g='p',op=.80):
    st=[(x,r*op,z+r*op*zk,z-r*op*zk,n,None,None,y),(x+.05,r*(op+.1),z+r*(op+.1)*zk,z-r*(op+.1)*zk,n,None,None,y),(x+.2,r*.985,z+r*.985*zk,z-r*.985*zk,n,None,None,y),(x+l*.5,r,z+r*zk,z-r*zk,n,None,None,y),(x+l,r*(.97+flare),z+r*(.97+flare)*zk,z-r*(.97+flare)*zk,n,None,None,y)]
    loft(m,st,g,30,14,0,'k'); a=np.linspace(0,2*math.pi,30,endpoint=False); R=lambda x,k: np.c_[np.full(30,x),y+np.cos(a)*r*k,z+np.sin(a)*r*k*zk]; q=[[j,(j+1)%30,30+(j+1)%30,30+j] for j in range(30)]
    m.add(np.r_[R(x,op),R(x+.06,op-.05)],q,g,1,(-1,0,0)); m.add(np.r_[R(x+.06,op-.05),R(x+.42,op)],q,'k',1,-1); e=R(x+.42,op); m.add(np.r_[e,[e.mean(0)]],[[j,(j+1)%30,30] for j in range(30)],'k',0,(-1,0,0))
    for i in range(cyl):
        w=2*math.pi*i/cyl+.2; c,s=math.cos(w),math.sin(w); strut(m,(x+.27,y+c*r*.24,z+s*r*.24),(x+.27,y+c*r*(op-.03),z+s*r*(op-.03)*zk),r*.105,'d',7)
    tube(m,x+.40,x+.08,r*.30,r*.20,y,z,'d',16,cap=1)
def nac(m,x0,x1,y,z,r,e='r',nb=3,R=1.6,sp=.2,lc=1.2,rad=0,sl=.34,zk=1,xw=None,ph=0,contra=0,tail=.12,zt=None,bl=.21,cyl_=14):
    # мотогондола: e r — звезда, i — рядный
    a0=m.mark(); 
    m.E.append(['s' if e=='r' else 'v',x0+.25,y,z,r,cyl_] if e=='r' else ['v',x0+.45,y,z,r]); 
    if e=='r':
        cowl(m,x0,lc,r,y,z,zk); loft(m,[(x0+lc-.12,r*.9,z+r*.9,z-r*.9,2,None,None,y),(x0+lc+.5,r*.86,z+r*.82,z-r*.86,2,None,None,y),(x0+(x1-x0)*.62,r*.66,z+r*.5,z-r*.74,2,None,None,y),(x1,.03,(zt if zt is not None else z)+tail,(zt if zt is not None else z)-.02,2,None,None,y)],'p',24,18,1,1); xp=x0-.12
    else:
        loft(m,[(x0,sp*.97,z+sp*.97,z-sp*.97,2,None,None,y),(x0+.35,r*.74+sp*.1,z+r*.74,z-r*.84,2.2,None,None,y),(x0+1.1,r*.95,z+r*.92,z-r,2.4,None,None,y),(x0+(x1-x0)*.5,r,z+r*.9,z-r,2.3,None,None,y),(x0+(x1-x0)*.76,r*.64,z+r*.6,z-r*.66,2,None,None,y),(x1,.03,(zt if zt is not None else z)+tail,(zt if zt is not None else z)-.02,2,None,None,y)],'p',24,20,'k',1); xp=x0
        for i in range(5): strut(m,(x0+.62+i*.2,y+r*.86,z+r*.42),(x0+.74+i*.2,y+r*1.12,z+r*.40),.035,'d',6)
        if rad: loft(m,[(x0+.12,r*.5,z-r*.42,z-r*1.32*rad,2.6,None,None,y),(x0+.7,r*.62,z-r*.4,z-r*1.42*rad,2.6,None,None,y),(x0+1.8,r*.4,z-r*.5,z-r*1.05,2.4,None,None,y)],'p',20,10,'k',1)
    spin(m,xp+.05,sp,sl,y,z,'s'); prop(m,xp-.10,R,nb,y,z,bl,ph=ph+.3)
    if contra: prop(m,xp-.10-.34,R,nb,y,z,bl,ph=ph+.8)
    m.mirror(*a0)
def tailp(m,L,fin,stab,zf=.1,twin=0,tz=.1,cant=0,vz=None):
    # fin=(высота над осью, хорда корня, хорда конца, снос), stab=(полуразмах, хорда корня, хорда конца, z)
    h,c0,c1,sw=fin; x=L-c0-.12
    if not twin:
        z0=zf; o=[(z0,x,c0,0,.1),(z0+(h-z0)*.5,x+sw*.42,c0*.62+c1*.38,0,.09)]
        for q,k in((.8,.96),(.93,.8),(1.0,.5)): c=(c0+(c1-c0)*q)*k; o.append((z0+(h-z0)*q,x+sw*q+(c0+(c1-c0)*q-c)*.55,c,0,.08))
        wing(m,o,vert=1)
    b,s0,s1,z=stab; xs=L-s0-.12-(.25 if not twin else 0)
    o=[(.02,xs,s0,z,.1)]
    for q,k in((.55,1),(.82,.95),(.94,.78),(1.0,.5)): c=(s0+(s1-s0)*q)*k; o.append((b*q,xs+(s0-s1)*.55*q+(s0+(s1-s0)*q-c)*.4,c,z,.09))
    if twin: o=[(.02,xs,s0,z,.1),(twin,xs+(s0-s1)*.45,s1,z,.09)]
    wing(m,o,.1)
    if twin:
        zz=z if vz is None else vz; o=[]
        for q,k in((-.42,.5),(-.32,.82),(-.12,.98),(.2,1),(.42,.84),(.55,.5)): c=c0*k; o.append((zz+h*q,xs+(s0-s1)*.45-c0*.18+(c0-c)*.55,c,0,.09))
        wing(m,o,.09,vert=1,yc=twin,cant=cant,tip=1)
def cano(m,x0,x1,hw,z0,h,k='b',fr=None):
    if k=='b': canopy(m,x0,x1,hw,z0,h,pk=.4,fr=fr if fr is not None else(.26,),n=2.15)
    elif k=='r': canopy(m,x0,x1,hw,z0,h,pk=.36,fr=fr if fr is not None else(.28,.62,.9),n=2.4,tail=1,rear=.62,ws=.2)
    elif k=='o': canopy(m,x0,x0+.42,hw*.8,z0,h*.7,pk=.92,fr=(),n=2.2,tail=0,rear=1)
    else: canopy(m,x0,x1,hw,z0,h,pk=.3,fr=fr if fr is not None else tuple(np.linspace(.16,.88,max(3,int((x1-x0)/.62)))),n=2.5,tail=1,rear=.45,ws=.14)
@pt(2)
def opn(m,x,z,L):
    # открытая кабина: лётчик, заголовник, тёмный вырез
    loft(m,[(x+.22,.02,z-.06,z-.34),(x+.32,.15,z+.04,z-.36),(x+.6,.14,z-.02,z-.36),(x+1.5,.02,z-.30,z-.36)],'p',18,10); seat(m,x-.05,z+.02,.17,.9); loft(m,[(x-.42,.02,z-.27,z-.33),(x-.2,.22,z-.235,z-.4),(x+.15,.23,z-.225,z-.4),(x+.3,.02,z-.27,z-.33)],'k',18,8)
def spat(m,x,y,z0,z1,r=.38,w=.11,tr=0,sp=1):
    a0=m.mark(); m.part=13; 
    if tr: wing(m,[(z1,x-.1,r*2.0,0,.22),(z0,x-.2,r*2.5,0,.2)],.2,vert=1,yc=y,mir=0,tip=0,ns=2)
    else: strut(m,(x+.12,y,z0),(x+.12,y,z1),.055,'p',8)
    wheel(m,x+.18,y,z1,r,w)
    if sp: loft(m,[(x-r*1.0,.03,z1+.05,z1-.05,2,None,None,y),(x-r*.4,w*1.15,z1+r*.72,z1-r*.55,2,None,None,y),(x+.3,w*1.25,z1+r*.95,z1-r*.6,2,None,None,y),(x+r*3.0,.03,z1+.32,z1+.24,2,None,None,y)],'p',16,12)
    m.part=0; m.mirror(*a0)
def guns(m,ys,x,z,l=.7,r=.03,dz=0):
    a0=m.mark(); m.part=10
    for y in ys: tube(m,x+.3,x-l,r,r*.8,y,z+dz*y,'d',8,.6,'k',.1)
    m.part=0; m.mirror(*a0)
PF={}
def pf(m,L,S,e='i',r=.5,hw=None,zt=.6,zb=-.66,zc=0,lc=1.35,x0=.42,xw=None,cr=2.3,ct=1.15,sw=.25,dz=(-.42,.1),wt='t',tc=(.15,.09),gull=None,rt=.5,can=(3.0,4.7,.5,'r'),hwc=.38,spine=.0,nb=3,R=1.55,sp=(.26,.5),fin=(1.55,1.35,.8,.45),stab=(1.75,1.05,.6,.2),rad=(),gun=(),gear=None,cyl=9,zk=1,seats=1,contra=0,tq=.16,flt=None,n=2.1,bl=.21,lift=0,ex=None,nose=None,wing2=None,ph=0,air=0,gl=.7,fl=0):
    hw=hw or r*.9; k=L/9.; X=(lambda q:q*L); xw=xw if xw is not None else .24*L; xc=(can[0]+can[1])/2 if can else .36*L; ztc=zt+spine
    m.E.append(['s',x0+.25,0,zc,r,cyl] if e=='r' else ['v',x0+.55,0,zc-.05,hw]); 
    if e=='r':
        cowl(m,x0,lc,r,0,zc,zk,cyl=cyl); f=x0+lc; loft(m,[(f-.12,r*.9,zc+r*.9*zk,zc-r*.9*zk,2),(f+.35,(r*.88+hw)/2,max(zc+r*.84,zt*.86),min(zc-r*.86,zb*.94),2.05),(xc-.25,hw,zt,zb,n),(xc+(can[1]-can[0])*.6 if can else .45*L,hw*.92,ztc,zb*.94,n),(.68*L,hw*.55+.03,ztc*.72+.12,zb*.52,2),(.86*L,hw*.27+.03,ztc*.42+.18,-.06*k,2),(L-.05,.035,.24*k,.12*k,2)]); xp=x0-.1
        spin(m,xp+.06,sp[0],sp[1],0,zc,'s')
    else:
        q=nose or [(x0+.5,.72,.70,.78),(x0+1.3,.92,.88,.96)]; loft(m,[(x0,sp[0]*.98,zc+sp[0]*.98,zc-sp[0]*.98,2)]+[(a,hw*b,zc+(zt-zc)*c,zc+(zb-zc)*d,2.25) for a,b,c,d in q]+[(xc-.35,hw,zt,zb,n),(xc+(can[1]-can[0])*.6 if can else .45*L,hw*.94,ztc,zb*.93,n),(.68*L,hw*.58+.02,ztc*.72+.1,zb*.5,2),(.86*L,hw*.28+.03,ztc*.42+.17,-.05*k,2),(L-.05,.035,.24*k,.12*k,2)],cap0='k'); xp=x0; spin(m,xp+.02,sp[0],sp[1],0,zc,'s')
        ez,ex0,en=ex or (zc+.18,x0+.75,6); a0=m.mark(); m.part=6
        for i in range(en): strut(m,(ex0+i*.21,hw*.80,ez),(ex0+.14+i*.21,hw*1.02+.03,ez-.02),.037,'d',6)
        m.part=0; m.mirror(*a0)
    prop(m,xp-.12,R,nb,0,zc,bl,ph=.35+ph)
    if contra: prop(m,xp-.12-.32,R,nb,0,zc,bl,ph=.8)
    y0=hw*.72; W=ell(S,cr,ct,xw,dz[0],dz[1],tc,y0=y0,pw=2.2) if wt=='e' else trap(S,cr,ct,xw,sw,dz[0],dz[1],tc,y0,rt,gull); wing(m,W,ns=9)
    if wing2: wing(m,wing2)
    tailp(m,L,fin,stab,zf=tq)
    if can: cano(m,can[0],can[1],hwc,(zt-.08,ztc-.05),can[2]+(spine if can[3]!='b' else 0),can[3]); (seat(m,can[0]+.95,zt+.22,.17) if can[3]!='o' else opn(m,can[0]+.55,ztc+.20,L))
    if seats>1: seat(m,can[1]-1.0,zt+.10,.17,-.8)
    for a in rad:
        q=a[0]
        if q=='chin': loft(m,[(a[1],a[3]*.86,zc-.1,a[4]*.9,2.5),(a[1]+.12,a[3],zc,a[4],2.5),(a[1]+(a[2]-a[1])*.55,a[3]*.98,zc,a[4]*.98,2.5),(a[2],a[3]*.5,zc,zb*.9,2.3)],'p',24,14,'k',0)
        elif q=='belly': loft(m,[(a[1],a[3]*.9,zb*.72,a[4]*.94,2.7),(a[1]+.15,a[3],zb*.7,a[4],2.7),(a[1]+(a[2]-a[1])*.6,a[3]*.98,zb*.6,a[4]*.98,2.6),(a[2],a[3]*.6,zb*.4,zb*.6,2.3)],'p',24,16,'k','k')
        elif q=='wing': a0=m.mark(); y,zz=a[3],a[4]; loft(m,[(a[1],a[5],zz+.04,zz-a[6]*.92,3.2,None,None,y),(a[1]+.12,a[5]*1.02,zz+.05,zz-a[6],3.2,None,None,y),(a[2]-.2,a[5],zz+.04,zz-a[6]*.85,3.2,None,None,y),(a[2],a[5]*.96,zz+.03,zz-a[6]*.5,3,None,None,y)],'p',20,12,'k','k'); m.mirror(*a0)
        elif q=='top': loft(m,[(a[1],a[3]*.9,a[4]*.96,zt*.6,2.4),(a[1]+.15,a[3],a[4],zt*.6,2.4),(a[2],a[3]*.7,zt*.96,zt*.6,2.2)],'p',18,10,'k',0)
    if gun: guns(m,gun,xw+.1+sw*.3,(dz[0]*.7+dz[1]*.3) if not gull else gull[1]*.8+dz[1]*.2,gl)
    if gear: spat(m,*gear)
    if flt:
        a0=m.mark(); y,z,l,rr,xx=flt; m.part=13; loft(m,[(xx,.03,z+rr*.7,z+rr*.5,2.2,None,None,y),(xx+l*.12,rr*.8,z+rr*.95,z-rr*.4,2.3,None,None,y),(xx+l*.4,rr,z+rr,z-rr*.85,2.4,None,None,y),(xx+l*.56,rr*.96,z+rr*.95,z-rr*.7,2.4,None,None,y),(xx+l,.05,z+rr*.75,z+rr*.4,2,None,None,y)],'p',20,18)
        for a_,b_ in((.25,.05),(.55,.3)): strut(m,(xx+l*a_,y,z+rr*.9),(xw+cr*(a_*1.0+.1),y*.86,dz[0]+.1),.07,'p'); strut(m,(xx+l*a_,y,z+rr*.9),(xw+cr*(a_+.1),.3,zb*.8),.05,'p')
        m.part=0; m.mirror(*a0)
    m.meta=dict(engine=(x0+(lc if e=='r' else 1.4)*.6,hw*.4,zc+(r if e=='r' else (zt-zc))*.9),prop=(xp-.2,0,zc+R*.55),cockpit=((can[0]+can[1])/2 if can else xc,0,ztc+(can[2] if can else .3)),wing=(xw+cr*.5,S*.3,(dz[0]+dz[1])/2+.12),fin=(L-fin[1]*.5,0,fin[0]*.8),gun=((xw,gun[0],dz[0]) if gun else (x0+1.0,.15,zt*.95)))
def twin(m,L,S,F=None,hw=.55,zt=.7,zb=-.75,nose='s',glz=0,xw=None,cr=3.2,ct=1.4,sw=.8,dz=(-.3,.3),wt='t',tc=(.16,.09),gull=None,rt=.7,can=(2.4,5,.5,'f'),hwc=.42,N=(2.4,),nz=-.1,nx0=1.0,nx1=6.5,nr=.6,e='r',nb=3,R=1.6,nsp=(.2,.34),lc=1.2,nrad=0,fin=(2.2,2.0,1.1,.7),stab=(2.7,1.5,.8,.3),tw=0,tz=.3,tur=(),boom=0,gun=0,seats=1,zk=1,tail=None,contra=0,nzt=None,cant=0,n=2.15,bl=.2,vz=None,hgear=0,y0=None):
    k=L/12.; 
    if F is None:
        F=[(0,.04,.05,-.12),(.35*k,hw*.52,zt*.40,zb*.52),(1.1*k,hw*.80,zt*.70,zb*.80),(2.4*k,hw*.97,zt*.95,zb*.97),(4.2*k,hw,zt,zb),(6.4*k,hw*.93,zt*.97,zb*.86),(8.8*k,hw*.60,zt*.84,zb*.42),(10.8*k,hw*.30,zt*.70,zb*.02),(11.9*k,.06,zt*.58,zt*.28)]
    if tail: F=F[:-2]+tail
    loft(m,[f if len(f)>4 else tuple(f)+(n,) for f in F])
    if glz:
        G=[(f[0]+(.0),f[1]*1.015+.004,f[2]+.01,f[3]-.01,f[4] if len(f)>4 else n) for f in F]; X=[g[0] for g in G]; q=[tuple(at(G,x,i) for i in range(1,5)) for x in(glz,)]; H=[g for g in G if g[0]<glz]+[(glz,)+q[0]]; H[0]=(H[0][0]-.012,)+H[0][1:]; loft(m,H,'g',28,14,0,0)
        for x in np.arange(F[0][0]+.35,glz,.55): loft(m,[(x+d,at(G,x,1)*1.012+.004,at(G,x,2)+.012,at(G,x,3)-.012,n) for d in(-.018,0,.018)],'f',28,3,0,0,xs=np.array([x-.018,x,x+.018]))
    xw=xw if xw is not None else .27*L; y0=y0 or hw*.8; W=ell(S,cr,ct,xw,dz[0],dz[1],tc,y0=y0) if wt=='e' else trap(S,cr,ct,xw,sw,dz[0],dz[1],tc,y0,rt,gull); wing(m,W,ns=9)
    for i,y in enumerate(N): nac(m,nx0 if not isinstance(nx0,tuple) else nx0[i],nx1 if not isinstance(nx1,tuple) else nx1[i],y,nz if not isinstance(nz,tuple) else nz[i],nr,e,nb,R,nsp[0],lc,nrad,nsp[1],zk,contra=contra,ph=i*.4,zt=nzt,bl=bl)
    if boom:
        y=N[0]; a0=m.mark(); bz,br,bx=boom; loft(m,[(bx,br*.6,bz+br*.6,bz-br*.6,2,None,None,y),(bx+1.2,br,bz+br,bz-br,2.1,None,None,y),(bx+(L-bx)*.55,br*.72,bz+br*.74,bz-br*.6,2,None,None,y),(L-.1,.06,bz+br*.5,bz+br*.1,2,None,None,y)],'p',20,18); m.mirror(*a0)
    if boom:
        h,c0,c1,s_=fin; x=L-c0; y=N[0]; o=[(boom[0]-h*.35,x+.35,c0*.6,0,.09),(boom[0],x,c0,0,.09),(boom[0]+h*.55,x+s_*.5,c0*.82,0,.09),(boom[0]+h,x+s_,c1*.6,0,.08)]; wing(m,o,.09,vert=1,yc=y); b,s0,s1,z=stab; wing(m,[(0,L-s0-.1,s0,z,.1),(max(y+.02,b),L-s1-.1-(s0-s1)*.5,s1,z,.09)],.1)
    else: tailp(m,L,fin,stab,zf=zt*.55,twin=tw,vz=vz,cant=cant)
    if can: cano(m,can[0],can[1],hwc,(at([f if len(f)>4 else tuple(f)+(n,) for f in F],can[0],2)-.08,at([f if len(f)>4 else tuple(f)+(n,) for f in F],can[1],2)-.06),can[2],can[3]); seat(m,can[0]+1.0,zt+.18,.2); (seat(m,can[1]-.9,zt+.18,.2,-1) if seats>1 else 0)
    for t in tur:
        x,z,r_=t[:3]; o=m.part; m.part=14; s=1 if z>0 else -1; ball(m,x,0,z,r_,'g'); 
        for y in(-.08,.08): strut(m,(x+.1,y,z+.15*s),(x+(1.2 if len(t)<4 else t[3]),y,z+.32*s),.03,'d')
        m.part=o
    if gun:
        m.part=10
        for i in range(gun): y=(i-(gun-1)/2)*.2; tube(m,F[0][0]+.5,F[0][0]-.45,.035,.03,y,(F[0][2]+F[0][3])/2-.12,'d',8,.6,'k',.1)
        m.part=0
    nx=nx0 if not isinstance(nx0,tuple) else nx0[0]; nzz=nz if not isinstance(nz,tuple) else nz[0]; m.meta=dict(engine=(nx+1.0,N[0],nzz+nr*zk),prop=(nx-.2,N[0],nzz+R*.55),cockpit=((can[0]+can[1])/2 if can else 2.0,0,zt+(can[2] if can else .3)),wing=(xw+cr*.5,S*.36,dz[1]*.7+dz[0]*.3+.15),fin=(L-fin[1]*.5,tw or (N[0] if boom else 0),fin[0]*.7+(vz or 0)*(1 if tw else 0)),bay=(xw+cr*.6,0,zb*.95),gun=(.2,0,-.1))
def bip(m,L,S,S2,e='r',r=.6,hw=.45,zt=.55,zb=-.6,zu=1.35,zl=-.45,xu=1.9,xl=2.3,c=1.45,c2=1.3,can=(3.4,4.3),nb=2,R=1.4,sp=(.16,.24),lc=.9,x0=.35,fin=(1.45,1.1,.7,.35),stab=(1.55,1.05,.65,.25),gear=(2.0,.85,-.5,-1.5,.36,.1,0,1),gull=0,seats=1,dih=(.1,.2),cr=1,cyl=9,rad=0,w=.35):
    m.E.append(['s',x0+.25,0,0,r,cyl] if e=='r' else ['v',x0+.5,0,0,hw]); 
    if e=='r':
        cowl(m,x0,lc,r,0,0,cyl=cyl); f=x0+lc; loft(m,[(f-.1,r*.88,r*.88,-r*.88),(f+.5,hw*1.02,zt*.98,zb),(can[0],hw,zt,zb),(can[1]+.3,hw*.92,zt*1.12,zb*.92),(.66*L,hw*.58,zt*.86,zb*.5),(.86*L,hw*.3,zt*.56,-.04),(L-.06,.04,.22,.1)]); xp=x0-.1
    else:
        loft(m,[(x0,sp[0],sp[0],-sp[0]),(x0+.5,hw*.76,zt*.76,zb*.84,2.3),(x0+1.4,hw*.95,zt*.92,zb*.98,2.3),(can[0],hw,zt,zb,2.2),(can[1]+.3,hw*.92,zt*1.12,zb*.92),(.66*L,hw*.58,zt*.86,zb*.5),(.86*L,hw*.3,zt*.56,-.04),(L-.06,.04,.22,.1)],cap0='k'); xp=x0
        if rad: loft(m,[(x0+.5,w*.8,-.2,zb*1.42,2.6),(x0+.9,w,-.2,zb*1.5,2.6),(x0+1.9,w*.7,-.2,zb*1.02,2.4)],'p',20,10,'k',0)
        a0=m.mark()
        for i in range(6): strut(m,(x0+.65+i*.2,hw*.78,zt*.55),(x0+.75+i*.2,hw*1.02,zt*.55),.032,'d',6)
        m.mirror(*a0)
    spin(m,xp+.05,sp[0],sp[1],0,0,'s'); prop(m,xp-.08,R,nb,0,0,.2,ph=.5)
    if gull: wing(m,trap(S,c,c*.82,xu,.12,zt*.9,zu+dih[0],(.11,.09),hw*.6,.45,(1.0,zu)),ns=8)
    else: wing(m,trap(S,c,c*.92,xu,.05,zu,zu+dih[0],(.11,.09),0.,.45),ns=8)
    if S2: wing(m,trap(S2,c2,c2*.9,xl,.05,zl,zl+dih[1],(.11,.09),hw*.7,.4),ns=7)
    a0=m.mark(); y2=(S2 or S)*.36
    if S2:
        zb2=zl+dih[1]*.72; zu2=zu+dih[0]*.72
        for a,b in((.22,.22),(.68,.68)): strut(m,(xl+c2*a,y2,zb2),(xu+c*b,y2*1.02,zu2),.035,'p',8)
        strut(m,(xl+c2*.68,y2,zb2),(xu+c*.22,y2*1.02,zu2),.02,'d',6); 
        for p,q in(((xl+c2*.3,hw,zl),(xu+c*.3,y2,zu2)),((xl+c2*.3,y2,zb2),(xu+c*.3,.35,zu))): strut(m,p,q,.008,'d',5)
    if not gull: strut(m,(xu+c*.25-.1,hw*.7,zt*.8),(xu+c*.25,.32,zu),.03,'p',8); strut(m,(xu+c*.7+.05,hw*.7,zt*.9),(xu+c*.7,.32,zu),.03,'p',8)
    m.mirror(*a0); tailp(m,L,fin,stab,zf=.15); canopy(m,can[0],can[0]+.4,hw*.62,(zt,zt+.04),.3,pk=.92,fr=(),n=2.2,tail=0,rear=1); opn(m,can[0]+.55,zt+.24,L)
    if seats>1: opn(m,can[0]+1.95,zt+.20,L)
    if gear: spat(m,*gear)
    m.meta=dict(engine=(x0+.6,.3,(r if e=='r' else zt)*.9),prop=(xp-.2,0,R*.55),cockpit=(can[0]+.5,0,zt+.5),wing=(xu+c*.5,S*.32,zu+.15),fin=(L-fin[1]*.5,0,fin[0]*.8),gun=(x0+1.3,.12,zt*.95))

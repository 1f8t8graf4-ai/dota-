# Танки и зенитки: x от носа назад, y вправо, z вверх от земли. Части: 0 корпус 1 башня 2 пушка 3 гусеница 4 катки 5 динамзащита 6 пулемёт/мелочь 7 экраны 8 ракеты 9 радар 10 оптика
import numpy as np, math, sys, os, json; sys.path.insert(0,'.'); from kit import M,box,tube,loft,strut
def part(m,n): m.part=n
def poly(m,A,B,g,sm=0): # два одинаковых контура -> призма
    n=len(A); V=np.r_[A,B]; m.add(V,[list(range(n)),list(range(n,2*n))]+[[i,(i+1)%n,n+(i+1)%n,n+i] for i in range(n)],g,sm,1)
def prism(m,P,y0,y1,g='p',b=0): # профиль (x,z) вдоль y
    P=np.array(P,float); A=np.c_[P[:,0],np.full(len(P),y0),P[:,1]]; B=np.c_[P[:,0],np.full(len(P),y1),P[:,1]]; poly(m,A,B,g)
def slab(m,P,z0,Q,z1,g='p'): # план (x,y) снизу и сверху
    P=np.array(P,float);Q=np.array(Q,float); poly(m,np.c_[P,np.full(len(P),z0)],np.c_[Q,np.full(len(Q),z1)],g)
def bothy(m,f):
    a=m.mark(); f(); m.mirror(*a)
def cylz(m,x,y,z0,z1,r0,r1,g='p',seg=22):
    a=np.linspace(0,2*math.pi,seg,endpoint=False); A=np.c_[x+np.cos(a)*r0,y+np.sin(a)*r0,np.full(seg,z0)]; B=np.c_[x+np.cos(a)*r1,y+np.sin(a)*r1,np.full(seg,z1)]; m.add(np.r_[A,B],[[i,(i+1)%seg,seg+(i+1)%seg,seg+i] for i in range(seg)],g,1,1); m.add(np.r_[B,[B.mean(0)]],[[i,(i+1)%seg,seg] for i in range(seg)],g,0,(0,0,1)); m.add(np.r_[A,[A.mean(0)]],[[i,(i+1)%seg,seg] for i in range(seg)],g,0,(0,0,-1))
def cyly(m,x,z,y0,y1,r0,r1,g='p',seg=24):
    a=np.linspace(0,2*math.pi,seg,endpoint=False); A=np.c_[x+np.cos(a)*r0,np.full(seg,y0),z+np.sin(a)*r0]; B=np.c_[x+np.cos(a)*r1,np.full(seg,y1),z+np.sin(a)*r1]; m.add(np.r_[A,B],[[i,(i+1)%seg,seg+(i+1)%seg,seg+i] for i in range(seg)],g,1,1); 
    for R,s in((A,-1),(B,1)): m.add(np.r_[R,[R.mean(0)]],[[i,(i+1)%seg,seg] for i in range(seg)],g,0,(0,s,0))
def rw(m,x,y,z,r,w,holes=8,g='p'): # каток: резина, диск, ступица, болты
    cyly(m,x,z,y-w/2,y+w/2,r*.985,r*.985,'t',26); cyly(m,x,z,y+w*.42,y+w*.53,r*.84,r*.80,g,24); cyly(m,x,z,y+w*.50,y+w*.60,r*.52,r*.46,g,20); cyly(m,x,z,y+w*.55,y+w*.74,r*.24,r*.20,g,14)
    for i in range(holes): a=2*math.pi*i/holes; cyly(m,x+math.cos(a)*r*.66,z+math.sin(a)*r*.66,y+w*.50,y+w*.56,r*.07,r*.07,'d',8)
def spk(m,x,y,z,r,w,n=12): # звёздочка
    cyly(m,x,z,y-w/2,y+w/2,r*.80,r*.80,'p',24)
    for s in(-1,1):
        P=[]
        for i in range(n*2): a=2*math.pi*i/(n*2); q=r*(1.02 if i%2 else .84); P+= [(x+math.cos(a-.05)*q,z+math.sin(a-.05)*q),(x+math.cos(a+.05)*q,z+math.sin(a+.05)*q)]
        prism(m,P,y+s*w*.36-.02,y+s*w*.36+.02,'m')
def track(m,path,y,w,pit=.155,th=.05,pad=1):
    P=np.array(path,float); P=np.r_[P,P[:1]]; d=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))]; n=int(round(d[-1]/pit)); s=np.linspace(0,d[-1],n,endpoint=False); q=lambda t:np.c_[np.interp(t%d[-1],d,P[:,0]),np.interp(t%d[-1],d,P[:,1])]; C=q(s); E=q(s+pit*.5)-q(s-pit*.5); E/=np.linalg.norm(E,axis=1)[:,None]
    for (cx,cz),(tx,tz) in zip(C,E):
        nx,nz=tz,-tx; h=pit*.44; v=[]
        for a in(-h,h):
            for yy in(y-w/2,y+w/2):
                for b in(-th/2,th/2): v.append((cx+tx*a+nx*b,yy,cz+tz*a+nz*b))
        m.add(v,[[0,1,3,2],[4,6,7,5],[0,4,5,1],[2,3,7,6],[0,2,6,4],[1,5,7,3]],'b',0,1)
        if pad:
            v=[]; 
            for a in(-h*.45,h*.45):
                for yy in(y-w*.40,y+w*.40):
                    for b in(-th*.5-.022,-th*.45): v.append((cx+tx*a+nx*b,yy,cz+tz*a+nz*b))
            m.add(v,[[0,1,3,2],[4,6,7,5],[0,4,5,1],[2,3,7,6],[0,2,6,4],[1,5,7,3]],'t',0,1)
def tpath(xf,zf,rf,xr,zr,rr,x0,x1,z0=.03,top=None):
    # обвод: ведущее колесо, лента внизу, ленивец, верх
    P=[]; a=np.linspace(math.pi*.5,math.pi*1.25,9); P+=[(xf+math.cos(t)*rf,zf+math.sin(t)*rf) for t in a]; P+=[(x0,z0),(x1,z0)]; a=np.linspace(-math.pi*.25,math.pi*.5,9); P+=[(xr+math.cos(t)*rr,zr+math.sin(t)*rr) for t in a]
    if top: P+=top
    return P
def gun(m,x0,L,z,r,bore,ev=None,sl=1,y=0,g='p',rm=1.0):
    part(m,2); X=lambda q:x0-q
    tube(m,X(0),X(L*.45),r*1.32,r*1.16,y,z,g,22); tube(m,X(L*.45),X(L*.97),r*1.10,r*.94,y,z,g,22); tube(m,X(L*.97),X(L),r*1.16,r*1.16,y,z,g,22,bore/r*.80,'k',.5)
    for q in(.18,.34,.58,.74): tube(m,X(L*q),X(L*q+.07),r*1.36*(1 if q<.45 else .86),r*1.36*(1 if q<.45 else .86),y,z,'d',22)
    if ev: tube(m,X(L*ev),X(L*ev+.10),r*1.1,r*1.75,y,z,g,22); tube(m,X(L*ev+.10),X(L*ev+.62),r*1.75,r*1.75,y,z,g,22); tube(m,X(L*ev+.62),X(L*ev+.74),r*1.75,r*1.05,y,z,g,22)
def smoke(m,x,y,z,n,dy=.13,dx=-.02,g='d',a=.5):
    for i in range(n): strut(m,(x+dx*i,y+dy*i,z),(x+dx*i-.24*math.cos(a),y+dy*i+.03,z+.24*math.sin(a)),.045,g,10)
def t72():
    m=M(); zt=1.42; part(m,0)
    prism(m,[(.62,.50),(.08,.98),(.10,1.08),(1.78,zt),(6.42,zt),(6.62,1.30),(6.42,.62),(6.2,.47),(1.1,.47)],-1.06,1.06); prism(m,[(.55,.98),(.62,1.04),(1.80,zt+.005),(6.45,zt+.005),(6.60,1.30),(6.60,1.12),(.95,1.02)],-1.62,1.62)
    for y in(-1.45,1.12): box(m,2.0,6.1,y,y+.36,zt,zt+.19)   # ящики на полках
    box(m,4.55,6.35,-.98,.98,zt,zt+.07); 
    for i in range(9): box(m,4.75+i*.17,4.84+i*.17,-.86,.86,zt+.07,zt+.10,'d')
    for y in(-.62,.62): cyly(m,6.92,1.24,y-.44,y+.44,.29,.29,'p',22)
    cyly(m,6.74,.78,-1.5,1.5,.11,.11,'o',12); box(m,.42,.52,-1.0,1.0,.78,.90,'d')
    part(m,5)
    for i in range(3):
        for j in range(9): 
            x=.52+i*.40; z=1.085+i*.40*.202; 
            if i==2 and 3<=j<=5: continue
            y=-1.35+j*.302; s=.202; v=[(x+a,y+b,z+a*s+c) for a in(0,.36) for b in(0,.275) for c in(0,.085)]; m.add(v,[[0,1,3,2],[4,6,7,5],[0,4,5,1],[2,3,7,6],[0,2,6,4],[1,5,7,3]],'p',0,1)
    part(m,10); box(m,1.55,1.80,-.18,.18,zt-.02,zt+.09,'d'); box(m,1.53,1.56,-.14,.14,zt+.01,zt+.08,'g')
    def side():
        part(m,4)
        for i in range(6): rw(m,1.35+i*.83,1.30,.405,.375,.36,6)
        rw(m,.72,1.30,.76,.27,.34,6); spk(m,6.05,1.30,.78,.31,.44)
        for i in range(3): cyly(m,2.1+i*1.35,.93,1.14,1.36,.11,.11,'d',12)
        part(m,3); track(m,tpath(.72,.76,.31,6.05,.78,.33,1.15,5.62,.03,[(4.8,1.06),(3.45,1.08),(2.1,1.07)]),1.33,.58)
        part(m,7); prism(m,[(.95,1.10),(1.05,.70),(6.3,.70),(6.42,1.12)],1.66,1.685,'d')
        part(m,5)
        for i in range(8): box(m,1.15+i*.44,1.55+i*.44,1.69,1.76,.74,1.08); 
    bothy(m,side)
    part(m,1); c=(3.05,0); 
    loft(m,[(1.78,.42,1.86,1.56,2.6),(1.95,.86,2.02,1.46,2.6),(2.35,1.16,2.13,zt-.02,2.5),(3.0,1.30,2.17,zt-.02,2.4),(3.6,1.22,2.13,zt-.02,2.4),(4.1,.95,2.02,zt,2.4),(4.42,.55,1.86,1.52,2.4),(4.5,.3,1.78,1.60,2.4)],'p',40,22)
    cylz(m,3.55,.52,2.02,2.27,.40,.36); cylz(m,3.42,-.52,2.02,2.18,.33,.30); box(m,4.30,5.0,-.85,.85,1.58,1.95,'o')
    part(m,10); box(m,2.55,2.95,-.72,-.42,2.10,2.30,'d'); box(m,2.53,2.56,-.68,-.46,2.14,2.27,'g'); cyly(m,2.35,1.98,.52,.86,.19,.19,'d',16); box(m,3.12,3.24,.34,.70,2.24,2.34,'g')
    part(m,5)
    for s in(-1,1):
        for i in range(6):
            a=.30+i*.27; r=1.30+.14*math.sin(a); x=3.05-math.cos(a)*r*1.12; y=s*math.sin(a)*r*.98; 
            for k in range(2):
                q=np.array([[-.17,-.13],[.17,-.13],[.17,.13],[-.17,.13]]); R=np.array([[math.sin(a),s*math.cos(a)],[-s*math.cos(a),math.sin(a)]]); w=q@R.T+[x,y]; o=np.array([-math.cos(a),s*math.sin(a)])*.0; slab(m,w,1.58+k*.24,w-np.array([-math.cos(a),s*math.sin(a)])*.10,1.58+k*.24+.20)
    part(m,6); cylz(m,3.55,.52,2.27,2.36,.10,.10,'d',12); tube(m,3.75,2.55,.045,.038,.52,2.47,'d',12); box(m,3.45,4.0,.44,.60,2.38,2.55,'d'); box(m,3.55,3.8,.62,.84,2.34,2.56,'o')
    for s in(-1,1): smoke(m,2.45+(.25 if s>0 else 0),s*1.02,1.98,4 if s>0 else 3,s*.06,.14)
    strut(m,(4.2,-.75,1.95),(4.3,-.82,3.6),.012,'d',6)
    gun(m,2.0,5.55,1.74,.085,.0625,.56); m.meta=dict(gun=(-1.5,0,1.74),turret=(3,0,2.1),driver=(1.45,0,1.2)); return m
def leo():
    m=M(); zt=1.52; part(m,0)
    prism(m,[(.75,.54),(.12,1.02),(.16,1.14),(1.95,zt),(6.75,zt),(7.45,1.48),(7.50,1.05),(7.2,.62),(1.2,.54)],-1.08,1.08); prism(m,[(.35,1.10),(.40,1.20),(1.95,zt+.005),(7.45,zt-.02),(7.48,1.08)],-1.70,1.70)
    box(m,5.1,7.3,-1.35,1.35,zt,zt+.05); 
    for s in(-.78,.78): cylz(m,6.35,s,zt+.05,zt+.10,.52,.52,'d',30); cylz(m,6.35,s,zt+.10,zt+.12,.12,.12,'p',12)
    for i in range(6): box(m,5.2+i*.1,5.25+i*.1,-1.1,1.1,zt+.05,zt+.08,'d')
    for i in range(2): box(m,7.50,7.53,-.95+i*1.0,-.05+i*1.0,1.08,1.42,'d')
    part(m,10); box(m,1.75,2.05,.42,.80,zt,zt+.08,'d'); box(m,1.73,1.76,.46,.76,zt+.02,zt+.07,'g')
    def side():
        part(m,4)
        for i in range(7): rw(m,1.45+i*.795,1.38,.385,.35,.40,8)
        rw(m,.70,1.38,.78,.28,.36,8); spk(m,6.95,1.38,.72,.30,.50)
        part(m,3); track(m,tpath(.70,.78,.32,6.95,.72,.34,1.25,6.35,.03,[(5.8,1.05),(4.0,1.07),(2.2,1.08)]),1.38,.635,.18)
        part(m,7)
        for i in range(3): box(m,.62+i*.86,1.44+i*.86,1.72,1.84,.62,1.32)
        box(m,3.22,7.1,1.72,1.75,.72,1.30,'d')
    bothy(m,side)
    part(m,1); b=[(1.85,.55),(2.25,1.28),(3.3,1.42),(5.6,1.38),(6.05,1.30),(6.05,-1.30),(5.6,-1.38),(3.3,-1.42),(2.25,-1.28),(1.85,-.55)]; t=[(1.98,.55),(2.35,1.2),(3.3,1.36),(5.6,1.32),(6.02,1.24),(6.02,-1.24),(5.6,-1.32),(3.3,-1.36),(2.35,-1.2),(1.98,-.55)]; slab(m,b,1.62,t,2.32); cylz(m,3.35,0,zt,1.64,1.05,1.05,'d',34)
    for s in(-1,1): # клинья А5
        P=np.array([(1.10,s*.42,1.92),(1.86,s*.42,2.34),(1.86,s*.42,1.56),(1.72,s*1.24,1.94),(2.42,s*1.36,2.34),(2.42,s*1.36,1.60)]); m.add(P,[[0,1,4,3],[0,3,5,2],[1,2,5,4],[0,2,1],[3,4,5]],'p',0,1)
    cylz(m,3.9,.62,2.32,2.42,.38,.36); cylz(m,3.9,-.62,2.32,2.38,.34,.32); box(m,6.05,6.45,-1.1,1.1,1.75,2.15,'o')
    part(m,10); box(m,2.35,2.95,.25,.72,2.32,2.52); box(m,2.33,2.36,.32,.66,2.36,2.49,'g'); cylz(m,3.35,.15,2.32,2.72,.17,.17,'p',18); box(m,3.17,3.20,.05,.25,2.48,2.66,'g')
    part(m,6); tube(m,4.3,3.15,.035,.03,-.62,2.62,'d',10); box(m,3.9,4.45,-.70,-.54,2.54,2.68,'d'); strut(m,(3.9,-.62,2.4),(3.95,-.62,2.55),.03)
    for s in(-1,1):
        for k in range(2): smoke(m,4.65,s*1.40,1.95+k*.17,4,0,.15,'d',.7)
    for s in(-1,1): strut(m,(5.9,s*1.15,2.3),(5.98,s*1.2,3.9),.012,'d',6)
    gun(m,2.05,5.30,1.98,.082,.06,.42); part(m,2); box(m,1.55,2.1,-.40,.40,1.72,2.24); m.meta=dict(gun=(-1.4,0,1.98)); return m
def abrams():
    m=M(); zt=1.48; part(m,0)
    prism(m,[(.80,.50),(.10,1.10),(.18,1.20),(2.45,zt),(5.3,zt),(5.45,1.62),(7.70,1.62),(7.80,1.45),(7.62,.72),(7.3,.52)],-1.02,1.02); prism(m,[(.42,1.16),(.50,1.24),(2.45,zt+.005),(5.3,zt+.005),(5.45,1.625),(7.72,1.625),(7.78,1.12)],-1.74,1.74)
    for i in range(12): box(m,7.78,7.80,-1.25+i*.21,-1.10+i*.21,1.05,1.45,'d')
    for i in range(3): box(m,5.75+i*.6,6.2+i*.6,-1.2,1.2,1.625,1.66)
    part(m,10); box(m,2.10,2.45,-.32,.32,zt-.06,zt+.07,'d'); box(m,2.08,2.11,-.28,.28,zt-.03,zt+.04,'g')
    def side():
        part(m,4)
        for i in range(7): rw(m,1.48+i*.80,1.42,.375,.335,.40,8)
        rw(m,.75,1.42,.80,.28,.36,8); spk(m,7.02,1.42,.74,.31,.52)
        part(m,3); track(m,tpath(.75,.80,.32,7.02,.74,.35,1.30,6.45,.03,[(5.9,1.06),(4.0,1.08),(2.2,1.08)]),1.42,.635,.19)
        part(m,7)
        for i in range(7): box(m,.72+i*.93,1.62+i*.93,1.76,1.82 if i<3 else 1.79,.70,1.30)
    bothy(m,side)
    part(m,1); b=[(1.72,.30),(2.05,1.38),(4.0,1.72),(6.55,1.62),(6.55,-1.62),(4.0,-1.72),(2.05,-1.38),(1.72,-.30)]; t=[(2.55,.30),(2.75,1.02),(4.1,1.36),(6.52,1.36),(6.52,-1.36),(4.1,-1.36),(2.75,-1.02),(2.55,-.30)]; slab(m,b,1.60,t,2.36); cylz(m,3.55,0,zt-.02,1.62,1.08,1.08,'d',34)
    for y in(-1.0,-.05): box(m,5.35,6.45,y,y+.92,2.36,2.40)       # вышибные панели
    cylz(m,4.35,.60,2.36,2.56,.42,.38); cylz(m,4.45,-.62,2.36,2.42,.38,.36); box(m,6.55,7.10,-1.3,1.3,1.70,2.10,'o')
    for s in(-1,1): box(m,4.4,6.4,s*1.66-(.0 if s>0 else .22),s*1.66+(.22 if s>0 else 0),1.72,2.12,'o')
    part(m,10); box(m,2.85,3.40,.42,.98,2.34,2.62); box(m,2.83,2.86,.48,.92,2.38,2.58,'g'); cylz(m,3.55,-.50,2.36,2.80,.20,.19,'p',20); box(m,3.33,3.36,-.62,-.38,2.54,2.74,'g')
    part(m,6); tube(m,4.55,3.35,.045,.036,.60,2.80,'d',12); box(m,4.25,4.85,.50,.70,2.70,2.88,'d'); strut(m,(4.4,.6,2.56),(4.45,.6,2.72),.05); tube(m,4.7,3.75,.03,.025,-.62,2.60,'d',10); box(m,4.45,4.95,-.70,-.54,2.52,2.66,'d')
    for s in(-1,1):
        for k in range(2): smoke(m,3.35,s*1.60,1.95+k*.17,3,0,.17,'d',.7)
    for s in(-1,1): strut(m,(6.3,s*1.2,2.36),(6.4,s*1.25,4.0),.012,'d',6)
    gun(m,2.15,5.25,1.96,.080,.06,.44); part(m,2); box(m,1.62,2.5,-.36,.36,1.68,2.24); m.meta=dict(gun=(-1.4,0,1.96)); return m
def truckw(m,x,y,r=.62,w=.38):
    cyly(m,x,r,y-w/2,y+w/2,r,r,'t',28); cyly(m,x,r,y+w*.30,y+w*.52,r*.56,r*.50,'p',20); cyly(m,x,r,y+w*.46,y+w*.60,r*.22,r*.18,'p',14)
    for i in range(18): a=2*math.pi*i/18; box(m,x+math.cos(a)*r*1.0-.05,x+math.cos(a)*r*1.0+.05,y-w*.48,y+w*.48,r+math.sin(a)*r*1.0-.02,r+math.sin(a)*r*1.0+.02,'t')
def pantsir():
    m=M(); part(m,0); box(m,.9,9.9,-.55,.55,.95,1.22,'d')
    prism(m,[(.18,.95),(.10,1.55),(.34,2.72),(.62,2.86),(2.42,2.86),(2.52,1.10),(2.52,.95)],-1.24,1.24); box(m,.02,.30,-1.25,1.25,.70,1.12)
    for s in(-1,1): box(m,.05,.09,s*.85-.2,s*.85+.2,.80,1.0,'m')
    part(m,10); prism(m,[(.14,1.80),(.30,2.60),(.315,2.60),(.155,1.80)],-1.05,1.05,'g')
    for s in(-1,1): prism(m,[(.62,1.85),(.70,2.62),(1.35,2.62),(1.40,1.85)],s*1.245,s*1.255,'g')
    part(m,0); prism(m,[(2.72,1.22),(2.72,2.10),(9.9,2.10),(9.9,1.22)],-1.24,1.24); box(m,8.35,9.88,-1.22,1.22,2.10,2.62)
    for i in range(6): box(m,2.9+i*.9,3.68+i*.9,-1.27,-1.24,1.30,2.0,'d')
    def side():
        part(m,4)
        for x in(1.45,3.35,7.15,8.55): truckw(m,x,1.05)
    bothy(m,side)
    part(m,1); C=6.0; cylz(m,C,0,2.10,2.32,1.05,1.0,'d',34); slab(m,[(C-1.0,.72),(C+1.25,.80),(C+1.25,-.80),(C-1.0,-.72)],2.32,[(C-.62,.62),(C+1.15,.70),(C+1.15,-.70),(C-.62,-.62)],3.50)
    for s in(-1,1): box(m,C-.35,C+.35,s*.72-(0 if s>0 else .36),s*.72+(.36 if s>0 else 0),2.75,3.15)
    part(m,9); a=np.linspace(0,2*math.pi,24,endpoint=False); cyl0=lambda x0,x1,r,z,g:tube(m,x0,x1,r,r,0,z,g,28,None,'k',None,1)
    tube(m,C-.72,C-1.02,.44,.50,0,2.92,'d',30,None,'k',None,1); 
    v=[(C+.95+.02*q,yy,zz) for q in(0,6) for yy in(-.72,.72) for zz in(3.62,4.32)]; m.add(v,[[0,1,3,2],[4,6,7,5],[0,4,5,1],[2,3,7,6],[0,2,6,4],[1,5,7,3]],'p',0,1); cylz(m,C+1.0,0,3.50,3.64,.16,.16,'d',14)
    part(m,10); box(m,C-.75,C-.45,.18,.55,3.50,3.80); box(m,C-.77,C-.74,.22,.51,3.55,3.76,'g')
    for s in(-1,1):
        part(m,8)
        for i in range(2):
            for j in range(3): y=s*(1.18+j*.215); z=3.02+i*.22; tube(m,C+1.75,C-1.55,.098,.098,y,z,'p',14); tube(m,C-1.55,C-1.62,.098,.080,y,z,'d',14,None,'k',None,1)
        box(m,C-.9,C-.75,s*1.40-.36,s*1.40+.36,2.90,3.38); box(m,C+.9,C+1.05,s*1.40-.36,s*1.40+.36,2.90,3.38)
        part(m,2)
        for z in(2.62,2.76): tube(m,C-.3,C-3.05,.055,.036,s*.98,z,'d',14,.7,'k',.3)
        box(m,C-.55,C+.95,s*.98-.14,s*.98+.14,2.50,2.88)
    m.meta=dict(gun=(C-2.6,.98,2.7),radar=(C-1.0,0,2.92)); return m
def tung():
    m=M(); zt=1.72; part(m,0)
    prism(m,[(.75,.55),(.15,1.05),(.25,1.22),(1.55,zt),(7.45,zt),(7.75,1.45),(7.55,.75),(7.2,.52)],-1.12,1.12); prism(m,[(.45,1.12),(.55,1.24),(1.55,zt+.005),(7.45,zt+.005),(7.70,1.12)],-1.68,1.68); 
    for i in range(8): box(m,5.9+i*.16,5.98+i*.16,-1.1,1.1,zt,zt+.05,'d')
    part(m,10); box(m,1.35,1.62,-.95,-.55,zt-.02,zt+.10,'d'); box(m,1.33,1.36,-.92,-.58,zt+.01,zt+.08,'g')
    def side():
        part(m,4)
        for i in range(6): rw(m,1.45+i*.95,1.36,.39,.36,.38,6)
        rw(m,.72,1.36,.80,.28,.34,6); spk(m,6.98,1.36,.80,.31,.44)
        part(m,3); track(m,tpath(.72,.80,.32,6.98,.80,.33,1.3,6.3,.03,[(5.6,1.08),(3.9,1.10),(2.2,1.09)]),1.38,.58)
    bothy(m,side)
    part(m,1); C=3.75; cylz(m,C,0,zt,zt+.18,1.25,1.2,'d',34); slab(m,[(C-1.15,.62),(C-.4,.98),(C+1.7,1.0),(C+1.7,-1.0),(C-.4,-.98),(C-1.15,-.62)],zt+.18,[(C-.70,.55),(C-.2,.85),(C+1.62,.9),(C+1.62,-.9),(C-.2,-.85),(C-.70,-.55)],zt+1.45)
    part(m,9); tube(m,C-1.02,C-1.22,.36,.50,0,zt+.82,'p',32,None,'k',None,1); tube(m,C-1.22,C-1.48,.04,.03,0,zt+.82,'d',10,None,'k',None,1)
    th=np.linspace(-.62,.62,9); 
    for a,b in zip(th[:-1],th[1:]):
        P=[]; 
        for t in(a,b):
            for r in(1.0,1.04):
                for z in(zt+1.75,zt+2.45): P.append((C+2.35-math.cos(t)*r,math.sin(t)*r*1.35,z))
        m.add(P,[[0,1,3,2],[4,6,7,5],[0,4,5,1],[2,3,7,6],[0,2,6,4],[1,5,7,3]],'p',0,1)
    cylz(m,C+1.45,0,zt+1.45,zt+1.8,.12,.12,'d',12); strut(m,(C+1.45,0,zt+1.7),(C+.95,0,zt+2.05),.05)
    part(m,10); box(m,C-.55,C-.2,.35,.72,zt+1.45,zt+1.72); box(m,C-.57,C-.54,.39,.68,zt+1.49,zt+1.68,'g')
    for s in(-1,1):
        part(m,2)
        for z in(zt+.78,zt+.94): tube(m,C-.1,C-2.95,.055,.036,s*1.32,z,'d',14,.7,'k',.3); tube(m,C-2.95,C-3.2,.055,.075,s*1.32,z,'d',14,.7,'k',.2)
        box(m,C-.45,C+1.1,s*1.32-.17,s*1.32+.17,zt+.64,zt+1.08); box(m,C,C+.6,s*.9-.3,s*.9+.3,zt+.72,zt+1.0,'d')
        part(m,8)
        for i in range(2):
            for j in range(2): y=s*(1.32+(j-.5)*.24); z=zt+.24+i*.23; tube(m,C+1.05,C-1.55,.105,.105,y,z,'p',14); tube(m,C-1.55,C-1.62,.105,.085,y,z,'d',14,None,'k',None,1)
    m.meta=dict(gun=(C-2.8,1.32,zt+.86),radar=(C-1.2,0,zt+.82)); return m
T=dict(t72=(t72,'4e5a3a,2f3a2c,8a7a55',2.4),leo=(leo,'4a5a3c,5a4632,26292a',2.6),abrams=(abrams,'b09a74',3),pantsir=(pantsir,'5b6744,33402e,8f8260',2.8),tung=(tung,'4f5c3b,33402e',2.8))
def paintt(B,cols,sc,seed):
    from paint import hx,waves; from mesh import GI; import cv2
    mk=B['mk']; o=B['map'][mk]; p=o[:,:3].astype(float); n=o[:,3:6]; g=B['g'][mk]; a=B['ao'][mk]; pt=B['pt'][mk]; C=[hx(c) for c in cols.split(',')]; N=len(p); col=np.tile(C[0],(N,1)); 
    for i,c in enumerate(C[1:]): w=waves(p*[1,1,.8],sc,seed+i*31); t=np.clip((w-(.15 if i==0 else .55))/.03*.5+.5,0,1)[:,None]; col=col*(1-t)+c*t
    for k,c in dict(k='101113',m='7d8084',d='2b2f31',o='5a5a40',t='1b1c1d',b='3a342e',f='3a3e40').items(): col[g==GI[k]]=hx(c)
    dust=np.clip(1-(p[:,2]-.05)/1.25,0,1)**1.5; w2=waves(p,.55,seed+9); w3=waves(p*[1,1,.15],.16,seed+5); k=np.clip(dust*(.62+.3*w2),0,.75)*(g!=GI['g']); col=col*(1-k[:,None])+hx('8b7a5e')*k[:,None]*.9; k=1+.045*w2+.035*w3; col=col*k[:,None]; up=np.clip(n[:,2],0,1); col*= (1+.05*up)[:,None]
    col=col*(.22+.78*a**1.35)[:,None]; R=mk.shape[0]; im=np.zeros((R,R,3),np.float32); im[mk]=np.clip(col,0,1); m=mk.astype(np.uint8); blur=im.copy(); w=m.astype(np.float32)
    for _ in range(6): b=cv2.blur(blur*w[...,None],(5,5)); c=cv2.blur(w,(5,5)); e=(c>1e-4)&(w==0); blur[e]=b[e]/c[e][:,None]; w[e]=1
    blur[w==0]=np.median(im[mk],0); return (blur*255+.5).astype(np.uint8)
if __name__=='__main__':
    from mesh import build,export; from PIL import Image; import time; os.makedirs('o3/v',exist_ok=True)
    for k in sys.argv[1].split(','):
        t0=time.time(); f,c,sc=T[k]; m=f(); B=build(m,1024 if len(sys.argv)<3 else int(sys.argv[2]),56); r=export(B,f'o3/v/{k}.bin',dict(A=m.meta)); im=paintt(B,c,sc,sum(map(ord,k))); Image.fromarray(im).save(f'o3/v/{k}.webp',quality=82,method=5); print(k,r,round(time.time()-t0))

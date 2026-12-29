# Начинка ракет второго поколения: платы с деталями, головка, привод рулей, двигатель, генератор, стыки отсеков. Ось вдоль x.
from g import *; from sys_ import many,rev,T4,bx; from x25 import turn,XA
CLR.update(copper=(.52,.20,.075),pcb=(.030,.075,.040),pcb2=(.150,.085,.030),grain=(.105,.074,.052),rosin=(.055,.050,.045),wred=(.45,.03,.025),wblu=(.03,.09,.30),wyel=(.60,.42,.04),wwht=(.55,.55,.52),wgrn=(.03,.20,.07),cer=(.42,.40,.36),mlt=(.30,.035,.020),gold=(.62,.42,.12))
RGH.update(copper=.32,pcb=.42,pcb2=.45,grain=.48,rosin=.55,wred=.5,wblu=.5,wyel=.5,wwht=.5,wgrn=.5,cer=.4,mlt=.35,gold=.25); MET.update(copper=.95,gold=.95)
class Acc:
    """много мелочи одной сеткой на каждый материал"""
    def __init__(s,part): s.p=part; s.d={}
    def put(s,mat,geo,M,cap=None):
        V,F,c=s.d.setdefault((mat,cap),([],[],None)); R=np.array(M); q=np.array(geo[0],float)@R[:3,:3].T+R[:3,3]; o=len(V); V+=q.tolist(); F+=[tuple(i+o for i in f) for f in geo[1]]
    def done(s,smooth=32): return [add(mesh(V,F,merge=0),s.p,m,smooth=smooth,cap=c) for (m,c),(V,F,_) in s.d.items()]
_B=lambda a,b,c:([(x*a/2,y*b/2,z*c/2) for x in(-1,1) for y in(-1,1) for z in(-1,1)],[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)])
def rev0(prof,n=14):
    """тело вращения по замкнутому профилю, без крышек"""
    V=[];F=[]; m=len(prof)
    for x,r in prof: V+=[(x,r*math.cos(2*PI*i/n),r*math.sin(2*PI*i/n)) for i in range(n)]
    return V,[(k*n+i,k*n+(i+1)%n,((k+1)%m)*n+(i+1)%n,((k+1)%m)*n+i) for k in range(m) for i in range(n)]
RX=lambda a:Matrix.Rotation(a,4,'X')
def boards(part,X,rf,seed=2,mat='pcb',harness=True):
    """пакет круглых плат в алюминиевых ободах: детали с двух сторон, стойки, жгут с вязкой"""
    rg=np.random.default_rng(seed); A=Acc(part); X=list(X)
    for ix,x in enumerate(X):
        r=rf(x)-.0065; e=min(1.25,max(.62,r/.075)); m=mat if rg.random()<.72 else 'pcb2'; cyl(part,m,(x,0,0),r-.002,.0018,'x',n=44,bev=0,cap='pcb'); lathe(part,'alu',[(x-.0034,r-.0042),(x-.0034,r),(x+.0034,r),(x+.0034,r-.0042)],n=44,shut=True,cap='steelcut')
        # дорожки: тонкие кольца олова
        lathe(part,'gold',[(x+.00095,r*.62),(x+.00112,r*.62),(x+.00112,r*.62+.0008),(x+.00095,r*.62+.0008)],n=30,shut=True)
        gap=min((abs(x-b) for b in X if b!=x),default=.03); H=min(.013,gap*.36); used=[]
        for side in(1,-1):
            k=0; want=int((13+r*220)*(1 if side>0 else .45))
            for _ in range(want*7):
                if k>=want: break
                a=rg.uniform(0,2*PI); q=math.sqrt(rg.uniform(.02,.80))*r; y,z=q*math.cos(a),q*math.sin(a); t=rg.choice(['can','res','res','cer','chip','el','dio','trim'],p=[.18,.17,.17,.14,.12,.10,.08,.04]); s={'can':.0046,'res':.0062,'cer':.0040,'chip':.0072,'el':.0050,'dio':.0042,'trim':.0055}[t]*e
                if any((y-u)**2+(z-w)**2<(s+v)**2*.72 and sd==side for u,w,v,sd in used) or q+s>r-.005: continue
                used.append((y,z,s,side)); k+=1; M=T4(x+side*.0009,y,z)@RX(rg.uniform(0,PI))@(Matrix.Identity(4) if side>0 else Matrix.Rotation(PI,4,'Y')); L=lambda a,b,c:M@Matrix.Translation((a,b,c)); side_=Matrix.Rotation(PI/2,4,'Z')
                if t=='can': A.put('steel',rev([(0,s),(.0008*e,s),(.0008*e,s*.86),(min(H,.0062*e),s*.86),(min(H,.0066*e),s*.74)],10),M)
                elif t=='res': A.put(rg.choice(['mlt','wgrn','wblu','cer']),rev([(-s*.75,s*.18),(-s*.62,s*.34),(s*.62,s*.34),(s*.75,s*.18)],7),L(s*.42,0,0)@side_); A.put('steel',rev([(-s*1.15,.00035),(s*1.15,.00035)],3),L(s*.42,0,0)@side_)
                elif t=='cer': A.put('orange' if rg.random()<.5 else 'cer',rev([(-.0011*e,s*.75),(-.0006*e,s),(.0006*e,s),(.0011*e,s*.75)],10),L(s*1.05,0,0)@side_)
                elif t=='chip': A.put('black',_B(.0032*e,s*1.7,s*.95),L(.0019*e,0,0)); A.put('gold',_B(.0005,s*.9,s*.62),L(.0037*e,0,0)); [A.put('steel',_B(.0026*e,.0008,.0006),L(.0010*e,s*(-.7+.28*i),s*.56*g_)) for i in range(5) for g_ in(1,-1)]
                elif t=='el': h=min(H,.0105*e); A.put('capb',rev([(0,s*.90),(.0008,s),(h-.0010,s),(h,s*.88)],11),M); A.put('steel',rev([(h-.0002,s*.70),(h+.0002,s*.70)],7),M)
                elif t=='dio': A.put('black',rev([(-s*.55,s*.30),(s*.55,s*.30)],8),L(s*.35,0,0)@side_); A.put('steel',rev([(s*.30,s*.32),(s*.42,s*.32)],8),L(s*.35,0,0)@side_)
                else: A.put('wblu',_B(.0052*e,s*1.2,s*1.2),L(.0027*e,0,0)); A.put('brass',rev([(0,s*.28),(.0010,s*.28)],8),L(.0053*e,0,0))
    a,b=X[0],X[-1]
    if len(X)>1:
        for t in(PI*.5,PI*1.17,PI*1.83): r=min(rf(a),rf(b))-.0135; A.put('steel',rev([(a-.006,.0016),(b+.006,.0016)],8),T4(0,r*math.cos(t),r*math.sin(t))); [A.put('brass',rev([(x+.0040,.0030),(x+.0080,.0030)],6),T4(0,r*math.cos(t),r*math.sin(t))) for x in X]
        if harness: loom(part,[(q,rf(q)-.0105) for q in np.linspace(a-.010,b+.010,max(4,len(X)+2))],PI*1.5+.33,min(.0052,rf(a)*.075)*1.0)
    A.done()
def loom(part,P,a,R,n=7,tie=.024):
    """жгут: провода цветной связкой и вязка ниткой. P=[(x, радиус)]"""
    c=['wwht','wred','wblu','wwht','wyel','wgrn','wwht']; w=R*.36
    for i in range(n):
        t=2*PI*i/6; u,v=(0,0) if i==6 else (R*.66*math.cos(t),R*.66*math.sin(t)); tube(part,c[i%7],[(x,(r+u)*math.cos(a)-v*math.sin(a),(r+u)*math.sin(a)+v*math.cos(a)) for x,r in P],w,n=6)
    x0,x1=P[0][0],P[-1][0]; k=max(1,int((x1-x0)/tie)); many(part,'rosin',rev([(-.0011,R*1.05),(.0011,R*1.05)],12),[T4(x,np.interp(x,[p[0] for p in P],[p[1] for p in P])*math.cos(a),np.interp(x,[p[0] for p in P],[p[1] for p in P])*math.sin(a)) for x in np.linspace(x0+.008,x1-.008,k)])
def joint(part,x,r,w=.020,t=.0052,n=12):
    """стык отсеков изнутри: два кольца, замок и винты"""
    lathe(part,'alu',[(x-w,r-.0002),(x-w,r-t*.55),(x-w*.55,r-t),(x+w*.55,r-t),(x+w,r-t*.55),(x+w,r-.0002)],n=64,shut=True,cap='steelcut'); many(part,'steel',rev([(-.0016,.0026),(.0004,.0026)],6),[T4(x+s*w*.30,(r-t)*math.cos(a),(r-t)*math.sin(a))@RX(a)@Matrix.Rotation(PI/2,4,'Z') for s in(1,-1) for a in np.linspace(.1,.1+2*PI,n,endpoint=False)])
def wall(part,x,r,ri=0,t=.0055,holes=0,n=8,mat='alu'):
    """перегородка с бортиком, винтами и облегчениями"""
    lathe(part,mat,[(x,ri),(x,r),(x+t*2.2,r),(x+t*2.2,r-.0022),(x+t,r-.0032),(x+t,ri)] if ri else [(x,0),(x,r),(x+t*2.2,r),(x+t*2.2,r-.0022),(x+t,r-.0032),(x+t,0)],n=60,shut=bool(ri),cap='steelcut')
    many(part,'steel',rev([(x-.0016,.0030),(x+.0003,.0030)],8),[T4(0,(r-.0075)*math.cos(a),(r-.0075)*math.sin(a)) for a in np.linspace(.2,.2+2*PI,n,endpoint=False)])
    if holes: rm=(max(ri,.004)+r)*.5; many(part,'black',rev([(x-.0002,r*.13),(x+.00005,r*.13)],16),[T4(0,rm*math.cos(a),rm*math.sin(a)) for a in np.linspace(0,2*PI,holes,endpoint=False)])
def seeker(x,r,part='seek',back=None):
    """головка: зеркало на гироскопе, вторичное зеркало, приёмник, катушки, рама"""
    lathe(part,'mirror',[(x,r*.70),(x+.05*r,r*.74),(x+.13*r,r*.60),(x+.21*r,r*.40),(x+.26*r,r*.20),(x+.18*r,r*.20),(x+.12*r,r*.40),(x+.05*r,r*.58)],n=56,shut=True,cap='brass'); lathe(part,'steel2',[(x-.03*r,r*.745),(x-.03*r,r*.80),(x+.30*r,r*.80),(x+.30*r,r*.70),(x+.24*r,r*.70),(x+.14*r,r*.745)],n=56,shut=True,cap='steelcut')
    cyl(part,'mirror',(x-.42*r,0,0),r*.17,.05*r,'x',n=30); cyl(part,'black',(x-.47*r,0,0),r*.18,.06*r,'x',n=30); [tube(part,'steel',[(x-.44*r,r*.17*math.cos(a),r*.17*math.sin(a)),(x-.01*r,r*.76*math.cos(a),r*.76*math.sin(a))],.0009+.006*r,n=7) for a in(.5,.5+2*PI/3,.5+4*PI/3)]
    lathe(part,'black',[(x+.02*r,r*.115),(x+.02*r,r*.15),(x+.30*r,r*.17),(x+.30*r,r*.13)],n=28,shut=True); cyl(part,'gold',(x+.36*r,0,0),r*.13,.10*r,'x',n=26,cap='brass'); bx(part,'sensor',(x+.29*r,-.05*r,-.05*r),(x+.31*r,.05*r,.05*r),.0002)
    # ротор гироскопа с магнитом и катушки вокруг
    lathe(part,'steel2',[(x+.40*r,r*.16),(x+.40*r,r*.52),(x+.52*r,r*.60),(x+.78*r,r*.60),(x+.84*r,r*.50),(x+.84*r,r*.16)],n=52,shut=True,cap='steelcut'); lathe(part,'wred',[(x+.55*r,r*.602),(x+.55*r,r*.625),(x+.75*r,r*.625),(x+.75*r,r*.602)],n=52,shut=True)
    for u in(.42,.60,.78): lathe(part,'copper',[(x+u*r,r*.715),(x+u*r,r*.83),(x+(u+.12)*r,r*.83),(x+(u+.12)*r,r*.715)],n=52,shut=True,cap='brass')
    lathe(part,'alu',[(x+.34*r,r*.84),(x+.34*r,r*.93),(x+1.02*r,r*.93),(x+1.02*r,r*.14),(x+.94*r,r*.14),(x+.94*r,r*.84)],n=56,shut=True,cap='steelcut'); many(part,'steel',rev([(x+1.02*r,r*.045),(x+1.06*r,r*.045)],8),[T4(0,r*.62*math.cos(a),r*.62*math.sin(a)) for a in np.linspace(0,2*PI,6,endpoint=False)])
    [cyl(part,'steel',(x+.62*r,r*.675*math.cos(a),r*.675*math.sin(a)),r*.05,r*.12,rot=(a-PI/2,0,0),n=12,bev=0) for a in(0,PI/2,PI,3*PI/2)]
def steer(part,x,r,n=4,l=.09):
    """привод рулей: газовые цилиндры со штоками, качалки, валы в подшипниках, кольцевой трубопровод и клапаны"""
    for a in XA[:n]:
        turn(cyl(part,'steel2',(x,0,r*.74),r*.095,r*.50,n=20,cap='steelcut'),a); turn(lathe(part,'steel',[(-.006,r*.095),(-.006,r*.17),(.006,r*.17),(.006,r*.095)],n=24,shut=True,rot=(0,PI/2,0),c=(x,0,r*.90)),a); turn(cyl(part,'gold',(x,0,r*.505),r*.11,.004,n=18),a)
        turn(cyl(part,'gearp',(x-l*1.05,-r*.24,r*.62),r*.135,l*1.05,'x',n=26,cap='gearp'),a); [turn(cyl(part,'steel2',(x-l*1.05+s*l*.50,-r*.24,r*.62),r*.155,l*.10,'x',n=8,bev=.0006),a) for s in(1,-1)]
        turn(tube(part,'chrome',[(x-l*.55,-r*.24,r*.62),(x-.006,-r*.24,r*.62)],r*.040,n=12),a); turn(box(part,'steel2',(x,-r*.13,r*.62),(r*.13,r*.34,r*.085),bev=.0010),a); turn(cyl(part,'steel',(x-.004,-r*.24,r*.62),r*.055,r*.14,n=12),a)
        turn(tube(part,'copper',[(x-l*1.62,-r*.10,r*.40),(x-l*1.50,-r*.22,r*.55),(x-l*1.50,-r*.24,r*.62)],r*.022,n=8),a); turn(cyl(part,'brass',(x-l*1.66,-r*.10,r*.40),r*.05,l*.10,'x',n=6,bev=0),a)
    lathe(part,'steel2',[(x-l*1.90,0),(x-l*1.90,r*.46),(x-l*1.72,r*.50),(x-l*1.62,r*.50),(x-l*1.62,0)],n=44,cap='steelcut'); many(part,'capb',rev([(x-l*1.62,r*.085),(x-l*1.30,r*.085),(x-l*1.28,r*.06)],14),[T4(0,r*.24*math.cos(a),r*.24*math.sin(a)) for a in(0,PI/2,PI,3*PI/2)])
    wall(part,x+l*.62,r*.985,r*.20,holes=4)
def motor(a,b,rr,t,bore,pts=5,part='mot'):
    """двигатель: стальной корпус, защита стенки, заряд со звездой, воспламенитель в корзинке, решётка"""
    k=t; lathe(part,'steel2',[(a,0),(a,rr*.62),(a+.012,rr*.80),(a+.030,rr*.95),(a+.050,rr),(b-.050,rr),(b-.030,rr*.96),(b-.010,rr*.82),(b,rr*.66),(b,bore*1.1),(b-k*1.3,bore*1.1),(b-k*1.4,rr*.62-k*.5),(b-.014-k*.3,rr*.80-k*.6),(b-.033,rr*.95-k*.9),(b-.052,rr-k),(a+.052,rr-k),(a+.033,rr*.94-k*.9),(a+.015+k*.3,rr*.78-k*.6),(a+k*1.4,rr*.58-k*.5),(a+k*1.4,0)],n=68,cap='steelcut',shut=True,smooth=40)
    x0,x1=a+.070,b-.064; n=pts*16; Rr=[]; ang=np.linspace(0,2*PI,n,endpoint=False)
    for x in(x0,x1): q=bore*(1.0+.95*np.clip(np.cos(pts*ang)*1.6-.15,0,1)**.8); Rr.append(np.stack([np.full(n,x),q*np.cos(ang),q*np.sin(ang)],1))
    ro=rr-k-.0040; Ro=[np.stack([np.full(n,x),ro*np.cos(ang),ro*np.sin(ang)],1) for x in(x0,x1)]; shell(part,'grain',Ro,Rr,'grain',smooth=30)
    lathe(part,'wwht' if rr<.07 else 'liner',[(a+.056,rr-k-.0008),(b-.056,rr-k-.0008),(b-.056,rr-k-.0036),(a+.056,rr-k-.0036)],n=64,shut=True,cap='rubber'); [lathe(part,'rubber',[(x,bore*1.98),(x,ro),(x+.0030,ro),(x+.0030,bore*1.98)],n=52,shut=True,cap='rubber') for x in(x0-.0034,x1+.0004)]
    # воспламенитель
    c0=a+k*1.4; cyl(part,'gold',(c0+.010,0,0),bore*.80,.018,'x',n=8,bev=.001,cap='brass'); lathe(part,'steel',[(c0+.019,bore*.86),(c0+.019,bore*.92),(x0-.008,bore*.92),(x0-.008,0),(x0-.0095,0),(x0-.0095,bore*.86)],n=36,shut=True,cap='steelcut'); L=x0-.010-c0-.022
    if L>.01: many(part,'black',rev([(-.0012,bore*.045),(.0012,bore*.045)],8),[T4(c0+.024+L*(i+.5)/4,bore*.92*math.cos(q),bore*.92*math.sin(q))@RX(q)@Matrix.Rotation(PI/2,4,'Z') for i in range(4) for q in np.linspace(i*.3,i*.3+2*PI,10,endpoint=False)]); rg=np.random.default_rng(4); many(part,'rosin',rev([(-bore*.09,bore*.10),(bore*.09,bore*.10)],8),[T4(rg.uniform(c0+.024,x0-.014),q*math.cos(w),q*math.sin(w),rg.uniform(0,3),rg.uniform(0,3)) for q,w in zip(np.sqrt(rg.uniform(0,1,46))*bore*.70,rg.uniform(0,2*PI,46))])
    [tube(part,m,[(a-.030,s*bore*.22,0),(c0+.004,s*bore*.22,0)],.0016,n=6) for s,m in((1,'wred'),(-1,'wwht'))]
    # решётка держит заряд перед соплом
    lathe(part,'steel',[(x1+.0060,ro*.90),(x1+.0060,ro),(x1+.0110,ro),(x1+.0110,ro*.90)],n=52,shut=True,cap='steelcut'); [turn(box(part,'steel',(x1+.0085,0,ro*.60),(.005,.004,ro*.66),bev=0),q) for q in np.linspace(0,2*PI,6,endpoint=False)]
def nozzle(part,x0,x1,rt,re,t=.004,mat='hot',c=(0,0,0),rot=(0,0,0)):
    """сопло: графитовое горло, пластиковая защита, стальной раструб с кольцом"""
    d=x1-x0; g=x0+d*.25; O=[]
    O.append(lathe(part,'steel2',[(x0,re*.98+t*.6),(g,rt+t*2.6),(x1-.004,re+t),(x1,re+t),(x1,re+t*.45),(g,rt+t*1.7),(x0,re*.98)],n=48,shut=True,cap='steelcut',smooth=50)); O.append(lathe(part,'brownf',[(g+d*.13,rt*1.10),(x1-.001,re),(x1-.001,re+t*.42),(g+d*.10,rt+t*1.66)],n=48,shut=True,cap='case',smooth=50)); O.append(lathe(part,'black',[(x0+.001,re*.90),(g,rt),(g+d*.125,rt*1.08),(g+d*.09,rt+t*1.6),(g,rt+t*1.6),(x0+.001,re*.97)],n=48,shut=True,cap='protector',smooth=50))
    for o in O: o.data.transform(Matrix.Translation(c)@Euler(rot).to_matrix().to_4x4())
def dynamo(part,x,y,z,r,l):
    """генератор в разрезе: пакет железа, медные обмотки, магнит на валу"""
    c=(x,y,z); lathe(part,'alu',[(-l/2,0),(-l/2,r),(l/2,r),(l/2,0),(l/2-.0022,0),(l/2-.0022,r-.0022),(-l/2+.0022,r-.0022),(-l/2+.0022,0)],c,n=36,shut=True,cap='steelcut'); lathe(part,'steel2',[(-l*.26,r*.50),(-l*.26,r-.0026),(l*.26,r-.0026),(l*.26,r*.50)],c,n=36,shut=True,cap='steelcut')
    for s in(1,-1): lathe(part,'copper',[(s*l*.27,r*.50),(s*l*.29,r*.86),(s*l*.40,r*.80),(s*l*.41,r*.56)],c,n=30,shut=True,cap='brass',smooth=60)
    cyl(part,'steel2',c,r*.44,l*.62,'x',n=26,cap='steelcut'); cyl(part,'steel',c,r*.13,l*1.24,'x',n=12)

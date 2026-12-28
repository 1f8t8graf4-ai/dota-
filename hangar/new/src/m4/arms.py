# Остальное оружие Су-25: Р-60М на рельсе, С-25О и С-25Л в контейнере, блок Б-13Л с С-13, блок УБ-32 с С-5, Х-29Л. Ось вдоль x, нос в нуле.
from g import *; from sys_ import many,rev,T4,bx; import x25
from x25 import turn,XA
CLR.update(oliv=(.105,.125,.055),oliv2=(.075,.090,.040),tubeg=(.175,.195,.188),ylw=(.70,.47,.05)); RGH.update(oliv=.55,oliv2=.6,tubeg=.45,ylw=.5)
class Hull:
    """корпус по точкам (x, радиус): секции с толщиной, винты, лючки"""
    def __init__(s,P): s.P=P
    def r(s,x): return float(np.interp(x,[p[0] for p in s.P],[p[1] for p in s.P]))
    def sec(s,part,mat,a,b,t=.004,n=64,cap='skin',**k):
        X=sorted(set([a,b]+[p[0] for p in s.P if a<p[0]<b])); Q=[(x,s.r(x)) for x in X]; return lathe(part,mat,Q+[(x,r-t) for x,r in Q[::-1]],n=n,shut=True,cap=cap,smooth=k.pop('smooth',28),**k)
    def scr(s,part,x,n,rb=.0026,ph=0): r=s.r(x)+.0004; return many(part,'steel',rev([(-.0012,rb),(.0005,rb),(.0007,rb*.8)],8),[T4(x,r*math.cos(a),r*math.sin(a),0,0,0)@Euler((a,0,0)).to_matrix().to_4x4()@Matrix.Rotation(PI/2,4,'Z') for a in np.linspace(ph,ph+2*PI,n,endpoint=False)])
    def ring(s,part,x,w=.006,mat='dark'): r=s.r(x); return lathe(part,mat,[(x-w/2,r-.0066),(x+w/2,r-.0066),(x+w/2,r-.0045),(x-w/2,r-.0045)],n=64,shut=True)
    def band(s,part,mat,a,b,h=.0007): return lathe(part,mat,[(a,s.r(a)-.0012),(a+1e-4,s.r(a)+h),(b-1e-4,s.r(b)+h),(b,s.r(b)-.0012)],n=72,shut=True)
    def plate(s,part,mat,x0,x1,a0,a1,h=.0008): x25.cpatch(part,mat,x0,x1,math.radians(a0),math.radians(a1),h,r=s.r((x0+x1)/2))
def dome(part,x,r,t=.0030,mat='lens2'):
    A=np.linspace(0,PI/2*.94,9); g=[(x-r*math.sin(a),r*math.cos(a)) for a in A]+[(x-r,.002)]; return lathe(part,mat,[*g,*[(a+t,max(b-t,.0006)) for a,b in g[::-1]]],n=44,shut=True,cap='glasscut',smooth=60)
def warhead(part,a,b,rr,t,nose=.5,he='he'):
    """стальной стакан и заряд внутри с зазором"""
    k=t; L=min(.10,(b-a)*.35); lathe(part,'warsteel',[(a,0),(a,rr*nose),(a+L*.45,rr*(nose+1)/2+rr*.06),(a+L,rr),(b-.010,rr),(b,rr-.008),(b,0),(b-k,0),(b-k,rr-k),(a+L+.002,rr-k),(a+L*.45+k*.6,rr*(nose+1)/2+rr*.06-k*.9),(a+k*1.3,rr*nose-k*.5),(a+k*1.3,0)],n=56,cap='warsteel',shut=True)
    lathe(part,he,[(a+k*1.3+.0016,0),(a+k*1.3+.0016,rr*nose-k*.5-.0020),(a+L*.45+k*.6+.0006,rr*(nose+1)/2+rr*.06-k*.9-.0020),(a+L+.002,rr-k-.0020),(b-k-.004,rr-k-.0020),(b-k-.004,0)],n=56,cap='he')
def motor(a,b,rr,t,bore,pts=5,nz=None):
    """камера, заряд со звездой, воспламенитель; nz=(x конца, радиус горла, радиус среза)"""
    k=t; lathe('mot','steel2',[(a,0),(a,rr*.70),(a+.03,rr*.97),(a+.05,rr),(b-.05,rr),(b-.02,rr*.95),(b,rr*.72),(b,bore*1.05),(b-k,bore*1.05),(b-k*1.4,rr*.70-k*.5),(b-.022-k*.4,rr*.95-k),(b-.052,rr-k),(a+.052,rr-k),(a+.032+k*.4,rr*.97-k),(a+k*1.3,rr*.70-k*.5),(a+k*1.3,0)],n=60,cap='steelcut',shut=True)
    n=60; Rr=[];
    for x in(a+.075,b-.075): q=[(bore*1.55 if math.cos(pts*u)>.10 else bore) for u in np.linspace(0,2*PI,n,endpoint=False)]; Rr.append(np.array([(x,q[i]*math.cos(2*PI*i/n),q[i]*math.sin(2*PI*i/n)) for i in range(n)]))
    ro=rr-k-.0055; Ro=[np.array([(x,ro*math.cos(2*PI*i/n),ro*math.sin(2*PI*i/n)) for i in range(n)]) for x in(a+.075,b-.075)]; shell('mot','grain',Ro,Rr,'grain',smooth=30); lathe('mot','liner',[(a+.065,rr-k-.0012),(b-.065,rr-k-.0012),(b-.065,rr-k-.0040),(a+.065,rr-k-.0040)],n=52,shut=True,cap='rubber')
    cyl('mot','alu',(a+k*1.3+.018,0,0),bore*1.1,.026,'x',n=24,cap='frame'); cyl('mot','red',(a+k*1.3+.042,0,0),bore*.65,.018,'x',n=18)
def nozzle(part,x0,x1,rt,re,t=.004,mat='hot',c=(0,0,0),rot=(0,0,0)):
    o=lathe(part,mat,[(x0,re*.92),(x0+(x1-x0)*.25,rt),(x1,re),(x1,re+t),(x0+(x1-x0)*.25,rt+t*1.8),(x0,re*.92+t)],n=36,shut=True,cap='case',smooth=50); q=lathe(part,'black',[(x0+(x1-x0)*.24,0),(x0+(x1-x0)*.24,rt-.0006),(x0+(x1-x0)*.27,rt-.0006),(x0+(x1-x0)*.27,0)],n=24)
    for a in(o,q): a.data.transform(Matrix.Translation(c)@Euler(rot).to_matrix().to_4x4())
def seeker(x,r,part='seek'):
    """зеркало с приёмником на карданном подвесе и гироскоп"""
    lathe(part,'mirror',[(x,r*.72),(x+.05*r/.078,r*.74),(x+.20*r,r*.44),(x+.26*r,r*.18),(x+.16*r,r*.18),(x+.11*r,r*.44)],n=44,shut=True,cap='brass'); lathe(part,'steel',[(x-.02*r,r*.74),(x-.02*r,r*.80),(x+.14*r,r*.80),(x+.14*r,r*.74)],n=44,shut=True)
    lathe(part,'brass',[(x+.36*r,r*.14),(x+.86*r,r*.14),(x+.86*r,r*.42),(x+.75*r,r*.55),(x+.48*r,r*.55),(x+.36*r,r*.42)],n=40,shut=True,cap='brass'); bx(part,'sensor',(x+.28*r,-.10*r,-.10*r),(x+.32*r,.10*r,.10*r),.0004); cyl(part,'brass',(x-.45*r,0,0),r*.20,.16*r,'x',n=26,cap='brass'); [tube(part,'steel',[(x-.42*r,r*.20*math.cos(a),r*.20*math.sin(a)),(x,r*.74*math.cos(a),r*.74*math.sin(a))],.0012,n=6) for a in(0,2*PI/3,4*PI/3)]
def boards(part,X,rf,seed=2):
    rg=np.random.default_rng(seed)
    for x in X:
        r=rf(x)-.010; cyl(part,'pcb',(x,0,0),r,.0016,'x',n=40,bev=0,cap='pcb')
        for k in range(int(10+r*170)):
            a=rg.uniform(0,2*PI); q=rg.uniform(.15,.86)*r; y,z=q*math.cos(a),q*math.sin(a); s=rg.integers(0,4); e=min(1,r/.09)
            if s==0: cyl(part,'steel',(x+.006,y,z),.0042*e,.010,'x',n=10,bev=0)
            elif s==1: box(part,'black',(x+.0035,y,z),(.005,.010*e,.007*e),(rg.uniform(0,3),0,0),bev=0)
            elif s==2: cyl(part,'capb',(x+.0055,y,z),.0034*e,.009,'x',n=10,bev=0)
            else: box(part,'brass',(x+.004,y,z),(.006,.008*e,.008*e),(rg.uniform(0,3),0,0),bev=0)
def steer(part,x,r,n=4,l=.09):
    """рулевые машинки: цилиндр, качалка, вал под каждым рулём"""
    for a in XA[:n]: turn(cyl(part,'steel',(x,0,r*.78),r*.085,r*.42,n=16),a); turn(cyl(part,'gearp',(x-l,-r*.22,r*.64),r*.125,l*1.1,'x',n=20),a); turn(tube(part,'chrome',[(x-l*.45,-r*.22,r*.64),(x-.004,-r*.22,r*.64)],r*.045,n=10),a); turn(box(part,'steel',(x,-r*.12,r*.64),(.014,r*.34,.008),bev=.001),a)
    lathe(part,'alu',[(x-l*1.75,r*.22),(x-l*1.75,r*.93),(x-l*1.75+.008,r*.93),(x-l*1.75+.008,r*.22)],n=44,shut=True,cap='frame'); lathe(part,'alu',[(x+l*.55,r*.22),(x+l*.55,r*.93),(x+l*.55+.008,r*.93),(x+l*.55+.008,r*.22)],n=44,shut=True,cap='frame')
def beam(R0,X,part='apu',w=.045,h=.115,mat='railp',lug=(0,0),shoe=(0,0)):
    """пусковое устройство: балка с обтекателями на концах, направляющая и узлы подвески"""
    I=len(OBJ); prof=[(-w,.030),(-w,h-.022),(-w*.72,h),(w*.72,h),(w,h-.022),(w,.030),(w*.70,.022),(-w*.70,.022)]; R=[]; m=.03+h*.45
    for x,k in X: R.append(np.array([(x,a*k,m+(b-m)*k) for a,b in prof]))
    S=[np.column_stack([q[:,0]+(.010 if i==0 else -.010 if i==len(R)-1 else 0),q[:,1]*(1-.006/max(.006,abs(q[:,1]).max())),q[:,2].mean()+(q[:,2]-q[:,2].mean())*(1-.0055/max(.0055,np.ptp(q[:,2])/2))]) for i,q in enumerate(R)]; shell(part,mat,R,S,'skin',ends='shut',smooth=30)
    for s in(1,-1): bx(part,'steel',(shoe[0],s*w*.60-.005,.003),(shoe[1],s*w*.60+.005,.024),.0015); [cyl(part,'steel',(x,s*(w+.0002),z),.0052,.003,'y',n=8,bev=0) for x in np.linspace(shoe[0]+.05,shoe[1]-.05,5) for z in(.050,h-.034)]
    for x in lug: bx(part,'steel',(x-.040,-.030,h-.005),(x+.040,.030,h+.032),.005); cyl(part,'steel',(x,0,h+.026),.011,.078,'y',n=14)
    bx(part,'dark',(lug[0]+.30,-w-.0018,.048),(lug[0]+.40,w+.0018,.082),.003); bx(part,'brass',(lug[0]+.05,-w*.6,.050),(lug[1]-.05,w*.6,h-.03),.003,cap='brass')
    for o in OBJ[I:]: o.data.transform(Matrix.Translation((0,0,R0+.001)))
# ---------- Р-60М: 2,1 м, 120 мм, крыло 390
def r60():
    H=Hull([(.028,.0285),(.060,.0400),(.110,.0495),(.170,.0570),(.215,.0600),(2.055,.0600),(2.085,.0540)])
    dome('head',.030,.0290,.0022); H.sec('head','steel2',.0285,.048,.0030); H.sec('head','white',.049,.275,.0030); H.sec('ctl','white',.2765,.560,.0030); H.sec('fuz','white',.5615,.700,.0030); H.sec('whs','white',.7015,.960,.0030); H.sec('mots','white',.9615,2.055,.0030); H.sec('mots','steel2',2.056,2.085,.0050)
    for x in(.2757,.5607,.7007,.9607): H.ring('head',x,.004)
    for x,n in((.262,10),(.290,10),(.548,10),(.574,10),(.688,10),(.714,10),(.948,10),(.975,10),(2.035,12)): H.scr('screws',x,n,.0022)
    H.band('mots','ylw',1.02,1.045); H.band('whs','dark',.80,.822)
    for i,a in enumerate(XA):
        turn(x25.fin('ctl','white',(.170,.225,.205,.228,.094),.006,.003,.056),a)          # дестабилизаторы
        turn(x25.fin('fins','white',(.335,.470,.455,.480,.168),.011,.004,.0625),a); turn(cyl('fins','steel',(.425,0,.0612),.011,.006,n=16),a)
        turn(x25.fin('wings','white',(1.485,2.030,1.905,2.030,.195),.012,.005,.0590),a); turn(box('wings','white',(1.78,0,.0620),(.48,.015,.007),bev=.0025),a)
        turn(x25.fin('wings','white2',(1.955,2.046,2.020,2.046,.193),.009,.007,.150),a); turn(cyl('wings','steel',(2.030,0,.176),.0165,.006,'y',n=20,bev=.0008),a)   # ролерон
        turn(box('fuz','black',(.630,0,.0596),(.052,.020,.0022),bev=.0008),a+PI/4)
    for x in(1.13,1.60): bx('lugs','steel',(x-.030,-.016,.0580),(x+.030,.016,.0660),.002)
    cyl('lugs','brass',(.985,0,.0605),.008,.006,n=14)
    nozzle('mots',2.050,2.100,.020,.040,.003); seeker(.052,.030); boards('seek',(.125,.150,.176,.202,.228,.250),H.r); steer('ctl',.425,.057,l=.055)
    cyl('ctl','gearp',(.515,0,0),.030,.050,'x',n=26,cap='gearp'); cyl('fuz','avio',(.632,0,0),.044,.085,'x',n=30,bev=.003); cyl('fuz','brass',(.690,0,0),.012,.016,'x',n=16)
    lathe('wh','steel',[(.725,.0),(.725,.052),(.935,.052),(.935,.0),(.930,.0),(.930,.0455),(.730,.0455),(.730,0)],n=48,shut=True,cap='warsteel'); lathe('wh','he',[(.7325,.0),(.7325,.0440),(.9275,.0440),(.9275,0)],n=48,cap='he')
    motor(.985,2.010,.0560,.0030,.010)
    beam(.0600,((.52,.10),(.56,.35),(.64,.65),(.76,.90),(.88,1),(1.98,1),(2.10,.84),(2.17,.52)),w=.036,h=.092,lug=(1.05,1.55),shoe=(.90,1.95))
# ---------- С-25: калиберная ступень 266 мм сидит в контейнере, боевая часть снаружи
def s25(laser=False):
    d=.68 if laser else 0; x=lambda a:a+d
    H=Hull([(x(.17),.045),(x(.26),.088),(x(.40),.142),(x(.55),.184),(x(.70),.205),(x(.84),.210),(x(1.00),.206),(x(1.14),.182),(x(1.26),.148),(x(1.33),.134),(x(3.70),.134)] if not laser else [(.140,.075),(.19,.082),(.66,.092),(.70,.0925),(.88,.110),(1.10,.146),(1.32,.168),(1.60,.170),(1.80,.162),(1.95,.140),(2.02,.134),(4.38,.134)]); T=Hull([(x(1.24),.150),(x(3.78),.150)])
    if laser:
        dome('head',.148,.0735); H.sec('head','steel2',.146,.190,.004); H.sec('head','white',.1915,.700,.004); H.scr('screws',.205,14); H.scr('screws',.685,16); H.ring('head',.7008,.004); seeker(.105,.066); boards('seek',(.225,.255,.285,.315,.345,.375),H.r); steer('ctl',.565,.086,l=.075)
        for a in XA: turn(x25.fin('fins','white',(.500,.665,.630,.690,.250),.016,.005,.091),a); turn(cyl('fins','steel',(.565,0,.0895),.016,.008,n=18),a)
        for k,a in enumerate((.1,.3)): tube('ctl','wire',[(q,(H.r(q)-.008)*math.cos(a),(H.r(q)-.008)*math.sin(a)) for q in np.linspace(.20,.68,8)],.0026,n=6)
        H.sec('whs','oliv',.7015,2.02,.003); H.band('whs','ylw',1.36,1.385); warhead('wh',.965,1.985,.126,.018,.50); cyl('wh','avio',(.86,0,0),.070,.12,'x',n=30); cyl('wh','brass',(.945,0,0),.024,.030,'x',n=20,cap='brass')
        H.scr('screws',.715,16)
    else:
        lathe('fuse','steel2',[(.0,.0),(.0,.012),(.004,.016),(.060,.018),(.066,.026),(.110,.030),(.150,.040),(.172,.044),(.172,0)],n=36,cap='brass'); cyl('fuse','dark',(.118,0,0),.0325,.010,'x',n=36)
        H.sec('whs','oliv',.1735,1.330,.006,cap='warsteel'); H.band('whs','dark',.405,.425); H.band('whs','white2',.700,.716); H.band('whs','white2',.980,.996); H.scr('screws',.196,8); warhead('wh',.245,1.225,.120,.010,.45)
        # готовые осколки вокруг заряда
        for i,xx in enumerate(np.arange(.44,1.12,.044)): many('wh','steel',rev([(-.010,.0),(-.010,.0085),(.010,.0085),(.010,0)],6),[T4(xx,(H.r(xx)-.020)*math.cos(a),(H.r(xx)-.020)*math.sin(a),0,0,0) for a in np.linspace(i*.1,2*PI+i*.1,int(H.r(xx)*2*PI/.036),endpoint=False)])
    b=x(1.335); H.sec('mots','oliv2',b,x(3.62),.003,cap='steelcut') if 0 else None
    T.sec('cont','tubeg',x(1.24),x(3.78),.0045,cap='skin'); lathe('cont','tubeg',[(x(1.232),.1445),(x(1.232),.1575),(x(1.250),.1575),(x(1.250),.1445)],n=64,shut=True,cap='skin'); lathe('cont','tubeg',[(x(3.765),.1445),(x(3.765),.1575),(x(3.783),.1575),(x(3.783),.1445)],n=64,shut=True,cap='skin')
    for q in(1.62,2.10,2.60,3.10,3.50): lathe('cont','dark' if q in(2.10,2.60) else 'tubeg',[(x(q)-.018,.1492),(x(q)-.014,.1565),(x(q)+.014,.1565),(x(q)+.018,.1492)],n=64,shut=True); [cyl('cont','steel',(x(q),.1568*math.cos(a),.1568*math.sin(a)),.006,.006,rot=(PI/2-a,0,0) if 0 else (0,0,0),n=8,bev=0) for a in()]
    for q in(2.10,2.60): bx('lugs','steel',(x(q)-.060,-.034,.150),(x(q)+.060,.034,.176),.006); bx('lugs','steel',(x(q)-.026,-.013,.174),(x(q)+.026,.013,.212),.005); cyl('lugs','dark',(x(q),0,.197),.0075,.028,'y',n=14)
    bx('lugs','dark',(x(2.27),-.020,.148),(x(2.36),.020,.166),.004); tube('lugs','wire',[(x(2.36),0,.160),(x(2.75),0,.158),(x(3.2),.01,.156)],.006,n=8)
    motor(b+.012,x(3.18),.1300,.0055,.030,6)
    # блок сопел: четыре наклонных вокруг трассёра, сложенное перо между ними
    lathe('noz','steel2',[(x(3.185),0),(x(3.185),.120),(x(3.215),.130),(x(3.235),.130),(x(3.235),0)],n=48,cap='steelcut')
    for i in range(4):
        a=XA[i]; nozzle('noz',0,.115,.017,.036,.004,c=(x(3.238),.074*math.cos(a),.074*math.sin(a))); a+=PI/4; o=x25.fin('noz','steel',(x(3.20),x(3.60),x(3.24),x(3.64),.142),.007,.004,.128) if 0 else box('noz','steel',(x(3.44),0,.118),(.36,.110,.006),bev=.002); turn(o,a); turn(cyl('noz','steel',(x(3.265),0,.112),.012,.10,'y',n=14),a)
    cyl('noz','red',(x(3.29),0,0),.022,.10,'x',n=20)
# ---------- блок Б-13Л: пять С-13ОФ, 122 мм
def b13():
    R=.205; C=[(.122*math.cos(PI/2+2*PI*i/5),.122*math.sin(PI/2+2*PI*i/5)) for i in range(5)]
    def body(part,mat,P,t,cap='skin'): Q=[(x,r) for x,r in P]; return lathe(part,mat,Q+[(x,r-t) for x,r in Q[::-1]],n=72,shut=True,cap=cap,smooth=28)
    PF=[(.405,.1935),(.415,.1985),(.44,.2030),(.50,R),(3.18,R),(3.36,.2025),(3.50,.1965),(3.56,.1920)]; body('pod','tubeg',PF,.004)
    H=Hull(PF)
    def plug(x0,x1,r,part='pod'):
        o=cyl(part,'alu',((x0+x1)/2,0,0),r,x1-x0,'x',n=64,bev=0,cap='frame'); apply(o)
        for y,z in C: c=cyl('_','steel',((x0+x1)/2,y,z),.0665,.2,'x',n=36,bev=0); boole(o,c,keep=True); OBJ.remove(c); bpy.data.objects.remove(c)
    plug(.420,.432,.1935); plug(1.25,1.262,.199); plug(2.35,2.362,.199); plug(3.52,3.532,.1905)
    for x in(.66,1.255,2.355,3.18): H.scr('screws',x+.012,24); H.ring('pod',x,.005)
    H.band('pod','dark',.90,.916); H.band('pod','ylw',.935,.960)
    for y,z in C:
        lathe('tubes','steel',[(.415,.0632),(.415,.0660),(3.50,.0660),(3.50,.0632)],(0,y,z),n=40,shut=True,cap='gunsteel')
        I=len(OBJ); k=.0610
        # ракета: проникающая голова, осколочная часть с насечкой, двигатель
        lathe('rk','warsteel',[(.0,.0),(.004,.010),(.05,.022),(.16,.040),(.30,.054),(.42,.0605),(.72,k),(.72,.0545),(.44,.053),(.31,.044),(.17,.028),(.08,.010),(.075,0)],n=40,cap='warsteel',shut=False,smooth=40); lathe('rk','he',[(.100,.0),(.175,.0262),(.313,.0422),(.442,.0512),(.712,.0527),(.712,0)],n=40,cap='he')
        lathe('rk','oliv',[(.724,0),(.724,k),(1.40,k),(1.40,0),(1.394,0),(1.394,.0545),(.730,.0545),(.730,0)],n=40,cap='warsteel'); lathe('rk','he',[(.733,0),(.733,.0530),(1.390,.0530),(1.390,0)],n=40,cap='he')
        lathe('rk','ylw',[(1.02,k-.001),(1.0201,k+.0006),(1.0399,k+.0006),(1.04,k-.001)],n=40,shut=True); cyl('rk','brass',(1.415,0,0),.030,.030,'x',n=22,cap='brass')
        lathe('mot','steel2',[(1.432,0),(1.432,k),(2.66,k),(2.72,.050),(2.74,.030),(2.73,.026),(2.71,.044),(2.655,.0565),(1.438,.0565),(1.438,0)],n=40,cap='steelcut',shut=True); lathe('mot','grain',[(1.50,.014),(1.50,.0545),(2.62,.0545),(2.62,.014)],n=36,shut=True,cap='grain'); nozzle('mot',2.742,2.90,.017,.042,.004)
        for a in XA: turn(box('mot','steel',(2.87,0,.0505),(.24,.052,.004),bev=.001),a)
        for o in OBJ[I:]: o.data.transform(Matrix.Translation((.205,y,z)))
    for x in(1.65,1.90): pass
    for q in(1.53,2.03): bx('lugs','steel',(q-.060,-.036,R-.004),(q+.060,.036,R+.020),.006); bx('lugs','steel',(q-.026,-.013,R+.018),(q+.026,.013,R+.052),.005); cyl('lugs','dark',(q,0,R+.038),.0075,.028,'y',n=14)
    bx('lugs','dark',(1.73,-.022,R-.003),(1.82,.022,R+.012),.004); [cyl('lugs','brass',(1.745+i*.02,d,R+.0125),.0035,.004,n=8,bev=0) for i in range(4) for d in(-.010,.010)]
    H.plate('pod','white2',1.36,1.47,-12,8)
# ---------- блок УБ-32: тридцать две С-5, 57 мм
def ub32():
    R=.240; P=[(.052,.2265),(.062,.2320),(.100,.2370),(.26,R),(1.38,R),(1.60,.222),(1.82,.176),(1.98,.120),(2.04,.090)]; H=Hull(P); H.sec('pod','tubeg',.052,2.04,.004)
    C=[(0,0)]+[(r*math.cos(2*PI*i/n+p),r*math.sin(2*PI*i/n+p)) for r,n,p in((.066,5,.3),(.130,11,0),(.1895,15,.1)) for i in range(n)]
    def plug(x0,x1,r):
        o=cyl('pod','alu',((x0+x1)/2,0,0),r,x1-x0,'x',n=64,bev=0,cap='frame'); apply(o)
        for y,z in C:
            if math.hypot(y,z)+.031>r: continue
            c=cyl('_','steel',((x0+x1)/2,y,z),.0305,.2,'x',n=24,bev=0); boole(o,c,keep=True); OBJ.remove(c); bpy.data.objects.remove(c)
    plug(.064,.072,.2265); plug(.70,.708,.2345); plug(1.34,1.348,.2345)
    for x in(.26,.704,1.36): H.scr('screws',x+.010,24); H.ring('pod',x,.005)
    H.band('pod','dark',.42,.434)
    T=[];Q=[];W=[];M=[];Z=[]
    V=[T4(0,y,z,0,0,0) for y,z in C]
    many('tubes','steel',rev([(.050,.0285),(.050,.0300),(1.36,.0300),(1.36,.0285),(.050,.0285)],22),V,cap='gunsteel')
    many('rk','brass',rev([(.045,0),(.047,.006),(.080,.012),(.092,.0155),(.092,0)],18),V,cap='brass'); many('rk','oliv',rev([(.093,0),(.093,.0165),(.150,.0275),(.33,.0275),(.345,.0225),(.345,0)],18),V,cap='warsteel'); many('mot','steel2',rev([(.346,0),(.346,.0272),(.93,.0272),(.95,.020),(.95,0)],18),V,cap='steelcut'); many('mot','dark',rev([(.951,0),(.951,.012),(.99,.017),(.99,0)],16),V)
    for q in(.88,1.13): bx('lugs','steel',(q-.055,-.034,R-.004),(q+.055,.034,R+.018),.006); bx('lugs','steel',(q-.024,-.013,R+.016),(q+.024,.013,R+.050),.005); cyl('lugs','dark',(q,0,R+.036),.0075,.028,'y',n=14)
    bx('lugs','dark',(.965,-.020,R-.003),(1.045,.020,R+.012),.004); lathe('pod','dark',[(2.030,0),(2.030,.0845),(2.036,.0845),(2.036,0)],n=40)
# ---------- Х-29Л: 3,88 м, корпус 380 мм, крыло 1,1 м
def x29():
    H=Hull([(.140,.078),(.20,.094),(.62,.1330),(.80,.1380),(1.02,.150),(1.24,.182),(1.38,.190),(3.52,.190),(3.70,.172),(3.80,.150)])
    dome('head',.145,.0765); H.sec('head','steel2',.144,.205,.005); H.sec('head','white',.2065,.800,.004); H.sec('ctl','white',.8015,1.240,.004); H.sec('whs','white',1.2415,2.240,.005); H.sec('mots','white',2.2415,3.300,.004); H.sec('mots','white',3.3015,3.800,.004)
    for x in(.8007,1.2407,2.2407,3.3007): H.ring('head',x,.005)
    for x,n in((.225,16),(.785,20),(.818,20),(1.222,24),(1.260,24),(2.222,26),(2.260,26),(3.282,26),(3.320,26),(3.780,20)): H.scr('screws',x,n,.0032)
    for i,a in enumerate(XA):
        turn(x25.fin('ctl','white',(.560,.660,.630,.665,.205),.010,.005,.128),a)
        turn(x25.fin('fins','white',(.900,1.135,1.090,1.190,.375),.024,.007,.152),a); turn(cyl('fins','steel',(1.045,0,.152),.026,.012,n=22),a)
        turn(x25.fin('wings','white',(2.300,3.480,3.330,3.480,.545),.026,.009,.1875),a); turn(box('wings','white',(2.95,0,.1965),(1.02,.034,.014),bev=.005),a)
        turn(x25.fin('wings','white2',(3.490,3.640,3.490,3.610,.535),.020,.008,.195),a); [turn(box('wings','steel',(3.487,0,r),(.030,.022,.030),bev=.003),a) for r in(.25,.38,.49)]
        turn(x25.fin('wings','red',(3.445,3.638,3.470,3.612,.5455),.0098,.0094,.532),a) if 0 else None
    for x in(1.62,2.32): bx('lugs','steel',(x-.045,-.034,.186),(x+.045,.034,.2045),.004)
    bx('lugs','dark',(1.36,-.030,.187),(1.44,.030,.200),.004)
    H.plate('hatch','white2',.86,.97,-18,8); H.plate('hatch','white2',1.30,1.42,-16,4); H.plate('hatch','steel2',2.05,2.13,20,34); H.plate('hatch','white2',2.62,2.76,-10,10)
    tube('mots','white2',[(1.26,0,-.194),(3.25,0,-.194)],.014,n=14); H.band('whs','ylw',1.50,1.525); H.band('mots','dark',2.50,2.516)
    seeker(.105,.070); boards('seek',(.235,.270,.305,.340,.375,.410,.445,.480),H.r); [cyl('seek','battery',(.60,.07*math.cos(a),.07*math.sin(a)),.026,.09,'x',n=20,cap='battery') for a in np.linspace(0,2*PI,6,endpoint=False)]
    steer('ctl',1.045,.140,l=.10); lathe('ctl','gearp',[(1.125,0),(1.13,.030),(1.15,.050),(1.19,.055),(1.215,.045),(1.225,.020),(1.226,0)],n=34,cap='gearp')
    warhead('wh',1.262,2.120,.183,.024,.62); cyl('wh','brass',(2.155,0,0),.045,.050,'x',n=30,cap='brass')
    for y,z in((.09,.06),(-.09,.06),(0,-.10)): cyl('gyro','alu',(2.200,y,z),.040,.030,'x',n=26,cap='frame')
    motor(2.262,3.300,.1845,.0060,.040,6); cyl('noz','steel2',(3.36,0,0),.052,.12,'x',n=30,cap='steelcut') if 0 else None; nozzle('noz',3.306,3.815,.052,.128,.006)
    for a in XA: turn(box('gyro','avio',(3.55,0,.152),(.20,.060,.026),bev=.004),a+PI/4)
    beam(.190,((1.02,.10),(1.08,.35),(1.20,.65),(1.36,.90),(1.52,1),(3.02,1),(3.16,.84),(3.24,.52)),w=.062,h=.150,lug=(1.92,2.42),shoe=(1.50,2.96))
KIT=dict(w348=r60,w363=s25,w439=lambda:s25(True),w366=b13,w186=ub32,w356=x29)
OUTS={'head','ctl','fuz','whs','mots','screws','fins','wings','lugs','apu','cont','pod','hatch','fuse'}
def build(k): I=len(OBJ); KIT[k](); return OBJ[I:]
if __name__=='__main__':
    import sys
    for k in sys.argv[1:]: reset(); build(k); mats(); print(k,'объектов',len(OBJ)); b=dict(w348=(1.05,3.4),w363=(1.9,5.6),w439=(2.2,6.6),w366=(1.8,5.4),w186=(1.05,3.8),w356=(1.95,6.0))[k]; shot(f'shots/{k}.png',az=50,el=14,d=b[1],tgt=(b[0],0,.03),res=(1100,560),spp=12,lens=55)

# Начинка: пушка, лазерный дальномер, блоки, шасси, топливо, проводка управления, гидравлика, жгуты, парашют
from ext import *; from eng import duct,EA
def bx(part,mat,a,b,bev=.006,**k): a=np.array(a,float); b=np.array(b,float); return box(part,mat,tuple((a+b)/2),tuple(np.abs(b-a)),bev=bev,**k)
def many(part,mat,geo,at,smooth=30,cap=None):
    """одна сетка на много одинаковых деталей: geo=(v,f), at=[матрица]"""
    V=[];F=[]; v0=np.array(geo[0],float); 
    for M in at: R=np.array(M); q=v0@R[:3,:3].T+R[:3,3]; o=len(V); V+=q.tolist(); F+=[tuple(i+o for i in f) for f in geo[1]]
    return add(mesh(V,F,merge=0),part,mat,smooth=smooth,cap=cap)
def rev(prof,n=10):
    """тело вращения вокруг x как списки"""
    V=[];F=[]; m=len(prof)
    for x,r in prof: V+=[(x,r*math.cos(2*PI*i/n),r*math.sin(2*PI*i/n)) for i in range(n)]
    for k in range(m-1): F+=[(k*n+i,k*n+(i+1)%n,(k+1)*n+(i+1)%n,(k+1)*n+i) for i in range(n)]
    F+=[tuple(range(n))[::-1],tuple(range((m-1)*n,m*n))]; return V,F
T4=lambda x,y,z,rx=0,ry=0,rz=0:Matrix.Translation((x,y,z))@Euler((rx,ry,rz),'XYZ').to_matrix().to_4x4()
def gun():
    y0,z0=.315,-.560; d=(.030,.036)
    for i,s in enumerate((1,-1)):   # стволы, дульники, направляющие
        y,z=y0+s*d[0],z0+s*d[1]; xm=.80+.0*i
        lathe('gun','gunsteel',[(xm,.0165),(xm,.0255),(xm+.05,.0265),(xm+.06,.0235),(xm+.42,.0245),(xm+.43,.029),(xm+.78,.030),(xm+.80,.036),(xm+1.06,.036),(xm+1.08,.041),(xm+1.14,.041),(xm+1.14,.0155),(xm+.02,.0152)],(0,y,z),n=26,shut=True,cap='gunsteel')
        for q in(.47,.60,.73): lathe('gun','gunsteel',[(xm+q,.0292),(xm+q,.034),(xm+q+.018,.034),(xm+q+.018,.0292)],(0,y,z),n=24,shut=True)
        tube('gun','steel',[(xm+.36,y0-s*d[0]*1.1,z0+s*d[1]*1.05),(1.93,y0-s*d[0]*1.1,z0+s*d[1]*1.05)],.0135,n=14)
    bx('gun','gunsteel',(1.86,.235,-.655),(1.94,.395,-.465),.012); bx('gun','gunsteel',(1.94,.222,-.665),(2.62,.408,-.455),.014); bx('gun','gunsteel',(2.62,.240,-.650),(2.86,.390,-.475),.022,seg=3)
    for x in(2.02,2.14,2.26,2.42,2.56):
        for z in(-.63,-.49): cyl('gun','steel',(x,.410,z),.0085,.008,'y',n=6,bev=0)
    o=lathe('gun','gunsteel',[(0,0),(.0,.052),(.012,.052),(.016,.030),(.024,.028),(.024,0)],(2.30,.407,-.56),n=28,rot=(0,0,PI/2),smooth=40); cyl('gun','steel',(2.30,.434,-.56),.012,.01,'y',n=6,bev=0)
    bx('gun','gunsteel',(2.05,.26,-.455),(2.55,.37,-.425),.008); tube('gun','wire',[(2.70,.39,-.50),(2.75,.44,-.44),(2.5,.46,-.42),(2.0,.47,-.43),(1.6,.45,-.42)],.012,n=8,smooth_path=6)
    for x in(1.90,2.74): bx('gun','primer',(x-.03,.20,-.46),(x+.03,.44,-.43),.004); [tube('gun','steel',[(x,y,-.445),(x,y,-.50)],.012,n=10) for y in(.225,.42)]
    extr('gun','primer',[(.86,-.735),(2.95,-.735),(2.95,-.70),(.86,-.70)],.21,.42,'xz',bev=.004) if 0 else None
    # патронный ящик: стенки, рёбра, лента
    A=(1.42,-.100,-.732); B=(2.95,.188,-.506); t=.004
    for a,b in(((A[0],A[1],A[2]),(B[0],B[1],A[2]+t)),((A[0],A[1],B[2]-t),(B[0],B[1],B[2])),((A[0],A[1],A[2]),(B[0],A[1]+t,B[2])),((A[0],B[1]-t,A[2]),(2.10,B[1],B[2])),((A[0],A[1],A[2]),(A[0]+t,B[1],B[2])),((B[0]-t,A[1],A[2]),(B[0],B[1],B[2]))): bx('ammo','dark',a,b,0,cap='frame')
    for x in np.linspace(1.48,2.90,10): bx('ammo','dark',(x,A[1]-.006,A[2]-.004),(x+.016,A[1],B[2]),.002); bx('ammo','dark',(x,A[1],A[2]-.006),(x+.016,B[1],A[2]),.002)
    P=[(0,.0145),(.004,.0185),(.012,.0185),(.017,.0165),(.150,.0175),(.158,.0150),(.170,.0150)]; W=[(.170,.0148),(.176,.0150),(.200,.0150),(.228,.0112),(.252,.0060),(.262,.0032),(.266,0.0005)]
    at=[T4(1.447+i*.0415+(j%2)*.0205,-.092,-.707+j*.0385,0,0,PI/2) for j in range(5) for i in range(36 if j%2==0 else 35)]
    many('ammo','brass',rev(P,10),at,cap='brass'); many('ammo','shell',rev(W,10),at,cap='gunsteel')
    # рукава питания: из ящика вверх к приёмнику, и отвод звеньев
    for k,(xa,xb) in enumerate(((2.12,2.22),(2.34,2.44))):
        Q=[]; 
        for u in np.linspace(0,1,15): a=u*PI*.52; Q.append((xa+(xb-xa)*u,.175+.055*math.sin(a),-.60+.10*(1-math.cos(a))))
        for i,(p,q) in enumerate(zip(Q,Q[1:])): c=(np.array(p)+q)/2; v=np.array(q)-p; an=math.atan2(v[2],v[1]); box('ammo','gunsteel' if i%2 else 'steel',tuple(c),(.17,np.linalg.norm(v)*1.05,.040),(an,0,0),bev=.004)
def klen():
    # «Клён-ПС»: гранёный корпус, окно, подвижное зеркало, разъёмы
    X=[(.150,.105,-.255,-.480),(.17,.120,-.240,-.492),(.34,.155,-.150,-.530),(.42,.170,-.142,-.548),(.92,.170,-.142,-.548),(.95,.162,-.150,-.540)]
    v,f=tubes([np.array([(x,w,(a+b)/2+.06),(x,w*.62,a),(x,-w*.62,a),(x,-w,(a+b)/2+.06),(x,-w,b+.03),(x,-w*.86,b),(x,w*.86,b),(x,w,b+.03)]) for x,w,a,b in X]); o=add(mesh(v,f,merge=0),'klen','avio',smooth=20,bev=.005,cap='avio')
    q=box('_','steel',(.17,0,-.365),(.22,.155,.165),bev=0); boole(o,q); 
    cyl('klen','mirror',(.262,0,-.365),.066,.012,rot=(0,PI/2-.32,0),n=36); lathe('klen','steel',[(-.008,.066),(.010,.066),(.010,.074),(-.008,.074)],(.262,0,-.365),n=36,rot=(0,-.32,0),shut=True)
    for s in(1,-1): cyl('klen','brass',(.262,s*.073,-.365),.012,.018,'y',n=14)
    for i in range(4):
        for j in range(2): cyl('klen','red',(.50+i*.055,.172,-.42-j*.05),.014,.022,'y',n=16,bev=.003)
    for i in range(3): cyl('klen','red',(.76+i*.045,.172,-.43),.012,.022,'y',n=16,bev=.003)
    for x in(.52,.66): lathe('klen','steel',[(0,.048),(.012,.052),(.045,.052),(.05,.046),(.05,.040),(.0,.040)],(x,.0,-.548),n=28,rot=(0,PI/2,0),shut=True)
    for i in range(12): bx('klen','avio',(.45+i*.036,-.09,-.142),(.458+i*.036,.09,-.128),.001)   # рёбра охлаждения
    for s in(1,-1): tube('klen','steel',[(.38,s*.185,-.50),(1.10,s*.185,-.50)],.011,n=10); [bx('klen','steel',(x,s*.168-.012,-.512),(x+.03,s*.168+.024,-.488),.003) for x in(.42,.86)]
    for y,z in((.09,-.30),(-.09,-.30),(.0,-.44)): cyl('klen','red',(.965,y,z),.020,.03,'x',n=18); tube('wiring','wire',[(.98,y,z),(1.06,y*1.1,z+.02),(1.16,y*1.4,z+.10),(1.30,y*2,.02)],.012,n=8,smooth_path=6)
def unit(part,c,s,face=(-1,0,0),col='avio',led=0):
    """блок аппаратуры: корпус, рёбра, ручка, разъёмы"""
    x,y,z=c; a,b,h=s; box(part,col,c,s,bev=.006); n=max(3,int(a/.035))
    for i in range(n): xx=x-a/2+a*(i+.5)/n; box(part,col,(xx,y,z+h/2+.003),(a/n*.4,b*.86,.008),bev=.001)
    for q in(-1,1): box(part,'steel',(x-a/2-.006,y+q*b*.36,z-h*.30),(.014,.016,.016),bev=.002)
    m=max(1,int(b/.07)); 
    for i in range(m): yy=y-b/2+b*(i+.5)/m; cyl(part,'red' if (i+led)%3==0 else 'steel',(x-a/2-.010,yy,z-h*.02),.0125,.022,'x',n=14,bev=.002)
    tube(part,'steel',[(x-a/2,y-b*.22,z+h*.26),(x-a/2-.022,y-b*.2,z+h*.26),(x-a/2-.022,y+b*.2,z+h*.26),(x-a/2,y+b*.22,z+h*.26)],.0045,n=8)
def avionics():
    # носовой отсек над пушкой и ящиком
    for c,s,l in(((1.32,-.20,-.27),(.30,.24,.20),0),((1.32,.10,-.27),(.30,.26,.20),1),((1.32,-.12,-.045),(.28,.28,.17),2),((1.32,.17,-.045),(.28,.20,.17),1),((1.80,-.22,-.24),(.36,.26,.26),1),((1.80,.10,-.24),(.36,.30,.26),2),((1.80,-.18,.045),(.34,.28,.20),0),((1.80,.14,.045),(.34,.28,.20),1)): unit('avionics',c,s,led=l)
    for x in(1.14,1.50,1.60,2.0): bx('avionics','primer',(x-.008,-.36,-.392),(x+.008,.36,-.378),.002); bx('avionics','primer',(x-.008,-.36,-.128),(x+.008,.36,-.118),.002)
    for y in(-.36,.36): bx('avionics','primer',(1.10,y-.008,-.40),(2.06,y+.008,-.38),.002); bx('avionics','primer',(1.10,y-.008,-.13),(2.06,y+.008,-.115),.002)
    # аккумуляторы
    for y in(-.34,): bx('battery','battery',(.98,-.30,-.42),(1.12,.24,-.22),.008); [cyl('battery','yellow' if i%2 else 'dark',(1.0+.04*(i//5),-.24+.11*(i%5),-.216),.012,.01,n=12) for i in range(15)]
    # закабинный отсек: блоки слева, кожух колеса справа, кислород
    for c,s,l in(((4.33,.24,-.42),(.32,.34,.22),0),((4.33,.24,-.17),(.32,.34,.22),1),((4.36,.24,.08),(.30,.34,.22),2),((4.38,-.06,.36),(.28,.62,.20),1),((4.40,-.04,.60),(.24,.56,.18),0)): unit('avionics',c,s,led=l)
    for z in(-.55,-.30,-.045,.205,.475,.71): bx('avionics','primer',(4.16,-.38 if z>.2 else .05,z-.004),(4.53,.44 if z<.5 else .36,z+.004),.002)
    for z in(.02,.14): cyl('oxygen','oxy',(4.33,-.36,z+.06),.050,.36,'x',n=24,bev=.02); cyl('oxygen','brass',(4.14,-.36,z+.06),.014,.04,'x',n=12)
    tube('oxygen','steel',[(4.12,-.36,.08),(4.08,-.40,.10),(3.95,-.44,-.05),(3.7,-.45,-.2),(3.4,-.44,-.1)],.006,n=8,smooth_path=6)
    # хвостовой отсек: радиостанция, ответчик, запись параметров
    for c,s,l in(((11.35,.18,.02),(.40,.24,.20),0),((11.35,-.16,.02),(.40,.26,.20),1),((11.45,.0,.27),(.36,.42,.16),2),((12.40,.0,.12),(.34,.28,.18),1)): unit('avionics',c,s,led=l)
    bx('avionics','orange',(12.72,-.13,.16),(12.98,.13,.33),.012,seg=3)
    # СПО: приёмники в носу и хвосте
    for s in(1,-1): lathe('rwr_in','radome',[(0,0),(.02,.03),(.06,.045),(.09,.045),(.09,0)],(1.14,s*.40,-.06),n=20,rot=(0,0,s*-PI/2.6)) if 0 else None
def wheel(part,c,R,W,rot,hub=.5,n=44,brake=True):
    """колесо: покрышка с канавками, обод, барабан тормоза. Ось колеса вдоль x до поворота"""
    I=len(OBJ); w=W/2; lathe(part,'tyre',[(-w*.62,R*hub),(-w*.92,R*(hub+.10)),(-w,R*.76),(-w*.94,R*.88),(-w*.72,R*.97),*[(x*w,R*(1-(.014 if g else 0))) for x,g in((-.60,0),(-.55,0),(-.54,1),(-.46,1),(-.45,0),(-.22,0),(-.21,1),(-.13,1),(-.12,0),(.12,0),(.13,1),(.21,1),(.22,0),(.45,0),(.46,1),(.54,1),(.55,0),(.60,0))],(w*.72,R*.97),(w*.94,R*.88),(w,R*.76),(w*.92,R*(hub+.10)),(w*.62,R*hub),(w*.5,R*hub),(w*.86,R*.76),(0,R*.90),(-w*.86,R*.76),(-w*.5,R*hub)],n=n,shut=True,cap='rubber',smooth=40)
    lathe(part,'wheelm',[(-w*.66,R*(hub+.06)),(-w*.58,R*hub),(-w*.30,R*(hub-.03)),(-w*.20,R*.30),(-w*.42,R*.22),(-w*.44,R*.10),(-w*.44,.018),(w*.44,.018),(w*.44,R*.10),(w*.36,R*.24),(w*.20,R*.32),(w*.30,R*(hub-.03)),(w*.58,R*hub),(w*.66,R*(hub+.06)),(w*.5,R*(hub+.005)),(-w*.5,R*(hub+.005))],n=n,shut=True,cap='frame')
    g=[T4(-w*.27,R*.40*math.cos(a),R*.40*math.sin(a)) for a in np.linspace(0,2*PI,10,endpoint=False)]; many(part,'steel',rev([(-.008,.010),(.008,.010)],6),g)
    if brake:
        for i in range(5): lathe(part,'steel' if i%2 else 'dark',[(w*(.22+.085*i),R*.12),(w*(.22+.085*i),R*.40),(w*(.28+.085*i),R*.40),(w*(.28+.085*i),R*.12)],n=30,shut=True)
    M=Matrix.Translation(c)@Euler(rot,'XYZ').to_matrix().to_4x4()
    for o in OBJ[I:]: o.data.transform(M)
def gear():
    # передняя опора убрана назад: колесо стоит вертикально за креслом, со сдвигом от оси
    y=-.235; wheel('nosegear',(4.10,y,-.435),.33,.20,(0,0,PI/2),brake=False)
    I=len(OBJ); tube('nosegear','gearp',[(2.66,y,-.60),(3.42,y,-.60)],.052,n=22); tube('nosegear','chrome',[(3.42,y,-.60),(3.62,y,-.585)],.036,n=20); tube('nosegear','gearp',[(3.60,y,-.585),(3.72,y+.13,-.56),(4.10,y+.13,-.435)],.032,n=16,smooth_path=5); cyl('nosegear','steel',(4.10,y+.065,-.435),.024,.17,'y',n=16)
    cyl('nosegear','gearp',(2.66,y,-.60),.045,.22,'y',n=22); tube('nosegear','gearp',[(3.10,y+.055,-.60),(2.72,y+.10,-.505)],.020,n=12); cyl('nosegear','gearp',(2.93,y-.10,-.56),.032,.42,'x',n=18); tube('nosegear','chrome',[(3.14,y-.10,-.56),(3.32,y-.05,-.585)],.016,n=12)
    box('nosegear','dark',(3.73,y,-.70),(.50,.24,.008),(0,.02,0),bev=.002); [bx('nosegear','paint2',(3.0,y-.06+d,-.655),(3.06,y-.03+d,-.61),.004) for d in(0,.09)]
    # кожух колеса, закрывает блоки закабинного отсека
    A=np.linspace(PI*1.02,-.05,14); O=[(4.10+.375*math.cos(a),-.435+.375*math.sin(a)) for a in A]; N=[(4.10+.369*math.cos(a),-.435+.369*math.sin(a)) for a in A[::-1]]
    c=extr('nosegear','primer',O+N,y-.13,y+.13,'xz',cap='frame'); extr('nosegear','primer',O+[(4.45,-.76),(3.73,-.76)],y+.130,y+.134,'xz',cap='frame')
    boole(c,prism([(3.40,-.80),(3.665,-.47),(3.79,-.05),(3.40,.1)]))
    # главные: колесо лежит плашмя под каналом, стойка вперёд по полёту
    J=len(OBJ); wheel('maingear',(6.47,.485,-.628),.42,.28,(0,PI/2,0),hub=.52); xx=Matrix.Translation((6.47,.485,-.640))@Matrix.Rotation(-math.radians(4.5),4,'X')@Matrix.Translation((-6.47,-.485,.640))
    for o in OBJ[J:]: o.data.transform(xx)
    tube('maingear','gearp',[(7.74,.90,-.715),(6.98,.70,-.690)],.062,n=24); tube('maingear','chrome',[(6.98,.70,-.690),(6.86,.668,-.686)],.044,n=20); cyl('maingear','gearp',(7.74,.90,-.715),.052,.30,rot=(PI/2,0,.25),n=24)
    for t in(.18,.52,.88): p=np.array([7.74,.90,-.715])*(1-t)+np.array([6.98,.70,-.690])*t; cyl('maingear','gearp',tuple(p),.070,.05,rot=(0,PI/2,math.atan2(.2,.76)),n=24)
    tube('maingear','gearp',[(6.90,.68,-.70),(6.84,.62,-.50),(6.62,.53,-.468),(6.47,.485,-.455)],.040,n=16,smooth_path=5); cyl('maingear','steel',(6.47,.485,-.50),.034,.13,'z',n=18); tube('maingear','chrome',[(7.10,.735,-.60),(6.72,.56,-.475)],.022,n=14); tube('maingear','gearp',[(7.42,.82,-.605),(7.10,.735,-.60)],.034,n=16)
    tube('maingear','gearp',[(7.25,.77,-.70),(7.12,.42,-.62),(7.55,.28,-.56)],.026,n=14); cyl('maingear','gearp',(7.62,.40,-.60),.040,.44,rot=(0,PI/2,-.1),n=18); tube('maingear','chrome',[(7.40,.42,-.60),(7.20,.60,-.66)],.018,n=12)
    tube('maingear','rubber',[(7.66,.93,-.66),(7.3,.86,-.63),(6.95,.76,-.64),(6.75,.60,-.47),(6.55,.50,-.46)],.008,n=8,smooth_path=6)
    for o in OBJ[J:]: mir(o)
    # стенки ниш
    q=[bx('maingear','primer',(5.985,s*.0,-.79),(5.995,s*.62,-.44),0,cap='frame') for s in(1,-1)]; bx('maingear','primer',(7.86,-.40,-.78),(7.87,.40,-.44),0,cap='frame'); bx('maingear','primer',(5.985,-.43,-.445),(7.87,.43,-.435),0,cap='frame')
def fuel():
    # баки: снаружи резина протектора, внутри пористая губка
    I=len(OBJ)
    def tank(part,X,off,cut):
        o=[add(mesh(*tubes([FB.ring3(x,off+d,56) for x in np.linspace(X[0]+d,X[1]-d,9)]),merge=0),part,m,cap=c,smooth=40) for d,m,c in((0,'protector','protector'),(.018,'foam','foam'))]
        in_=[prism([(X[0]-.1,cut[0]+d),(X[1]+.1,cut[1]+d),(X[1]+.1,cut[2]-d),(X[0]-.1,cut[2]-d)]) for d in(0,.018)]
        for a,b in zip(o,in_): boole(a,b,'INTERSECT')
        boole(o[0],o[1],'DIFFERENCE',keep=True); q=bpy.context.evaluated_depsgraph_get(); c=np.array([v.co for v in o[1].data.vertices]); m=(c.max(0)+c.min(0))/2; h=(c.max(0)-c.min(0))/2; o[1].data.transform(Matrix.Translation(m)@Matrix.Diagonal((*(1-.0015/h),1))@Matrix.Translation(-m)); return o
    tank('tank1',(4.60,5.42),.075,(-.735,-.735,.60)); tank('tank1',(5.44,5.965),.075,(-.60,-.60,.60)); tank('tank1',(5.985,6.612),.075,(-.42,-.42,.60)); tank('tank2',(6.648,7.968),.075,(-.42,-.42,.60))
    # бачок-аккумулятор и насосы
    cyl('tank2','steel',(7.35,0,-.40),.11,.10,n=30); cyl('pumps','alu',(7.10,.18,-.40),.050,.14,n=24); cyl('pumps','alu',(7.10,-.18,-.40),.050,.14,n=24); cyl('pumps','alu',(5.7,.20,-.70),.045,.10,n=24)
    # крыло и центроплан: по отсеку между нервюрами
    Y=[.60,1.0,1.40]; Z=[1.47,1.86,2.17,2.6,3.04,3.48,3.93,4.38,4.88]
    for S in(Y,Z):
        for a,b in zip(S,S[1:]):
            pr=[]
            for d,m,c in((.0,'protector','protector'),(.010,'foam','foam')):
                R=[W0.loop(y,FSP(y)+(.020+d*1.6)/W0.at(y)[1],RSP(y)-(.020+d*1.6)/W0.at(y)[1],16,off=0) for y in(a+.012+d,b-.012-d)]; R=[np.array([W0.P(p,y,q) for p,q in inset(L,.022+d*1.6)]) for L,y in zip(R,(a+.012+d,b-.012-d))]
                pr.append(R)
            nm='wtank' if S is Z else 'ctank'; A,B=pr; B1=[q+(np.array([0,.001,0]) if i==0 else np.array([0,-.001,0])) for i,q in enumerate(B)]; mir(shell(nm,'protector',A,B,'protector','shut',smooth=40)); v,f=tubes([q.mean(0)+(q-q.mean(0))*[.996,1,.985] for q in B1]); mir(add(mesh(v,f,merge=0),nm,'foam',cap='foam',smooth=40))
    # трубопроводы
    P=lambda pts,r=.016,m='fuelp',mi=1:(lambda o:mir(o) if mi else o)(tube('fuel_pipes',m,pts,r,n=12,smooth_path=7))
    P([(7.10,.18,-.33),(7.25,.32,-.39),(7.7,.42,-.405),(8.1,.52,-.38),(8.42,.60,-.42),(8.62,.72,-.60),(8.80,.86,-.69)],.018); P([(5.9,.12,-.36),(6.4,.12,-.43),(6.95,.15,-.43),(7.10,.18,-.42)],.016); P([(7.3,.40,.34),(7.3,.80,.33),(7.32,1.45,.27),(7.42,2.6,.225),(7.6,4.2,.17)],.014)
    P([(5.2,0,.70),(5.35,0,.745),(6.2,0,.75),(7.0,0,.745),(7.2,0,.70)],.014,mi=0); cyl('fuel_pipes','alu',(4.9,0,.71),.07,.05,n=28); cyl('fuel_pipes','red',(4.9,0,.738),.05,.012,n=24)
def controls_():
    rod=lambda pts,part='rods':tube(part,'rod',pts,.0115,n=10)
    def rocker(p,ax='y',part='rods'):
        x,y,z=p; o=extr(part,'steel',[(x-.014,z-.01),(x+.014,z-.01),(x+.010,z+.115),(x-.010,z+.115)],y-.006,y+.006,'xz',bev=.002); cyl(part,'steel',(x,y,z+.105),.013,.03,'y',n=12); cyl(part,'steel',(x,y,z),.016,.07,'y',n=12); bx(part,'primer',(x-.02,y-.03,z-.03),(x+.02,y+.03,z-.008),.003)
    # три линии в гаргроте: руль высоты, руль направления, элероны
    L={-.10:14 ,0.0:0,.10:0}
    for y,s in((-.10,'в'),(.0,'н'),(.10,'э')):
        A=[(2.99,y,-.43),(3.60,y*1.5,-.455),(3.72,.32+y*.5,-.40),(4.12,.36+y*.4,.32),(4.50,.22+y*.5,.70),(4.75,y,.80)]
        rod(A[:2]); rod(A[1:3]); rod(A[2:4]); rod(A[3:5]); rod(A[4:6]); X=[4.75,5.6,6.5,7.4,8.25] if y>.05 else [4.75,5.6,6.5,7.4,8.25,9.1,9.95,10.8,11.6]
        zs=[.795-.012*(x-4.75) if x<8.3 else .752-.045*(x-8.25) for x in X]
        for i in range(len(X)-1): rod([(X[i],y,zs[i]),(X[i+1],y,zs[i+1])])
        for x,z in zip(X,zs): rocker((x,y,z-.105))
    # к рулям
    rod([(11.6,-.10,.601),(12.1,-.10,.56),(12.62,-.08,.50),(13.05,-.10,.47)]); rod([(11.6,0,.601),(12.05,.0,.70),(12.36,.0,.92),(12.50,.03,1.05)]); 
    for s in(1,-1): cyl('booster','gearp',(12.78,s*.13,.40),.036,.30,'x',n=20); tube('booster','chrome',[(12.93,s*.13,.40),(13.07,s*.14,.42)],.013,n=12); bx('booster','steel',(12.68,s*.13-.035,.43),(12.86,s*.13+.035,.475),.005)
    cyl('booster','gearp',(12.30,.0,1.62),.026,.20,rot=(0,PI/2,0),n=18); tube('booster','chrome',[(12.40,0,1.62),(12.55,.02,1.62)],.010,n=10)
    # элероны: вдоль заднего лонжерона
    I=len(OBJ); yy=[.35,1.2,2.0,2.8,3.6,4.4,5.10]; q=lambda y:(W0.at(y)[0]+W0.at(y)[1]*RSP(y)+.075,y,W0.z(W0.at(y)[0]+W0.at(y)[1]*RSP(y)+.075,y,1)*.5+.5*W0.z(W0.at(y)[0]+W0.at(y)[1]*RSP(y)+.075,y,-1))
    rod([(8.25,.10,.752),(8.2,.35,.50),q(1.2)])
    for a,b in zip(yy[1:],yy[2:]): rod([q(a),q(b)]); x,y,z=q(b); cyl('rods','steel',(x,y,z),.015,.05,'z',n=12); extr('rods','steel',[(x-.05,y-.012),(x+.02,y-.02),(x+.02,y+.02),(x-.05,y+.012)],z-.004,z+.004,'xy',bev=.001)
    x,y,z=q(5.25); cyl('booster','gearp',(x+.02,5.35,z),.030,.26,rot=(PI/2,0,.0),n=20); bx('booster','steel',(x-.02,5.27,z+.02),(x+.06,5.42,z+.05),.004); tube('booster','chrome',[(x+.02,5.48,z),(x+.10,5.58,z)],.011,n=12)
    # приводы закрылков и предкрылков
    for y0 in(2.17,3.93): zz=W0.z(8.6,y0,-1)-.02; cyl('hydraulics','gearp',(8.52,y0,zz-.005),.026,.26,'x',n=18); tube('hydraulics','chrome',[(8.65,y0,zz-.005),(8.86,y0,zz+.02)],.011,n=12)
    for y0 in(1.9,2.7,3.5,4.4,5.3,6.2):
        X0,ch,Z,T=W0.at(y0); f=SLAT(y0); x=X0+ch*f+.03; z=(W0.z(x,y0,1)+W0.z(x,y0,-1))/2; cyl('hydraulics','gearp',(x+.05,y0,z),.019,.12,'x',n=16); tube('hydraulics','chrome',[(x-.01,y0,z),(x-.10,y0,z-.01)],.009,n=10)
    for o in OBJ[I:]: mir(o)
def hydraulics():
    # гидробаки, аккумуляторы и линии двух гидросистем
    for s in(1,-1):
        cyl('hydraulics','hydt',(8.62,s*.28,.42),.095,.36,'x',n=32,bev=.03,seg=3) if 0 else lathe('hydraulics','hydt',[(-.20,0),(-.195,.05),(-.17,.085),(-.14,.095),(.14,.095),(.17,.085),(.195,.05),(.20,0)],(8.62,s*.27,.42),n=32); [lathe('hydraulics','steel',[(d-.008,.0945),(d-.008,.0985),(d+.008,.0985),(d+.008,.0945)],(8.62,s*.27,.42),n=32,shut=True) for d in(-.11,.11)]
        lathe('hydraulics','dark',[(-.10,0),(-.095,.03),(-.07,.055),(.07,.055),(.095,.03),(.10,0)],(9.02,s*.30,.38),n=26); cyl('hydraulics','brass',(9.13,s*.30,.38),.012,.05,'x',n=12)
        for i in range(3): cyl('hydraulics','steel',(8.52+i*.10,s*.27,.30),.022,.07,n=16); 
        P=lambda pts,r=.0065,m='hyd':tube('hydraulics',m,pts,r,n=8,smooth_path=6)
        for k in range(3):
            d=k*.022; P([(8.45,s*(.36+d*.4),.36+d),(8.0,s*(.37),.40+d),(7.2,s*.355,.44+d),(5.8,s*.40,.50+d),(4.75,s*.415,.42+d),(4.2,s*.475,.0+d),(3.8,s*.505,-.30+d),(2.9,s*.50,-.44+d),(2.3,s*.47,-.46+d)])
        for k in range(2): d=k*.020; P([(8.80,s*(.34+d),.44),(9.5,s*(.39+d),.32),(10.8,s*(.40+d),.28),(12.0,s*(.32+d),.30),(12.7,s*(.16+d),.36)])
        P([(8.45,s*.30,.34),(8.1,s*.52,.30),(8.03,s*1.2,.27),(8.05,s*2.2,.235),(8.25,s*3.8,.185),(8.44,s*5.2,.135),(8.55,s*6.4,.09)]); P([(8.42,s*.30,.30),(8.0,s*.50,-.1),(7.9,s*.60,-.50),(7.72,s*.80,-.60)])
def wiring():
    B=lambda pts,r=.012,m='wire':tube('wiring',m,pts,r,n=8,smooth_path=6)
    for s in(1,-1):
        for k in range(3): d=k*.024; B([(1.20,s*(.33),-.14+d),(1.7,s*(.40),-.08+d),(2.15,s*(.455),-.06+d),(2.8,s*.478,.0+d),(3.6,s*.480,.02+d),(4.05,s*.465,.10+d),(4.5,s*.40,.34+d)],.010)
        for k in range(3): d=k*.026; B([(4.45,s*(.20+d),.735),(4.9,s*(.22+d),.725),(6.5,s*(.20+d),.715),(8.1,s*(.18+d),.70),(9.4,s*(.22+d),.62),(11.0,s*(.22+d),.45),(12.2,s*(.13+d),.36)],.0105,'wire' if k<2 else 'wireb')
        # к точкам подвески
        for y in PY: X0,ch,Z,T=W0.at(y); 
        q=lambda y,d=0:(W0.at(y)[0]+W0.at(y)[1]*RSP(y)+.04+d,s*y,(W0.z(W0.at(y)[0]+W0.at(y)[1]*RSP(y)+.04,y,-1)+.035))
        B([(8.0,s*.22,.68),(8.12,s*.45,.36),q(1.4),q(2.2),q(3.5),q(5.0),q(6.7)],.011); B([(8.0,s*.22,.66),(8.16,s*.45,.33),q(1.4,.03),q(2.2,.03),q(3.5,.03),q(4.9,.03)],.009,'wireb')
        for y in PY: a=q(y); B([a,(a[0]-.25,a[1],a[2]-.0),(a[0]-.45,a[1],a[2]-.055)],.007) if 0 else None
    for x in(5.0,5.8,6.6,7.4,8.1): 
        for s in(1,-1): bx('wiring','dark',(x,s*.18,.705),(x+.02,s*.29,.745),.003)
    for i in range(6): bx('wiring','avio',(4.62+i*.0,-.30+i*.10,.735),(4.70,-.23+i*.10,.765),.004)
def tail():
    # парашют: два уложенных купола с ремнями
    lathe('chutepack','canvas',[(0,0),(.01,.11),(.04,.150),(.12,.160),(.22,.158),(.28,.135),(.30,0)],(14.02,0,.34),n=36,sy=1,sz=1.12); [box('chutepack','webbing',(14.17,0,.34),(.035,.33 if a else .05,.05 if a else .37),(0,0,0),bev=.008) for a in(0,1)] ; tube('chutepack','webbing',[(14.02,0,.34),(13.8,0,.20),(13.6,0,.08)],.02,n=10,smooth_path=5)
    # заряды ловушек в гондолах
    at=[]
    for s in(1,-1):
        for b in range(4):
            for i in range(8):
                for j in range(2): x=8.92+b*.44+i*.048; z=float(NB.par(x)[1])+.080; at.append(T4(x,s*.96+(-.035 if j else .035),z-.095,0,-PI/2,0))
    many('flares_in','brass',rev([(0,.0175),(.092,.0175),(.094,.015)],12),at,cap='brass')
    for s in(1,-1): bx('brakedrive','gearp',(9.0,s*7.055-.03,-.0+.02),(9.20,s*7.055+.03,.07),.01); [tube('brakedrive','chrome',[(9.15,s*7.055,.045),(9.42,s*(7.055)+d,.045+d*0)],.010,n=10) for d in(-.05,.05)]
    # фара в законцовке и огни
def pylon_in():
    for i,(y,x0) in enumerate(((2.17,5.98),(3.04,6.27),(3.93,6.60),(4.88,6.84))):
        zb=W0.z(7.4,y,-1)-.30; I=len(OBJ); bx(f'pyl{i+1}','gearp',(x0+.66,y-.035,zb+.035),(x0+1.42,y+.035,zb+.115),.008)
        for x in(x0+.80,x0+1.24): extr(f'pyl{i+1}','steel',[(x-.02,zb+.07),(x+.03,zb+.07),(x+.035,zb+.0),(x+.02,zb-.022),(x-.015,zb-.02),(x-.012,zb-.006),(x+.008,zb-.004),(x+.006,zb+.02)],y-.012,y+.012,'xz',bev=.002)
        cyl(f'pyl{i+1}','brass',(x0+1.02,y,zb+.135),.022,.05,n=18); cyl(f'pyl{i+1}','steel',(x0+1.02,y,zb+.02),.018,.07,n=16)
        for o in OBJ[I:]: mir(o)
def build():
    I=len(OBJ); gun(); klen(); avionics(); gear(); fuel(); controls_(); hydraulics(); wiring(); tail(); pylon_in(); return OBJ[I:]
CLR.update(gunsteel=(.028,.029,.032),shell=(.20,.22,.24),avio=(.09,.10,.105),mirror=(.75,.6,.35),battery=(.12,.13,.13),oxy=(.10,.24,.42),orange=(.55,.12,.01),tyre=(.018,.018,.018),wheelm=(.16,.24,.13),gearp=(.52,.55,.56),chrome=(.75,.75,.76),paint2=(.45,.47,.45),protector=(.035,.032,.03),foam=(.62,.36,.07),fuelp=(.50,.33,.08),rod=(.55,.57,.42),hyd=(.36,.12,.08),hydt=(.42,.14,.09),wireb=(.30,.13,.05),canvas=(.42,.40,.33),webbing=(.30,.31,.24))
MET.update(gunsteel=.7,shell=.6,mirror=1,chrome=1,wheelm=.2); RGH.update(gunsteel=.33,mirror=.03,chrome=.10,tyre=.85,foam=.95,protector=.7,canvas=.95,gearp=.4,avio=.55)
if __name__=='__main__':
    import sys,time; T=time.time(); reset(); build(); 
    if 'd' in sys.argv: duct()
    print('объектов',len(OBJ),round(time.time()-T,1)); mats(); print('граней',sum(len(o.evaluated_get(bpy.context.evaluated_depsgraph_get()).data.polygons) for o in OBJ))
    if 'q' in sys.argv: shot('shots/s_q.png',az=40,el=20,d=21,tgt=(6.6,0,.1),spp=20,lens=58)
    if 'n' in sys.argv: shot('shots/s_n.png',az=62,el=12,d=6.4,tgt=(2.6,0,-.2),spp=20,lens=50)
    if 'g' in sys.argv: shot('shots/s_g.png',az=60,el=-28,d=6.4,tgt=(5.6,0,-.5),spp=20,lens=50)
    if 'c' in sys.argv: shot('shots/s_c.png',az=75,el=20,d=9,tgt=(9.0,0,.2),spp=20,lens=50)

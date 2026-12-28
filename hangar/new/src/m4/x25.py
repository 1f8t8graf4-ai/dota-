# Х-25МЛ с начинкой и направляющая АПУ-68. Ось ракеты вдоль x, нос в нуле. Размеры: длина 3,72 м, корпус 275 мм, крыло 820, рули 493.
from g import *; from sys_ import many,rev,T4,bx
R0=.1375
OUT=[(.075,.078),(.19,.094),(.72,.1335),(.745,R0),(3.38,R0),(3.50,.128),(3.60,.098),(3.655,.060)]
ro=lambda x:float(np.interp(x,[p[0] for p in OUT],[p[1] for p in OUT]))
def sec(part,mat,a,b,t=.004,n=64,cap='skin',ends=(0,0),**k):
    """секция корпуса с толщиной"""
    X=sorted(set([a,b]+[p[0] for p in OUT if a<p[0]<b])); P=[(x,ro(x)) for x in X]+[(x,ro(x)-t) for x in X[::-1]]; return lathe(part,mat,P,n=n,shut=True,cap=cap,smooth=25,**k)
def cpatch(part,mat,x0,x1,a0,a1,h,cr=.008,r=R0,na=14,oval=False,**k):
    """накладка по кривизне корпуса: лючок, табличка. a: угол от левого борта к верху, cr: скругление углов"""
    A=np.linspace(a0,a1,na); am=(a0+a1)/2; L=(a1-a0)/2*r; cr=min(cr,L,(x1-x0)/2) if not oval else L; Q=[]
    for a in A:
        d=max(0,abs(a-am)*r-(L-cr)); e=cr-math.sqrt(max(0,cr*cr-d*d)); u,w=x0+e+1e-5,x1-e-1e-5; Q.append(np.array([(x,q*math.cos(a),q*math.sin(a)) for x,q in((u,r+h),(w,r+h),(w,r-.0012),(u,r-.0012))]))
    v,f=tubes(Q); return add(mesh(v,f,merge=0),part,mat,smooth=25,**k)
def hatch(x,a,w,h,s=1,n=4,mat='white',oval=False):
    """лючок с тёмной щелью и винтами заподлицо; a градусы вверх от борта, w длина, h высота по дуге"""
    a=math.radians(a); da=h/2/R0; g=.0011; f=(lambda q:q) if s>0 else (lambda q:PI-q); lo,hi=sorted((f(a-da),f(a+da))); cpatch('hatch','dark',x-w/2-g,x+w/2+g,lo-g/R0,hi+g/R0,.0002,oval=oval); cpatch('hatch',mat,x-w/2,x+w/2,lo,hi,.0008,oval=oval); m=.0095
    P=[(sx*(w/2-m),sz*(h/2-m)) for sx in(1,-1) for sz in(1,-1)] if n==4 else [(0,0)] if n==1 else [((i/(n-1)-.5)*(w-h*.9),0) for i in range(n)]
    many('hatch','steel',rev([(-.001,.0030),(.0004,.0030),(.0006,.0024)],10),[T4(x+u,(R0+.0008)*math.cos(q),(R0+.0008)*math.sin(q),0,0,0)@Euler((q,0,0)).to_matrix().to_4x4()@Matrix.Rotation(PI/2,4,'Z') for u,w1 in P for q in [f(a+w1/R0)]])
def screws(part,x,r,n,rb=.0031,mat='steel',ph=0): return many(part,mat,rev([(-.0012,rb),(.0005,rb),(.0007,rb*.8)],8),[T4(x,r*math.cos(a),r*math.sin(a),0,0,0)@Euler((a,0,0)).to_matrix().to_4x4()@Matrix.Rotation(PI/2,4,'Z') for a in np.linspace(ph,ph+2*PI,n,endpoint=False)])
def fin(part,mat,prof,t0,t1,r,cap='skin',edge=.0,**k):
    """перо: контур (x, радиус), толщина у корня t0 и на конце t1, ромбический профиль"""
    x0r,x1r,x0t,x1t,rt=prof; R=[]
    for q in(0,.5,1):
        a=x0r+(x0t-x0r)*q; b=x1r+(x1t-x1r)*q; z=r+(rt-r)*q; t=(t0+(t1-t0)*q)/2; R.append(np.array([(a,0,z),(a+(b-a)*.12,t,z),(a+(b-a)*.80,t,z),(b,t*.15,z),(b,-t*.15,z),(a+(b-a)*.80,-t,z),(a+(b-a)*.12,-t,z)]))
    v,f=tubes(R); return add(mesh(v,f,merge=0),part,mat,smooth=20,cap=cap,**k)
def turn(o,a): o.data.transform(Matrix.Rotation(a,4,'X')); return o
XA=[PI/4+i*PI/2 for i in range(4)]
def outside():
    # стекло головки, сетка, стальное кольцо
    A=np.linspace(0,PI/2*.93,9); g=[(.082-.080*math.cos(PI/2-a) if 0 else .082-.080*math.sin(a),.0775*math.cos(a)) for a in A]; g=g+[(.003,.004)]
    lathe('dome','lens2',[(x,r) for x,r in g]+[(x+.0035,max(r-.003,.0008)) for x,r in g[::-1]],n=48,shut=True,cap='glasscut',smooth=60)
    for k in range(5): a=A[1+k]; lathe('dome','gold',[(.082-.0804*math.sin(a)-.0006,.0779*math.cos(a)),(.082-.0804*math.sin(a)+.0008,.0779*math.cos(a)+.0004),(.082-.0804*math.sin(a)+.0008,.0779*math.cos(a)-.0010)],n=48,shut=True)
    for i in range(16): a0=2*PI*i/16; tube('dome','gold',[(.082-.0804*math.sin(a),.0780*math.cos(a)*math.cos(a0),.0780*math.cos(a)*math.sin(a0)) for a in A[:-1]],.0007,n=5)
    sec('head','steel2',.075,.19,.005); screws('head',.182,ro(.182)+.0005,16); 
    sec('head','white',.1915,.715,.004); screws('head',.70,ro(.70)+.0004,20); screws('head',.206,ro(.206)+.0004,16,ph=.2)
    lathe('head','white',[(.717,.133),(.717,.1405),(.733,.1415),(.747,.1415),(.747,.133)],n=64,shut=True,cap='skin')
    sec('ctl','white',.7485,1.13,.004); sec('fwd','white',1.132,1.46,.004); sec('fwd','white',1.462,1.62,.004); sec('motor','white',1.622,2.70,.004,cap='skin'); sec('aft','white',2.702,3.30,.004); sec('aft','white',3.302,3.655,.004)
    lathe('tailcap','white',[(3.656,.0585),(3.69,.052),(3.712,.036),(3.722,.012),(3.722,.0),(3.717,.0),(3.717,.010),(3.708,.033),(3.688,.048),(3.656,.0545)],n=40,cap='skin',shut=True,smooth=40); cyl('tailcap','dark',(3.7225,0,0),.011,.003,'x',n=20)
    for x,n in((1.12,20),(1.142,20),(1.452,20),(1.612,18),(1.632,18),(2.69,20),(2.712,20),(3.29,20),(3.312,20)): screws('screws',x,ro(x)+.0004,n)
    # полосы хомутов
    for x in(1.13,1.46,1.62,2.70,3.30): lathe('band','dark',[(x-.006,R0-.0070),(x+.008,R0-.0070),(x+.008,R0-.0046),(x-.006,R0-.0046)],n=64,shut=True)
    for i,a in enumerate(XA):
        turn(fin('canards.%d'%(i+1),'white',(.815,1.000,.985,1.075,.2465),.020,.006,R0+.004),a); o=turn(cyl('canards.%d'%(i+1),'steel',(.955,0,R0+.001),.022,.010,n=20),a)
        turn(fin('wings','white',(2.62,3.40,3.37,3.57,.41),.022,.007,R0-.002),a); turn(fin('ailerons','white',(3.505,3.585,3.425,3.505,.40),.010,.006,R0+.005) if 0 else box('wings','white',(3.06,0,R0+.005),(.90,.030,.016),bev=.005),a)
        # красная кромка на конце крыла
        turn(fin('wings','red',(3.345,3.560,3.371,3.5705,.4106),.0076,.0074,.396),a)
        # петли и приводы элерона
        turn(extr('wings','steel',[(3.36,R0+.02),(3.43,R0+.02),(3.42,R0+.055),(3.38,R0+.05)],-.017,.017,'xz',bev=.004),a)
    # боковые сопла двигателя между крыльями
    for s in(1,-1):
        M=Matrix.Translation((3.335,s*.112,0))@Matrix.Rotation(s*math.radians(28),4,'Z')
        c=cyl('_','steel',(0,0,0),.052,.36,'x',n=32,bev=0); c.data.transform(M@Matrix.Translation((.10,0,0)))
        for o in[o for o in OBJ if o['part']=='aft' and o['mat']=='white']: boole(o,c,keep=True)
        OBJ.remove(c); bpy.data.objects.remove(c)
        o=lathe('nozzle','hot',[(-.13,.046),(-.06,.030),(-.045,.026),(-.03,.027),(.10,.0495),(.10,.0535),(-.03,.036),(-.045,.034),(-.06,.037),(-.13,.050)],n=36,shut=True,cap='case'); o.data.transform(M); o=lathe('nozzle','black',[(-.046,.0),(-.046,.0262),(-.043,.0262),(-.043,.0)],n=24); o.data.transform(M)
    # лючки, разъём, бугели
    for s in(1,-1): hatch(.835,-2,.040,.044,s,1); hatch(1.045,-4,.090,.072,s,4); hatch(1.205,26,.096,.034,s,3,'steel2',True); hatch(1.395,-18,.030,.030,s,1,'white2',True); hatch(1.545,4,.052,.060,s,4)
    for x in(1.66,2.36): bx('lugs','steel',(x-.035,-.030,R0-.004),(x+.035,.030,R0+.012),.003); [bx('lugs','steel',(x-.035,s*.018-.010,R0+.010),(x+.035,s*.018+.010,R0+.026),.003) for s in(1,-1)]
    bx('lugs','dark',(1.21,-.028,R0-.004),(1.29,.028,R0+.010),.004); [cyl('lugs','brass',(1.225+i*.017,d,R0+.011),.0035,.004,n=8,bev=0) for i in range(4) for d in(-.012,.012)]
    for s in(1,-1): bx('conduit','white2',(1.50,s*R0-.004,-.016),(3.0,s*R0+.008,.016),.005) if 0 else None
    tube('conduit','white2',[(1.18,0,-R0-.004),(2.95,0,-R0-.004)],.014,n=14)
    for x in(.80,1.05,1.3): turn(box('hatch','dark',(x,0,R0),(.018,.004,.001),bev=0),PI*.35) if 0 else None
def disc(part,mat,x,r,t,holes=0,**k): return cyl(part,mat,(x,0,0),r,t,'x',n=48,**k)
def inside():
    # головка 24Н1: карданов подвес, зеркало, приёмник из четырёх площадок, гироскоп
    lathe('seeker','alu',[(.105,.068),(.13,.072),(.165,.072),(.165,.030),(.155,.030),(.150,.064),(.13,.066),(.108,.063)],n=48,shut=True,cap='frame')
    lathe('seeker','mirror',[(.082,.052),(.088,.053),(.100,.030),(.104,.012),(.096,.012),(.092,.030)],n=48,shut=True,cap='brass'); lathe('seeker','steel',[(.080,.0525),(.080,.057),(.092,.057),(.092,.0525)],n=48,shut=True)
    lathe('seeker','brass',[(.043,.006),(.043,.016),(.050,.018),(.056,.016),(.056,.006)],n=32,shut=True,cap='brass'); [tube('seeker','steel',[(.050,.016*math.cos(a),.016*math.sin(a)),(.082,.054*math.cos(a),.054*math.sin(a))],.0014,n=6) for a in(0,2*PI/3,4*PI/3)]
    for y in(-.0045,.0045):
        for z in(-.0045,.0045): bx('seeker','sensor',(.106,y-.004,z-.004),(.110,y+.004,z+.004),.0005)
    lathe('seeker','brass',[(.112,.010),(.150,.010),(.150,.030),(.142,.040),(.122,.040),(.112,.030)],n=40,shut=True,cap='brass'); [cyl('seeker','steel',(.120,s*.060,0) if i==0 else (.120,0,s*.060),.007,.018,'y' if i==0 else 'z',n=12) for i in(0,1) for s in(1,-1)]
    # электроника: пакет круглых плат на стойках
    X=[.215,.243,.271,.299,.327,.36,.395,.43,.465,.50,.535,.57]
    rng=np.random.default_rng(3)
    for i,x in enumerate(X):
        r=ro(x)-.012; disc('elec','pcb',x,r,.0018,bev=0,cap='pcb')
        for k in range(34):
            a=rng.uniform(0,2*PI); q=rng.uniform(.18,.90)*r; y,z=q*math.cos(a),q*math.sin(a); s=rng.integers(0,4)
            if s==0: cyl('elec','steel',(x+.007,y,z),.0045,.012,'x',n=10,bev=.001)
            elif s==1: box('elec','black',(x+.004,y,z),(.006,.012,.007),(rng.uniform(0,3),0,0),bev=.0008)
            elif s==2: cyl('elec','capb',(x+.006,y,z),.0036,.011,'x',n=10,bev=0)
            else: box('elec','brass',(x+.0045,y,z),(.007,.009,.009),(rng.uniform(0,3),0,0),bev=.001)
    for a in np.linspace(PI/4,2*PI+PI/4,4,endpoint=False): r=.072; tube('elec','steel',[(.17,r*math.cos(a),r*math.sin(a)),(.60,(r+.022)*math.cos(a),(r+.022)*math.sin(a))],.0032,n=8)
    for k,a in enumerate((0,.16,.32,PI,PI+.16)): tube('cable','wire' if k%2 else 'wireb',[(x,(ro(x)-.0085)*math.cos(a+.1*math.sin(x*9)),(ro(x)-.0085)*math.sin(a+.1*math.sin(x*9))) for x in np.linspace(.20,.74,12)],.0030,n=6)
    lathe('elec','alu',[(.600,.020),(.600,.112),(.612,.112),(.612,.020)],n=48,shut=True,cap='frame')
    # турбогенератор / батарея и баллон со сжатым воздухом: примерно
    for a in np.linspace(0,2*PI,6,endpoint=False): cyl('battery','battery',(.660,.066*math.cos(a),.066*math.sin(a)),.030,.074,'x',n=22,cap='battery'); cyl('battery','brass',(.700,.066*math.cos(a),.066*math.sin(a)),.007,.012,'x',n=10)
    # рулевые машинки: четыре цилиндра, качалки, валы
    lathe('servo','alu',[(.775,.030),(.775,.128),(.787,.128),(.787,.030)],n=48,shut=True,cap='frame'); lathe('servo','alu',[(1.105,.030),(1.105,.128),(1.117,.128),(1.117,.030)],n=48,shut=True,cap='frame')
    for i,a in enumerate(XA):
        turn(cyl('servo','steel',(.955,0,.108),.011,.060,n=18),a); turn(extr('servo','steel',[(.945,-.034),(.965,-.034),(.968,.010),(.942,.010)],.084,.092,'xy',bev=.002),a); turn(cyl('servo','gearp',(.862,-.030,.088),.0165,.110,'x',n=22),a); turn(tube('servo','chrome',[(.91,-.030,.088),(.952,-.030,.088)],.006,n=12),a); turn(cyl('servo','brass',(.806,-.030,.088),.007,.018,'x',n=10),a); turn(tube('servo','steel',[(.80,-.030,.088),(.79,-.02,.07),(.80,0,.052)],.0025,n=6,smooth_path=4),a)
    lathe('airball','gearp',[(1.000,0),(1.003,.018),(1.015,.034),(1.035,.042),(1.055,.042),(1.075,.034),(1.088,.018),(1.091,0)],n=36,cap='gearp'); cyl('airball','brass',(.985,0,0),.009,.035,'x',n=14); [tube('airball','steel',[(.97,0,0),(.92,.02*math.cos(a),.02*math.sin(a)),(.83,.05*math.cos(a),.05*math.sin(a)),(.80,.052*math.cos(a),.052*math.sin(a))],.0025,n=6,smooth_path=4) for a in XA]
    # боевая часть спереди и сзади: толстая сталь, взрывчатка, взрыватель
    def war(part,a,b,rr,t):
        k=t; lathe(part,'warsteel',[(a,.0),(a,rr*.55),(a+.03,rr*.86),(a+.07,rr),(b-.012,rr),(b,rr-.010),(b,0),(b-k,0),(b-k,rr-k),(a+.072,rr-k+.0005),(a+.032+k*.6,rr*.86-k*.8+.0005),(a+k*1.2-.0005,rr*.50),(a+k*1.2-.0005,0)],n=56,cap='warsteel',shut=True); lathe(part,'he',[(a+k*1.2+.0012,.0),(a+k*1.2+.0012,rr*.50-.0012),(a+.0325+k*.6,rr*.86-k*.8-.0012),(a+.072,rr-k-.0014),(b-k-.005,rr-k-.0014),(b-k-.005,0)],n=56,cap='he')
    war('war1',1.135,1.455,.131,.013); war('war2',2.86,3.235,.131,.012)
    for x0,x1,p in((1.395,1.50,'fuze'),(2.80,2.92,'fuze')): cyl(p,'brass',((x0+x1)/2,0,0),.026,x1-x0,'x',n=28,cap='brass'); cyl(p,'steel',((x0+x1)/2-.03*(1 if x0<2 else -1),0,0),.034,.02,'x',n=28)
    # автопилот между боевой частью и двигателем
    lathe('gyro','alu',[(1.475,.020),(1.475,.128),(1.483,.128),(1.483,.020)],n=48,shut=True,cap='frame')
    for i,(y,z) in enumerate(((.062,.045),(-.062,.045),(0,-.070))): cyl('gyro','alu',(1.545,y,z),.034,.075,'x',n=26,cap='frame'); lathe('gyro','brass',[(-.022,0),(-.022,.026),(.022,.026),(.022,0)],(1.545,y,z),n=24,cap='brass'); cyl('gyro','red' if i==2 else 'steel',(1.588,y,z),.010,.014,'x',n=12)
    for y,z in((.062,-.045),(-.062,-.045),(0,.085)): bx('gyro','avio',(1.505,y-.030,z-.018),(1.585,y+.030,z+.018),.003)
    # двигатель: стальная камера, заряд с каналом, воспламенитель, газоводы к двум боковым соплам
    lathe('case','steel2',[(1.632,.0),(1.632,.10),(1.650,.127),(1.68,.1315),(2.66,.1315),(2.70,.124),(2.735,.09),(2.75,.052),(2.75,.044),(2.728,.082),(2.695,.117),(2.655,.1265),(1.683,.1265),(1.655,.120),(1.642,.095),(1.642,.0)],n=64,cap='steelcut') 
    n=64; st=lambda r1,r2:[((r1 if (i//4)%2==0 else r2)) for i in range(n)]
    Rr=[]; 
    for x,ra,rb in((1.70,.052,.030),(2.12,.052,.030),(2.16,.024,.024),(2.60,.024,.024)): q=[(ra if math.cos(5*a)>.15 else rb) for a in np.linspace(0,2*PI,n,endpoint=False)]; Rr.append(np.array([(x,q[i]*math.cos(2*PI*i/n),q[i]*math.sin(2*PI*i/n)) for i in range(n)]))
    Ro=[np.array([(x,.1225*math.cos(2*PI*i/n),.1225*math.sin(2*PI*i/n)) for i in range(n)]) for x in(1.70,2.12,2.16,2.60)]; shell('grain','grain',Ro,Rr,'grain',smooth=30)
    lathe('case','liner',[(1.69,.1262),(2.64,.1262),(2.64,.1228),(1.69,.1228)],n=56,shut=True,cap='rubber')
    cyl('igniter','alu',(1.668,0,0),.030,.045,'x',n=26,cap='frame'); cyl('igniter','red',(1.70,0,0),.018,.03,'x',n=20); tube('igniter','wire',[(1.64,.0,0),(1.62,.03,.05),(1.60,.07,.10)],.003,n=6,smooth_path=4)
    # газоводы: от камеры вбок мимо задней боевой части
    war_=None
    for s in(1,-1): o=tube('gasduct','hot',[(2.74,0,0),(2.79,s*.03,0),(2.84,s*.08,0),(2.90,s*.105,0),(3.10,s*.112,0),(3.22,s*.108,0)],[.043,.036,.027,.021,.021,.040],n=20,smooth_path=5,cap='case',smooth=50)
    # хвост: приёмник линии, трассер
    lathe('tailunit','alu',[(3.36,.020),(3.36,.128),(3.368,.128),(3.368,.020)],n=48,shut=True,cap='frame'); cyl('tailunit','avio',(3.43,0,0),.058,.10,'x',n=30); cyl('tailunit','avio',(3.53,0,0),.045,.08,'x',n=30); cyl('tailunit','brass',(3.60,0,0),.020,.06,'x',n=20); 
    for k,a in enumerate((PI*.5-.12,PI*.5,PI*.5+.12)): tube('cable','wire' if k%2 else 'wireb',[(x,.1285*math.cos(a),.1285*math.sin(a)) for x in np.linspace(1.12,3.34,8)],.0028,n=6)
def clearwar():
    # выборка в задней боевой части под газоводы
    for s in(1,-1):
        c=tube('_','steel',[(2.70,s*.10,0),(2.84,s*.100,0),(2.90,s*.108,0),(3.10,s*.114,0),(3.32,s*.112,0)],.0265,n=20,smooth_path=4)
        for o in[o for o in OBJ if o['part']=='war2']: boole(o,c,keep=True)
        OBJ.remove(c); bpy.data.objects.remove(c)
def rail(at=(0,0,0)):
    """АПУ-68: балка с обтекателем, направляющая, замок, разъём"""
    I=len(OBJ); prof=[(-.050,.035),(-.050,.115),(-.038,.135),(.038,.135),(.050,.115),(.050,.035),(.036,.024),(-.036,.024)]; R=[]
    for x,k in((.98,.06),(1.03,.28),(1.12,.55),(1.25,.80),(1.42,1),(2.86,1),(2.98,.86),(3.05,.55)): R.append(np.array([(x,a*k,.085+(b-.085)*k) for a,b in prof]))
    S=[np.column_stack([q[:,0]+(.012 if i==0 else -.012 if i==len(R)-1 else 0),q[:,1]*(1-.007/max(.007,abs(q[:,1]).max())),q[:,2].mean()+(q[:,2]-q[:,2].mean())*(1-.006/max(.006,np.ptp(q[:,2])/2))]) for i,q in enumerate(R)]; shell('apu','railp',R,S,'skin',ends='shut',smooth=30); bx('apu','brass',(2.05,-.030,.060),(2.32,.030,.105),.004,cap='brass'); tube('apu','wire',[(1.5,.02,.075),(1.9,.022,.08),(2.4,.02,.08)],.007,n=8); extr('apu','steel',[(1.70,.040),(1.78,.040),(1.80,.085),(1.72,.100)],-.012,.012,'xz',bev=.003,cap='steelcut')
    for s in(1,-1): bx('apu','steel',(1.45,s*.030-.006,.004),(2.75,s*.030+.006,.026),.002); bx('apu','steel',(1.45,s*.030-(.012 if s>0 else 0),.004),(2.75,s*.030+(0 if s>0 else .012),.010),.001)
    for x in(1.80,2.24): bx('apu','steel',(x-.045,-.035,.130),(x+.045,.035,.170),.006); cyl('apu','steel',(x,0,.165),.012,.09,'y',n=14)
    for x in(1.55,1.95,2.10,2.45,2.70): [cyl('apu','steel',(x,s*.0502,z),.006,.003,'y',n=8,bev=0) for s in(1,-1) for z in(.055,.105)]
    bx('apu','dark',(2.40,-.052,.060),(2.52,.052,.100),.004); tube('apu','wire',[(1.42,.02,.06),(1.33,.02,.03),(1.27,.012,.006)],.009,n=10,smooth_path=5); bx('apu','red',(2.60,.050,.070),(2.64,.054,.085),.001)
    M=Matrix.Translation((0,0,R0+.001))
    for o in OBJ[I:]: o.data.transform(M)
def build(r=True):
    I=len(OBJ); outside(); inside(); clearwar(); 
    if r: rail()
    return OBJ[I:]
CLR.update(white=(.76,.76,.74),white2=(.60,.60,.57),steel2=(.52,.52,.51),lens2=(.02,.03,.03),gold=(.70,.45,.12),sensor=(.10,.05,.18),pcb=(.03,.16,.06),capb=(.55,.25,.04),warsteel=(.16,.17,.18),he=(.70,.52,.24),grain=(.23,.21,.19),liner=(.05,.04,.035),railp=(.45,.47,.46),mirror=(.75,.6,.35),gearp=(.52,.55,.56),chrome=(.75,.75,.76),battery=(.12,.13,.13),avio=(.09,.10,.105),wireb=(.30,.13,.05)); MET.update(steel2=.95,gold=.95,warsteel=.7,mirror=1,chrome=1); RGH.update(lens2=.05,gold=.25,white=.42,white2=.5,steel2=.28,mirror=.03,chrome=.1,sensor=.1)
if __name__=='__main__':
    import sys; reset(); build(); mats(); print('объектов',len(OBJ),'граней',sum(len(o.evaluated_get(bpy.context.evaluated_depsgraph_get()).data.polygons) for o in OBJ))
    if 'a' in sys.argv: shot('shots/x_a.png',az=50,el=14,d=6.2,tgt=(1.85,0,.05),res=(1500,760),spp=24,lens=55)
    if 'b' in sys.argv:
        c=box('_','steel',(1.8,-1.0,0),(6,2,2),bev=0)   # остаётся дальняя половина
        CAP=dict(skin=(.62,.05,.02),frame=(.45,.42,.10),glasscut=(.05,.25,.30),brass=(.6,.38,.10),case=(.40,.16,.05),steelcut=(.55,.55,.54),rubber=(.02,.02,.02),grain=(.35,.31,.27),he=(.85,.60,.22),warsteel=(.30,.31,.33),pcb=(.03,.25,.08),battery=(.1,.25,.3),gearp=(.4,.45,.5))
        for o in list(OBJ):
            if o is c: continue
            z=[v.co.y for v in o.data.vertices]
            if min(z)>=0: continue
            if max(z)<=0: OBJ.remove(o); bpy.data.objects.remove(o); continue
            if o['part'] in('elec','cable','apu','servo','gyro') and o['cap'] in(None,'') : continue
            # срез: дальняя половина и цвет среза отдельным материалом
            me=apply(o).data; bm=bmesh.new(); bm.from_mesh(me); r=bmesh.ops.bisect_plane(bm,geom=bm.verts[:]+bm.edges[:]+bm.faces[:],plane_co=(0,.0004,0),plane_no=(0,-1,0),clear_outer=True); e=[g for g in r['geom_cut'] if isinstance(g,bmesh.types.BMEdge)]; h=bmesh.ops.triangle_fill(bm,use_beauty=True,edges=e); K=o['cap'] or o['mat']; me.materials.clear() if 0 else None
            F=[g for g in h['geom'] if isinstance(g,bmesh.types.BMFace)]; q=bpy.data.materials.get('cap_'+K) or bpy.data.materials.new('cap_'+K); q.use_nodes=True; b=q.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=(*CAP.get(K,CLR.get(o['mat'],(.4,.4,.4))),1); b.inputs['Roughness'].default_value=.6; me.materials.append(q)
            for g in F: g.material_index=len(me.materials)-1; g.smooth=False
            bm.to_mesh(me); bm.free()
        OBJ.remove(c); bpy.data.objects.remove(c); shot('shots/x_b.png',az=-78,el=10,d=6.2,tgt=(1.85,0,.05),res=(1500,760),spp=24,lens=55)

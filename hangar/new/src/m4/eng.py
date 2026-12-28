# Р-95Ш: двухроторный, 8 ступеней компрессора, трубчато-кольцевая камера, 2 ступени турбины, нерегулируемое сопло. Плюс канал и мотоотсек.
from ext import *
EA=np.array([8.12,.915,-.335]); TL=math.atan2(.085,2.88)   # точка входа и наклон оси вниз к хвосту
# профиль внутренней стенки корпуса (вдоль оси от входа, радиус)
CAS=[(0,.300),(.10,.302),(.30,.300),(.62,.282),(.86,.262),(1.00,.262),(1.10,.300),(1.22,.318),(1.62,.318),(1.74,.300),(1.86,.292),(2.10,.300),(2.24,.305)]
HUB=[(0,.105),(.12,.125),(.34,.150),(.62,.176),(.88,.192),(1.0,.196)]
ci=lambda x:float(pchip([p[0] for p in CAS],[p[1] for p in CAS],[x])[0]); hu=lambda x:float(pchip([p[0] for p in HUB],[p[1] for p in HUB],[x])[0])
E=[]
def reg(o): E.append(o); return o
def ring_(part,mat,prof,cap=None,n=64,**k): return reg(lathe(part,mat,prof,n=n,shut=True,cap=cap,**k))
def blades(part,mat,x,r0,r1,n,ch,a0,a1,th=.10,cam=.10,sweep=0,roots=True):
    """венец лопаток: угол установки от a0 у корня до a1 на конце"""
    V=[];F=[]; u=[0,.12,.5,.88,1]; T=[.15,.8,1,.55,.12]; sec=5
    for b in range(n):
        ph=2*PI*b/n; o=len(V)
        for k in range(sec):
            q=k/(sec-1); r=r0+(r1-r0)*q; a=a0+(a1-a0)*q; c=ch*(1-.12*q); L=[]
            for s in(1,-1):
                it=range(5) if s==1 else range(3,0,-1)
                for i in it: p=u[i]-.5; w=cam*c*(1-4*p*p)+s*th*c*.5*T[i]; L.append((p*c,w))
            for p,w in L: dx=p*math.cos(a)-w*math.sin(a)+sweep*q; dt=p*math.sin(a)+w*math.cos(a); an=ph+dt/r; V.append((x+dx,r*math.cos(an),r*math.sin(an)))
        for k in range(sec-1): F+=[(o+k*8+i,o+k*8+(i+1)%8,o+(k+1)*8+(i+1)%8,o+(k+1)*8+i) for i in range(8)]
        F.append(tuple(o+(sec-1)*8+i for i in range(8))); F.append(tuple(o+i for i in range(8))[::-1])
    return reg(add(mesh(V,F,merge=0),part,mat,smooth=50))
def bolts(part,x,r,n,rb=.0055,h=.012,mat='steel'):
    V=[];F=[]
    for b in range(n):
        a=2*PI*b/n; c=(r*math.cos(a),r*math.sin(a)); o=len(V)
        for d in(-h/2,h/2): V+=[(x+d,c[0]+rb*math.cos(PI/3*i),c[1]+rb*math.sin(PI/3*i)) for i in range(6)]
        F+=[(o+i,o+(i+1)%6,o+6+(i+1)%6,o+6+i) for i in range(6)]+[tuple(o+i for i in range(6))[::-1],tuple(o+6+i for i in range(6))]
    return reg(add(mesh(V,F,merge=0),part,mat,smooth=20))
def flange(x,r,w=.022,h=.016,mat='ti',nb=36,part='eng_case'):
    ring_(part,mat,[(x-w/2,r),(x+w/2,r),(x+w/2,r+h),(x-w/2,r+h)],cap='case'); bolts(part,x,r+h*.55,nb,h=w+.008)
def build_engine(two=True):
    E.clear(); t=.006
    # корпус: вход, компрессор, камера, турбина
    def case(a,b,mat,part='eng_case',k=1):
        X=[p[0] for p in CAS if a<p[0]<b]; X=sorted(set([a,b]+X+list(np.linspace(a,b,6)))); ring_(part,mat,[(x,ci(x)) for x in X]+[(x,ci(x)+t) for x in X[::-1]],cap='case',smooth=25)
    for a,b,m in((0,.12,'alu'),(.12,.40,'alu'),(.40,.66,'ti'),(.66,1.0,'ti'),(1.0,1.70,'steelh'),(1.70,2.24,'hot')): case(a+.0005,b-.0005,m)
    for x,nb,m in((.0,44,'alu'),(.12,44,'alu'),(.40,40,'ti'),(.66,40,'ti'),(1.0,40,'ti'),(1.70,40,'steelh'),(2.24,44,'hot')): flange(x if x else .012,ci(x)+t-.001,mat=m,nb=nb)
    for x in(.20,.28,.475,.55,.73,.80,.87,.94): ring_('eng_case','ti' if x>.4 else 'alu',[(x-.004,ci(x)+t-.001),(x+.004,ci(x)+t-.001),(x+.004,ci(x)+t+.007),(x-.004,ci(x)+t+.007)],cap='case')
    # входной аппарат: кок и стойки
    reg(lathe('eng_nose','alu',[(-.150,0),(-.146,.018),(-.13,.040),(-.10,.064),(-.05,.089),(.0,.103),(.055,.108)],n=40)); blades('eng_nose','alu',.03,.104,.300,8,.085,0,0,th=.22,cam=0)
    # роторы: низкое давление 3 ступени, высокое 5
    st=[(.105,30,.062),(.215,34,.055),(.320,38,.050),(.445,46,.042),(.540,52,.038),(.630,58,.035),(.718,64,.032),(.800,70,.029)]
    for i,(x,n,c) in enumerate(st):
        part='rotor1' if i<3 else 'rotor2'; r0,r1=hu(x),ci(x)-.004; blades(part,'steel' if i<3 else 'steelb',x,r0-.002,r1,n,c,.55,1.02-.0*i)
        ring_(part,'steel',[(x-c*.42,r0-.022),(x+c*.42,r0-.022),(x+c*.42,hu(x+c*.42)),(x-c*.42,hu(x-c*.42))])
        ring_(part,'steelb',[(x-.012,.052),(x+.012,.052),(x+.006,.075),(x+.006,r0-.03),(x+c*.34,r0-.02),(x-c*.34,r0-.02),(x-.006,r0-.03),(x-.006,.075)])
        xs=x+c*.42+(st[i+1][0]-st[i+1][2]*.42-x-c*.42)/2 if i<7 else x+c*.42+.022; gap=min(.034,(xs-x-c*.42)*1.7); blades('stator','ti',xs,hu(xs)+.003,ci(xs)+.001,int(n*1.08),gap,-.42,-.42,cam=-.10)
        ring_('stator','ti',[(xs-gap*.42,hu(xs)+.0005),(xs+gap*.42,hu(xs)+.0005),(xs+gap*.42,hu(xs)+.004),(xs-gap*.42,hu(xs)+.004)])
    reg(lathe('rotor1','steel',[(-.04,.026),(2.12,.026)],n=24)); ring_('rotor2','steel',[(.40,.034),(1.92,.034),(1.92,.050),(1.80,.058),(1.0,.060),(.90,.052),(.40,.050)],n=36)
    ring_('rotor2','ti',[(.86,.10),(.90,.187),(1.02,.187),(1.10,.17),(1.70,.17),(1.70,.163),(1.10,.163),(1.02,.178),(.91,.178),(.875,.10)],cap=None)
    # спрямляющий аппарат и камера: 10 жаровых труб
    blades('stator','ti',.905,.197,.262,48,.05,-.05,-.05,th=.09,cam=0)
    for i in range(10):
        a=2*PI*i/10+PI/10; c=(.243*math.cos(a),.243*math.sin(a)); R=.0635
        P=[(1.075,.020),(1.09,.034),(1.115,.052),(1.15,R),(1.44,R),(1.54,.060),(1.62,.052)]; o=lathe('cans','hot2',[*P,*[(x,r-.003) for x,r in P[::-1]]],(0,*c),n=28,shut=True,smooth=30); reg(o)
        for x in(1.175,1.235,1.295,1.355,1.415): reg(lathe('cans','hot2',[(x-.004,R),(x+.012,R+.0035),(x+.012,R-.001),(x-.004,R-.002)],(0,*c),n=28,shut=True))
        V=[];F=[]
        for x,m,rh in((1.20,10,.0062),(1.265,10,.0075),(1.33,8,.0095),(1.39,8,.0095)):
            for j in range(m):
                b=2*PI*(j+.5*(x>1.23))/m; o=len(V); n_=np.array([0,math.cos(b),math.sin(b)]); u=np.array([1,0,0]); w=np.cross(n_,u); p=np.array([x,*c])+n_*(R+.0012); V+=[tuple(p+rh*(u*math.cos(PI/4*q)+w*math.sin(PI/4*q))) for q in range(8)]; F.append(tuple(range(o,o+8)))
        reg(add(mesh(V,F,merge=0),'cans','black'))
        reg(cyl('cans','steel',(1.055,*c),.013,.05,'x',n=12)); reg(tube('cans','steel',[(1.03,*c),(1.02,c[0]*1.18,c[1]*1.18),(1.02,c[0]*1.32,c[1]*1.32)],.006,n=8))
        b=a+PI/10; reg(cyl('cans','hot2',(1.27,.243*math.cos(b),.243*math.sin(b)),.016,.06,rot=(b,0,0),n=12)) if 0 else None
        # газосборник: от круглой трубы к сектору
        R0=[np.array([1.62,c[0]+.052*math.cos(q),c[1]+.052*math.sin(q)]) for q in np.linspace(0,2*PI,24,endpoint=False)]; R1=[]
        for q in np.linspace(0,2*PI,24,endpoint=False): rr=.247+.036*np.clip(1.5*math.cos(q-a),-1,1); aa=a+(PI/10*.98)*np.clip(1.5*math.sin(q-a),-1,1); R1.append(np.array([1.735,rr*math.cos(aa),rr*math.sin(aa)]))
        v,f=tubes([np.array(R0),(np.array(R0)+np.array(R1))/2,np.array(R1)],(0,0)); q=add(mesh(v,f,merge=0),'cans','hot2',smooth=50); m=q.modifiers.new('t','SOLIDIFY'); m.thickness=.003; bpy.context.view_layer.update(); apply(q); reg(q)
    reg(tube('eng_pipes','steel',[(1.0,(ci(1.0)+.045)*math.cos(q),(ci(1.0)+.045)*math.sin(q)) for q in np.linspace(0,2*PI,60)],.0075,n=8))
    # турбина: по ступени на ротор
    for x,n,c,part,al in((1.775,38,.045,'stator',-.9),(1.845,72,.034,'rotor2',.72),(1.925,40,.046,'stator',-.85),(2.005,64,.040,'rotor1',.70)):
        r0=.208 if x<1.9 else .200; blades(part,'hot2' if part=='stator' else 'hot',x,r0,ci(x)-.004,n,c,al,al*1.15,cam=.16*(1 if part!='stator' else -1),th=.16)
        if part!='stator':
            ring_(part,'hot',[(x-.016,.05),(x+.016,.05),(x+.009,.09),(x+.008,r0-.03),(x+c*.45,r0-.012),(x+c*.45,r0),(x-c*.45,r0),(x-c*.45,r0-.012),(x-.008,r0-.03),(x-.009,.09)]); bolts(part,x,.075,16,rb=.005,h=.045)
        else: ring_('stator','hot',[(x-c*.5,r0-.006),(x+c*.5,r0-.006),(x+c*.5,r0),(x-c*.5,r0)])
    # выхлоп: конус, стойки, сопло
    reg(lathe('cone','hot',[(2.06,.196),(2.12,.190),(2.28,.160),(2.46,.105),(2.60,.045),(2.64,.012),(2.645,0)],n=48)); blades('cone','hot',2.20,.165,.303,5,.11,0,0,th=.20,cam=0)
    N=[(2.245,.306),(2.40,.302),(2.60,.290),(2.80,.274),(2.90,.264)]; ring_('nozzle','hot',N+[(x,r+.005) for x,r in N[::-1]],cap='case',smooth=30); ring_('nozzle','hot',[(2.88,.268),(2.905,.263),(2.905,.274),(2.88,.276)],cap='case')
    for x in(2.40,2.58,2.74): ring_('nozzle','hot',[(x-.004,ci(2.24)-(x-2.24)*.055+.004),(x+.004,ci(2.24)-(x-2.24)*.055+.004),(x+.004,ci(2.24)-(x-2.24)*.055+.013),(x-.004,ci(2.24)-(x-2.24)*.055+.013)],cap='case')
    # коробка приводов снизу, генератор, насосы, маслобак
    G=lambda *a,**k:reg(box('gearbox',*a,**k)); C=lambda *a,**k:reg(cyl('gearbox',*a,**k))
    G('alu',(.62,0,-.352),(.44,.20,.085),bev=.016,seg=3); G('alu',(.62,0,-.318),(.30,.13,.05),bev=.012)
    for i in range(7):
        for s in(1,-1): C('steel',(.44+i*.06,s*.102,-.352),.0055,.012,'y',n=6,bev=0)
    C('steel',(.30,.055,-.355),.052,.20,'x',n=28); C('dark',(.19,.055,-.355),.046,.03,'x',n=28); [C('steel',(.23+i*.022,.055,-.355),.0535,.006,'x',n=28,bev=0) for i in range(6)]
    C('alu',(.31,-.058,-.36),.040,.17,'x',n=24); C('steel',(.20,-.058,-.36),.026,.06,'x',n=20); C('alu',(.92,.05,-.352),.043,.15,'x',n=24); G('alu',(.95,-.055,-.352),(.17,.085,.09),bev=.012); C('steel',(1.06,-.055,-.352),.020,.06,'x',n=16); C('red',(1.055,.05,-.352),.012,.10,'x',n=12)
    o=reg(cyl('gearbox','grey',(.62,.315,-.135),.055,.36,'x',n=28,bev=.02)); [reg(ring) for ring in[lathe('gearbox','steel',[(x-.008,.0555),(x+.008,.0555),(x+.008,.058),(x-.008,.058)],(.62,.315,-.135),n=28,shut=True) for x in(-.11,.11)]]
    G('dark',(.30,-.300,-.115),(.20,.07,.13),(.35,0,0),bev=.008); G('dark',(.55,-.305,-.12),(.17,.06,.12),(.38,0,0),bev=.008)
    # трубопроводы по корпусу
    def pipe(P,r=.0075,mat='steel',**k): reg(tube('eng_pipes',mat,P,r,n=9,smooth_path=7,**k))
    pc=lambda x,a,d=.03:(x,(ci(min(x,2.24))+d)*math.cos(a),(ci(min(x,2.24))+d)*math.sin(a)); D=math.radians
    for a,x0,x1,r,m in((205,.35,1.02,.009,'steel'),(218,.42,1.35,.007,'steel'),(230,.45,1.66,.006,'steel'),(-28,.38,1.02,.010,'steel'),(-40,.5,1.6,.007,'steel'),(20,.15,1.9,.006,'wire'),(26,.15,1.4,.006,'wire'),(160,.2,1.85,.0065,'wire'),(150,.2,1.2,.006,'steel'),(75,.45,1.66,.006,'steel'),(110,.3,1.0,.010,'alu')):
        X=np.linspace(x0,x1,6); pipe([pc(x0+.0,D(a-(12 if a<0 or a>180 else -8)),.02)]+[pc(x,D(a+2.5*math.sin(i*1.9)),.028) for i,x in enumerate(X)]+[pc(x1+.02,D(a+4),.008)],r,m)
        for x in np.linspace(x0+.12,x1-.1,3): p=pc(x,D(a+1),.026); reg(box('eng_pipes','dark',p,(.016,.03,.026),(D(a),0,0),bev=.003))
    for a0,a1,x in((-60,-150,.68),(-35,-120,.98),(200,150,1.36),(-20,35,1.12),(95,150,1.68)): pipe([pc(x+.01*i,D(q),.022+.012*math.sin(i)) for i,q in enumerate(np.linspace(a0,a1,7))],.0085 if x<1.3 else .006)
    pipe([(.84,.28,-.16),(.90,.25,-.28),(.94,.12,-.36)],.011); pipe([(.42,.30,-.17),(.36,.22,-.30),(.33,.12,-.36)],.011,'rubber')
    for a in(62,118): reg(box('eng_pipes','ti',pc(1.36,D(a),.02),(.10,.05,.035),(D(a)-PI/2,0,0),bev=.006)); 
    # узлы подвески
    for x in(.70,1.98):
        for a in(35,145): p=pc(x,D(a),.02); reg(box('mount','steel',p,(.05,.055,.045),(D(a)-PI/2,0,0),bev=.006)); q=pc(x,D(a-(8 if a<90 else -8)),.10); reg(tube('mount','steel',[p,q],.013,n=12)); reg(cyl('mount','steel',q,.02,.03,'x',n=14))
    reg(cyl('mount','steel',(.70,0,ci(.7)+.055),.017,.09,n=16)); reg(box('mount','steel',(.70,0,ci(.7)+.10),(.09,.07,.03),bev=.005))
    M=Matrix.Translation(EA)@Matrix.Rotation(TL,4,'Y')
    for o in E: o.data.transform(M)
    if two:
        for o in list(E): dup(o,(0,-2*EA[1],0))
def duct():
    """канал: от губы к двигателю, круглый на конце, с кольцами жёсткости; между каналом и двигателем резина"""
    def ring(x,off=0,n=72):
        q=(x-5.18)/(8.03-5.18); s=q*q*(3-2*q); hw=.256+(.300-.256)*s; hh=.350+(.300-.350)*s; y0=.965+(EA[1]-.965)*s; z0=-.162+(-.333+.162)*s; p=2.6-.6*min(1,q*1.6); P=even(sell(720,hw,z0+hh,z0-hh,z0,p,p,y0),n); P=inset(P,-off) if off else P; sm=lambda a,b,q:(lambda r:r*r*(3-2*r))(min(1,max(0,(q-a)/(b-a)))); P=np.array(P); P[:,1]+=.135*sm(5.75,6.35,x)*(1-sm(7.45,7.98,x))*np.clip((z0-P[:,1])/hh,0,1)**.8; return np.stack([np.full(n,x),P[:,0],P[:,1]],1)
    X=np.linspace(5.183,8.03,22); o=shell('duct','duct',[ring(x,.005) for x in X],[ring(x,0) for x in X],'duct',smooth=50); mir(o)
    for x in np.linspace(5.4,7.85,11): o=torus('duct','primer',[ring(x-.006,.005),ring(x-.006,.032),ring(x+.010,.032),ring(x+.010,.029),ring(x-.002,.029),ring(x-.002,.005)],'duct'); mir(o)
    o=torus('duct','rubber',[ring(8.02,.002),ring(8.03,.016),ring(8.075,.024),ring(8.115,.016),ring(8.118,.002)],'duct'); mir(o)
def shields():
    # стальные экраны между двигателем и хвостовой балкой, огнетушители
    for s in(1,-1):
        o=box('shield','steel',(9.25,s*.548,-.30),(1.2,.005,.62),bev=0); [box('shield','steel',(8.75+i*.25,s*.5445,-.30),(.02,.012,.60),bev=.002) for i in range(5)]
        cyl('extinguisher','red',(8.55,s*1.235,-.02),.052,.24,'x',n=24,bev=.02); cyl('extinguisher','brass',(8.41,s*1.235,-.02),.018,.05,'x',n=14); tube('extinguisher','steel',[(8.39,s*1.235,-.02),(8.35,s*1.20,.05),(8.45,s*1.05,.10),(8.8,s*.95,.12)],.006,n=8,smooth_path=5)
def build(two=True): I=len(OBJ); build_engine(two); duct(); shields(); return OBJ[I:]
CLR.update(steelh=(.30,.27,.23),steelb=(.33,.35,.37),hot2=(.36,.27,.17)); MET.update(steelh=.9,steelb=.95,hot2=.9); RGH.update(steelh=.42,steelb=.28,hot2=.48,duct=.45)
if __name__=='__main__':
    import sys; reset(); build(); mats(); print('граней',sum(len(o.data.polygons) for o in OBJ))
    if 'a' in sys.argv: shot('shots/en_a.png',az=52,el=16,d=6.2,tgt=(9.35,.92,-.38),res=(1500,800),spp=24,lens=62,show=lambda o:o['part'] not in('duct','shield'))
    if 'b' in sys.argv:   # половина корпуса снята
        c=box('_','steel',(9,1.915,-.3),(6,2,2),bev=0); 
        for o in list(OBJ):
            if o['cap']=='case' and o is not c: boole(o,c,keep=True)
        OBJ.remove(c); c.hide_render=True; mats(); shot('shots/en_b.png',az=70,el=14,d=6.2,tgt=(9.35,.92,-.38),res=(1500,800),spp=24,lens=62,show=lambda o:o['part'] not in('duct','shield','extinguisher') and o['part']!='gearbox')
    if 'c' in sys.argv: shot('shots/en_c.png',az=20,el=12,d=2.6,tgt=(8.4,.92,-.33),res=(1000,800),spp=24,lens=50,show=lambda o:o['part'] not in('duct','shield','extinguisher'))

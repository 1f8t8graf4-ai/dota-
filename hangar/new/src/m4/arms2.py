# Оружие Су-25 по чертежам и фото: Р-60М, С-25О и С-25Л в ПУ-О-25, Б-13Л, УБ-32, Х-29Л. Ось вдоль x, нос в нуле.
from arms import *; import x25,g
CLR.update(podl=(.40,.46,.50),podb=(.43,.455,.45),contg=(.30,.325,.315),wgr=(.235,.285,.290),knrl=(.120,.155,.140),tubebr=(.36,.255,.095),brownf=(.075,.036,.018),redp=(.42,.040,.028),nosebr=(.105,.026,.014),bandw=(.62,.62,.60))
RGH.update(podl=.46,podb=.42,contg=.38,wgr=.50,knrl=.62,tubebr=.55,brownf=.45,redp=.45,nosebr=.18,bandw=.5); MET.update(contg=.55,podb=.25)
UP=PI/2
def ha(part,mat,x,a,w,h,r,n=4,oval=False,slot='dark'):
    """лючок на корпусе радиуса r: тёмная щель, крышка, винты; a угол от левого борта вверх, градусы"""
    a=math.radians(a); da=h/2/r; q0=.0011; x25.cpatch(part,slot,x-w/2-q0,x+w/2+q0,a-da-q0/r,a+da+q0/r,.0003,r=r,oval=oval); x25.cpatch(part,mat,x-w/2,x+w/2,a-da,a+da,.0009,r=r,oval=oval); m=min(.0095,w*.16,h*.2)
    P=[(sx*(w/2-m),sz*(h/2-m)) for sx in(1,-1) for sz in(1,-1)] if n==4 else [(0,0)] if n==1 else [((i/(n-1)-.5)*(w-h*.9),0) for i in range(n)]
    many(part,'steel',rev([(-.001,.0030),(.0004,.0030),(.0006,.0024)],10),[T4(x+u,(r+.0009)*math.cos(q),(r+.0009)*math.sin(q),0,0,0)@Euler((q,0,0)).to_matrix().to_4x4()@Matrix.Rotation(PI/2,4,'Z') for u,w1 in P for q in [a+w1/r]])
def dots(part,mat,H,X,n,rb,a0=0,a1=2*PI,ph=0,h=.0004):
    """рядок одинаковых точек по кругу: отверстия, заклёпки"""
    return many(part,mat,rev([(-.0010,rb),(h,rb),(h+.0001,rb*.9)],8),[T4(x,(H.r(x)+.0001)*math.cos(a),(H.r(x)+.0001)*math.sin(a),0,0,0)@Euler((a,0,0)).to_matrix().to_4x4()@Matrix.Rotation(PI/2,4,'Z') for i,x in enumerate(X) for a in np.linspace(a0,a1,n,endpoint=False)+(i%2)*(a1-a0)/n/2+ph])
def clamp(part,x,r,w=.034,t=.0032,mat='white2',arcs=((-PI,PI),)):
    """хомут по корпусу"""
    for a0,a1 in arcs: x25.cpatch(part,mat,x-w/2,x+w/2,a0,a1-1e-4,t,cr=.002,r=r,na=30)
def lug(part,x,r,top,mat='steel'):
    bx(part,mat,(x-.055,-.034,r-.006),(x+.055,.034,r+.014),.006); bx(part,mat,(x-.024,-.012,r+.012),(x+.024,.012,top),.005); cyl(part,'dark',(x,0,top-.015),.0075,.028,'y',n=14)
def plug_(part,x,r,n=10):
    """штепсельный разъём сверху"""
    bx(part,'dark',(x-.045,-.022,r-.004),(x+.045,.022,r+.011),.004); [cyl(part,'brass',(x-.034+i*.017,d,r+.0115),.0035,.004,n=8,bev=0) for i in range(5) for d in(-.010,.010)]
def rings(part,mat,L,ro,ri,x0,x1,n=30,cap='gunsteel'):
    """много открытых труб одной сеткой"""
    V=[];F=[]
    for y,z in L:
        o=len(V)
        for x,r in((x0,ri),(x0,ro),(x1,ro),(x1,ri)): V+=[(x,y+r*math.cos(2*PI*i/n),z+r*math.sin(2*PI*i/n)) for i in range(n)]
        F+=[(o+k*n+i,o+k*n+(i+1)%n,o+((k+1)%4)*n+(i+1)%n,o+((k+1)%4)*n+i) for k in range(4) for i in range(n)]
    return add(mesh(V,F,merge=0),part,mat,smooth=40,cap=cap)
def cut(o,cs,keep=False):
    for c in cs: boole(o,c,keep=True); OBJ.remove(c); bpy.data.objects.remove(c)
    return o
def poly(part,mat,rings,smooth=20,cap='skin'): v,f=tubes([np.array(q,float) for q in rings]); return add(mesh(v,f,merge=0),part,mat,smooth=smooth,cap=cap)
# ---------- Р-60М. Порядок отсеков: головка, стержневая боевая часть, предохранитель и привод рулей, автопилот, радиовзрыватель, турбогенератор с газогенератором, двигатель
def r60():
    H=Hull([(.030,.0355),(.046,.0440),(.075,.0520),(.179,.0598),(.190,.0600),(2.060,.0600),(2.092,.0555)]); X=(.1790,.3250,.7530,1.1890)
    dome('head',.031,.0350,.0026); H.sec('head','steel2',.0300,.0400,.0034); H.sec('head','nosebr',.0403,.0740,.0032); H.sec('head','white',.0745,X[0]-.0007,.0030)
    H.sec('whs','white',X[0]+.0007,X[1]-.0007,.0030); H.sec('ctls','white',X[1]+.0007,X[2]-.0007,.0030); H.sec('fuzs','white',X[2]+.0007,X[3]-.0007,.0030); H.sec('mots','white',X[3]+.0007,2.058,.0030); H.sec('mots','steel2',2.059,2.092,.0050)
    for x in X: H.ring('head',x,.0036)
    for x,n in((.084,8),(.171,10),(.187,10),(.317,10),(.333,10),(.452,8),(.745,10),(.761,10),(.972,8),(1.181,10),(1.197,12),(2.046,12)): H.scr('screws',x,n,.0021)
    H.band('whs','redp',.200,.208); H.band('mots','dark',1.206,1.213); H.band('ctls','dark',.7415,.7440) if 0 else None
    for i in range(4):   # дестабилизаторы: сверху, снизу и по бокам
        a=i*PI/2; turn(x25.fin('ctls','white',(.066,.179,.074,.179,.0775),.013,.010,.046),a)
    for a in XA:
        turn(x25.fin('fins','white',(.290,.424,.404,.424,.145),.012,.004,.0625),a); turn(cyl('fins','steel',(.392,0,.0610),.012,.006,n=18),a); [turn(cyl('fins','steel',(.374+k*.018,0,.0655),.0022,.0125,'y',n=8,bev=0),a) for k in range(3)]
        turn(x25.fin('wings','white',(1.344,2.092,1.834,2.092,.195),.0125,.006,.0590),a); turn(box('wings','white',(1.76,0,.0615),(.60,.017,.007),bev=.0025),a)
        # ролерон: рамка и диск с насечкой
        turn(x25.fin('wings','white2',(1.905,2.097,1.905,2.097,.1965),.0115,.0115,.157),a); turn(box('wings','dark',(1.9035,0,.176),(.0022,.0085,.040),bev=0),a); turn(cyl('wings','steel',(2.066,0,.180),.0195,.0145,'y',n=30,bev=.001),a); turn(many('wings','dark',rev([(-.008,.0011),(.008,.0011)],6),[Matrix.Translation((2.066+.0165*math.cos(b),0,.180+.0165*math.sin(b)))@Matrix.Rotation(PI/2,4,'Z') for b in np.linspace(0,2*PI,14,endpoint=False)]),a); [turn(cyl('wings','steel',(x,0,.176),.0026,.0130,'y',n=8,bev=0),a) for x in(1.925,2.000)]
        # узлы крепления крыла к хомутам
        for x in(1.709,1.977): [turn(box('wings','white2',(x,s*.0078,.075),(.052,.004,.030),bev=.0012),a) for s in(1,-1)]; [turn(cyl('wings','steel',(x+u,0,.081),.0030,.0225,'y',n=8,bev=0),a) for u in(-.014,.014)]
    clamp('mots',1.510,.0600,.026); clamp('mots',1.709,.0600,.034); clamp('mots',1.977,.0600,.034)
    for d in(0,180,270): a=math.radians(d); x25.cpatch('hatch','steel2',.552,.780,a-.20,a+.20,.0022,r=.0600,cr=.004); x25.cpatch('hatch','black',.560,.772,a-.135,a+.135,.0030,r=.0600,cr=.004)   # антенны радиовзрывателя
    for s in(4,176): ha('hatch','white',.880,s,.034,.030,.0600,4); ha('hatch','steel2',.500,s,.026,.018,.0600,2,True)
    ha('hatch','white',1.020,38,.040,.026,.0600,4); ha('hatch','white',1.130,142,.030,.022,.0600,2)
    tube('fuzs','white2',[(.440,0,-.0602),(1.165,0,-.0602)],.0072,n=12); [clamp('fuzs',x,.0600,.012,.0085,arcs=((-UP-.16,-UP+.16),)) for x in(.52,.70,.88,1.06)]
    for x in(.595,1.265): bx('lugs','steel',(x-.022,-.016,.0580),(x+.022,.016,.0665),.002)
    cyl('lugs','brass',(1.225,0,.0605),.008,.006,n=14)
    nozzle('mots',2.045,2.094,.020,.041,.003)
    # начинка
    seeker(.056,.036); boards('seek',(.118,.134,.150,.165),H.r)
    n=54; [many('wh','steel2',rev([(.188,.0),(.188,.0021),(.316,.0021),(.316,.0)],6),[T4(0,q*math.cos(a),q*math.sin(a),0,0,0) for a in np.linspace(p,p+2*PI,k,endpoint=False)],cap='steelcut') for q,k,p in((.0535,n,0),(.0492,n-5,.06))]
    lathe('wh','he',[(.190,.0265),(.190,.0465),(.314,.0465),(.314,.0265)],n=52,shut=True,cap='he'); lathe('wh','alu',[(.184,.0238),(.184,.0258),(.320,.0258),(.320,.0238)],n=44,shut=True,cap='frame'); [lathe('wh','steel',[(x,.0238),(x,.0565),(x+.003,.0565),(x+.003,.0238)],n=48,shut=True,cap='steelcut') for x in(.1838,.3172)]
    [tube('wh','wire' if k%3 else 'red',[(.170,.012*math.cos(a),.012*math.sin(a)),(.250,.013*math.cos(a+.3),.013*math.sin(a+.3)),(.330,.012*math.cos(a+.6),.012*math.sin(a+.6))],.0026,n=6) for k,a in enumerate(np.linspace(0,2*PI,7,endpoint=False))]
    cyl('psm','brass',(.342,0,0),.030,.022,'x',n=30,cap='brass'); cyl('psm','red',(.342,.0,.036),.007,.018,'x',n=14); [cyl('psm','steel',(.342,.042*math.cos(a),.042*math.sin(a)),.005,.020,'x',n=10) for a in(.6,2.5,4.4)]
    steer('ctl',.392,.0555,l=.030); lathe('ctl','alu',[(.446,.010),(.446,.0560),(.450,.0560),(.450,.010)],n=44,shut=True,cap='frame')
    boards('ap',(.470,.492,.514,.536,.558),H.r); [cyl('ap','gearp',(.610,.026*math.cos(a),.026*math.sin(a)),.017,.052,'x',n=22,cap='gearp') for a in(UP,UP+2*PI/3,UP+4*PI/3)]; lathe('ap','alu',[(.645,.0),(.645,.0560),(.649,.0560),(.649,0)],n=44,cap='frame'); boards('ap',(.668,.690,.712,.734),H.r)
    boards('fuz',(.776,.800,.824,.848),H.r); cyl('fuz','avio',(.905,0,0),.046,.070,'x',n=34,bev=.003,cap='avio'); cyl('fuz','brass',(.955,0,0),.014,.022,'x',n=18,cap='brass')
    lathe('tg','alu',[(.980,.0),(.980,.0520),(.986,.0545),(1.030,.0545),(1.036,.0520),(1.036,0)],n=44,cap='frame'); [turn(box('tg','brass',(1.008,0,.043),(.034,.010,.016),bev=.002),a) for a in np.linspace(0,2*PI,8,endpoint=False)]
    cyl('tg','steel',(1.052,0,0),.008,.040,'x',n=14); lathe('tg','steel2',[(1.058,.010),(1.058,.036),(1.066,.036),(1.066,.010)],n=40,shut=True,cap='steelcut'); [turn(box('tg','steel2',(1.062,0,.041),(.010,.0025,.012),(.0,0,.5),bev=0),a) for a in np.linspace(0,2*PI,26,endpoint=False)]
    lathe('tg','steel',[(1.082,.0),(1.082,.030),(1.092,.044),(1.160,.044),(1.172,.030),(1.172,.0),(1.168,.0),(1.168,.028),(1.158,.0405),(1.094,.0405),(1.086,.028),(1.086,0)],n=40,cap='steelcut',shut=True); lathe('tg','grain',[(1.102,0),(1.102,.0375),(1.150,.0375),(1.150,0)],n=36,cap='grain')
    motor(1.200,2.030,.0560,.0030,.011)
    beam(.0600,((.52,.10),(.56,.35),(.64,.65),(.76,.90),(.88,1),(1.98,1),(2.10,.84),(2.17,.52)),w=.036,h=.092,lug=(1.05,1.55),shoe=(.90,1.95))
# ---------- С-25: калиберная ступень 266 мм сидит в пусковом контейнере О-25, боевая часть снаружи
RC=.2225
def cell_grid(part,mat,H,x0,x1,n,m,h=.0030,g=.22):
    """осколочная насечка: выпуклые квадраты"""
    V=[];F=[]; dx=(x1-x0)/m
    for i in range(m):
        a,b=x0+dx*(i+g/2),x0+dx*(i+1-g/2); ra,rb=H.r(a),H.r(b); e=dx*.10
        for j in range(n):
            t0,t1=2*PI*(j+g/2)/n,2*PI*(j+1-g/2)/n; et=(t1-t0)*.12; o=len(V)
            for x,t,r in((a,t0,ra-.001),(b,t0,rb-.001),(b,t1,rb-.001),(a,t1,ra-.001),(a+e,t0+et,ra+h),(b-e,t0+et,rb+h),(b-e,t1-et,rb+h),(a+e,t1-et,ra+h)): V.append((x,r*math.cos(t),r*math.sin(t)))
            F+=[(o+4,o+5,o+6,o+7)]+[(o+k,o+(k+1)%4,o+4+(k+1)%4,o+4+k) for k in range(4)]
    me=mesh(V,F,merge=0,normals=False); return add(me,part,mat,smooth=10,cap='warsteel')
def s25(laser=False):
    d=.90 if laser else 0; x=lambda a:a+d
    if not laser:
        H=Hull([(.0,.006),(.020,.014),(.305,.0790),(.318,.0800),(.345,.1020),(.400,.1250),(.590,.2060),(.610,.2090),(.750,.2090),(.770,.2060),(.905,.1580),(.920,.1500),(1.010,.1480),(1.020,.1380),(1.300,.1330)])
        lathe('fuse','brownf',[(0,0),(.0,.006),(.004,.0095),(.022,.0145),(.296,.0770),(.296,0)],n=48,cap='brass'); lathe('fuse','steel2',[(.2965,0),(.2965,.0785),(.316,.0800),(.316,0)],n=48,cap='steelcut'); H.band('fuse','dark',.150,.158); [cyl('fuse','dark',(.262,.0665*math.cos(a),.0665*math.sin(a)),.006,.012,rot=(PI/2+a,0,0) if 0 else (a-PI/2,0,0),n=10,bev=0) for a in(.2,PI+.2)]
        t=.017; P=[(q,H.r(q)) for q in(.317,.345,.400,.590,.610,.750,.770,.905,.920)]; lathe('whs','knrl',P+[(q,max(.03,r-t)) for q,r in P[::-1]],n=72,shut=True,cap='warsteel',smooth=30); cell_grid('whs','knrl',H,.402,.902,76,30)
        for q in(.604,.756): lathe('whs','knrl',[(q-.004,H.r(q)-.002),(q-.004,.2135),(q+.004,.2135),(q+.004,H.r(q)-.002)],n=72,shut=True)
        H.sec('whs','knrl',.921,1.022,.010,cap='warsteel'); H.scr('screws',.945,18,.0042); H.scr('screws',.990,18,.0042); H.scr('screws',.332,12,.0032)
        lathe('wh','he',[(q,max(.012,H.r(q)-t-.0022)) for q in(.322,.345,.400,.590,.610,.750,.770,.900)]+[(.900,0)],n=56,cap='he'); cyl('wh','brass',(.345,0,0),.022,.085,'x',n=24,cap='brass'); cyl('wh','warsteel',(.965,0,0),.135,.070,'x',n=48,cap='warsteel')
    else:
        H=Hull([(.140,.076),(.19,.082),(.66,.092),(.70,.0925),(.90,.112),(1.16,.146),(1.38,.169),(1.42,.170),(1.86,.170),(1.94,.166),(2.02,.140),(2.30,.133)])
        dome('head',.148,.0745); H.sec('head','steel2',.146,.200,.004); H.sec('head','white',.2015,.700,.004); H.scr('screws',.215,14); H.scr('screws',.685,16); H.ring('head',.7008,.004); seeker(.105,.066); boards('seek',(.225,.255,.285,.315,.345,.375),H.r); steer('ctl',.565,.086,l=.075)
        for a in XA: turn(x25.fin('fins','white',(.500,.665,.630,.690,.250),.016,.005,.091),a); turn(cyl('fins','steel',(.565,0,.0895),.016,.008,n=18),a)
        for s in(0,180): ha('head','white',.44,s,.085,.050,H.r(.44),4); ha('head','steel2',.30,s+34,.040,.022,H.r(.30),2,True)
        for k,a in enumerate((.1,.3)): tube('ctl','wire',[(q,(H.r(q)-.008)*math.cos(a),(H.r(q)-.008)*math.sin(a)) for q in np.linspace(.20,.68,8)],.0026,n=6)
        H.sec('whs','wgr',.7015,1.400,.010,cap='warsteel'); H.sec('whs','wgr',1.4015,2.02,.010,cap='warsteel'); H.ring('whs',1.4008,.004); H.band('whs','redp',1.408,1.428); H.scr('screws',.722,16); H.scr('screws',1.385,20,.0036); H.scr('screws',1.905,20,.0036)
        warhead('wh',.985,1.985,.135,.020,.50); cyl('wh','avio',(.86,0,0),.070,.12,'x',n=30); cyl('wh','brass',(.950,0,0),.024,.030,'x',n=20,cap='brass')
        for s in(0,180): ha('whs','steel2',1.62,s+20,.060,.036,.170,2,True)
    T=Hull([(x(1.045),RC),(x(3.32),RC),(x(3.60),.196)]); f=lambda a,b,ro,ri,mat='contg',part='cont':lathe(part,mat,[(x(a),ri),(x(a),ro),(x(b),ro),(x(b),ri)],n=80,shut=True,cap='skin')
    T.sec('cont','contg',x(1.060),x(3.60),.0045,n=80); f(1.040,1.062,RC+.004,RC-.0055,'bandw'); f(1.0625,1.104,RC+.0025,RC-.001,'bandw'); [x25.cpatch('cont','redp',x(1.064),x(1.103),a-.16,a+.16,.0034,r=RC,cr=.002) for a in(UP-.75,UP+.75,-UP-.7,-UP+.7)]
    f(1.118,1.130,RC+.0022,RC-.001); f(3.312,3.328,RC+.003,RC-.001); f(3.585,3.603,.2005,.190); T.scr('screws',x(1.083),24,.0036); T.scr('screws',x(3.300),28,.0032); T.scr('screws',x(3.340),28,.0032); T.scr('screws',x(3.572),24,.0030)
    [clamp('cont',x(q),RC,.030,.0030,'contg') for q in(2.10,2.60)]; [T.scr('screws',x(q)+s*.010,20,.0024) for q in(2.10,2.60) for s in(1,-1)]
    # защёлки переднего фланца
    for a in(UP-.35,UP+.35,-.45,PI+.45,-UP): turn(box('cont','steel',(x(1.112),0,RC+.008),(.070,.022,.012),bev=.003),a-UP); turn(cyl('cont','dark',(x(1.082),0,RC+.013),.0045,.026,'y',n=10),a-UP)
    # верхняя балка с узлами и клин стабилизатора
    I=len(OBJ); w=.052; z0=RC-.018; z1=RC+.040
    poly('lugs','contg',[[(x(q),y*k,z0+(z-z0)*k2) for y,z in((-w-.012,z0),(-w,z1-.008),(-w+.010,z1),(w-.010,z1),(w,z1-.008),(w+.012,z0))] for q,k,k2 in((1.22,.75,.35),(1.34,1,1),(3.18,1,1),(3.29,.9,.6))]); [dots('lugs','steel',Hull([(0,0),(9,0)]),(),1,.002) if 0 else None]
    [cyl('lugs','steel',(x(q),s*(w+.004),z0+.040),.0036,.006,'y',n=8,bev=0) for q in np.arange(1.40,3.16,.075) for s in(1,-1)]
    for q in(2.10,2.60): bx('lugs','steel',(x(q)-.060,-.036,z1-.004),(x(q)+.060,.036,z1+.012),.005); bx('lugs','steel',(x(q)-.024,-.012,z1+.010),(x(q)+.024,.012,z1+.040),.005); cyl('lugs','dark',(x(q),0,z1+.026),.0075,.028,'y',n=14)
    for q in(1.86,2.84): [bx('lugs','steel2',(x(q)-.050,s*.052-.030,z1-.010),(x(q)+.050,s*.052+.030,z1+.004),.004) for s in(1,-1)]
    plug_('lugs',x(2.35),z1-.004); tube('lugs','wire',[(x(2.40),.0,z1+.004),(x(2.56),.040,z1+.006),(x(2.90),.046,z1+.003),(x(3.16),.040,z1+.001)],.0055,n=8)
    poly('lugs','contg',[[(x(a),y,z) for a,y,z in q] for q in([(3.02,-.030,z1-.002),(3.40,-.030,z1-.03),(3.40,.030,z1-.03),(3.02,.030,z1-.002)],[(3.06,-.095,z1+.010),(3.395,-.115,z1+.046),(3.395,.115,z1+.046),(3.06,.095,z1+.010)])],smooth=10)
    b=x(1.035); lathe('noz','wgr',[(b,.1285),(b,.1330),(x(3.05),.1330),(x(3.05),.1285)],n=64,shut=True,cap='steelcut') ; motor(b+.014,x(2.96),.1270,.0050,.030,6)
    # сопловой блок: шесть наклонных сопел вокруг трассёра, четыре пера сложены назад
    lathe('noz','steel2',[(x(2.985),0),(x(2.985),.118),(x(3.010),.127),(x(3.060),.127),(x(3.060),0)],n=48,cap='steelcut')
    for i in range(6): a=i*PI/3; nozzle('noz',0,.150,.015,.031,.004,c=(x(3.055),.068*math.cos(a),.068*math.sin(a)))
    for a in XA: turn(box('noz','wgr',(x(3.30),0,.128),(.44,.112,.006),bev=.002),a); turn(cyl('noz','steel',(x(3.075),0,.124),.012,.110,'y',n=14),a); [turn(box('noz','steel',(x(3.075),s*.062,.118),(.050,.008,.036),bev=.002),a) for s in(1,-1)]
    cyl('noz','red',(x(3.12),0,0),.022,.14,'x',n=20)
# ---------- блок Б-13Л: пять С-13ОФ, 122 мм
def b13():
    R=.205; C=[(.122*math.cos(UP+2*PI*i/5),.122*math.sin(UP+2*PI*i/5)) for i in range(5)]; NP=[(.0,.0),(.0005,.022),(.012,.044),(.040,.074),(.090,.110),(.150,.139),(.230,.167),(.320,.188),(.410,.200),(.495,R)]
    H=Hull(NP[1:]+[(3.50,R),(3.56,.201)]); hole=lambda r,a,b,n=44:[cyl('_','steel',((a+b)/2,y,z),r,b-a,'x',n=n,bev=0) for y,z in C]
    # нос: сплошной обтекатель, пробитый пятью трубами
    o=lathe('pod','podb',NP+[(.495,.0)],n=96,cap='skin',smooth=60); cut(o,hole(.0668,-.2,.8)); lathe('pod','steel',[(-.004,0),(-.004,.006),(.004,.010),(.004,0)],n=18)
    for y,z in C:   # труба с косым передним краем
        t=lathe('tubes','steel',[(.0,.0634),(.0,.0665),(3.535,.0665),(3.535,.0634)],(0,y,z),n=44,shut=True,cap='gunsteel'); c=lathe('_','steel',[(p+.0015,max(0,r-.0006)) for p,r in NP]+[(3.60,R),(3.60,0)],n=96); boole(t,c,'INTERSECT',keep=True); OBJ.remove(c); bpy.data.objects.remove(c)
    H.sec('pod','podb',.4965,.620,.004,n=88); H.sec('pod','podb',.6215,1.980,.004,n=88); H.sec('pod','podb',1.9815,3.500,.004,n=88); H.sec('pod','podb',3.5015,3.560,.006,n=88)
    for x in(.4958,.6208,1.9808,3.5008): H.ring('pod',x,.004)
    for x,n in((.478,20),(.510,24),(.607,24),(.634,24),(1.300,24),(1.420,24),(1.968,24),(1.994,24),(2.710,24),(2.830,24),(3.488,28),(3.514,28)): H.scr('screws',x,n,.0030)
    def plug(x0,x1,r): o=cyl('pod','alu',((x0+x1)/2,0,0),r,x1-x0,'x',n=64,bev=0,cap='frame'); apply(o); cut(o,hole(.0668,x0-.1,x1+.1,36))
    plug(1.30,1.312,.2005); plug(2.35,2.362,.2005); plug(3.538,3.550,.1945)
    for x in(1.36,2.77): clamp('pod',x,R,.105,.0026,'podb',arcs=((UP-.95,UP+.95),)); [cyl('pod','steel',(x+u,(R+.003)*math.cos(UP+v),(R+.003)*math.sin(UP+v)),.0042,.004,rot=(v,0,0),n=8,bev=0) for u in(-.038,.038) for v in(-.86,-.6,.6,.86)]
    for a,x in((8,.86),(172,.86),(-14,2.20),(194,2.20)): ha('pod','podb',x,a,.090,.060,R,4)
    for a,x in((40,1.10),(140,1.10),(30,2.50),(150,2.50),(-40,3.20),(220,3.20)): ha('pod','steel2',x,a,.040,.020,R,1,True)
    for x in(.98,1.62,2.05,2.60,3.08): [x25.cpatch('hatch','dark',x-.030,x+.030,a-.022,a+.022,.0003,r=R,cr=.0044) for a in(-.50,PI+.50)]   # щели под отвёртку замков
    H.band('pod','redp',.640,.646)
    for y,z in C:
        I=len(OBJ); k=.0610
        lathe('rk','steel',[(.0,.0),(.004,.010),(.05,.022),(.105,.031),(.105,0)],n=40,cap='steelcut',smooth=40)
        lathe('rk','oliv',[(.106,0),(.106,.0314),(.16,.040),(.30,.054),(.42,.0605),(.56,k),(1.40,k),(1.40,0),(1.386,0),(1.386,.038),(.42,.038),(.26,.029),(.15,.013),(.15,0)],n=40,cap='warsteel',smooth=40); lathe('rk','he',[(.153,0),(.153,.0115),(.262,.0275),(.422,.0365),(1.383,.0365),(1.383,0)],n=40,cap='he')
        lathe('rk','ylw',[(1.02,k-.001),(1.0201,k+.0006),(1.0399,k+.0006),(1.04,k-.001)],n=40,shut=True); cyl('rk','brass',(1.415,0,0),.030,.030,'x',n=22,cap='brass')
        lathe('mot','steel2',[(1.432,0),(1.432,k),(2.66,k),(2.72,.050),(2.74,.030),(2.73,.026),(2.71,.044),(2.655,.0565),(1.438,.0565),(1.438,0)],n=40,cap='steelcut',shut=True); lathe('mot','grain',[(1.50,.014),(1.50,.0545),(2.62,.0545),(2.62,.014)],n=36,shut=True,cap='grain'); nozzle('mot',2.742,2.90,.017,.042,.004)
        for a in XA: turn(box('mot','steel',(2.87,0,.0505),(.24,.052,.004),bev=.001),a)
        for o in OBJ[I:]: o.data.transform(Matrix.Translation((.44,y,z)))
    for q in(1.53,2.03): lug('lugs',q,R,.257)
    bx('lugs','steel2',(1.66,-.030,R-.006),(1.90,.030,R+.008),.004); plug_('lugs',1.78,R+.005); bx('lugs','steel',(1.24,-.014,R-.004),(1.27,.014,R+.030),.003); bx('lugs','steel',(2.30,-.014,R-.004),(2.33,.014,R+.030),.003); bx('lugs','steel2',(3.02,-.030,R-.006),(3.10,.030,R+.006),.003)
# ---------- блок УБ-32А: тридцать две С-5, 57 мм. Шесть труб торчат вперёд, остальные выходят в косые отверстия двумя рядами
def ub32():
    R=.2405; NP=[(.100,.090),(.112,.0985),(.620,R)]; H=Hull(NP+[(1.450,R),(1.640,.236),(2.050,.205)])
    A6=[(.066*math.cos(2*PI*i/6),.066*math.sin(2*PI*i/6)) for i in range(6)]; A11=[(.130*math.cos(2*PI*i/11+UP),.130*math.sin(2*PI*i/11+UP)) for i in range(11)]; A15=[(.1895*math.cos(2*PI*i/15+UP),.1895*math.sin(2*PI*i/15+UP)) for i in range(15)]; B=A11+A15; C=A6+B
    solid=lambda e=0:lathe('_','steel',[(.1005+e,0)]+[(x+e,r) for x,r in NP]+[(1.7,R),(1.7,0)],n=120)
    cy=lambda L,r,a,b,n=30:many('_','steel',rev([(a,r),(b,r)],n),[T4(0,y,z,0,0,0) for y,z in L])
    kill=lambda c:(OBJ.remove(c),bpy.data.objects.remove(c))
    o=lathe('pod','podl',[(.100,.0),(.100,.090),(.112,.0985),(.618,R-.0005),(.618,R-.0050),(.114,.0940),(.104,.0880),(.104,0)],n=120,shut=True,cap='skin',smooth=30);
    for L in(A11,A15,A6): c=cy(L,.0312,-.2,.9); boole(o,c,keep=True); kill(c)
    for L in(A11,A15):
        t=rings('tubes','tubebr',L,.0311,.0296,.09,1.50); c=solid(.0012); boole(t,c,'INTERSECT',keep=True); kill(c)
    rings('tubes','podl',A6,.0318,.0296,.0,.30,36); rings('tubes','tubebr',A6,.0295,.0282,.004,1.50,36)
    lathe('pod','podl',[(.012,0),(.014,.004),(.098,.0300),(.110,.0300),(.110,0)],n=28,cap='skin',smooth=40)
    H.sec('pod','podl',.6195,1.449,.0045,n=96); H.sec('pod','podl',1.4505,1.700,.0045,n=96); H.sec('pod','podl',1.7015,2.050,.0045,n=96)
    for x in(.6188,1.4498,1.7008): H.ring('pod',x,.004)
    for x,n in((.603,26),(.634,28),(1.030,28),(1.434,30),(1.466,30),(1.686,30),(1.716,30),(2.036,28)): H.scr('screws',x,n,.0028)
    dots('hatch','black',H,(1.530,1.556,1.582,1.608,1.634),44,.0052,ph=.03)   # отверстия для выхода газов
    def plug(x0,x1,r):
        o=cyl('pod','alu',((x0+x1)/2,0,0),r,x1-x0,'x',n=64,bev=0,cap='frame'); apply(o)
        for L in(A6,A11,A15): c=cy(L,.0312,x0-.1,x1+.1,20); boole(o,c,keep=True); kill(c)
    plug(.66,.668,.2355); plug(1.05,1.058,.2355); plug(1.420,1.428,.2355)
    lathe('pod','dark',[(2.020,0),(2.020,.196),(2.026,.196),(2.026,0)],n=56); lathe('pod','steel2',[(2.044,.200),(2.044,.2085),(2.056,.2085),(2.056,.200)],n=72,shut=True)
    for a,x in((10,1.24),(170,1.24)): ha('pod','podl',x,a,.110,.070,R,4)
    for a,x in((-28,.90),(208,.90),(-20,1.36),(200,1.36)): ha('pod','steel2',x,a,.044,.020,R,1,True)
    for a in(-.18,PI+.18): x25.cpatch('hatch','dark',1.800,1.880,a-.05,a+.05,.0006,r=H.r(1.84),cr=.010)
    for k,L,s in((0,A6,.05),(1,A11,.36),(2,A15,.50)):
        V=[T4(s,y,z,0,0,0) for y,z in L]; e=1.45-s
        many('rk','brass',rev([(.0,0),(.002,.006),(.035,.012),(.047,.0155),(.047,0)],18),V,cap='brass'); many('rk','oliv',rev([(.048,0),(.048,.0165),(.105,.0272),(.285,.0272),(.300,.0225),(.300,0)],18),V,cap='warsteel'); many('mot','steel2',rev([(.301,0),(.301,.0270),(.800,.0270),(.822,.020),(.822,0)],18),V,cap='steelcut'); many('mot','dark',rev([(.823,0),(.823,.012),(.862,.017),(.862,0)],16),V)
    for q in(.88,1.13): lug('lugs',q,R-.001,.290)
    bx('lugs','steel2',(.955,-.030,R-.008),(1.055,.030,R+.007),.004); plug_('lugs',1.005,R+.003); bx('lugs','steel',(.70,-.013,R-.004),(.73,.013,R+.028),.003); bx('lugs','steel',(1.29,-.013,R-.004),(1.32,.013,R+.028),.003)
    poly('lugs','podl',[[(a,y,z) for a,y,z in q] for q in([(1.53,-.026,.234),(1.93,-.022,.212),(1.93,.022,.212),(1.53,.026,.234)],[(1.60,-.100,.252),(1.93,-.115,.300),(1.93,.115,.300),(1.60,.100,.252)])],smooth=10)
# ---------- Х-29Л: 3,875 м, корпус 380 мм, крыло 1,1 м; отсеки: головка, управление, боевая часть, двигатель, хвост
def x29():
    H=Hull([(.078,.0770),(.120,.0815),(.366,.1130),(.420,.1240),(.520,.1560),(.590,.1810),(.640,.1890),(.680,.190),(3.700,.190),(3.776,.176),(3.865,.150)]); X=(.366,.616,1.215,2.226,3.355)
    dome('head',.080,.0755); H.sec('head','steel2',.078,.122,.005); H.sec('head','white',.1235,X[0]-.0008,.004)
    H.sec('ctls','white',X[0]+.0008,X[1]-.0008,.004); H.sec('ctls','white',X[1]+.0008,X[2]-.0008,.004); H.sec('whs','white',X[2]+.0008,X[3]-.0008,.005); H.sec('mots','white',X[3]+.0008,X[4]-.0008,.004); H.sec('mots','white',X[4]+.0008,3.700,.004); H.sec('mots','steel2',3.7015,3.865,.004)
    for x in X: H.ring('head',x,.0045)
    for x,n in((.112,12),(.136,14),(.352,16),(.380,16),(.600,20),(.632,20),(1.196,24),(1.236,24),(1.547,0),(2.206,26),(2.300,26),(3.338,26),(3.374,26),(3.690,24),(3.714,24),(3.850,18)): H.scr('screws',x,n,.0032) if n else None
    for x in(1.547,1.790): lathe('whs','dark',[(x-.0010,.1893),(x-.0010,.1903),(x+.0010,.1903),(x+.0010,.1893)],n=72,shut=True)
    H.band('mots','dark',2.236,2.282,.0012); lathe('mots','steel2',[(3.860,.128),(3.860,.153),(3.872,.150),(3.872,.128)],n=64,shut=True)
    # торчащие замки отсеков: по восемь на стык
    for x in(.660,1.165,2.180): many('hatch','steel2',rev([(-.022,.0),(-.022,.006),(.022,.006),(.022,0)],8),[Matrix.Rotation(a,4,'X')@Matrix.Translation((x,0,.1885)) for a in np.linspace(PI/8,PI/8+2*PI,8,endpoint=False)]); many('hatch','dark',rev([(-.002,.0),(-.002,.0085),(.0012,.0085),(.0012,0)],10),[Matrix.Rotation(a,4,'X')@Matrix.Translation((x+.034,0,.1895))@Matrix.Rotation(PI/2,4,'Y') for a in np.linspace(PI/8,PI/8+2*PI,8,endpoint=False)])
    for i,a in enumerate(XA):
        turn(x25.fin('ctls','white',(.146,.350,.260,.339,.172),.012,.005,.083),a)      # дестабилизаторы на головке
        turn(x25.fin('fins','white',(.483,.893,.800,.893,.389),.026,.007,.176),a); turn(cyl('fins','white2',(.690,0,.1895),.056,.0060,n=40,bev=.001),a); turn(many('fins','steel',rev([(-.002,.0030),(.0030,.0030),(.0032,.0024)],8),[Matrix.Translation((.690+.046*math.cos(b),.046*math.sin(b),.1925))@Matrix.Rotation(-PI/2,4,'Y') for b in np.linspace(.2,.2+2*PI,10,endpoint=False)]),a)
        turn(poly('ctls','white',[[(.440,y,.118),(.600,y*2.2,.170),(.760,y*2.6,.1895),(.760,y*2.6,.170),(.440,y,.100)] for y in(-.020,.020)],smooth=12),a) if 0 else None
        # щёки перед рулями: плоские клинья на сужении корпуса
        turn(poly('ctls','white',[[(.395,-.010,.105),(.395,.010,.105),(.395,.010,.121),(.395,-.010,.121)],[(.560,-.052,.120),(.560,.052,.120),(.560,.046,.181),(.560,-.046,.181)],[(.760,-.060,.150),(.760,.060,.150),(.760,.052,.1915),(.760,-.052,.1915)]],smooth=14),a)
        turn(x25.fin('wings','white',(2.108,3.654,3.233,3.550,.560),.030,.010,.1875),a) if 0 else turn(x25.fin('wings','white',(2.108,3.550,3.233,3.550,.561),.030,.010,.1875),a); turn(box('wings','white',(2.86,0,.1950),(1.28,.038,.016),bev=.005),a)
        turn(x25.fin('wings','white2',(3.558,3.654,3.558,3.654,.420),.020,.012,.200),a); turn(x25.fin('wings','white',(3.552,3.654,3.552,3.654,.561),.012,.010,.424),a); [turn(box('wings','steel',(3.554,0,r),(.030,.026,.030),bev=.003),a) for r in(.235,.310,.395)]
        for x in(2.457,3.320): [turn(box('wings','steel2',(x,s*.021,.205),(.080,.010,.052),bev=.003),a) for s in(1,-1)]; [turn(cyl('wings','steel',(x+u,0,.215),.0055,.060,'y',n=10,bev=0),a) for u in(-.022,.022)]
        turn(box('hatch','dark',(3.600,0,.1900),(.0,.0,.0),bev=0),a) if 0 else None
    clamp('mots',2.457,.190,.030,.0040); clamp('mots',3.320,.190,.034,.0040)
    for s in(0,180): ha('hatch','white',.860,s,.220,.170,.190,4); ha('hatch','white',2.300,s,.095,.130,.190,4); ha('hatch','steel2',3.470,s+20,.125,.034,.190,2,True); ha('hatch','white',3.660,s-8,.070,.070,.190,1,True) if 0 else None; ha('hatch','steel2',1.100,s-26,.075,.022,.190,2,True); ha('hatch','steel2',1.262,s,.030,.030,.190,1,True); ha('hatch','steel2',2.140,s,.030,.030,.190,1,True)
    x25.cpatch('hatch','redp',.720,.850,UP-.22,UP+.22,.0040,r=.190,cr=.006); x25.cpatch('hatch','dark',.758,.812,UP-.09,UP+.09,.0052,r=.190,cr=.005)   # красная заглушка сверху
    bx('lugs','steel',(1.665,-.034,.186),(1.763,.034,.2045),.004); bx('lugs','steel',(2.585,-.034,.186),(2.683,.034,.2045),.004); bx('lugs','dark',(1.060,-.030,.187),(1.150,.030,.200),.004)
    tube('whs','white2',[(.880,0,-.1935),(2.410,0,-.1935)],.0165,n=14); [clamp('whs',x,.190,.034,.0165,arcs=((-UP-.12,-UP+.12),)) for x in(1.000,1.400,1.780,2.110)]
    H.band('whs','redp',1.930,1.944,.0006)
    seeker(.045+.030,.066); boards('seek',(.135,.165,.195,.225,.255,.285,.315,.342),H.r); lathe('ctl','alu',[(.372,.0),(.372,.108),(.378,.108),(.378,0)],n=44,cap='frame')
    [cyl('ctl','battery',(.460,.062*math.cos(a),.062*math.sin(a)),.026,.090,'x',n=20,cap='battery') for a in np.linspace(0,2*PI,6,endpoint=False)]; steer('ctl',.690,.176,l=.085)
    for y,z in((.095,.060),(-.095,.060),(0,-.110)): cyl('gyro','alu',(.915,y,z),.046,.060,'x',n=26,cap='frame')
    boards('gyro',(.990,1.020,1.050,1.080),lambda q:.182); lathe('ctl','gearp',[(1.115,0),(1.12,.030),(1.135,.060),(1.165,.070),(1.185,.055),(1.195,.025),(1.196,0)],n=34,cap='gearp')
    warhead('wh',1.232,2.120,.183,.024,.62); cyl('wh','brass',(2.155,0,0),.045,.050,'x',n=30,cap='brass')
    motor(2.300,3.330,.1845,.0060,.040,6); nozzle('noz',3.336,3.868,.052,.126,.006)
    for a in XA: turn(box('gyro','avio',(3.52,0,.158),(.20,.060,.026),bev=.004),a+PI/4)
    beam(.190,((1.02,.10),(1.08,.35),(1.20,.65),(1.36,.90),(1.52,1),(3.02,1),(3.16,.84),(3.24,.52)),w=.062,h=.150,lug=(1.92,2.42),shoe=(1.50,2.96))
KIT=dict(w348=r60,w363=s25,w439=lambda:s25(True),w366=b13,w186=ub32,w356=x29)
def build(k): I=len(OBJ); KIT[k](); return OBJ[I:]
if __name__=='__main__':
    import sys
    for k in sys.argv[1:]: reset(); build(k); mats(); print(k,'объектов',len(OBJ)); b=dict(w348=(1.05,3.4),w363=(1.8,5.8),w439=(2.2,6.8),w366=(1.8,5.4),w186=(1.05,3.8),w356=(1.95,6.0))[k]; shot(f'shots/{k}.png',az=50,el=14,d=b[1],tgt=(b[0],0,.03),res=(1100,560),spp=12,lens=55)

# Marder 1A1(-): длина 6,79, ширина 3,24, высота ~2,98 с прожектором; 6 катков, 20-мм Rh202 на вынесенной установке
from b3 import *
INST={}
def build():
    # корпус: нижний, клин носа, надстройка с наклонными бортами
    extr('hull','paint',[(.18,1.02),(.62,.46),(.95,.42),(6.25,.44),(6.62,.72),(6.60,1.05)],-.92,.92,bev=.012)
    P=lambda x,zb,zt,yb,yt:[(x,yb,zb),(x,yt,zt),(x,-yt,zt),(x,-yb,zb)]
    S=[P(.16,1.00,1.04,1.40,1.40),P(1.95,1.00,1.72,1.60,1.36),P(2.12,1.00,1.88,1.60,1.28),P(6.38,1.00,1.92,1.60,1.26),P(6.70,1.00,1.10,1.60,1.55)]
    v=[p for s in S for p in s]; f=[(i*4+k,i*4+k+1,(i+1)*4+k+1,(i+1)*4+k) for i in range(4) for k in range(3)]+[(i*4+3,i*4,(i+1)*4,(i+1)*4+3) for i in range(4)]+[(0,3,2,1),(16,17,18,19)]
    o=mesh(v,f); B=bmesh.new(); B.from_mesh(o.data if hasattr(o,'data') else o); bmesh.ops.recalc_face_normals(B,faces=B.faces[:]); B.to_mesh(o.data if hasattr(o,'data') else o); B.free(); add(o,'hull','paint',bev=.014,smooth=20)
    # волнорез, люк двигателя, решётки, механик
    box('hull','paint',(1.05,0,1.415),(.05,2.2,.10),(0,-.38,0),bev=.01); box('engine_deck','paint',(1.35,-.35,1.505),(.80,1.05,.02),(0,-.385,0),bev=.008)
    for i in range(8): box('engine_deck','dark',(1.10+i*.07,-.95,1.42+i*.0275),(.02,.55,.02),(0,-.385,0),bev=.003)
    cyl('driver','paint',(2.42,.62,1.93),.30,.06,'z',36,bev=.012)
    for a in(-.6,0,.6): box('driver','paint',(2.42-.38*math.cos(a),.62+.38*math.sin(a),1.93),(.09,.17,.09),(0,0,-a),bev=.01); box('driver','glass',(2.375-.38*math.cos(a),.62+.40*math.sin(a),1.935),(.015,.13,.05),(0,0,-a),bev=.003)
    for s in(1,-1):
        cyl('lights','dark',(.62,s*1.25,1.30),.09,.12,'x',24,bev=.01); cyl('lights','lamp',(.555,s*1.25,1.30),.07,.01,'x',24)
        # бортовой экран из секций
        for i in range(6): box('fender','paint',(.95+i*.93,s*1.61,.93),(.90,.025,.36),bev=.008)
        box('fender','paint',(3.45,s*1.42,1.04),(6.3,.40,.025),bev=.006); extr('fender','rubber',[(6.62,1.03),(6.86,.70),(6.83,.69),(6.59,1.01)],s*1.12,s*1.58,bev=0)
        for i in range(3): cyl('ports','paint',(4.05+i*.75,s*1.455,1.44),.075,.05,rot=(s*(-PI/2+.33),0,0),n=22,bev=.008); box('ports','glass',(4.05+i*.75,s*1.30,1.93),(.18,.05,.05),bev=.004)
        box('hull','paint',(5.6,s*1.40,1.60),(1.1,.16,.20),bev=.02)
    for x in(4.65,5.55): 
        for s in(1,-1): cyl('hull','paint',(x,s*.55,1.925),.33,.04,'z',32,bev=.01)
    box('hull','paint',(6.66,0,1.42),(.06,1.55,.75),(0,-.36,0),bev=.02)
    # башня и вынесенная пушка
    tx=3.55; lathe('turret','paint',[(1.90,.92),(1.96,.94),(2.05,.92),(2.24,.78),(2.27,.70),(2.27,0)],(tx,0,0),'z',56,smooth=24)
    for s in(1,-1): cyl('turret','paint',(tx+.12,s*.38,2.30),.27,.06,'z',32,bev=.01); cyl('turret','paint',(tx-.34,s*.40,2.34),.075,.16,'z',20,bev=.01); box('turret','glass',(tx-.41,s*.40,2.36),(.01,.08,.06),bev=.002)
    box('turret','paint',(tx+.0,0,2.36),(.62,.16,.26),bev=.03); 
    for q in range(6): cyl('turret','dark',(tx+.62,-.45+q*.18,2.26),.045,.26,rot=(0,.6,0),n=16,bev=.006)
    box('gun','paint',(tx-.10,0,2.58),(.95,.26,.24),bev=.04,seg=3); lathe('gun','steel_p',[(-1.95,.013),(-1.95,.028),(-1.70,.028),(-1.69,.017),(-.75,.021),(-.74,.034),(-.45,.036),(-.44,.06),(-.2,.06)],(tx-.10,0,2.60),'x',24); cyl('gun','dark',(tx-1.92,0,2.60),.012,.02,'x',14)
    box('gun','paint',(tx+.25,-.24,2.60),(.42,.20,.20),bev=.02); cyl('gun','dark',(tx-.55,.16,2.60),.014,.55,'x',12)
    # «Милан» справа на люке командира
    cyl('atgm','green',(tx+.10,-.56,2.62),.062,1.20,'x',24,bev=.01); box('atgm','green',(tx+.10,-.56,2.52),(.32,.10,.14),bev=.02); cyl('atgm','paint',(tx+.10,-.52,2.42),.035,.20,'z',14); cyl('turret','dark',(tx+.05,.62,2.52),.13,.18,'x',26,bev=.01); cyl('turret','lamp',(tx-.045,.62,2.52),.115,.01,'x',26)
    # ходовая
    R=.305; WX=[1.38,2.10,2.82,3.62,4.36,5.10]; zc=.37; yt=1.24
    for s in(1,-1):
        for i,x in enumerate(WX):
            INST.setdefault('road_wheel',dict(c=[WX[2],yt,zc],at=[]))['at'].append([x,s*yt,zc,0 if s>0 else 1])
            if i!=2 or s<0: tube('suspension','paint',[(x+.36,s*.98,.56),(x+.18,s*1.02,.46),(x,s*1.06,zc)],[.055,.048,.055],12); continue
            lathe('road_wheel','rubber',[(-.13,.258),(-.13,R),(-.02,R),(-.02,.258)],(x,s*yt,zc),'y',44); lathe('road_wheel','rubber',[(.02,.258),(.02,R),(.13,R),(.13,.258)],(x,s*yt,zc),'y',44)
            lathe('road_wheel','paint',[(-.13,.0),(-.13,.08),(-.05,.10),(-.05,.20),(-.12,.225),(-.128,.258),(.128,.258),(.12,.225),(.05,.20),(.05,.10),(.13,.08),(.13,.0)],(x,s*yt,zc),'y',44)
            for q in range(8): a=2*PI*q/8; cyl('road_wheel','paint',(x+.155*math.cos(a),s*(yt+.06),zc+.155*math.sin(a)),.022,.03,'y',10,bev=.003)
        for x,z,r in((.70,.72,.27),(6.12,.68,.26)): lathe('sprocket','paint',[(-.13,.0),(-.13,.08),(-.09,.14),(-.09,r*.8),(-.12,r*.92),(.12,r*.92),(.09,r*.8),(.09,.14),(.13,.08),(.13,.0)],(x,s*yt,z),'y',40)
        # лента
        Pt=[]
        def arc(cx,cz,r,a0,a1,n): Pt.extend((cx+r*math.cos(a0+(a1-a0)*i/n),cz+r*math.sin(a0+(a1-a0)*i/n)) for i in range(n+1))
        arc(.70,.72,.30,PI*.5,PI*1.28,14); Pt.extend([(1.30,.045),(5.18,.045)]); arc(6.12,.68,.29,-PI*.28,PI*.5,14); Pt.extend([(4.4,.93),(2.6,.93)]); Pt.append(Pt[0])
        L=[0]; 
        for a,b in zip(Pt,Pt[1:]): L.append(L[-1]+math.dist(a,b))
        N=round(L[-1]/.155); p=L[-1]/N
        def at(d):
            d%=L[-1]
            for i in range(len(L)-1):
                if L[i+1]>=d: t=(d-L[i])/(L[i+1]-L[i]+1e-9); return Vector((Pt[i][0]+(Pt[i+1][0]-Pt[i][0])*t,0,Pt[i][1]+(Pt[i+1][1]-Pt[i][1])*t))
        if s>0:
            box('track_link','track',(0,0,0),(p*.86,.44,.034),bev=.006); box('track_link','rubber',(0,-.11,-.026),(p*.62,.17,.03),bev=.006); box('track_link','rubber',(0,.11,-.026),(p*.62,.17,.03),bev=.006); box('track_link','track',(0,0,.045),(.05,.04,.07),bev=.006); INST['track_link']=dict(c=[0,0,0],at=[],len=L[-1])
        for i in range(N):
            a1,b1=at(i*p),at((i+1)*p); d=b1-a1; c=(a1+b1)/2; INST['track_link']['at'].append([round(c.x,4),s*yt,round(c.z,4),round(math.atan2(d.z,d.x),4)])
INNER=('track_link',)
if __name__=='__main__':
    import sys; reset(); build(); CLR.update(green=(.05,.07,.03)); quick_mats(); print(len(OBJ))
    for k in sys.argv[1]: cam_shot(f'../shots/ma_{k}.png',spp=16,res=(960,540),**{'a':dict(az=38,el=14,dist=11,tgt=(3.4,0,1.0),lens=60),'s':dict(az=90,el=0,dist=14,tgt=(3.4,0,1.2),lens=70)}[k])

# Кабина: титановая ванна, кресло К-36Л, ручка, РУД, педали, приборная доска, пульты, прицел
from ext import *; from pil3 import *
SA=math.atan2(.36,1.155)   # наклон спинки
def slab(part,mat,pts,off,cap='armor',**k):
    v,f=tubes([FB.ring3(x,off,64) for x in np.linspace(2.05,4.25,16)]); o=add(mesh(v,f,merge=0),part,mat,cap=cap,**k); return boole(o,prism(pts),'INTERSECT')
def S(part,mat,v,y,u,sv,sy,su_,bev=.006,rot=0,**k):
    """брусок в осях кресла: u вдоль спинки вверх, v вперёд от спинки"""
    O=np.array([3.735,0,-.20]); U=np.array([math.sin(SA),0,math.cos(SA)]); V=np.array([-math.cos(SA),0,math.sin(SA)]); c=O+U*u+V*v; return box(part,mat,(c[0],y,c[2]),(sv,sy,su_),(0,SA+rot,0),bev=bev,**k)
def sp(v,y,u): O=np.array([3.735,0,-.20]); U=np.array([math.sin(SA),0,math.cos(SA)]); V=np.array([-math.cos(SA),0,math.sin(SA)]); c=O+U*u+V*v; return (c[0],y,c[2])
def tub():
    X=np.linspace(2.19,4.1,14); o=shell('tub','armor',[FB.ring3(x,.062) for x in X],[FB.ring3(x,.080) for x in X],'armor'); boole(o,prism([(2.215,.372),(3.0,.338),(3.5,.378),(3.95,.422),(3.655,-.47),(2.215,-.47)]),'INTERSECT')
    slab('tub','armor',[(2.215,-.488),(3.68,-.488),(3.68,-.468),(2.215,-.468)],.0625); slab('tub','armor',[(2.19,-.488),(2.214,-.488),(2.214,.36),(2.19,.36)],.0625); slab('tub','armor',[(3.660,-.468),(3.684,-.468),(4.112,.90),(4.088,.90)],.055)
    for y in(-.30,-.1,.1,.30):   # сварные швы и рёбра снаружи пола
        box('tub','armor',(2.93,y,-.496),(1.42,.012,.018),bev=.003,cap='armor')
    # кромка борта, прокладка, замки
    for s in(1,-1):
        P=[(x,s*(FB.ring3(x,.05)[np.argmin(np.abs(FB.ring(x,.05)[:,1]-z)+np.where(FB.ring(x,.05)[:,0]>0,0,9))][1]),z) for x,z in((2.25,.375),(2.6,.36),(3.0,.345),(3.5,.386),(3.9,.42))]; tube('cabin','rubber',P,.011,n=10,smooth_path=6)
def seat():
    for s in(1,-1):   # направляющие и стойки
        S('seat','steel',.030,s*.125,.52,.030,.040,1.02,.004); S('seat','grey',.062,s*.125,.47,.034,.052,.90,.006)
        cyl('seat','steel',sp(.062,s*.165,.45),.017,.80,rot=(0,SA,0),n=16)
        for u in(.12,.42,.72): S('seat','dark',.050,s*.125,u,.07,.07,.035,.004)
    S('seat','grey',.10,0,.42,.030,.30,.56,.01)                                    # каркас спинки
    for u,h in((.235,.17),(.41,.16),(.575,.15)): S('seat','olive',.135,0,u,.045,.27,h,.018,seg=3)   # подушки спинки
    S('seat','grey',.115,0,.80,.10,.27,.23,.016); S('seat','black',.172,0,.795,.03,.20,.18,.014,seg=3)      # заголовник
    for s in(1,-1): S('seat','black',.19,s*.125,.79,.12,.035,.17,.012,rot=0); cyl('seat','grey',sp(.085,s*.165,.80),.032,.30,rot=(0,SA,0),n=20); cyl('seat','red',sp(.085,s*.165,.96),.020,.02,rot=(0,SA,0),n=16)
    S('seat','grey',.06,0,.93,.09,.20,.05,.01)
    # чашка: дно, борта, подушка с НАЗом
    box('seat','grey',(3.33,0,-.205),(.44,.40,.020),(0,.10,0),bev=.004); box('seat','olive',(3.32,0,-.165),(.42,.345,.055),(0,.10,0),bev=.016,seg=3)
    for s in(1,-1):
        o=extr('seat','grey',[(3.10,-.22),(3.56,-.22),(3.64,.05),(3.50,.045),(3.40,-.01),(3.16,-.06),(3.09,-.12)],s*.202,s*.212,'xz',bev=.003); box('seat','dark',(3.30,s*.222,-.12),(.22,.018,.07),(0,.1,0),bev=.004); tube('seat','yellow',[(3.16,s*.216,-.07),(3.14,s*.216,.0),(3.18,s*.216,.03)],.006,n=8,smooth_path=5)
    # ручки катапультирования: две красные петли между ног
    for s in(1,-1): tube('ejhandle','red',[(3.115,s*.012,-.165),(3.095,s*.012,-.09),(3.085,s*.016,-.045),(3.075,s*.036,-.022),(3.072,s*.062,-.030),(3.082,s*.070,-.060),(3.10,s*.052,-.095),(3.112,s*.02,-.115)],.0085,n=10,smooth_path=6)
    box('ejhandle','dark',(3.118,0,-.175),(.03,.07,.05),bev=.004); cyl('seat','grey',(3.45,0,-.31),.05,.17,n=20); cyl('seat','steel',(3.45,0,-.42),.034,.09,n=18)
    for s in(1,-1): tube('seat','wire',[(3.62,s*.19,.3),(3.60,s*.21,.1),(3.5,s*.225,-.05),(3.44,s*.23,-.2),(3.40,s*.25,-.36)],.0065,n=8,smooth_path=5)
def controls():
    # ручка управления
    tube('stick','steel',[(2.985,0,-.45),(2.99,0,-.32),(3.03,0,-.16),(3.075,0,-.02),(3.098,0,.045)],.0125,n=14,smooth_path=6); corr('stick','rubber',[(2.985,0,-.465),(2.985,0,-.42),(2.988,0,-.37)],.045,n=18,per=.018)
    lathe('stick','black',[(0,.012),(.006,.0165),(.03,.0175),(.06,.0165),(.09,.018),(.115,.021),(.135,.022),(.150,.017),(.156,.0)],(3.100,0,.035),n=18,rot=(0,-PI/2-.08,0)); box('stick','black',(3.083,0,.178),(.042,.038,.034),(0,-.1,0),bev=.008); cyl('stick','red',(3.066,.0,.193),.007,.010,'z',n=12); cyl('stick','grey',(3.090,.010,.198),.006,.010,n=12); box('stick','grey',(3.069,0,.142),(.012,.012,.036),(0,-.1,0),bev=.003)
    # РУД: два рычага на левом пульте
    for y in(.336,.362): tube('throttle','steel',[(3.14,y,.03),(3.12,y,.09),(3.105,y,.135)],.0055,n=10,smooth_path=4)
    for y in(.334,.364): o=cyl('throttle','black',(3.103,y,.158),.0165,.027,'y',n=18,bev=.004)
    box('throttle','dark',(3.13,.349,.035),(.20,.055,.012),bev=.003); [box('throttle','black',(3.13,y,.0425),(.18,.006,.003),bev=0) for y in(.336,.362)]
    # педали
    for s in(1,-1):
        y=s*.135; box('pedals','grey',(2.425,y,-.335),(.018,.115,.115),(0,-.35,0),bev=.004)
        for z in(-.375,-.35,-.325,-.30): box('pedals','dark',(2.437+(z+.335)*.35,y,z),(.008,.10,.008),(0,-.35,0),bev=.002)
        tube('pedals','steel',[(2.41,y,-.30),(2.40,y,-.10),(2.42,y*.9,.06)],.011,n=10); tube('pedals','steel',[(2.41,y,-.35),(2.33,y,-.40),(2.25,y*.8,-.42)],.009,n=10)
    tube('pedals','steel',[(2.42,-.16,.06),(2.42,.16,.06)],.013,n=12); box('floor','grey',(2.72,0,-.455),(.85,.62,.012),bev=.002); [box('floor','dark',(2.70,s*.135,-.446),(.34,.15,.006),bev=.002) for s in(1,-1)]
def dial(y,z,r,n=0):
    x=XP(z); a=TP; lathe('panel','black',[(.010,r*.965),(.0,r*.965),(-.0065,r*1.02),(-.0075,r*1.08),(-.005,r*1.13),(.003,r*1.15),(.010,r*1.15)],(x,y,z),n=30,rot=(0,a,0),smooth=40); cyl('panel','gauge',(x-.0005,y,z),r*.97,.0015,rot=(0,PI/2+a,0),n=30,bev=0)
    for i in range(4): k=PI/4+i*PI/2; cyl('panel','steel',(x-.003-.0,y+r*1.22*math.cos(k),z+r*1.22*math.sin(k)),.0032,.004,rot=(0,PI/2+a,0),n=8,bev=0)
TP=-.12; XP=lambda z:2.655+(z-.20)*math.tan(TP)   # доска чуть наклонена верхом от лётчика
def pnl(part,mat,pts,x0,t=.012,yaw=0,cy=0,**k):
    """панель: точки (y,z)"""
    o=extr(part,mat,pts,0,-t,'yz',**k); m=o.data
    for v in m.vertices: y,z=v.co.y,v.co.z; v.co.x+=XP(z)+x0
    if yaw: o.data.transform(Matrix.Translation((XP(.2),cy,0))@Matrix.Rotation(yaw,4,'Z')@Matrix.Translation((-XP(.2),-cy,0)))
    return o
PX=.86/740; UV=lambda px,py:(-(px-370)*PX, .405-(py-85)*PX)   # точка на фото доски -> (y,z)
DIALS=[(198,175,45),(198,268,42),(198,358,42),(193,432,30),(318,290,54),(318,425,58),(443,293,45),(443,397,43),(543,275,43),(541,370,42),(541,450,31),(611,450,31)]
def panel():
    c=lambda *q:[UV(*p) for p in q]
    pnl('panel','panelface',c((150,130),(240,80),(258,205),(330,232),(520,232),(556,60),(572,60),(668,130),(664,492),(150,492)),0,bev=.002); 
    pnl('panel','panelface',c((18,205),(150,130),(150,470),(40,470)),0,yaw=.0,bev=.002); pnl('panel','panelface',c((668,130),(735,175),(728,470),(664,470)),0,bev=.002)
    for px,py,r in DIALS: y,z=UV(px,py); dial(y,z,r*PX)
    y,z=UV(92,258); dial(y,z,44*PX)
    for (a,b,w,h) in((616,311,44,150),(613,167,86,112)): y,z=UV(a,b); box('panel','black',(XP(z)-.012+.012,y,z),(.022,w*PX,h*PX),(0,TP,0),bev=.004)
    # лампы и таблички
    for px,py,m in((190,102,'red'),(601,92,'red'),(233,97,'red')): y,z=UV(px,py); box('panel','black',(XP(z),y,z),(.016,.040,.026),(0,TP,0),bev=.003); box('panel',m,(XP(z)+.009,y,z),(.006,.032,.019),(0,TP,0),bev=.002)
    for i in range(5):
        for j in range(3): y,z=UV(690+j*18,215+i*21); box('panel','amber' if (i+j)%3 else 'red',(XP(z)+.002,y,z),(.010,.018,.020),(0,TP,0),bev=.002)
    for px,py in((110,322),(75,372),(60,345),(35,300),(130,205),(28,250),(35,370),(690,345),(715,350),(690,385),(720,390),(690,430),(715,435)): y,z=UV(px,py); cyl('panel','black',(XP(z)+.008,y,z),.0065,.018,rot=(0,PI/2+TP,0),n=12,r2=.0055,bev=.001); cyl('panel','white',(XP(z)+.0178,y,z+.003),.0012,.001,rot=(0,PI/2+TP,0),n=6,bev=0)
    for px in(405,430,455,480): y,z=UV(px,472); box('panel','white',(XP(z)+.004,y,z),(.012,.014,.030),(0,TP,0),bev=.003)
    v,f=tubes([FB.ring3(x,.084,64) for x in(2.4,2.6,2.8,3.0)]); c=add(mesh(v,f,merge=0),'_','steel')
    for o in[o for o in OBJ if o['mat']=='panelface']: boole(o,c,'INTERSECT',keep=True)
    OBJ.remove(c); bpy.data.objects.remove(c)
    # центральный пульт между коленями
    box('panel','cab',(2.61,0,-.10),(.11,.20,.26),(0,.0,0),bev=.006); [cyl('panel','black',(2.669,y,z),.012,.014,'x',n=14) for y in(-.06,0,.06) for z in(-.03,-.10,-.17)]
    # козырёк
    X=[2.36,2.50,2.62,2.72]; o=shell('hood','black',[np.array([[x,y,z] for y,z in hd(x,0)]) for x in X],[np.array([[x,y,z] for y,z in hd(x,.007)]) for x in X],'panel',smooth=50)
    # прицел АСП-17
    box('sight','dark',(2.55,0,.425),(.26,.125,.10),bev=.012); box('sight','dark',(2.60,0,.485),(.13,.105,.035),bev=.008); cyl('sight','lens',(2.60,0,.504),.036,.004,n=28); o=box('sight','reflector',(2.575,0,.572),(.004,.118,.135),(0,.72,0),bev=.001)
    for s in(1,-1): extr('sight','dark',[(2.53,.49),(2.68,.49),(2.63,.60),(2.545,.64),(2.525,.60)],s*.0605,s*.0665,'xz',bev=.002)
    box('sight','black',(2.70,0,.445),(.06,.09,.05),bev=.010); [cyl('sight','grey',(2.735,y,.445),.009,.012,'x',n=12) for y in(-.028,0,.028)]
def hd(x,t):
    q=(x-2.36)/.36; w=.27+.125*q-t; z1=.375+.105*q-t; z0=.20+.03*q+t; n=14; P=[(w*math.cos(a)*1.0,z0+(z1-z0)*math.sin(a)**.75) for a in np.linspace(0,PI,n)]; I=[((w-.012)*math.cos(a),z0+(z1-.012-z0)*math.sin(a)**.75) for a in np.linspace(PI,0,n)]; return P+I if t==0 else [(a*.999,b) for a,b in P]+[(a*.999,b) for a,b in I]
def consoles():
    for s in(1,-1):
        o=extr('console','cab',[(2.72,.075),(3.62,.045),(3.60,-.12),(2.74,-.12)],s*.275,s*.415,'xz',bev=.004); extr('console','cab',[(2.72,.080),(3.60,.052),(3.60,.055),(2.72,.083)],s*.285,s*.405,'xz')
        X=np.linspace(2.80,3.55,9) if s<0 else np.concatenate([np.linspace(2.78,3.0,3),np.linspace(3.29,3.56,4)])
        for i,x in enumerate(X):
            zt=.081-(x-2.72)*.0335; box('console','black',(x,s*.345,zt+.003),(.076,.112,.006),bev=.002)
            for j in range(3):
                y=s*(.312+j*.033); k=(i*3+j*2)%5
                if k<2: cyl('console','black',(x-.015,y,zt+.012),.0085,.014,n=14,bev=.0015); cyl('console','black',(x+.018,y,zt+.012),.0085,.014,n=14,bev=.0015)
                elif k==2: cyl('console','steel',(x,y,zt+.014),.0025,.020,n=8,rot=(.0,.35,0),bev=0); cyl('console','grey',(x,y,zt+.007),.006,.005,n=6,bev=0)
                elif k==3: cyl('console','grey',(x,y,zt+.012),.013,.013,n=18,bev=.002); box('console','white',(x,y,zt+.0195),(.016,.002,.001),bev=0)
                else: box('console','red' if j else 'amber',(x,y,zt+.009),(.02,.018,.007),bev=.002)
        # боковая стенка: щитки, трубки, жгуты
        for x in np.linspace(2.75,3.6,7):
            z=.20+(.03 if int(x*10)%2 else 0); yy=.425; box('console','cab',(x,s*yy,z),(.095,.022,.105),bev=.004); [cyl('console','black',(x+d,s*(yy-.016),z+e),.007,.012,'y',n=12,bev=.001) for d in(-.025,.025) for e in(-.025,.025)]
        for k,z in enumerate((.115,.10)): tube('console','wire',[(2.3,s*.40,z),(2.8,s*.432,z-.01),(3.2,s*.436,z+.004),(3.62,s*.43,z)],.006,n=8,smooth_path=6)
def build(p=1.0): I=len(OBJ); tub(); seat(); controls(); panel(); consoles(); pilot(p); return OBJ[I:]
CLR.update(olive=(.13,.14,.075),armor=(.40,.385,.35),panelface=(.19,.36,.41),gauge=(.012,.013,.014),amber=(.45,.22,.02),lens=(.02,.04,.05),reflector=(.25,.32,.30),cab=(.19,.36,.41)); MET['armor']=.8; RGH.update(armor=.45,lens=.05,reflector=.05,gauge=.25,black=.5)
if __name__=='__main__':
    import sys; reset(); build(); mats(); print('граней',sum(len(o.evaluated_get(bpy.context.evaluated_depsgraph_get()).data.polygons) for o in OBJ)); nt=lambda o:not(o['part']=='tub' and 0)
    if 'a' in sys.argv: shot('shots/c_a.png',az=40,el=22,d=3.0,tgt=(3.1,0,.15),res=(1100,900),spp=24,lens=55,show=lambda o:o['part'] not in('hood','tub') or 'panel' in o['part'])
    if 'b' in sys.argv: shot('shots/c_b.png',az=172,el=16,d=.95,tgt=(2.66,0,.22),res=(1200,900),spp=24,lens=28,show=lambda o:o['part'] not in('pilot','seat'))
    if 'c' in sys.argv: shot('shots/c_c.png',az=70,el=14,d=3.4,tgt=(3.1,0,.15),res=(1100,900),spp=24,lens=55)

# Блоки аппаратуры самолёта в разрезе: тонкий корпус, внутри плоские платы с деталями по рядам. И «Клён‑ПС» с оптикой внутри
from g import *; from insides import Acc,_B,rev0,CLR
from sys_ import rev,T4,bx,many
RYH=Matrix.Rotation(PI/2,4,'Z')   # ось тела вращения x разворачиваем вдоль y: детали стоят на плате лицом к левому борту
def card(part,x0,x1,y,z0,z1,rg,k=1.,A=None,skip=.07):
    """плата в плоскости xz: рамка, разъём сзади, ряды деталей на стороне левого борта"""
    own=A is None; A=A or Acc(part); w,h=x1-x0,z1-z0; box(part,'pcb' if rg.random()<.75 else 'pcb2',((x0+x1)/2,y,(z0+z1)/2),(w,.0018,h),bev=0,cap='pcb'); f=y+.0009
    A.put('alu',_B(w,.007,.004),T4((x0+x1)/2,y,z1-.002),None); A.put('alu',_B(w,.007,.004),T4((x0+x1)/2,y,z0+.002),None); A.put('dark',_B(.012,.010,h*.72),T4(x1-.006,y+.002,(z0+z1)/2)); A.put('gold',_B(.0126,.0016,h*.68),T4(x1-.006,y+.0075,(z0+z1)/2))
    st=.017/k; zs=np.arange(z0+.013,z1-.010,st); 
    for r,z in enumerate(zs):
        x=x0+.010; kind=rg.choice(['chip','can','res','cer','mix','mod'],p=[.26,.16,.20,.12,.18,.08])
        while x<x1-.026:
            t=kind if kind not in('mix','mod') else rg.choice(['chip','can','res','cer','el','trim'])
            if kind=='mod' and rg.random()<.4 and x+.05<x1-.026: A.put('steel',_B(.040,.010,st*.86),T4(x+.022,f+.005,z)); A.put('rosin',_B(.024,.0006,st*.42),T4(x+.022,f+.0103,z)); x+=.050; continue
            if rg.random()<skip: x+=.012; continue
            if t=='chip': A.put('black',_B(.0165,.0034,.0066),T4(x+.009,f+.0019,z)); A.put('gold',_B(.0045,.0004,.0040),T4(x+.009,f+.0038,z));  x+=.0225
            elif t=='can': A.put('steel',rev([(.0002,.0045),(.0062,.0040)],7),T4(x+.005,f,z)@RYH); x+=.0125
            elif t=='res': A.put(rg.choice(['mlt','wgrn','wblu','cer']),rev([(-.0043,.0019),(.0043,.0019)],6),T4(x+.007,f+.0022,z)); x+=.0160
            elif t=='cer': A.put('orange' if rg.random()<.5 else 'cer',rev([(-.0010,.0040),(.0010,.0040)],7),T4(x+.004,f+.0044,z)); x+=.0095
            elif t=='el': A.put('capb',rev([(.0002,.0056),(.0122,.0056),(.0128,.0049)],8),T4(x+.007,f,z)@RYH); x+=.0165
            else: A.put('wblu',_B(.0100,.0050,.0100),T4(x+.006,f+.0026,z)); A.put('brass',rev([(0,.0024),(.0008,.0024)],8),T4(x+.006,f+.0051,z)@RYH); x+=.0150
    if own: A.done(26)
def guts(part,a,b,seed,step=.036):
    """пакет плат в объёме a..b. Подробно там, где по умолчанию проходит срез, дальше от него плат меньше"""
    rg=np.random.default_rng(seed); a=np.array(a,float); b=np.array(b,float); near=a[1]<.02 and b[1]>-.06; Y=np.arange(-.012,b[1]-.014,step) if near else np.linspace(a[1]+.02,b[1]-.02,3); Y=[y for y in list(Y)+(list(np.arange(-.012-step,a[1]+.008,-step)) if near else []) if a[1]+.006<y<b[1]-.012]; A=Acc(part)
    keep=sorted(Y,key=lambda y:abs(y+.012))[:3 if near else 2]
    for i,y in enumerate(keep): card(part,a[0]+.012,b[0]-.004,y,a[2]+.004,b[2]-.004,rg,A=A,skip=.07 if near and i==0 else .30 if near else .42)
    # задняя кросс‑плата и жгуты к разъёмам на лицевой панели
    ym=(a[1]+b[1])/2; box(part,'pcb2',(b[0]-.002,ym,(a[2]+b[2])/2),(.0024,(b[1]-a[1])*.94,(b[2]-a[2])*.90),bev=0,cap='pcb')
    for z in(a[2]+.003,b[2]-.003): A.put('alu',_B((b[0]-a[0])*.96,(b[1]-a[1])*.96,.0022),T4((a[0]+b[0])/2,ym,z))
    A.done(26)
    for i,y in enumerate(keep[:2]):
        for q,m in enumerate(('wwht','wred','wblu','wyel')): tube(part,m,[(a[0]+.002,y+.004+q*.0022,a[2]+(b[2]-a[2])*.55),(a[0]+.007,y+.006+q*.0022,a[2]+(b[2]-a[2])*.35),(a[0]+.012,y+.004+q*.0022,a[2]+.012+q*.006)],.0011,n=5,smooth_path=4)
def hollow(o,a,b): return boole(o,box('_','steel',tuple((np.array(a)+b)/2),tuple(np.array(b)-np.array(a)),bev=0))
def klen_in():
    P='klen'; zc=-.365; rg=np.random.default_rng(31)
    # приёмный объектив за подвижным зеркалом: линзы в оправах, приёмник сзади
    lathe(P,'alu',[(0,.058),(0,.066),(.20,.066),(.235,.034),(.30,.034),(.30,.029),(.232,.029),(.196,.061),(.004,.061)],(.345,0,zc),n=48,shut=True,cap='steelcut')
    for x,r,c in((.012,.060,.011),(.055,.059,.008),(.120,.057,.007)):
        lathe(P,'lens2',[(x-c,0),(x-c*.62,r*.6),(x,r),(x+.004,r),(x+.004+c*.5,r*.6),(x+.004+c*.75,0)],(.345,0,zc),n=40,cap='glasscut'); lathe(P,'black',[(x-.004,r),(x-.004,r+.0015),(x+.008,r+.0015),(x+.008,r-.004),(x+.005,r)],(.345,0,zc),n=40,shut=True,cap='steelcut')
    for x in(.150,.168,.186): lathe(P,'black',[(x,.061),(x+.0015,.061),(x+.0015,.040),(x,.040)],(.345,0,zc),n=36,shut=True,cap='steelcut')
    lathe(P,'steel',[(.238,0),(.238,.0288),(.262,.0288),(.262,.016),(.290,.016),(.290,0)],(.345,0,zc),n=30,cap='steelcut'); lathe(P,'gold',[(.2365,0),(.2365,.006),(.238,.006)],(.345,0,zc),n=16)
    # излучатель: кристалл и лампа в отражателе, зеркала резонатора по краям, бачок охлаждения
    zl=-.485; lathe(P,'steel2',[(0,.034),(.0,.030),(.02,.028),(.30,.028),(.32,.030),(.32,.034)],(.37,0,zl),n=40,shut=True,cap='steelcut'); lathe(P,'gold',[(.045,.0275),(.045,.0262),(.275,.0262),(.275,.0275)],(.37,0,zl),n=40,shut=True,cap='brass')
    lathe(P,'wred',[(.050,0),(.050,.0040),(.270,.0040),(.270,0)],(.37,0,zl+.010),n=18,cap='brass'); lathe(P,'lens2',[(.040,0),(.040,.0052),(.280,.0052),(.280,0)],(.37,0,zl-.011),n=18,cap='glasscut')
    for x in(.030,.290): lathe(P,'steel',[(x-.006,0),(x-.006,.0278),(x+.006,.0278),(x+.006,0)],(.37,0,zl),n=30,cap='steelcut')
    for x in(.004,.312): lathe(P,'mirror',[(x,0),(x,.014),(x+.004,.014),(x+.004,0)],(.37,0,zl),n=24,cap='glasscut')
    tube(P,'rubber',[(.40,-.028,zl+.020),(.45,-.075,zl+.03),(.60,-.10,-.42),(.72,-.10,-.35)],.008,n=10,smooth_path=6); tube(P,'rubber',[(.66,-.028,zl+.018),(.70,-.07,zl+.05),(.74,-.09,-.38)],.008,n=10,smooth_path=6); cyl(P,'copper',(.74,-.095,-.30),.034,.11,'z',n=26)
    # привод зеркала: рычаг и моторчик под потолком
    cyl(P,'steel2',(.335,-.095,-.235),.020,.060,'x',n=22); cyl(P,'brass',(.300,-.095,-.235),.006,.014,'x',n=12); tube(P,'steel',[(.292,-.095,-.235),(.278,-.080,-.29),(.268,-.070,-.335)],.0045,n=8,smooth_path=4)
    # электроника за оптикой и над ней
    A=Acc(P)
    for y in(-.012,-.055,-.098): card(P,.700,.915,y,-.350,-.170,rg,A=A); card(P,.735,.915,y,-.525,-.372,rg,A=A)
    for y in(-.012,-.055): card(P,.430,.680,y,-.270,-.170,rg,A=A)
    for z in(-.361,): A.put('alu',_B(.24,.28,.004),T4(.81,-.01,z))
    A.put('alu',_B(.004,.28,.17),T4(.690,-.01,-.262)); A.done(26)
    for q,m in enumerate(('wwht','wred','wblu','wwht','wyel')): tube(P,m,[(.635,-.004-q*.003,zc),(.665,-.006-q*.003,zc-.02),(.690,-.010-q*.003,-.40),(.735,-.012-q*.003,-.43)],.0014,n=5,smooth_path=5)
    for x in(.345,.62): bx(P,'alu',(x-.006,-.146,-.445),(x+.006,-.064,-.440),.001)

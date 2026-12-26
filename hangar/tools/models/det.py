# Мелочь, по которой глаз узнаёт настоящий самолёт: огни, антенны, разрядники, мачта с проводом, приёмник давления
import numpy as np, math
from kit import *
AB={'mig29','su27','mig23','su17','mig25','jh7a','su15','su11e','su7','mig19','q5','yak28','f104','f106','f100','f4d','f11','mig21','f14','f4','f16','f16xl','f2j','f18','f5','m2000','jaguar','ja37','lightning','mirage3','miragef1','j35','jas39','t2j','tornado'}
OLD={'mig15','mig17','la174','yak30','f86','f84g','f84f','f89','me262','ar234','he162','meteor','attacker','seahawk','md450','j29','p59','bi','ariete','hunter','vautour','su11e','narval','a32'}
BLUNT={'bi'}
def blade(m,x,y,z,h,c,s=1,t=.16):
    # пластинка антенны: s=1 вверх, -1 вниз
    o=m.part; m.part=17; wing(m,[(z,x,c,0,t),(z+s*h*.75,x+c*.28,c*.66,0,t),(z+s*h,x+c*.46,c*.40,0,t)],t,'d',7,vert=1,yc=y,mir=0,tip=0,ns=1); m.W.pop(); m.part=o
def lamp(m,x,y,z,g,r=.045,l=.17,mir=0):
    o=m.part; m.part=16; loft(m,[(x-l*.55,.006,z+.006,z-.006,2,None,None,y),(x-l*.3,r*.8,z+r*.8,z-r*.8,2,None,None,y),(x,r,z+r,z-r,2,None,None,y),(x+l*.45,.008,z+.008,z-.008,2,None,None,y)],g,10,6); m.K.pop(); m.part=o
def heli(m,F):   # вертолёт: огни на крыле и хвосте, плавники антенн на балке, маяк
    V=np.concatenate(m.V); D=np.concatenate(m.D); H=[w for w in m.W if not w[3] and not w[4]]; W=max(H,key=lambda w:w[2][-1][0])[2] if H else None; f=lambda x,i:float(np.interp(x,[q[0] for q in F],[q[i] for q in F])); x1=F[-1][0]
    w=(W[-1][0],W[-1][1]+W[-1][2]*.2,W[-1][3]) if W else (f(x1*.33,1)+.02,x1*.33,.1)
    for sd,g in((1,'y'),(-1,'x')): lamp(m,w[1],sd*(w[0]+.02),w[2]+.04,g,.05,.2)
    for q,h in((.62,.30),(.72,.22)): x=x1*q; blade(m,x,0,f(x,2)-.02,h,.26)
    for q in(.58,.68): x=x1*q; blade(m,x,0,f(x,3)+.02,.18,.22,-1)
    lamp(m,x1*.80,0,f(x1*.80,2)+.03,'x',.06,.2)
def detail(n,m,F,jet):
    if not F: return
    if n in __import__('heli').HELI: return heli(m,F)
    V=np.concatenate(m.V); D=np.concatenate(m.D); top=lambda x:float(np.interp(x,[q[0] for q in F],[q[2] for q in F])); bot=lambda x:float(np.interp(x,[q[0] for q in F],[q[3] for q in F])); L=float(np.ptp(V[:,0])); x0=F[0][0]; x1=F[-1][0]; Lf=x1-x0
    H=[w for w in m.W if not w[3] and not w[4]]; W=max(H,key=lambda w:sum((b[0]-a[0])*(a[2]+b[2])/2 for a,b in zip(w[2][:-1],w[2][1:])))[2] if H else None
    fin=[w for w in m.W if w[3] and not w[4] and w[2][-1][0]>w[2][0][0]]
    if W:   # огни на концах крыла: левый красный, правый зелёный. y вправо
        e=W[-1]; yt=e[0]; xt=e[1]; zt=e[3]; r=.030+.0022*L**.9
        for sd,g in((1,'y'),(-1,'x')): lamp(m,xt+e[2]*.16,sd*(yt+.015),zt,g,min(r,.09),min(.30,.12+.008*L))
        if jet and n not in OLD:  # разрядники на задней кромке
            for sd in(1,-1):
                for q in(.86,.92,.98):
                    y=yt*q; c=np.interp(y,[a[0] for a in W],[a[2] for a in W]); x=np.interp(y,[a[0] for a in W],[a[1] for a in W])+c; z=np.interp(y,[a[0] for a in W],[a[3] for a in W]); o=m.part; m.part=3; strut(m,(x-.03,sd*y,z),(x+.17,sd*y,z-.012),.0055,'d',5); m.part=o
    ck=m.CK[0] if m.CK else None; cx=ck[1] if ck else x0+.3*Lf
    over=lambda x:max([float(V[(abs(V[:,0]-x)<.12)&(abs(V[:,1])<.10)&np.isin(D,(0,12))][:,2].max(initial=-9)),top(x)-.01]); und=lambda x:min([float(V[(abs(V[:,0]-x)<.12)&(abs(V[:,1])<.10)&np.isin(D,(0,12))][:,2].min(initial=9)),bot(x)+.01])
    if jet and n not in OLD:
        for q,h,c in((.10,.20,.24),(.30,.26,.30)):
            x=cx+Lf*q
            if x<x1-.25*Lf: blade(m,x,0,over(x)-.02,h*(L/15)**.3,c*(L/15)**.3)
        for q,h,c in((.02,.17,.22),(.24,.20,.26)):
            x=cx+Lf*q; z=und(x)
            if abs(z)<9 and (n not in('f18','harrier','av8b','f16','f16xl','f2j')): blade(m,x,0,z+.02,h,c,-1)
        lamp(m,cx+Lf*.18,0,over(cx+Lf*.18)+.02,'x',.05,.2)
    elif jet:
        x=cx+Lf*.12; blade(m,x,0,over(x)-.02,.34,.16,1,.2)
    elif fin and ck and not m.CK[0][1]-m.CK[0][0]<.6:   # винтовой: мачта и провод к килю
        f=max(fin,key=lambda w:w[2][-1][0]-w[2][0][0])[2]; x=min(ck[1]+.12,x0+.62*Lf); z=over(x)-.02; h=.42; o=m.part; m.part=17
        if abs(max(fin,key=lambda w:w[2][-1][0]-w[2][0][0])[2][0][3])<.2 and len(m.PR)<3:
            strut(m,(x,0,z),(x+.10,0,z+h),.020,'d',6,.6); a=np.array((x+.10,0,z+h-.01)); b=np.array((f[-1][1]+f[-1][2]*.25,0,f[-1][0]-.03)); 
            for i in range(6): p=a+(b-a)*i/6; q=a+(b-a)*(i+1)/6; s=lambda t:-.05*4*t*(1-t); strut(m,p+[0,0,s(i/6)],q+[0,0,s((i+1)/6)],.0045,'d',4)
        m.part=o
    if not jet and W and n not in('bv238','h8k'):   # приёмник давления на левой плоскости
        y=-W[-1][0]*.80; x,c,z=[float(np.interp(-y,[a[0] for a in W],[a[i] for a in W])) for i in(1,2,3)]; o=m.part; m.part=17; strut(m,(x+c*.25,y,z-.03),(x+c*.22,y,z-.17),.012,'d',6); strut(m,(x-.18,y,z-.17),(x+c*.24,y,z-.17),.011,'m',6); m.part=o

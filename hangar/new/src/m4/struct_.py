# Силовой набор: шпангоуты, стрингеры, лонжероны, нервюры, переборки
from ext import *
FR=[.80,1.18,1.55,1.88,2.18,4.10,4.32,4.56,4.95,5.38,5.82,6.2,6.62,7.06,7.52,7.97,8.38,8.75,9.12,9.55,9.98,10.4,10.8,11.2,11.6,12.0,12.4,12.75,13.1,13.42,13.75,14.05]
def web(W,part,mat,f,y0,y1,t=.012,fl=.045,step=.3,m=True,**k):
    """лонжерон: стенка и две полки по доле хорды f(y)"""
    Y=np.linspace(y0,y1,max(2,int((y1-y0)/step)+1)); R=[]
    for y in Y:
        X0,ch,Z,T=W.at(y); x=X0+ch*f(y); u=W.z(x,y,1)-.0135; d=W.z(x,y,-1)+.0135; h=min(fl,.4*(u-d)); q=.006; L=[(x-h,u),(x+h,u),(x+h,u-q),(x+t/2,u-q),(x+t/2,d+q),(x+h,d+q),(x+h,d),(x-h,d),(x-h,d+q),(x-t/2,d+q),(x-t/2,u-q),(x-h,u-q)]; R.append(np.array([W.P(a,y,b) for a,b in L]))
    v,fc=tubes(R); o=add(mesh(v,fc,merge=0),part,mat,cap='frame',**k); 
    if m: mir(o)
def rib(W,part,mat,y,a,b,holes=(),t=.005,off=.0128,n=14,m=True):
    """нервюра между долями хорды a..b с отверстиями облегчения"""
    L=inset(W.loop(y,a,b,n),off); X0,ch,Z,T=W.at(y); H=[]
    for q in holes:
        x=X0+ch*q; u=W.z(x,y,1); d=W.z(x,y,-1); r=min(.36*(u-d),.075); 
        if r>.012: H.append(circ(x,(u+d)/2,r*1.0))
    o=plate(part,mat,[[tuple(p) for p in L]]+H,t,lambda p,q,c:W.P(p,y+c,q)); 
    if m: mir(o)
def build():
    I0=len(OBJ); cut=lambda o:boole(o,cockpit_cut(-.01))
    for x in FR: 
        h=.05 if x>.9 else .035; o=FB.frame('frames','primer',x,off=.0165,h=h if x<12 else .036,fl=.016)
        if 2.1<x<4.2: cut(o)
    # шпангоуты кабины: ниже борта
    for x in(2.62,3.03,3.42,3.74): cut(FB.frame('frames','primer',x,off=.0165,h=.045,fl=.016))
    J=[4,9,13,17,23,27,31,36,44,48,52,56,60,64,68,72,76]   # по кругу: 20 верх, 60 низ
    for a,b in((.42,2.18),(4.12,4.55),(4.56,9.09),(9.12,14.04)):
        for j in J: FB.stringer('frames','primer',a,b,j,off=.0162,h=.024,w=.02)
    for j in J:
        P=[FB.ring3(x,0)[j][2] for x in(2.2,3.0,4.1)]
        if max(P)<.30: FB.stringer('frames','primer',2.18,4.12,j,off=.0162,h=.024,w=.02)
    # гондолы
    for x in(5.35,5.68,6.03,6.42,6.9,7.4,7.9,8.4,8.9,9.4,9.98,10.35,10.72): o=NB.frame('nframes','primer' if x<8.3 else 'ti',x,off=.0165,h=.034 if x<8 else .026,fl=.014); mir(o)
    for a,b in((5.35,6.02),(6.04,9.97),(9.99,10.98)):
        for j in(4,10,16,22,28,34,40,46,52,58,64,70): o=NB.stringer('nframes','primer' if b<8 else 'ti',a,b,j,off=.0162,h=.018,w=.016); mir(o)
    # крыло
    F=lambda y:min(.93,FSP(y)); G=lambda y:RSP(y)
    for f,a,b in((F,.40,6.86),(G,.40,6.86)): web(W0,'wframes','primer',f,a,b,t=.014,fl=.05)
    AW=lambda y:(FL(y) if y<4.81 else AI(y))-.035
    web(W0,'wframes','primer',AW,1.46,4.79,t=.006,fl=.02); web(W0,'wframes','primer',AW,4.84,6.86,t=.006,fl=.02)
    for y in(.55,1.0,1.40,1.47,1.86,2.17,2.6,3.04,3.48,3.93,4.38,4.88,5.22,5.55,5.95,6.35,6.80):
        f,g=F(y),G(y); s=.010 if y in(2.17,3.04,3.93,4.88,5.55,1.40,1.47) else .005; d=g-f; 
        rib(W0,'wframes','primer',y,f+.012,g-.012,[f+d*.2,f+d*.5,f+d*.8] if s<.009 else [f+d*.3,f+d*.7],t=s)
        sl=SLAT(y) if y>1.45 else .03
        if f-sl>.05: rib(W0,'wframes','primer',y,sl+.01,f-.012,[(sl+f)/2],t=.004)
        if y>1.45: h=AW(y); rib(W0,'wframes','primer',y,g+.012,h-.008,[(g+h)/2] if h-g>.12 else [],t=.004)
    # стрингеры панелей крыла
    for q in(.2,.4,.6,.8):
        for s in(1,-1):
            Y=np.linspace(.45,6.8,22); R=[]
            for y in Y:
                f=F(y)+(G(y)-F(y))*q; X0,ch,Z,T=W0.at(y); x=X0+ch*f; z=W0.z(x,y,s)-s*.0132; h=.022*min(1,ch*T/.2); R.append(np.array([(x-.002,y,z),(x+.018,y,z),(x+.018,y,z-s*.003),(x+.001,y,z-s*.003),(x+.001,y,z-s*h),(x-.002,y,z-s*h)]))
            v,fc=tubes(R); o=add(mesh(v,fc,merge=0),'wframes','primer',cap='frame'); mir(o)
    # киль и стабилизатор
    for f in(.16,.40,.62): web(VF,'tframes','primer',lambda z,f=f:f if z<.95 else f,.66,2.58,t=.008,fl=.03,m=False)
    H=lambda z:(12.545+(z-.9)*.0324-VF.at(z)[0])/VF.at(z)[1]
    for z in(.75,1.0,1.28,1.56,1.84,2.1,2.35,2.58): rib(VF,'tframes','primer',z,.02,H(z)-.03,[.1,.28,.51] if z<2.2 else [.28,.5],t=.004,m=False)
    hh=lambda y:(13.09+.03*(y-.4)-HS.at(y)[0])/HS.at(y)[1]
    web(HS,'tframes','primer',lambda y:.28,.05,2.27,t=.008,fl=.025); web(HS,'tframes','primer',lambda y:hh(y)-.06,.05,2.27,t=.008,fl=.025)
    for y in(.3,.62,.94,1.26,1.58,1.9,2.2): rib(HS,'tframes','primer',y,.03,hh(y)-.03,[.16,.42],t=.004)
    # переборки: стенки баков и отсеков
    def bulk(x,mat='primer',off=.0175,holes=(),part='frames',t=.008): P=FB.ring(x,off,64); return plate(part,mat,[[tuple(p) for p in P]]+[circ(*h) for h in holes],t,lambda a,b,c:(x+c,a,b))
    bulk(4.58); bulk(6.63); bulk(7.985); bulk(1.56,holes=((0,-.05,.13),(.2,-.38,.09),(-.2,-.38,.09))); bulk(9.14,holes=((0,.42,.16),(0,.02,.2),(0,-.38,.16))); bulk(10.42,holes=((0,.42,.15),(0,.05,.17),(0,-.28,.12))); bulk(12.02,holes=((0,.36,.12),(0,.08,.1))); bulk(13.44,holes=((0,.33,.11),))
    niche(('frames','nframes'))
    return OBJ[I0:]
if __name__=='__main__':
    import sys,time; T=time.time(); reset(); build(); print('объектов',len(OBJ),round(time.time()-T,1)); mats(); print('граней',sum(len(o.data.polygons) for o in OBJ))
    if 'q' in sys.argv: shot('shots/st_q.png',az=40,el=22,d=21,tgt=(6.6,0,.25),spp=24,lens=60)
    if 'n' in sys.argv: shot('shots/st_n.png',az=50,el=18,d=8,tgt=(4.4,0,.1),spp=24,lens=50)

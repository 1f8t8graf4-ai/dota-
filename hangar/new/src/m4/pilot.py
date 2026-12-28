# Лётчик: тело задано расстоянием до поверхности, складки добавлены вдоль рук и ног. На выходе сетки по материалам.
import numpy as np; from skimage.measure import marching_cubes
rng=np.random.default_rng(7); NO=rng.random((40,40,40)).astype(np.float32)
def noise(P,f,s=0):
    q=P*f+s*7.31+11.7; i=np.floor(q).astype(int); t=(q-i).astype(np.float32); t=t*t*(3-2*t); a=i%40; b=(i+1)%40; L=lambda u,v,w:u+(v-u)*w; g=lambda X,Y,Z:NO[X,Y,Z]
    return L(L(L(g(a[...,0],a[...,1],a[...,2]),g(b[...,0],a[...,1],a[...,2]),t[...,0]),L(g(a[...,0],b[...,1],a[...,2]),g(b[...,0],b[...,1],a[...,2]),t[...,0]),t[...,1]),L(L(g(a[...,0],a[...,1],b[...,2]),g(b[...,0],a[...,1],b[...,2]),t[...,0]),L(g(a[...,0],b[...,1],b[...,2]),g(b[...,0],b[...,1],b[...,2]),t[...,0]),t[...,1]),t[...,2])-.5
A=lambda *q:np.array(q,np.float32)
def cone(P,a,b,ra,rb,sc=(1,1,1)):
    """капсула с разными радиусами; sc сжимает по осям"""
    s=A(*sc); p=(P-a)/s; d=(A(*b)-A(*a))/s; t=np.clip((p@d)/(d@d),0,1); return (np.linalg.norm(p-t[...,None]*d,axis=-1)-(ra+(rb-ra)*t))*s.min(),t
def ell(P,c,r): q=(P-A(*c))/A(*r); n=np.linalg.norm(q,axis=-1); return (n-1)*min(r)*np.clip(n,.6,1.4)**0
def su(a,b,k): h=np.clip(.5+.5*(b-a)/k,0,1); return b+(a-b)*h-k*h*(1-h)
def grid(lo,hi,h): X=[np.arange(l,u,h,dtype=np.float32) for l,u in zip(lo,hi)]; return np.stack(np.meshgrid(*X,indexing='ij'),-1)
def surf(f,lo,hi,h): P=grid(lo,hi,h); v,q,n,_=marching_cubes(f(P),0,spacing=(h,)*3); return v+A(*lo),q[:,::-1]
H,K,AN={}, {}, {}
for s in(1,-1): H[s]=A(3.335,s*.10,-.035); K[s]=A(2.885,s*.155,.055); AN[s]=A(2.665,s*.125,-.325)
SH={1:A(3.52,.192,.405),-1:A(3.52,-.192,.405)}; EL={1:A(3.455,.285,.135),-1:A(3.42,-.262,.125)}; WR={1:A(3.205,.338,.135),-1:A(3.205,-.082,.118)}
def folds(P,a,b,d,amp,c,w,s):
    """складки поперёк: сильнее у сгиба c (доля длины)"""
    u=(A(*b)-A(*a)); L=np.linalg.norm(u); u=u/L; q=((P-a)@u)/L; n=noise(P,9,s)*2.2+noise(P,21,s+3)*.8; g=np.exp(-((q-c)/w)**2)+.35; ph=(P-a)@u*92+n*7; return d-amp*g*(np.sin(ph)*.6+noise(P,34,s+5)*1.3)*(np.abs(d)<.03)
def suit(P):
    b,_=cone(P,(3.37,0,-.03),(3.415,0,.13),.128,.122,(1,1.32,1)); c,_=cone(P,(3.43,0,.17),(3.495,0,.345),.122,.118,(1,1.42,1)); d=su(b,c,.05); n,_=cone(P,(3.52,0,.40),(3.525,0,.50),.066,.058); d=su(d,n,.05); y,_=cone(P,(3.51,-.12,.415),(3.51,.12,.415),.062,.062); d=su(d,y,.06)
    d=folds(P,(3.37,0,-.08),(3.52,0,.42),d,.0060,.22,.22,1)
    for s in(1,-1):
        t,_=cone(P,H[s],K[s],.088,.066,(1,1,1)); t=folds(P,H[s],K[s],t,.0066,.08,.2,2+s); k,_=cone(P,K[s],AN[s],.066,.052); k=folds(P,K[s],AN[s],k,.0062,.8,.25,5+s); ax=(K[s]-AN[s])/np.linalg.norm(K[s]-AN[s]); k=np.maximum(k,.095-(P-AN[s])@ax); L=su(t,k,.03); d=su(d,L,.045)
        u,_=cone(P,SH[s],EL[s],.058,.049); u=folds(P,SH[s],EL[s],u,.0070,.9,.3,8+s); f,_=cone(P,EL[s],WR[s],.049,.037); f=folds(P,EL[s],WR[s],f,.0062,.08,.28,11+s); M=su(u,f,.022); d=su(d,M,.03)
        # карманы на бёдрах и противоперегрузочные вставки
        m=(H[s]+K[s])/2+A(0,s*.055,.045); q=np.abs((P-m))-A(.075,.018,.05); pk=np.linalg.norm(np.maximum(q,0),axis=-1)+np.minimum(q.max(-1),0)-.006; d=su(d,pk,.012)
    return d
def glove(s):
    W=WR[s]; 
    if s==-1:   # правая обхватывает ручку
        C=A(3.105,-.004,.098); P0=W; pal=(3.135,-.040,.105); G=[]
        for i,z in enumerate((.133,.110,.087,.065)):
            r=.0305; an=np.radians([-150,-95,-35,25,75]); G.append([C+A(r*np.cos(a)*1.02,r*np.sin(a),z-.098+(-.004 if j>2 else 0)) for j,a in enumerate(-an+np.radians(150)*0)])
        th=[A(3.142,-.030,.125),A(3.133,.002,.148),A(3.110,.017,.158),A(3.092,.016,.157)]
    else:
        C=A(3.10,.345,.15); P0=W; pal=(3.135,.342,.155); G=[]
        for i,y in enumerate((.312,.334,.356,.377)): G.append([A(3.10,y,.178),A(3.072,y,.176),A(3.055,y,.160),A(3.056,y,.140)])
        th=[A(3.135,.312,.150),A(3.108,.298,.142),A(3.085,.300,.137)]
    def f(P):
        d,_=cone(P,P0+(P0-EL[s])/np.linalg.norm(P0-EL[s])*-.045,P0,.043,.036); p,_=cone(P,P0,pal,.034,.030,(1,1,1) if s==-1 else (1,1.25,.8)); d=su(d,p,.02)
        if s==1: k,_=cone(P,(3.105,.318,.172),(3.105,.372,.172),.017,.016); d=su(d,k,.015)
        else: k,_=cone(P,(3.128,-.034,.130),(3.128,-.034,.070),.020,.018); d=su(d,k,.014)
        for g in G:
            for a,b,r in zip(g,g[1:],(.0118,.0112,.0104,.0096)): q,_=cone(P,a,b,r,r*.95); d=su(d,q,.006)
        for a,b,r in zip(th,th[1:],(.0145,.0125,.011)): q,_=cone(P,a,b,r,r*.92); d=su(d,q,.007)
        return d-noise(P,60,s)*.0016
    return f
def boot(s):
    a=AN[s]; heel=A(2.70,a[1],-.415); toe=A(2.47,a[1]*1.0+s*.012,-.375)
    def f(P):
        up=(K[s]-a)/np.linalg.norm(K[s]-a); d,_=cone(P,a+up*.135,a+up*.01,.0685,.053); top=((P-(a+up*.15))@up); d=np.maximum(d,top); q,_=cone(P,a,heel,.046,.037); d=su(d,q,.03); q,_=cone(P,heel+A(-.015,0,.010),toe,.038,.036,(1,1.1,.86)); d=su(d,q,.03); d=su(d,cone(P,a+A(-.022,0,-.03),toe+A(.07,0,.008),.040,.030)[0],.03)
        u=(toe-heel); u=u/np.linalg.norm(u); nrm=A(-u[2],0,u[0]); nrm=nrm if nrm[2]>0 else -nrm; h=(P-heel)@nrm; sole=-(h+.036); w_,_=cone(P,heel+A(-.015,0,.004),toe+A(-.004,0,0),.042,.041,(1,1.12,.86)); d=np.minimum(d,np.maximum(w_,np.abs(h+.027)-.008)); d=np.maximum(d,sole); lac=np.sin((P@A(.6,0,.8))*190)*.0011*((P[...,0]<a[0]-.02)); return d-noise(P,40,s)*.0018-lac
    return f
HC=A(3.545,0,.672)
def helmet(P):
    d=ell(P,HC,(.142,.122,.140)); e,_=cone(P,HC+A(.012,-.103,-.045),HC+A(.012,.103,-.045),.054,.054); d=su(d,e,.03); d=np.maximum(d,-(ell(P,HC+A(-.105,0,-.055),(.095,.098,.098)))); d=np.maximum(d,-(P[...,2]-(HC[2]-.118)))
    in_=ell(P,HC,(.128,.108,.126)); d=np.maximum(d,-np.where(P[...,0]<HC[0]-.02,in_,1)); r,_=cone(P,HC+A(-.075,0,.118),HC+A(.09,0,.108),.013,.013); return su(d,r,.02)
def visor(P):
    o=ell(P,HC+A(-.004,0,-.004),(.155,.134,.150)); i=ell(P,HC+A(-.004,0,-.004),(.1515,.1305,.1465)); d=np.maximum(o,-i); z=P[...,2]-HC[2]; x=P[...,0]-HC[0]; d=np.maximum(d,x+.012+np.maximum(0,z)*.25); d=np.maximum(d,z-.075); return np.maximum(d,-(z+.052+np.abs(P[...,1])*.12))
def mask(P):
    c=HC+A(-.112,0,-.078); d=ell(P,c,(.050,.050,.056)); q,_=cone(P,c+A(-.022,0,-.012),c+A(-.042,0,-.026),.026,.022); d=su(d,q,.018); q,_=cone(P,c+A(-.012,0,.040),c+A(-.004,0,.060),.017,.014); d=su(d,q,.02); r,_=cone(P,c+A(-.030,0,-.036),c+A(-.026,0,-.062),.0185,.0175); d=su(d,r,.010)
    for s in(1,-1): q,_=cone(P,c+A(.0,s*.042,.006),c+A(.055,s*.088,.022),.010,.009,(1,1,1)); d=su(d,q,.012)
    return d
def face(P): c=HC+A(-.045,0,-.04); d=ell(P,c,(.078,.074,.105)); n,_=cone(P,HC+A(-.0,0,-.09),(3.535,0,.47),.062,.062); return su(d,n,.03)
if __name__=='__main__':
    o={}
    def put(n,f,lo,hi,h): v,q=surf(f,lo,hi,h); o[n+'_v']=v.astype(np.float32); o[n+'_f']=q.astype(np.int32); print(n,len(q))
    put('suit',suit,(2.55,-.42,-.42),(3.72,.42,.56),.0052)
    for s,k in((1,'l'),(-1,'r')): put('glove_'+k,glove(s),(3.02,min(WR[s][1]-.08,WR[s][1]-.08),.02),(3.29,WR[s][1]+.13,.22),.0024); put('boot_'+k,boot(s),(2.38,AN[s][1]-.10,-.48),(2.80,AN[s][1]+.10,-.14),.0042)
    lo=(3.36,-.19,.44); hi=(3.73,.19,.84); put('helmet',helmet,lo,hi,.0036); put('visor',visor,lo,hi,.0022); put('mask',mask,(3.33,-.13,.49),(3.56,.13,.70),.0026); put('face',face,lo,hi,.005); np.savez('pilot.npz',**o)

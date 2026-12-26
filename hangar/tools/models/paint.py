# краска: камуфляж, низ, знаки, номера, копоть. Всё считается по положению точки на самолёте.
import numpy as np, math, cv2
from PIL import Image, ImageDraw, ImageFont
GI={k:i for i,k in enumerate('prsfgkmdhobtxy')}
def hx(c): return np.array([int(c[i:i+2],16) for i in(0,2,4)],np.float32)/255
def waves(p,sc,seed,n=13,aniso=(1,1,1)):
    r=np.random.default_rng(seed); k=r.normal(size=(n,3)); k/=np.linalg.norm(k,axis=1)[:,None]; f=np.r_[r.uniform(.55,1.15,n-4),r.uniform(1.6,2.8,4)]; a=np.r_[np.ones(n-4),np.full(4,.42)]; q=p*np.array(aniso)/sc*2*math.pi; v=np.zeros(len(p),np.float32)
    for i in range(n): v+=a[i]*np.sin(q@(k[i]*f[i])+r.uniform(0,6.28))
    return v/math.sqrt((a**2).sum()/2)
def star(d,cx,cy,r,fill,k=.382,rot=-math.pi/2,n=5): d.polygon([(cx+(r if i%2==0 else r*k)*math.cos(rot+i*math.pi/n),cy+(r if i%2==0 else r*k)*math.sin(rot+i*math.pi/n)) for i in range(2*n)],fill=fill)
R_='#c8102e'; 
def decal(nat,s=512):
    im=Image.new('RGBA',(s,s),(0,0,0,0)); d=ImageDraw.Draw(im); c=s/2; C=lambda r,f,cx=c,cy=c: d.ellipse([cx-r*c,cy-r*c,cx+r*c,cy+r*c],fill=f); B=lambda x0,y0,x1,y1,f: d.rectangle([c+x0*c,c+y0*c,c+x1*c,c+y1*c],fill=f); k=nat
    def rings(*q): 
        for r,f in q: C(r,f)
    if k=='ussr': star(d,c,c*1.04,c*.98,'#ffffff'); star(d,c,c*1.04,c*.86,'#c4161c')
    elif k=='ussr0': star(d,c,c*1.04,c*.95,'#c4161c')
    elif k=='russia': star(d,c,c*1.04,c*.98,'#1b4fa0'); star(d,c,c*1.04,c*.9,'#ffffff'); star(d,c,c*1.04,c*.8,'#c4161c')
    elif k in('usa','usagrey'):
        a,b,r=('#1d2b52','#f2f2f0','#a32035') if k=='usa' else('#5d646b','#8d959c','#5d646b'); B(-1,-.31,1,.31,a); B(-.95,-.25,.95,.25,b); 
        if k=='usa': B(-.95,-.085,.95,.085,r)
        C(.56,a); star(d,c,c*1.01,c*.5,b)
    elif k=='usa43': B(-1,-.31,1,.31,'#1d2b52'); B(-.95,-.25,.95,.25,'#f2f2f0'); C(.56,'#1d2b52'); star(d,c,c*1.01,c*.5,'#f2f2f0')
    elif k=='usa42': C(.9,'#1d2b52'); star(d,c,c*1.01,c*.84,'#f2f2f0')
    elif k=='usa40': C(.9,'#1d2b52'); star(d,c,c*1.01,c*.86,'#f2f2f0'); C(.26,'#c4202e')
    elif k=='raf': rings((.95,'#1f3566'),(.63,'#f3f3f1'),(.32,'#b3202c'))
    elif k=='rafb': rings((.95,'#1f3566'),(.38,'#b3202c'))
    elif k=='rafc': rings((.95,'#d9b63a'),(.84,'#1f3566'),(.52,'#f3f3f1'),(.4,'#b3202c'))
    elif k=='rafl': rings((.95,'#1f3566'),(.4,'#b3202c'))
    elif k=='rhodesia': rings((.95,'#1c7a45'),(.6,'#f3f3f1')); d.polygon([(c,c*.5),(c*1.2,c*1.4),(c*.8,c*1.4)],fill='#d6a72c')
    elif k in('de','dew'):
        w='#f1f1ee'; b='#15171a'
        for f,q in((w,.98),(b,0)):
            if q: B(-.98,-.27,.98,.27,w); B(-.27,-.98,.27,.98,w)
            else: B(-.98,-.16,.98,.16,b); B(-.16,-.98,.16,.98,b)
        if k=='de': pass
    elif k=='bund':
        w='#f1f1ee'; b='#15171a'
        for sg,f,e in((1,w,.07),(1,b,0)):
            for a in range(4):
                q=[(-.13-e,-.05),(-.33-e,-.86-(e*.9)),(.33+e,-.86-(e*.9)),(.13+e,-.05)]; an=a*math.pi/2; d.polygon([(c+c*(x*math.cos(an)-y*math.sin(an)),c+c*(x*math.sin(an)+y*math.cos(an))) for x,y in q],fill=f)
    elif k=='ddr': d.polygon([(c,c*.05),(c*1.95,c),(c,c*1.95),(c*.05,c)],fill='#15171a'); d.polygon([(c,c*.36),(c*1.64,c),(c,c*1.64),(c*.36,c)],fill='#c4202e'); d.polygon([(c,c*.68),(c*1.32,c),(c,c*1.32),(c*.68,c)],fill='#e3b52b')
    elif k=='japan': C(.95,'#c0272d')
    elif k=='japanw': C(.97,'#f3f3f1'); C(.84,'#c0272d')
    elif k=='israel': C(.95,'#f3f3f1'); 
    elif k=='france': rings((.95,'#c4202e'),(.65,'#f3f3f1'),(.34,'#1f3f86'))
    elif k=='italy': rings((.95,'#c4202e'),(.66,'#f3f3f1'),(.36,'#1f7a45'))
    elif k=='italy40': 
        C(.95,'#f3f3f1'); C(.88,'#22252a'); C(.8,'#f3f3f1')
        for x in(-.36,0,.36): B(x-.09,-.52,x+.09,.52,'#22252a')
    elif k=='sweden':
        rings((.97,'#e6c22f'),(.86,'#1f5aa6'))
        for x,y in((-.32,-.18),(.32,-.18),(0,.36)):
            X,Y=c+x*c,c+y*c; w=.25*c; d.polygon([(X-w,Y-w*.6),(X-w*.5,Y),(X,Y-w*.9),(X+w*.5,Y),(X+w,Y-w*.6),(X+w*.7,Y+w*.7),(X-w*.7,Y+w*.7)],fill='#e6c22f')
    elif k=='china': B(-1,-.24,1,.24,'#e6c22f'); B(-1,-.17,1,.17,'#c4161c'); star(d,c,c*1.02,c*.66,'#e6c22f'); star(d,c,c*1.02,c*.55,'#c4161c')
    elif k=='roc': C(.95,'#1f3f9a'); star(d,c,c,c*.86,'#f3f3f1',.6,n=12); C(.44,'#1f3f9a'); C(.38,'#f3f3f1')
    elif k=='finland': rings((.95,'#f3f3f1'),(.63,'#2f62ad'),(.32,'#f3f3f1'))
    elif k=='romania': rings((.95,'#1f3f9a'),(.63,'#e6c22f'),(.32,'#c4202e'))
    elif k=='hungary': d.polygon([(0,0),(s,0),(c,s)],fill='#c4202e'); d.polygon([(s*.2,s*.12),(s*.8,s*.12),(c,s*.72)],fill='#f3f3f1'); d.polygon([(s*.33,s*.2),(s*.67,s*.2),(c,s*.54)],fill='#1f7a45')
    elif k=='norway': C(.95,'#c4202e'); C(.72,'#f3f3f1'); C(.52,'#1f3566')
    elif k=='nl': 
        for a0,f in((150,'#c4202e'),(270,'#f3f3f1'),(30,'#1f3f86')): d.pieslice([c*.05,c*.05,c*1.95,c*1.95],a0+60,a0+180,fill=f)
        C(.3,'#e07a1c')
    elif k=='belgium': rings((.95,'#c4202e'),(.63,'#e6c22f'),(.32,'#15171a'))
    elif k=='swiss': C(.95,'#c4202e'); B(-.56,-.19,.56,.19,'#f3f3f1'); B(-.19,-.56,.19,.56,'#f3f3f1')
    elif k=='canada': rings((.95,'#4c555d'),(.62,'#8d959c')); star(d,c,c,c*.5,'#4c555d',.5,n=6)
    elif k=='india': rings((.95,'#e07a1c'),(.63,'#f3f3f1'),(.32,'#1f7a45'))
    elif k=='indonesia': d.regular_polygon((c,c,c*.95),5,fill='#c4202e'); d.regular_polygon((c,c*1.0,c*.62),5,fill='#f3f3f1')
    elif k=='thailand': rings((.97,'#c4202e'),(.8,'#f3f3f1'),(.62,'#1f3566'),(.36,'#f3f3f1'),(.2,'#c4202e'))
    elif k=='uae': rings((.95,'#1f7a45'),(.68,'#f3f3f1'),(.46,'#c4202e'),(.22,'#15171a'))
    elif k=='pakistan': rings((.95,'#f3f3f1'),(.86,'#1b5e3a')); C(.52,'#f3f3f1',c*.96,c*1.02); C(.46,'#1b5e3a',c*1.1,c*.94)
    elif k=='iran': rings((.95,'#1f7a45'),(.66,'#f3f3f1'),(.36,'#c4202e'))
    elif k=='iraq': d.polygon([(c,c*.05),(c*1.9,c*1.7),(c*.1,c*1.7)],fill='#1f7a45')
    elif k=='egypt': rings((.95,'#c4202e'),(.65,'#f3f3f1'),(.34,'#15171a'))
    elif k=='venezuela': rings((.95,'#e6c22f'),(.68,'#1f3f86'),(.4,'#c4202e'))
    elif k=='cuba': C(.95,'#1f3f86'); d.polygon([(c,c*.18),(c*1.72,c*1.42),(c*.28,c*1.42)],fill='#c4202e'); star(d,c,c*1.02,c*.3,'#f3f3f1')
    elif k=='greece': rings((.95,'#2f62ad'),(.63,'#f3f3f1'),(.32,'#2f62ad'))
    elif k=='brazil': star(d,c,c,c*.98,'#1f7a45'); star(d,c,c,c*.72,'#e6c22f'); C(.26,'#1f3f86')
    elif k=='colombia': rings((.95,'#c4202e'),(.72,'#1f3f86'),(.5,'#e6c22f')); star(d,c,c,c*.22,'#f3f3f1')
    elif k=='argentina': rings((.95,'#6fa8d6'),(.63,'#f3f3f1'),(.32,'#6fa8d6'))
    elif k=='australia': rings((.95,'#1f3566'),(.6,'#f3f3f1'))
    elif k=='nz': rings((.95,'#1f3566'),(.6,'#f3f3f1'),(.34,'#c4202e'))
    elif k=='saudi': rings((.95,'#f3f3f1'),(.84,'#1c6b3f'))
    elif k=='austria': C(.95,'#c4202e'); d.polygon([(c,c*1.72),(c*1.66,c*.58),(c*.34,c*.58)],fill='#f3f3f1')
    elif k=='czech':
        for a0,f in((210,'#f3f3f1'),(330,'#c4202e'),(90,'#1f3f86')): d.pieslice([c*.05,c*.05,c*1.95,c*1.95],a0,a0+120,fill=f)
    elif k=='serbia': rings((.95,'#1f3f86'),(.64,'#f3f3f1')); star(d,c,c,c*.6,'#c4202e')
    elif k=='huncross': B(-.9,-.9,.9,.9,'#15171a'); d.line([(c*.1,c*.1),(c*1.9,c*1.9)],fill='#f1f1ee',width=int(c*.3)); d.line([(c*1.9,c*.1),(c*.1,c*1.9)],fill='#f1f1ee',width=int(c*.3))
    elif k=='savoia': B(-.2,-.95,.2,.95,'#f1f1ee'); B(-.8,-.2,.8,.2,'#f1f1ee')
    elif k.startswith('fl:'):
        _,o,cs=k.split(':'); cs=cs.split(','); n=len(cs)
        for i,q in enumerate(cs):
            if o=='v': B(-.6+1.2*i/n,-.8,-.6+1.2*(i+1)/n,.8,'#'+q)
            else: B(-.85,-.55+1.1*i/n,.85,-.55+1.1*(i+1)/n,'#'+q)
    elif k=='shark':
        up=[(c+c*(-.95+1.9*t),c+c*(-.16-.30*math.sin(t*2.2+.3)+.34*t)) for t in np.linspace(0,1,24)]; lo=[(c+c*(-.95+1.9*t),c+c*(.02+.62*math.sin(t*2.6+.15)-.10*t)) for t in np.linspace(0,1,24)]
        d.polygon(up+lo[::-1],fill='#b3202c')
        for i in range(1,22): 
            a,b=up[i],up[i+1]; q=up[i]; d.polygon([a,b,((a[0]+b[0])/2,(a[1]+b[1])/2+c*.17)],fill='#f3f3ef'); a,b=lo[i],lo[i+1]; d.polygon([a,b,((a[0]+b[0])/2,(a[1]+b[1])/2-c*.15)],fill='#f3f3ef')
        d.line(up,fill='#15171a',width=int(c*.035)); d.line(lo,fill='#15171a',width=int(c*.035)); d.ellipse([c*1.05,c*.12,c*1.45,c*.4],fill='#f3f3ef',outline='#15171a',width=int(c*.03)); d.ellipse([c*1.14,c*.17,c*1.32,c*.35],fill='#15171a')
    if k=='israel':
        r=c*.72; 
        for rot in(-math.pi/2,math.pi/2):
            q=[(c+r*math.cos(rot+i*2*math.pi/3),c+r*math.sin(rot+i*2*math.pi/3)) for i in range(3)]; d.line(q+[q[0],q[1]],fill='#1f4fb0',width=int(c*.15),joint='curve')
    return im
import os
FT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'num.ttf')   # любой узкий жирный шрифт для бортовых номеров
def numim(t,col):
    f=ImageFont.truetype(FT,300); b=f.getbbox(t); im=Image.new('RGBA',(b[2]-b[0]+20,b[3]-b[1]+20),(0,0,0,0)); ImageDraw.Draw(im).text((10-b[0],10-b[1]),t,font=f,fill=col); return im
def stamp(col,im,u,v,mask,a=1.):
    # u,v в -1..1 (v вниз)
    A=np.array(im); h,w=A.shape[:2]; A=A.astype(np.float32)/255; k=max(1,int(max(h,w)/200)); 
    ok=mask&(np.abs(u)<1)&(np.abs(v)<1); i=np.flatnonzero(ok); 
    if not len(i): return
    mx=((u[i]+1)/2*(w-1)).astype(np.float32)[None]; my=((v[i]+1)/2*(h-1)).astype(np.float32)[None]; A[...,:3]*=A[...,3:]; B=cv2.GaussianBlur(A,(0,0),max(.6,k*.8)); q=np.vstack([cv2.remap(B[...,c],mx,my,cv2.INTER_LINEAR) for c in range(4)]).T if len(i)<32000 else np.concatenate([np.vstack([cv2.remap(B[...,c],mx[:,s:s+30000],my[:,s:s+30000],cv2.INTER_LINEAR) for c in range(4)]).T for s in range(0,len(i),30000)])
    al=q[:,3:]*a; col[i]=col[i]*(1-al)+q[:,:3]*a
def mainwing(W):
    H=[w for w in W if not w[3] and not w[4]]; return max(H,key=lambda w:sum((b[0]-a[0])*(a[2]+b[2])/2 for a,b in zip(w[2][:-1],w[2][1:])))[2] if H else None
def fins(W): return [w[2] for w in W if w[3] and not w[4]]
def st(W,y): 
    X=[q[0] for q in W]; return [float(np.interp(y,X,[q[i] for q in W])) for i in(1,2,3)]
NAT={'raf':('rafb','raf','rafc','t','fl:v:c4202e,f3f3f1,1f3566'),'rafn':('rafb','','rafb','t','fl:v:c4202e,f3f3f1,1f3566'),'raf6':('raf','raf','raf','m','fl:v:c4202e,f3f3f1,1f3566'),'aus':('australia','australia','australia','t','fl:v:f3f3f1,1f3566'),'nz':('nz','nz','nz','m',''),'ind':('india','india','india','m','fl:v:e07a1c,f3f3f1,1f7a45'),'rho':('rhodesia','rhodesia','rhodesia','n',''),'sau':('saudi','saudi','saudi','n','fl:h:1c6b3f'),'can':('canada','canada','canada','n',''),'roc':('roc','roc','','',''),'chn':('china','china','','','china'),'pak':('pakistan','pakistan','pakistan','m','fl:v:f3f3f1,1b5e3a'),'fr':('france','france','france','t','fl:v:1f3f86,f3f3f1,c4202e'),'frr':('france','france','france','t','fl:v:1f3f86,f3f3f1,c4202e'),'fr6':('france','france','france','m','fl:v:1f3f86,f3f3f1,c4202e'),'bel':('belgium','belgium','belgium','t','fl:v:15171a,e6c22f,c4202e'),'nl':('nl','nl','nl','t','fl:h:c4202e,f3f3f1,1f3f86'),'isr':('israel','israel','israel','m',''),'uae':('uae','uae','uae','m','fl:h:1f7a45,f3f3f1,15171a'),'de':('de','de','de','t',''),'it40':('italy40','italy40','','','savoia'),'hun':('huncross','huncross','huncross','t','fl:h:c4202e,f3f3f1,1f7a45'),'rom':('romania','romania','romania','t','fl:v:1f3f9a,e6c22f,c4202e'),'fin':('finland','finland','finland','t',''),'arg':('argentina','argentina','argentina','m','fl:h:6fa8d6,f3f3f1,6fa8d6'),'bun':('bund','bund','bund','m','fl:h:15171a,c4202e,e3b52b'),'ddr':('ddr','ddr','','','ddr'),'swi':('swiss','swiss','','','swiss'),'gre':('greece','greece','greece','m','fl:v:2f62ad,f3f3f1,2f62ad'),'col':('colombia','colombia','colombia','m','fl:h:e6c22f,1f3f86,c4202e'),'bra':('brazil','brazil','brazil','m','fl:v:1f7a45,e6c22f'),'ita':('italy','italy','italy','m','fl:v:1f7a45,f3f3f1,c4202e'),'jp':('japan','japan','japan','t',''),'jpm':('japan','japan','japan','m',''),'idn':('indonesia','indonesia','indonesia','m','fl:h:c4202e,f3f3f1'),'tha':('thailand','thailand','thailand','m','fl:h:c4202e,f3f3f1,1f3566,f3f3f1,c4202e'),'sw':('sweden','sweden','sweden','n',''),'aut':('austria','austria','austria','m',''),'nor':('norway','norway','norway','m',''),'usa40':('usa40','usa40','','',''),'usa42':('usa42','usa42','usa42','t',''),'us43':('usa43','usa43','usa43','t',''),'usa':('usa','usa','usa','t',''),'usagrey':('usagrey','usagrey','usagrey','t',''),'ru':('ussr','ussr','ussr','t','ussr'),'blr':('ussr','ussr','','','ussr'),'cub':('cuba','cuba','cuba','t','fl:h:1f3f86,f3f3f1,c4202e'),'cze':('czech','czech','','','czech'),'srb':('serbia','serbia','','','serbia'),'egy':('egypt','egypt','egypt','m','fl:h:c4202e,f3f3f1,15171a'),'ven':('venezuela','venezuela','venezuela','m','fl:h:e6c22f,1f3f86,c4202e'),'ira':('iran','iran','iran','m','fl:h:1f7a45,f3f3f1,c4202e')}
def sect(B,x):
    V,P=B['V'],B['P']; L=B['L']; s=(P[:,0]==1)&(np.abs(V[:,0]-x)<.03*L)&(np.abs(V[:,1])<max(1.,.09*L)); 
    if s.sum()<8: return 0,.5
    q=V[s]; w=np.abs(q[:,1]); a=q[w>w.max()*.35]; b=q[w>w.max()*.86]; h=float((a[:,2].max()-a[:,2].min())/2); c=float((b[:,2].max()+b[:,2].min())/2); m=float((a[:,2].max()+a[:,2].min())/2); return (m if abs(m-c)<.12*h else c),min(h,float(w.max())*1.25)
def paint(B,sp,res=None):
    mk=B['mk']; o=B['map'][mk]; p=o[:,:3].astype(np.float64); n=o[:,3:6].astype(np.float64); n/=np.maximum(np.linalg.norm(n,axis=1),1e-9)[:,None]; kd=np.round(o[:,6]).astype(int); pa,pb=o[:,7],o[:,8]; g=B['g'][mk]; a=B['ao'][mk]; L=B['L']; x0=B['V'][:,0].min(); x,y,z=p.T; seed=sp.get('seed',1); W=B.get('W',[]); N=len(p)
    top=[hx(c) for c in sp['top']]; bot=hx(sp['bot']) if sp.get('bot') else None; pat=sp.get('pat','solid'); sc=sp.get('sc',max(1.6,L*.17)); col=np.tile(top[0],(N,1)); so=sp.get('soft',.05)
    if len(top)>1:
        if pat in('blob','solid'):
            for i,c in enumerate(top[1:]):
                w=waves(np.c_[x,y,z*.6],sc,seed*7+i*31); th=sp.get('th',.0 if len(top)==2 else .42); t=np.clip((w-th)/so*.5+.5,0,1)[:,None]; col=col*(1-t)+c*t
        elif pat=='splinter':
            r=np.random.default_rng(seed); q=np.zeros(N)
            for i in range(7): an=r.choice([.5,-.5,1.1,-1.1,.15])+r.normal()*.12; per=sc*r.uniform(.9,1.7); q+=np.sign(np.sin((x*math.cos(an)+(y+z*.35)*math.sin(an))/per*math.pi+r.uniform(0,6)))
            col=np.where((q>0)[:,None],top[1],col)
        elif pat in('tiger','stripe'):
            w=np.sin((x+.55*np.abs(y)*0+waves(p,sc*.55,seed)*.17*sc)/sc*2*math.pi*sp.get('fr',2.1)); t=np.clip((w-sp.get('th',.1))/.12+.5,0,1)[:,None]; col=col*(1-t)+top[1]*t
        elif pat=='digi':
            s=sp.get('px',.34); q=np.floor(np.c_[x,y,z]/s)*s
            for i,c in enumerate(top[1:]): w=waves(np.c_[q[:,0],q[:,1],q[:,2]*.6],sc,seed*7+i*31)+.35*waves(q,sc*.3,seed+i); col=np.where((w>.42)[:,None],c,col)
    # низ: по нормали и по волнистой линии борта
    if bot is not None:
        zb=B['V'][:,2]; ln=sp.get('line',None); f=(kd==1)|(kd==0); cy=np.median(z[f]) if f.any() else 0; ln=cy-.1*L*.1 if ln is None else ln
        wv=waves(np.c_[x,y*0,z*0],L*.22,seed+5)*.05*L*.12; low=np.where(kd==2,n[:,2]<-.15,np.where(kd==3,False,(z<ln+wv)&(n[:,2]<.62)|(n[:,2]<-.72))); t=np.clip((ln+wv-z)/(.02*L*.2)+.5,0,1); t=np.where(kd==2,(n[:,2]<-.15)*1.,np.where(kd==3,0,np.maximum(t*(n[:,2]<.75),(n[:,2]<-.72)*1.)))[:,None]; col=col*(1-t)+bot*t
        if sp.get('mot'):
            c=hx(sp['mot']); f=(kd!=2)&(np.abs(z-ln)<.09*L*.6); w=waves(p,.55,seed+9); col=np.where((f&(w>.75))[:,None],col*.45+c*.55,col)
    # полосы/куски: [('x',x0,x1,цвет),('fin',z0,z1,цвет),('le',доля,цвет,y0,y1),('tip',y0,цвет),('ag',x0,x1,ширина,цвет),('inv',)]
    MW=mainwing(W) if W and not sp.get('heli') else None
    for e in sp.get('ex',[]):
        k=e[0]; c=hx(e[-1]) if isinstance(e[-1],str) and len(e[-1])==6 else None
        if k=='x': s=(x>=e[1])&(x<=e[2])&(kd<2)&((len(e)<5) or (np.abs(y)<e[3]))
        elif k=='xt': s=(x>=e[1])&(x<=e[2])&(kd<2)&(n[:,2]>-.1)
        elif k=='fin': s=(kd==3)&(z>=e[1])&(z<=e[2])
        elif k=='le': s=(kd==2)&((pb%2)<e[1])&(np.abs(y)>=e[3-1])&(np.abs(y)<=e[4-1])
        elif k=='tip': s=(kd==2)&(np.abs(y)>=e[1])
        elif k=='tipb': s=(kd==2)&(np.abs(y)>=e[1])&(n[:,2]<0)
        elif k=='ag': s=(x>=e[1])&(x<=e[2])&(n[:,2]>.55)&(np.abs(y)<e[3])&(kd<2)
        elif k=='inv': 
            y0=e[1]; w=e[2]; i=np.floor((np.abs(y)-y0)/w); s=(kd==2)&(i>=0)&(i<5); col[s]=np.where((i[s]%2==0)[:,None],.93,.09); xs=e[3]; i=np.floor((x-xs)/w); s=(kd<2)&(i>=0)&(i<5); col[s]=np.where((i[s]%2==0)[:,None],.93,.09); continue
        elif k=='bot': s=(n[:,2]<-.15)
        elif k=='chk': s=(x>=e[1])&(x<=e[2])&(kd<2); q=(np.floor(x/e[3])+np.floor(pb/(2*math.pi)*e[4]))%2>0; col[s&q]=hx(e[5]); col[s&~q]=hx(e[6]); continue
        else: continue
        col[s]=c
    pt=B['pt'][mk]; pt=np.select([np.isin(pt,(18,19)),pt==20,pt==21,pt==24],[3,5,4,2],pt); A_=B.get('A') or {}; cx=(A_.get('cockpit') or (.36*L,0,.6))[0]
    if sp.get('top2'):
        c=hx(sp['top2']); t=np.clip((n[:,2]-.22)/.1,0,1)*(kd!=3)*(g==GI['p']); t=np.maximum(t,(kd==3)*1.)[:,None]; col=col*(1-t)+c*t
    if sp.get('wtop'): s_=(kd==2)&(n[:,2]>.1)&(pt==3); col[s_]=hx(sp['wtop'])
    if sp.get('tail'): s_=(kd==3)&(pt==4)|((kd==1)&(x>x0+.86*L)&(sp.get('prop',0)==1)); col[s_]=hx(sp['tail'])
    if sp.get('finr'):
        zf=z[kd==3]; 
        if len(zf): s_=(kd==3)&(z>zf.min()+.72*(zf.max()-zf.min())); col[s_]=hx(sp['finr'])
    if sp.get('nz'): s_=(x<x0+sp['nz'][0]*L)&(kd<=1)&(np.isin(pt,(0,1,6,7,10)))&(np.abs(y)<.11*L); col[s_]=hx(sp['nz'][1])
    if sp.get('cow'): s_=(pt==6)&(kd==1)&(pa<sp.get('cowx',1e9)); xs_=pa[(pt==6)&(kd==1)]; s_=(pt==6)&(kd==1)&(pa<(np.min(xs_)+.42 if len(xs_) else 0)); col[s_]=hx(sp['cow'])
    for b0,b1,c in sp.get('bands',[]): s_=(x>x0+b0*L)&(x<x0+b1*L)&(kd<=1)&(np.abs(y)<.12*L); col[s_]=hx(c)
    if sp.get('tipb') and MW: s_=(kd==2)&(np.abs(y)>.80*MW[-1][0])&(n[:,2]<0); col[s_]=hx(sp['tipb'])
    if sp.get('tip') and MW: s_=(kd==2)&(np.abs(y)>.93*MW[-1][0]); col[s_]=hx(sp['tip'])
    if sp.get('le') and MW: s_=(kd==2)&(pt==3)&((pb%2)<.075)&(np.abs(y)>.16*MW[-1][0])&(np.abs(y)<(.62 if sp.get('nat') in('jp','jpm') else .97)*MW[-1][0]); col[s_]=hx(sp['le'])
    if sp.get('belt'): q_=sp['belt'].split(':'); s_=(z>float(q_[0]))&(z<float(q_[1]))&(kd==1)&(pt==0); col[s_]=hx(q_[2])
    if sp.get('ag'): s_=(x>x0+.05*L)&(x<cx-.05*L)&(n[:,2]>.5)&(kd<=1)&(np.abs(y)<.05*L); col[s_]=hx(sp['ag'])
    if sp.get('inv') and MW:
        w=.032*MW[-1][0]*2*.62; i=np.floor((np.abs(y)-.40*MW[-1][0])/w); s_=(kd==2)&(pt==3)&(i>=0)&(i<5); col[s_]=np.where((i[s_]%2==0)[:,None],.90,.10); i=np.floor((x-(x0+.60*L))/w); s_=(kd<=1)&(i>=0)&(i<5)&(np.abs(y)<.1*L); col[s_]=np.where((i[s_]%2==0)[:,None],.90,.10)
    # знаки
    nat=sp.get('nat'); nc=NAT.get(nat,('','','','',''))
    if MW and nc[0]:
        S=MW[-1][0]; yy=.66*S; xl,c,zz=st(MW,yy); wide=nc[0] in('usa','usa43','usagrey','china'); r=min(.34*c,S*.15)*(1.25 if wide else 1); xc=xl+c*.45
        for sd in(1,-1):
            for up in(1,-1):
                k=nc[0] if up>0 else nc[1]
                if k: s_=(kd==2)&(np.sign(n[:,2])==up)&(np.abs(n[:,2])>.4)&(pt==3); stamp(col,decal(k),(y-sd*yy)/r,(x-xc)/r,s_)
    if sp.get('hs') and nc[4]:   # вертолёт: звезда на борту или на шайбе хвоста
        X,Z,r=sp['hs'][:3]; s_=(np.abs(n[:,1])>.45)&(np.isin(B['pt'][mk],(0,1,7,12,5,4,3))); stamp(col,decal(nc[4]),(x-X)/r*np.where(n[:,1]>0,-1,1),-(z-Z)/r,s_)
    elif W and nc[4]:
        FF=[f for f in fins(W) if f[-1][0]>0]
        if FF:
            F=max(FF,key=lambda f:(f[-1][0]-f[0][0])*f[0][2]); fl=nc[4].startswith('fl:'); zz=F[0][0]+(F[-1][0]-F[0][0])*(.62 if fl else .55); xl,c,_=st(F,zz); r=(.17 if fl else .27)*c; xc=xl+c*(.5 if fl else .47); s_=(kd==3)&(np.abs(n[:,1])>.5)&(pt==4); stamp(col,decal(nc[4]),(x-xc)/r*np.where(n[:,1]>0,-1,1),-(z-zz)/r,s_)
    jet=not sp.get('prop'); loc={'n':cx-.075*L,'m':cx+.15*L,'t':x0+.665*L}; sm=(np.abs(n[:,1])>.35)&(kd<=1)&np.isin(pt,(0,1,7,12)); uu=np.where(n[:,1]>0,-1,1); lp=nc[3]
    if nat=='sw' and not jet: lp='t'
    if nat=='ru' and jet: lp=''
    if nc[2] and lp:
        X=loc[lp]; 
        if sp.get('num') and sp['num'][2]==lp: X+=.055*L
        zc,h=sect(B,X); r=min(h*.62,.042*L)*(1.35 if nc[2] in('usa','usa43','usagrey') else 1); stamp(col,decal(nc[2]),(x-X)/r*uu,-(z-zc)/r,sm&(np.abs(y)<.12*L))
    if sp.get('num'):
        tx,c,lq=sp['num']; X=loc[lq]-(.01*L if lq=='n' else 0); zc,h=sect(B,X); im=numim(tx,'#'+c); r=min(h*.42,.024*L); w=r*im.width/im.height; stamp(col,im,(x-X)/w*uu,-(z-zc)/r,sm&(np.abs(y)<.12*L))
    if sp.get('shark'):
        X=x0+(.115 if jet else .15)*L; zc,h=sect(B,X); w=.075*L; stamp(col,decal('shark'),-(x-X)/w*1.0,-(z-(zc-h*.25))/(w*.62),sm&(np.abs(y)<.12*L)&(pt!=12)|((np.abs(n[:,1])>.2)&(pt==0)&(kd==1)&(x<x0+.24*L)))
    # тёмная кабина под стеклом
    for q in B.get('C',[]) or []:
        X=[k[0] for k in q]; h_=np.interp(x,X,[k[1] for k in q]); zt_=np.interp(x,X,[k[2] for k in q]); s_=(x>X[0]+.12)&(x<X[-1]-.12)&(np.abs(y)<h_*.88)&(z<zt_)&(z>np.interp(x,X,[k[3] for k in q])-.35)&(n[:,2]>.1)&(kd<=1)&(g==GI['p']); col[s_]=np.array([.085,.09,.095])
    # материал деталей
    def setg(k,c): col[g==GI[k]]=hx(c)
    setg('r',sp.get('rad','3b3f43')); setg('s',sp.get('spin','2b2d30')); setg('f',sp.get('frame','4b5054')); setg('k','121315'); setg('m',sp.get('met','83868a')); setg('d','33363a'); setg('h','e4e2dc'); setg('o','5a6148'); setg('b',sp.get('blade','1d1e20')); setg('t','1b1b1c'); setg('x','d8281c'); setg('y','1f9a4c')
    s=(g==GI['b'])&(pa>(.975 if sp.get('heli') else .93)); col[s]=hx(sp.get('btip','d2ab2c'))
    # износ: потёки вдоль потока, лёгкая грязь, копоть за соплом/выхлопом
    pn=(g==GI['p']); wn=waves(np.c_[x*.12,y,z],.42,seed+77); w2=waves(p,1.9,seed+99); k=1+.030*wn+.028*w2; k=np.where(pn,k,1); 
    if sp.get('silver'): k=1+(k-1)*1.6
    soot=np.zeros(N)
    for (sx,sy,sz,ln,rr) in sp.get('soot',[]):
        for sd in((1,-1) if sy else(1,)): d=(x-sx)/ln; q=np.hypot(y-sd*sy,z-sz)/(rr*(1+1.2*np.clip(d,0,1))); soot=np.maximum(soot,np.where((d>-.03)&(d<1),(1-np.clip(d,0,1))**1.3*np.clip(1.15-q,0,1),0)*(.8+.2*wn.clip(-1,1)))
    k=k*(1-.55*soot*pn); col=col*k[:,None]; ga=np.where((g==GI['p'])|(g==GI['r'])|(g==GI['s']),a**1.25,a); col=col*(.30+.70*ga)[:,None]
    R=mk.shape[0]; im=np.zeros((R,R,3),np.float32); im[mk]=np.clip(col,0,1); 
    # заполнить пустоту соседними цветами
    m=mk.astype(np.uint8); blur=im.copy(); w=m.astype(np.float32)
    for _ in range(6):
        b=cv2.blur(blur*w[...,None],(5,5)); c=cv2.blur(w,(5,5)); e=(c>1e-4)&(w==0); blur[e]=b[e]/c[e][:,None]; w[e]=1
    blur[w==0]=np.median(im[mk],0); return (blur*255+.5).astype(np.uint8)

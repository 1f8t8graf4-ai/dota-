"""рисованная фигура по записи движения живого человека. python dvig.py k=0 n=3 shot=1 out=dv1 [pct= smp= kadry=10,40]"""
import sys,os,json,time; sys.path.insert(0,".")
from hi import *
from ris import *
from mathutils.kdtree import KDTree
import mocap,kamery
K=dict(a.split("=") for a in sys.argv[1:] if "=" in a); SH=K.get("shot","1")
# запись, с какой секунды, до какой, разворот, сдвиг, рот
PLAN={"1":dict(f="mc/16_17.bvh",t=(0.,4.28),yaw=-90,sd=(.42,.36),rot=None),"2":dict(f="mc/19_08.bvh",t=(float(K.get("t0",2.0)),float(K.get("t1",5.6))),yaw=float(K.get("yaw",16)),sd=None,rot=5)}[SH]
ZF=.30; FPS=30
bpy.ops.wm.open_mainfile(filepath="s3p.blend"); sc=bpy.context.scene
B0=bpy.data.objects.get("GEO-body_male_realistic"); z0=np.load("telo.npz") if B0 is None else None
if z0 is None: raise SystemExit("нет telo.npz")
bp,bw,bn_,bf=z0["P"],z0["W"],list(z0["n"]),[list(f[f>=0]) for f in z0["F"]]; bno=z0["N"]
names,Rt,Tt,KS,tm=mocap.perenos(PLAN["f"],FPS,*PLAN["t"]); assert names==bn_; I=names.index
a=math.radians(PLAN["yaw"]); Q=np.array([[math.cos(a),-math.sin(a),0],[math.sin(a),math.cos(a),0],[0,0,1]]); Rt=Q@Rt; Tt=Tt@Q.T
hp=mocap.tochka(Rt,Tt,I("hips"),KS["hips"][0]); sd=np.array([*(PLAN["sd"] or -hp[:,:2].mean(0)+[.02,.35]),0.]); Tt=Tt+sd
zb=np.concatenate([mocap.tochka(Rt,Tt,I("ft"+s),[.186*k,-.049,0])[:,2] for s,k in(("L",1),("R",-1))]); Tt[:,:,2]+=ZF-np.percentile(zb,4)
NF=len(Rt); print("кадров",NF)
# ---- одежда ног
nz=bp[:,2]; w=lambda n:bw[:,I(n)]; leg=sum(w(x+s) for x in("th","sh","ft","to") for s in "LR")+w("hips")
def poverh(mask,off,it):
    k=np.where(mask)[0]; ix=-np.ones(len(bp),int); ix[k]=range(len(k)); f=[ix[q] for q in bf if (ix[q]>=0).all()]; f=np.array([q if len(q)==4 else [*q,q[-1]] for q in f]); P=bp[k]+bno[k]*off[k][:,None]; E=np.unique(np.sort(np.concatenate([f[:,[0,1]],f[:,[1,2]],f[:,[2,3]],f[:,[3,0]]]),1),axis=0); E=E[E[:,0]!=E[:,1]]
    for i in range(it): P=gladko(P,E,1,.5 if i%2==0 else -.52)
    return P,f
handk=sum(w(x+s) for x in("up","fo","ha") for s in "LR"); low=np.clip((.45-nz)/.35,0,1)
Pb,Fb=poverh((leg>.4)&(handk<.2)&(nz>.075)&(nz<.955),.014+.022*low,70)
me=bpy.data.meshes.new("bruki"); me.from_pydata(Pb.tolist(),[],[list(dict.fromkeys(map(int,f))) for f in Fb]); br=obj("bruki",me,None,False); q=br.modifiers.new("s","SUBSURF"); q.levels=q.render_levels=1; x=bake(br); bpy.data.objects.remove(br); br=obj("bruki",x,None,False)
def tufla(k):
    s=np.array([0,.07,.22,.45,.65,.80,.92,1.]); W_=[.020,.033,.037,.036,.045,.044,.033,.008]; H_=[.062,.092,.100,.090,.066,.052,.044,.032]; y0,y1=.113,-.166; U=np.linspace(0,1,34); N=28; vs=[]; ft=bp[(nz<.05)&(bp[:,0]>0)]
    from numpy import interp as ip
    sm_=lambda a:np.convolve(np.pad(ip(U,s,a),2,"edge"),[.1,.2,.4,.2,.1],"valid")
    WW,HH=sm_(W_),sm_(H_); cx=ip(U,[0,.3,.65,1],[.178,.186,.208,.212])
    for i,u in enumerate(U):
        y=y0+(y1-y0)*u
        for j_ in range(N):
            t_=2*math.pi*j_/N; c,s_=math.cos(t_),math.sin(t_); xx=np.sign(c)*abs(c)**.75*WW[i]*(1 if s_<0 else 1-.45*abs(s_)**2); zz=.016+(HH[i]-.016)*max(0,s_)**.85 if s_>0 else .016; vs.append((k*(cx[i]+xx),y,zz))
    f=[(i*N+j_,i*N+(j_+1)%N,(i+1)*N+(j_+1)%N,(i+1)*N+j_) for i in range(len(U)-1) for j_ in range(N)]; f=f+[tuple(range(N))[::-1],tuple((len(U)-1)*N+j_ for j_ in range(N))]
    a_=mesh("tufla",vs,f if k<0 else [q[::-1] for q in f],None,False); n=40; so=[]
    for z in(.0,.016):
        for j_ in range(n):
            t_=2*math.pi*j_/n; u=.5+.52*math.cos(t_); w_=ip(np.clip(u,0,1),U,WW)*abs(math.sin(t_))**.35+.004; so.append((k*(ip(np.clip(u,0,1),U,cx)+w_*np.sign(math.sin(t_))),y0+(y1-y0)*u,z+(.008 if (z==0 and .34<u<.52) else 0)))
    b_=mesh("podosh",so,[(j_,(j_+1)%n,n+(j_+1)%n,n+j_) for j_ in range(n)]+[tuple(range(n))[::-1],tuple(range(n,2*n))],None,False); return a_,b_
SUIT=[(-9,"10152a"),(-.05,"1b2644"),(.42,"2a3a62")]; K2=kontur_mat("0d1122"); ob_=[br]
narisovat(br,ton("r_bruki",SUIT,rimw=.66),16,None,.0013,K2)
SHOE=[(-9,"1d0f0c"),(.10,"3c1f16"),(.62,"7a4a30")]; ms=ton("r_shoe",SHOE,rim=None); mp=ploskiy("r_pod","0c0808")
for k in(1,-1):
    a_,b_=tufla(k); narisovat(a_,ms,2,None,.0011,K2); narisovat(b_,mp,1,None,0,K2)
jk=[o for o in bpy.data.objects if o.name.split(".")[0]=="jacket_"][0]; Tj=BVHTree.FromPolygons([v.co for v in jk.data.vertices],[list(q.vertices) for q in jk.data.polygons])
def na(x,z,up): h=Tj.ray_cast(V((x,-.6,z)),V((0,1,0))); return np.array(h[0])+np.array([0,-up,0]) if h[0] else np.array([x,-.15,z])
def lenta(n,pts,sh,m,up=.0012):
    q=np.array(pts,float); t=np.linspace(0,1,40); q=np.stack([np.interp(t,np.linspace(0,1,len(q)),q[:,i]) for i in(0,1)],1); d=np.gradient(q,axis=0); d/=np.linalg.norm(d,axis=1,keepdims=True); nr=np.stack([-d[:,1],d[:,0]],1); vs=[na(*(a+b*s_*sh/2),up) for a,b in zip(q,nr) for s_ in(-1,1)]; return narisovat(mesh(n,vs,[(2*i,2*i+1,2*i+3,2*i+2) for i in range(39)],None,False),m,1,None,0,K2)
lenta("bort",[(.003,1.062),(.004,1.0),(.007,.93),(.016,.875),(.034,.843)],.0032,ploskiy("r_bort","0c1020")); m_kl=ton("r_klap",[(-9,"141a32"),(0.,"202c4f"),(.45,"304069")],rim=None)
for k in(1,-1):
    vs=[na(k*(.066+.074*i/10),.985+.010*i/10-.030*j_/4+(.006*(i/10-.5)**2*4*(j_==4)),.0032) for j_ in range(5) for i in range(11)]; f=[(j_*11+i,j_*11+i+1,j_*11+i+12,j_*11+i+11) for j_ in range(4) for i in range(10)]; narisovat(mesh("klapan",vs,f if k<0 else [q[::-1] for q in f],None,False),m_kl,2,None,.0009,K2); lenta("prorez",[(k*.064,.9865),(k*.142,.9970)],.0030,ploskiy("r_pr","0c1020"),.0036)
c0=na(.0015,1.012,.004); vs=[c0]+[c0+np.array([.0085*math.cos(a_),0,.0085*math.sin(a_)]) for a_ in np.linspace(0,2*math.pi,16,endpoint=False)]; narisovat(mesh("pug2",vs,[(0,1+(i+1)%16,1+i) for i in range(16)],None,False),ploskiy("r_pug","0c1224"),1,None,0,K2)
# ---- привязка: веса с тела
kd=KDTree(len(bp)); [kd.insert(p,i) for i,p in enumerate(bp)]; kd.balance()
def vesa(P,snyat=(),k=10,sg=.022):
    M=np.zeros((len(P),len(names)))
    for i,p in enumerate(P):
        q=kd.find_n(p,k); d=np.array([x[2] for x in q]); u=np.exp(-.5*((d-d[0])/sg)**2); M[i]=(bw[[x[1] for x in q]]*u[:,None]).sum(0)/u.sum()
    for a_,b_,c in snyat: M[:,I(b_)]+=M[:,I(a_)]*c; M[:,I(a_)]*=1-c
    return M/M.sum(1,keepdims=True)
def zhest(n,b_): M=np.zeros((n,len(names))); M[:,I(b_)]=1; return M
ver=[("th"+s,"hips",.75) for s in "LR"]+[("sh"+s,"hips",1) for s in "LR"]+[("ha"+s,"fo"+s,1) for s in "LR"]+[("head","chest",1),("neck","chest",1)]; niz=[(x+s,"hips",1) for x in("cl","up","fo","ha") for s in "LR"]+[("spine","hips",1),("chest","hips",1)]+[("ft"+s,"sh"+s,1) for s in "LR"]+[("to"+s,"sh"+s,1) for s in "LR"]
LAD={}
for s,k in(("L",1),("R",-1)):      # плоскость ладони: нормаль к ней смотрит к телу
    h0,h1=np.array(KS["ha"+s][0]),np.array(KS["ha"+s][1]); u=(h1-h0)/np.linalg.norm(h1-h0); q=bp[(w("ha"+s)>.6)]; l=(q-h0)@u; q=q[(l>.04)&(l<.10)]; m_=np.linalg.svd(q-q.mean(0),full_matrices=False)[2][2]; m_=m_*(-k*np.sign(m_[0])); m_=m_-u*(m_@u); m_/=np.linalg.norm(m_); LAD[s]=(h0,u,m_,np.cross(u,m_)); print("ладонь",s,m_.round(2),"длина кисти",round(float(((bp[w("ha"+s)>.6]-h0)@u).max()),3))
def sognut(p,nn,z0=.082,kr=7.5):
    """пальцы по дуге к ладони: от костяшек, чем дальше, тем больше; большой палец почти не трогаем"""
    p=p.copy()
    for s,k in(("L",1),("R",-1)):
        h0,u,m,l=LAD[s]; d=p-h0; a=d@u; on=(p[:,0]*k>.25)&(a>z0-.0); ss=a[on]-z0; th=kr*ss; y=d[on]@m; lat=d[on]@l; c,si=np.cos(th),np.sin(th); R_=1/kr
        x_=z0+(R_-y)*si; y_=R_-(R_-y)*c; p[on]=h0+np.outer(x_,u)+np.outer(y_,m)+np.outer(lat,l)
        if nn is not None: q=nn[on]; nu,nm,nl=q@u,q@m,q@l; nn[on]=np.outer(nu*c-nm*si,u)+np.outer(nu*si+nm*c,m)+np.outer(nl,l)
    return p,nn
DET=[]; t0=time.time(); cache={}
for o in sorted(bpy.data.objects,key=lambda o:(o.name.split('.')[0].endswith('_k'),o.name)):
    if o.type not in("MESH","CURVES"): bpy.data.objects.remove(o); continue
    n=o.name.split(".")[0]; n0=n[:-2] if n.endswith("_k") else n
    if o.type=="CURVES": p=np.empty(len(o.data.points)*3,np.float32); o.data.attributes["position"].data.foreach_get("vector",p); p=p.reshape(-1,3); DET.append(dict(o=o,P=p,W=zhest(len(p),"head"),n=n,nn=None)); continue
    me=o.data; p=np.empty(len(me.vertices)*3); me.vertices.foreach_get("co",p); p=p.reshape(-1,3); nn=None
    if "nn" in me.attributes: nn=np.empty(len(p)*3,np.float32); me.attributes["nn"].data.foreach_get("vector",nn); nn=nn.reshape(-1,3).astype(float)
    if n0=="kozha": p,nn=sognut(p,nn)
    if n0=="jacket_" and not n.endswith("_k"):      # подмышка без мелкой мятости, вырез под лацканом по линии
        Ej=rebra(me); ax=abs(p[:,0]); sg_=lambda a_,b_,v_:(lambda u:u*u*(3-2*u))(np.clip((v_-a_)/(b_-a_),0,1)); wz=sg_(.105,.135,ax)*(1-sg_(.27,.30,ax))*sg_(1.06,1.12,p[:,2])*(1-sg_(1.385,1.405,p[:,2]))
        for i_ in range(36): p=gladko(p,Ej,1,.5 if i_%2==0 else -.46,wz)
        nn=normali(me,gladko(p,Ej,24)); JN=normali(me,p)
        Wc=.099*(p[:,2]-1.085)/.37; kr_=(p[:,2]>1.085)&(p[:,1]<-.02)&(ax-Wc<.011)&(ax<.10); p[kr_,0]=np.sign(p[kr_,0])*Wc[kr_]; JP=p.copy(); WK=sg_(.110,.130,ax)*(1-sg_(.215,.240,ax))*sg_(1.15,1.19,p[:,2])*(1-sg_(1.345,1.365,p[:,2]))
    if n=="jacket__k": p=JP+JN*(.0013-.0040*WK)[:,None]
    if n0=="jacket_":      # ровный низ рукава и ровный подол
        for s,k in(("L",1),("R",-1)):
            e0,e1=np.array(KS["fo"+s][0]),np.array(KS["fo"+s][1]); u=(e1-e0)/np.linalg.norm(e1-e0); q_=(p-e1)@u; on=(p[:,0]*k>.27)&(q_>-.030); p[on]-=np.outer(q_[on]+.030,u)
        on=(abs(p[:,0])<.27)&(p[:,2]<.842); p[on,2]=.842
        if "rm" in me.attributes:
            rr=np.ones(len(p))
            for s,k in(("L",1),("R",-1)): e0,e1=np.array(KS["fo"+s][0]),np.array(KS["fo"+s][1]); u=(e1-e0)/np.linalg.norm(e1-e0); rr*=np.where(p[:,0]*k>.27,np.clip((-.046-(p-e1)@u)/.02,0,1),1)
            chis(me,"rm",rr)
    if n0=="cuff":
        s="L" if p[:,0].mean()>0 else "R"; e0,e1=np.array(KS["fo"+s][0]),np.array(KS["fo"+s][1]); u=(e1-e0)/np.linalg.norm(e1-e0); q_=(p-e1)@u; c_=p-e1-np.outer(q_,u); m_=c_.mean(0); p=e1+np.outer(q_*.45-.0115,u)+m_+(c_-m_)*.95
    key=(n0,len(p),round(float(p[:,0].mean()),3))
    if n0 in("veko","prich"): W=zhest(len(p),"head")
    elif n0 in("stand","collar","coatcollar","coatfill","knot"): W=zhest(len(p),"chest")
    elif n0=="cuff": W=zhest(len(p),"foL" if p[:,0].mean()>0 else "foR")
    elif n0 in("tufla","podosh"):
        s="L" if p[:,0].mean()>0 else "R"; W=zhest(len(p),"ft"+s); u=np.clip((-.030-p[:,1])/.045,0,1); W[:,I("ft"+s)]=1-u; W[:,I("to"+s)]=u
    elif key in cache: W=cache[key]
    elif n0=="bruki": W=vesa(p,niz)
    elif n0=="kozha":
        W=vesa(p); zz=p[:,2]+.55*np.maximum(0,-p[:,1]-.055)-.25*np.maximum(0,p[:,1]); h=(lambda u:u*u*(3-2*u))(np.clip((zz-1.43)/.06,0,1))*(abs(p[:,0])<.14); W=W*(1-h[:,None]); W[:,I("head")]+=h
    else: W=vesa(p,ver)
    if n=="jacket_":      # веса у подмышки растекаются плавно, без скачка рука-бок
        ak=np.where(W.max(0)>1e-3)[0]; w_=W[:,ak]; d_=np.bincount(Ej.ravel(),minlength=len(p)).astype(float); WF=sg_(.085,.120,ax)*(1-sg_(.30,.34,ax))*sg_(1.00,1.08,p[:,2])*(1-sg_(1.395,1.42,p[:,2]))
        for _ in range(60):
            s_=np.stack([np.bincount(Ej[:,0],w_[Ej[:,1],j_],len(p))+np.bincount(Ej[:,1],w_[Ej[:,0],j_],len(p)) for j_ in range(len(ak))],1)/d_[:,None]; w_=w_+(.7*WF)[:,None]*(s_-w_)
        W=np.zeros_like(W); W[:,ak]=w_/w_.sum(1,keepdims=True)
    cache[key]=W
    DET.append(dict(o=o,P=p,W=W,n=n,nn=nn,E=rebra(me) if n in("jacket_","kozha","bruki","shirt") else None,F=[list(q.vertices) for q in me.polygons] if n in("jacket_","kozha","prich","bruki") else None))
print("привязка, с",round(time.time()-t0,1),[(d["n"],len(d["P"])) for d in DET if len(d["P"])>9000])
# ---- мимика
LI=[x for x in bpy.data.materials["r_kozha"].node_tree.nodes if x.type=="TEX_IMAGE"][0]; IM={f[:-4]:bpy.data.images.load(os.path.abspath("rl/"+f),check_existing=True) for f in os.listdir("rl") if f.endswith(".png")}
rg=np.random.default_rng(PLAN["rot"] or 1); MO=["m"]*NF; EY=["1"]*NF
if PLAN["rot"]:
    i=4
    while i<NF-4:
        if rg.random()<.16: i+=rg.integers(3,7); continue
        d=rg.integers(3,5); m_=rg.choice(["a","e","o","a","e"]); MO[i:i+d]=[m_]*min(d,NF-i); i+=d
        if rg.random()<.55: i+=1
for b_ in ([38,92] if SH=="1" else [22,71]): 
    for i,e in zip(range(b_,b_+6),("5","0","0","0","5","1")): 
        if i<NF: EY[i]=e
# ---- съёмка: фигура отдельно, фон посчитан один раз
loc,to,le,_,_=kamery.KAM[SH]; cm=cam(loc,to,le); r=sc.render; r.resolution_x=720; r.resolution_y=1280; r.resolution_percentage=int(K.get("pct",100)); r.engine="CYCLES"; c=sc.cycles; c.device="CPU"; c.samples=int(K.get("smp",8)); c.use_denoising=False; c.use_adaptive_sampling=False; c.max_bounces=0; c.transparent_max_bounces=24; r.film_transparent=True; r.use_persistent_data=True; r.image_settings.file_format="PNG"; r.image_settings.color_mode="RGBA"; r.threads_mode="FIXED"; r.threads=int(K.get("th",4))
v=sc.view_settings; v.view_transform="AgX"; v.look="AgX - Medium High Contrast"; v.exposure=.22
import kamery as _k; out=K.get("out","dv"+SH); os.makedirs(out,exist_ok=True)
fr=[int(x) for x in K["kadry"].split(",")] if "kadry" in K else list(range(int(K.get("ot",0))+int(K.get("k",0)),NF,int(K.get("n",1))))
Mw=np.array(cm.matrix_world.inverted()) if False else None
for f in fr:
    fn=f"{out}/{f:04d}.png"
    if os.path.exists(fn) and "kadry" not in K: continue
    t1=time.time(); R_,T_=Rt[f].reshape(-1,9),Tt[f]; vs=[];fs=[]; G={}
    for d in DET:
        A=(d["W"]@R_).reshape(-1,3,3); p=np.einsum("nij,nj->ni",A,d["P"])+d["W"]@T_; G[id(d)]=p
        if d["o"].type=="CURVES": d["o"].data.attributes["position"].data.foreach_set("vector",p.astype(np.float32).ravel()); d["o"].data.update_tag(); continue
        m=d["o"].data
        if d["n"]=="jacket_": p=gladko(p,d["E"],26,.5,WF); G[id(d)]=p; JF=p; JNf=normali(m,p)
        if d["n"]=="jacket__k": p=JF+JNf*(.0013-.0030*WK)[:,None]
        m.vertices.foreach_set("co",p.ravel())
        if d["n"] in("jacket_","jacket__k") : q=NJ=(gladko(JNf,[x for x in DET if x["n"]=="jacket_"][0]["E"],16) if d["n"]=="jacket_" else NJ); q=q/(np.linalg.norm(q,axis=1,keepdims=True)+1e-9); vek(m,"nn",q); d["q"]=q
        elif d["nn"] is not None: q=np.einsum("nij,nj->ni",A,d["nn"]); q/=np.linalg.norm(q,axis=1,keepdims=True)+1e-9; vek(m,"nn",q); d["q"]=q
        if d.get("F"): b0=len(vs); vs+=p.tolist(); fs+=[[b0+i for i in x] for x in d["F"]]
        m.update()
    t2=time.time(); bv=BVHTree.FromPolygons(vs,fs)
    for d in DET:
        if d.get("E") is None: continue
        p,q=G[id(d)],d["q"]; on=q@np.array(KEY)>-.15; s=np.zeros(len(p))
        for i in np.where(on)[0]: s[i]=1. if bv.ray_cast(V(p[i])+V(q[i])*.006+KEY*.006,KEY,.6)[0] else 0.
        s=gladko(s[:,None],d["E"],{"jacket_":22,"kozha":14}.get(d["n"],10))[:,0]; chis(d["o"].data,"ten",np.clip((s-.42)/.16,0,1))
    t3=time.time(); LI.image=IM[(MO[f] if EY[f]=="1" or MO[f]!="m" else {"5":"p","0":"z"}[EY[f]])]
    if f==fr[0]: np.savez(f"{out}/kosti_{K.get('k',0)}.npz",**{"R":Rt,"T":Tt})
    r.filepath=os.path.abspath(fn); bpy.ops.render.render(write_still=True); print("кадр",f,round(time.time()-t1,1),"с; кости",round(t2-t1,1),"тени",round(t3-t2,1),"картинка",round(time.time()-t3,1),flush=True)

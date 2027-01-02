"""Вадим с обычной головой: лепка, кожа, глаза, волосы по волоску. Всё в координатах тела в покое (глаза z≈1.573, подбородок 1.452)."""
import sys; sys.path.insert(0,".")
from hi import *
from mathutils.bvhtree import BVHTree
RN=np.random.default_rng(11); C0=np.array([0,-.042,1.600])
g3=lambda P,c,r:np.exp(-(((P-np.array(c))/np.array(r))**2).sum(1))
sm=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
def lepka(P):
    """сдвиги вершин: из безликого мужчины - Вадим (скулы, челюсть, узкий нос, тонкие губы, тяжёлая бровь)"""
    D=np.zeros_like(P); x,y,z=P.T; s=np.sign(x); ax=abs(x); fr=sm(-.075,-.115,y)
    Q=np.c_[ax,y,z]
    k=g3(Q,(.010,-.150,1.531),(.020,.030,.016)); D[:,0]-=x*.20*k                               # крылья носа уже
    k=g3(Q,(0,-.150,1.560),(.016,.03,.020)); D[:,1]-=.0022*k; D[:,0]-=x*.12*k                     # спинка носа
    k=np.exp(-((z-1.4965)/.0125)**2)*sm(.040,.026,ax)*fr; D[:,2]-=(z-1.4965)*.30*k; D[:,1]+=.0020*k # губы тоньше
    k=np.exp(-((z-1.4965)/.014)**2)*sm(.050,.030,ax)*fr; D[:,0]-=x*.115*k
    k=g3(Q,(.060,-.055,1.478),(.024,.036,.026)); D[:,0]+=s*.0055*k                                # углы челюсти
    k=g3(Q,(.016,-.135,1.457),(.018,.03,.014)); D[:,0]+=s*.0030*k; D[:,1]-=.0035*k; D[:,2]-=.0025*k  # подбородок
    k=g3(Q,(.026,-.130,1.5915),(.024,.03,.0085)); D[:,1]-=.0030*k; D[:,2]-=.0016*k                # надбровье
    k=g3(Q,(.050,-.100,1.548),(.018,.03,.014)); D[:,0]+=s*.0026*k; D[:,1]-=.0018*k                 # скулы
    k=g3(Q,(.044,-.100,1.512),(.016,.03,.018)); D[:,0]-=s*.0034*k; D[:,1]+=.0022*k                 # впалая щека
    k=g3(Q,(.0385,-.120,1.4945),(.010,.02,.008)); D[:,2]-=.0014*k                                 # углы рта вниз
    # взгляд исподлобья: верхнее веко ниже, нижнее чуть выше, бровь прижата к переносице
    e=np.exp(-((ax-.0329)/.0165)**2)*sm(-.118,-.126,y); D[:,2]-=.0027*e*np.exp(-((z-1.5805)/.0042)**2); D[:,2]+=.0009*e*np.exp(-((z-1.5665)/.0035)**2)
    k=g3(Q,(.015,-.140,1.590),(.013,.03,.009)); D[:,2]-=.0026*k; D[:,1]-=.0016*k; D[:,0]-=x*.05*k
    k=g3(Q,(.033,-.13,1.587),(.020,.03,.006)); D[:,2]-=.0012*k
    # носогубная складка и мешок под глазом - возраст
    ln=.0215+(1.532-z)*.55; k=np.exp(-((ax-ln)/.0026)**2)*sm(1.535,1.527,z)*sm(1.499,1.508,z)*fr; D[:,1]+=.0006*k
    k=np.exp(-((z-(1.5605+.10*(ax-.03)**1*.2))/.0016)**2)*np.exp(-((ax-.031)/.013)**2)*fr; D[:,1]+=.0006*k
    N_=P+D; c=np.array(GLC); q=np.c_[abs(N_[:,0]),N_[:,1:]]-c; r=np.linalg.norm(q,axis=1); m=(r<GLR+.0007)&(r>GLR-.004)&(q[:,1]<-.0045); d=q[m]/r[m][:,None]*(GLR+.0007-r[m])[:,None]; d[:,0]*=np.sign(N_[m,0]); D[m]+=d
    return D
def vcol(me,name,c):
    a=me.attributes.new(name,"FLOAT_COLOR","POINT"); a.data.foreach_set("color",np.c_[c,np.ones(len(c))].astype(np.float32).ravel())
def lin(h): return np.array(hexc(h))
def kozha_cvet(P):
    """румянец, губы, тень щетины, веки - цветом по вершинам"""
    x,y,z=P.T; ax=abs(x); Q=np.c_[ax,y,z]; c=np.tile(lin("cfa489"),(len(P),1)); mix=lambda c,h,k:c*(1-k[:,None])+lin(h)*k[:,None]
    fr=sm(-.06,-.11,y)
    c=mix(c,"cf8a6e",.50*g3(Q,(.042,-.11,1.540),(.022,.04,.018))); c=mix(c,"cb7f66",.55*g3(Q,(0,-.158,1.537),(.018,.02,.014))); c=mix(c,"c98068",.50*sm(.070,.082,ax)*(z>1.50))
    c=mix(c,"dcae92",.35*g3(Q,(0,-.13,1.625),(.05,.05,.025)))
    c=mix(c,"b57a66",.45*g3(Q,(.033,-.125,1.5625),(.018,.03,.0060))); c=mix(c,"b87c68",.35*g3(Q,(.033,-.125,1.5835),(.018,.03,.0050)))
    sh=fr*sm(1.540,1.522,z)*sm(1.440,1.452,z)*(1-g3(Q,(0,-.14,1.4965),(.030,.05,.010)))*(1-.8*g3(Q,(.040,-.1,1.528),(.018,.05,.014)))+.8*sm(-.02,-.06,y)*sm(1.525,1.505,z)*sm(1.445,1.458,z)*(1-fr)
    c=mix(c,"a98a78",.42*np.clip(sh,0,1))
    zt=1.5045-.0009*np.exp(-(ax/.003)**2)-.0075*(ax/.027)**2.2; zb=1.4875+.0085*(ax/.027)**2.4; lp=sm(-.0012,.0012,zt-z)*sm(-.0014,.0014,z-zb)*sm(.0275,.0245,ax)*fr
    c=mix(c,"b8705f",.62*lp); return c,lp,np.clip(sh,0,1)
def kozha():
    m=bpy.data.materials.new("kozha2"); m.use_nodes=True; N=m.node_tree.nodes; L=m.node_tree.links; b=N["Principled BSDF"]
    a=N.new("ShaderNodeAttribute"); a.attribute_name="cvet"; tc=N.new("ShaderNodeAttribute"); tc.attribute_name="pokoy"
    n=N.new("ShaderNodeTexNoise"); n.inputs["Scale"].default_value=55; n.inputs["Detail"].default_value=5; L.new(tc.outputs["Vector"],n.inputs["Vector"])
    r=N.new("ShaderNodeMapRange"); r.inputs[1].default_value=.3; r.inputs[2].default_value=.7; r.inputs[3].default_value=.90; r.inputs[4].default_value=1.08; L.new(n.outputs[0],r.inputs[0])
    x=N.new("ShaderNodeVectorMath"); x.operation="SCALE"; L.new(a.outputs["Color"],x.inputs[0]); L.new(r.outputs[0],x.inputs["Scale"]); L.new(x.outputs[0],b.inputs["Base Color"])
    v=N.new("ShaderNodeTexVoronoi"); v.inputs["Scale"].default_value=900; L.new(tc.outputs["Vector"],v.inputs["Vector"]); n2=N.new("ShaderNodeTexNoise"); n2.inputs["Scale"].default_value=260; n2.inputs["Detail"].default_value=4; L.new(tc.outputs["Vector"],n2.inputs["Vector"])
    ad=N.new("ShaderNodeMath"); ad.operation="ADD"; L.new(v.outputs[0],ad.inputs[0]); L.new(n2.outputs[0],ad.inputs[1]); bu=N.new("ShaderNodeBump"); bu.inputs["Strength"].default_value=.16; bu.inputs["Distance"].default_value=.0006; L.new(ad.outputs[0],bu.inputs["Height"]); L.new(bu.outputs[0],b.inputs["Normal"])
    r2=N.new("ShaderNodeMapRange"); r2.inputs[1].default_value=.3; r2.inputs[2].default_value=.7; r2.inputs[3].default_value=.42; r2.inputs[4].default_value=.60; L.new(n2.outputs[0],r2.inputs[0]); L.new(r2.outputs[0],b.inputs["Roughness"])
    b.inputs["Subsurface Weight"].default_value=.55; b.inputs["Subsurface Radius"].default_value=(1,.32,.16); b.inputs["Subsurface Scale"].default_value=.0055; b.inputs["Specular IOR Level"].default_value=.42; b.inputs["Coat Weight"].default_value=.05; b.inputs["Coat Roughness"].default_value=.35; return m
def glaz_mat():
    """глаз: белок с розовиной к краям, радужка с лучами, тёмный ободок, зрачок, влажный блеск"""
    m=bpy.data.materials.new("glaz"); m.use_nodes=True; N=m.node_tree.nodes; L=m.node_tree.links; b=N["Principled BSDF"]
    a=N.new("ShaderNodeAttribute"); a.attribute_name="ugol"; s=N.new("ShaderNodeSeparateXYZ"); L.new(a.outputs["Vector"],s.inputs[0])
    n=N.new("ShaderNodeTexNoise"); n.inputs["Scale"].default_value=1.; n.inputs["Detail"].default_value=3; mp=N.new("ShaderNodeCombineXYZ"); k1=N.new("ShaderNodeMath"); k1.operation="MULTIPLY"; k1.inputs[1].default_value=9; L.new(s.outputs[1],k1.inputs[0]); k2=N.new("ShaderNodeMath"); k2.operation="MULTIPLY"; k2.inputs[1].default_value=9; L.new(s.outputs[2],k2.inputs[0]); k3=N.new("ShaderNodeMath"); k3.operation="MULTIPLY"; k3.inputs[1].default_value=2.2; L.new(s.outputs[0],k3.inputs[0]); [L.new(q.outputs[0],mp.inputs[i]) for i,q in enumerate((k1,k2,k3))]; L.new(mp.outputs[0],n.inputs["Vector"])
    w=N.new("ShaderNodeMath"); w.operation="MULTIPLY_ADD"; w.inputs[1].default_value=.10; w.inputs[2].default_value=-.05; L.new(n.outputs[0],w.inputs[0]); z=N.new("ShaderNodeMath"); z.operation="ADD"; L.new(s.outputs[0],z.inputs[0]); L.new(w.outputs[0],z.inputs[1])
    cr=N.new("ShaderNodeValToRGB"); e=cr.color_ramp.elements; e[0].position=0; e[0].color=(.004,.004,.005,1); e[1].position=1; e[1].color=(*lin("b98a80"),1)
    for p,h in((.125,"060608"),(.145,"566e78"),(.26,"64808c"),(.345,"3c5666"),(.390,"17222a"),(.430,"b9b0a8"),(.70,"c4bab0")): q=e.new(p); q.color=(*lin(h),1)
    L.new(z.outputs[0],cr.inputs[0]); L.new(cr.outputs[0],b.inputs["Base Color"]); b.inputs["Roughness"].default_value=.25; b.inputs["Coat Weight"].default_value=1; b.inputs["Coat Roughness"].default_value=.02; b.inputs["Subsurface Weight"].default_value=.1; b.inputs["Subsurface Scale"].default_value=.002; return m
def glaz(c,r,gaze,m):
    """шар с роговицей; ugol = (угол от оси взгляда/1.15, cos, sin)"""
    nu,nv=48,64; th=np.concatenate([np.linspace(0,.62,30),np.linspace(.66,math.pi,nu-30)]); ph=np.linspace(0,2*math.pi,nv,endpoint=False); G=V(gaze).normalized(); X=G.cross(V((0,0,1))).normalized(); Y=X.cross(G); vs=[];u=[]
    for t in th:
        rr=r*(1+.055*max(0,1-(t/.52)**2)**1.5)
        for p in ph: vs.append(V(c)+(G*math.cos(t)+(X*math.cos(p)+Y*math.sin(p))*math.sin(t))*rr); u.append((t/1.15,math.cos(p),math.sin(p)))
    f=np.array([(i*nv+j,i*nv+(j+1)%nv,(i+1)*nv+(j+1)%nv,(i+1)*nv+j) for i in range(nu-1) for j in range(nv)]); o=setka("glaz",np.array([tuple(v) for v in vs]),f[:,::-1],m); a=o.data.attributes.new("ugol","FLOAT_VECTOR","POINT"); a.data.foreach_set("vector",np.array(u,np.float32).ravel()); return o
# ---------- волосы
def volos_mat(n,h,mel=None,r=.28):
    m=bpy.data.materials.new(n); m.use_nodes=True; N=m.node_tree.nodes; L=m.node_tree.links; N.remove(N["Principled BSDF"]); b=N.new("ShaderNodeBsdfHairPrincipled"); b.parametrization="COLOR"
    i=N.new("ShaderNodeHairInfo"); cr=N.new("ShaderNodeValToRGB"); e=cr.color_ramp.elements; e[0].color=(*(lin(h)*.45),1); e[1].color=(*np.clip(lin(h)*1.5,0,.95),1); L.new(i.outputs["Random"],cr.inputs[0]); L.new(cr.outputs[0],b.inputs["Color"]); b.inputs["Roughness"].default_value=r; b.inputs["Radial Roughness"].default_value=.45; b.inputs["Random Roughness"].default_value=.2
    L.new(b.outputs[0],N["Material Output"].inputs[0]); return m
def krivye(n,S_,r0,r1,m):
    """S_ [k,t,3] -> волоски"""
    k,t,_=S_.shape; c=bpy.data.hair_curves.new(n); c.add_curves([t]*k); c.attributes["position"].data.foreach_set("vector",S_.astype(np.float32).ravel()) if "position" in c.attributes else c.position_data.foreach_set("vector",S_.astype(np.float32).ravel())
    a=c.attributes.get("radius") or c.attributes.new("radius","FLOAT","POINT"); q=np.linspace(0,1,t); w=(r0+(r1-r0)*q**1.5)[None]*RN.uniform(.75,1.2,(k,1)); a.data.foreach_set("value",w.astype(np.float32).ravel()); c.materials.append(m); o=bpy.data.objects.new(n,c); bpy.context.scene.collection.objects.link(o); return o
class Cherep:
    """радиус черепа по направлению, быстро: сетка лучей и интерполяция"""
    def __init__(s,P,F):
        k=(P[:,2]>1.47); p,f,_=kusok(P,F,k); s.tr=BVHTree.FromPolygons([V(q) for q in p],f.tolist()); s.A=np.radians(np.linspace(-88,88,150)); s.E=np.radians(np.linspace(-60,240,260)); R=np.zeros((150,260))
        for i,a in enumerate(s.A):
            for j,e in enumerate(s.E):
                d=V(s.nap(a,e)); h=s.tr.ray_cast(V(C0)+d*.4,-d); R[i,j]=(h[0]-V(C0)).length if h[0] else .09
        # уши и мелочь сгладить: волосы лежат на черепе, не на ухе
        Z=R.copy()
        for _ in range(3): Z=np.minimum(Z,np.maximum.reduce([np.roll(Z,1,0),np.roll(Z,-1,0),np.roll(Z,1,1),np.roll(Z,-1,1)])*.5+.5*Z)
        s.R=Z
    @staticmethod
    def nap(a,e): return np.stack([np.sin(a),-np.cos(a)*np.cos(e),np.cos(a)*np.sin(e)],-1)
    def ae(s,p):
        q=p-C0; q=q/np.linalg.norm(q,axis=-1,keepdims=True); a=np.arcsin(np.clip(q[...,0],-1,1)); e=np.arctan2(q[...,2],-q[...,1]); return a,np.where(e<-math.pi/3,e+2*math.pi,e)
    def rad(s,a,e):
        i=np.clip((a-s.A[0])/(s.A[1]-s.A[0]),0,148.999); j=np.clip((e-s.E[0])/(s.E[1]-s.E[0]),0,258.999); i0=i.astype(int); j0=j.astype(int); u=i-i0; v=j-j0; R=s.R
        return R[i0,j0]*(1-u)*(1-v)+R[i0+1,j0]*u*(1-v)+R[i0,j0+1]*(1-u)*v+R[i0+1,j0+1]*u*v
    def na(s,p,h=0.):
        a,e=s.ae(p); return C0+s.nap(a,e)*(s.rad(a,e)+h)[...,None]
GLC=(.0329,-.1218,1.5737); GLR=.01388
XP=.030                                                       # пробор
TY=np.array([1.40,1.545,1.575,1.590,1.605,1.620,1.640,1.66]); YL=np.array([-.060,-.061,-.066,-.074,-.085,-.092,-.097,-.096])
def volosy_est(ch,p):
    """>0 внутри волос (метры до края), <0 - кожа"""
    x,y,z=p.T; ax=abs(x); zl=1.6455+.0115*sm(.018,.044,ax); fr=np.maximum(z-zl,y-np.interp(z,TY,YL))
    a,e=ch.ae(p); uh=np.linalg.norm(p-C0,axis=1)-ch.rad(a,e); zb=np.where(y<-.060,1.546,np.where(y<-.004,1.546+.046*sm(-.062,-.050,y),1.592-.074*sm(-.006,.020,y))); d=np.minimum(fr,z-zb); d=np.where((uh>.0015)&(y<.012)&(z<1.605),-1,d); d=np.where((y>-.060)&(y<.010)&(z<1.594)&(ax>.066),-1,d); return d
def obem(p):
    """толщина причёски над черепом по месту"""
    x,y,z=p.T; t=sm(1.625,1.652,z); f=sm(-.03,-.115,y); b=sm(.0,.05,y); big=sm(XP+.012,XP-.02,x)
    return .0030+.0045*sm(1.55,1.62,z)+t*(.0085+.0150*f*(.45+.55*big)+.0040*big)-.0010*b
def pole(p):
    x,y,z=p.T; top=sm(1.625,1.648,z)*(1-sm(.005,.050,y)); back=sm(.0,.05,y); big=(x<XP)[:,None]
    dt=np.where(big,np.array([-.74,.66,.05]),np.array([.80,.60,-.1])); ds=np.stack([0*x,.50*sm(-.066,-.045,y)+.10,-.87+0*x],-1); db=np.stack([-.25*np.sign(x),.35+0*x,-.9+0*x],-1)
    d=dt*top[:,None]+(1-top)[:,None]*(ds*(1-back)[:,None]+db*back[:,None]); return d/np.linalg.norm(d,axis=1,keepdims=True)
def puti(ch,p0,L,u,ang,T=16):
    """ведёт волосок по черепу вдоль поля: L длина, u слой 0..1, ang поворот поля"""
    p=ch.na(p0); out=[]; H0=obem(p); ca,sa=np.cos(ang)[:,None],np.sin(ang)[:,None]
    for i in range(T):
        s=i/(T-1); nrm=p-C0; nrm/=np.linalg.norm(nrm,axis=1,keepdims=True); rise=(1-np.exp(-s*L/.0075)); h=u*obem(p)*rise*(1-.30*s*s); out.append(p+nrm*h[:,None])
        d=pole(p) if i==0 else .55*pole(p)+.45*d; d=d-nrm*(d*nrm).sum(1,keepdims=True); d/=np.linalg.norm(d,axis=1,keepdims=True); dd=d*ca+np.cross(nrm,d)*sa; p=ch.na(p+dd*(L/(T-1))[:,None]*(.45+.55*min(1,s/.2)))
    return np.stack(out,1)
def volosy(ch,P,F,n=30000,m=None):
    from mathutils.kdtree import KDTree
    c=P[F].mean(1); in_=volosy_est(ch,c); q=F[in_>-.002]; A=P[q]; ar=np.linalg.norm(np.cross(A[:,2]-A[:,0],A[:,3]-A[:,1]),axis=1)/2
    def roots(k):
        i=RN.choice(len(q),k,p=ar/ar.sum()); u,v=RN.random((2,k,1)); a=A[i]; p=(a[:,0]*(1-u)+a[:,1]*u)*(1-v)+(a[:,3]*(1-u)+a[:,2]*u)*v; d=volosy_est(ch,p); return p[RN.random(k)<sm(-.0015,.0045,d)]
    def dl(p):
        x,y,z=p.T; t=sm(1.628,1.655,z); f=sm(-.02,-.11,y); e=np.clip(volosy_est(ch,p),0,1); return (.0085+.022*sm(1.555,1.635,z))*(1-t)+t*(.056+.032*f)*(.72+.28*sm(.0,.010,e))
    pc=roots(900); Lc=dl(pc)*RN.uniform(.88,1.1,len(pc)); uc=RN.uniform(.72,1.05,len(pc)); ac=RN.normal(0,.085,len(pc)); Cp=puti(ch,pc,Lc,uc,ac); kd=KDTree(len(pc)); [kd.insert(V(q),i) for i,q in enumerate(pc)]; kd.balance()
    p=roots(n); k=np.array([kd.find(V(q))[1] for q in p]); L=Lc[k]*RN.uniform(.86,1.06,len(p)); u=uc[k]*RN.beta(3.2,1.1,len(p)); S_=puti(ch,p,L,u,ac[k]+RN.normal(0,.035,len(p)))
    T=S_.shape[1]; s=np.linspace(0,1,T)[None,:,None]; w=.62*s**1.3*RN.uniform(.55,1.1,(len(p),1,1)); off=(S_[:,:1]-Cp[k][:,:1])*.28; S_=S_*(1-w)+(Cp[k]+off)*w
    uh=((S_[:,:,2]<1.592)&(S_[:,:,1]>-.061)&(S_[:,:,1]<.013)&(abs(S_[:,:,0])>.064)).any(1); S_=S_[~uh]; p=p[~uh]; s=np.linspace(0,1,T)[None,:,None]
    f=RN.normal(0,1,(len(p),1,3))*.00045*s**1.2+RN.normal(0,1,(len(p),1,3))*.0011*(RN.random((len(p),1,1))<.05)*s; S_=S_+f; return krivye("volosy",S_,.000062,.000022,m),S_
def brovi(tr,m,n=520):
    S_=[]
    for k in(1,-1):
        t=RN.beta(1.15,1.25,n); x=.0115+.0425*t; zc=1.5845+.0082*sm(0,.66,t)-.0062*sm(.64,1,t); hw=.0036*sm(-.15,.18,t)*(1-.72*sm(.45,1,t))+.0007; v=RN.uniform(-1,1,n); z=zc+hw*v
        th=np.interp(t,[0,.12,.4,.7,1],[78,55,22,-4,-24])-v*16*(1-t)+RN.normal(0,6,n); L=np.interp(t,[0,.15,.6,1],[.0070,.0092,.0092,.0062])*RN.uniform(.8,1.15,n)
        for i in range(n):
            P_=[];X,Z=x[i],z[i]; a=math.radians(th[i])
            for j in range(7):
                s=j/6; h=tr.ray_cast(V((X*k,-.3,Z)),V((0,1,0))); nn=h[1] if h[1].y<0 else -h[1]; P_.append(h[0]+nn*(.0002+.0016*math.sin(math.pi*min(1,s*.62+.05)))); X+=math.cos(a)*L[i]/6; Z+=math.sin(a)*L[i]/6; a-=.05
            S_.append(P_)
    return krivye("brovi",np.array([[tuple(q) for q in a] for a in S_]),.000062,.000018,m)
def resnicy(tr,c,r,m):
    S_=[]
    for k in(1,-1):
        cx,cy,cz=c[0]*k,c[1],c[2]
        for up,n,L0 in((1,130,.0078),(-1,70,.0042)):
            for x in np.linspace(-.0128,.0142,n):
                X=cx+(x+RN.normal(0,.0001))*k; zs=cz+up*np.linspace(0,.012,61); e=None
                for z in zs:
                    h=tr.ray_cast(V((X,-.3,z)),V((0,1,0))); q=r*r-(X-cx)**2-(z-cz)**2; ye=cy-math.sqrt(q) if q>0 else 9
                    if h[0] and h[0].y<ye+.0004: e=h[0]; break
                if e is None: continue
                if abs(e.z-cz)>.0115: continue
                u=(x-.0007)/.0135; L=L0*(1-.45*u*u)*RN.uniform(.75,1.1); d=V((k*(u*.55+RN.normal(0,.06)),-1,up*.10)).normalized(); P_=[]; p=e+V((0,-.0003,0))
                for j in range(7): P_.append(tuple(p)); p=p+d*L/6; d=(d+V((0,0,up*.17 if up>0 else -.10))).normalized()
                S_.append(P_)
    return krivye("resnicy",np.array(S_),.000050,.000012,m)
def sobrat(P,F,X=None,cam_=None,n=30000):
    """P,F - детальная сетка в покое (уже слепленная); X - куда поставить голову; cam_ - точка взгляда в мире"""
    X=X or M(); k=P[:,2]>1.44; p,f,_=kusok(P,F,k); tr=BVHTree.FromPolygons([V(q) for q in p],f.tolist()); ch=Cherep(p,f); H=volos_mat("volosy",VOL,r=.36); HB=volos_mat("brovi",BROV,r=.35); HR=volos_mat("resnicy","2a1c12",r=.4); O=[]
    O.append(volosy(ch,p,f,n,H)[0]); O.append(brovi(tr,HB)); O.append(resnicy(tr,GLC,GLR,HR)); g=glaz_mat(); iv=X.inverted()
    for s in(1,-1):
        c=V((GLC[0]*s,GLC[1],GLC[2])); d=(iv@V(cam_)-c) if cam_ else V((0,-1,0)); O.append(glaz(c,GLR,d,g))
    for o in O: o.matrix_world=X
    return O
VOL="77603f"; BROV="3d2f20"
if __name__=="__main__":
    K=dict(a.split("=") for a in sys.argv[1:] if "=" in a); bpy.ops.wm.read_factory_settings(use_empty=True); z=np.load("head.npz"); P=z["P"]; F=z["F"]; P=P+lepka(P)
    h=setka("golova",P,F,kozha()); c,lp,sh=kozha_cvet(P); vcol(h.data,"cvet",c); a=h.data.attributes.new("pokoy","FLOAT_VECTOR","POINT"); a.data.foreach_set("vector",P.astype(np.float32).ravel()); cc=V((0,-.05,1.565)); cm=cc+V((0,-1.45,.03)); sobrat(P,F,None,cm)
    w=bpy.data.worlds.new("w"); bpy.context.scene.world=w; w.use_nodes=True; w.node_tree.nodes["Background"].inputs[0].default_value=(.3,.27,.28,1); w.node_tree.nodes["Background"].inputs[1].default_value=.35
    area("k",cc+V((.55,-.95,.55)),cc,.35,7.5,(1,.84,.68)); area("z",cc+V((-.9,-.9,.1)),cc,.6,2.2,(.9,.75,.7)); area("r",cc+V((-.7,.6,.45)),cc,.25,9,(1,.45,.35)); area("r2",cc+V((.7,.6,.5)),cc,.25,8,(1,.75,.5))
    v=K.get("v","ab"); sm_=int(K.get("smp",20))
    for i in v:
        cam(*{"a":(cm,cc,100),"b":(cc+V((-1.0,-1.05,.05)),cc,100),"c":(cm,cc+V((0,0,.012)),190),"d":(cc+V((.9,1.1,.25)),cc,100)}[i],w=800,h=900); rend(f"g2{i}.png",int(K.get("pct",80)),sm_)

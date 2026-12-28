# Геометрия второго поколения. Оси: x назад от носа, y к левому борту, z вверх, метры. Все оболочки замкнутые: их режет плоскость.
import bpy, bmesh, math, numpy as np
from mathutils import Vector, Matrix, Euler
PI=math.pi; OBJ=[]
def reset(): bpy.ops.wm.read_factory_settings(use_empty=True); OBJ.clear()
def pchip(x,y,q):
    x=np.asarray(x,float);y=np.asarray(y,float);q=np.asarray(q,float);h=np.diff(x);d=np.diff(y)/h;n=len(x);m=np.zeros(n)
    if n==2: return np.interp(q,x,y)
    for i in range(1,n-1):
        if d[i-1]*d[i]>0: w1=2*h[i]+h[i-1];w2=h[i]+2*h[i-1];m[i]=(w1+w2)/(w1/d[i-1]+w2/d[i])
    m[0]=((2*h[0]+h[1])*d[0]-h[0]*d[1])/(h[0]+h[1]);m[-1]=((2*h[-1]+h[-2])*d[-1]-h[-1]*d[-2])/(h[-1]+h[-2])
    for e,k in((0,0),(-1,-1)):
        if np.sign(m[e])!=np.sign(d[k]): m[e]=0
        elif abs(m[e])>3*abs(d[k]): m[e]=3*d[k]
    i=np.clip(np.searchsorted(x,q,side='right')-1,0,n-2);t=np.clip((q-x[i])/h[i],0,1);hh=h[i]
    return (1+2*t)*(1-t)**2*y[i]+t*(1-t)**2*hh*m[i]+t*t*(3-2*t)*y[i+1]+t*t*(t-1)*hh*m[i+1]
def add(me,part,mat,smooth=32,bev=0,seg=2,name=None,cap=None,sub=0):
    """part: деталь для нажатия; mat: материал; cap: цвет среза (группа) или None, если деталь не режем"""
    o=bpy.data.objects.new(name or part,me); bpy.context.collection.objects.link(o); o['part']=part; o['mat']=mat; o['cap']=cap or ''; o['smooth']=smooth
    if sub: m=o.modifiers.new('s','SUBSURF'); m.levels=m.render_levels=sub
    if bev: bevel(o,bev,seg)
    OBJ.append(o); return o
def bevel(o,w,seg=2,ang=28): m=o.modifiers.new('b','BEVEL'); m.width=w; m.segments=seg; m.limit_method='ANGLE'; m.angle_limit=math.radians(ang); return o
def mesh(v,f,merge=1e-5,normals=True):
    me=bpy.data.meshes.new('m'); me.from_pydata([tuple(map(float,p)) for p in v],[],[tuple(int(i) for i in q) for q in f]); me.validate(); b=bmesh.new(); b.from_mesh(me)
    if merge: bmesh.ops.remove_doubles(b,verts=b.verts,dist=merge)
    if normals: bmesh.ops.recalc_face_normals(b,faces=b.faces)
    b.to_mesh(me); b.free(); return me
def xf(o,loc=(0,0,0),rot=(0,0,0),sc=(1,1,1)): o.data.transform(Matrix.Translation(loc)@Euler(rot,'XYZ').to_matrix().to_4x4()@Matrix.Diagonal((*sc,1))); return o
def tubes(R,caps=(1,1)):
    """кольца (N,3) -> вершины и грани"""
    n=len(R[0]); v=np.concatenate(R); f=[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for i in range(len(R)-1) for j in range(n)]
    if caps[0]: f.append(tuple(range(n))[::-1])
    if caps[1]: f.append(tuple(range((len(R)-1)*n,len(R)*n)))
    return v,f
def inset(P,t):
    """сдвиг замкнутой плоской линии внутрь на t"""
    P=np.asarray(P,float); a=np.roll(P,1,0); b=np.roll(P,-1,0); d=b-a; n=np.stack([d[:,1],-d[:,0]],1); n/=np.linalg.norm(n,axis=1,keepdims=True)+1e-12; s=np.sum(P[:,0]*np.roll(P[:,1],-1)-np.roll(P[:,0],-1)*P[:,1]); n*=-1 if s>0 else 1
    q=P+n*t; return q
def shell(part,mat,Ro,Ri,cap='skin',ends='rim',**k):
    """оболочка с толщиной. ends: rim открытые торцы, shut закрытые"""
    n=len(Ro[0]); m=len(Ro); v=np.concatenate(Ro+Ri); f=[]; o=m*n
    for i in range(m-1):
        for j in range(n): a,b,c,d=i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j; f+=[(a,b,c,d),(o+d,o+c,o+b,o+a)]
    if ends=='rim':
        for j in range(n): a,b=j,(j+1)%n; f.append((b,a,o+a,o+b)); a,b=(m-1)*n+j,(m-1)*n+(j+1)%n; f.append((a,b,o+b,o+a))
    else: f+=[tuple(range(n))[::-1],tuple(range((m-1)*n,m*n)),tuple(o+q for q in range(n)),tuple(o+(m-1)*n+q for q in range(n))[::-1]]
    me=mesh(v,f,merge=0,normals=False)
    if ends=='rim': b=bmesh.new(); b.from_mesh(me); bmesh.ops.recalc_face_normals(b,faces=b.faces); b.to_mesh(me); b.free()
    return add(me,part,mat,cap=cap,**k)
def sell(n,hw,zt,zb,zw,pt,pb,y0=0,fw=0):
    """сечение: hw полуширина, zw высота самого широкого места, pt/pb степень верха и низа, fw полуширина плоской полки сверху"""
    a=2*PI*np.arange(n)/n; c,s=np.cos(a),np.sin(a); u=s>=0; p=np.where(u,pt,pb); f=np.where(u,fw,0); y=np.sign(c)*(f+(hw-f)*np.abs(c)**(2/p)); z=np.where(u,zw+(zt-zw)*np.abs(s)**(2/p),zw-(zw-zb)*np.abs(s)**(2/p)); return np.stack([y0+y,z],1)
def even(P,n):
    """равномерно по длине"""
    Q=np.vstack([P,P[:1]]); d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(Q,axis=0),axis=1))]; t=np.linspace(0,d[-1],n+1)[:-1]; return np.stack([np.interp(t,d,Q[:,k]) for k in range(P.shape[1])],1)
class Body:
    """корпус по таблице сечений"""
    def __init__(s,T,n=72): s.T=np.array(T,float); s.n=n; s.c={}
    def par(s,x):
        k=round(x,5)
        if k not in s.c: s.c[k]=[float(pchip(s.T[:,0],s.T[:,i],[x])[0]) for i in range(1,s.T.shape[1])]
        return s.c[k]
    def ring(s,x,off=0,n=None): 
        q=s.par(x); P=sell(720,*q); P=even(P,n or s.n); return inset(P,off) if off else P
    def ring3(s,x,off=0,n=None,sk=0,zr=0): P=s.ring(x,off,n); return np.stack([np.full(len(P),x)+sk*(P[:,1]-zr),P[:,0],P[:,1]],1)
    def xs(s,a,b,step=.12): 
        q=[x for x in s.T[:,0] if a<x<b]; P=[a]+q+[b]; o=[]
        for u,w in zip(P,P[1:]): k=max(1,math.ceil((w-u)/step)); o+=[u+(w-u)*i/k for i in range(k)]
        return o+[b]
    def skin(s,part,mat,a,b,t=.012,step=.12,ends='rim',ska=0,skb=0,zr=0,cap='skin',**k):
        X=s.xs(a,b,step); S=lambda x:ska+(skb-ska)*(x-a)/(b-a); return shell(part,mat,[s.ring3(x,0,None,S(x),zr) for x in X],[s.ring3(x,t,None,S(x),zr) for x in X],cap,ends,**k)
    def frame(s,part,mat,x,off=.012,h=.055,w=.004,fl=.018,holes=True,**k):
        """шпангоут: кольцо со стенкой и полкой"""
        n=s.n; A=s.ring(x,off); B=s.ring(x,off+h); C=s.ring(x,off+h-.004); v=[];f=[]
        r=lambda P,X:np.stack([np.full(n,X),P[:,0],P[:,1]],1); L=[r(A,x),r(C,x),r(C,x+fl),r(B,x+fl),r(B,x-w),r(A,x-w)]; v=np.concatenate(L); m=len(L)
        for i in range(m):
            for j in range(n): f.append((i*n+j,((i+1)%m)*n+j,((i+1)%m)*n+(j+1)%n,i*n+(j+1)%n))
        return add(mesh(v,f,merge=0),part,mat,cap='frame',**k)
    def stringer(s,part,mat,a,b,j,off=.012,h=.022,w=.02,t=.003,step=.25,**k):
        """стрингер-уголок по точке j сечения"""
        X=s.xs(a,b,step); R=[]
        for x in X:
            P=s.ring(x,off); Q=s.ring(x,off+h); p,q=P[j%s.n],Q[j%s.n]; u=q-p; u/=np.linalg.norm(u); w2=np.array([-u[1],u[0]]); L=[p,p+w2*w,p+w2*w+u*t,p+w2*t+u*t,p+w2*t+u*h,p+u*h]; R.append(np.array([[x,*c] for c in L]))
        v,f=tubes(R); return add(mesh(v,f,merge=0),part,mat,cap='frame',smooth=20,**k)
def box(part,mat,c,s,rot=(0,0,0),bev=.004,seg=2,**k):
    x,y,z=[q/2 for q in s]; v=[(a*x,b*y,d*z) for a in(-1,1) for b in(-1,1) for d in(-1,1)]; f=[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)]; return xf(add(mesh(v,f),part,mat,bev=bev,seg=seg,**k),c,rot)
AX={'z':(0,0,0),'x':(0,PI/2,0),'y':(PI/2,0,0)}
def cyl(part,mat,c,r,h,axis='z',n=28,r2=None,bev=.003,rot=None,**k):
    r2=r if r2 is None else r2; a=2*PI*np.arange(n)/n; R=[np.stack([q*np.cos(a),q*np.sin(a),np.full(n,z)],1) for q,z in((r,-h/2),(r2,h/2))]; v,f=tubes(R); return xf(add(mesh(v,f,merge=0),part,mat,bev=bev,**k),c,AX[axis] if rot is None else rot)
def lathe(part,mat,prof,c=(0,0,0),n=48,rot=(0,0,0),shut=False,arc=None,sy=1,sz=1,**k):
    """prof: [(x, r)]; shut: замкнутый профиль (кольцо)"""
    p=np.array(prof,float); a=2*PI*np.arange(n)/n; m=len(p); v=np.stack([np.repeat(p[:,0],n),np.outer(p[:,1],np.cos(a)).ravel()*sy,np.outer(p[:,1],np.sin(a)).ravel()*sz],1); f=[]
    for i in range(m if shut else m-1):
        for j in range(n): f.append((i*n+j,i*n+(j+1)%n,((i+1)%m)*n+(j+1)%n,((i+1)%m)*n+j))
    if not shut:
        if p[0,1]>1e-6: f.append(tuple(range(n)))
        if p[-1,1]>1e-6: f.append(tuple(range((m-1)*n,m*n)))
    return xf(add(mesh(v,f),part,mat,**k),c,rot)
def ring_solid(P,t):
    """профиль линии (x,r) в замкнутую стенку толщиной t внутрь"""
    P=np.array(P,float); d=np.gradient(P,axis=0); n=np.stack([d[:,1],-d[:,0]],1); n/=np.linalg.norm(n,axis=1,keepdims=True); return np.vstack([P,(P+n*t)[::-1]])
def extr(part,mat,pts,c1,c2,plane='xz',**k):
    n=len(pts); P={'xz':lambda a,b,c:(a,c,b),'xy':lambda a,b,c:(a,b,c),'yz':lambda a,b,c:(c,a,b)}[plane]; v=[P(a,b,c1) for a,b in pts]+[P(a,b,c2) for a,b in pts]; f=[tuple(range(n)),tuple(range(n,2*n))[::-1]]+[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)]; return add(mesh(v,f),part,mat,**k)
def tube(part,mat,pts,r,n=10,smooth_path=0,**k):
    P=np.array(pts,float)
    if smooth_path:   # сплайн Катмулла-Рома
        Q=np.vstack([2*P[0]-P[1],P,2*P[-1]-P[-2]]); o=[]
        for i in range(1,len(Q)-2):
            for t in np.linspace(0,1,smooth_path,endpoint=False): o.append(.5*((2*Q[i])+(-Q[i-1]+Q[i+1])*t+(2*Q[i-1]-5*Q[i]+4*Q[i+1]-Q[i+2])*t*t+(-Q[i-1]+3*Q[i]-3*Q[i+1]+Q[i+2])*t**3))
        P=np.array(o+[Q[-2]])
    T=np.gradient(P,axis=0); T/=np.linalg.norm(T,axis=1,keepdims=True)+1e-12; u=np.cross(T[0],[0,0,1.]) if abs(T[0][2])<.9 else np.cross(T[0],[0,1.,0]); u/=np.linalg.norm(u); a=2*PI*np.arange(n)/n; R=[]
    for i in range(len(P)):
        u=u-T[i]*np.dot(u,T[i]); u/=np.linalg.norm(u); w=np.cross(T[i],u); q=r[min(i,len(r)-1)] if isinstance(r,(list,tuple,np.ndarray)) else r; R.append(P[i]+q*(np.outer(np.cos(a),u)+np.outer(np.sin(a),w)))
    v,f=tubes(R); return add(mesh(v,f,merge=0),part,mat,**k)
def mir(o,part=None):
    m=o.data.copy(); m.transform(Matrix.Diagonal((1,-1,1,1))); m.flip_normals(); q=bpy.data.objects.new(o.name,m); bpy.context.collection.objects.link(q)
    for a in('part','mat','cap','smooth'): q[a]=o[a]
    if part: q['part']=part
    for s in o.modifiers:
        t=q.modifiers.new(s.name,s.type)
        for a in('width','segments','limit_method','angle_limit','levels','render_levels','operation','object','solver'):
            if hasattr(s,a):
                try: setattr(t,a,getattr(s,a))
                except Exception: pass
    OBJ.append(q); return q
def dup(o,loc=(0,0,0),rot=(0,0,0),sc=(1,1,1),part=None):
    q=o.copy(); q.data=o.data.copy(); bpy.context.collection.objects.link(q); xf(q,loc,rot,sc)
    if part: q['part']=part
    OBJ.append(q); return q
def apply(o):
    dg=bpy.context.evaluated_depsgraph_get(); me=bpy.data.meshes.new_from_object(o.evaluated_get(dg)); o.modifiers.clear(); o.data=me; return o
def boole(o,c,op='DIFFERENCE',keep=False):
    """вырез или пересечение сразу"""
    m=o.modifiers.new('c','BOOLEAN'); m.object=c; m.operation=op; m.solver='EXACT'; ms=[x.name for x in o.modifiers]; i=len(ms)-1
    while i>0 and o.modifiers[i-1].type=='BEVEL': o.modifiers.move(i,i-1); i-=1
    bev=[(x.width,x.segments,x.angle_limit) for x in o.modifiers if x.type=='BEVEL']
    for x in list(o.modifiers):
        if x.type=='BEVEL': o.modifiers.remove(x)
    bpy.context.view_layer.update(); apply(o)
    for w,s,a in bev: q=bevel(o,w,s); q.modifiers[-1].angle_limit=a
    if not keep:
        if c in OBJ: OBJ.remove(c)
        bpy.data.objects.remove(c)
    return o
NACA=lambda t,q:5*t*(.2969*np.sqrt(np.maximum(q,0))-.126*q-.3516*q*q+.2843*q**3-.1036*q**4)
class Wing:
    """крыло: X0(s), X1(s) кромки, Z(s) высота, T(s) относительная толщина, cam кривизна; s размах"""
    def __init__(s,S,cam=0,vert=False): s.S=np.array(S,float); s.cam=cam; s.vert=vert
    def at(s,y): return [np.interp(y,s.S[:,0],s.S[:,i]) for i in range(1,5)]
    def z(s,x,y,side): X0,ch,Z,T=s.at(y); q=np.clip((x-X0)/ch,0,1); return Z+(s.cam*4*q*(1-q)+side*NACA(T,q))*ch
    def P(s,x,y,z): return (x,z,y) if s.vert else (x,y,z)
    def loop(s,y,a,b,n=20,off=0,cut0=False,cut1=False):
        """сечение между долями хорды a..b, точки (x,z)"""
        X0,ch,Z,T=s.at(y); u=(1-np.cos(PI*np.arange(n+1)/n))/2; x=X0+ch*(a+(b-a)*u); U=np.stack([x,s.z(x,y,1)],1); D=np.stack([x,s.z(x,y,-1)],1); L=np.vstack([U,D[::-1]]) if a>.001 else np.vstack([U,D[::-1][:-1]]); return L
def wshell(part,mat,W,A,B,y0,y1,t=.007,n=18,step=.25,cap='skin',**k):
    """кусок крыла между A(y) и B(y) (доли хорды), полый, с закрытыми торцами"""
    m=max(1,math.ceil((y1-y0)/step)); Y=np.linspace(y0,y1,m+1); Ro=[];Ri=[]
    for i,y in enumerate(Y):
        L=W.loop(y,A(y),B(y),n); yi=y+(t if i==0 else -t if i==m else 0); I=inset(W.loop(yi,A(yi),B(yi),n),t)
        # тонкая задняя кромка: внутренняя линия не должна вывернуться
        z=(I[:,1]); half=len(I)//2; U=I[:n+1]; D=I[n+1:][::-1]; q=min(len(U),len(D)); h=U[-q:,1]-D[-q:,1]; bad=h<.002; mid=(U[-q:,1]+D[-q:,1])/2; U[-q:,1]=np.where(bad,mid+.001,U[-q:,1]); D[-q:,1]=np.where(bad,mid-.001,D[-q:,1])
        Ro.append(np.array([W.P(x,y,z) for x,z in L])); Ri.append(np.array([W.P(x,yi,z) for x,z in I]))
    o=shell(part,mat,Ro,Ri,cap,'shut',**k)
    if W.vert: o.data.flip_normals()
    return o
def finish():
    dg=bpy.context.evaluated_depsgraph_get(); out=[]
    for o in OBJ:
        me=bpy.data.meshes.new_from_object(o.evaluated_get(dg)); me.transform(o.matrix_world); b=bmesh.new(); b.from_mesh(me); bmesh.ops.triangulate(b,faces=[f for f in b.faces if len(f.verts)>4]); a=math.radians(o['smooth'])
        if o['mat']!='black' and b.calc_volume(signed=True)<-1e-12: bmesh.ops.reverse_faces(b,faces=b.faces[:])   # грани наружу
        for q in b.edges: q.smooth=not(len(q.link_faces)==2 and q.calc_face_angle(0)>=a)
        for f in b.faces: f.smooth=True
        b.to_mesh(me); b.free(); out.append((o['part'],o['mat'],o['cap'],me))
    return out
CLR=dict(paint=(.12,.14,.08),belly=(.35,.45,.52),dark=(.03,.032,.03),rubber=(.02,.02,.02),steel=(.42,.42,.41),ti=(.36,.34,.31),alu=(.55,.55,.54),primer=(.33,.36,.10),glass=(.02,.035,.03),lamp=(.7,.7,.66),red=(.35,.03,.02),white=(.7,.7,.68),cab=(.16,.30,.34),black=(.02,.02,.022),cloth=(.10,.12,.09),skin=(.55,.33,.24),leather=(.05,.035,.025),hot=(.20,.15,.11),duct=(.45,.46,.44),foam=(.55,.36,.10),brass=(.55,.38,.14),wire=(.5,.48,.42),grey=(.3,.32,.32),orange=(.6,.2,.03),yellow=(.6,.45,.05),helmet=(.62,.63,.60))
MET={'steel':.95,'ti':.85,'alu':.95,'hot':.9,'brass':.9}; RGH={'glass':.04,'steel':.32,'alu':.35,'ti':.42,'hot':.5,'lamp':.1,'helmet':.25}
def mats(objs=None):
    M={}
    for o in objs or OBJ:
        k=o['mat']
        if k not in M:
            m=bpy.data.materials.get('_'+k) or bpy.data.materials.new('_'+k); m.use_nodes=True; p=m.node_tree.nodes['Principled BSDF']; p.inputs['Base Color'].default_value=(*CLR.get(k,(.4,.1,.4)),1); p.inputs['Roughness'].default_value=RGH.get(k,.6); p.inputs['Metallic'].default_value=MET.get(k,0)
            if k=='glass': p.inputs['Transmission Weight'].default_value=.85
            M[k]=m
        o.data.materials.clear(); o.data.materials.append(M[k])
        for f in o.data.polygons: f.use_smooth=True
def shot(path,az=35,el=14,d=13,tgt=(6.8,0,.3),res=(1400,760),lens=60,spp=32,sun=(48,-55),ortho=None,show=None,th=4):
    s=bpy.context.scene; s.render.engine='CYCLES'; s.cycles.samples=spp; s.cycles.use_denoising=True; s.cycles.device='CPU'; s.render.resolution_x,s.render.resolution_y=res; s.render.threads_mode='FIXED'; s.render.threads=th; w=bpy.data.worlds.get('W') or bpy.data.worlds.new('W'); s.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(.55,.62,.70,1); w.node_tree.nodes['Background'].inputs[1].default_value=.75
    for o in list(bpy.data.objects):
        if o.name.startswith('__'): bpy.data.objects.remove(o)
    for o in OBJ: o.hide_render=bool(show and not show(o))
    l=bpy.data.lights.new('__s','SUN'); l.energy=3.4; l.angle=.05; lo=bpy.data.objects.new('__s',l); s.collection.objects.link(lo); lo.rotation_euler=(math.radians(sun[0]),0,math.radians(sun[1])); c=bpy.data.cameras.new('__c'); c.lens=lens; c.clip_start=.01; co=bpy.data.objects.new('__c',c); s.collection.objects.link(co); s.camera=co; T=Vector(tgt); a,e=math.radians(az),math.radians(el)
    if ortho: c.type='ORTHO'; c.ortho_scale=ortho
    co.location=T+Vector((-d*math.cos(e)*math.cos(a),d*math.cos(e)*math.sin(a),d*math.sin(e))); co.rotation_euler=(T-co.location).to_track_quat('-Z','Y').to_euler(); s.view_settings.view_transform='AgX'; s.render.filepath=path.replace('.png','.raw.png'); bpy.ops.render.render(write_still=True)

def torus(part,mat,R,cap='skin',**k):
    """кольца замкнуты по кругу: губа воздухозаборника"""
    n=len(R[0]); m=len(R); v=np.concatenate(R); f=[(i*n+j,i*n+(j+1)%n,((i+1)%m)*n+(j+1)%n,((i+1)%m)*n+j) for i in range(m) for j in range(n)]; return add(mesh(v,f,merge=0),part,mat,cap=cap,**k)
def prism(pts,y1=-2,y2=2,plane='xz'): o=extr('_','steel',pts,y1,y2,plane); return o

from mathutils.geometry import tessellate_polygon
def plate(part,mat,loops,t,P,cap='frame',**k):
    """плоская деталь с отверстиями. loops: внешняя линия и дырки (a,b); P(a,b,c) ставит в пространство, c от 0 до t"""
    L=[[tuple(q) for q in l] for l in loops]; T=tessellate_polygon([[Vector((a,b,0)) for a,b in l] for l in L]); F=[q for l in L for q in l]; n=len(F); v=[P(a,b,0) for a,b in F]+[P(a,b,t) for a,b in F]; f=[tuple(q) for q in T]+[tuple(n+i for i in q[::-1]) for q in T]; o=0
    for l in L:
        m=len(l); f+=[(o+i,o+(i+1)%m,n+o+(i+1)%m,n+o+i) for i in range(m)]; o+=m
    return add(mesh(v,f,merge=0),part,mat,cap=cap,**k)
def circ(a,b,r,n=18,rb=None): rb=rb or r; return [(a+r*math.cos(2*PI*i/n),b+rb*math.sin(2*PI*i/n)) for i in range(n)]

# Инструменты Blender. Оси: x назад от носа, y влево (+ левый борт), z вверх, метры.
import bpy, bmesh, math, numpy as np
from mathutils import Vector, Matrix, Euler
PI=math.pi
def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True)
OBJ=[]
def add(me,part,mat,smooth=35,bev=0,seg=2,sub=0,wn=True,name=None):
    """part: узел для нажатия, mat: краска/металл/резина..."""
    o=bpy.data.objects.new(name or part,me); bpy.context.collection.objects.link(o); o['part']=part; o['mat']=mat
    if sub: m=o.modifiers.new('s','SUBSURF'); m.levels=m.render_levels=sub
    if bev: m=o.modifiers.new('b','BEVEL'); m.width=bev; m.segments=seg; m.limit_method='ANGLE'; m.angle_limit=math.radians(28); m.harden_normals=False
    o['smooth']=smooth; OBJ.append(o); return o
def mesh(v,f,name='m'):
    me=bpy.data.meshes.new(name); me.from_pydata([tuple(map(float,p)) for p in v],[],[tuple(q) for q in f]); me.validate(); 
    b=bmesh.new(); b.from_mesh(me); bmesh.ops.remove_doubles(b,verts=b.verts,dist=1e-5); bmesh.ops.recalc_face_normals(b,faces=b.faces); b.to_mesh(me); b.free(); return me
def xf(o,loc=(0,0,0),rot=(0,0,0),sc=(1,1,1)):
    o.data.transform(Matrix.Translation(loc)@Euler(rot,'XYZ').to_matrix().to_4x4()@Matrix.Diagonal((*sc,1))); return o
def box(part,mat,c,s,rot=(0,0,0),bev=.006,**k):
    x,y,z=[q/2 for q in s]; v=[(a*x,b*y,d*z) for a in(-1,1) for b in(-1,1) for d in(-1,1)]
    f=[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)]; return xf(add(mesh(v,f),part,mat,bev=bev,**k),c,rot)
def cyl(part,mat,c,r,h,axis='z',n=32,r2=None,bev=.004,cap=True,rot=None,**k):
    r2=r if r2 is None else r2; v=[];f=[]
    for i in range(n): a=2*PI*i/n; v+=[(r*math.cos(a),r*math.sin(a),-h/2),(r2*math.cos(a),r2*math.sin(a),h/2)]
    f=[(2*i,2*((i+1)%n),2*((i+1)%n)+1,2*i+1) for i in range(n)]
    if cap: f+=[tuple(2*i for i in range(n))[::-1],tuple(2*i+1 for i in range(n))]
    R={'z':(0,0,0),'x':(0,PI/2,0),'y':(PI/2,0,0)}[axis] if rot is None else rot; return xf(add(mesh(v,f),part,mat,bev=bev,**k),c,R)
def lathe(part,mat,prof,c=(0,0,0),axis='x',n=40,bev=0,arc=2*PI,**k):
    """prof: [(вдоль оси, радиус)]"""
    v=[];f=[];m=len(prof); full=abs(arc-2*PI)<1e-6; N=n if full else n+1
    for i in range(N):
        a=arc*i/n
        for x,r in prof: v.append((x,r*math.cos(a),r*math.sin(a)))
    for i in range(n):
        j=(i+1)%N
        for q in range(m-1): f.append((i*m+q,j*m+q,j*m+q+1,i*m+q+1))
    R={'x':(0,0,0),'y':(0,0,PI/2),'z':(0,-PI/2,0)}[axis]; return xf(add(mesh(v,f),part,mat,bev=bev,**k),c,R)
def ring(n,ry,zt,zb,p=2.2,y0=0,pb=None):
    """суперэллипс: zt верх, zb низ, p степень"""
    zc=(zt+zb)/2; h=(zt-zb)/2; o=[]
    for i in range(n):
        a=2*PI*i/n; ca,sa=math.cos(a),math.sin(a); q=p if sa>=0 or pb is None else pb
        o.append((y0+ry*math.copysign(abs(ca)**(2/q),ca),zc+h*math.copysign(abs(sa)**(2/q),sa)))
    return o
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
def loft(part,mat,S,n=48,step=.16,y0=0,caps=(1,1),**k):
    """S: [(x, полуширина, верх, низ, степень[, y0, степень низа])]"""
    S=[(list(s)+[2.2]*(5-len(s)))+([y0] if len(s)<6 else [])+([None] if len(s)<7 else []) for s in S]; X=[s[0] for s in S]
    xs=sorted(set([x for x in X]+[a+(b-a)*i/max(1,math.ceil((b-a)/step)) for a,b in zip(X,X[1:]) for i in range(1,max(1,math.ceil((b-a)/step)))]))
    C=[pchip(X,[s[i] for s in S],xs) for i in range(1,6)]; pb=pchip(X,[s[6] if s[6] is not None else s[4] for s in S],xs); v=[];f=[]
    for i,x in enumerate(xs): v+=[(x,y,z) for y,z in ring(n,C[0][i],C[1][i],C[2][i],C[3][i],C[4][i],pb[i])]
    for i in range(len(xs)-1):
        for j in range(n): f.append((i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j))
    if caps[0]: f.append(tuple(range(n)))
    if caps[1]: f.append(tuple(range((len(xs)-1)*n,len(xs)*n)))
    return add(mesh(v,f),part,mat,**k)
def extr(part,mat,pts,y1,y2,plane='xz',**k):
    """профиль [(a,b)] вытянут между y1 и y2"""
    n=len(pts); P={'xz':lambda a,b,c:(a,c,b),'xy':lambda a,b,c:(a,b,c),'yz':lambda a,b,c:(c,a,b)}[plane]
    v=[P(a,b,y1) for a,b in pts]+[P(a,b,y2) for a,b in pts]; f=[tuple(range(n)),tuple(range(n,2*n))[::-1]]+[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)]
    return add(mesh(v,f),part,mat,**k)
NACA=lambda t,q:5*t*(.2969*math.sqrt(t and max(q,0))-.126*q-.3516*q*q+.2843*q**3-.1036*q**4)
def foil(tc,n=18,cam=.0):
    u=[(1-math.cos(PI*i/n))/2 for i in range(n+1)]; g=lambda q:5*tc*(.2969*math.sqrt(q)-.126*q-.3516*q*q+.2843*q**3-.1015*q**4)
    return [(q,g(q)+cam*4*q*(1-q)) for q in u[::-1]]+[(q,-g(q)+cam*4*q*(1-q)) for q in u[1:-1]]
def wing(part,mat,S,n=18,vert=False,step=.25,cam=0,tip=True,**k):
    """S: [(размах, x носка, хорда, z, относит. толщина)]"""
    F0=[];xs=[s[0] for s in S]; q=[]
    for a,b in zip(S,S[1:]):
        m=max(1,math.ceil(abs(b[0]-a[0])/step)); q+=[tuple(a[i]+(b[i]-a[i])*t/m for i in range(5)) for t in range(m)]
    q.append(tuple(S[-1][:5])); v=[]
    for s,x,ch,z,t in q:
        for u,w in foil(t,n,cam): p=(x+u*ch,s,z+w*ch); v.append((p[0],p[2],p[1]) if vert else p)
    N=2*n; f=[(i*N+j,i*N+(j+1)%N,(i+1)*N+(j+1)%N,(i+1)*N+j) for i in range(len(q)-1) for j in range(N)]
    f+=[tuple(range(N))]+([tuple(range((len(q)-1)*N,len(q)*N))] if tip else []); return add(mesh(v,f),part,mat,**k)
def tube(part,mat,pts,r,n=12,**k):
    v=[];f=[];P=[Vector(p) for p in pts]; up=Vector((0,0,1))
    for i,p in enumerate(P):
        t=(P[min(i+1,len(P)-1)]-P[max(i-1,0)]).normalized(); u=t.cross(up if abs(t.z)<.95 else Vector((0,1,0))).normalized(); w=u.cross(t); q=r[i] if isinstance(r,(list,tuple)) else r
        v+=[tuple(p+u*q*math.cos(2*PI*j/n)+w*q*math.sin(2*PI*j/n)) for j in range(n)]
    f=[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for i in range(len(P)-1) for j in range(n)]+[tuple(range(n)),tuple(range((len(P)-1)*n,len(P)*n))]
    return add(mesh(v,f),part,mat,**k)
def mir(o,part=None):
    """копия на другой борт"""
    m=o.data.copy(); m.transform(Matrix.Diagonal((1,-1,1,1))); m.flip_normals(); q=bpy.data.objects.new(o.name,m); bpy.context.collection.objects.link(q)
    for a in ('part','mat','smooth'): q[a]=o[a]
    if part: q['part']=part
    for s in o.modifiers:
        t=q.modifiers.new(s.name,s.type)
        for a in ('width','segments','limit_method','angle_limit','levels','render_levels','operation','object','solver'):
            if hasattr(s,a):
                try: setattr(t,a,getattr(s,a))
                except Exception: pass
    OBJ.append(q); return q
def dup(o,loc=(0,0,0),rot=(0,0,0),sc=(1,1,1),part=None):
    q=o.copy(); q.data=o.data.copy(); bpy.context.collection.objects.link(q); xf(q,loc,rot,sc); 
    if part: q['part']=part
    OBJ.append(q); return q
def cut(o,cutter,op='DIFFERENCE'):
    """вырез: резец прячем"""
    m=o.modifiers.new('c','BOOLEAN'); m.object=cutter; m.operation=op; m.solver='EXACT'
    if cutter in OBJ: OBJ.remove(cutter)
    cutter.hide_render=True; cutter.hide_viewport=False; cutter['cut']=1
    # вырез раньше фаски
    ms=[x.name for x in o.modifiers]; i=ms.index(m.name)
    while i>0 and o.modifiers[i-1].type=='BEVEL': o.modifiers.move(i,i-1); i-=1
    return o
def bake_mods():
    """применить модификаторы, сгладить, разметить жёсткие рёбра"""
    dg=bpy.context.evaluated_depsgraph_get(); out=[]
    for o in OBJ:
        e=o.evaluated_get(dg); me=bpy.data.meshes.new_from_object(e); me.transform(o.matrix_world); b=bmesh.new(); b.from_mesh(me); bmesh.ops.triangulate(b,faces=[f for f in b.faces if len(f.verts)>4]); a=math.radians(o['smooth'])
        for q in b.edges:
            if len(q.link_faces)==2: q.smooth=q.calc_face_angle(0)<a
            else: q.smooth=True
        for f in b.faces: f.smooth=True
        b.to_mesh(me); b.free(); out.append((o['part'],o['mat'],me))
    return out
def cam_shot(path,az=35,el=14,dist=None,tgt=(3.4,0,.9),res=(1100,640),lens=60,spp=48,sun=(50,-60)):
    s=bpy.context.scene; s.render.engine='CYCLES'; s.cycles.samples=spp; s.cycles.use_denoising=True; s.cycles.device='CPU'; s.render.resolution_x,s.render.resolution_y=res; s.render.threads_mode='FIXED'; s.render.threads=3
    w=bpy.data.worlds.get('W') or bpy.data.worlds.new('W'); s.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(.55,.63,.72,1); w.node_tree.nodes['Background'].inputs[1].default_value=.7
    for o in list(bpy.data.objects):
        if o.name.startswith('__'): bpy.data.objects.remove(o)
    l=bpy.data.lights.new('__s','SUN'); l.energy=3.6; l.angle=.03; lo=bpy.data.objects.new('__s',l); s.collection.objects.link(lo); lo.rotation_euler=(math.radians(sun[0]),0,math.radians(sun[1]))
    c=bpy.data.cameras.new('__c'); c.lens=lens; co=bpy.data.objects.new('__c',c); s.collection.objects.link(co); s.camera=co; T=Vector(tgt); a,e=math.radians(az),math.radians(el); d=dist or 13
    co.location=T+Vector((-d*math.cos(e)*math.cos(a),d*math.cos(e)*math.sin(a),d*math.sin(e))); co.rotation_euler=(T-co.location).to_track_quat('-Z','Y').to_euler()
    s.render.film_transparent=False; s.view_settings.view_transform='AgX'; s.render.filepath=path; bpy.ops.render.render(write_still=True)
CLR=dict(paint=(.115,.135,.075),dark=(.03,.032,.03),rubber=(.022,.022,.023),steel=(.20,.20,.20),glass=(.02,.035,.03),lamp=(.7,.7,.66),wood=(.25,.16,.08),canvas=(.12,.12,.07),red=(.35,.03,.02))
def quick_mats():
    M={}
    for o in OBJ:
        k=o['mat']
        if k not in M:
            m=bpy.data.materials.new(k); m.use_nodes=True; p=m.node_tree.nodes['Principled BSDF']; p.inputs['Base Color'].default_value=(*CLR.get(k,(.3,.3,.3)),1); p.inputs['Roughness'].default_value={'glass':.05,'steel':.35,'lamp':.15}.get(k,.62); p.inputs['Metallic'].default_value={'steel':.9}.get(k,0); M[k]=m
        o.data.materials.clear(); o.data.materials.append(M[k])
        for f in o.data.polygons: f.use_smooth=True
def floor(z=0):
    me=mesh([(-30,-30,z),(40,-30,z),(40,30,z),(-30,30,z)],[(0,1,2,3)]); o=bpy.data.objects.new('floor',me); bpy.context.collection.objects.link(o); m=bpy.data.materials.new('fl'); m.use_nodes=True; m.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=(.24,.23,.21,1); m.node_tree.nodes['Principled BSDF'].inputs['Roughness'].default_value=.95; me.materials.append(m)

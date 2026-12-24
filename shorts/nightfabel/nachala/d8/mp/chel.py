# Люди на основе MPFB (MakeHuman для Blender) с нашим мультяшным светом.
# Запуск: CH=max blender -b --python-exit-code 1 --python chel.py
import bpy, os, sys, gzip, json, math, random
from math import *
from mathutils import Vector as V, Matrix, Euler, Quaternion
import numpy as np
MP='/root/.config/blender/4.3/extensions/user_default/mpfb'
bpy.ops.wm.read_factory_settings(use_empty=True)
try:bpy.ops.preferences.addon_enable(module='bl_ext.user_default.mpfb')
except Exception as e:print('enable',e)
from bl_ext.user_default.mpfb.services.humanservice import HumanService
from bl_ext.user_default.mpfb.services.targetservice import TargetService
scene=bpy.context.scene
OUT=os.getenv('OUT',os.getcwd())
TG={}
for r,ds,fs in os.walk(MP+'/data/targets'):
    for f in fs:
        if f.endswith('.target.gz'):TG.setdefault(f[:-10],os.path.join(r,f))
def rgb(h):
    if not isinstance(h,str):return h
    return tuple((int(h[i:i+2],16)/255)**2.2 for i in (0,2,4))+(1,)
def both(name,w):  # для парных целей l-/r-
    return {('l-'+name):w,('r-'+name):w}
# ——— персонажи ———
CAST=dict(
 max=dict(age=29,macro=dict(gender=1.0,muscle=.6,weight=.38,height=.7,proportions=.75),
   tg={'head-oval':.55,'head-scale-vert-incr':.3,'head-square':.15,'chin-prominent-incr':.45,'chin-height-incr':.25,'chin-width-decr':.15,
       'chin-bones-incr':.35,**both('cheek-bones-incr',.6),**both('cheek-volume-decr',.45),'nose-scale-vert-incr':.25,'nose-point-width-decr':.3,
       'nose-hump-incr':.15,**both('eye-eyefold-down',.25),'eyebrows-trans-down':.35,**both('eye-height2-decr',.15),'mouth-upperlip-volume-decr':.25,
       'neck-scale-horiz-decr':.1,'forehead-scale-vert-decr':.1,**both('eye-scale-incr',.22),'nose-scale-horiz-decr':.12,'mouth-lowerlip-volume-decr':.15},
   skin='e3a98a',lip='b7776a',iris='6f8fa3',hair='2e2420',brow='2a201c'),
 shef=dict(age=61,macro=dict(gender=1.0,muscle=.35,weight=.85,height=.5,proportions=.35),
   tg={'head-round':.45,'head-fat-incr':.55,'neck-double-incr':.7,**both('cheek-volume-incr',.5),'chin-width-incr':.3,**both('eye-bag-incr',.55),
       'nose-volume-incr':.45,'nose-width3-incr':.3,'mouth-angles-down':.3,'eyebrows-trans-down':.15,**both('eye-eyefold-down',.35)},
   skin='dfa186',lip='b06c5e',iris='5b6670',hair='3a3234',brow='4a3f3c'),
)
def age_val(y):
    if y<=11:return (y-1)/10*.1875
    if y<=25:return .1875+(y-11)/14*.3125
    return .5+(y-25)/65*.5
CH=os.getenv('CH','max');C=CAST[CH]
md=TargetService.get_default_macro_info_dict();md.update(C['macro']);md['age']=age_val(C['age'])
md['race']=dict(asian=0.0,caucasian=1.0,african=0.0)
bm=HumanService.create_human(mask_helpers=True,detailed_helpers=True,extra_vertex_groups=True,feet_on_ground=True,scale=0.1,macro_detail_dict=md)
for n,w in C['tg'].items():
    if n in TG:TargetService.load_target(bm,TG[n],weight=w,name=n)
    else:print('нет цели',n)
rig=HumanService.add_builtin_rig(bm,'default');print('РИГ',tuple(round(x,3) for x in rig.matrix_world.to_euler()),tuple(round(x,3) for x in rig.scale))
bpy.context.view_layer.update()
# ——— поза: руки вдоль тела ———
WAX=dict(X=V((1,0,0)),Y=V((0,1,0)),Z=V((0,0,1)))
def turn(bn,axis,ang):
    pb=rig.pose.bones[bn];h=pb.head.copy()
    ax=(rig.matrix_world.to_3x3().inverted()@WAX[axis]).normalized()
    R=Matrix.Translation(h)@Matrix.Rotation(ang,4,ax)@Matrix.Translation(-h)
    pb.matrix=R@pb.matrix;bpy.context.view_layer.update()
bpy.context.view_layer.objects.active=rig;bpy.ops.object.mode_set(mode='POSE')
def aim(bn,d):
    pb=rig.pose.bones[bn];h=pb.head.copy();cur=(pb.tail-pb.head).normalized()
    q=cur.rotation_difference(V(d).normalized())
    R=Matrix.Translation(h)@q.to_matrix().to_4x4()@Matrix.Translation(-h)
    pb.matrix=R@pb.matrix;bpy.context.view_layer.update()
for s,side in ((1,'L'),(-1,'R')):
    aim('upperarm01.'+side,(s*.17,.03,-1))
    aim('lowerarm01.'+side,(s*.1,-.22,-1))
turn('head','Z',radians(float(os.getenv('YAW','0'))))
turn('head','X',radians(float(os.getenv('NOD','0'))))
bpy.ops.object.mode_set(mode='OBJECT')
# ——— эмоции: мышцы лица MPFB ———
EMO=dict(
 calm={},
 smile={'mouth-corner-puller':.75,'mouth-upward-retraction':.25,**{k:.2 for k in ('eye-left-slit','eye-right-slit')}},
 angry={'eyebrows-left-down':.8,'eyebrows-right-down':.8,'mouth-compression':.5,'eye-left-slit':.35,'eye-right-slit':.35,'mouth-depression':.25},
 worry={'eyebrows-left-inner-up':.8,'eyebrows-right-inner-up':.8,'mouth-depression':.35,'eye-left-opened-up':.2,'eye-right-opened-up':.2},
 shock={'eyebrows-left-up':.9,'eyebrows-right-up':.9,'eye-left-opened-up':.6,'eye-right-opened-up':.6,'mouth-open':.45},
 smirk={'mouth-corner-puller':.0,'eye-left-slit':.25,'eye-right-slit':.25,'eyebrows-left-extern-up':.4},
 talk={'mouth-open':.25,'mouth-parling':.3},
)
EX=MP+'/data/targets/expression/units/caucasian/'
def emo(name):
    for n,w in EMO[name].items():
        TargetService.load_target(bm,EX+n+'.target.gz',weight=w,name='ex.'+n)
emo(os.getenv('EMO','calm'))
bpy.context.view_layer.update()
# ——— положения вершин в позе (с целями и скелетом), включая служебную геометрию ———
mask=bm.modifiers.get('Hide helpers')
def coords(with_helpers=True):
    if mask:mask.show_viewport=not with_helpers
    dg=bpy.context.evaluated_depsgraph_get();ev=bm.evaluated_get(dg);me=ev.to_mesh()
    co=np.array([(bm.matrix_world@v.co)[:] for v in me.vertices]);nr=np.array([v.normal[:] for v in me.vertices])
    ev.to_mesh_clear()
    if mask:mask.show_viewport=True
    return co,nr
CO,NR=coords(True)
GI={g.name:g.index for g in bm.vertex_groups}
def group(name):
    gi=GI[name];return np.array([v.index for v in bm.data.vertices if any(g.group==gi and g.weight>.5 for g in v.groups)])
EYE={}
for s,side in ((1,'l'),(-1,'r')):
    idx=group('helper-%s-eye'%side);p=CO[idx];c=p.mean(0);r=np.linalg.norm(p-c,axis=1).mean()
    EYE[side]=(V(c),r)
print('глаза',{k:(tuple(round(x,3) for x in v[0]),round(v[1],4)) for k,v in EYE.items()})
BODY=group('body')
def jc(name):return V(CO[group(name)].mean(0))
J={n:jc('joint-'+n) for n in ('head','neck','l-shoulder','r-shoulder','l-hand','r-hand','pelvis','l-elbow','r-elbow') if 'joint-'+n in GI}
print('суставы',{k:tuple(round(x,3) for x in v) for k,v in J.items()})
def faces_of(layer):
    d=json.load(gzip.open(MP+'/data/uv_layers/%s.json.gz'%layer));return set(int(k) for k in d.keys())
LIPS=faces_of('lips_solid');SCALP=faces_of('scalp_solid');LIDS=faces_of('eyelids_solid')
def fverts(fs):
    s=set()
    for f in fs:
        if f<len(bm.data.polygons):s.update(bm.data.polygons[f].vertices)
    return np.array(sorted(s))
# ——— цвет кожи по вершинам: губы, щёки, щетина ———
G=lambda d,w:np.exp(-(d/w)**2)
sk=np.array(rgb(C['skin'])[:3]);col=np.tile(sk,(len(CO),1))
ec=(EYE['l'][0]+EYE['r'][0])/2
lv=fverts(LIPS);mc=V(CO[lv].mean(0)) if len(lv) else ec-V((0,0,.07))
for s in ('l','r'):
    ch=EYE[s][0]+V((0,-.004,-.035));d=np.linalg.norm(CO-np.array(ch),axis=1)
    col=col*(1-.22*G(d,.022)[:,None])+np.array(rgb('d98270')[:3])*(.22*G(d,.022)[:,None])
def uvmask(name):
    img=bpy.data.images.load(MP+'/data/textures/mpfb_%s.jpg'%name);W,H=img.size
    im=np.array(img.pixels[:]).reshape(H,W,4)[::-1,:,0]
    uv=bm.data.uv_layers.active.data;acc=np.zeros(len(CO));cnt=np.zeros(len(CO))
    for poly in bm.data.polygons:
        for li,vi in zip(poly.loop_indices,poly.vertices):
            u,v=uv[li].uv;x=min(W-1,max(0,int(u*W)));y=min(H-1,max(0,int((1-v)*H)));acc[vi]+=im[y,x];cnt[vi]+=1
    return acc/np.maximum(cnt,1)
LIPW=np.clip(uvmask('lips')*1.6,0,1)
print('губы: вершин',int((LIPW>.3).sum()))
lc=np.array(rgb(C['lip'])[:3])
col=col*(1-LIPW[:,None])+lc*LIPW[:,None]
if CH=='max':  # лёгкая щетина: подбородок, скулы снизу, над губой
    rel=CO-np.array(mc);z=rel[:,2];front=CO[:,1]<np.array(mc)[1]+.03
    stub=((z<.012)&(z>-.06)&(np.abs(rel[:,0])<.06)&front)
    k=np.where(stub,.1*np.clip((.012-z)/.02,0,1),0)*(1-LIPW)
    col=col*(1-k[:,None])+np.array(rgb('6c5a58')[:3])*k[:,None]
at=bm.data.color_attributes.new('skincol','FLOAT_COLOR','POINT')
for i,c in enumerate(col):at.data[i].color=(*c,1)
SRC=os.path.dirname(os.path.abspath(sys.argv[sys.argv.index('--python')+1])) if '--python' in sys.argv else os.getcwd()
exec(open(os.path.join(SRC,'toonlib.py')).read())
skinM=toon('Кожа',attr='skincol',shade=(.74,.6,.62),lite=(1.05,1.0,.95),rim=.4,soft=.05,mid=.45)
bm.data.materials.clear();bm.data.materials.append(skinM)
for p in bm.data.polygons:p.material_index=0
bpy.ops.object.select_all(action='DESELECT')
bm.select_set(True);bpy.context.view_layer.objects.active=bm;bpy.ops.object.shade_smooth()
sd=bm.modifiers.new('Гладко','SUBSURF');sd.levels=1;sd.render_levels=1
outline(bm,.0013)
# ——— глаза: свои шары на костях глаз ———
def parent_bone(o,bone):
    mw=o.matrix_world.copy();o.parent=rig;o.parent_type='BONE';o.parent_bone=bone
    bpy.context.view_layer.update();o.matrix_world=mw
def eye_mat(iris):
    m=bpy.data.materials.new('Глаз');m.use_nodes=True;nt=m.node_tree;N=nt.nodes;L=nt.links;N.clear()
    out=N.new('ShaderNodeOutputMaterial');em=N.new('ShaderNodeEmission');L.new(em.outputs[0],out.inputs[0])
    tc=N.new('ShaderNodeTexCoord');nm=N.new('ShaderNodeVectorMath');nm.operation='NORMALIZE';L.new(tc.outputs['Object'],nm.inputs[0])
    d=N.new('ShaderNodeVectorMath');d.operation='DOT_PRODUCT';L.new(nm.outputs[0],d.inputs[0]);d.inputs[1].default_value=(0,-1,0)
    rr=N.new('ShaderNodeValToRGB');cr=rr.color_ramp;cr.interpolation='CONSTANT'
    ir=rgb(iris)
    stops=[(0,'e9e1d6'),(.86,'2a2228'),(.875,iris),(.94,'1a1418'),(.965,'0f0b0d')]
    cr.elements[0].position=0;cr.elements[0].color=rgb(stops[0][1]);cr.elements[1].position=stops[1][0];cr.elements[1].color=rgb(stops[1][1])
    for p,c in stops[2:]:
        e=cr.elements.new(p);e.color=rgb(c)
    L.new(d.outputs['Value'],rr.inputs[0])
    # блик
    d2=N.new('ShaderNodeVectorMath');d2.operation='DOT_PRODUCT';L.new(nm.outputs[0],d2.inputs[0]);d2.inputs[1].default_value=V((-.28,-1,.32)).normalized()
    r2=N.new('ShaderNodeValToRGB');r2.color_ramp.interpolation='CONSTANT';r2.color_ramp.elements[0].color=(0,0,0,1);r2.color_ramp.elements[1].position=.992;r2.color_ramp.elements[1].color=(1.4,1.4,1.4,1)
    L.new(d2.outputs['Value'],r2.inputs[0])
    ad=N.new('ShaderNodeMix');ad.data_type='RGBA';ad.blend_type='ADD';ad.inputs[0].default_value=1;L.new(rr.outputs[0],ad.inputs[6]);L.new(r2.outputs[0],ad.inputs[7]);L.new(ad.outputs[2],em.inputs[0])
    return m
EM=eye_mat(C['iris'])
for side,bn in (('l','eye.L'),('r','eye.R')):
    c,r=EYE[side]
    bpy.ops.mesh.primitive_uv_sphere_add(segments=40,ring_count=24,radius=r*.98,location=c)
    o=bpy.context.object;o.name='Глаз.'+side;o.data.materials.append(EM);bpy.ops.object.shade_smooth()
    parent_bone(o,bn)
# ресницы и зубы — служебная геометрия MPFB под маской
def helper_obj(name,groups,mat):
    o=bm.copy();o.data=bm.data;o.name=name;scene.collection.objects.link(o)
    for md in list(o.modifiers):
        if md.type in ('MASK','SOLIDIFY','SUBSURF'):o.modifiers.remove(md)
    o.data=bm.data.copy();o.data.materials.clear();o.data.materials.append(mat)
    vg=o.vertex_groups.new(name='_'+name)
    ids=np.concatenate([group(g) for g in groups]).tolist();vg.add(ids,1.0,'REPLACE')
    mk=o.modifiers.new('Только','MASK');mk.vertex_group='_'+name
    for p in o.data.polygons:p.material_index=0
    return o
LASH=toon('Ресницы',color='1c1416',rim=0,shade=(1,1,1),lite=(1,1,1))
helper_obj('Ресницы',[g for g in ('helper-l-eyelashes-'+os.getenv('LASH','2'),'helper-r-eyelashes-'+os.getenv('LASH','2'))],LASH)
TEETH=toon('Зубы',color='efe6da',rim=0,shade=(.78,.74,.76),lite=(1,1,1))
helper_obj('Зубы',['helper-upper-teeth','helper-lower-teeth'],TEETH)
# ——— волосы: оболочка над зоной скальпа, толщина по месту ———
from mathutils.bvhtree import BVHTree
dg=bpy.context.evaluated_depsgraph_get()
evb=bm.evaluated_get(dg);meb=evb.to_mesh()
BV=BVHTree.FromPolygons([(bm.matrix_world@v.co) for v in meb.vertices],[tuple(p.vertices) for p in meb.polygons])
evb.to_mesh_clear()
def onskin(x,z,y0=-1.0,off=.0012):
    h=BV.ray_cast(V((x,y0,z)),V((0,1,0)),3)
    if h[0] is None:return None
    return h[0]+h[1]*off
HC=V(CO[group('joint-head')].mean(0)) if 'joint-head' in GI else ec+V((0,.02,.03))
top_z=CO[BODY][:,2].max()
HAIR=dict(max=dict(th=.012,front=.012,crown=.016,bald=0,quiff=.014,fh=.034),shef=dict(th=.006,front=.0,crown=.004,bald=1,quiff=0)).get(CH)
hairM=toon('Волосы',color=C['hair'],shade=(.62,.6,.7),lite=(1.25,1.18,1.1),rim=.55)
if HAIR:
    bz=(EYE['l'][0].z)+1.75*EYE['l'][1]
    HLA=[0,.45,.8,1.05,1.35,1.7,2.2,3.15]
    HLZ=[bz+HAIR.get('fh',.056),bz+HAIR.get('fh',.056)+.004,bz+HAIR.get('fh',.056)+.01,bz+.03,ec.z+.004,ec.z+.028,ec.z-.035,ec.z-.075]
    fs=[f for f in SCALP if f<len(bm.data.polygons)]
    vs=sorted(set(v for f in fs for v in bm.data.polygons[f].vertices))
    remap={v:i for i,v in enumerate(vs)}
    P=CO[vs];Nn=NR[vs];out=[];KEEP=[]
    for p,n in zip(P,Nn):
        p=V(p);n=V(n).normalized();rel=p-HC
        up=max(0,min(1,(p.z-(ec.z+.01))/(top_z-ec.z-.01)))
        frontk=max(0,min(1,(-(p.y-HC.y))/.09))*up
        t=HAIR['th']*(.35+.65*up)+HAIR['front']*frontk*.5+HAIR['quiff']*frontk*max(0,up-.55)*2
        az=atan2(p.x-HC.x,-(p.y-HC.y));hz=np.interp(abs(az),HLA,HLZ)
        keep=p.z>hz-.02
        e=max(0,min(1,(p.z-hz)/.014));e=e*e*(3-2*e)
        t=t*(.3+.7*e) if p.z>hz else -.003
        if HAIR['bald']:
            # шеф: макушка и лоб голые, волосы по бокам и сзади
            side=abs(rel.x)/.085;back=max(0,(p.y-HC.y)/.08)
            keep=keep and ((up<.42) or back>.62 or (side>.95 and up<.7))
        KEEP.append(keep)
        out.append(p+n*t)
    faces=[tuple(remap[v] for v in bm.data.polygons[f].vertices) for f in fs]
    faces=[f for f in faces if any(KEEP[i] for i in f)]
    me=bpy.data.meshes.new('Волосы');me.from_pydata([q[:] for q in out],[],faces);me.update()
    ho=bpy.data.objects.new('Волосы',me);scene.collection.objects.link(ho);me.materials.append(hairM)
    for p in me.polygons:p.use_smooth=True
    sd2=ho.modifiers.new('Гладко','SUBSURF');sd2.levels=1;sd2.render_levels=2
    outline(ho,.0014)
    parent_bone(ho,'head')
# ——— брови ———
browM=toon('Брови',color=C['brow'],rim=0,shade=(.8,.8,.85),lite=(1,1,1))
for side,s in (('l',1),('r',-1)):
    c,r=EYE[side]
    pts=[]
    for u,dz in ((-0.55,1.45),(0.15,1.75),(0.85,1.75),(1.45,1.38)):
        x=c.x+s*u*r*1.0;z=c.z+dz*r*(1.0 if CH=='max' else 1.05)
        q=onskin(x,z,off=.0009)
        if q:pts.append(q)
    if len(pts)<3:continue
    cu=bpy.data.curves.new('Бровь','CURVE');cu.dimensions='3D';cu.bevel_depth=r*.2;cu.bevel_resolution=2;cu.use_fill_caps=True
    sp=cu.splines.new('BEZIER');sp.bezier_points.add(len(pts)-1)
    for i,(bp,p) in enumerate(zip(sp.bezier_points,pts)):
        bp.co=p;bp.handle_left_type=bp.handle_right_type='AUTO';bp.radius=[1.0,1.25,1.05,.55][i]
    ob=bpy.data.objects.new('Бровь.'+side,cu);scene.collection.objects.link(ob);cu.materials.append(browM)
    parent_bone(ob,'head')
# ——— одежда: пиджак с лацканами, рубашка, воротник, галстук — края режем плоскостями ———
import bmesh as BM
neck_z=J['neck'].z if 'neck' in J else ec.z-.12
sh_z=(J['l-shoulder'].z+J['r-shoulder'].z)/2 if 'l-shoulder' in J else neck_z-.06
SUIT=dict(max=('1d2129','e9ebee','1b2230','262b35'),shef=('25324a','e8eaec','6e2a33','2c3a55')).get(CH)
jackM=toon('Пиджак',color=SUIT[0],shade=(.62,.62,.74),lite=(1.12,1.1,1.06),rim=.5)
lapM=toon('Лацкан',color=SUIT[3],shade=(.6,.6,.72),lite=(1.2,1.18,1.12),rim=.55)
shirtM=toon('Рубашка',color=SUIT[1],shade=(.72,.74,.84),lite=(1.02,1.02,1.0),rim=.25)
tieM=toon('Галстук',color=SUIT[2],shade=(.58,.55,.62),lite=(1.14,1.08,1.02),rim=.35)
bset=set(BODY.tolist())
BODYF=[p for p in bm.data.polygons if all(v in bset for v in p.vertices)]
hl=J.get('l-hand',V((.3,0,.8)));hr=J.get('r-hand',V((-.3,0,.8)))
vb=neck_z-(.2 if CH=='max' else .17);wtop=.075 if CH=='max' else .07
def vw(z):return max(0,(z-vb)/(neck_z-vb))*wtop
def body_shell(name,keep,off):
    b=BM.new();vm={}
    for p in BODYF:
        c=V(CO[list(p.vertices)].mean(0))
        if not keep(c):continue
        vs=[]
        for v in p.vertices:
            if v not in vm:
                q=V(CO[v]);n=V(NR[v]).normalized();vm[v]=b.verts.new(q+n*off(q))
            vs.append(vm[v])
        try:b.faces.new(vs)
        except ValueError:pass
    return b
def cut(b,co,no):
    BM.ops.bisect_plane(b,geom=b.verts[:]+b.edges[:]+b.faces[:],plane_co=co,plane_no=no)
def vcuts(b,extra=0):
    for s_ in (1,-1):
        A=V((s_*extra,0,vb));d=V((s_*wtop,0,neck_z-vb))
        cut(b,A,d.cross(V((0,1,0))).normalized())
def inside(c,extra=0):
    return c.y<HC.y-.01 and vb-(.03 if extra else 0)<c.z<neck_z+.005 and abs(c.x)<vw(c.z)+extra
def finish(b,name,mats,smooth=2,solid=0):
    me=bpy.data.meshes.new(name);b.to_mesh(me);b.free()
    o=bpy.data.objects.new(name,me);scene.collection.objects.link(o)
    for m_ in mats:me.materials.append(m_)
    for p in me.polygons:p.use_smooth=True
    if solid:
        so_=o.modifiers.new('Ткань','SOLIDIFY');so_.thickness=solid;so_.offset=1
    sb=o.modifiers.new('Гладко','SUBSURF');sb.levels=1;sb.render_levels=smooth
    return o
def jkeep(c):
    if c.z>neck_z-.008 or c.z<neck_z-.62:return False
    return (c-hl).length>.11 and (c-hr).length>.11
def joff(p):
    shoulder=max(0,1-abs(p.z-sh_z)/.08)*max(0,min(1,(abs(p.x)-.08)/.08))
    return .009+.01*shoulder+(.007 if CH=='shef' else 0)
b=body_shell('Пиджак',jkeep,joff);vcuts(b,0);vcuts(b,.032)
BM.ops.delete(b,geom=[f for f in b.faces if inside(f.calc_center_median())],context='FACES')
for f in b.faces:
    c=f.calc_center_median()
    if inside(c,.032) and c.z>vb+.01:f.material_index=1
lap=set(v for f in b.faces if f.material_index==1 for v in f.verts)
for v in lap:v.co+=v.normal*.0018
jo=finish(b,'Пиджак',[jackM,lapM],solid=.003);outline(jo,.0016)
b=body_shell('Рубашка',lambda c:inside(c,.025),lambda p:.0035);vcuts(b,.02)
BM.ops.delete(b,geom=[f for f in b.faces if not inside(f.calc_center_median(),.02)],context='FACES')
so=finish(b,'Рубашка',[shirtM]);outline(so,.001)
# воротник: лента вокруг шеи с вырезом спереди и уголками
RB=CO[BODY];ring=RB[(np.abs(RB[:,2]-(neck_z+.03))<.006)&(np.abs(RB[:,0])<.075)]
nx=np.abs(ring[:,0]).max()+.004;ny0=ring[:,1].min()-.004;ny1=ring[:,1].max()+.004;ncy=(ny0+ny1)/2;nry=(ny1-ny0)/2
b=BM.new();rows=[]
gap=.42
for k,(z,grow) in enumerate(((neck_z-.004,.007),(neck_z+.018,.004),(neck_z+.032,.003))):
    row=[]
    for i in range(41):
        a=gap+(2*pi-2*gap)*i/40
        row.append(b.verts.new((sin(a)*(nx+grow),ncy-cos(a)*(nry+grow),z)))
    rows.append(row)
for r0,r1 in zip(rows,rows[1:]):
    for i in range(40):b.faces.new((r0[i],r0[i+1],r1[i+1],r1[i]))
for s_ in (1,-1):  # уголки воротника
    a=gap if s_>0 else 2*pi-gap
    t0=V((sin(a)*(nx+.004),ncy-cos(a)*(nry+.004),neck_z+.026));t1=V((s_*.01,ncy-nry-.014,neck_z-.03));t2=V((sin(a)*(nx+.008)*1.45,ncy-cos(a)*(nry+.008)*.82,neck_z-.006))
    b.faces.new((b.verts.new(t0),b.verts.new(t1),b.verts.new(t2)))
co_=finish(b,'Воротник',[shirtM],smooth=1,solid=.002);outline(co_,.001)
# галстук: узел и лента по поверхности рубашки
dgs=bpy.context.evaluated_depsgraph_get();BVS=BVHTree.FromObject(so,dgs)
def onshirt(x,z,off):
    h=BVS.ray_cast(V((x,-1,z)),V((0,1,0)),3)
    if h[0] is None:return onskin(x,z,off=off+.006)
    return h[0]-V((0,1,0))*off
b=BM.new();left=[];right=[]
zs=np.linspace(neck_z-.018,vb-.16,16)
for k,z in enumerate(zs):
    q=onshirt(0,z,.004)
    if q is None:continue
    t=k/(len(zs)-1);w=(.011 if k==0 else .016)+.03*t
    if k==len(zs)-1:w=.004
    left.append(b.verts.new(q+V((-w,0,0))));right.append(b.verts.new(q+V((w,0,0))))
print('ГАЛСТУК точек',len(left))
for i in range(len(left)-1):b.faces.new((left[i],right[i],right[i+1],left[i+1]))
to=finish(b,'Галстук',[tieM],smooth=1,solid=.002);outline(to,.001)
kn=onshirt(0,neck_z-.022,.009)
if kn:
    bpy.ops.mesh.primitive_cube_add(size=1,location=kn);k_=bpy.context.object;k_.scale=(.024,.012,.022);k_.data.materials.append(tieM);outline(k_,.001)
if CH=='shef':
    frameM=toon('Оправа',color='15121a',rim=0,shade=(1,1,1),lite=(1,1,1))
    for side in ('l','r'):
        c,r=EYE[side];cx=c+V((0,-r*1.25,-.002))
        bpy.ops.mesh.primitive_torus_add(major_radius=r*1.3,minor_radius=r*.09,location=cx,rotation=(radians(90),0,0),major_segments=48,minor_segments=8)
        t_=bpy.context.object;t_.scale=(1.15,1,.78);t_.data.materials.append(frameM);parent_bone(t_,'head')
    cl,rl=EYE['l'];cr_,rr_=EYE['r']
    cu=bpy.data.curves.new('Перемычка','CURVE');cu.dimensions='3D';cu.bevel_depth=rl*.08
    sp=cu.splines.new('POLY');sp.points.add(2)
    for pt,p in zip(sp.points,[cl+V((-rl*1.5,-rl*1.4,.002)),(cl+cr_)/2+V((0,-rl*1.6,.004)),cr_+V((rl*1.5,-rl*1.4,.002))]):pt.co=(*p,1)
    ob=bpy.data.objects.new('Перемычка',cu);scene.collection.objects.link(ob);cu.materials.append(frameM);parent_bone(ob,'head')
    for side,s_ in (('l',1),('r',-1)):
        c,r=EYE[side]
        cu=bpy.data.curves.new('Дужка','CURVE');cu.dimensions='3D';cu.bevel_depth=r*.08
        sp=cu.splines.new('POLY');sp.points.add(2)
        for pt,p in zip(sp.points,[c+V((s_*r*2.45,-r*1.05,0)),c+V((s_*r*3.7,r*2.6,.002)),c+V((s_*r*3.9,r*5.2,-.004))]):pt.co=(*p,1)
        ob=bpy.data.objects.new('Дужка',cu);scene.collection.objects.link(ob);cu.materials.append(frameM);parent_bone(ob,'head')
# ——— фон и камера ———
bg=bpy.data.materials.new('Фон');bg.use_nodes=True;n=bg.node_tree.nodes;n.clear();o_=n.new('ShaderNodeOutputMaterial');e_=n.new('ShaderNodeEmission');e_.inputs[0].default_value=rgb(os.getenv('BG','33414c'));bg.node_tree.links.new(e_.outputs[0],o_.inputs[0])
bpy.ops.mesh.primitive_plane_add(size=6,location=(0,1.2,1.4),rotation=(radians(90),0,0));bpy.context.object.data.materials.append(bg)
headc=V(((EYE['l'][0]+EYE['r'][0])/2)[:])+V((0,.0,-.01))
SHOT=os.getenv('SHOT','close')
if SHOT=='close':dist,lens,tz=1.55,85,-.09
else:dist,lens,tz=2.4,60,-.24
cd=bpy.data.cameras.new('Кадр');cd.lens=lens;cd.sensor_fit='VERTICAL';cd.sensor_height=24
yaw=radians(float(os.getenv('CAMYAW','18')))
cp=headc+V((sin(yaw)*dist,-cos(yaw)*dist,.02));cam=bpy.data.objects.new('Кадр',cd);scene.collection.objects.link(cam);cam.location=cp
tgt=headc+V((0,0,tz));cam.rotation_euler=(tgt-cp).to_track_quat('-Z','Y').to_euler();scene.camera=cam
r=scene.render;r.engine='CYCLES';scene.cycles.samples=int(os.getenv('S','8'));scene.cycles.max_bounces=0;scene.cycles.use_denoising=False
scene.cycles.transparent_max_bounces=8
r.resolution_x=int(os.getenv('W','720'));r.resolution_y=r.resolution_x*16//9
scene.view_settings.view_transform='Standard'
r.filepath=os.path.join(OUT,os.getenv('P','test')+'.png');bpy.ops.render.render(write_still=True)
print('КАДР',r.filepath)

"""Раскладка пачек: 30 штук падают в сумку и ложатся как попало.

python sumka_v_kuchu.py vnutri.json                          — внутренность сумки сеткой
blender -b --python kucha.py -- vnutri.json mesh/kucha.json  — падение и готовые места пачек
"""
import bpy, sys, json, math, random
from mathutils import Matrix, Euler
import os
out=sys.argv[-1]
bpy.ops.wm.read_factory_settings(use_empty=True)
sc=bpy.context.scene
bpy.ops.rigidbody.world_add()
sc.rigidbody_world.point_cache.frame_end=200
sc.rigidbody_world.substeps_per_frame=20
sc.rigidbody_world.solver_iterations=30
S=10.0 # масштаб мира: мелкие тела считаются плохо
def box(n,c,d,rot=(0,0,0),act=False,m=0.2):
    bpy.ops.mesh.primitive_cube_add(size=1,location=[q*S for q in c],rotation=rot)
    o=bpy.context.object; o.name=n; o.scale=[q*S for q in d]
    bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
    bpy.ops.rigidbody.object_add(); r=o.rigid_body
    r.type='ACTIVE' if act else 'PASSIVE'; r.collision_shape='BOX'; r.friction=0.75; r.restitution=0.0; r.mass=m
    r.use_margin=True; r.collision_margin=0.002
    if act: r.linear_damping=0.15; r.angular_damping=0.35
    return o
Lx,Ly=0.385,0.158
box("pol",(0,0,-0.02),(0.8,0.6,0.04))
Q=json.load(open(sys.argv[-2]))
me=bpy.data.meshes.new("in"); me.from_pydata([[q*S for q in v] for v in Q["v"]],[],Q["f"]); me.update()
o=bpy.data.objects.new("in",me); sc.collection.objects.link(o); bpy.context.view_layer.objects.active=o; o.select_set(True)
bpy.ops.rigidbody.object_add(); r=o.rigid_body; r.type='PASSIVE'; r.collision_shape='MESH'; r.friction=0.5; r.use_margin=True; r.collision_margin=0.03
random.seed(int(os.environ.get('SEED','7')))
FL=float(os.environ.get('FLOOR','0.090'))
box("dno",(0,0,FL-0.02),(0.49,0.24,0.04))
B=[]
N=int(os.environ.get('NB','30'))
T=[]
u=random.uniform
for k in range(3): # ровные ряды: три в середине, по два у бортов
    z=FL+0.012+0.0165*k
    for x in (-0.158,0.0,0.158): T.append((x+u(-.004,.004),u(-.004,.004),z,0,0,u(-.05,.05)))
    for y in (-0.068,0.068):
        for x in (-0.080,0.080): T.append((x+u(-.008,.008),y+u(-.003,.003),z,0,0,u(-.06,.06)))
while len(T)<N: # горка сверху — как упали
    i=len(T)-21
    T.append((u(-.13,.13),u(-.045,.045),FL+0.085+0.026*i,u(-.15,.15),u(-.15,.15),u(-.5,.5)))
for i,(x,y,z,a,b,c) in enumerate(T):
    B.append(box(f"p{i:02d}",(x,y,z),(0.156,0.0664,0.0125),(a,b,c+(math.pi if random.random()<.5 else 0)),True))
for f in range(1,201): sc.frame_set(f)
dg=bpy.context.evaluated_depsgraph_get()
J=[]
for o in B:
    M=o.evaluated_get(dg).matrix_world.copy()
    M.translation/=S
    M=M @ Matrix.Translation((0,0,-0.00625))
    J.append([list(r) for r in M])
json.dump(J,open(out,"w"))
def cor(m):
    return [[sum(m[r][k]*c[k] for k in range(3))+m[r][3] for r in range(3)] for c in ((a*0.078,b*0.0332,h) for a in (-1,1) for b in (-1,1) for h in (0,0.0125))]
C=[c for m in J for c in cor(m)]
print("OCENKA",os.environ.get('SEED'),"верх",round(max(c[2] for c in C),3),"y",round(max(abs(c[1]) for c in C),3),"x",round(max(abs(c[0]) for c in C),3),"наклон",round(max(1-abs(m[2][2]) for m in J),2),"низ",round(min(c[2] for c in C),3))
z=[m[2][3] for m in J]; print("KUCHA",len(J),"z",min(z),max(z),"x",min(m[0][3] for m in J),max(m[0][3] for m in J),"y",min(m[1][3] for m in J),max(m[1][3] for m in J))

"""пиджак настоящей тканью: сшит по фигуре в покое, руки сгибаются, складки считает физика → pidzhak.npz"""
import sys; sys.path.insert(0,".")
from lib import *
import bmesh, time
K=dict(a.split("=") for a in sys.argv[1:] if "=" in a); kf=lambda k,d:float(K.get(k,d))
bpy.ops.wm.open_mainfile(filepath="s2.blend"); b=bpy.data.objects["GEO-body_male_realistic"]; R=bpy.data.objects["rig"]; A=R.data; pb=R.pose.bones; sc=bpy.context.scene
FM,FE=26,int(kf("fe",40)); sc.frame_start=1; sc.frame_end=FE
for p in pb:
    q=p.matrix_basis.to_quaternion(); l=p.matrix_basis.to_translation(); p.rotation_mode="QUATERNION"
    p.rotation_quaternion=(1,0,0,0); p.location=(0,0,0); p.keyframe_insert("rotation_quaternion",frame=1); p.keyframe_insert("location",frame=1)
    p.rotation_quaternion=q; p.location=l; p.keyframe_insert("rotation_quaternion",frame=FM); p.keyframe_insert("location",frame=FM)
g={x.index:x.name for x in b.vertex_groups}; Wt=[{g[q.group]:q.weight for q in v.groups} for v in b.data.vertices]; w=lambda n:np.array([x.get(n,0) for x in Wt]); rest=np.array([v.co for v in b.data.vertices]); No=np.array([v.normal for v in b.data.vertices])
hand=w("haL")+w("haR"); head=w("head"); arm=w("upL")+w("upR")+w("foL")+w("foR"); x,y,z=rest.T; al={}
for s_ in "LR":
    e0,e1=V(A.bones["fo"+s_].head_local),V(A.bones["fo"+s_].tail_local); dd=(e1-e0).normalized(); al[s_]=np.array([(V(q)-e1).dot(dd) for q in rest])
ar=np.where(x>0,al["L"],al["R"]); far=(abs(x)>.1)&(ar>-.012)&(arm+hand>.5)
body=(hand<.5)&(head<.05)&(z>.80)&(z<1.425)|((arm>.5)&(hand<.5)); body&=~far
off=np.where(arm>.6,kf('ruk',.0200),.0200)+.012*np.clip((1.16-z)/.2,0,1)*(arm<.3); off+=.006*np.exp(-((z-1.345)/.03)**2)*np.clip((abs(x)-.12)/.05,0,1)   # подплечник
J=b.copy(); J.data=b.data.copy(); J.name="jacket"; sc.collection.objects.link(J); J.animation_data_clear()
me=J.data; nb=[set() for _ in rest]
for e in me.edges: a,c=e.vertices; nb[a].add(c); nb[c].add(a)
idx=np.where(body)[0]; S_=rest+No*off[:,None]; Q=S_.copy()
for _ in range(int(kf('gl',40))):
    Q2=Q.copy()
    for i in idx: n_=[k for k in nb[i] if body[k]]; Q2[i]=Q[i]+(.55 if _%2==0 else -.575)*(Q[n_].mean(0)-Q[i]) if n_ else Q[i]
    Q=Q2
Q=Q+No*.004
pin=np.zeros(len(rest)); s01=lambda a,c,t:(lambda u:u*u*(3-2*u))(np.clip((t-a)/(c-a),0,1))
front=s01(.125,.060,abs(x))*(y<-.02)*(z>1.0); pin=np.maximum(pin,front*(arm<.3)); pin=np.maximum(pin,s01(1.385,1.41,z)*(abs(x)<.13)); pin=np.maximum(pin,.9*s01(-.055,-.025,ar)*(arm+hand>.5)*(abs(x)>.1)); pin=np.maximum(pin,.35*(z<1.0)*(arm+hand<.4))
vg=J.vertex_groups.new(name="pin")
for i in idx: vg.add([int(i)],float(pin[i]),"REPLACE")
for v,p in zip(me.vertices,Q): v.co=p
bm=bmesh.new(); bm.from_mesh(me); bm.verts.ensure_lookup_table(); bmesh.ops.delete(bm,geom=[bm.verts[i] for i in np.where(~body)[0]],context="VERTS"); bm.to_mesh(me); bm.free()
for m in list(J.modifiers): J.modifiers.remove(m)
m=J.modifiers.new("sub","SUBSURF"); m.levels=m.render_levels=1;
if "pokoy" in K:
    x=bake(J); np.savez("pidzhak_r.npz",P=np.array([v.co for v in x.vertices]),F=np.array([list(p.vertices) for p in x.polygons if len(p.vertices)==4])); print("покой",len(x.vertices)); sys.exit()
m=J.modifiers.new("arm","ARMATURE"); m.object=R; c=J.modifiers.new("cl","CLOTH"); s=c.settings
s.quality=int(kf("q",7)); s.mass=.35; s.tension_stiffness=kf("ten",22); s.compression_stiffness=kf("com",10); s.shear_stiffness=6; s.bending_stiffness=kf("ben",1.6); s.tension_damping=s.compression_damping=8; s.bending_damping=1.; s.air_damping=2.; s.vertex_group_mass="pin"; s.pin_stiffness=1; s.shrink_min=kf("shr",-.05)
q=c.collision_settings; q.collision_quality=3; q.distance_min=.004; q.use_self_collision=False; c.point_cache.frame_start=1; c.point_cache.frame_end=FE
co=b.modifiers.new("col","COLLISION"); b.collision.thickness_outer=.004; b.collision.cloth_friction=6
t0=time.time()
for f in range(1,FE+1): sc.frame_set(f)
x_=bake(J); P=np.array([v.co for v in x_.vertices]); print("вершин",len(P),"секунд",round(time.time()-t0,1),"габарит",P.min(0).round(3),P.max(0).round(3)); F=np.array([tuple(p.vertices) for p in x_.polygons if len(p.vertices)==4]); np.savez("pidzhak.npz",P=P,F=F)
if "ren" in K:
    for o in(J,): bpy.data.objects.remove(o)
    from hi import setka
    setka("j",P,F,mat("s",hexc("23386a"),.7)); b.data.materials.clear(); b.data.materials.append(mat("t",(.5,.3,.2)))
    w_=bpy.data.worlds.new("w"); sc.world=w_; w_.use_nodes=True; w_.node_tree.nodes["Background"].inputs[0].default_value=(.3,.3,.33,1); area("k",(1.0,-1.1,2.1),(0,0,1.25),.35,26,(1,.9,.8)); area("r",(-1,.5,1.8),(0,0,1.3),.4,20,(1,.6,.5)); cam((.045,-1.60,1.545),(0,-.1,1.27),45,w=900,h=1000); rend("sk.png",70,14)

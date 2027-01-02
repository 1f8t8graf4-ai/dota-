import bpy,glob,numpy as np
from mathutils import Vector
bpy.ops.wm.read_factory_settings(use_empty=True)
f=glob.glob("a/hum/*/*.blend")[0]
with bpy.data.libraries.load(f) as (s,d):
    d.objects=[n for n in s.objects if n in("GEO-body_male_realistic","Head - Planar","Hand  - Realistic")]; print([n for n in s.objects if 'ye' in n])
sc=bpy.context.scene
for i,o in enumerate(d.objects):
    sc.collection.objects.link(o); print(o.name,o.location,o.scale,[ (m.type,m.levels,m.total_levels) for m in o.modifiers if m.type=="MULTIRES"])
    for m in o.modifiers: 
        if m.type=="MULTIRES": m.levels=m.render_levels=min(2 if 'Planar' in o.name else 0,m.total_levels)
    o.parent=None; o.location=(0,0,0); o.rotation_euler=(0,0,0)
b=bpy.data.objects["GEO-body_male_realistic"]
P=np.array([b.matrix_world@v.co for v in b.data.vertices]); print(P.min(0),P.max(0))
h=bpy.data.objects["Head - Planar"]; dg=bpy.context.evaluated_depsgraph_get(); e=h.evaluated_get(dg); me=e.to_mesh(); H=np.array([v.co for v in me.vertices]); print("head",len(H),H.min(0),H.max(0))
bpy.ops.wm.save_as_mainfile(filepath="s1.blend")

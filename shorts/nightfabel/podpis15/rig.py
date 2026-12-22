"""Заготовка кисти -> сетка и скелет для наших поз.

Берёт свободную кисть «Hand - Realistic» из набора Blender Studio Human Base Meshes v1.4.1 (CC0),
ставит точки суставов по осям пальцев и пишет $POD/hand.npz и $POD/rig.npz.

blender -b --factory-startup --python rig.py -- путь/human_base_meshes_bundle.blend
"""
import os, sys
import bpy
import numpy as np

POD = os.environ["POD"]
src = sys.argv[sys.argv.index("--") + 1]
bpy.ops.wm.read_factory_settings(use_empty=True)
with bpy.data.libraries.load(src) as (a, b):
    b.objects = ["Hand  - Realistic"]
o = b.objects[0]
bpy.context.scene.collection.objects.link(o)
for m in o.modifiers:
    if m.type == "MULTIRES":
        m.levels = m.render_levels = m.sculpt_levels = m.total_levels
e = o.evaluated_get(bpy.context.evaluated_depsgraph_get())
me = e.to_mesh()
v = np.array([o.matrix_world @ x.co for x in me.vertices], "f4")
F = [list(p.vertices) for p in me.polygons]
L = np.array([len(p) for p in F], "i4")
I = np.concatenate([np.array(p, "i4") for p in F])
np.savez(f"{POD}/hand.npz", v=v, L=L, I=I)

# система кисти: начало у запястья, Y к пальцам, Z к тылу, большой палец в -X (правая рука)
W = np.array([1.4035, 0.0135, 0.340])


def H(p):
    p = np.asarray(p, "f8") - W
    return np.stack([-p[..., 0], -p[..., 2], -p[..., 1]], -1)


J = {
    "middle": [(1.4140, 0.0072, 0.2545), (1.4200, 0.0122, 0.2010), (1.4217, 0.0205, 0.1715), (1.4286, 0.0219, 0.1515)],
    "index": [(1.4322, 0.0085, 0.2600), (1.4500, 0.0110, 0.2130), (1.4555, 0.0190, 0.1870), (1.4606, 0.0197, 0.1677)],
    "ring": [(1.3998, 0.0100, 0.2555), (1.3912, 0.0158, 0.2050), (1.3921, 0.0265, 0.1800), (1.3921, 0.0290, 0.1606)],
    "little": [(1.3830, 0.0155, 0.2620), (1.3655, 0.0212, 0.2335), (1.3575, 0.0262, 0.2120), (1.3580, 0.0340, 0.1920)],
    "thumb": [(1.4270, 0.0215, 0.3230), (1.4600, 0.0290, 0.2905), (1.4790, 0.0340, 0.2645), (1.4944, 0.0300, 0.2444)],
}
np.savez(f"{POD}/rig.npz", v=H(v.astype("f8")), L=L, I=I, **{k: H(np.array(a)) for k, a in J.items()})
print("кисть:", len(v), "точек")

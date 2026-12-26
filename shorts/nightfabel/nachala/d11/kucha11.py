"""Раскладка крупных пачек в сумке: python kucha11.py выход.json [зерно] [во сколько раз пачка крупнее]

Падение считает Blender как модуль (bpy); готовые места лежат рядом в kucha11.json.
"""
import os, sys, json, math, random
import numpy as np
out, SEED, K = sys.argv[1], int(sys.argv[2]) if len(sys.argv) > 2 else 7, float(sys.argv[3]) if len(sys.argv) > 3 else 1.18
N_ = int(os.environ.get("NB", "11"))
sys.argv = ["x"]
HERE = os.path.dirname(os.path.abspath(__file__))
import salon11 as Sa

B = Sa.SU
u, v = np.linspace(0, 2 * np.pi, 73)[:-1], np.linspace(0, 1, 13)
U, V = np.meshgrid(u, v, indexing="ij")
Q = B.wall(U, V, 9.0)
Q[..., 0] *= 0.950
Q[..., 1] *= 0.915
top, bot = Q[:, -1:].copy(), Q[:, :1].copy()
top[..., 2] += 0.80
bot[..., 2] = -0.02
Q = np.concatenate([bot, Q, top], 1)
n, m = Q.shape[:2]
F = [[i * m + j, ((i + 1) % n) * m + j, ((i + 1) % n) * m + j + 1, i * m + j + 1] for i in range(n) for j in range(m - 1)]

import bpy
from mathutils import Matrix

bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
bpy.ops.rigidbody.world_add()
sc.rigidbody_world.point_cache.frame_end = 130
sc.rigidbody_world.substeps_per_frame = 20
sc.rigidbody_world.solver_iterations = 30
S = 10.0
L3 = (0.156 * K, 0.0664 * K, 0.0125 * K)


def box(name, c, d, rot=(0, 0, 0), act=False):
    bpy.ops.mesh.primitive_cube_add(size=1, location=[q * S for q in c], rotation=rot)
    o = bpy.context.object
    o.name = name
    o.scale = [q * S for q in d]
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    bpy.ops.rigidbody.object_add()
    r = o.rigid_body
    r.type, r.collision_shape, r.friction, r.restitution, r.mass = "ACTIVE" if act else "PASSIVE", "BOX", 0.75, 0.0, 0.2
    r.use_margin, r.collision_margin = True, 0.002
    if act:
        r.linear_damping, r.angular_damping = 0.15, 0.35
    return o


box("pol", (0, 0, -0.02), (0.8, 0.6, 0.04))
me = bpy.data.meshes.new("in")
me.from_pydata([[q * S for q in p] for p in Q.reshape(-1, 3).tolist()], [], F)
me.update()
o = bpy.data.objects.new("in", me)
sc.collection.objects.link(o)
bpy.context.view_layer.objects.active = o
o.select_set(True)
bpy.ops.rigidbody.object_add()
r = o.rigid_body
r.type, r.collision_shape, r.friction, r.use_margin, r.collision_margin = "PASSIVE", "MESH", 0.5, True, 0.03
random.seed(SEED)
g = random.uniform
a, b, h = L3
FL = 0.104  # низ ровных рядов; ниже их всё равно не видно
NIZ = []
for k in range(2):  # ровные ряды: четыре вдоль и одна поперёк у борта — лежат, не падают
    s = 1 if k % 2 else -1
    for x in (-a / 2 - 0.001, a / 2 + 0.001):
        for y in (-b / 2 - 0.0012, b / 2 + 0.0012):
            NIZ.append(Matrix.Translation((x - s * (b / 2 + 0.001), y, FL + (h + 0.0008) * k)))
    NIZ.append(Matrix.Translation((s * (a - 0.022), 0, FL + (h + 0.0008) * k - 0.005)) @ Matrix.Rotation(math.pi / 2, 4, "Z"))
POL = FL + (h + 0.0008) * 2
box("dno", (0, 0, POL - 0.02), (0.60, 0.30, 0.04))
T = [(sx * 0.100 + g(-0.006, 0.006), sy * 0.0425, POL + h * 0.5 + 0.004, 0, 0, g(-0.05, 0.05)) for sx in (-1, 1) for sy in (-1, 1)]
i = 0
while len(T) < N_:  # горка сверху — как упали
    T.append(((-0.085, 0.095, 0.0, -0.120, 0.120, 0.03, -0.05)[i % 7] + g(-0.02, 0.02), g(-0.030, 0.030), POL + h + 0.012 + 0.020 * i, g(-0.06, 0.06), g(-0.06, 0.06), g(-0.50, 0.50)))
    i += 1
O = [box(f"p{i:02d}", (x, y, z), L3, (a_, b_, c_ + (math.pi if random.random() < 0.5 else 0)), True) for i, (x, y, z, a_, b_, c_) in enumerate(T)]
for f in range(1, 131):
    sc.frame_set(f)
dg = bpy.context.evaluated_depsgraph_get()
J = [np.array(m).tolist() for m in NIZ]
for o in O:
    M = o.evaluated_get(dg).matrix_world.copy()
    M.translation /= S
    J.append(np.array(M @ Matrix.Translation((0, 0, -h / 2))).tolist())
json.dump(dict(k=K, m=J), open(out, "w"))
C = np.array([(np.array(m) @ np.array([x, y, z, 1.0]))[:3] for m in J[10:] for x in (-a / 2, a / 2) for y in (-b / 2, b / 2) for z in (0, h)])
print("KUCHA", SEED, K, len(J), "верх %.3f" % C[:, 2].max(), "x %.3f" % np.abs(C[:, 0]).max(), "y %.3f" % np.abs(C[:, 1]).max(), "низ %.3f" % C[:, 2].min(), "наклон %.2f" % max(1 - abs(m[2][2]) for m in J), "стоят", sum(abs(m[2][2]) < 0.8 for m in J))

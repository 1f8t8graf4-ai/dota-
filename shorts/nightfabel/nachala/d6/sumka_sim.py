"""Сумка: мягкая кожа оседает сама (ткань Blender), внутрь падают 30 пачек. blender -b --python sumka_sim.py -- выход.npz [зерно]"""
import os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from obsh import *
import obsh

A = args()
OUT, SEED = A[0], int(A[1]) if len(A) > 1 else 3
obsh.sc = sc = start()
NS, NH = 128, 30


def loop(a, b, n, z, dz=0.0, m=NS):
    """Кольцо: суперэллипс a×b, шаг по длине ровный."""
    th = np.linspace(0, 2 * np.pi, 1441)[:-1]
    c, s = np.cos(th), np.sin(th)
    x, y = a * np.sign(c) * np.abs(c) ** (2 / n), b * np.sign(s) * np.abs(s) ** (2 / n)
    P = np.stack([x, y], 1)
    L = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(np.vstack([P, P[:1]]), axis=0), axis=1))])
    q = np.arange(m) * L[-1] / m
    Q = np.vstack([P, P[:1]])
    X = np.stack([np.interp(q, L, Q[:, i]) for i in (0, 1)], 1)
    return np.column_stack([X, z + dz * (X[:, 0] / a) ** 2])


OLD = A[2] if len(A) > 2 else ""
q = np.random.default_rng(SEED)
if OLD:  # форма сумки уже посчитана
    Q = np.load(OLD)["bag"]
else:
    LV = [(0.0, 0.228, 0.098, 6.0, 0.0, 0.0), (0.06, 0.241, 0.113, 5.0, 0.010, 0.0), (0.28, 0.252, 0.129, 4.4, 0.080, 0.0), (0.55, 0.256, 0.133, 4.0, 0.165, 0.004), (0.76, 0.252, 0.122, 3.4, 0.228, 0.010), (0.90, 0.246, 0.104, 2.8, 0.262, 0.016), (1.0, 0.238, 0.090, 2.25, 0.272, 0.024)]
    h = np.linspace(0, 1, NH)
    P = np.zeros((NS, NH, 3))
    kk = [(l[0], l[1:]) for l in LV]
    for j, x in enumerate(h):
        a, b, n, z, dz = key(x, kk)
        P[:, j] = loop(a, b, n, z, dz)
    q = np.random.default_rng(SEED)
    u = np.arange(NS) / NS
    bump_ = np.stack([0.004 * fbm(8 * np.cos(2 * np.pi * u) + 9 + 3 * x, 8 * np.sin(2 * np.pi * u) + 9 + 2 * x, SEED) * math.sin(math.pi * min(1, x * 1.02)) for x in h], 1)
    d = P.copy()
    d[..., 2] = 0
    d /= np.linalg.norm(d, axis=-1, keepdims=True)
    P += d * bump_[..., None]
    F = grid_f(NS, NH, cu=True)
    ob = mesh("bag", P.reshape(-1, 3), F)
    me = ob.data
    ob.shape_key_add(name="Basis")
    k1 = ob.shape_key_add(name="down")
    D = P.copy()
    rim = np.clip((h - 0.80) / 0.2, 0, 1)
    sag = 0.030 - 0.012 * np.abs(P[:, -1, 0] / 0.238)  # края отвёрнуты вниз сильнее в середине
    D[..., 2] -= sag[:, None] * rim
    D[..., 1] *= 1 + 0.16 * rim
    k1.data.foreach_set("co", D.reshape(-1, 3).astype("f4").ravel())
    for f, v in ((1, 0.0), (26, 1.0)):
        k1.value = v
        k1.keyframe_insert("value", frame=f)
    g = ob.vertex_groups.new(name="pin")
    for i in range(NS):
        g.add([i * NH + j for j in range(0, 2)], 1.0, "REPLACE")
        g.add([i * NH + NH - 1], 1.0, "REPLACE")
        g.add([i * NH + NH - 2], 0.55, "REPLACE")
    c = ob.modifiers.new("cloth", "CLOTH")
    s = c.settings
    s.quality, s.mass, s.air_damping = 6, 0.55, 2.0
    s.tension_stiffness = s.compression_stiffness = 26
    s.shear_stiffness = 16
    s.bending_model = "ANGULAR"
    s.bending_stiffness = 7.0
    s.tension_damping = s.compression_damping = s.shear_damping = 12
    s.bending_damping = 2.5
    s.vertex_group_mass = "pin"
    c.collision_settings.use_collision = True
    c.collision_settings.distance_min = 0.004
    c.collision_settings.use_self_collision = True
    c.collision_settings.self_distance_min = 0.004
    v, f, _ = box((0.44, 0.205, 0.17), 0.05, 5)
    core = mesh("core", v + [0, 0, 0.092], f)
    core.modifiers.new("c", "COLLISION")
    core.collision.thickness_outer = 0.004
    v, f, _ = box((1.4, 1.2, 0.02), 0.0, 2)
    fl = mesh("floor", v - [0, 0, 0.012], f)
    fl.modifiers.new("c", "COLLISION")
    c.point_cache.frame_start, c.point_cache.frame_end = 1, 52
    for fr in range(1, 53):
        sc.frame_set(fr)
    dg = bpy.context.evaluated_depsgraph_get()
    m2 = ob.evaluated_get(dg).to_mesh()
    Q = np.zeros(len(m2.vertices) * 3, "f4")
    m2.vertices.foreach_get("co", Q)
    Q = Q.reshape(NS, NH, 3).astype("f8")
    print("СУМКА размеры", Q.reshape(-1, 3).min(0).round(3), Q.reshape(-1, 3).max(0).round(3), "сдвиг от выкройки мм", round(1000 * float(np.abs(Q - D).max()), 1), flush=True)

# ------------------------------------------------------------ пачки: падают внутрь
for o in list(bpy.data.objects):
    bpy.data.objects.remove(o)
cx = Q[:, :, :2].mean(0)
I = Q.copy()
for j in range(NH):  # внутренняя стенка, на 8 мм внутрь
    r = I[:, j, :2] - cx[j]
    L = np.linalg.norm(r, axis=1, keepdims=True)
    I[:, j, :2] = cx[j] + r * (1 - 0.009 / L)
fz = float(os.environ.get("FLOOR", "0.170"))  # под деньгами вещи: дно поднято
jj = [j for j in range(NH) if I[:, j, 2].mean() > fz - 0.02]
W_ = I[:, jj]
up = W_[:, -1:] + np.array([0, 0, 0.22])
W_ = np.concatenate([np.concatenate([W_[:, :1, :2], np.full((NS, 1, 1), fz - 0.03)], 2), W_, up], 1)
wall = mesh("wall", W_.reshape(-1, 3), grid_f(NS, W_.shape[1], cu=True)[:, ::-1])
v, f, _ = box((0.9, 0.7, 0.04), 0.0, 2)
fl = mesh("fl", v, f, M=T_(0, 0, fz - 0.02))
bpy.ops.rigidbody.world_add()
rw = sc.rigidbody_world
rw.substeps_per_frame, rw.solver_iterations = 10, 24
for o, sh in ((wall, "MESH"), (fl, "BOX")):
    rw.collection = rw.collection or bpy.data.collections.new("rb")
    bpy.context.view_layer.objects.active = o
    o.select_set(True)
    bpy.ops.rigidbody.object_add(type="PASSIVE")
    o.rigid_body.collision_shape = sh
    o.rigid_body.friction, o.rigid_body.restitution = 0.35, 0.0
    o.rigid_body.use_margin, o.rigid_body.collision_margin = True, 0.0008
    o.select_set(False)
BW, BD, BH = 0.156, 0.0663, 0.0115
rows = [(x, y, 0.0) for y in (-0.055, 0.017, 0.080) for x in (-0.145, 0.018, 0.150)]
lay = []
n = 0
for k in range(7):
    if k < 3:  # ровные ряды: по две в длину, три в ширину и две поперёк у торцов
        r_ = [(-0.079, -0.071), (0.081, -0.070), (-0.080, 0.000), (0.080, 0.001), (-0.079, 0.071), (0.080, 0.070)]
        j_ = (0.0035, 0.0018, 2.2)
    else:
        r_ = [(-0.090, -0.040), (0.070, -0.046), (-0.070, 0.036), (0.092, 0.030)] if k % 2 else [(-0.045, -0.020), (0.100, 0.004), (-0.120, 0.020), (0.030, 0.045)]
        j_ = (0.010, 0.007, 13)
    for x, y in r_:
        if n < 30:
            lay.append((x + q.normal(0, j_[0]), y + q.normal(0, j_[1]), k, q.normal(0, j_[2])))
            n += 1
obs = []
for i, (x, y, k, a) in enumerate(lay):
    v, f, _ = box((BW, BD, BH), 0.0, 1)
    o = mesh("b%d" % i, v, f)
    o.matrix_world = Matrix((T_(x, y, fz + 0.012 + 0.022 * k + 0.030 * max(0, k - 2) + 0.003 * (i % 6)) @ R_("z", a) @ R_("x", q.normal(0, 3)) @ R_("y", q.normal(0, 3))).tolist())
    bpy.context.view_layer.objects.active = o
    o.select_set(True)
    bpy.ops.rigidbody.object_add(type="ACTIVE")
    b = o.rigid_body
    b.collision_shape, b.mass, b.friction, b.restitution = "BOX", 0.1, 0.42, 0.0
    b.use_margin, b.collision_margin = True, 0.0004
    b.linear_damping, b.angular_damping = 0.25, 0.35
    o.select_set(False)
    obs.append(o)
rw.point_cache.frame_start, rw.point_cache.frame_end = 1, 110
for fr in range(1, 111):
    sc.frame_set(fr)
dg = bpy.context.evaluated_depsgraph_get()
Ms = np.array([np.array(o.evaluated_get(dg).matrix_world) for o in obs])
Rg = Q[:, -1]
print("ПАЧКИ высоты", Ms[:, 2, 3].min().round(3), Ms[:, 2, 3].max().round(3), "край сумки", Rg[:, 2].min().round(3), Rg[:, 2].max().round(3), "вылетело", int(np.sum(Ms[:, 2, 3] < fz - 0.01) + np.sum(np.abs(Ms[:, 0, 3]) > 0.22)), flush=True)
np.savez(OUT, bag=Q, pile=Ms)

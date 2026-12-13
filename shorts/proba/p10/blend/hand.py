"""Кисть шефа одним куском: каркас из точек с толщиной (модификатор Skin) + сглаживание (Subsurf).
Лежит на столе ладонью вниз, пальцы чуть согнуты и касаются стола подушечками."""
import bpy, math
from mathutils import Vector


def hand(name, wrist, fwd, thumb_side, mat, top, s=1.0):
    """wrist — середина запястья (мир), fwd — направление пальцев (в плоскости стола),
    thumb_side: +1 большой палец влево от fwd (если смотреть сверху), -1 — вправо."""
    W = Vector(wrist)
    f = Vector((fwd[0], fwd[1], 0)).normalized()
    up = Vector((0, 0, 1))
    left = up.cross(f).normalized()          # «влево» от направления пальцев
    side = left * thumb_side                 # в сторону большого пальца
    V, E, R = [], [], []

    def add(p, r, parent=None):
        V.append(Vector(p)); R.append(r)
        i = len(V) - 1
        if parent is not None:
            E.append((parent, i))
        return i

    # предплечье → запястье → ладонь (ладонь чуть приподнята над столом)
    a0 = add(W - f * 0.05 * s + up * 0.004, (0.036 * s, 0.030 * s))
    w0 = add(W, (0.032 * s, 0.024 * s), a0)
    pc = add(W + f * 0.050 * s + up * 0.002, (0.040 * s, 0.017 * s), w0)
    # пальцы: (смещение к большому пальцу, длина, толщина)
    F = [(0.028, 0.074, 0.0096), (0.009, 0.082, 0.0100), (-0.010, 0.077, 0.0094), (-0.027, 0.060, 0.0084)]
    for off, ln, r in F:
        spread = math.radians(5) * (off / 0.03)
        d = (f * math.cos(spread) + side * math.sin(spread)).normalized()
        k = add(W + f * (0.098 - abs(off) * 0.22) * s + side * off * s + up * 0.006 * s, (r * 1.18 * s, r * 0.95 * s), pc)
        p = V[k].copy(); pitch = 0.0; prev = k
        for seg, bend, rr in ((0.46, -14, 0.94), (0.29, -38, 0.86), (0.25, -30, 0.76)):
            pitch += math.radians(bend)
            p = p + (d * math.cos(pitch) + up * math.sin(pitch)) * ln * seg * s
            prev = add(p, (r * rr * s, r * rr * 0.92 * s), prev)
    # большой палец от основания ладони, вбок-вперёд-вниз
    t0 = add(W + f * 0.032 * s + side * 0.027 * s - up * 0.002, (0.018 * s, 0.014 * s), w0)
    td = (f * 0.88 + side * 0.42).normalized()
    p = V[t0].copy(); prev = t0
    for seg, dz, rr in ((0.032, -0.006, 0.0122), (0.028, -0.006, 0.0110), (0.024, -0.004, 0.0098)):
        p = p + td * seg * s + up * dz * s
        prev = add(p, (rr * s, rr * 0.9 * s), prev)

    tips = [V[i] for i in range(len(V)) if i not in [e[0] for e in E] and i != 0]
    me = bpy.data.meshes.new(name)
    me.from_pydata([tuple(v) for v in V], E, [])
    ob = bpy.data.objects.new(name, me)
    bpy.context.scene.collection.objects.link(ob)
    sk = ob.modifiers.new('skin', 'SKIN')
    sk.use_smooth_shade = True
    sk.branch_smoothing = 0.6
    for i, r in enumerate(R):
        me.skin_vertices[0].data[i].radius = r
    me.skin_vertices[0].data[0].use_root = True
    sub = ob.modifiers.new('sub', 'SUBSURF'); sub.levels = 2; sub.render_levels = 3
    me.materials.append(mat)
    # опустить, чтобы подушечки касались стола
    deps = bpy.context.evaluated_depsgraph_get()
    ev = ob.evaluated_get(deps)
    zmin = min((ob.matrix_world @ v.co).z for v in ev.data.vertices)
    dz = (top + 0.0005) - zmin
    ob.location.z += dz
    nm = bpy.data.materials.get('nail') or None
    if nm is None:
        nm = bpy.data.materials.new('nail'); nm.use_nodes = True
        bb = nm.node_tree.nodes['Principled BSDF']
        bb.inputs['Base Color'].default_value = (0.80, 0.60, 0.55, 1); bb.inputs['Roughness'].default_value = 0.18
        bb.inputs['Coat Weight'].default_value = 0.6
    for t in tips:
        bpy.ops.mesh.primitive_uv_sphere_add(radius=1, segments=16, ring_count=10)
        n = bpy.context.object; n.name = 'nail'
        n.scale = (0.0068 * s, 0.0085 * s, 0.0022 * s)
        n.location = t + up * (0.0068 * s + dz) - f * 0.0035 * s
        n.rotation_euler = (0, 0, math.atan2(f.y, f.x) - math.pi / 2)
        n.data.materials.append(nm)
        for pg in n.data.polygons:
            pg.use_smooth = True
    return ob

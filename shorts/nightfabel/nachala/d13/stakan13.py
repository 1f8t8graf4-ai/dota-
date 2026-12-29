"""Свой стакан с виски: толстое дно, десять срезанных граней, напиток, лёд с трещинами, капли, подставка."""
from lyudi13 import *


def stekla():
    L = LIB
    L["steklo"] = glass("steklo", "f6fafc", 0.0, 1.52)
    m = L["viski"] = glass("viski", "c9700f", 0.0, 1.36)
    v = m.node_tree.nodes.new("ShaderNodeVolumeAbsorption")  # янтарь темнеет в глубине
    v.inputs["Color"].default_value = (*lin("f0961c"), 1)
    v.inputs["Density"].default_value = 17
    o = next(n for n in m.node_tree.nodes if n.type == "OUTPUT_MATERIAL")
    m.node_tree.links.new(v.outputs[0], o.inputs[1])
    g = next(n for n in m.node_tree.nodes if n.type == "BSDF_GLASS")
    g.inputs[0].default_value = (*lin("fbdca0"), 1)
    L["led"] = glass("led", "f4fafd", 0.02, 1.31, fine=0.012)
    L["led mut"] = M("led mut", c="f2f7fb", rough=0.5, trans=0.75, ior=1.2)
    L["kapli"] = glass("kapli", "f8fcff", 0.0, 1.33)


def vlaga(name="vlaga"):
    """Капля на коже, сукне и лаке: только блик и край, без преломления, иначе она темнеет."""
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    n, l = nt.nodes, nt.links.new
    n.clear()
    t, g, fr, mx, o = (n.new("ShaderNode" + k) for k in ("BsdfTransparent", "BsdfGlossy", "Fresnel", "MixShader", "OutputMaterial"))
    t.inputs[0].default_value = (0.90, 0.93, 0.97, 1)
    g.inputs["Roughness"].default_value = 0.03
    fr.inputs[0].default_value = 1.55
    l(fr.outputs[0], mx.inputs[0]), l(t.outputs[0], mx.inputs[1]), l(g.outputs[0], mx.inputs[2]), l(mx.outputs[0], o.inputs[0])
    LIB[name] = m
    return m


def stakan(x, y, z, r=0.0415, h=0.092, fill=0.40, gran=10, led=2, seed=2, turn=0.12, naklon=(0, 0)):
    L = LIB
    kit.group = "Stakan"
    n = 240

    def gr(a, k):  # срез граней: k — сила
        s = 2 * pi / gran
        d = (a + turn) % s - s / 2
        pl = cos(s / 2) / cos(d)
        return (1 - k) + k * min(1.0, pl * 1.028)

    out = [(0.0, 0, 0), (0.0, r * 0.74, 0), (0.0008, r * 0.80, 0.3), (0.003, r * 0.86, 0.8), (0.007, r * 0.885, 1), (0.016, r * 0.90, 1), (0.030, r * 0.92, 1), (0.046, r * 0.944, 1), (0.056, r * 0.958, 1), (0.060, r * 0.968, 0.7), (0.0625, r * 0.980, 0.25), (0.065, r * 0.984, 0), (0.078, r * 0.992, 0), (h - 0.0012, r, 0), (h - 0.0003, r * 0.992, 0)]
    dno = 0.0165
    vn = lambda q: r * (0.845 + 0.105 * ((q - dno) / (h - dno)) ** 0.8)  # внутренняя стенка
    inn = [(h, r * 0.975, 0), (h - 0.0004, vn(h) + 0.0004, 0)] + [(q, vn(q), 0) for q in np.linspace(h - 0.002, dno + 0.007, 9)] + [(dno + 0.0035, vn(dno) * 0.975, 0), (dno + 0.0012, vn(dno) * 0.90, 0), (dno + 0.0002, vn(dno) * 0.72, 0), (dno - 0.0004, vn(dno) * 0.4, 0), (dno - 0.0006, 0, 0)]
    rows = out + inn
    v, f = [], []
    for q, rr, k in rows:
        for j in range(n):
            a = 2 * pi * j / n
            t = rr * gr(a, k)
            v.append((x + t * cos(a), y + t * sin(a), z + q))
    for i in range(len(rows) - 1):
        for j in range(n):
            e = (j + 1) % n
            f.append((i * n + j, i * n + e, i * n + n + e, i * n + n + j))
    st = mesh("Stakan", L["steklo"], v, f, smooth=True)
    b = st.modifiers.new("e", "EDGE_SPLIT")
    b.split_angle = radians(24)
    lv = dno + fill * (h - dno)
    # напиток чуть заходит в стенку: между ними нет воздушной щели
    e_ = 0.0003
    p = [(dno - 0.0006 - e_, 0), (dno - 0.0004 - e_, vn(dno) * 0.4), (dno + 0.0002 - e_, vn(dno) * 0.72 + e_), (dno + 0.0012, vn(dno) * 0.90 + e_), (dno + 0.0035, vn(dno) * 0.975 + e_)]
    p += [(q, vn(q) + e_) for q in np.linspace(dno + 0.007, lv, 8)] + [(lv + 0.0012, vn(lv) + e_), (lv + 0.0004, vn(lv) - 0.0010), (lv, vn(lv) - 0.0026), (lv, 0)]
    v, f = [], []
    m = 96
    for q, rr in p:
        for j in range(m):
            a = 2 * pi * j / m
            v.append((x + rr * cos(a), y + rr * sin(a), z + q))
    for i in range(len(p) - 1):
        for j in range(m):
            e = (j + 1) % m
            f.append((i * m + j, i * m + e, i * m + m + e, i * m + m + j))
    mesh("Viski", L["viski"], v, f, smooth=True)
    # лёд
    rn = random.Random(seed)
    for k in range(led):
        a = 0.0285 - 0.002 * k
        R_ = Euler((rn.uniform(-0.45, 0.45), rn.uniform(-0.45, 0.45), rn.uniform(0, 3))).to_matrix()
        c = Vector((x + (k - (led - 1) / 2) * 0.026, y + (0.007 if k % 2 else -0.006), z + lv - 0.001 + 0.011 * k))
        bpy.ops.mesh.primitive_cube_add(size=a)
        o = bpy.context.object
        for cc in list(o.users_collection):
            cc.objects.unlink(o)
        layer(kit.place).objects.link(o)
        o.name = "Led"
        o.matrix_world = Matrix.Translation(c) @ R_.to_4x4()
        o.data.materials.append(L["led"])
        for t, u in (("BEVEL", dict(width=0.0045, segments=4)), ("SUBSURF", dict(levels=2, render_levels=2))):
            q = o.modifiers.new(t, t)
            for kk, vv in u.items():
                setattr(q, kk, vv)
        d = o.modifiers.new("d", "DISPLACE")
        tx = bpy.data.textures.new(f"led{k}", "CLOUDS")
        tx.noise_scale = 0.012
        d.texture, d.strength = tx, 0.0022
        o.data.polygons.foreach_set("use_smooth", [True] * len(o.data.polygons))
        for _ in range(16):  # пузырьки и трещины внутри
            q = c + R_ @ Vector([rn.gauss(0, a * 0.14) for _ in range(3)])
            bead(L["led mut"], q.x, q.y, q.z, rn.uniform(0.0002, 0.0008), 10)
    return lv


def podstavka(x, y, z, r=0.052):
    L = LIB
    kit.group = "Podstavka"
    lathe(L["cognac hide"], x, y, z, [(0, 0), (0, r - 0.0004), (0.0006, r), (0.0030, r), (0.0036, r - 0.0008), (0.0036, 0)], 96)
    pipe(L["strap"], [(x + (r - 0.0045) * cos(2 * pi * i / 120), y + (r - 0.0045) * sin(2 * pi * i / 120), z + 0.0037) for i in range(120)], 0.00045, 6, True)
    return z + 0.0036


def kaplya(m, p, n, r, vyt=1.0, niz=(0, 0, -1)):
    """Капля на поверхности: p — точка, n — нормаль, vyt — вытянутость вниз."""
    n = Vector(n).normalized()
    d = Vector(niz) - n * n.dot(Vector(niz))
    d = d.normalized() if d.length > 1e-3 else n.orthogonal().normalized()
    u = n.cross(d)
    v, f = [], []
    A_, B_ = 14, 6
    for i in range(B_ + 1):
        t = i / B_ * pi / 2
        for j in range(A_):
            a = 2 * pi * j / A_
            q = Vector(p) + (d * cos(a) * vyt * (1.25 if cos(a) > 0 else 1) + u * sin(a)) * r * cos(t) + n * (r * 0.42 * sin(t) - r * 0.04)
            v.append(tuple(q))
    for i in range(B_):
        for j in range(A_):
            f.append((i * A_ + j, i * A_ + (j + 1) % A_, (i + 1) * A_ + (j + 1) % A_, (i + 1) * A_ + j))
    a, b, c_ = (Vector(v[q]) for q in f[A_ * 2][:3])
    if (b - a).cross(c_ - a).dot((a + c_) / 2 - Vector(p)) < 0:  # грани наружу, иначе капля тёмная
        f = [q[::-1] for q in f]
    poly(m, v, f, smooth=True)

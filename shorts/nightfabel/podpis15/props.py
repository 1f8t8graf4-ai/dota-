"""Вещи пробы: стол, договор, перо, печать, кофе, три участка, домик, часы, календарь, папка.

Всё с нуля, размеры в метрах, верх кожаной подложки стола — z = 0.
"""
from look import *

TEX = POD + "/tex/"


def tex(n, **k):
    return picture(n, TEX + n + ".png", **k)


def group(name, objs, c=(0, 0, 0)):
    e = empty(name, c)
    for o in objs:
        o.parent = e
    return e


# ------------------------------------------------------------- стол
def desk(pad=(0.0, 0.06), size=(0.70, 0.56), top="74402a", dark="44210f", green="1f5f56", far=0.62):
    w = wood("mahogany", top, dark, (0.9, 2.6), 0.30, 0.45)
    box("top", w, (0, far - 0.75, -0.026), (2.4, 1.5, 0.044), 0.008, n=4)
    g = leather("pad", green)
    box("pad", g, (pad[0], pad[1], -0.002), (*size, 0.004), 0.0018)
    b = brass()
    a, d = size[0] / 2 - 0.014, size[1] / 2 - 0.014
    for x, y, sx, sy in ((0, d, 2 * a, 0.0014), (0, -d, 2 * a, 0.0014), (a, 0, 0.0014, 2 * d), (-a, 0, 0.0014, 2 * d)):
        box("inlay", b, (pad[0] + x, pad[1] + y, 0.0001), (sx, sy, 0.0004), 0)


def paperclip(m, c, rz):
    cu = bpy.data.curves.new("clip", "CURVE")
    cu.dimensions = "3D"
    cu.bevel_depth, cu.bevel_resolution = 0.0005, 2
    P = []
    for cx, cy, r, a0, a1 in ((0, 0.010, 0.0038, 0, 180), (0, -0.010, 0.0038, 180, 360), (0.0008, 0.007, 0.0030, 0, 180), (0.0008, -0.006, 0.0028, 180, 330)):
        for i in range(9):
            t = radians(a0 + (a1 - a0) * i / 8)
            P.append((cx + r * cos(t), cy + r * sin(t)))
    sp = cu.splines.new("POLY")
    sp.points.add(len(P) - 1)
    for p, q in zip(sp.points, P):
        p.co = (*q, 0, 1)
    cu.materials.append(m)
    o = link(bpy.data.objects.new("clip", cu))
    o.location, o.rotation_euler = c, (0, 0, rz)
    return o


# ------------------------------------------------------------- договор
A4 = (0.210, 0.297)


def contract(c=(0, 0, 0), rz=0.0, pages=4):
    """Стопка листов. Возвращает пустышку: её система — центр листа, X вправо, Y вверх листа."""
    e = empty("contract", c)
    e.rotation_euler = (0, 0, rz)
    w = mat("paper", "f3eee2", rough=0.8, spec=0.25)
    r = random.Random(3)
    for i in range(pages):
        o = sheet("p", w, *A4, (r.uniform(-0.0012, 0.0012), r.uniform(-0.0012, 0.0012), 0.0004 + i * 0.0004), parent=e, thick=0.0003)
        o.rotation_euler = (0, 0, r.uniform(-0.012, 0.012))
    m = tex("contract", rough=0.78)
    t = sheet("page", m, *A4, (0, 0, 0.0006 + pages * 0.0004), 24, 34, lambda u, v: (0, 0, 0.016 * max(0, (u + v * 0.9 - 1.45) / 0.45) ** 2), parent=e)
    e["z"] = 0.0006 + pages * 0.0004
    return e


# роспись: опорные точки в сантиметрах от начала линии подписи
SIGN = [(0.2, 0.3), (0.5, 1.2), (0.95, 2.35), (1.12, 2.5), (1.15, 1.6), (1.22, 0.75), (1.45, 0.75), (1.9, 1.7), (2.25, 2.45), (2.4, 2.35), (2.35, 1.3), (2.42, 0.35), (2.7, 0.2), (3.0, 0.7), (3.3, 1.15), (3.05, 1.2), (2.95, 0.65), (3.2, 0.3), (3.5, 0.65), (3.65, 1.05), (3.62, 0.5), (3.85, 0.3), (4.15, 0.8), (4.3, 1.15), (4.12, 0.7), (4.35, 0.3), (4.65, 0.7), (4.8, 1.0), (4.85, 0.45), (5.2, 0.35), (5.6, 0.95), (5.75, 1.25), (5.62, 0.6), (5.9, 0.3), (6.5, 0.75), (7.4, 1.35), (8.1, 1.15), (7.6, 0.35), (6.0, -0.35), (3.8, -0.55), (1.9, -0.25), (1.6, 0.05), (2.6, 0.1), (5.0, -0.25), (8.6, -0.15)]


def spline(P, n=12):
    P = np.array(P, "f8")
    P = np.vstack([2 * P[0] - P[1], P, 2 * P[-1] - P[-2]])
    out = []
    for i in range(1, len(P) - 2):
        a, b, c, d = P[i - 1 : i + 3]
        for k in range(n):
            t = k / n
            out.append(0.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t**3))
    out.append(P[-2])
    return np.array(out)


class Signature:
    """Чернильная линия; её видно ровно до кончика пера."""

    def __init__(self, parent, at, z, scale=0.0092):
        q = spline(SIGN) * scale
        self.p = np.column_stack([q[:, 0] + at[0], q[:, 1] + at[1], np.full(len(q), z)])
        l = np.r_[0, np.cumsum(np.linalg.norm(np.diff(self.p, axis=0), axis=1))]
        self.l = l / l[-1]
        cu = bpy.data.curves.new("ink", "CURVE")
        cu.dimensions = "3D"
        cu.bevel_depth, cu.bevel_resolution = 0.00050, 2
        cu.bevel_factor_mapping_end = "SPLINE"
        sp = cu.splines.new("POLY")
        sp.points.add(len(self.p) - 1)
        sd = random.Random(1)
        for i, (a, b) in enumerate(zip(sp.points, self.p)):
            a.co = (*b, 1)
            a.radius = 0.75 + 0.45 * (0.5 + 0.5 * sin(i * 0.23)) + sd.uniform(-0.04, 0.04)
        cu.materials.append(mat("ink", "10236e", rough=0.16, coat=0.5))
        self.o = link(bpy.data.objects.new("ink", cu))
        self.o.parent = parent
        self.cu = cu

    def at(self, k):
        return Vector([np.interp(k, self.l, self.p[:, i]) for i in range(3)])

    def key(self, k, f):
        self.cu.bevel_factor_end = max(0.0001, min(1, k))
        self.cu.keyframe_insert("bevel_factor_end", frame=f)


def pen():
    """Перьевая ручка. Начало — кончик пера, Z к хвосту."""
    e = empty("pen")
    b, k = brass(), mat("lacquer", "14161f", rough=0.10, coat=1.0)
    # само перо — изогнутая пластина с прорезью
    vs, fs = [], []
    n = 14
    for j in range(16):
        z = 0.0215 * j / 15
        w = 0.0003 + 0.0042 * min(1, z / 0.0135) ** 0.8 * (1 - 0.18 * max(0, (z - 0.0135) / 0.008))
        for i in range(n + 1):
            a = (i / n * 2 - 1) * min(1.25, w / 0.0040)
            r = 0.0040
            vs.append((r * sin(a), -r * cos(a) + 0.0040 - 0.0040 * min(1, z / 0.012), z))
    for j in range(15):
        for i in range(n):
            q = j * (n + 1) + i
            fs.append((q, q + 1, q + n + 2, q + n + 1))
    o = mesh("nib", vs, fs, b, sm=60)
    t = o.modifiers.new("t", "SOLIDIFY")
    t.thickness = 0.0005
    o.parent = e
    lathe("feed", k, [(0.0003, 0.004), (0.0014, 0.010), (0.0026, 0.0215)], (0, 0.0002, 0), 20, e)
    lathe("grip", k, [(0.0030, 0.0190), (0.0046, 0.0200), (0.0050, 0.0225), (0.0047, 0.0300), (0.0053, 0.0440), (0.0056, 0.0520)], n=40, parent=e)
    lathe("ring", b, [(0.0057, 0.0520), (0.0062, 0.0526), (0.0062, 0.0548), (0.0057, 0.0554)], n=40, parent=e)
    lathe("barrel", k, [(0.0060, 0.0554), (0.0064, 0.070), (0.0062, 0.100), (0.0052, 0.126), (0.0046, 0.132)], n=40, parent=e)
    lathe("ring2", b, [(0.0047, 0.132), (0.0052, 0.1326), (0.0052, 0.1350), (0.0046, 0.1356)], n=40, parent=e)
    lathe("end", k, [(0.0045, 0.1356), (0.0042, 0.142), (0.0026, 0.1452), (0.0001, 0.1460)], n=40, parent=e)
    return e


def stamp(base="b0662c", grip="8c2f1c", rubber="8e1a1c", wd=0.098, dp=0.044):
    """Печать. Начало — середина подошвы, Z вверх, длинная сторона по X. Хват на высоте 0,067."""
    e = empty("stamp")
    w = wood(f"stampwood {base}", base, "7a4018", (6, 14), 0.3, 0.5, True)
    g = wood(f"stampgrip {grip}", grip, "5a180e", (16, 4), 0.18, 0.9, True)
    box("rubber", mat(f"rubber {rubber}", rubber, rough=0.55), (0, 0, 0.0022), (wd - 0.004, dp - 0.004, 0.0044), 0.0008, parent=e)
    box("block", w, (0, 0, 0.0112), (wd, dp, 0.0136), 0.0028, parent=e, n=4)
    lathe("collar", brass(), [(0.0180, 0.0178), (0.0196, 0.0184), (0.0196, 0.0212), (0.0166, 0.0232), (0.0146, 0.0236)], parent=e)
    lathe("handle", g, [(0.0146, 0.0230), (0.0128, 0.0290), (0.0122, 0.0380), (0.0130, 0.0550), (0.0136, 0.0720), (0.0134, 0.0900), (0.0128, 0.1010), (0.0142, 0.1080), (0.0184, 0.1180), (0.0202, 0.1290), (0.0186, 0.1400), (0.0130, 0.1476), (0.0050, 0.1508), (0.0001, 0.1512)], parent=e, n=56)
    return e


def coffee(c=(0, 0, 0), tone="f6f1e8", s_=1.0):
    e = empty("coffee", c)
    p = mat(f"china {tone}", tone, rough=0.14, coat=0.8)
    lathe("saucer", p, [(0.024, 0), (0.026, 0.0012), (0.050, 0.0050), (0.066, 0.0106), (0.0672, 0.0114), (0.0660, 0.0122), (0.050, 0.0076), (0.030, 0.0050), (0.0001, 0.0046)], parent=e, n=72)
    cup = empty("cup", (0, 0, 0.0048), e)
    lathe("cupbody", p, [(0.020, 0), (0.0215, 0.0008), (0.0220, 0.0036), (0.0310, 0.0160), (0.0368, 0.0340), (0.0384, 0.0520), (0.0386, 0.0540), (0.0374, 0.0546), (0.0364, 0.0530), (0.0346, 0.0340), (0.0286, 0.0170), (0.0190, 0.0070), (0.0001, 0.0060)], parent=cup, n=72)
    bpy.ops.mesh.primitive_torus_add(major_radius=0.0135, minor_radius=0.0034, major_segments=40, minor_segments=14)
    h = bpy.context.object
    h.data.materials.append(p)
    h.data.transform(Matrix.Translation((0.0425, 0, 0.0310)) @ Matrix.Rotation(pi / 2, 4, "X") @ Matrix.Diagonal((1.0, 1.15, 0.9, 1)))
    smooth(h, 80)
    h.parent = cup

    def crema(t):
        tc = t.n("ShaderNodeTexCoord")
        g = t.n("ShaderNodeTexGradient", gradient_type="SPHERICAL")
        mp = t.n("ShaderNodeMapping")
        mp.inputs["Scale"].default_value = (27, 27, 27)
        no = t.n("ShaderNodeTexNoise", i_Scale=90.0, i_Detail=3.0)
        t.l(tc.outputs["Object"], mp.inputs[0])
        t.l(mp.outputs[0], g.inputs[0])
        t.l(tc.outputs["Object"], no.inputs[0])
        a = t.n("ShaderNodeMath", operation="ADD")
        q = t.n("ShaderNodeMath", operation="MULTIPLY", i_1=0.35)
        t.l(no.outputs["Fac"], q.inputs[0])
        t.l(g.outputs["Fac"], a.inputs[0])
        t.l(q.outputs[0], a.inputs[1])
        r = t.ramp(a.outputs[0], [(0.14, "c98a4a"), (0.34, "6a3416"), (0.60, "4a2110")])
        t.l(r, t.p.inputs["Base Color"])

    cof = lathe("liquid", mat("crema", "5a2a12", rough=0.12, coat=0.4, fn=crema), [(0.0001, -0.0006), (0.0358, -0.0006), (0.0358, 0), (0.0001, 0.0)], (0, 0, 0.0462), 56, cup)
    e.scale = (s_,) * 3
    return e, cup, cof


# ------------------------------------------------------------- участки
def rrect(w, d, r, n=14):
    P = []
    for cx, cy, a0 in ((w / 2 - r, d / 2 - r, 0), (-w / 2 + r, d / 2 - r, 90), (-w / 2 + r, -d / 2 + r, 180), (w / 2 - r, -d / 2 + r, 270)):
        for i in range(n):
            a = radians(a0 + 90 * i / (n - 1))
            P.append((cx + r * cos(a), cy + r * sin(a)))
    # равномерно по длине
    P = np.array(P + [P[0]])
    l = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]
    k = np.linspace(0, l[-1], 221)[:-1]
    return np.column_stack([np.interp(k, l, P[:, 0]), np.interp(k, l, P[:, 1])])


W, DP, HH = 0.156, 0.112, 0.024


def ground(name, c1, c2, sc=26):
    def f(t):
        t.l(t.ramp(t.img("clouds", 5.0), [(0.36, c2), (0.64, c1)]), t.p.inputs["Base Color"])
        t.bump(t.img("fuzz", 11.0), 0.0011, 0.6)

    return mat(name, c1, rough=0.9, spec=0.2, sheen=0.25, fn=f)


def soil():
    def f(t):
        tc = t.n("ShaderNodeTexCoord")
        x = t.n("ShaderNodeSeparateXYZ")
        t.l(tc.outputs["Object"], x.inputs[0])
        n = t.img("clouds", 7.0, box=True)
        m = t.n("ShaderNodeMath", operation="MULTIPLY_ADD", i_1=46.0, i_2=0.92)
        t.l(x.outputs["Z"], m.inputs[0])
        a = t.n("ShaderNodeMath", operation="MULTIPLY_ADD", i_1=0.45, i_2=-0.22)
        t.l(n, a.inputs[0])
        s2 = t.n("ShaderNodeMath", operation="ADD")
        t.l(m.outputs[0], s2.inputs[0])
        t.l(a.outputs[0], s2.inputs[1])
        t.l(t.ramp(s2.outputs[0], [(0.10, "7a4a2c"), (0.34, "9a6238"), (0.42, "6a3c22"), (0.72, "8a5430")]), t.p.inputs["Base Color"])

    return mat("soil", "8a5430", rough=0.92, spec=0.15, fn=f)


def land(name, c1="7fb23f", c2="5f9a34", seed=1):
    """Кусок земли: трава свисает с края, под ней слои почвы и камни. Верх — z = 0."""
    e = empty(name)
    r = random.Random(seed)
    P = rrect(W, DP, 0.014)
    n = len(P)
    nn = np.array([sum(sin(k * 2 * pi * i / n * m + p) * a for m, p, a in ((7, seed, 0.5), (17, 2.0 * seed, 0.35), (31, 0.7, 0.3))) for i, k in ((i, 1) for i in range(n))])

    def ring(k, z, dz=None, q=0.0):
        s = 1 - k / 0.05
        out = []
        for i, (x, y) in enumerate(P):
            l = math.hypot(x, y)
            out.append((x - x / l * k + q * nn[i] * x / l, y - y / l * k + q * nn[i] * y / l, z + (dz[i] if dz is not None else 0)))
        return out

    def loft(name, rings, m, cap0=True, cap1=True, sm=50):
        v = [p for q in rings for p in q]
        f = []
        for j in range(len(rings) - 1):
            for i in range(n):
                k = (i + 1) % n
                f.append((j * n + i, j * n + k, (j + 1) * n + k, (j + 1) * n + i))
        if cap0:
            f.append(tuple(range(n))[::-1])
        if cap1:
            f.append(tuple((len(rings) - 1) * n + i for i in range(n)))
        o = mesh(name, v, f, m, sm=sm)
        o.parent = e
        return o

    drip = np.minimum(0, nn * 0.0016 - 0.0008)
    loft("grass", [ring(0.0030, -0.0040), ring(0.0004, -0.0052, drip), ring(-0.0004, -0.0034, drip * 0.6), ring(0.0002, -0.0012), ring(0.0016, -0.0002), ring(0.0034, 0)], ground(f"grass {c1}", c1, c2))
    loft("soil", [ring(0.0060, -HH), ring(0.0034, -HH + 0.0012), ring(0.0026, -HH * 0.72, q=0.0005), ring(0.0032, -HH * 0.45, q=0.0007), ring(0.0022, -0.0040)], soil())
    st = mat("stone", "b8a894", rough=0.85)
    for i in range(16):
        k = r.randrange(n)
        x, y = P[k]
        o = blob("stone", st, (x * 0.985, y * 0.985, -r.uniform(0.010, HH - 0.004)), r.uniform(0.0016, 0.0034), (1, 1, 0.7), 1)
        o.parent = e
    return e


def blob(name, m, c, r, sc=(1, 1, 1), sub=2, parent=None):
    bm = bmesh.new()
    bmesh.ops.create_icosphere(bm, subdivisions=sub, radius=r)
    me = bpy.data.meshes.new(name)
    bm.to_mesh(me)
    bm.free()
    me.materials.append(m)
    me.polygons.foreach_set("use_smooth", [True] * len(me.polygons))
    o = link(bpy.data.objects.new(name, me))
    o.location, o.scale = c, sc
    if parent:
        o.parent = parent
    return o


def pine(p, c, h=0.024, m="2f7a4a"):
    g = mat(f"pine {m}", m, rough=0.8, sheen=0.3)
    lathe("tr", mat("bark", "6a4326", rough=0.9), [(0.0011, -0.001), (0.0009, h * 0.3)], c, 8, p)
    for i in range(3):
        k = 1 - i * 0.24
        z = h * (0.18 + 0.24 * i)
        lathe("pn", g, [(0.0001, z), (0.30 * h * k, z + 0.0004), (0.30 * h * k * 0.92, z + h * 0.05), (h * 0.03, z + h * 0.34), (0.0001, z + h * 0.36)], c, 14, p, 60)


def tree(p, c, h=0.022, m="6fae3c", r=None):
    r = r or random.Random(int(abs(c[0] * 1e4) + abs(c[1] * 1e4)))
    lathe("tr", mat("bark", "6a4326", rough=0.9), [(0.0014, -0.001), (0.0010, h * 0.5)], c, 8, p)
    g = mat(f"leaf {m}", m, rough=0.75, sheen=0.35)
    for i in range(4):
        blob("lf", g, (c[0] + r.uniform(-1, 1) * h * 0.13, c[1] + r.uniform(-1, 1) * h * 0.13, c[2] + h * (0.55 + 0.10 * i)), h * r.uniform(0.20, 0.27), sub=2, parent=p)


def sign(p, n, c):
    """Табличка с номером участка."""
    w = mat("post", "8a5a34", rough=0.8)
    e = empty(f"sign{n}", c, p)
    rod("post", w, (0, 0, -0.002), (0, 0, 0.026), 0.0011, 10, e)
    box("plate", mat("platew", "c8322a", rough=0.5), (0, 0, 0.034), (0.0215, 0.0022, 0.0215), 0.0010, parent=e)
    o = sheet("num", tex(f"n{n}", rough=0.5), 0.0200, 0.0200, (0, -0.00125, 0.034), parent=e)
    o.rotation_euler = (pi / 2, 0, 0)
    return e


def star(m, r, th, c, rot=(pi / 2, 0, 0), parent=None):
    P = []
    for i in range(10):
        a = pi / 2 + i * pi / 5
        q = r if i % 2 == 0 else r * 0.42
        P.append((q * cos(a), q * sin(a)))
    v = [(x, y, 0) for x, y in P] + [(0, 0, th)]
    f = [(i, (i + 1) % 10, 10) for i in range(10)] + [tuple(range(10))[::-1]]
    o = mesh("star", v, f, m)
    o.location, o.rotation_euler = c, rot
    if parent:
        o.parent = parent
    return o


def plot1():
    """Теплицы: дуги под плёнкой, грядки, красный трактор."""
    e = land("plot1", "86b844", "689f38", 1)
    w = mat("frame", "f4f6f4", rough=0.4)
    g = mat("film", "bfeaf0", rough=0.10, coat=0.6, alpha=0.30, spec=0.6)
    gl = mat("tomato leaf", "3f8f3a", rough=0.7)
    rd = mat("tomato", "e03a26", rough=0.35, coat=0.4)
    r = random.Random(2)
    n = 18
    for k in range(3):
        x0 = -0.047 + k * 0.047
        L, R = 0.050, 0.0190
        y0 = 0.020
        v, f = [], []
        for j in (0, 1):
            for i in range(n + 1):
                a = pi * i / n
                v.append((x0 + R * cos(a), y0 + (j - 0.5) * L, 0.0005 + R * 0.92 * sin(a)))
        for i in range(n):
            f.append((i, i + 1, n + 2 + i, n + 1 + i))
        f += [tuple(range(n + 1)), tuple(range(n + 1, 2 * n + 2))[::-1]]
        o = mesh("film", v, f, g, sm=40)
        o.parent = e
        for q in range(5):
            y = y0 + (q / 4 - 0.5) * L
            cu = bpy.data.curves.new("arc", "CURVE")
            cu.dimensions = "3D"
            cu.bevel_depth = 0.0007
            sp = cu.splines.new("POLY")
            sp.points.add(n)
            for i in range(n + 1):
                a = pi * i / n
                sp.points[i].co = (x0 + R * cos(a), y, 0.0005 + R * 0.92 * sin(a), 1)
            cu.materials.append(w)
            a = link(bpy.data.objects.new("arc", cu))
            a.parent = e
        rod("ridge", w, (x0, y0 - L / 2, R * 0.925), (x0, y0 + L / 2, R * 0.925), 0.0007, 8, e)
        for sx in (-1, 1):
            rod("rail", w, (x0 + sx * R, y0 - L / 2, 0.001), (x0 + sx * R, y0 + L / 2, 0.001), 0.0008, 8, e)
        for ix in range(3):
            for iy in range(7):
                p = (x0 + (ix - 1) * 0.0098 + r.uniform(-0.0008, 0.0008), y0 - 0.020 + iy * 0.0067, 0.0035)
                blob("pl", gl, p, 0.0037, (1, 1, 1.25), 1, e)
                if r.random() < 0.75:
                    blob("tm", rd, (p[0] + r.uniform(-0.002, 0.002), p[1] - 0.0028, p[2] + r.uniform(0, 0.0032)), 0.0015, sub=1, parent=e)
    br = mat("bed", "7a4b2b", rough=0.95)
    lt = mat("lettuce", "9fd04a", rough=0.7, sheen=0.3)
    for k in range(3):
        y = -0.0235 - k * 0.0095
        box("bed", br, (0.0, y, 0.0006), (0.128 - 0.004 * k, 0.0056, 0.0030), 0.0014, parent=e)
        for i in range(21):
            blob("lt", lt, (-0.060 + i * 0.006, y, 0.0028), 0.0021 + r.uniform(-0.0003, 0.0004), (1, 1, 0.75), 1, e)
    t = empty("tractor", (0, -0.0140, 0), e)
    red, dk = mat("tractor", "e2432a", rough=0.3, coat=0.6), mat("tyre", "20222a", rough=0.8)
    box("hood", red, (0.0052, 0, 0.0064), (0.0092, 0.0058, 0.0050), 0.0012, parent=t)
    box("cab", red, (-0.0034, 0, 0.0066), (0.0074, 0.0074, 0.0056), 0.0010, parent=t)
    box("glass", mat("cabglass", "9adcf0", rough=0.1, coat=0.8), (-0.0034, 0, 0.0114), (0.0064, 0.0066, 0.0050), 0.0008, parent=t)
    box("roof", red, (-0.0034, 0, 0.0144), (0.0080, 0.0080, 0.0012), 0.0005, parent=t)
    rod("pipe", dk, (0.0066, 0, 0.0086), (0.0066, 0, 0.0136), 0.0006, 8, t)
    wh = []
    for x, R, w2 in ((-0.0040, 0.0046, 0.0026), (0.0072, 0.0030, 0.0020)):
        for sy in (-1, 1):
            q = empty("wh", (x, sy * 0.0049, R), t)
            o = lathe("tyre", dk, [(0.0001, -w2 / 2), (R * 0.86, -w2 / 2), (R, -w2 * 0.3), (R, w2 * 0.3), (R * 0.86, w2 / 2), (0.0001, w2 / 2)], n=22, parent=q)
            o.rotation_euler = (pi / 2, 0, 0)
            o = lathe("hub", mat("hub", "f4c23a", rough=0.4), [(0.0001, -w2 * 0.56), (R * 0.5, -w2 * 0.56), (R * 0.5, w2 * 0.56), (0.0001, w2 * 0.56)], n=6, parent=q)
            o.rotation_euler = (pi / 2, 0, 0)
            wh.append((q, R))
    for c in ((-0.070, 0.047, 0), (0.070, 0.044, 0)):
        tree(e, c, 0.024)
    return dict(e=e, sign=sign(e, 1, (-0.057, -0.0480, 0)), tractor=t, wheels=wh)


def plot2():
    """Военная часть: забор, ворота со звёздами, вышка с прожектором, танк, радар."""
    e = land("plot2", "8f9f56", "77884a", 2)
    con, dk = mat("concrete", "c3c0b4", rough=0.9), mat("camo", "4f6b3a", rough=0.7)
    gr, red = mat("gate", "2f6a48", rough=0.5, coat=0.3), mat("redstar", "e0261e", rough=0.35, coat=0.5)
    wht = mat("whitep", "f4f1ea", rough=0.5)

    def fence(a, b, k):
        a, b = Vector(a), Vector(b)
        d = (b - a) / k
        for i in range(k):
            p = a + d * (i + 0.5)
            box("pan", con, (p.x, p.y, 0.0072), (d.length - 0.0012, 0.0020, 0.0144), 0.0006, (0, 0, math.atan2(d.y, d.x)), e)
            box("rom", mat("concrete2", "aeab9e", rough=0.9), (p.x, p.y, 0.0072), (d.length * 0.62, 0.0027, 0.0070), 0.0006, (0, 0, math.atan2(d.y, d.x)), e)
        for i in range(k + 1):
            p = a + d * i
            box("post", con, (p.x, p.y, 0.0082), (0.0026, 0.0030, 0.0164), 0.0005, None, e)

    fence((-0.071, -0.022, 0), (-0.021, -0.022, 0), 4)
    fence((0.021, -0.022, 0), (0.071, -0.022, 0), 4)
    fence((-0.071, -0.022, 0), (-0.071, 0.047, 0), 5)
    fence((0.071, -0.022, 0), (0.071, 0.047, 0), 5)
    # ворота
    for sx in (-1, 1):
        box("pil", con, (sx * 0.0195, -0.022, 0.0115), (0.0052, 0.0056, 0.0230), 0.0008, None, e)
        box("cap", wht, (sx * 0.0195, -0.022, 0.0236), (0.0066, 0.0070, 0.0016), 0.0004, None, e)
        box("leaf", gr, (sx * 0.0084, -0.0216, 0.0088), (0.0162, 0.0020, 0.0156), 0.0005, None, e)
        star(red, 0.0062, 0.0014, (sx * 0.0084, -0.0227, 0.0090), parent=e)
    road = mat("asphalt", "6f7178", rough=0.9)
    box("road", road, (0, -0.0385, 0.0003), (0.026, 0.031, 0.0010), 0.0004, None, e)
    # шлагбаум
    bar = empty("barrier", (0.0165, -0.0345, 0.0098), e)
    box("stand", mat("yellow", "f0b429", rough=0.5), (0.0175, -0.0345, 0.0052), (0.0048, 0.0048, 0.0104), 0.0008, None, e)
    for i in range(7):
        box("bar", red if i % 2 == 0 else wht, (-0.0026 - i * 0.0052, 0, 0), (0.0052, 0.0020, 0.0024), 0.0003, None, bar)
    box("cw", dk, (0.0040, 0, -0.0004), (0.0050, 0.0036, 0.0046), 0.0006, None, bar)
    # вышка
    tw = empty("tower", (-0.050, 0.026, 0), e)
    wd = mat("towerwood", "a87444", rough=0.8)
    for sx in (-1, 1):
        for sy in (-1, 1):
            rod("leg", wd, (sx * 0.0088, sy * 0.0088, 0), (sx * 0.0062, sy * 0.0062, 0.0270), 0.0011, 8, tw)
    for z0, z1 in ((0.004, 0.014), (0.014, 0.025)):
        rod("x", wd, (-0.0084, -0.0086, z0), (0.0072, -0.0074, z1), 0.0007, 6, tw)
        rod("x", wd, (0.0084, -0.0086, z0), (-0.0072, -0.0074, z1), 0.0007, 6, tw)
    box("fl", wd, (0, 0, 0.0278), (0.0190, 0.0190, 0.0018), 0.0004, None, tw)
    for x, y, sx, sy in ((0, -0.0088, 0.0186, 0.0012), (0, 0.0088, 0.0186, 0.0012), (-0.0088, 0, 0.0012, 0.0186), (0.0088, 0, 0.0012, 0.0186)):
        box("rl", gr, (x, y, 0.0320), (sx, sy, 0.0068), 0.0003, None, tw)
    for sx in (-1, 1):
        for sy in (-1, 1):
            rod("pp", wd, (sx * 0.0084, sy * 0.0084, 0.0286), (sx * 0.0084, sy * 0.0084, 0.0436), 0.0008, 8, tw)
    lathe("rf", mat("roofred", "b43a2a", rough=0.6), [(0.0150, 0.0432), (0.0152, 0.0442), (0.0001, 0.0530)], n=4, parent=tw, sm=10, rot=(0, 0, pi / 4))
    lamp = empty("lamp", (0.0, -0.0100, 0.0370), tw)
    o = lathe("spot", dk, [(0.0014, 0.0040), (0.0034, 0.0016), (0.0038, -0.0022), (0.0034, -0.0022)], n=20, parent=lamp)
    lathe("lens", mat("lens", "fff3c0", emit=9.0), [(0.0001, -0.0018), (0.0034, -0.0018), (0.0034, -0.0012), (0.0001, -0.0012)], n=20, parent=lamp)

    def beam(t):
        lp = t.n("ShaderNodeTexCoord")
        x = t.n("ShaderNodeSeparateXYZ")
        t.l(lp.outputs["UV"], x.inputs[0])
        p = t.n("ShaderNodeMath", operation="POWER", i_1=1.6)
        t.l(x.outputs["Y"], p.inputs[0])
        q = t.n("ShaderNodeMath", operation="MULTIPLY", i_1=0.42)
        t.l(p.outputs[0], q.inputs[0])
        t.l(q.outputs[0], t.p.inputs["Alpha"])

    v, uv, f = [], [], []
    for j in range(9):
        k = j / 8
        for i in range(24):
            a = 2 * pi * i / 24
            rr = 0.0034 + 0.0170 * k
            v.append((rr * cos(a), rr * sin(a), -0.0022 - 0.070 * k))
            uv.append((i / 24, 1 - k))
    for j in range(8):
        for i in range(24):
            q = (i + 1) % 24
            f.append((j * 24 + i, j * 24 + q, (j + 1) * 24 + q, (j + 1) * 24 + i))
    bm = mesh("beam", v, f, mat("beam", "fff0b0", emit=1.6, fn=beam), uv, sm=60)
    bm.parent = lamp
    bm.visible_shadow = False
    # танк
    tk = empty("tank", (0.034, 0.012, 0), e)
    arm = mat("armor", "5c7a3c", rough=0.45, coat=0.25)
    tr = mat("track", "2a2c30", rough=0.8)
    for sx in (-1, 1):
        box("track", tr, (sx * 0.0090, 0, 0.0036), (0.0052, 0.0290, 0.0070), 0.0030, None, tk, 4)
        for i in range(5):
            o = lathe("rl", arm, [(0.0001, 0), (0.0022, 0), (0.0022, 0.0010), (0.0001, 0.0010)], (sx * 0.0112, -0.0100 + i * 0.0050, 0.0034), 14, tk)
            o.rotation_euler = (0, sx * pi / 2, 0)
    box("hull", arm, (0, -0.0006, 0.0080), (0.0200, 0.0270, 0.0052), 0.0016, None, tk)
    tu = empty("turret", (0, 0.0010, 0.0106), tk)
    lathe("tur", arm, [(0.0082, 0), (0.0088, 0.0012), (0.0076, 0.0046), (0.0050, 0.0062), (0.0001, 0.0064)], n=32, parent=tu)
    gun = empty("gun", (0, -0.0070, 0.0030), tu)
    rod("barrel", arm, (0, 0, 0), (0, -0.0190, 0), 0.0011, 12, gun)
    rod("brake", arm, (0, -0.0186, 0), (0, -0.0222, 0), 0.0018, 12, gun)
    lathe("hatch", arm, [(0.0028, 0.0058), (0.0030, 0.0070), (0.0001, 0.0074)], (0.0022, 0.0012, 0), 18, tu)
    star(red, 0.0030, 0.0006, (0.0080, 0, 0.0026), (pi / 2, 0, pi / 2), tu)
    # радар
    rad = empty("radar", (0.006, 0.038, 0), e)
    rod("rp", con, (0, 0, 0), (0, 0, 0.0180), 0.0012, 10, rad)
    dish = empty("dish", (0, 0, 0.0186), rad)
    o = lathe("ds", wht, [(0.0001, 0), (0.0040, 0.0010), (0.0086, 0.0046), (0.0090, 0.0046), (0.0042, 0.0004), (0.0001, -0.0006)], (0, 0, 0.0030), 32, dish, 60)
    o.rotation_euler = (radians(62), 0, 0)
    rod("fd", red, (0, 0, 0.0030), (0, -0.0070, 0.0068), 0.0004, 6, dish)
    # казарма
    box("brk", mat("barrack", "e2d7b8", rough=0.8), (0.040, 0.043, 0.0060), (0.052, 0.013, 0.0120), 0.0008, None, e)
    box("brkr", mat("roofgr", "4d7a58", rough=0.6), (0.040, 0.043, 0.0132), (0.056, 0.017, 0.0026), 0.0010, None, e)
    for i in range(6):
        box("w", mat("winblue", "5fa8c8", rough=0.2, coat=0.6), (0.019 + i * 0.0084, 0.0364, 0.0068), (0.0040, 0.0006, 0.0044), 0, None, e)
    for c in ((-0.022, 0.046, 0), (-0.036, 0.048, 0), (-0.064, 0.047, 0)):
        pine(e, c, 0.028)
    return dict(e=e, sign=sign(e, 2, (-0.052, -0.0465, 0)), barrier=bar, lamp=lamp, turret=tu, gun=gun, dish=dish, tank=tk)


def cow(p, c, rz, spots=1):
    e = empty("cow", c, p)
    e.rotation_euler = (0, 0, rz)
    w, k, pk = mat("cowwhite", "fbf7ee", rough=0.6), mat("cowblack", "23242c", rough=0.6), mat("cowpink", "f0a494", rough=0.5)
    r = random.Random(spots)
    blob("body", w, (0, 0, 0.0092), 0.0058, (1.55, 0.92, 0.90), 3, e)
    for i in range(4):
        a, b = r.uniform(-0.8, 0.8), r.uniform(0.2, 2.9)
        blob("sp", k, (0.0072 * a, 0.0044 * cos(b), 0.0092 + 0.0044 * sin(b)), 0.0020 + r.uniform(0, 0.0008), (1.2, 0.72, 0.72), 2, e)
    for sx in (-1, 1):
        for sy in (-1, 1):
            rod("leg", w, (sx * 0.0056, sy * 0.0028, 0.0070), (sx * 0.0058, sy * 0.0028, 0.0012), 0.0013, 10, e)
            rod("hf", k, (sx * 0.0058, sy * 0.0028, 0.0014), (sx * 0.0058, sy * 0.0028, 0), 0.0015, 10, e)
    blob("ud", pk, (-0.0030, 0, 0.0052), 0.0020, sub=2, parent=e)
    rod("tail", w, (-0.0086, 0, 0.0106), (-0.0102, 0, 0.0052), 0.0005, 6, e)
    h = empty("head", (0.0078, 0, 0.0116), e)
    blob("nk", w, (0.0008, 0, 0.0004), 0.0030, (1.2, 0.9, 1), 2, h)
    blob("hd", w, (0.0044, 0, 0.0020), 0.0032, (1.15, 0.92, 1), 3, h)
    blob("mz", pk, (0.0076, 0, 0.0008), 0.0022, (0.95, 1.05, 0.85), 2, h)
    blob("pt", k, (0.0046, 0.0014, 0.0030), 0.0020, (1, 0.95, 1), 2, h)
    for sy in (-1, 1):
        blob("ey", mat("cowwh", "ffffff", rough=0.2), (0.0066, sy * 0.0015, 0.0034), 0.00085, sub=2, parent=h)
        blob("pu", mat("cowpu", "0c0c10", rough=0.1), (0.0073, sy * 0.0015, 0.0035), 0.00048, sub=2, parent=h)
        blob("er", k if sy > 0 else w, (0.0030, sy * 0.0036, 0.0036), 0.0013, (0.6, 1.4, 0.7), 2, h)
        rod("hr", mat("horn", "e8d8b0", rough=0.4), (0.0036, sy * 0.0014, 0.0048), (0.0038, sy * 0.0022, 0.0066), 0.0005, 8, h, 0.0002)
    return dict(e=e, head=h)


def plot3():
    """Ферма: красный коровник, силос, загон и три коровы."""
    e = land("plot3", "94c24a", "74ab3c", 3)
    red, wh, rf = mat("barnred", "d2402e", rough=0.6), mat("trim", "faf5ea", rough=0.5), mat("barnroof", "5a6272", rough=0.5, coat=0.2)
    L, w2 = 0.060, 0.034
    pr = [(-w2 / 2, 0), (-w2 / 2, 0.0150), (-w2 * 0.33, 0.0230), (0, 0.0282), (w2 * 0.33, 0.0230), (w2 / 2, 0.0150), (w2 / 2, 0)]
    v = [(x, y, z) for x in (-L / 2, L / 2) for y, z in pr]
    n = len(pr)
    f = [tuple(range(n)), tuple(range(n, 2 * n))[::-1]] + [(i, i + n, (i + 1) % n + n, (i + 1) % n) for i in range(n)]
    b = mesh("barn", v, f, red)
    b.parent = e
    b.location = (-0.018, 0.026, 0)
    bpy.context.view_layer.update()
    for (y0, z0), (y1, z1) in zip(pr[1:5], pr[2:6]):
        d = Vector((0, y1 - y0, z1 - z0))
        c = Vector((-0.018, 0.026 + (y0 + y1) / 2, (z0 + z1) / 2))
        nn = Vector((0, -d.z, d.y)).normalized()
        box("rf", rf, c + nn * 0.0009, (L + 0.006, d.length + 0.0016, 0.0018), 0.0004, (math.atan2(d.z, d.y), 0, 0), e)
    y = 0.026 - w2 / 2
    for x in (-0.034, -0.002):
        box("wn", wh, (x, y - 0.0004, 0.0092), (0.0076, 0.0012, 0.0066), 0.0003, None, e)
        box("wg", mat("winwarm", "ffd98a", rough=0.3, emit=0.6), (x, y - 0.0010, 0.0092), (0.0054, 0.0008, 0.0046), 0, None, e)
    box("dr", mat("barndoor", "b23222", rough=0.6), (-0.018, y - 0.0006, 0.0070), (0.0170, 0.0012, 0.0138), 0.0003, None, e)
    for sx in (-1, 1):
        rod("dx", wh, (-0.018 - sx * 0.0076, y - 0.0016, 0.0012), (-0.018 + sx * 0.0076, y - 0.0016, 0.0128), 0.0006, 6, e)
        box("dt", wh, (-0.018 + sx * 0.0084, y - 0.0012, 0.0070), (0.0014, 0.0014, 0.0144), 0.0002, None, e)
    box("dt", wh, (-0.018, y - 0.0012, 0.0140), (0.0184, 0.0014, 0.0014), 0.0002, None, e)
    st = mat("silo", "cfd8e0", rough=0.3, metal=0.55)
    lathe("silo", st, [(0.0092, 0)] + [(0.0092 + (0.0004 if i % 2 else 0), 0.0034 * i) for i in range(1, 11)] + [(0.0094, 0.0350), (0.0074, 0.0410), (0.0040, 0.0440), (0.0001, 0.0450)], (0.030, 0.034, 0), 36, e, 30)
    lathe("silo2", st, [(0.0072, 0)] + [(0.0072 + (0.0004 if i % 2 else 0), 0.0034 * i) for i in range(1, 8)] + [(0.0074, 0.0250), (0.0056, 0.0300), (0.0001, 0.0330)], (0.048, 0.030, 0), 32, e, 30)
    fw = mat("fencew", "f1e4c8", rough=0.7)
    xs = [-0.070 + i * 0.0127 for i in range(12)]
    for x in xs:
        box("fp", fw, (x, -0.046, 0.0048), (0.0018, 0.0018, 0.0096), 0.0004, None, e)
    for z in (0.0040, 0.0076):
        box("fr", fw, (0, -0.0470, z), (0.142, 0.0010, 0.0014), 0.0003, None, e)
    hay = mat("hay", "ecc04e", rough=0.9)
    for c, r0 in (((0.060, 0.002, 0.0052), 0.3), ((0.0665, 0.014, 0.0052), 0.9)):
        o = lathe("hay", hay, [(0.0001, -0.0044), (0.0046, -0.0044), (0.0052, -0.0036), (0.0052, 0.0036), (0.0046, 0.0044), (0.0001, 0.0044)], c, 26, e)
        o.rotation_euler = (pi / 2, 0, r0)
    cows = [cow(e, (-0.040, -0.020, 0), radians(-70), 1), cow(e, (0.002, -0.026, 0), radians(-108), 5), cow(e, (0.040, -0.017, 0), radians(-128), 9)]
    tree(e, (0.069, 0.044, 0), 0.026, "5f9f38")
    tree(e, (-0.066, 0.046, 0), 0.028, "7ab342")
    return dict(e=e, sign=sign(e, 3, (-0.057, -0.0360, 0)), cows=cows)


# ------------------------------------------------------------- домик
def house(name="house"):
    """Игрушечный домик по частям, чтобы мог развалиться. Начало — середина стен, X от большого пальца к указательному."""
    e = empty(name)
    wl, rf, tr = mat("hwall", "fff6e2", rough=0.45, coat=0.2), mat("hroof", "e4452c", rough=0.35, coat=0.4), mat("htrim", "2b6f86", rough=0.4, coat=0.3)
    gl = mat("hglass", "ffdf8a", rough=0.2, emit=0.9)
    X, Y, Z = 0.0340, 0.0300, 0.0190
    P = []

    def part(o, *kids):
        o.parent = e
        for k in kids:
            k.parent = o
        P.append(o)
        return o

    t = 0.0016
    # торцы с фронтоном
    for sx in (-1, 1):
        v = []
        for x in (0, -sx * t):
            v += [(x, -Y / 2, -Z / 2), (x, Y / 2, -Z / 2), (x, Y / 2, Z / 2), (x, 0, Z / 2 + 0.0125), (x, -Y / 2, Z / 2)]
        f = [(0, 1, 2, 3, 4), (9, 8, 7, 6, 5)] + [(i, i + 5, (i + 1) % 5 + 5, (i + 1) % 5) for i in range(5)]
        if sx > 0:
            pass
        o = mesh("gable", v, f, wl)
        bm = bmesh.new()
        bm.from_mesh(o.data)
        bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
        bm.to_mesh(o.data)
        bm.free()
        o.location = (sx * X / 2, 0, 0)
        w = lathe("rw", tr, [(0.0028, 0), (0.0030, 0.0004), (0.0028, 0.0008), (0.0001, 0.0008)], (sx * 0.0001, 0, Z / 2 + 0.0030), 20)
        w.rotation_euler = (0, sx * pi / 2, 0)
        part(o, w)
    for sy in (-1, 1):
        o = box("wall", wl, (0, sy * (Y / 2 - t / 2), 0), (X - 2 * t, t, Z), 0.0003)
        kids = []
        for sx in (-1, 1):
            if sy < 0 and sx > 0:
                kids += [box("door", tr, (0.0072, -0.0010, -0.0025), (0.0068, 0.0014, 0.0132), 0.0004), blob("knob", brass(), (0.0098, -0.0020, -0.0030), 0.0006)]
                continue
            kids += [box("wt", tr, (sx * 0.0076, sy * 0.0010, 0.0010), (0.0096, 0.0012, 0.0086), 0.0003), box("wg", gl, (sx * 0.0076, sy * 0.0014, 0.0010), (0.0076, 0.0010, 0.0066), 0), box("wx", tr, (sx * 0.0076, sy * 0.0018, 0.0010), (0.0008, 0.0008, 0.0066), 0), box("wx", tr, (sx * 0.0076, sy * 0.0018, 0.0010), (0.0076, 0.0008, 0.0008), 0)]
        part(o, *kids)
    a = math.atan2(0.0125, Y / 2)
    ln = math.hypot(0.0125, Y / 2) + 0.0040
    for sy in (-1, 1):
        o = box("roof", rf, (0, sy * (Y / 4 + 0.0010), Z / 2 + 0.00625 + 0.0002), (X - 0.0002, ln, 0.0022), 0.0006, (-sy * a, 0, 0))
        kids = [box("tl", rf, (0, sy * (-ln / 2 + 0.0035 + i * 0.0047), 0.0014), (X - 0.0006, 0.0013, 0.0010), 0.0004) for i in range(4)]
        part(o, *kids)
    o = box("chim", mat("brick", "b8593a", rough=0.8), (0.0080, 0.0060, Z / 2 + 0.0135), (0.0052, 0.0052, 0.0120), 0.0006)
    part(o, box("chc", wl, (0, 0, 0.0064), (0.0062, 0.0062, 0.0014), 0.0004))
    part(box("floor", mat("hfloor", "8fc24a", rough=0.8), (0, 0, -Z / 2 - 0.0006), (X, Y + 0.004, 0.0014), 0.0005))
    e["bottom"] = -Z / 2 - 0.0013
    return e, P


# ------------------------------------------------------------- перекидные часы
class Clock:
    """Цифры 3 2 1 0 на перекидных карточках. Лицо смотрит в -Y, начало — середина низа."""

    def __init__(self, seq="3210", body="f2a33a"):
        self.e = e = empty("clock")
        b = mat("clockbody", body, rough=0.25, coat=0.7)
        d = mat("clockdark", "17181f", rough=0.4)
        box("cb", b, (0, 0.030, 0.0830), (0.142, 0.070, 0.150), 0.016, parent=e, n=6)
        box("cw", d, (0, -0.0030, 0.0830), (0.118, 0.010, 0.126), 0.006, parent=e, n=4)
        for sx in (-1, 1):
            lathe("ft", d, [(0.009, 0), (0.0100, 0.0020), (0.0085, 0.010)], (sx * 0.045, 0.030, 0), 24, e)
        lathe("btn", mat("clockbtn", "e2432a", rough=0.25, coat=0.7), [(0.018, 0.156), (0.020, 0.158), (0.020, 0.166), (0.016, 0.171), (0.0001, 0.172)], (0, 0.030, 0), 40, e)
        self.w, self.h = 0.100, 0.0545
        zc = 0.0830
        self.hinge = -0.0140

        def card(n, up, y, par, back=False):
            w, h = self.w, self.h
            z0, z1 = (0.0006, h) if up else (-h, -0.0006)
            v = [(-w / 2, y, z0), (w / 2, y, z0), (w / 2, y, z1), (-w / 2, y, z1)]
            uv = [(0, 0.5), (1, 0.5), (1, 1), (0, 1)] if up else [(0, 0), (1, 0), (1, 0.5), (0, 0.5)]
            m = tex(f"d{n}", rough=0.45)
            if back:  # изнанка верхней карточки — нижняя половина следующей цифры
                v = [(w / 2, y, h), (-w / 2, y, h), (-w / 2, y, 0.0006), (w / 2, y, 0.0006)]
                uv = [(1, 0), (0, 0), (0, 0.5), (1, 0.5)]
            o = mesh("card", v, [(0, 1, 2, 3)], m, uv)
            o.parent = par
            return o

        base = empty("cards", (0, self.hinge, zc), e)
        k = len(seq) - 1
        card(seq[-1], True, 0.0046, base)
        card(seq[0], False, 0.0046, base)
        self.flaps = []
        for i in range(k):
            p = empty(f"flap{i}", (0, 0, 0), base)
            y = 0.0010 + i * 0.0012
            card(seq[i], True, y, p)
            card(seq[i + 1], None, y + 0.0004, p, True)
            self.flaps.append(p)
        rod("ax", brass(), (-self.w / 2 - 0.004, self.hinge + 0.004, zc), (self.w / 2 + 0.004, self.hinge + 0.004, zc), 0.0016, 12, e)

    def flip(self, i, k, f):
        """k от 0 до 1 — карточка падает вперёд и вниз."""
        key(self.flaps[i], f, rot=(pi * k, 0, 0))


# ------------------------------------------------------------- папка и календарь
class Folder:
    def __init__(self, c=(0, 0, 0), rz=0.0, w=0.228, h=0.318, page=True):
        self.e = e = empty("folder", c)
        e.rotation_euler = (0, 0, rz)
        r = mat("folderred", "b22c26", rough=0.5, coat=0.15)
        box("back", r, (0, 0, 0.0008), (w, h, 0.0016), 0.0006, parent=e)
        p = mat("paper", "f3eee2", rough=0.8, spec=0.25)
        q = random.Random(5)
        for i in range(6):
            o = box("pp", p, (q.uniform(-0.002, 0.002), q.uniform(-0.002, 0.002), 0.0024 + i * 0.0012), (0.210, 0.297, 0.0009), 0, (0, 0, q.uniform(-0.012, 0.012)), e)
        self.z = 0.0024 + 6 * 0.0012
        if page:
            sheet("page", tex("contract", rough=0.78), *A4, (0, 0, self.z), parent=e)
        self.hinge = empty("hinge", (-w / 2, 0, 0.0100), e)
        box("cov", r, (w / 2, 0, 0.0008), (w, h, 0.0016), 0.0006, parent=self.hinge)
        sheet("lab", tex("folder", rough=0.5), w - 0.001, h - 0.001, (w / 2, 0, 0.0017), parent=self.hinge)
        box("spine", r, (-w / 2 - 0.0002, 0, 0.0056), (0.0030, h, 0.0112), 0.0014, parent=e)
        self.top = 0.0100 + 0.0018


def calendar_page(n, w=0.105, h=0.129, nx=8, ny=12, bend=0.0):
    return sheet(f"cal{n}", tex(f"c{n:02d}", rough=0.75), w, h, nx=nx, ny=ny, fn=lambda u, v: (0, 0, bend * (v - 0.5) ** 2 + bend * 0.6 * sin(u * 2.4) * (1 - v)))

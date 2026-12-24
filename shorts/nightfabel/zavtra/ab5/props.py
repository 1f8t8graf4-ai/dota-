"""Предметы уровня билборда для пятисекундного начала «Завтра».

Что здесь лучше, чем в volume/: у каждой вещи скосы, швы, фурнитура и настоящий материал.
Кожа, ткань, асфальт и плитка — фото-текстуры Poly Haven (CC0, см. assets.py), остальное — кодом.
Координаты салона — как в volume/car.py: вперёд +X, влево +Y (водитель слева), вверх +Z.
"""

import bpy, bmesh, math, os, random, sys
from math import radians, sin, cos, pi
from mathutils import Vector, Matrix

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "volume"))
sys.path.insert(0, HERE)
import vol, money, car, assets
from vol import D, NB, material, simple, emissive, k2rgb, box, cyl, sphere, tube, obj


# ---------------------------------------------------------------- материалы

def ph_mat(name, key, scale=1.0, tint=(1, 1, 1), rough=(0.0, 1.0), bump=0.3, bump_dist=0.002, coat=0.0,
           coat_rough=0.3, sheen=0.0, spec=0.5, detail=None):
    """Материал из фото-текстуры Poly Haven. UV не нужны: проекция «коробкой» по координатам объекта.
    Рельеф — по яркости фото (поры кожи, трещины асфальта). detail(nb, P, base, rough, normal) может
    дорисовать поверх свой рисунок (стёжку, лужи) и вернуть новые base, rough, normal."""
    m, nb, out = material(name)
    tc = nb.new("ShaderNodeTexCoord")
    mp = nb.new("ShaderNodeMapping")
    nb.L.new(tc.outputs["Object"], mp.inputs["Vector"])
    mp.inputs["Scale"].default_value = (scale, scale, scale)

    def img(part, data=False):
        im = D.images.load(assets.tex(key, part), check_existing=True)
        if data:
            im.colorspace_settings.name = "Non-Color"
        t = nb.new("ShaderNodeTexImage", image=im)
        t.projection = "BOX"
        t.projection_blend = 0.3
        nb.L.new(mp.outputs[0], t.inputs["Vector"])
        return t

    d, r = img("diff"), img("rough", True)
    base = nb.vm("MULTIPLY", d.outputs["Color"], tint)
    rr = nb.add(rough[0], nb.mul(r.outputs["Color"], rough[1]))
    bw = nb.new("ShaderNodeRGBToBW")
    nb.L.new(d.outputs["Color"], bw.inputs[0])
    bp = nb.new("ShaderNodeBump")
    bp.inputs["Strength"].default_value = bump
    bp.inputs["Distance"].default_value = bump_dist
    nb.L.new(bw.outputs[0], bp.inputs["Height"])
    nrm = bp.outputs["Normal"]
    if detail:
        base, rr, nrm = detail(nb, tc.outputs["Object"], base, rr, nrm)
    s = nb.bsdf(base=base, rough=rr, normal=nrm, coat=coat, coat_rough=coat_rough, sheen=sheen, spec=spec)
    nb.L.new(s, out.inputs[0])
    return m


def quilt(cell=0.075, thread=(0.75, 0.62, 0.45), proj="seat"):
    """Стёжка ромбом: подушечки, швы и пунктир нитки (для кресел и вставки двери)."""
    def f(nb, P, base, rough, nrm):
        x, y, z = nb.sep(P)
        if proj == "door":      # вертикальная плоскость вдоль машины: X и Z
            a = nb.mul(nb.add(x, z), 1.0 / cell)
            b = nb.mul(nb.sub(x, z), 1.0 / cell)
        else:                   # подушки и спинки кресел
            a = nb.mul(nb.add(y, nb.add(x, z)), 1.0 / cell)
            b = nb.mul(nb.sub(y, nb.add(x, z)), 1.0 / cell)
        fa = nb.m("ABSOLUTE", nb.sub(nb.m("FRACT", a), 0.5))      # 0 в центре ромба, 0.5 на шве
        fb = nb.m("ABSOLUTE", nb.sub(nb.m("FRACT", b), 0.5))
        pa = nb.sub(1.0, nb.m("POWER", nb.mul(fa, 2.0), 2.0))
        pb = nb.sub(1.0, nb.m("POWER", nb.mul(fb, 2.0), 2.0))
        pillow = nb.m("SQRT", nb.mul(pa, pb))
        seam = nb.m("MAXIMUM", nb.smooth(0.44, 0.5, fa), nb.smooth(0.44, 0.5, fb))
        # пунктир вдоль шва: «бегущая» координата — вдоль другой оси ромба
        da = nb.lt(nb.m("FRACT", nb.mul(b, 9.0)), 0.55)
        db = nb.lt(nb.m("FRACT", nb.mul(a, 9.0)), 0.55)
        st_a = nb.mul(nb.smooth(0.405, 0.42, fa), nb.sub(1.0, nb.smooth(0.425, 0.44, fa)))
        st_b = nb.mul(nb.smooth(0.405, 0.42, fb), nb.sub(1.0, nb.smooth(0.425, 0.44, fb)))
        stitch = nb.m("MAXIMUM", nb.mul(st_a, da), nb.mul(st_b, db))
        shade = nb.add(0.55, nb.mul(pillow, 0.45))
        col = nb.scale(base, shade)
        col = nb.mixc(stitch, col, thread)
        bp = nb.new("ShaderNodeBump")
        bp.inputs["Strength"].default_value = 0.85
        bp.inputs["Distance"].default_value = 0.012
        nb.L.new(nb.sub(nb.mul(pillow, 1.0), nb.mul(stitch, 0.15)), bp.inputs["Height"])
        nb.L.new(nrm, bp.inputs["Normal"])
        rr = nb.add(rough, nb.mul(seam, 0.25))
        return col, rr, bp.outputs["Normal"]
    return f


def m_glass_water(name="Вода брызг"):
    m, nb, out = material(name)
    s = nb.bsdf(base=(0.9, 0.95, 1.0), rough=0.02, trans=1.0, ior=1.33)
    nb.L.new(s, out.inputs[0])
    return m


def m_cone(name, col, strength=0.9, fade=2.4):
    """Конус света фонаря в дожде: видно только камере, сцену не освещает."""
    m, nb, out = material(name)
    tc = nb.new("ShaderNodeTexCoord")
    gz = nb.sep(tc.outputs["Generated"])[2]                 # 0 внизу, 1 у плафона
    lw = nb.new("ShaderNodeLayerWeight")
    nb.put(lw.inputs["Blend"], 0.5)
    edge = nb.sub(1.0, lw.outputs["Facing"])                 # края конуса прозрачнее середины
    k = nb.mul(nb.m("POWER", gz, fade), nb.sub(1.0, nb.mul(edge, 0.85)))
    em = nb.new("ShaderNodeEmission")
    nb.put(em.inputs[0], col)
    nb.put(em.inputs[1], strength)
    tr = nb.new("ShaderNodeBsdfTransparent")
    add = nb.new("ShaderNodeAddShader")
    mx = nb.new("ShaderNodeMixShader")
    nb.L.new(k, mx.inputs[0])
    nb.L.new(tr.outputs[0], mx.inputs[1])
    nb.L.new(em.outputs[0], add.inputs[0])
    nb.L.new(tr.outputs[0], add.inputs[1])
    nb.L.new(add.outputs[0], mx.inputs[2])
    lp = nb.new("ShaderNodeLightPath")
    cam = nb.new("ShaderNodeMixShader")
    nb.L.new(lp.outputs["Is Camera Ray"], cam.inputs[0])
    nb.L.new(tr.outputs[0], cam.inputs[1])
    nb.L.new(mx.outputs[0], cam.inputs[2])
    nb.L.new(cam.outputs[0], out.inputs[0])
    m.cycles.emission_sampling = "NONE"
    return m


class Mats:
    def __init__(self):
        self.bag = ph_mat("Кожа сумки", "brown_leather", scale=2.6, tint=(0.95, 0.72, 0.55), rough=(0.12, 0.55),
                          bump=0.35, bump_dist=0.0015, coat=0.35, coat_rough=0.25, spec=0.55)
        self.lining = ph_mat("Подкладка", "quatrefoil_jacquard_fabric", scale=5.0, tint=(0.42, 0.3, 0.32),
                             rough=(0.45, 0.4), bump=0.6, bump_dist=0.0012, sheen=0.8, spec=0.3)
        self.seat = ph_mat("Кожа кресел", "fabric_leather_02", scale=1.6, tint=(0.62, 0.36, 0.2),
                           rough=(0.18, 0.4), bump=0.25, bump_dist=0.0015, coat=0.25, spec=0.5, detail=quilt())
        self.door = ph_mat("Кожа двери", "fabric_leather_02", scale=1.6, tint=(0.62, 0.36, 0.2),
                           rough=(0.18, 0.4), bump=0.25, bump_dist=0.0015, coat=0.25, spec=0.5,
                           detail=quilt(cell=0.06, proj="door"))
        self.seat_plain = ph_mat("Кожа гладкая", "fabric_leather_02", scale=1.6, tint=(0.62, 0.36, 0.2),
                                 rough=(0.18, 0.4), bump=0.25, bump_dist=0.0015, coat=0.25)
        self.soft = ph_mat("Мягкий пластик", "fabric_leather_02", scale=3.0, tint=(0.07, 0.065, 0.065),
                           rough=(0.35, 0.3), bump=0.4, bump_dist=0.001)
        self.thread = simple("Нитка", (0.78, 0.64, 0.45), rough=0.7)
        self.brass = simple("Латунь", (0.85, 0.62, 0.3), rough=0.22, metal=1.0)
        self.chrome = simple("Хром", (0.92, 0.92, 0.95), rough=0.06, metal=1.0)
        self.alu = simple("Алюминий шлифованный", (0.62, 0.62, 0.64), rough=0.28, metal=1.0)
        self.piano = simple("Чёрный лак", (0.01, 0.01, 0.012), rough=0.08, coat=1.0)
        self.tape = simple("Лента молнии", (0.03, 0.025, 0.022), rough=0.75)
        self.led = emissive("Подсветка кнопок", (1.0, 0.55, 0.18), 6.0)
        self.water = m_glass_water()


# ---------------------------------------------------------------- мелкая геометрия одним объектом

class Kit:
    """Много мелких деталей (зубцы молнии, стежки) — в одном меше: быстрее и для сцены, и для рендера."""

    def __init__(self, name, c, mat, bevel=0.0):
        self.name, self.c, self.mat, self.bevel = name, c, mat, bevel
        self.bm = bmesh.new()

    def box(self, center, x_dir, z_dir, sx, sy, sz):
        x = Vector(x_dir).normalized()
        z = Vector(z_dir)
        z = (z - x * z.dot(x)).normalized()
        y = z.cross(x)
        M = Matrix((
            (x.x * sx, y.x * sy, z.x * sz, center[0]),
            (x.y * sx, y.y * sy, z.y * sz, center[1]),
            (x.z * sx, y.z * sy, z.z * sz, center[2]),
            (0, 0, 0, 1)))
        bmesh.ops.create_cube(self.bm, size=1.0, matrix=M)

    def done(self, parent=None):
        me = D.meshes.new(self.name)
        self.bm.to_mesh(me)
        self.bm.free()
        me.materials.append(self.mat)
        o = obj(self.name, me, self.c)
        if self.bevel:
            b = o.modifiers.new("bev", "BEVEL")
            b.width = self.bevel
            b.segments = 2
        if parent:
            o.parent = parent
        return o


def ribbon(name, c, pts, nrms, width, thick, mat, bevel=0.0015, parent=None):
    """Плоский ремень по точкам: ширина поперёк пути в плоскости поверхности, толщина — по нормали."""
    bm = bmesh.new()
    rings = []
    n = len(pts)
    for i in range(n):
        p = Vector(pts[i])
        t = (Vector(pts[min(i + 1, n - 1)]) - Vector(pts[max(i - 1, 0)])).normalized()
        nn = Vector(nrms[i]).normalized()
        b = nn.cross(t).normalized()
        nn = t.cross(b).normalized()
        ring = [bm.verts.new(p + b * sx * width / 2 + nn * sz * thick) for sx, sz in ((-1, 0), (1, 0), (1, 1), (-1, 1))]
        rings.append(ring)
    for i in range(n - 1):
        a, b_ = rings[i], rings[i + 1]
        for k in range(4):
            bm.faces.new((a[k], a[(k + 1) % 4], b_[(k + 1) % 4], b_[k]))
    bm.faces.new(rings[0][::-1])
    bm.faces.new(rings[-1])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    me = D.meshes.new(name)
    bm.to_mesh(me)
    bm.free()
    me.materials.append(mat)
    o = obj(name, me, c)
    if bevel:
        bv = o.modifiers.new("bev", "BEVEL")
        bv.width = bevel
        bv.segments = 2
        for p in me.polygons:
            p.use_smooth = True
    if parent:
        o.parent = parent
    return o


def torus(name, c, R, r, mat, loc=(0, 0, 0), rot=(0, 0, 0), nu=28, nv=10):
    vs, fs = [], []
    for i in range(nu):
        a = 2 * pi * i / nu
        for j in range(nv):
            b = 2 * pi * j / nv
            vs.append(((R + r * cos(b)) * cos(a), (R + r * cos(b)) * sin(a), r * sin(b)))
    for i in range(nu):
        for j in range(nv):
            a0, a1 = i * nv, ((i + 1) % nu) * nv
            fs.append((a0 + j, a1 + j, a1 + (j + 1) % nv, a0 + (j + 1) % nv))
    o = vol.mesh_from(name, vs, fs, c, mat=mat, smooth=True, loc=loc)
    o.rotation_euler = rot
    return o


# ---------------------------------------------------------------- сумка

class BagShape:
    """Дорожная сумка, раскрытая сверху. u ∈ [-1, 1] — вдоль сумки, v ∈ [-1, 1] — по дуге от одного
    края раскрытия через дно к другому. S(u, v) — точка на коже (снаружи)."""

    def __init__(self, L=0.44, W=0.25, H=0.15, open_=1.0):
        self.L, self.W, self.H, self.open = L, W, H, open_

    def S(self, u, v):
        L, W, H = self.L, self.W, self.H
        r = (max(0.0, 1.0 - abs(u) ** 5)) ** 0.2                         # торцы скруглены
        ph = v * pi / 2
        ys = math.copysign(abs(sin(ph)) ** 0.42, ph)
        zs = abs(cos(ph)) ** 0.42
        y = W / 2 * r * ys
        z = H - H * (0.15 + 0.85 * r) * zs
        h = max(0.0, min(1.0, z / H))
        y *= 1.0 + 0.10 * sin(pi * h) * r                                 # бока выпирают
        y += math.copysign(1.0, v) * self.open * 0.035 * r * max(0.0, (h - 0.7) / 0.3) ** 2   # раскрыта
        z -= 0.018 * (1 - u * u) * abs(sin(ph)) ** 6                      # края провисают посередине
        return Vector((u * L / 2, y, z))

    def N(self, u, v, e=1e-3):
        du = self.S(min(u + e, 1), v) - self.S(max(u - e, -1), v)
        dv = self.S(u, min(v + e, 1)) - self.S(u, max(v - e, -1))
        n = du.cross(dv)
        if n.length < 1e-9:
            return Vector((0, 0, 1))
        n.normalize()
        p = self.S(u, v)
        # наружу: от оси сумки
        if n.dot(p - Vector((u * self.L / 2 * 0.5, 0, self.H * 0.55))) < 0:
            n = -n
        return n

    def P(self, u, v, off=0.0):
        return self.S(u, v) + self.N(u, v) * off


def bag(c, M, at, rot_z=0.0, parent=None, stacks=30, seed=7):
    """Кожаная сумка с деньгами. at — центр дна в координатах родителя."""
    rnd = random.Random(seed)
    g = vol.coll("Сумка 2", c)
    holder = D.objects.new("Сумка с деньгами 2", None)
    c.objects.link(holder)
    B = BagShape()
    # кожа: сетка по (u, v)
    nu, nv = 72, 44
    us = [-1 + 2 * i / (nu - 1) for i in range(nu)]
    vs_ = [-1 + 2 * j / (nv - 1) for j in range(nv)]
    verts, faces = [], []
    for u in us:
        for v in vs_:
            verts.append(tuple(B.S(u * 0.999, v)))
    for i in range(nu - 1):
        for j in range(nv - 1):
            a = i * nv + j
            faces.append((a, a + 1, a + nv + 1, a + nv))   # нормали наружу: снаружи кожа, внутри подкладка
    body = vol.mesh_from("Сумка 2", verts, faces, g, smooth=True)
    body.data.materials.append(M.bag)
    body.data.materials.append(M.lining)
    sol = body.modifiers.new("sol", "SOLIDIFY")
    sol.thickness = 0.007
    sol.offset = -1
    sol.material_offset = 1
    sol.material_offset_rim = 0
    body.modifiers.new("ws", "WEIGHTED_NORMAL")
    body.parent = holder

    # кант по краю раскрытия и по швам торцов
    for s in (-1, 1):
        pts = [B.P(u, s * 1.0, 0.002) for u in [-0.985 + 1.97 * k / 60 for k in range(61)]]
        tube("Кант", g, [tuple(p) for p in pts], 0.0055, M.bag).parent = holder
    for e in (-1, 1):
        pts = [B.P(e * 0.78, v, 0.003) for v in [-1 + 2 * k / 40 for k in range(41)]]
        tube("Кант торца", g, [tuple(p) for p in pts], 0.004, M.bag).parent = holder

    # молния: лента, зубцы, бегунок с язычком
    teeth = Kit("Зубцы молнии", g, M.brass, bevel=0.0004)
    for s in (-1, 1):
        tape_pts, tape_n = [], []
        for k in range(61):
            u = -0.95 + 1.9 * k / 60
            p = B.P(u, s * 0.995, 0.004)
            n = B.N(u, s * 0.995)
            tape_pts.append(tuple(p + Vector((0, -s * 0.004, 0.0))))
            tape_n.append(tuple(n))
        ribbon("Лента молнии", g, tape_pts, tape_n, 0.016, 0.0016, M.tape, bevel=0.0004, parent=holder)
        k = 0
        u = -0.94
        while u < 0.94:
            p = B.P(u, s * 0.995, 0.0065)
            t = B.S(u + 0.01, s * 0.995) - B.S(u - 0.01, s * 0.995)
            inward = Vector((0, -s, 0))
            teeth.box(p + inward * (0.006 + (0.0025 if k % 2 else 0)), t, B.N(u, s * 0.995), 0.0034, 0.0055, 0.0026)
            u += 0.0062 / (B.L / 2)
            k += 1
    teeth.done(holder)
    up, sp = 0.86, 1
    p = B.P(up, sp * 0.995, 0.01)
    t = (B.S(up + 0.01, sp) - B.S(up - 0.01, sp)).normalized()
    slider = box("Бегунок", g, tuple(p), (0.02, 0.012, 0.007), M.brass, bevel=0.002)
    slider.rotation_euler = t.to_track_quat("X", "Z").to_euler()
    slider.parent = holder
    pull = ribbon("Язычок", g, [tuple(p + Vector((0.008, 0.002, 0.003))), tuple(p + Vector((0.02, 0.022, -0.012))),
                                 tuple(p + Vector((0.028, 0.036, -0.03)))],
                  [(0, 1, 1), (0, 1, 0.6), (0, 1, 0.2)], 0.012, 0.0025, M.brass, bevel=0.0008, parent=holder)
    torus("Колечко", g, 0.004, 0.0012, M.brass, loc=tuple(p + Vector((0.006, 0.0, 0.004))),
          rot=(radians(90), 0, 0)).parent = holder

    # строчка: два ряда под краем и по торцам
    st = Kit("Строчка", g, M.thread)
    for s in (-1, 1):
        for vrow in (0.9, 0.82):
            u = -0.9
            while u < 0.9:
                p = B.P(u, s * vrow, 0.0012)
                t = B.S(u + 0.01, s * vrow) - B.S(u - 0.01, s * vrow)
                st.box(p, t, B.N(u, s * vrow), 0.0045, 0.0011, 0.0011)
                u += 0.0075 / (B.L / 2)
    for e in (-1, 1):
        for uu in (0.74, 0.82):
            v = -0.97
            while v < 0.97:
                p = B.P(e * uu, v, 0.0012)
                t = B.S(e * uu, v + 0.01) - B.S(e * uu, v - 0.01)
                st.box(p, t, B.N(e * uu, v), 0.0045, 0.0011, 0.0011)
                v += 0.0075 / (B.H + B.W / 2) * 2
    st.done(holder)

    # ручки: плоские ремни, лежат на боках, концы — в латунных полукольцах
    for s in (-1, 1):
        pts, nrm = [], []
        for k in range(25):
            t = k / 24
            u = -0.42 + 0.84 * t
            v = s * (0.8 - 0.42 * sin(pi * t))
            off = 0.008 + 0.018 * sin(pi * t)
            pts.append(tuple(B.P(u, v, off)))
            nrm.append(tuple(B.N(u, v)))
        ribbon("Ручка", g, pts, nrm, 0.028, 0.006, M.bag, parent=holder)
        rib_st = Kit("Строчка ручки", g, M.thread)
        for k in range(24):
            t = (k + 0.5) / 24
            u = -0.42 + 0.84 * t
            v = s * (0.8 - 0.42 * sin(pi * t))
            off = 0.008 + 0.018 * sin(pi * t) + 0.0062
            tg = B.S(u + 0.01, v) - B.S(u - 0.01, v)
            for side in (-1, 1):
                pp = B.P(u, v, off) + Vector((0, 0, side * 0.0105))
                rib_st.box(pp, tg, B.N(u, v), 0.006, 0.001, 0.001)
        rib_st.done(holder)
        for e in (-1, 1):
            u = e * 0.45
            p = B.P(u, s * 0.82, 0.01)
            torus("Полукольцо", g, 0.011, 0.0022, M.brass, loc=tuple(p),
                  rot=(0, radians(90), 0)).parent = holder
            tab = box("Хлястик", g, tuple(B.P(u, s * 0.76, 0.004)), (0.026, 0.004, 0.03), M.bag, bevel=0.002)
            n = B.N(u, s * 0.76)
            tab.rotation_euler = n.to_track_quat("Y", "Z").to_euler()
            tab.parent = holder
    # табличка на боку
    pl_p = B.P(0.0, -0.55, 0.002)
    plate = box("Табличка", g, tuple(pl_p), (0.05, 0.003, 0.018), M.brass, bevel=0.0012)
    plate.rotation_euler = B.N(0.0, -0.55).to_track_quat("-Y", "Z").to_euler()
    plate.parent = holder

    # деньги: пачки плотно на дне, сверху — вразнобой, несколько выглядывают за край
    top, edge, band = m_bill_top2(), money.m_bill_edge(), money.m_band()
    proto = money.stack_proto(top, edge, band)
    BW, BL, BT = money.BW, money.BL, money.BT
    k = 0
    z0 = 0.03
    for layer in range(3):
        for i in (-1, 1):
            for j in (-1, 0, 1):
                if k >= stacks - 8:
                    break
                x = i * (BW / 2 + 0.005) + rnd.uniform(-0.006, 0.006)
                y = j * (BL + 0.006) + rnd.uniform(-0.004, 0.004)
                z = z0 + layer * BT * 1.05
                e = vol.group_instance(proto, f"Пачка 2 {k}", g, (x, y, z),
                                       (rnd.uniform(-0.03, 0.03), rnd.uniform(-0.03, 0.03), rnd.uniform(-0.06, 0.06)))
                e.parent = holder
                k += 1
    n = 0
    tops = [(-0.1, -0.03, 0.55, 0.12, -0.05), (0.08, 0.05, -0.35, -0.08, 0.1), (0.0, -0.06, 0.15, 0.05, 0.22),
            (-0.03, 0.07, -0.8, 0.0, -0.15), (0.12, -0.05, 0.9, 0.18, 0.0), (-0.13, 0.04, 1.3, -0.12, 0.08),
            (0.05, 0.0, 0.05, 0.0, 0.32), (-0.06, -0.01, -0.25, 0.1, 0.12)]
    while k < stacks:
        x, y, rz, rx, ry = tops[n % len(tops)]
        z = z0 + 3 * BT * 1.05 + 0.002 + (n % 3) * BT * 0.9
        e = vol.group_instance(proto, f"Сверху 2 {n}", g, (x, y, z), (rx, ry, rz))
        e.parent = holder
        k += 1
        n += 1
    # пара купюр отдельно: веером на пачках
    bill = loose_bill(g, top)
    for i, (x, y, rz) in enumerate(((0.02, 0.03, 0.4), (0.06, 0.05, 0.75), (-0.09, -0.05, -0.5))):
        b = vol.instance(bill, f"Купюра {i}", g, (x, y, z0 + 5 * BT + 0.004 + i * 0.002), (0.0, rnd.uniform(-0.15, 0.15), rz))
        b.parent = holder
    bill.hide_render = True
    bill.hide_viewport = True

    if parent:
        holder.parent = parent
        holder.matrix_parent_inverse.identity()
    holder.location = at
    holder.rotation_euler = (0, 0, rot_z)
    return holder


def m_bill_top2():
    """Купюра ярче и зеленее, чем в volume/: на тёмной подкладке пачки читаются с первого взгляда."""
    m, nb, out = material("Купюра 2")
    img = D.images.load(os.path.join(HERE, "..", "volume", "tex", "bill100.jpg"), check_existing=True)
    tx = nb.new("ShaderNodeTexImage", image=img)
    uv = nb.new("ShaderNodeUVMap")
    nb.L.new(uv.outputs[0], tx.inputs[0])
    rnd, _, _ = nb.objinfo()
    col = nb.scale(tx.outputs["Color"], nb.add(0.78, nb.mul(rnd, 0.1)))
    col = nb.vm("MULTIPLY", col, (0.72, 1.0, 0.74))
    s = nb.bsdf(base=col, rough=0.55, spec=0.4, sheen=0.3)
    nb.L.new(s, out.inputs[0])
    return m


def loose_bill(c, mat):
    """Одна купюра с изгибом."""
    bm = bmesh.new()
    nx, ny = 12, 4
    BW, BL = money.BW, money.BL
    uvl = bm.loops.layers.uv.new("UVMap")
    vs = {}
    for i in range(nx + 1):
        for j in range(ny + 1):
            x = (i / nx - 0.5) * BW
            y = (j / ny - 0.5) * BL
            z = 0.012 * (i / nx) ** 2 + 0.002 * sin(pi * j / ny)
            vs[i, j] = bm.verts.new((x, y, z))
    for i in range(nx):
        for j in range(ny):
            f = bm.faces.new((vs[i, j], vs[i + 1, j], vs[i + 1, j + 1], vs[i, j + 1]))
            for lp, (a, b) in zip(f.loops, ((i, j), (i + 1, j), (i + 1, j + 1), (i, j + 1))):
                lp[uvl].uv = (a / nx, b / ny)
    me = D.meshes.new("Купюра")
    bm.to_mesh(me)
    bm.free()
    me.materials.append(mat)
    o = obj("Купюра", me, c)
    s = o.modifiers.new("sol", "SOLIDIFY")
    s.thickness = 0.0003
    for p in me.polygons:
        p.use_smooth = True
    return o


# ---------------------------------------------------------------- салон: дверь водителя, плафон

def door_card(c, root, M, s=1):
    """Обшивка двери водителя: вставка со стёжкой, подлокотник с блоком кнопок, хромовая ручка,
    динамик, накладка из алюминия. Всё на внутренней стороне двери (y ≈ 0.76)."""
    g = vol.coll("Дверь водителя", c)
    yi = s * 0.755
    parts = []
    # верхний валик подоконника
    parts.append(box("Валик", g, (-0.25, s * 0.73, 0.84), (1.55, 0.07, 0.07), M.soft, bevel=0.025, seg=3))
    # вставка со стёжкой
    ins = box("Вставка", g, (0.0, yi - s * 0.012, 0.58), (1.05, 0.03, 0.22), M.door, bevel=0.012, seg=3)
    parts.append(ins)
    # алюминиевая накладка над вставкой
    parts.append(box("Накладка", g, (0.0, yi - s * 0.03, 0.805), (1.1, 0.012, 0.018), M.alu, bevel=0.003))
    # подлокотник с блоком стеклоподъёмников
    arm = box("Подлокотник", g, (-0.18, s * 0.69, 0.62), (0.52, 0.11, 0.06), M.seat_plain, bevel=0.02, seg=3)
    parts.append(arm)
    pod = box("Блок кнопок", g, (-0.05, s * 0.675, 0.68), (0.17, 0.07, 0.014), M.piano, bevel=0.004)
    parts.append(pod)
    for i in range(4):
        bx = -0.11 + i * 0.04
        parts.append(box("Кнопка", g, (bx, s * 0.675, 0.694), (0.028, 0.032, 0.012), M.piano, bevel=0.003))
        parts.append(box("Ободок", g, (bx, s * 0.675, 0.693), (0.031, 0.035, 0.004), M.chrome, bevel=0.0012))
        parts.append(box("Светодиод", g, (bx + 0.009, s * 0.675, 0.7065), (0.004, 0.004, 0.0012), M.led))
    # ручка открывания в нише
    parts.append(box("Ниша ручки", g, (0.38, yi - s * 0.004, 0.73), (0.15, 0.02, 0.045), M.piano, bevel=0.008))
    lever = box("Ручка", g, (0.38, yi - s * 0.018, 0.73), (0.12, 0.018, 0.02), M.chrome, bevel=0.007, seg=3)
    parts.append(lever)
    # динамик: решётка в хромовом кольце
    spk = cyl("Динамик", g, (0.45, yi - s * 0.012, 0.45), 0.075, 0.012, M.piano, verts=40, rot=(radians(90 * s), 0, 0))
    parts.append(spk)
    parts.append(torus("Кольцо динамика", g, 0.077, 0.004, M.chrome, loc=(0.45, yi - s * 0.02, 0.45),
                       rot=(radians(90), 0, 0)))
    # кнопка блокировки
    parts.append(cyl("Штырёк", g, (-0.85, s * 0.73, 0.875), 0.007, 0.03, M.chrome, verts=12))
    for o in g.objects:
        if o.parent is None:
            o.parent = root
            o.matrix_parent_inverse.identity()
    return g


def dome_light(c, root, at=(-0.95, 0.0, 1.335), energy=6.0):
    """Плафон над задним рядом: тёплый, виден в кадре, светит на сумку."""
    g = vol.coll("Плафон", c)
    lens = box("Плафон", g, at, (0.16, 0.07, 0.012), emissive("Плафон", k2rgb(2900), 12.0), bevel=0.004)
    rim = box("Рамка плафона", g, (at[0], at[1], at[2] + 0.004), (0.18, 0.09, 0.01), simple("Рамка", (0.05, 0.05, 0.05), rough=0.4), bevel=0.004)
    ld = D.lights.new("Плафон", "AREA")
    ld.energy = energy
    ld.color = k2rgb(2900)
    ld.shape = "RECTANGLE"
    ld.size, ld.size_y = 0.16, 0.07
    lo = obj("Свет плафона", ld, g, (at[0], at[1], at[2] - 0.01))
    lo.rotation_euler = (0, 0, 0)       # смотрит вниз (-Z)
    for o in (lens, rim, lo):
        o.parent = root
        o.matrix_parent_inverse.identity()
    return lo


# ---------------------------------------------------------------- улица: модели Poly Haven, конусы, брызги

def ph_model(name, c, loc, rot_z=0.0, scale=1.0):
    """Модель Poly Haven (glTF) в коллекцию c. Возвращает корневые объекты."""
    before = set(D.objects)
    bpy.ops.import_scene.gltf(filepath=assets.model(name))
    new = [o for o in D.objects if o not in before]
    for o in new:
        for cc in list(o.users_collection):
            cc.objects.unlink(o)
        c.objects.link(o)
    roots = [o for o in new if o.parent is None]
    for r in roots:
        r.location = loc
        r.rotation_euler = (0, 0, rot_z)
        r.scale = (scale, scale, scale)
    return roots


def lamp_cones(c, M, lamps_xy, col, h=10.7, r=3.2):
    mat = m_cone("Конус фонаря", col, strength=0.11)
    proto = vol.cone("Конус", c, (0, 0, 0), r, 0.25, h, mat, verts=32)
    proto.hide_render = True
    proto.hide_viewport = True
    out = []
    for (x, y) in lamps_xy:
        out.append(vol.instance(proto, "Конус света", c, (x, y, 0.0)))
    return out


def spray(c, M, emit, t0, t1, fps, n=260, seed=5, back=(0, -1, 0)):
    """Брызги из-под колеса: капли летят назад и вверх по параболе и пропадают на асфальте.
    emit(t) → (точка контакта колеса, скорость машины)."""
    rnd = random.Random(seed)
    me = D.meshes.new("Капля")
    bm = bmesh.new()
    bmesh.ops.create_icosphere(bm, subdivisions=1, radius=1.0)
    bm.to_mesh(me)
    bm.free()
    me.materials.append(M.water)
    for p in me.polygons:
        p.use_smooth = True
    drops = []
    bv = Vector(back).normalized()
    for i in range(n):
        ts = t0 + (t1 - t0) * (i / n) ** 1.3 + rnd.uniform(-0.01, 0.01)
        p0, vcar = emit(ts)
        # скорость капли: назад относительно земли, вверх, чуть в стороны; сильнее в начале пробуксовки
        k = 1.0 - 0.6 * (ts - t0) / (t1 - t0)
        v = bv * rnd.uniform(2.5, 7.5) * k + Vector((rnd.uniform(-0.9, 0.9), 0, 0)) + Vector((0, 0, rnd.uniform(0.6, 3.2) * k))
        v += Vector((0, vcar, 0)) * 0.3
        rad = rnd.uniform(0.005, 0.016)
        o = obj(f"Капля {i}", me, c)
        o.scale = (0, 0, 0)
        f_s = int(math.floor(ts * fps)) + 1
        o.keyframe_insert("scale", frame=max(1, f_s - 1))
        life = 0.0
        f = f_s
        while True:
            tt = (f - 1) / fps - ts
            if tt < 0:
                f += 1
                continue
            p = p0 + v * tt + Vector((0, 0, -4.9 * tt * tt))
            o.location = p
            o.keyframe_insert("location", frame=f)
            if f == f_s or (f - f_s) < 2:
                sc_ = rad
                stretch = 1.0 + 0.004 * v.length * fps * 0.25
                o.scale = (rad, rad * stretch, rad)
                o.keyframe_insert("scale", frame=f)
            if p.z < 0.0 or tt > 0.9:
                o.scale = (0, 0, 0)
                o.keyframe_insert("scale", frame=f)
                break
            f += 1
        drops.append(o)
    return drops


# ---------------------------------------------------------------- небо «синий час»

def sky_bluehour(sc, hdri_name="modern_evening_street", hdri_strength=0.55, strength=1.0):
    """Небо в камере — свой градиент синего часа; отражения и общий свет — от HDRI Poly Haven.
    Камера HDRI не видит (Light Path → Is Camera Ray)."""
    w = D.worlds.new("Синий час")
    sc.world = w
    w.use_nodes = True
    nt = w.node_tree
    nt.nodes.clear()
    nb = NB(nt)
    out = nb.new("ShaderNodeOutputWorld")
    tc = nb.new("ShaderNodeTexCoord")
    dz = nb.sep(tc.outputs["Generated"])[2]
    h = nb.m("MAXIMUM", dz, 0.0)
    col = nb.ramp(h, [(0.0, (0.30, 0.17, 0.12)), (0.035, (0.13, 0.13, 0.22)), (0.12, (0.045, 0.075, 0.19)),
                      (0.4, (0.012, 0.028, 0.09)), (1.0, (0.006, 0.012, 0.045))])
    cl, _ = nb.noise(nb.vm("MULTIPLY", tc.outputs["Generated"], (1, 1, 3.0)), scale=2.2, detail=6, rough=0.6)
    clouds = nb.smooth(0.45, 0.75, cl)
    lit = nb.rng(h, 0.0, 0.45, 1.0, 0.15)
    col = nb.mixc(nb.mul(clouds, nb.mul(lit, 0.55)), col, (0.16, 0.12, 0.16))
    bg = nb.new("ShaderNodeBackground")
    nb.put(bg.inputs[0], col)
    nb.put(bg.inputs[1], strength)
    env = nb.new("ShaderNodeTexEnvironment")
    env.image = D.images.load(assets.hdri(hdri_name), check_existing=True)
    bg2 = nb.new("ShaderNodeBackground")
    nb.L.new(env.outputs[0], bg2.inputs[0])
    nb.put(bg2.inputs[1], hdri_strength)
    lp = nb.new("ShaderNodeLightPath")
    mx = nb.new("ShaderNodeMixShader")
    nb.L.new(lp.outputs["Is Camera Ray"], mx.inputs[0])
    nb.L.new(bg2.outputs[0], mx.inputs[1])
    nb.L.new(bg.outputs[0], mx.inputs[2])
    nb.L.new(mx.outputs[0], out.inputs[0])
    return w

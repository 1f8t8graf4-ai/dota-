"""Салон машины Макса и стёкла с каплями.

Кузов — модель noir/coach.py (своя, построена кодом). Салона в ней нет, поэтому
здесь сиденья, руль, панель, обшивка дверей и потолок. Всё в координатах машины:
вперёд +X, влево +Y (водитель слева), вверх +Z.
"""

import bpy, math
from math import radians
from mathutils import Vector
import vol
from vol import D, NB, material, simple, emissive, k2rgb, box, cyl, sphere, tube, obj


def m_leather(name, col, rough=0.42):
    m, nb, out = material(name)
    P, _ = nb.geo()
    tc = nb.new("ShaderNodeTexCoord")
    pores, _ = nb.noise(tc.outputs["Object"], scale=220, detail=2, rough=0.6)
    wr, _ = nb.noise(tc.outputs["Object"], scale=9, detail=5, rough=0.65)
    bump = nb.new("ShaderNodeBump")
    nb.put(bump.inputs["Strength"], 0.25)
    nb.put(bump.inputs["Distance"], 0.003)
    nb.put(bump.inputs["Height"], nb.add(nb.mul(pores, 0.4), nb.mul(wr, 0.6)))
    base = nb.scale(col, nb.add(0.8, nb.mul(wr, 0.35)))
    s = nb.bsdf(base=base, rough=nb.add(rough, nb.mul(wr, 0.12)), normal=bump.outputs["Normal"],
                coat=0.15, coat_rough=0.35, spec=0.5)
    nb.L.new(s, out.inputs[0])
    return m


def m_glass_rain(name="Стекло с каплями", tint=(0.92, 0.95, 0.97), drops=1.0, dark=0.0):
    """Стекло: капли — бугорки нормали по ячейкам Вороного, часть ячеек пустые."""
    m, nb, out = material(name)
    tc = nb.new("ShaderNodeTexCoord")
    P = tc.outputs["Object"]
    vor = nb.new("ShaderNodeTexVoronoi", feature="F1")
    nb.put(vor.inputs["Vector"], P)
    nb.put(vor.inputs["Scale"], 46.0)
    nb.put(vor.inputs["Randomness"], 1.0)
    rc = nb.sep(vor.outputs["Color"])[0]
    has = nb.lt(rc, 0.42 * drops)
    r = nb.mul(nb.add(0.16, nb.mul(nb.sep(vor.outputs["Color"])[1], 0.22)), 1.0)
    dist = vor.outputs["Distance"]
    dome = nb.m("SQRT", nb.m("MAXIMUM", nb.sub(1.0, nb.m("POWER", nb.m("DIVIDE", dist, r), 2.0)), 0.0))
    h = nb.mul(dome, has)
    vor2 = nb.new("ShaderNodeTexVoronoi", feature="F1")
    nb.put(vor2.inputs["Vector"], P)
    nb.put(vor2.inputs["Scale"], 140.0)
    small = nb.m("SQRT", nb.m("MAXIMUM", nb.sub(1.0, nb.m("POWER", nb.m("DIVIDE", vor2.outputs["Distance"], 0.25), 2.0)), 0.0))
    small = nb.mul(small, nb.lt(nb.sep(vor2.outputs["Color"])[0], 0.35 * drops))
    bump = nb.new("ShaderNodeBump")
    nb.put(bump.inputs["Strength"], 1.0)
    nb.put(bump.inputs["Distance"], 0.012)
    nb.put(bump.inputs["Height"], nb.add(h, nb.mul(small, 0.6)))
    # тонкое стекло: чистые места — прозрачные с бликом по Френелю (без преломления: у одной
    # поверхности под острым углом получалось полное отражение), линзами работают только капли
    fres = nb.new("ShaderNodeFresnel")
    nb.put(fres.inputs["IOR"], 1.52)
    nb.L.new(bump.outputs["Normal"], fres.inputs["Normal"])
    clear = nb.new("ShaderNodeBsdfTransparent")
    nb.put(clear.inputs[0], tuple(t * (1 - dark) for t in tint))
    gloss = nb.new("ShaderNodeBsdfGlossy")
    nb.put(gloss.inputs["Roughness"], 0.03)
    nb.L.new(bump.outputs["Normal"], gloss.inputs["Normal"])
    thin = nb.new("ShaderNodeMixShader")
    nb.L.new(fres.outputs[0], thin.inputs[0])
    nb.L.new(clear.outputs[0], thin.inputs[1])
    nb.L.new(gloss.outputs[0], thin.inputs[2])
    lens = nb.new("ShaderNodeBsdfRefraction")
    nb.put(lens.inputs["Color"], tint)
    nb.put(lens.inputs["Roughness"], 0.04)
    nb.put(lens.inputs["IOR"], 1.33)
    nb.L.new(bump.outputs["Normal"], lens.inputs["Normal"])
    drop = nb.smooth(0.05, 0.35, nb.add(h, nb.mul(small, 0.6)))
    cam = nb.new("ShaderNodeMixShader")
    nb.L.new(drop, cam.inputs[0])
    nb.L.new(thin.outputs[0], cam.inputs[1])
    nb.L.new(lens.outputs[0], cam.inputs[2])
    # свет фонарей проходит внутрь: для теневых и диффузных лучей стекло прозрачное
    lp = nb.new("ShaderNodeLightPath")
    through = nb.m("MAXIMUM", lp.outputs["Is Shadow Ray"], lp.outputs["Is Diffuse Ray"])
    tr = nb.new("ShaderNodeBsdfTransparent")
    nb.put(tr.inputs[0], tuple(t * (1 - dark * 0.5) for t in tint))
    mx = nb.new("ShaderNodeMixShader")
    nb.L.new(through, mx.inputs[0])
    nb.L.new(cam.outputs[0], mx.inputs[1])
    nb.L.new(tr.outputs[0], mx.inputs[2])
    nb.L.new(mx.outputs[0], out.inputs[0])
    return m


def seat(c, mat, at, w=0.52, back_tilt=16, rear=False, stitch=None):
    """Кресло: подушка, спинка, подголовник. at — передний край подушки по центру."""
    x, y, z = at
    parts = []
    L = 0.5 if not rear else 0.52
    cush = box("Подушка", c, (x - L / 2, y, z - 0.12), (L, w, 0.14), mat, bevel=0.045, seg=3)
    parts.append(cush)
    bolster = 0.08
    for s in (-1, 1):
        parts.append(box("Валик", c, (x - L / 2, y + s * (w / 2 - bolster / 2), z - 0.1), (L, bolster, 0.16), mat,
                         bevel=0.035, seg=3))
    bh = 0.62 if not rear else 0.55
    back = box("Спинка", c, (x - L - 0.03, y, z - 0.05), (0.13, w, bh), mat, bevel=0.05, seg=3,
               rot=(0, radians(-back_tilt), 0))
    parts.append(back)
    if not rear:
        hx = x - L - 0.03 - math.sin(radians(back_tilt)) * (bh + 0.06)
        parts.append(box("Подголовник", c, (hx, y, z - 0.05 + bh + 0.05), (0.11, 0.27, 0.2), mat, bevel=0.045,
                         seg=3, rot=(0, radians(-back_tilt), 0)))
    return parts


def interior(c, root, mats=None):
    """Салон в координатах машины, привязан к корню NOIR."""
    mats = mats or {}
    seatm = mats.get("seat") or m_leather("Кожа салона", (0.05, 0.035, 0.028))
    dash = mats.get("dash") or m_leather("Панель", (0.02, 0.02, 0.022), rough=0.55)
    trim = simple("Обшивка", (0.035, 0.032, 0.03), rough=0.7)
    alu = simple("Алюминий салона", (0.55, 0.55, 0.57), rough=0.3, metal=1.0)
    carpet = simple("Ковёр", (0.02, 0.019, 0.018), rough=0.95)
    g = vol.coll("Салон", c)
    objs = []
    objs.append(box("Пол", g, (-0.3, 0, 0.2), (3.0, 1.75, 0.05), carpet))
    objs.append(box("Потолок", g, (-0.35, 0, 1.36), (2.4, 1.5, 0.02), simple("Потолок", (0.18, 0.17, 0.16), rough=0.9)))
    for s in (-1, 1):
        objs += seat(g, seatm, (0.02, s * 0.37, 0.44))
        objs.append(box("Дверь", g, (-0.35, s * 0.79, 0.3), (2.3, 0.06, 0.55), trim, bevel=0.02))
        objs.append(box("Подлокотник двери", g, (-0.1, s * 0.74, 0.68), (0.5, 0.07, 0.05), seatm, bevel=0.02))
    objs += seat(g, seatm, (-0.9, 0.0, 0.44), w=1.42, back_tilt=22, rear=True)
    objs.append(box("Тоннель", g, (-0.25, 0, 0.22), (1.2, 0.2, 0.26), dash, bevel=0.03))
    objs.append(box("Подлокотник", g, (-0.35, 0, 0.48), (0.35, 0.18, 0.08), seatm, bevel=0.03))
    pedal = simple("Педали", (0.12, 0.12, 0.13), rough=0.35, metal=0.8)
    objs.append(box("Газ", g, (0.86, 0.29, 0.25), (0.04, 0.07, 0.2), pedal, rot=(0, radians(-35), 0)))
    objs.append(box("Тормоз", g, (0.84, 0.45, 0.27), (0.04, 0.1, 0.08), pedal, rot=(0, radians(-35), 0)))
    objs.append(box("Торпедо", g, (0.82, 0, 0.72), (0.55, 1.6, 0.24), dash, bevel=0.06, seg=3))
    objs.append(box("Козырёк приборов", g, (0.62, 0.37, 0.9), (0.18, 0.42, 0.1), dash, bevel=0.04))
    # приборы и экран: мягкое свечение в салоне
    gauges = emissive("Приборы", (1.0, 0.55, 0.25), 1.6)
    for dy in (-0.09, 0.09):
        cyl("Прибор", g, (0.705, 0.37 + dy, 0.855), 0.065, 0.01, gauges, verts=24, rot=(0, radians(70), 0))
    objs.append(box("Экран", g, (0.78, 0.0, 0.86), (0.02, 0.22, 0.12), emissive("Экран", (0.35, 0.55, 1.0), 1.2),
                    rot=(0, radians(-25), 0)))
    # руль: обод, спицы, ступица
    wheel = vol.coll("Руль", g)
    vs, fs = [], []
    nu, nv, R, r = 44, 10, 0.19, 0.017
    for i in range(nu):
        a = 2 * math.pi * i / nu
        for j in range(nv):
            b = 2 * math.pi * j / nv
            vs.append(((R + r * math.cos(b)) * math.cos(a), (R + r * math.cos(b)) * math.sin(a), r * math.sin(b)))
    for i in range(nu):
        for j in range(nv):
            a0, a1 = i * nv, ((i + 1) % nu) * nv
            fs.append((a0 + j, a1 + j, a1 + (j + 1) % nv, a0 + (j + 1) % nv))
    rim = vol.mesh_from("Обод", vs, fs, wheel, smooth=True)
    rim.data.materials.append(dash)
    hub = cyl("Ступица", wheel, (0, 0, -0.02), 0.06, 0.05, dash, verts=20)
    for a in (0, 120, 240):
        ar = radians(a)
        tube("Спица", wheel, [(0, 0, 0), (0.18 * math.cos(ar), 0.18 * math.sin(ar), 0.0)], 0.012, alu)
    holder = D.objects.new("Руль", None)
    g.objects.link(holder)
    for o in wheel.objects:
        o.parent = holder
    holder.location = (0.42, 0.37, 0.92)
    holder.rotation_euler = (0, radians(-62), 0)
    cyl("Колонка", g, (0.55, 0.37, 0.86), 0.035, 0.25, dash, verts=12, rot=(0, radians(-62 + 90), 0))
    objs.append(holder)
    # всё — к корню машины
    for o in list(g.all_objects):
        if o.parent is None:
            o.parent = root
            o.matrix_parent_inverse.identity()
    return g


def glass_mode(root, mode="exterior"):
    """exterior — тёмное тонированное стекло; interior — прозрачное с каплями (для кадров из салона)."""
    if mode == "exterior":
        return
    side = m_glass_rain("Стекло боковое", drops=1.0, dark=0.25)
    front = m_glass_rain("Лобовое", drops=0.7, dark=0.1)
    for o in root.children_recursive:
        if o.type != "MESH":
            continue
        for slot in o.material_slots:
            if slot.material and slot.material.name.startswith("tmp_smoke"):
                slot.material = front if o.name.startswith("Greenhouse.002") else side


def street_glow(c, root, pos, target, energy=60, col=None, size=0.5, name="Свет фонаря в салоне"):
    """Луч фонаря через окно: прямоугольный свет снаружи стекла, в координатах машины."""
    ld = D.lights.new(name, "AREA")
    ld.energy = energy
    ld.color = col or k2rgb(2300)
    ld.shape = "RECTANGLE"
    ld.size, ld.size_y = size, size * 0.6
    o = obj(name, ld, c)
    o.visible_camera = False
    o.parent = root
    o.matrix_parent_inverse.identity()
    o.location = pos
    o.rotation_euler = (Vector(target) - Vector(pos)).to_track_quat("-Z", "Y").to_euler()
    return o


def open_cabin(root, x0=-1.62, x1=0.95, half_w=0.84, z_min=0.6):
    """У кузова coach.py верх сплошной («Bonnet and deck» закрывает салон крышкой).
    Убираем грани этой поверхности внутри салона, чтобы свет и камера проходили внутрь."""
    import bmesh
    inv = root.matrix_world.inverted()
    removed = 0
    for o in root.children_recursive:
        if o.type != "MESH" or not o.name.startswith("Bonnet and deck"):
            continue
        M = inv @ o.matrix_world
        bm = bmesh.new()
        bm.from_mesh(o.data)
        kill = []
        for f in bm.faces:
            c = M @ f.calc_center_median()
            if x0 < c.x < x1 and abs(c.y) < half_w and c.z > z_min:
                kill.append(f)
        bmesh.ops.delete(bm, geom=kill, context="FACES")
        bm.to_mesh(o.data)
        bm.free()
        removed += len(kill)
    return removed

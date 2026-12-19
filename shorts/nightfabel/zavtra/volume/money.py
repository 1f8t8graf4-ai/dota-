"""Деньги и сумка. Пачка — 100 купюр по 100 $ с бумажной лентой, сумка — кожаная, открыта сверху."""

import bpy, bmesh, math, os, random
from math import radians
from mathutils import Vector
import vol
from vol import D, NB, material, simple, box, tube, obj
import car

HERE = os.path.dirname(os.path.abspath(__file__))
BW, BL, BT = 0.156, 0.066, 0.0112   # длина, ширина купюры, толщина пачки из 100 штук


def m_bill_top():
    m, nb, out = material("Купюра")
    img = D.images.load(os.path.join(HERE, "tex", "bill100.jpg"), check_existing=True)
    tx = nb.new("ShaderNodeTexImage", image=img)
    uv = nb.new("ShaderNodeUVMap")
    nb.L.new(uv.outputs[0], tx.inputs[0])
    rnd, _, _ = nb.objinfo()
    col = nb.scale(tx.outputs["Color"], nb.add(0.6, nb.mul(rnd, 0.12)))   # бумага денег серо-зелёная, не белая
    col = nb.vm("MULTIPLY", col, (0.84, 1.0, 0.86))
    s = nb.bsdf(base=col, rough=0.62, spec=0.35, sheen=0.2)
    nb.L.new(s, out.inputs[0])
    return m


def m_bill_edge():
    """Торец пачки: сотня листов — тонкие полосы и неровный край."""
    m, nb, out = material("Торец пачки")
    tc = nb.new("ShaderNodeTexCoord")
    P = tc.outputs["Object"]
    wave = nb.new("ShaderNodeTexWave", wave_type="BANDS", bands_direction="Z")
    nb.put(wave.inputs["Vector"], P)
    nb.put(wave.inputs["Scale"], 900.0)
    nb.put(wave.inputs["Distortion"], 2.0)
    nb.put(wave.inputs["Detail"], 2.0)
    n, _ = nb.noise(P, scale=300, detail=2)
    shade = nb.add(0.72, nb.mul(nb.add(wave.outputs["Fac"], n), 0.16))
    col = nb.scale((0.6, 0.63, 0.55), shade)
    bump = nb.new("ShaderNodeBump")
    nb.put(bump.inputs["Strength"], 0.4)
    nb.put(bump.inputs["Distance"], 0.0004)
    nb.put(bump.inputs["Height"], wave.outputs["Fac"])
    s = nb.bsdf(base=col, rough=0.8, normal=bump.outputs["Normal"])
    nb.L.new(s, out.inputs[0])
    return m


def stack_proto(top, edge, band):
    """Одна пачка — коллекция-образец для экземпляров."""
    c = D.collections.new("Пачка")
    me = D.meshes.new("Пачка")
    bm = bmesh.new()
    bmesh.ops.create_cube(bm, size=1.0)
    for v in bm.verts:
        v.co.x *= BW
        v.co.y *= BL
        v.co.z = (v.co.z + 0.5) * BT
    uv = bm.loops.layers.uv.new("UVMap")
    for f in bm.faces:
        f.material_index = 0 if f.normal.z > 0.5 else 1
        for lp in f.loops:
            lp[uv].uv = (lp.vert.co.x / BW + 0.5, lp.vert.co.y / BL + 0.5)
    bm.to_mesh(me)
    bm.free()
    me.materials.append(top)
    me.materials.append(edge)
    o = obj("Пачка", me, c)
    bev = o.modifiers.new("bev", "BEVEL")
    bev.width = 0.0012
    bev.segments = 2
    # бумажная лента посередине
    box("Лента", c, (0, 0, -0.0004), (0.034, BL + 0.003, BT + 0.0016), band, bevel=0.0006)
    return c


def m_band():
    """Лента на 10 000 $: горчичная бумага, «$10000» и штамп банка (tex/band10k.jpg)."""
    m, nb, out = material("Лента")
    tc = nb.new("ShaderNodeTexCoord")
    P = tc.outputs["Object"]
    x, y, _ = nb.sep(P)
    uvw = nb.comb(nb.sub(0.5, nb.mul(y, 1.0 / (BL + 0.003))), nb.add(nb.mul(x, 1.0 / 0.034), 0.5), 0.0)
    img = D.images.load(os.path.join(HERE, "tex", "band10k.jpg"), check_existing=True)
    tx = nb.new("ShaderNodeTexImage", image=img)
    tx.extension = "EXTEND"
    nb.L.new(uvw, tx.inputs[0])
    s = nb.bsdf(base=nb.scale(tx.outputs["Color"], 0.8), rough=0.55, sheen=0.15)
    nb.L.new(s, out.inputs[0])
    return m


def bag(c, at, rot_z=0.0, L=0.42, W=0.24, H=0.13, stacks=30, seed=3, open_=1.0):
    """Кожаная сумка, раскрытая сверху. Внутри ровно stacks пачек по 10 000 $ (30 = 300 000 $).
    at — центр дна."""
    rnd = random.Random(seed)
    leather = car.m_leather("Кожа сумки", (0.09, 0.045, 0.022), rough=0.38)
    lining = simple("Подкладка", (0.04, 0.02, 0.012), rough=0.85)
    metal = simple("Фурнитура", (0.75, 0.62, 0.38), rough=0.25, metal=1.0)
    g = vol.coll("Сумка", c)
    # стенки и дно: открытая коробка, мягкие края, бока выпирают
    me = D.meshes.new("Сумка")
    bm = bmesh.new()
    nx, ny, nz = 14, 8, 6
    verts = {}

    def vid(i, j, k):
        key = (i, j, k)
        if key not in verts:
            x = (i / nx - 0.5) * L
            y = (j / ny - 0.5) * W
            z = k / nz * H
            # выпуклость боков и провис верхних краёв
            bulge = math.sin(math.pi * i / nx) * math.sin(math.pi * min(k, nz) / (nz * 1.15))
            y *= 1.0 + 0.18 * bulge
            if k == nz:
                y *= 1.0 + 0.25 * open_ * math.sin(math.pi * i / nx)
                z -= 0.025 * math.sin(math.pi * i / nx)
            verts[key] = bm.verts.new((x, y, z))
        return verts[key]

    faces = []
    for i in range(nx):   # дно
        for j in range(ny):
            faces.append((vid(i, j, 0), vid(i + 1, j, 0), vid(i + 1, j + 1, 0), vid(i, j + 1, 0)))
    for k in range(nz):
        for i in range(nx):
            faces.append((vid(i, 0, k), vid(i + 1, 0, k), vid(i + 1, 0, k + 1), vid(i, 0, k + 1)))
            faces.append((vid(i + 1, ny, k), vid(i, ny, k), vid(i, ny, k + 1), vid(i + 1, ny, k + 1)))
        for j in range(ny):
            faces.append((vid(0, j + 1, k), vid(0, j, k), vid(0, j, k + 1), vid(0, j + 1, k + 1)))
            faces.append((vid(nx, j, k), vid(nx, j + 1, k), vid(nx, j + 1, k + 1), vid(nx, j, k + 1)))
    for f in faces:
        bm.faces.new(f[::-1])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    rim_co = {key: v.co.copy() for key, v in verts.items() if key[2] == nz}
    bm.to_mesh(me)
    bm.free()
    me.materials.append(leather)
    me.materials.append(lining)
    o = obj("Сумка", me, g)
    sol = o.modifiers.new("sol", "SOLIDIFY")
    sol.thickness = 0.012
    sol.material_offset = 1
    o.modifiers.new("sub", "SUBSURF").levels = 2
    for p in me.polygons:
        p.use_smooth = True
    # молния по краям раскрытия
    top_pts = []
    for s in (-1, 1):
        pts = []
        for i in range(nx + 1):
            v = rim_co[(i, 0 if s < 0 else ny, nz)]
            pts.append((v.x, v.y + s * 0.004, v.z + 0.004))
        tube("Молния", g, pts, 0.006, metal)
    # ручки лежат по бокам сумки, а не торчат над деньгами
    for sgn in (-1, 1):
        pts = []
        for i in range(13):
            t = i / 12.0
            x = (t - 0.5) * L * 0.5
            y = sgn * (W * 0.5 * (1.0 + 0.22 * open_) + 0.012 + 0.07 * math.sin(math.pi * t))
            z = H * 0.92 - 0.06 * math.sin(math.pi * t)
            pts.append((x, y, z))
        tube("Ручка", g, pts, 0.011, leather)
    # пачки: два слоя плотно (2 вдоль × 3 поперёк, по 2 в стопке), остальные сверху вразнобой
    top, edge, band = m_bill_top(), m_bill_edge(), m_band()
    proto = stack_proto(top, edge, band)
    k = 0
    for layer in range(2):
        for i in (-1, 1):
            for j in (-1, 0, 1):
                for q in range(2):
                    if k >= stacks:
                        break
                    x = i * (BW / 2 + 0.006) + rnd.uniform(-0.008, 0.008)
                    y = j * (BL + 0.004) + rnd.uniform(-0.004, 0.004)
                    z = 0.016 + (layer * 2 + q) * BT
                    vol.group_instance(proto, f"Пачка {k}", g, (x, y, z),
                                       (rnd.uniform(-0.02, 0.02), rnd.uniform(-0.02, 0.02), rnd.uniform(-0.05, 0.05)))
                    k += 1
    n = 0
    while k < stacks:
        x = rnd.uniform(-L * 0.26, L * 0.26)
        y = rnd.uniform(-W * 0.22, W * 0.22)
        z = 0.016 + 4 * BT + 0.004 + (n % 2) * BT * 1.3
        vol.group_instance(proto, f"Сверху {n}", g, (x, y, z),
                           (rnd.uniform(-0.22, 0.22), rnd.uniform(-0.18, 0.18), rnd.uniform(-0.9, 0.9)))
        k += 1
        n += 1
    holder = D.objects.new("Сумка с деньгами", None)
    c.objects.link(holder)
    for ob in g.objects:
        if ob.parent is None:
            ob.parent = holder
    holder.location = at
    holder.rotation_euler = (0, 0, rot_z)
    return holder

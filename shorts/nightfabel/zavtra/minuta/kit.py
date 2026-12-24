"""Набор для декораций «минуты». Blender 4.5, Cycles, метры, Z вверх, +Y вглубь комнаты.

У каждой вещи свой материал: цвет, рельеф и шероховатость берутся из карт Poly Haven (CC0),
размер фактуры задан в метрах. Свет разложен по группам: при сборке кадра лампу, окно и
проходящие фары можно менять отдельно, без нового рендера.
"""
import bpy, sys, os, json, math, random
import numpy as np
from math import sin, cos, pi, sqrt, exp, atan2, hypot, radians, degrees, floor
from mathutils import Vector, Matrix, Euler
from pathlib import Path

A = Path(os.environ["NF_ASSETS"])  # P — карты, M — модели, fonts — шрифты
OUT = Path(os.environ.get("NF_OUT", A / "out"))
OUT.mkdir(parents=True, exist_ok=True)
MEANS = json.loads((A / "P/means.json").read_text())
rng = random.Random(12)
U = rng.uniform
s = None
batches = {}
group = "Set"
place = "room"  # слой: room, chair, desk, stuff, file, actor


def lin(h):
    v = [int(h[i : i + 2], 16) / 255 for i in (0, 2, 4)]
    return tuple(x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4 for x in v)


def stage(world="10182c", strength=0.35, exposure=0.0):
    global s
    bpy.ops.wm.read_factory_settings(use_empty=True)
    s = bpy.context.scene
    s.render.engine = "CYCLES"
    c = s.cycles
    c.device = "CPU"
    c.use_denoising = False
    c.max_bounces = 10
    c.diffuse_bounces = 3
    c.glossy_bounces = 4
    c.transmission_bounces = 9
    c.transparent_max_bounces = 16
    c.caustics_reflective = c.caustics_refractive = False
    c.sample_clamp_indirect = 3.0
    c.blur_glossy = 0.6
    c.use_light_tree = True
    c.pixel_filter_type = "BLACKMAN_HARRIS"
    c.filter_width = 1.4
    s.render.threads_mode = "FIXED"
    s.render.threads = int(os.getenv("NF_T", 4))
    s.render.film_transparent = True
    s.render.use_persistent_data = True
    s.view_settings.view_transform = "AgX"
    s.view_settings.look = "AgX - Medium High Contrast"
    s.view_settings.exposure = exposure
    w = s.world = bpy.data.worlds.new("Night")
    w.use_nodes = True
    b = w.node_tree.nodes["Background"]
    b.inputs[0].default_value = (*lin(world), 1)
    b.inputs[1].default_value = strength
    return s


def layer(name):
    c = bpy.data.collections.get(name)
    if not c:
        c = bpy.data.collections.new(name)
        s.collection.children.link(c)
    return c


def obj(name, data, where=None):
    o = bpy.data.objects.new(name, data)
    layer(where or place).objects.link(o)
    return o


# ---------------------------------------------------------------- материалы
def _image(path, color):
    im = bpy.data.images.load(str(path), check_existing=True)
    if not color:
        im.colorspace_settings.name = "Non-Color"
    return im


def M(
    name,
    c="808080",
    rough=0.4,
    metal=0.0,
    key=None,
    rep=0.5,
    keep=0.0,
    grain=1.0,
    bump=1.0,
    r=None,
    spec=0.5,
    coat=0.0,
    coatr=0.06,
    trans=0.0,
    ior=1.45,
    sheen=0.0,
    sheenr=0.4,
    emit=0.0,
    turn=0,
    aniso=0.0,
    smudge=0.0,
    wear=0.0,
    worn=None,
    alpha=1.0,
    sss=0.0,
    fine=0.0,
    brushed=None,
    image=None,
    imgmix=1.0,
):
    """c — цвет вещи. key — карта Poly Haven, rep — её размер в метрах.
    keep оставляет долю родного цвета карты, grain — силу рисунка, r — (мин, макс) шероховатости."""
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    N = nt.nodes.new
    L = nt.links.new
    p = nt.nodes["Principled BSDF"]
    base = lin(c)
    p.inputs["Base Color"].default_value = (*base, 1)
    p.inputs["Roughness"].default_value = rough
    p.inputs["Metallic"].default_value = metal
    p.inputs["Specular IOR Level"].default_value = spec
    p.inputs["IOR"].default_value = ior
    p.inputs["Coat Weight"].default_value = coat
    p.inputs["Coat Roughness"].default_value = coatr
    p.inputs["Transmission Weight"].default_value = trans
    p.inputs["Sheen Weight"].default_value = sheen
    p.inputs["Sheen Roughness"].default_value = sheenr
    p.inputs["Sheen Tint"].default_value = (*[min(1, 0.35 + x) for x in base], 1)
    p.inputs["Anisotropic"].default_value = aniso
    p.inputs["Alpha"].default_value = alpha
    if sss:
        p.inputs["Subsurface Weight"].default_value = sss
        p.inputs["Subsurface Scale"].default_value = 0.01
    if emit:
        p.inputs["Emission Color"].default_value = (*base, 1)
        p.inputs["Emission Strength"].default_value = emit
    colour = None
    normal = None
    rnode = None
    uv = N("ShaderNodeUVMap")
    uv.uv_map = "m"
    if key:
        mp = N("ShaderNodeMapping")
        mp.inputs["Scale"].default_value = (1 / rep, 1 / rep, 1)
        mp.inputs["Rotation"].default_value = (0, 0, radians(turn))
        mp.inputs["Location"].default_value = (U(0, 1), U(0, 1), 0)
        L(uv.outputs[0], mp.inputs[0])

        def tex(kind, color=False):
            t = N("ShaderNodeTexImage")
            t.image = _image(A / f"P/{key}-{kind}.jpg", color)
            L(mp.outputs[0], t.inputs[0])
            return t.outputs[0]

        if (A / f"P/{key}-Diffuse.jpg").exists():
            d = tex("Diffuse", True)
            bw = N("ShaderNodeRGBToBW")
            L(d, bw.inputs[0])
            k = N("ShaderNodeMath")
            k.operation = "DIVIDE"
            k.inputs[1].default_value = MEANS.get(key, 0.2)
            L(bw.outputs[0], k.inputs[0])
            pw = N("ShaderNodeMath")
            pw.operation = "POWER"
            pw.inputs[1].default_value = grain
            L(k.outputs[0], pw.inputs[0])
            mul = N("ShaderNodeVectorMath")
            mul.operation = "SCALE"
            mul.inputs[0].default_value = base
            L(pw.outputs[0], mul.inputs["Scale"])
            colour = mul.outputs[0]
            if keep:
                mix = N("ShaderNodeMix")
                mix.data_type = "RGBA"
                mix.inputs[0].default_value = keep
                L(colour, mix.inputs[6])
                L(d, mix.inputs[7])
                colour = mix.outputs[2]
        lo, hi = r or (max(0.03, rough - 0.12), min(1, rough + 0.18))
        mr = N("ShaderNodeMapRange")
        mr.inputs[3].default_value = lo
        mr.inputs[4].default_value = hi
        L(tex("Rough"), mr.inputs[0])
        rnode = mr.outputs[0]
        nm = N("ShaderNodeNormalMap")
        nm.uv_map = "m"
        nm.inputs[0].default_value = bump
        L(tex("nor_gl"), nm.inputs[1])
        normal = nm.outputs[0]
    if image:
        t = N("ShaderNodeTexImage")
        t.image = _image(image, True)
        t.interpolation = "Cubic"
        iuv = N("ShaderNodeUVMap")
        iuv.uv_map = "i"
        L(iuv.outputs[0], t.inputs[0])
        if emit:
            L(t.outputs[0], p.inputs["Emission Color"])
            p.inputs["Base Color"].default_value = (0, 0, 0, 1)
        else:
            mix = N("ShaderNodeMix")
            mix.data_type = "RGBA"
            mix.blend_type = "MULTIPLY"
            mix.inputs[0].default_value = imgmix
            if colour:
                L(colour, mix.inputs[6])
            else:
                mix.inputs[6].default_value = (*base, 1)
            L(t.outputs[0], mix.inputs[7])
            colour = mix.outputs[2]
    obc = N("ShaderNodeTexCoord")
    if brushed:  # штрих шлифовки: (x, y, z) — частота вдоль осей
        v = N("ShaderNodeVectorMath")
        v.operation = "MULTIPLY"
        v.inputs[1].default_value = brushed
        L(obc.outputs["Object"], v.inputs[0])
        t = N("ShaderNodeTexNoise")
        t.inputs["Scale"].default_value = 1
        t.inputs["Detail"].default_value = 3
        L(v.outputs[0], t.inputs[0])
        mr = N("ShaderNodeMapRange")
        mr.inputs[1].default_value = 0.25
        mr.inputs[2].default_value = 0.75
        mr.inputs[3].default_value = max(0.03, rough * 0.72)
        mr.inputs[4].default_value = rough * 1.5
        L(t.outputs[0], mr.inputs[0])
        rnode = mr.outputs[0]
        b = N("ShaderNodeBump")
        b.inputs["Distance"].default_value = 0.00006
        b.inputs["Strength"].default_value = 0.16
        L(t.outputs[0], b.inputs["Height"])
        normal = b.outputs[0]
    if fine:  # мелкая неровность литья, стекла, камня
        t = N("ShaderNodeTexNoise")
        t.inputs["Scale"].default_value = 1 / fine
        t.inputs["Detail"].default_value = 2
        L(obc.outputs["Object"], t.inputs[0])
        b = N("ShaderNodeBump")
        b.inputs["Distance"].default_value = fine * 0.05
        b.inputs["Strength"].default_value = 0.25
        L(t.outputs[0], b.inputs["Height"])
        if normal:
            L(normal, b.inputs["Normal"])
        normal = b.outputs[0]
    if smudge:  # следы пальцев и протирки
        t = N("ShaderNodeTexNoise")
        t.inputs["Scale"].default_value = 9
        t.inputs["Detail"].default_value = 6
        t.inputs["Distortion"].default_value = 1.3
        L(obc.outputs["Object"], t.inputs[0])
        mr = N("ShaderNodeMapRange")
        mr.inputs[1].default_value = 0.42
        mr.inputs[2].default_value = 0.7
        mr.inputs[4].default_value = smudge
        L(t.outputs[0], mr.inputs[0])
        if coat:
            ad = N("ShaderNodeMath")
            ad.inputs[1].default_value = coatr
            L(mr.outputs[0], ad.inputs[0])
            L(ad.outputs[0], p.inputs["Coat Roughness"])
        else:
            ad = N("ShaderNodeMath")
            if rnode:
                L(rnode, ad.inputs[1])
            else:
                ad.inputs[1].default_value = rough
            L(mr.outputs[0], ad.inputs[0])
            rnode = ad.outputs[0]
    if wear:  # потёртые выступы, тёмные складки
        g = N("ShaderNodeNewGeometry")
        mr = N("ShaderNodeMapRange")
        mr.inputs[1].default_value = 0.47
        mr.inputs[2].default_value = 0.54
        L(g.outputs["Pointiness"], mr.inputs[0])
        a = N("ShaderNodeMix")
        a.data_type = "RGBA"
        L(mr.outputs[0], a.inputs[0])
        a.inputs[6].default_value = (1 - wear,) * 3 + (1,)
        a.inputs[7].default_value = (*[1 + wear * x for x in (worn or (0.55, 0.5, 0.45))], 1)
        mix = N("ShaderNodeMix")
        mix.data_type = "RGBA"
        mix.blend_type = "MULTIPLY"
        mix.inputs[0].default_value = 1
        if colour:
            L(colour, mix.inputs[6])
        else:
            mix.inputs[6].default_value = (*base, 1)
        L(a.outputs[2], mix.inputs[7])
        colour = mix.outputs[2]
    if colour:
        L(colour, p.inputs["Base Color"])
    if rnode:
        L(rnode, p.inputs["Roughness"])
    if normal:
        L(normal, p.inputs["Normal"])
        if coat:  # лак поверх дерева почти гладкий
            pass
    return m


def glass(name, c="ffffff", rough=0.0, ior=1.5, fine=0.0):
    """Стекло пропускает прямой свет к предметам за ним: без чёрных теней и шума."""
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    n = nt.nodes
    n.clear()
    L = nt.links.new
    g = n.new("ShaderNodeBsdfGlass")
    g.inputs[0].default_value = (*lin(c), 1)
    g.inputs[1].default_value = rough
    g.inputs[2].default_value = ior
    t = n.new("ShaderNodeBsdfTransparent")
    t.inputs[0].default_value = (*[0.15 + 0.85 * x for x in lin(c)], 1)
    lp = n.new("ShaderNodeLightPath")
    mx = n.new("ShaderNodeMixShader")
    ad = n.new("ShaderNodeMath")
    ad.operation = "MAXIMUM"
    L(lp.outputs["Is Shadow Ray"], ad.inputs[0])
    L(lp.outputs["Is Diffuse Ray"], ad.inputs[1])
    L(ad.outputs[0], mx.inputs[0])
    L(g.outputs[0], mx.inputs[1])
    L(t.outputs[0], mx.inputs[2])
    if fine:
        co = n.new("ShaderNodeTexCoord")
        tx = n.new("ShaderNodeTexNoise")
        tx.inputs["Scale"].default_value = 1 / fine
        b = n.new("ShaderNodeBump")
        b.inputs["Distance"].default_value = fine * 0.04
        b.inputs["Strength"].default_value = 0.3
        L(co.outputs["Object"], tx.inputs[0])
        L(tx.outputs[0], b.inputs["Height"])
        L(b.outputs[0], g.inputs["Normal"])
    o = n.new("ShaderNodeOutputMaterial")
    L(mx.outputs[0], o.inputs[0])
    return m


def lampglass(name, c, glow, power, solid=0.45):
    """Молочное или цветное стекло абажура: светится изнутри и блестит снаружи."""
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    n = nt.nodes
    n.clear()
    L = nt.links.new
    tr = n.new("ShaderNodeBsdfTranslucent")
    tr.inputs[0].default_value = (*lin(c), 1)
    df = n.new("ShaderNodeBsdfDiffuse")
    df.inputs[0].default_value = (*lin(c), 1)
    em = n.new("ShaderNodeEmission")
    em.inputs[0].default_value = (*lin(glow), 1)
    em.inputs[1].default_value = power
    a = n.new("ShaderNodeMixShader")
    a.inputs[0].default_value = solid
    L(tr.outputs[0], a.inputs[1])
    L(df.outputs[0], a.inputs[2])
    ad = n.new("ShaderNodeAddShader")
    L(a.outputs[0], ad.inputs[0])
    L(em.outputs[0], ad.inputs[1])
    gl = n.new("ShaderNodeBsdfGlossy")
    gl.inputs["Roughness"].default_value = 0.045
    fr = n.new("ShaderNodeFresnel")
    fr.inputs[0].default_value = 1.6
    mx = n.new("ShaderNodeMixShader")
    L(fr.outputs[0], mx.inputs[0])
    L(ad.outputs[0], mx.inputs[1])
    L(gl.outputs[0], mx.inputs[2])
    o = n.new("ShaderNodeOutputMaterial")
    L(mx.outputs[0], o.inputs[0])
    return m


def glowing(name, c, power, camera=None):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    n = nt.nodes
    n.clear()
    e = n.new("ShaderNodeEmission")
    e.inputs[0].default_value = (*lin(c), 1)
    e.inputs[1].default_value = power
    o = n.new("ShaderNodeOutputMaterial")
    if camera is not None:  # в кадре тусклее, чем светит
        lp = n.new("ShaderNodeLightPath")
        mx = n.new("ShaderNodeMix")
        mx.inputs[2].default_value = power
        mx.inputs[3].default_value = camera
        nt.links.new(lp.outputs["Is Camera Ray"], mx.inputs[0])
        nt.links.new(mx.outputs[0], e.inputs[1])
    nt.links.new(e.outputs[0], o.inputs[0])
    return m


# ---------------------------------------------------------------- геометрия
def poly(m, verts, faces, r=0, smooth=False):
    vs, fs = batches.setdefault((place, group, m.name, r, smooth), ([], []))
    i = len(vs)
    vs.extend(verts)
    fs.extend(tuple(a + i for a in f) for f in faces)


def boxuv(me):
    """Развёртка в метрах по главной оси каждой грани, поэтому рисунок везде одного размера."""
    n = len(me.loops)
    co = np.empty(len(me.vertices) * 3, "f")
    me.vertices.foreach_get("co", co)
    idx = np.empty(n, "i")
    me.loops.foreach_get("vertex_index", idx)
    pt = co.reshape(-1, 3)[idx]
    no = np.empty(len(me.polygons) * 3, "f")
    me.polygons.foreach_get("normal", no)
    tot = np.empty(len(me.polygons), "i")
    me.polygons.foreach_get("loop_total", tot)
    ax = np.repeat(np.abs(no.reshape(-1, 3)).argmax(1), tot)
    uv = np.column_stack(
        [np.where(ax == 0, pt[:, 1], pt[:, 0]), np.where(ax == 2, pt[:, 1], pt[:, 2])]
    )
    lay = me.uv_layers.get("m") or me.uv_layers.new(name="m")
    lay.data.foreach_set("uv", uv.astype("f").ravel())


def mesh(name, m, verts, faces, uv=None, smooth=False, uvi=None, where=None):
    me = bpy.data.meshes.new(name)
    me.from_pydata([tuple(v) for v in verts], [], faces)
    me.update()
    me.materials.append(m)
    if uv is None:
        boxuv(me)
    else:
        lay = me.uv_layers.new(name="m")
        idx = np.empty(len(me.loops), "i")
        me.loops.foreach_get("vertex_index", idx)
        lay.data.foreach_set("uv", np.asarray(uv, "f")[idx].ravel())
    if uvi is not None:
        lay = me.uv_layers.new(name="i")
        idx = np.empty(len(me.loops), "i")
        me.loops.foreach_get("vertex_index", idx)
        lay.data.foreach_set("uv", np.asarray(uvi, "f")[idx].ravel())
    if smooth:
        me.polygons.foreach_set("use_smooth", [True] * len(me.polygons))
    return obj(name, me, where)


def flush(parent=None):
    made = []
    for (pl, g, mn, r, sm), (vs, fs) in batches.items():
        o = mesh(f"{g} / {mn}", bpy.data.materials[mn], vs, fs, smooth=sm, where=pl)
        if r:
            b = o.modifiers.new("Bevel", "BEVEL")
            b.width = r
            b.segments = 4 if r > 0.012 else 3
            b.limit_method = "ANGLE"
            b.angle_limit = radians(40)
            b.harden_normals = True
            o.data.polygons.foreach_set("use_smooth", [True] * len(o.data.polygons))
        if parent:
            o.parent = parent
        made.append(o)
    batches.clear()
    return made


def box(m, x, y, z, w, d, h, r=0.002, a=0.0):
    """Центр x, y, z и полный размер w, d, h."""
    ca, sa = cos(a), sin(a)
    v = [
        (x + dx * ca - dy * sa, y + dx * sa + dy * ca, z + dz)
        for dz in (-h / 2, h / 2)
        for dx, dy in ((-w / 2, -d / 2), (w / 2, -d / 2), (w / 2, d / 2), (-w / 2, d / 2))
    ]
    f = [(3, 2, 1, 0), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)]
    poly(m, v, f, r)


def lathe(m, x, y, z, prof, n=48, sx=1, sy=1, flute=None):
    """prof — (высота, радиус). flute = (число, глубина) для граней и каннелюр."""
    v, f = [], []
    for h, r in prof:
        for j in range(n):
            a = 2 * pi * j / n
            k = 1 - (flute[1] * abs(sin(flute[0] * a / 2)) if flute and r > 0 else 0)
            v.append((x + r * k * cos(a) * sx, y + r * k * sin(a) * sy, z + h))
    for i in range(len(prof) - 1):
        for j in range(n):
            k = (j + 1) % n
            f.append((i * n + j, i * n + k, i * n + n + k, i * n + n + j))
    poly(m, v, f, smooth=True)


def tube(m, x, y, z, r, h, n=32, e=None):
    e = min(r, h) * 0.08 if e is None else e
    lathe(m, x, y, z, [(0, 0), (0, r - e), (e, r), (h - e, r), (h, r - e), (h, 0)], n)


def bead(m, x, y, z, r, n=16):
    lathe(m, x, y, z, [(r * sin(j * pi / 12), r * cos(j * pi / 12)) for j in range(-6, 7)], n)


def pipe(m, pts, r, n=10, closed=False):
    v, f = [], []
    pts = [Vector(p) for p in pts]
    c = len(pts)
    for j, p in enumerate(pts):
        a = pts[(j + 1) % c] if closed else pts[min(j + 1, c - 1)]
        b = pts[j - 1] if closed else pts[max(0, j - 1)]
        d = (a - b).normalized()
        u = d.cross(Vector((0, 0, 1)) if abs(d.z) < 0.88 else Vector((0, 1, 0))).normalized()
        w = d.cross(u)
        rr = r[j] if isinstance(r, (list, tuple)) else r
        v.extend(tuple(p + rr * (u * cos(i * 2 * pi / n) + w * sin(i * 2 * pi / n))) for i in range(n))
    for j in range(c if closed else c - 1):
        for i in range(n):
            k = (i + 1) % n
            q = (j + 1) % c
            f.append((j * n + i, j * n + k, q * n + k, q * n + i))
    if not closed:
        f.append(tuple(range(n - 1, -1, -1)))
        f.append(tuple(range((c - 1) * n, c * n)))
    poly(m, v, f, smooth=True)


def moulding(m, x0, y0, x1, y1, z, prof):
    """Профиль багета по прямоугольнику: prof — (наружу, вверх)."""
    v, f = [], []
    n = len(prof)
    for sx, sy in ((x0, y0), (x1, y0), (x1, y1), (x0, y1)):
        qx = -1 if sx == x0 else 1
        qy = -1 if sy == y0 else 1
        v += [(sx + qx * o, sy + qy * o, z + h) for o, h in prof]
    for k in range(4):
        q = (k + 1) % 4
        for i in range(n - 1):
            f.append((k * n + i, q * n + i, q * n + i + 1, k * n + i + 1))
    poly(m, v, f)


def frame_y(m, x0, z0, x1, z1, y, prof, r=0):
    """Багет на вертикальной плоскости: prof — (наружу, к зрителю)."""
    v, f = [], []
    n = len(prof)
    for sx, sz in ((x0, z0), (x1, z0), (x1, z1), (x0, z1)):
        qx = -1 if sx == x0 else 1
        qz = -1 if sz == z0 else 1
        v += [(sx + qx * o, y - h, sz + qz * o) for o, h in prof]
    for k in range(4):
        q = (k + 1) % 4
        for i in range(n - 1):
            f.append((k * n + i, q * n + i, q * n + i + 1, k * n + i + 1))
    poly(m, v, f, r)


def sheet(name, m, fn, nu, nv, su=1.0, sv=1.0, smooth=True, img=False, where=None):
    """Поверхность fn(u, v). su, sv — её размер в метрах для карт."""
    v, uv, ui = [], [], []
    for j in range(nv + 1):
        for i in range(nu + 1):
            a, b = i / nu, j / nv
            v.append(fn(a, b))
            uv.append((a * su, b * sv))
            ui.append((a, b))
    w = nu + 1
    f = [(j * w + i, j * w + i + 1, j * w + w + i + 1, j * w + w + i) for j in range(nv) for i in range(nu)]
    return mesh(name, m, v, f, uv, smooth, ui if img else None, where)


def card(name, m, pts, where=None):
    """Прямоугольник с картинкой: нижний левый, нижний правый, верхний правый, верхний левый."""
    a, b, c, d = [Vector(p) for p in pts]
    su, sv = (b - a).length, (d - a).length
    return mesh(name, m, pts, [(0, 1, 2, 3)], [(0, 0), (su, 0), (su, sv), (0, sv)], False,
                [(0, 0), (1, 0), (1, 1), (0, 1)], where)


_fonts = {}


def text(t, m, loc, size, rot=(0, 0, 0), font="PT_Serif-Web-Bold.ttf", ext=0.0004, bev=0.0,
         align="CENTER", space=1.0, where=None, width=None):
    f = bpy.data.curves.new("T " + t, "FONT")
    if font not in _fonts or _fonts[font].name not in bpy.data.fonts:
        _fonts[font] = bpy.data.fonts.load(str(A / "fonts" / font))
    f.font = _fonts[font]
    f.body = t
    f.align_x = align
    f.align_y = "CENTER"
    f.size = size
    f.extrude = ext
    f.bevel_depth = bev
    f.bevel_resolution = 1
    f.space_character = space
    f.materials.append(m)
    o = obj("T " + t, f, where)
    o.location = loc
    o.rotation_euler = rot
    if width:
        bpy.context.view_layer.update()
        if o.dimensions.x > width:
            f.size = size * width / o.dimensions.x
    return o


def model(name, loc=(0, 0, 0), rot=0.0, scale=1.0, where=None, only=None, tilt=None, tint=None):
    """Модель Poly Haven со своими картами. only — часть имени нужных объектов."""
    path = A / f"M/{name}/{name}.blend"
    with bpy.data.libraries.load(str(path), link=False) as (src, dst):
        dst.collections = [c for c in src.collections if c.lower() == name.lower()] or list(src.collections)[:1]
    root = obj(name, None, where)
    seen = {o for c in dst.collections for o in c.all_objects}
    got = [o for o in seen if o.type == "MESH" and "stash" not in o.name and "wdg" not in o.name and (not only or any(k in o.name for k in only))]
    keep = set(got)
    for o in got:
        layer(where or place).objects.link(o)
    bpy.context.view_layer.update()
    for o in got:
        if o.parent not in keep:
            w = o.matrix_world.copy()
            o.hide_render = o.hide_viewport = False
            o.parent = root
            o.matrix_parent_inverse = Matrix.Identity(4)
            o.matrix_basis = w
    for im in bpy.data.images:
        if im.source == "FILE" and im.filepath.startswith("//"):
            q = path.parent / im.filepath[2:].replace("\\", "/")
            if q.exists():
                im.filepath = str(q)
    root.location = loc
    root.rotation_euler = (0, 0, rot) if tilt is None else (tilt[0], tilt[1], rot)
    root.scale = (scale,) * 3
    bpy.context.view_layer.update()
    return root


def bounds(root):
    bpy.context.view_layer.update()
    pts = [o.matrix_world @ Vector(c) for o in root.children_recursive if o.type == "MESH" for c in o.bound_box]
    lo = Vector([min(p[i] for p in pts) for i in range(3)])
    hi = Vector([max(p[i] for p in pts) for i in range(3)])
    return lo, hi


def rest(root, z):
    """Ставит модель нижней точкой на опору z."""
    lo, hi = bounds(root)
    root.location.z += z - lo.z
    bpy.context.view_layer.update()
    return hi.z - lo.z


# ---------------------------------------------------------------- свет и камера
groups = []


def lg(name):
    if name not in groups:
        groups.append(name)
        for vl in s.view_layers:
            if name not in vl.lightgroups:
                vl.lightgroups.add(name=name)
    return name


def area(name, pos, target, c, power, size, sy=None, grp="key", gloss=True, spread=180):
    a = bpy.data.lights.new(name, "AREA")
    a.color = lin(c)
    a.energy = power
    a.shape = "RECTANGLE"
    a.size = size
    a.size_y = sy or size
    a.spread = radians(spread)
    o = obj(name, a, "lights")
    o.location = pos
    o.rotation_euler = (Vector(target) - Vector(pos)).to_track_quat("-Z", "Y").to_euler()
    o.lightgroup = lg(grp)
    o.visible_glossy = gloss
    o.visible_camera = False
    return o


def point(name, pos, c, power, r=0.03, grp="key"):
    a = bpy.data.lights.new(name, "POINT")
    a.color = lin(c)
    a.energy = power
    a.shadow_soft_size = r
    o = obj(name, a, "lights")
    o.location = pos
    o.lightgroup = lg(grp)
    o.visible_camera = False
    return o


def spot(name, pos, target, c, power, angle=40, blend=0.5, r=0.03, grp="key"):
    a = bpy.data.lights.new(name, "SPOT")
    a.color = lin(c)
    a.energy = power
    a.spot_size = radians(angle)
    a.spot_blend = blend
    a.shadow_soft_size = r
    o = obj(name, a, "lights")
    o.location = pos
    o.rotation_euler = (Vector(target) - Vector(pos)).to_track_quat("-Z", "Y").to_euler()
    o.lightgroup = lg(grp)
    o.visible_camera = False
    return o


def camera(eye, target, fov=40, roll=0, fstop=None, focus=None, shift=(0, 0)):
    """fov — вертикальный угол основного кадра 9:16. Рендер шире на поле OVER."""
    c = s.camera
    if not c:
        c = s.camera = obj("Camera", bpy.data.cameras.new("Camera"), "lights")
    c.location = eye
    d = Vector(target) - Vector(eye)
    q = d.to_track_quat("-Z", "Y")
    c.rotation_mode = "QUATERNION"
    c.rotation_quaternion = q @ Euler((0, 0, radians(roll))).to_quaternion()
    c.data.sensor_fit = "VERTICAL"
    c.data.sensor_height = 24
    c.data.lens = 12 / math.tan(radians(fov / 2)) / OVER
    c.data.clip_start = 0.01
    c.data.clip_end = 500
    c.data.shift_x, c.data.shift_y = shift
    c.data.dof.use_dof = bool(fstop)
    if fstop:
        c.data.dof.aperture_fstop = fstop
        c.data.dof.aperture_blades = 9
        c.data.dof.focus_distance = focus if focus else d.length
    bpy.context.view_layer.update()
    return c


OVER = float(os.getenv("NF_OVER", 1.0))


def look():
    """Быстрый просмотр: один кадр со всеми группами."""
    s.view_layers[0].use = True


def preview(path, w=540, spp=24, exposure=None):
    """Черновой кадр с шумодавом, все слои вместе."""
    s.render.resolution_x = w
    s.render.resolution_y = w * 16 // 9
    s.render.resolution_percentage = 100
    s.cycles.samples = spp
    s.cycles.use_adaptive_sampling = True
    s.cycles.adaptive_threshold = 0.03
    s.cycles.use_denoising = True
    s.cycles.denoiser = "OPENIMAGEDENOISE"
    if exposure is not None:
        s.view_settings.exposure = exposure
    s.render.image_settings.file_format = "PNG"
    s.render.image_settings.color_mode = "RGB"
    s.render.film_transparent = False
    s.render.filepath = str(path)
    bpy.ops.render.render(write_still=True)
    s.render.film_transparent = True


def bake(name, layers, w=1080, spp=48, h=None, threshold=0.02, depth=True, movable=("file", "hero")):
    """Рабочий рендер. layers = {имя: [коллекции]}: остальное видно только в отражениях и тенях.
    На каждый слой пишутся группы света (EXR half) и глубина в отдельном чистом проходе."""
    h = h or w * 16 // 9
    s.render.resolution_x, s.render.resolution_y = w, h
    s.render.resolution_percentage = 100
    s.cycles.use_denoising = False
    s.cycles.use_adaptive_sampling = True
    s.cycles.adaptive_threshold = threshold
    s.cycles.adaptive_min_samples = min(12, spp)
    s.render.film_transparent = True
    root = s.view_layers[0]
    root.name = list(layers)[0]
    vls = {}
    for i, n in enumerate(layers):
        vls[n] = root if i == 0 else s.view_layers.new(n)
    for n, vl in vls.items():
        vl.use_pass_z = True
        vl.cycles.denoising_store_passes = True
        for g in groups:
            if g not in vl.lightgroups:
                vl.lightgroups.add(name=g)
        for c in vl.layer_collection.children:
            # Подвижная вещь не оставляет тень и отражение в чужих слоях.
            c.exclude = c.name in movable and c.name not in layers[n]
            c.indirect_only = c.name not in layers[n] and c.name != "lights"
    s.use_nodes = True
    nt = s.node_tree
    nt.nodes.clear()
    fo = nt.nodes.new("CompositorNodeOutputFile")
    fo.base_path = str(OUT)
    fo.format.file_format = "OPEN_EXR"
    fo.format.color_depth = "16"
    fo.format.color_mode = "RGBA"
    fo.format.exr_codec = "DWAA"
    fo.file_slots.clear()
    for n, vl in vls.items():
        rl = nt.nodes.new("CompositorNodeRLayers")
        rl.layer = vl.name
        for g in groups:
            out = rl.outputs.get("Combined_" + g) or rl.outputs.get(g)
            dn = nt.nodes.new("CompositorNodeDenoise")
            dn.prefilter = "FAST"
            nt.links.new(out, dn.inputs["Image"])
            nt.links.new(rl.outputs["Denoising Normal"], dn.inputs["Normal"])
            nt.links.new(rl.outputs["Denoising Albedo"], dn.inputs["Albedo"])
            sa = nt.nodes.new("CompositorNodeSetAlpha")
            sa.mode = "REPLACE_ALPHA"
            nt.links.new(dn.outputs[0], sa.inputs[0])
            nt.links.new(rl.outputs["Alpha"], sa.inputs[1])
            slot = f"{name}.{n}.{g}."
            fo.file_slots.new(slot)
            nt.links.new(sa.outputs[0], fo.inputs[slot])
    s.cycles.samples = spp
    s.render.filepath = str(OUT / "tmp")
    bpy.ops.render.render(write_still=False)
    s.use_nodes = False
    if depth:
        c = s.camera.data
        dof, spp0 = c.dof.use_dof, s.cycles.samples
        c.dof.use_dof = False
        s.cycles.samples = 1
        s.cycles.use_adaptive_sampling = False
        fw = s.cycles.filter_width
        s.cycles.filter_width = 0.01
        s.use_nodes = True
        nt.nodes.clear()
        fo = nt.nodes.new("CompositorNodeOutputFile")
        fo.base_path = str(OUT)
        fo.format.file_format = "OPEN_EXR"
        fo.format.color_depth = "32"
        fo.format.color_mode = "RGB"
        fo.format.exr_codec = "ZIP"
        fo.file_slots.clear()
        for n, vl in vls.items():
            rl = nt.nodes.new("CompositorNodeRLayers")
            rl.layer = vl.name
            slot = f"{name}.{n}.z."
            fo.file_slots.new(slot)
            nt.links.new(rl.outputs["Depth"], fo.inputs[slot])
        bpy.ops.render.render(write_still=False)
        s.cycles.filter_width = fw
        c.dof.use_dof = dof
        s.cycles.samples = spp0
        s.use_nodes = False
    for n in list(vls)[1:]:
        s.view_layers.remove(vls[n])
    cam = s.camera
    mw = cam.matrix_world
    info = dict(
        w=w, h=h, over=OVER, layers={k: 1 for k in layers}, groups=groups,
        f=cam.data.lens / cam.data.sensor_height * h,
        eye=list(mw.translation), rot=[list(r) for r in mw.to_3x3()],
        shift=[cam.data.shift_x, cam.data.shift_y],
    )
    jp = OUT / f"{name}.json"
    if jp.exists():  # допекли часть слоёв: остальные остаются прежними
        was = json.loads(jp.read_text())
        if was["w"] == w:
            info["layers"] = {**was["layers"], **info["layers"]}
    jp.write_text(json.dumps(info))

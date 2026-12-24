"""Сцена, материалы, свет и простые формы. Blender 4.5, Cycles на процессоре. Метры, Z вверх.

Всё построено кодом: карт, готовых моделей и картинок нейросетей нет.
"""
import bpy, bmesh, os, sys, math, random
import numpy as np
from math import sin, cos, pi, radians, sqrt, exp
from mathutils import Vector, Matrix, Euler, Quaternion

POD = os.environ["POD"]
FPS = 30
s = None
MATS = {}


def lin(h):
    v = [int(h[i : i + 2], 16) / 255 for i in (0, 2, 4)]
    return tuple(x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4 for x in v)


def stage(sky="7f8fb0", power=0.55, exposure=0.0, look="AgX - Medium High Contrast"):
    global s
    bpy.ops.wm.read_factory_settings(use_empty=True)
    MATS.clear()
    s = bpy.context.scene
    s.render.engine = "CYCLES"
    s.render.fps = FPS
    c = s.cycles
    c.device = "CPU"
    c.max_bounces, c.diffuse_bounces, c.glossy_bounces, c.transmission_bounces = 4, 2, 2, 3
    c.transparent_max_bounces = 12
    c.caustics_reflective = c.caustics_refractive = False
    c.sample_clamp_indirect = 2.5
    c.sample_clamp_direct = 12
    c.blur_glossy = 1.0
    c.use_light_tree = False
    c.use_adaptive_sampling = True
    c.adaptive_threshold = 0.03
    c.use_denoising = True
    c.denoiser = "OPENIMAGEDENOISE"
    c.denoising_input_passes = "RGB_ALBEDO_NORMAL"
    c.denoising_prefilter = "FAST"
    c.denoising_quality = os.getenv("DNQ", "BALANCED")
    s.render.threads_mode = "FIXED"
    s.render.threads = int(os.getenv("NT", 4))
    s.render.use_persistent_data = True
    s.render.resolution_x, s.render.resolution_y = 1080, 1920
    s.view_settings.view_transform = "AgX"
    s.view_settings.look = look
    s.view_settings.exposure = exposure
    w = s.world = bpy.data.worlds.new("Air")
    w.use_nodes = True
    b = w.node_tree.nodes["Background"]
    b.inputs[0].default_value = (*lin(sky), 1)
    b.inputs[1].default_value = power
    return s


def link(o, col=None):
    (col or s.collection).objects.link(o)
    return o


# ------------------------------------------------------------- материалы
class Nt:
    """Короткая запись узлов."""

    def __init__(self, m):
        self.t = m.node_tree
        self.p = self.t.nodes["Principled BSDF"]

    def n(self, kind, **k):
        x = self.t.nodes.new(kind)
        for a, b in k.items():
            if a.startswith("i_"):
                x.inputs[int(a[2:]) if a[2:].isdigit() else a[2:].replace("_", " ")].default_value = b
            else:
                setattr(x, a, b)
        return x

    def l(self, a, b):
        self.t.links.new(a, b)

    def img(self, name, sx, sy=None, coord="Object", turn=0.0, box=False):
        """Готовый рисунок поверхности; sx — повторов на метр."""
        im = bpy.data.images.load(f"{POD}/tex/{name}.png", check_existing=True)
        im.colorspace_settings.name = "Non-Color"
        tc = self.n("ShaderNodeTexCoord")
        mp = self.n("ShaderNodeMapping")
        mp.inputs["Scale"].default_value = (sx, sy or sx, sx)
        mp.inputs["Rotation"].default_value = (0, 0, turn)
        self.l(tc.outputs[coord], mp.inputs[0])
        x = self.n("ShaderNodeTexImage", image=im, interpolation="Linear")
        if box:
            x.projection, x.projection_blend = "BOX", 0.2
        self.l(mp.outputs[0], x.inputs[0])
        return x.outputs[0]

    def ramp(self, src, stops):
        r = self.n("ShaderNodeValToRGB")
        e = r.color_ramp.elements
        while len(e) < len(stops):
            e.new(0.5)
        for x, (p, c) in zip(e, stops):
            x.position = p
            x.color = (*(lin(c) if isinstance(c, str) else (c,) * 3), 1)
        self.l(src, r.inputs[0])
        return r.outputs[0]

    def bump(self, h, dist, strength=1.0):
        b = self.n("ShaderNodeBump", i_Strength=strength, i_Distance=dist)
        self.l(h, b.inputs["Height"])
        self.l(b.outputs[0], self.p.inputs["Normal"])


def mat(name, c="888888", rough=0.5, metal=0.0, coat=0.0, spec=0.5, sss=0.0, rad=(1, 0.35, 0.2), scale=0.006, sheen=0.0, emit=0.0, alpha=1.0, trans=0.0, ior=1.45, fn=None):
    if name in MATS:
        return MATS[name]
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    t = Nt(m)
    p = t.p
    b = lin(c)
    p.inputs["Base Color"].default_value = (*b, 1)
    p.inputs["Roughness"].default_value = rough
    p.inputs["Metallic"].default_value = metal
    p.inputs["Coat Weight"].default_value = coat
    p.inputs["Coat Roughness"].default_value = 0.12
    p.inputs["Specular IOR Level"].default_value = spec
    p.inputs["Subsurface Weight"].default_value = sss
    p.inputs["Subsurface Radius"].default_value = rad
    p.inputs["Subsurface Scale"].default_value = scale
    p.inputs["Sheen Weight"].default_value = sheen
    p.inputs["Emission Color"].default_value = (*b, 1)
    p.inputs["Emission Strength"].default_value = emit
    p.inputs["Alpha"].default_value = alpha
    p.inputs["Transmission Weight"].default_value = trans
    p.inputs["IOR"].default_value = ior
    m.cycles.emission_sampling = "NONE"
    if fn:
        fn(t)
    MATS[name] = m
    return m


def skin(name, c="e9a47e", flush="d9694f", age=0.0):
    """Кожа: мягкий свет внутри, теплее на кончиках пальцев и костяшках."""

    def f(t):
        a = t.n("ShaderNodeAttribute", attribute_name="flush")
        m1 = t.n("ShaderNodeMix", data_type="RGBA")
        m1.inputs[6].default_value = (*lin(c), 1)
        m1.inputs[7].default_value = (*lin(flush), 1)
        k = t.n("ShaderNodeMath", operation="MULTIPLY", i_1=0.62)
        t.l(a.outputs["Fac"], k.inputs[0])
        t.l(k.outputs[0], m1.inputs[0])
        out = m1.outputs[2]
        if age:  # возрастные пятна
            r = t.ramp(t.img("clouds", 11.0, box=True), [(0.66, 0.0), (0.74, 1.0)])
            m2 = t.n("ShaderNodeMix", data_type="RGBA")
            q = t.n("ShaderNodeMath", operation="MULTIPLY", i_1=0.30 * age)
            t.l(r, q.inputs[0])
            t.l(q.outputs[0], m2.inputs[0])
            t.l(out, m2.inputs[6])
            m2.inputs[7].default_value = (*lin("a8603c"), 1)
            out = m2.outputs[2]
        t.l(out, t.p.inputs["Base Color"])

    return mat(name, c, rough=0.46, sss=0.30, rad=(1.0, 0.36, 0.20), scale=0.0085, spec=0.42, fn=f)


def cloth(name, c, stripe=None, weave=900.0, sheen=0.35):
    def f(t):
        if stripe:
            tc = t.n("ShaderNodeTexCoord")
            w = t.n("ShaderNodeTexWave", wave_type="BANDS", bands_direction="X", i_Scale=stripe[1])
            t.l(tc.outputs["UV"], w.inputs["Vector"])
            t.l(t.ramp(w.outputs["Fac"], [(0.93, c), (0.985, stripe[0])]), t.p.inputs["Base Color"])

    return mat(name, c, rough=0.86, spec=0.25, sheen=sheen, fn=f)


def leather(name, c, scale=16.0, rough=0.52, coat=0.0, spec=0.35):
    def f(t):
        t.bump(t.img("leather", scale), 0.0003, 0.30)
        b = lin(c)
        m = t.n("ShaderNodeMix", data_type="RGBA")
        m.inputs[6].default_value = (*[x * 0.94 for x in b], 1)
        m.inputs[7].default_value = (*[min(1, x * 1.06) for x in b], 1)
        t.l(t.img("clouds", 1.7), m.inputs[0])
        t.l(m.outputs[2], t.p.inputs["Base Color"])

    return mat(name, c, rough=rough, coat=coat, spec=spec, fn=f)


def wood(name, c="7a3a1c", dark="4a1e0e", scale=(0.7, 3.0), rough=0.32, coat=0.45, box=False, turn=0.0):
    """Полосы крупные и спокойные, как в мультике."""

    def f(t):
        t.l(t.ramp(t.img("grain", scale[0], scale[1], box=box, turn=turn), [(0.22, dark), (0.58, c), (0.85, c)]), t.p.inputs["Base Color"])

    return mat(name, c, rough=rough, coat=coat, fn=f)


def brass(name="brass", c="e8a94a", rough=0.24):
    return mat(name, c, rough=rough, metal=1.0)


def picture(name, path, rough=0.72, emit=0.0, alpha=False, color=True):
    """Лист с рисунком: бумага, экран, небо."""

    def f(t):
        im = bpy.data.images.load(path, check_existing=True)
        if not color:
            im.colorspace_settings.name = "Non-Color"
        x = t.n("ShaderNodeTexImage", image=im, extension="EXTEND", interpolation="Cubic")
        t.l(x.outputs[0], t.p.inputs["Base Color"])
        if emit:
            t.l(x.outputs[0], t.p.inputs["Emission Color"])
        if alpha:
            t.l(x.outputs[1], t.p.inputs["Alpha"])

    return mat(name, "ffffff", rough=rough, emit=emit, spec=0.3, fn=f)


# ------------------------------------------------------------- формы
def smooth(o, deg=38):
    me = o.data
    me.polygons.foreach_set("use_smooth", [True] * len(me.polygons))
    bpy.context.view_layer.objects.active = o
    with bpy.context.temp_override(object=o, active_object=o, selected_objects=[o], selected_editable_objects=[o]):
        bpy.ops.object.shade_smooth_by_angle(angle=radians(deg))
    return o


def mesh(name, verts, faces, m=None, uv=None, sm=None, col=None):
    me = bpy.data.meshes.new(name)
    me.from_pydata([tuple(map(float, v)) for v in verts], [], [tuple(f) for f in faces])
    if uv is not None:
        l = me.uv_layers.new(name="UVMap")
        for i, lp in enumerate(me.loops):
            l.data[i].uv = uv[lp.vertex_index]
    me.update()
    if m:
        me.materials.append(m)
    o = link(bpy.data.objects.new(name, me), col)
    if sm:
        smooth(o, sm)
    return o


def bevel(o, r, n=3):
    b = o.modifiers.new("b", "BEVEL")
    b.width = r
    b.segments = n
    b.limit_method = "ANGLE"
    b.angle_limit = radians(35)
    b.harden_normals = True
    o.data.polygons.foreach_set("use_smooth", [True] * len(o.data.polygons))
    return o


def box(name, m, c, d, r=0.002, rot=None, parent=None, n=3):
    """c — середина, d — размеры. Грани скруглены."""
    x, y, z = (k / 2 for k in d)
    v = [(-x, -y, -z), (x, -y, -z), (x, y, -z), (-x, y, -z), (-x, -y, z), (x, -y, z), (x, y, z), (-x, y, z)]
    f = [(0, 3, 2, 1), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)]
    o = mesh(name, v, f, m)
    if r:
        bevel(o, r, n)
    o.location = c
    if rot:
        o.rotation_euler = rot
    if parent:
        o.parent = parent
    return o


def lathe(name, m, prof, c=(0, 0, 0), n=48, parent=None, sm=40, rot=None):
    """Тело вращения: prof = [(r, z), ...]."""
    v, f = [], []
    for r, z in prof:
        for i in range(n):
            a = 2 * pi * i / n
            v.append((r * cos(a), r * sin(a), z))
    for j in range(len(prof) - 1):
        for i in range(n):
            k = (i + 1) % n
            f.append((j * n + i, j * n + k, (j + 1) * n + k, (j + 1) * n + i))
    f.append(tuple(range(n))[::-1])
    f.append(tuple((len(prof) - 1) * n + i for i in range(n)))
    o = mesh(name, v, f, m, sm=sm)
    o.location = c
    if rot:
        o.rotation_euler = rot
    if parent:
        o.parent = parent
    return o


def rod(name, m, a, b, r, n=20, parent=None, r2=None):
    a, b = Vector(a), Vector(b)
    o = lathe(name, m, [(r, 0), (r2 or r, (b - a).length)], n=n, parent=parent)
    o.location = a
    o.rotation_mode = "QUATERNION"
    o.rotation_quaternion = (b - a).to_track_quat("Z", "Y")
    return o


def sheet(name, m, w, h, c=(0, 0, 0), nx=1, ny=1, fn=None, parent=None, thick=0.0):
    """Лист: UV 0..1, fn(u, v) добавляет изгиб."""
    v, uv, f = [], [], []
    for j in range(ny + 1):
        for i in range(nx + 1):
            a, b = i / nx, j / ny
            p = [(a - 0.5) * w, (b - 0.5) * h, 0]
            if fn:
                p = [x + y for x, y in zip(p, fn(a, b))]
            v.append(p)
            uv.append((a, b))
    for j in range(ny):
        for i in range(nx):
            k = j * (nx + 1) + i
            f.append((k, k + 1, k + nx + 2, k + nx + 1))
    o = mesh(name, v, f, m, uv, sm=60 if nx > 1 or ny > 1 else None)
    if thick:
        t = o.modifiers.new("t", "SOLIDIFY")
        t.thickness = thick
        t.offset = -1
    o.location = c
    if parent:
        o.parent = parent
    return o


def empty(name, c=(0, 0, 0), parent=None):
    o = link(bpy.data.objects.new(name, None))
    o.location = c
    if parent:
        o.parent = parent
    return o


def text(t, m, size, font, c=(0, 0, 0), rot=(0, 0, 0), ext=0.0, bev=0.0, parent=None, align="CENTER"):
    cu = bpy.data.curves.new("t", "FONT")
    cu.body = t
    cu.font = bpy.data.fonts.load(font, check_existing=True)
    cu.size = size
    cu.extrude = ext
    cu.bevel_depth = bev
    cu.bevel_resolution = 2
    cu.align_x, cu.align_y = align, "CENTER"
    cu.materials.append(m)
    o = link(bpy.data.objects.new("t", cu))
    o.location, o.rotation_euler = c, rot
    if parent:
        o.parent = parent
    return o


# ------------------------------------------------------------- свет и камера
def aim(o, target):
    d = Vector(target) - o.location
    o.rotation_mode = "QUATERNION"
    o.rotation_quaternion = d.to_track_quat("-Z", "Y")
    return o


def area(name, pos, target, c, power, size, sy=None, spread=180):
    l = bpy.data.lights.new(name, "AREA")
    l.shape = "RECTANGLE"
    l.size, l.size_y = size, sy or size
    l.energy = power
    l.color = lin(c)
    l.spread = radians(spread)
    o = link(bpy.data.objects.new(name, l))
    o.location = pos
    return aim(o, target)


def sun(name, d, c, power, angle=3.0):
    l = bpy.data.lights.new(name, "SUN")
    l.energy, l.angle, l.color = power, radians(angle), lin(c)
    o = link(bpy.data.objects.new(name, l))
    o.rotation_mode = "QUATERNION"
    o.rotation_quaternion = Vector(d).to_track_quat("-Z", "Y")
    return o


def camera(lens=35, fstop=None):
    c = bpy.data.cameras.new("Cam")
    c.sensor_fit = "VERTICAL"
    c.sensor_height = 36
    c.lens = lens
    c.clip_start = 0.004
    c.clip_end = 600
    if fstop:
        c.dof.use_dof = True
        c.dof.aperture_fstop = fstop
    o = link(bpy.data.objects.new("Cam", c))
    o.rotation_mode = "QUATERNION"
    s.camera = o
    return o


def shoot(cam, eye, at, f=None, roll=0.0, focus=None, lens=None, up=0.0):
    """Поставить камеру; f — записать ключ на кадре. up — поднять картинку на долю высоты: снизу место под титры."""
    cam.data.shift_y = -up
    e, a = Vector(eye), Vector(at)
    q = (a - e).to_track_quat("-Z", "Y") @ Quaternion((0, 0, 1), radians(roll))
    if cam.rotation_quaternion.dot(q) < 0:
        q.negate()
    cam.location, cam.rotation_quaternion = e, q
    cam.data.dof.focus_distance = (Vector(focus) - e).length if focus is not None else (a - e).length
    if lens:
        cam.data.lens = lens
    if f is not None:
        cam.keyframe_insert("location", frame=f)
        cam.keyframe_insert("rotation_quaternion", frame=f)
        cam.data.dof.keyframe_insert("focus_distance", frame=f)
        cam.data.keyframe_insert("shift_y", frame=f)
        if lens:
            cam.data.keyframe_insert("lens", frame=f)


def key(o, f, loc=None, rot=None, scale=None, hide=None, M=None):
    """Ключ на кадре. Между кадрами движение линейное, поэтому ключ пишется на каждый кадр."""
    if M is not None:
        l, q, sc = M.decompose()
        o.rotation_mode = "QUATERNION"
        if o.rotation_quaternion.dot(q) < 0:
            q.negate()
        o.location, o.rotation_quaternion, o.scale = l, q, sc
        for p in ("location", "rotation_quaternion", "scale"):
            o.keyframe_insert(p, frame=f)
        return
    if loc is not None:
        o.location = loc
        o.keyframe_insert("location", frame=f)
    if rot is not None:
        if len(rot) == 4:
            o.rotation_mode = "QUATERNION"
            o.rotation_quaternion = rot
            o.keyframe_insert("rotation_quaternion", frame=f)
        else:
            o.rotation_euler = rot
            o.keyframe_insert("rotation_euler", frame=f)
    if scale is not None:
        o.scale = (scale,) * 3 if isinstance(scale, (int, float)) else scale
        o.keyframe_insert("scale", frame=f)
    if hide is not None:
        o.hide_render = hide
        o.keyframe_insert("hide_render", frame=f)


def linear():
    for a in bpy.data.actions:
        for c in getattr(a, "fcurves", []):
            for k in c.keyframe_points:
                k.interpolation = "CONSTANT" if c.data_path == "hide_render" else "LINEAR"


def render(path, w=540, spp=16, blur=False):
    s.render.resolution_x, s.render.resolution_y = w, round(w * 16 / 9)
    s.cycles.samples = spp
    s.render.use_motion_blur = blur
    s.render.motion_blur_shutter = 0.5
    s.render.image_settings.file_format = "PNG"
    s.render.filepath = path
    bpy.ops.render.render(write_still=True)


# ------------------------------------------------------------- движение
def ease(x, a=0.0, b=1.0):
    x = min(1, max(0, (x - a) / (b - a)))
    return x * x * (3 - 2 * x)


def outc(x, a=0.0, b=1.0):
    x = min(1, max(0, (x - a) / (b - a)))
    return 1 - (1 - x) ** 3


def inc(x, a=0.0, b=1.0):
    x = min(1, max(0, (x - a) / (b - a)))
    return x**3


def mix(a, b, k):
    if hasattr(a, "__len__"):
        return tuple(x + (y - x) * k for x, y in zip(a, b))
    return a + (b - a) * k


def path(t, keys, e=ease):
    """keys = [(время, значение), ...] — плавно между ними."""
    if t <= keys[0][0]:
        return keys[0][1]
    for (a, x), (b, y) in zip(keys, keys[1:]):
        if t <= b:
            return mix(x, y, e(t, a, b))
    return keys[-1][1]

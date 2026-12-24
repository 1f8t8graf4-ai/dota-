"""Office set and props, Blender 4.5 Cycles. No image inputs."""

import bpy as b, sys, os, random, math
from math import *
from mathutils import Vector, Matrix
from pathlib import Path
from functools import lru_cache

r = random.Random(44)
U = r.uniform
d = Path(os.environ["TEMP"]) / "nfStudy"
d.mkdir(exist_ok=True, parents=True)
b.ops.wm.read_factory_settings(use_empty=True)
sc = b.context.scene
sc.render.engine = "CYCLES"
p = b.context.preferences.addons["cycles"].preferences
try:
    p.compute_device_type = "OPTIX"
except TypeError:
    p.compute_device_type = "NONE"
p.get_devices()
gpu = False
for dev in p.devices:
    dev.use = dev.type == "OPTIX"
    gpu |= dev.use
sc.cycles.device = "GPU" if gpu else "CPU"
sc.cycles.use_denoising = True
sc.cycles.samples = int(os.environ.get("SAMPLES", 8))
sc.cycles.max_bounces = 5
sc.cycles.diffuse_bounces = 2
sc.cycles.sample_clamp_indirect = 4
sc.render.resolution_x = int(os.environ.get("W", 432))
sc.render.resolution_y = int(sc.render.resolution_x * 16 / 9)
sc.render.resolution_percentage = 100
sc.view_settings.view_transform = "AgX"
sc.view_settings.look = "AgX - Medium High Contrast"
sc.world = b.data.worlds.new("Blue hour")
sc.world.use_nodes = True
sc.world.node_tree.nodes["Background"].inputs[0].default_value = (0.165, 0.28, 0.59, 1)
sc.world.node_tree.nodes["Background"].inputs[1].default_value = 0.31


def rgb(v):
    return tuple((a / 255) ** 2.2 for a in bytes.fromhex(v)) + (1,)


@lru_cache(None)
def mat(c, rough=0.52, metal=0.0, shine=0.0, kind=""):
    m = b.data.materials.new(kind + " " + c)
    m.use_nodes = True
    g = m.node_tree
    f = g.nodes.new
    link = g.links.new
    s = g.nodes.get("Principled BSDF")
    q = s.inputs
    q["Base Color"].default_value = rgb(c)
    q["Roughness"].default_value = rough
    q["Metallic"].default_value = metal
    if shine:
        q["Emission Color"].default_value = rgb(c)
        q["Emission Strength"].default_value = shine
    if not kind:
        return m
    t = f("ShaderNodeTexCoord")
    v = f("ShaderNodeVectorMath")
    v.operation = "MULTIPLY"
    link(t.outputs["Object"], v.inputs[0])
    v.inputs[1].default_value = {
        "oak": (1.7, 64, 98),
        "wall": (55, 33, 1.8),
        "cloth": (335, 336, 340),
        "grain": (183, 182, 156),
        "paper": (560, 560, 560),
    }[kind]
    noise = f("ShaderNodeTexNoise")
    link(v.outputs[0], noise.inputs[0])
    noise.inputs["Scale"].default_value = 1.6
    noise.inputs["Detail"].default_value = 4.5
    noise.inputs["Distortion"].default_value = 0.34 if kind in ("oak", "wall") else 0.09
    ramp = f("ShaderNodeValToRGB")
    link(noise.outputs["Fac"], ramp.inputs[0])
    mul = {
        "wall": 0.34,
        "oak": 0.39,
        "cloth": 0.60,
        "paper": 0.92,
        "grain": 0.48,
    }[kind]
    for e, i, h in zip(ramp.color_ramp.elements, (mul, 1.25), (0.23, 0.76)):
        e.color = tuple(a * i for a in rgb(c)[:3]) + (1,)
        e.position = h
    link(ramp.outputs[0], q["Base Color"])
    bump = f("ShaderNodeBump")
    bump.inputs["Strength"].default_value = 0.38 if kind != "paper" else 0.1
    bump.inputs["Distance"].default_value = (
        0.0014 if kind in ("oak", "wall") else 0.00039
    )
    link(noise.outputs["Fac"], bump.inputs["Height"])
    link(bump.outputs["Normal"], q["Normal"])
    if kind == "cloth":
        q["Sheen Weight"].default_value = 0.19
    return m


def wood(c):
    return mat(c, 0.38, kind="oak")


def fabric(c):
    return mat(c, 0.68, kind="cloth")


def light(c, w):
    return mat(c, 0.34, 0, w)


ink = mat("151927", 0.35)
steel = mat("293347", 0.29, 0.74)
brass = mat("dd9f55", 0.25, 0.78)
chrome = mat("cfd6dd", 0.22, 0.91)
suede = mat("492320", 0.42, kind="grain")
navy = fabric("233654")
shirt = fabric("ffebce")


def obj(n, data, loc, mt=None, parent=None):
    o = b.data.objects.new(n, data)
    sc.collection.objects.link(o)
    o.parent = parent
    o.location = loc
    if mt:
        o.data.materials.append(mat(mt) if isinstance(mt, str) else mt)
    return o


def mesh(n, vs, fs, loc, mt, parent=None, smooth=False):
    a = b.data.meshes.new(n)
    a.from_pydata(vs, [], fs)
    a.update()
    if smooth:
        a.polygons.foreach_set("use_smooth", [True] * len(fs))
    return obj(n, a, loc, mt, parent)


def group(p, ang=(0, 0, 0), parent=None, name="Group"):
    a = obj(name, None, p, None, parent)
    a.rotation_euler = ang
    return a


def bevel(o, amt):
    if amt:
        q = o.modifiers.new("Edge catches", "BEVEL")
        q.width = amt
        q.segments = 4
        o.modifiers.new("Panel normals", "WEIGHTED_NORMAL")
    return o


def block(p, size, mt, t=0, parent=None, rot=(0, 0, 0)):
    x, y, z = [i / 2 for i in size]
    v = [(a * x, c * y, e * z) for e in (-1, 1) for c in (-1, 1) for a in (-1, 1)]
    f = [
        (0, 2, 3, 1),
        (4, 5, 7, 6),
        (0, 1, 5, 4),
        (1, 3, 7, 5),
        (2, 6, 7, 3),
        (0, 4, 6, 2),
    ]
    o = mesh("Block", v, f, p, mt, parent)
    o.rotation_euler = rot
    return bevel(o, t)


def turn(p, size, mt, prof=None, parent=None, n=36, rot=(0, 0, 0), shape=1):
    if prof == None:
        prof = [(sin(i * pi / 20), cos(i * pi / 20)) for i in range(-10, 11)]
    x, y, z = size
    v = []
    f = []
    for j, (h, rad) in enumerate(prof):
        for i in range(n):
            a = 2 * pi * i / n
            v.append(
                (
                    x * rad * copysign(abs(cos(a)) ** shape, cos(a)),
                    y * rad * copysign(abs(sin(a)) ** shape, sin(a)),
                    z * h,
                )
            )
            if j:
                k = (j - 1) * n + i
                l = (j - 1) * n + (i + 1) % n
                f.append((k, l, l + n, k + n))
    o = mesh("Turn", v, f, p, mt, parent, True)
    o.rotation_euler = rot
    return o


rod = ((-1, 0), (-1, 0.965), (-0.98, 1), (0.98, 1), (1, 0.965), (1, 0))


def stick(a, c, rad, mt, parent=None, prof=rod, n=16):
    x = Vector(a)
    y = Vector(c)
    s = y - x
    o = turn((x + y) / 2, (rad, rad, s.length / 2), mt, prof, parent, n)
    o.rotation_euler = s.to_track_quat("Z", "Y").to_euler()
    return o


def path(pts, w, mt, parent=None, loop=False):
    a = b.data.curves.new("Seam", "CURVE")
    a.dimensions = "3D"
    a.bevel_depth = w
    a.bevel_resolution = 2
    a.resolution_u = 6
    a.use_fill_caps = True
    q = a.splines.new("BEZIER")
    q.bezier_points.add(len(pts) - 1)
    q.use_cyclic_u = loop
    for v, z in zip(q.bezier_points, pts):
        v.co = z
        v.handle_left_type = v.handle_right_type = "AUTO"
    return obj("Piping", a, (0, 0, 0), mt, parent)


def poly(pts, mt, parent=None, t=0.004):
    x = mesh("Detail", pts, [tuple(range(len(pts)))], (0, 0, 0), mt, parent)
    s = x.modifiers.new("Fold", "SOLIDIFY")
    s.thickness = t
    return bevel(x, t * 0.35)


def lamp(p, aim, c, w, size):
    a = b.data.lights.new("Softbox", "AREA")
    a.energy = w
    a.color = rgb(c)[:3]
    a.shape = "DISK"
    a.size = size
    o = obj("Light", a, p)
    o.rotation_euler = (Vector(aim) - Vector(p)).to_track_quat("-Z", "Y").to_euler()


def room():
    # Oak parquet in staggered runs, walnut mullions, inset brass hardware
    block((0, 0.3, -0.064), (8, 9, 0.095), ink)
    for j in range(32):
        for i in range(-2, 3):
            block(
                (i * 1.35 + (j % 3) * 0.45, -3 + j * 0.151, -0.017),
                (1.348, 0.15, 0.034),
                wood(r.choice(["834830", "945539", "824029", "8b4b2b"])),
                0.0013,
            )
    for x in (-1.84, -0.74, 1.14, 2.4):
        block((x, 1.22, 1.5), (0.056, 0.123, 3.0), steel, 0.008)
        block((x - 0.019, 1.147, 1.5), (0.01, 0.019, 3), brass, 0.003)
    for z in (0.27, 2.61):
        block((0, 1.20, z), (5, 0.12, 0.064), steel, 0.004)
    block((0, 1.225, 0.115), (6, 0.158, 0.24), wood("50281e"), 0.01)
    block((0, 1.195, 0.25), (6, 0.182, 0.025), brass, 0.004)
    # City layers. Lit windows have their own treatment, a few cold offices, a lot of blank masonry.
    skyline()
    block((0, 2.12, 2.99), (6.1, 4.8, 0.12), wood("804b2b"))
    # Dark built-ins and amber lamps
    bookcase = group((-0.996, 0.576, 0), (0, 0, 0.55))
    for i in range(13):
        block(
            (-0.666 + 0.111 * i, 0.162, 1.49),
            (0.109, 0.041, 3),
            mat("73361e", 0.44, kind="wall"),
            0.002,
            bookcase,
        )
    clockface(bookcase)
    for x in [-0.601, 0.613]:
        block(
            (x, 0, 1.5),
            (0.057, 0.383, 3),
            mat("643225", 0.47, kind="wall"),
            0.006,
            bookcase,
        )
        block((x, -0.195, 1.5), (0.008, 0.015, 3), brass, 0.002, bookcase)
    for j, z in enumerate([0.09, 0.55, 0.985, 1.52, 2.008, 2.5]):
        block((0, 0, z), (1.198, 0.391, 0.046), wood("7d4227"), 0.005, bookcase)
        block(
            (0, -0.191, z - 0.036),
            (1.15, 0.011, 0.014),
            light("ffad51", 5),
            0.004,
            bookcase,
        )
        if j in (0, 1, 3):
            for i in range(13):
                x = -0.506 + 0.053 * i + (0.26 if j == 1 else 0)
                h = U(0.222, 0.332)
                block(
                    (x, 0.001, z + 0.023 + h / 2),
                    (0.051, 0.248, h),
                    mat(
                        r.choice(
                            ["41313b", "353835", "683221", "1c2433", "a55e34", "163535"]
                        ),
                        kind="grain",
                    ),
                    0.004,
                    bookcase,
                )
                spines(group((0, 0, z + 0.023), parent=bookcase), x, h)
    ball = turn((-0.194, 0, 1.257), (0.168, 0.168, 0.168), "11283d", parent=bookcase)
    for i in range(5):
        path(
            [
                (
                    -0.194 + 0.174 * cos(a * pi / 12) * cos(i * 0.62),
                    0.174 * cos(a * pi / 12) * sin(i * 0.62),
                    1.257 + 0.174 * sin(a * pi / 12),
                )
                for a in range(24)
            ],
            0.0024,
            brass,
            bookcase,
            True,
        )
    stick((-0.194, 0, 1.009), (-0.194, 0, 1.104), 0.021, brass, bookcase)
    stick((-0.194, 0, 1.01), (-0.194, 0, 1.03), 0.109, brass, bookcase)
    for j in range(3):
        block(
            (0.25, 0, 1.03 + j * 0.051),
            (0.31, 0.237, 0.05),
            [suede, shirt, navy][j],
            0.004,
            bookcase,
            (0, 0, 0.031 * j),
        )
    # Plant on the floor, by the glass
    pot = group((0.599, 0.673, 0.012))
    turn(
        (0, 0, 0.178),
        (0.184, 0.184, 0.174),
        mat("234339", 0.3),
        [(-1, 0), (-1, 0.74), (0.89, 1), (1, 0.99), (1, 0)],
        pot,
    )
    stick((0, 0, 0.318), (0, 0, 0.33), 0.186, brass, pot)
    for i in range(32):
        a = i * 2.39
        h = U(0.53, 1.51)
        w = U(0.13, 0.41)
        path(
            [
                (0, 0, 0.317),
                (0.42 * w * cos(a), 0.42 * w * sin(a), h * 0.81),
                (w * cos(a), w * sin(a), h),
            ],
            0.0037,
            "444f1e",
            pot,
        )
        leaf = group((w * cos(a), w * sin(a), h), (0.68, -0.08, a - pi * 0.5), pot)
        leaf_shape(leaf)
    work = group((-0.758, -0.598, 0), (0, 0, -0.21), name="Desk")
    block((0, 0, 0.714), (1.06, 0.716, 0.066), wood("7b3b22"), 0.013, work)
    block((0, 0, 0.665), (1.05, 0.707, 0.019), brass, 0.004, work)
    for x in [-0.463, 0.456]:
        for y in [-0.29, 0.29]:
            block((x, y, 0.325), (0.063, 0.061, 0.649), wood("58281c"), 0.006, work)
            block((x, y, 0.052), (0.069, 0.065, 0.09), brass, 0.004, work)
    block((0, -0.31, 0.563), (0.98, 0.06, 0.194), wood("67341c"), 0.006, work)
    stick((0.153, -0.36, 0.569), (0.309, -0.36, 0.569), 0.01, brass, work)
    desk_detail(work)
    for z in [0.54, 1.0, 1.5, 2.0]:
        lamp((-0.929, 0.342, z - 0.054), (-1, 0.481, z - 0.38), "ff994f", 4, 0.3)
    lamp((-0.88, -1.08, 2.10), (0.1, 0.04, 0.96), "ffc996", 54, 0.92)
    lamp((0.52, 1.076, 1.94), (-0.2, 0.03, 0.8), "9fcaff", 87, 0.87)
    lamp((1.38, -1.32, 1.44), (0.02, 0.06, 1.1), "92baff", 18, 1.39)
    lamp((-0.61, 0.5, 2.32), (0.03, 0.15, 1.13), "ffbb50", 57, 0.48)


def camera():
    cam = b.data.cameras.new("Office")
    o = obj("Camera", cam, (-0.385, -3.45, 1.54))
    sc.camera = o
    aim = (-0.594, 0.04, 1.385)
    o.rotation_euler = (Vector(aim) - o.location).to_track_quat("-Z", "Y").to_euler()
    cam.lens = 46
    cam.sensor_fit = "VERTICAL"
    cam.sensor_height = 32
    cam.dof.use_dof = True
    cam.dof.focus_object = group((-0.459, 0.06, 1.42))
    cam.dof.aperture_fstop = 4.3
    cam.dof.aperture_blades = 8


exec(Path(__file__).with_name("skyline.py").read_text("utf8"))
exec(Path(__file__).with_name("props.py").read_text("utf8"))
room()
camera()
if os.getenv("PORTRAIT"):
    c = sc.camera
    c.location = (0.25, -2.05, 1.49)
    c.rotation_euler = (
        (Vector((-0.114, 0.08, 1.378)) - c.location).to_track_quat("-Z", "Y").to_euler()
    )
    c.data.lens = 54
    c.data.dof.focus_object = group((-0.12, -0.085, 1.434))
    c.data.dof.aperture_fstop = 2.45
elif os.getenv("DETAIL"):
    work = b.data.objects["Desk"]
    b.context.view_layer.update()
    pos = lambda v: work.matrix_world @ Vector(v)
    camera = sc.camera
    cam = camera.data
    camera.location = pos((0.42, -1.127, 1.65))
    camera.rotation_euler = (
        (pos((-0.034, 0.017, 0.915)) - camera.location)
        .to_track_quat("-Z", "Y")
        .to_euler()
    )
    cam.lens = 37.5
    cam.dof.aperture_fstop = 6
    cam.dof.focus_object = group(pos((0.09, -0.028, 0.77)))

sc.render.filepath = str(
    d
    / (
        "portrait.png"
        if os.getenv("PORTRAIT")
        else "detail.png" if os.getenv("DETAIL") else "office.png"
    )
)
sc.render.image_settings.file_format = "PNG"
if os.getenv("SAVE"):
    b.ops.wm.save_as_mainfile(
        filepath=str(d / ("Desk.blend" if os.getenv("DETAIL") else "Office.blend")),
        compress=True,
    )
b.ops.render.render(write_still=True)

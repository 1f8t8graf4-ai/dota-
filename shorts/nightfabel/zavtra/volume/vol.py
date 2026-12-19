"""Общий набор для объёмных роликов NightFabel. Blender 4.5, Cycles.

Всё строится кодом: геометрия, материалы, свет. Готовых моделей,
фотографий и сгенерированных картинок нет.
Единицы — метры. Z вверх.
"""

import bpy, bmesh, math, os, random
from mathutils import Vector, Matrix, Euler

D = bpy.data


# ---------------------------------------------------------------- сцена

def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    sc = bpy.context.scene
    sc.unit_settings.system = "METRIC"
    return sc


def coll(name, parent=None):
    c = D.collections.get(name) or D.collections.new(name)
    p = parent or bpy.context.scene.collection
    if c.name not in [x.name for x in p.children]:
        p.children.link(c)
    return c


def put(obj, c):
    for old in list(obj.users_collection):
        old.objects.unlink(obj)
    c.objects.link(obj)
    return obj


def obj(name, data, c, loc=(0, 0, 0), rot=(0, 0, 0), scl=(1, 1, 1)):
    o = D.objects.new(name, data)
    c.objects.link(o)
    o.location = loc
    o.rotation_euler = rot
    o.scale = scl
    return o


def look_at(o, target, up="Y"):
    d = Vector(target) - o.location
    o.rotation_euler = d.to_track_quat("-Z", up).to_euler()


# ---------------------------------------------------------------- узлы

class NB:
    """Короткая запись графа узлов материала."""

    def __init__(self, tree):
        self.t = tree
        self.N = tree.nodes
        self.L = tree.links

    def new(self, kind, **props):
        n = self.N.new(kind)
        for k, v in props.items():
            setattr(n, k, v)
        return n

    def put(self, sock, v):
        if v is None:
            return
        if isinstance(v, bpy.types.NodeSocket):
            self.L.new(v, sock)
            return
        dv = sock.default_value
        if isinstance(v, (int, float)) and hasattr(dv, "__len__"):
            v = (v, v, v, 1.0)[: len(dv)]
        elif hasattr(v, "__len__") and hasattr(dv, "__len__") and len(v) != len(dv):
            v = (tuple(v) + (1.0,))[: len(dv)]
        sock.default_value = v

    # числа
    def m(self, op, a, b=None, c=None, clamp=False):
        n = self.new("ShaderNodeMath", operation=op)
        n.use_clamp = clamp
        self.put(n.inputs[0], a)
        if b is not None:
            self.put(n.inputs[1], b)
        if c is not None:
            self.put(n.inputs[2], c)
        return n.outputs[0]

    def add(self, a, b):
        return self.m("ADD", a, b)

    def sub(self, a, b):
        return self.m("SUBTRACT", a, b)

    def mul(self, a, b):
        return self.m("MULTIPLY", a, b)

    def gt(self, a, b):
        return self.m("GREATER_THAN", a, b)

    def lt(self, a, b):
        return self.m("LESS_THAN", a, b)

    def lerp(self, f, a, b):
        return self.add(a, self.mul(f, self.sub(b, a)))

    def smooth(self, e0, e1, x):
        n = self.new("ShaderNodeMapRange", interpolation_type="SMOOTHSTEP")
        self.put(n.inputs["Value"], x)
        self.put(n.inputs["From Min"], e0)
        self.put(n.inputs["From Max"], e1)
        return n.outputs["Result"]

    def rng(self, x, a0, a1, b0, b1, clamp=True):
        n = self.new("ShaderNodeMapRange")
        n.clamp = clamp
        self.put(n.inputs["Value"], x)
        self.put(n.inputs["From Min"], a0)
        self.put(n.inputs["From Max"], a1)
        self.put(n.inputs["To Min"], b0)
        self.put(n.inputs["To Max"], b1)
        return n.outputs["Result"]

    # векторы
    def vm(self, op, a, b=None, s=None):
        n = self.new("ShaderNodeVectorMath", operation=op)
        self.put(n.inputs[0], a)
        if b is not None:
            self.put(n.inputs[1], b)
        if s is not None:
            self.put(n.inputs["Scale"], s)
        return n.outputs[0] if op not in ("DOT_PRODUCT", "LENGTH", "DISTANCE") else n.outputs["Value"]

    def sep(self, v):
        n = self.new("ShaderNodeSeparateXYZ")
        self.put(n.inputs[0], v)
        return n.outputs[0], n.outputs[1], n.outputs[2]

    def comb(self, x, y, z):
        n = self.new("ShaderNodeCombineXYZ")
        self.put(n.inputs[0], x)
        self.put(n.inputs[1], y)
        self.put(n.inputs[2], z)
        return n.outputs[0]

    def mixc(self, f, a, b):
        n = self.new("ShaderNodeMix", data_type="RGBA")
        ins = [i for i in n.inputs]
        self.put([i for i in ins if i.name == "Factor" and i.type == "VALUE"][0], f)
        self.put([i for i in ins if i.name == "A" and i.type == "RGBA"][0], a)
        self.put([i for i in ins if i.name == "B" and i.type == "RGBA"][0], b)
        return [o for o in n.outputs if o.type == "RGBA"][0]

    def scale(self, c, s):
        return self.vm("SCALE", c, s=s)

    # текстуры
    def noise(self, vec, scale=1.0, detail=2.0, rough=0.5, dist=0.0, w=None):
        n = self.new("ShaderNodeTexNoise")
        if w is not None:
            n.noise_dimensions = "4D"
            self.put(n.inputs["W"], w)
        self.put(n.inputs["Vector"], vec)
        self.put(n.inputs["Scale"], scale)
        self.put(n.inputs["Detail"], detail)
        self.put(n.inputs["Roughness"], rough)
        self.put(n.inputs["Distortion"], dist)
        return n.outputs["Fac"], n.outputs["Color"]

    def white(self, vec):
        n = self.new("ShaderNodeTexWhiteNoise", noise_dimensions="3D")
        self.put(n.inputs["Vector"], vec)
        return n.outputs["Value"], n.outputs["Color"]

    def ramp(self, fac, stops, mode="LINEAR"):
        n = self.new("ShaderNodeValToRGB")
        cr = n.color_ramp
        cr.interpolation = mode
        while len(cr.elements) > 1:
            cr.elements.remove(cr.elements[-1])
        for i, (p, col) in enumerate(stops):
            e = cr.elements[0] if i == 0 else cr.elements.new(p)
            e.position = p
            e.color = tuple(col) + (1.0,) if len(col) == 3 else col
        self.put(n.inputs[0], fac)
        return n.outputs["Color"]

    def geo(self):
        g = self.new("ShaderNodeNewGeometry")
        return g.outputs["Position"], g.outputs["Normal"]

    def objinfo(self):
        n = self.new("ShaderNodeObjectInfo")
        return n.outputs["Random"], n.outputs["Color"], n.outputs["Location"]

    def bsdf(self, **kw):
        n = self.new("ShaderNodeBsdfPrincipled")
        names = {
            "base": "Base Color", "metal": "Metallic", "rough": "Roughness",
            "normal": "Normal", "coat": "Coat Weight", "coat_rough": "Coat Roughness",
            "emit": "Emission Color", "estr": "Emission Strength", "alpha": "Alpha",
            "trans": "Transmission Weight", "spec": "Specular IOR Level", "ior": "IOR",
            "sss": "Subsurface Weight", "sss_r": "Subsurface Radius", "sheen": "Sheen Weight",
        }
        for k, v in kw.items():
            self.put(n.inputs[names[k]], v)
        return n.outputs[0]


def material(name):
    m = D.materials.get(name)
    if m:
        D.materials.remove(m)
    m = D.materials.new(name)
    m.use_fake_user = True   # MPFB при создании людей чистит неиспользуемые данные
    m.use_nodes = True
    m.node_tree.nodes.clear()
    nb = NB(m.node_tree)
    out = nb.new("ShaderNodeOutputMaterial")
    return m, nb, out


def simple(name, base, rough=0.5, metal=0.0, coat=0.0, emit=None, estr=0.0, alpha=1.0, trans=0.0, ior=1.45):
    m, nb, out = material(name)
    s = nb.bsdf(base=base, rough=rough, metal=metal, coat=coat, alpha=alpha, trans=trans, ior=ior,
                emit=emit or (0, 0, 0), estr=estr)
    nb.L.new(s, out.inputs[0])
    if alpha < 1:
        m.blend_method = "BLEND" if hasattr(m, "blend_method") else None
    return m


def emissive(name, col, strength):
    m, nb, out = material(name)
    e = nb.new("ShaderNodeEmission")
    nb.put(e.inputs[0], col)
    nb.put(e.inputs[1], strength)
    nb.L.new(e.outputs[0], out.inputs[0])
    return m


def k2rgb(k):
    """Цвет излучения по температуре, нормирован к 1 по максимуму."""
    t = k / 100.0
    if t <= 66:
        r = 255
        g = 99.4708025861 * math.log(t) - 161.1195681661
        b = 0 if t <= 19 else 138.5177312231 * math.log(t - 10) - 305.0447927307
    else:
        r = 329.698727446 * ((t - 60) ** -0.1332047592)
        g = 288.1221695283 * ((t - 60) ** -0.0755148492)
        b = 255
    c = [max(0, min(255, x)) / 255.0 for x in (r, g, b)]
    return tuple(x ** 2.2 for x in c)


# ---------------------------------------------------------------- геометрия

def mesh_from(name, verts, faces, c, mat=None, smooth=False, loc=(0, 0, 0)):
    me = D.meshes.new(name)
    me.from_pydata([tuple(v) for v in verts], [], [tuple(f) for f in faces])
    me.update()
    if smooth:
        for p in me.polygons:
            p.use_smooth = True
    if mat:
        me.materials.append(mat)
    return obj(name, me, c, loc)


def box_mesh(name, sx, sy, sz, mat=None, origin="bottom"):
    """Ящик с началом координат в центре нижней грани (или в центре)."""
    me = D.meshes.new(name)
    bm = bmesh.new()
    bmesh.ops.create_cube(bm, size=1.0)
    for v in bm.verts:
        v.co.x *= sx
        v.co.y *= sy
        v.co.z *= sz
        if origin == "bottom":
            v.co.z += sz / 2
    bm.to_mesh(me)
    bm.free()
    if mat:
        me.materials.append(mat)
    return me


def box(name, c, loc, size, mat=None, bevel=0.0, seg=2, origin="bottom", rot=(0, 0, 0)):
    o = obj(name, box_mesh(name, *size, mat=mat, origin=origin), c, loc, rot)
    if bevel > 0:
        b = o.modifiers.new("bev", "BEVEL")
        b.width = bevel
        b.segments = seg
        b.limit_method = "ANGLE"
        for p in o.data.polygons:
            p.use_smooth = True
        if hasattr(o.data, "set_sharp_from_angle"):
            o.data.set_sharp_from_angle(angle=math.radians(35))
    return o


def cyl(name, c, loc, r, h, mat=None, verts=16, rot=(0, 0, 0), cap=True, smooth=True):
    me = D.meshes.new(name)
    bm = bmesh.new()
    bmesh.ops.create_cone(bm, cap_ends=cap, cap_tris=False, segments=verts, radius1=r, radius2=r, depth=h)
    for v in bm.verts:
        v.co.z += h / 2
    bm.to_mesh(me)
    bm.free()
    if smooth:
        for p in me.polygons:
            if len(p.vertices) == 4:
                p.use_smooth = True
    if mat:
        me.materials.append(mat)
    return obj(name, me, c, loc, rot)


def cone(name, c, loc, r1, r2, h, mat=None, verts=16, rot=(0, 0, 0)):
    me = D.meshes.new(name)
    bm = bmesh.new()
    bmesh.ops.create_cone(bm, cap_ends=True, cap_tris=False, segments=verts, radius1=r1, radius2=r2, depth=h)
    for v in bm.verts:
        v.co.z += h / 2
    bm.to_mesh(me)
    bm.free()
    for p in me.polygons:
        p.use_smooth = True
    if mat:
        me.materials.append(mat)
    return obj(name, me, c, loc, rot)


def sphere(name, c, loc, r, mat=None, seg=24, ring=12, scl=(1, 1, 1)):
    me = D.meshes.new(name)
    bm = bmesh.new()
    bmesh.ops.create_uvsphere(bm, u_segments=seg, v_segments=ring, radius=r)
    bm.to_mesh(me)
    bm.free()
    for p in me.polygons:
        p.use_smooth = True
    if mat:
        me.materials.append(mat)
    return obj(name, me, c, loc, scl=scl)


def tube(name, c, pts, r, mat=None, verts=8):
    """Труба по ломаной (провода, перила)."""
    cu = D.curves.new(name, "CURVE")
    cu.dimensions = "3D"
    cu.bevel_depth = r
    cu.bevel_resolution = 1
    sp = cu.splines.new("POLY")
    sp.points.add(len(pts) - 1)
    for p, q in zip(sp.points, pts):
        p.co = (q[0], q[1], q[2], 1)
    if mat:
        cu.materials.append(mat)
    return obj(name, cu, c)


def text(name, c, body, font, size=1.0, loc=(0, 0, 0), rot=(0, 0, 0), mat=None, extrude=0.0, align="CENTER"):
    cu = D.curves.new(name, "FONT")
    cu.body = body
    cu.font = font
    cu.size = size
    cu.extrude = extrude
    cu.align_x = align
    cu.align_y = "CENTER"
    if mat:
        cu.materials.append(mat)
    return obj(name, cu, c, loc, rot)


def instance(src, name, c, loc, rot=(0, 0, 0), scl=(1, 1, 1)):
    o = D.objects.new(name, src.data)
    c.objects.link(o)
    o.location = loc
    o.rotation_euler = rot
    o.scale = scl
    for m in src.modifiers:
        n = o.modifiers.new(m.name, m.type)
        for p in ("width", "segments", "limit_method", "levels", "render_levels"):
            if hasattr(m, p):
                setattr(n, p, getattr(m, p))
    return o


def group_instance(src_coll, name, c, loc, rot=(0, 0, 0), scl=(1, 1, 1), color=None):
    e = D.objects.new(name, None)
    e.instance_type = "COLLECTION"
    e.instance_collection = src_coll
    c.objects.link(e)
    e.location = loc
    e.rotation_euler = rot
    e.scale = scl
    if color is not None:
        e.color = color
    return e


# ---------------------------------------------------------------- рендер

def render_setup(sc, w=720, h=1280, samples=32, fps=24, mb=False, look="AgX - Medium High Contrast",
                 exposure=0.0, threshold=0.03):
    sc.render.engine = "CYCLES"
    cy = sc.cycles
    cy.device = "CPU"
    gpu = os.environ.get("CYCLES_GPU")   # на ПК с видеокартой: CYCLES_GPU=OPTIX или CUDA, HIP, METAL
    if gpu:
        pr = bpy.context.preferences.addons["cycles"].preferences
        pr.compute_device_type = gpu
        pr.get_devices()
        for d in pr.devices:
            d.use = True
        cy.device = "GPU"
    cy.samples = samples
    cy.use_adaptive_sampling = True
    cy.adaptive_threshold = threshold
    cy.use_denoising = True
    cy.denoiser = "OPENIMAGEDENOISE"
    if hasattr(cy, "denoising_prefilter"):
        cy.denoising_prefilter = "ACCURATE"
    cy.use_light_tree = True
    cy.max_bounces = 6
    cy.diffuse_bounces = 2
    cy.glossy_bounces = 3
    cy.transmission_bounces = 4
    cy.volume_bounces = 0
    cy.transparent_max_bounces = 16
    cy.caustics_reflective = False
    cy.caustics_refractive = False
    cy.blur_glossy = 1.0
    cy.sample_clamp_direct = 0.0
    cy.sample_clamp_indirect = 6.0
    sc.render.resolution_x = w
    sc.render.resolution_y = h
    sc.render.resolution_percentage = 100
    sc.render.fps = fps
    sc.render.use_motion_blur = mb
    sc.render.motion_blur_shutter = 0.45
    sc.render.film_transparent = False
    sc.render.use_persistent_data = True
    sc.render.image_settings.file_format = "PNG"
    sc.render.image_settings.color_mode = "RGB"
    sc.view_settings.view_transform = "AgX"
    sc.view_settings.look = look
    sc.view_settings.exposure = exposure


def compositor(sc, fog=(0.10, 0.08, 0.12), fog_amt=0.55, bloom=0.6, mist=(12, 420)):
    """Дымка по глубине и свечение огней."""
    vl = sc.view_layers[0]
    vl.use_pass_mist = True
    w = sc.world
    w.mist_settings.start = mist[0]
    w.mist_settings.depth = mist[1]
    w.mist_settings.falloff = "QUADRATIC"
    sc.use_nodes = True
    nt = sc.node_tree
    nt.nodes.clear()
    rl = nt.nodes.new("CompositorNodeRLayers")
    amt = nt.nodes.new("CompositorNodeMath")
    amt.operation = "MULTIPLY"
    nt.links.new(rl.outputs["Mist"], amt.inputs[0])
    amt.inputs[1].default_value = fog_amt
    mix = nt.nodes.new("CompositorNodeMixRGB")
    mix.blend_type = "MIX"
    nt.links.new(amt.outputs[0], mix.inputs[0])
    nt.links.new(rl.outputs["Image"], mix.inputs[1])
    mix.inputs[2].default_value = tuple(fog) + (1,)
    last = mix.outputs[0]
    if bloom > 0:
        g = nt.nodes.new("CompositorNodeGlare")
        g.glare_type = "BLOOM"
        g.quality = "HIGH"
        for k, v in (("Threshold", 1.2), ("Strength", bloom), ("Size", 0.55), ("Saturation", 1.0)):
            if k in g.inputs:
                g.inputs[k].default_value = v
        nt.links.new(last, g.inputs[0])
        last = g.outputs[0]
    comp = nt.nodes.new("CompositorNodeComposite")
    nt.links.new(last, comp.inputs[0])
    return nt


def night_sky(sc, top=(0.005, 0.007, 0.018), mid=(0.05, 0.04, 0.06), glow=(0.30, 0.14, 0.075), strength=1.0):
    """Ночное небо большого города: снизу оранжевая засветка, сверху тёмные тучи."""
    w = D.worlds.new("Ночь")
    sc.world = w
    w.use_nodes = True
    nt = w.node_tree
    nt.nodes.clear()
    nb = NB(nt)
    out = nb.new("ShaderNodeOutputWorld")
    tc = nb.new("ShaderNodeTexCoord")
    dz = nb.sep(tc.outputs["Generated"])[2]
    h = nb.m("MAXIMUM", dz, 0.0)
    col = nb.ramp(h, [(0.0, glow), (0.08, mid), (0.35, top), (1.0, top)])
    # тучи, подсвеченные городом снизу
    cl, _ = nb.noise(nb.vm("MULTIPLY", tc.outputs["Generated"], (1, 1, 2.5)), scale=3.0, detail=6, rough=0.62)
    clouds = nb.smooth(0.42, 0.75, cl)
    lit = nb.rng(h, 0.0, 0.5, 1.0, 0.0)
    col = nb.mixc(nb.mul(clouds, nb.mul(lit, 0.9)), col, nb.scale(glow, 0.55))
    bg = nb.new("ShaderNodeBackground")
    nb.put(bg.inputs[0], col)
    nb.put(bg.inputs[1], strength)
    nb.L.new(bg.outputs[0], out.inputs[0])
    return w


def camera(name, c, loc, target, lens=28, dof=None, fstop=2.8, clip=(0.05, 4000)):
    cd = D.cameras.new(name)
    cd.lens = lens
    cd.sensor_fit = "AUTO"
    cd.clip_start, cd.clip_end = clip
    o = obj(name, cd, c, loc)
    look_at(o, target)
    if dof:
        cd.dof.use_dof = True
        cd.dof.focus_distance = dof
        cd.dof.aperture_fstop = fstop
        cd.dof.aperture_blades = 7
    return o


def camera_in(name, c, parent, pos, target, lens=28, dof=None, fstop=2.8):
    """Камера, привязанная к объекту (машине): позиция и цель — в его координатах."""
    cam = camera(name, c, (0, 0, 0), (0, 0, -1), lens=lens, dof=dof, fstop=fstop)
    cam.parent = parent
    cam.matrix_parent_inverse.identity()
    cam.location = pos
    cam.rotation_euler = (Vector(target) - Vector(pos)).to_track_quat("-Z", "Y").to_euler()
    return cam

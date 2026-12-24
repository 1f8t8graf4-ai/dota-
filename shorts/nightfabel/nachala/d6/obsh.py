"""Общее для реалистичных сцен: Blender 4.5, Cycles. Сетки из numpy, материалы, свет, камера по функции времени."""
import math, os, sys
import bpy
import numpy as np
from mathutils import Matrix, Vector

S = os.environ.get("S", os.path.join(os.path.dirname(os.path.abspath(__file__)), "vhod"))  # фактуры, люди, рисунки: в git их нет
TEX, PH = os.environ.get("TEX", S + "/v28/tex"), os.environ.get("PHT", S + "/ph/tex")
FPS = 30
sc = None


def cl(x, a=0.0, b=1.0):
    return a if x < a else b if x > b else x


def io_(t, a, b):
    k = cl((t - a) / (b - a))
    return k * k * (3 - 2 * k)


def out_(t, a, b, p=3):
    return 1 - (1 - cl((t - a) / (b - a))) ** p


def mix(a, b, k):
    return np.asarray(a, "f8") * (1 - k) + np.asarray(b, "f8") * k


def key(t, ks):
    """Гладкая кривая по точкам (время, вектор) — монотонный Эрмит."""
    T = [k[0] for k in ks]
    P = np.array([np.atleast_1d(np.asarray(k[1], "f8")) for k in ks])
    if t <= T[0]:
        return P[0]
    if t >= T[-1]:
        return P[-1]
    d = np.diff(P, axis=0) / np.diff(T)[:, None]
    m = np.zeros_like(P)
    for i in range(1, len(T) - 1):
        s = d[i - 1] * d[i] > 0
        m[i] = np.where(s, 2 * d[i - 1] * d[i] / np.where(s, d[i - 1] + d[i], 1), 0)
    i = int(np.searchsorted(T, t) - 1)
    h = T[i + 1] - T[i]
    u = (t - T[i]) / h
    return (2 * u**3 - 3 * u**2 + 1) * P[i] + (u**3 - 2 * u**2 + u) * h * m[i] + (3 * u**2 - 2 * u**3) * P[i + 1] + (u**3 - u**2) * h * m[i + 1]


def lin(h):
    """Цвет из макета (sRGB, hex) в линейный."""
    v = np.array([int(h[i : i + 2], 16) for i in (0, 2, 4)]) / 255
    v = np.where(v <= 0.04045, v / 12.92, ((v + 0.055) / 1.055) ** 2.4)
    return (*map(float, v), 1.0)


# ------------------------------------------------------------ сцена
def start(w=1080, h=1920, pct=50, spp=48, look="AgX - Medium High Contrast", exposure=0.0, world=("05070d", 1.0)):
    global sc
    bpy.ops.wm.read_factory_settings(use_empty=True)
    sc = bpy.context.scene
    r, c = sc.render, sc.cycles
    r.engine = "CYCLES"
    r.resolution_x, r.resolution_y, r.resolution_percentage = w, h, pct
    r.fps = FPS
    r.use_persistent_data = True
    r.threads_mode = "FIXED"
    r.threads = int(os.environ.get("NT", "4"))
    c.device = "CPU"
    c.samples = spp
    c.use_adaptive_sampling = True
    c.adaptive_threshold = 0.04
    c.adaptive_min_samples = min(16, spp)
    c.use_denoising = True
    c.denoiser = "OPENIMAGEDENOISE"
    c.denoising_input_passes = "RGB_ALBEDO_NORMAL"
    c.denoising_prefilter = "FAST"
    c.max_bounces, c.diffuse_bounces, c.glossy_bounces, c.transmission_bounces, c.transparent_max_bounces = 6, 2, 3, 6, 12
    c.caustics_reflective = c.caustics_refractive = False
    c.sample_clamp_indirect, c.sample_clamp_direct = 3.0, 0.0
    c.blur_glossy = 0.6
    sc.view_settings.view_transform = "AgX"
    sc.view_settings.look = look
    sc.view_settings.exposure = exposure
    r.image_settings.file_format = "PNG"
    r.image_settings.color_mode = "RGB"
    r.image_settings.compression = 15
    W = bpy.data.worlds.new("w")
    sc.world = W
    W.use_nodes = True
    W.node_tree.nodes["Background"].inputs[0].default_value = lin(world[0])
    W.node_tree.nodes["Background"].inputs[1].default_value = world[1]
    return sc


# ------------------------------------------------------------ сетки
def mesh(name, V, F, uv=None, mat=None, smooth=True, M=None, col=None, luv=None):
    """V (n,3), F (m,3|4) или список таких, uv (n,2) по точкам, luv (Σ углов,2) по углам."""
    Fs = [np.asarray(f, "i4") for f in (F if isinstance(F, (list, tuple)) else [F]) if len(f)]
    me = bpy.data.meshes.new(name)
    V = np.asarray(V, "f4").reshape(-1, 3)
    me.vertices.add(len(V))
    me.vertices.foreach_set("co", V.ravel())
    idx = np.concatenate([f.ravel() for f in Fs])
    st = np.concatenate([[0], np.cumsum(np.concatenate([np.full(len(f), f.shape[1]) for f in Fs]))[:-1]]).astype("i4")
    me.loops.add(len(idx))
    me.loops.foreach_set("vertex_index", idx)
    me.polygons.add(len(st))
    me.polygons.foreach_set("loop_start", st)
    if uv is not None or luv is not None:
        u = me.uv_layers.new(name="UVMap")
        u.data.foreach_set("uv", (np.asarray(uv, "f4")[idx] if luv is None else np.asarray(luv, "f4")).ravel())
    me.update(calc_edges=True)
    if col is not None:
        a = me.color_attributes.new("Col", "FLOAT_COLOR", "POINT")
        c4 = np.ones((len(V), 4), "f4")
        c4[:, : np.atleast_2d(col).shape[1] if np.ndim(col) > 1 else 1] = np.asarray(col, "f4").reshape(len(V), -1)
        if np.ndim(col) == 1:
            c4[:, 1] = c4[:, 2] = c4[:, 0]
        a.data.foreach_set("color", c4.ravel())
    if smooth:
        me.shade_smooth()
    ob = bpy.data.objects.new(name, me)
    sc.collection.objects.link(ob)
    for m in mat if isinstance(mat, (list, tuple)) else [mat]:
        if m:
            me.materials.append(m)
    if M is not None:
        ob.matrix_world = Matrix(np.asarray(M).tolist())
    return ob


def grid_f(n, m, cu=False, cv=False, o=0):
    """Грани сетки n×m; cu, cv — замкнуть по первой, второй оси."""
    i, j = np.meshgrid(np.arange(n if cu else n - 1), np.arange(m if cv else m - 1), indexing="ij")
    i, j = i.ravel(), j.ravel()
    i1, j1 = (i + 1) % n, (j + 1) % m
    return np.stack([i * m + j, i1 * m + j, i1 * m + j1, i * m + j1], 1) + o


def frames(P, up=(0, 0, 1), closed=False):
    """Касательная, нормаль, бинормаль вдоль ломаной без закрутки."""
    P = np.asarray(P, "f8")
    d = np.gradient(P, axis=0)
    if closed:
        d = np.roll(P, -1, 0) - np.roll(P, 1, 0)
    T = d / np.linalg.norm(d, axis=1, keepdims=True)
    N = np.zeros_like(T)
    n = np.asarray(up, "f8") - T[0] * np.dot(up, T[0])
    if np.linalg.norm(n) < 1e-6:
        n = np.cross(T[0], [1, 0, 0])
    N[0] = n / np.linalg.norm(n)
    for i in range(1, len(T)):
        n = N[i - 1] - T[i] * np.dot(N[i - 1], T[i])
        N[i] = n / np.linalg.norm(n)
    return T, N, np.cross(T, N)


def tube(P, r, k=12, up=(0, 0, 1), closed=False, sq=1.0, caps=True, uvk=(1.0, 1.0)):
    """Трубка вдоль ломаной: r — число или по точкам, sq — сплющить по бинормали. → V, F, uv"""
    P = np.asarray(P, "f8")
    T, N, B = frames(P, up, closed)
    r = np.broadcast_to(np.asarray(r, "f8"), (len(P),))
    a = np.arange(k + 1) * 2 * np.pi / k
    V = P[:, None] + r[:, None, None] * (np.cos(a)[None, :, None] * N[:, None] + sq * np.sin(a)[None, :, None] * B[:, None])
    L = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))])
    uv = np.stack(np.broadcast_arrays(L[:, None] * uvk[0], (a / (2 * np.pi))[None] * uvk[1]), -1).reshape(-1, 2)
    F = [grid_f(len(P), k + 1, cu=closed)]
    V = V.reshape(-1, 3)
    if caps and not closed:
        for i, s in ((0, -1), (len(P) - 1, 1)):
            q = len(V)
            V = np.vstack([V, P[i] + T[i] * s * r[i] * 0.35])
            uv = np.vstack([uv, uv[i * (k + 1)]])
            j = np.arange(k)
            t = np.stack([i * (k + 1) + j, i * (k + 1) + j + 1, np.full(k, q)], 1)
            F.append(t if s > 0 else t[:, ::-1])
    return V, F, uv


def join(parts):
    """[(V, F|[F…], uv)] → одна сетка."""
    V, uv, Q, T, o = [], [], [], [], 0
    for v, f, u in parts:
        v = np.asarray(v).reshape(-1, 3)
        V.append(v)
        uv.append(np.zeros((len(v), 2)) if u is None else u)
        for g in f if isinstance(f, (list, tuple)) else [f]:
            (Q if np.shape(g)[1] == 4 else T).append(np.asarray(g) + o)
        o += len(v)
    F = [np.vstack(x) for x in (Q, T) if x]
    return np.vstack(V), F, np.vstack(uv)


def xf(part, M):
    v, f, u = part
    M = np.asarray(M)
    return np.asarray(v) @ M[:3, :3].T + M[:3, 3], f, u


def many(part, Ms):
    """Одна деталь в сотнях мест — одной сеткой."""
    v, f, u = part
    v, Ms = np.asarray(v, "f8"), np.asarray(Ms, "f8")
    n, k = len(Ms), len(v)
    V = np.einsum("nij,kj->nki", Ms[:, :3, :3], v) + Ms[:, None, :3, 3]
    fs = f if isinstance(f, (list, tuple)) else [f]
    F = [(np.asarray(g)[None] + (np.arange(n) * k)[:, None, None]).reshape(-1, np.shape(g)[1]) for g in fs]
    uu = np.zeros((k, 2)) if u is None else np.asarray(u)
    return V.reshape(-1, 3), F, np.tile(uu, (n, 1))


def box(d, r=0.0, k=3, uvs=1.0):
    """Коробка с мягкими рёбрами (скруглённый куб), размеры d."""
    n = 2 * k + 2
    a = np.linspace(-1, 1, n)
    h = np.asarray(d, "f8") / 2
    parts = []
    for ax in range(3):
        for s in (-1, 1):
            u, v = [i for i in range(3) if i != ax]
            U, W_ = np.meshgrid(np.concatenate([np.linspace(-h[u], -h[u] + r, k + 1), np.linspace(h[u] - r, h[u], k + 1)]) if r else np.linspace(-h[u], h[u], n), np.concatenate([np.linspace(-h[v], -h[v] + r, k + 1), np.linspace(h[v] - r, h[v], k + 1)]) if r else np.linspace(-h[v], h[v], n), indexing="ij")
            P = np.zeros((n, n, 3))
            P[..., u], P[..., v], P[..., ax] = U, W_, s * h[ax]
            if r:
                c = np.clip(P, -(h - r), h - r)
                q = P - c
                L = np.linalg.norm(q, axis=-1, keepdims=True)
                P = c + q / np.maximum(L, 1e-9) * r
            uv = np.stack([U, W_], -1).reshape(-1, 2) * uvs
            f = grid_f(n, n)
            if (s > 0) != (ax == 1):
                f = f
            else:
                f = f[:, ::-1]
            parts.append((P.reshape(-1, 3), f, uv))
    return join(parts)


def lathe(prof, k=48, uvs=1.0):
    """Тело вращения вокруг z: prof [(r, z)…]."""
    p = np.asarray(prof, "f8")
    a = np.arange(k + 1) * 2 * np.pi / k
    V = np.stack([p[:, None, 0] * np.cos(a), p[:, None, 0] * np.sin(a), np.broadcast_to(p[:, None, 1], (len(p), k + 1))], -1)
    L = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(p, axis=0), axis=1))])
    uv = np.stack(np.broadcast_arrays((a / (2 * np.pi))[None], L[:, None] * uvs), -1).reshape(-1, 2)
    return V.reshape(-1, 3), grid_f(len(p), k + 1)[:, ::-1], uv


def T_(*p):
    M = np.eye(4)
    M[:3, 3] = p
    return M


def R_(ax, deg):
    a = math.radians(deg)
    c, s = math.cos(a), math.sin(a)
    M = np.eye(4)
    i, j = {"x": (1, 2), "y": (2, 0), "z": (0, 1)}[ax]
    M[i, i] = M[j, j] = c
    M[i, j], M[j, i] = -s, s
    return M


def S_(x, y=None, z=None):
    return np.diag([x, x if y is None else y, x if z is None else z, 1.0])


def basis(x, y, z, p):
    M = np.eye(4)
    M[:3, 0], M[:3, 1], M[:3, 2], M[:3, 3] = x, y, z, p
    return M


def along(P, step, up=None, closed=False, off=0.0):
    """Точки через step вдоль ломаной: → положения, касательные, дробные номера."""
    P = np.asarray(P, "f8")
    if closed:
        P = np.vstack([P, P[:1]])
    L = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))])
    q = np.arange(off, L[-1], step)
    i = np.interp(q, L, np.arange(len(P)))
    X = np.stack([np.interp(q, L, P[:, a]) for a in range(3)], 1)
    e = min(step, L[-1] / 50) * 0.5
    D = np.stack([np.interp(q + e, L, P[:, a]) - np.interp(q - e, L, P[:, a]) for a in range(3)], 1)
    return X, D / np.maximum(np.linalg.norm(D, axis=1, keepdims=True), 1e-9), i


def stitch(P, N, step=0.0046, ln=0.0034, r=0.00042, lift=0.0002, tilt=0.0, closed=False):
    """Строчка: стежки вдоль линии P, N — нормали поверхности в тех же точках."""
    X, D, i = along(P, step, closed=closed)
    N = np.asarray(N, "f8")
    NN = np.vstack([N, N[:1]]) if closed else N
    n = np.stack([np.interp(i, np.arange(len(NN)), NN[:, a]) for a in range(3)], 1)
    n -= D * np.sum(n * D, 1, keepdims=True)
    n /= np.linalg.norm(n, axis=1, keepdims=True)
    b = np.cross(n, D)
    if tilt:
        D = D * math.cos(tilt) + b * math.sin(tilt)
        b = np.cross(n, D)
    u = np.linspace(-1, 1, 7)
    c = tube(np.stack([u * ln / 2, 0 * u, r * 1.3 * (1 - u**4)], 1), r * np.sqrt(np.clip(1 - (u * 0.92) ** 6, 0.05, 1)), 6)
    Ms = np.zeros((len(X), 4, 4))
    Ms[:, :3, 0], Ms[:, :3, 1], Ms[:, :3, 2], Ms[:, :3, 3], Ms[:, 3, 3] = D, b, n, X + n * lift, 1
    return many(c, Ms)


# ------------------------------------------------------------ шум
def noise2(x, y, seed=0):
    """Плавный шум по решётке, −1…1."""
    q = np.random.default_rng(seed).uniform(-1, 1, (256, 256))
    xi, yi = np.floor(x).astype(int), np.floor(y).astype(int)
    fx, fy = x - xi, y - yi
    fx, fy = fx * fx * fx * (fx * (fx * 6 - 15) + 10), fy * fy * fy * (fy * (fy * 6 - 15) + 10)
    g = lambda a, b: q[(xi + a) & 255, (yi + b) & 255]
    return (g(0, 0) * (1 - fx) + g(1, 0) * fx) * (1 - fy) + (g(0, 1) * (1 - fx) + g(1, 1) * fx) * fy


def fbm(x, y, seed=0, n=4, g=0.5):
    return sum(g**i * noise2(x * 2**i + 17 * i, y * 2**i + 31 * i, seed + i) for i in range(n))


# ------------------------------------------------------------ материалы
class Mat:
    def __init__(s, name, **k):
        s.m = bpy.data.materials.new(name)
        s.m.use_nodes = True
        s.t = s.m.node_tree
        s.n = s.t.nodes
        s.b = s.n["Principled BSDF"]
        s.set(**k)

    def set(s, col=None, rough=None, metal=None, coat=None, coatr=None, spec=None, emit=None, es=None, trans=None, ior=None, sheen=None, sss=None, sssr=None, alpha=None, aniso=None, bump=None):
        q = {"Base Color": col and lin(col) if isinstance(col, str) else col, "Roughness": rough, "Metallic": metal, "Coat Weight": coat, "Coat Roughness": coatr, "Specular IOR Level": spec, "Emission Color": lin(emit) if isinstance(emit, str) else emit, "Emission Strength": es, "Transmission Weight": trans, "IOR": ior, "Sheen Weight": sheen, "Subsurface Weight": sss, "Subsurface Radius": sssr, "Alpha": alpha, "Anisotropic": aniso}
        for k, v in q.items():
            if v is not None:
                s.b.inputs[k].default_value = v
        return s

    def add(s, kind, loc=None, **k):
        q = s.n.new("ShaderNode" + kind)
        for a, v in k.items():
            setattr(q, a, v)
        return q

    def ln(s, a, b):
        s.t.links.new(a, b)

    def uv(s, sx=1.0, sy=None, rot=0.0, src="UV", loc=(0, 0, 0)):
        c, m = s.add("TexCoord"), s.add("Mapping")
        m.inputs["Scale"].default_value = (sx, sx if sy is None else sy, sx)
        m.inputs["Rotation"].default_value = (0, 0, rot)
        m.inputs["Location"].default_value = loc
        s.ln(c.outputs[src], m.inputs[0])
        return m.outputs[0]

    def img(s, path, vec=None, data=False, box_=False, ext="REPEAT", interp="Linear"):
        i = s.add("TexImage")
        i.image = bpy.data.images.load(path, check_existing=True)
        i.image.colorspace_settings.name = "Non-Color" if data else "sRGB"
        i.extension = ext
        i.interpolation = interp
        if box_:
            i.projection, i.projection_blend = "BOX", 0.3
        if vec is not None:
            s.ln(vec, i.inputs[0])
        return i.outputs[0]

    def math(s, op, a, b=None, c=None):
        q = s.add("Math")
        q.operation = op
        for i, v in enumerate((a, b, c)):
            if v is None:
                continue
            if hasattr(v, "links"):
                s.ln(v, q.inputs[i])
            else:
                q.inputs[i].default_value = v
        return q.outputs[0]

    def remap(s, v, a, b, c=0.0, d=1.0):
        q = s.add("MapRange")
        s.ln(v, q.inputs[0])
        for i, x in enumerate((a, b, c, d)):
            q.inputs[i + 1].default_value = x
        return q.outputs[0]

    def mixc(s, k, a, b, mode="MIX"):
        q = s.add("Mix")
        q.data_type = "RGBA"
        q.blend_type = mode
        for i, v in ((0, k), (6, a), (7, b)):
            if hasattr(v, "links"):
                s.ln(v, q.inputs[i])
            else:
                q.inputs[i].default_value = v if i == 0 else lin(v) if isinstance(v, str) else v
        return q.outputs[2]

    def noise(s, scale, vec=None, detail=4.0, rough=0.5, dist=0.0):
        q = s.add("TexNoise")
        q.inputs["Scale"].default_value = scale
        q.inputs["Detail"].default_value = detail
        q.inputs["Roughness"].default_value = rough
        q.inputs["Distortion"].default_value = dist
        if vec is not None:
            s.ln(vec, q.inputs["Vector"])
        return q.outputs[0]

    def attr(s, name="Col"):
        q = s.add("Attribute")
        q.attribute_name = name
        return q.outputs["Color"]

    def normal(s, path, vec, k=1.0, bump=None, bk=0.2, bd=0.001):
        q = s.add("NormalMap")
        q.inputs["Strength"].default_value = k
        s.ln(s.img(path, vec, True), q.inputs["Color"])
        o = q.outputs[0]
        if bump is not None:
            o = s.bump(bump, bk, bd, o)
        s.ln(o, s.b.inputs["Normal"])
        return o

    def bump(s, h, k=0.2, d=0.001, n=None, link=False):
        q = s.add("Bump")
        q.inputs["Strength"].default_value = k
        q.inputs["Distance"].default_value = d
        s.ln(h, q.inputs["Height"])
        if n is not None:
            s.ln(n, q.inputs["Normal"])
        if link:
            s.ln(q.outputs[0], s.b.inputs["Normal"])
        return q.outputs[0]

    def to(s, v, inp):
        s.ln(v, s.b.inputs[inp])
        return s


def leather(name, col, col2=None, tex="leather_red_02", scale=3.6, rough=(0.30, 0.52), nk=0.75, coat=0.2, coatr=0.22, spec=0.5, wear=None):
    """Кожа: зерно и блеск сняты с натуры (Poly Haven, CC0), цвет свой. Атрибут Col.r — потёртость и пыль в швах (1 — чисто)."""
    M = Mat(name, coat=coat, coatr=coatr, spec=spec)
    v = M.uv(scale)
    g = M.img(f"{PH}/{tex}_rough_2k.jpg", v, True)
    n = M.noise(5.0, M.uv(1.0), 5, 0.6)
    a = M.mixc(M.remap(n, 0.35, 0.68), col, col2 or col)
    a = M.mixc(1.0, a, M.mixc(M.remap(g, 0.25, 0.75), "ffffff", "b9b4b0"), "MULTIPLY")
    k = M.attr()
    a = M.mixc(M.remap(k, 0.0, 1.0), "120806", a)
    if wear:
        a = M.mixc(M.remap(k, 1.0, 2.0), a, wear)
    M.to(a, "Base Color")
    M.to(M.remap(g, 0.2, 0.8, *rough), "Roughness")
    M.normal(f"{PH}/{tex}_nor_gl_2k.jpg", v, nk, M.noise(38.0, M.uv(1.0), 6, 0.62, 0.6), 0.22, 0.0025)
    return M.m


def metal(name, col, rough=0.25, scratch=0.10):
    M = Mat(name, col=col, metal=1.0, rough=rough)
    n = M.noise(90.0, M.uv(1.0, src="Object"), 5, 0.6)
    M.to(M.remap(n, 0.3, 0.75, rough - scratch * 0.6, rough + scratch), "Roughness")
    M.bump(n, 0.05, 0.0006, link=True)
    return M.m


def plain(name, col, rough=0.5, **k):
    return Mat(name, col=col, rough=rough, **k).m


def glow(name, col, k, tex=None, vec=None, cam_only=False):
    """Светится сама. cam_only — видна камере и в отражениях, но комнату не освещает."""
    M = Mat(name)
    e = M.add("Emission")
    e.inputs[1].default_value = k
    if tex:
        M.ln(M.img(tex, vec if vec is not None else M.uv(1.0)), e.inputs[0])
    else:
        e.inputs[0].default_value = lin(col)
    M.ln(e.outputs[0], M.n["Material Output"].inputs[0])
    if cam_only:
        M.m.cycles.emission_sampling = "NONE"
    M.em = e
    return M


# ------------------------------------------------------------ свет и камера
def area(name, p, at, size, power, col, spread=180, shape="RECTANGLE"):
    d = bpy.data.lights.new(name, "AREA")
    d.shape = shape
    d.size = size[0] if np.ndim(size) else size
    if np.ndim(size):
        d.size_y = size[1]
    d.energy, d.color = power, lin(col)[:3]
    d.spread = math.radians(spread)
    o = bpy.data.objects.new(name, d)
    sc.collection.objects.link(o)
    aim(o, p, at)
    return o


def spot(name, p, at, deg, power, col, blend=0.4, r=0.02):
    d = bpy.data.lights.new(name, "SPOT")
    d.energy, d.color, d.spot_size, d.spot_blend, d.shadow_soft_size = power, lin(col)[:3], math.radians(deg), blend, r
    o = bpy.data.objects.new(name, d)
    sc.collection.objects.link(o)
    aim(o, p, at)
    return o


def point(name, p, power, col, r=0.03):
    d = bpy.data.lights.new(name, "POINT")
    d.energy, d.color, d.shadow_soft_size = power, lin(col)[:3], r
    o = bpy.data.objects.new(name, d)
    sc.collection.objects.link(o)
    o.location = p
    return o


def aim_m(p, at, roll=0.0):
    p, at = np.asarray(p, "f8"), np.asarray(at, "f8")
    z = p - at
    z /= np.linalg.norm(z)
    x = np.cross([0, 0, 1.0], z)
    if np.linalg.norm(x) < 1e-6:
        x = np.array([1.0, 0, 0])
    x /= np.linalg.norm(x)
    y = np.cross(z, x)
    a = math.radians(roll)
    x, y = x * math.cos(a) + y * math.sin(a), y * math.cos(a) - x * math.sin(a)
    return basis(x, y, z, p)


def aim(o, p, at, roll=0.0):
    o.matrix_world = Matrix(aim_m(p, at, roll).tolist())


def camera(fov=30, near=0.01, far=2000.0, blades=0, ratio=1.0):
    d = bpy.data.cameras.new("cam")
    d.sensor_fit = "HORIZONTAL"
    d.sensor_width = 36
    d.angle = math.radians(fov)
    d.clip_start, d.clip_end = near, far
    d.dof.use_dof = True
    d.dof.aperture_blades = blades
    d.dof.aperture_ratio = ratio
    o = bpy.data.objects.new("cam", d)
    sc.collection.objects.link(o)
    sc.camera = o
    return o


def shake(t, seed, amp, freq=1.0):
    """Живая рука: сумма медленных синусов."""
    q = np.random.default_rng(seed).uniform(0, 6.28, (3, 3))
    f = np.array([0.9, 1.7, 3.1]) * freq
    return amp * np.array([sum(math.sin(2 * math.pi * f[j] * t + q[i, j]) / (j + 1) for j in range(3)) for i in range(3)])


def shot(cam, f, t0, t1, blur=0.5, others=()):
    """Ключи на каждый кадр: f(t) → (камера, цель, угол по ширине, фокус, диафрагма, крен). others — [(объект, g(t) → матрица или словарь)]."""
    a, b = int(round(t0 * FPS)), int(round(t1 * FPS))
    sc.frame_start, sc.frame_end = a, b - 1
    sc.render.use_motion_blur = blur > 0
    sc.render.motion_blur_shutter = blur
    prev = None
    for i in range(a - 1, b + 1):
        E, at, fov, foc, fst, roll = f(i / FPS)
        cam.matrix_world = Matrix(aim_m(E, at, roll).tolist())
        cam.rotation_mode = "QUATERNION"
        q = cam.matrix_world.to_quaternion()
        if prev is not None and prev.dot(q) < 0:
            q.negate()
        prev = q
        cam.location, cam.rotation_quaternion = E, q
        cam.data.angle = math.radians(fov)
        cam.data.dof.focus_distance, cam.data.dof.aperture_fstop = foc, fst
        for o, p in ((cam, "location"), (cam, "rotation_quaternion"), (cam.data, "lens"), (cam.data.dof, "focus_distance"), (cam.data.dof, "aperture_fstop")):
            o.keyframe_insert(p, frame=i)
        for ob, g in others:
            r = g(i / FPS)
            if isinstance(r, dict):
                for p, v in r.items():
                    if p.startswith("node:"):  # значение входа узла
                        ob.default_value = v
                        ob.keyframe_insert("default_value", frame=i)
                    else:
                        setattr(ob, p, v)
                        ob.keyframe_insert(p, frame=i)
            else:
                ob.rotation_mode = "QUATERNION"
                m = Matrix(np.asarray(r).tolist())
                l, q, s = m.decompose()
                ob.location, ob.rotation_quaternion, ob.scale = l, q, s
                for p in ("location", "rotation_quaternion", "scale"):
                    ob.keyframe_insert(p, frame=i)
    for act in bpy.data.actions:
        for fc in all_fcurves(act):
            for k in fc.keyframe_points:
                k.interpolation = "LINEAR"


def all_fcurves(act):
    try:
        return list(act.fcurves)
    except AttributeError:
        return [f for l in act.layers for s in l.strips for b in s.channelbags for f in b.fcurves]


def args():
    a = sys.argv[sys.argv.index("--") + 1 :] if "--" in sys.argv else []
    return a


def run(a):
    """кадр t файл | видео папка [шаг, остаток] — картинки по номерам кадров."""
    import time

    if a[0] == "кадр":
        sc.frame_set(int(round(float(a[1]) * FPS)))
        sc.render.filepath = a[2]
        s = time.time()
        bpy.ops.render.render(write_still=True)
        print("ГОТОВО %s %.1f с" % (a[2], time.time() - s), flush=True)
    if a[0] == "лист":
        for i, t in enumerate(a[1].split(",")):
            sc.frame_set(int(round(float(t) * FPS)))
            sc.render.filepath = "%s_%02d.png" % (a[2], i)
            s = time.time()
            bpy.ops.render.render(write_still=True)
            print("ГОТОВО %s %.1f с" % (t, time.time() - s), flush=True)
    if a[0] == "видео":
        n, r = (int(a[2]), int(a[3])) if len(a) > 3 else (1, 0)
        for f in range(sc.frame_start, sc.frame_end + 1):
            if f % n != r:
                continue
            p = os.path.join(a[1], "%05d.png" % f)
            if os.path.exists(p) and os.path.getsize(p) > 1000:
                continue
            sc.frame_set(f)
            sc.render.filepath = p
            s = time.time()
            bpy.ops.render.render(write_still=True)
            print("ГОТОВО %d %.1f с" % (f, time.time() - s), flush=True)

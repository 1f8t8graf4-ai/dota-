"""Рука: кожа на скелете, ногти, манжета, рукав, часы и кольцо.

Форма кисти — свободная заготовка Blender Studio Human Base Meshes (CC0).
Скелет, веса, позы, ногти и одежда сделаны здесь.
"""
import json
from look import *

D = json.load(open(POD + "/poses.json"))
R = np.load(POD + "/rig.npz")
FING = ["thumb", "index", "middle", "ring", "little"]
JO = {k: np.array(D["joints"][k]) for k in FING}
NAIL = {k: np.array(D["nails"][k]["n"]) for k in FING}
NAILC = {k: np.array(D["nails"][k]["c"]) for k in FING}
_src = {}


def _bones(ob):
    bpy.context.view_layer.objects.active = ob
    ob.select_set(True)
    bpy.ops.object.mode_set(mode="EDIT")
    e = ob.data.edit_bones
    h = e.new("hand")
    h.head, h.tail = (0, 0, 0), tuple(JO["middle"][0] * 0.9)
    a = e.new("arm")
    a.head, a.tail = (0, 0, 0), (0, -0.09, 0.003)
    a.parent = h
    for k in FING:
        p = h
        for i in range(3):
            b = e.new(f"{k}{i}")
            b.head, b.tail = tuple(JO[k][i]), tuple(JO[k][i + 1])
            b.parent = p
            p = b
    bpy.ops.object.mode_set(mode="OBJECT")
    ob.select_set(False)


def source():
    """Одна кисть с весами, остальные — копии."""
    if _src.get("ok") and _src["mesh"].name in bpy.data.objects:
        return _src
    v = R["v"]
    F = np.split(R["I"], np.cumsum(R["L"])[:-1])
    o = mesh("skin", v, [f.tolist() for f in F])
    ar = link(bpy.data.objects.new("rig", bpy.data.armatures.new("rig")))
    _bones(ar)
    for x in bpy.context.selected_objects:
        x.select_set(False)
    o.select_set(True)
    ar.select_set(True)
    bpy.context.view_layer.objects.active = ar
    bpy.ops.object.parent_set(type="ARMATURE_AUTO")
    o.select_set(False)
    ar.select_set(False)
    # румянец на кончиках и костяшках, складки на сгибах
    fl, fo = np.zeros(len(v)), np.zeros(len(v))
    for k in FING:
        tip = JO[k][3]
        fl = np.maximum(fl, np.exp(-(np.linalg.norm(v - tip, axis=1) / 0.013) ** 2))
        for i, (rr, a) in enumerate(((0.012, 0.50), (0.010, 0.55), (0.008, 0.35))):
            c = JO[k][i] + NAIL[k] * 0.010
            fl = np.maximum(fl, a * np.exp(-(np.linalg.norm(v - c, axis=1) / rr) ** 2))
    for n, a in (("flush", fl), ("fold", fo)):
        at = o.data.attributes.new(n, "FLOAT", "POINT")
        at.data.foreach_set("value", a.astype("f4"))
    sel = [g.name for g in o.vertex_groups]
    assert len(sel) == 17, sel
    o.hide_render = ar.hide_render = True
    _src.update(ok=True, mesh=o, rig=ar)
    return _src


def _bvh(o):
    """Поверхность кисти такой, какой её увидит рендер."""
    from mathutils.bvhtree import BVHTree

    dg = bpy.context.evaluated_depsgraph_get()
    dg.update()
    e = o.evaluated_get(dg)
    m = e.to_mesh()
    t = BVHTree.FromPolygons([x.co.copy() for x in m.vertices], [tuple(p.vertices) for p in m.polygons])
    e.to_mesh_clear()
    return t


def nail_mesh(k, bv):
    """Пластина ногтя: лежит на фаланге, края уходят в кожу."""
    a, b = JO[k][2], JO[k][3]
    d = (b - a) / np.linalg.norm(b - a)
    n = NAIL[k] - d * (NAIL[k] @ d)
    n /= np.linalg.norm(n)
    sd = np.cross(d, n)
    W, L = {"thumb": (0.0068, 0.0076), "little": (0.0045, 0.0056)}.get(k, (0.0054, 0.0065))
    c = NAILC[k] + d * ((b - NAILC[k]) @ d - L * 1.14)
    nr, na = 8, 40
    vs, fs, top = [], [], [0]

    def put(x, y, h):
        # к кончику шире, к лунке круглее
        p = c + d * y * L + sd * x * W * (1 + 0.05 * y)
        q = bv.ray_cast(Vector(p + n * 0.02), Vector(-n), 0.04)[0]
        q = np.array(q) if q is not None else p
        z = (q - c) @ n
        if vs:  # у края пальца пластина не падает вниз
            z = max(z, top[0] - 0.0030)
        else:
            top[0] = z
        q = p + n * (z - (p - c) @ n)
        vs.append(q + n * h)

    put(0, 0, 0.00042)
    for j in range(1, nr + 1):
        r = j / nr
        h = 0.00042 - 0.00085 * max(0, (r - 0.80) / 0.20) ** 2
        for i in range(na):
            t = 2 * pi * i / na
            e = 2 / (3.0 if sin(t) > 0 else 2.4)
            x, y = cos(t), sin(t)
            put(r * abs(x) ** e * (1 if x > 0 else -1), r * abs(y) ** e * (1 if y > 0 else -1), h)
    for i in range(na):
        fs.append((0, 1 + i, 1 + (i + 1) % na))
    for j in range(nr - 1):
        for i in range(na):
            k2 = (i + 1) % na
            fs.append((1 + j * na + i, 1 + (j + 1) * na + i, 1 + (j + 1) * na + k2, 1 + j * na + k2))
    return vs, fs


class Hand:
    def __init__(self, name, side="R", tone="e9a47e", flush="d9694f", age=0.0, nails="efb79c", suit="21407a", stripe=None, cuff="f4f1ea", watch=False, link_="", ring=False, bracelet=False, bare=0.0, cufflen=0.016, fem=False):
        S = source()
        self.side = side
        self.name = name
        rig = S["rig"].copy()
        link(rig)
        rig.name = name
        rig.hide_render = False
        self.rig = rig
        sk = S["mesh"].copy()
        sk.data = S["mesh"].data.copy()
        link(sk)
        sk.hide_render = False
        sk.data.materials.clear()
        sk.data.materials.append(skin(f"skin {tone} {age}", tone, flush, age))
        self.skin = sk
        self._bind(sk, own=True)
        self.parts = [sk]
        nm = mat(f"nail {nails}", nails, rough=0.22, sss=0.12, coat=0.35, scale=0.003)
        bv = _bvh(sk)
        for k in FING:
            v, f = nail_mesh(k, bv)
            o = mesh(f"{name} nail {k}", v, f, nm, sm=80)
            self._stick(o)
        self.dress(suit, stripe, cuff, watch, link_, ring, bracelet, bare, cufflen)
        if side == "L":
            pass  # зеркало задаётся матрицей
        for b in rig.pose.bones:
            b.rotation_mode = "QUATERNION"
        self.flip = Matrix.Diagonal((-1, 1, 1, 1)) if side == "L" else Matrix.Identity(4)
        self.rest = {b.name: b.bone.matrix_local.to_3x3() for b in rig.pose.bones}
        self.last = {}

    def _bind(self, o, own=False):
        o.parent = self.rig
        o.matrix_parent_inverse = Matrix()
        for m in list(o.modifiers):
            o.modifiers.remove(m)
        a = o.modifiers.new("arm", "ARMATURE")
        a.object = self.rig
        a.use_deform_preserve_volume = True
        if own:
            c = o.modifiers.new("cs", "CORRECTIVE_SMOOTH")
            c.factor, c.iterations, c.smooth_type = 0.5, 7, "LENGTH_WEIGHTED"
            z = o.modifiers.new("sub", "SUBSURF")
            z.levels = z.render_levels = 2
            o.data.polygons.foreach_set("use_smooth", [True] * len(o.data.polygons))

    def _stick(self, o):
        """Ноготь держится за поверхность кожи, а не за кость: не тонет при сгибе."""
        o.parent = self.rig
        m = o.modifiers.new("sd", "SURFACE_DEFORM")
        m.target = self.skin
        with bpy.context.temp_override(object=o, active_object=o, selected_objects=[o]):
            bpy.ops.object.surfacedeform_bind(modifier="sd")
        assert m.is_bound, "ноготь не сел на кожу"
        self.parts.append(o)

    def _weigh(self, o, bone):
        g = o.vertex_groups.new(name=bone)
        g.add(range(len(o.data.vertices)), 1.0, "REPLACE")
        self._bind(o)
        self.parts.append(o)

    def tube(self, name, m, prof, n=72, wr=0.0, seed=1, oval=1.0, cap=False, uvs=(1, 1), thick=0.0014):
        """Рукав: prof = [(вдоль руки, полуширина, полувысота, центр z)], складки wr."""
        rng = random.Random(seed)
        ph = [rng.uniform(0, 6.28) for _ in range(8)]
        vs, fs, uv = [], [], []
        for j, (y, a, b, cz) in enumerate(prof):
            for i in range(n):
                t = 2 * pi * i / n
                w = 0
                if wr:
                    k = wr * min(1, abs(j) / 3.0) * (0.55 + 0.45 * sin(y * 55 + ph[0]))
                    w = k * (sin(3 * t + y * 95 + ph[1]) * 0.6 + sin(2 * t - y * 70 + ph[2]) * 0.7 + 0.4 * sin(5 * t + y * 160 + ph[3]))
                e = 2 / 2.25
                cx, sx = cos(t), sin(t)
                x = (abs(cx) ** e) * (1 if cx > 0 else -1) * (a + w)
                z = (abs(sx) ** e) * (1 if sx > 0 else -1) * (b + w) + cz
                vs.append((x, y, z))
                uv.append((i / n * uvs[0], j / len(prof) * uvs[1]))
        for j in range(len(prof) - 1):
            for i in range(n):
                k = (i + 1) % n
                fs.append((j * n + k, j * n + i, (j + 1) * n + i, (j + 1) * n + k))
        o = mesh(f"{self.name} {name}", vs, fs, m, uv, sm=60)
        self._weigh(o, "arm")
        t = o.modifiers.new("t", "SOLIDIFY")
        t.thickness, t.offset = thick, 1
        b = o.modifiers.new("b", "BEVEL")
        b.width, b.segments, b.limit_method = thick * 0.42, 2, "ANGLE"
        return o

    def dress(self, suit, stripe, cuff, watch, link_, ring, bracelet, bare, cl):
        y0 = -0.030 - bare  # край манжеты
        # запястье заготовки: полуширина 31 мм, полувысота 20 мм
        if cuff:
            m = cloth(f"shirt {cuff}", cuff, weave=1400, sheen=0.1)
            pr = [(y0 + dy, 0.0365 + e, 0.0268 + e, 0.0045) for dy, e in ((0.0, 0.0006), (-0.002, 0.0009), (-0.010, 0.0008), (-0.022, 0.0004), (-0.040, 0.0), (-0.06, 0.0))]
            self.tube("cuff", m, pr, thick=0.0016)
        if suit:
            m = cloth(f"suit {suit} {stripe}", suit, stripe)
            y1 = y0 - cl
            pr = []
            for i in range(46):
                k = i / 45
                pr.append((y1 - 0.40 * k, 0.0425 + 0.020 * k, 0.0335 + 0.022 * k, 0.0045 + 0.006 * k))
            self.tube("sleeve", m, pr, wr=0.0016, seed=len(self.name) + 3, uvs=(10, 14), thick=0.0024)
            bm = mat(f"button {suit}", "1a1a22", rough=0.35, coat=0.3)
            for i in range(3):
                o = lathe(f"{self.name} b{i}", bm, [(0.0001, 0), (0.0058, 0), (0.0062, 0.0008), (0.0060, 0.0020), (0.0040, 0.0022), (0.0036, 0.0016), (0.0001, 0.0016)], n=24)
                t = radians(152)
                y = y1 - 0.016 - i * 0.0155
                M = Matrix.Translation((0.0452 * cos(t) * 1.02, y, 0.0045 + 0.0372 * sin(t) * 1.02)) @ Matrix.Rotation(t - pi / 2, 4, "Y").inverted()
                o.data.transform(M)
                self._weigh(o, "arm")
        if link_:
            o = lathe(f"{self.name} link", brass(), [(0.0001, 0), (0.0066, 0), (0.0072, 0.0010), (0.0072, 0.0026), (0.0058, 0.0036), (0.0001, 0.0040)], n=32)
            o.data.transform(Matrix.Translation((0.0372, y0 - 0.0085, 0.0045)) @ Matrix.Rotation(pi / 2, 4, "Y"))
            self._weigh(o, "arm")
        if watch:
            self.watch(y0)
        if ring:
            k = "ring" if ring == "ring" else "little"
            a, b = JO[k][0], JO[k][1]
            d = Vector(b - a).normalized()
            p = Vector(a * 0.36 + b * 0.64)
            bpy.ops.mesh.primitive_torus_add(major_radius=0.0101 if k == "ring" else 0.0093, minor_radius=0.0015, major_segments=48, minor_segments=14)
            o = bpy.context.object
            o.data.materials.append(brass())
            o.data.transform(Matrix.Diagonal((1, 1, 1.5, 1)))
            q = d.to_track_quat("Z", "Y").to_matrix().to_4x4()
            o.data.transform(Matrix.Translation(p) @ q)
            smooth(o, 80)
            self._weigh(o, f"{k}0")
            n = NAIL[k]
            st = box(f"{self.name} stone", mat("onyx", "141018", rough=0.12, coat=0.6), (0, 0, 0), (0.0088, 0.0074, 0.0030), 0.0008)
            bpy.context.view_layer.update()
            z = Vector(n) - d * Vector(n).dot(d)
            z.normalize()
            x = d.cross(z)
            B = Matrix((x, d, z)).transposed().to_4x4()
            st.data.transform(Matrix.Translation(p + z * 0.0112) @ B)
            self._weigh(st, f"{k}0")

    def watch(self, y0):
        steel = mat("steel", "d8dce4", rough=0.22, metal=1.0)
        y = y0 + 0.0125
        strap = leather("strap", "4a2a1c", 40)
        pr = [(y + dy, 0.0338 + e, 0.0236 + e, 0.0045) for dy, e in ((0.0095, 0), (0.0085, 0.0012), (-0.0085, 0.0012), (-0.0095, 0))]
        self.tube("strap", strap, pr, thick=0.0018)
        zc = 0.0045 + 0.0236
        for n, m, pf in (
            ("case", steel, [(0.0001, 0), (0.0186, 0), (0.0196, 0.0014), (0.0196, 0.0056), (0.0180, 0.0076), (0.0164, 0.0080), (0.0160, 0.0068)]),
            ("dial", mat("dial", "12312f", rough=0.35, coat=0.5), [(0.0001, 0.0060), (0.0161, 0.0060), (0.0161, 0.0068), (0.0001, 0.0068)]),
        ):
            o = lathe(f"{self.name} {n}", m, pf, n=56)
            o.data.transform(Matrix.Translation((0, y, zc)))
            self._weigh(o, "arm")
        w = mat("lume", "f7f2e2", rough=0.4)
        for i in range(12):
            a = i * pi / 6
            o = box(f"{self.name} m{i}", w, (0, 0, 0), (0.0009, 0.0026 if i % 3 else 0.0038, 0.0004), 0)
            o.data.transform(Matrix.Translation((0, y, zc + 0.0071)) @ Matrix.Rotation(a, 4, "Z") @ Matrix.Translation((0, 0.0128, 0)))
            self._weigh(o, "arm")
        for L, a, wd in ((0.0078, 305, 0.0015), (0.0112, 62, 0.0011)):
            o = box(f"{self.name} h{a}", w, (0, 0, 0), (wd, L, 0.0004), 0)
            o.data.transform(Matrix.Translation((0, y, zc + 0.0076)) @ Matrix.Rotation(-radians(a), 4, "Z") @ Matrix.Translation((0, L / 2 - 0.001, 0)))
            self._weigh(o, "arm")

    # ---- поза и место
    def pose(self, P, f=None, arm=(0, 0, 0)):
        """P — имя позы, либо [(имя, доля), ...]. arm — изгиб запястья, отведение, поворот, градусы."""
        P = [(P, 1.0)] if isinstance(P, str) else P
        for k in FING:
            for i in range(3):
                q = None
                acc = 0
                for n, w in P:
                    if w <= 0:
                        continue
                    b = Matrix(D["rot"][n][k][i]).to_quaternion()
                    acc += w
                    q = b if q is None else q.slerp(b, w / acc)
                self._set(f"{k}{i}", q, f)
        q = Quaternion((1, 0, 0), radians(arm[0])) @ Quaternion((0, 0, 1), radians(arm[1])) @ Quaternion((0, 1, 0), radians(arm[2]))
        self._set("arm", q, f)

    def _set(self, n, q, f):
        r = self.rest[n]
        b = (r.inverted() @ q.to_matrix() @ r).to_quaternion()
        pb = self.rig.pose.bones[n]
        if n in self.last and self.last[n].dot(b) < 0:
            b.negate()
        self.last[n] = b
        pb.rotation_quaternion = b
        if f is not None:
            pb.keyframe_insert("rotation_quaternion", frame=f)

    def put(self, M, f=None):
        """M — место кисти: для левой руки матрица зеркалится сама."""
        M = M @ self.flip
        if f is None:
            self.rig.matrix_world = M
        else:
            key(self.rig, f, M=M)

    def show(self, on, f):
        for o in self.parts:
            key(o, f, hide=not on)


def frame(o, y, z=None):
    """Матрица кисти: o — запястье, y — куда пальцы, z — куда тыл ладони (примерно)."""
    y = Vector(y).normalized()
    z = Vector(z or (0, 0, 1))
    z = (z - y * z.dot(y)).normalized()
    return Matrix((y.cross(z), y, z)).transposed().to_4x4() if o is None else Matrix.Translation(o) @ Matrix((y.cross(z), y, z)).transposed().to_4x4()

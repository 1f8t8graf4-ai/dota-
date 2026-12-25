"""Герои в объёме рядом с шефом ChatGPT: тот же свет и те же тона (shading.py, вид A), но у каждого своя настоящая анатомия.

Голова, шея и плечи — сетка MakeHuman (CC0, ../../d6/mesh) с собственными чертами; глаза, веки, брови, губы, волосы и одежда — свои.
Запускается внутри bpy (pip install bpy). Помощники геометрии берутся из ../../shef/Boss-Scripts/base.py без правок.
"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
N_ = os.path.normpath(os.path.join(HERE, "..", ".."))
BS = os.path.join(N_, "shef", "Boss-Scripts")
for p in ("d3", "d4", "d5", "d6"):
    sys.path.append(os.path.join(N_, p))
os.environ.setdefault("CHEL", os.path.join(N_, "d6", "mesh"))
style = "A"; A, B, C = True, False, False
sel = lambda x, y, z: x
_cwd = os.getcwd()
os.chdir(BS)
exec(compile(open("base.py").read(), "base.py", "exec"), globals())
os.chdir(_cwd)
import chel as MH

root = Path(_cwd)
FACE_Y = -1  # все смотрят в −y, как шеф


def color(m, h):
    m.diffuse_color = rgb(h); m.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = rgb(h)


# ------------------------------------------------------------ анатомия
class Telo:
    """Сетка человека, м: лицом в −y, подбородок и рост как у шефа (голова чуть крупнее настоящей)."""

    def __init__(s, chin=1.182, k=1.10, pose=None, **kw):
        V = MH.body(**kw)
        s.V = V
        s.go = None
        if pose:  # {кость: (ось, градусы)}: руки опущены, плечи расслаблены
            s.go = MH.Skel(V @ MH.AX.T).fk({MH.BONES[b]: MH.rot(ax, a) for b, (ax, a) in pose.items()})
        P = s.syraya(V)
        s.raw = P
        F = MH.FB[MH.BODY_Q]
        used = np.unique(F)
        face = used[(P[used, 1] < P[used, 1].min() + 0.4)]
        s.F = F
        s.k = k
        # подбородок: самая нижняя точка лица спереди
        e = [P[MH.grp(g)] for g in ("helper-l-eye", "helper-r-eye")]
        s.ec = [(q.max(0) + q.min(0)) / 2 for q in e]
        s.er = float((e[0].max(0) - e[0].min(0)).mean() / 2)
        ez = (s.ec[0][2] + s.ec[1][2]) / 2
        near = used[(abs(P[used, 0]) < 0.012) & (P[used, 2] < ez - 0.06) & (P[used, 2] > ez - 0.16)]
        yy = P[near, 1]
        fr = near[yy < yy.min() + 0.022]
        s.chin0 = P[fr, 2].min()
        s.o = np.array([0, P[used, 1].mean() * 0, s.chin0])
        s.dz = chin
        ym = (s.ec[0][1] + s.ec[1][1]) / 2
        s.T = lambda Q: (np.asarray(Q) - [0, ym, s.chin0]) * k + [0, -0.088, chin]
        s.P = s.T(P)
        s.eye = [s.T(c) for c in s.ec]
        s.r = s.er * k

    def syraya(s, V):
        P = V @ MH.AX.T
        return (P if s.go is None else MH.skin(P, MH.WI, MH.WV, *s.go)) * [-1, -1, 1]

    def sdvig(s, **mods):
        """Насколько сдвигаются точки тела от мимики {форма: сила}."""
        V = s.V.copy()
        for n, w in mods.items():
            MH.both(V, n, w)
        return s.T(s.syraya(V)) - s.P

    def mask(s, *names):
        """Где лежит черта: насколько её формы двигают точки, 0…1."""
        d = np.zeros(len(s.V))
        for n in names:
            Q = np.zeros_like(s.V); MH.both(Q, n, 1.0); d = np.maximum(d, np.linalg.norm(Q, axis=1))
        return d / max(d.max(), 1e-9)


from mathutils.bvhtree import BVHTree


class Koja:
    """Кожа: сетка с цветом по точкам, поиск точки лица по (x, z)."""

    def __init__(s, T, mat_, zmin=1.0, sub=2, keep=None, name="Кожа"):
        F = T.F
        ok = (T.P[F][:, :, 2].min(1) > zmin)
        if keep is not None:
            ok &= keep(T.P[F].mean(1))
        F = F[ok]
        u, inv = np.unique(F, return_inverse=True)
        s.u, s.F = u, inv.reshape(F.shape)
        s.P = T.P[u]
        faces = [tuple(f) if f[2] != f[3] else tuple(f[:3]) for f in s.F.tolist()]
        s.o = geo(name, s.P.tolist(), faces, mat_, smooth=True)
        md = s.o.modifiers.new("S", "SUBSURF"); md.levels = md.render_levels = sub
        dg = bpy.context.evaluated_depsgraph_get()
        s.bvh = BVHTree.FromObject(s.o, dg)
        s.col = np.tile(np.array(rgb("c58b73")[:3]), (len(u), 1))

    def y(s, x, z, off=0.0):
        h = s.bvh.ray_cast(V((x, -1.0, z)), V((0, 1, 0)))
        return (h[0].y if h[0] else -0.08) - off

    def pt(s, x, z, off=0.0):
        return (x, s.y(x, z, off), z)

    def near(s, p, off=0.0):
        q, n, *_ = s.bvh.find_nearest(V(p))
        return tuple(q + n * off)

    def paint(s):
        a = s.o.data.color_attributes.new(name="Skin tone", type="FLOAT_COLOR", domain="POINT")
        a.data.foreach_set("color", np.hstack([s.col, np.ones((len(s.col), 1))]).astype("f4").ravel())


def lin(h):
    return np.array(rgb(h)[:3])


def mixv(a, b, w):
    w = np.clip(np.asarray(w), 0, 1)[:, None]
    return a * (1 - w) + b * w


# ------------------------------------------------------------ глаз: шар с радужкой, край века, ресницы
def glaz(T, i, cols, look=(0, 0), ir=30.0, pu=13.0, k=0.985, name="Глаз", spark=True):
    c, r = T.eye[i], T.r * k
    d = V((math.sin(radians(look[0])), -math.cos(radians(look[0])) * math.cos(radians(look[1])), math.sin(radians(look[1])))).normalized()
    q = d.to_track_quat("Z", "Y")
    ang = [0, pu * 0.6, pu, pu + (ir - pu) * 0.35, pu + (ir - pu) * 0.75, ir * 0.93, ir, ir * 1.35, 60, 80, 105]
    mt = [cols["pup"], cols["pup"], cols["ir2"], cols["ir1"], cols["ir1"], cols["rim"], cols["wh"], cols["wh"], cols["wh"], cols["wh"]]
    n = 48
    vs, fs, mi = [], [], []
    for a in ang:
        for j in range(n):
            b = 2 * pi * j / n
            p = q @ V((r * sin(radians(a)) * cos(b), r * sin(radians(a)) * sin(b), r * cos(radians(a))))
            vs.append(tuple(V(c) + p))
    mats = []
    for a, m in enumerate(mt):
        if m not in mats:
            mats.append(m)
        for j in range(n):
            fs.append((a * n + j, a * n + (j + 1) % n, (a + 1) * n + (j + 1) % n, (a + 1) * n + j)); mi.append(mats.index(m))
    o = geo(name, vs, fs, None, smooth=True)
    for m in mats:
        o.data.materials.append(m)
    o.data.polygons.foreach_set("material_index", mi)
    if spark:
        for (u, w, s) in ((-0.34, 0.36, 0.19), (0.30, -0.30, 0.09)):
            p = q @ V((0, 0, r))
            a = V((u * r * sin(radians(ir)), 0, w * r * sin(radians(ir))))
            e = V(c) + p + a
            e = V(c) + (e - V(c)).normalized() * r * 1.012
            orb("Блик", tuple(e), (r * s * 0.55,) * 3, cols["gl"], N=12)
    return d


def veko(T, side, which="1"):
    """Край века по служебным ресницам сетки: (корни, кончики), от носа наружу. which: 1 — нижнее, 2 — верхнее."""
    g = f"helper-{side}-eyelashes-{which}"
    F = MH.FB[MH.GB == MH.GN.index(g)]
    v = np.unique(F)
    P = T.P[v]
    c = T.eye[0 if side == "l" else 1]
    return v, P, F, c


# ------------------------------------------------------------ краска: свет шефа (вид A), записанный узлами
# тона сняты пипеткой с шефа из NightFabel-AB (слева): тёплый свет лампы слева спереди, справа холодная тень, по краю — отсвет окна
SVET = dict(
    вечер=dict(
        key=(-.74, -.56, .37), rim=(.86, .30, .41),
        кожа=[(0, (.06, .07, .125)), (.30, (.10, .115, .19)), (.45, (.185, .215, .335)), (.55, (.31, .33, .46)), (.66, (.58, .47, .50)), (.79, (.98, .71, .62)), (.90, (1.46, 1.03, .74)), (1, (1.78, 1.25, .86))],
        ткань=[(0, (.26, .32, .52)), (.35, (.46, .54, .82)), (.50, (.74, .80, 1.08)), (.66, (.96, .94, 1.0)), (.82, (1.32, 1.12, .95)), (1, (1.80, 1.40, 1.02))],
        светлая=[(0, (.10, .13, .21)), (.33, (.20, .25, .40)), (.50, (.40, .46, .63)), (.66, (.62, .62, .69)), (.82, (.78, .70, .65)), (1, (.95, .82, .70))],
        край=[(.60, (0, 0, 0)), (.80, (.050, .056, .086)), (.965, (.215, .225, .32))], краскожа=1.0, крайткань=.42),
    день=dict(key=(.764, -.398, .505), rim=(-.867, .335, .37),
        кожа=[(0, (.11, .085, .127)), (.407, (.20, .178, .234)), (.52, (.47, .435, .514)), (.76, (1.13, 1.05, .954)), (.92, (1.43, 1.265, 1.097)), (1, (1.58, 1.43, 1.18))],
        ткань=[(0, (.127, .098, .146)), (.407, (.23, .205, .27)), (.52, (.54, .50, .59)), (.76, (1.30, 1.21, 1.10)), (.92, (1.64, 1.45, 1.26)), (1, (1.82, 1.64, 1.36))],
        светлая=[(0, (.11, .085, .127)), (.407, (.20, .178, .234)), (.52, (.47, .435, .514)), (.76, (1.0, .97, .93)), (1, (1.12, 1.08, 1.0))],
        край=[(.61, (0, 0, 0)), (.81, (.062, .11, .149)), (.954, (.295, .321, .324))], краскожа=1.0, крайткань=.43))
_f = SVET["вечер"]
SVET["клуб"] = dict(_f,  # слева тёплый с розовым, тени фиолетовые, справа по краю голубой неон
    кожа=[(0, (.075, .05, .16)), (.30, (.13, .09, .26)), (.45, (.24, .17, .42)), (.55, (.40, .28, .53)), (.66, (.68, .44, .60)), (.79, (1.04, .70, .70)), (.90, (1.46, .98, .86)), (1, (1.78, 1.2, 1.0))],
    ткань=[(0, (.30, .24, .56)), (.35, (.52, .42, .88)), (.50, (.80, .66, 1.14)), (.66, (1.0, .84, 1.08)), (.82, (1.32, 1.06, 1.06)), (1, (1.80, 1.36, 1.14))],
    светлая=[(0, (.11, .08, .25)), (.33, (.22, .17, .45)), (.50, (.39, .32, .65)), (.66, (.58, .49, .73)), (.82, (.78, .64, .76)), (1, (.95, .80, .84))],
    край=[(.60, (0, 0, 0)), (.80, (.012, .075, .115)), (.965, (.07, .36, .50))])
SVET["париж"] = dict(_f,  # закат в окне: свет персиковый, тени сливовые, край розовый
    кожа=[(0, (.085, .06, .12)), (.30, (.15, .105, .19)), (.45, (.26, .20, .31)), (.55, (.42, .33, .43)), (.66, (.68, .50, .52)), (.79, (1.04, .75, .66)), (.90, (1.48, 1.05, .78)), (1, (1.78, 1.26, .90))],
    край=[(.60, (0, 0, 0)), (.80, (.085, .042, .050)), (.965, (.40, .20, .20))])
SVET["улица"] = dict(_f,  # фонарь слева тёплый, ночь синяя
    край=[(.60, (0, 0, 0)), (.80, (.030, .055, .105)), (.965, (.14, .24, .42))])
SV = dict(SVET[os.environ.get("SVET", "вечер")])
KEY, RIM = SV["key"], SV["rim"]
FLAT = ("Плоско",)


def paint3(m, sv=None):
    sv = sv or SV; key, rim = sv["key"], sv["rim"]
    nt = m.node_tree; Pn = nt.nodes.get("Principled BSDF")
    if not Pn:
        return
    nm = m.name
    node = lambda k: nt.nodes.new("ShaderNode" + k)

    def inp(i, v):
        nt.links.new(v, i) if isinstance(v, bpy.types.NodeSocket) else setattr(i, "default_value", v)

    def vec(op, a, b):
        q = node("VectorMath"); q.operation = op; inp(q.inputs[0], a); inp(q.inputs[1], b)
        return q.outputs[1 if op in ("DISTANCE", "DOT_PRODUCT") else 0]

    def ramp(t, st):
        q = node("ValToRGB"); rr = q.color_ramp; rr.interpolation = "LINEAR"; rr.elements.remove(rr.elements[1])
        for j, (v, c) in enumerate(st):
            el = rr.elements.new(v) if j else rr.elements[0]; el.position = v; el.color = (*c, 1)
        inp(q.inputs[0], t); return q.outputs[0]

    def mat(op, a, b):
        q = node("Math"); q.operation = op; inp(q.inputs[0], a); inp(q.inputs[1], b); return q.outputs[0]

    def times(a, b):
        q = node("VectorMath"); q.operation = "SCALE"; inp(q.inputs[0], a); inp(q.inputs["Scale"], b); return q.outputs[0]

    d01 = lambda a, b: mat("ADD", mat("MULTIPLY", vec("DOT_PRODUCT", a, b), .5), .5)
    col = Pn.inputs[0].links[0].from_socket if Pn.inputs[0].is_linked else tuple(Pn.inputs[0].default_value[:3])
    g = node("NewGeometry"); n, view = g.outputs["Normal"], g.outputs["Incoming"]
    k = m.get("вид", "")
    svoi = node("TexCoord").outputs["Object"]
    if m.get("шар"):  # лицо освещается мягче: нормаль наполовину от гладкого яйца головы — тени чистые, без грязи у носа
        cx, cy, cz, rx, ry, rz, w = m["шар"]
        q_ = node("VectorMath"); q_.operation = "NORMALIZE"; inp(q_.inputs[0], vec("MULTIPLY", vec("SUBTRACT", svoi, (cx, cy, cz)), (1 / rx ** 2, 1 / ry ** 2, 1 / rz ** 2)))
        zz = vec("DOT_PRODUCT", svoi, (0., 0., 1.))
        wz = node("MapRange"); wz.interpolation_type = "SMOOTHSTEP"; inp(wz.inputs[0], zz); wz.inputs[1].default_value = cz - rz * 1.12; wz.inputs[2].default_value = cz - rz * .80; wz.inputs[3].default_value = 0; wz.inputs[4].default_value = w
        vt = node("VectorTransform"); vt.vector_type = "NORMAL"; vt.convert_from = "OBJECT"; vt.convert_to = "WORLD"; inp(vt.inputs[0], q_.outputs[0])
        mx = node("Mix"); mx.data_type = "VECTOR"; inp(mx.inputs[0], wz.outputs[0]); inp(mx.inputs[4], n); inp(mx.inputs[5], vt.outputs[0])
        q2 = node("VectorMath"); q2.operation = "NORMALIZE"; inp(q2.inputs[0], mx.outputs[1]); n = q2.outputs[0]
    if k == "плоско":
        res = times(col, m.get("сила", .88))
    else:
        direct, rm, fr = d01(n, key), d01(n, rim), vec("DOT_PRODUCT", n, view)
        st = sv["ткань" if k in ("ткань", "волосы", "лак") else "светлая" if k == "светлая" else "кожа"]
        if k == "металл":
            st = [(0, (.25, .25, .29)), (.35, (.61, .51, .5)), (.449, (.225, .212, .233)), (.491, (1.6, 1.48, 1.21)), (.51, (2.25, 2.1, 2.0)), (.546, (.53, .48, .41)), (.75, (.95, .87, .8)), (.786, (2.7, 2.45, 2.31)), (.81, (1.58, 1.51, 1.52)), (.986, (.48, .41, .38))]
        res = vec("MULTIPLY", col, ramp(direct, st))
        gain = m.get("край", .62 if k in ("кожа", "губы") else sv["крайткань"])
        res = vec("ADD", res, ramp(rm, [(v, tuple(t * gain for t in c)) for v, c in sv["край"]]))
        if k == "волосы":  # блеск полосой поперёк прядей
            h = V(key).normalized() + V((.12, -1, .25)).normalized()
            s_ = d01(n, tuple(h.normalized()))
            sh = m.get("блеск", .5)
            res = vec("ADD", res, times(vec("MULTIPLY", col, ramp(s_, [(.88, (0, 0, 0)), (.955, (.9, .85, .8)), (.992, (3.4, 3.1, 2.9))])), sh))
        if k in ("лак", "губы"):
            s_ = d01(n, tuple((V(key).normalized() + V((0, -1, .2)).normalized()).normalized()))
            sh = m.get("блеск", .5)
            res = vec("ADD", res, ramp(s_, [(.93, (0, 0, 0)), (.975, (sh * .3, sh * .28, sh * .28)), (.995, (sh, sh * .95, sh * .92))]))
        for (o, r, q) in m.get("тени", []):
            pass
        ao = SHADES.get(nm.split(".")[0])
        if ao:  # мягкие тени-пятна: центр, радиусы, сила
            pos = svoi
            for ctr, rad_, kk in ao:
                l = node("VectorMath"); l.operation = "LENGTH"; inp(l.inputs[0], vec("MULTIPLY", vec("SUBTRACT", pos, ctr), tuple(1 / t for t in rad_)))
                res = vec("MULTIPLY", res, ramp(l.outputs["Value"], [(.05, (1 - kk,) * 3), (.46, (1 - kk * .7,) * 3), (1, (1., 1., 1.))]))
    e = node("Emission"); inp(e.inputs[0], res); inp(nt.nodes["Material Output"].inputs["Surface"], e.outputs[0]); m.cycles.emission_sampling = "NONE"


SHADES = {}


def mt(name, col, kind="", **kw):
    m = material(name, col); m["вид"] = kind
    for a, b in kw.items():
        m[a] = b
    return m


def skinmat(name="Кожа лица"):
    m = mt(name, "c58b73", "кожа")
    n = m.node_tree.nodes.new("ShaderNodeVertexColor"); n.layer_name = "Skin tone"
    m.node_tree.links.new(n.outputs["Color"], m.node_tree.nodes["Principled BSDF"].inputs["Base Color"])
    return m


def snyat(cam_, fn, w=540, h=960, s=6, bg=None):
    scene.view_settings.view_transform = "Standard"; scene.view_settings.look = "None"
    scene.cycles.max_bounces = 0; scene.cycles.pixel_filter_type = "BOX"; scene.cycles.use_denoising = False; scene.cycles.use_adaptive_sampling = False
    scene.cycles.samples = s
    scene.render.resolution_x, scene.render.resolution_y = w, h
    if bg is None:
        scene.render.film_transparent = True; scene.render.image_settings.color_mode = "RGBA"
    else:
        world.node_tree.nodes["Background"].inputs[0].default_value = rgb(bg); world.node_tree.nodes["Background"].inputs[1].default_value = 1.0
    for m in list(bpy.data.materials):
        if m.use_nodes and not m.get("готов"):
            paint3(m); m["готов"] = 1
    scene.camera = cam_; scene.render.filepath = fn
    bpy.ops.render.render(write_still=True)


# ------------------------------------------------------------ веко, брови, линии
def razrez(K, T, i, n=41):
    """Разрез глаза: край верхнего и нижнего века там, где кожа закрывает глазное яблоко. [(x, верх z, низ z)] от носа наружу."""
    c, r = T.eye[i], T.r * 0.985
    sg = 1 if c[0] > 0 else -1

    def skin_front(x, z):
        h = K.bvh.ray_cast(V((x, -1.0, z)), V((0, 1, 0)))
        d = r * r - (x - c[0]) ** 2 - (z - c[2]) ** 2
        return d <= 0 or (h[0] is not None and h[0].y < c[1] - math.sqrt(d) + 2e-5)

    R = []
    for x in np.linspace(c[0] - sg * r * 1.05, c[0] + sg * r * 1.1, n):
        up = lo = None
        zz = np.linspace(-0.55 * r, 0.75 * r, 70) + c[2]
        op = [z for z in zz if not skin_front(x, z)]
        if len(op) > 1:
            R.append((x, max(op), min(op)))
    return R, sg


def dorozhka(K, pts, r, m, off=.0006, res=4, name="Линия"):
    """Трубка по лицу: pts — (x, z, толщина)."""
    return curve(name, [(x, K.y(x, z, off), z, w) for x, z, w in pts], r, m, res=res)


def resnicy(K, T, i, m, up=1.0, lo=0.4, wing=.0035, th=.00085, n=20, long_=.0085):
    """Стрелка по верхнему веку и ресницы веером к внешнему углу."""
    R, sg = razrez(K, T, i)
    c, r = T.eye[i], T.r
    xs = np.array([q[0] for q in R]); zu = np.array([q[1] for q in R]); zl = np.array([q[2] for q in R])
    k = np.ones(5) / 5
    zu = np.convolve(np.pad(zu, 2, "edge"), k, "valid"); zl = np.convolve(np.pad(zl, 2, "edge"), k, "valid")
    f = lambda x, z, off: (x, min(K.y(x, z, off), c[1] - math.sqrt(max(r * r - (x - c[0]) ** 2 - (z - c[2]) ** 2, 0)) - off), z)
    P = []
    for j, (x, z) in enumerate(zip(xs, zu)):
        t = j / (len(xs) - 1)
        P.append((*f(x, z + .0002, .0009), .25 + 1.0 * t ** .8))
    x, z = xs[-1], zu[-1] * .55 + zl[-1] * .45
    P += [] if wing < 1e-5 else [(*f(x + sg * wing * .55, z + wing * .30, .0009), .75), (*f(x + sg * wing * 1.15, z + wing * .85, .0009), .05)]
    curve("Стрелка", P, th * up, m, res=3)
    if lo:
        curve("Низ века", [(*f(x, z - .0002, .0006), .2 + .8 * (j / (len(xs) - 1))) for j, (x, z) in enumerate(zip(xs, zl))], th * lo, m, res=3)
    for j in range(n):
        t = .52 + .48 * j / max(n - 1, 1)
        q = int(t * (len(xs) - 1))
        p = V(f(xs[q], zu[q], .0010))
        L = long_ * (.45 + .75 * t ** 1.2)
        d = V((sg * (.25 + 1.5 * (t - .5)), -.62, .50 - .28 * (t - .5))).normalized()
        a, b = p + d * L * .5 + V((0, -.0004, .0002)), p + d * L * .8 + V((sg * .10 * L, .10 * L, .42 * L))
        curve("Ресница", [(*p, 1.0), (*a, .75), (*b, .05)], .00030, m, res=3)
    return xs, zu, zl


def brov(K, T, i, m, shape, th=.0023, strokes=16, m2=None, seed=3):
    """Бровь: shape — [(вдоль, вверх, толщина)] в долях радиуса глаза от центра глаза, наружу."""
    c, r = T.eye[i], T.r
    sg = 1 if c[0] > 0 else -1
    pts = [(c[0] + sg * a * r, c[2] + b * r, w) for a, b, w in shape]
    dorozhka(K, pts, th, m, off=-th * .45, name="Бровь")
    rr = random.Random(seed)
    xs = np.array([p[0] for p in pts]); zs = np.array([p[1] for p in pts]); ws = np.array([p[2] for p in pts])
    for j in range(strokes):
        t0 = rr.uniform(0, .86); t1 = min(1, t0 + rr.uniform(.12, .26))
        g = lambda t, A: float(np.interp(t, np.linspace(0, 1, len(A)), A))
        o = rr.uniform(-.8, .8)
        P = [(g(t0, xs), g(t0, zs) + o * th * g(t0, ws) - th * .5, .7), (g((t0 + t1) / 2, xs), g((t0 + t1) / 2, zs) + o * th * .8, 1), (g(t1, xs), g(t1, zs) + o * th * .4 + th * .35, .05)]
        dorozhka(K, P, th * .22, m2 or m, off=th * .35, name="Волосок брови")


def razrezat(K, faces, m):
    """Грани из списка (номера граней MakeHuman) красить своим материалом."""
    K.o.data.materials.append(m)
    k = {tuple(sorted(MH.FB[MH.BODY_Q][i])) for i in faces}
    mi = [1 if tuple(sorted(K.u[f])) in k else 0 for f in K.F]
    K.o.data.polygons.foreach_set("material_index", mi)


def pyatno(K, col, p, r, a, axis=(1, .6, 1)):
    """Цвет кожи пятном: вокруг точки p с радиусом r."""
    d = np.linalg.norm((K.P - np.asarray(p)) / (np.asarray(axis) * r), axis=1)
    K.col = mixv(K.col, lin(col), a * np.exp(-d * d))


# ------------------------------------------------------------ волосы: пряди-ленты по направляющим
def pryad(P, r, m, w=None, flat=1.0, res=4, wave=0.0, ph=0.0, name="Прядь"):
    """Прядь: сужается к концу, чуть волнится."""
    P = [np.asarray(p, "f8") for p in P]
    n = len(P)
    if w is None:
        w = [.55, .95, 1.05, 1.0, .9, .65, .06]
    w = np.interp(np.linspace(0, 1, n), np.linspace(0, 1, len(w)), w)
    Q = []
    for i, p in enumerate(P):
        t = i / (n - 1)
        a = wave * t * math.sin(ph + t * 7.5)
        Q.append((p[0] + a, p[1] + .5 * wave * t * math.cos(ph + t * 6), p[2], float(w[i])))
    return curve(name, Q, r, m, res=res)


def krivaya(P, n=26):
    """Плавная кривая Катмулла — Рома через точки P."""
    P = np.asarray(P, "f8")
    Q = np.vstack([2 * P[0] - P[1], P, 2 * P[-1] - P[-2]])
    out = []
    m = len(P) - 1
    for u in np.linspace(0, m - 1e-9, n):
        i = int(u); t = u - i
        a, b, c, d = Q[i], Q[i + 1], Q[i + 2], Q[i + 3]
        out.append(.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3))
    return np.array(out)


def snaruzhi(K, P, d):
    """Вытолкнуть точки кривой из головы не ближе d."""
    Q = []
    for p in P:
        q, n, _, dist = K.bvh.find_nearest(V(p))
        if q is not None:
            s = (V(p) - q).dot(n)
            if s < d and dist < .05:
                p = np.array(V(p) + n * (d - s))
        Q.append(p)
    return np.array(Q)


def meh(P, N, L, r, mats, name="Мех", seed=1, down=.5, jit=.5):
    """Мех: из точек P по направлениям N короткие гнутые ворсинки."""
    q = random.Random(seed)
    for p, n in zip(P, N):
        p, n = V(p), V(n).normalized()
        l = L * q.uniform(.6, 1.25)
        d = (n + V((q.gauss(0, jit * .5), q.gauss(0, jit * .5), q.gauss(0, jit * .5)))).normalized()
        a = p + d * l * .55
        b = p + d * l * .95 + V((0, 0, -down * l * .6))
        curve(name, [(*p, 1.0), (*a, .8), (*b, .04)], r * q.uniform(.7, 1.3), q.choice(mats), res=2)


class Obolochka:
    """Оболочка вокруг тела: луч от оси наружу до кожи плюс запас — куртка, свитер."""

    def __init__(s, K, axis):
        s.K, s.ax = K, axis  # axis(z) → (x, y) оси тела

    def p(s, az, z, off):
        x, y = s.ax(z)
        d = V((math.sin(az), -math.cos(az), 0))
        c = V((x, y, z))
        h = s.K.bvh.ray_cast(c + d * .6, -d)
        return np.array(h[0] + d * off) if h[0] else np.array(c + d * (.12 + off))

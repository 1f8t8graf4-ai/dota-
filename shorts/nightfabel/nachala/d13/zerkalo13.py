"""«Вчера он бежал за твоей машиной»: боковое зеркало, в нём улица и бегущий Вадим, он отстаёт.
Отражение настоящее: зеркало — зеркальная плоскость, Вадим бежит позади машины.
blender -b --python zerkalo13.py -- кадры <папка> <от> <до> <ширина> <лучи> [шаг]
utro — то же зеркало утром, пустое."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gorod13 import *

FPS, DL = 30, 2.40
GLAZ, ZER = (0.46, 0.02, 1.13), (0.985, -0.62, 0.985)
ZW, ZH = 0.208, 0.142
FAZ = 21


def baza(vbok=0.0, vverh=0.0):
    """Поворот зеркала: луч из глаза уходит назад вдоль машины."""
    d = Vector(ZER) - Vector(GLAZ)
    d.normalize()
    r = Vector((-0.012 + vbok, 1.0, 0.004 + vverh)).normalized()
    n = (r - d).normalized()
    x = Vector((0, 0, 1)).cross(n).normalized()
    y = n.cross(x)
    return Matrix((x, y, n)).transposed().to_4x4()


def ov(t, w, h, e=0.42):
    c, s_ = cos(t), sin(t)
    return w / 2 * np.sign(c) * abs(c) ** e, h / 2 * np.sign(s_) * abs(s_) ** e


def zerkalo():
    L = LIB
    kit.place, kit.group = "mash", "Zerkalo"
    kr = L.setdefault("kraska", M("kraska", c="0d1c36", rough=0.28, metal=0.5, coat=1.0, coatr=0.02))
    ch = L.setdefault("cherniy", M("cherniy", c="0b0c0f", rough=0.42, fine=0.0012))
    zr = L.setdefault("zerk", M("zerk", c="f2f6fa", rough=0.0, metal=1.0))
    B = Matrix.Translation(ZER) @ baza()
    e = bpy.data.objects.new("zerkalo", None)
    kit.s.collection.objects.link(e)
    e.matrix_world = B
    n = 72

    def kol(w, h, z, sx=0.0):
        return [(ov(2 * pi * j / n, w, h)[0] + sx, ov(2 * pi * j / n, w, h)[1], z) for j in range(n)]

    def obol(name, m, R_, zak=None):
        v = [p for r_ in R_ for p in r_]
        f = [(i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j) for i in range(len(R_) - 1) for j in range(n)]
        if zak is not None:
            f.append(tuple(range(n))[::-1] if zak < 0 else tuple((len(R_) - 1) * n + j for j in range(n)))
        o = mesh(name, m, v, f, smooth=True, where="mash")
        o.parent = e
        return o

    # корпус: назад от стекла сужается каплей
    pr = [(1.0, 0.000), (1.045, -0.004), (1.06, -0.014), (1.05, -0.034), (0.99, -0.060), (0.86, -0.084), (0.62, -0.104), (0.30, -0.115), (0.02, -0.118)]
    obol("Korpus", kr, [kol(ZW * 1.10 * k, ZH * 1.14 * k, z, 0.010 * (z / 0.118)) for k, z in pr])
    obol("Ramka", ch, [kol(ZW * 1.10, ZH * 1.14, 0.0), kol(ZW * 1.085, ZH * 1.115, 0.0035), kol(ZW * 1.03, ZH * 1.045, 0.0030), kol(ZW * 1.012, ZH * 1.02, -0.004), kol(ZW * 0.99, ZH * 0.99, -0.007)])
    s_ = mesh("Steklo zerkala", zr, kol(ZW, ZH, -0.0048), [tuple(range(n))], where="mash")
    s_.parent = e
    # капли: по краям стекла и на корпусе, середина чистая
    r = random.Random(4)
    vl = L["kapli"]
    kit.group = "Kapli zerkala"
    for _ in range(150):
        a, k = r.uniform(0, 2 * pi), r.uniform(0.62, 0.95) ** 0.6
        x, y = ov(a, ZW * k, ZH * k)
        rr = r.choice([0.0006, 0.0009, 0.0013, 0.0019, 0.0026])
        kaplya(vl, (x, y, -0.0047), (0, 0, 1), rr, r.uniform(1.0, 1.7), niz=(0, -1, 0))
    for o in flush():
        o.parent = e
        o.visible_shadow = False
    kit.group = "Nozhka"
    P = Vector(ZER)
    pipe(kr, [(P.x + 0.01, P.y - 0.045, P.z - 0.070), (P.x - 0.035, P.y - 0.03, P.z - 0.105), (P.x - 0.090, P.y - 0.01, P.z - 0.125)], 0.024, 16)
    flush()
    return e


def dver():
    """Дверь изнутри: кожаная полка, уплотнитель, стойка; снаружи край двери."""
    L = LIB
    kit.place, kit.group = "mash", "Dver"
    ko = L.setdefault("kozha d", M("kozha d", c="20242e", key="fabric_leather_02", rep=0.35, r=(0.35, 0.6), bump=0.9, coat=0.1, coatr=0.3))
    re = L.setdefault("rez", M("rez", c="08090b", rough=0.55))
    kr = LIB["kraska"]
    sheet("Polka", ko, lambda u, v: (0.700 + 0.135 * v, 0.9 - 2.4 * u, 0.862 + 0.030 * sin(pi * min(1, v * 1.15)) - 0.10 * max(0, 0.18 - v) / 0.18), 40, 24, 2.4, 0.2)
    pipe(re, [(0.842, 0.9 - 2.4 * i / 30, 0.878) for i in range(31)], 0.010, 12)
    sheet("Snaruzhi", kr, lambda u, v: (0.855 + 0.055 * v ** 0.6, 0.9 - 2.9 * u, 0.872 - 0.02 * v - 0.30 * v * v), 40, 16)
    pipe(re, [(0.80, -0.92, 0.88), (0.765, -0.60, 1.10), (0.70, -0.28, 1.36)], 0.030, 14)


def kapli_okna(n=70):
    """Капли на боковом стекле: в расфокусе, перед зеркалом чисто."""
    r = random.Random(11)
    kit.place, kit.group = "mash", "Kapli okna"
    for _ in range(n):
        y, z = r.uniform(-0.75, -0.05), r.uniform(0.90, 1.32)
        x = 0.835 - 0.28 * (z - 0.9)
        # где луч из глаза к зеркалу проходит стекло
        k = (x - GLAZ[0]) / (ZER[0] - GLAZ[0])
        cy, cz = GLAZ[1] + k * (ZER[1] - GLAZ[1]), GLAZ[2] + k * (ZER[2] - GLAZ[2])
        if abs(y - cy) < 0.12 and abs(z - cz) < 0.075:
            continue
        kaplya(LIB["kapli"], (x, y, z), (-1, 0, -0.28), r.choice([0.0016, 0.0024, 0.0034, 0.0046]), r.uniform(1.0, 1.8))
    for o in flush():
        o.visible_shadow = False


def begun(faz=range(FAZ)):
    """Все фазы шага: видна одна, остальные спрятаны."""
    L = LIB
    kit.place = "vadim"
    mats = {"kozha": kozha("sheya", T_), "kist": kozha("kist", "cb9370"), "nogot": L["nogot"], "tkan": L["sukno"], "rub": L["rubaha"], "gal": L["galstuk"], "pug": L["pug"], "bryuki": L["sukno"], "vnut": L["sukno"], "nosok": L["pug"],
            "tufli": L.setdefault("tufli", M("tufli", c="140d0b", rough=0.22, coat=0.8, coatr=0.08)), "podoshva": L["pug"]}
    vyr = [(-7.2, -6), (-7.8, 2), (-8.0, 8), (-5.4, 15), (0, 26.6), (5.4, 15), (8.0, 8), (7.8, 2), (7.2, -6)]
    top = bpy.data.objects.new("vadim beg", None)
    kit.s.collection.objects.link(top)
    F = {}
    ly = layer("vadim")
    for i in faz:
        b = set(ly.objects)
        c = Chel(R13 / f"beg/beg{i:02d}.npz", mats, where="vadim", V_=vyr, golova=False)
        kit.place, kit.group = "vadim", f"Golova {i}"
        golova13(R13 / "gv.npz", c.H, "vadim")
        flush()
        F[i] = [o for o in ly.objects if o not in b]
        for o in F[i]:
            if o.parent is None:
                o.parent = top
    # свет едет вместе с ним: тёплый фонарь спереди сверху, холодный контур сзади
    for nm, p, q, c_, w, a_, b_ in (("Na lico", (0.9, 3.4, 3.1), (0, 0, 1.25), "ffd2a4", 80, 0.8, 0.8), ("Kontur v", (-1.3, -2.6, 3.2), (0, 0, 1.2), "86a8ff", 260, 0.8, 1.2)):
        area(nm, p, q, c_, w, a_, b_, "vadim", spread=70).parent = top
    top.rotation_euler = (0, 0, pi)  # бежит за машиной: лицом в −y
    return top, F


def gde(t):
    """Где он позади машины: сначала почти догнал, на рывке отстаёт."""
    return (0.98 + 0.10 * sin(0.8 * t), 6.6 + 1.1 * t + 3.2 * max(0.0, t - 0.55) ** 1.7, 0)


def doroga_y(t):
    return (0, 7.0 * t + 4.2 * max(0.0, t - 0.5) ** 1.7, 0)


def tryas(t):
    return Vector((0.0009 * sin(2 * pi * 6.3 * t) + 0.0006 * sin(2 * pi * 10.7 * t + 1), 0.0008 * sin(2 * pi * 8.1 * t + 2), 0.0013 * sin(2 * pi * 7.4 * t) + 0.0008 * sin(2 * pi * 12.3 * t)))


def svet_nochi():
    """Огни самой машины и холодный верхний свет улицы."""
    area("Stop", (0.55, 2.35, 0.75), (0.95, 9.0, 0.9), "ff2a18", 26, 0.35, 0.12, "ulica", spread=120)
    area("Stop2", (-0.55, 2.35, 0.75), (0.95, 9.0, 0.9), "ff2a18", 18, 0.35, 0.12, "ulica", spread=120)
    area("Nebo", (0, 12, 14), (0, 12, 0), "6f8cff", 700, 14, 24, "ulica")
    area("Salon", (-0.2, 0.0, 1.35), (0.9, -0.5, 0.9), "6c8cff", 0.9, 0.5, 0.4, "mash")
    area("Koren", (3.4, -3.2, 3.6), (0.98, -0.62, 1.0), "ffb06a", 60, 0.5, 0.5, "mash", spread=60)


def nebo_(cveta, sila):
    """Небо за домами: полосы от земли вверх."""
    w, h = 64, 512
    v = np.linspace(0, 1, h)[:, None]
    a = np.array(cveta)
    col = np.stack([np.interp(v[:, 0], [0, 0.16, 0.42, 1], a[:, i]) for i in range(3)], 1)
    im = bpy.data.images.new("nebo", w, h, float_buffer=True)
    im.pixels.foreach_set(np.concatenate([np.repeat(col[:, None], w, 1), np.ones((h, w, 1))], 2).astype("f").ravel())
    m = glowing("nebo utra", "ffffff", sila)
    nt = m.node_tree
    t, u = nt.nodes.new("ShaderNodeTexImage"), nt.nodes.new("ShaderNodeUVMap")
    t.image, u.uv_map = im, "i"
    e = next(n for n in nt.nodes if n.type == "EMISSION")
    nt.links.new(u.outputs[0], t.inputs[0]), nt.links.new(t.outputs[0], e.inputs[0])
    y = 200  # дальше самых дальних домов: улица отъезжает от машины метров на тридцать
    card("Nebo utra", m, [(-178, y, 0), (178, y, 0), (178, y, 192), (-178, y, 192)], "ulica")


def scena(faz=range(FAZ)):
    stage("0e1836", 0.75, 0.55)
    s = kit.s
    s.cycles.transparent_max_bounces, s.cycles.transmission_bounces, s.cycles.max_bounces = 16, 8, 10
    materialy()
    d = ulica()
    otsvet()
    nebo_([[0.95, 0.46, 0.30], [0.46, 0.27, 0.34], [0.10, 0.10, 0.24], [0.02, 0.03, 0.09]], 0.8)
    z = zerkalo()
    dver(), kapli_okna()
    flush()
    top, F = begun(faz)
    nov = dozhd(1700, (-5, 6.5), (1.5, 24), (0, 5.2))
    svet_nochi()
    n = int(DL * FPS)
    edet(d, doroga_y, n)
    edet(top, gde, n)
    s.render.use_motion_blur = True
    s.render.motion_blur_shutter = 0.45
    B = z.matrix_world.copy()

    def shag(i):
        t = i / FPS
        k = i % FAZ
        for q, ob in F.items():
            for o in ob:
                o.hide_render = q != (k if k in F else min(F, key=lambda a: abs(a - k)))
        nov(i)
        m = B.copy()
        m.translation += tryas(t)
        z.matrix_world = m
        s.frame_set(i)
        e = Vector(GLAZ) + tryas(t + 3) * 0.5
        k = min(1, t / DL)
        c = Vector(ZER) + Vector((-0.004, 0.0, -0.030 + 0.012 * k))
        camera(e + (c - e) * (0.02 + 0.10 * k), c, 33, 0.6 * sin(1.3 * t), 32, 2.6)

    return shag


def scena_utro():
    """То же зеркало утром: машина стоит, дождя нет, дорога пустая. По стеклу ползёт капля."""
    stage("9db4d8", 1.7, 0.35)
    s = kit.s
    s.cycles.transparent_max_bounces, s.cycles.transmission_bounces, s.cycles.max_bounces = 16, 8, 10
    materialy()
    L = LIB
    L["lampa"] = M("lampa", c="c8c8c8", rough=0.4)
    L["okno t"] = glowing("okno t", "ffd8a0", 0.55)
    for n, c in (("okno b", "8fa0b8"), ("okno s", "7f93b0")):
        L[n] = M(n, c="1a2430", rough=0.05, coat=1.0)
    for i in range(5):
        L[f"vitr{i}"] = M(f"vitr{i}", c="202a36", rough=0.05, coat=1.0)
    L["fonar zad"] = M("fonar zad", c="5a0d0a", rough=0.15, coat=1.0)
    d = ulica()
    otsvet(0.5, "a8bce8", ("5a6480", "707c9c", "8a96b6", "a4aeca"), 0.55)
    for o in bpy.data.objects:
        if o.type == "LIGHT" and o.name.startswith("Fonar"):
            o.data.energy = 0
    nebo_([[1.0, 0.62, 0.36], [1.0, 0.76, 0.58], [0.72, 0.76, 0.86], [0.42, 0.55, 0.78]], 0.75)
    z = zerkalo()
    dver(), kapli_okna()
    flush()
    area("Solnce", (-7, 60, 16), (0.6, 0, 0.9), "ffc08a", 26000, 5, 5, "ulica")
    area("Nebo", (0, 12, 16), (0, 12, 0), "a8c0ea", 1500, 16, 30, "ulica")
    area("Salon", (-0.2, 0.0, 1.35), (0.9, -0.5, 0.9), "a8c0ff", 1.6, 0.5, 0.4, "mash")
    d.location = doroga_y(1.1)
    kit.place, kit.group = "mash", "Polzet"
    kaplya(L["kapli"], (0, 0, 0), (0, 0, 1), 0.0034, 1.7, niz=(0, -1, 0))
    kp = flush()[0]
    kp.parent, kp.visible_shadow = z, False

    def shag(i):
        t = i / FPS
        s.frame_set(i)
        q = ease_(t, 0.1, 1.5)
        kp.location = (-0.012 + 0.0025 * sin(9 * q), 0.050 - 0.088 * (0.55 * q + 0.45 * q * q * q), -0.0047)
        k = 0.55 + 0.45 * min(1, t / 1.5)
        e, c = Vector(GLAZ), Vector(ZER) + Vector((-0.004, 0.0, -0.018))
        camera(e + (c - e) * (0.12 + 0.16 * k), c, 33, 0, 32, 2.3)

    return shag


ease_ = lambda t, a, b: (lambda k: k * k * (3 - 2 * k))(min(1, max(0, (t - a) / (b - a))))


def kadry(scena_, pap, a, b, w, spp, sh=1):
    shag = scena_()
    s = kit.s
    s.cycles.use_animated_seed = True
    P = Path(pap)
    P.mkdir(parents=True, exist_ok=True)
    for i in range(a, b, sh):
        f = P / f"{i:04d}.png"
        if f.exists():
            continue
        shag(i)
        s.cycles.seed = i
        preview(f, w, spp)
        print("кадр", i, flush=True)


if __name__ == "__main__":
    a = sys.argv[sys.argv.index("--") + 1 :]
    sh = int(a[6]) if len(a) > 6 else 1
    A_, B__ = int(a[2]), int(a[3])
    nuzhno = sorted({i % FAZ for i in range(A_, B__, sh)})
    kadry(scena_utro if a[0] == "utro" else lambda: scena(nuzhno), a[1], A_, B__, int(a[4]), int(a[5]), sh)

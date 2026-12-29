"""«Это просто бабки! Получишь завтра!»: Макс за рулём орёт и бьёт ладонями по рулю. Почти силуэт на фоне улицы.
blender -b --python rul13.py -- kadry <папка> <от> <до> <ширина> <лучи> [шаг]"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from zerkalo13 import *
from zerkalo13 import kadry as _kadry

DLR = 2.8
NF_ = 13
UD = (0.36, 0.86, 1.50)  # удары
RC, RR = np.array([0.42, -0.50, 0.835]), 0.183
RN = np.array([0, 0.89, 0.455]) / np.hypot(0.89, 0.455)
RE = np.array([0, -RN[2], RN[1]])


def vysota(t):
    """Ладони: замах медленнее, удар резкий, потом лежат на руле."""
    h = 0.0
    for i, u in enumerate(UD):
        a = u - (0.36 if i == 0 else u - UD[i - 1] - 0.07)
        if a <= t < u:
            q = (t - a) / (u - a)
            h = 1.0 if i == 0 and t < 0.24 else (min(1, q / 0.66) ** 0.8 if q < 0.74 else 1 - ((q - 0.74) / 0.26) ** 2)
            if i == 0 and t >= 0.24:
                h = 1 - ((t - 0.24) / 0.12) ** 2
    return max(0.0, min(1.0, h))


#           время, рот: «Это просто бабки! Получишь завтра!»
ROT = ((0, .75), (.10, 1), (.24, .45), (.36, .9), (.50, .6), (.62, .45), (.80, 1), (.98, .75), (1.08, 0), (1.28, 0), (1.36, .6), (1.50, 1), (1.66, .5), (1.84, 1), (2.10, .75), (2.24, .45), (2.40, .9), (2.62, .45), (2.80, .3))
UR = (0.0, 0.45, 0.75, 1.0)


def rot(t):
    v = np.interp(t, [a for a, _ in ROT], [b for _, b in ROT])
    return int(np.argmin([abs(v - u) for u in UR]))


def salon():
    L = LIB
    a = lambda n, **k: L.setdefault(n, M(n, **k))
    ko = a("kozha s", c="2a2f3a", key="fabric_leather_02", rep=0.35, r=(0.35, 0.6), bump=0.9, coat=0.1, coatr=0.3)
    ch = a("cherniy", c="0b0c0f", rough=0.42, fine=0.0012)
    ru = a("kozha r", c="0e0f12", key="fabric_leather_02", rep=0.12, r=(0.35, 0.55), bump=0.7, coat=0.15, coatr=0.25)
    kr = a("kraska", c="0d1c36", rough=0.28, metal=0.5, coat=1.0, coatr=0.02)
    hr = a("hrom", c="d0d4da", rough=0.12, metal=1.0)
    ni = a("nit", c="b02a26", rough=0.6)
    kit.place, kit.group = "mash", "Rul"
    X_ = np.array([1.0, 0, 0])
    kr_ = lambda t, r: RC + r * (math.sin(t) * X_ + math.cos(t) * RE)
    # обод, спицы, подушка с гудком
    def tor(u, v):
        t, q = 2 * pi * u, 2 * pi * v
        c = kr_(t, RR + 0.0165 * math.cos(q)) - RN * 0.0165 * math.sin(q)
        return tuple(c)
    sheet("Obod", ru, tor, 160, 24, 2 * pi * RR, 0.10)
    for g in (90, 270, 180):
        t = math.radians(g)
        w = 0.030 if g != 180 else 0.024
        d = math.sin(t) * X_ + math.cos(t) * RE
        s_ = np.cross(d, RN)
        sheet("Spica", hr if g == 180 else ch, lambda u, v, d=d, s_=s_, w=w: tuple(RC - RN * 0.022 + d * (0.05 + 0.13 * u) + s_ * w * (1 - 0.25 * u) * math.cos(2 * pi * v) + RN * 0.007 * math.sin(2 * pi * v)), 12, 20)
    def pod(u, v):
        t, r = 2 * pi * u, 0.074 * math.sin(pi / 2 * v)
        e = 0.6
        cx, cy = np.sign(math.cos(t)) * abs(math.cos(t)) ** e, np.sign(math.sin(t)) * abs(math.sin(t)) ** e
        return tuple(RC + r * (cx * X_ + 0.82 * cy * RE) + RN * (0.018 * math.cos(pi / 2 * v) - 0.018))
    sheet("Podushka", ru, pod, 60, 14)
    pipe(ch, [tuple(RC - RN * 0.03), tuple(RC - RN * 0.24)], 0.034, 16)
    # щиток с приборами: светит на руки и подбородок
    kit.group = "Schitok"
    sheet("Pribory", a("priborka", c="101216", key="fabric_leather_02", rep=0.4, r=(0.5, 0.8), bump=0.6), lambda u, v: (-0.75 + 1.55 * u, -0.86 + 0.16 * math.sin(pi * 0.5 * v) + 0.03 * math.exp(-((u - 0.75) / 0.14) ** 2) * v, 0.55 + (0.17 + 0.17 / (1 + math.exp(-(1.55 * u - 0.75 - 0.12) / 0.04))) * v ** 0.7 + 0.055 * math.exp(-((u - 0.75) / 0.13) ** 2) * v), 70, 24)
    for x, c in ((0.355, "ffe2c0"), (0.485, "ffe2c0")):
        lathe(L.setdefault("shkala" + c, glowing("shkala" + c, c, 2.2)), [(0.0, 0.0), (0.050, 0.0)], x, 0, 0, 40) if False else None
    # дверь, стойки, крыша, спинка
    kit.group = "Dver s"
    sheet("Obivka", ko, lambda u, v: (0.755 - 0.045 * math.sin(pi * min(1, v * 1.4)) + 0.02 * v, 0.75 - 2.1 * u, 0.42 + 0.475 * v), 40, 30, 2.1, 0.5)
    pipe(ch, [(0.775, 0.75 - 2.1 * i / 30, 0.897) for i in range(31)], 0.012, 12)
    pipe(ni, [(0.728, 0.75 - 2.1 * i / 60, 0.80) for i in range(61)], 0.0016, 6)
    sheet("Stoyka b", ko, lambda u, v: (0.775 - 0.17 * v ** 1.2 - 0.03 * math.sin(pi * u), 0.36 + 0.13 * u + 0.02 * v, 0.88 + 0.50 * v), 14, 20)
    pipe(ch, [(0.775, 0.36, 0.89), (0.72, 0.365, 1.10), (0.60, 0.375, 1.355), (0.585, 0.30, 1.372), (0.58, -0.10, 1.375), (0.60, -0.45, 1.33), (0.66, -0.72, 1.20), (0.745, -0.98, 0.97), (0.775, -1.08, 0.89)], 0.013, 12)
    sheet("Stoyka a", ko, lambda u, v: (0.60 + 0.165 * v ** 1.1 - 0.05 * u, -0.47 - 0.62 * v - 0.06 * u, 1.345 - 0.44 * v ** 1.15 + 0.03 * math.sin(pi * u)), 12, 24)
    po = a("potolok", c="3a3d44", key="poly_wool_herringbone", rep=0.2, r=(0.8, 0.95), bump=0.4, sheen=0.3)
    sheet("Krysha", po, lambda u, v: (0.60 - 1.3 * u, 0.9 - 1.5 * v, 1.372 + 0.045 * math.sin(pi * u) - 0.04 * max(0, v - 0.7) ** 2), 30, 20)
    kit.group = "Kreslo"

    def spinka(u, v):
        z = 0.42 + 0.70 * v
        w = 0.245 - 0.06 * v ** 2.2
        x = w * math.sin(pi * (u - 0.5)) / 1.0
        gl = 0.05 * (abs(u - 0.5) * 2) ** 4
        return (0.42 + x * 1.0, 0.20 + 0.20 * v - 0.075 * abs(math.sin(pi * (u - 0.5))) ** 3 + 0.0 * gl - 0.02 * math.cos(8 * pi * u) * 0.12, z)
    sheet("Spinka", ko, spinka, 50, 30, 0.6, 0.7)
    sheet("Spinka zad", ko, lambda u, v: (0.42 + (0.245 - 0.06 * v ** 2.2) * math.sin(pi * (u - 0.5)), 0.20 + 0.20 * v + 0.10 * abs(math.cos(pi * (u - 0.5))) ** 0.6 - 0.075, 0.42 + 0.70 * v), 40, 30)

    def podg(u, v):
        t, q = 2 * pi * u, pi * (v - 0.5)
        ex = 0.55
        g = lambda s_, e_: np.sign(s_) * abs(s_) ** e_
        return (0.42 + 0.125 * g(math.cos(t), ex) * g(math.cos(q), ex), 0.405 + 0.052 * g(math.sin(t), ex) * g(math.cos(q), ex), 1.225 + 0.085 * g(math.sin(q), ex))
    sheet("Podgolovnik", ko, podg, 60, 30)
    for x in (0.37, 0.47):
        pipe(hr, [(x, 0.41, 1.10), (x, 0.41, 1.17)], 0.006, 10)
    kit.group = "Bedra"
    br = a("bryuki m", c="101116", key="poly_wool_herringbone", rep=0.075, grain=0.8, r=(0.6, 0.85), bump=1.2, sheen=0.35, sheenr=0.4, spec=0.35)
    for sx in (-1, 1):
        A_, B_ = Vector((0.42 + sx * 0.085, 0.10, 0.535)), Vector((0.42 + sx * 0.135, -0.44, 0.585))
        def bedro(u, v, A_=A_, B_=B_):
            q = 2 * pi * u
            k = min(1.0, v / 0.88)
            r_ = (0.098 - 0.034 * k) * (1.0 if v < 0.88 else math.sqrt(max(0, 1 - ((v - 0.88) / 0.12) ** 2)))
            p = A_ + (B_ - A_) * v
            z = 0.0022 * math.sin(26 * v + 3 * math.sin(q))
            return (p.x + (r_ + z) * math.cos(q), p.y, p.z + (r_ + z) * 0.92 * math.sin(q))
        sheet("Bedro", br, bedro, 40, 50, 0.5, 0.6)
        C_ = Vector((0.42 + sx * 0.12, -0.70, 0.22))
        pipe(br, [tuple(B_ + (C_ - B_) * q) for q in (0.0, 0.25, 0.5, 0.75, 1.0)], 0.060, 24)
    box(a("pol m", c="0c0c0e", key="fabric_leather_02", rep=0.3, r=(0.7, 0.9)), 0.0, -0.2, 0.17, 1.6, 2.2, 0.06, 0.0)
    box(ko, 0.42, -0.02, 0.385, 0.50, 0.56, 0.17, 0.05)
    box(ko, 0.02, -0.35, 0.42, 0.24, 2.2, 0.34, 0.05)
    sheet("Taz", br, lambda u, v: (0.42 + 0.20 * math.cos(2 * pi * u) * math.sin(pi * v) ** 0.5, 0.10 + 0.13 * math.sin(2 * pi * u) * math.sin(pi * v) ** 0.5, 0.545 + 0.12 * math.cos(pi * v)), 40, 16)
    flush()


def faza_(t):
    return int(round(vysota(t) * (NF_ - 1)))


def maks_(fz=range(13), rt=range(4)):
    L = LIB
    kit.place = "maks"
    tn = "d2a07e"
    L["kostyum"] = M("kostyum", c="101116", key="poly_wool_herringbone", rep=0.075, grain=0.8, r=(0.6, 0.85), bump=1.2, sheen=0.35, sheenr=0.4, spec=0.35)
    mats = {"kozha": kozha("sheya m", tn), "kist": kozha("kist m", "c8926e"), "nogot": L["nogot"], "tkan": L["kostyum"], "rub": L["rubaha"], "pug": L["pug"]}
    vyr = [(-7.2, -6), (-7.8, 2), (-8.0, 8), (-5.4, 15), (0, 24.0), (5.4, 15), (8.0, 8), (7.8, 2), (7.2, -6)]
    ly = layer("maks")
    F, HH = {}, {}
    for i in fz:
        b = set(ly.objects)
        c = Chel(R13 / f"maks/rul{i:02d}.npz", mats, where="maks", V_=vyr, golova=False)
        F[i], HH[i] = [o for o in ly.objects if o not in b], Matrix(c.H.tolist())
    G = {}
    H0 = HH[min(HH)]
    for k in rt:
        e = bpy.data.objects.new(f"golova {k}", None)
        kit.s.collection.objects.link(e)
        b = set(ly.objects)
        kit.place, kit.group = "maks", f"Golova m{k}"
        golova13(R13 / f"gm{k}.npz", np.array(H0), "maks", mokr=0.25)
        flush()
        G[k] = (e, [o for o in ly.objects if o not in b])
        for o in G[k][1]:
            if o.parent is None:
                o.parent = e
    return F, HH, G, H0.inverted()


def scena_r(kd=range(int(DLR * FPS))):
    stage("0e1836", 0.55, 0.55)
    s = kit.s
    s.cycles.transparent_max_bounces, s.cycles.max_bounces = 20, 8
    materialy()
    d = ulica(110, -40)
    otsvet(0.8)
    salon()
    # капли на боковом стекле за ним
    r = random.Random(5)
    kit.place, kit.group = "mash", "Kapli okna"
    for _ in range(150):
        z = r.uniform(0.92, 1.34)
        kaplya(LIB["kapli"], (0.775 - 0.36 * (z - 0.9), r.uniform(-0.95, 0.33), z), (-1, 0, -0.33), r.choice([0.0014, 0.0022, 0.003, 0.0042]), r.uniform(1.0, 1.8))
    for o in flush():
        o.visible_shadow = False
    F, HH, G, iH = maks_(sorted({faza_(i / FPS) for i in kd}), sorted({rot(i / FPS) for i in kd}))
    n = int(DLR * FPS)
    edet(d, lambda t: (0, 11.0 * (t + 1.2), 0), n)
    area("Pribor", (0.42, -0.72, 0.86), (0.42, -0.05, 1.12), "ffcf9a", 1.5, 0.30, 0.10, "mash")
    area("Krasn", (0.05, -0.62, 0.72), (0.40, -0.2, 0.95), "ff3a2a", 0.9, 0.12, 0.06, "mash")
    area("Ulica okno", (1.5, 0.35, 1.45), (0.40, -0.05, 1.10), "9ab4ff", 30, 0.7, 0.7, "mash", spread=80)
    area("Nebo", (0, 0, 14), (0, 0, 0), "6f8cff", 500, 14, 24, "ulica")
    fon = area("Fonar mimo", (1.6, -3, 2.3), (0.42, -0.2, 1.1), "ffa95a", 90, 0.35, 0.35, "mash")
    fon.data.spread = radians(100)
    s.render.use_motion_blur, s.render.motion_blur_shutter = True, 0.45

    def shag(i):
        t = i / FPS
        k = faza_(t)
        # после третьего удара наваливается на руль и орёт дальше
        for q, ob in F.items():
            for o in ob:
                o.hide_render = q != k
        kach = Matrix.Translation(HH[k].translation) @ Euler((radians(2.5 * sin(9 * t)), radians(2.0 * sin(6.1 * t + 1)), radians(5 * sin(4.3 * t)))).to_matrix().to_4x4() @ Matrix.Translation(-HH[k].translation)
        q = rot(t)
        for j, (e, ob) in G.items():
            e.matrix_world = kach @ HH[k] @ iH
            for o in ob:
                o.hide_render = j != q
        u = min((t - x for x in UD if t >= x), default=9)
        udar = math.exp(-u * 9) * sin(u * 55)
        s.frame_set(i)
        # фонари по очереди освещают его сбоку
        ph = (t * 11.0 / 17 + 0.35) % 1.0
        fon.location = (1.7, -4 + 8 * ph, 2.3)
        fon.data.energy = 130 * math.exp(-(((ph - 0.45) / 0.16) ** 2))
        k = t / DLR
        e = Vector((-0.50 + 0.05 * k, -0.93 + 0.04 * k, 1.06)) + tryas(t) * 1.6 + Vector((0, 0, 0.006 * udar))
        camera(e, (0.40, -0.305, 0.955 + 0.004 * udar), 53 - 3 * k, 1.2 * sin(1.7 * t), 4.0, 1.08)

    return shag


if __name__ == "__main__":
    a = sys.argv[sys.argv.index("--") + 1 :]
    sh = int(a[6]) if len(a) > 6 else 1
    _kadry(lambda: scena_r(range(int(a[2]), int(a[3]), sh)), a[1], int(a[2]), int(a[3]), int(a[4]), int(a[5]), sh)

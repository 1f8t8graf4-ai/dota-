"""Клуб в реалистичной рисовке. blender -b --python klub13.py -- выход план ширина лучи
Пол 0, столик 0,68 м, Вадим напротив зрителя, за диваном большой полный зал."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from golova13 import *
from stakan13 import *

ZT = 0.68
ST, RT = (-0.02, -0.06), 0.42
SG = (-0.045, 0.135)  # стакан Вадима
T_ = "d59c78"


def materialy():
    L = lib()
    lib2()
    stekla()
    vlaga()
    a = lambda n, **k: L.__setitem__(n, M(n, **k))
    a("lak", c="2a0f0a", key="rosewood_veneer_02", rep=0.8, grain=1.5, r=(0.25, 0.45), bump=0.25, coat=1.0, coatr=0.03, smudge=0.06)
    a("sukno", c="15294f", key="poly_wool_herringbone", rep=0.075, grain=0.8, r=(0.60, 0.88), bump=1.3, sheen=0.22, sheenr=0.4, spec=0.35, coat=0.03, coatr=0.35)
    a("rubaha", c="ccd4de", key="cotton_jersey", rep=0.06, grain=0.12, r=(0.45, 0.7), bump=0.5, sss=0.05)
    a("galstuk", c="6d1220", key="crepe_satin", rep=0.05, grain=0.5, r=(0.28, 0.46), bump=0.7, sheen=0.2)
    a("pug", c="101828", rough=0.25)
    a("nogot", c="dfae98", rough=0.28, sss=0.1, coat=0.3)
    a("barhat", c="3d0f1c", key="velour_velvet", rep=0.24, grain=0.6, r=(0.7, 0.95), bump=0.6, sheen=1.0, sheenr=0.30, spec=0.12)
    a("stena", c="1a1216", key="smoked_walnut_veneer", rep=1.6, r=(0.4, 0.7))
    a("pol", c="1a0f0b", key="herringbone_parquet", rep=2.2, grain=1.1, r=(0.12, 0.32), coat=0.6, coatr=0.08)
    a("rukav voda", c="ffffff", rough=0.0, trans=1.0, ior=1.33)
    return L


def gosti(mesta):
    """Гости: 8 сеток, расставленных копиями. mesta — (номер, x, y, поворот)."""
    D = np.load(R13 / "gosti.npz")
    C = D["mats"]
    ms = {}
    me = {}
    for i, x, y, a, z in mesta:
        i %= int(D["n"])
        if i not in me:
            g = D[f"g{i}"]
            u = np.unique(g)
            for q in u:
                if q not in ms:
                    r, gg, b = [int(v) for v in C[q]]
                    ms[q] = M(f"gost {q}", c="%02x%02x%02x" % (r, gg, b), rough=0.6, sheen=0.1)
            o = setka(f"Gost {i}", [ms[q] for q in u], D[f"v{i}"], D[f"t{i}"], None, "zal")
            o.data.polygons.foreach_set("material_index", np.searchsorted(u, g).astype("i4"))
            me[i] = o.data
            o.location, o.rotation_euler = (x, y, z), (0, 0, a)
        else:
            o = obj(f"Gost {i}", me[i], "zal")
            o.location, o.rotation_euler = (x, y, z), (0, 0, a)


def lyustra(x, y, z, R=0.9, n=16, rows=3, power=60):
    """Ярусная люстра: кольца латуни, хрустальные подвески, тёплые огни."""
    L = LIB
    kit.group = "Lyustra"
    gl = LIB.get("ogon") or LIB.setdefault("ogon", glowing("ogon", "ffc27a", 60, 26))
    for k in range(rows):
        r, zz = R * (1 - 0.27 * k), z + 0.34 * k
        pipe(L["brass polished"], [(x + r * cos(2 * pi * i / 64), y + r * sin(2 * pi * i / 64), zz) for i in range(64)], 0.016, 8, True)
        m = int(n * (1 - 0.25 * k))
        for i in range(m):
            a = 2 * pi * i / m + k * 0.2
            bead(gl, x + r * cos(a), y + r * sin(a), zz + 0.09, 0.030, 10)
            pipe(L["brass"], [(x + r * cos(a), y + r * sin(a), zz), (x + r * cos(a), y + r * sin(a), zz + 0.06)], 0.010, 6)
            for d in (0.09, 0.17):
                bead(L["crystal"], x + r * cos(a), y + r * sin(a), zz - d, 0.022, 8)
    pipe(L["brass"], [(x, y, z), (x, y, z + 3.2)], 0.018, 8)
    for a in (0, 2.1, 4.2):
        pipe(L["brass"], [(x + R * cos(a), y + R * sin(a), z), (x, y, z + 1.3)], 0.006, 6)
    point("Lyustra", (x, y, z - 0.25), "ffb868", power, 0.35, "zal")


def stolik_zal(x, y, s=0):
    L = LIB
    kit.group = "Stolik zal"
    lathe(L["lak"], x, y, 0, [(0, 0), (0, 0.22), (0.02, 0.22), (0.03, 0.05), (0.70, 0.04), (0.72, 0.45), (0.75, 0.46), (0.76, 0.45), (0.76, 0)], 40)
    q = LIB.get("abazhur") or LIB.setdefault("abazhur", glowing("abazhur", "ffb060", 14, 7))
    lathe(L["brass"], x, y, 0.76, [(0, 0), (0, 0.05), (0.012, 0.05), (0.02, 0.012), (0.20, 0.010)], 16)
    lathe(q, x, y, 0.94, [(0, 0.10), (0.15, 0.065)], 24)
    point("Stolik", (x, y, 1.02), "ffb060", 9, 0.06, "zal")
    for a in (0.6, 2.4, 4.4):
        bx, by = x + 0.28 * cos(a + s), y + 0.28 * sin(a + s)
        lathe(L["crystal"], bx, by, 0.76, [(0, 0.03), (0.004, 0.03), (0.01, 0.004), (0.09, 0.004), (0.12, 0.032), (0.19, 0.030)], 16)


def zal():
    """Большой зал в два этажа: бар во всю стену, балкон, колонны, люстры, столики с гостями."""
    L = LIB
    kit.place = "zal"
    kit.group = "Zal"
    box(L["pol"], 0, 8, -0.02, 26, 22, 0.04, 0)
    box(L["stena"], 0, 17.2, 4, 26, 0.3, 8.4, 0)
    for q in (-1, 1):
        box(L["stena"], q * 10.5, 8, 4, 0.3, 22, 8.4, 0)
    box(L["stena"], 0, 8, 8.2, 26, 22, 0.2, 0)
    # бар: подсвеченные полки во всю ширину
    pol = glowing("polka", "ffa24a", 16, 9)
    zad = LIB["zadnik"] = glowing("zadnik", "a8501a", 0.30, 0.30)
    box(L["ebony"], 0, 14.2, 0.55, 11, 0.8, 1.10, 0.02)
    box(L["brass polished"], 0, 13.78, 1.10, 11.1, 0.06, 0.05, 0.01)
    card("Zadnik", zad, [(-5.4, 16.9, 0.9), (5.4, 16.9, 0.9), (5.4, 16.9, 3.55), (-5.4, 16.9, 3.55)], "zal")
    r = random.Random(4)
    cv = []
    for i, (c, e) in enumerate((("d9862c", 1.5), ("5d7f2e", 0.9), ("f0d9a8", 1.5), ("7c2415", 0.8), ("b25d1a", 1.3), ("e8c070", 1.6), ("2e5a50", 0.8), ("20120c", 0.1), ("f4e6cc", 1.0))):
        L[f"but{i}"] = M(f"but{i}", c=c, rough=0.08, emit=e * 0.42, coat=0.5)
        cv.append(f"but{i}")
    for i, z in enumerate((1.25, 1.85, 2.45, 3.05)):
        box(L["walnut"], 0, 16.6, z, 10.8, 0.34, 0.03, 0.002)
        box(pol, 0, 16.42, z - 0.022, 10.8, 0.012, 0.016, 0)
        x = -5.3
        kit.group = "Butylki"
        while x < 5.3:
            h, w = r.uniform(0.32, 0.50), r.uniform(0.048, 0.075)
            lathe(L[r.choice(cv)], x, 16.58 + r.uniform(-0.05, 0.05), z + 0.015, [(0, 0), (0, w), (h * 0.58, w), (h * 0.72, w * 0.38), (h, w * 0.34), (h, 0)], 12)
            x += w * 2 + r.uniform(0.01, 0.045)
        kit.group = "Zal"
    for q in range(-2, 3):
        area("Bar", (q * 2.2, 16.2, 3.4), (q * 2.2, 14.0, 0.8), "ffa24a", 90, 2.0, 0.2, "zal")
    # колонны и балкон
    for q in (-1, 1):
        for y in (4.6, 9.0, 13.4):
            box(L["walnut"], q * 6.0, y, 4, 0.55, 0.55, 8.2, 0.03)
            for k in (-0.2, 0.2):
                box(L["brass"], q * 6.0 + k, y - 0.285, 4, 0.02, 0.012, 8.0, 0.002)
        box(L["walnut"], q * 8.2, 9, 3.75, 4.4, 16, 0.30, 0.02)
        for y in np.arange(2.0, 16.6, 0.22):
            pipe(L["brass"], [(q * 6.1, y, 3.9), (q * 6.1, y, 4.85)], 0.012, 6)
        pipe(L["brass polished"], [(q * 6.1, 1.5, 4.88), (q * 6.1, 16.8, 4.88)], 0.035, 10)
        for y in (3.4, 6.2, 9.0, 11.8, 14.4):
            st = LIB.get("bra") or LIB.setdefault("bra", glowing("bra", "ffb86a", 16, 8))
            lathe(st, q * 6.35, y, 4.95, [(0, 0.08), (0.20, 0.055)], 16)
            point("Balkon", (q * 6.8, y, 5.1), "ffab5c", 14, 0.1, "zal")
            area("Pod balkonom", (q * 7.6, y, 3.55), (q * 7.6, y, 0), "ff9a4a" if q < 0 else "8a5cff", 26, 1.0, 0.6, "zal")
    # портал с портьерами над баром и вывеска светом
    box(L["brass polished"], 0, 16.9, 3.75, 11.2, 0.10, 0.08, 0.02)
    for i in range(24):
        bead(LIB["ogon"] if "ogon" in LIB else LIB.setdefault("ogon", glowing("ogon", "ffc27a", 60, 26)), -5.4 + i * 10.8 / 23, 16.8, 3.92, 0.045, 10)
    # верх зала: портьера складками над баром, свет снизу, потолок с балками и точками света
    port = L.setdefault("portera", M("portera", c="7a1622", rough=0.75, sheen=0.5))
    sheet("Portera", port, lambda u, v: (-6.0 + 12 * u, 16.95 + 0.13 * sin(u * 2 * pi * 34) + 0.05 * sin(u * 2 * pi * 13 + 1), 4.0 + 4.1 * v), 900, 2, where="zal")
    for q in range(-3, 4):
        area("Rampa", (q * 1.75, 16.35, 4.05), (q * 1.75, 17.0, 6.4), "ff9a52", 62, 0.5, 0.25, "zal", spread=120)
    for y in np.arange(1.0, 16.5, 2.2):
        box(L["walnut"], 0, y, 7.98, 21, 0.24, 0.30, 0.02)
    tch = glowing("tochki", "ffc98a", 42, 20)
    for y in np.arange(2.1, 16.5, 2.2):
        for x in np.arange(-5.25, 5.3, 1.5):
            lathe(tch, x, y, 8.07, [(0, 0.075), (0.02, 0.07), (0.02, 0)], 14)
    flush()
    lyustra(-1.75, 7.4, 2.42, 0.85, 18)
    lyustra(1.60, 6.2, 2.25, 0.66, 14, 3, 40)
    lyustra(0.5, 12.0, 3.7, 1.2, 22)
    r = random.Random(9)
    mst = []
    for x, y in ((-2.0, 3.9), (1.5, 4.1), (-3.8, 5.6), (3.6, 6.2), (-0.4, 6.4), (-2.3, 8.6), (2.0, 8.8), (4.6, 9.6), (-4.6, 10.4), (0.1, 10.8)):
        stolik_zal(x, y, r.random() * 6)
        a0 = r.random() * 6
        for k in range(3):
            a = a0 + k * 2.09 + r.uniform(-0.25, 0.25)
            i = r.choice([0, 1, 2, 4, 5, 6])
            mst.append((i, x + 0.86 * cos(a), y + 0.86 * sin(a), a + pi / 2, 0))
    for x in (-4.4, -3.5, -2.2, -1.5, -0.3, 0.9, 1.6, 2.9, 3.6, 4.7):  # у стойки
        mst.append((r.choice([3, 7]), x, 13.2 + r.uniform(-0.3, 0.1), pi * 0 + r.uniform(-0.9, 0.9), 0))
    for q in (-1, 1):
        for y in (4.5, 7.4, 10.2, 12.7):
            mst.append((r.choice([3, 7]), q * 6.45, y + r.uniform(-0.4, 0.4), q * pi / 2 + r.uniform(-0.4, 0.4), 3.9))
    flush()
    gosti(mst)
    for x, y, c, e in ((-5.0, 3.0, "8a4cff", 260), (5.4, 4.0, "ff3f8a", 260), (5.2, 11.0, "3f7dff", 200)):
        area("Pyatno", (x, y, 5.6), (x * 0.3, y + 4, 0.8), c, e, 0.8, 0.8, "zal", spread=80)


def divan():
    """Полукруглый диван: каретная стяжка, латунный кант, лампа на полке за спинкой."""
    L = LIB
    kit.place = "divan"
    kit.group = "Divan"
    w, h0, h1 = 3.0, 0.42, 1.03

    def surf(u, v):
        k = 2 * u - 1
        x = k * w / 2
        y = 1.02 - 0.42 * abs(k) ** 2.4 + 0.10 * v
        z = h0 + (h1 - h0) * v
        n = Vector((0.75 * k * abs(k) ** 1.0, -1, 0.10)).normalized()
        return Vector((x, y, z)), n

    tufted("Spinka", L["barhat"], w, h1 - h0, 15, 5, surf, puff=0.036, nu=620, nv=160, seed=6, button=L["barhat"], br=0.010)
    rail = [surf(i / 60, 1)[0] + Vector((0, 0.035, 0.016)) for i in range(61)]
    pipe(L["barhat"], rail, 0.042, 16)
    pipe(L["brass polished"], [p + Vector((0, 0.05, 0.050)) for p in rail], 0.009, 12)
    box(L["barhat"], 0, 0.62, 0.40, 2.6, 0.66, 0.16, 0.05)
    box(L["walnut"], 0, 1.36, 0.98, 3.4, 0.30, 0.04, 0.006)
    box(L["ebony"], 0, 1.36, 0.48, 3.3, 0.26, 0.96, 0.006)
    flush()
    pleated_lamp(-0.62, 1.36, 1.0, 1.15, "lampa", 1.1)
    flush()


def svet_stola():
    """Мягкий свет сверху показывает дерево под лаком; сам в лаке не виден."""
    o = area("Stol sverhu", (-0.15, -0.35, 2.3), (0, -0.05, ZT), "ffc890", 16, 0.7, 0.7, "stol", gloss=False, spread=60)
    c = bpy.data.collections.new("svet na stol")
    for n in ("stol", "stakan"):
        c.children.link(layer(n))
    o.light_linking.receiver_collection = c


def tolko_vadim():
    """Свет на человека не отражается белыми плитами в лаке стола."""
    c = bpy.data.collections.new("svet na vadima")
    for n in ("vadim", "divan", "stakan"):
        c.children.link(layer(n))
    for n in ("Lico", "Lico2", "Kontur", "Svet volos", "Blik", "Teplo", "Holod"):
        bpy.data.objects[n].light_linking.receiver_collection = c


def stol():
    L = LIB
    kit.place = "stol"
    kit.group = "Stol"
    x, y = ST
    lathe(L["lak"], x, y, ZT, [(-0.034, 0), (-0.034, RT - 0.02), (-0.031, RT - 0.008), (-0.024, RT - 0.001), (-0.016, RT), (-0.008, RT - 0.001), (-0.0025, RT - 0.005), (0, RT - 0.012), (0, 0)], 160)
    pipe(L["brass polished"], [(x + (RT + 0.001) * cos(2 * pi * i / 160), y + (RT + 0.001) * sin(2 * pi * i / 160), ZT - 0.016) for i in range(160)], 0.0045, 10, True)
    lathe(L["brass aged"], x, y, 0, [(0, 0), (0, 0.22), (0.015, 0.22), (0.03, 0.06), (0.60, 0.045), (0.645, 0.12), (0.646, 0)], 64)
    flush()


def vadim(f="vadim0.npz", g="gv.npz", kap=True):
    L = LIB
    kit.place = "vadim"
    mats = {"kozha": kozha("sheya", T_), "kist": kozha("kist", "cb9370"), "nogot": L["nogot"], "tkan": L["sukno"], "rub": L["rubaha"], "gal": L["galstuk"], "pug": L["pug"]}
    vyr = [(-7.2, -6), (-7.8, 2), (-8.0, 8), (-5.4, 15), (0, 26.6), (5.4, 15), (8.0, 8), (7.8, 2), (7.2, -6)]
    c = Chel(R13 / f, mats, where="vadim", V_=vyr, golova=False)
    kit.place = "vadim"
    golova13(R13 / g, c.H, "vadim")
    if kap:
        kapli_lica(c, R13 / g)
    for o in flush():
        if "vlaga" in o.name:
            o.visible_shadow = False
    return c


def kapli_lica(c, g, n=70, seed=5):
    """Дождь на лице: мелкие капли, несколько крупных и дорожки вниз."""
    r = random.Random(seed)
    m = LIB["vlaga"]
    me = next(o for o in layer("vadim").objects if o.name.startswith("Golova kozha")).data
    D = np.load(g, allow_pickle=True)
    V = D["v0"]
    ok = np.nonzero((V[:, 2] > 14) & (D["vol"] < 0.03) & (V[:, 1] > -66) & (V[:, 1] < 90) & (np.hypot((np.abs(V[:, 0]) - 30) / 19, (V[:, 1]) / 12) > 1))[0]
    kit.group = "Kapli lica"
    for i in range(n):
        j = int(r.choice(ok))
        p, q = me.vertices[j].co, me.vertices[j].normal
        q = q if q.y < 0.2 else -q
        kaplya(m, p, q, r.choice([0.0007, 0.0009, 0.0011, 0.0014, 0.0019]), r.uniform(1.0, 1.6))
    # капли на костюме
    kit.group = "Kapli kostyum"
    me = c.pid.data
    N_ = len(me.vertices)
    k = 0
    while k < 260:
        j = r.randrange(N_)
        p, q = me.vertices[j].co, me.vertices[j].normal
        if q.y < 0.1 and p.z > 0.85:
            kaplya(m, p, q, r.choice([0.0008, 0.0011, 0.0015]), 1.15)
            k += 1


def luzha():
    """Вода с рукава на лаке и капля в полёте."""
    kit.place = "stakan"
    kit.group = "Voda"
    r = random.Random(3)
    m = LIB["vlaga"]
    for i in range(46):
        a, d = r.uniform(0, 6.28), abs(r.gauss(0, 0.05))
        x, y = -0.215 + d * cos(a) * 1.3, 0.075 + d * sin(a)
        if hypot(x - ST[0], y - ST[1]) > RT - 0.02 or hypot(x - SG[0], y - SG[1]) < 0.06:
            continue
        rr = r.choice([0.0012, 0.0018, 0.0026, 0.0040, 0.0058])
        lathe(m, x, y, ZT, [(0, rr), (rr * 0.18, rr * 0.93), (rr * 0.30, rr * 0.68), (rr * 0.36, rr * 0.3), (rr * 0.37, 0)], 20, r.uniform(0.9, 1.25), 1)


def svet(karta=0.11):
    """Тёплый большой источник сзади слева, холодная полоса сзади справа, мягкий прохладный свет на лицо."""
    area("Teplo", (-0.85, 1.05, 1.45), (SG[0], SG[1], ZT + 0.05), "ffb066", 8, 0.60, 0.90, "teplo")
    area("Holod", (0.62, 0.95, 1.25), (SG[0], SG[1], ZT + 0.05), "8fb8ff", 7, 0.08, 0.55, "holod")
    area("Lico", (0.95, -0.75, 1.55), (0.03, 0.45, 1.18), "9dbcff", 3.6, 0.7, 0.7, "lico", spread=110)
    area("Lico2", (-0.80, -0.42, 1.62), (0.03, 0.45, 1.16), "ffbe84", 9, 0.45, 0.6, "lico", spread=70)
    # светлая карта за стаканом: видна только сквозь стекло и напиток, как в съёмке бокалов
    k = area("Karta", (SG[0] + 0.012, SG[1] + 0.085, ZT + 0.052), (SG[0], SG[1] - 0.5, ZT + 0.05), "ffae48", karta, 0.085, 0.075, "teplo")
    k.visible_diffuse = k.visible_glossy = k.visible_volume_scatter = False
    area("Blik", (0.10, -1.30, 2.35), (0.03, 0.45, 1.2), "dfe8ff", 0.8, 0.22, 0.22, "lico", spread=60)
    area("Kontur", (0.95, 1.25, 1.95), (0.05, 0.5, 1.2), "6f9cff", 34, 0.35, 0.9, "holod", spread=90)
    area("Svet volos", (-0.25, 1.05, 2.15), (0.03, 0.5, 1.35), "ffbf80", 5, 0.5, 0.3, "teplo", spread=90)


PLAN = dict(
    obsch=((0.085, -1.36, 1.235), (0.000, 0.50, 0.812), 43.5, 2.2, 1.86),
    stakan=((0.055, -0.40, 0.815), (-0.045, 0.30, 0.775), 27, 4.0, 0.545),
    glaza=((0.03, -0.42, 1.12), (0.03, 0.5, 1.185), 24, 2.4, 0.86),
)


def scena(plan="obsch", chto="vse"):
    stage("0a0d1a", 0.10)
    kit.s.cycles.transparent_max_bounces = 24
    kit.s.cycles.transmission_bounces = 14
    kit.s.cycles.max_bounces = 16
    materialy()
    if chto == "vse":
        zal()
    divan()
    stol()
    kit.place = "stakan"
    z = podstavka(*SG, ZT)
    stakan(*SG, z)
    vadim()
    luzha()
    flush()
    svet(0.030 if plan == "obsch" else 0.045)
    tolko_vadim()
    svet_stola()
    e, t, fov, fs, fo = PLAN[plan]
    camera(e, t, fov, 0, fs, fo)


if __name__ == "__main__":
    a = sys.argv[sys.argv.index("--") + 1 :]
    scena(a[1], a[4] if len(a) > 4 else "vse")
    preview(a[0], int(a[2]), int(a[3]))

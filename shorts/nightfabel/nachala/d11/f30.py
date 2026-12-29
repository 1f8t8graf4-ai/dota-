"""Финал, кадры 30–33. «Темнота. Потом небо. Ты живой.» «И где-то в мусоре звонит телефон: „Это Юля. Я в полиции. Заберёшь меня?“» «Буду». — «Правда?» «Тебя зовут Макс Андреев. Это „Духless“».
Чёрный кадр → пакет соскальзывает, рассветное небо → горы мусора и щит → светится пакет → телефон с трещиной на ладони → ботинок ступает с мусора на асфальт → дорога к городу, фигура со спины, название."""
from f26 import *
from f26 import _E as E26
from f12 import _Q as DV
from f20 import _Q as B20
import f02, f12, f26, nebo11, mir, copy, p21, begun11 as Bg, nogi11 as N11, musor as Mu

TA, TB, TC, DUR = 2.00, 6.80, 9.00, 12.20  # звонок; ботинок; дорога и название
SOSK, VSTAL, VNIZ30, PRIN = 0.50, 1.10, 3.45, 4.00  # пакет соскользнул; поднялись; взгляд на телефон; палец принял
_Z = {}
GRUNT = mat2("e0b8a8", "94748c", "3c3458", "181428", "ffe8d0", "9c7c90", hard=0, hiw=0.1, line=0.0, tex=1)
ASFU = mat2("c8b0c4", "846c94", "342c54", "141028", "fff0e0", "a88098", hard=0, hiw=0.6, line=0.0, tex=1)
HOLM = mat2("8c7898", "5c4c74", "2c2448", "120e24", "ffc8a8", "705c84", hard=0, hiw=0.2, line=0.15)
SCHIT = mat2("ffffff", "d8c0c8", "78648c", "1c1830", "ffffff", "b8a0b4", tex=1, hard=0, hiw=0.1, line=0.45)
NOGI30 = mat2("806878", "50425c", "241c34", "0c0a18", "ffd8b8", "605070", hard=0, hiw=0.4, line=0.45)
GOR = [mat2(a, b, d, "2c1c48", "ffd8c0", b, hard=0, hiw=0.2, line=0.0) for a, b, d in (("a878a0", "7c5490", "54387c"), ("946c9c", "6c4888", "483074"), ("b8849c", "8c5c90", "5c3c7c"))]
OKG = lum("ffe0a0", 0.4)
GLIN = mat2("c4a0a8", "8c6c88", "44345c", "1c142c", "ffe0d0", "987894", hard=0, hiw=0.1, line=0.0)
KROSH = [mat2(a, b, d, "1c1430", "ffffff", b, hard=0, hiw=0.2, line=0.2) for a, b, d in (("f0e4e0", "b8a0b0", "5c4c70"), ("8ca0e0", "5c68a8", "2c3064"), ("5cc0a0", "3c8478", "1c4050"), ("f0b060", "b87448", "5c3440"), ("e87c84", "a84c64", "542844"))]
KRYSH = mat2("ffffff", "d0b8c0", "6c5480", "2c1c3c", "ffffff", "b098ac", tex=1, hard=0, hiw=0.2, line=0.3)
BRUR = mat2("5c5c94", "3c3868", "1c1a3c", "0a0a1c", "ffc8b0", "4c4478", hard=0, hiw=0.25, line=0.4)
SVET = [mat2(a, b, d, "2c1030", "fff0f8", b, hard=0, hiw=0.8, line=0.8, emit=e) for a, b, d, e in (("5c4c9c", "3c2c70", "1c1440", 0.0), ("ff8cc0", "c04c8c", "5c1c5c", 0.0), ("ffb8d8", "f068a4", "8c2c74", 0.0))]


def grunt(c):
    """Земля полигона 6 × 6: глина, мусорная крошка."""
    c.drawRect(skia.Rect.MakeWH(6, 6), pt("a08c94"))
    q = rnd(31)
    for _ in range(60):
        x, y, r = q.uniform(0, 6), q.uniform(0, 6), q.uniform(0.15, 0.7)
        c.drawPath(ell(x, y, r, r * q.uniform(0.3, 0.8)), pt("746478" if q.random() < 0.6 else "b8a09c", 0.4, blur=0.06))
    for _ in range(1500):
        x, y, r = q.uniform(0, 6), q.uniform(0, 6), q.uniform(0.008, 0.045)
        k = ("e8dcd8", "8c98d0", "58b094", "e09c50", "d86c74", "54465c")[int(q.integers(6))]
        c.save(), c.translate(x, y), c.rotate(q.uniform(0, 180)), c.drawRect(skia.Rect.MakeXYWH(-r, -r * 0.5, 2 * r, r), pt(k, q.uniform(0.4, 0.95))), c.restore()


def doroga30(c):
    """Дорога 6 × 12: мокрый асфальт, прерывистая посередине, края."""
    c.drawRect(skia.Rect.MakeWH(6, 12), pt("8c84a0"))
    q = rnd(32)
    for x, y, r, e in q.random((5200, 4)):
        c.drawCircle(6 * x, 12 * y, 0.006 + 0.012 * r, pt("b8b0c8" if e > 0.6 else "5c5478", 0.35))
    for _ in range(24):
        x, y, r = q.uniform(0, 6), q.uniform(0, 12), q.uniform(0.2, 0.9)
        c.drawPath(ell(x, y, r * 0.6, r), pt("e8b8a8", 0.22, blur=0.10))
    for y in (1.2, 7.2):
        c.drawPath(rr(2.93, y, 0.14, 3.2, 0.03), pt("fff4e8", 0.92))
    for x in (0.22, 5.68):
        c.drawRect(skia.Rect.MakeXYWH(x, 0, 0.10, 12), pt("fff4e8", 0.75))


def schit30(c):
    """Щит 10 × 5: тот же посёлок, что обещали в первой части."""
    c.drawRect(skia.Rect.MakeWH(10, 5), pt(sh=lin(0, 0, 0, 5, ["ffe070", "ffb83c"])))
    c.drawRect(skia.Rect.MakeXYWH(0.16, 0.16, 9.68, 4.68), pt("2c2048", 1, 0.10))
    for s, y, h in (("ЗДЕСЬ БУДЕТ", 0.95, 0.86), ("ПОСЁЛОК", 2.28, 1.50), ("ДЛЯ МИЛЛИОНЕРОВ", 3.92, 1.0)):
        lab(c, s, 5, y, h * min(1, 9.0 / lwid(s, h, BLACK())), BLACK(), pt("c42848" if y > 3 else "2c2048"))


def picca(c):
    """Крышка коробки из-под пиццы."""
    c.drawRect(skia.Rect.MakeWH(1, 1), pt("f4e4d0")), c.drawRect(skia.Rect.MakeXYWH(0.04, 0.04, 0.92, 0.92), pt("d8433c", 1, 0.025))
    c.drawCircle(0.5, 0.40, 0.25, pt("d8433c")), c.drawCircle(0.5, 0.40, 0.205, pt("ffc858"))
    for x, y in ((0.42, 0.32), (0.58, 0.36), (0.47, 0.49), (0.60, 0.49), (0.37, 0.44)):
        c.drawCircle(x, y, 0.038, pt("c8342c"))
    lab(c, "ПИЦЦА", 0.5, 0.81, 0.17, BLACK(), pt("d8433c"))


def init():
    if "готово" in _Z:
        return
    f26.init(), f02.init(), p21.init()
    tx = Tex(3072, 3072)
    tx.add("грунт", 6, 6, grunt, 220), tx.add("дорога", 6, 12, doroga30, 180), tx.add("щит", 10, 5, schit30, 150), tx.add("пицца", 1, 1, picca, 400)
    p = copy.copy(E26["кузов"])
    q = Place(tx.done(), np.full((8, 8, 3), (120, 92, 116), "u1"), (-5, 5, 1.0), nebo11.vse()[1], np.array(f02._skp(), "f8"), L=(0.42, 0.80, 0.34), fog=(248, 170, 150, 16.0, 150.0, 0.85, 14.0), dark=0.55)
    q.tn = np.array([1.04, 0.86, 0.90, 1.0, 0.6])
    _Z["pl"] = q
    # холмы мусора: рельеф и мешки сверху
    rq = rnd(41)

    def holm(cx, cy, rx, ry, h, nb, seed, far=False):
        g = Geo()
        qq = rnd(seed)
        ph = qq.uniform(0, 2 * pi, 6)
        zf = lambda u, v: h * np.clip(1 - v ** 1.7, 0, 1) * (1 + 0.16 * np.sin(3 * u + ph[0]) + 0.10 * np.sin(5 * u + ph[1]) + 0.07 * np.sin(9 * u + 5 * v + ph[2]))
        grid(g, lambda u, v: (cx + rx * v * np.cos(2 * pi * u), cy + ry * v * np.sin(2 * pi * u), zf(2 * pi * u, v) - 0.05), 40, 14, HOLM, None, flip=True)
        L = [(g.done(), None)]
        for i in range(nb):
            a, v = qq.uniform(0, 2 * pi), sqrt_(qq.uniform(0.02, 1.0))
            if sin(a) > 0.55:
                continue
            r = qq.uniform(0.30, 0.48) * (1.5 if far else 1.0)
            b = Mu.bag(int(qq.integers(4)), int(qq.integers(4)), 28 if far else 44, 18 if far else 28) if False else _mesh(int(qq.integers(4)), int(qq.integers(4)), far)
            L.append((b, T_(cx + rx * v * cos(a), cy + ry * v * sin(a), float(zf(a, v)) + 0.32 * r) @ R_("z", qq.uniform(0, 360)) @ R_("x", qq.uniform(-26, 26)) @ S_(r)))
        return L

    A = holm(-3.1, 5.2, 2.6, 2.4, 1.9, 90, 1) + holm(3.5, 6.0, 2.7, 2.6, 2.3, 100, 2) + holm(0.2, 3.3, 2.6, 0.9, 0.35, 46, 3)
    _Z["горы"] = skleit(A)
    B = holm(-8, 17, 6, 4, 4.2, 90, 4, True) + holm(9, 19, 6.5, 4, 4.8, 90, 5, True)
    _Z["дальние"] = skleit(B)
    g = Geo()
    for i in range(-4, 4):  # ровная глина: рисунок на ней издали рябил полосами
        for j in range(-1, 8):
            g.face([(6 * i, 6 * j, 0), (6 * i + 6, 6 * j, 0), (6 * i + 6, 6 * j + 6, 0), (6 * i, 6 * j + 6, 0)], GLIN)
    qk = rnd(35)
    for _ in range(420):  # крошка мусора лежит вещами
        x, y, r = qk.uniform(-4.5, 4.5), qk.uniform(-0.2, 15.0) ** 1.0, qk.uniform(0.02, 0.07)
        g.box((x, y, 0.006), (2 * r, r * qk.uniform(0.6, 1.6), 0.012), KROSH[int(qk.integers(len(KROSH)))], M=T_(x, y, 0) @ R_("z", qk.uniform(0, 180)) @ T_(-x, -y, 0))
    _Z["земля"] = g.done()
    g = Geo()
    quad(g, (-3.0, 0, 0.0), (1, 0, 0), (0, 0, 1), 6.0, 3.0, SCHIT, tx.full("щит"))
    g.box((0, 0.10, 1.5), (6.1, 0.16, 3.1), NOGI30)
    for x in (-2.0, 2.0):
        rbox(g, (x, 0.22, -1.6), (0.20, 0.20, 6.4), 0.02, NOGI30, n=1)
        g.tube([(x, 0.3, 1.4), (x, 2.2, -4.0)], 0.07, NOGI30, 10)
    _Z["щит"] = g.done()
    g = Geo()
    for j in range(-2, 14):
        g.face([(-3, 12 * j, 0.012), (3, 12 * j, 0.012), (3, 12 * j + 12, 0.012), (-3, 12 * j + 12, 0.012)], ASFU, tx.full("дорога"))
    _Z["дорога"] = g.done()
    g = Geo()  # столбы вдоль дороги держат глубину
    for j in range(1, 9):
        for s in (-1, 1):
            y = 6 + 13 * j
            g.tube([(s * 4.0, y, 0), (s * 4.0, y, 6.2), (s * 3.6, y, 6.7), (s * 2.6, y, 6.8)], 0.06, NOGI30, 8)
    _Z["столбы"] = g.done()
    g = Geo()  # Москва на горизонте: силуэты в розовой дымке, кое-где окна
    qg = rnd(77)
    for i in range(46):
        x, y = -62 + 2.75 * i + qg.uniform(-0.8, 0.8), 92 + qg.uniform(-10, 16)
        w, h = qg.uniform(2.4, 5.2), qg.uniform(4.5, 11.0) * (1.0 + 0.5 * math.exp(-((x + 2) / 20) ** 2))
        g.box((x, y, h / 2), (w, 3.0, h), GOR[i % 3])
        for _ in range(int(h * 1.1)):
            g.box((x + qg.uniform(-0.40, 0.40) * w, y - 1.53, qg.uniform(0.15, 0.93) * h), (0.34, 0.02, 0.42), OKG)
    for x, y, w, h in ((-9.5, 88, 3.4, 23.0), (-5.6, 90, 3.0, 28.5), (-2.2, 87, 3.2, 20.5), (1.6, 91, 2.8, 25.0)):  # башни
        g.face([(x - w / 2, y, 0), (x + w / 2, y, 0), (x + w * 0.30, y, h), (x - w * 0.42, y, h * 0.93)], GOR[1])
        for _ in range(26):
            g.box((x + qg.uniform(-0.30, 0.30) * w, y - 0.05, qg.uniform(0.10, 0.86) * h), (0.30, 0.02, 0.40), OKG)
    for a, b, c0 in ((5.4, 0, 9.5), (3.4, 9.5, 14.0), (1.7, 14.0, 17.5)):  # высотка со шпилем
        g.box((17.0, 90, (b + c0) / 2), (a, 3, c0 - b), GOR[0])
    g.face([(16.4, 88.4, 17.5), (17.6, 88.4, 17.5), (17.0, 88.4, 25.0)], GOR[0])
    _Z["город"] = g.done()
    b = Mu.bag(1, 0)
    _Z["светится"] = [dict(b, G=np.where(np.asarray(b["G"]) == np.bincount(np.asarray(b["G"])).argmax(), m, np.asarray(b["G"])).astype(np.asarray(b["G"]).dtype)) for m in SVET]
    # мелочь под ногами
    g = Geo()
    g.lathe([(0, 0.004), (0.026, 0.0), (0.033, 0.012), (0.033, 0.108), (0.027, 0.121), (0, 0.114)], KEP, None, 40)
    g.lathe([(0.0334, 0.040), (0.0334, 0.080)], STAL_, None, 40)
    _Z["банка"] = g.done()
    g = Geo()
    g.lathe([(0, 0), (0.036, 0.0), (0.040, 0.008), (0.040, 0.17), (0.034, 0.20), (0.017, 0.245), (0.014, 0.30), (0.0165, 0.302), (0.0165, 0.318), (0, 0.32)], BAK, None, 40)
    g.lathe([(0.0408, 0.05), (0.0408, 0.135)], CLOCH[1], None, 40)
    _Z["бутылка"] = g.done()
    g = Geo()
    rbox(g, (0, 0, 0.022), (0.36, 0.36, 0.044), 0.006, CLOCH[0], n=2)
    quad(g, (-0.178, -0.178, 0.0455), (1, 0, 0), (0, 1, 0), 0.356, 0.356, KRYSH, tx.full("пицца"))
    _Z["коробка"] = g.done()
    _Z["готово"] = 1


sqrt_ = math.sqrt
_MB = {}


def _mesh(seed, m, far):
    """Мешок для кучи: та же форма, реже сетка."""
    k = seed, m, far
    if k not in _MB:
        old = Mu._M.pop(("bag", seed, m), None)
        _MB[k] = Mu.bag(seed, m, 36 if far else 60, 20 if far else 34)
        Mu._M.pop(("bag", seed, m), None)
        if old is not None:
            Mu._M[("bag", seed, m)] = old
    return _MB[k]


def ekran_yulya(n):
    def f(c):
        w, h = 390, 830
        g_ = n >= 0  # принят
        c.drawRect(skia.Rect.MakeWH(w, h), pt(sh=lin(0, 0, 0, h, ["ff8c9c", "b83c84", "3c1c5c"] if g_ else ["f8b43c", "d85c5c", "50205c"])))
        c.drawPath(ell(195, 235, 108, 108), pt("ffffff", 0.16)), c.drawPath(ell(195, 235, 88, 88), pt("fff0d8"))
        lab(c, "Ю", 195, 238, 100, BLACK(), pt("e05070"))
        lab(c, "ЮЛЯ", 195, 425, 118 * min(1, 300 / lwid("ЮЛЯ", 118, BLACK())), BLACK(), pt("ffffff"))
        lab(c, f"0:{int(max(n, 0)):02d}" if g_ else "звонит…", 195, 525, 46, BOLD(), pt("fff0e0"))
        if g_:
            for i in range(9):
                a = 12 + 46 * abs(sin(7.3 * n + i * 1.3) * sin(2.9 * n + i))
                c.drawPath(rr(75 + 28 * i, 640 - a / 2, 14, a, 7), pt("ffffff", 0.9))
            c.drawPath(ell(195, 742, 46, 46), pt("f04048"))
        else:
            for x, k in ((95, "f04048"), (295, "44c868")):
                c.drawPath(ell(x, 700, 58 + (5 * sin(16 * n) if x > 200 else 0), 58 + (5 * sin(16 * n) if x > 200 else 0)), pt(k))
            c.save(), c.translate(295, 702), c.rotate(-45)
            c.drawPath(rr(-30, -8, 60, 17, 8), pt("ffffff")), c.drawPath(rr(-30, -8, 17, 30, 6), pt("ffffff")), c.drawPath(rr(13, -8, 17, 30, 6), pt("ffffff")), c.restore()
        q = rnd(5)
        for i in range(9):  # те же трещины
            a = i * 0.70 + q.uniform(-0.2, 0.2)
            P = [(265, 330)]
            for _ in range(5):
                a += q.uniform(-0.35, 0.35)
                P.append((P[-1][0] + 105 * cos(a), P[-1][1] + 105 * sin(a)))
            c.drawPath(put_(P), pt("2c0c2c", 0.55, 5)), c.drawPath(put_(P), pt("ffffff", 0.75, 2.4))

    return Sa.telefon(f)


# ------------------------------------------------------------ 30–31: полигон и звонок
def s30(t):
    init()
    pl = _Z["pl"]
    a, b = io_(t, VSTAL, VSTAL + 0.85), io_(t, VNIZ30, VNIZ30 + 0.60)
    dy = 0.004 * sin(2.2 * t)
    E = vlerp(vlerp((0.0, 0.0, 0.95), (0.0, 0.0, 1.55), a), (0.0, 0.10, 1.50), b) + np.array([0, 0, dy])
    A = vlerp(vlerp((0.25, 2.2, 3.6), (0.05, 6.0, 2.10 - 1.55 * io_(t, 1.80, 2.45)), a), (0.0, 1.9, 1.02), b)
    v = (E, A, mix(mix(58.0, 52.0, a), 46.0, b), 3.0 * (1 - a))
    X, Y = Kucha(), Kucha()
    X.add(_Z["земля"], T_(0, 0, 0.010)).add(_Z["дальние"])
    Y.add(_Z["горы"]).add(_Z["щит"], T_(0.4, 13.0, 3.05) @ R_("z", 5))
    # светится пакет, под щитом
    zv = t > 1.9 and t < PRIN + 0.1
    dr = sin(95 * t) if zv and (t * 1.6) % 1.0 < 0.62 else 0.0
    k = 2 if dr and sin(95 * t) > -0.3 else (1 if zv else 0)
    pb = np.array([0.02, 2.75, 0.62])
    Y.add(_Z["светится"][k] if t > 1.3 else _Z["светится"][0], T_(pb[0] + 0.007 * dr, pb[1], pb[2]) @ R_("z", 25 + 0.8 * dr) @ S_(0.40))
    if zv:
        Y.light((pb[0], pb[1] - 0.62, pb[2] + 0.10), "ff8cc0", 1.0, 0.42 if k == 2 else 0.20)
    L = [Far((pl, X, v, ((0, 13, 3), 12.0)), soft=2.6 + 3.0 * b, dim=1.0), Near((pl, Y, v, ((0, 4.0, 1.0), 4.2)), line=0.006, key=651)]
    if t < SOSK + 0.75:  # пакет съезжает с лица
        u = in_(t, SOSK - 0.02, SOSK + 0.62, 1.8)
        Z = Kucha()
        d = un(A - E)
        p = E + d * 0.62 + np.array([0.72 * u, 0.05 * u, -0.10 * u + 0.02])
        Z.add(Mu.bag(2, 2), T_(*p) @ R_("y", 50 * u) @ R_("x", 60) @ S_(0.52))
        L.append(Near((pl, Z, v, (tuple(p), 0.7)), line=0.004, key=652))
    if b > 0.02:
        L += trubka(t, v, b)
    kino.look(vin=0.26, con=0.10, sat=1.08, bloom=0.26)
    return L


def trubka(t, v, b):
    """Телефон на ладони перед рассветом; большой палец другой руки принимает вызов."""
    pl = _Z["pl"]
    E, A = np.asarray(v[0], "f8"), np.asarray(v[1], "f8")
    vv = np.array([0.0, 0.10, 1.50])
    pod = 1 - io_(t, VNIZ30 + 0.10, VNIZ30 + 0.62)
    Mt = T_(*(vv + np.array([0.0, 0.330, -0.108 - 0.32 * pod + 0.0025 * sin(1.9 * t)]))) @ R_("z", -5) @ R_("x", -20) @ R_("y", -4 + 1.2 * sin(1.1 * t)) @ S_(1.30)
    F_, ruki = Kucha(), Kucha()
    F_.add(E26["телефон"], Mt)
    m = Obem("vadim", vv + np.array([0.0, -0.14, -0.30]), dict(open=0.5), fwd=(0, 1, 0), lean=4)
    m.tolko = True
    B = lambda x, y, z: (Mt @ np.array([x, y, z, 1.0]))[:3]
    up, bk = un(Mt[:3, 2]), un(Mt[:3, 1])
    m.ruka(1, B(-0.020, 0.026, -0.105), [("open2", 0.7), ("relax", 0.3)], un(up + 0.25 * np.array([1.0, 0, 0])), un(bk + 0.10 * up), None, (-0.8, -0.2, -0.6))
    q = io_(t, PRIN - 0.42, PRIN - 0.06) * (1 - io_(t, PRIN + 0.16, PRIN + 0.60))
    if q > 0.01:
        tip = B(0.022, -0.012 - 0.012 * (1 - gorb(t, PRIN - 0.10, PRIN + 0.20)), -0.054)
        W = tip + np.array([0.070, -0.120, -0.105]) + (1 - q) * np.array([0.22, -0.10, -0.24])
        m.ruka(-1, W, [("шаг1", 1.0)], un(tip - (tip + np.array([0.070, -0.120, -0.105]))), un(np.array([0.55, -0.35, 0.72])), None, (0.85, -0.2, -0.6))
    m.v_scenu(ruki)
    for Q in (F_, ruki):
        Q.light(tuple(B(0, -0.16, 0.02)), "ff9cc0", 0.40, 0.55), Q.light((0.6, 0.9, 1.9), "ffc090", 1.4, 0.55)
    Zh.vkl((), (), (Ob.MAT["maks"]["kist"],))
    pk = Ob.holst(pl)
    pk.tn = np.array([1.0, 0.92, 0.92, 1.0, 0.5])
    pk.L = np.array([0.40, -0.45, 0.72])
    c_ = (tuple(B(0, 0, 0)), 0.5)
    ek = lambda c, w_, k_, *_: Sa.na_ekran(c, w_, k_, Mt, 0.0735, 0.1565, 390, 830, ekran_yulya(t - PRIN))
    return [Near((pk, ruki, v, c_), line=0.004, key=653), Near((pk, F_, v, c_, None, ek), line=0.0025, key=654)]


# ------------------------------------------------------------ 32: с мусора на асфальт
STUP = TB + 1.72


def s32(t):
    """Тот же ракурс, что ботинок в луже: теперь он поднимается с мусора и ступает на дорогу к городу."""
    init()
    pl = _Z["pl"]
    n = t - TB
    q = io_(n, 0.6, 2.2)
    v = (np.array([0.0, -0.74 + 0.05 * q, 0.105 - 0.004 * gorb(t, STUP, STUP + 0.12)]), np.array([0.05, 1.0, 0.285]), 38.0, 0.0)
    X, Y = Kucha(), Kucha()
    X.add(_Z["земля"], T_(0, -14.2, 0.004)).add(_Z["дорога"], T_(0.55, 24.3, 0)).add(_Z["столбы"], T_(0.55, 0, 0)).add(_Z["город"]).add(_Z["дальние"], T_(-13, 2, 0))
    for i, (x, y, r, s, m) in enumerate(((-0.62, -0.02, 0.20, 0, 1), (0.66, 0.02, 0.22, 1, 3), (-0.42, 0.18, 0.10, 2, 0))):
        Y.add(Mu.bag(s, m), T_(x, y, 0.62 * r) @ R_("z", 70 * i) @ S_(r))
    Y.add(_Z["банка"], T_(0.29, -0.14, 0.033) @ R_("z", 40) @ R_("x", 90)).add(_Z["бутылка"], T_(-0.34, -0.26, 0.04) @ R_("z", 62) @ R_("x", 90)).add(_Z["коробка"], T_(-0.12, -0.08, 0.0) @ R_("z", 24))
    # нога: стоит на коробке, поднимается, ступает
    k = io_(t, TB + 0.74, STUP)
    F = vlerp((-0.10, -0.02, 0.046), (0.11, 0.44, 0.012), k) + np.array([0, 0, 0.20 * sin(pi * k) ** 1.15])
    nos = -24 * sin(pi * cl(k * 1.6)) * (k < 0.63) + 20 * io_(k, 0.55, 0.85) * (1 - io_(t, STUP - 0.03, STUP + 0.08))
    Mf = T_(*F) @ R_("z", -5) @ T_(0, 0.07, 0) @ R_("x", -nos + 0.0) @ T_(0, -0.07, 0)
    Y.add(DV["ботинок"], Mf)
    F2 = np.array([-0.235, 0.16, 0.012])
    Y.add(DV["ботинок"], T_(*F2) @ R_("z", 6))
    g = Geo()
    hp = vlerp((-0.10, -0.02, 1.02), (0.00, 0.22, 1.02), k)
    for M, h, b in ((Mf, hp, 0.13), (T_(*F2) @ R_("z", 6), hp + [-0.14, 0.02, 0], 0.05)):
        A = (M @ np.array([0, 0.036, 0.074, 1.0]))[:3]
        Kn = (h + A) / 2 + np.array([0, b * (0.5 + 1.0 * sin(pi * k)), 0.03])
        N11.shtanina(g, [tuple(h), tuple(mix(h, Kn, 0.5)), tuple(Kn + [0, 0, 0.03]), tuple(Kn + [0, 0, -0.06]), tuple((Kn + A) / 2), tuple(A)], BRUR, seed=int(b * 100))
    Y.add(g.done())
    Y.light((0.8, 0.9, 0.5), "ffb878", 1.3, 1.3), Y.light((-0.7, -0.6, 0.45), "b09cff", 1.1, 1.0), Y.light((0.45, -0.55, 0.4), "ffb890", 0.9, 0.8)
    kino.look(vin=0.26, con=0.12, sat=1.08, bloom=0.28)
    return [Far((pl, X, v, ((0, 14, 2), 16.0)), soft=0.8, dim=1.0), Near((pl, Y, v, ((0, 0.1, 0.3), 1.0)), line=0.004, key=661)]


# ------------------------------------------------------------ 33: дорога и название
NAZ = TC + 1.05


def s33(t):
    """Дорога к городу, фигура со спины уходит в рассвет; название стоит до конца."""
    init()
    pl = _Z["pl"]
    n = t - TC
    q = io_(n, 0.0, 1.6)
    v = (np.array([0.55, -3.0, mix(0.30, 1.75, q)]), np.array([0.55, 6.0, mix(0.75, 2.55, q)]), 46.0, 0.0)
    X = Kucha()
    X.add(_Z["земля"], T_(0, -14.2, 0.004)).add(_Z["дорога"], T_(0.55, 18.0, 0)).add(_Z["столбы"], T_(0.55, 0, 0)).add(_Z["город"]).add(_Z["дальние"], T_(-13, 2, 0))
    p = (0.35, 3.2 + 1.15 * n)

    def fig(c, w_=None, k_=None, *_):
        ph = 0.92 * n
        i = int(ph * 15) % 15  # пятнадцать положений на шаг
        d = 0.30  # против солнца: силуэт с тёплой кромкой
        c.saveLayer(None, skia.Paint(ColorFilter=skia.ColorFilters.Matrix([d * 0.5, d * 0.5, d * 0.2, 0, 0.10, d * 0.3, d * 0.5, d * 0.2, 0, 0.045, d * 0.3, d * 0.4, d * 0.6, 0, 0.16, 0, 0, 0, 1, 0])))
        Bg.postavit3(c, v, p, ("ф33", i, int(n * 7.5)), pl, lambda: Bg.Begun3(p, i / 15, beg=0.40, szadi=True), rost=1.75, ten=0.45, otr=0.30, temno=0.0)
        c.restore()

    def nadp(c, *_):
        k = back(t, NAZ, NAZ + 0.24, 1.3)
        if k > 0.02:
            c.save(), c.translate(540, 520), c.scale(k * (1 + 0.02 * io_(t, NAZ, DUR)), k * (1 + 0.02 * io_(t, NAZ, DUR)))
            p21.nazvanie(c, sv=min(1.0, k)), c.restore()
        j = io_(t, NAZ + 0.30, NAZ + 0.52)
        if j > 0.01:
            s_ = "По мотивам фильма «Духless» (2012)"
            h = 46 * min(1, 900 / lwid(s_, 46, BOLD()))
            lab(c, s_, 540, 668, h, BOLD(), pt("1c0c34", 0.85 * j, blur=9)), lab(c, s_, 540, 665, h, BOLD(), pt("ffffff", j))

    kino.look(vin=0.28, con=0.12, sat=1.10, bloom=0.30)
    return [Far((pl, X, v, ((0.5, 14, 2), 18.0)), soft=0.8, dim=1.0), fig, nadp]


s30.build = s32.build = s33.build = init
SHOTS = [(s30, 0.0, None), (s32, TB, None), (s33, TC, None)]
TITLES = []


def top(c, t):
    k = 1 - io_(t, SOSK - 0.10, SOSK + 0.12)
    if k > 0.01:
        c.drawPaint(pt("04040c", k))
    if TC - 0.05 < t < TC + 0.10:
        c.drawPaint(pt("fff0d8", 0.35 * (1 - abs(t - TC - 0.02) / 0.09)))

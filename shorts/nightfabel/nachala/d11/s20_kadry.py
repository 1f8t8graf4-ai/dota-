"""Сцена 20, новые кадры (30.12): руки берутся за край бака; дом напротив целиком; пресс из железа; мусоровоз едет по улице; водитель сидит в кабине, вид через плечо; настоящий телефон, 112."""
from obsch14 import *
import f05, salon11 as Sa, f26 as _f, f02, f12, gruz11 as Gr, iphone14 as IP, musor as Mu, hlam20 as HL, bolnitsa11 as BO, kozha11 as Zh, kit, vremya14 as VR
from f26 import _E
from f12 import _Q as DV
from forma import grid, rbox
from hvat14 import Hvat, palka, kolco
from hlam20 import *

_K = {}
Z1 = 1.0
VIL = lum("ffe8a8", 0.8)


def init():
    if "готово" in _K:
        return
    _f.init(), f02.init(), HL.atlas(), BO.init()
    HL.mesto("двор", L=(0.06, -0.52, 0.85), tn=(0.72, 0.72, 0.92))
    HL.mesto("дом", L=(0.0, 0.6, 0.7), tn=(1.0, 1.0, 1.05), fog=(20, 20, 50, 30.0, 120.0, 1, 1), dark=0.75)
    HL.mesto("кузов", L=(0.18, -0.55, 0.70), tn=(0.86, 0.76, 0.86), fog=(60, 40, 70, 9.0, 60.0, 1, 1), dark=0.46, nebo=((0, "141028"), (1, "4c3454")), hor="4c3454")
    HL.mesto("улица", L=(-0.55, 0.35, 0.75), tn=(0.92, 0.80, 0.92), fog=(190, 130, 150, 30.0, 160.0, 1, 1), dark=0.50, nebo=((0, "3c2c74"), (0.5, "b06ca8"), (1, "ffb488")), hor="ffb488")
    HL.mesto("кабина", L=(-0.35, 0.62, 0.55), tn=(0.80, 0.72, 0.86), fog=(150, 110, 130, 30.0, 160.0, 1, 1), dark=0.46, nebo=((0, "3c2c74"), (0.5, "b06ca8"), (1, "ffb488")), hor="ffb488")
    g = Geo()  # лицо бака с трафаретом и наклейками
    y = lambda z: -0.40 - 0.10 * (z - 0.16) / 0.96 - 0.006
    x = lambda z: 0.70 + 0.14 * (z - 0.16) / 0.96
    z0, z1 = 0.20, 1.07
    g.face([(-x(z0) + 0.02, y(z0), z0), (x(z0) - 0.02, y(z0), z0), (x(z1) - 0.02, y(z1), z1), (-x(z1) + 0.02, y(z1), z1)], RIS, HL._H["tx"].full("тбо"))
    _K["лицо"] = g.done()
    g = Geo()
    quad(g, (7.0, 0, 0), (-1, 0, 0), (0, 0, 1), 14.0, 12.0, FASM, HL._H["tx"].full("фасад"))
    g.face([(-9, 0.01, 0), (9, 0.01, 0), (9, 6, 0), (-9, 6, 0)], STALT)
    _K["дом"] = g.done()
    g = Geo()  # крышка изнутри: рёбра, петли, ржавые пятна
    for x_ in (-0.52, -0.17, 0.17, 0.52):
        g.tube([(x_, -0.10, 0.060), (x_, -0.50, 0.095), (x_, -0.94, 0.050)], 0.018, _f.BAKT, 10)
    for x_ in (-0.45, 0.45):
        rbox(g, (x_, -0.03, 0.020), (0.13, 0.10, 0.030), 0.008, STALN, n=2)
    M_ = T_(0.0, -0.32, 0.082) @ R_("x", 180)
    HL.list_(g, "газета", 0.15, 0.21, BUMG, T_(-0.34, -0.42, 0.064) @ R_("x", 180) @ R_("z", 186), two=False)
    _K["подкрышка"] = g.done()
    ekr = {}
    for i in range(4):
        ekr[f"н{i}"] = IP.front(nabor(i), "05:44")
    for i in range(4):
        ekr[f"к{i}"] = IP.front(vyzov(3 + 2 * i, i), "05:44")
    ekr["т"] = IP.front(vyzov(11, 4, True), "05:45")
    IP.mesto("112", ekr, tn=(0.95, 0.90, 0.98))
    _K["готово"] = 1


# ------------------------------------------------------------ экраны
KLAV = (("1", ""), ("2", "АБВГ"), ("3", "ДЕЖЗ"), ("4", "ИЙКЛ"), ("5", "МНОП"), ("6", "РСТУ"), ("7", "ФХЦЧ"), ("8", "ШЩЪЫ"), ("9", "ЬЭЮЯ"), ("*", ""), ("0", "+"), ("#", ""))


def nabor(n):
    """Набор номера: n цифр уже нажато, последняя клавиша светится."""

    def f(c):
        w = 388
        c.drawRect(skia.Rect.MakeWH(w, 826), pt("06070c"))
        s = "112"[:n]
        if s:
            lab(c, s, w / 2, 150, 74, BOLD(), pt("ffffff"))
        if n == 3:
            lab(c, "Экстренные службы", w / 2, 208, 21, BOLD(), pt("ff6c60"))
        for i, (a, b) in enumerate(KLAV):
            x, y = w / 2 + 104 * (i % 3 - 1), 292 + 96 * (i // 3)
            on = (n in (1, 2) and a == "1") or (n == 3 and a == "2")
            c.drawCircle(x, y, 41, pt("aab4c8" if on else "2a2e3a"))
            if on:
                c.drawCircle(x, y, 47, pt("ffffff", 0.35, 5))
            lab(c, a, x, y - (7 if b else 0), 37, BOLD(), pt("0c0e14" if on else "ffffff"))
            if b:
                lab(c, b, x, y + 20, 10.5, BOLD(), pt("0c0e14" if on else "c4ccdc"))
        c.drawCircle(w / 2, 690, 41, pt("34c759")), trub(c, w / 2, 690, 0)
        c.drawPath(rr(w / 2 + 90, 678, 34, 24, 6), pt("8c94a8", 1, 2.4)), lab(c, "×", w / 2 + 108, 689, 20, BOLD(), pt("8c94a8"))

    return f


def trub(c, x, y, a, k=1.0, col="ffffff"):
    """Трубка."""
    c.save(), c.translate(x, y), c.rotate(a), c.scale(k, k)
    p = skia.Path()
    p.moveTo(-17, -13), p.cubicTo(-14, 6, 4, 18, 15, 15), p.cubicTo(20, 13, 18, 8, 15, 5), p.cubicTo(11, 2, 8, 3, 5, 6), p.cubicTo(-1, 4, -6, -2, -8, -7), p.cubicTo(-4, -10, -4, -14, -7, -17), p.cubicTo(-10, -20, -17, -20, -17, -13), p.close()
    c.drawPath(p, pt(col)), c.restore()


def tresk(c, x=250, y=300, sd=5, n=11):
    q = np.random.default_rng(sd)
    for i in range(n):
        a = i * 2 * pi / n + q.uniform(-0.2, 0.2)
        P = [(x, y)]
        for _ in range(6):
            a += q.uniform(-0.35, 0.35)
            P.append((P[-1][0] + 86 * cos(a), P[-1][1] + 86 * sin(a)))
        c.drawPath(put_(P), pt("05060a", 0.9, 5)), c.drawPath(put_(P), pt("ffffff", 0.95, 2.0))
        for j in (1, 2, 3):
            b = a + 1.2
            c.drawLine(*P[j], P[j][0] + 46 * cos(b), P[j][1] + 46 * sin(b), pt("ffffff", 0.75, 1.4))
    for r in (26, 54):
        c.drawPath(kit.poly([(x + r * q.uniform(0.8, 1.2) * cos(b), y + r * q.uniform(0.8, 1.2) * sin(b)) for b in np.linspace(0, 2 * pi, 10)[:-1]]), pt("ffffff", 0.75, 1.6))
    c.drawCircle(x, y, 13, pt("ffffff", 0.55))


MARSH = [(20, 250), (84, 232), (120, 176), (196, 160), (236, 96), (330, 74)]


def vyzov(sek, k, tr=False):
    """Разговор со спасателями: карта ищет тебя, а точка всё время уезжает."""

    def f(c):
        w = 388
        c.drawRect(skia.Rect.MakeWH(w, 826), pt(sh=lin(0, 0, 0, 826, ["5c1420", "28101c", "0c0a12"])))
        lab(c, "112", w / 2, 122, 76, BLACK(), pt("ffffff")), lab(c, "Служба спасения", w / 2, 182, 23, BOLD(), pt("ffc4bc")), lab(c, f"00:{sek:02d}", w / 2, 216, 22, BOLD(), pt("e8a8a0"))
        c.save(), c.translate(22, 246), c.clipPath(rr(0, 0, 344, 292, 26), doAntiAlias=True)
        c.drawRect(skia.Rect.MakeWH(344, 292), pt("e8e4dc"))
        q = np.random.default_rng(8)
        for i in range(-1, 6):
            for j in range(-1, 6):
                x, y = 66 * i + 14 * (j % 2), 58 * j
                c.save(), c.rotate(-9), c.drawPath(rr(x + 6, y + 40, 50, 42, 5), pt(("d4ccc0", "ccd8c0", "dcd4cc")[int(q.integers(3))])), c.restore()
        c.drawPath(put_([(-10, 120), (80, 100), (200, 210), (360, 190)]), pt("a8d0f0", 1, 26))
        c.drawPath(put_(MARSH), pt("ffffff", 1, 19)), c.drawPath(put_(MARSH), pt("f4c04c", 1, 13)), c.drawPath(put_(MARSH[: max(2, min(6, k + 2))]), pt("e83c34", 1, 6))
        x, y = MARSH[min(5, k + 1)]
        c.drawCircle(x, y, 34, pt("e83c34", 0.22)), c.drawCircle(x, y, 20, pt("e83c34", 0.35)), c.drawCircle(x, y, 11, pt("ffffff")), c.drawCircle(x, y, 8, pt("e83c34"))
        c.drawRect(skia.Rect.MakeXYWH(0, 244, 344, 48), pt("ffffff", 0.94)), lab(c, "Место меняется…", 172, 262, 19, BLACK(), pt("28202c")), lab(c, "скорость 42 км/ч", 172, 281, 13, BOLD(), pt("8c4c44"))
        c.restore()
        for i, s in enumerate(("звук", "текст", "динамик")):
            x = w / 2 + 104 * (i - 1)
            c.drawCircle(x, 600, 32, pt("ffffff", 0.16 if i < 2 else 0.92)), lab(c, s, x, 648, 14, BOLD(), pt("f0d8d4"))
            kr = pt("ffffff" if i < 2 else "28101c", 1, 3)
            if i == 0:
                c.drawPath(rr(x - 6, 584, 12, 21, 6), kr), c.drawArc(skia.Rect.MakeLTRB(x - 12, 590, x + 12, 613), 0, 180, False, kr), c.drawLine(x, 613, x, 619, kr)
            elif i == 1:
                [c.drawCircle(x - 9 + 9 * a, 592 + 9 * b, 2.4, pt("ffffff")) for a in range(3) for b in range(3)]
            else:
                c.drawPath(kit.poly([(x - 13, 595), (x - 6, 595), (x + 2, 587), (x + 2, 613), (x - 6, 605), (x - 13, 605)]), pt("28101c")), c.drawArc(skia.Rect.MakeLTRB(x - 6, 590, x + 10, 610), -50, 100, False, kr)
        c.drawCircle(w / 2, 724, 39, pt("ff3b30")), trub(c, w / 2, 727, 135)
        if tr:
            tresk(c)

    return f


# ------------------------------------------------------------ бак
KRAY = np.array([0.0, -0.50, 1.12])
MESH_B = ((-0.44, 0.02, 0.70, 0.27, 0, 20), (0.42, 0.00, 0.68, 0.27, 1, 80), (0.00, 0.17, 0.72, 0.28, 2, 150), (0.50, 0.24, 0.74, 0.22, 3, 220), (-0.50, 0.26, 0.74, 0.22, 1, 300), (0.00, -0.15, 0.62, 0.22, 3, 10))
V_BAKE = (("пицца", 0.24, 0.12, 1.020, (6, -14, 24), 0.80), ("кожура", -0.24, -0.02, 0.965, (0, 10, 40), 1.1), ("бутылка", -0.36, 0.20, 0.985, (0, 16, 62), 1.0), ("молоко", 0.23, -0.10, 0.90, (30, 50, 20), 0.9), ("газета", 0.02, 0.33, 1.02, (14, 0, 10), 0.7), ("чипсы", -0.10, 0.24, 1.03, (24, 8, -30), 0.9))
U_BAKA = (("коробка", -1.12, -0.10, 0.005, (0, 0, 22), 1.0), ("шина", 1.18, 0.06, 0.005, (0, 0, 10), 1.0), ("банка", 0.62, -0.78, 0.045, (90, 0, 24), 1.0), ("газета", -0.52, -0.92, 0.012, (0, 0, -24), 0.9), ("бутылкак", 0.12, -1.02, 0.004, (0, 0, 34), 1.0), ("вода", -0.86, -0.66, 0.004, (0, 0, 80), 1.0), ("кожура", 0.40, -1.14, 0.004, (0, 0, 60), 1.0), ("пицца", 1.10, -0.62, 0.004, (0, 0, -18), 0.9))


def bak(X, ug, U, kac=0.0):
    M = U @ R_("y", kac)
    X.add(_E["бак"], M).add(_E["дно26"], M).add(_K["лицо"], M).add(_E["крышка"], M @ T_(0, 0.50, 1.13) @ R_("x", -ug)).add(_K["подкрышка"], M @ T_(0, 0.50, 1.105) @ R_("x", -ug))
    for i, (x, y, z, r, m, a) in enumerate(MESH_B):
        X.add(Mu.bag(i % 4, m), M @ T_(x, y, z) @ R_("z", a) @ S_(r))
    rossyp(X, V_BAKE, M)
    return X


def svet_dv(Q, k=1.0):
    Q.light((0.62, 0.55, Z1 + 2.45), "ffc468", 2.4, 1.35 * k), Q.light((-1.6, -1.6, Z1 + 2.2), "7c9cff", 2.6, 0.80 * k), Q.light((0.25, -0.75, Z1 + 1.75), "ffd8a8", 1.2, 0.85 * k)


def kr1(t, A2, nos):
    """Сверху на бак: наклейки, мусор вокруг и внутри, нос на пакете."""
    init()
    k = io_(t, -0.4, 1.35)
    v = (np.array([0.05 - 0.05 * k, -1.72 + 0.30 * k, Z1 + 2.26 - 0.10 * k]), np.array([0.0, -0.05, Z1 + 0.84 + 0.02 * k]), 50.0 - 8.0 * k, -2.0 + 2.0 * k)
    U = T_(0, 0, Z1)
    D_, B_ = Kucha(), Kucha()
    D0 = Kucha()
    for y in (-1.6, -3.6):
        D0.add(DV["земля"], T_(0, y, 0.0005 * y))
    for x in (-1.9, 5.6):
        D0.add(DV["стена"], T_(x, -0.72, 0))
    f05.perenos(D_, D0, U)
    bak(B_, 104.0, U), rossyp(B_, U_BAKA, U)
    B_.add(BO._Q["нос"], U @ T_(*nos) @ S_(2.3))
    svet_dv(D_), svet_dv(B_)
    kino.look(vin=0.46, con=0.18, sat=1.08, bloom=0.16)
    c_ = ((0, 0, Z1 + 0.8), 1.7)
    return [Far((DV["двор"], D_, v, c_), soft=0.6, dim=1.0), Near((HL.mesto("двор"), B_, v, c_), line=0.004, key=603)]


def hv_kray(sd):
    """Ладонь на трубе бака: пальцы ушли внутрь за край, большой снаружи."""
    if ("край", sd) not in _K:
        s = -1.0 if sd > 0 else 1.0
        _K["край", sd] = Hvat(f"край{sd}", sd, np.array([0.0, -0.088, 0.052]), np.array([-s * 0.10, 0.97, -0.10]), np.array([0.0, 0.06, 1.0]), palka([(-0.4, 0, 0), (0.4, 0, 0)], 0.034), razv=(5, 1, -2, -6))
    return _K["край", sd]


def kr2(t, T0, T1, nos):
    """Обе руки взялись за край, ты лезешь внутрь: мешки приближаются."""
    init()
    n = t - T0
    u = io_(n, 0.10, T1 - T0)
    U = T_(0, 0, Z1)
    kac = 0.9 * gorb(n, 0.12, 0.45) - 0.5 * gorb(n, 0.45, 0.8)
    E = np.array([0.0, -0.92 + 0.36 * u, Z1 + 1.80 - 0.10 * u + 0.03 * gorb(n, 0.1, 0.5)])
    v = (E, np.array([0.0, 0.02 + 0.10 * u, Z1 + 0.90]), 62.0, 2.5 * sin(5 * n) * (1 - u))
    X = Kucha()
    bak(X, 104.0, U, kac), X.add(BO._Q["нос"], U @ R_("y", kac) @ T_(*nos) @ S_(2.0))
    m = pov(E, dz=-0.24, dy=-0.12, lean=14)
    for sd, x in ((1, -0.235), (-1, 0.235)):
        a = io_(n, 0.0, 0.16 + (0.10 if sd < 0 else 0))
        M = U @ R_("y", kac) @ T_(x, -0.50, 1.12 + 0.10 * (1 - a)) @ R_("z", 0)
        hv_kray(sd).ruka(m, M, (-0.8 if sd > 0 else 0.8, -0.3, -0.5))
    m.v_scenu(X)
    svet_dv(X)
    D_, D0 = Kucha(), Kucha()
    for y in (-1.6, -3.6):
        D0.add(DV["земля"], T_(0, y, 0.0005 * y))
    for x in (-1.9, 5.6):
        D0.add(DV["стена"], T_(x, -0.72, 0))
    f05.perenos(D_, D0, U), svet_dv(D_)
    kino.look(vin=0.46, con=0.18, sat=1.08, bloom=0.16)
    c_ = ((0, -0.1, Z1 + 1.0), 1.2)
    return [Far((DV["двор"], D_, v, c_), soft=1.6, dim=1.0), v_sloy(HL.mesto("двор"), X, v, c_, 605, L=(0.06, -0.52, 0.85), tn=(0.80, 0.76, 0.92, 1.0, 0.5))]


def kr3(t, T0, UD, T1):
    """Лежишь на мешках: над краем настоящий дом с окнами, крышка опускается, свет уходит с носа."""
    init()
    n = t - T0
    z = in_(t, T0 + 0.45, UD, 1.5)
    ug = mix(52.0, 1.5, z) + 2.5 * gorb(t, UD, UD + 0.14)
    E = np.array([0.0, 0.20, Z1 + mix(1.06, 0.74, z) + 0.004 * sin(2.4 * t)])
    v = (E, np.array([0.0, -1.2, Z1 + mix(1.40, 1.12, z)]), 60.0, 1.5 - 1.5 * z)
    U = T_(0, 0, Z1)
    D_, B_ = Kucha(), Kucha()
    D_.add(_K["дом"], U @ T_(1.2, -7.2, -1.3))
    B_.add(_E["бак"], U).add(_E["крышка"], U @ T_(0, 0.50, 1.13) @ R_("x", -ug))
    for i, (x, y, r, m) in enumerate(((-0.50, -0.20, 0.25, 0), (0.52, -0.22, 0.25, 1), (0.02, -0.30, 0.21, 2))):
        B_.add(Mu.bag(i, m), U @ T_(x, y, 0.74) @ R_("z", 70 * i) @ S_(r))
    rossyp(B_, (("кожура", 0.27, -0.24, 0.935, (0, -14, 30), 1.0), ("пицца", -0.42, -0.26, 0.985, (10, 12, -20), 0.62), ("банка", 0.45, -0.20, 0.99, (62, 0, 30), 1.0), ("бутылка", -0.18, -0.36, 0.93, (0, 10, 40), 0.9)), U)
    B_.add(BO._Q["нос"], U @ T_(0.02, -0.225, 0.965) @ S_(2.0))
    sv = 1 - 0.85 * z
    B_.light((-0.6, -3.0, Z1 + 2.5), "ffc468", 3.4, 1.7 * sv), B_.light((0.1, -0.5, Z1 + 1.25), "8ca4ff", 1.0, 0.75 * sv)
    kino.look(vin=0.50, con=0.18, sat=1.08, bloom=0.20)
    c_ = ((0, -0.5, Z1 + 1.2), 1.5)
    return [Far((HL.mesto("дом"), D_, v, ((0, -7, 4), 8.0)), soft=1.2, dim=1.0), Near((HL.mesto("двор"), B_, v, c_), line=0.005, key=604)]


# ------------------------------------------------------------ нутро кузова
def sloi_press(t, v, P, sv=1.0, ruki=None, zemlya=True):
    """Железо, мешки, вещи и руки одним слоем: всё честно закрывает друг друга."""
    X = Kucha()
    HL.nutro(X, X, t, P, _E["рассвет"], _f.MESH)
    if ruki is not None:
        ruki(X)
    mg = max(0.0, cos(2 * pi * 1.3 * t)) ** 4
    X.light((0.05, -0.05, 1.70), "d8c0ff", 1.2, 0.75 * (0.30 + 0.70 * sv))
    X.light((0.0, P + 0.25, 2.05), "ffa080", 1.7, 1.6 * sv), X.light((0.0, P - 0.75, 1.85), "ffb088", 1.7, 1.15 * sv), X.light((-0.9, 0.2, 1.7), "7c98ff", 1.6, 0.60 * (0.35 + 0.65 * sv)), X.light((0.9, P - 0.5, 2.0), "ff9020", 1.8, 1.4 * mg * sv)
    c_ = ((0, 0.8 + 0.3 * (P - 0.6), 1.0), 1.5)
    return v_sloy(HL.mesto("кузов"), X, v, c_, 611, L=(0.18, -0.55, 0.70), tn=(0.86, 0.76, 0.86, 1.0, 0.5), line=0.004)


def pr1(t, T27, T28):
    """Темно; открываешь глаза: едет железная плита, шипят поршни, мешки едут вместе с ней."""
    init()
    n = t - T27
    u = cl((n - 0.10) / (T28 - T27 - 0.10))
    shag = 0.0
    for a in (0.55, 1.15, 1.75, 2.35):  # идёт толчками
        shag += io_(n, a, a + 0.42)
    P = mix(3.10, 0.86, 0.35 * u + 0.65 * shag / 4)
    dr = 0.004 * (0.4 + u) + 0.010 * sum(gorb(n, a + 0.34, a + 0.52) for a in (0.55, 1.15, 1.75, 2.35))
    E = np.array([0.02 + dr * sin(41 * t), 0.0 - 0.10 * u, 1.06 + dr * sin(53 * t)])
    v = (E, np.array([0.01, 1.5, 1.06 - 0.02 * u]), 60.0 - 4.0 * u, 1.2 * sin(2.1 * t))
    kino.look(vin=0.42, con=0.20, sat=1.10, bloom=0.22)
    return [sloi_press(t, v, P)]


def tel(v, Mt, ekran, R=None, sv=1.0, key=622, ek=None, sd=1):
    R = Kucha() if R is None else R
    R.add(IP.telefon("112", ekran), Mt)
    m = pov(v[0], dz=-0.26, dy=-0.10, lean=4)
    IP.v_ruke(sd).ruka(m, Mt, (-0.8 if sd > 0 else 0.8, -0.2, -0.6))
    m.v_scenu(R)
    p = (Mt @ np.array([0, -0.14, 0.02, 1.0]))[:3]
    R.light(tuple(p), "ff9c98", 0.45, 0.9), R.light((0.30, -0.15, 1.45), "a8b8ff", 0.95, 0.65 * (0.35 + 0.65 * sv)), R.light((-0.35, 0.5, 1.75), "ffa078", 1.0, 0.7 * sv)
    l = v_sloy(IP._M["112"]["pl"], R, v, (tuple(p), 0.4), key, L=(-0.35, -0.60, 0.72), tn=(0.95, 0.88, 0.96, 1.0, 0.5), line=0.0025)
    if ek is not None:
        l.r = (*l.r[:4], None, ek)
    return l


def zhim(t, P, dr, fov=46.0, dz=0.0):
    E = np.array([dr * sin(41 * t), -0.215, 1.075 + dr * sin(53 * t)])
    return (E, np.array([0.0, 0.9, 1.03 + dz]), fov, 1.6 * sin(1.7 * t))


def razmyt(l, s):
    """Дальний слой не в фокусе: смотришь на телефон."""
    l.k = {**l.k, "soft": s} if hasattr(l, "k") and isinstance(l.k, dict) else getattr(l, "k", None)
    return l


def nb(t, T0, zh):
    """Крупно телефон в руке: палец набирает 1, 1, 2."""
    init()
    n = t - T0
    k = sum(t > a for a in zh)
    v = zhim(t, 1.3, 0.0012, 40.0)
    Mt = T_(0.004 + 0.002 * sin(3 * t), 0.075 - 0.02 * io_(n, 0, 1.6), 1.062 + 0.0015 * sum(gorb(t, a - 0.03, a + 0.12) for a in zh)) @ R_("z", 6 - 5 * io_(n, 0, 1.2)) @ R_("x", -7) @ R_("y", -4 + 1.5 * sin(2 * t))
    a = sloi_press(t, v, 0.86 - 0.04 * n)
    kino.look(vin=0.40, con=0.18, sat=1.06, bloom=0.16)
    return [Far((a.r[0], a.r[1], v, a.r[3]), soft=5.0, dim=0.9), tel(v, Mt, f"н{k}")]


def hv_plita(sd):
    """Ладонь лежит на плоскости y = 0 (лицо плиты)."""
    if ("плоск", sd) not in _K:
        s = -1.0 if sd > 0 else 1.0
        _K["плоск", sd] = Hvat(f"плоск{sd}", sd, np.array([0.0, -0.030, -0.09]), np.array([-s * 0.16, 0.0, 0.98]), np.array([0.0, -1.0, 0.0]), lambda Q: -Q[:, 1], razv=(9, 2, -4, -12))
    return _K["плоск", sd]


def kr(t, T0, T1, udary):
    """«Помогите!»: ладонь бьёт в плиту, пыль, телефон в другой руке."""
    init()
    n = t - T0
    P = mix(0.74, 0.64, io_(n, 0, T1 - T0))
    dr = 0.0025 + 0.012 * sum(exp(-14 * (t - a)) for a in udary if t > a)
    E = np.array([dr * sin(61 * t), -0.13, 1.12 + dr * sin(73 * t)])
    v = (E, np.array([0.05, 0.9, 1.06]), 68.0, 2.0 * sin(2.7 * t))

    def ruki(X):
        m = pov(E, dz=-0.24, dy=-0.10, lean=4)
        q = 1.0
        for a in udary:
            q = min(q, max(0.0, 1 - gorb(t, a - 0.30, a) - (1 if a - 0.02 < t < a + 0.16 else 0)) if t < a + 0.16 else q)
        z = min([abs(t - a) for a in udary])
        dal = 0.0
        for a in udary:  # замах и удар
            if a - 0.30 < t < a:
                dal = max(dal, 0.20 * sin(pi * cl((t - a + 0.30) / 0.30)) ** 0.8)
        if t < udary[0] - 0.30:
            dal = 0.02
        hv_plita(-1).ruka(m, T_(0.235, P - dal, 1.17 + 0.05 * dal), (0.85, -0.3, -0.45))
        m.v_scenu(X)

    a = sloi_press(t, v, P, ruki=ruki)
    Mt = T_(-0.155 + 0.004 * sin(3 * t), 0.235, 1.000 + dr * sin(50 * t)) @ R_("z", 16) @ R_("x", -10) @ R_("y", -9)
    kino.look(vin=0.42, con=0.20, sat=1.10, bloom=0.18)

    def pyl(c):
        """Пыль от удара."""
        w = cam(v)
        for a_ in udary:
            u = (t - a_) / 0.55
            if 0 < u < 1:
                d = w.R @ (np.array([0.235, P - 0.03, 1.14]) - w.E)
                x, y, s = 540 + 1080 * w.F / w.W * d[0] / d[2], 960 - 1080 * w.F / w.W * d[1] / d[2], 1080 * w.F / w.W / d[2]
                q = np.random.default_rng(3)
                for i in range(26):
                    b, r = q.uniform(0, 2 * pi), q.uniform(0.09, 0.26) * (1 - (1 - u) ** 2)
                    c.drawCircle(x + s * r * cos(b), y - s * (r * sin(b) - 0.12 * u * u), s * q.uniform(0.002, 0.009), pt(("f0c070", "c89858", "8c5c3c")[i % 3], 0.8 * (1 - u)))
                c.drawCircle(x, y, s * (0.08 + 0.12 * u), pt("e8c090", 0.20 * (1 - u), blur=40))

    return [a, tel(v, Mt, "к0"), pyl]


def ge(t, T0, T1):
    """«Где вы находитесь?»: на экране карта, а твоя точка всё едет и едет."""
    init()
    n = t - T0
    u = io_(n, 0, T1 - T0)
    v = zhim(t, 1.0, 0.0018, mix(40.0, 35.0, u))
    Mt = T_(0.004, 0.070 - 0.02 * u, 1.060) @ R_("z", -5 + 7 * u) @ R_("x", -6) @ R_("y", 3 - 5 * u + 0.6 * sin(9 * t))
    a = sloi_press(t, v, mix(0.66, 0.62, u))
    kino.look(vin=0.40, con=0.18, sat=1.06, bloom=0.14)
    return [Far((a.r[0], a.r[1], v, a.r[3]), soft=5.0, dim=0.85), tel(v, Mt, f"к{min(3, int(n / 0.62))}")]


def sd(t, T0, T1):
    """«Меня сдавливает»: обе ладони упёрлись в железо, плита всё равно идёт, мешки лезут в лицо."""
    init()
    n = t - T0
    u = io_(n, 0.0, T1 - T0)
    P = mix(0.60, 0.40, 0.5 * u + 0.5 * (io_(n, 0.3, 0.7) + io_(n, 1.2, 1.6)) / 2)
    dr = 0.004 + 0.003 * u
    E = np.array([dr * sin(41 * t), -0.26, 1.10 + dr * sin(53 * t)])
    v = (E, np.array([0.0, 0.9, 1.07]), 70.0 - 4 * u, 2.4 * sin(1.9 * t))

    def ruki(X):
        m = pov(E, dz=-0.24, dy=-0.10, lean=4)
        for s, x in ((1, -0.20), (-1, 0.20)):
            hv_plita(s).ruka(m, T_(x, P, 1.13 + 0.002 * sin(37 * t + s)), (-0.95 if s > 0 else 0.95, -0.2, -0.25))
        m.v_scenu(X)

    kino.look(vin=0.46, con=0.20, sat=1.10, bloom=0.18)
    return [sloi_press(t, v, P, ruki=ruki)]


def dg(t, T0, GAS, vd):
    """«Дышите глубже»: разбитое стекло телефона запотевает от выдоха, свет гаснет."""
    init()
    n = t - T0
    u = io_(n, 0, 2.2)
    sv = 1 - io_(t, GAS - 0.35, GAS + 0.25)
    v = zhim(t, 0.6, 0.0030, 35.0 - 2.0 * u)
    Mt = T_(0.002, 0.058 - 0.012 * u, 1.060) @ R_("z", 4 - 3 * u) @ R_("x", -5) @ R_("y", -5 + 1.0 * sin(11 * t))
    a = sloi_press(t, v, 0.50 - 0.04 * u, sv)
    par = max(gorb(t, *q) for q in vd)

    def ek(c, w_, k_, *_):
        def tuman(q):
            if par > 0.01:
                q.save(), q.clipPath(rr(11, 11, 388, 826, 50), doAntiAlias=True)
                q.drawRect(skia.Rect.MakeWH(410, 848), pt(sh=skia.GradientShader.MakeRadial(skia.Point(215, 500), 330, [C("f4ecf0", 0.80 * par), C("e8e0e8", 0.62 * par), C("e8e0e8", 0.0)], [0, 0.55, 1])))
                z = np.random.default_rng(4)
                for i in range(60):
                    b, r = z.uniform(0, 2 * pi), 250 * z.uniform(0, 1) ** 0.5
                    q.drawCircle(215 + r * cos(b), 500 + r * sin(b), z.uniform(1.5, 5), pt("ffffff", 0.55 * par))
                q.restore()

        Sa.na_ekran(c, w_, k_, Mt, IP.W_, IP.H_, 410, 848, tuman, y=-IP.D_ / 2 - 0.0002)

    kino.look(vin=0.44, con=0.18, sat=1.06, bloom=0.14)
    return [Far((a.r[0], a.r[1], v, a.r[3]), soft=5.0, dim=0.85), tel(v, Mt, "т", sv=sv, ek=ek)]


# ------------------------------------------------------------ мусоровоз едет
VODA = m2("dcecff", "a0b8e4", "5c6ca8", "28305c", "ffffff", "8ca4dc", hard=0, hiw=1.0, line=0.0)
VODA2 = m2("ffd8c0", "d8a0a8", "7c5c8c", "3c2c58", "ffffff", "c08ca0", hard=0, hiw=1.0, line=0.0)
STUP = m2("e8ecf8", "a0a8c0", "3c4460", "141a2c", "ffffff", "808cb0", hard=0, hiw=1.0, line=0.4, ref=0.3)


def kolesa(X, M, pr):
    """Ступицы с болтами и вырезами: крутятся по пройденному пути."""
    if "ступ" not in _K:
        g = Geo()
        for i in range(10):
            a = 2 * pi * i / 10
            g.lathe([(0.020, 0.0), (0.020, 0.030), (0.012, 0.036), (0, 0.036)], STUP, T_(0.175 * cos(a), 0.175 * sin(a), 0.045), 8, 30)
        for i in range(5):
            a = 2 * pi * (i + 0.5) / 5
            g.lathe([(0.036, 0.0), (0.036, 0.004), (0, 0.004)], Gr.SHI, T_(0.235 * cos(a), 0.235 * sin(a), 0.058), 16, 30)
        for i in range(24):  # грунтозацепы на боку шины
            rbox(g, (0.470, 0, 0.128), (0.085, 0.028, 0.030), 0.006, Gr.SHI, R_("z", 15 * i), n=1)
        rbox(g, (0.40, 0, 0.152), (0.10, 0.020, 0.004), 0.001, Gr.BEL, n=1)
        _K["ступ"] = g.done()
    for s in (-1, 1):
        for y in (-1.28, -5.95, -7.20):
            X.add(_K["ступ"], M @ T_(s * 1.02, y, 0.52) @ R_("y", 90 * s) @ R_("z", -s * math.degrees(pr / 0.52)))


def gm(t, T0, T1):
    """Мусоровоз несётся на тебя по утренней улице, бьёт колесом лужу и проходит вплотную бортом."""
    init()
    n = t - T0
    V = 14.5
    yf = 47.5 + V * n  # бампер
    x0 = 1.05
    E = np.array([-1.55, 60.6, 0.95 + 0.012 * sin(46 * t) * cl(n / 0.6)])
    A = np.array([x0 - 0.35, min(yf - 1.2, 57.4), 1.55])
    v = (E, A, mix(38.0, 58.0, io_(n, 0.25, 0.85)), -2.5 * io_(n, 0.3, 0.9))
    X, pl, ov = f02.ulica_u(t, 60.0, v, True)
    Y = Kucha()
    M = T_(x0, yf, 0.022 * abs(sin(17 * n))) @ R_("x", 0.35 * sin(17 * n)) @ R_("y", 0.5 * sin(11 * n))
    Gr.gruz(Y, M, t), kolesa(Y, M, V * n)
    if "борт20" not in _K:
        g = Geo()
        for s in (-1, 1):
            rbox(g, (s * 1.292, -5.15, 2.22), (0.030, 4.70, 1.26), 0.010, STALN, n=1)
            quad(g, (s * 1.309, -5.15 - s * 2.3 * -1 * -1 if s > 0 else -2.85, 1.62), (0, 1 if s > 0 else -1, 0), (0, 0, 1), 4.6, 1.2, RIS, HL._H["tx"].full("город"))
        _K["борт20"] = g.done()
    Y.add(_K["борт20"], M)
    Y.light((x0 - 2.6, yf + 3.0, 3.2), "ffd0a0", 6.0, 0.60), Y.light((x0 - 1.5, yf + 1.2, 1.4), "ff90b0", 2.6, 0.45)
    kino.look(vin=0.30, con=0.14, sat=1.08, bloom=0.20)

    w0 = cam(v)

    def P2(p):
        d = w0.R @ (np.asarray(p, "f8") - w0.E)
        k = 1080 * w0.F / w0.W / max(d[2], 0.05)
        return 540 + k * d[0], 960 - k * d[1], k, d[2]

    def ten(c):
        """Тень под машиной и мокрый след."""
        for m_, a_, bl in ((0.25, 0.45, 26), (0.0, 0.75, 10)):
            Q = [P2((x0 + sx * (1.22 + m_), min(yf + dy, E[1] - 0.25), 0.0))[:2] for sx, dy in ((-1, 0.25 + m_), (1, 0.25 + m_), (1, -8.2), (-1, -8.2))]
            c.drawPath(kit.poly(Q), pt("0c0820", a_, blur=bl))

    def bryzgi(c):
        """Лужа из-под колёс: веер воды и капли в полёте."""
        q = np.random.default_rng(8)
        yl, dl = 56.2, 1.7
        for ko in (-1.28, -5.95, -7.20):
            t1 = (yl - ko - 47.5) / V
            w = n - t1
            if 0 < w < 0.75:  # полотно воды
                for j in range(7):
                    y_ = yl + min(V * w, dl) * (0.25 + 0.75 * j / 6)
                    a_ = max(0.0, w - (y_ - yl) / V)
                    vx, vz = -3.4 - 0.5 * (j % 3), 2.7 + 0.5 * (j % 2)
                    A = [P2((x0 - 1.12 + vx * s_ * a_, y_ + 0.5 * s_ * a_ * V * 0.12, max(0.02, vz * s_ * a_ - 4.9 * (s_ * a_) ** 2))) for s_ in np.linspace(0, 1, 7)]
                    B = [P2((x0 - 1.12 + vx * 0.8 * s_ * a_, y_ - 0.45, max(0.0, 0.6 * vz * s_ * a_ - 4.9 * (s_ * a_) ** 2))) for s_ in np.linspace(1, 0, 7)]
                    if min(p[3] for p in A + B) > 0.15:
                        c.drawPath(kit.poly([p[:2] for p in A + B]), pt(("c8d8ff", "ffd8cc", "e8e8ff")[j % 3], 0.20 * (1 - w / 0.75), blur=5))
            for i in range(230):
                a0 = t1 + q.uniform(0, dl / V)
                vx, vy, vz, r = -q.uniform(0.3, 5.2), q.uniform(-1.0, 3.5), q.uniform(0.6, 4.6), q.uniform(0.0025, 0.013)
                w = n - a0
                if not 0 < w < 0.95:
                    continue
                y_ = yl + V * (a0 - t1)
                if i % 4 == 0:  # водяная пыль: без неё капли от колеса складывались в белую ветку папоротника
                    D_ = P2((x0 - 1.12 + 0.55 * vx * w, y_ + vy * w, max(0.03, 0.05 + 0.62 * vz * w - 3.2 * w * w)))
                    if D_[3] > 0.4:
                        R_1 = (0.07 + 0.55 * min(w, 0.4)) * D_[2]
                        c.drawCircle(D_[0], D_[1], R_1, pt(("dce4ff", "ffe4dc")[i % 8 // 4], 0.13 * min(1, w / 0.05) * (1 - w / 0.95), blur=0.55 * R_1))
                    continue
                dx, dz, dt = 0.34 * (((i * 37) % 101) / 101 - 0.5), 0.16 * ((i * 53) % 97) / 97, 0.004 + 0.010 * (i % 3)
                f = lambda w_: (x0 - 1.10 + dx + vx * w_, y_ + vy * w_, 0.03 + dz + vz * w_ - 4.9 * w_ * w_)
                p, p2 = f(w), f(max(0.0, w - dt))
                if p[2] < 0:
                    continue
                A, B = P2(p), P2(p2)
                if A[3] > 0.2 and B[3] > 0.2:
                    c.drawLine(A[0], A[1], B[0], B[1], pt(("ffffff", "c4d4ff", "ffdcd0", "a8b8f0")[i % 4], (0.30 + 0.35 * (i % 5) / 4) * min(1, w / 0.03) * min(1, 4 * (1 - w / 0.95)), max(1.3, 1.5 * r * A[2])))

    def fary(c):
        """Свет фар в глаза."""
        w = cam(v)
        for s in (-1, 1):
            d = w.R @ ((M @ np.array([s * 0.95, 0.2, 0.76, 1.0]))[:3] - w.E)
            if d[2] > 0.3:
                k = 1080 * w.F / w.W / d[2]
                x, y = 540 + k * d[0], 960 - k * d[1]
                c.drawCircle(x, y, min(420, 0.75 * k), skia.Paint(AntiAlias=True, Shader=skia.GradientShader.MakeRadial((x, y), min(420, 0.75 * k), [C("fff4d0", 0.75), C("ffd890", 0.20), C("ffc070", 0.0)], [0, 0.3, 1]), BlendMode=skia.BlendMode.kScreen))

    c_ = ((x0 - 0.3, yf - 3.0, 1.6), 5.0)
    return [Far((pl, X, v, ((x0, 40, 3), 26.0)), soft=1.6, over=ov), ten, Near((HL.mesto("улица"), Y, v, c_), line=0.006, key=631), bryzgi, fary]


# ------------------------------------------------------------ кабина изнутри
DASH = m2("5c6078", "343850", "141628", "06070e", "c0c8e8", "3c4260", hard=0, hiw=0.25, line=0.40)
DASH2 = m2("7c7484", "4c465c", "1c1a2c", "0a0912", "e0d4e8", "544c68", hard=0, hiw=0.15, line=0.40)
OBOD = m2("4c4c5c", "24242e", "0c0c14", "040408", "c8c8e0", "343444", hard=0, hiw=0.7, line=0.4)
KURT = m2("ff9c44", "e06c18", "702c14", "30120c", "ffe0a8", "b85420", hard=0, hiw=0.1, line=0.40)
SVETP = m2("f8fcff", "ccd8e8", "707c98", "30384c", "ffffff", "a8b8d0", hard=0, hiw=1.0, line=0.30)
SHAPK = m2("4cb8b0", "2c8488", "10404c", "061c24", "c8fff4", "287478", hard=0, hiw=0.05, line=0.40)
NAUSH = m2("40404c", "20202a", "0a0a12", "030306", "d0d0e8", "343444", hard=0, hiw=0.9, line=0.35)
BARH = m2("b03048", "7c1c34", "340a1c", "18040e", "ff9ca0", "641830", hard=0, hiw=0.1, line=0.35)
ZOLO = m2("ffdc78", "d8a030", "6c4418", "30200c", "fff8d0", "b88428", hard=0, hiw=0.8, line=0.35)
BUSY = m2("d0905c", "9c603c", "4c2c20", "22140f", "ffe0b0", "84502f", hard=0, hiw=0.5, line=0.35)
UTKA = m2("ffe050", "f0b020", "8c5418", "3c220c", "fffcc0", "d89420", hard=0, hiw=0.6, line=0.35)
VOLOV = m2("8c7c74", "5c5050", "28222c", "120f16", "d8ccc4", "4c4048", hard=0, hiw=0.1, line=0.35)
ROV, RTV = 0.235, 0.0165
MRV = T_(-0.42, 0.44, 1.915) @ R_("x", 34)


def _shar(g, r, m, M, sx=1.0, sy=1.0, sz=1.0, n=28):
    g.lathe([(r * sin(a), -r * cos(a)) for a in np.linspace(0, pi, n // 2)], m, M @ np.diag([sx, sy, sz, 1.0]), n, 60)


def salon_v():
    """Кабина мусоровоза: торпеда, приборы, магнитола, рация, термос, бутерброд, уточка, бахрома, козырёк со снимком, сиденье с деревянными бусинами."""
    if "салон" in _K:
        return _K["салон"]
    tx, g = HL.atlas(), Geo()
    pr = np.array([(1.16, 1.80), (1.05, 1.875), (0.86, 1.905), (0.72, 1.900), (0.660, 1.880), (0.640, 1.840), (0.650, 1.68), (0.70, 1.52), (0.78, 1.36)])
    s = np.linspace(0, 1, len(pr))
    grid(g, lambda u, v: (-1.14 + 2.28 * u, np.interp(v, s, pr[:, 0]) + 0.03 * np.abs(2 * u - 1) ** 3, np.interp(v, s, pr[:, 1])), 30, 32, DASH, flip=True)
    grid(g, lambda u, v: (-1.14 + 2.28 * u, np.interp(v, s, pr[:, 0]) + 0.03 * np.abs(2 * u - 1) ** 3, np.interp(v, s, pr[:, 1])), 30, 32, DASH)
    # щиток приборов под козырьком
    rbox(g, (-0.42, 0.765, 1.945), (0.56, 0.26, 0.060), 0.028, DASH, n=4)
    for x in (-0.695, -0.145):
        rbox(g, (x, 0.74, 1.88), (0.024, 0.22, 0.14), 0.010, DASH, n=2)
    quad(g, (-0.67, 0.690, 1.785), (1, 0, 0), (0, 0.26, 0.966), 0.50, 0.165, PRIB, tx.full("приборы"))
    # середина: магнитола, печка, тумблеры
    rbox(g, (0.10, 0.655, 1.795), (0.34, 0.050, 0.200), 0.016, DASH2, n=3), quad(g, (-0.03, 0.6285, 1.800), (1, 0, 0), (0, 0, 1), 0.26, 0.082, RIS, tx.full("магнитола"))
    for i in range(6):
        g.tube([(-0.02 + 0.048 * i, 0.630, 1.748), (-0.02 + 0.048 * i, 0.612, 1.742 + 0.012 * (i % 2))], 0.0050, HROMS, 8)
    for x in (0.38, 0.80):  # дефлекторы
        rbox(g, (x, 0.650, 1.80), (0.20, 0.03, 0.085), 0.012, OBOD, n=2)
        for i in range(5):
            rbox(g, (x, 0.632, 1.772 + 0.014 * i), (0.175, 0.010, 0.004), 0.001, DASH2, n=1)
    # вещи на торпеде
    T0_ = T_(0.62, 0.86, 1.905)
    g.lathe([(0, 0.0), (0.043, 0.0), (0.045, 0.006), (0.045, 0.20), (0.040, 0.212), (0.036, 0.215)], HROMS, T0_, 36, 50), g.lathe([(0.041, 0.212), (0.043, 0.216), (0.041, 0.272), (0.034, 0.280), (0, 0.280)], PLKR, T0_, 36, 50), g.lathe([(0.0455, 0.07), (0.0455, 0.13)], PLSI, T0_, 36, 50)
    rbox(g, (0.40, 0.80, 1.914), (0.19, 0.14, 0.006), 0.002, ZHEST, T_(0.40, 0.80, 0) @ R_("z", 14) @ T_(-0.40, -0.80, 0), n=1)
    for i, (h, m) in enumerate(((0.012, BUSY), (0.008, PLKR), (0.007, m2("7cc860", "4c9038", "204818", "0e200c", "e0ffc0", "3c7c2c", hard=0, hiw=0.1, line=0.3)), (0.012, BUSY))):
        rbox(g, (0.40 + 0.003 * i, 0.80, 1.924 + 0.0100 * i), (0.115, 0.095, h), 0.004, m, T_(0.40, 0.80, 0) @ R_("z", 14 + 3 * i) @ T_(-0.40, -0.80, 0), n=2)
    for i in range(6):
        rbox(g, (0.94 - 0.004 * i, 0.86, 1.904 + 0.004 * i), (0.21, 0.29, 0.0034), 0.001, BUMG if False else PLBE, T_(0.94, 0.86, 0) @ R_("z", -8 + 4 * i) @ T_(-0.94, -0.86, 0), n=1)
    # стойки, рама стекла, полка сверху с рацией
    for q in (-1, 1):
        for a, b in (((q * 1.12, 1.12, 1.84), (q * 1.04, 0.86, 2.80)),):
            g.tube([a, tuple((np.array(a) + np.array(b)) / 2 + [q * 0.012, 0.02, 0]), b], 0.052, DASH2, 16)
        rbox(g, (q * 1.16, 0.10, 1.62), (0.07, 1.9, 0.66), 0.03, DASH2, n=2), rbox(g, (q * 1.115, 0.15, 1.80), (0.06, 0.60, 0.05), 0.02, OBOD, n=3)
        g.tube([(q * 1.13, 0.86, 1.96), (q * 1.12, 0.05, 1.97), (q * 1.12, -0.30, 1.97)], 0.022, OBOD, 10), g.tube([(q * 1.12, -0.30, 1.97), (q * 1.05, -0.30, 2.80)], 0.050, DASH2, 14)
    g.tube([(-1.12, 1.13, 1.83), (0, 1.15, 1.845), (1.12, 1.13, 1.83)], 0.024, OBOD, 12)
    rbox(g, (0, 0.62, 2.86), (2.16, 0.56, 0.16), 0.05, DASH2, n=3), rbox(g, (0, 0.0, 2.93), (2.2, 1.6, 0.06), 0.03, DASH2, n=2)
    rbox(g, (0.12, 0.335, 2.835), (0.24, 0.10, 0.085), 0.012, OBOD, n=2)  # рация
    for i, m in enumerate((PLKR, PLSI, ZOLO)):
        g.lathe([(0.012, 0), (0.011, 0.012), (0, 0.013)], m, T_(0.05 + 0.055 * i, 0.285, 2.822) @ R_("x", 90), 16, 50)
    # козырёк со снимком дочки
    MV = T_(-0.44, 0.56, 2.775) @ R_("x", 66)
    rbox(g, (0, 0, 0), (0.62, 0.20, 0.018), 0.008, DASH2, MV, n=3)
    # зеркало и кубики
    g.tube([(0.02, 0.80, 2.80), (0.02, 0.78, 2.70)], 0.008, OBOD, 8), rbox(g, (0.02, 0.765, 2.655), (0.30, 0.035, 0.085), 0.016, OBOD, n=3), rbox(g, (0.02, 0.745, 2.655), (0.275, 0.004, 0.066), 0.002, HROMS, n=1)
    # сиденье водителя: спинка с деревянными бусинами, подлокотник
    rbox(g, (-0.42, -0.185, 1.86), (0.52, 0.12, 0.62), 0.05, BARH, n=5)
    for i in range(15):
        for j in range(17):
            _shar(g, 0.0135, BUSY, T_(-0.42 + 0.031 * (i - 7), -0.252 - 0.004 * cos(i), 1.60 + 0.032 * j), n=12)
    rbox(g, (-0.10, 0.02, 1.74), (0.07, 0.34, 0.05), 0.022, OBOD, n=3)
    # соседнее сиденье: оранжевая каска и перчатки
    rbox(g, (0.62, -0.12, 1.50), (0.54, 0.12, 0.62), 0.05, BARH, n=5)
    # низ: стенка под торпедой, пол, коврик, кожух мотора с пледом
    rbox(g, (0, 0.86, 1.30), (2.26, 0.10, 0.66), 0.02, DASH, n=1), rbox(g, (0, 0.0, 1.02), (2.3, 2.6, 0.06), 0.01, OBOD, n=1)
    rbox(g, (0.12, 0.10, 1.32), (0.50, 1.10, 0.52), 0.08, DASH2, n=4), rbox(g, (0.12, 0.05, 1.585), (0.52, 0.80, 0.022), 0.010, BARH, n=3)
    for i in range(24):
        g.tube([(-0.13 + 0.0217 * i, -0.35, 1.585), (-0.132 + 0.0217 * i, -0.375, 1.545)], 0.0045, ZOLO, 6)
    for x in (-0.60, -0.42, -0.26):
        rbox(g, (x, 0.74, 1.30), (0.085, 0.02, 0.13), 0.008, HROMS, R_("x", 0), n=2)
    # руль: колонка и ступица
    g.tube([tuple((MRV @ np.array([0, 0, -0.03, 1.0]))[:3]), (-0.42, 0.66, 1.62)], 0.040, OBOD, 14)
    _K["салон"] = g.done()
    g = Geo()
    grid(g, lambda u, v: ((ROV + RTV * np.cos(2 * pi * v)) * np.cos(2 * pi * u), (ROV + RTV * np.cos(2 * pi * v)) * np.sin(2 * pi * u), RTV * np.sin(2 * pi * v)), 72, 14, OBOD, cu=True, cv=True)
    for a in (90, 210, 330):
        P = [((0.05 + (ROV - 0.06) * k) * cos(rad_(a)), (0.05 + (ROV - 0.06) * k) * sin(rad_(a)), -0.028 * (1 - k)) for k in np.linspace(0, 1, 6)]
        for d in (-0.012, 0.012):
            g.tube([(x - d * sin(rad_(a)), y + d * cos(rad_(a)), z) for x, y, z in P], 0.010, HROMS, 10)
    g.lathe([(0, -0.05), (0.062, -0.045), (0.070, -0.022), (0.060, -0.006), (0.030, 0.002), (0, 0.003)], OBOD, None, 36, 50), g.lathe([(0.026, 0.0025), (0.026, 0.005), (0, 0.006)], ZOLO, None, 28, 50)
    for i in range(44):  # оплётка руля
        a = 2 * pi * i / 44
        g.tube([((ROV + (RTV + 0.0012) * cos(b)) * cos(a + 0.05 * b), (ROV + (RTV + 0.0012) * cos(b)) * sin(a + 0.05 * b), (RTV + 0.0012) * sin(b)) for b in np.linspace(0, 2 * pi, 13)], 0.0014, ZOLO if i % 11 == 0 else DASH2, 6)
    _K["руль20"] = g.done()
    return _K["салон"]


PRIB = lum("ffffff", 0.30, tex=1)


def hv_rul(sd, ug):
    if ("руль", sd, ug) not in _K:
        a = rad_(ug)
        ra, ta = np.array([cos(a), sin(a), 0.0]), np.array([-sin(a), cos(a), 0.0]) * (1 if sd < 0 else -1)
        f, b = un(np.array([0, 0, -1.0]) * 0.94 + ra * -0.12 + ta * 0.30), un(ra * 0.86 + np.array([0, 0, 1.0]) * 0.50)
        _K["руль", sd, ug] = Hvat(f"рульг{sd}{ug}", sd, ra * ROV - f * 0.088 + ra * 0.05, f, b, kolco(ROV, RTV))
    return _K["руль", sd, ug]


def kb(t, T0, T1):
    """Водитель сидит за рулём: спина, шапка, большие наушники, музыка орёт, улица летит в лобовом."""
    init(), salon_v()
    n = t - T0
    yc = 60.0 + 12.0 * n
    x0 = 1.05
    dr = np.array([0.003 * sin(37 * t), 0.0, 0.006 * sin(29 * t) + 0.003 * sin(51 * t)])
    M = T_(x0 + dr[0], yc, dr[2])
    k = io_(n, 0.0, T1 - T0)
    O = lambda x, y, z: np.array([x0 + x, yc + y, z])
    v = (O(mix(0.20, 0.10, k), mix(-1.02, -0.88, k), 2.50), O(-0.33, 1.0, 1.98), 57.0 - 3.0 * k, 0.8 * sin(5 * t))
    X, pl, ov = f02.ulica_u(t, yc, v)
    Y = Kucha()
    b = 2 * pi * 2.1 * t  # такт
    kv = 0.5 - 0.5 * cos(b)
    ug = 5 * sin(2.3 * t)
    MR = M @ MRV @ R_("z", ug)
    Y.add(_K["салон"], M).add(_K["руль20"], MR)
    m = Obem("vadim", O(-0.42, 0.005 + 0.012 * kv, 2.300 - 0.010 * kv), dict(open=0.5, mouth="line"), fwd=(0, 1, 0), lean=5 + 2 * kv, roll=2.0 * sin(b / 2), nod=4 + 9 * kv, tilt=5 * sin(b / 2), k=0.98)
    for s, a in ((1, 152), (-1, 28)):
        hv_rul(s, a).ruka(m, MR, (-0.8 if s > 0 else 0.8, -0.2, -0.6))
    F_ = Kucha()
    m.v_scenu(F_)
    q = Ob.MAT["vadim"]
    zam = {q["tkan"]: KURT, q["rub"]: DASH2, q["volos"]: VOLOV}
    for i, G_ in enumerate(F_.G):
        G2 = np.asarray(G_).copy()
        for a_, b_ in zam.items():
            G2[np.asarray(G_) == a_] = b_
        F_.G[i] = G2
    o_ = 0  # низ шеи под курткой: голова наклонена, и он вылезал бугром на спине
    for i, V_ in enumerate(F_.V):
        if len(V_) == 704:
            V_ = np.asarray(V_).copy()
            q_ = V_[:, 2] < O(0, 0, 2.225)[2]
            V_[q_, 1] = np.maximum(V_[q_, 1], O(0, -0.015, 0)[1])
            F_.V[i] = V_
            o_ += 1
    assert o_ == 1, "шея водителя не найдена"
    f05.perenos(Y, F_, np.eye(4))
    # шапка с отворотом, наушники
    g, H = Geo(), m.H
    u_ = np.linalg.norm(H[:3, 0])
    Hn = np.eye(4)
    Hn[:3, 0], Hn[:3, 1], Hn[:3, 2], Hn[:3, 3] = H[:3, 0] / u_, -H[:3, 2] / u_, -H[:3, 1] / u_, m.lic(0, -34, -16)
    R0 = 84 * u_
    pf = [(1.10, -0.030), (1.17, -0.026), (1.19, 0.000), (1.17, 0.026), (1.10, 0.030), (1.10, 0.050), (1.05, 0.085), (0.90, 0.122), (0.62, 0.148), (0.30, 0.160), (0.0, 0.163)]
    pz, zz = np.array([p[0] for p in pf]), np.array([p[1] for p in pf])
    sx = np.linspace(0, 1, len(pf))
    grid(g, lambda u, w: (R0 * np.interp(w, sx, pz) * np.cos(2 * pi * u) * (1 + 0.010 * np.sign(np.sin(2 * pi * 44 * u))), 1.12 * R0 * np.interp(w, sx, pz) * np.sin(2 * pi * u) * (1 + 0.010 * np.sign(np.sin(2 * pi * 44 * u))), np.interp(w, sx, zz)), 176, 30, SHAPK, None, Hn, cu=True)
    for i in range(60):
        a = i * 2.399
        e = np.arccos(1 - 2 * (i + 0.5) / 60)
        g.tube([(0, 0, 0.180), (0.030 * sin(e) * cos(a), 0.030 * sin(e) * sin(a), 0.180 + 0.030 * cos(e))], 0.0042, SVETP if i % 3 else SHAPK, 6, Hn)
    for s in (-1, 1):
        Mu_ = Hn @ T_(s * R0 * 1.10, 0.010, -0.052) @ R_("y", 90 * s)
        g.lathe([(0.030, -0.018), (0.044, -0.014), (0.046, 0.0), (0.040, 0.010)], DASH2, Mu_, 36, 50), g.lathe([(0.040, 0.008), (0.041, 0.022), (0.034, 0.032), (0.012, 0.034), (0, 0.034)], NAUSH, Mu_, 36, 50), g.lathe([(0.020, 0.0335), (0.020, 0.036), (0, 0.037)], ZOLO, Mu_, 24, 50)
    P = [(R0 * 1.20 * cos(a), 0.010, -0.045 + 0.215 * sin(a) ** 0.8) for a in np.linspace(0.02, pi - 0.02, 26)]
    g.tube(P, 0.0105, NAUSH, 12, Hn)
    # полосы на куртке: светоотражающие
    for s in (-1, 1):
        pass
    # живые мелочи: бахрома качается, уточка кивает, кубики, провод рации
    for i in range(44):
        x = -1.03 + 2.06 * i / 43
        a = 0.010 * sin(6.0 * t + 0.5 * i) + 0.006 * sin(b + i)
        g.tube([(x, 0.350, 2.785), (x + 0.4 * a, 0.350, 2.755), (x + a, 0.350, 2.722)], 0.0045, ZOLO if i % 2 else BARH, 6, M)
        _shar(g, 0.0095, ZOLO, M @ T_(x + 1.1 * a, 0.350, 2.715), n=10)
    rbox(g, (0, 0.350, 2.795), (2.12, 0.012, 0.028), 0.004, BARH, M, n=2)
    Md = M @ T_(0.24, 0.80, 1.905) @ R_("z", 205) @ S_(1.25)
    _shar(g, 0.040, UTKA, Md @ T_(0, 0, 0.032), 1.0, 1.35, 0.80), _shar(g, 0.018, UTKA, Md @ T_(0, 0.052, 0.050), 0.8, 1.2, 0.9)
    Mg = Md @ T_(0, -0.030, 0.060) @ R_("x", 14 * sin(b)) @ R_("z", 10 * sin(b / 2))
    _shar(g, 0.027, UTKA, Mg @ T_(0, 0, 0.024)), _shar(g, 0.011, PLKR, Mg @ T_(0, -0.028, 0.020), 1.1, 1.2, 0.5)
    for s in (-1, 1):
        _shar(g, 0.0045, NAUSH, Mg @ T_(s * 0.013, -0.021, 0.033), n=12)
    for i in range(2):
        a = 9 * sin(5.2 * t + i)
        Mk = M @ T_(0.0 + 0.045 * i, 0.755, 2.61) @ R_("y", a) @ T_(0, 0, -0.10 - 0.035 * i)
        g.tube([(0, 0, 0.10 + 0.035 * i), (0, 0, 0.02)], 0.0016, SVETP, 6, Mk), rbox(g, (0, 0, 0), (0.046, 0.046, 0.046), 0.008, PLKR, Mk @ R_("z", 30 + 40 * i), n=3)
        for dx, dz in ((-0.012, -0.012), (0.012, 0.012), (0, 0), (-0.012, 0.012), (0.012, -0.012)):
            _shar(g, 0.0042, SVETP, Mk @ R_("z", 30 + 40 * i) @ T_(dx, -0.0225, dz), 1, 0.4, 1, n=10), _shar(g, 0.0042, SVETP, Mk @ R_("z", 30 + 40 * i) @ T_(-0.0225, dx, dz), 0.4, 1, 1, n=10)
    c0, c1 = np.array([0.22, 0.30, 2.80]), np.array([0.30, 0.42, 2.44 + 0.01 * sin(3 * t)])
    g.tube([tuple(c0 + (c1 - c0) * w + 0.013 * np.array([cos(60 * w), sin(60 * w), 0])) for w in np.linspace(0, 1, 90)], 0.0032, NAUSH, 6, M), rbox(g, tuple(c1 + [0, 0, -0.035]), (0.050, 0.032, 0.075), 0.012, NAUSH, M, n=3)
    # дворники снаружи
    for x in (-0.95, 0.08):
        a = 24 + 34 * (0.5 - 0.5 * cos(3.4 * t))
        p, d = np.array([x, 1.19, 1.86]), np.array([cos(rad_(a)), -0.16 * sin(rad_(a)), sin(rad_(a))])
        g.tube([tuple(p), tuple(p + d * 0.42)], 0.008, NAUSH, 6, M), g.tube([tuple(p + d * 0.24 + [0, 0.004, 0.0]), tuple(p + d * 0.86)], 0.010, OBOD, 6, M)
    Y.add(g.done())
    Y.light(tuple(O(0.10, 0.45, 1.85)), "58c8ff", 0.55, 0.9 + 0.5 * kv), Y.light(tuple(O(-0.42, 0.52, 1.95)), "ffb060", 0.45, 0.6), Y.light(tuple(O(-0.2, 1.2, 2.5)), "ffc090", 2.2, 1.5), Y.light(tuple(O(0.35, -0.75, 2.62)), "b8a8ff", 2.0, 1.25), Y.light(tuple(O(-0.9, 0.3, 2.4)), "ffb088", 1.5, 0.9)
    kino.look(vin=0.34, con=0.14, sat=1.08, bloom=0.20)
    MM = M @ T_(0.10, 0.6245, 1.841)

    def eq(q_):
        q_.drawRect(skia.Rect.MakeWH(124, 57), pt("06182c"))
        for i in range(12):
            h = 6 + 42 * abs(sin(2.1 * pi * t * (1 + 0.11 * i) + i * 1.7)) ** 1.3
            for j in range(int(h // 6)):
                q_.drawRect(skia.Rect.MakeXYWH(6 + 9.6 * i, 50 - 6 * j, 7.4, 4.4), pt("48ffb0" if j < 4 else "ffd040" if j < 6 else "ff5048"))

    def ek(c, w_, k_, *_):
        Sa.na_ekran(c, w_, k_, MM, 0.140, 0.055, 124, 57, eq, y=0.0)

    def fot(c, w_, k_, *_):
        ek(c, w_, k_)

    Zh.vkl((), (), (Ob.MAT["maks"]["kist"], Ob.MAT["vadim"]["kist"]))
    pk = Ob.holst(HL.mesto("кабина"))
    pk.L, pk.tn = np.array([-0.35, 0.62, 0.55]), np.array([0.84, 0.76, 0.88, 1.0, 0.5])
    return [Far((pl, X, v, ((x0, yc + 14, 2), 26.0)), soft=1.4, over=ov), Near((pk, Y, v, (tuple(O(0, 0.4, 2.2)), 1.2), None, fot), line=0.004, key=641)]

"""Шампанское в клубе → кукла вуду за стойкой: это Миша Вуду → её укачало → булавка в карту Москвы: новый клуб → кейс: половина твоя, половина в кредит → бейдж Вадима под печать."""
from osnova import *
import figura as F
from wheels import grid
from korova import ell3, cone, smin, mesh
from begemot import EYB, GLN
import r01, t01, t04, t05
import dengi as DG
import veshi5 as V5
from veshi7 import CASE, CASD, CHRM, BLKG, RBR, LBL, LEDG7, LEDY7
from t05 import pillow, STI, BOXB, IRNG, FW, SAFI

T0 = at("Вечером ты") - 0.05
POPT = at("отмечаешь") + 0.02  # пробка вылетела
T2 = at("А это твой") - 0.05
STOP = at("твой старый") + 0.05  # кукла доехала
NEON = at("Миша Вуду") + 0.02  # вывеска зажглась
T3 = at("Его уже") - 0.05
SLIP = at("тошнит") + 0.02  # очки сползли
FALL = at("ночных клубов") + 0.12  # ткнулась лицом в стойку
T4 = at("Поэтому он") - 0.05
OFF = [T4 + 0.10 + 0.13 * i for i in range(5)]  # старые клубы гаснут
STAB = at("открывает") + 0.10
NEWS = at("новый. Здесь") + 0.02
MOS = at("Здесь, в Москве") + 0.02
T5 = at("Твоя доля") - 0.05
SLAMC = T5 + 0.20
LID = (at("доля —") - 0.02, at("доля —") + 0.36)
NUM = (at("шестьсот"), at("долларов. Половина") + 0.05)
HALF1 = (at("Половина у") + 0.04, at("есть, а"))
HALF2 = (at("берёт в") - 0.05, at("на работе") + 0.35)
BDG = at("лучший друг") - 0.02
T6 = at("Не вернёт") - 0.05
FIRE = at("уволят и") + 0.06
DUR = at("Шефу") - 0.05
_D = {}

GLB7 = mat2("4c9c6c", "245c44", "0c2c28", "04120e", "e0ffd8", "4c9c80", hard=0, line=0.8, hiw=1.0, ref=0.15)
FOI = mat2("ffe9a0", "e0a43c", "7c4828", "2c1614", "fffce0", "f0b058", hard=0, line=0.7, hiw=1.0)
FOAM7 = mat2("ffffff", "ece4f8", "8c80c8", "3a2c68", "ffffff", "c8b8f0", hard=0, line=0.5, hiw=0.6)
CORK = mat2("f0c48c", "c08850", "643832", "2c1418", "fff0d0", "d8a068", hard=0, line=0.7, hiw=0.3)
ICE = mat2("dff0ff", "98b8f0", "4458a8", "1a2458", "ffffff", "a8c8ff", hiw=1.0, line=0.6)
LABW = mat2("ffffff", "d8d0e8", "6c64a0", "241c4c", "ffffff", "a898d0", hard=0, tex=1, hiw=0.3, line=0.5)
BART = mat2("4c2c74", "2c1850", "120a2c", "06030f", "9c6cd8", "4c2c80", hiw=0.12, line=0.5)
BARE = lum("ff4fb0", 0.9)
BARC = lum("4fe0ff", 0.9)
JUT = mat2("ffffff", "ccb4b4", "5a4478", "1c1230", "fff4dc", "a08cb8", hard=0, tex=1, hiw=0.25, line=1.0)
THR = mat2("4c2c38", "2c1826", "120a16", "08040c", "a87c80", "4c3048", hard=0, hiw=0.3, line=0.4)
BTN7 = mat2("d83c50", "94203c", "3c102c", "14060f", "ffb0b0", "a83c60", hard=0, hiw=0.9, line=0.8)
LNS = mat2("3c3868", "161434", "070616", "020208", "ffffff", "6c50c0", hard=0, hiw=1.0, line=0.8, ref=0.45)
GOL = mat2("ffe08c", "d89a34", "6c4024", "28120f", "fffbe0", "e8a850", hard=0, hiw=1.0, line=0.8)
PIN = [mat2(a, b, c, "0c0814", "ffffff", b, hard=0, hiw=1.0, line=0.8) for a, b, c in (("ff5a64", "d0243c", "601030"), ("5ab8ff", "2470d8", "102c70"), ("ffd84c", "e09c20", "70401c"), ("f4f0ff", "b8b0e0", "585090"))]
STL = mat2("e6ecff", "9aa8d4", "3c4880", "121838", "ffffff", "8a9edc", hard=0, hiw=1.0, line=0.6)
NEOP, NEOC, NEOG = lum("ff5cc0", 1.0), lum("62e8ff", 1.0), lum("a0ff5c", 1.0)
NEOD = mat2("6c5078", "483454", "201630", "0c0814", "c0a0d0", "584068", hard=0, hiw=0.6, line=0.6)
GLS7 = mat2("d8ecff", "88a8e0", "3c4c90", "141c44", "ffffff", "9cb8f0", hard=0, hiw=1.0, line=0.8, ref=0.3)
MIR = [mat2(a, b, c, "181438", "ffffff", b, hiw=1.0, line=0.3) for a, b, c in (("ffffff", "d0dcff", "6a7cc0"), ("e0b0ff", "a070e8", "4c3088"), ("9ce4ff", "58a8f0", "28509c"), ("ffc0e8", "f070b8", "84307c"))]
TILE = [lum(c, 0.35) for c in ("ff4fa8", "7a3cff", "3c7cff", "ffb03c", "2a1450", "1c1040")]
MAPM = mat2("ffffff", "d4dcf4", "6070b0", "101840", "ffffff", "8c9cd8", tex=1, hiw=0, line=0.5)
MAPB = mat2("d8d0c8", "a8a0b0", "4c4c7c", "18183c", "ffffff", "8c84a8", hiw=0, line=0.6)
RODO = lum("ffb03c", 0.75)
RODC = lum("6cd8ff", 0.75)
ALU = mat2("dfe6f8", "a4b0d4", "44508a", "10163a", "ffffff", "8c9cd8", hiw=0.9, line=0.9)
FEL = mat2("342a5c", "1e1740", "0c0920", "04030c", "7c70b8", "2c2458", hiw=0.1, line=0.5)
FELT = mat2("ffffff", "c8c8e8", "5c5c98", "16123c", "ffffff", "8884c0", tex=1, hiw=0, line=0.5)
GLOW = lum("ffffff", 0.75, tex=1, cut=1)
CRD = mat2("ffffff", "dcdcec", "6c74a8", "181c44", "ffffff", "98a0d4", tex=1, hiw=0.4, line=0.9)
CRDB = mat2("dfe6f8", "a4b0d4", "4c5890", "10163a", "ffffff", "8c9cd8", hiw=0.7, line=0.9)
LAN = mat2("3c6cf0", "2040a8", "0c1a54", "040a24", "b0c8ff", "3c60d0", hard=0, hiw=0.4, line=0.7)
BT = 0.46  # доля музыки


# ------------------------------------------------------------ клуб не в резкости
def clubpl():
    if "plc" not in _D:
        tx = _D["txc"] = Tex(4096, 2600)
        tx.add("jute", 8, 9.5, jute, 150)
        tx.add("lab", 9, 5, labart, 110)
        tx.add("pend", 3, 3, lambda c: (c.drawCircle(1.5, 1.5, 1.5, pt("ffd870")), lab(c, "В", 1.5, 1.53, 1.6, BLACK(), pt("6c2c18"))), 100)
        gt = np.zeros((64, 64, 3), "u1") + np.array([30, 16, 60], "u1")
        sk = grad([(0, "120a34"), (0.5, "2c1460"), (1, "5c2484")])
        pl = Place(tx.done(), gt, (-32.0, 32.0, 1.0), sk, (180.0, 90.0, 0.02), L=(-0.50, -0.58, 0.64), fog=(48, 20, 96, 60.0, 320.0, 1, 1), GW=np.full((256, 256), 255, "u1"), gw=(-100.0, 100.0, 256 / 200.0, 1.0), wet=0.0, hgt=12.0, dark=0.5)
        pl.tn = np.array([0.94, 0.80, 1.06])
        _D["plc"] = pl
        g = Geo()  # шар
        q = rnd(3)
        for i in range(16):
            a0, a1 = pi * i / 16, pi * (i + 1) / 16
            n = max(6, int(32 * sin((a0 + a1) / 2)))
            for j in range(n):
                b0, b1 = 2 * pi * (j + 0.05) / n, 2 * pi * (j + 0.95) / n
                f = lambda a, b: (sin(a) * cos(b), sin(a) * sin(b), cos(a))
                g.face([f(a1 - 0.01, b0), f(a1 - 0.01, b1), f(a0 + 0.01, b1), f(a0 + 0.01, b0)], MIR[int(q.integers(0, 4))])
        _D["ball"] = g.done()
        g = Geo()  # стойка: глянец и светящаяся кромка
        g.box((0, 5.0, -0.55), (70, 25, 1.2), BART, ch=0.15)
        g.box((0, -7.3, 0.05), (70, 0.22, 0.12), BARE)
        g.box((0, 16.8, 0.12), (70, 0.30, 0.24), BARC)
        g.box((0, 1.5, -8.0), (70, 10, 13.6), BOXB)
        for i in range(-9, 10):
            g.box((3.4 * i, -3.55, -7.5), (0.22, 0.12, 11.0), BARC if i % 2 else BARE)
        _D["bar"] = g.done()
    return _D["plc"]


def club(t, X, v, mid, key, ball=(9.0, 62.0, 34.0, 11.0), soft=7.0, dim=0.95, line=0.014):
    """Зал не в резкости, перед ним — стойка с вещами."""
    pl = clubpl()
    G = Geo()
    b = int((t - T0) / BT)
    q = rnd(100 + b)
    for i in range(14):
        for j in range(8):
            quad(G, (-84 + 12 * i, 22 + 12 * j, -28), (1, 0, 0), (0, 1, 0), 11.4, 11.4, TILE[int(q.integers(0, 6))])
    p = ((t - T0) / BT) % 1.0
    for i in range(15):  # столбики под музыку
        h = 3 + int(9 * abs(sin(i * 1.7 + b * 2.3)) * (1 - 0.55 * p))
        for j in range(h):
            quad(G, (-88 + 12 * i, 118, -26 + 6.4 * j), (1, 0, 0), (0, 0, 1), 9.4, 4.6, TILE[(0, 0, 1, 1, 2, 2, 3, 3, 3, 3, 3, 3, 3)[j]])
    B = Heap()
    B.add(G.done())
    B.add(_D["ball"], T_(ball[0], ball[1], ball[2]) @ R_("z", 46 * t) @ S_(ball[3]))
    B.light((ball[0] - 20, ball[1] - 30, ball[2] + 10), "ffffff", 60, 1.0)

    def over(c):  # лучи
        for i, (x, col) in enumerate(((120, "ff5cc0"), (420, "62e8ff"), (720, "ffb84c"), (980, "8c6cff"))):
            a = 0.42 * sin(t * (1.1 + 0.23 * i) + i * 1.9)
            P = [(x, -60), (x + 1500 * (a - 0.075), 1300), (x + 1500 * (a + 0.075), 1300)]
            sh = skia.GradientShader.MakeRadial((x, -60), 1500, [C(col, 0.42), C(col, 0.0)])
            c.drawPath(poly(P), skia.Paint(AntiAlias=True, Shader=sh, BlendMode=skia.BlendMode.kPlus))
        r = rnd(8)
        for i in range(60):  # зайчики от шара
            x = (r.uniform(0, 1300) + t * 160 * (0.5 + r.random())) % 1300 - 110
            y = r.uniform(120, 1200)
            c.drawPath(ell(x, y, r.uniform(9, 20), r.uniform(6, 13)), pt(("ffffff", "ffc0f0", "a0e4ff")[i % 3], r.uniform(0.10, 0.32)))

    X.add(_D["bar"])
    return [Far((pl, B, v, ((0, 60, 0), 90.0)), soft=soft, dim=dim, over=over), Near((pl, X, v, mid), line=line, key=key)]


# ------------------------------------------------------------ шампанское
def labart(c):
    c.drawRect(skia.Rect.MakeWH(9, 5), pt(sh=lin(0, 0, 0, 5, ["fff6e0", "f0dcc0"])))
    c.drawRect(skia.Rect.MakeXYWH(0, 0.25, 9, 0.22), pt("c88c30")), c.drawRect(skia.Rect.MakeXYWH(0, 4.5, 9, 0.22), pt("c88c30"))
    lab(c, "ВУДУ", 4.5, 2.1, 1.45, BLACK(), pt("8c1c50"))
    lab(c, "BRUT · MOSCOW", 4.5, 3.65, 0.44, kit.SANS(True), pt("6c4a30"), gap=0.06)


def bottle7():
    if "btl" in _D:
        return
    tx = _D["txc"]
    g = Geo()
    g.lathe([(0, 0.05), (1.30, 0), (1.45, 0.15), (1.46, 5.2), (1.30, 6.2), (0.80, 7.4), (0.52, 8.3), (0.47, 9.3), (0.56, 9.36), (0.56, 9.66), (0.44, 9.7), (0, 9.72)], GLB7, None, 48)
    g.lathe([(0.86, 7.32), (0.56, 8.32), (0.51, 9.28), (0.60, 9.34), (0.60, 9.70)], FOI, None, 40)
    x, y, k, w, h = tx.r["lab"]
    n = 40
    A = np.linspace(-1.45, 1.45, n + 1)
    f = lambda a, z: (1.485 * sin(a), -1.485 * cos(a), z)
    for i in range(n):
        u0, u1 = i / n, (i + 1) / n
        g.face([f(A[i], 1.5), f(A[i + 1], 1.5), f(A[i + 1], 4.3), f(A[i], 4.3)], LABW, [(x + u0 * w * k, y + h * k), (x + u1 * w * k, y + h * k), (x + u1 * w * k, y), (x + u0 * w * k, y)])
    _D["btl"] = g.done()
    g = Geo()
    g.lathe([(0, -0.55), (0.42, -0.55), (0.45, -0.1), (0.62, 0.10), (0.66, 0.42), (0.50, 0.62), (0, 0.68)], CORK, None, 28)
    g.lathe([(0.52, 0.60), (0.40, 0.72), (0, 0.74)], FOI, None, 24)
    _D["cork"] = g.done()
    g = Geo()  # ведёрко со льдом
    g.lathe([(0, 0), (2.5, 0), (2.62, 0.1), (3.25, 4.3), (3.42, 4.36), (3.42, 4.6), (3.25, 4.62), (3.12, 4.4), (3.0, 3.6), (0, 3.55)], CHRM, None, 60)
    for z, r in ((1.0, 2.80), (3.2, 3.13)):
        g.lathe([(r, z - 0.08), (r + 0.07, z), (r, z + 0.08)], GOL, None, 60)
    for s in (-1, 1):
        g.tube([(s * 3.25, 0.7 * cos(a), 3.4 + 0.7 * sin(a)) for a in np.linspace(-pi / 2, pi * 1.5, 25)], 0.12, GOL, 10)
    q = rnd(12)
    for i in range(34):
        a, r = q.uniform(0, 2 * pi), 1.75 + 1.1 * q.random()
        s = q.uniform(0.75, 1.15)
        g.box((0, 0, 0), (s, s, s), ICE, T_(r * cos(a), r * sin(a), 3.75 + 0.9 * q.random()) @ R_("z", q.uniform(0, 90)) @ R_("x", q.uniform(0, 90)), ch=0.10)
    _D["ice"] = g.done()


def s1(t):
    """Пробка вылетает на зрителя, пена бьёт вверх и бежит по горлышку."""
    clubpl(), bottle7()
    X = Heap()
    n = t - POPT
    X.add(_D["ice"])
    sh_ = 0.05 * sin(t * 70) * io_(t, T0, POPT) if n < 0 else 0.12 * sin(n * 40) * exp(-n * 6)
    M = T_(0.25, -0.1, 2.5) @ R_("y", 9 + 4 * sh_) @ R_("x", 2) @ R_("z", 8)
    X.add(_D["btl"], M)
    o = (M @ np.array([0, 0, 9.75, 1]))[:3]
    d = M[:3, :3] @ np.array([0, 0, 1.0])
    if n < 0:
        X.add(_D["cork"], M @ T_(0, 0, 9.95 + 0.22 * io_(t, T0, POPT)) @ R_("y", 60 * sh_))
    elif n < 0.5:
        p = o + d * 7 * n + np.array([-3.2 * n, -26 * n, 4 * n - 12 * n * n])
        X.add(_D["cork"], T_(*p) @ R_("x", 620 * n) @ R_("z", 200 * n))
    if n > 0:
        q = rnd(21)
        for i in range(230):  # струя
            b = n - 0.0055 * i
            if b <= 0:
                continue
            b = b % 0.95 if i % 2 else b
            k = 1.0 if n < 0.9 else max(0.35, 1 - 0.55 * (n - 0.9))
            v = np.array([q.uniform(-2.3, 2.3) + 0.8, q.uniform(-2.3, 1.6), q.uniform(9, 17) * k])
            p = o + v * b - [0, 0, 13 * b * b]
            r = q.uniform(0.10, 0.34) * (0.6 + 1.1 * b)
            if p[2] > 0.1 and b < 1.0:
                X.ball(FOAM7, tuple(p), r * (1 if b < 0.7 else (1 - b) / 0.3), tuple(o))
        for i in range(260):  # пена течёт по горлышку
            a, s = q.uniform(0, 2 * pi), q.random()
            z = 9.8 - min(5.2 * s, 7.5 * max(0, n - 0.05) * (0.3 + s))
            r = float(np.interp(z, (5.2, 6.2, 7.4, 8.3, 9.8), (1.46, 1.30, 0.80, 0.55, 0.60)))
            p = (M @ np.array([(r + 0.02) * cos(a), (r + 0.02) * sin(a), z, 1]))[:3]
            X.ball(FOAM7, tuple(p), 0.09 + 0.15 * q.random(), tuple(M[:3, 3] + d * z))
        for i in range(60):  # золотые искры
            v = np.array([q.uniform(-9, 9), q.uniform(-9, 5), q.uniform(5, 18)])
            b = n
            p = o + v * (1 - exp(-1.8 * b)) / 1.8 - [0, 0, 3.0 * b * b]
            X.ball((FOI, NEOP, NEOC)[i % 3], tuple(p), 0.09 * max(0, 1 - b / 1.5))
    X.light((-7, -9, 13), "ffc8f0", 26.0, 0.80, (0.46, 0.55, -0.70), 0.4)
    X.light((8, 2, 8), "5cc8ff", 18.0, 0.9)
    X.light((-8, 3, 7), "ff5cc0", 18.0, 0.8)
    X.light(tuple(o + [0, -2, 1]), "fff0d0", 9.0, 0.9 * max(0, 1 - max(n, 0) * 2) if n > 0 else 0.0)
    u = io_(t, T0, POPT + 0.05)
    w = io_(t, POPT, T2)
    E = vlerp((4.4 - 0.8 * u, -14.2 + 1.2 * u, 7.6 + 0.8 * u), (-1.8, -17.6, 7.0), w)
    A = vlerp((0.4, 0, 6.8 + 2.0 * u), (0.3, 0, 9.0), w)
    sh = shake(t, [(POPT, 0.28, 4.6)])
    v = (E + sh, A + sh * 0.6, 45, mix(5.0, -2.0, w))
    return club(t, X, v, ((0, 0, 6.5), 11.0), 91)


# ------------------------------------------------------------ кукла
def jute(c):
    """Мешковина с нитками, 8 на 9.5; x −4…4, z от 9 до −0.5."""
    c.drawRect(skia.Rect.MakeWH(8, 9.5), pt("a87a48"))
    q = rnd(4)
    for i in range(100):
        x = 0.08 * i
        c.drawPath(kit.curve([(x, 0), (x + q.uniform(-0.02, 0.02), 3), (x + q.uniform(-0.02, 0.02), 6.5), (x, 9.5)]), pt("6c4626" if i % 2 else "d0a468", q.uniform(0.35, 0.75), 0.034))
    for j in range(119):
        y = 0.08 * j
        c.drawPath(kit.curve([(0, y), (2.6, y + q.uniform(-0.02, 0.02)), (5.4, y + q.uniform(-0.02, 0.02)), (8, y)]), pt("5c3c22" if j % 2 else "d8b078", q.uniform(0.30, 0.65), 0.032))
    for _ in range(130):  # узелки
        x, y = q.uniform(0, 8), q.uniform(0, 9.5)
        c.drawPath(ell(x, y, q.uniform(0.04, 0.16), 0.035), pt("6c4628", 0.6))
    X_, Z = lambda x: x + 4, lambda z: 9 - z
    # рот: шов
    P = [(X_(-0.80), Z(5.62)), (X_(-0.3), Z(5.46)), (X_(0.25), Z(5.46)), (X_(0.95), Z(5.78))]
    c.drawPath(kit.curve(P), pt("3a1a24", 1, 0.10, cap=1))
    for i in range(7):
        u = i / 6
        x = mix(P[0][0], P[3][0], u)
        y = Z(5.62) + 0.17 * sin(pi * u) - 0.16 * u
        c.drawLine(x - 0.02, y - 0.17, x + 0.03, y + 0.17, pt("3a1a24", 1, 0.07, cap=1))
    # шов по животу и заплата
    c.drawLine(X_(0), Z(4.7), X_(0), Z(1.0), pt("3a1a24", 1, 0.06))
    for i in range(9):
        y = Z(4.5 - 0.42 * i)
        c.drawLine(X_(-0.18), y - 0.08, X_(0.18), y + 0.08, pt("3a1a24", 1, 0.07, cap=1))
    c.save()
    c.translate(X_(-1.05), Z(2.35))
    c.rotate(-8)
    c.drawRect(skia.Rect.MakeWH(1.1, 1.1), pt("7c2c50"))
    for i in range(12):
        c.drawLine(0.1 * i, 0, 0.1 * i, 1.1, pt("a8486c", 0.6, 0.03))
    for i in range(5):
        for a, b in (((0.12 + 0.22 * i, -0.1), (0.12 + 0.22 * i, 0.12)), ((0.12 + 0.22 * i, 0.98), (0.12 + 0.22 * i, 1.2)), ((-0.1, 0.12 + 0.22 * i), (0.12, 0.12 + 0.22 * i)), ((0.98, 0.12 + 0.22 * i), (1.2, 0.12 + 0.22 * i))):
            c.drawLine(*a, *b, pt("ffe0a8", 1, 0.05, cap=1))
    c.restore()


def fdoll(p):
    q = np.stack([np.abs(p[..., 0]), p[..., 1], p[..., 2]], -1)
    d = ell3(q, (0, 0, 3.0), (1.62, 1.18, 2.15))
    d = smin(d, ell3(q, (0, -0.10, 2.2), (1.70, 1.35, 1.45)), 0.4)
    d = smin(d, cone(q, (1.15, 0, 4.15), (2.55, -0.55, 2.55), 0.52, 0.46), 0.25)
    d = smin(d, ell3(q, (2.72, -0.65, 2.35), (0.52, 0.50, 0.56)), 0.12)
    d = smin(d, cone(q, (0.78, -0.3, 1.05), (1.42, -2.9, 0.66), 0.70, 0.58), 0.25)
    return smin(d, ell3(q, (1.50, -3.25, 0.86), (0.58, 0.46, 0.86)), 0.14)


def fdhead(p):
    q = np.stack([np.abs(p[..., 0]), p[..., 1], p[..., 2]], -1)
    d = ell3(q, (0, 0, 6.75), (1.98, 1.62, 1.72))
    d = smin(d, ell3(q, (0, -0.15, 6.0), (1.60, 1.40, 1.10)), 0.4)
    return smin(d, cone(q, (0, 0, 5.2), (0, 0, 4.5), 0.75, 0.70), 0.3)


def doll():
    if "dbody" in _D:
        return
    tx = _D["txc"]
    x0, y0, k, _, _ = tx.r["jute"]
    uv = lambda v: np.stack([x0 + (np.clip(v[:, 0], -3.98, 3.98) + 4) * k, y0 + (9 - np.clip(v[:, 2], -0.48, 8.98)) * k], 1)
    _D["dbody"] = mesh(fdoll, (-3.5, -4.0, -0.2), (3.5, 1.7, 5.5), 0.105, JUT, uv)
    _D["dhead"] = mesh(fdhead, (-2.3, -2.0, 4.0), (2.3, 2.0, 8.8), 0.085, JUT, uv)
    g = Geo()  # глаза-пуговицы, шов на темени, хохолок
    for s in (-1, 1):
        B = T_(s * 0.80, -1.47, 6.88) @ R_("z", s * 14) @ FW @ R_("x", 3)
        g.lathe([(0.50, -0.05), (0.52, 0.06), (0.42, 0.13), (0.34, 0.08), (0, 0.08)], BTN7, B, 30)
        for a in (45, -45):
            g.box((0, 0, 0.13), (0.62, 0.09, 0.08), THR, B @ R_("z", a))
    for i in range(7):
        a = rad_(18 + 11 * i)
        p = np.array([0, -1.62 * cos(a), 6.75 + 1.72 * sin(a)])
        t = np.array([0.24, 0.0, 0.0])
        o = np.array([0, -0.05 * cos(a), 0.05 * sin(a)])
        g.tube([tuple(p - t + o * 0.4 + [0, 0, 0.05]), tuple(p + o * 1.6), tuple(p + t + o * 0.4 - [0, 0, 0.05])], 0.05, THR, 6)
    q = rnd(6)
    for i in range(16):
        a, l = q.uniform(0, 2 * pi), q.uniform(0.7, 1.3)
        g.tube([(0.10 * cos(a), 0.10 * sin(a), 8.35), (0.35 * l * cos(a), 0.35 * l * sin(a), 8.45 + 0.45 * l), (0.85 * l * cos(a), 0.85 * l * sin(a), 8.40 + 0.30 * l)], 0.045, THR, 5)
    g.lathe([(0.20, 8.30), (0.24, 8.45), (0.18, 8.58)], BTN7, None, 14)
    _D["dface"] = g.done()
    g = Geo()  # тёмные очки в золотой оправе: ноль — переносица
    for s in (-1, 1):
        a = np.linspace(0, 2 * pi, 41)
        e = lambda x: np.sign(x) * np.abs(x) ** 0.72
        P = [(s * 0.86 + 0.74 * float(e(np.cos(b))), 0.0 + 0.10 * abs(s * 0.86 + 0.74 * float(e(np.cos(b)))), 0.60 * float(e(np.sin(b))) - 0.05) for b in a]
        c_ = np.mean(P[:-1], 0) + [0, -0.16, 0]
        for i in range(40):
            f = [c_, P[i], P[i + 1]]
            g.face(f, LNS), g.face(f[::-1], LNS)
        g.tube(P, 0.075, GOL, 8)
        g.tube([(s * 1.60, 0.16, 0.15), (s * 1.95, 0.7, 0.15), (s * 2.0, 1.9, 0.05)], 0.06, GOL, 8)
    g.tube([(-0.14, 0.0, 0.10), (0, -0.05, 0.20), (0.14, 0.0, 0.10)], 0.07, GOL, 8)
    _D["shades"] = g.done()
    g = Geo()  # цепь с буквой
    n = 40
    for i in range(n):
        a = 2 * pi * i / n
        r = np.array([1.12 * sin(a), -1.02 * cos(a) - 0.40 * max(0, cos(a)), 4.62 - 0.95 * max(0, cos(a)) ** 1.6])
        g.lathe([(0, -0.13), (0.11, -0.08), (0.14, 0), (0.11, 0.08), (0, 0.13)], GOL, T_(*r) @ R_("z", math.degrees(a)) @ R_("y", 90) @ S_(1, 1, 1.25), 10)
    x, y, k, _, _ = tx.r["pend"]
    M = T_(0, -1.60, 3.12) @ R_("x", -8) @ FW
    b = np.arange(30) / 30 * 2 * pi
    g.lathe([(0.60, 0), (0.62, 0.10), (0.54, 0.14)], GOL, M, 30)
    g.face([(0.55 * cos(a), 0.55 * sin(a), 0.13) for a in b], CRD, [(x + (1.5 + 1.45 * cos(a)) * k, y + (1.5 - 1.45 * sin(a)) * k) for a in b], M)
    _D["chain"] = g.done()
    g = Geo()  # булавки
    for i, (p, d, l) in enumerate((((-0.95, -0.85, 3.9), (-0.45, -0.75, 0.55), 1.5), ((1.0, -1.05, 2.5), (0.6, -0.75, 0.15), 1.3), ((1.35, -0.5, 7.7), (0.55, -0.35, 0.75), 1.4), ((-2.7, -1.0, 2.6), (-0.5, -0.75, 0.45), 1.2))):
        d = unit(np.array(d))
        a, e = np.array(p) - d * 0.3, np.array(p) + d * l
        g.tube([tuple(a), tuple(e)], 0.045, STL, 8)
        m = np.linspace(-pi / 2, pi / 2, 9)
        g.lathe([(max(0, 0.24 * cos(u)), 0.24 * sin(u)) for u in m], PIN[i], T_(*e), 16)
    _D["pins"] = g.done()


def show_doll(X, M, nod=(0, 0, 0), slip=0.0):
    """Кукла сидит на стойке; nod — голова (x, y, z в градусах), slip — очки сползают."""
    X.add(_D["dbody"], M).add(_D["chain"], M)
    N = T_(0, 0, 4.7)
    H = M @ N @ R_("z", nod[2]) @ R_("y", nod[1]) @ R_("x", nod[0]) @ S_(0.90) @ T_(0, 0, -4.7)
    X.add(_D["dhead"], H).add(_D["dface"], H)
    X.add(_D["pins"], M)
    X.add(_D["shades"], H @ T_(0, -1.74 - 0.10 * slip, 6.98 - 0.86 * slip) @ R_("x", 16 * slip) @ R_("y", 9 * slip))


def neon(X, t, k, col=None, M=None):
    """Вывеска над стойкой: k — горит ли."""
    if "sgn" not in _D:
        g = Geo()
        g.box((0, 0.35, 0), (10.6, 0.5, 4.3), BOXB, ch=0.25)
        for s in (-1, 1):
            g.tube([(s * 4.0, 0.3, 2.1), (s * 4.0, 0.3, 14)], 0.08, STL, 8)
        a, b = 5.0, 1.85
        P = [(x, -0.02, z) for x, z in ((-a, -b), (a, -b), (a, b), (-a, b), (-a, -b))]
        _D["sgn"] = g.done()
        for m, nm in ((NEOP, "p"), (NEOG, "g"), (NEOD, "d")):
            _D["wrd", nm] = text3("ВУДУ", BLACK(), 1.95, 0.16, m, m, 0.10, T_(0, -0.10, -0.98)).done()
        for m, nm in ((NEOC, "p"), (NEOG, "g"), (NEOD, "d")):
            g = Geo()
            for i in range(4):
                g.tube([P[i], P[i + 1]], 0.10, m, 8)
            _D["frm", nm] = g.done()
    M = T_(0, 4.6, 12.3) if M is None else M
    nm = ("p" if col is None else col) if k else "d"
    X.add(_D["sgn"], M).add(_D["wrd", nm], M).add(_D["frm", nm], M)
    if k:
        p = (M @ np.array([0, -2.0, 0, 1]))[:3]
        X.light(tuple(p), "ff70c8" if col is None else "a0ff6c", 14.0, 1.0)


def lit_(t, t0):
    """Неон моргает и загорается."""
    n = t - t0
    return n > 0 and (n < 0.05 or 0.10 < n < 0.15 or n > 0.20)


def s2(t):
    """Кукла въезжает по стойке, сверху загорается «ВУДУ»."""
    clubpl(), doll()
    X = Heap()
    k = cl((t - T2 + 0.12) / (STOP - T2 + 0.12))
    k = 1 - (1 - k) ** 2.0
    n = t - STOP
    x = 13.0 * (1 - k)
    lean = 11 * (1 - k) ** 0.5 if n < 0 else -9 * sin(n * 13) * exp(-n * 5)
    M = T_(x, 0.2, 0) @ R_("y", lean) @ R_("z", -28 * (1 - k) + 10)
    w = max(0.0, n)
    nod = (-6 * io_(t, NEON, NEON + 0.3) + 3 * sin(5 * w) * exp(-w * 2), -lean * 0.6 - 6 * io_(t, NEON, NEON + 0.35), 10 * sin(w * 9) * exp(-w * 4))
    show_doll(X, M, nod)
    neon(X, t, lit_(t, NEON))
    if 0 < n < 0.5:  # пыль со стойки
        q = rnd(3)
        for i in range(40):
            a = 2 * pi * i / 40
            e = 1 - (1 - n / 0.5) ** 2.4
            X.ball(SMKL if i % 3 else SMK, ((3.0 + 2.2 * e * q.uniform(0.6, 1.2)) * cos(a), -0.8 + (2.6 + 1.6 * e) * sin(a), 0.25 + 0.5 * e * q.random()), 0.42 * q.uniform(0.5, 1.2) * (0.35 + e) * (1 - n / 0.5) ** 0.7, (2.5 * cos(a), 2 * sin(a), -0.6))
    X.light((-6, -10, 13), "ffe0c8", 26.0, 1.0, (0.40, 0.62, -0.68), 0.45)
    X.light((8, 2, 7), "5cc8ff", 16.0, 1.0)
    X.light((-8, 3, 6), "ff5cc0", 16.0, 0.8)
    u = io_(t, STOP - 0.1, NEON + 0.35)
    E = vlerp((3.6, -14.6, 6.4), (-1.6, -16.2, 5.6), u)
    A = vlerp((0.4, 0, 3.8), (0.0, 0.5, 6.0), u)
    sh = shake(t, [(STOP, 0.10, 4.0)])
    v = (E + sh, A + sh * 0.6, 45, mix(-5.0, 2.0, u))
    return club(t, X, v, ((0, 1.0, 6.5), 11.0), 92, ball=(-24.0, 70.0, 40.0, 10.0))


def tumbler(X, t):
    """Стакан, в нём шипит таблетка."""
    if "tmb" not in _D:
        g = Geo()
        a = np.linspace(0, 2 * pi, 41)
        for r, z in ((1.12, 3.0), (1.02, 0.12)):
            g.tube([(r * cos(b), r * sin(b), z) for b in a], 0.07, GLS7, 8)
        for i in range(10):
            b = 2 * pi * i / 10
            g.tube([(1.02 * cos(b), 1.02 * sin(b), 0.12), (1.12 * cos(b), 1.12 * sin(b), 3.0)], 0.028, GLS7, 6)
        g.lathe([(0, 0.02), (1.02, 0.02), (1.02, 0.25), (0, 0.25)], GLS7, None, 40)
        _D["tmb"] = g.done()
        g = Geo()
        g.lathe([(1.0, 0.25), (1.05, 2.05), (0, 2.05)], mat2("b8ffd8", "6cd8b0", "286c70", "0c2c3c", "ffffff", "88f0d0", hard=0, hiw=0.9, line=0.5), None, 40)
        _D["wat"] = g.done()
        g = Geo()
        g.lathe([(0, -0.12), (0.42, -0.12), (0.46, 0), (0.42, 0.12), (0, 0.12)], FOAM7, None, 24)
        _D["pil"] = g.done()
    P = np.array([4.4, -1.4, 0.0])
    X.add(_D["tmb"], T_(*P)).add(_D["wat"], T_(*P))
    p0 = T3 + 0.30
    n = t - p0
    if n < 0:
        X.add(_D["pil"], T_(*(P + [0, 0, 2.2 + 26 * -n])) @ R_("x", 60 + 500 * n))
    else:
        q = rnd(40)
        for i in range(110):
            b = (n * q.uniform(1.4, 2.8) + q.random()) % 1.0
            a, r = q.uniform(0, 2 * pi), 0.9 * math.sqrt(q.random())
            z = 2.0 + 0.25 * min(n * 3, 1) * q.random() + 1.8 * b * (1 - b) * 2 * (i % 3 == 0)
            X.ball(FOAM7, tuple(P + [r * cos(a), r * sin(a), z]), min(1, 4 * n) * q.uniform(0.07, 0.20) * sin(pi * b) ** 0.5)
    return p0


def s3(t):
    """Куклу качает вместе со всем клубом, очки сползают, она падает лицом в стойку, вывеска гаснет."""
    clubpl(), doll()
    X = Heap()
    n = t - T3
    f = in_(t, FALL - 0.36, FALL, 1.8)
    m = t - FALL
    sw = min(1, n * 2.2) * (1 - f)
    a = 11 * sin(n * 5.6 + 0.4) * sw
    lie = 74 * f - (9 * abs(sin(m * 13)) * exp(-m * 6) if m > 0 else 0)
    M = T_(-0.6 + 2.2 * f, 0.5, 0.35 * f) @ R_("z", 12 * (1 - f) + 4 * f) @ T_(-1.3 * f, 0, 0) @ R_("y", a - lie) @ T_(1.3 * f, 0, 0)
    s = back(t, SLIP - 0.10, SLIP + 0.16, 1.3)
    show_doll(X, M, (8 * f + 6 * sin(n * 5.6 - 0.6) * sw, 13 * sin(n * 5.6 - 0.8) * sw - 14 * f, 5 * sin(n * 3.1) * sw + 6 * f), max(0.0, s) + 0.35 * f)
    if 0 < m < 0.5:
        q = rnd(9)
        for i in range(46):
            e = 1 - (1 - m / 0.5) ** 2.4
            b = 2 * pi * i / 46
            X.ball(SMKL if i % 3 else SMK, (-4.6 + (2.2 + 1.8 * e * q.uniform(0.6, 1.2)) * cos(b), 0.2 + (1.6 + 1.4 * e) * sin(b), 0.2 + 0.5 * e * q.random()), 0.34 * q.uniform(0.5, 1.2) * (0.35 + e) * (1 - m / 0.5) ** 0.7, (-4.6 + 2 * cos(b), 1.4 * sin(b), -0.5))
    fl = int(t * 15) % 4 != 0
    neon(X, t, fl if t < FALL else (0.10 < m < 0.16), "g")
    p0 = tumbler(X, t)
    X.light((-6, -10, 13), "d8ffc0", 26.0, 0.95, (0.40, 0.62, -0.68), 0.45)
    X.light((8, 2, 7), "7cff9c", 16.0, 0.9)
    X.light((-8, 3, 6), "b05cff", 16.0, 0.8)
    u = io_(t, T3, FALL)
    E = np.array([-3.0 + 1.8 * u, -13.8 + 0.6 * u, 6.8 - 0.6 * u])
    A = np.array([0.4 - 2.9 * f, 0, 5.4 - 2.6 * f])
    E = E + [-2.6 * f, 0.2 * f, -1.0 * f]
    sh = shake(t, [(FALL, 0.20, 4.4)])
    v = (E + sh, A + sh * 0.6, 45, 9.0 * sin(n * 3.4) * (1 - 0.8 * f))
    return club(t, X, v, ((0, 0, 5.0), 11.0), 93, ball=(26.0, 66.0, 34.0, 12.0), soft=9.0)


# ------------------------------------------------------------ карта Москвы и булавка
MW_, MH_ = 26.0, 34.0
CTR = np.array([13.0, 15.5])  # Кремль на листе
RINGS = (2.0, 4.1, 8.6)


def ringp(r, n=90):
    a = np.linspace(0, 2 * pi, n + 1)
    k = 1 + 0.045 * np.sin(3 * a + r) + 0.03 * np.sin(5 * a + 2 * r)
    return np.stack([CTR[0] + r * k * np.cos(a), CTR[1] + 1.12 * r * k * np.sin(a)], 1)


def radp(i, r0, r1):
    a = 2 * pi * i / 12 + 0.16 * sin(i * 2.7)
    r = np.linspace(r0, r1, 12)
    b = a + 0.06 * np.sin(r * 0.7 + i)
    return np.stack([CTR[0] + r * np.cos(b), CTR[1] + 1.12 * r * np.sin(b)], 1)


RIVER = [(-1, 9.5), (3.0, 11.6), (5.0, 9.4), (7.2, 10.6), (7.0, 14.4), (9.0, 17.6), (11.0, 16.0), (12.6, 16.9), (14.6, 17.0), (15.6, 19.6), (14.6, 22.0), (17.5, 24.0), (20.4, 22.6), (21.6, 26.4), (27, 28.6)]


def mapart(c):
    """Ночная Москва сверху, 26 на 34."""
    c.drawRect(skia.Rect.MakeWH(MW_, MH_), pt(sh=rad(CTR[0], CTR[1], 21, ["2c3c84", "1a2660", "101844"], [0, 0.5, 1])))
    q = rnd(9)
    for _ in range(1500):  # кварталы
        x, y = q.uniform(0, MW_), q.uniform(0, MH_)
        r = math.hypot(x - CTR[0], y - CTR[1])
        if q.random() < 1.15 - r / 17:
            c.save()
            c.translate(x, y)
            c.rotate(math.degrees(math.atan2(y - CTR[1], x - CTR[0])))
            c.drawRect(skia.Rect.MakeXYWH(-0.22, -0.16, q.uniform(0.22, 0.5), q.uniform(0.16, 0.38)), pt(("3c50a4", "4a60b8", "2f4290")[int(q.integers(0, 3))], q.uniform(0.5, 1)))
            c.restore()
    for x, y, a, b in ((20.5, 7.0, 2.4, 3.0), (4.0, 20.5, 2.0, 1.4), (8.5, 26.8, 1.9, 1.4), (21, 16.5, 1.3, 1.0), (13.5, 3.2, 2.2, 1.2)):  # парки
        c.drawPath(kit.curve([(x + a * cos(u) * q.uniform(0.75, 1.15), y + b * sin(u) * q.uniform(0.75, 1.15)) for u in np.linspace(0, 2 * pi, 10)[:-1]], True), pt("1f5a58", 0.9))
    c.drawPath(kit.curve(RIVER), pt("0c1440", 1, 1.0, cap=1))
    c.drawPath(kit.curve(RIVER), pt("4a84e0", 1, 0.72, cap=1))
    for i in range(12):
        c.drawPath(poly([tuple(p) for p in radp(i, 0.9, 17)]).setFillType(skia.PathFillType.kWinding) if False else kit.curve([tuple(p) for p in radp(i, 0.9, 17)[::3]]), pt("7c90d8", 0.75, 0.20))
    for r in RINGS:
        c.drawPath(kit.curve([tuple(p) for p in ringp(r)[:-1:3]], True), pt("8ca0e8", 0.9, 0.26))
    c.drawPath(poly([(CTR[0] - 0.9, CTR[1] + 0.7), (CTR[0] + 0.8, CTR[1] + 0.8), (CTR[0] + 0.3, CTR[1] - 0.95)]), pt("c8283c"))  # Кремль
    for i in range(1, 4):  # сгибы
        c.drawLine(MW_ * i / 4, 0, MW_ * i / 4, MH_, pt("0a1034", 0.5, 0.05))
        c.drawLine(0, MH_ * i / 4, MW_, MH_ * i / 4, pt("0a1034", 0.5, 0.05))
    c.drawPath(rr(0.4, 0.4, MW_ - 0.8, MH_ - 0.8, 0.2), pt("8ca0e8", 0.8, 0.12))


MU = 0.62  # лист на столе: единица карты
mp = lambda x, y, z=0.0: np.array([(x - CTR[0]) * MU, (CTR[1] - y) * MU, z])
OLD = [(6.2, 6.0), (19.6, 10.6), (7.2, 21.5), (18.8, 21.0), (12.2, 7.4)]


def pin7(m, L=3.2, r=0.36):
    """Булавка: остриё в нуле."""
    g = Geo()
    g.lathe([(0, 0), (0.035, 0.30), (0.055, 0.6), (0.055, L)], STL, None, 12)
    a = np.linspace(-pi / 2, pi / 2, 13)
    g.lathe([(max(0, r * cos(u)), L + r * 0.8 + r * sin(u)) for u in a], m, None, 26)
    return g.done()


def init4():
    if "pl4" in _D:
        return
    tx = Tex(4096, 2200)
    tx.add("map", MW_, MH_, mapart, 62)
    w, h = MW_ * MU, MH_ * MU
    g = Geo()  # карта с волной от сгибов
    n, m = 48, 60
    x, y = np.meshgrid(np.linspace(0, MW_, n + 1), np.linspace(0, MH_, m + 1), indexing="ij")
    z = 0.10 + 0.05 * np.abs(np.sin(x / MW_ * 4 * pi)) + 0.05 * np.abs(np.sin(y / MH_ * 4 * pi))
    P = np.stack([(x - CTR[0]) * MU, (CTR[1] - y) * MU, z], -1)
    N = np.cross(np.gradient(P, axis=0), np.gradient(P, axis=1))
    N /= np.linalg.norm(N, axis=-1, keepdims=True)
    N = np.where(N[..., 2:] < 0, -N, N)
    a, b, k, _, _ = tx.r["map"]
    grid(g, P, N, MAPM, np.stack([a + x * k, b + y * k], -1))
    _D["map"] = g.done()
    _D["zm"] = lambda X, Y: 0.10 + 0.05 * abs(sin(X / MW_ * 4 * pi)) + 0.05 * abs(sin(Y / MH_ * 4 * pi))

    def road(g, p, r, m):
        g.tube([tuple(mp(X, Y, _D["zm"](X, Y) + 0.03)) for X, Y in p if 0.4 < X < MW_ - 0.4 and 0.4 < Y < MH_ - 0.4], r, m, 6)

    _D["rd"] = []
    ed = (0.9, 2.0, 4.1, 8.6, 12.4)
    for j in range(4):
        g = Geo()
        for i in range(12):
            road(g, radp(i, ed[j], ed[j + 1]), 0.045, RODC)
        if j < 3:
            p = ringp(RINGS[j])
            for i in range(0, 90, 15):
                road(g, p[i : i + 16], 0.075, RODO)
        _D["rd"].append((ed[j], g.done()))
    _D["pinN"] = pin7(PIN[0], 5.6, 0.66)
    _D["pinO"] = [pin7(PIN[1 + i % 3], 2.6, 0.30) for i in range(3)]
    for nm, a, b in (("on", NEOP, NEOC), ("off", NEOD, NEOD)):  # флажок с неоном на булавке
        g = Geo()
        g.box((1.05, 0, 0), (2.0, 0.14, 0.86), BOXB, ch=0.04)
        text3("ВУДУ", BLACK(), 0.40, 0.05, a, a, 0.06, T_(1.05, -0.12, -0.20), g)
        _D["flg", nm] = g.done()
        g = Geo()
        g.box((3.1, 0, 0), (5.9, 0.34, 2.5), BOXB, ch=0.10)
        text3("ВУДУ", BLACK(), 1.18, 0.10, a, a, 0.08, T_(3.1, -0.28, -0.26), g)
        text3("НОВЫЙ КЛУБ", BLACK(), 0.34, 0.05, b, b, 0.10, T_(3.1, -0.24, -0.94), g)
        P = [(0.35, -0.2, -1.06), (5.85, -0.2, -1.06), (5.85, -0.2, 1.06), (0.35, -0.2, 1.06), (0.35, -0.2, -1.06)]
        for i in range(4):
            g.tube([P[i], P[i + 1]], 0.05, b, 6)
        _D["big", nm] = g.done()
    for nm, m in (("on", RODO), ("off", NEOD)):
        g = Geo()
        text3("МОСКВА", BLACK(), 1.35, 0.22, m, NEOD if nm == "on" else m, 0.10, T_(0.15, -5.4, 0.18) @ R_("x", -68) @ S_(0.92), g)
        _D["mos", nm] = g.done()
    gt, gp = t01.desktop()
    sk, skp = t04.night7()
    pl = Place(tx.done(), gt, gp, sk, skp, L=(-0.58, -0.44, 0.68), fog=(20, 34, 84, 60.0, 200.0, 1, 1), GW=np.full((256, 256), 255, "u1"), gw=(-100.0, 100.0, 256 / 200.0, 1.0), wet=0.12, hgt=9.0, dark=0.5)
    pl.tn = np.array([0.78, 0.78, 0.98])
    _D["pl4"] = pl


def s4(t):
    """Старые клубы гаснут и валятся, новая булавка втыкается в центр Москвы, дороги загораются от неё."""
    init4()
    X = Heap()
    n = t - STAB
    X.add(_D["map"])
    for i, (x, y) in enumerate(OLD):
        f = t - OFF[i]
        k = cl(f / 0.30) ** 2 if f > 0 else 0.0
        z = _D["zm"](x, y)
        M = T_(*mp(x, y, z)) @ R_("z", (-20, 25, 10, -30, 5)[i]) @ R_("y", 6 + (76 - 7 * abs(sin(max(0, f - 0.3) * 16)) * exp(-max(0, f - 0.3) * 8)) * k)
        X.add(_D["pinO"][i % 3], M)
        on = f < 0 or 0.04 < f < 0.08
        X.add(_D["flg", "on" if on else "off"], M @ T_(0.05, 0, 2.0) @ R_("z", 0))
        if on:
            X.light(tuple(mp(x, y - 1, 1.6)), "ff70c8", 3.0, 0.8)
    # новая булавка
    w = in_(t, STAB - 0.24, STAB, 1.9)
    z0 = _D["zm"](*CTR) - 0.12
    if t > STAB - 0.26:
        q_ = 9 * sin(n * 34) * exp(-n * 6) if n > 0 else 0.0
        M = T_(0, 0, z0 + 15 * (1 - w)) @ R_("y", 5 + q_) @ R_("x", -4)
        X.add(_D["pinN"], M)
        op = back(t, NEWS - 0.10, NEWS + 0.18, 1.6)
        if op > 0.01:
            on = lit_(t, NEWS + 0.02)
            X.add(_D["big", "on" if on else "off"], M @ T_(0.06, 0, 4.1) @ R_("y", 80 * (1 - op)) @ S_(max(0.02, min(op, 1.05)), 1, 1))
            if on:
                X.light((2.4, -2.6, 4.6), "ff70c8", 9.0, 1.2)
    if n > 0:
        for r0, g in _D["rd"]:  # дороги загораются волной
            if t > NEWS + 0.05 + 0.055 * r0:
                X.add(g)
        for j in range(3):  # круги от укола
            s = n - 0.09 * j
            if 0 < s < 0.6:
                r = 0.4 + 6.0 * (1 - (1 - s / 0.6) ** 2)
                a = np.linspace(0, 2 * pi, 49)
                X.add((lambda g: (g.tube([(r * cos(b), r * sin(b), 0.24) for b in a], 0.06 * (1 - s / 0.6), PIN[0], 6), g.done())[1])(Geo()))
        q = rnd(5)
        for i in range(44):
            s = n / 0.6
            if s < 1:
                a, f = 2 * pi * i / 44, q.uniform(0.6, 1.3)
                e = 1 - (1 - s) ** 2.5
                X.ball(SMKL if i % 3 else SMK, ((0.5 + 2.3 * e * f) * cos(a), (0.5 + 2.0 * e * f) * sin(a), 0.2 + 0.7 * s * f), 0.36 * f * (0.3 + e) * (1 - s) ** 0.7, (0.4 * cos(a), 0.4 * sin(a), -0.4))
    on = lit_(t, MOS)
    X.add(_D["mos", "on" if on else "off"])
    if on:
        X.light((0, -7.2, 2.0), "ffb84c", 7.0, 1.0)
    X.light((-6, -8, 12), "ffd8a8", 24.0, 0.55, (0.42, 0.52, -0.74), 0.42)
    u = io_(t, OFF[4], STAB + 0.04)
    v = io_(t, NEWS - 0.05, MOS + 0.30)
    E = vlerp(vlerp((-2.2, -11.6, 9.6), (2.2, -9.8, 7.4), u), (0.6, -13.4, 9.6), v)
    A = vlerp(vlerp((0, -0.4, 0.4), (0.3, 0, 2.2), u), (0.6, -0.8, 0.9), v)
    sh = shake(t, [(STAB, 0.24, 4.6), (NEWS, 0.05, 3.0)])
    return _D["pl4"], X, (E + sh, A + sh * 0.6, 45, mix(-4.0, 1.5, u) * (1 - 0.6 * v)), ((0, 0, 1.0), 13.0), None


# ------------------------------------------------------------ кейс: твоя доля
CX_, CY_, CZ_ = 5.75, 5.95, 2.75  # половина ширины, половина глубины, глубина ложа
B7 = 100 / 3.0


def lidart(on):
    def f(c):
        c.drawRect(skia.Rect.MakeWH(34, 33), pt("241c4c"))
        for i in range(18):
            for j in range(18):
                c.drawPath(ell(1 + 1.9 * i, 1 + 1.9 * j, 0.62, 0.62), pt("1a143c"))
        c.drawPath(rr(1.6, 8.0, 30.8, 17.2, 1.0), pt("0c0a24"))
        c.drawPath(rr(1.6, 8.0, 30.8, 17.2, 1.0), pt("ffc850" if on else "5a4a70", 1, 0.35))
        lab(c, "ТВОЯ ДОЛЯ", 17, 12.4, 2.5, BLACK(), pt("ffffff" if on else "6c6090"))
        s = "600 000 $"
        lab(c, s, 17, 19.2, 5.4 * min(1, 27.5 / lwid(s, 5.4, BLACK())), BLACK(), pt("ffd45c" if on else "3a3058"))

    return f


def plq(s, a, b, col):
    def f(c):
        c.drawPath(rr(0, 0, 16, 3.4, 0.4), pt("120e30"))
        c.drawPath(rr(0.15, 0.15, 15.7, 3.1, 0.35), pt(col, 1, 0.16))
        lab(c, s, 8, 1.72, 1.55 * min(1, 14.4 / lwid(s, 1.55, BLACK())), BLACK(), pt(col))

    return f


def empty_(c):
    """Дно пустой половины: контуры пачек."""
    c.drawRect(skia.Rect.MakeWH(17, 35), pt("2c2254"))
    for i in range(5):
        p = rr(0.7, 0.75 + 6.85 * i, 15.6, 6.0, 0.4)
        c.drawPath(p, pt("1a1238"))
        q = pt("ffd45c", 0.9, 0.16)
        q.setPathEffect(skia.DashPathEffect.Make([0.8, 0.5], 0))
        c.drawPath(p, q)
        lab(c, "$", 8.5, 3.75 + 6.85 * i, 2.3, BLACK(), pt("ffd45c", 0.55))


def strapr(c):
    """Красная лента «кредит», 380 на 664."""
    c.drawRect(skia.Rect.MakeWH(380, 664), pt(sh=lin(0, 0, 380, 0, ["ff5a58", "e0303c", "b01c34"])))
    for x in (22, 330):
        c.drawRect(skia.Rect.MakeXYWH(x, 0, 28, 664), pt("ffe0c0"))
    c.save()
    c.translate(190, 332)
    c.rotate(-90)
    lab(c, "КРЕДИТ", 0, 0, 120, BLACK(), pt("ffffff"))
    c.restore()


def badge(fired):
    """Пропуск, 17 на 11."""
    def f(c):
        c.drawPath(rr(0, 0, 17, 11, 0.7), pt(sh=lin(0, 0, 0, 11, ["ffffff", "e8ecfa"])))
        c.drawRect(skia.Rect.MakeXYWH(0, 0.0, 17, 2.9), pt("2450c0"))
        lab(c, "БАНК «МЕГАПОЛИС»", 8.5, 1.62, 1.0 * min(1, 14.5 / lwid("БАНК «МЕГАПОЛИС»", 1.0, BLACK())), BLACK(), pt("ffffff"))
        c.save()
        c.clipPath(rr(0.8, 3.6, 5.2, 6.5, 0.3), skia.ClipOp.kIntersect, True)
        c.drawRect(skia.Rect.MakeXYWH(0.8, 3.6, 5.2, 6.5), pt("a8bcec"))
        c.drawPath(ell(3.4, 6.2, 1.30, 1.62), pt("33407c"))  # силуэт вместо лица
        c.drawPath(ell(3.4, 10.4, 2.45, 2.35), pt("33407c"))
        c.drawPath(poly([(3.05, 8.2), (3.75, 8.2), (3.95, 10.4), (3.4, 11), (2.85, 10.4)]), pt("d83048"))
        c.restore()
        lab(c, "ВАДИМ", 11.45, 4.85, 1.72, BLACK(), pt("18204c"))
        lab(c, "сотрудник банка", 11.5, 6.95, 0.62, kit.SANS(True), pt("4c5a90"))
        c.drawRect(skia.Rect.MakeXYWH(6.9, 8.0, 9.2, 1.75), pt("ffe0dc"))
        lab(c, "КРЕДИТ 300 000 $", 11.5, 8.88, 0.80 * min(1, 8.5 / lwid("КРЕДИТ 300 000 $", 0.80, BLACK())), BLACK(), pt("c0202c"))
        if fired:
            c.save()
            c.translate(9.6, 8.25)
            c.rotate(-9)
            c.translate(-t01.SW / 2, -t01.SH / 2)
            t01.fired(c)
            c.restore()

    return f


def init5():
    if "pl5" in _D:
        return
    t01.init()
    tx = Tex(4096, 6400)
    DG.drawings(tx, 0.62)
    tx.add("strapr", 380, 664, strapr, 0.62)
    tx.add("lid0", 34, 33, lidart(False), 38), tx.add("lid1", 34, 33, lidart(True), 38)
    tx.add("bed", 17, 35, empty_, 36)
    for nm, s, col in (("p1", "ТЫ · 300 000 $", "5cffa8"), ("p1d", "ТЫ · 300 000 $", "4c5684"), ("p2", "В КРЕДИТ · 300 000 $", "ff5c5c"), ("p2d", "??? · 300 000 $", "4c5684")):
        tx.add(nm, 16, 3.4, plq(s, 0, 0, col), 52)
    tx.add("bdg0", 17, 11, badge(False), 110), tx.add("bdg1", 17, 11, badge(True), 110)
    keep = dict(DG._B)
    DG._B.clear()
    _D["bun"] = [DG.bundle(tx, v) for v in range(3)]
    a = tx.r["strap"]
    tx.r["strap"] = tx.r["strapr"]
    _D["bunr"] = [DG.bundle(tx, v) for v in (3, 4, 5)]
    tx.r["strap"] = a
    DG._B.clear()
    DG._B.update(keep)
    g = Geo()  # нижняя половина кейса
    w, d, z = CX_, CY_, CZ_
    for s in (-1, 1):
        g.box((s * (w + 0.16), 0, z / 2 + 0.15), (0.32, 2 * d + 0.64, z + 0.3), ALU, ch=0.05)
        g.box((0, s * (d + 0.16), z / 2 + 0.15), (2 * w + 0.64, 0.32, z + 0.3), ALU, ch=0.05)
        for sy in (-1, 1):
            for zz in (0.35, z):
                pillow(g, (s * (w + 0.18), sy * (d + 0.18), zz), (0.42, 0.42, 0.36), RBR, 3.0, None, 18, 10)
        g.box((s * (w - 0.06), 0, z / 2 + 0.15), (0.12, 2 * d, z), FEL)
        g.box((0, s * (d - 0.06), z / 2 + 0.15), (2 * w, 0.12, z), FEL)
    g.box((0, 0, 0.10), (2 * w, 2 * d, 0.20), FEL)
    g.box((0, 0, z / 2 + 0.05), (0.26, 2 * d, z), FEL, ch=0.04)
    for s in (-1, 1):
        x0 = s * (w + 0.13) / 2
        quad(g, (x0 - 2.70, -d + 0.14, 0.215), (1, 0, 0), (0, 1, 0), 5.40, 2 * d - 0.28, FELT, tx.full("bed"))
    g.tube([(-1.5, -d - 0.35, 1.0), (-1.4, -d - 1.0, 1.0), (1.4, -d - 1.0, 1.0), (1.5, -d - 0.35, 1.0)], 0.22, RBR, 12)
    _D["case"] = g.done()
    for on in (0, 1):  # крышка: петля в нуле, открыта — стоит, нутром к нам
        g = Geo()
        g.box((0, 0.45, d + 0.3), (2 * w + 0.64, 0.9, 2 * d + 0.6), ALU, ch=0.08)
        for i in range(7):
            g.box((-w + 0.9 + i * (2 * w - 1.8) / 6, 0.94, d + 0.3), (0.5, 0.08, 2 * d - 0.6), CASE)
        for s in (-1, 1):
            for zz in (0.4, 2 * d + 0.2):
                pillow(g, (s * (w + 0.12), 0.45, zz), (0.44, 0.60, 0.44), RBR, 3.0, None, 18, 10)
        for s in (-1, 1):
            g.box((s * 3.4, 0.30, 2 * d + 0.74), (1.0, 0.5, 0.30), CHRM, ch=0.05)
        quad(g, (-w + 0.05, -0.012, 0.35), (1, 0, 0), (0, 0, 1), 2 * w - 0.1, 2 * d - 0.1, FELT, tx.full(f"lid{on}"))
        if on:
            quad(g, (-w + 0.05, -0.02, 0.35), (1, 0, 0), (0, 0, 1), 2 * w - 0.1, 2 * d - 0.1, lum("ffffff", 0.0, tex=1), tx.full("lid1"))
        _D["lid", on] = g.done()
    for nm in ("p1", "p1d", "p2", "p2d"):
        g = Geo()
        quad(g, (-2.55, 0, 0), (1, 0, 0), (0, 0, 1), 5.1, 5.1 * 3.4 / 16, lum("ffffff", 0.0, tex=1), tx.full(nm))
        _D[nm] = g.done()
    for i in (0, 1):  # пропуск: лежит, верх к +y
        g = Geo()
        g.box((0, 0, 0.05), (17 * CM * 0.80, 11 * CM * 0.80, 0.10), CRDB, ch=0.03)
        g.face([(-2.24, -1.44, 0.104), (2.24, -1.44, 0.104), (2.24, 1.44, 0.104), (-2.24, 1.44, 0.104)], CRD, tx.full(f"bdg{i}"))
        g.box((0, 1.62, 0.10), (0.9, 0.5, 0.12), CHRM, ch=0.03)
        g.lathe([(0.22, 0), (0.22, 0.30), (0, 0.32)], CHRM, T_(0, 1.95, 0.02), 16)
        _D["bdg", i] = g.done()
    gt, gp = t01.desktop()
    sk, skp = t04.night7()
    pl = Place(tx.done(), gt, gp, sk, skp, L=(-0.54, -0.56, 0.63), fog=(20, 34, 84, 60.0, 200.0, 1, 1), GW=np.full((256, 256), 255, "u1"), gw=(-100.0, 100.0, 256 / 200.0, 1.0), wet=0.18, hgt=12.0, dark=0.5)
    pl.tn = np.array([0.82, 0.84, 0.98])
    _D["pl5"] = pl


NB = 30


def packs(X, t, side, T, B, h0=9.0):
    """Тридцать пачек падают в свою половину: ряд за рядом."""
    q = rnd(50 + side)
    x0 = side * (CX_ + 0.13) / 2
    for i in range(NB):
        a = T[0] + (T[1] - T[0] - 0.22) * i / (NB - 1)
        f = in_(t, a, a + 0.22, 1.8)
        dx, dy, r = q.uniform(-0.05, 0.05), q.uniform(-0.04, 0.04), q.uniform(-1.6, 1.6)
        if f <= 0:
            continue
        n = t - a - 0.22
        z = h0 * (1 - f) if n < 0 else 0.10 * abs(sin(n * 18)) * exp(-n * 12)
        X.add(B[i % 3], T_(x0 + dx, -CY_ + 1.28 + 2.33 * (i % 5) + dy, 0.24 + 0.415 * (i // 5) + z) @ R_("z", r + 40 * (1 - f) * q.uniform(-1, 1)) @ R_("x", 50 * (1 - f) * q.uniform(-1, 1)) @ S_(B7 * 1.0, B7 * 0.99, B7 * 0.98))


def lanyard(X, P0, t):
    """Синяя лента от пропуска петлёй."""
    g = Geo()
    x, y, z = P0
    P = [(x, y, z + 0.1), (x - 0.5, y + 1.0, z + 0.30), (x - 1.7, y + 2.1, z + 0.16), (x - 1.0, y + 3.6, z + 0.14), (x + 1.2, y + 3.3, z + 0.16), (x + 1.5, y + 1.7, z + 0.30), (x + 0.15, y + 0.1, z + 0.12)]
    F.limb(g, P, [(0.16, 0.035)] * 7, LAN, 8, 50, (1, 0, 0))
    X.add(g.done())


ZT = 0.24 + 0.415 * 6 + 0.02  # верх денег


def s5(t):
    """Кейс хлопается на стол, крышка вверх: «600 000 $». Левая половина засыпается, правую закрывают пачки «кредит», сверху — пропуск Вадима."""
    init5()
    X = Heap()
    n = t - SLAMC
    f = in_(t, T5 - 0.12, SLAMC, 1.7)
    z = 12.0 * (1 - f) if n < 0 else 0.30 * abs(sin(n * 14)) * exp(-n * 9)
    M = T_(0, 0, z) @ R_("y", -8 * (1 - f)) @ R_("x", 6 * (1 - f))
    X.add(_D["case"], M)
    k = back(t, *LID, 0.8)
    a = mix(90, -14, k)
    on = lit_(t, NUM[0])
    X.add(_D["lid", int(on)], M @ T_(0, CY_ + 0.30, CZ_ + 0.34) @ R_("x", a))
    g1 = lit_(t, HALF1[1] - 0.15)
    g2 = lit_(t, HALF2[1])
    X.add(_D["p1" if g1 else "p1d"], M @ T_(-CX_ / 2 - 0.05, -CY_ - 0.345, 1.75))
    X.add(_D["p2" if g2 else "p2d"], M @ T_(CX_ / 2 + 0.05, -CY_ - 0.345, 1.75))
    if g1:
        X.light((-3, -8.4, 2.4), "5cffa8", 5.0, 0.8)
    if g2:
        X.light((3, -8.4, 2.4), "ff5c5c", 5.0, 0.8)
    if on:
        X.light((0, 2.2, 9.6), "ffd070", 11.0, 0.8)
    packs(X, t, -1, HALF1, _D["bun"])
    packs(X, t, 1, HALF2, _D["bunr"], 11.0)
    b = t - BDG
    if t > BDG - 0.40:  # пропуск падает на кредитную половину
        w = in_(t, BDG - 0.40, BDG, 1.5)
        zz = 12 * (1 - w) if b < 0 else 0.35 * abs(sin(b * 13)) * exp(-b * 9)
        P = np.array([2.95, -1.2, ZT + zz])
        X.add(_D["bdg", 0], T_(*P) @ R_("z", 7 + 70 * (1 - w)) @ R_("x", 60 * (1 - w)) @ S_(1.12))
        lanyard(X, P + [-0.2, 2.1, 0.0], t)
    if 0 < n < 0.7:
        q = rnd(5)
        for i in range(230):
            b_, k_, u = 2 * pi * i / 230, q.uniform(0.35, 1.45), n / 0.7
            e = 1 - (1 - u) ** 2.6
            x, y = max(-1, min(1, 1.35 * cos(b_))) * (CX_ + 0.4), max(-1, min(1, 1.35 * sin(b_))) * (CY_ + 0.4)
            X.ball(SMK if i % 3 else SMKL, (x + 2.8 * e * k_ * cos(b_), y + 2.4 * e * k_ * sin(b_), 0.15 + 1.1 * u * k_ * q.random()), 0.44 * q.uniform(0.5, 1.2) * (0.3 + e) * (1 - u) ** 0.7, (x, y, -0.5))
    X.light((-6.0, -9.0, 13.0), "ffe0b0", 28.0, 0.75, (0.40, 0.56, -0.72), 0.42)
    u1 = io_(t, HALF1[0] - 0.25, HALF1[0] + 0.35)
    u2 = io_(t, HALF1[1] + 0.05, HALF2[0] + 0.25)
    u3 = io_(t, BDG - 0.45, BDG + 0.40)
    u0 = cl((t - LID[0]) / (HALF1[0] - LID[0]))
    E = vlerp((1.9 - 1.6 * u0, -18.4 + 2.6 * u0, 10.2 - 0.6 * u0), (-3.2, -15.2, 13.2), u1)
    A = vlerp((-0.1, 2.0, 4.1), (-0.9, 0.2, 1.7), u1)
    E, A = vlerp(E, (3.6, -15.2, 13.2), u2), vlerp(A, (0.9, 0.2, 1.7), u2)
    E, A = vlerp(E, (2.2, -11.2, 12.8), u3), vlerp(A, (2.3, -1.9, 1.7), u3)
    sh = shake(t, [(SLAMC, 0.30, 4.6), (BDG, 0.10, 4.0)] + [(HALF1[0] + 0.2 + 0.2 * i, 0.04, 3.0) for i in range(4)])
    return _D["pl5"], X, (E + sh, A + sh * 0.6, 45, 3.0 * (1 - u1) - 2.0 * u1 * (1 - u2) + 2.0 * u2 * (1 - u3)), ((0, 0, 3.0), 13.5), None


def s6(t):
    """Пропуск крупно; падает та же печать: «УВОЛЕН»."""
    init5()
    X = Heap()
    X.add(_D["case"])
    X.add(_D["lid", 1], T_(0, CY_ + 0.30, CZ_ + 0.34) @ R_("x", -14))
    for s, B in ((-1, _D["bun"]), (1, _D["bunr"])):
        packs(X, 1e3, s, (0, 1), B)
    n = t - FIRE
    hop = 0.16 * abs(sin(n * 15)) * exp(-n * 9) if n > 0 else 0.0
    P = np.array([2.95, -1.2, ZT + hop])
    MB = T_(*P) @ R_("z", 7) @ S_(1.12)
    X.add(_D["bdg", int(n > 0)], MB)
    lanyard(X, P + [-0.2, 2.1, 0.0], t)
    z = 9.0 * (1 - in_(t, FIRE - 0.24, FIRE, 1.9)) if n < 0 else 12.0 * in_(t, FIRE + 0.12, FIRE + 0.44, 1.7)
    if t > FIRE - 0.24 and z < 11.6:
        c_ = (MB @ np.array([(9.6 - 8.5) * CM * 0.8, (5.5 - 8.25) * CM * 0.8, 0.11, 1]))[:3]
        X.add(t01._D["stamp"], T_(c_[0] + 0.05 * z, c_[1] + 0.10 * z, c_[2] + z) @ R_("z", 16) @ R_("x", 1.6 * z) @ S_(0.80 * 1.12 * 0.94))
    if 0 < n < 0.6:
        q = rnd(8)
        for i in range(90):
            a, v, r_ = q.uniform(0, 2 * pi), q.uniform(2, 9), 0.012 + 0.036 * q.random() ** 2.4
            p = P + [2.0 * cos(a) + v * n * cos(a), 0.7 * sin(a) + v * n * sin(a), 0.15 + q.uniform(2, 8) * n - 20 * n * n]
            if p[2] > ZT:
                X.ball(t01.REDW, tuple(p), r_)
    X.light((-3.0, -7.0, 12.0), "ffe0b0", 24.0, 0.75, (0.36, 0.42, -0.83), 0.5)
    X.light((3, -8.4, 2.4), "ff5c5c", 6.0, 0.7)
    u = io_(t, T6, FIRE - 0.1)
    w = io_(t, FIRE + 0.25, DUR)
    E = np.array([2.2 + 0.9 * u, -7.4 + 0.2 * u, 8.6 + 1.0 * u - 1.4 * w])
    A = np.array([2.85, -1.45 - 0.35 * w, 2.6])
    sh = shake(t, [(FIRE, 0.22, 4.6)])
    return _D["pl5"], X, (E + sh * 0.6, A + sh, 40, mix(-5.0, 2.0, u) + 2 * w), ((2.5, 0, 3.0), 11.0), None


SHOTS = [(s1, T0, None), (s2, T2, ("рывок", -34, 0, 0.11)), (s3, T3, None), (s4, T4, ("рывок", 0, -30, 0.11)), (s5, T5, None), (s6, T6, None)]
TITLES = []


def top(c, t):
    pass

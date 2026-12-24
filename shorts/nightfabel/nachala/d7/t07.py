"""Три пятна света: шефу подпись, Мише деньги, Юле ничего → туда падает её рюкзак, из него диск → краска на две шубы → визитка под дворником → звонок, красный нос летит в тебя → двери больницы."""
from osnova import *
import figura as F
from korova import ell3, cone, smin, mesh
import r01, t01, t04, t05, t06
import dengi as DG
from veshi7 import CASE, CASD, CHRM, BLKG, RBR
from t05 import pillow, BOXB, FW, DSU, DSC
from t06 import GOL, STL, FOAM7, CRD, NEOD, lit_

T0 = at("Шефу") - 0.05
ON = [T0 + 0.02, at("Мише —") - 0.02, at("А Юле") + 0.05]  # три пятна
SGN = (at("нужна") - 0.05, at("подпись, Мише") + 0.28)  # ручка расписалась
CASHT = at("деньги. А") - 0.04  # пачка легла
NIL = at("ничего. Ей") + 0.02
T2 = at("Ей девятнадцать") - 0.06
BAG = T2 + 0.26  # рюкзак упал
N19 = at("девятнадцать") + 0.10
FLAP = (at("это она") - 0.05, at("подсунула") + 0.06)
DISK = (at("подсунула") + 0.02, at("диск с") + 0.05)
SHOW = (at("с бегемотами") - 0.10, at("бегемотами") + 0.14)
T3 = at("Богачей") - 0.05
TIP = at("она обливает") + 0.02  # ведро опрокинулось
HIT = TIP + 0.34
T4 = at("а тебе") - 0.05
SLAP = T4 + 0.16  # карточка шлёпнулась на стекло
WIP = (at("оставляет") - 0.02, at("оставляет") + 0.34)
T5 = at("Ты звонишь") - 0.05
ANS = at("а она надевает") + 0.0
POP5 = at("она надевает") + 0.10  # нос полез из экрана
NOSE = at("нос и") + 0.02  # щёлкнул на место
T6 = at("и ведёт") - 0.03
OPEN6 = at("детскую") - 0.05
DUR = at("Там лысый") - 0.05
_D = {}

PED = mat2("48589c", "28346c", "0e1436", "050818", "b0c0ff", "3c4c94", hiw=0.7, line=0.7)
PAPM = mat2("ffffff", "e4e4f4", "7884b8", "1a2050", "ffffff", "a0acd8", tex=1, hiw=0, line=0.5)
LEDP = lum("ffffff", 0.0, tex=1)
YEL = mat2("ffc82e", "e8941c", "7c4030", "2c1418", "fff0a0", "f0a83c", hard=0, hiw=0.35, line=1.0)
YELD = mat2("f0a820", "c07418", "603028", "200e14", "ffe490", "d08c30", hard=0, hiw=0.3, line=0.8)
YELB = mat2("8c5420", "5c3420", "24121c", "0c0610", "f0c070", "6c4430", hard=0, hiw=0.1, line=0.5)
LEAT = mat2("9c5c38", "643428", "2a1420", "10080e", "f0b080", "744434", hard=0, hiw=0.6, line=0.8)
WEB = mat2("3c4678", "20284c", "0c1024", "04060f", "9cacf0", "303c70", hard=0, hiw=0.3, line=0.6)
PINM = mat2("ffffff", "ece8f4", "7c84b4", "1a2050", "ffffff", "b0b8e0", hard=0, tex=1, hiw=0.6, line=0.7)
SPRR = mat2("ff5a50", "d0283c", "5c102c", "20060f", "ffd0c0", "ff7060", hard=0, hiw=1.0, line=0.8)
FURW = [mat2(a, b, c, "2c2a5c", "ffffff", b, hard=0, line=l, hiw=0.1) for a, b, c, l in (("ffffff", "dcdcf4", "7880c0", 0.25), ("f0eefc", "c4c8ec", "6870b0", 0.2), ("dcdcf4", "a8aedc", "5058a0", 0.2))]
FURB = [mat2(a, b, c, "10080e", "ffd8a8", b, hard=0, line=l, hiw=0.1) for a, b, c, l in (("a86c44", "744430", "2c1820", 0.25), ("8c5438", "5c3428", "24121c", 0.2), ("c08454", "8c5838", "382028", 0.2))]
FURR = [mat2(a, b, c, "28040f", "ffb0a8", b, hard=0, line=l, hiw=0.7) for a, b, c, l in (("ff4038", "d81c30", "6c0c28", 0.25), ("ec2c34", "b81430", "580a24", 0.2), ("ff5c4c", "e02838", "7c1030", 0.2))]
REDP = mat2("ff4438", "dc1c30", "700c28", "28040f", "ffd0c8", "ff5c4c", hard=0, hiw=0.35, line=0.12)
VELN = mat2("30285c", "1a1640", "0a081e", "030208", "8078c0", "28204c", hard=0, hiw=0.2, line=0.8)
GEM = mat2("f4fcff", "a8dcff", "4070d0", "102050", "ffffff", "8cc0ff", hiw=1.0, line=0.8)
TIN = mat2("dfe6f8", "a4b0d4", "44508a", "10163a", "ffffff", "8c9cd8", hard=0, hiw=1.0, line=0.9)
SHLD = mat2("32447c", "18244c", "080c20", "030510", "c8dcff", "3c5498", hard=0, hiw=0.5, line=0.3, ref=0.30)
SHLL = mat2("4c62a4", "283a70", "0c1434", "030510", "e0ecff", "5c78c0", hard=0, hiw=0.5, line=0.0, ref=0.30)
HOOD = mat2("3c64d0", "2038a0", "0a1450", "040820", "d0e0ff", "4060c8", hard=0, hiw=0.9, line=0.8, ref=0.15)
PHN = mat2("3a4468", "20284a", "0c1024", "04060f", "c0ccf4", "54649c", hard=0, hiw=0.9)
SCRM = lum("ffffff", 0.25, tex=1)
NOSER = mat2("ff5c4c", "e02434", "7c1030", "30061a", "ffece4", "ff7a60", hard=0, hiw=1.0, line=0.9)
ELAS = mat2("f4f0ff", "b8b0dc", "5c5490", "1c1840", "ffffff", "9c94cc", hard=0, hiw=0.3, line=0.6)
RNG5 = lum("8cd0ff", 0.7)
HWAL = mat2("4c68a8", "304880", "121c44", "060a1e", "c0d4ff", "3c5494", hiw=0, line=0.5)
HWAL2 = mat2("5c7cbc", "3c5894", "182450", "060a1e", "c0d4ff", "4864a4", hiw=0, line=0.5)
DFR = mat2("e4ecff", "a0b0dc", "3c4c88", "10183c", "ffffff", "8ca0d8", hiw=0.8, line=0.8)
WRM = lum("ffe0a0", 0.35)
WRMP = lum("ffffff", 0.18, tex=1)
STEPY = lum("ffc82e", 0.8)


def lab_(c, s, x, y, h, w, col, f=None):
    f = f or BLACK()
    lab(c, s, x, y, h * min(1, w / lwid(s, h, f)), f, pt(col))


# ------------------------------------------------------------ три пятна
def tagart(a, b, col):
    def f(c):
        c.drawPath(rr(0, 0, 18, 7, 0.7), pt("0c1030"))
        c.drawPath(rr(0.2, 0.2, 17.6, 6.6, 0.6), pt(col, 1, 0.22))
        lab_(c, a, 9, 2.15, 2.2, 15, "c8d4ff")
        lab_(c, b, 9, 4.9, 2.7, 15.6, col)

    return f


def paper(c):
    c.drawRect(skia.Rect.MakeWH(16, 21), pt("fffdf6"))
    lab_(c, "КРЕДИТ", 8, 2.4, 2.0, 12, "20264c")
    for i in range(7):
        c.drawRect(skia.Rect.MakeXYWH(1.6, 4.6 + 1.35 * i, 12.8 - 2.2 * (i % 3), 0.42), pt("8c98c4"))
    c.drawRect(skia.Rect.MakeXYWH(1.6, 18.2, 12.8, 0.16), pt("20264c"))
    lab_(c, "подпись", 3.4, 19.4, 1.1, 4, "4c5890", BOLD())


SIGNP = [(-1.9, -2.55), (-1.55, -1.75), (-1.35, -2.75), (-1.05, -1.95), (-0.85, -2.65), (-0.45, -2.1), (-0.25, -2.6), (0.15, -2.2), (0.45, -2.55), (1.1, -2.3), (1.9, -2.25)]


def discg(tx, K=1.0):
    """Диск: верх к +z, радиус 2·K, рисунок «БЕГЕМОТЫ · БРАЧНЫЙ СЕЗОН»."""
    g = Geo()
    g.lathe([(0.25 * K, 0), (2.0 * K, 0), (2.0 * K, 0.05), (0.25 * K, 0.05)], DSU, None, 80)
    a = np.linspace(0, 2 * pi, 81)
    u = lambda r, b: (6 + r / CM * cos(b), 6 - r / CM * sin(b))
    for i in range(80):
        P = [(r * K * cos(b), r * K * sin(b), 0.056) for r, b in ((1.94, a[i]), (1.94, a[i + 1]), (0.27, a[i + 1]), (0.27, a[i]))]
        g.face(P, DSC, tx.uv("bad", u(1.94, a[i]), u(1.94, a[i + 1]), u(0.27, a[i + 1]), u(0.27, a[i])))
    return g.done()


def pinart(k):
    def f(c):
        o = lambda r, col: c.drawCircle(5, 5, r, pt(col))
        if k == 0:
            o(5, "e02440"), o(4.4, "ffffff"), lab_(c, "19", 5, 5.1, 5.4, 7.2, "e02440")
        elif k == 1:  # бегемот
            o(5, "3cb878")
            c.drawPath(ell(5, 5.6, 3.1, 2.5), pt("8c6c90")), c.drawPath(ell(5, 3.7, 2.1, 1.8), pt("8c6c90"))
            for s in (-1, 1):
                c.drawCircle(5 + s * 1.7, 2.1, 0.62, pt("8c6c90")), c.drawCircle(5 + s * 0.95, 3.3, 0.42, pt("ffffff")), c.drawCircle(5 + s * 0.95, 3.35, 0.22, pt("1a1030"))
                c.drawPath(ell(5 + s * 1.2, 5.3, 0.36, 0.5), pt("4c3050"))
            c.drawPath(kit.curve([(3.0, 6.7), (5, 7.5), (7.0, 6.7)]), pt("4c3050", 1, 0.34, cap=1))
        elif k == 2:  # шубам нет
            o(5, "ffffff")
            lab_(c, "ШУБЫ", 5, 5.1, 2.6, 7.6, "20264c")
            c.drawCircle(5, 5, 4.2, pt("e02440", 1, 0.9)), c.drawLine(2.1, 7.9, 7.9, 2.1, pt("e02440", 1, 0.9))
        else:
            o(5, "ff7ab0")
            c.drawPath(kit.curve([(5, 8), (1.7, 4.6), (2.6, 2.4), (5, 3.6), (7.4, 2.4), (8.3, 4.6)], True), pt("ffffff"))

    return f


def bagf(p):
    """Рюкзак: мягкий короб с карманом."""
    x, y, z = np.abs(p[..., 0]), p[..., 1], p[..., 2]
    w = 2.75 - 0.35 * np.clip((z - 5.0) / 4.5, 0, 1) + 0.10 * np.sin(z * 2.1 + 0.8)
    d = 1.55 - 0.15 * np.clip((z - 5.0) / 4.5, 0, 1)
    q = np.stack([x - (w - 0.8), np.abs(y) - (d - 0.8), np.abs(z - 4.55) - (4.5 - 0.8)], -1)
    b = np.linalg.norm(np.maximum(q, 0), axis=-1) + np.minimum(q.max(-1), 0) - 0.8
    q = np.stack([x - 1.45, np.abs(y + 1.75) - 0.25, np.abs(z - 2.35) - 1.15], -1)
    k = np.linalg.norm(np.maximum(q, 0), axis=-1) + np.minimum(q.max(-1), 0) - 0.62
    s = ell3(np.stack([x, y, z], -1), (2.75, 0.1, 2.0), (0.75, 1.0, 1.75))
    return smin(smin(b, k, 0.18), s, 0.12)


def bag(tx):
    if "bag" in _D:
        return
    _D["bag"] = mesh(bagf, (-3.7, -2.9, -0.1), (3.7, 1.8, 9.4), 0.115, YEL, lambda v: np.full((len(v), 2), -1.0))
    g = Geo()
    g.lathe([(1.0, 0), (0, 0)], YELB, T_(0, 0, 9.08) @ S_(1.9, 1.0, 1), 30)  # горловина
    for s in (-1, 1):  # ремни кармана и пряжки
        g.box((s * 0.95, -2.66, 2.55), (0.42, 0.10, 2.5), LEAT, ch=0.03)
        g.box((s * 0.95, -2.74, 1.9), (0.62, 0.08, 0.50), GOL, ch=0.03)
        P = [(s * 1.5, 1.45, 8.4), (s * 2.5, 2.3, 7.6), (s * 2.9, 2.7, 4.8), (s * 2.6, 2.0, 1.6)]
        F.limb(g, P, [(0.40, 0.12)] * 4, WEB, 10, 40, (1, 0, 0))
    a = np.linspace(0, pi, 21)  # петля сверху
    F.limb(g, [(0.75 * cos(b), 1.35, 8.95 + 1.1 * sin(b)) for b in a[::4]], [(0.10, 0.22)] * 6, LEAT, 10, 40, (0, 1, 0))
    g.tube([(x, -2.30 - 0.36 * math.sqrt(max(0, 1 - (x / 2.1) ** 2)), 3.72) for x in np.linspace(-1.75, 1.75, 21)], 0.055, YELD, 6)
    # баллончик в боковом кармане
    C_ = T_(3.0, -0.1, 2.6) @ R_("y", 7)
    g.lathe([(0, 0), (0.62, 0), (0.62, 2.7), (0.52, 2.95), (0.30, 3.05)], SPRR, C_, 30)
    g.lathe([(0.63, 0.9), (0.63, 1.9)], FOAM7, C_, 30)
    g.lathe([(0.26, 3.05), (0.26, 3.45), (0.18, 3.5), (0, 3.5)], CASE, C_, 20)
    for i, (x, z, r) in enumerate(((-0.05, 6.0, 1.02), (-1.75, 5.35, 0.72), (1.72, 5.55, 0.78), (0.95, 4.35, 0.52))):
        M = T_(x, -1.62, z) @ FW @ R_("z", (-8, 14, 10, -12)[i])
        g.lathe([(r, 0), (r, 0.07), (r * 0.90, 0.16)], GOL if i == 0 else CHRM, M, 40)
        b = np.arange(40) / 40 * 2 * pi
        x0, y0, k, _, _ = tx.r[f"pin{i}"]
        g.face([(r * 0.93 * cos(a_), r * 0.93 * sin(a_), 0.165) for a_ in b], PINM, [(x0 + (5 + 4.95 * cos(a_)) * k, y0 + (5 - 4.95 * sin(a_)) * k) for a_ in b], M)
    _D["bagd"] = g.done()
    # клапан: петля в нуле, перегибается вперёд и вниз
    L = [(0.0, 0.0), (-0.7, 0.38), (-1.8, 0.42), (-2.75, 0.10), (-3.15, -0.75), (-3.20, -1.7)]
    P = np.array(L)
    s = np.linspace(0, 1, 31)
    ys, zs = (np.interp(s, np.linspace(0, 1, 6), P[:, j]) for j in (0, 1))
    ys, zs = (np.convolve(np.pad(v, 3, "edge"), np.ones(7) / 7, "valid") for v in (ys, zs))
    x = np.linspace(-1, 1, 25)
    w = 2.45 - 0.75 * np.clip((s - 0.78) / 0.22, 0, 1) ** 2.2
    V = np.stack([x[None] * w[:, None], np.repeat(ys[:, None], 25, 1), zs[:, None] - 0.22 * np.abs(x[None]) ** 3], -1)
    n = np.cross(np.gradient(V, axis=1), np.gradient(V, axis=0))
    n /= np.linalg.norm(n, axis=-1, keepdims=True) + 1e-9
    n = np.where((n[..., 2:] - n[..., 1:2]) < 0, -n, n)
    from wheels import grid

    g = Geo()
    u = np.full((31, 25, 2), -1.0)
    grid(g, V + n * 0.12, n, YEL, u), grid(g, V, -n, YELD, u)
    ed = [tuple(p) for p in np.concatenate([V[:, 0], V[-1, 1:-1], V[::-1, -1]]) + [0, 0, 0.03]]
    g.tube(ed, 0.13, YELD, 8)
    for q in (-1, 1):
        g.tube([tuple(V[i, 12 + q * 6] + n[i, 12 + q * 6] * 0.2) for i in range(8, 31, 2)], 0.14, LEAT, 8)
    _D["flap"] = g.done()


def init1():
    if "pl1" in _D:
        return
    t01.init()
    tx = Tex(4096, 5200)
    DG.drawings(tx, 0.5)
    tx.add("jute", 8, 9.5, t06.jute, 130), tx.add("lab", 1, 1, lambda c: None, 8)
    tx.add("pend", 3, 3, lambda c: (c.drawCircle(1.5, 1.5, 1.5, pt("ffd870")), lab(c, "В", 1.5, 1.53, 1.6, BLACK(), pt("6c2c18"))), 100)
    for i, (a, b, col) in enumerate((("ШЕФУ", "ПОДПИСЬ", "ff5c5c"), ("МИШЕ", "ДЕНЬГИ", "ffd45c"), ("ЮЛЕ", "НИЧЕГО", "5cc8ff"))):
        tx.add(f"tg{i}", 18, 7, tagart(a, b, col), 50), tx.add(f"td{i}", 18, 7, tagart(a, "· · ·", "3c4880"), 50)
    tx.add("ppr", 16, 21, paper, 46), tx.add("bad", 12, 12, t05.disk_bad, 150)
    for i in range(4):
        tx.add(f"pin{i}", 10, 10, pinart(i), 40)
    t06._D["txc"] = tx
    t06.doll()
    bag(tx)
    _D["disc"] = discg(tx, 1.25)
    keep = dict(DG._B)
    DG._B.clear()
    _D["bun"] = [DG.bundle(tx, v) for v in range(3)]
    DG._B.clear(), DG._B.update(keep)
    g = Geo()  # тумба
    g.lathe([(0, 0), (4.4, 0), (4.4, 0.5), (4.1, 0.6), (4.1, 3.1), (4.4, 3.2), (4.4, 3.5), (4.25, 3.6), (0, 3.6)], PED, None, 72)
    g.lathe([(4.42, 3.28), (4.48, 3.35), (4.42, 3.42)], GOL, None, 72), g.lathe([(4.42, 0.2), (4.48, 0.27), (4.42, 0.34)], GOL, None, 72)
    _D["ped"] = g.done()
    for i in range(3):
        for k in "gd":
            g = Geo()
            n = 20
            x0, y0, kk, _, _ = tx.r[f"t{k}{i}"]
            A = np.linspace(-0.62, 0.62, n + 1)
            f = lambda a, z: (4.16 * sin(a), -4.16 * cos(a), z)
            for j in range(n):
                u = lambda q: x0 + 18 * q / n * kk
                g.face([f(A[j], 0.85), f(A[j + 1], 0.85), f(A[j + 1], 2.85), f(A[j], 2.85)], LEDP, [(u(j), y0 + 7 * kk), (u(j + 1), y0 + 7 * kk), (u(j + 1), y0), (u(j), y0)])
            _D["tg", i, k] = g.done()
    g = Geo()
    g.box((0, 0, 0.10), (6.0, 7.6, 0.20), t04.FLDR if hasattr(t04, "FLDR") else SPRR, ch=0.05)
    quad(g, (-2.55, -3.35, 0.215), (1, 0, 0), (0, 1, 0), 5.1, 6.7, PAPM, tx.full("ppr"))
    _D["doc"] = g.done()
    gt, gp = t01.desktop()
    sk, skp = t04.night7()
    pl = Place(tx.done(), gt, gp, sk, skp, L=(-0.50, -0.52, 0.69), fog=(14, 22, 60, 40.0, 160.0, 1, 1), GW=np.full((256, 256), 255, "u1"), gw=(-100.0, 100.0, 256 / 200.0, 1.0), wet=0.20, hgt=12.0, dark=0.5)
    pl.tn = np.array([0.46, 0.48, 0.66])
    _D["pl1"] = pl


PX = (-11.0, 0.0, 11.0)


def spots(X, t, k=(1, 1, 1)):
    q = rnd(6)
    for i in range(3):
        if k[i] > 0:
            X.light((PX[i] - 1.0, -3.5, 19.0), "fff0d0", 30.0, 3.4 * k[i], (0.06, 0.19, -0.98), 0.93)
            for j in range(26):  # пылинки в луче
                x, y = q.uniform(-3.4, 3.4), q.uniform(-3.4, 2.0)
                z = 4.0 + (q.uniform(0, 11) - 0.6 * t * q.uniform(0.4, 1.2)) % 11
                X.ball(FOAM7, (PX[i] + x + 0.3 * sin(t + j), y, z), 0.035 + 0.03 * q.random())


def peds(X, on):
    for i in range(3):
        M = T_(PX[i], 0, 0)
        X.add(_D["ped"], M).add(_D["tg", i, "g" if on[i] else "d"], M)


def s1(t):
    """Ручка расписывается, пачки падают к кукле, третья тумба пустая."""
    init1()
    X = Heap()
    on = [lit_(t, q) for q in ON]
    peds(X, (t > SGN[0], t > CASHT, t > NIL))
    spots(X, t, on)
    H = 3.6
    X.add(_D["doc"], T_(PX[0], 0.0, H) @ R_("z", -5) @ S_(0.92))
    # подпись и ручка
    s = cl((t - SGN[0]) / (SGN[1] - SGN[0]))
    Q = T_(PX[0], 0.0, H + 0.21) @ R_("z", -5) @ S_(0.92)
    P = np.array(SIGNP)
    w = np.linspace(0, 1, len(P))
    pos = lambda u: np.array([np.interp(u, w, P[:, 0]), np.interp(u, w, P[:, 1])])
    if s > 0.02:
        g = Geo()
        U = np.linspace(0, s, max(3, int(60 * s)))
        g.tube([(*pos(u), 0.0) for u in U], 0.055, REDP, 6)
        X.add(g.done(), Q)
    p = pos(s)
    z = 3.0 * (1 - out(t, T0 - 0.1, SGN[0], 2.0)) + 2.0 * io_(t, SGN[1], SGN[1] + 0.4)
    p = (Q @ np.array([p[0], p[1], 0.03, 1]))[:3] + np.array([0.6, -0.1, 1.0]) * z
    X.add(t01._D["pen"], T_(*p) @ t01.stand(np.array([0.60, -0.10, 0.80]), 25) @ S_(1.0))
    # кукла и деньги
    n = t - CASHT
    M = T_(PX[1] - 0.2, 1.1, H) @ R_("z", 6) @ S_(0.66)
    t06.show_doll(X, M, (-5 + 9 * (n > 0) * exp(-max(n, 0) * 5) * sin(max(n, 0) * 16), 0, 0))
    q = rnd(4)
    for i in range(9):
        a = CASHT - 0.20 + 0.035 * i
        f = in_(t, a, a + 0.20, 1.8)
        if f > 0:
            b = t - a - 0.20
            zz = H + 0.42 * (i // 3) + (10 * (1 - f) if b < 0 else 0.12 * abs(sin(b * 16)) * exp(-b * 9))
            X.add(_D["bun"][i % 3], T_(PX[1] + (-2.0, 0.55, 2.35)[i % 3] * 0.92 + 0.3, -2.45 + 0.12 * (i // 3), zz + 0.02) @ R_("z", 90 + q.uniform(-9, 9)) @ R_("x", 30 * (1 - f)) @ S_(24.0))
    # третья: облачко пыли и больше ничего
    n = t - NIL
    if 0 < n < 0.8:
        for i in range(30):
            a, k = 2 * pi * i / 30, q.uniform(0.6, 1.3)
            e = 1 - (1 - n / 0.8) ** 2.4
            X.ball(SMKL if i % 3 else SMK, (PX[2] + 2.4 * e * k * cos(a), 1.9 * e * k * sin(a), H + 0.15 + 0.8 * e * q.random()), 0.26 * k * (0.3 + e) * (1 - n / 0.8) ** 0.7, (PX[2] + cos(a), sin(a), H - 0.4))
    u1, u2 = io_(t, ON[1] - 0.22, ON[1] + 0.22), io_(t, ON[2] - 0.22, ON[2] + 0.22)
    cx = PX[0] + 11 * (u1 + u2)
    d = 0.5 * cl((t - T0) / (T2 - T0))
    E = np.array([cx + 1.4 - 1.6 * u2, -13.4 + d, 10.6])
    A = np.array([cx, 0.0, 2.3])
    sh = shake(t, [(CASHT, 0.10, 4.0)])
    return _D["pl1"], X, (E + sh, A + sh * 0.6, 45, -3 + 3 * u1 + 3 * u2 - 6 * (u1 * (1 - u1) + u2 * (1 - u2))), ((cx, 0, 4.5), 12.0), None


def s2(t):
    """На пустую тумбу падает жёлтый рюкзак: 19, бегемот, «ШУБЫ» зачёркнуты; клапан откидывается, вылетает диск."""
    init1()
    X = Heap()
    peds(X, (1, 1, 0))
    spots(X, t, (0, 0.6, 1))
    H = 3.6
    n = t - BAG
    f = in_(t, T2 - 0.05, BAG, 1.8)
    sq = 0.13 * exp(-n * 8) * cos(n * 24) if n > 0 else -0.05
    z = H + (11 * (1 - f) if n < 0 else 0.0)
    kk = 0.80
    M = T_(PX[2], 0.3, z) @ R_("z", -9 + 24 * (1 - f)) @ R_("y", 9 * (1 - f)) @ S_(kk * (1 + sq * 0.5), kk * (1 + sq * 0.5), kk * (1 - sq))
    X.add(_D["bag"], M).add(_D["bagd"], M)
    o = back(t, *FLAP, 1.1)
    X.add(_D["flap"], M @ T_(0, 1.30, 8.95) @ R_("x", -172 * o - 5))
    if 0 < n < 0.7:
        q = rnd(5)
        for i in range(80):
            a, k = 2 * pi * i / 80, q.uniform(0.5, 1.4)
            e = 1 - (1 - n / 0.7) ** 2.5
            X.ball(SMKL if i % 3 else SMK, (PX[2] + (2.4 + 2.6 * e * k) * cos(a), (1.8 + 2.2 * e * k) * sin(a), H + 0.1 + 0.7 * e * q.random()), 0.34 * k * (0.3 + e) * (1 - n / 0.7) ** 0.7, (PX[2] + 2.4 * cos(a), 1.8 * sin(a), H - 0.4))
    # диск
    if t > DISK[0]:
        a = out(t, *DISK, 2.2)
        b = io_(t, *SHOW)
        E1 = np.array([PX[2] + 0.2, -11.6, 9.4])
        p0, p1 = np.array([PX[2], 0.0, H + 4.6]), np.array([PX[2] + 0.1, -0.5, H + 9.2])
        p2 = np.array([PX[2] + 0.15, -4.7, H + 5.6])
        p = vlerp(vlerp(p0, p1, a), p2, b)
        w = t - SHOW[1]
        X.add(_D["disc"], T_(*p) @ R_("z", 95 * (1 - a) + 26 * (1 - b)) @ R_("x", 90 - 24 * b + 3 * sin(3 * t)) @ R_("z", 260 * (1 - out(t, DISK[0], SHOW[1], 1.6))))
    pf = max(0, 1 - abs(t - N19 - 0.1) / 0.35)
    X.light((PX[2] - 0.5, -5.5, H + 6.5), "fff0c0", 8.0, 0.9 * pf)
    X.light((PX[2] - 6, -9, 13), "ffe0b0", 24.0, 0.55, (0.45, 0.60, -0.66), 0.42)
    u, v = io_(t, N19 - 0.45, N19 + 0.15), io_(t, FLAP[0], DISK[1])
    E = vlerp(vlerp((PX[2] + 1.6, -15.0, 9.4), (PX[2] - 0.5, -10.6, 9.2), u), (PX[2] + 0.6, -15.2, 11.4), v)
    A = vlerp(vlerp((PX[2], 0, 6.8), (PX[2] - 0.05, 0, 7.6), u), (PX[2] + 0.05, 0, 9.2), v)
    sh = shake(t, [(BAG, 0.24, 4.6)])
    return _D["pl1"], X, (E + sh, A + sh * 0.6, 45, mix(4.0, -2.0, u) * (1 - v)), ((PX[2], 0, 7.5), 12.0), None


# ------------------------------------------------------------ шубы
def coat(seed, fur, w0=1.0):
    """Шуба на портновском манекене; пряди разложены по времени, когда их накроет краской."""
    prof = [(3.55, 0.0), (3.35, 2.0), (3.0, 4.6), (2.6, 7.2), (2.45, 8.8), (2.75, 10.6), (2.55, 11.8), (1.5, 12.7), (0.75, 13.3)]
    R0, Z0 = np.array([p[0] for p in prof]) * w0, np.array([p[1] for p in prof])
    q = rnd(seed)
    G = [Geo() for _ in range(5)]
    base = Geo()
    base.lathe([(float(r) * 0.93, float(z)) for r, z in zip(R0, Z0)], fur[2], S_(1, 0.74, 1), 40)

    def tuft(p, n, L, wd, dn=(0, 0, -1.0)):
        n = unit(np.asarray(n, "f8"))
        s = unit(np.cross(n, [0, 0, 1.0]) + q.uniform(-0.35, 0.35, 3) * 0.6)
        dn = unit(np.asarray(dn, "f8") + 0.42 * n + 0.22 * s * q.uniform(-1, 1))
        a, b, c = p - s * wd, p + s * wd, p + dn * L * 0.55 + n * 0.10
        e = p + dn * L + n * 0.02
        hitx = p[0] + 0.55 * math.sin(p[2] * 1.7 + seed) + 0.3 * math.sin(p[2] * 4.1) + q.uniform(-0.3, 0.3)
        up = p[2] + 0.9 * math.sin(p[0] * 2.3 + seed)
        k = 0 if (up > 12.6 or up < 0.9 or (p[1] > 0.6)) else 1 + int(np.clip((3.2 - hitx) / 6.4 * 4, 0, 3))
        m = fur[int(q.integers(0, 3))]
        G[k].face([a, c - s * wd * 0.8, e, c + s * wd * 0.8, b], m)

    for z in np.arange(0.35, 12.9, 0.36):
        r = float(np.interp(z, Z0, R0))
        m = int(2 * pi * r / 0.36)
        for i in range(m):
            a = 2 * pi * (i + 0.5 * (int(z / 0.36) % 2) + q.uniform(-0.3, 0.3)) / m
            if sin(a) > 0.45:
                continue
            tuft(np.array([r * cos(a), 0.74 * r * sin(a), z + q.uniform(-0.1, 0.1)]), (cos(a), sin(a) / 0.74, 0.12), q.uniform(0.62, 0.95), 0.19)
    for s in (-1, 1):  # рукава
        P = np.array([(s * 2.0 * w0, 0, 11.7), (s * 3.15 * w0, -0.35, 9.4), (s * 3.55 * w0, -0.95, 6.6), (s * 3.35 * w0, -1.45, 4.4)])
        U = np.linspace(0, 1, 17)
        C_ = np.stack([np.interp(U, np.linspace(0, 1, 4), P[:, j]) for j in range(3)], 1)
        F.limb(base, [tuple(p) for p in P], [(0.95, 0.90), (0.98, 0.92), (0.95, 0.90), (1.02, 0.98)], fur[2], 18, 60, (0, 1, 0))
        for i in range(1, 17):
            d = unit(C_[i] - C_[i - 1])
            x = unit(np.cross(d, [0, 1.0, 0]))
            y = np.cross(d, x)
            for j in range(17):
                a = 2 * pi * (j + 0.5 * (i % 2) + q.uniform(-0.3, 0.3)) / 17
                n = x * cos(a) + y * sin(a)
                if n[1] < 0.55:
                    tuft(C_[i] + n * 1.0, n, q.uniform(0.6, 0.9), 0.19, d)
    for i in range(170):  # воротник
        a = 2 * pi * i / 170 * 5
        r = 1.35 + 0.95 * (i / 170)
        p = np.array([r * cos(a) * 1.05, 0.80 * r * sin(a) - 0.25, 13.35 - 1.05 * (i / 170) - 0.6 * max(0, -sin(a))])
        if sin(a) < 0.7:
            tuft(p, (cos(a), sin(a), 0.7), q.uniform(0.8, 1.15), 0.26, (cos(a) * 0.4, sin(a) * 0.4, -0.7))
    base.lathe([(0.78, 12.9), (0.70, 13.6), (0.72, 14.6), (0.86, 14.9), (0.86, 15.05)], VELN, None, 30)
    base.lathe([(0.86, 15.05), (0.90, 15.15), (0.5, 15.35), (0.22, 15.5), (0.34, 15.8), (0.30, 16.15), (0, 16.3)], GOL, None, 30)
    base.lathe([(0.20, -3.0), (0.20, 0.5)], GOL, None, 16)
    for i in range(3):
        a = 2 * pi * i / 3 + 0.5
        base.tube([(0, 0, -2.2), (1.4 * cos(a), 1.4 * sin(a), -2.6), (2.2 * cos(a), 2.2 * sin(a), -3.1)], 0.16, GOL, 10)
    return base.done(), [g.done() for g in G]


def gems(n=15):
    g = Geo()
    for i in range(n):
        a = -pi / 2 + 2.3 * (i / (n - 1) - 0.5)
        p = np.array([1.32 * cos(a), 1.22 * sin(a) - 0.25, 13.55 - 0.55 * max(0, -sin(a)) ** 3])
        r = 0.16 + 0.11 * (1 - abs(2 * i / (n - 1) - 1))
        g.lathe([(0, -r), (r * 0.8, -r * 0.35), (r, 0.1 * r), (r * 0.6, r * 0.6), (0, r * 0.7)], GEM, T_(*p) @ FW, 8)
    M = T_(0, -1.75, 12.55) @ FW
    g.lathe([(0, -0.5), (0.36, -0.2), (0.46, 0.05), (0.28, 0.32), (0, 0.36)], GEM, M, 8)
    return g.done()


def tie():
    g = Geo()
    for s in (-1, 1):
        pillow(g, (s * 0.55, -1.05, 13.75), (0.55, 0.22, 0.36), VELN, 3.0)
    pillow(g, (0, -1.15, 13.75), (0.18, 0.20, 0.20), GOL, 3.0)
    return g.done()


def bucket7():
    g = Geo()
    g.lathe([(0, 0), (1.55, 0), (1.62, 0.1), (2.05, 4.1), (2.18, 4.15), (2.18, 4.3), (2.0, 4.3), (1.9, 4.0), (1.5, 0.3), (0, 0.25)], TIN, None, 48)
    for z, r in ((1.0, 1.72), (3.1, 1.95)):
        g.lathe([(r, z - 0.07), (r + 0.06, z), (r, z + 0.07)], CHRM, None, 48)
    g.tube([(2.1 * cos(a), 0, 4.0 + 2.6 * sin(a)) for a in np.linspace(0, pi, 21)], 0.09, CHRM, 8)
    g.lathe([(1.86, 3.55), (0, 3.6)], REDP, None, 40)
    return g.done()


def init3():
    if "pl3" in _D:
        return
    tx = Tex(1024, 512)
    tx.add("pin1", 10, 10, pinart(1), 30)
    _D["ct"] = [(coat(3, FURW), -4.1), (coat(8, FURB, 1.04), 4.2)]
    _D["gem"], _D["tie"], _D["bkt"] = gems(), tie(), bucket7()
    g = Geo()
    b = np.arange(30) / 30 * 2 * pi
    x0, y0, k, _, _ = tx.r["pin1"]
    g.face([(1.05 * cos(a), 1.05 * sin(a), 0) for a in b], PINM, [(x0 + (5 + 4.95 * cos(a)) * k, y0 + (5 - 4.95 * sin(a)) * k) for a in b], T_(0, -1.98, 2.1) @ R_("x", 90 - 6))
    _D["bks"] = g.done()
    gt, gp = t01.desktop()
    sk, skp = t04.night7()
    pl = Place(tx.done(), gt, gp, sk, skp, L=(-0.55, -0.55, 0.63), fog=(20, 34, 84, 60.0, 200.0, 1, 1), GW=np.full((256, 256), 255, "u1"), gw=(-100.0, 100.0, 256 / 200.0, 1.0), wet=0.25, hgt=16.0, dark=0.5)
    pl.tn = np.array([0.72, 0.76, 0.94])
    _D["pl3"] = pl
    q = rnd(17)  # капли волны: цель, время вылета, радиус, занос
    N = 620
    _D["wav"] = dict(tx=q.uniform(-7.4, 7.6, N), tz=q.uniform(2.0, 13.6, N), t0=np.sort(q.uniform(0, 0.34, N)), r=0.07 + 0.26 * q.random(N) ** 2.2, y=q.uniform(-2.6, 0.4, N), s=q.uniform(0.4, 1.6, N))


BP = np.array([9.6, -5.5, 15.2])


def s3(t):
    """Две шубы при брильянтах и бабочке; ведро опрокидывается, красная волна накрывает обе."""
    init3()
    X = Heap()
    H = 3.1
    pr = cl((t - HIT) / 0.36)
    for i, ((b, G), x) in enumerate(_D["ct"]):
        n = t - HIT - (0.12 if i == 0 else 0.0)
        sw = -9 * sin(max(0, n) * 11) * exp(-max(0, n) * 3.2)
        M = T_(x, 0, H) @ R_("y", sw) @ R_("z", (9, -9)[i])
        X.add(b, M).add(G[0], M)
        for k in range(1, 5):  # k = 1 — ближе к ведру
            wet = n > 0.02 + 0.055 * k
            if wet:
                fur = (FURW, FURB)[i]
                X.add(G[k], M, {fur[j]: FURR[j] for j in range(3)})
            else:
                X.add(G[k], M)
        X.add(_D["gem"] if i == 0 else _D["tie"], M)
    # ведро
    f = back(t, TIP - 0.62, TIP - 0.12, 0.8)
    tip = io_(t, TIP - 0.10, TIP + 0.22)
    P = BP + np.array([9 * (1 - f), 0, 3 * (1 - f)])
    B = T_(*P) @ R_("y", -128 * tip + 14 * (1 - f)) @ S_(1.15)
    X.add(_D["bkt"], B).add(_D["bks"], B)
    # волна
    W = _D["wav"]
    m = (B @ np.array([0, 0, 4.0, 1]))[:3]
    for i in range(len(W["r"])):
        a = t - TIP - 0.06 - W["t0"][i]
        if a <= 0:
            continue
        T_f = 0.26 + 0.02 * (7 - W["tx"][i])
        q0 = np.array([7.2, -5.0, 14.6])
        q1 = np.array([W["tx"][i], W["y"][i] - 1.9, H + W["tz"][i]])
        u = a / T_f
        r = W["r"][i]
        if u < 1:
            p = q0 + (q1 - q0) * u + np.array([0, -1.0, 2.6]) * 4 * u * (1 - u) * 0.5
            X.ball(REDP, tuple(p), r * (0.7 + 0.6 * sin(pi * min(1, u))), tuple(p + (q0 - q1) * 0.05))
        else:  # отлетели брызги, остальное потекло вниз
            b = a - T_f
            if i % 3 == 0 and b < 0.8:
                v = np.array([(W["s"][i] - 1) * 9, -5 * W["s"][i], 3.0 * W["s"][i]])
                p = q1 + v * b - np.array([0, 0, 15 * b * b])
                if p[2] > 0.1:
                    X.ball(REDP, tuple(p), 0.55 * r)
    q = rnd(44)  # языки краски
    g = Geo()
    for i in range(44):
        a = t - TIP - 0.04 - 0.28 * i / 44
        q0 = np.array([7.2, -5.0, 14.6]) + q.uniform(-0.8, 0.8, 3)
        q1 = np.array([q.uniform(-6.6, 6.8), q.uniform(-4.4, -2.6), H + q.uniform(3.0, 12.6)])
        k, w = q.uniform(1.4, 3.0), q.uniform(0.30, 1.05)
        T_f = 0.28 + 0.02 * (7 - q1[0])
        u1 = a / T_f
        u0 = max(0.0, u1 - q.uniform(0.35, 0.7))
        u1 = min(u1, 1.06)
        if u1 - u0 < 0.05:
            continue
        P = []
        for u in np.linspace(u0, u1, 7):
            P.append(tuple(q0 + (q1 - q0) * u + np.array([0.25 * sin(9 * u + i), -k * 0.5, k + 0.3 * sin(7 * u + 2 * i)]) * 4 * u * (1 - u) * 0.6))
        W7 = [(w * z_, w * z_ * 0.7) for z_ in (0.10, 0.42, 0.62, 0.85, 1.05, 1.0, 0.35)]
        F.limb(g, P, W7, REDP, 12, 60, (0, 1, 0))
    if g.V:
        X.add(g.done())
    # подтёки с подола и лужа
    n = t - HIT - 0.10
    if n > 0:
        q = rnd(31)
        g = Geo()
        for (_, x) in _D["ct"]:
            for i in range(15):
                a = -pi * (0.06 + 0.88 * i / 14)
                l = min(H - 0.05, 5.5 * max(0, n - 0.35 * q.random()) * q.uniform(0.4, 1.3))
                p = np.array([x + 3.5 * cos(a), 3.5 * 0.74 * sin(a), H + 0.3])
                w = q.uniform(0.07, 0.17)
                if l > 0.1:
                    g.tube([tuple(p), tuple(p - [0, 0, l * 0.6]), tuple(p - [0, 0, l])], w, REDP, 8)
                    X.ball(REDP, tuple(p - [0, 0, l]), w * 1.5)
            r = 4.6 * out(t, HIT + 0.35, T4 + 0.3, 2.0)
            if r > 0.2:
                A_ = np.linspace(0, 2 * pi, 49)[:-1]
                R1 = r * (1 + 0.10 * np.sin(5 * A_ + x) + 0.06 * np.sin(9 * A_))
                g.face([(x + a_ * cos(b_), -1.0 + 0.72 * a_ * sin(b_), 0.05) for a_, b_ in zip(R1, A_)], REDP)
        if g.V:
            X.add(g.done())
    X.light((-9.0, -11.0, 17.0), "ffe6c0", 34.0, 0.85, (0.44, 0.52, -0.62), 0.46)
    X.light((10, 4, 10), "5c9cff", 20.0, 0.6)
    u = io_(t, TIP - 0.55, TIP)
    w = io_(t, HIT, T4)
    E = vlerp(vlerp((-3.6, -23.5, 11.5), (-0.6, -26.5, 11.0), u), (0.6, -23.0, 9.0), w)
    A = vlerp(vlerp((-0.6, 0, 9.0), (0.6, 0, 10.4), u), (0.0, 0, 8.4), w)
    sh = shake(t, [(HIT, 0.34, 4.0)])
    return _D["pl3"], X, (E + sh, A + sh * 0.6, 45, mix(-3.0, 3.0, u) * (1 - 0.7 * w)), ((0, 0, 8.0), 16.0), None


# ------------------------------------------------------------ визитка под дворником
def cardart(c):
    """Визитка 18 на 11, от руки."""
    c.drawPath(rr(0, 0, 18, 11, 0.5), pt(sh=lin(0, 0, 0, 11, ["fffdf4", "f4ecdc"])))
    c.drawRect(skia.Rect.MakeXYWH(0, 0, 18, 1.0), pt("ffc02c")), c.drawRect(skia.Rect.MakeXYWH(0, 10.0, 18, 1.0), pt("ffc02c"))
    lab_(c, "ЮЛЯ", 6.0, 4.0, 4.4, 9.4, "20264c")
    c.save(), c.translate(11.6, 1.7), c.scale(0.52, 0.52), pinart(1)(c), c.restore()
    lab_(c, "позвони, банкир", 9.0, 7.3, 1.45, 14.5, "4c5890", BOLD())
    lab_(c, "+7 9", 3.4, 9.0, 1.5, 3.6, "20264c")
    q = rnd(4)
    for i in range(7):  # номер смазан краской
        c.drawPath(ell(6.4 + 1.45 * i, 8.95 + q.uniform(-0.25, 0.25), 1.0, 0.62 * q.uniform(0.7, 1.2)), pt("e02434"))
    for x, y in ((16.0, 5.2), (16.5, 6.2), (1.2, 6.0), (15.2, 8.0)):
        c.drawCircle(x, y, 0.24, pt("e02434"))


def init4():
    if "pl4" in _D:
        return
    tx = Tex(3072, 1400)
    tx.add("card", 18, 11, cardart, 110)
    g = Geo()  # стекло в осях z вверх, потом наклоняем
    n = 14
    for i in range(n):  # гнутое стекло
        for j in range(8):
            x0, x1, y0, y1 = -20 + 40 * i / n, -20 + 40 * (i + 1) / n, -4 + 3.4 * j, -4 + 3.4 * (j + 1)
            f = lambda x: -0.012 * x * x
            g.face([(x0, y0, f(x0)), (x1, y0, f(x1)), (x1, y1, f(x1)), (x0, y1, f(x0))], SHLD)
    z7 = lambda x: -0.012 * x * x + 0.07
    for x0, w, dx in ((-12.5, 2.6, 7.5), (-8.6, 0.7, 7.5), (6.4, 3.4, 7.5), (11.0, 0.8, 7.5)):  # косые блики: видно, что стекло
        for j in range(12):
            a, b = j / 12, (j + 1) / 12
            f = lambda u, o: (x0 + dx * u + o, -4 + 27 * u, z7(x0 + dx * u + o))
            g.face([f(a, 0), f(a, w), f(b, w), f(b, 0)], SHLL)
    for x in (-13.2, 13.2):  # стойки кузова
        F.limb(g, [(x * 1.12, -4, z7(x * 1.12) + 0.1), (x, 10, z7(x) + 0.1), (x * 0.86, 23, z7(x * 0.86) + 0.1)], [(0.9, 0.45)] * 3, HOOD, 14, 40, (1, 0, 0))
    q = rnd(3)
    _D["wind"] = g.done()
    _D["drops"] = [(q.uniform(-9, 9), q.uniform(-3, 16), q.uniform(0.035, 0.12)) for _ in range(420)]
    g = Geo()  # пластик под стеклом и капот
    g.box((0, -5.2, -0.5), (44, 2.6, 0.9), BLKG, ch=0.15)
    for i in range(34):
        g.box((-19 + 1.15 * i, -5.2, 0.0), (0.7, 1.5, 0.14), BOXB)
    _D["cowl"] = g.done()
    g = Geo()
    g.box((0, -14.5, -1.6), (44, 16.0, 1.2), HOOD, ch=0.3)
    for s in (-1, 1):
        g.box((s * 5.0, -14.5, -0.95), (0.5, 15.0, 0.25), HOOD, ch=0.1)
    _D["hood"] = g.done()
    g = Geo()  # дворник: ось в нуле, лежит вдоль +x
    g.lathe([(0.62, -0.4), (0.62, 0.35), (0.45, 0.55), (0, 0.6)], BLKG, None, 24)
    F.limb(g, [(0, 0, 0.30), (3, 0, 0.62), (8, 0, 0.62), (10.4, 0, 0.50)], [(0.34, 0.16), (0.30, 0.14), (0.20, 0.12), (0.14, 0.10)], BLKG, 12, 40, (0, 1, 0))
    g.box((9.6, 0, 0.42), (1.3, 0.34, 0.22), CASD, ch=0.05)
    g.box((9.6, 0, 0.26), (15.0, 0.20, 0.20), BLKG, ch=0.05)
    g.box((9.6, 0, 0.09), (15.4, 0.10, 0.18), RBR)
    _D["wiper"] = g.done()
    g = Geo()
    k = 0.40
    g.box((0, 0, 0.03), (18 * k, 11 * k, 0.05), CRD)
    g.face([(-9 * k, -5.5 * k, 0.06), (9 * k, -5.5 * k, 0.06), (9 * k, 5.5 * k, 0.06), (-9 * k, 5.5 * k, 0.06)], CRD, tx.full("card"))
    _D["card"] = g.done()
    gt, gp = t01.desktop()
    sk, skp = t04.night7()
    pl = Place(tx.done(), gt, gp, sk, skp, L=(-0.50, -0.50, 0.70), fog=(20, 34, 84, 60.0, 200.0, 1, 1), GW=np.full((256, 256), 255, "u1"), gw=(-100.0, 100.0, 256 / 200.0, 1.0), wet=0.2, hgt=14.0, dark=0.5)
    pl.tn = np.array([0.80, 0.84, 1.02])
    _D["pl4"] = pl


GLB4 = T_(0, 0, 4.0) @ R_("x", 34)
WDR = mat2("d8ecff", "88b0f0", "3454a8", "101c50", "ffffff", "a8ccff", hard=0, hiw=1.0, line=0.6)


def s4(t):
    """Карточка шлёпается на мокрое лобовое стекло, дворник прижимает её: «ЮЛЯ, позвони, банкир»."""
    init4()
    X = Heap()
    G = GLB4
    X.add(_D["wind"], G).add(_D["cowl"], T_(0, 0, 3.4)).add(_D["hood"], T_(0, 0, 3.0))
    ang = 82 - 70.5 * out(t, *WIP, 2.2)
    for x, y, r in _D["drops"]:  # дворник прошёл — капель нет
        dx, dy = x + 9.2, y - 0.2
        if 2.0 < math.hypot(dx, dy) < 17.2 and math.degrees(math.atan2(dy, dx)) > ang + 1.0:
            continue
        X.ball(WDR, tuple((G @ np.array([x, y, -0.012 * x * x + 0.02, 1]))[:3]), r)
    n = t - SLAP
    f = in_(t, T4 - 0.08, SLAP, 1.6)
    k = out(t, *WIP, 2.2)
    sl = 0.35 * io_(t, WIP[0] + 0.10, WIP[1])
    C_ = np.array([0.2, 4.6 - sl, 0.10])
    M = G @ T_(C_[0] + 5 * (1 - f), C_[1] - 1.5 * (1 - f), C_[2] + 11 * (1 - f)) @ R_("z", 7 + 60 * (1 - f)) @ R_("x", -50 * (1 - f)) @ R_("y", 3 * exp(-max(n, 0) * 8) * sin(max(n, 0) * 40) if n > 0 else 30 * (1 - f))
    X.add(_D["card"], M)
    a = mix(82, 11.5, k) + (1.6 * sin((t - WIP[1]) * 22) * exp(-(t - WIP[1]) * 7) if t > WIP[1] else 0)
    X.add(_D["wiper"], G @ T_(-9.2, 0.2, 0.0) @ R_("z", a) @ T_(0, 0, 0.12))
    X.light((-7.0, -8.0, 15.0), "ffe0b0", 28.0, 0.85, (0.42, 0.62, -0.62), 0.46)
    X.light((8, -4, 9), "ff5c8c", 13.0, 0.5)
    u = io_(t, WIP[0], T5)
    E = vlerp((3.0, -9.6, 14.6), (0.4, -5.6, 15.4), u)
    A = vlerp((0.2, 3.2, 6.8), (0.25, 3.4, 6.2), u)
    sh = shake(t, [(SLAP, 0.10, 4.0), (WIP[1] - 0.05, 0.12, 4.0)])
    return _D["pl4"], X, (E + sh, A + sh * 0.6, 45, mix(6.0, 1.0, u)), ((0, 3.0, 6.0), 14.0), None


# ------------------------------------------------------------ звонок и нос
def scr(sub, col):
    def f(c):
        w, h = 37.5, 78.0
        c.drawPath(rr(0, 0, w, h, 4.0), pt(sh=lin(0, 0, 0, h, ["3c6ce0", "22409c", "0c1848"], [0, 0.5, 1])))
        c.drawCircle(w / 2, 24, 9.6, pt("ffffff", 0.20))
        c.save(), c.translate(w / 2 - 8.2, 24 - 8.2), c.scale(1.64, 1.64), pinart(1)(c), c.restore()
        lab_(c, "ЮЛЯ", w / 2, 42.5, 11, 30, "ffffff")
        lab_(c, sub, w / 2, 51.5, 4.2, 30, col, BOLD())
        c.drawCircle(w / 2, 66.0, 5.4, pt("ff4a4a"))
        c.save(), c.translate(w / 2, 66.0), c.rotate(135)
        c.drawPath(kit.curve([(-2.1, -2.0), (-1.9, 0.6), (0.2, 2.3), (2.4, 2.1)]), pt("ffffff", 1, 1.25, cap=1))
        c.restore()

    return f


def init5():
    if "pl5" in _D:
        return
    tx = Tex(2048, 2200)
    tx.add("s0", 37.5, 78, scr("вызов…", "cfe0ff"), 24), tx.add("s1", 37.5, 78, scr("на связи", "8cffb0"), 24)
    g = Geo()
    w, h = 4.05, 8.35
    pillow(g, (0, 0, 0.30), (w / 2 + 0.14, h / 2 + 0.14, 0.30), PHN, 7.0, None, 64, 14)
    g.box((0, 0, 0.44), (w, h, 0.30), PHN, ch=0.06)
    _D["ph"] = g.done()
    for i in (0, 1):
        g = Geo()
        quad(g, (-1.93, -4.02, 0.605), (1, 0, 0), (0, 1, 0), 3.86, 8.04, SCRM, tx.full(f"s{i}"))
        _D["scr", i] = g.done()
    g = Geo()
    a = np.linspace(-pi / 2, pi / 2, 25)
    g.lathe([(max(0, cos(b)), 0.94 * sin(b)) for b in a], NOSER, None, 48)
    _D["nose"] = g.done()
    gt, gp = t01.desktop()
    sk, skp = t04.night7()
    pl = Place(tx.done(), gt, gp, sk, skp, L=(-0.54, -0.50, 0.68), fog=(20, 34, 84, 60.0, 200.0, 1, 1), GW=np.full((256, 256), 255, "u1"), gw=(-100.0, 100.0, 256 / 200.0, 1.0), wet=0.25, hgt=12.0, dark=0.5)
    pl.tn = np.array([0.78, 0.82, 1.0])
    _D["pl5"] = pl


def basis(E, A):
    f = unit(np.asarray(A, "f8") - np.asarray(E, "f8"))
    r = unit(np.cross(f, [0, 0, 1.0]))
    return f, r, np.cross(r, f)


ND, NH, NR = 2.6, -1.52, 0.44  # нос у нижнего края кадра


def worn(X, v, k=1.0, sw=0.0, dz=0.0):
    """Нос надет на тебя: снизу в кадре, резинка уходит за края. k — насколько на месте."""
    f, r, u = basis(v[0], v[1])
    p = np.asarray(v[0]) + f * ND + u * (NH + dz) + r * sw
    M = np.eye(4)
    M[:3, 0], M[:3, 1], M[:3, 2] = r, u, -f
    X.add(_D["nose"], T_(*p) @ M @ S_(NR * 1.04, NR, NR))
    g = Geo()
    for s in (-1, 1):
        a, b = p + r * s * NR * 0.92 - f * 0.0, p + r * s * 1.7 - f * 0.9 + u * 0.22
        c = (a + b) / 2 - u * 0.05
        g.tube([tuple(a), tuple(c), tuple(b)], 0.018, ELAS, 8)
    X.add(g.done())
    X.light(tuple(np.asarray(v[0]) + u * 1.2 - r * 1.6 + f * 1.2), "fff0dc", 4.0, 0.9)


def s5(t):
    """Телефон гудит, на том конце берут — и прямо из экрана вылетает красный нос и щёлкает тебе на лицо."""
    init5()
    X = Heap()
    b = (t - T5) % 0.62
    bz = 0.045 * sin(t * 120) * (b < 0.34) * (t < ANS)
    M = T_(bz, 0, 0.0) @ R_("z", -6 + 8 * bz) @ T_(0, 0, 0.05)
    X.add(_D["ph"], M).add(_D["scr", int(t > ANS)], M)
    if t < ANS + 0.4:  # круги звонка
        for j in range(4):
            s = (t - T5 - 0.05) / 0.62 - j * 0.5
            if 0 < s < 1:
                q = 1 + 0.75 * out(s, 0, 1, 1.6)
                P = [(2.3 * q * np.sign(cos(a)) * abs(cos(a)) ** 0.35, 4.5 * (1 + (q - 1) * 0.55) * np.sign(sin(a)) * abs(sin(a)) ** 0.35, 0.10) for a in np.linspace(0, 2 * pi, 73)]
                g = Geo()
                g.tube([tuple((M @ np.array([*p, 1]))[:3]) for p in P], 0.05 * (1 - s), RNG5, 6)
                X.add(g.done())
    u = io_(t, T5, POP5)
    w = io_(t, POP5, NOSE)
    E = vlerp((1.5, -7.2, 7.8), (0.3, -5.2, 8.8), u)
    E = vlerp(E, (0.0, -7.6, 8.4), w)
    A = vlerp((0.0, -0.5, 0.8), (0.0, -0.6, 0.6), u)
    sh = shake(t, [(NOSE, 0.05, 6.0)])
    v = (E + sh, np.asarray(A) + sh * 0.6, 45, mix(5.0, 0.0, u))
    k = t - POP5
    if k > 0:
        f, r, up = basis(v[0], v[1])
        p0 = (M @ np.array([0, 1.55, 0.6, 1]))[:3]
        end = np.asarray(v[0]) + f * ND + up * NH
        if t < NOSE:
            gr = out(t, POP5, POP5 + 0.34, 2.0)
            fl = in_(t, POP5 + 0.40, NOSE, 1.7)
            p1 = p0 + np.array([0, -0.3, 1.5]) * gr
            mid = np.asarray(v[0]) + f * 3.4 + up * 0.35
            p = (1 - fl) ** 2 * p1 + 2 * fl * (1 - fl) * mid + fl * fl * end
            R1 = mix(0.05 + 0.95 * gr, NR, fl) * (1 + 0.10 * sin(k * 26) * exp(-k * 4))
            Q = np.eye(4)
            Q[:3, 0], Q[:3, 1], Q[:3, 2] = r, up, -f
            X.add(_D["nose"], T_(*p) @ Q @ S_(R1))
            g = Geo()
            for s in (-1, 1):  # резинка тянется из телефона
                a, c = p + r * s * R1 * 0.9, p0 + np.array([s * 0.7, 0, -0.05])
                g.tube([tuple(a), tuple((a + c) / 2 + r * s * 0.5 * (1 - fl)), tuple(c)], 0.03, ELAS, 8)
            X.add(g.done())
            X.light(tuple(p0 + [0, -0.6, 2.0]), "ff8c70", 6.0, 0.8 * (1 - fl))
        else:
            m = t - NOSE
            worn(X, v, 1.0, 0.03 * sin(m * 40) * exp(-m * 9), 0.07 * sin(m * 34) * exp(-m * 9))
    X.light((0, 0.4, 2.4), "7cb0ff", 7.0, 0.7)
    X.light((-6.0, -7.0, 11.0), "ffe0b0", 22.0, 0.75, (0.45, 0.52, -0.72), 0.42)
    return _D["pl5"], X, v, ((0, 0, 1.5), 8.0), None


# ------------------------------------------------------------ больница
def hsign(c):
    c.drawPath(rr(0, 0, 90, 13, 2.2), pt("f4fbff"))
    c.drawPath(rr(1.5, 1.5, 10, 10, 1.6), pt("e02c3c"))
    c.drawRect(skia.Rect.MakeXYWH(5.4, 3.2, 2.2, 6.6), pt("ffffff")), c.drawRect(skia.Rect.MakeXYWH(3.2, 5.4, 6.6, 2.2), pt("ffffff"))
    lab_(c, "ДЕТСКАЯ БОЛЬНИЦА", 51, 6.6, 8.0, 74, "1c4a80")


def hall7(c):
    """Коридор за дверью: тёплый свет, рисунки на стенах, двери палат. 60 на 80."""
    c.drawRect(skia.Rect.MakeWH(60, 80), pt("ffe2a8"))
    V = (30, 40)
    q = lambda x, y, k: (V[0] + (x - V[0]) * k, V[1] + (y - V[1]) * k)
    for a, col in ((((0, 0), (60, 0)), "fff4d4"), (((0, 80), (60, 80)), "c89a78"), (((0, 0), (0, 80)), "ffd48c"), (((60, 0), (60, 80)), "f0bc78")):
        c.drawPath(poly([a[0], a[1], q(*a[1], 0.22), q(*a[0], 0.22)]), pt(col))
    c.drawPath(poly([q(0, 0, 0.22), q(60, 0, 0.22), q(60, 80, 0.22), q(0, 80, 0.22)]), pt("fff0c8"))
    for k in (0.9, 0.62, 0.42, 0.30):  # лампы и шашечки пола
        a, b = k, k * 0.86
        c.drawPath(poly([q(20, 0, a), q(40, 0, a), q(40, 0, b), q(20, 0, b)]), pt("ffffff"))
        c.drawPath(poly([q(0, 80, a), q(60, 80, a), q(60, 80, b), q(0, 80, b)]), pt("b08468"))
    cs = ("e8503c", "3c8ce0", "3cb878", "ffb02c", "b060d0")
    for s, x in ((0, 0), (1, 60)):
        for i, k in enumerate((0.92, 0.70, 0.54, 0.42)):
            b = k * 0.86
            c.drawPath(poly([q(x, 24, k), q(x, 24, b), q(x, 46, b), q(x, 46, k)]), pt("ffffff"))
            m = ((q(x, 24, k)[0] + q(x, 24, b)[0]) / 2, (q(x, 24, k)[1] + q(x, 46, b)[1]) / 2)
            c.drawPath(ell(*m, 1.6 * k * 1.2, 4.6 * k), pt(cs[(i + 2 * s) % 5]))
    c.drawPath(poly([q(24, 80, 0.98), q(36, 80, 0.98), q(33, 80, 0.22), q(27, 80, 0.22)]), pt("ffc82e"))


def shoe(c_, a, s, k=1.0):
    """След кеда: подошва и пятка."""
    G = []
    for x0, y0, rx, ry in ((0, 0.45, 0.34, 0.62), (0, -0.62, 0.27, 0.34)):
        G.append([(x0 * s + rx * cos(b), y0 + ry * sin(b)) for b in np.linspace(0, 2 * pi, 25)[:-1]])
    M = T_(c_[0], c_[1], 0.04) @ R_("z", a) @ S_(k, k, 1)
    return G, M


def init6():
    if "pl6" in _D:
        return
    init5()
    tx = Tex(4096, 2400)
    tx.add("sg", 90, 13, hsign, 24), tx.add("hall", 60, 80, hall7, 22)
    g = Geo()
    W, H = 6.4, 13.0
    for i in range(-5, 6):  # стена плитами
        for j in range(8):
            x, z = 7.0 * i, 3.6 * j
            if abs(x) < W + 3.4 and z < H + 1.5:
                continue
            g.box((x, 0.4, z + 1.8), (6.86, 0.8, 3.46), HWAL if (i + j) % 2 else HWAL2, ch=0.06)
    for s in (-1, 1):
        g.box((s * (W + 2.0), 0.4, H / 2 + 1.0), (3.6, 0.8, H + 2.0), HWAL2, ch=0.06)
        g.box((s * (W + 0.15), -0.15, H / 2), (0.5, 1.3, H), DFR, ch=0.05)
    g.box((0, 0.4, H + 1.6), (2 * W + 8.0, 0.8, 2.6), HWAL2, ch=0.06)
    g.box((0, -0.15, H + 0.2), (2 * W + 0.8, 1.3, 0.5), DFR, ch=0.05)
    g.box((0, -2.4, H + 1.0), (2 * W + 6.0, 5.6, 0.45), DFR, ch=0.08)  # козырёк
    for i in range(5):
        g.box((-5.2 + 2.6 * i, -2.6, H + 0.72), (1.5, 2.4, 0.10), WRM)
    g.box((0, -1.9, 0.12), (2 * W + 4, 4.6, 0.24), DFR, ch=0.05)
    g.box((0, -1.4, H + 3.1), (17.4, 0.5, 3.0), DFR, ch=0.10)
    quad(g, (-8.5, -1.67, H + 1.87), (1, 0, 0), (0, 0, 1), 17.0, 2.456, lum("ffffff", 0.25, tex=1), tx.full("sg"))
    for x in (-13.5, 13.5):  # окна
        for z in (3.6, 14.4):
            g.box((x, -0.10, z + 2.6), (5.2, 0.3, 5.4), DFR, ch=0.06)
            for a in (-1, 1):
                g.box((x + a * 1.2, -0.28, z + 2.6), (2.1, 0.1, 4.7), WRM if (x > 0) != (z > 9) else SHLD)
    quad(g, (-W, 1.6, 0.24), (1, 0, 0), (0, 0, 1), 2 * W, H - 0.2, WRMP, tx.full("hall"))
    _D["hosp"] = g.done()
    g = Geo()  # створка: ось в нуле слева, тянется вправо на W
    for z in (0.3, H - 0.55):
        g.box((W / 2, 0, z), (W, 0.34, 0.75), DFR, ch=0.05)
    for x in (0.3, W - 0.3):
        g.box((x, 0, H / 2), (0.6, 0.34, H - 0.4), DFR, ch=0.05)
    g.box((W / 2, 0, 5.2), (W - 0.8, 0.30, 0.45), DFR, ch=0.05)
    g.box((W / 2, 0.0, 2.7), (W - 1.0, 0.16, 4.6), mat2("5c94e0", "3464b0", "142c60", "081028", "d0e4ff", "4c7cc8", hiw=0.4, line=0.7), ch=0.04)
    g.tube([(W - 0.75, -0.25, 5.8), (W - 0.75, -0.55, 6.0), (W - 0.75, -0.55, 8.8), (W - 0.75, -0.25, 9.0)], 0.14, GOL, 10)
    q = rnd(4)
    for i in range(7):  # ладошки детей на низе двери
        x, z, a = 0.9 + 0.75 * i, 2.0 + 1.6 * q.random(), q.uniform(-20, 20)
        m = [lum(c_, 0.15) for c_ in ("ffc82e", "ff6a5a", "5ce0a0", "ffffff")][i % 4]
        M = T_(x, -0.10, z) @ R_("y", a) @ FW @ S_(0.42)
        g.face([(0.5 * cos(b), 0.55 * sin(b), 0) for b in np.linspace(0, 2 * pi, 17)[:-1]], m, None, M)
        for j in range(5):
            b = rad_(160 - 32 * j) if j else rad_(195)
            c0 = np.array([0.82 * cos(b), 0.86 * sin(b)])
            d = np.array([cos(b), sin(b)])
            e = np.array([-d[1], d[0]])
            g.face([tuple(c0 + d * 0.42 * cos(w) + e * 0.14 * sin(w)) + (0.0,) for w in np.linspace(0, 2 * pi, 13)[:-1]], m, None, M)
    _D["wing"] = g.done()
    import gorod7

    gt, gp = gorod7.dvor()
    sk, skp = t04.night7()
    pl = Place(tx.done(), gt, gp, sk, skp, L=(-0.52, -0.58, 0.62), fog=(20, 34, 84, 60.0, 200.0, 1, 1), GW=np.full((256, 256), 255, "u1"), gw=(-100.0, 100.0, 256 / 200.0, 1.0), wet=0.45, hgt=18.0, dark=0.5)
    pl.tn = np.array([0.80, 0.84, 1.0])
    _D["pl6"] = pl


def s6(t):
    """Жёлтые следы кедов ведут к дверям детской больницы, двери распахиваются в тёплый свет."""
    init6()
    X = Heap()
    X.add(_D["hosp"])
    k = out(t, OPEN6, OPEN6 + 0.55, 1.8)
    a = 100 * k + 3 * sin(max(0, t - OPEN6 - 0.5) * 12) * exp(-max(0, t - OPEN6 - 0.5) * 5)
    X.add(_D["wing"], T_(-6.35, -0.2, 0.24) @ R_("z", -a))
    X.add(_D["wing"], T_(6.35, -0.2, 0.24) @ R_("z", a) @ np.diag([-1.0, 1, 1, 1]))
    g = Geo()
    for i in range(14):  # следы
        b = t - T6 - 0.055 * i
        if b > -0.15:
            s = -1 if i % 2 else 1
            G, M = shoe((0.85 * s + 4.6 * (1 - i / 13) ** 1.3, -25.0 + 1.70 * i), -8 * s + 14 * (1 - i / 13), s, 1.55 * min(1.0, max(0.05, (b + 0.15) * 9)))
            for p in G:
                g.face([(x, y, 0.0) for x, y in p], STEPY, None, M)
    if g.V:
        X.add(g.done())
    X.light((0, -3.0, 9.5), "ffc870", 26.0, 0.25 + 1.0 * k)
    X.light((0, -7.0, 3.0), "ffc870", 18.0, 0.7 * k)
    X.light((-12.0, -18.0, 22.0), "b8ccff", 50.0, 0.45, (0.45, 0.62, -0.62), 0.5)
    u = cl((t - T6) / (DUR - T6))
    w = u * u * (3 - 2 * u) * 0.6 + 0.4 * u
    st = abs(sin((t - T6) * 8.2))
    E = np.array([0.5 * sin((t - T6) * 4.1), mix(-31.0, -15.5, w), 7.6 + 0.35 * st])
    A = np.array([0.0, 0.0, mix(9.8, 7.6, w)])
    v = (E, A, 45, 1.2 * sin((t - T6) * 4.1))
    worn(X, v, 1.0, 0.02 * sin((t - T6) * 8.2), 0.03 * st)
    return _D["pl6"], X, v, ((0, -6, 6.0), 22.0), None


SHOTS = [(s1, T0, ("рывок", 34, 0, 0.11)), (s2, T2, None), (s3, T3, ("рывок", -34, 0, 0.11)), (s4, T4, None), (s5, T5, ("рывок", 0, 30, 0.11)), (s6, T6, None)]
TITLES = []


def top(c, t):
    pass

"""Детская больница: дневной вход (кадр 14) и дверь в туалет с белым кафелем (кадр 17). Единица — метр, пол z = 0, смотрим в сторону +y."""
from p08 import *
import kino, go, kit, kozha11 as Zh, obem11 as Ob
from obem11 import Obem
from osnova import skydome
import yulya11 as YU, yulya13, lesha11 as LE, lesha13, glaza13, yulya14 as YU14

import os

if os.environ.get("G14"):
    import grafika14
_Q = {}
Ob.K10.MOUTH.setdefault("ulyb", (1.55, 0.0))
Ob.K10.MOUTH.setdefault("hitr", (1.05, 0.55))
OST = mat2("fff6e6", "f0e0c8", "b8a898", "6c6068", "ffffff", "e0d4c4", hard=0, hiw=0.15, line=0.30)
RAMA = mat2("f4fbff", "c8d8e4", "7c8ea4", "3c4a60", "ffffff", "b0c4d8", hard=0, hiw=0.7, line=0.35)
PLITA = mat2("e2d8cc", "c8bcb0", "94888a", "5c545c", "fff8ec", "b8aca4", hard=0, hiw=0.12, line=0.35)
KOZYR = mat2("5cc8c0", "2c9c9c", "14585c", "0a2c34", "d0fff8", "3cacac", hard=0, hiw=0.4, line=0.35)
RIS = lum("ffffff", 0.0, tex=1)
KAF = mat2("d8e6e6", "c0d2d4", "7c9aa4", "506a78", "ffffff", "a8c4cc", hard=0, hiw=0.5, line=0.0, tex=1)
DVER = mat2("a8dcd4", "78bcb4", "408480", "1c4448", "f0fffc", "6cb0a8", hard=0, hiw=0.3, line=0.35)
NOSM = mat2("ff6a58", "e0261e", "8c0e14", "4a060c", "ffe0d8", "d83428", hard=0, hiw=1.1, line=0.15)
ZEL = [mat2(a, b, c, "143820", "e8ffd0", b, hard=0, hiw=0.1, line=0.3) for a, b, c in (("8cd46c", "5cac48", "2c6c34"), ("a8e080", "70bc54", "34783c"))]


def ris_det(c, x, y, i, w=0.62, list_="fffdf4"):
    """Детский рисунок за стеклом: лист и на нём солнце, дом, кот или цветок."""
    c.save(), c.translate(x, y), c.rotate((-5, 4, -2, 6, 3)[i % 5]), c.scale(w, w)
    c.drawRect(skia.Rect.MakeWH(1, 1.3), pt(list_))
    k = i % 5
    if k == 0:
        c.drawPath(ell(0.5, 0.55, 0.22, 0.22), pt("ffc020"))
        for a in range(10):
            c.drawLine(0.5 + 0.27 * cos(a * pi / 5), 0.55 + 0.27 * sin(a * pi / 5), 0.5 + 0.40 * cos(a * pi / 5), 0.55 + 0.40 * sin(a * pi / 5), pt("ff9c20", 1, 0.04))
        c.drawRect(skia.Rect.MakeXYWH(0.08, 1.05, 0.84, 0.16), pt("58b848"))
    elif k == 1:
        c.drawRect(skia.Rect.MakeXYWH(0.24, 0.58, 0.52, 0.48), pt("f07850")), c.drawPath(kit.poly([(0.16, 0.60), (0.5, 0.24), (0.84, 0.60)]), pt("4878d8")), c.drawRect(skia.Rect.MakeXYWH(0.42, 0.76, 0.16, 0.30), pt("7c4c30"))
    elif k == 2:
        c.drawPath(ell(0.5, 0.80, 0.24, 0.28), pt("a878d8")), c.drawPath(ell(0.5, 0.44, 0.19, 0.17), pt("a878d8"))
        for s in (-1, 1):
            c.drawPath(kit.poly([(0.5 + s * 0.18, 0.40), (0.5 + s * 0.17, 0.20), (0.5 + s * 0.05, 0.30)]), pt("a878d8")), c.drawPath(ell(0.5 + s * 0.07, 0.43, 0.025, 0.035), pt("20182c"))
    elif k == 3:
        for a in range(6):
            c.drawPath(ell(0.5 + 0.16 * cos(a * pi / 3), 0.46 + 0.16 * sin(a * pi / 3), 0.11, 0.11), pt("ff6ca0"))
        c.drawPath(ell(0.5, 0.46, 0.10, 0.10), pt("ffd040")), c.drawLine(0.5, 0.64, 0.5, 1.14, pt("3c9c48", 1, 0.05))
    else:
        for j, q in enumerate(("e83c3c", "ff9c20", "ffd840", "48b850", "3c84e0")):
            c.drawArc(skia.Rect.MakeLTRB(0.12 + j * 0.055, 0.36 + j * 0.055, 0.88 - j * 0.055, 1.24 - j * 0.055), 180, 180, False, pt(q, 1, 0.055))
    c.restore()


def fasad(c):
    """Стеклянный вход, 6 × 2,5 м: за стеклом светлый холл и детские рисунки."""
    c.drawRect(skia.Rect.MakeWH(6, 2.5), pt(sh=lin(0, 0, 0, 2.5, ["bfe0ec", "e8f0e4", "f4e4cc", "c8b8a8"], [0, 0.4, 0.75, 1])))
    for x, y, w in ((0.7, 0.35, 0.8), (3.0, 0.25, 1.0), (5.2, 0.40, 0.8)):  # лампы холла
        c.drawPath(ell(x, y, w * 0.5, 0.07), pt("ffffff", 0.9))
    c.drawRect(skia.Rect.MakeLTRB(4.2, 1.5, 5.8, 2.1), pt("5cb8b0")), c.drawRect(skia.Rect.MakeLTRB(4.15, 1.44, 5.85, 1.52), pt("f8f4ec"))  # стойка
    for i, (x, y) in enumerate(((0.18, 0.62), (0.95, 0.78), (0.35, 1.50), (1.12, 1.66), (4.25, 0.55), (5.00, 0.70), (5.45, 0.46), (2.05, 0.60), (3.42, 0.62))):
        ris_det(c, x, y, i, 0.50)
    for x, w, a in ((0.4, 0.5, 0.30), (1.1, 0.16, 0.24), (3.2, 0.7, 0.26), (4.9, 0.3, 0.26)):  # отблеск неба
        c.drawPath(kit.poly([(x + 0.8, 0), (x + 0.8 + w, 0), (x + w, 2.5), (x, 2.5)]), pt("ffffff", a))


def vyveska(c):
    """Вывеска в две строки, 24 × 7."""
    c.drawRect(skia.Rect.MakeWH(24, 7), pt(sh=lin(0, 0, 0, 7, ["34acac", "228888"])))
    for w, y in (("ДЕТСКАЯ", 2.15), ("БОЛЬНИЦА", 4.95)):
        lab(c, w, 12, y, 2.15 * min(1, 20 / lwid(w, 2.15, BLACK())), BLACK(), pt("ffffff"))


def plitka(c):
    """Белый кафель 3 × 3 м, плитка 15 см, внизу бирюзовый пояс."""
    c.drawRect(skia.Rect.MakeWH(3, 3), pt("8ea4a8"))
    q = rnd(5)
    for i in range(20):
        for j in range(20):
            col = "7cc8c0" if j == 10 else ("dce8e8", "d2e0e0", "c8d8d9")[q.randrange(3)] if hasattr(q, "randrange") else ("dce8e8", "d2e0e0", "c8d8d9")[int(q.uniform(0, 3))]
            c.drawPath(rr(i * 0.15 + 0.004, j * 0.15 + 0.004, 0.142, 0.142, 0.008), pt(col))
            c.drawLine(i * 0.15 + 0.016, j * 0.15 + 0.014, i * 0.15 + 0.10, j * 0.15 + 0.014, pt("ffffff", 0.9, 0.006))


def koridor(c):
    """Стена коридора за дверью: тёплая, с рисунками."""
    c.drawRect(skia.Rect.MakeWH(3, 3), pt(sh=lin(0, 0, 0, 3, ["e6c89c", "d8b283", "b08a66"])))
    c.drawRect(skia.Rect.MakeXYWH(0, 1.9, 3, 1.1), pt("b8764c")), c.drawRect(skia.Rect.MakeXYWH(0, 1.86, 3, 0.05), pt("ecd8b4"))
    for i, (x, y, w) in enumerate(((0.3, 0.55, 0.46), (1.094, 0.965, 0.30), (1.75, 0.40, 0.46), (2.4, 0.72, 0.46))):
        ris_det(c, x, y, i + 1, w, "f0e8d6")


import dengi as DG_


def braslet(c):
    """Больничный браслет: имя, возраст, отделение, штрихкод."""
    c.drawRect(skia.Rect.MakeWH(60, 14), pt("f6fafc"))
    for y in (0.5, 13.5):
        c.drawLine(0, y, 60, y, pt("4c98c8", 1, 0.7))
    lab(c, "ЛЁША, 9 лет", 26, 4.6, 4.3, BLACK(), pt("1c2840")), lab(c, "Онкология, палата 7", 26, 9.6, 2.9, BOLD(), pt("30405c"))
    q = np.random.default_rng(3)
    x = 46.0
    while x < 57:
        w = q.choice([0.25, 0.45, 0.7])
        c.drawRect(skia.Rect.MakeXYWH(x, 2.6, w, 8.8), pt("141c2c"))
        x += w + q.choice([0.3, 0.5])


def init():
    if "готово" in _Q:
        return
    tx = _Q["tx"] = Tex(4096, 4096)
    tx.add("фасад", 6, 2.5, fasad, 230), tx.add("вывеска", 24, 7, vyveska, 40), tx.add("плитка", 3, 3, plitka, 420), tx.add("коридор", 3, 3, koridor, 640), tx.add("бейдж", 74, 50, YU14.beydzh, 14), tx.add("браслет", 60, 14, braslet, 16), tx.add("bill", 1560, 664, DG_.note, 0.60), tx.add("billb", 1560, 664, DG_.back_, 0.60)
    sk, sp = skydome([(0, "3c7cd0"), (0.45, "6cacec"), (0.80, "b4dcf4"), (1, "f4f0e4")], ("ffffff", 0.75, ((118, 14, 620), (100, 20, 420), (84, 12, 560), (70, 17, 480))), None, horizon="c8bcb0")
    G_ = np.full((8, 8, 3), (200, 188, 176), "u1")
    _Q["день"] = Place(tx.done(), G_, (-5, 5, 1.0), sk, sp, L=(-0.50, -0.55, 0.67), fog=(190, 216, 236, 30.0, 160.0, 1, 1), dark=0.66)
    tk, _ = skydome([(0, "f4dccc"), (0.5, "fce4d4"), (1, "f8dcc8")], None, None, horizon="e8c8b4")  # чем светится тень на людях: тёплым, а не синим небом
    for a_, l_ in (("лицо день", (-0.70, -0.55, 0.46)), ("лицо каф", (-0.70, -0.55, 0.46))):
        _Q[a_] = Place(tx.done(), np.full((8, 8, 3), (236, 206, 186), "u1"), (-5, 5, 1.0), tk, sp, L=l_, fog=(240, 224, 214, 30.0, 160.0, 1, 1), dark=0.74)
        _Q[a_].tn = np.array([1.0, 0.99, 0.98, 1.0, 0.5])
    _Q["день"].tn = np.array([1.0, 0.99, 0.97, 1.0, 0.5])
    _Q["каф"] = Place(tx.done(), G_, (-5, 5, 1.0), sk, sp, L=(-0.42, -0.60, 0.68), fog=(220, 236, 230, 30.0, 160.0, 1, 1), dark=0.70)
    _Q["каф"].tn = np.array([0.98, 1.0, 0.98, 1.0, 0.5])
    Y = 6.4
    g = Geo()
    for i in range(-7, 8):
        for j in range(-3, 9):
            rbox(g, (i * 0.8, j * 0.8, -0.025), (0.79, 0.79, 0.06), 0.008, PLITA, n=1)  # на 5 мм выше земли: в одной плоскости пол рябит
    quad(g, (-3.0, Y, 0.05), (1, 0, 0), (0, 0, 1), 6.0, 2.5, RIS, tx.full("фасад"))
    for x in (-3.0, -1.5, 0.0, 1.5, 3.0):
        rbox(g, (x, Y - 0.03, 1.3), (0.09, 0.10, 2.6), 0.012, RAMA, n=1)
    for z in (0.08, 2.52):
        rbox(g, (0, Y - 0.03, z), (6.1, 0.10, 0.10), 0.012, RAMA, n=1)
    for s in (-1, 1):
        rbox(g, (s * 0.12, Y - 0.12, 1.15), (0.035, 0.05, 0.55), 0.015, KOZYR, n=2)
        rbox(g, (s * 5.2, Y + 0.1, 2.4), (4.2, 0.4, 4.8), 0.03, OST, n=1)
        rbox(g, (s * 3.05, Y - 1.35, 1.30), (0.22, 0.22, 2.6), 0.03, OST, n=2)
    rbox(g, (0, Y - 0.72, 2.80), (6.6, 1.7, 0.72), 0.04, KOZYR, n=2)
    quad(g, (-1.12, Y - 1.576, 2.475), (1, 0, 0), (0, 0, 1), 2.24, 0.653, RIS, tx.full("вывеска"))
    rbox(g, (0, Y + 0.2, 4.0), (6.6, 0.4, 1.9), 0.03, OST, n=1)
    for s in (-1, 1):  # кадки с круглыми кустами
        g.lathe([(0, 0), (0.24, 0), (0.30, 0.42), (0.27, 0.44), (0, 0.42)], KOZYR, T_(s * 2.2, Y - 1.25, 0), 36, 50)
        for i, (dx, dy, dz, r) in enumerate(((0, 0, 0.78, 0.36), (-0.2, -0.1, 0.62, 0.22), (0.2, -0.08, 0.66, 0.24), (0.05, -0.15, 1.02, 0.22))):
            g.lathe([(r * sin(a), -r * cos(a)) for a in np.linspace(0, pi, 14)], ZEL[i % 2], T_(s * 2.2 + dx, Y - 1.25 + dy, dz), 24, 50)
    _Q["вход"] = g.done()
    g = Geo()  # кафель, косяк справа, открытая дверь в коридор
    YK = 0.62
    quad(g, (-2.55, YK, 0.0), (1, 0, 0), (0, 0, 1), 2.40, 3.0, KAF, [(x - 0 if i in (0, 3) else x, y) for i, (x, y) in enumerate(tx.uv("плитка", (0, 3), (2.4, 3), (2.4, 0), (0, 0)))])
    rbox(g, (-0.10, YK - 0.01, 1.10), (0.12, 0.16, 2.20), 0.012, DVER, n=2)
    rbox(g, (0.90, YK - 0.01, 1.10), (0.12, 0.16, 2.20), 0.012, DVER, n=2)
    rbox(g, (0.40, YK - 0.01, 2.22), (1.12, 0.16, 0.12), 0.012, DVER, n=2)
    quad(g, (0.95, YK, 0.0), (1, 0, 0), (0, 0, 1), 2.4, 3.0, KAF, tx.uv("плитка", (0, 3), (2.4, 3), (2.4, 0), (0, 0)))
    quad(g, (-0.15, YK, 2.28), (1, 0, 0), (0, 0, 1), 1.1, 0.72, KAF, tx.uv("плитка", (0.3, 0.72), (1.4, 0.72), (1.4, 0), (0.3, 0)))
    quad(g, (-1.4, YK + 1.9, 0.0), (1, 0, 0), (0, 0, 1), 3.6, 3.0, RIS, tx.full("коридор"))
    g.box((0.4, YK + 1.0, -0.005), (3.4, 1.9, 0.05), lum("c89868", 0.0))
    _Q["дверь"] = g.done()
    g = Geo()
    g.lathe([(0.025 * sin(a), -0.025 * cos(a)) for a in np.linspace(0, pi, 24)], NOSM, None, 40, 60)
    _Q["нос"] = g.done()
    _Q["готово"] = 1


def sl(pl, X, v, m, kk, c_, key):
    q = Ob.holst(pl)
    q.L = pl.L
    Ob.holst_kadr(kk, m)
    Zh.vkl((), (), (Ob.MAT[m.who]["kist"],))  # днём кожа ровная: без рыжей каймы ночной сцены
    return Near((q, X, v, c_), line=0.006, key=key)


def yulya(t):
    init()
    v = (np.array([0.02, -0.72, 1.46]), np.array([0.015, 1.0, 1.430]), 20.5, 0.0)
    P = dict(look=-0.16, lookY=-0.02, open=0.47, mouth="ulyb", by=-0.18, bi=-0.18, bo=0.05, browUp=0.0)
    m = Obem("yulya", np.array([0.02, 0.60, 1.40]), P, lean=1, roll=-1.5, yaw=9, nod=-1, tilt=-4, k=0.94, L=(-0.70, -0.55, 0.46))
    m.ruka(1, np.array([0.225, 0.58, 0.82]), [("relax", 1.0)], un(np.array([0.0, -0.10, -1.0])), un(np.array([1.0, -0.2, 0.0])), None, (0.6, 0.7, -0.2))
    m.ruka(-1, np.array([-0.098, 0.300, 1.235]), [("open2", 0.70), ("relax", 0.30)], un(np.array([0.60, -0.68, 0.02])), un(np.array([0.05, 0.50, -0.86])), None, (-0.55, 0.3, -0.8))  # протягивает красный нос
    X = Kucha()
    m.v_scenu(X), YU.pryadi(X, m, t), YU14.nadet(m, _Q["tx"], X)
    a = m.arms[1]["J"]
    X.add(_Q["нос"], T_(*(a[[0, 3, 9, 6], :3].mean(0) + np.array([0.002, -0.012, 0.031]))))
    X.light((0.75, 1.55, 2.0), "ffe6c0", 2.2, 1.2), X.light((-0.85, 1.35, 1.9), "bfe4ff", 1.9, 0.6)  # один свет слева (Place.L), сзади светится холл
    H_ = Kucha()
    H_.add(_Q["вход"])
    kino.look(vin=0.22, con=0.16, sat=1.06, bloom=0.05)
    return [Far((_Q["день"], H_, v, ((0, 2.6, 1.6), 5.0)), soft=2.2, dim=0.86), sl(_Q["лицо день"], X, v, m, ("юля", t), ((0, 0.6, 1.3), 0.6), key=301)]


def lesha(t):
    init()
    v = (np.array([0.02, -0.86, 1.08]), np.array([0.070, 0.45, 1.030]), 20.8, 0.0)
    P = dict(look=0.02, lookY=-0.06, open=0.46, mouth="ulyb", by=-0.10, bi=-0.16, bo=0.05, browUp=0.0)
    m = Obem("lesha", np.array([0.115, 0.40, 1.080]), P, lean=2, roll=5, yaw=-5, nod=-3, tilt=5, k=0.90, L=(-0.70, -0.55, 0.46))
    m.ruka(-1, np.array([-0.055, 0.405, 0.700]), [("relax", 1.0)], un(np.array([0.0, -0.10, -1.0])), un(np.array([-1.0, -0.2, 0.0])), None, (-0.4, 0.8, -0.2), r=(0.049, 0.043, 0.036))
    m.ruka(1, np.array([0.190, 0.165, 0.955]), [("open2", 0.75), ("relax", 0.25)], un(np.array([-0.62, -0.66, -0.16])), un(np.array([-0.05, 0.50, -0.86])), None, (0.55, 0.3, -0.8), r=(0.049, 0.043, 0.036))
    X = Kucha()
    m.v_scenu(X), LE.maska(X, m)
    a = m.arms[1]["J"]
    c = a[[0, 3, 9, 6], :3].mean(0) + np.array([0.004, -0.012, 0.031])
    X.add(_Q["нос"], T_(*c))
    X.add(_Q["дверь"]).add(lesha13.shtany(), T_(0.078, 0.425, 0))
    X.light((0.62, 1.15, 1.75), "ffd09a", 1.0, 1.15), X.light((-0.55, -0.35, 1.55), "dff0ff", 0.9, 0.22)  # сзади тёплый коридор, спереди один свет из туалета
    kino.look(vin=0.22, con=0.16, sat=1.06, bloom=0.05)
    return [sl(_Q["лицо каф"], X, v, m, ("лёша", t), ((0.1, 0.6, 1.1), 1.1), key=302)]


yulya.build = lesha.build = init
Zh.install(go.r5)
SHOTS = [(yulya, 0.0, None), (lesha, 1.0, None)]
DUR = 2.0
TITLES = []

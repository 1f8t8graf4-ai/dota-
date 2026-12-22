"""Уличный автомат «Узнай себе цену»: площадка, стрелка, счётчик. Метры, стоит посреди ночного проспекта, лицом к нам."""
from lib import *
import night
from towers import sign3

RED = mat2("e8483c", "b42a3a", "5a1636", "260a1e", "ffc8a8", "e85a4c", hard=0, hiw=0.9)
GLD = mat2("ffe08c", "dda33e", "7a4a2c", "2c1a20", "fffbe0", "e8a850", hard=0, hiw=1.0)
STL = mat2("b8c6ec", "7a8cc4", "323e76", "10163c", "ffffff", "8a9cd4", hiw=0.8)
MAT = mat2("3a4470", "262e54", "10142e", "060816", "8a9ad4", "44508a", hiw=0.4)
FACED = mat2("ffffff", "f0e8dc", "8a7ea8", "3a2f5c", "ffffff", "ffd8a0", tex=1, line=0.3, hiw=0)
FACEL = lum("ffffff", 0.12, tex=1)
BOARD = mat2("1c1636", "120e26", "080612", "04030a", "6a5aa0", "2a2248", hiw=0.6)
BON = lum("fff0b8", 1.0)
BOFF = mat2("a8804a", "7a5a3a", "3a2a2c", "1c1218", "ffe8b0", "a87c48", hiw=0.4)
NDL = lum("ff3b30", 0.2)
TOPT = lum("ffffff", 0.75, tex=1)
RD, ZD, UP = 0.86, 3.74, 0.38  # радиус и высота шкалы; UP — на сколько всё поднято над головой


def face(c):
    c.translate(100, 100)
    c.drawCircle(0, 0, 99, pt("2a2348"))
    c.drawCircle(0, 0, 97, pt(sh=lin(-60, -90, 60, 90, ["fffdf2", "f6e8cc"])))
    P = skia.Path()
    P.addArc(skia.Rect.MakeLTRB(-88, -88, 88, 88), 140, 260)
    c.drawPath(P, pt("d8443c", 1, 9, cap=False))
    for i in range(61):
        a = rad_(-130 + 260 * i / 60)
        big = i % 10 == 0
        r0, r1 = 80, 66 if big else 72 if i % 5 == 0 else 75
        c.drawLine(r0 * sin(a), -r0 * cos(a), r1 * sin(a), -r1 * cos(a), pt("2a2348", 1, 3.2 if big else 1.4, cap=False))
        if big:
            lab(c, str(i), 56.5 * sin(a), -56.5 * cos(a), 10.5, BLACK(), pt("2a2348"))
    lab(c, "ЛЕТ", 0, 66, 11, BLACK(), pt("d8443c"))


def top(c):
    c.drawPath(rr(0, 0, 240, 50, 8), pt(sh=lin(0, 0, 0, 50, ["ff6a4c", "c8243c"])))
    c.drawPath(rr(4, 4, 232, 42, 6), pt("ffe48a", 1, 2.4))
    s = "УЗНАЙ СЕБЕ ЦЕНУ"
    lab(c, s, 120, 25.5, 20 * min(1, 212 / lwid(s, 20, kit.RUSSO())), kit.RUSSO(), pt("fff6dc"))


def drawings(tx):
    tx.add("cface", 200, 200, face, 3.6)
    tx.add("ctop", 240, 50, top, 4.2)


night.EXTRA.append(drawings)
_C = {}


def init(tx):
    if _C:
        return _C
    C = _C
    g = Geo()
    g.lathe([(2.3, 0), (2.3, 0.14), (2.16, 0.17), (0, 0.17)], MAT, T_(0, 0.1, 0), 40)  # островок
    g.lathe([(2.33, 0.06), (2.33, 0.11)], GLD, T_(0, 0.1, 0), 40)
    g.box((0, 0.42, 0.24), (1.24, 0.62, 0.14), STL, ch=0.03)
    g.box((0, 0.50, 1.31), (0.62, 0.34, 2.22), RED, ch=0.07)
    g.box((0, 0.32, 1.28), (0.40, 0.03, 1.76), GLD, ch=0.01)
    g.box((0, 0.30, 1.28), (0.32, 0.03, 1.68), RED, ch=0.01)
    g.box((0, 0.52, 2.06 + UP), (2.02, 0.36, 0.58), RED, ch=0.07)
    g.box((0, 0.335, 2.06 + UP), (1.86, 0.03, 0.44), GLD, ch=0.02)
    g.box((0, 0.318, 2.06 + UP), (1.78, 0.03, 0.36), BOARD, ch=0.01)
    D_ = T_(0, 0.52, ZD) @ R_("x", 90)
    g.lathe([(0, -0.22), (RD + 0.10, -0.20), (RD + 0.17, -0.06), (RD + 0.17, 0.14), (RD + 0.09, 0.24), (RD * 0.985, 0.24), (RD * 0.985, 0.18)], GLD, D_, 56)
    for s in (-1, 1):
        g.box((s * 0.78, 0.54, 4.12 + UP + 0.24), (0.10, 0.10, 0.42), GLD)
    g.box((0, 0.54, 4.42 + UP + 0.24), (2.30, 0.22, 0.56), RED, ch=0.05)
    quad(g, (-1.10, 0.42, 4.19 + UP + 0.24), (1, 0, 0), (0, 0, 1), 2.20, 0.458, TOPT, tx.full("ctop"))
    C["body"] = g.done()
    g = Geo()
    a = np.arange(56) / 56 * 2 * pi
    g.face([(RD * cos(t), 0.52 - 0.19, ZD + RD * sin(t)) for t in a], FACED, tx.uv("cface", *[(100 + 100 * cos(t), 100 - 100 * sin(t)) for t in a]))
    C["face"] = g.done()
    g = Geo()
    g.prism([(-0.045, 0.30), (0.045, 0.30), (0.012, 0.72), (-0.012, 0.72)], -0.015, 0.015, NDL)
    C["needle"] = g.done()
    g = Geo()  # красный круг посередине, на нём загорается возраст
    g.lathe([(0.40, -0.02), (0.40, 0.03), (0.37, 0.05)], GLD, R_("x", 90), 40)
    g.lathe([(0.37, 0.045), (0, 0.05)], RED, R_("x", 90), 40)
    C["hub"] = g.done()
    g = Geo()
    g.box((0, 0.05, 0.10), (0.86, 0.06, 0.34), RED, ch=0.03)
    g.box((0, 0.065, 0.10), (0.92, 0.04, 0.40), GLD, ch=0.03)
    C["tab"] = g.done()
    g = Geo()  # площадка, куда встают
    g.box((0, 0, 0), (0.92, 0.80, 0.13), STL, ch=0.03)
    g.box((0, 0, 0.075), (0.80, 0.68, 0.02), MAT, ch=0.02)
    for i in range(6):
        g.box((0, -0.27 + i * 0.108, 0.09), (0.70, 0.03, 0.012), STL)
    C["plate"] = g.done()
    g = Geo()
    g.lathe([(0.052, 0), (0.05, 0.03), (0.03, 0.055), (0, 0.062)], BON, R_("x", 90), 12)
    C["bulb"] = g.done()
    L = []
    for i in range(30):  # лампочки вокруг шкалы и вывески
        t = i / 30 * 2 * pi
        L.append((RD + 0.125) * np.array([cos(t), 0, sin(t)]) + [0, 0.27, ZD])
    for i in range(12):
        for z in (4.17 + UP + 0.24, 4.67 + UP + 0.24):
            L.append(np.array([-1.08 + 2.16 * i / 11, 0.41, z]))
    C["L"] = L
    C["29"] = sign3(tx, "29", 0.39, 0.10, None, 0.0)
    C["sum"] = sign3(tx, "500 000 €", 0.255, 0.05, None, 0.0)
    C["year"] = sign3(tx, "В ГОД", 0.205, 0.04, None, 0.0)
    return C


def machine(X, tx, M, t, v, k29=0.0, k500=0.0, kg=0.0, sink=0.0):
    """v — стрелка 0…60, k29, k500, kg — выскочили цифры, сумма, «в год»; sink — площадка просела, м."""
    C = init(tx)
    X.add(C["body"], M).add(C["face"], M).add(C["plate"], M @ T_(0, -0.42, 0.25 - sink))
    X.add(C["needle"], M @ T_(0, 0.28, ZD) @ R_("y", -130 + 260 * v / 60)).add(C["hub"], M @ T_(0, 0.27, ZD))
    j = int(t * 9)
    for i, p in enumerate(C["L"]):
        X.add(C["bulb"], M @ T_(*p), None if (i + j) % 3 else {BON: BOFF})
    if k29 > 0:
        X.add(C["29"], M @ T_(0, 0.15, ZD - 0.195 * k29) @ S_(max(0.02, k29)))
    if k500 > 0:
        k = 0.88 * k500
        X.add(C["sum"], M @ T_(0, 0.27, 2.06 + UP - 0.1275 * k) @ S_(max(0.02, k)))
    if kg > 0:
        N = M @ T_(0.98, 0.16, 2.06 + UP - 0.52) @ R_("y", 6) @ S_(max(0.02, kg))
        X.add(C["tab"], N).add(C["year"], N)

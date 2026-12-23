"""К23–К26: звонок Юле → красный нос на тебя → коридор детской больницы → Лёша жмёт на нос → последний лист календаря."""
from listy import *
from listy import _K
import r07, rooms
import palata as PA

T23 = r07.T23
T23b = at("а она надевает") - 0.06
NOSE = at("красный нос") + 0.36  # нос сел
T24 = at("и ведёт") - 0.05
T25 = at("Там лысый") - 0.05
NAME = at("Лёша") - 0.04
LEAN = at("А ты смешной") - 0.25
BEEP = at("смешной") + 0.10  # нажал на нос
T25b = at("Хороший клоун") - 0.02
CASH = at("прилично") + 0.02
T26 = at("А ему осталось") - 0.06
SMI = at("может, месяц") - 0.10
T27 = at("И пока ты") - 0.05


# ------------------------------------------------------------ рисунки
def scr8(name, sub, col, letter, ring=False):
    """Экран телефона 375×667 (в десятых)."""

    def f(c):
        w, h = 37.5, 66.7
        c.drawRect(skia.Rect.MakeWH(w, h), pt(sh=lin(0, 0, 0, h, ["4a7ae0", "2a4798", "101c48"], [0, 0.5, 1])))
        c.drawCircle(w / 2, 17.5, 8.2, pt("ffffff", 0.22)), c.drawCircle(w / 2, 17.5, 6.9, pt(col))
        lab(c, letter, w / 2, 17.6, 7.6, BLACK(), pt("ffffff"))
        lab(c, name, w / 2, 33.4, 9.6 * min(1, 33 / lwid(name, 9.6, BLACK())), BLACK(), pt("ffffff"))
        lab(c, sub, w / 2, 41.0, 3.5 * min(1, 30 / lwid(sub, 3.5, BOLD())), BOLD(), pt("cfe0ff"))
        for x, q in (((w * 0.27, "34d058"), (w * 0.73, "ff4a4a")) if ring else ((w * 0.5, "ff4a4a"),)):
            c.drawCircle(x, 54.6, 5.4, pt(q))
            c.save()
            c.translate(x, 54.6), c.rotate(135 if q == "ff4a4a" else 0)
            c.drawPath(kit.curve([(-2.1, -2.0), (-1.9, 0.6), (0.2, 2.3), (2.4, 2.1)]), pt("ffffff", 1, 1.25, cap=1))
            c.restore()
    return f


FLAGC = ("ff6a5a", "ffb52e", "3cb878", "4a8cf0")


def flag8(i):
    def f(c):
        c.drawPath(poly([(0, 0), (20, 0), (20, 21), (10, 27), (0, 21)]), pt(FLAGC[i]))
        c.drawRect(skia.Rect.MakeWH(20, 2.2), pt("ffffff", 0.35))
        lab(c, "ЛЁША"[i], 10, 13.2, 13.5 if i != 1 else 12.6, BLACK(), pt("ffffff"))
    return f


def hosp8(c):
    w, h = 90, 14
    c.drawPath(rr(0, 0, w, h, 2.4), pt("f4fbff"))
    c.drawPath(rr(1, 1, w - 2, h - 2, 1.7), pt("35a89e", 1, 0.7))
    c.drawPath(rr(2.6, 3.0, 8, 8, 1.4), pt("ff5a50"))
    c.drawRect(skia.Rect.MakeXYWH(5.6, 4.2, 2.0, 5.6), pt("ffffff")), c.drawRect(skia.Rect.MakeXYWH(3.8, 6.0, 5.6, 2.0), pt("ffffff"))
    s = "ДЕТСКАЯ БОЛЬНИЦА"
    lab(c, s, 50, h / 2, 7.4 * min(1, 74 / lwid(s, 7.4, BLACK())), BLACK(), pt("1d5a78"))


def cal8(c):
    """Последний лист: сентябрь, дни до сегодняшнего зачёркнуты карандашом."""
    w, h = 36, 42
    c.drawRect(skia.Rect.MakeWH(w, h), pt("fffdf6"))
    c.drawRect(skia.Rect.MakeWH(w, 9), pt("e2384c"))
    lab(c, "СЕНТЯБРЬ", w / 2, 4.7, 5.0 * min(1, 31 / lwid("СЕНТЯБРЬ", 5.0, BLACK())), BLACK(), pt("ffffff"))
    q = rnd(4)
    for i in range(30):
        a, b = (i + 1) % 7, (i + 1) // 7
        x, y = 4.2 + a * 4.6, 13.6 + b * 5.9
        lab(c, str(i + 1), x, y, 2.9, BOLD(), pt("d8283c" if a > 4 else "2a3568"))
        if i < 8:
            c.drawLine(x - 1.9 + q.uniform(-0.3, 0.3), y + 1.7, x + 1.9, y - 1.7 + q.uniform(-0.3, 0.3), pt("ff7a2c", 1, 0.62, cap=1))


def win8(c):
    """Ночь за окном палаты: луна, звёзды, дома с окнами."""
    w, h = 114, 134
    c.drawRect(skia.Rect.MakeWH(w, h), pt(sh=lin(0, 0, 0, h, ["0c1850", "1c3480", "3a62b8", "5c86d4"], [0, 0.4, 0.75, 1])))
    q = rnd(12)
    for i in range(46):
        c.drawCircle(q.uniform(0, w), q.uniform(0, 74), q.uniform(0.18, 0.5), pt("e8f0ff", q.uniform(0.5, 1)))
    c.drawCircle(82, 26, 10.5, pt("fff2c8", 0.16)), c.drawCircle(82, 26, 7.4, pt("fff2c8")), c.drawCircle(79.5, 24, 1.5, pt("e8d8a8")), c.drawCircle(84.5, 29, 1.0, pt("e8d8a8"))
    for layer, (col, y0, lo, hi, wn) in enumerate((("223c86", 134, 34, 62, "ffdf90"), ("14245c", 134, 20, 44, "ffc860"))):
        x = -4.0
        while x < w:
            a, b = q.uniform(9, 19), q.uniform(lo, hi)
            c.drawRect(skia.Rect.MakeXYWH(x, y0 - b, a, b), pt(col))
            for i in range(int(a // 3.2)):
                for j in range(int(b // 4.2)):
                    if q.random() < 0.42:
                        c.drawRect(skia.Rect.MakeXYWH(x + 1.2 + i * 3.1, y0 - b + 2.2 + j * 4.2, 1.5, 2.1), pt(wn, 0.9))
            x += a + q.uniform(0, 2.5)


def star8(c):
    """Одеяло: синее в звёздах."""
    w, h = 48, 66
    c.drawRect(skia.Rect.MakeWH(w, h), pt("4a86e8"))
    q = rnd(5)
    for j in range(9):
        for i in range(7):
            x, y, r = 3.6 + i * 7.0 + (j % 2) * 3.4, 4 + j * 7.4, q.uniform(1.0, 1.7)
            a_ = q.uniform(0, 1.2)
            c.drawPath(poly([(x + r * (1 if k % 2 == 0 else 0.45) * sin(a_ + k * pi / 5), y - r * (1 if k % 2 == 0 else 0.45) * cos(a_ + k * pi / 5)) for k in range(10)]), pt(("ffe08a", "ffffff", "a8ccff")[(i + j) % 3]))


def smile8(c):
    """Смайлик пальцем по запотевшему стеклу."""
    c.drawPath(ell(12, 12, 11.5, 10.5), pt("dce8ff", 0.34, None, 1.2))


def draw8(tx):
    tx.add("yucall", 37.5, 66.7, scr8("ЮЛЯ", "вызов...", "ffb52e", "Ю"), 8)
    tx.add("yuin", 37.5, 66.7, scr8("ЮЛЯ", "входящий вызов", "ffb52e", "Ю", True), 8)
    tx.add("maxin", 37.5, 66.7, scr8("МАКС", "входящий вызов", "4a8cf0", "М", True), 8)
    for i in range(4):
        tx.add(f"fl8{i}", 20, 27, flag8(i), 8)
    for i in range(3):
        tx.add(f"kidp{i}", 60, 44, PA.kid(i), 5)
    tx.add("hosp8", 90, 14, hosp8, 8), tx.add("cal8", 36, 42, cal8, 12), tx.add("win8", 114, 134, win8, 6), tx.add("star8", 48, 66, star8, 7)


V5.EXTRA5.append(draw8)
SCR = lum("ffffff", 0.35, tex=1)
PAPER8 = mat2("ffffff", "f2eef6", "9aa0d0", "2a2450", "ffffff", "c8c0ec", hard=1, tex=1, line=0.6, hiw=0.1)
CLOTH8 = mat2("ffffff", "e6e8f6", "7c86c4", "182050", "ffffff", "b0c8ff", hard=0, tex=1, line=0.6, hiw=0.25)
LIT8 = lum("ffffff", 0.45, tex=1)
NIGHT8 = lum("ffffff", 0.05, tex=1)
PHB = mat2("3a4468", "20284a", "0c1024", "04060f", "c0ccf4", "54649c", hard=0, hiw=0.9)
RINGC = lum("9cd0ff", 0.55)
SHW = mat2("ffffff", "e8ecfa", "8c98cc", "2c3260", "ffffff", "c0d0ff", hard=0, hiw=0.5, line=0.7)
WOODW = mat2("ffd8a0", "e6ae70", "8a5a50", "38202c", "fff0d0", "f0b880", hard=0, hiw=0.4, line=0.7)
STEEL = mat2("f4f8ff", "b8c4e4", "5a6aa0", "1c244c", "ffffff", "c0d0f4", hard=0, hiw=0.9, line=0.7)
NOSER = mat2("ff6a58", "ea2c3a", "8c1436", "4a0a20", "ffe0d4", "ff7a60", hard=0, hiw=1.0, line=0.8)
BRICK8 = mat2("f0d8c0", "d4ac94", "5c4a78", "1c1c48", "ffffff", "b0a0d0", line=0, hiw=0)
BRICK9 = mat2("e6c8ae", "c89c86", "543f70", "1c1c48", "ffffff", "b0a0d0", line=0, hiw=0)
FRM8 = mat2("dcecf8", "9cb8d8", "40588c", "101c44", "ffffff", "a8c4ec", hiw=0.6, line=0.6)
PAVE8 = mat2("6f86bc", "4c639c", "22305e", "0c1638", "dfe8ff", "6a8ccc", line=0.4, hiw=0.3)
WARMG = lum("ffdf9a", 0.42)
WARMD = lum("ffc470", 0.30)
GRN8 = mat2("66cc7c", "2f9460", "134a4c", "0a2430", "c8ffd0", "48b070", hard=0, hiw=0.5, line=0.7)
BROWN8 = mat2("d8a06c", "b0743f", "5c3434", "24121c", "ffe0b0", "e09a60", hard=0, hiw=0.3, line=0.7)
CREAM8 = mat2("ffeccc", "f0cfa0", "a07a70", "3c2430", "ffffff", "ffd8a0", hard=0, hiw=0.3, line=0.6)


def el_(g, c, r, m, M=None, n=18):
    """Эллипсоид."""
    a = np.linspace(-pi / 2, pi / 2, 9)
    N = T_(*c) @ S_(*r)
    g.lathe([(max(0.0, cos(q)), sin(q)) for q in a], m, N if M is None else M @ N, n, 80)
    return g


def ball8():
    if "ball8" not in _K:
        g = Geo()
        a = np.linspace(-pi / 2, pi / 2, 19)
        g.lathe([(0.0208 * max(0.0, cos(q)), 0.0208 * sin(q)) for q in a], NOSER, None, 40, 80)
        _K["ball8"] = g.done()
    return _K["ball8"]


def eyeM(v):
    """Оси камеры: вправо, вперёд, вверх."""
    E, a = np.asarray(v[0], "f8"), np.asarray(v[1], "f8")
    f = unit(a - E)
    r = unit(np.cross(f, [0, 0, 1.0]))
    A = np.eye(4)
    A[:3, :3], A[:3, 3] = np.stack([r, f, np.cross(r, f)], 1), E
    return A


NP8 = (0.0, 0.086, -0.0885)  # где твой нос в осях камеры


def mynose(v, pl, q=0.0, dz=0.0, X=None, key=90):
    """Твой красный нос внизу кадра; q — насколько его сжали."""
    A = eyeM(v) @ T_(NP8[0], NP8[1], NP8[2] - dz)
    X = X or Heap()
    X.add(ball8(), A @ S_(1 + 0.22 * q, 1 - 0.40 * q, 1 + 0.14 * q))
    return Near((pl, X, v, (A[:3, 3], 0.12)), line=0.0012, key=key)


def rednose(X, m, M, k=0.92):
    X.add(ball8(), M @ headM(m) @ T_(*(nosep(m) + [0, 0.006, -0.001])) @ S_(k))


def phone8(scr):
    """Телефон экраном к −y, середина в нуле, 7.6 × 15.2 см."""
    if ("ph8", scr) not in _K:
        g = Geo()
        w, h, r, n = 0.076, 0.152, 0.011, 5
        P = []
        for cx, cy, a0 in ((w / 2 - r, h / 2 - r, 0), (-w / 2 + r, h / 2 - r, 90), (-w / 2 + r, -h / 2 + r, 180), (w / 2 - r, -h / 2 + r, 270)):
            P += [(cx + r * cos(rad_(a0 + 90 * i / n)), cy + r * sin(rad_(a0 + 90 * i / n))) for i in range(n + 1)]
        g.prism(P[::-1], -0.004, 0.004, PHB)
        quad(g, (-0.0345, -0.0044, -0.0614), (1, 0, 0), (0, 0, 1), 0.069, 0.1228, SCR, atlas().full(scr))
        g.box((0, -0.0043, 0.0685), (0.012, 0.0006, 0.0016), STEEL)
        _K["ph8", scr] = g.done()
    return _K["ph8", scr]


def rings8(X, M, t, t0, per=0.55, r0=0.022, r1=0.115):
    """Круги вызова вокруг телефона."""
    for i in range(3):
        u = ((t - t0) / per - i / 3) % 1.0
        if (t - t0) / per - i / 3 < 0:
            continue
        r, w = mix(r0, r1, u), 0.0042 * (1 - u) + 0.0004
        n = int(u * 24)
        if ("rg8", n) not in _K:
            r, w = mix(r0, r1, n / 24), 0.0042 * (1 - n / 24) + 0.0004
            _K["rg8", n] = Geo().lathe([(r - w, 0), (r + w, 0)], RINGC, R_("x", 90), 40).done()
        X.add(_K["rg8", n], M)


# ------------------------------------------------------------ ты звонишь
def s23a(t):
    """Телефон поднимается с того же стола: вызов «ЮЛЯ», за ним визитка на тарелке."""
    tx = atlas()
    pl = p9.inplace("p22", (-0.62, -0.40, 0.67))
    X = Heap()
    p9.tbl(X, t, (-0.33, 0.20), (0.33, 0.18))
    X.add(p9.ycard(), T_(0, 0, 0.7525) @ R_("z", -4))
    k = back(t, T23 - 0.04, T23 + 0.30, 1.2)
    z = in_(t, T23b - 0.22, T23b + 0.02, 2.2)
    M = T_(0.012 - 0.03 * z, -0.17 - 0.05 * z, mix(0.77, 0.985, k) + 0.004 * sin(t * 34) * (1 - z)) @ R_("z", 5 * sin(t * 3) - 4) @ R_("x", mix(-86, -7, k))
    X.add(phone8("yucall"), M @ S_(1.28))
    rings8(X, M @ T_(0, 0.012, 0.010), t, T23 + 0.16, 0.50, 0.075, 0.170)
    X.light((0.0, -0.36, 1.00), "9cc4ff", 0.7, 0.45 * k)
    X.light((-0.9, 0.2, 1.9), "ffdca8", 1.6, 0.35), X.light((0.8, 1.5, 1.9), "ff9a78", 1.4, 0.6)
    u = cl((t - T23) / (T23b - T23))
    v = (np.array([0.02, mix(-0.60, -0.55, u), 1.02]), np.array([0.0, 0.02, mix(0.90, 0.91, u)]), 42, 2 - 3 * u)
    return [r07.rest6(t, v, True, 7.0), Near((pl, X, v, ((0, 0.2, 0.9), 0.9)), line=0.006, key=91)]


# ------------------------------------------------------------ красный нос: крыльцо больницы
def front8():
    if "fr8" in _K:
        return _K["fr8"]
    tx = atlas()
    g = Geo()
    Y = 5.2
    for j in range(9):  # стена рядами
        for i in range(13):
            x = -7.8 + i * 1.2 + (j % 2) * 0.3
            g.face([(x, Y, j * 0.75), (x + 1.2, Y, j * 0.75), (x + 1.2, Y, j * 0.75 + 0.75), (x, Y, j * 0.75 + 0.75)], BRICK8 if (i + j) % 2 else BRICK9)
    g.box((0, Y - 0.05, 1.08), (2.9, 0.30, 2.20), FRM8, ch=0.03)  # двери
    for s in (-1, 1):
        g.box((s * 0.68, Y - 0.20, 1.04), (1.22, 0.06, 2.00), FRM8, ch=0.02)
        g.box((s * 0.68, Y - 0.235, 1.07), (1.02, 0.02, 1.72), WARMG)
        g.tube([(s * 0.20, Y - 0.27, 0.95), (s * 0.20, Y - 0.31, 1.0), (s * 0.20, Y - 0.31, 1.5), (s * 0.20, Y - 0.27, 1.55)], 0.022, STEEL)
    g.box((0, Y - 0.75, 2.27), (3.7, 1.6, 0.12), FRM8, ch=0.03)  # козырёк
    quad(g, (-1.62, Y - 1.58, 2.36), (1, 0, 0), (0, 0, 1), 3.24, 0.504, LIT8, tx.full("hosp8"))
    g.box((0, Y - 1.54, 2.612), (3.32, 0.06, 0.57), FRM8)
    for s in (-1, 1):
        g.tube([(s * 1.70, Y - 1.4, 0), (s * 1.70, Y - 1.4, 2.22)], 0.06, STEEL, 10)
        for z0 in (0.75, 3.35):  # окна с вырезанными зверями
            for q in (0, 1):
                x = s * (2.55 + q * 1.70)
                g.box((x, Y - 0.04, z0 + 0.62), (1.36, 0.14, 1.52), FRM8, ch=0.02)
                g.box((x, Y - 0.12, z0 + 0.62), (1.16, 0.02, 1.32), WARMG if (s + q + int(z0 * 2)) % 3 else WARMD)
                g.box((x, Y - 0.135, z0 + 0.62), (0.05, 0.02, 1.32), FRM8)
        M = T_(s * 2.5, Y - 1.0, 0)
        g.lathe([(0.20, 0), (0.27, 0.42), (0.30, 0.45), (0.24, 0.45)], BROWN8, M, 16)
        el_(g, (0, 0, 0.95), (0.42, 0.42, 0.55), GRN8, M)
    for i in range(12):
        for j in range(8):
            g.box((-7 + i * 1.25, -2.6 + j * 1.1, -0.02), (1.22, 1.07, 0.06), PAVE8)
    _K["fr8"] = g.done()
    return _K["fr8"]


def s23b(t):
    """Юля в красном носу достаёт такой же и надевает его тебе: шарик летит в самую камеру и садится внизу кадра."""
    tx = atlas()
    m = kto("yulia")
    n = t - NOSE
    X, B = Heap(), Heap()
    B.add(front8())
    B.light((0, 3.2, 2.2), "ffd890", 5.0, 0.9), B.light((-4.5, 3.0, 4.0), "6a9cff", 6.0, 0.6), B.light((4.5, 3.0, 4.0), "6a9cff", 6.0, 0.5)
    E = np.array([0.02 + 0.012 * sin(t * 2.1), -0.575 - 0.035 * spring(t, NOSE, 40, 9), 1.645 + 0.012 * spring(t, NOSE, 40, 9)])
    v = (E, np.array([0.0, 0.05, 1.425]), 52, 2.0 * sin(t * 1.3))
    A = eyeM(v)
    M = T_(0, 0, 0) @ R_("z", 180)
    u = io_(t, T23b + 0.02, NOSE - 0.03)
    C0 = np.array([-0.14, -0.17, 1.16])  # шарик у кармана (в мире: её правая рука слева от нас)
    C1 = (A @ np.array([*NP8, 1.0]))[:3]
    c = vlerp(C0, C1, u) + np.array([-0.05, 0.02, 0.07]) * sin(pi * u)
    off = io_(n, 0.06, 0.42)
    p = stand(m, L=dict(w=(-0.20, 0.10, 0.93), el=(-1, -0.6, 0.2), hand="relax", dir_=(0.45, 0.5, -0.6), palm=(0.7, -0.4, -0.2)), spine=(5 + 7 * u * (1 - off), -2, 4 - 5 * off), gap=0.03)
    p.look(own(M, vlerp(E, c, 0.35 * (1 - u))), 0.92, roll=mix(3, 9, off))
    d_ = unit((-0.22, 0.80, 0.52))
    to = own(M, c) - d_ * 0.018 + np.array([0.0, -0.004, -0.004])
    if off <= 0:
        grab(p, "R", to, el=(1, -0.5, -0.8), hand="pinch", dir_=d_, palm=(-0.55, 0.10, -0.75))
    else:
        grab(p, "R", own(M, C1) - d_ * 0.018, el=(1, -0.5, -0.8), hand="pinch", dir_=d_, palm=(-0.55, 0.10, -0.75))
        w = p.at("wrist.R")
        p.arm("R", vlerp(w, (0.17, 0.26, 1.20), off), el=(1, -0.5, -0.6), hand="relax" if off > 0.3 else "pinch", dir_=vlerp(d_, (-0.25, 0.65, 0.75), off), palm=vlerp((-0.55, 0.10, -0.75), (-0.5, 0.2, -0.5), off))
    e = dict(smile=mix(0.6, 0.95, off), browup=0.55, browin=0.55, squint=0.15 * off, open=0.18 * off)
    X.add(m.mesh(tx, p, {a: Q_(b, 12) for a, b in e.items()}, (0, 0)), M)
    rednose(X, m, M)
    X.light((-0.85, 0.35, 1.9), "ffd49a", 1.5, 0.45), X.light((0.95, 0.35, 1.8), "7fb4ff", 1.6, 0.60)
    Xn = Heap()
    q = max(0.0, spring(t, NOSE, 44, 11)) * 0.8 if n >= 0 else 0.0
    if u < 1:
        X.add(ball8(), T_(*c))
    L_ = [Far((kab.place((-0.4, -0.6, 0.7), fog=(58, 88, 168, 30.0, 200.0, 0.25, 40.0)), B, v, ((0, 4.0, 2.2), 7.0)), soft=6.0), Near((r07.plJ(), X, v, ((0, 0, 1.4), 0.8)), line=0.007, key=92)]
    return L_ + ([mynose(v, r07.plJ(), q, X=Xn)] if u >= 1 else [])


# ------------------------------------------------------------ коридор
def cor8():
    if "cor8" not in _K:
        PA.Tex = lambda *a: Tex(6144, 3400)
        who = ("yulia", "kid2", "kid3", "lesha", "doc")
        _K["cor8"] = PA.init(lambda tx: [kto(k, 1 if k in ("yulia", "lesha") else 0).tex(tx) for k in who])
    return _K["cor8"]


def hall8(X, t, k=1.0, L=(1, 1, 1, 1, 1)):
    """Коридор palata с людьми; k — сила ламп (лица не пересветить)."""
    d = cor8()
    n = len(X.LT)
    PA.hall(X, t, list(L))
    for q in X.LT[n:]:
        q[7] *= k
    return d


def s24(t):
    """Юля идёт спиной вперёд и манит за собой; из палат выглядывают дети."""
    tx = cor8()["tx"]
    X = Heap()
    d = hall8(X, t, 0.95)
    u = t - T24
    y = 2.3 + 1.35 * u  # ты идёшь следом
    b = 0.018 * sin(u * 11.0)
    E = np.array([0.10 * sin(u * 5.5), y, 1.62 + abs(b)])
    m = kto("yulia")
    Y = y + 1.50 - 0.18 * io_(u, 0, 0.5)
    M = T_(0.05, Y, 0) @ R_("z", 180)
    g_ = 0.5 - 0.5 * cos(2 * pi * u / 0.62)
    R_a = dict(w=(0.13, 0.46 - 0.10 * g_, 1.10 + 0.05 * g_), el=(1, -0.5, -0.8), hand=mixf8("flat", "hold", 0.9 * g_), dir_=(-0.12, 1.0 - 0.3 * g_, 0.12 + 0.35 * g_), palm=(-0.10, -0.15 - 0.3 * g_, 1.0))
    p = shag(m, -u * 1.05, k=0.75, lean=-3, R=R_a)
    p.look(own(M, E), 0.9, roll=6 * sin(u * 5))
    X.add(m.mesh(tx, p, dict(smile=0.95, open=Q_(0.25 * abs(sin(u * 9)), 8), browup=0.55, browin=0.5, squint=0.1)), M)
    rednose(X, m, M)
    for k, (w, sx, yy, z) in enumerate((("kid2", -1, 6.1, 0.0), ("kid3", 1, 9.7, 0.0))):  # выглядывают из-за косяков
        q = kto(w, 0)
        o = back(t, T24 + 0.10 + 0.22 * k, T24 + 0.48 + 0.22 * k, 1.3)
        Mk = T_(sx * mix(1.95, 1.18, o), yy, 0) @ R_("z", 180 - sx * 20)
        wv = 24 * sin(t * 13 + k)
        sd = "R" if sx < 0 else "L"
        sg = SIDE[sd]
        H = q.sk.h[BONES["head"]][2] - q.low
        ar = {sd: dict(w=(sg * 0.26, 0.13, H + 0.03), el=(sg, -0.3, -0.5), hand="wide", dir_=(sg * 0.02 + sin(rad_(wv)), 0.05, 1), palm=(0, 1, 0))}
        pk = stand(q, L=ar.get("L"), R=ar.get("R"), spine=(4, -sg * 7, 0), head=(0, -6, -sg * 6), gap=0.02)
        X.add(q.mesh(tx, pk, dict(smile=0.9, open=0.35, browup=0.4)), Mk)
    d["now"].tn = np.array([0.92, 0.93, 1.0])
    X.light((-0.9, Y - 1.0, 2.0), "ffe6c4", 2.2, 0.85), X.light((0.9, Y - 0.8, 1.7), "a8d0ff", 1.9, 0.55), X.light((0, 9.0, 2.2), "ffe0b0", 3.4, 0.8)
    v = (E, np.array([0.03, Y, 1.42]), 58, 1.6 * sin(u * 5.5))
    return [Layer((d["now"], X, v, ((0, Y + 1.5, 1.2), 5.0)), line=0.012), mynose(v, r07.plJ())]


def mixf8(a, b, k):
    return r07.mixf(a, b, Q_(k, 8))


# ------------------------------------------------------------ палата
YW = 1.45  # стена за кроватью
WX, WZ = (-1.78, -0.64), (0.88, 2.22)  # окно


def ward8():
    """Дальний план палаты: стена, пол, окно, рисунки, тумбочка с лампой."""
    if "wd8" in _K:
        return _K["wd8"]
    tx = atlas()
    g = Geo()
    q = lambda a, b, c, d, m, y=YW: g.face([(a, y, c), (b, y, c), (b, y, d), (a, y, d)], m)
    X_ = np.linspace(-3.4, 2.6, 13)
    for a, b in zip(X_[:-1], X_[1:]):
        q(a, b, 1.10, 3.2, PA.WUP), q(a, b, 0, 0.98, PA.WLO), q(a, b, 0.98, 1.10, PA.BAND, YW - 0.004)
        g.box(((a + b) / 2, YW - 0.02, 0.06), (b - a, 0.05, 0.12), PA.DFR)
    for s, x in ((-1, -3.4), (1, 2.6)):  # боковые стены
        g.box((x + s * 0.05, -1.2, 1.6), (0.1, 5.4, 3.2), PA.WUP), g.box((x - s * 0.01, -1.2, 0.5), (0.1, 5.4, 1.0), PA.WLO)
    g.box((0, -1.2, 3.25), (6.2, 5.4, 0.1), PA.CEIL)
    for i in range(15):
        for j in range(12):
            x, y = -3.4 + i * 0.41, YW - 0.41 * (j + 1)
            g.face([(x, y, 0.006), (x + 0.40, y, 0.006), (x + 0.40, y + 0.40, 0.006), (x, y + 0.40, 0.006)], FLA8 if (i + j) % 2 else FLB8)
    # окно
    (a, b), (c, d) = WX, WZ
    quad(g, (a, YW - 0.012, c), (1, 0, 0), (0, 0, 1), b - a, d - c, NIGHT8, tx.full("win8"))
    for x in (a - 0.03, (a + b) / 2, b + 0.03):
        g.box((x, YW - 0.05, (c + d) / 2), (0.06 if x != (a + b) / 2 else 0.045, 0.10, d - c + 0.10), PA.DFR, ch=0.008)
    for z in (c - 0.02, d + 0.03):
        g.box(((a + b) / 2, YW - 0.05, z), (b - a + 0.12, 0.10, 0.06), PA.DFR, ch=0.008)
    g.box(((a + b) / 2, YW - 0.14, c - 0.065), (b - a + 0.26, 0.32, 0.04), PA.DFR, ch=0.010)
    # рисунки
    for i, (x, z, r) in enumerate(((0.92, 1.72, 4), (1.42, 1.50, -5), (0.98, 1.30, -3), (1.62, 1.90, 6))):
        M = T_(x, YW - 0.012, z) @ R_("y", r)
        quad(g, (-0.21, 0, -0.154), (1, 0, 0), (0, 0, 1), 0.42, 0.308, PAPER8, tx.full(f"kidp{(i + 1) % 3}"), M)
        g.lathe([(0.012, 0), (0.010, 0.006), (0, 0.008)], NOSER, M @ T_(0, -0.004, 0.135) @ R_("x", 90), 10)
    # тумбочка, лампа-ночник, стакан
    M = T_(0.92, 1.10, 0)
    g.box((0, 0, 0.36), (0.46, 0.42, 0.66), WOODW, M, ch=0.02)
    for z in (0.24, 0.50):
        g.box((0, -0.213, z), (0.40, 0.02, 0.22), WOODW, M, ch=0.006), g.box((0, -0.232, z), (0.10, 0.02, 0.018), STEEL, M)
    g.lathe([(0, 0.69), (0.075, 0.69), (0.075, 0.705), (0.018, 0.715), (0.016, 0.86)], WOODW, M @ T_(0.06, 0.05, 0), 20)
    g.lathe([(0.135, 0.85), (0.085, 1.04), (0.080, 1.04), (0.130, 0.85)], SHADE8, M @ T_(0.06, 0.05, 0), 28)
    g.lathe([(0.03, 0.69), (0.036, 0.79), (0.033, 0.79), (0.028, 0.695)], STEEL, M @ T_(-0.14, -0.08, 0), 14)
    _K["wd8"] = g.done()
    return _K["wd8"]


SHADE8 = lum("ffd27a", 0.55)
FLA8 = mat2("b8d4e8", "90b2d0", "46628c", "182850", "ffffff", "a8c8e8", line=0, hiw=0)
FLB8 = mat2("9cbcd8", "789cc0", "3a547e", "182850", "ffffff", "a8c8e8", line=0, hiw=0)


def bed8(empty=False):
    """Кровать изголовьем к стене (y = +0.98), одеяло со звёздами; empty — одеяло откинуто."""
    if ("bed8", empty) in _K:
        return _K["bed8", empty]
    tx = atlas()
    g = Geo()
    P_ = rooms.pillow
    for s in (-1, 1):
        g.box((s * 0.485, 0.0, 0.40), (0.04, 1.96, 0.10), STEEL, ch=0.015)
        g.tube([(s * 0.485, 0.99, 0.02), (s * 0.485, 0.99, 1.02), (s * 0.45, 0.99, 1.075), (s * 0.38, 0.99, 1.095), (0, 0.99, 1.10)], 0.020, STEEL, 10)
        g.tube([(s * 0.485, -0.99, 0.02), (s * 0.485, -0.99, 0.66), (s * 0.45, -0.99, 0.70), (0, -0.99, 0.71)], 0.020, STEEL, 10)
    for x in (-0.32, -0.16, 0, 0.16, 0.32):
        g.tube([(x, 0.99, 0.45), (x, 0.99, 1.09)], 0.011, STEEL, 8)
    P_(g, (0.94, 1.94, 0.17), SHW, T_(0, 0, 0.50), 6)
    P_(g, (0.66, 0.42, 0.17), SHW, T_(0, 0.80, 0.80) @ R_("x", 62), 3.0)
    P_(g, (0.60, 0.40, 0.15), SHW, T_(0.02, 0.66, 0.66) @ R_("x", 24), 3.0)
    # одеяло: сетка высот, под ним ноги
    ny, nx = 46, 34
    y = np.linspace(0.30, -0.97, ny)
    x = np.linspace(-0.62, 0.62, nx)
    Yg, Xg = np.meshgrid(y, x, indexing="ij")
    top = 0.602 + 0.012 * np.sin(Yg * 13 + Xg * 5) * np.exp(-((Xg / 0.5) ** 2))
    if not empty:
        for s in (-1, 1):  # ноги
            top += 0.085 * np.exp(-(((Xg - s * 0.085) / 0.075) ** 2)) * np.clip((Yg + 0.52) / 0.12, 0, 1) * (1 - 0.35 * np.clip((0.1 - Yg) / 0.6, 0, 1))
            top += 0.055 * np.exp(-(((Xg - s * 0.085) / 0.05) ** 2) - ((Yg + 0.43) / 0.06) ** 2)
    e = np.clip((np.abs(Xg) - 0.47) / 0.15, 0, 1)
    Xq = np.where(np.abs(Xg) > 0.47, np.sign(Xg) * (0.47 + 0.055 * np.sin(e * pi / 2)), Xg)
    Z = top - 0.24 * e**1.4 - 0.012 * np.sin(Yg * 26) * e
    P = np.stack([Xq, Yg, Z], -1)
    N = np.cross(np.gradient(P, axis=1), np.gradient(P, axis=0))
    N /= np.maximum(np.linalg.norm(N, axis=-1, keepdims=True), 1e-9)
    N = np.where(N[..., 2:] < 0, -N, N)
    x_, y_, s_, W_, H__ = tx.r["star8"]
    uv = np.stack([x_ + (Xg / 1.24 + 0.5) * W_ * s_, y_ + (0.30 - Yg) / 1.27 * H__ * s_], -1)
    wheels.grid(g, P[:, ::-1], N[:, ::-1], CLOTH8, uv[:, ::-1])
    # отворот
    Pf = np.stack([Xq[:6] * 1.004, np.linspace(0.335, 0.185, 6)[:, None] + 0 * Xg[:6], Z[:6] + 0.016], -1)
    Nf = N[:6]
    wheels.grid(g, Pf[:, ::-1], Nf[:, ::-1], SHW)
    _K["bed8", empty] = g.done()
    return _K["bed8", empty]


import wheels


def bear8():
    if "bear8" not in _K:
        g = Geo()
        el_(g, (0, 0, 0.085), (0.070, 0.060, 0.080), BROWN8), el_(g, (0, 0.012, 0.085), (0.050, 0.055, 0.058), CREAM8)
        el_(g, (0, 0.010, 0.205), (0.066, 0.060, 0.058), BROWN8), el_(g, (0, 0.058, 0.190), (0.030, 0.024, 0.022), CREAM8), el_(g, (0, 0.079, 0.199), (0.010, 0.007, 0.007), PHB)
        for s in (-1, 1):
            el_(g, (s * 0.050, 0.004, 0.258), (0.024, 0.014, 0.024), BROWN8), el_(g, (s * 0.050, 0.012, 0.258), (0.014, 0.010, 0.014), CREAM8)
            el_(g, (s * 0.024, 0.064, 0.218), (0.0065, 0.005, 0.0075), PHB)
            el_(g, (s * 0.078, 0.022, 0.110), (0.026, 0.030, 0.050), BROWN8, R_("y", 0)), el_(g, (s * 0.048, 0.080, 0.030), (0.030, 0.050, 0.030), BROWN8), el_(g, (s * 0.048, 0.126, 0.032), (0.019, 0.006, 0.019), CREAM8)
        _K["bear8"] = g.done()
    return _K["bear8"]


def drip8():
    if "drip8" not in _K:
        g = Geo()
        g.tube([(0, 0, 0.05), (0, 0, 1.86)], 0.011, STEEL, 8)
        g.tube([(-0.13, 0, 1.84), (0, 0, 1.88), (0.13, 0, 1.84)], 0.009, STEEL, 6)
        for i in range(5):
            a = i * 2 * pi / 5
            g.tube([(0, 0, 0.09), (0.24 * cos(a), 0.24 * sin(a), 0.04)], 0.011, STEEL, 6)
        rooms.pillow(g, (0.115, 0.035, 0.19), BAG8, T_(0.13, 0, 1.72), 4)
        _K["drip8"] = g.done()
    return _K["drip8"]


BAG8 = lum("cfeaff", 0.10, line=0.5)


def flags8(X, t, y=YW - 0.05, z=1.86):
    """Флажки «ЛЁША» на верёвке; на имени подпрыгивают по одному."""
    if "fl8" not in _K:
        tx = atlas()
        L_ = []
        for i in range(4):
            g = Geo()
            P = [(0, 0), (20, 0), (20, 21), (10, 27), (0, 21)]
            for s in (1, -1):
                Q = [((a - 10) * 0.0105, -0.002 * s, -b * 0.0105) for a, b in P]
                g.face(Q[::-1] if s > 0 else Q, PAPER8, tx.uv(f"fl8{i}", *(P[::-1] if s > 0 else P)))
            L_.append(g.done())
        _K["fl8"] = L_
    S_c = lambda x: 0.055 * (x / 0.62) ** 2
    g = Geo()
    xs = np.linspace(-0.66, 0.66, 13)
    g.tube([(x, y, z + S_c(x)) for x in xs], 0.0045, STEEL, 5)
    X.add(g.done())
    for i in range(4):
        x = (i - 1.5) * 0.245
        n = t - NAME - 0.07 * i
        k = 1 + (0.32 * sin(pi * cl(n / 0.26)) if 0 < n < 0.26 else 0)
        X.add(_K["fl8"][i], T_(x, y - 0.012, z + S_c(x)) @ R_("y", -x * 8) @ R_("x", 5 * sin(t * 2.2 + i) - (26 * sin(pi * cl(n / 0.34)) if 0 < n < 0.34 else 0)) @ S_(k))


def wardfar(v, soft=3.0, warm=1.0):
    B = Heap()
    B.add(ward8())
    B.light((0.98, 0.70, 1.25), "ffcf80", 3.0, 1.25 * warm), B.light((-1.2, 0.5, 1.8), "7fb0ff", 2.4, 0.55), B.light((0.2, -0.3, 2.6), "ffe2b8", 3.8, 0.75 * warm)
    return Far((kab.place((-0.4, -0.6, 0.7), fog=(58, 88, 168, 30.0, 200.0, 0.25, 40.0)), B, v, ((0, 0.4, 1.2), 3.4)), soft=soft)


def plW():
    if "plW" not in _K:
        atlas()
        _K["plW"] = kab.place((-0.52, -0.50, 0.69), fog=(58, 88, 168, 40.0, 300.0, 0.25, 40.0))
    return _K["plW"]


BEDY, HIPY = -0.10, 0.42


def bedpose(m, lean=-8, y=HIPY, **k):
    """Сидит в кровати, ноги вытянуты к нам под одеялом."""
    hip = m.sk.h[BONES["upperleg01.L"]][2] - m.low
    p = Poza(m, (0, 0, 0.665 - hip), 0)
    p.spine(lean, *k.get("sp", (0, 0)))
    for q in "LR":
        sg = SIDE[q]
        p.leg(q, (sg * 0.085, 0.80, 0.66), knee=(sg * 0.05, 0.3, 1.0), pitch=-20)
    return p


def lesha25(t, E, X, tx):
    m = kto("lesha")
    M = T_(0, HIPY + BEDY, 0) @ R_("z", 180)
    ln = io_(t, LEAN, BEEP - 0.04) * (1 - io_(t, BEEP + 0.16, BEEP + 0.50))
    lk = io_(t, CASH - 0.05, CASH + 0.22)
    up = io_(t, T25 + 0.25, T25 + 0.75)  # поднял голову от альбома
    p = bedpose(m, -7 + 22 * ln, sp=(2 * sin(t * 1.7), 0))
    tg = vlerp((0.02, -0.40, 0.72), E, up)
    tg = vlerp(tg, (0.0, E[1] + 0.42, E[2] + 0.40), 0.85 * lk)
    p.look(own(M, tg), 0.85, roll=7 * sin(t * 1.3) * (1 - ln) + 4)
    return m, p, M, ln, lk, up


def s25(t):
    """Палата: Лёша поднимает глаза от рисунка, на верёвке его имя; он тянется и жмёт тебе на нос — над тобой выскакивает зарплата."""
    tx = atlas()
    X = Heap()
    k1 = io_(t, T25 - 0.1, NAME + 0.1)
    k2 = io_(t, LEAN - 0.05, BEEP - 0.02) * (1 - io_(t, BEEP + 0.15, CASH + 0.05))
    E = vlerp((0.34, -1.80, 1.42), (0.05, -0.92, 1.27), k1)
    E = vlerp(E, (0.01, -0.285, 1.225), k2)
    E = E + np.array([0.006 * sin(t * 2.3), 0, 0.005 * sin(t * 3.1)])
    a = vlerp((0.05, 0.30, 1.18), (0.0, 0.35, 1.20), k1)
    a = vlerp(a, (0.0, 0.30, 1.135), k2)
    a = a + np.array([0, 0, 0.045]) * io_(t, CASH, CASH + 0.3)
    v = (E, a, mix(56, 52, k1), 1.2 * sin(t * 1.1))
    A = eyeM(v)
    m, p, M, ln, lk, up = lesha25(t, E, X, tx)
    n = t - BEEP
    sq = sin(pi * cl((n + 0.05) / 0.30)) if -0.05 < n < 0.25 else 0.0
    # левая рука держит альбом на коленях
    p.arm("L", own(M, (0.115, -0.02, 0.80)), el=(-1, -0.5, -0.2), hand="hold", dir_=(0.35, 0.85, -0.1), palm=(0.6, 0.0, 0.75))
    if ln > 0.02:
        N_ = (A @ np.array([NP8[0], NP8[1] + 0.020 - 0.010 * sq, NP8[2] + 0.006, 1.0]))[:3]
        d_ = unit(own(M, N_) - own(M, (-0.12, 0.30, 0.98)))
        w0 = np.array([0.12, 0.26, 0.82])
        tipf = lambda q_, s_: tipP(q_, s_, 2)
        grab(p, "R", vlerp(w0, own(M, N_), ln), pt=tipf, el=(1, -0.5, -0.8), hand="point", dir_=vlerp((-0.2, 1, 0.1), d_, ln), palm=(-0.15, 0.1, -1), reach=0.14)
    else:
        p.arm("R", own(M, (-0.12, 0.02, 0.80)), el=(1, -0.5, -0.2), hand="hold", dir_=(-0.35, 0.85, -0.1), palm=(-0.6, 0, 0.75))
    ha = io_(t, BEEP, BEEP + 0.10) * (1 - io_(t, T25b - 0.05, T25b + 0.05))
    tk = talk(t, 0.45, 0.55) if (LEAN + 0.2 < t < BEEP + 0.05 or t > T25b) and t < at("зарабатывать") + 0.75 else dict(smile=0.6, open=0.0)
    e = dict(tk, browup=0.25 + 0.45 * lk, wide=0.3 * lk)
    if ha > 0:
        e = dict(smile=0.95, open=0.5 + 0.12 * sin(t * 36), squint=0.5, browup=0.4)
    g = m.mesh(tx, p, {a_: Q_(b_, 10) for a_, b_ in e.items()}, (0, 6 * lk if up > 0.5 else -16))
    g = m.only(g, lambda P, n_: P[:, 2] > m.sk.h[BONES["upperleg01.L"]][2] - 0.13, "верх")
    X.add(g, M)
    X.add(bed8(), T_(0, BEDY, 0)).add(bear8(), T_(0.33, 0.30, 0.60) @ R_("z", 158) @ R_("x", 8)).add(drip8(), T_(-0.66, 0.52, 0))
    g = Geo()  # трубка капельницы к руке
    h = (M @ np.array([*p.at("lowerarm02.L"), 1.0]))[:3] if False else np.array([-0.20, 0.34, 0.84])
    g.tube([(-0.53, 0.52, 1.62), (-0.53, 0.50, 1.30), (-0.50, 0.44, 0.95), (-0.40, 0.38, 0.74), (-0.28, 0.35, 0.74), tuple(h)], 0.0035, BAG8, 6)
    X.add(g.done())
    alb8(X, t, M, up)
    flags8(X, t)
    X.light((0.75, 0.05, 1.45), "ffd08a", 1.3, 0.42), X.light((-0.95, 0.30, 1.7), "8fbcff", 1.5, 0.55), X.light((0.1, 0.95, 1.9), "ffe8c0", 1.0, 0.40)
    L_ = [wardfar(v), Near((plW(), X, v, ((0, 0.1, 1.0), 1.5)), line=0.009, key=93)]
    if t > CASH - 0.02:
        L_.append(cash8(t, v))
    return L_ + [mynose(v, plW(), sq)]


def alb8(X, t, M, up):
    """Альбом с рисунком клоуна на коленях."""
    if "alb8" not in _K:
        tx = atlas()
        g = Geo()
        g.box((0, 0, 0.004), (0.30, 0.215, 0.008), BENCH8, ch=0.002)
        g.face([(-0.145, -0.103, 0.0085), (0.145, -0.103, 0.0085), (0.145, 0.103, 0.0085), (-0.145, 0.103, 0.0085)], PAPER8, tx.full("kidp1"))
        _K["alb8"] = g.done()
    X.add(_K["alb8"], T_(0, -0.045 + BEDY + 0.12, 0.775) @ R_("x", 34))


BENCH8 = mat2("ffc83c", "e09a28", "7a4a34", "2c1a24", "fff0b0", "f0b040", hiw=0.6)
GOLD8, GOLDS8 = lum("ffd84a", 0.42), mat2("e8902c", "b05a24", "5a2424", "240c14", "fff0a0", "e89040", hard=0, hiw=0.8, line=0.7)


def cash8(t, v):
    """«500 000 €» выскакивает из носа, как чек из кассы, и повисает над тобой."""
    if "cash8" not in _K:
        _K["cash8"] = text3("500 000 €", BLACK(), 0.105, 0.022, GOLD8, GOLDS8).done()
        _K["cash8w"] = float(np.ptp(_K["cash8"]["V"][:, 0]))
    A = eyeM(v)
    k = back(t, CASH - 0.02, CASH + 0.32, 1.35)
    d = 0.62
    z = mix(-0.30, 0.318, k) + 0.004 * sin(t * 5)
    M = A @ T_(0, d, z) @ R_("x", 14) @ R_("y", 3.0 * sin(t * 3.2)) @ R_("z", 360 * (1 - cl((t - CASH) / 0.34)) ** 2) @ S_(max(0.02, min(1.0, cl(k * 1.4)) * 0.50 / _K["cash8w"]))
    X = Heap()
    X.add(_K["cash8"], M)
    return Near((plW(), X, v, (M[:3, 3], 0.4)), line=0.005, key=94)


# ------------------------------------------------------------ последний лист
def s26(t):
    """Ночь, Лёша в твоём красном носу стоит у окна; на стене календарь с одним листом, лист качается."""
    tx = atlas()
    X = Heap()
    m = kto("lesha")
    M = T_(-1.03, 1.02, 0) @ R_("z", 60)
    n = t - SMI
    # рисует пальцем по стеклу
    u = cl((t - T26 - 0.25) / 0.95)
    q_ = pi * (1.15 + 0.70 * u)
    S0 = np.array([-1.40, YW - 0.025, 1.19])
    pt_ = S0 + np.array([0.060 * cos(q_), 0, 0.060 * sin(q_)])
    p = stand(m, L=dict(w=own(M, (-1.13, 0.86, 0.60)), el=(-1, -0.5, 0), hand="relax", dir_=(0.0, 0.15, -1), palm=(1, 0, 0)), spine=(4, 0, 0), gap=0.0)
    p.look(own(M, vlerp(pt_, S0 + [0.05, 1.0, 0.75], io_(t, SMI + 0.1, SMI + 0.7))), 0.85, roll=-3)
    grab(p, "R", own(M, pt_), pt=lambda a, b: tipP(a, b, 2), el=(1, -0.4, -0.7), hand="point", dir_=unit(own(M, pt_) - own(M, (-0.98, 0.95, 1.0))), palm=(-0.3, 0.1, -1), reach=0.14)
    X.add(m.mesh(tx, p, dict(smile=0.35, browin=0.6, lid=0.12), (0, 6)), M)
    rednose(X, m, M, 0.95)
    # улыбка на стекле
    if "fog8" not in _K:
        g = Geo()
        g.face([(0.105 * cos(a), 0, 0.10 * sin(a)) for a in np.linspace(0, 2 * pi, 28, endpoint=False)], FOG8)
        _K["fog8"] = g.done()
    X.add(_K["fog8"], T_(*(S0 + [0, 0.004, 0])))
    g = Geo()
    for s in (-1, 1):
        g.lathe([(0, 0), (0.0095, 0)], FOGL, T_(*(S0 + [s * 0.028, -0.001, 0.026])) @ R_("x", 90), 12)
    if u > 0.03:
        A_ = np.linspace(1.15 * pi, q_, max(3, int(18 * u) + 2))
        g.tube([S0 + [0.060 * cos(a), -0.001, 0.060 * sin(a) + 0.012] for a in A_], 0.0048, FOGL, 6)
    X.add(g.done())
    # календарь
    if "cal86" not in _K:
        g = Geo()
        g.box((0, 0.004, -0.10), (0.40, 0.012, 0.66), BENCH8, ch=0.004)
        g.box((0, -0.006, 0.185), (0.38, 0.022, 0.035), STEEL, ch=0.004)
        for i in range(5):  # корешки оторванных листов
            g.box((0, -0.004 - 0.0008 * i, 0.158 - 0.004 * (i % 3)), (0.35 - 0.02 * (i % 2), 0.001, 0.022), SHW)
        _K["cal86"] = g.done()
    C = T_(-2.06, YW - 0.02, 1.66)
    X.add(_K["cal86"], C)
    X.add(leaf8(9 + 13 * sin(t * 3.4) * (0.6 + 0.4 * sin(t * 1.9)) + 26 * sin(pi * cl(n / 0.7)) * (0 < n < 0.7)), C @ T_(0, -0.013, 0.168))
    X.light((-1.2, 0.95, 1.95), "8fbcff", 1.3, 0.60), X.light((-0.35, 0.35, 1.6), "ffcf8a", 1.3, 0.38), X.light((-2.0, 0.6, 2.2), "ffe0b0", 1.1, 0.35)
    w = io_(t, T26, T27)
    E = vlerp((-1.66, -0.34, 1.36), (-1.56, -0.58, 1.38), w)
    v = (E, vlerp((-1.55, 1.45, 1.27), (-1.545, 1.45, 1.27), w), 49, 0.0)
    return [wardfar(v, 2.0, 0.45), Near((plW(), X, v, ((-1.4, 1.1, 1.3), 1.2)), line=0.009, key=95)]


FOG8 = lum("7c9cdc", 0.0)
FOGL = lum("16265e", 0.0)


def leaf8(a):
    """Лист календаря, отогнутый на a градусов у нижнего края."""
    a = round(a)
    if ("leaf8", a) not in _K:
        tx = atlas()
        x_, y_, s_, W_, H__ = tx.r["cal8"]
        w, h, n = 0.352, 0.352 * 42 / 36, 12
        g = Geo()
        k = np.linspace(0, 1, n + 1)
        an = np.radians(a) * k**1.4
        dy, dz = np.concatenate([[0], np.cumsum(np.sin(an[1:]) * h / n)]), np.concatenate([[0], np.cumsum(np.cos(an[1:]) * h / n)])
        for i in range(n):
            Q = [(-w / 2, -dy[i + 1], -dz[i + 1]), (w / 2, -dy[i + 1], -dz[i + 1]), (w / 2, -dy[i], -dz[i]), (-w / 2, -dy[i], -dz[i])]
            V_ = lambda q: (x_ + W_ * s_ * q[0], y_ + H__ * s_ * q[1])
            g.face(Q, PAPER8, [V_((0, k[i + 1])), V_((1, k[i + 1])), V_((1, k[i])), V_((0, k[i]))])
            g.face(Q[::-1], SHW)
        _K["leaf8", a] = g.done()
    return _K["leaf8", a]


def build():
    r07.buildr(), p9.ycard(), phone8("yucall")


def buildf():
    atlas(), front8(), ball8(), r07.plJ()


def buildw():
    atlas(), ward8(), bed8(), bear8(), drip8(), ball8(), plW()


s23a.build, s23b.build, s24.build = build, buildf, cor8
s25.build = s26.build = buildw
SHOTS = [(s23a, T23, None), (s23b, T23b, ("рывок", 26, 0, 0.12)), (s24, T24, ("рывок", 30, 0, 0.12)), (s25, T25, None), (s26, T26, None)]
DUR = T27
if __name__ == "__main__":
    print({k: round(v, 2) for k, v in globals().items() if isinstance(v, float) and k.isupper() or k.startswith("T2")})

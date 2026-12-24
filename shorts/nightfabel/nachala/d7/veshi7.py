"""Вещи второй части: торт «29», евро, счётная машинка. 1 единица = 3 см, низ вещи в нуле, лицом в −y."""
from osnova import *
import stol
from lib import quad, text3
from wheels import grid

CRM = mat2("fff4e2", "ecd8d0", "9484b4", "2c2048", "ffffff", "b49ccc", hard=0, hiw=0.45, line=0.7)
SPG = mat2("d8a868", "a87444", "56304a", "2a1428", "ffe0a8", "9a6a58", hard=0, hiw=0.1, line=0.5)
CHO = mat2("6a3a30", "42221f", "1c0f1c", "0c060c", "ffcaa0", "5a3844", hard=0, hiw=1.0, line=0.6, ref=0.12)
BRY = mat2("5a78d8", "2e4496", "121c50", "060a22", "d8e6ff", "4460b8", hard=0, hiw=1.0, line=0.6)
PRL = mat2("ffe08c", "d29a3c", "6e4028", "2a1418", "fff8d8", "e0a04c", hard=0, hiw=1.0, line=0.5)
DSH = mat2("dfe6fa", "98a6d0", "3e4a80", "141a3c", "ffffff", "8296d4", hard=0, hiw=1.0, line=0.8, ref=0.2)
NUMF = mat2("ffe468", "ffc93c", "c8842c", "34161a", "fffbe0", "ffd27a", hiw=0.6, line=1.0, emit=0.30)
NUMI = mat2("fffbe8", "fff0c0", "c89a70", "7a4a2c", "ffffff", "ffe6b0", hiw=0.2, line=0.5)
NUMS = mat2("f0a42c", "b4681e", "56281f", "240e14", "ffe494", "9c5a38", hard=0, hiw=0.7, line=0.8)
FL0, FL1, FL2 = lum("ff9a34", 0.85), lum("ffd868", 1.0), lum("fffbe0", 1.0)
WCK = mat2("4a3a3c", "2a1e24", "140c14", "08040a", "8a7070", "3a2c38", hard=0, line=0.4)
_V = {}


# ------------------------------------------------------------ торт
RC, HC_ = 3.15, 3.7  # тело торта
TOPZ = 0.36 + HC_


def swirl(g, M, r, h, m, tw=5.0, n=6):
    """Крем из звёздчатой насадки: закрученный гребешок."""
    a, v = np.meshgrid(np.linspace(0, 2 * pi, 43), np.linspace(0, 1, 13), indexing="ij")
    R = r * np.interp(v, [0, 0.10, 0.35, 0.62, 0.85, 1], [0.86, 1.0, 0.92, 0.62, 0.27, 0.02])
    R = R * (1 + 0.15 * np.cos(n * a + tw * v))
    P = np.stack([R * np.cos(a), R * np.sin(a), h * v ** 0.92], -1)
    N = np.cross(np.gradient(P, axis=0), np.gradient(P, axis=1))
    N /= np.maximum(np.linalg.norm(N, axis=-1, keepdims=True), 1e-9)
    grid(g, P, N, m, None, M)


def strokes(s_):
    """Ниточка глазури посередине цифры."""
    if s_ == "2":
        P = [(-0.72, 2.10), (-0.52, 2.38), (-0.10, 2.56), (0.32, 2.46), (0.56, 2.14), (0.50, 1.72), (0.18, 1.30), (-0.30, 0.84), (-0.68, 0.42), (-0.30, 0.34), (0.72, 0.34)]
    else:
        a = np.linspace(-0.25, 2 * pi - 0.25, 22)
        P = [(-0.05 + 0.78 * cos(b), 1.94 + 0.68 * sin(b)) for b in a] + [(0.72, 1.45), (0.55, 0.98), (0.18, 0.56), (-0.40, 0.36)]
    return [[tuple(p) for p in kit_smooth(P)]]


def kit_smooth(P, n=40):
    import desk
    return desk.smooth([tuple(p) for p in P], 4)


def cake():
    """Торт под шоколадом: бока в креме гребёнкой, снизу коржи, сверху розочки с черникой. Отдельно цифры-свечи."""
    if "cake" in _V:
        return _V["cake"]
    q = rnd(5)
    g = Geo()
    g.lathe([(0, 0), (2.6, 0), (2.8, 0.05), (4.25, 0.24), (4.42, 0.32), (4.38, 0.36), (4.2, 0.33), (2.9, 0.14), (0, 0.14)], DSH, None, 72)
    g.lathe([(3.55, 0.15), (3.55, 0.30), (0, 0.30)], PRL, None, 72)
    z0 = 0.30
    P = [(0, z0), (RC, z0)]
    for i in range(11):  # гребёнка по крему
        z = z0 + 0.06 + (HC_ - 0.55) * i / 11
        h = (HC_ - 0.55) / 11
        P += [(RC + 0.07, z + h * 0.2), (RC + 0.09, z + h * 0.5), (RC + 0.05, z + h * 0.85), (RC, z + h)]
    P += [(RC, z0 + HC_ - 0.3), (RC - 0.10, z0 + HC_ - 0.06), (RC - 0.3, z0 + HC_), (0, z0 + HC_)]
    g.lathe(P, CRM, None, 88, 60)
    # глазурь: крышка и подтёки
    n = 19
    a = np.linspace(0, 2 * pi, n * 12 + 1)
    L_ = q.uniform(0.45, 1.75, n)
    L_ = np.append(L_, L_[0])
    s = np.abs(np.sin(a * n / 2)) ** 0.62
    j = np.clip((a / (2 * pi) * n).astype(int), 0, n - 1)
    l_ = 0.18 + s * L_[j]
    A, V = np.meshgrid(a, np.linspace(0, 1, 15), indexing="ij")
    l_ = l_[:, None]
    bead = 0.13 * np.exp(-((V - 0.86) / 0.13) ** 2) * np.clip(l_ - 0.4, 0, 1)
    r = RC + 0.16 - 0.03 * V + bead - 0.17 * np.clip((V - 0.93) / 0.07, 0, 1) ** 2
    zt = z0 + HC_ + 0.02
    X = np.stack([r * np.cos(A), r * np.sin(A), zt - V * l_], -1)
    N = np.cross(np.gradient(X, axis=1), np.gradient(X, axis=0))
    N /= np.maximum(np.linalg.norm(N, axis=-1, keepdims=True), 1e-9)
    N = np.where((np.sum(N * np.stack([np.cos(A), np.sin(A), 0 * A], -1), -1) < 0)[..., None], -N, N)
    grid(g, X, N, CHO)
    g.lathe([(RC + 0.16, zt), (RC + 0.12, zt + 0.10), (RC - 0.02, zt + 0.17), (0, zt + 0.17)], CHO, None, 88, 60)
    zt += 0.17
    for i in range(14):  # розочки по краю, через одну ягода
        b = 2 * pi * (i + 0.5) / 14
        M = T_((RC - 0.42) * cos(b), (RC - 0.42) * sin(b), zt - 0.02) @ R_("z", math.degrees(b))
        swirl(g, M, 0.50, 0.62 if i % 2 else 0.36, CRM)
        if i % 2 == 0:
            g.lathe([(0, -0.30), (0.20, -0.24), (0.31, -0.02), (0.27, 0.18), (0.15, 0.27), (0.13, 0.22), (0.06, 0.20), (0, 0.20)], BRY, M @ T_(0, 0, 0.52) @ R_("y", q.uniform(-18, 18)), 30, 75)
    for i in range(30):  # ракушки по низу
        b = 2 * pi * i / 30
        swirl(g, T_((RC + 0.22) * cos(b), (RC + 0.22) * sin(b), z0 - 0.02) @ R_("z", math.degrees(b)) @ R_("y", 24), 0.36, 0.46, CRM, 3.0, 5)
    for i in range(26):  # золотые бусины по глазури
        b, r_ = q.uniform(0, 2 * pi), q.uniform(0.3, RC - 1.0)
        k = q.uniform(0.05, 0.085)
        g.lathe([(0, -k), (k * 0.8, -k * 0.6), (k, 0), (k * 0.8, k * 0.6), (0, k)], PRL, T_(r_ * cos(b), r_ * sin(b), zt + k * 0.7), 10)
    d = dict(body=g.done())
    for i, s_ in enumerate("29"):  # свечи-цифры
        g = Geo()
        text3(s_, BLACK(), 2.95, 0.62, NUMF, NUMS, 0, T_(0, -0.31, 0), g)
        sh_ = strokes(s_)
        for P in sh_:
            g.tube([(x, -0.33, z) for x, z in P], 0.085, NUMI, 10)
        g.tube([(0.02, 0, 2.9), (0.0, 0.0, 3.12), (0.03, 0, 3.30)], 0.035, WCK, 8)
        d["num", i] = g.done()
    d["at"] = [np.array([x, -0.35, zt - 0.10]) for x in (-1.28, 1.28)]
    _V["cake"] = d
    return d


def flame(X, p, t, k, lean=0.0, s=0):
    """Пламя свечи: рыжий край, жёлтое тело, белая сердцевина."""
    if k < 0.03:
        return
    a = lean + 5 * sin(t * 13 + s) + 4 * sin(t * 23 + 2 * s)
    h = k * (1 + 0.08 * sin(t * 19 + 3 * s))
    for m, r, z, y in ((FL0, 1.0, 1.0, 0.0), (FL1, 0.70, 0.74, -0.10), (FL2, 0.36, 0.44, -0.16)):
        g = Geo()
        g.lathe([(0, 0), (0.13 * r, 0.05), (0.21 * r, 0.20), (0.20 * r, 0.36), (0.12 * r, 0.62 * z), (0.045 * r, 0.86 * z), (0, 1.04 * z)], m, T_(p[0], p[1] + y, p[2]) @ R_("y", a) @ S_(h * 1.4), 18, 80)
        X.add(g.done())


# ------------------------------------------------------------ евро: рисунок свой, условный
EW, EH = 16.0, 8.2
EUM = mat2("ffffff", "d4dcd8", "5a7090", "142038", "ffffff", "90b0b8", tex=1, hiw=0.1, line=0.5)
EUS = mat2("e4ecd8", "b8c8b4", "4e6a78", "142038", "ffffff", "88a8a0", tex=1, hiw=0, line=0.4)
STRP = mat2("ffffff", "e0d4cc", "7a6c94", "241a3c", "ffffff", "b0a0c0", tex=1, hiw=0.1, line=0.6)


def euro(c):
    g1, g2, dk = "9ed8a0", "4c9c6c", "123c34"
    c.drawRect(skia.Rect.MakeWH(EW, EH), pt(sh=lin(0, 0, EW, EH, ["d6efc4", "a8dcaa", "cfeccc"])))
    for i in range(46):  # сетка-гильош
        P = [(x, EH / 2 + (i - 23) * 0.16 + 0.7 * sin(x * 0.8 + i * 0.27)) for x in np.linspace(0, EW, 40)]
        c.drawPath(kit.curve(P), pt(g2, 0.30, 0.03))
    c.drawRect(skia.Rect.MakeXYWH(0.35, 0.35, EW - 0.7, EH - 0.7), pt(dk, 0.75, 0.10))
    x, y = 9.4, 7.0  # арка
    for i, k in enumerate((1.0, 0.82, 0.66, 0.50)):
        P = skia.Path()
        w, h = 2.7 * k, 5.4 * k
        P.moveTo(x - w, y), P.lineTo(x - w, y - h * 0.5)
        P.arcTo(skia.Rect.MakeXYWH(x - w, y - h, 2 * w, h), 180, 180, False)
        P.lineTo(x + w, y), P.close()
        c.drawPath(P, pt((g2, "c8ecc4", "2c7454", "e6f8dc")[i]))
    for s in (-1, 1):
        for i in range(3):
            c.drawRect(skia.Rect.MakeXYWH(x + s * (1.95 + 0.26 * i) - 0.07, 3.6, 0.14, 3.4), pt(dk, 0.5))
    for i in range(12):  # звёзды кругом
        a = 2 * pi * i / 12
        P = [(4.9 + 1.55 * cos(a) + (0.24 if j % 2 == 0 else 0.10) * cos(b), 5.2 + 1.55 * sin(a) + (0.24 if j % 2 == 0 else 0.10) * sin(b)) for j, b in enumerate(np.arange(10) * pi / 5 - pi / 2)]
        c.drawPath(poly(P), pt("f8f0a0"))
    lab(c, "100", 3.2, 1.75, 1.75, BLACK(), pt(dk))
    lab(c, "ЕВРО", 4.9, 5.2, 0.70, BLACK(), pt(dk))
    lab(c, "100", 13.6, 6.6, 1.35, BLACK(), pt(dk))
    c.drawRect(skia.Rect.MakeXYWH(14.3, 0.5, 0.9, 4.9), pt(sh=lin(14.3, 0, 15.2, 5, ["f4f8ff", "8cb0c8", "f8f4d8", "7ca4c0"])))


def eurob(c):
    c.drawRect(skia.Rect.MakeWH(EW, 1.2), pt("cfe0c0"))
    q = rnd(4)
    for i in range(15):
        y = 0.05 + i * 0.08
        c.drawLine(q.uniform(0, 1), y, EW - q.uniform(0, 1), y, pt("5c8c78" if i % 3 else "2c5c54", 0.75, 0.024))


def estrap(c):
    c.drawRect(skia.Rect.MakeWH(4, EH), pt("fff6e6"))
    for x in (0.25, 3.45):
        c.drawRect(skia.Rect.MakeXYWH(x, 0, 0.30, EH), pt("e0a02c"))
    c.save()
    c.translate(2, EH / 2)
    c.rotate(-90)
    lab(c, "10 000 €", 0, 0, 1.25, BLACK(), pt("6a3a1e"))
    c.restore()


def money(tx):
    tx.add("euro", EW, EH, euro, 62)
    tx.add("eurob", EW, 1.2, eurob, 62)
    tx.add("estrap", 4, EH, estrap, 50)


def note(tx, v=0):
    """Одна купюра, выгнутая; обе стороны."""
    if ("n", v) not in _V:
        g = Geo()
        x, y, k, w, h = tx.r["euro"]
        a, b = EW * CM / 2, EH * CM / 2
        X, Y = np.meshgrid(np.linspace(-a, a, 23), np.linspace(-b, b, 5), indexing="ij")
        c = (0.50, -0.34, 0.75)[v % 3]
        Z = c * (X / a) ** 2 + 0.16 * np.sin(X / a * 3.4 + v) + 0.12 * (Y / b) * (X / a)
        P = np.stack([X * 0.97, Y, Z], -1)
        N = np.cross(np.gradient(P, axis=0), np.gradient(P, axis=1))
        N /= np.linalg.norm(N, axis=-1, keepdims=True)
        for s in (1, -1):
            u = (X + a) / (2 * a)
            grid(g, P + N * 0.006 * s, N * s, EUM, np.stack([x + (u if s > 0 else 1 - u) * w * k, y + (b - Y) / (2 * b) * h * k], -1))
        _V["n", v] = g.done()
    return _V["n", v]


def wad(tx, h, seed=0, strap=False):
    """Стопка купюр высотой h: торцы из слоёв, край чуть неровный."""
    k_ = ("w", round(h, 2), seed, strap)
    if k_ not in _V:
        g = Geo()
        q = rnd(seed + 11)
        a, b = EW * CM / 2, EH * CM / 2
        x, y, k, w, hh = tx.r["eurob"]
        n = max(1, int(round(h / 0.36)))
        d = h / n
        for i in range(n):  # слоями: каждый сдвинут на волосок
            dx, dy, r = q.uniform(-0.05, 0.05), q.uniform(-0.05, 0.05), q.uniform(-0.8, 0.8)
            M = T_(dx, dy, i * d) @ R_("z", r)
            for (p0, ux, l) in (((-a, -b, 0), (1, 0, 0), 2 * a), ((a, -b, 0), (0, 1, 0), 2 * b), ((a, b, 0), (-1, 0, 0), 2 * a), ((-a, b, 0), (0, -1, 0), 2 * b)):
                quad(g, p0, ux, (0, 0, 1), l, d, EUS, [(x, y + hh * k), (x + w * k * l / (2 * a), y + hh * k), (x + w * k * l / (2 * a), y), (x, y)], M)
        x, y, k, w, hh = tx.r["euro"]
        g.face([(-a, -b, h), (a, -b, h), (a, b, h), (-a, b, h)], EUM, tx.full("euro"), M @ T_(0, 0, -(n - 1) * d))
        if strap:
            s, e = 2 * CM, 0.03
            x, y, k, w, hh = tx.r["estrap"]
            U = [(x, y + hh * k), (x + w * k, y + hh * k), (x + w * k, y), (x, y)]
            g.face([(-s, -b - e, h + e), (s, -b - e, h + e), (s, b + e, h + e), (-s, b + e, h + e)], STRP, U)
            for t_ in (-1, 1):
                f = [(-s, t_ * (b + e), 0), (s, t_ * (b + e), 0), (s, t_ * (b + e), h + e), (-s, t_ * (b + e), h + e)]
                U2 = [(x, y + 0.8 * k), (x + w * k, y + 0.8 * k), (x + w * k, y + 0.1 * k), (x, y + 0.1 * k)]
                g.face(f if t_ < 0 else f[::-1], STRP, U2 if t_ < 0 else U2[::-1])
        _V[k_] = g.done()
    return _V[k_]


# ------------------------------------------------------------ счётная машинка
CASE = mat2("dbe0ee", "a3abc8", "414c7c", "0c122c", "ffffff", "8090cc", hiw=0.8, line=0.9)
CASES = mat2("dbe0ee", "a3abc8", "414c7c", "0c122c", "ffffff", "8090cc", hard=0, hiw=0.9, line=0.9)
CASD = mat2("3c4670", "232b50", "0d1228", "04060f", "98aae0", "34447c", hiw=0.7, line=0.7)
CHRM = mat2("e6ecff", "a0aed8", "3c4880", "121838", "ffffff", "8a9edc", hard=0, hiw=1.0, line=0.7, ref=0.15)
BLKG = mat2("16204a", "0e1532", "060a18", "03040a", "6a80c8", "1c2a58", hiw=0.5, line=0.6)
RBR = mat2("3a4266", "20263e", "0b0e1c", "04050b", "7c88b8", "2e3860", hard=0, hiw=0.4, line=0.6)
RBRY = mat2("ffb84a", "d08024", "643420", "26120f", "ffe49a", "b87840", hard=0, hiw=0.7, line=0.6)
SGN, SGF = lum("6cffb4", 0.95), mat2("12302c", "0e2624", "081614", "040a0a", "1c4840", "0e2a26", line=0, hiw=0)
SGH = lum("d8ffe8", 1.0)
LBL = lum("ffffff", tex=1, cut=1)
LEDG7, LEDY7 = lum("6cffb4", 0.9), lum("ffd060", 0.9)
BTN = [mat2(a, b, c, "0a0c1c", "ffffff", b, hard=0, hiw=0.9, line=0.6) for a, b, c in (("5ce0a0", "2ea870", "124838"), ("ffd060", "d89630", "6c4024"), ("a8b8e8", "6c7cb4", "2a3464"))]
MW = 8.6  # ширина корпуса


def panel(c):
    """Надписи на передней панели: 26 на 3 см."""
    f = kit.SANS(True)
    lab(c, "МЕГАПОЛИС", 7.0, 1.5, 1.15, BLACK(), pt("cfdcff"), gap=0.05)
    for i, s in enumerate(("СБРОС", "СУММА", "ПУСК")):
        lab(c, s, 17.6 + i * 3.4, 2.45, 0.62, f, pt("a8bcf0"))


def plateart7(c):
    c.drawPath(rr(0.05, 0.05, 9.9, 1.9, 0.25), pt("dfe6fa"))
    lab(c, "СЧЁТЧИК БАНКНОТ", 5, 1.02, 0.80 * min(1, 8.8 / lwid("СЧЁТЧИК БАНКНОТ", 0.80, BLACK())), BLACK(), pt("1a2450"))


def counter(tx):
    if "ctr" in _V:
        return _V["ctr"]
    g = Geo()
    w = MW / 2
    g.box((0, 0.5, 0.55), (MW + 0.5, 7.4, 1.1), CASE, ch=0.22)
    for sx in (-1, 1):
        for sy in (-2.6, 3.4):
            g.lathe([(0.45, 0), (0.45, 0.2), (0.35, 0.25)], RBR, T_(sx * (w - 0.5), sy, -0.22), 20)
    g.box((0, 2.6, 4.6), (MW, 3.2, 7.4), CASE, ch=0.30)
    for s in (-1, 1):  # щёки
        P = [(-2.3, 1.0), (1.4, 1.0), (1.4, 8.0), (0.3, 8.0), (-1.75, 5.2), (-2.3, 3.0)]
        V = [(s * (w - 0.24) + dx, y, z) for dx in (-0.24, 0.24) for y, z in P]
        n = len(P)
        for a, b in ((0, 1), (1, -1)):
            f = [V[a * n + i] for i in range(n)]
            g.face(f if b < 0 else f[::-1], CASE)
        for i in range(n):
            j = (i + 1) % n
            f = [V[i], V[j], V[n + j], V[n + i]]
            g.face(f, CASES)
            g.face(f[::-1], CASES)
        for i in range(5):  # решётка на боку
            g.box((s * (w + 0.02), 2.6, 2.3 + 0.42 * i), (0.06, 1.9, 0.18), BLKG)
        for y, z in ((-1.9, 1.5), (-1.9, 2.9), (0.6, 7.5)):
            g.lathe([(0.13, 0), (0.13, 0.05), (0.09, 0.08), (0, 0.08)], CHRM, T_(s * w, y, z) @ R_("y", 90 * s), 14)
    # низ спереди: накладка с рёбрами, шильдик, огоньки
    g.box((0, -3.22, 0.55), (MW - 0.6, 0.10, 0.62), CASD, ch=0.03)
    for i in range(22):
        g.box((-3.4 + 0.20 * i, -3.29, 0.55), (0.08, 0.06, 0.40), RBR)
    quad(g, (1.35, -3.285, 0.31), (1, 0, 0), (0, 0, 1), 2.35, 0.47, LBL, tx.full("mcp"))
    for i, m_ in enumerate((LEDG7, LEDG7, LEDY7)):
        g.lathe([(0.065, 0), (0.05, 0.05), (0, 0.06)], m_, T_(1.12 - 0.22 * i, -3.27, 0.55) @ R_("x", 90), 12)
    for s in (-1, 1):  # винты и вырез на щеке спереди
        for z in (1.7, 4.4):
            g.lathe([(0.12, 0), (0.12, 0.05), (0.08, 0.08), (0, 0.08)], CHRM, T_(s * (w - 0.24), -2.30 if z < 3 else -1.90, z) @ R_("x", 90 if z < 3 else 72), 14)
    for i in range(6):  # насечка на упоре сверху
        g.box((0, 3.60, 8.9 + 0.42 * i), (4.6, 0.06, 0.10), CASE)
    # лоток
    g.box((0, 0.2, 1.22), (MW - 1.0, 4.4, 0.10), CASD, ch=0.02)
    for x in (-1.5, 1.5):
        g.box((x, -1.0, 1.30), (0.5, 2.2, 0.06), CHRM, ch=0.02)
    g.box((0, 1.05, 3.3), (MW - 1.0, 0.2, 4.2), BLKG)
    # панель с табло, наклонена назад
    B = T_(0, -1.55, 5.10) @ R_("x", -14)
    g.box((0, 0.30, 1.45), (MW - 0.5, 0.6, 3.1), CASD, B, ch=0.12)
    g.box((0, 0.02, 1.95), (MW - 1.0, 0.12, 1.86), CHRM, B, ch=0.05)
    g.face([(-w + 0.62, -0.05, 1.11), (w - 0.62, -0.05, 1.11), (w - 0.62, -0.05, 2.79), (-w + 0.62, -0.05, 2.79)], BLKG, None, B)
    quad(g, (-w + 0.42, -0.012, 0.08), (1, 0, 0), (0, 0, 1), MW - 0.84, (MW - 0.84) * 3 / 26, LBL, tx.full("mc"), B)
    for i in range(3):
        x = -w + 0.42 + (17.6 + 3.4 * i) / 26 * (MW - 0.84)
        g.lathe([(0.24, 0), (0.24, 0.12), (0.19, 0.17), (0, 0.18)], BTN[2 - i], B @ T_(x, 0, 0.66) @ R_("x", 90), 22)
    # верхний лоток: рамка, валики, упоры
    g.box((0, 2.5, 8.35), (MW - 0.2, 2.9, 0.36), CASD, ch=0.10)
    for s in (-1, 1):
        g.box((s * 3.25, 2.2, 9.6), (0.32, 2.2, 2.4), CASES, ch=0.10)
        g.box((s * 3.02, 2.2, 9.5), (0.10, 1.9, 2.0), CHRM, ch=0.02)
    g.box((0, 3.75, 10.0), (5.2, 0.24, 3.2), CASD, ch=0.08)
    g.lathe([(0.10, -3.1), (0.10, 3.1)], CHRM, T_(0, 0.92, 8.55) @ R_("y", 90), 16)
    for x in (-1.7, 0, 1.7):
        g.lathe([(0.10, -0.35), (0.30, -0.35), (0.34, -0.30), (0.34, 0.30), (0.30, 0.35), (0.10, 0.35)], RBRY, T_(x, 0.92, 8.55) @ R_("y", 90), 24)
    d = dict(body=g.done(), B=B)
    g = Geo()  # колесо с лопатками: ось вдоль x
    g.lathe([(0, -0.16), (0.30, -0.16), (0.34, -0.12), (0.34, 0.12), (0.30, 0.16), (0, 0.16)], CHRM, R_("y", 90), 28)
    for i in range(16):
        a = 2 * pi * i / 16
        P = [(0.0, (0.30 + 0.92 * f) * cos(a + 0.95 * f), (0.30 + 0.92 * f) * sin(a + 0.95 * f)) for f in np.linspace(0, 1, 6)]
        for (x0, y0, z0), (x1, y1, z1) in zip(P, P[1:]):
            f = [(-0.13, y0, z0), (0.13, y0, z0), (0.13, y1, z1), (-0.13, y1, z1)]
            g.face(f, RBRY), g.face(f[::-1], RBRY)
    d["fan"] = g.done()
    d["on"], d["hot"] = stol.digit(SGN, SGF), stol.digit(SGH, SGF)
    for k, m in (("e", SGN), ("eh", SGH)):
        g = Geo()
        text3("€", BLACK(), 1.06, 0.02, m, None, 0, None, g)
        d[k] = g.done()
    _V["ctr"] = d
    return d


def readout(X, d, M, v, hot=False):
    """Табло машинки: шесть цифр и знак евро; ведущие нули погашены."""
    s = f"{int(v):6d}"
    B = M @ d["B"]
    for i, ch in enumerate(s):
        x = -3.08 + 0.92 * i + (0.24 if i > 2 else 0)
        X.add(d["hot" if hot else "on"][ch if ch != " " else "8"], B @ T_(x, -0.06, 1.95) @ S_(0.55), {SGN: SGF, SGH: SGF} if ch == " " else None)
    X.add(d["eh" if hot else "e"], B @ T_(2.98, -0.10, 1.45))


# ------------------------------------------------------------ коробка «на пенсию», метры
CARD7 = mat2("d8a878", "a87850", "5a3848", "24141f", "ffe2b4", "9a7068", tex=1, hiw=0.3, line=0.9)
CARDI = mat2("a87850", "7c5440", "3c2436", "1c0f1a", "e0b48c", "6e4c50", hiw=0.1, line=0.8)
TAPE = mat2("e8d8a8", "c8b080", "786474", "2c2030", "fffbe0", "b09c90", hiw=0.4, line=0.3)
LEAF = mat2("5cc888", "2c8c64", "124042", "06181c", "c8ffd8", "2c8078", hard=0, hiw=0.7, line=0.6)
TRNK = mat2("a87850", "744c3c", "38222c", "180c14", "e8bc90", "6c4a50", hard=0, line=0.6)
POT = mat2("f0f0f8", "b0b8d8", "4c5688", "141a38", "ffffff", "98a4d8", hard=0, hiw=0.9, line=0.7)
SOIL7 = mat2("5a3c34", "3c2828", "1c1220", "0a060c", "886454", "40303c", hard=0, line=0.4)
STRW = mat2("f0cc80", "c89850", "6c4a40", "2c1a20", "fff0c0", "b08c60", hard=0, hiw=0.3, line=0.7)
STRB = mat2("3c62c0", "26428c", "10205a", "060c28", "a8c4ff", "3858a8", hard=0, line=0.5)
RODM = mat2("4a5684", "2c3560", "10162e", "05070f", "a8b8ec", "3c4a80", hard=0, hiw=1.0, line=0.6)
CORK = mat2("d09c68", "a06c48", "543440", "20121c", "ffd8a8", "8c6860", hard=0, line=0.5)
FLTR = mat2("ff8a3c", "d85a20", "6c2820", "24100e", "ffd8a8", "b86038", hard=0, hiw=0.9, line=0.6)
PICT = lum("ffffff", tex=1)
CLKF = mat2("ffffff", "d8dcec", "707aa8", "1a2044", "ffffff", "a8b0d8", tex=1, hiw=0.2, line=0.5)


def boxart(c):
    """Бок коробки, 56 на 28 см."""
    c.drawRect(skia.Rect.MakeWH(56, 28), pt(sh=lin(0, 0, 0, 28, ["e8c094", "d0a070"])))
    q = rnd(3)
    for i in range(70):
        y = 28 * i / 70
        c.drawLine(0, y, 56, y, pt("a87848", q.uniform(0.05, 0.20), 0.14))
    c.save()
    c.translate(28, 14.5)
    c.rotate(-2.5)
    s_ = "НА ПЕНСИЮ"
    f = BLACK()
    k = min(9.0, 9.0 * 47 / lwid(s_, 9.0, f))
    lab(c, s_, 0, -0.5, k, f, pt("2a1c3c"))
    c.drawPath(kit.curve([(-22, 6.4), (-6, 5.4), (8, 6.6), (22, 5.2)]), pt("2a1c3c", 1, 0.9))
    c.restore()


def seaart(c):
    """Снимок в рамке: море и удочка, 20 на 15."""
    c.drawRect(skia.Rect.MakeWH(20, 15), pt(sh=lin(0, 0, 0, 9, ["ff9a6a", "ffd890"])))
    c.drawCircle(14, 7.0, 2.4, pt("fff4c8"))
    c.drawRect(skia.Rect.MakeXYWH(0, 8.6, 20, 6.4), pt(sh=lin(0, 8.6, 0, 15, ["3c9cc8", "1c5890"])))
    for i in range(7):
        c.drawLine(12.2 + 0.2 * i, 9.2 + 0.7 * i, 15.8 - 0.2 * i, 9.2 + 0.7 * i, pt("fff0c0", 0.8, 0.22))
    P = skia.Path()
    P.moveTo(0, 15), P.lineTo(0, 11.4), P.cubicTo(3, 10.6, 6, 11.6, 9, 15), P.close()
    c.drawPath(P, pt("e8c078"))
    c.drawPath(kit.curve([(2.8, 12), (3.2, 8), (4.2, 4.6)]), pt("4a2c30", 1, 0.55))
    for a in (-160, -125, -80, -35, -5, 25):
        x, y = 4.2 + 3.4 * cos(rad_(a)), 4.6 + 3.0 * sin(rad_(a))
        c.drawPath(kit.curve([(4.2, 4.6), ((4.2 + x) / 2, (4.6 + y) / 2 - 0.9), (x, y + 0.8)]), pt("1c6850", 1, 0.7))


def dialart(c):
    """Циферблат, 10 на 10: без пяти двенадцать."""
    c.drawRect(skia.Rect.MakeWH(10, 10), pt("fbf6ea"))
    for i in range(12):
        a = pi * i / 6
        r = 3.5 if i % 3 else 3.2
        c.drawLine(5 + r * sin(a), 5 - r * cos(a), 5 + 4.2 * sin(a), 5 - 4.2 * cos(a), pt("1a2044", 1, 0.32 if i % 3 else 0.55))
    c.drawLine(5, 5, 5 + 2.2 * sin(-0.10), 5 - 2.2 * cos(-0.10), pt("1a2044", 1, 0.55))
    c.drawLine(5, 5, 5 + 3.4 * sin(-0.52), 5 - 3.4 * cos(-0.52), pt("1a2044", 1, 0.36))
    c.drawCircle(5, 5, 0.42, pt("1a2044"))


def boxdraw(tx):
    tx.add("box7", 56, 28, boxart, 18)
    tx.add("sea7", 20, 15, seaart, 26)
    tx.add("dial7", 10, 10, dialart, 32)


def leaf(g, M, l, w, bend):
    """Лист фикуса: сложен по жилке, кончик вниз."""
    u, v = np.meshgrid(np.linspace(0, 1, 9), np.linspace(-1, 1, 5), indexing="ij")
    W_ = w * np.sin(pi * np.clip(u, 0, 1) ** 0.8) ** 0.9
    P = np.stack([W_ * v, l * u * np.cos(bend * u), -l * u * np.sin(bend * u) + 0.25 * W_ * np.abs(v)], -1)
    N = np.cross(np.gradient(P, axis=1), np.gradient(P, axis=0))
    N /= np.maximum(np.linalg.norm(N, axis=-1, keepdims=True), 1e-9)
    N = np.where((N[..., 2] < 0)[..., None], -N, N)
    grid(g, P, N, LEAF, None, M)
    grid(g, P[:, ::-1] - N[:, ::-1] * 0.0006, -N[:, ::-1], LEAF, None, M)


def pension(tx):
    """Коробка с вещами шефа: фикус, удочка, часы, снимок, шляпа. Дно в нуле, надпись в +y. Метры."""
    if "pens" in _V:
        return _V["pens"]
    W_, D_, H_ = 0.60, 0.38, 0.29
    g = Geo()
    a, b, e = W_ / 2, D_ / 2, 0.008
    uv = tx.full("box7")
    for (o, x, l, nm) in (((a, b, 0), (-1, 0, 0), W_, 1), ((-a, -b, 0), (1, 0, 0), W_, 1), ((a, -b, 0), (0, 1, 0), D_, 0), ((-a, b, 0), (0, -1, 0), D_, 0)):
        x_, y_, k, w, h = tx.r["box7"]
        U = uv if nm else [(x_, y_ + h * k), (x_ + 5 * k, y_ + h * k), (x_ + 5 * k, y_), (x_, y_)]
        quad(g, o, x, (0, 0, 1), l, H_, CARD7, U)
        o2 = np.array(o) + np.array(x) * l + np.array([-np.sign(o[0]) * 0, 0, 0])
        n = np.cross(x, (0, 0, 1))
        quad(g, tuple(o2 - n * e), tuple(-np.array(x)), (0, 0, 1), l, H_, CARDI)
    g.face([(-a, -b, H_ * 0.62), (a, -b, H_ * 0.62), (a, b, H_ * 0.62), (-a, b, H_ * 0.62)], CARDI)
    for (p, q_, d, an) in (((-a, b), (a, b), (0, 1), 4), ((a, -b), (-a, -b), (0, -1), 30), ((a, b), (a, -b), (1, 0), 35), ((-a, -b), (-a, b), (-1, 0), 40)):  # клапаны
        l = 0.15
        t0, t1 = l * cos(rad_(an)), l * sin(rad_(an))
        f = [(p[0], p[1], H_), (p[0] * 0.96 + d[0] * t0, p[1] * 0.96 + d[1] * t0, H_ - t1 * (0.9 if an > 35 else 0.4)), (q_[0] * 0.96 + d[0] * t0, q_[1] * 0.96 + d[1] * t0, H_ - t1 * (0.9 if an > 35 else 0.4)), (q_[0], q_[1], H_)]
        g.face(f, CARDI), g.face(f[::-1], CARDI)
    g.box((0, b + 0.002, H_ - 0.045), (0.055, 0.003, 0.09), TAPE)
    for s in (-1, 1):
        g.box((s * (a + 0.001), 0, H_ * 0.70), (0.004, 0.10, 0.030), CARDI, ch=0.001)
    # фикус
    P = T_(-0.16, -0.03, 0.17)
    g.lathe([(0, 0), (0.070, 0), (0.092, 0.17), (0.100, 0.17), (0.100, 0.195), (0.088, 0.195), (0.084, 0.180), (0, 0.180)], POT, P, 32)
    g.lathe([(0.085, 0.176), (0, 0.186)], SOIL7, P, 20)
    q = rnd(9)
    T = [(0, 0, 0.17), (0.012, 0.01, 0.30), (-0.008, 0.0, 0.44), (0.015, 0.0, 0.60)]
    g.tube(T, 0.0085, TRNK, 8, P)
    for i in range(22):
        z = 0.27 + 0.34 * i / 21
        an = i * 137.5
        M = P @ T_(float(np.interp(z, [p[2] for p in T], [p[0] for p in T])), 0, z) @ R_("z", an) @ R_("x", q.uniform(12, 48))
        g.tube([(0, 0, 0), (0, 0.03, 0.006)], 0.003, TRNK, 5, M)
        leaf(g, M @ T_(0, 0.03, 0.006), q.uniform(0.13, 0.19) * (1.12 - 0.5 * i / 22), q.uniform(0.032, 0.045) * (1.1 - 0.35 * i / 22), q.uniform(0.5, 1.2))
    # удочка: рукоять в коробке, кончик вверх и вбок, катушка, леска с поплавком
    B0, B1 = np.array([0.13, -0.10, 0.12]), np.array([0.36, -0.20, 1.02])
    d = unit(B1 - B0)
    at_ = lambda s: tuple(B0 + d * s)
    g.tube([at_(0.0), at_(0.30)], 0.013, CORK, 12)
    g.tube([at_(0.29), at_(0.33)], 0.014, CHRM, 12)
    g.tube([at_(0.32), at_(0.62), at_(0.93)], 0.0050, RODM, 8)
    for s in (0.45, 0.62, 0.78, 0.92):
        p = B0 + d * s + np.array([0, 0.012, 0])
        g.lathe([(0.009, -0.0016), (0.012, 0), (0.009, 0.0016), (0.009, -0.0016)], CHRM, T_(*p) @ R_("x", 20), 14)
    R = T_(*(B0 + d * 0.24 + np.array([0, 0.045, 0.0]))) @ R_("y", 76)
    g.lathe([(0, -0.028), (0.040, -0.028), (0.040, -0.020), (0.026, -0.016), (0.026, 0.016), (0.040, 0.020), (0.040, 0.028), (0, 0.028)], CHRM, R, 28)
    g.tube([(0, 0, 0.028), (0, 0, 0.045), (0.030, 0, 0.048)], 0.004, CHRM, 6, R), g.lathe([(0.008, 0), (0.009, 0.02), (0, 0.022)], RODM, R @ T_(0.030, 0, 0.046), 12)
    tip = B0 + d * 0.92 + np.array([0, 0.012, 0])
    fl = np.array([0.335, 0.03, 0.44])
    g.tube([tuple(tip), tuple((tip + fl) / 2 + [0.02, 0.02, -0.06]), tuple(fl + [0, 0, 0.05])], 0.0013, CHRM, 4)
    g.lathe([(0, -0.030), (0.016, -0.018), (0.021, 0.0)], POT, T_(*fl), 18), g.lathe([(0.021, 0.0), (0.016, 0.022), (0.005, 0.034), (0.004, 0.055), (0, 0.056)], FLTR, T_(*fl), 18)
    # часы и снимок у переднего края
    C = T_(0.03, 0.08, 0.36) @ R_("z", 188) @ R_("y", -7) @ R_("x", -10)
    g.lathe([(0.070, 0.022), (0.082, 0.018), (0.086, 0.0), (0.082, -0.016), (0.072, -0.020)], PRL, C @ R_("x", 90), 44)
    n = 40
    x_, y_, k, w, h = tx.r["dial7"]
    an = np.arange(n) / n * 2 * pi
    g.face([(0.072 * cos(b_), -0.012, 0.072 * sin(b_)) for b_ in an], CLKF, [(x_ + (5 + 4.8 * cos(b_)) * k, y_ + (5 - 4.8 * sin(b_)) * k) for b_ in an], C)
    for s in (-1, 1):  # звонки
        g.lathe([(0.030, 0), (0.028, 0.012), (0.016, 0.024), (0, 0.028)], PRL, C @ R_("y", s * 32) @ T_(0, 0, 0.088), 20)
    F_ = T_(0.185, 0.095, 0.345) @ R_("z", 170) @ R_("y", 9) @ R_("x", -12)
    g.box((0, 0.006, 0), (0.190, 0.014, 0.150), TRNK, F_, ch=0.004)
    quad(g, (-0.082, -0.0025, -0.0615), (1, 0, 0), (0, 0, 1), 0.164, 0.123, PICT, tx.full("sea7"), F_)
    d_ = dict(box=g.done())
    g = Geo()  # соломенная шляпа, поля в нуле
    a_, v = np.meshgrid(np.linspace(0, 2 * pi, 57), np.linspace(0, 1, 6), indexing="ij")
    R_v = 0.095 + 0.115 * v
    Z = 0.018 * v * np.cos(2 * a_) + 0.010 * v ** 2
    P_ = np.stack([R_v * np.cos(a_), R_v * np.sin(a_), Z], -1)
    N = np.cross(np.gradient(P_, axis=1), np.gradient(P_, axis=0))
    N /= np.linalg.norm(N, axis=-1, keepdims=True)
    N = np.where((N[..., 2] < 0)[..., None], -N, N)
    grid(g, P_, N, STRW), grid(g, P_[:, ::-1] - N[:, ::-1] * 0.003, -N[:, ::-1], STRW)
    g.lathe([(0.098, 0.0), (0.096, 0.045), (0.092, 0.080), (0.080, 0.102), (0.050, 0.108), (0, 0.100)], STRW, None, 40)
    g.lathe([(0.1005, 0.004), (0.0995, 0.036), (0.0970, 0.036)], STRB, None, 40)
    d_["hat"] = g.done()
    _V["pens"] = d_
    return d_

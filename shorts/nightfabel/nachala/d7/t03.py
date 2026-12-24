"""Три секунды против нескольких недель, папка в паутине и стена, где все ставят «ОДОБРЕНО» не глядя."""
from osnova import *
import lib, stol, veschi, n1
import gorod7
import figura as F
import r03, t02

T4 = t02.OUT
SLAM = T4 + 0.34  # табло упало на стол
TIC = [(T4 - 1, "03"), (at("три секунды") + 0.04, "02"), (at("три секунды") + 0.33, "01"), (at("три секунды") + 0.62, "00")]
ON = at("А в банке") - 0.04
WEEK = [(a, f"0{i + 1}") for i, a in enumerate(np.linspace(at("несколько") - 0.26, at("недель") - 0.02, 4))]
T5 = at("и целый") - 0.05
FALL = ON + 0.44  # папка упала на стол
OUT = CUT_END
CM5 = T_(0.15, 6.2, 3.62) @ R_("z", -3) @ S_(1.28)
FM5 = T_(0.0, -3.0, 0) @ R_("z", -4)
_D = {}


def sun(t):
    """Дни за окном: сколько света, сколько заката, угол солнца. Четыре дня — четыре недели."""
    a0, a1 = WEEK[0][0] - 0.20, WEEK[-1][0] + 0.24
    if not a0 < t < a1:
        return 0.0, 0.0, 0.0
    f = (t - a0) / (a1 - a0) * 4 % 1.0
    return 0.62 * sin(f * pi) ** 0.6, 0.7 * max(0.0, 1 - min(f, 1 - f) / 0.22), f * pi


DELO = [mat2(a, b, "1c1838", "0a0818", h, "5c5c8c", hiw=0.4, line=0.8) for a, b, h in (("b83c44", "842840", "ffb0a0"), ("4c74b8", "34508c", "bcd4ff"), ("3c8474", "285c5c", "a8ecd4"), ("c89048", "986040", "ffe4a8"), ("6c5ca0", "4a3e7c", "ccc0ff"))]
LISTY = mat2("ece6dc", "c8c2cc", "6c6898", "242448", "ffffff", "9a94b8", hiw=0.2, line=0.4)
PILE = [((-5.75, 1.2), 5.0, 21), ((5.95, 1.6), 5.0, 22), ((-5.15, -4.6), 3.0, 23)]  # стопки по краям стола: где, сколько дел, зерно


def piles(X, t):
    """Дела копятся: с каждой неделей на стопки по краям падает ещё по папке."""
    drop = [a for a, _ in WEEK[1:]]
    a0, a1 = ON + 0.10, T5 - 0.15
    for j, ((x, y), n, seed) in enumerate(PILE):
        q = rnd(seed)
        z = 0.0
        for i in range(int(n)):
            w, h, d, a = q.uniform(3.1, 3.5), q.uniform(4.0, 4.4), q.uniform(0.42, 0.70), q.uniform(-13, 13)
            m = DELO[int(q.integers(0, 5))]
            dx, dy = q.uniform(-0.18, 0.18, 2)
            t0 = mix(a0, a1, (i + 0.33 * j) / n)
            k = in_(t, t0 - 0.24, t0, 1.7)
            if k > 0:
                g = Geo()
                M = T_(x + dx, y + dy, z + 9.0 * (1 - k) + 0.16 * abs(sin(max(0.0, t - t0) * 14)) * exp(-max(0.0, t - t0) * 10)) @ R_("z", a) @ R_("x", -14 * (1 - k))
                g.box((0, 0, 0.05), (w, h, 0.09), m, M, ch=0.03)
                g.box((0.05, 0, d / 2), (w - 0.16, h - 0.14, d - 0.12), LISTY, M)
                g.box((0, 0, d - 0.04), (w, h, 0.09), m, M, ch=0.03)
                g.box((-w / 2, 0, d / 2), (0.10, h, d), m, M, ch=0.03)
                X.add(g.done())
            z += d


def s1(t):
    d, q = r03.clock_()
    X = Heap()
    u, dusk, a_ = sun(t)
    X.add(d["window"])
    if u > 0.05:
        X.add(d["disc"], T_(-15 * cos(a_), 28.5, 3.0 + 15 * sin(a_)) @ S_(2.1), None if dusk < 0.3 else {stol.SUN: stol.SUNR})
    s = next(v for a, v in reversed(TIC) if t >= a)
    wk = next((v for a, v in reversed(WEEK) if t >= a), "00")
    K_ = TIC[1:] + WEEK
    hot = any(0 <= t - a < 0.10 for a, _ in K_)
    n = t - SLAM
    if n < 0:  # падает сверху и бьёт об стол
        w = in_(t, T4 - 0.06, SLAM, 1.7)
        M = T_(0, 0, 15.0 * (1 - w)) @ CM5 @ R_("y", 13 * (1 - w)) @ R_("x", -10 * (1 - w))
    else:
        M = T_(0, 0, 0.80 * abs(sin(n * 12.0)) * exp(-n * 8.0)) @ CM5 @ R_("y", 3.4 * sin(n * 24) * exp(-n * 7.5))
    veschi.show(X, q["tablo"], M, s if t < ON else wk, "СЕКУНДЫ" if t < ON else "НЕДЕЛИ", hot, any(0 <= t - a < 0.16 for a, _ in K_ + [(SLAM, "")]))
    p = (M @ np.array([0, -1.6, 0.0, 1]))[:3]
    X.light((p[0], p[1] - 1.0, p[2] + 0.3), "ff4a34", 12.0, (1.1 if hot else 0.6) * (1 - 0.7 * u))
    if 0 <= n < 0.9:
        n1.sparks(X, (0.15, 4.6, 0.1), n, 5.4, 110, 3)
        r_ = rnd(6)
        for i in range(46):  # пыль из-под табло
            a, k, f = 2 * pi * i / 46 + r_.uniform(-0.1, 0.1), r_.uniform(0.6, 1.3), r_.uniform(0.6, 1.3)
            w = n / 0.62
            if w >= 1:
                continue
            e = 1 - (1 - w) ** 2.6
            X.ball(SMKL if i % 3 else SMK, (0.15 + (5.4 + 3.4 * e * k) * cos(a), 6.0 + (1.6 + 2.4 * e * k) * sin(a), 0.15 + 0.5 * w * f), 0.56 * f * (0.35 + e) * (1 - w) ** 0.6, (0.15 + 4 * cos(a), 6.0, -0.5))
    if t > FALL - 0.34:  # папка падает на стол перед табло
        w = in_(t, FALL - 0.34, FALL, 1.7)
        m = max(0.0, t - FALL)
        X.add(q["п_дело"], T_(0, 0, 13.0 * (1 - w) + 0.35 * abs(sin(m * 13)) * exp(-m * 9)) @ FM5 @ R_("x", -20 * (1 - w)) @ R_("z", 12 * (1 - w)))
        if 0 < m < 0.55:
            r_ = rnd(9)
            for i in range(40):
                a, k, f = 2 * pi * i / 40 + r_.uniform(-0.1, 0.1), r_.uniform(0.6, 1.3), r_.uniform(0.6, 1.3)
                v = m / 0.55
                e = 1 - (1 - v) ** 2.6
                X.ball(SMK if i % 3 else SMKL, (0.1 + (4.0 + 2.0 * e * k) * cos(a), -3.0 + (5.0 + 1.8 * e * k) * sin(a), 0.15 + 0.5 * v * f), 0.42 * f * (0.35 + e) * (1 - v) ** 0.6, (4 * cos(a), -3 + 4 * sin(a), -0.5))
    if t > FALL:
        a0, a1 = at("у тебя было") - 0.05, T5 - 0.05
        for i in range(3):
            g = r03.web(i, (t - a0 - 0.16 * i) / (a1 - a0 - 0.36))
            if g is not None:
                X.add(g)
        if t > a0:  # паук спускается на нити
            k = 1 - (1 - cl((t - a0) / (a1 - a0) * 1.15)) ** 2.0
            x, y, z = -1.2 + 0.10 * sin(t * 3.1), -2.6, mix(11.0, 3.2, k) + 0.10 * sin(t * 6)
            g = Geo()
            g.tube([(x, y, z + 0.6), (x * 0.9, y, z + 9)], 0.018, r03.WEBM, 5)
            X.add(g.done()).add(r03.spider(t), T_(x, y, z) @ R_("z", 14 * sin(t * 2.6)))
    if t > ON:
        piles(X, t)
    X.light((-5.5, 1.0, 9.0), "ffd8a0", 17.0, 0.40 * (1 - 0.6 * u), (0.42, 0.05, -0.90), 0.45)
    k = io_(t, ON - 0.18, ON + 0.42)
    j = io_(t, ON + 0.4, T5)
    push = io_(t, SLAM, ON)
    E = vlerp((4.6 - 0.7 * push, -9.0 + 1.6 * push, 3.0), (0.05, -13.3, 9.4), k) + np.array([0.6 * j, 0.7 * j, -0.5 * j])
    a = vlerp((0.25, 6.2, 3.75), (0.05, -1.6, 1.3), k) + np.array([0, 0.1 * j, 0.0])
    sh = shake(t, [(SLAM, 0.34, 4.4)] + [(a_1, 0.07, 6.0) for a_1, _ in TIC[1:]]) * (1 - k) + shake(t, [(FALL, 0.20, 5.0)] + [(a_1, 0.05, 4.0) for a_1, _ in WEEK]) * k
    L = (-0.70, -0.46, 0.55) if u <= 0.02 else unit(np.array([-0.8 * cos(a_), -0.20, 0.34 + 0.45 * sin(a_)]))
    return gorod7.nebo(stol.mood(u, 0.86, dusk, tuple(L)), u, dusk, up=11.0 * (1 - io_(t, ON - 0.25, ON + 0.35))), X, (E + sh, a + sh * 0.7, mix(50, 46, k), mix(-3.0, 0.0, k)), ((0, 1.5, 0), 17.0), None


# ------------------------------------------------------------ кредитный отдел: стена ячеек, в каждой рука с печатью
WC, HC, DC = 4.6, 5.5, 2.9  # ячейка внутри
PX, PZ = WC + 0.34, HC + 0.34
NX_, NZ_ = 7, 11
WALLN = mat2("4a60a8", "2f4286", "162252", "0a1030", "a8bcf4", "3c58a8", hiw=0.6)
WALLD = mat2("35478c", "24336e", "111a44", "080d28", "8ca4e4", "30488e", hiw=0.4)
BACK = mat2("ffffff", "c8cce8", "7a80b8", "0a1030", "ffffff", "8490cc", tex=1, hiw=0, line=0.4)
DESK = mat2("a87658", "7e5044", "40263e", "1c0e1e", "ecc09c", "7c5a64", hiw=0.6)
DOCP = mat2("ece4d6", "cfc6c4", "747099", "2a2850", "fff8ea", "8a84b0", tex=1, hiw=0, line=0.5)
GRN = lum("ffffff", tex=1, cut=1)
SHD = mat2("3c8a7a", "256458", "10302f", "061616", "b8f0dc", "3c8478", hard=0, hiw=0.9)
BULBW = lum("fff0c0", 0.7)
SLV = [None, mat2("6c7696", "4c5474", "222a48", "0c1024", "c0cce8", "56648c"), mat2("3c7288", "285468", "10283c", "081420", "9cd4e4", "3c6c8c"), mat2("7a4a68", "58304c", "281430", "120818", "d8a8c8", "6c4870"), mat2("39415f", "262c46", "0f1428", "060812", "8c9cc8", "3a4874")]
TEAL = "2fd07c"
T0 = T5
BEAT = 0.44
HITS0 = at("целый") + 0.10  # первый удар
BIG = to("кредитный отдел") - 0.30  # большой оттиск


def room(v):
    """Задняя стена ячейки: окно или стеллаж, часы, свет лампы."""
    base, lit = (("2b4590", "5a78c8"), ("2a5a86", "5aa0c0"), ("41408e", "7c78cc"), ("24507a", "4c8cb4"))[v]

    def f(c):
        q = rnd(40 + v)
        c.drawRect(skia.Rect.MakeWH(WC, HC), pt(sh=lin(0, 0, 0, HC, [lit, base, base])))
        c.drawPath(ell(WC / 2, 1.0, 1.9, 1.7), pt("ffdf9c", 0.80, blur=0.7))
        if v % 2 == 0:  # стеллаж с папками
            for j in range(2):
                y = 1.75 + j * 1.15
                x = 0.35
                while x < WC - 0.45:
                    w, h = q.uniform(0.13, 0.24), q.uniform(0.68, 0.92)
                    if q.random() < 0.88:
                        col = ("5b78c4", "8a9cd8", "3c5aa8", "7a6cb8", "4c8aa8", "b8c4e8")[int(q.integers(0, 6))]
                        c.drawRect(skia.Rect.MakeXYWH(x, y - h, w, h), pt(col))
                        c.drawRect(skia.Rect.MakeXYWH(x + w * 0.62, y - h, w * 0.38, h), pt("141c4c", 0.35))
                        c.drawRect(skia.Rect.MakeXYWH(x + w * 0.2, y - h * 0.72, w * 0.6, h * 0.22), pt("f0f2ff", 0.85))
                    x += w + 0.02
                c.drawRect(skia.Rect.MakeXYWH(0.2, y, WC - 0.4, 0.11), pt("8ea2dc"))
                c.drawRect(skia.Rect.MakeXYWH(0.2, y + 0.11, WC - 0.4, 0.09), pt("0e1640", 0.6))
        else:  # окно с ночным городом
            x, y, w, h = 0.55, 0.75, WC - 1.1, 2.2
            c.drawRect(skia.Rect.MakeXYWH(x - 0.1, y - 0.1, w + 0.2, h + 0.2), pt("9cb0e4"))
            c.save()
            c.clipRect(skia.Rect.MakeXYWH(x, y, w, h))
            c.drawRect(skia.Rect.MakeXYWH(x, y, w, h), pt(sh=lin(0, y, 0, y + h, ["0e1a50", "2c4a9a"])))
            X_ = x - 0.1
            while X_ < x + w:
                b, hh = q.uniform(0.3, 0.6), q.uniform(0.6, 1.7)
                c.drawRect(skia.Rect.MakeXYWH(X_, y + h - hh, b, hh), pt("16245e"))
                for i in range(int(b / 0.12)):
                    for j in range(int(hh / 0.16)):
                        if q.random() < 0.45:
                            c.drawRect(skia.Rect.MakeXYWH(X_ + 0.04 + i * 0.12, y + h - hh + 0.06 + j * 0.16, 0.055, 0.08), pt("ffd68a" if q.random() < 0.7 else "a8d4ff"))
                X_ += b + 0.02
            c.restore()
            c.drawRect(skia.Rect.MakeXYWH(x + w / 2 - 0.05, y, 0.10, h), pt("9cb0e4"))
            c.drawRect(skia.Rect.MakeXYWH(x, y + h * 0.42, w, 0.08), pt("9cb0e4"))

    return f


def docp(c):
    """Лист заявки, 15 на 19."""
    ink = "2a2f58"
    c.drawRect(skia.Rect.MakeWH(15, 19), pt("f2ead8"))
    lab(c, "КРЕДИТНАЯ ЗАЯВКА", 7.5, 2.0, 1.0, kit.SERIF(True), pt(ink))
    q = rnd(3)
    for i in range(6):
        c.drawRect(skia.Rect.MakeXYWH(1.5, 3.7 + i * 0.95, q.uniform(8.5, 12), 0.30), pt(ink, 0.55))
    c.drawRect(skia.Rect.MakeXYWH(1.5, 16.6, 5.4, 0.14), pt(ink, 0.8))
    c.drawRect(skia.Rect.MakeXYWH(9.0, 16.6, 4.5, 0.14), pt(ink, 0.8))


def okart(c, w=15, h=5.0, col=TEAL):
    """Зелёный оттиск «ОДОБРЕНО»."""
    q = rnd(7)
    c.save()
    P = skia.Path()
    for _ in range(170):
        k = q.uniform(0.02, 0.07)
        P.addPath(ell(q.uniform(0.2, w - 0.2), q.uniform(0.2, h - 0.2), k * q.uniform(1, 2.6), k))
    c.clipPath(P, skia.ClipOp.kDifference, True)
    c.drawPath(rr(0.3, 0.3, w - 0.6, h - 0.6, 0.45), pt(col, 1, 0.44))
    c.drawPath(rr(0.82, 0.82, w - 1.64, h - 1.64, 0.2), pt(col, 1, 0.12))
    s = "ОДОБРЕНО"
    lab(c, s, w / 2, h / 2, 2.4 * min(1, (w - 2.6) / lwid(s, 2.4, BLACK())), BLACK(), pt(col))
    c.restore()


KH = 11.5  # во сколько раз кисть больше метра
SPOT = (0.12, -0.18)  # куда бьёт печать на листе
ZW = 90.0  # стена поднята: пол сцены её не режет
BRD = T_(0, 0.75, 1.42) @ R_("x", 40)  # наклонная доска


def wall():
    if _D:
        return _D
    D = _D
    tx = Tex(4096, 3000)
    for v in range(4):
        tx.add(f"room{v}", WC, HC, room(v), 190)
    tx.add("docp", 15, 19, docp, 44)
    tx.add("ok", 15, 5, lambda c: okart(c, col="0fae5c"), 60)
    g = Geo()  # каркас ячейки: стенки, пол, потолок
    for s in (-1, 1):
        g.box((s * PX / 2, 0, HC / 2), (0.34, DC, PZ), WALLN)
    g.box((0, 0, -0.17), (WC, DC, 0.34), WALLN)
    g.box((0, 0, HC + 0.17), (WC, DC, 0.34), WALLN)
    g.box((0, -DC / 2 + 0.05, 0.10), (WC, 0.10, 0.20), WALLD)
    # лампа
    g.tube([(0, 0.2, HC), (0, 0.2, HC - 0.62)], 0.03, stol.BRASS, 6)
    g.lathe([(0.07, 0.52), (0.13, 0.42), (0.62, 0.02), (0.64, -0.03), (0.58, -0.02), (0.10, 0.34)], SHD, T_(0, 0.2, HC - 1.12), 28)
    g.lathe([(0, 0.20), (0.15, 0.12), (0.19, 0), (0.12, -0.13), (0, -0.17)], BULBW, T_(0, 0.2, HC - 1.12), 16)
    # стол с наклонной доской
    g.box((0, 0.55, 0.42), (WC - 0.5, 1.9, 0.84), DESK, ch=0.05)
    g.box((0, 0, 0), (WC - 0.7, 2.5, 0.14), DESK, BRD, ch=0.04)
    g.box((0, -1.22, 0.12), (WC - 0.7, 0.10, 0.16), stol.BRASS, BRD)
    q = rnd(5)
    for i in range(9):  # стопка сделанных
        g.box((1.52 + q.uniform(-0.05, 0.05), -0.55, 0.90 + 0.055 * i), (0.95, 0.75, 0.045), DOCP if i % 3 else stol.SHEET, R_("z", 0))
    D["cell"] = g.done()
    for v in range(4):
        g = Geo()
        g.face([(-WC / 2, DC / 2, 0), (WC / 2, DC / 2, 0), (WC / 2, DC / 2, HC), (-WC / 2, DC / 2, HC)], BACK, tx.full(f"room{v}"))
        D["back", v] = g.done()
    g = Geo()
    g.box((0, 0, -0.01), (1.72, 2.16, 0.02), DOCP)
    g.face([(-0.86, -1.08, 0.004), (0.86, -1.08, 0.004), (0.86, 1.08, 0.004), (-0.86, 1.08, 0.004)], DOCP, tx.full("docp"))
    D["doc"] = g.done()
    g = Geo()
    w, h = 1.62, 0.54
    g.face([(-w / 2, -h / 2, 0), (w / 2, -h / 2, 0), (w / 2, h / 2, 0), (-w / 2, h / 2, 0)], GRN, tx.full("ok"))
    D["ok"] = g.done()
    # рука с печатью; дальше стенки ячейки рукав не нужен
    a, M = lib.handgeo("fist", "stamp"), lib.stamp_frame()
    V = a["V"] @ M[:3, :3].T + M[:3, 3]
    N = a["N"] @ M[:3, :3].T
    V[:, 0] = np.maximum(V[:, 0], -(WC / 2 + SPOT[0] + 0.24) / KH)  # рукав кончается внутри перегородки
    keep = np.ptp(V[a["T"]][:, :, 0], 1) + V[a["T"]][:, :, 0].min(1) > V[:, 0].min() + 1e-9
    for nm, hs in (("near", 0.0), ("far", 0.0105)):
        T, G = a["T"][keep], np.asarray(a["G"])[keep]
        if hs:
            v, T, G = veschi.coarse(V, T, G, hs)
            n = F.nrm(v, T)
        else:
            v, n = V, N
        for k, m in enumerate(SLV):
            G2 = np.array(G).copy()
            if m is not None:
                G2[G2 == lib.SUIT] = m
            D[nm, k] = dict(V=v * KH, N=n, U=np.full((len(v), 2), -1.0), T=T.astype("i4"), G=G2, O=np.ones(len(T)))
    sky = grad([(0, "0a1238"), (1, "16245c")])
    gt, gp = np.full((64, 64, 3), 18, "u1"), (-200.0, 200.0, 64 / 400.0)
    D["pl"] = Place(tx.done(), gt, gp, sky, (180.0, 90.0, 0.02), L=(-0.50, -0.66, 0.56), fog=(26, 42, 104, 40.0, 150.0, 1, 1), dark=0.62)
    D["pl"].tn = np.array([0.90, 0.92, 1.0])
    return D


def beat(t, i, j):
    """Удар печатью в ячейке: (подъём 0…1, сколько ударов было, доля до следующего)."""
    r = math.hypot(i, j * 1.15)
    q = (i * 7 + j * 13) % 5
    t0 = HITS0 + (0.085 * r + 0.018 * q if r else 0)
    u = (t - t0) / BEAT
    n = int(math.floor(u)) + 1  # сколько раз уже ударила
    f = u - math.floor(u)
    if n <= 0:
        f = max(0.0, 1 + u) if u > -1 else 0.45
    up = min(1.0, (f / 0.42) ** 0.8) if f < 0.42 else (1.0 if f < 0.74 else 1 - ((f - 0.74) / 0.26) ** 2.2)
    if n <= 0 and u <= -1:
        up = 1.0
    return max(0.0, up), max(0, n), f


def s2(t):
    D = wall()
    X = Heap()
    z = io_(t, HITS0 + 0.30, BIG + 0.06)
    half = mix(0.6, 14.2, z), mix(1.0, 25.0, z)
    for i in range(-(NX_ // 2), NX_ // 2 + 1):
        for j in range(-(NZ_ // 2), NZ_ // 2 + 1):
            if abs(i) * PX - PX / 2 > half[0] * 1.35 + 2 or abs(j) * PZ - PZ / 2 > half[1] * 1.35 + 4:
                continue
            C_ = T_(i * PX, 0, j * PZ + ZW)
            X.add(D["cell"], C_).add(D["back", (i * 3 + j) % 4], C_)
            up, n, f = beat(t, i, j)
            B = C_ @ BRD @ T_(0.10, 0.05, 0.10)
            old = n > 0 and f < 0.62
            X.add(D["doc"], B)
            if n > 0:
                X.add(D["ok"], B @ T_(SPOT[0] - 0.09, SPOT[1], 0.012) @ R_("z", 7))
            if not old and n > 0:  # следующий лист сверху
                s = io_(f, 0.42, 0.74)
                X.add(D["doc"], B @ T_(2.6 * (1 - s), 0, 0.05 + 0.3 * (1 - s)) @ R_("z", -9 * (1 - s)))
            w = 1.55 * up
            A = C_ @ BRD @ T_(SPOT[0], SPOT[1] + 0.05 + 0.10 * up, 0.125 + w) @ R_("z", 7 - 4 * up) @ R_("y", -13 * up)
            X.add(D["near" if i == 0 and j == 0 else "far", (i * 2 + j * 3) % 5], A)
    X.light((-1.2, -5.0, ZW + 6.2), "ffdca8", 13.0, 0.35 * (1 - z))
    d = mix(6.9, 33.0, z)
    E = np.array([mix(1.25, 0.0, z), -d, ZW + mix(4.0, 3.6, z)])
    a = np.array([0.05 * (1 - z), 0.0, ZW + mix(1.55, 0.6, z)])
    sh = shake(t, [(HITS0 + BEAT * k, 0.05, 6.0) for k in range(2)]) * (1 - z) + shake(t, [(BIG, 0.55, 5.0)])
    return D["pl"], X, (E + sh * 0.5, a + sh, mix(48, 44, z), mix(-2.5, 0, z)), ((0, 0, ZW + mix(2.0, 1.5, z)), mix(8.0, 34.0, z)), None


def top(c, t):
    """Большой оттиск на слове «отдел»."""
    n = t - BIG
    if n < -0.10:
        return
    k = 1.0 if n >= 0 else 1 + 1.1 * (-n / 0.10)
    al = 1.0 if n >= 0 else 1 + n / 0.14
    c.save()
    c.translate(W / 2, 700)
    c.rotate(-8)
    s = 64.0 * k * (1 + 0.05 * exp(-max(n, 0) * 14))
    c.scale(s, s)
    c.translate(-7.5, -2.5)
    c.drawPath(rr(0.12, 0.12, 14.76, 4.76, 0.6), pt("070d26", 0.72 * al))
    c.saveLayerAlpha(None, int(255 * cl(al)))
    okart(c)
    c.restore()
    c.restore()


s1.build = r03.clock_
s2.build = wall
SHOTS = [(s1, 0.0, None), (s2, T5, ("рывок", 26, 12, 0.11))]
DUR = OUT

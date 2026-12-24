"""Лупа находит подпись → маркер вычёркивает три участка → под ними бочки → шеф знал: папка в ящике, коробка в мусор → очки шефа → в лупе кресло."""
from osnova import *
import figura as F
import desk
from korova import ell3, smin, mesh
import r01, t01, t04, t07, t08
from veshi7 import CARD7, CARDI
from t05 import pillow, FW
from t06 import GOL, STL
from t07 import lab_, CHRM, BLKG, PAPM, SHLL
from wheels import grid

cm, PW, PH = r01.cm, r01.PW, r01.PH
SY, Z1 = t01.SY, t01.Z1
T0 = at("Но уволит") - 0.05
FIND = at("подпись. Помнишь,") + 0.10  # лупа встала над подписью
T2 = at("Помнишь") - 0.05
HOP = [at("какой участок"), at("участок ты"), at("ты вычеркнул")]
QUE = at("вычеркнул?") + 0.04
T3 = at("Вычёркивай") - 0.05
CUT3 = [at("Вычёркивай") + 0.06, at("все три") - 0.02, at("три: под ними") - 0.02]
T4 = at("под ними") - 0.05
QK = at("полигон") + 0.0  # грунт пошёл трещинами
ROLL = at("оружия. Шеф всё") - 0.12  # бочка вывалилась
T5 = at("Шеф всё") - 0.05
DRW = (at("Шеф всё") + 0.04, at("Шеф всё") + 0.46)
PUSH = (at("не собирался") - 0.16, at("не собирался") + 0.34)
T6 = at("«Что") - 0.05
LOOK = at("не глядя?") + 0.02
T7 = at("Неправда") - 0.05
UP = (at("глядел. На его") - 0.02, at("На его") + 0.10)  # лупа отрывается от листа
SEE = at("На его") + 0.02
DUR = at("Кресла не") - 0.05
_D = {}

SOI = [mat2(a, b, c, "160d14", d, b, hiw=0.1, line=0.7) for a, b, c, d in (("8a5c44", "604034", "2c1c28", "c89a78"), ("744c3c", "50342e", "261824", "b48868"), ("a07450", "70503c", "34222c", "dcb088"), ("6a5a68", "483e52", "22203c", "a8a0b8"))]
TURF = mat2("5c9c6c", "3c7058", "16304c", "081828", "c8f0a0", "44806c", hiw=0.1, line=0.6)
BRL = [mat2(a, b, c, "0c0810", d, e, hard=0, hiw=0.9, line=0.9) for a, b, c, d, e in (("c8783c", "8c4a2c", "381c24", "ffd0a0", "a85c40"), ("7c8c6c", "505f50", "1c2838", "d8e8b0", "5c7064"), ("a45c3c", "703a2c", "2c1420", "f0b088", "884840"))]
LIDM = mat2("ffffff", "d0c4c0", "5c5068", "0c0810", "ffffff", "9c8c98", hard=0, tex=1, hiw=0.8, line=0.9)
SGN = mat2("ffffff", "d8c8b8", "6c5470", "10081c", "ffffff", "a08c90", tex=1, hiw=0.5, line=0.9)
GOO = mat2("c8ff5c", "7ce02c", "2c7c2c", "0c2c18", "f8ffd0", "a0f040", hard=0, emit=0.35, hiw=1.0, line=0.6)
GLOWG = lum("a8ff4c", 0.9)
DARKH = mat2("141c30", "0a1020", "040610", "020208", "2c4048", "141c30", hiw=0, line=0.3)
MRK = mat2("ff4c44", "d8242e", "701028", "28040f", "ffe0d4", "ff7060", hard=0, hiw=1.0, line=0.9)
MRKW = mat2("ffffff", "d4d0e4", "68649c", "18183c", "ffffff", "a8a4d0", hard=0, hiw=0.9, line=0.8)
MRKB = mat2("3c3c5c", "20203c", "0c0c1e", "04040c", "b0b0e0", "4c4c7c", hard=0, hiw=0.8, line=0.8)
INKR = mat2("ff4038", "dc1c2c", "6c0c24", "30061a", "ffd8cc", "ff5c50", hard=0, hiw=1.0, line=0)
WDK = mat2("5c4a8c", "3c3068", "181438", "08061a", "c0a8f0", "483c80", hiw=0.4, line=0.8)
WDT = mat2("6c589c", "483c78", "1c1840", "08061a", "d8c0ff", "54488c", hiw=0.5, line=0.8, ref=0.08)
FLDM = mat2("ffffff", "d8c0b8", "6c4c70", "1c1238", "ffffff", "a88498", tex=1, hiw=0.2, line=0.9)
BINM = mat2("5470b8", "304884", "101c44", "050a20", "c8dcff", "3c589c", hard=0, hiw=0.8, line=0.9)
STRW = mat2("f4d488", "c89c54", "6c4c48", "2c1a2c", "fff8d0", "b08c60", hard=0, hiw=0.2, line=0.8)
LENP = lum("ffffff", 0.0, tex=1)
LENC = lum("ffffff", 0.05, tex=1)
GLT = lum("ffffff", 0.5, line=0)


# ------------------------------------------------------------ лупа
def loupe():
    """Лупа: стекло в нуле, радиус 1.5, ручка вниз вправо, вдоль плоскости."""
    g = Geo()
    a = np.linspace(0, 2 * pi, 33)
    g.lathe([(1.62 + 0.15 * cos(b), 0.17 * sin(b)) for b in a[::2]], GOL, None, 72)
    g.lathe([(1.70 + 0.10 * cos(b), 0.24 + 0.05 * sin(b)) for b in a[::3]], GOL, None, 64)
    H = R_("z", -50) @ T_(1.70, 0, 0) @ R_("y", 90)
    g.lathe([(0, 0), (0.17, 0), (0.17, 0.45), (0.27, 0.52), (0.29, 0.62), (0.27, 0.72), (0.20, 0.78)], GOL, H, 24)
    g.lathe([(0.21, 0.78), (0.30, 1.1), (0.24, 1.6), (0.33, 2.4), (0.38, 3.4), (0.34, 4.4), (0.25, 4.75)], mat2("7c3c5c", "50243f", "200c24", "0a040f", "ffb8c8", "74385c", hard=0, hiw=1.0, line=0.9), H, 28)
    g.lathe([(0.27, 4.74), (0.32, 4.82), (0.30, 5.0), (0.16, 5.1), (0, 5.12)], GOL, H, 24)
    return g.done()


def disc(r=1.50, n=64, k=8, bow=0.0):
    """Стекло лупы сеткой: чтобы картинка в нём изгибалась."""
    a, q = np.meshgrid(np.linspace(0, 2 * pi, n + 1), np.linspace(0, 1, k + 1), indexing="ij")
    P = np.stack([r * q * np.cos(a), r * q * np.sin(a), bow * (1 - q * q)], -1)
    return P, q


def glass(X, M, uv, m, ev=0.0):
    """uv(P в мире, доля радиуса) → точки листа картинок."""
    P, q = disc()
    W_ = P @ M[:3, :3].T + M[:3, 3]
    N = np.tile(unit(M[:3, 2]), P.shape[:2] + (1,))
    g = Geo()
    grid(g, W_, N, m, uv(W_, q))
    X.add(g.done())
    g = Geo()  # блики по краю стекла
    for a0, a1, r0, r1 in ((1.9, 2.75, 1.22, 1.36), (2.9, 3.05, 1.22, 1.36), (4.9, 5.5, 1.28, 1.36)):
        for i in range(10):
            b, d = a0 + (a1 - a0) * i / 10, a0 + (a1 - a0) * (i + 1) / 10
            g.face([(r0 * cos(b), r0 * sin(b), 0.04), (r1 * cos(b), r1 * sin(b), 0.04), (r1 * cos(d), r1 * sin(d), 0.04), (r0 * cos(d), r0 * sin(d), 0.04)], GLT)
    X.add(g.done(), M)


def through(name, E, C, m, pz, x0=0.0, y0=0.0):
    """Увеличение m листа, лежащего на высоте pz: картинка name со сдвигом (x0, y0) см от угла страницы."""
    x, y, k, w, h = _D["tx"].r[name]
    E, C = np.asarray(E, "f8"), np.asarray(C, "f8")

    def uv(P, q):
        s = ((E[2] - pz) / np.maximum(E[2] - P[..., 2], 0.05))[..., None]
        Q = E[:2] + (P[..., :2] - E[:2]) * s
        c0 = E[:2] + (C[:2] - E[:2]) * (E[2] - pz) / (E[2] - C[2])
        Q = c0 + (Q - c0) / (m * (1 + 0.30 * (1 - q[..., None] ** 2)) / 1.15)
        u, v = Q[..., 0] / CM + PW / 2 - x0, PH / 2 - Q[..., 1] / CM - y0
        return np.stack([x + np.clip(u, 0.02, w - 0.02) * k, y + np.clip(v, 0.02, h - 0.02) * k], -1)

    return uv


def signed(col, w):
    """Страница с уже поставленной подписью."""

    def f(c):
        t01.page(c)
        P = desk.smooth([(a + 8.2, SY - 0.12 - b) for a, b in t01.SIG], 14)
        c.drawPath(kit.curve([tuple(p) for p in P[::3]]), pt(col, 1, w, cap=skia.Paint.kRound_Cap))

    return f


def placed(tx, tn=(0.74, 0.78, 0.94), L=(-0.52, 0.40, 0.75), hgt=8.0, ground=None, sky=None, wet=0.10, dark=0.5):
    gt, gp = ground or t01.desktop()
    sk, skp = sky or t04.night7()
    pl = Place(tx.done(), gt, gp, sk, skp, L=L, fog=(20, 34, 84, 80.0, 300.0, 1, 1), GW=np.full((256, 256), 255, "u1"), gw=(-100.0, 100.0, 256 / 200.0, 1.0), wet=wet, hgt=hgt, dark=dark)
    pl.tn = np.array(tn)
    return pl


def chairpic():
    """Кресло в пустом кабинете под лампой — то, что видно в лупе."""
    from t05 import still

    def f():
        t = at("На его")
        X = Heap()
        import p5

        pl = p5.inplace("t9c", (-0.62, -0.58, 0.60))
        t04.office(X, t)
        t04.seat(X, T_(*t04.L7(0, -5.75, 0)) @ R_("z", 180 + 16))
        X.light(t04.L7(0.0, -7.2, 3.0), "ffe2b0", 3.6, 1.0, (0.0, 0.46, -0.88), 0.62)
        X.light(t04.L7(1.7, -6.2, 1.9), "8fb0ff", 2.4, 0.6)
        return pl, X, (t04.L7(0.0, -8.6, 0.98), t04.L7(0.0, -5.75, 0.72), 34, 0.0), (t04.L7(0, -5.75, 0.8), 2.4), None

    return still("im_c", f, 0.75)


def init1():
    if "pl1" in _D:
        return
    t08.init5()
    tx = Tex(4096, 9000)
    x0, y0, w0, h0 = 5.6, SY - 3.4, 12.4, 5.4
    tx.add("page", PW, PH, signed("2440b4", 0.075), 130)
    tx.add("near", w0, h0, lambda c: (c.translate(-x0, -y0), signed("2440b4", 0.075)(c)), 230)
    tx.add("lens", w0, h0, lambda c: (c.translate(-x0, -y0), signed("e01c30", 0.11)(c)), 230)
    im = chairpic()
    h, w = im.shape[:2]
    tx.add("chair", w, h, lambda c: c.drawImage(pic(im), 0, 0), 1.0)
    _D["tx"], _D["n0"] = tx, (x0, y0)
    w, h = PW * CM, PH * CM
    x, y, k, _, _ = tx.r["page"]
    P = [r01.sheetgrid(t01.PAPR, w, h, Z1, (x, PW * k, y, PH * k), nx=2)]
    x, y, k, _, _ = tx.r["near"]
    P.append(r01.moved(r01.sheetgrid(t01.PAPR, w0 * CM, h0 * CM, Z1 + 0.0015, (x, w0 * k, y, h0 * k), ny=4, nx=2), T_(*cm(x0 + w0 / 2, y0 + h0 / 2), 0)))
    g = Geo()
    for i, (a, dx, dy) in enumerate(((1.4, 0.05, -0.05), (-0.7, -0.05, 0.03), (0.4, 0.02, 0.0))):
        g.box((dx, dy, 0.03 + i * 0.058), (w, h, 0.05), t01.EDGE, R_("z", a))
    P.append(g.done())
    _D["sheet"], _D["loupe"] = P, loupe()
    a = _D["pl1"] = placed(tx)
    b = _D["pl1b"] = Place.__new__(Place)
    b.__dict__.update(a.__dict__)
    # подпись красным валиком: то, за что уволят
    x, y = cm(8.5, SY - 0.12)
    Q = desk.smooth([(p * CM + x, q * CM + y) for p, q in r01.SIG], 14)
    d = np.gradient(Q, axis=0)
    d /= np.maximum(np.linalg.norm(d, axis=1, keepdims=True), 1e-9)
    _D["ink"] = Q, 0.018 * (0.72 + 0.55 * np.clip(-d[:, 1], 0, 1))


SG = cm(11.3, SY - 0.55)  # середина подписи


def s1(t):
    """Лупа едет по строкам договора и встаёт над подписью: в стекле подпись красная."""
    init1()
    X = Heap()
    for g in _D["sheet"]:
        X.add(g)
    X.light((-3.4, 3.2, 6.8), "ffd49a", 21.0, 0.55, (0.44, -0.46, -0.77), 0.55)
    P = [(T0 - 0.2, cm(15.5, 7.2)), (at("он тебя"), cm(7.4, 10.6)), (at("за ту"), cm(14.2, 13.6)), (FIND, SG)]
    c = np.zeros(2)
    for (a, p), (b, q) in zip(P, P[1:]):
        if t >= a:
            c = vlerp(np.array(p), np.array(q), io_(t, a, b))
    n = t - FIND
    z = 1.30 + 0.35 * (1 - io_(t, FIND - 0.3, FIND)) - (0.16 * sin(n * 22) * exp(-n * 7) if n > 0 else 0)
    C = np.array([c[0], c[1], Z1 + z])
    k = io_(t, FIND - 0.25, FIND + 0.35)
    E = vlerp((0.4 + 0.25 * c[0], c[1] - 5.6, 8.4), (SG[0] + 0.25, SG[1] - 3.9, 6.6), k)
    A = vlerp((0.25 * c[0], c[1] + 0.1, 0.5), (SG[0] + 0.15, SG[1] - 0.45, 0.9), k)
    p = np.array([c[0], c[1], Z1])  # стекло стоит на луче от глаза к строке
    C = p + (E - p) * (z / (E[2] - Z1))
    M = T_(*C) @ R_("x", 14) @ R_("z", 6 * sin(t * 3))
    X.add(_D["loupe"], M)
    glass(X, M, through("lens" if t > FIND - 0.45 else "page", E, C, 1.75, Z1, *(_D["n0"] if t > FIND - 0.45 else (0, 0))), LENP)
    if n > 0:
        X.light((SG[0], SG[1], 3.4), "ff5c58", 5.0, 0.55 * lit(n))
    sh = shake(t, [(FIND, 0.03, 6.0)])
    return _D["pl1"], X, (E + sh, A + sh * 0.6, 42, mix(-6.0, 0.0, k)), ((c[0], c[1], 0), 7.5), None


def lit(n):
    return cl(n / 0.12) * (1 + 0.35 * exp(-n * 5) * cos(n * 24))


# ------------------------------------------------------------ маркер и три участка
def marker():
    """Толстый красный маркер: грифель в нуле, корпус вдоль +z."""
    g = Geo()
    g.lathe([(0.0, 0.0), (0.10, 0.0), (0.17, 0.10), (0.18, 0.42)], INKR, None, 24)
    g.lathe([(0.24, 0.42), (0.28, 0.50), (0.32, 0.85), (0.44, 1.05)], MRKB, None, 32)
    g.lathe([(0.50, 1.06), (0.52, 1.15), (0.52, 1.8)], MRK, None, 36)
    g.lathe([(0.535, 1.8), (0.535, 4.6)], MRKW, None, 36)
    g.lathe([(0.52, 4.6), (0.52, 5.5), (0.46, 5.62), (0, 5.62)], MRK, None, 36)
    for i in range(3):
        g.lathe([(0.545, 1.95 + 0.14 * i), (0.555, 1.99 + 0.14 * i), (0.545, 2.03 + 0.14 * i)], MRK, None, 36)
    return g.done()


def xpath(i, j):
    """Штрих j креста на карточке i: чуть кривой, толстый."""
    q = rnd(40 + 3 * i + j)
    x, y, a, b = t01.CX[i], t01.CY, t01.CW * 0.44, t01.CW * 16 / 9 * 0.36
    s = 1 if j else -1
    u = np.linspace(0, 1, 40)
    P = np.stack([x + s * a * (1 - 2 * u) + 0.05 * np.sin(u * 7 + q.uniform(0, 6)), y + b * (1 - 2 * u) + 0.05 * np.sin(u * 5 + q.uniform(0, 6))], 1)
    return P, np.full(40, 0.125) * (1 + 0.15 * np.sin(u * 23 + q.uniform(0, 6)))


DS = 0.15  # один штрих


def plots(X, t):
    D = t01.init()
    X.add(D["pile"])
    for i in range(3):
        X.add(D["card", i], T_(t01.CX[i], t01.CY, 0.12))
        X.add(D["ring", i], T_(t01.CX[i], t01.CY, 0.12))
        X.add(D["num", i], T_(t01.CX[i] - t01.CW / 2 + 0.36, t01.CY + t01.CW * 8 / 9 - 0.36, 0.155))
    X.light((-3.4, 3.2, 6.8), "ffd49a", 21.0, 0.62, (0.44, -0.46, -0.77), 0.55)
    return D


def s2(t):
    """Маркер перелетает с участка на участок и зависает: какой был твой? Потом перечёркивает все три."""
    X = Heap()
    D = plots(X, t)
    if "mrk" not in _D:
        _D["mrk"] = marker()
        g = Geo()
        text3("?", BLACK(), 1.7, 0.22, INKR, INKR, 0.0, None, g)
        _D["que"] = g.done()
    d = unit(np.array([0.52, 0.34, 0.78]))
    top_ = 0.17
    tip = np.array([4.6, -2.8, 2.0])
    for i, h in enumerate(HOP):  # прыжки над участками
        a, b = (tip if i == 0 else np.array([t01.CX[i - 1], t01.CY, 0.55])), np.array([t01.CX[i], t01.CY, 0.55])
        f = io_(t, h - 0.10, h + 0.22)
        if t > h - 0.10:
            tip = a * (1 - f) + b * f + np.array([0, 0, 0.9 * sin(pi * f)])
    n = t - QUE
    if n > 0 and t < T3:  # завис: думай
        tip = tip + np.array([-t01.CX[2] * io_(t, QUE, QUE + 0.35), 0.10 * sin(n * 9), 0.55 * io_(t, QUE, QUE + 0.3)])
    for i in range(3):
        k = back(t, QUE + 0.06 * i, QUE + 0.06 * i + 0.24, 1.9)
        if k > 0.02 and t < T3:
            X.add(_D["que"], T_(t01.CX[i], t01.CY - 0.6, 0.34) @ R_("x", -90 + 26) @ R_("z", 0) @ S_(k) @ R_("z", 5 * sin(t * 6 + i)))
    if t >= T3 - 0.02:
        tip = np.array([0.0, t01.CY, 1.0])
        last = tip
        for i, h in enumerate(CUT3):
            for j in range(2):
                a = h + j * (DS + 0.03)
                P, W_ = xpath(i, j)
                u = cl((t - a) / DS)
                if u > 0:
                    X.add(t01.bead(P, W_, max(0.06, u), INKR, top_))
                s = np.array([*P[0], top_ + 0.02])
                if a - 0.09 < t <= a:
                    f = (t - a + 0.09) / 0.09
                    tip = last * (1 - f) + s * f + np.array([0, 0, 0.35 * sin(pi * f)])
                elif t > a:
                    tip = np.array([*P[min(39, int(u * 39))], top_ + 0.02])
                    if t > a + DS:
                        tip = tip + np.array([0, 0, 0.5 * cl((t - a - DS) / 0.1)])
                last = np.array([*P[-1], top_ + 0.02])
    X.add(_D["mrk"], T_(*tip) @ t01.stand(d, 20) @ S_(0.72))
    u = io_(t, T2, QUE)
    w = in_(t, T4 - 0.16, T4, 2.0)
    E = vlerp((-1.2 + 0.4 * u, -5.2 + 1.0 * u, 7.3 + 0.8 * u), (0, t01.CY - 0.4, 3.0), w)
    A = vlerp((0.1, t01.CY - 0.55, 0.2), (0, t01.CY, 0.0), w)
    sh = shake(t, [(h + DS * 0.5, 0.05, 6.0) for h in CUT3])
    return D["pl"], X, (E + sh * 0.5, A + sh, 47, mix(-4.0, 1.0, u)), ((0, 0, 0), 8.0), None


# ------------------------------------------------------------ под участками: бочки
def lidart(k):
    """Крышка бочки, 10 на 10."""

    def f(c):
        c.drawRect(skia.Rect.MakeWH(10, 10), pt(("b86c38", "6c7c60", "984f38")[k % 3]))
        q = rnd(60 + k)
        for _ in range(90):
            z = q.uniform(0.06, 0.5) * q.random()
            c.drawPath(ell(q.uniform(0, 10), q.uniform(0, 10), z * q.uniform(1, 2), z), pt("5c2c24" if q.random() < 0.6 else "e8a868", q.uniform(0.2, 0.6)))
        c.drawCircle(5, 5, 4.3, pt("1c1020", 0.7, 0.16))
        if k == 0:  # череп
            c.drawPath(poly([(5, 0.95), (8.75, 7.4), (1.25, 7.4)]), pt("ffc81e")), c.drawPath(poly([(5, 0.95), (8.75, 7.4), (1.25, 7.4)]), pt("180c18", 1, 0.42))
            c.drawPath(ell(5, 4.75, 1.25, 1.15), pt("180c18")), c.drawRect(skia.Rect.MakeXYWH(4.35, 5.5, 1.3, 0.95), pt("180c18"))
            for s in (-1, 1):
                c.drawCircle(5 + s * 0.52, 4.85, 0.33, pt("ffc81e"))
            for x in (4.68, 5.0, 5.32):
                c.drawLine(x, 5.95, x, 6.45, pt("ffc81e", 1, 0.09))
        elif k == 1:
            lab_(c, "ХИМ", 5, 4.0, 2.7, 6.6, "f4e8c8"), lab_(c, "ОРУЖИЕ", 5, 6.6, 1.7, 6.8, "ffc81e")
        else:
            for a in (90, 210, 330):
                c.drawPath(kit.curve([(5 + 0.7 * cos(rad_(a + s)), 5 + 0.7 * sin(rad_(a + s))) for s in (-30, 30)]), pt("ffc81e", 1, 0.2)) if False else None
                p = skia.Path()
                p.moveTo(5, 5), p.arcTo(skia.Rect.MakeLTRB(1.7, 1.7, 8.3, 8.3), a - 30, 60, False), p.close()
                c.drawPath(p, pt("ffc81e"))
            c.drawCircle(5, 5, 1.2, pt("984f38")), c.drawCircle(5, 5, 0.75, pt("ffc81e"))

    return f


def polart(c):
    """Щит «ПОЛИГОН», 22 на 11."""
    c.drawRect(skia.Rect.MakeWH(22, 11), pt("ffc81e"))
    for i in range(-2, 16):
        c.drawPath(poly([(i * 2.2, 0), (i * 2.2 + 1.1, 0), (i * 2.2 + 0.1, 1.3), (i * 2.2 - 1.0, 1.3)]), pt("180c18"))
        c.drawPath(poly([(i * 2.2, 9.7), (i * 2.2 + 1.1, 9.7), (i * 2.2 + 0.1, 11), (i * 2.2 - 1.0, 11)]), pt("180c18"))
    lab_(c, "ПОЛИГОН", 11, 4.7, 4.2, 19.5, "180c18"), lab_(c, "НЕ КОПАТЬ", 11, 8.0, 1.7, 11, "c02030")
    q = rnd(9)
    for _ in range(60):
        z = q.uniform(0.05, 0.4) * q.random()
        c.drawPath(ell(q.uniform(0, 22), q.uniform(0, 11), z * 1.6, z), pt("8c4424", q.uniform(0.3, 0.7)))


def barrel(tx, k):
    """Бочка на боку: крышка в −y, ось вдоль y, середина в нуле."""
    g = Geo()
    m = BRL[k % 3]
    M = R_("x", 90)
    p = [(0.0, -1.75), (1.0, -1.75)]
    for z in (-1.7, -0.6, 0.6, 1.7):
        p += [(1.05, z - 0.10), (1.13, z), (1.05, z + 0.10)]
    g.lathe(p + [(1.0, 1.75), (0.92, 1.78), (0.90, 1.66)], m, M, 48)
    x, y, k_, _, _ = tx.r[f"lid{k}"]
    a = np.arange(48) / 48 * 2 * pi
    g.face([(0.93 * cos(b), -1.67, 0.93 * sin(b)) for b in a], LIDM, [(x + (5 + 4.9 * cos(b)) * k_, y + (5 - 4.9 * sin(b)) * k_) for b in a])
    g.lathe([(0.13, 0), (0.13, 0.12), (0, 0.12)], IRONS, T_(0.72, -1.67, -0.50) @ FW, 16)
    return g.done()


BX0, BX1, BZ1 = -5.2, 5.2, 8.6  # проём в грунте
GTOP = 10.2


def init4():
    if "pl4" in _D:
        return
    tx = Tex(3072, 2600)
    for k in range(3):
        tx.add(f"lid{k}", 10, 10, lidart(k), 74)
    tx.add("pol", 22, 11, polart, 52)
    _D["brl"] = [barrel(tx, k) for k in range(3)]
    q = rnd(12)
    g = Geo()
    # грунт: сплошной справа, слева и сверху
    for x0, x1, z0, z1 in ((-24, BX0, 0, GTOP - 0.5), (BX1, 24, 0, GTOP - 0.5), (BX0, BX1, BZ1, GTOP - 0.5)):
        g.box(((x0 + x1) / 2, 6, (z0 + z1) / 2), (x1 - x0, 12, z1 - z0), SOI[1])
    g.box((0, 11.5, 4.3), (BX1 - BX0, 1, 8.6), DARKH)
    for i in range(1100):  # камни и корни в срезе
        x, z = q.uniform(-14, 14), q.uniform(0.2, GTOP - 0.8)
        if BX0 - 0.2 < x < BX1 + 0.2 and z < BZ1 + 0.1:
            continue
        r = 0.06 + 0.26 * q.random() ** 2.5
        a = np.linspace(0, 2 * pi, 8)[:-1] + q.uniform(0, 1)
        g.face([(x + r * 1.3 * cos(b), -0.02 - 0.0004 * i / 11, z + r * sin(b)) for b in a[::-1]][::-1], SOI[int(q.choice([0, 0, 2, 3]))])
    x = -24.0  # дёрн: кромка неровная
    while x < 24:
        w = q.uniform(0.5, 1.1)
        h = q.uniform(0.35, 0.9)
        g.box((x + w / 2, 5.85, GTOP - h / 2), (w * 1.02, 12.5, h), TURF, ch=0.06)
        x += w
    for i in range(1500):
        x, y, h = q.uniform(-13, 13), q.uniform(-0.3, 7), q.uniform(0.25, 0.75)
        g.face([(x - 0.06, y, GTOP - 0.05), (x + 0.06, y, GTOP - 0.05), (x + q.uniform(-0.2, 0.2), y - 0.1, GTOP + h)], TURF)
    _D["soil"] = g.done()
    # передняя стенка: куски, которые вываливаются
    nx, nz = 7, 6
    gx, gz = np.meshgrid(np.linspace(BX0, BX1, nx + 1), np.linspace(0, BZ1, nz + 1), indexing="ij")
    jx, jz = q.uniform(-0.42, 0.42, gx.shape), q.uniform(-0.36, 0.36, gx.shape)
    jx[[0, -1]] = 0
    jz[:, [0, -1]] = 0
    gx, gz = gx + jx, gz + jz
    L = []
    for i in range(nx):
        for j in range(nz):
            P = np.array([(gx[a, b], gz[a, b]) for a, b in ((i, j), (i + 1, j), (i + 1, j + 1), (i, j + 1))])
            c = P.mean(0)
            Q = (P - c) * 0.985
            g = Geo()
            D_ = q.uniform(0.7, 1.3)
            m = SOI[int(q.choice([0, 1, 1, 2]))]
            g.face([(a, 0, b) for a, b in Q], m), g.face([(a * 0.8, D_, b * 0.8) for a, b in Q[::-1]], SOI[1])
            for k in range(4):
                a, b = Q[k], Q[(k + 1) % 4]
                g.face([(b[0], 0, b[1]), (a[0], 0, a[1]), (a[0] * 0.8, D_, a[1] * 0.8), (b[0] * 0.8, D_, b[1] * 0.8)], SOI[1])
            for _ in range(7):
                u, v, r = q.uniform(-0.55, 0.55), q.uniform(-0.5, 0.5), q.uniform(0.05, 0.17)
                g.face([(u + r * 1.3 * cos(b), -0.015, v + r * sin(b)) for b in np.linspace(0, 2 * pi, 7)[:-1]], SOI[int(q.choice([0, 2, 3]))])
            L.append((g.done(), c, (i, j)))
    _D["chunk"] = L
    g = Geo()  # щит на палке
    g.tube([(0, 0.12, -1.0), (0, 0.12, 4.6)], 0.16, IRONS, 12)
    g.box((0, 0, 3.6), (4.4, 0.10, 2.2), IRON)
    quad(g, (-2.2, -0.055, 2.5), (1, 0, 0), (0, 0, 1), 4.4, 2.2, SGN, tx.full("pol"))
    for x in (-1.9, 1.9):
        for z in (2.75, 4.45):
            g.lathe([(0.08, 0), (0.08, 0.05), (0, 0.07)], IRONS, T_(x, -0.055, z) @ FW, 10)
    _D["sign"] = g.done()
    for i in range(3):  # колышки участков с номерами и крестами
        g = Geo()
        g.box((0, 0.06, 0.8), (0.16, 0.12, 2.4), t02plank())
        g.lathe([(0.62, 0), (0.62, 0.12), (0, 0.12)], t01.YELB if False else mat2("ffd84a", "eeb02a", "8a5a34", "2c1614", "fff6c0", "c89a50", hiw=0.4), T_(0, 0, 2.2) @ FW, 32)
        text3(str(i + 1), BLACK(), 0.72, 0.06, MRKB, MRKB, 0.0, T_(0, -0.17, 1.86), g)
        for s in (-1, 1):
            g.box((0, -0.24, 2.2), (1.5, 0.05, 0.15), INKR, T_(0, 0, 0) if False else T_(0, -0.24, 2.2) @ R_("y", 45 * s) @ T_(0, 0.24, -2.2))
        _D["peg", i] = g.done()
    sky = skydome([(0, "0a1444"), (0.45, "1c3c8c"), (0.78, "5c78c4"), (0.94, "ff9c78"), (1, "ffcf8c")], ("ffffff", 0.16, ((118, 9, 620), (100, 13, 420), (84, 7.5, 560), (70, 14, 480), (108, 19, 360))), stars=300)
    _D["pl4"] = placed(tx, (0.80, 0.80, 0.94), (-0.55, -0.62, 0.56), 14.0, None, sky, 0.05)


def t02plank():
    import t02

    return t02.PLANK if False else mat2("a87c5c", "745040", "30202c", "140c14", "f0d0a0", "886050", hiw=0.3)


SLOT = [(-3.9 + 2.22 * i + (0.0 if j % 2 == 0 else 1.11), 1.15 + 1.98 * j) for j in range(4) for i in range(4 if j % 2 == 0 else 3)]


def s4(t):
    """Срез земли под участками: камера уходит под траву, грунт осыпается — внутри бочки; одна вываливается к зрителю."""
    init4()
    X = Heap()
    X.add(_D["soil"])
    n = t - QK
    trem = 0.05 * sin(t * 70) * io_(t, QK - 0.25, QK) * (1 - io_(t, QK + 0.5, QK + 1.0))
    for i in range(3):
        a = -7.5 + 7.5 * i
        X.add(_D["peg", i], T_(a * 0.56, 0.9, GTOP - 0.3) @ R_("y", (1 - i) * 3 + 60 * trem) @ S_(1.15))
    lean = 0 if n < 0 else 13 * (1 - exp(-n * 5) * cos(n * 13))
    X.add(_D["sign"], T_(0.3, 4.2, GTOP + 0.9) @ R_("y", lean) @ S_(1.5))
    # бочки
    lead = 5  # какая вывалится
    f = in_(t, ROLL - 0.22, ROLL, 1.8)
    m = t - ROLL
    for i, (x, z) in enumerate(SLOT):
        k = (i * 2 + 1) % 3 if i != lead else 1
        if i == lead:
            y = 2.4 - 6.4 * f - (0.7 * (1 - exp(-m * 3)) if m > 0 else 0)
            z_ = z - (z - 1.15) * f * f + (0.45 * abs(sin(m * 13)) * exp(-m * 6) if m > 0 else 0)
            X.add(_D["brl"][k], T_(x + 0.9 * f, y, z_) @ R_("y", -14 * f) @ R_("x", 0 if m > 0 else 16 * sin(pi * f)))
            _D["lead"] = np.array([x + 0.9 * f, y, z_])
        else:
            X.add(_D["brl"][k], T_(x + trem * 0.6, 2.4 + 0.25 * sin(i * 2.4), z) @ R_("y", (i * 47) % 40 - 20))
    # куски грунта
    q = rnd(4)
    g = 26.0
    for (G, c, (i, j)) in _D["chunk"]:
        d0 = q.uniform(0, 1)
        t0 = QK + 0.10 + 0.05 * abs(i - 3) + 0.045 * j + 0.10 * d0
        u = t - t0
        w = np.array([q.uniform(-1.6, 1.6) + (c[0] * 0.25), -q.uniform(2.5, 5.5), q.uniform(0.0, 2.5)])
        s = np.array([q.uniform(-1, 1) for _ in range(3)]) * 260
        crack = 0.05 * io_(t, QK - 0.12, QK)
        if u <= 0:
            X.add(G, T_(c[0] + trem, -0.02 - crack, c[1]))
            continue
        z = c[1] + w[2] * u - 0.5 * g * u * u
        fl = 0.30 + 0.25 * d0
        if z < fl:
            tl = (w[2] + math.sqrt(w[2] ** 2 + 2 * g * max(0.01, c[1] - fl))) / g
            z, u = fl, tl + 0.12 * (1 - exp(-(u - tl) * 6))
        X.add(G, T_(c[0] + w[0] * u, -0.05 + w[1] * u, z) @ R_("x", s[0] * u) @ R_("y", s[1] * u) @ S_(0.92))
    if 0 < n:  # комья и пыль
        for i in range(150):
            t0 = QK + 0.05 + 0.6 * q.random()
            u = t - t0
            x, z0 = q.uniform(BX0, BX1), q.uniform(0.5, BZ1)
            v = np.array([q.uniform(-2, 2), -q.uniform(1, 6), q.uniform(0, 3)])
            r = 0.05 + 0.20 * q.random() ** 2
            if u > 0:
                z = z0 + v[2] * u - 12 * u * u
                if z > r:
                    X.ball(MUDD if i % 2 else MUD, (x + v[0] * u, -0.3 + v[1] * u, z), r)
        t02mod().dustring(X, (0, -2.2, 0.1), t, QK + 0.42, SOI[3], 1.7, 70, 6, 0.8)
    if m > 0:
        t02mod().dustring(X, (_D["lead"][0], -4.6, 0.1), t, ROLL, DST, 1.0, 26, 7, 0.6)
        # из пробки течёт зелёное
        c = _D["lead"]
        a = rad_(-14)
        p = np.array([c[0] + 0.72, c[1] - 1.78, c[2] - 0.66])
        l = min(1.0, m / 0.35)
        G = Geo()
        F.limb(G, [tuple(p), tuple(p + [0, -0.16, -0.5 * l]), tuple(p + [0.02, -0.14, -(p[2] - 0.12) * l])], [(0.13, 0.11), (0.12, 0.10), (0.16, 0.13)], GOO, 10, 24, (1, 0, 0))
        r = 1.1 * out(t, ROLL + 0.25, ROLL + 1.2, 1.6)
        if r > 0.05:
            G.lathe([(r, 0.02), (r * 0.96, 0.10), (0, 0.12)], GOO, T_(p[0], p[1] - 0.3, 0) @ S_(1.25, 0.8, 1), 40)
        X.add(G.done())
    gl = io_(t, QK, QK + 0.4)
    X.light((0, 1.0, 5.0), "b4ff5c", 12.0, 0.85 * gl)
    X.light((-9.0, -14.0, 15.0), "ffdcb0", 34.0, 0.50, (0.46, 0.74, -0.48), 0.45)
    u = io_(t, T4, QK + 0.1)
    v = io_(t, ROLL - 0.25, ROLL + 0.25)
    E = vlerp(vlerp((-1.8, -13.5, 14.2), (0.2, -18.6, 5.9), u), (1.6, -14.2, 4.4), v)
    A = vlerp(vlerp((0.2, 1.0, 11.4), (0.1, 0, 5.4), u), (0.7, 0, 1.9), v)
    sh = shake(t, [(QK, 0.10, 2.5), (QK + 0.45, 0.14, 4.0), (ROLL, 0.18, 4.0)])
    return _D["pl4"], X, (E + sh, A + sh * 0.6, 46, mix(-3.0, 1.0, u)), ((0, 0, 5.0), 15.0), None


def t02mod():
    import t02

    return t02


# ------------------------------------------------------------ стол шефа
def foldx(c):
    c.drawRect(skia.Rect.MakeWH(22, 30), pt("e8b45c"))
    c.drawPath(rr(0.7, 0.7, 20.6, 28.6, 0.5), pt("7c4830", 1, 0.2))
    lab_(c, "ПОЛИГОН", 11, 6.0, 4.4, 18.5, "3c1c2c")
    lab_(c, "участки 1 · 2 · 3", 11, 10.6, 2.0, 16.5, "3c1c2c")
    c.save(), c.translate(11, 19.5), c.rotate(-12)
    c.drawPath(rr(-9.2, -3.9, 18.4, 7.8, 0.7), pt("d01c2a", 1, 0.55))
    lab_(c, "ШЕФ", 0, -1.7, 3.0, 9, "d01c2a"), lab_(c, "ВСЁ ЗНАЕТ", 0, 1.7, 2.7, 16, "d01c2a")
    c.restore()


def penart(c):
    """Бок коробки, 28 на 15."""
    c.drawRect(skia.Rect.MakeWH(28, 15), pt("dcae7c"))
    for i in range(30):
        c.drawLine(0, i * 0.5, 28, i * 0.5, pt("a87848", 0.15, 0.08))
    lab_(c, "НА ПЕНСИЮ", 14, 7.6, 5.0, 24.5, "2a1c3c")


def init5():
    if "pl5" in _D:
        return
    init1()
    tx = Tex(3072, 3400)
    tx.add("foldx", 22, 30, foldx, 62), tx.add("penb", 28, 15, penart, 60)
    g = Geo()  # стол: крышка, боковины, два соседних ящика
    g.box((0, 5.0, 9.6), (34, 13.0, 0.8), WDT, ch=0.12)
    g.box((0, 0.2, 4.0), (30, 0.6, 1.0), WDK) if False else None
    for x in (-11.2, 11.2):
        g.box((x, 5.5, 4.6), (10.4, 11.4, 9.2), WDK)
        for z, h in ((7.2, 3.2), (3.4, 3.6)):
            g.box((x, -0.28, z), (9.4, 0.30, h), WDT, ch=0.10)
            g.tube([(x - 1.2, -0.44, z), (x - 1.0, -0.85, z), (x + 1.0, -0.85, z), (x + 1.2, -0.44, z)], 0.13, GOL, 12)
    g.box((0, 11.0, 4.6), (12.4, 0.5, 9.2), WDK)
    _D["desk"] = g.done()
    g = Geo()  # выдвижной ящик: перед в нуле, глубина в +y
    g.box((0, -0.15, 1.35), (11.4, 0.34, 3.0), WDT, ch=0.10)
    g.tube([(-1.5, -0.32, 1.5), (-1.3, -0.80, 1.5), (1.3, -0.80, 1.5), (1.5, -0.32, 1.5)], 0.15, GOL, 12)
    g.box((0, 4.3, 0.05), (11.0, 8.6, 0.14), DARKH)
    for s in (-1, 1):
        g.box((s * 5.45, 4.3, 1.15), (0.16, 8.6, 2.2), WDK)
    _D["drw"] = g.done()
    g = Geo()
    g.box((0, 0, 0.18), (6.2, 8.45, 0.36), mat2("e8b45c", "b47c40", "543440", "20101f", "ffe8b0", "a87850", hiw=0.2), ch=0.05)
    g.box((0.10, -0.10, 0.18), (6.1, 8.35, 0.22), t08.SHT)
    quad(g, (-3.05, -4.17, 0.372), (1, 0, 0), (0, 1, 0), 6.1, 8.32, FLDM, tx.full("foldx"))
    _D["fx"] = g.done()
    g = Geo()  # коробка: дно в нуле, надпись в −y
    a, b, h = 3.5, 2.3, 3.7
    x_, y_, k, w, hh = tx.r["penb"]
    quad(g, (-a, -b, 0), (1, 0, 0), (0, 0, 1), 2 * a, h, FLDM, tx.full("penb"))
    for o, x, l in (((a, -b, 0), (0, 1, 0), 2 * b), ((a, b, 0), (-1, 0, 0), 2 * a), ((-a, b, 0), (0, -1, 0), 2 * b)):
        quad(g, o, x, (0, 0, 1), l, h, CARDI)
        o2 = np.array(o) + np.array(x) * l
        quad(g, tuple(o2 - np.cross(x, (0, 0, 1)) * 0.05), tuple(-np.array(x)), (0, 0, 1), l, h, CARDI)
    quad(g, (a, -b + 0.05, 0), (-1, 0, 0), (0, 0, 1), 2 * a, h, CARDI)
    g.face([(-a, -b, 2.0), (a, -b, 2.0), (a, b, 2.0), (-a, b, 2.0)], CARDI)
    for s, ang in ((-1, 34), (1, 26)):  # клапаны
        c_, s_ = 1.7 * cos(rad_(ang)), 1.7 * sin(rad_(ang))
        f = [(s * a, -b, h), (s * a, b, h), (s * (a + c_), b, h - s_), (s * (a + c_), -b, h - s_)]
        g.face(f, CARDI), g.face(f[::-1], CARDI)
    _D["pbox"] = g.done()
    g = Geo()  # соломенная шляпа
    g.lathe([(2.35, 0.10), (2.40, 0.0), (1.3, 0.16), (1.18, 0.55), (1.05, 1.15), (0.6, 1.42), (0, 1.48)], STRW, None, 48)
    g.lathe([(1.27, 0.22), (1.24, 0.60)], MRK, None, 48)
    _D["hat"] = g.done()
    g = Geo()  # удочка
    g.tube([(0, 0, 0), (0.6, 0, 5.0), (1.7, 0, 9.0)], 0.09, STRW, 10)
    g.tube([(0, 0, 0), (0.12, 0, 1.0)], 0.17, MRKB, 12)
    g.lathe([(0.42, -0.16), (0.42, 0.16), (0, 0.16)], CHRM, T_(0.1, -0.3, 1.4) @ R_("x", 90), 24)
    _D["rod"] = g.done()
    g = Geo()  # урна
    g.lathe([(0, 0.1), (2.3, 0.1), (2.5, 0.0), (3.35, 6.6), (3.5, 6.7), (3.5, 6.95), (3.25, 6.95), (2.35, 0.4), (0, 0.4)], BINM, None, 56)
    for i in range(18):
        b = 2 * pi * i / 18
        g.tube([(2.62 * cos(b), 2.62 * sin(b), 0.8), (3.30 * cos(b), 3.30 * sin(b), 6.2)], 0.07, BINM, 6)
    _D["bin"] = g.done()
    _D["pl5"] = placed(tx, (0.66, 0.70, 0.90), (-0.52, -0.60, 0.60), 20.0, wet=0.2)


BIN = np.array([10.8, -6.2, 0.0])


def s5(t):
    """У шефа в ящике та же папка: он всё знал. А коробка «НА ПЕНСИЮ» летит с его стола в урну."""
    init5()
    X = Heap()
    X.add(_D["desk"])
    o = back(t, *DRW, 0.8)
    D_ = T_(0, -0.05 - 7.6 * o, 6.0)
    X.add(_D["drw"], D_)
    n = t - DRW[1]
    X.add(_D["fx"], D_ @ T_(0.3, 4.4, 0.35 + (0.25 * abs(sin(n * 15)) * exp(-n * 7) if n > 0 else 0)) @ R_("z", -7) @ T_(0, 0, 1.2 * o) @ R_("x", 20 * io_(t, DRW[0] + 0.1, DRW[1])))
    # коробка: съезжает, переваливается через край и падает в урну
    B0 = np.array([4.4, 3.6, 10.0])
    f = in_(t, PUSH[0], PUSH[0] + 0.22, 1.6)
    u = t - PUSH[0] - 0.22
    land = PUSH[1]
    if u <= 0:
        M = T_(*(B0 + np.array([5.2 * f, -3.6 * f, 0]))) @ R_("z", -8 - 6 * f) @ R_("x", 0)
    else:
        w = cl(u / (land - PUSH[0] - 0.22))
        p = vlerp(B0 + np.array([5.2, -3.6, 0]), BIN + np.array([0.0, 0.1, 5.6]), w ** 1.0)
        p = p + np.array([0, 0, 2.0 * sin(pi * w) * (1 - 0.4 * w)])
        m = t - land
        z = 0.5 * abs(sin(m * 14)) * exp(-m * 7) if m > 0 else 0
        M = T_(p[0], p[1], p[2] + z) @ R_("z", -14 + 10 * w) @ R_("x", -16 * w - 24 * sin(pi * w)) @ R_("y", 20 * w)
    X.add(_D["pbox"], M)
    X.add(_D["rod"], M @ T_(-2.2, 0.6, 1.0) @ R_("y", -6))
    X.add(_D["hat"], M @ T_(0.7, 0.1, 3.4 + (1.6 * sin(pi * cl(u / 0.5)) if u > 0 else 0)) @ R_("y", 12) @ R_("x", 12) @ S_(0.95))
    X.add(_D["bin"], T_(*BIN) @ R_("y", 5 * spring(t, land, 16, 5)) @ S_(1.42, 1.42, 1.08))
    X.light((-8.0, -11.0, 21.0), "ffd8a0", 34.0, 0.80, (0.42, 0.58, -0.62), 0.46)
    X.light((0, -4.0, 12.0), "ffe8c0", 9.0, 0.35 * io_(t, *DRW))
    v = io_(t, at("и на пенсию") - 0.05, at("пенсию не") + 0.25)
    w = io_(t, PUSH[0] + 0.05, PUSH[1])
    E = vlerp(vlerp((-2.4, -18.5, 22.5), (2.6, -20.5, 17.0), v), (8.6, -25.0, 15.0), w)
    A = vlerp(vlerp((0.0, -3.0, 6.2), (3.2, 0.5, 9.6), v), (9.0, -5.0, 6.4), w)
    sh = shake(t, [(DRW[1], 0.07, 6.0), (land, 0.16, 4.0)])
    return _D["pl5"], X, (E + sh, A + sh * 0.6, 45, mix(-4.0, 1.0, v)), ((3, -1, 6.0), 17.0), None


# ------------------------------------------------------------ очки шефа над договором
def s6(t):
    """Очки шефа стоят над твоей подписью; на «не глядя» поднимают стёкла на зрителя."""
    init1()
    X = Heap()
    for g in _D["sheet"]:
        X.add(g)
    X.add(t01.bead(*_D["ink"], 1.0, INKR, Z1 + 0.003))
    d = in_(t, T6, T6 + 0.22, 1.6)
    n = t - T6 - 0.22
    b = 0.22 * abs(sin(n * 15)) * exp(-n * 7) if n > 0 else 3.0 * (1 - d)
    k = back(t, LOOK - 0.10, LOOK + 0.16, 1.5)
    nod = 5 * sin((t - T6) * 11) * (n > 0) * (1 - k)
    M = T_(SG[0] - 0.1, SG[1] + 0.35, Z1 + 0.35 + b + 0.55 * k) @ R_("x", mix(26, -4, k) + nod) @ S_(1.02)
    X.add(t08._D["spec"], M)
    if k < 0.5:  # в стёклах отражается подпись
        Q, W_ = _D["ink"]
        for s in (-1, 1):
            p = (Q - Q.mean(0)) * 1.05
            g = Geo()
            g.tube([(s * 1.15 + a, -0.05, 0.80 + b) for a, b in p[::4]], 0.035, INKR, 6)
            X.add(g.done(), M)
    X.light((SG[0] - 1.5, SG[1] - 5.0, 4.6), "ffe0b0", 9.0, 0.75)
    n2 = t - LOOK - 0.08
    if 0 < n2 < 0.5:  # блик пробегает по стёклам
        g = Geo()
        u = n2 / 0.5
        for s in (-1, 1):
            x = s * 1.15 - 0.9 + 1.8 * u
            for a, w in ((0, 0.20), (0.32, 0.08)):
                y0 = 0.62 * math.sqrt(max(0, 1 - ((x + a - s * 1.15) / 0.86) ** 2))
                if y0 > 0.05:
                    g.face([(x + a - 0.12, -0.03, 0.80 - y0 * 0.9), (x + a + w - 0.12, -0.03, 0.80 - y0 * 0.9), (x + a + w + 0.16, -0.03, 0.80 + y0 * 0.9), (x + a + 0.16, -0.03, 0.80 + y0 * 0.9)], GLT)
        if g.V:
            X.add(g.done(), M)
    X.light((-3.4, 3.2, 6.8), "ffd49a", 21.0, 0.62, (0.44, -0.46, -0.77), 0.55)
    X.light((SG[0], SG[1] - 1.5, 3.0), "ff6c60", 5.0, 0.35)
    u = io_(t, T6, LOOK + 0.1)
    E = vlerp((SG[0] - 1.6, SG[1] - 5.6, 5.2), (SG[0] + 0.2, SG[1] - 5.2, 3.4), u)
    A = vlerp((SG[0], SG[1] - 0.3, 0.55), (SG[0], SG[1] + 0.2, 0.75), u)
    sh = shake(t, [(T6 + 0.22, 0.05, 6.0), (LOOK, 0.04, 6.0)])
    return _D["pl1"], X, (E + sh, A + sh * 0.6, 44, mix(-5.0, 1.0, u)), ((SG[0], SG[1], 0.5), 7.0), None


# ------------------------------------------------------------ в лупе — кресло
def s7(t):
    """Лупа над подписью отрывается от листа и смотрит вверх: в стекле стоит кресло шефа."""
    init1()
    X = Heap()
    for g in _D["sheet"]:
        X.add(g)
    X.add(t01.bead(*_D["ink"], 1.0, INKR, Z1 + 0.003))
    X.light((-3.4, 3.2, 6.8), "ffd49a", 21.0, 0.60, (0.44, -0.46, -0.77), 0.55)
    k = io_(t, *UP)
    X.light((SG[0] - 1.8, SG[1] - 6.0, 6.4), "ffe0b0", 9.0, 0.75 * k)
    v = io_(t, SEE + 0.1, DUR)
    E = vlerp((SG[0] - 0.7, SG[1] - 4.4, 6.0), (SG[0] + 0.1, SG[1] - 6.6 + 1.5 * v, 4.1), k)
    A = vlerp((SG[0], SG[1] - 0.45, 0.9), (SG[0] + 0.12, SG[1] - 1.2, 2.55), k)
    p = np.array([SG[0], SG[1], Z1])
    C = vlerp(p + (E - p) * (1.35 / (E[2] - Z1)), (SG[0] + 0.1, SG[1] - 1.2, Z1 + 3.0), k)
    M = T_(*C) @ R_("x", mix(14, 78, k)) @ R_("z", mix(0, -4, k) + 2 * sin(t * 3)) @ S_(1 + 0.12 * k)
    X.add(_D["loupe"], M)
    if t < SEE:
        glass(X, M, through("lens", E, C, 1.75, Z1, *_D["n0"]), LENP)
    else:
        x, y, q, w, h = _D["tx"].r["chair"]
        n = t - SEE
        z = mix(0.60, 0.44, out(t, SEE, DUR, 1.6)) * h / 2.0
        iM = np.linalg.inv(M)

        def uv(P, r):
            L = P @ iM[:3, :3].T + iM[:3, 3]
            u, s = L[..., 0] / 1.5, L[..., 1] / 1.5
            b = (1 + 0.22 * r * r) / 1.22
            return np.stack([x + np.clip(w * 0.5 + u * b * z, 2, w - 2), y + np.clip(h * 0.485 - s * b * z, 2, h - 2)], -1)

        glass(X, M, uv, LENC)
        if n < 0.22:  # вспышка на стекле
            g = Geo()
            a = 1.45 * (1 - n / 0.22)
            g.face([(1.45 * cos(b), 1.45 * sin(b), 0.06) for b in np.linspace(0, 2 * pi, 41)[:-1]] if n < 0.05 else [(-1.0 + 2.6 * n / 0.22 + dx, dy, 0.06) for dx, dy in ((-0.25, -0.7), (0.05, -0.7), (0.45, 0.7), (0.15, 0.7))], GLT)
            X.add(g.done(), M)
    sh = shake(t, [(SEE, 0.03, 6.0)])
    return _D["pl1"], X, (E + sh, A + sh * 0.6, 42, mix(-3.0, 0.0, k)), ((SG[0], SG[1], 1.0), 7.5), None


SHOTS = [(s1, T0, ("рывок", 0, 30, 0.11)), (s2, T2, None), (s4, T4, None), (s5, T5, ("рывок", -30, 0, 0.11)), (s6, T6, None), (s7, T7, None)]
TITLES = []


def top(c, t):
    pass

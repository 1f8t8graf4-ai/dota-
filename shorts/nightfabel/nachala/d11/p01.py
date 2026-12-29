"""Подпись: золотое перо ставит росчерк тонкой синей линией, сверху бьёт печать «УВОЛЕН», лист заворачивается — под ним план трёх участков."""
from forma import *
import desk, stol
import figura as F
import r01, t01, t02, mir, pero11, kino
from t01 import PW, PH, SW, SH, SY, Z1, HIT, CURL, NX, DIVE, CW, CG, CX, CY, PC, cm, fired, plan, badge, stand

PAPR = mat2("f0e4d0", "dccbb2", "5c5a86", "2c2c58", "fff6e4", "9a88a0", tex=1, hiw=0, line=0.4, hard=0)
PAPB = mat2("e2d6c4", "c6bab0", "54568c", "2c2c58", "f0e6d6", "8078a4", hiw=0, line=0.4, hard=0)
INK = mat2("24368c", "18276c", "0f1848", "0a1036", "6f86d8", "2c44a0", hard=0, hiw=0.25, line=0)
INKE = mat2("17246c", "111a58", "0a1036", "0a1036", "4a60b0", "1c2c78", hard=0, hiw=0.2, line=0)
INKW = mat2("1c2f90", "121f66", "0a1240", "060a28", "f4f8ff", "3c5cd0", hard=0, hiw=1.0, line=0, ref=0.25)
WOODV = mat2("c8854a", "93522c", "3e1c22", "220d14", "ffe2b0", "b86c40", hard=0, hiw=1.0, line=0.5, tex=1, ref=0.06)
PRNT = lum("ffffff", tex=1, cut=1)
PENK = 0.86
END = HIT - 0.12
_D = {}
import inspect

_src = inspect.getsource(plan).replace("Кредит 24 000 000 €", "3 участка, 24 виллы").replace("def plan(", "def plan_(")  # сумма кредита уже видна в договоре, под титром ей не место
exec(_src, t01.__dict__)
plan = t01.plan_

# деловой росчерк: имени в нём не прочесть, оно звучит только в конце ролика
SIG = [(0.30, 0.34), (0.12, 0.10), (0.02, 0.34), (0.22, 0.86), (0.62, 1.34), (0.92, 1.42), (0.90, 1.12), (0.66, 0.56), (0.52, 0.08), (0.60, -0.10), (0.80, 0.24), (1.10, 0.92), (1.34, 1.36), (1.46, 1.22), (1.36, 0.66), (1.30, 0.16),
       (1.40, 0.06), (1.56, 0.34), (1.70, 0.56), (1.76, 0.30), (1.84, 0.10), (1.98, 0.34), (2.10, 0.48), (2.16, 0.24), (2.26, 0.12), (2.40, 0.32), (2.52, 0.38), (2.62, 0.20), (2.80, 0.16), (3.10, 0.34), (3.50, 0.62), (3.96, 0.86), (4.18, 0.80), (3.98, 0.56),
       (3.30, 0.24), (2.40, -0.10), (1.60, -0.30), (1.20, -0.34), (1.30, -0.22), (2.10, -0.10), (3.20, 0.02), (4.30, 0.20), (4.86, 0.40)]


def page(c):
    """Лист договора под тёплой лампой: волокна, лёгкая рябь бумаги, свет от левого верхнего угла."""
    r01.page(c)
    q = rnd(5)
    for _ in range(5200):  # волокна и ворс
        x, y, a, l = q.uniform(0, PW), q.uniform(0, PH), q.uniform(0, pi), q.uniform(0.04, 0.22)
        c.drawPath(kit.curve([(x, y), (x + l * 0.5 * cos(a), y + l * 0.5 * sin(a) + q.normal(0, 0.02)), (x + l * cos(a), y + l * sin(a))]), pt(("9a8468", "ffffff", "c4a888")[int(q.integers(3))], q.uniform(0.08, 0.26), 0.010))
    sh = skia.GradientShader.MakeRadial(skia.Point(8.0, 15.4), 22.0, [C("fff2dc"), C("f2dfc2"), C("c8b6b4"), C("8c88ac")], [0.0, 0.32, 0.68, 1.0])
    c.drawRect(skia.Rect.MakeWH(PW, PH), skia.Paint(Shader=sh, BlendMode=skia.BlendMode.kMultiply))


def grain(c, w=16, h=8):
    """Полированное дерево: волокна вдоль x."""
    q = rnd(9)
    c.drawRect(skia.Rect.MakeWH(w, h), pt(sh=lin(0, 0, 0, h, ["a4602f", "8c4c26", "a05a30", "7e4224"])))
    for _ in range(420):
        y, x0, L, am = q.uniform(-0.3, h + 0.3), q.uniform(-4, w), q.uniform(2, 12), q.uniform(-0.25, 0.25)
        P = [(x0 + L * u, y + am * sin(u * 4) + q.normal(0, 0.015)) for u in np.linspace(0, 1, 8)]
        c.drawPath(kit.curve(P), pt(("4c2010", "d48c50", "6a3018")[int(q.integers(3))], q.uniform(0.12, 0.45), q.uniform(0.01, 0.05)))


def stolenv():
    """Что отражается в лаке: тёмный кабинет, тёплая лампа слева, окно с вечерним городом спереди."""
    a = np.zeros((256, 512, 4), "u1")
    s = skia.Surface(a, colorType=skia.kRGBA_8888_ColorType)
    c = s.getCanvas()
    c.drawRect(skia.Rect.MakeWH(512, 256), pt(sh=lin(0, 0, 0, 256, ["1a1630", "2a2038", "3c2430", "2a1418"], [0, 0.42, 0.56, 1])))
    for x, w in ((66, 26), (98, 26), (130, 26), (162, 26)):  # окно на +y
        c.drawRect(skia.Rect.MakeXYWH(x, 40, w, 84), pt(sh=lin(0, 40, 0, 124, ["2c3c8c", "5a5cb0", "d088a8", "f0b48c"])))
    q = rnd(3)
    for _ in range(90):
        c.drawRect(skia.Rect.MakeXYWH(q.uniform(66, 186), q.uniform(92, 122), 2, 2.4), pt("ffe0a0", q.uniform(0.4, 1)))
    c.drawPath(rr(486, 46, 24, 46, 8), pt("fff0cc")), c.drawPath(rr(478, 40, 34, 60, 12), pt("ffc070", 0.6, blur=6))  # лампа слева
    c.drawPath(rr(0, 50, 14, 40, 6), pt("fff0cc"))
    c.drawPath(rr(300, 30, 120, 18, 6), pt("8a90c8", 0.5, blur=8))
    s.flushAndSubmit()
    return a[..., :3].copy()


def init():
    if _D:
        return _D
    D = _D
    tx = Tex(4096, 14600)
    tx.add("page", PW, PH, page, 150)
    x0, y0, w0, h0 = 6.6, SY - 2.9, 11.2, 4.2  # кусок у подписи подробнее: сюда камера смотрит в упор
    tx.add("near", w0, h0, lambda c: (c.translate(-x0, -y0), page(c)), 330)
    tx.add("fired", SW, SH, fired11, 170)
    tx.add("plan", PW, PH, plan, 110)
    tx.add("перо", pero11.NW, pero11.NH, pero11.peroart, 420)
    tx.add("дерево", 16, 8, grain, 90)
    for i, im in enumerate(mir.cards()):
        h, w = im.shape[:2]
        tx.add(f"card{i}", w, h, lambda c, im=im: c.drawImage(pic(im), 0, 0), 1.0)
        tx.add(f"num{i}", 3, 3, badge(i + 1), 70)
    w, h = PW * CM, PH * CM
    x, y, k, _, _ = tx.r["page"]
    D["page"] = r01.sheetgrid(PAPR, w, h, Z1, (x, PW * k, y, PH * k), nx=8)
    D["back"] = r01.sheetgrid(PAPB, w, h, Z1 - 0.012, None, nx=8, up=-1)
    x, y, k, _, _ = tx.r["near"]
    D["near"] = r01.moved(r01.sheetgrid(PAPR, w0 * CM, h0 * CM, Z1 + 0.0015, (x, w0 * k, y, h0 * k), ny=24, nx=4), T_(*cm(x0 + w0 / 2, y0 + h0 / 2), 0))
    x, y = cm(8.0, SY - 0.10)
    P = desk.smooth([(a * 1.12 * CM + x + 0.16 * b * CM, b * 1.12 * CM + y) for a, b in SIG], 16)
    d = np.gradient(P, axis=0)
    sp = np.linalg.norm(d, axis=1, keepdims=True)
    d /= np.maximum(sp, 1e-9)
    W_ = 0.0046 + 0.0088 * np.clip(-d[:, 1] * 1.1 + 0.05, 0, 1) ** 0.8  # вниз нажим, вверх волосная линия
    W_ = np.convolve(np.pad(W_, 7, "edge"), np.ones(15) / 15, "valid")
    q = rnd(4)
    W_ *= 1 + 0.10 * np.convolve(q.normal(0, 1, len(W_) + 8), np.ones(9) / 9, "valid")
    D["ink"] = P, W_
    s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]
    D["at"] = lambda k: np.array([np.interp(k * s[-1], s, P[:, 0]), np.interp(k * s[-1], s, P[:, 1])])
    x, y, k, _, _ = tx.r["fired"]
    D["print"] = r01.moved(r01.sheetgrid(PRNT, SW * CM, SH * CM, 0, (x, SW * k, y, SH * k), ny=24), T_(*PC, Z1 + 0.005) @ R_("z", 6))
    g = Geo()  # лист с планом под договором, рулоны чертежей
    for i, (a, dx, dy) in enumerate(((1.4, 0.05, -0.05), (-0.7, -0.05, 0.03))):
        g.box((dx, dy, 0.03 + i * 0.035), (w, h, 0.03), t01.EDGE, R_("z", a))
    g.box((0, 0, 0.10), (w, h, 0.03), t01.EDGE)
    g.face([(-w / 2, -h / 2, 0.118), (w / 2, -h / 2, 0.118), (w / 2, h / 2, 0.118), (-w / 2, h / 2, 0.118)], t01.PLAN, tx.full("plan"))
    for i, (rx, ry, a, r, L) in enumerate(((-0.9, 5.75, 4, 0.34, 6.4), (0.8, 6.55, -5, 0.30, 6.0))):
        M = T_(rx, ry, r + 0.02) @ R_("z", a) @ R_("y", 90)
        g.lathe([(r * 0.60, -L / 2 + 0.02), (r * 0.92, -L / 2), (r, -L / 2 + 0.04), (r, L / 2 - 0.04), (r * 0.92, L / 2), (r * 0.60, L / 2 - 0.02)], t01.ROLB if i == 0 else PAPB, M, 30)
        for e in (-1, 1):
            g.lathe([(0, 0), (r * 0.62, 0)], t01.PGRP, M @ T_(0, 0, e * (L / 2 - 0.03)) @ (np.eye(4) if e > 0 else R_("x", 180)), 24)
            g.lathe([(r * 1.035, -0.05), (r * 1.035, 0.05)], t01.REDF, M @ T_(0, 0, e * L * 0.27), 30)
    D["pile"] = g.done()
    ch = CW * 16 / 9
    for i in range(3):
        g = Geo()
        g.box((0, 0, 0.015), (CW + 0.10, ch + 0.10, 0.03), t01.EDGE, ch=0.006)
        g.face([(-CW / 2, -ch / 2, 0.032), (CW / 2, -ch / 2, 0.032), (CW / 2, ch / 2, 0.032), (-CW / 2, ch / 2, 0.032)], t01.PIC, tx.full(f"card{i}"))
        D["card", i] = g.done()
        g = Geo()
        b = 0.085
        for s_ in (-1, 1):
            g.box((s_ * (CW / 2 + b / 2), 0, 0.05), (b, ch + 2 * b, 0.10), t01.REDF)
            g.box((0, s_ * (ch / 2 + b / 2), 0.05), (CW, b, 0.10), t01.REDF)
        Q = T_(0, ch / 2 - 0.22, 0.03) @ R_("x", -16) @ R_("y", 9)
        g.lathe([(0.012, 0.0), (0.014, 0.16)], t01.PMET, Q, 10)
        g.lathe([(0, 0.14), (0.15, 0.15), (0.165, 0.19), (0.13, 0.22), (0.085, 0.25), (0.075, 0.38), (0.13, 0.44), (0.145, 0.48), (0.11, 0.52), (0, 0.53)], t01.PINR, Q, 28)
        D["ring", i] = g.done()
        g = Geo()
        g.lathe([(0.40, 0), (0.40, 0.09), (0.36, 0.12)], t01.YELB, None, 36)
        x, y, k, _, _ = tx.r[f"num{i}"]
        a = np.arange(36) / 36 * 2 * pi
        g.face([(0.36 * cos(b_), 0.36 * sin(b_), 0.12) for b_ in a], t01.YELB, [(x + (1.5 + 1.3 * cos(b_)) * k, y + (1.5 - 1.3 * sin(b_)) * k) for b_ in a])
        D["num", i] = g.done()
    D["stamp"] = shtamp(tx)
    D["pen"] = r01.moved(pero11.pero(tx), S_(CM * PENK))
    gt, gp = t01.desktop()
    import gorod7

    sky, skp = gorod7.moskva()
    pl = Place(tx.done(), gt, gp, sky, skp, L=(-0.52, 0.40, 0.75), fog=(20, 34, 84, 60.0, 200.0, 1, 1), GW=np.full((256, 256), 255, "u1"), gw=(-100.0, 100.0, 256 / 200.0, 1.0), wet=0.10, hgt=8.0, dark=0.42)
    pl.tn = np.array([0.93, 0.87, 0.85, 1.0, 0.5])
    pl.EV = stolenv()
    D["pl"] = pl
    return D


def shtamp(tx):
    """Печать: резиновая подошва, латунь, полированное дерево с волокном."""
    a, b = SW * CM, SH * CM
    g = Geo()
    U = rect(tx, "дерево")
    g.box((0, 0, 0.09), (a * 0.99, b * 0.98, 0.18), t01.RUBN, ch=0.04)
    for i in range(41):  # рифление по боку подошвы
        for s_ in (-1, 1):
            g.box((-a * 0.47 + a * 0.0235 * i, s_ * b * 0.492, 0.10), (0.03, 0.02, 0.10), t01.RUBN)
    rbox(g, (0, 0, 0.27), (a * 1.035, b * 1.07, 0.10), 0.03, stol.BRASS)
    i0 = len(g.V)
    rbox(g, (0, 0, 0.58), (a * 1.03, b * 1.06, 0.54), 0.15, WOODV, n=5)
    for i in range(i0, len(g.V)):  # волокно вдоль длинной стороны на всех гранях
        V = g.V[i]
        g.U[i] = np.stack([U[0] + (V[:, 0] / (a * 1.03) + 0.5) * U[2], U[1] + np.clip(0.5 + (V[:, 1] + V[:, 2] - 0.58) / (b * 1.06 + 0.6), 0.01, 0.99) * U[3]], 1)
    for sx in (-1, 1):  # винты
        for sy in (-1, 1):
            M = T_(sx * a * 0.45, sy * b * 0.40, 0)
            g.lathe([(0.085, 0.845), (0.085, 0.865), (0.05, 0.885), (0, 0.89)], stol.BRASS, M, 18)
            g.box((0, 0, 0.889), (0.13, 0.018, 0.008), t01.RUBN, M @ R_("z", 35 + 40 * sx))
    g.lathe([(0.62, 0.84), (0.67, 0.90), (0.67, 0.96), (0.50, 1.06), (0.36, 1.14)], stol.BRASS, None, 48)
    i0 = len(g.V)
    g.lathe(stol_smooth([(0.36, 1.12), (0.29, 1.5), (0.36, 2.1), (0.60, 2.7), (0.72, 3.15), (0.62, 3.58), (0.34, 3.84), (0.0, 3.92)]), WOODV, None, 48)
    for i in range(i0, len(g.V)):  # волокно вдоль ручки
        V = g.V[i]
        an = np.arctan2(V[:, 1], V[:, 0])
        an = np.where(an < -3.13, pi, an)
        g.U[i] = np.stack([U[0] + (V[:, 2] / 4.2) * U[2], U[1] + (0.5 + 0.46 * np.sin(an)) * U[3]], 1)
    g.lathe([(0.38, 2.10), (0.42, 2.15), (0.42, 2.24), (0.42, 2.29)], stol.BRASS, None, 44)
    return g.done()


def stol_smooth(P, n=7):
    Q = desk.smooth(P, n)
    Q[:, 0] = np.maximum(Q[:, 0], 0)
    return [tuple(q) for q in Q]


def wrote(t):
    """Доля подписи: в первом кадре строка пустая, перо только коснулось листа."""
    u = cl((t - 0.06) / (END - 0.06))
    return u + 0.022 * sin(2 * pi * 4 * u) * (1 - u)


def face_to(d, to, spin=0.0):
    """Ось пера вдоль d, верх пера повёрнут к направлению to."""
    d = unit(np.asarray(d, "f8"))
    to = np.asarray(to, "f8")
    y = unit(to - d * (to @ d))
    M = np.eye(4)
    M[:3, 0], M[:3, 1], M[:3, 2] = np.cross(y, d), y, d
    return M @ R_("z", spin)


def fired11(c):
    """Оттиск от руки: с одного края продавлено, с другого краски не хватило, рамка чуть двоится."""
    r = "d01c2a"
    q = rnd(12)
    c.save()
    P = skia.Path()
    for _ in range(620):  # непропечатанные крапинки: к правому верхнему углу гуще
        x, y = q.uniform(0.2, SW - 0.2), q.uniform(0.2, SH - 0.2)
        g_ = 0.25 + 1.5 * (x / SW) * (1 - y / SH)
        if q.random() > g_:
            continue
        k = q.uniform(0.012, 0.055) * (0.8 + 0.7 * g_)
        P.addPath(ell(x, y, k * q.uniform(1, 2.6), k))
    for _ in range(26):  # сухие полосы от волокон бумаги
        x, y = q.uniform(SW * 0.45, SW - 0.6), q.uniform(0.3, SH * 0.62)
        P.addPath(ell(x, y, q.uniform(0.25, 0.75), q.uniform(0.012, 0.030)))
    c.clipPath(P, skia.ClipOp.kDifference, True)
    c.drawPath(rr(0.24, 0.24, SW - 0.48, SH - 0.48, 0.38), pt(r, 1, 0.38))
    c.drawPath(rr(0.64, 0.64, SW - 1.28, SH - 1.28, 0.20), pt(r, 1, 0.10))
    s = "УВОЛЕН"
    h = min(2.6, 2.6 * (SW - 1.9) / lwid(s, 2.6, BLACK()))
    lab(c, s, SW / 2, SH / 2, h, BLACK(), pt(r))
    c.drawPath(rr(0.05, 0.40, SW * 0.55, SH - 0.52, 0.42), pt("b01622", 1, 0.10))  # край подошвы отпечатался второй раз
    c.restore()
    for _ in range(46):  # мелкие брызги вокруг
        a = q.uniform(0, 2 * pi)
        x, y = SW / 2 + (SW / 2 - 0.02) * max(-1, min(1, 1.35 * cos(a))), SH / 2 + (SH / 2 - 0.02) * max(-1, min(1, 1.35 * sin(a)))
        k = 0.02 + 0.06 * q.random() ** 3
        c.drawPath(ell(min(SW - k, max(k, x)), min(SH - k, max(k, y)), k, k), pt(r))


KRAO = mat2("cc2030", "b01828", "7c1428", "4c0c1c", "d84050", "a01c2c", hard=0, hiw=0, line=0)
KRAP, KRAT = mat2("d42c38", "b01826", "5c1024", "30081a", "f07078", "a02030", hard=0, hiw=0.5, line=0), mat2("f0dcc0", "c8ae98", "8c7488", "5c5070", "ffffff", "b09c98", hard=0, hiw=0, line=0)


def quake(g, t, a=1.0):
    """Лист вздрогнул: углы подпрыгнули и легли; под печатью он прижат."""
    n = t - HIT
    if not 0 <= n < 0.7:
        return g
    v = g["V"].copy()
    d = np.hypot((v[:, 0] - PC[0]) / 3.5, (v[:, 1] - PC[1]) / 5.0)
    k = np.clip(d - 0.45, 0, 2) ** 1.5
    v[:, 2] += 0.55 * a * k * abs(sin(n * 13.0 - 1.1 * 0)) * exp(-n * 6.5) + (0.16 * abs(sin(n * 14)) * exp(-n * 8.5))
    return dict(g, V=v)


def pechat(t):
    """Печать: вошла сверху, замах, удар, вдавила с поворотом, отлипла одним краем и ушла."""
    n = t - HIT
    if n < -0.46 or n > 0.62:
        return None
    b = SH * CM * 0.5
    if n < 0:
        z = np.interp(n, [-0.46, -0.40, -0.34, -0.29, -0.24, -0.19, -0.145], [8.6, 5.6, 3.5, 2.55, 2.55, 3.05, 3.45]) if n < -0.145 else 3.45 * (1 - ((n + 0.145) / 0.145) ** 2.1)
        w = io_(n, -0.34, -0.16) * (1 - in_(n, -0.13, -0.01, 1.6))  # замах: дальний край вниз, ближний вверх
        return T_(PC[0] + 0.05 * z, PC[1] + 0.15 * z, Z1 + 0.012 + z) @ R_("z", 6 + 1.1 * z) @ R_("x", -13 * w) @ R_("y", 3.0 * w)
    sq = 0.13 * exp(-n * 20) * cos(n * 46)  # сплющилась и отошла
    zk = 1.6 * sin(pi * cl(n / 0.20)) * (n < 0.20)  # вдавил с поворотом
    ot = io_(n, 0.20, 0.33)  # отлипает: сначала один край
    z = 13.0 * in_(n, 0.27, 0.58, 1.8)
    return T_(PC[0] + 0.10 * z, PC[1] + 0.12 * z, Z1 + 0.012 + z) @ R_("z", 6 + zk + 1.4 * z) @ T_(0, -b, 0) @ R_("x", 11 * ot) @ T_(0, b, 0) @ S_(1 + 0.35 * sq, 1 + 0.35 * sq, 1 - sq)


LEGLI = HIT + 0.56  # все капли уже на листе и гнутся вместе с ним
na_liste = lambda p: abs(p[0]) < PW * CM / 2 - 0.03 and abs(p[1]) < PH * CM / 2 - 0.03


def bryzgi(X, t, vse=None):
    """От удара летят капли краски и пыль с листа. vse — список, куда сложить упавшие капли вместо сцены."""
    n = t - HIT
    if not 0 < n < 0.60:
        return
    q = rnd(31)
    a0, b0 = SW * CM * 0.5, SH * CM * 0.5
    M = T_(*PC, Z1) @ R_("z", 6)
    for i in range(84 if t < LEGLI else 0):  # краска: из-под подошвы в стороны
        u = q.uniform(size=6)
        e = u[0] * 2 * (a0 + b0) * 2
        if e < 2 * a0: x, y, d = -a0 + e, -b0, (0, -1)
        elif e < 4 * a0: x, y, d = -a0 + e - 2 * a0, b0, (0, 1)
        elif e < 4 * a0 + 2 * b0: x, y, d = -a0, -b0 + e - 4 * a0, (-1, 0)
        else: x, y, d = a0, -b0 + e - 4 * a0 - 2 * b0, (1, 0)
        v = 1.4 + 4.6 * u[1] ** 2
        vz = 1.2 + 6.0 * u[2]
        g_ = 26.0
        z = vz * n - g_ * n * n / 2
        te = 2 * vz / g_
        m = min(n, te)
        p = M @ np.array([x + d[0] * v * m + (u[3] - 0.5) * 2.2 * m, y + d[1] * v * m + (u[4] - 0.5) * 2.2 * m, max(z, 0.0) + 0.004, 1])
        r = 0.008 + 0.030 * u[5] ** 3
        if vse is not None:
            if na_liste(p):
                vse.append((_kap(), T_(p[0], p[1], Z1 + 0.0045) @ S_(r * 1.5)))
        elif z > 0:
            X.ball(KRAP, tuple(p[:3]), r)
        elif na_liste(p):  # упала — плоская точка на листе
            X.add(_kap(), T_(p[0], p[1], Z1 + 0.0045) @ S_(r * 1.5))
    if n < 0.55:  # пыль
        for i in range(170):
            u = q.uniform(size=5)
            a = 2 * pi * u[0]
            e = 1 - (1 - n / 0.55) ** 2.6
            x, y = a0 * max(-1, min(1, 1.4 * cos(a))), b0 * max(-1, min(1, 1.4 * sin(a)))
            p = M @ np.array([x + (0.5 + 1.9 * u[1]) * e * cos(a), y + (0.4 + 1.6 * u[1]) * e * sin(a), 0.03 + 0.55 * u[2] * e, 1])
            X.ball(KRAT, tuple(p[:3]), 0.022 * (0.4 + u[3]) * (1 - n / 0.55))


def _kap():
    if "кап" not in _D:
        g = Geo()
        g.lathe([(1.0, 0.0), (0.9, 0.05), (0.0, 0.06)], KRAO, None, 12)
        _D["кап"] = g.done()
    return _D["кап"]


def kapli():
    """Капли на листе одной вещью: заворачиваются вместе с ним."""
    if "капли" not in _D:
        v = []
        bryzgi(None, LEGLI - 1e-4, v)
        _D["капли"] = skleit(v)
    return _D["капли"]


def pen(X, D, t, k):
    """Ручка пишет сама; от удара печати её отбрасывает со стола."""
    if t > HIT + 0.62:
        return
    a, b = D["at"](k), D["at"](cl(k + 0.05)) - D["at"](cl(k - 0.05))
    b = b / max(np.linalg.norm(b), 1e-6) * (t < END)
    d = np.array([0.60 - 0.05 * b[0], -0.20 - 0.05 * b[1], 0.80])
    up = out(t, END, HIT - 0.02, 1.8)
    p = np.array([a[0], a[1], Z1 + 0.006]) + np.array([0.30, -0.12, 0.42]) * up + np.array([2.3, -1.25, 0.10]) * io_(t, END + 0.02, HIT - 0.02)  # отъехала из-под печати
    M = T_(*p) @ face_to(d, (-0.10, -1.0, 0.75), 24 + 5 * sin(t * 3))
    n = t - HIT
    if n > 0:
        c = 6.5 * CM * PENK
        q = np.array([5.2 * n + 9.0 * n * n, -1.6 * n, 4.6 * n - 5.0 * n * n])
        o = p + unit(d) * c
        M = T_(*(o + q)) @ R_("y", 330 * n) @ R_("z", 60 * n) @ T_(*-o) @ M
    X.add(D["pen"], M)


def s1(t):
    D = init()
    X = Heap()
    X.light((-3.6, 3.0, 5.6), "ffcf90", 19.0, 0.85, (0.46, -0.44, -0.72), 0.45)
    n = t - HIT  # стол подпрыгнул вместе со всем, что на нём
    X.add(D["pile"], T_(0, 0, 0.16 * abs(sin(n * 14)) * exp(-n * 8.5) if n > 0 else 0) @ R_("y", 1.1 * sin(n * 21) * exp(-n * 7) if n > 0 else 0))
    u = io_(t, *CURL)
    h = PH * CM
    r = 0.62 + 0.5 * u
    yc = -h / 2 - 0.02 + (h + 5.5) * u ** 1.35
    k = wrote(t)
    P_, W_ = D["ink"]
    ink = []
    if k > 0.004:
        ink = [ribbon(P_, W_ * 1.16, k, INKE, Z1 + 0.0022), ribbon(P_, W_ * 0.80, k, INK, Z1 + 0.0032)]
        w0 = max(0.0, wrote(t - 0.13))  # у самого пера чернила ещё мокрые
        if t < HIT and k - w0 > 0.003:
            ink.append(ribbon(P_, W_ * 1.0, k, INKW, Z1 + 0.0042, w0))
    L = [D["page"], D["back"], D["near"], *ink] + ([D["print"]] if t >= HIT else []) + ([kapli()] if t >= LEGLI else [])
    if u < 0.999:
        for g in L:
            g = quake(g, t, 2.0)
            if u > 0:
                v, n = r01.curl(g["V"], g["N"], yc, r)
                g = dict(g, V=v, N=n)
            X.add(g)
    pen(X, D, t, k)
    for i in range(3):  # фотографии участков, рамки щёлкают по одной
        X.add(D["card", i], T_(CX[i], CY, 0.12))
        b = at("три участка") - 0.05 + 0.13 * i
        if t > b - 0.10:
            v = in_(t, b - 0.10, b, 2.0)
            z = 1.6 * (1 - v) + 0.10 * abs(sin(max(0, t - b) * 22)) * exp(-max(0, t - b) * 11)
            X.add(D["ring", i], T_(CX[i], CY, 0.12 + z) @ S_(1 + 0.25 * (1 - v)))
            X.add(D["num", i], T_(CX[i] - CW / 2 + 0.36, CY + CW * 8 / 9 - 0.36, 0.155 + z))
    n = t - HIT
    M = pechat(t)
    if M is not None:
        X.add(D["stamp"], M)
    bryzgi(X, t)
    # камера: в упор за пером → вверх к удару → лист целиком → в первый участок
    s = np.mean([D["at"](cl(k + e)) for e in np.linspace(-0.16, 0.16, 9)], 0)
    a1 = np.array([s[0] + 0.02, 0.6 * s[1] + 0.4 * (cm(0, SY - 0.5)[1]) + 0.02, Z1])
    m1 = np.array([0.3, (PC[1] + cm(0, SY)[1]) / 2 + 0.10, 0.0])
    up = io_(t, HIT - 0.52, HIT - 0.13)
    E = vlerp(tuple(a1 + [0.16 - 0.10 * t, -1.22, 0.62 + 0.10 * t]), tuple(m1 + [0.15, -3.0, 6.3]), up)
    A = vlerp(tuple(a1 + [0, 0.12, 0]), tuple(m1), up)
    w = io_(t, CURL[0] - 0.05, CURL[1])
    c1 = np.array([0.0, CY - 0.75, 0.12])
    E, A = vlerp(E, tuple(c1 + [0.10, -2.5, 9.5]), w), vlerp(A, tuple(c1), w)
    f, ro = mix(40, 44, up), mix(-7.0, -1.0, up) * (1 - w)
    v = io_(t, *DIVE)
    if v > 0:  # первая фотография ровно во весь кадр
        d = CW / 2 / math.tan(rad_(22))
        z = 0.152
        E, A = vlerp(E, (CX[0], CY - 0.001, z + d), v), vlerp(A, (CX[0], CY, z), v)
    sh = shake(t, [(HIT, 0.30, 5.5)])
    if n > 0:  # удар: кадр дёрнулся вперёд и качнулся, потом тихо подъезжает
        f -= 4.5 * exp(-n * 13) * (1 - w)
        ro += 2.2 * sin(n * 30) * exp(-n * 8) * (1 - w)
        E = np.asarray(E) + np.array([0.04, 0.10, -0.62]) * io_(t, HIT + 0.10, CURL[0] + 0.45) * (1 - w)
    if up < 1:  # у пера резко, дальше бумага и город мягкие
        kino.focus(E, (*D["at"](k), Z1), near=0.35, far=0.34 + 3 * up, rf=15 * (1 - up), rn=16 * (1 - up), k=0.55)
    kino.look(vin=0.34 * (1 - v) + 0.26 * v, con=0.20 * (1 - v) + 0.16 * v, warm=0.02 * (1 - v))
    return D["pl"], X, (np.asarray(E) + sh * 0.5, np.asarray(A) + sh, f, ro * (1 - v)), ((0, 0, 0), 11.0), None


s1.build = init
SHOTS = [(s1, 0.0, None)]
DUR = NX
import baza

TITLES = [(q, min(e, DUR)) for q, e in baza.TITLES if q[0][1] < DUR - 0.1]
TITLES[0] = ([(TITLES[0][0][0][0], 0.0)] + list(TITLES[0][0][1:]), TITLES[0][1])  # титр стоит с первого кадра: это обложка

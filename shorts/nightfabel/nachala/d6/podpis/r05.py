"""К10–К12: ты идёшь к сцене с презентацией → на экране бегемоты → зал ржёт → босс из Парижа кивает → «КРЕДИТ ОДОБРЕН» и твоя подпись."""
from listy import *
from listy import _K
from poza import FING
import r01
import rooms

T10 = at("Ради него") - 0.06
TSW = at("но диск подменили") - 0.05
T11 = at("вместо посёлка") - 0.05
GL = at("посёлка на экране") + 0.10
T11b = at("Они делают") - 0.06
T3 = at("третьего")
T12 = at("Зал ржёт") - 0.06
T12b = at("но ты уговариваешь") - 0.04
NOD = at("босса") + 0.12
T12c = at("и кредит дают") - 0.05
OK_ = at("дают под") + 0.02
SGN = (at("твою подпись") - 0.04, at("подпись. Вечером") + 0.52)
T13 = at("Вечером ты") - 0.05
p6.GL, p6.T2, p6.T3, p6.OK_ = GL, GL + 0.12, T3, OK_
FING["thumb"] = [(-16, 0, 0), (76, 88, 52), (80, 90, 54), (82, 90, 54), (82, 88, 52), 0]
SILM = mat2("2a2a5e", "15153a", "0a0a20", "04040c", "ff9ad0", "3a3a80", hard=0, line=0.5, hiw=1.0)
FLAG = [F_K(q, 0.4) for q in (("4a7af0", "2a50c0", "142a6c", "0a1030", "c0d8ff", "4a6ad0"), ("ffffff", "e8ecf8", "96a2ce", "2c3560", "ffffff", "b8c8f0"), ("ff5a64", "d8283c", "6c1430", "2a0816", "ffc0c0", "c04a5c"))]
SC = p6.SC


# ------------------------------------------------------------ люди в зале
def person(name, key, fn, e=None, gz=(0, 0), lod=0.0):
    """Сетка человека в позе fn(m); запоминается: одинаковых поз в зале много."""
    k = ("prs", name, key, lod)
    if k not in _K:
        m = kto(name, 1 if name in WHO else 0)
        g = m.mesh(atlas(), fn(m), e, gz)
        _K[k] = thin(g, lod) if lod else g
    return _K[k]


NP = 10


def laugh(m, ty, j):
    s, c = sin(2 * pi * j / NP), abs(sin(pi * j / NP))
    if ty == 0:  # откинулся, держится за живот
        return seated(m, lean=-9 + 5 * s, head=(4 * s, -15 + 6 * s, 4), L=dict(w=(-0.05, 0.245, 0.80 + 0.012 * s), el=(-1, -0.3, 0), hand="flat", dir_=(1, 0.1, 0.1), palm=(0, -1, 0)), R=dict(w=(0.08, 0.235, 0.88 + 0.012 * s), el=(1, -0.3, 0), hand="flat", dir_=(-1, 0.1, 0.05), palm=(0, -1, 0)))
    if ty == 1:  # согнулся, бьёт себя по колену
        return seated(m, lean=24 + 7 * s, head=(-6, -20 + 6 * s, -6), R=dict(w=(0.17, 0.44, 0.685 + 0.17 * max(0, s)), el=(1, -0.4, 0.4), hand="flat", dir_=(0, 1, -0.2 + 0.5 * max(0, s)), palm=(0, 0, -1)))
    if ty == 2:  # показывает пальцем на экран
        return seated(m, lean=3 + 5 * s, head=(-3, -13 + 5 * s, 5 * s), R=dict(w=(0.17, 0.56, 1.32 + 0.025 * s), el=(1, -0.5, -0.8), hand="point", dir_=(-0.05, 1, 0.42), palm=(-1, 0, -0.2)))
    return seated(m, lean=6 + 8 * s, head=(8, -6 + 9 * s, -9), L=dict(w=(-0.05, 0.27, 1.12 + 0.02 * s), el=(-1, -0.2, -0.6), hand="flat", dir_=(0.75, 0.0, 0.65), palm=(0.1, -1, 0)))  # закрывает рот


LAF = lambda j: dict(open=round(0.55 + 0.38 * abs(sin(pi * j / NP * 2)), 1), smile=0.95, squint=0.75, browup=0.3)


def cheer(m, j):
    s = sin(2 * pi * j / 6)
    a = lambda sg: dict(w=(sg * (0.30 + 0.05 * s * sg), 0.12, 1.66 + 0.04 * s), el=(sg, -0.2, 0.2), hand="wide" if sg > 0 else "fist", dir_=(sg * 0.15, 0.1, 1), palm=(0, 1, 0))
    return seated(m, lean=-2, head=(0, -12, 0), L=a(-1), R=a(1))


def clap(m, j):
    o = 0.5 + 0.5 * cos(2 * pi * j / 6)
    a = lambda sg: dict(w=(sg * (0.035 + 0.10 * o), 0.34, 0.98 + 0.01 * sg), el=(sg, -0.4, -0.5), hand="flat", dir_=(-sg * 0.22, 0.75, 0.65), palm=(-sg, 0, 0))
    return seated(m, lean=3, head=(0, -7, 0), L=a(-1), R=a(1))


ROWS = [["n7", "n5", "n2", "boss", "shef", "n4"], ["n8", "n3", "n9", "n1", "n6", "n7"], ["n6", "n4", "n1", "n5", "n2", "n8"], ["n2", "n8", "n6", "n3", "n9", "n5"], ["n5", "n9", "n7", "n4", "n1", "n3"]]
XS = (-3.15, -2.15, -1.15, 1.15, 2.15, 3.15)
TYP = [[2, 1, 0, 9, 3, 0], [0, 2, 3, 1, 0, 2], [1, 3, 2, 0, 1, 3], [0, 1, 2, 3, 2, 0], [3, 0, 1, 2, 0, 1]]


def seat_():
    if "seat5" not in _K:
        g = Geo()
        rooms.pillow(g, (0.62, 0.16, 0.86), p6.SEAT, T_(0, 0, 0.62), 4.4)
        rooms.pillow(g, (0.60, 0.55, 0.16), p6.SEAT, T_(0, 0.28, 0.40), 4.0)
        for s in (-1, 1):
            g.box((s * 0.35, 0.24, 0.60), (0.07, 0.46, 0.06), V5.MAHS, ch=0.015)
        _K["seat5"] = g.done()
    return _K["seat5"]


def crowd(X, t, mode, rows=(0, 1, 2), k=1.0, lod=0.0, skip=(), side=0, step=0.10):
    """Зал лицом к сцене. mode: сидит, ржёт, хлопает, ура; k — какая доля так делает; side — только одна половина."""
    q = rnd(31)
    for r in range(5):
        for i, x in enumerate(XS):
            dx, dy, o, w, th = q.uniform(-0.05, 0.05), q.uniform(-0.05, 0.05), q.random(), q.uniform(1.9, 2.7), q.random()
            if r not in rows or (side and x * side < 0):
                continue
            nm = ROWS[r][i]
            y = -4.6 - 1.25 * r + dy
            z = step * r
            X.add(seat_(), T_(x + dx, y - 0.20, z))
            if nm in skip and r == 0:
                continue
            M = T_(x + dx, y - 0.02, z) @ R_("z", 3 * sin(9 * o) + (5 if x < 0 else -5) * -1)
            l = lod if (r > 0 or lod > 0.01) else lod
            md = mode if th < k and not (nm in ("boss", "shef") and r == 0 and mode == "ржёт") else "сидит"
            if nm == "shef" and r == 0 and mode == "ржёт":
                g = person(nm, "лоб", lambda m: seated(m, lean=16, head=(0, 26, 0), R=dict(w=(0.03, 0.26, 1.18), el=(1, 0, -0.5), hand="flat", dir_=(-0.8, 0.1, 0.55), palm=(0, -1, 0))), dict(lid=0.9, browin=0.6), lod=l)
            elif md == "ржёт":
                j = int((t * w + o) * NP) % NP
                g = person(nm, (md, TYP[r][i] % 4, j), lambda m: laugh(m, TYP[r][i] % 4, j), LAF(j), lod=l)
            elif md == "хлопает":
                j = int((t * w * 1.5 + o) * 6) % 6
                g = person(nm, (md, j), lambda m: clap(m, j), dict(smile=0.5), lod=l)
            elif md == "ура":
                j = int((t * w + o) * 6) % 6
                g = person(nm, (md, j), lambda m: cheer(m, j), dict(smile=0.9, open=0.6), lod=l)
            else:
                j = int(o * 3)
                g = person(nm, ("сидит", j), lambda m: seated(m, lean=2 + 3 * j, head=(6 * (j - 1), -5, 3 * (j - 1))), dict(press=0.2), lod=l)
            X.add(g, M)


# ------------------------------------------------------------ зал и экран
def hallpl():
    if "hall5" not in _K:
        atlas()
        _K["hall5"] = kab.place((-0.15, -0.55, 0.82), fog=(70, 40, 60, 60.0, 260.0, 0.2, 40.0))
    return _K["hall5"]


def col_(t):
    g, ok = io_(t, GL, GL + 0.2), io_(t, OK_, OK_ + 0.12)
    return cmix(cmix("ffc890", "ff6ab0", g), "5affa4", ok)


def hallr(t, v):
    X = Heap()
    X.add(p6.room6())
    c = col_(t)
    X.light((0, -2.2, 6.2), c, 15.0, 0.95)
    X.light((0, -6.0, 3.0), c, 8.0, 0.5)
    return hallpl(), X, v, ((0, -6, 3), 14.0)


def art(c, t):
    fn = (lambda q: gippo.love(q, t, GL + 0.12, T3)) if t >= GL + 0.11 else p6.slide
    gippo.glitch(c, fn, t, GL)
    if t >= OK_ - 0.02:
        W0, H0 = p6.SW_, p6.SH_
        n = t - OK_
        c.drawRect(skia.Rect.MakeWH(W0, H0), pt("1c9c64", 0.80 * io_(n, 0, 0.12)))
        k = 1 + 1.6 * (1 - cl(n / 0.13)) ** 2
        c.save()
        c.translate(W0 / 2, 350), c.rotate(-6), c.scale(k, k)
        c.drawPath(rr(-395, -170, 790, 340, 40), pt("0c4a34", 0.55, blur=18))
        c.drawPath(rr(-395, -178, 790, 340, 40), pt("f4fff6"))
        c.drawPath(rr(-373, -156, 746, 296, 28), pt("12a05c", 1, 18))
        lab(c, "КРЕДИТ", 0, -76, 78, BLACK(), pt("0f8a50"))
        lab(c, "ОДОБРЕН", 0, 48, 118 * min(1, 660 / lwid("ОДОБРЕН", 118, BLACK())), BLACK(), pt("0f8a50"))
        c.restore()
        b = back(t, OK_ + 0.10, OK_ + 0.34, 1.4)  # бумажная полоса с подписью
        if b > 0.02:
            c.save()
            c.translate(W0 / 2, 740 + 300 * (1 - b)), c.rotate(2)
            c.drawPath(rr(-360, -110, 720, 230, 14), pt("0c4a34", 0.5, blur=14))
            c.drawPath(rr(-360, -118, 720, 230, 14), pt("fffdf6"))
            lab(c, "ТВОЯ ПОДПИСЬ", -150, 78, 27, SANSB(), pt("8a90b0"))
            c.drawLine(-310, 40, 310, 40, pt("8a90b0", 1, 4))
            s = cl((t - SGN[0]) / (SGN[1] - SGN[0]))
            P = np.array(r01.SIG)
            P = kit.curve([((a - 2.35) * 112, 26 - y * 92) for a, y in P])
            ms = skia.PathMeasure(P, False)
            d = skia.Path()
            ms.getSegment(0, ms.getLength() * s, d, True)
            c.drawPath(d, pt("2438b4", 1, 6.5, cap=1))
            c.restore()
    c.drawRect(skia.Rect.MakeWH(p6.SW_, p6.SH_), pt(sh=lin(0, 0, p6.SW_, p6.SH_, [p6.C_("ffffff", 0.10), p6.C_("ffffff", 0.0), p6.C_("ffffff", 0.0)], [0, 0.45, 1])))


SANSB = lambda: BLACK()


def screen(c, v, t):
    x, z, w, h = SC
    k = c.getTotalMatrix().getScaleX()
    view = go.View(*v[:3], int(round(W * k)), int(round(H * k)), v[3])
    P = [(x, -0.035, z), (x + w, -0.035, z), (x + w, -0.035, z + h), (x, -0.035, z + h)]
    V5.pic(c, view, k, P, p6.SW_, p6.SH_, lambda q: art(q, t), rr(0, 0, p6.SW_, p6.SH_, 4))
    y0 = -2.25
    c.saveLayer(None, skia.Paint(Alphaf=0.22, ImageFilter=skia.ImageFilters.Blur(10, 16)))
    V5.pic(c, view, k, [(x, y0, 0.93), (x + w, y0, 0.93), (x + w, -0.05, 0.93), (x, -0.05, 0.93)], p6.SW_, 200, lambda q: q.drawRect(skia.Rect.MakeWH(p6.SW_, 200), pt(col_(t))))
    c.restore()


def hall(t, E, a, fov, fill_, sh=(), mid=((0, -6.5, 1.0), 6.5), key=61, roll=0.0):
    s = shake(t, sh)
    v = (np.asarray(E, "f8") + s, np.asarray(a, "f8") + s * 0.7, fov, roll)
    N_ = Heap()
    fill_(N_)
    c = col_(t)
    N_.light((0, -1.6, 4.6), c, 12.0, 1.35)
    N_.light((0, -13.0, 6.0), "8fa0ff", 13.0, 0.40)
    return [Far(hallr(t, v), soft=0.0, over=lambda q: screen(q, v, t)), Near((hallpl(), N_, v, mid), line=0.02, key=key)], v


def speaker(t, j=None):
    """Ты на сцене против экрана: тёмная фигура, говорит руками."""
    m = kto("max")
    u = Q_(t * 1.35, 12)
    s, c = sin(u * 4.1), sin(u * 5.7 + 1)
    p = stand(m, L=dict(w=(-0.34 - 0.05 * c, 0.30, 1.16 + 0.10 * c), el=(-1, -0.6, -0.5), hand="flat", dir_=(-0.4, 0.9, 0.3), palm=(0.1, 0.1, 1)), R=dict(w=(0.44 + 0.10 * s, 0.20, 1.34 + 0.16 * s), el=(1, -0.4, -0.6), hand="flat", dir_=(0.7, 0.3, 0.6), palm=(-0.2, 0.6, 0.6)), head=(8 * s, -2, 3 * c), spine=(3, 2 * s, 5 * s), gap=0.05)
    return m.mesh(atlas(), p, None, key=("оратор", u))


def s10a(t):
    """Ты идёшь по проходу к сцене, на экране слайд с посёлком."""
    m = kto("max")
    u = (t - T10) / (TSW - T10)
    y = -13.2 + 1.45 * (t - T10) * 1.28
    ph = (y + 13.2) / 1.45 + 0.1

    def fill_(N_):
        crowd(N_, t, "хлопает", rows=(0, 1, 2, 3, 4), k=0.8, lod=0.013)
        p = shag(m, ph, R=dict(w=(0.24, 0.10, 0.84), el=(0.4, -1, 0), hand="hook", dir_=(0, 0.1, -1), palm=(-1, 0, 0)))
        N_.add(m.mesh(atlas(), p, None), T_(0, y, 0))
        w = joint(m, "R", 2, 2)
        N_.add(V5.folderm(atlas()), T_(0, y, 0) @ T_(w[0] + 0.015, w[1] + 0.02, w[2] - 0.12) @ R_("y", 90) @ R_("x", 0) @ R_("z", 90))
        N_.light((0, y + 0.4, 4.2), "fff0d0", 3.4, 1.5, (0, -0.1, -1), 0.80)
        N_.light((0, y - 2.0, 2.4), "8fb0ff", 3.2, 0.55)

    E = (mix(0.62, 0.16, io_(u, 0, 1)), y - mix(2.05, 2.5, u), mix(1.02, 1.30, u))
    L, v = hall(t, E, (0.0, y + 4, mix(2.15, 2.75, u)), 52, fill_, mid=((0, y + 1.5, 1.0), 6.0))
    L[0].r[1].light((-3, -5, 9), "ffe8c0", 14, 0.5)
    return L


def s11a(t):
    """Над головами зала: слайд рвётся, на экране двое бегемотов, а ты всё рассказываешь."""
    w = cl((t - T11) / (T11b - T11))

    def fill_(N_):
        crowd(N_, t, "ржёт" if t > GL + 0.75 else "сидит", rows=(0, 1, 2), k=cl((t - GL - 0.75) / 0.9), lod=0.013)
        N_.add(speaker(t), T_(0.0, -1.5, 0.9) @ R_("z", 180), SILM)

    return hall(t, (mix(-0.7, -0.1, w), mix(-11.3, -9.7, io_(w, 0, 1)), mix(2.05, 2.2, w)), (0, 0, mix(3.75, 4.15, w)), 50, fill_, sh=[(GL, 0.10, 4.0)])[0]


def s11b(t):
    """Ближе: облако сердец и третий."""
    w = cl((t - T11b) / (T12 - T11b))
    k = io_(t, T3, T3 + 0.14)

    def fill_(N_):
        crowd(N_, t, "ржёт", rows=(0, 1), lod=0.013)
        N_.add(speaker(t), T_(0.0, -1.5, 0.9) @ R_("z", 180), SILM)

    return hall(t, (0.35, mix(-8.9, -8.3, w) + 0.4 * k, 2.15), (0.05, 0, 4.15), 55 - 2.5 * k, fill_, sh=[(T3, 0.12, 4.0)])[0]


HA = [(T12 + 0.02, -3.2, 0.75, "ХА-ХА!", -10), (T12 + 0.18, -1.4, 1.05, "АХ-ХА!", 9), (T12 + 0.34, -2.4, 1.50, "ХА-ХА-ХА!", -4)]


STEP = 0.34
WOOD = mat2("a04a5a", "6e2a48", "2c1030", "12061a", "d88a8c", "8a3c5c", hard=0, line=0.5, hiw=0.5)
DOORM = mat2("f0a860", "c87838", "6a2c34", "2c1018", "ffe0a8", "d08848", hard=0, line=0.6, hiw=0.6)
EXIT, BEAMW = lum("5affa4", 1.0), lum("fff0d0", 1.0)


def back_():
    """Задняя стена зала: ступени под рядами, деревянные рейки, двери, окошко проектора."""
    if "back5" not in _K:
        g = Geo()
        for r in range(1, 6):
            y = -4.6 - 1.25 * r
            g.box((0, y - 0.35, STEP * r / 2 - 0.01), (18.0, 1.25, STEP * r), p6.STG)
            for s in range(30):
                g.box((-8.7 + 0.6 * s, y + 0.283, STEP * r - 0.035), (0.34, 0.012, 0.022), p6.LEDW)
        Y = -12.3
        g.box((0, Y - 0.1, 6.0), (18.2, 0.2, 12.0), WOOD)
        for i in range(46):
            x = -9.0 + 0.4 * i
            g.box((x, Y + 0.05, 6.0), (0.13, 0.12, 12.0), WOOD, ch=0.02)
        for s in (-1, 1):
            g.box((s * 5.2, Y + 0.12, 3.05), (2.0, 0.14, 2.7), DOORM, ch=0.03)
            g.box((s * 5.2, Y + 0.20, 3.05), (0.05, 0.03, 2.6), WOOD)
            for q in (-1, 1):
                g.tube([(s * 5.2 + q * 0.14, Y + 0.24, 2.5), (s * 5.2 + q * 0.14, Y + 0.24, 3.4)], 0.03, V5.BRS, 8)
            g.box((s * 5.2, Y + 0.16, 4.72), (0.95, 0.10, 0.34), EXIT, ch=0.02)
        g.box((0, Y + 0.10, 5.6), (3.4, 0.24, 1.5), p6.SCRB, ch=0.05)
        g.box((0, Y + 0.23, 5.6), (2.9, 0.03, 1.05), lum("ffc070", 0.35))
        g.lathe([(0.26, 0), (0.26, 0.10), (0.20, 0.12), (0, 0.10)], p6.SCRB, T_(0.35, Y + 0.22, 5.55) @ R_("x", -90), 24)
        g.lathe([(0.17, 0), (0, 0.01)], BEAMW, T_(0.35, Y + 0.345, 5.55) @ R_("x", -90), 24)
        _K["back5"] = g.done()
    return _K["back5"]


def near_():
    """Пол и первая ступень под ближними рядами: на них ложатся тени."""
    if "near5" not in _K:
        g = Geo()
        tiles(g, (-9, -5.55, 0.0), (1, 0, 0), (0, 1, 0), 18, 3.4, p6.FLH, 18, 4)
        y = -4.6 - 1.25
        g.box((0, y - 0.33, STEP / 2 - 0.01), (18.0, 1.25, STEP), p6.STG)
        for s in range(30):
            g.box((-8.7 + 0.6 * s, y + 0.303, STEP - 0.035), (0.34, 0.012, 0.022), p6.LEDW)
        _K["near5"] = g.done()
    return _K["near5"]


def beam(c, v, t):
    """Луч проектора над головами: из окошка к экрану."""
    k = c.getTotalMatrix().getScaleX()
    view = go.View(*v[:3], int(round(W * k)), int(round(H * k)), v[3])
    P = [(0.35, -11.95, 5.55), (-2.4, -3.2, 5.0), (-2.4, -3.2, 9.0), (2.8, -3.2, 9.0), (2.8, -3.2, 5.0)]
    x, y, d = V5.p2(view, k, np.array(P))
    if min(d) < 0.1:
        return
    col = col_(t)
    for i, a in ((1, 2), (2, 3), (3, 4), (4, 1)):
        g_ = skia.GradientShader.MakeRadial((float(x[0]), float(y[0])), float(max(np.hypot(x[1:] - x[0], y[1:] - y[0]))) + 1, [p6.C_(col, 0.40), 0x00000000])
        c.drawPath(kit.poly([(float(x[j]), float(y[j])) for j in (0, i, a)]), skia.Paint(AntiAlias=True, Shader=g_, BlendMode=skia.BlendMode.kPlus))


def front(t, v, X, mid, key, far_soft=2.0, mode="ржёт"):
    """Зал, если смотреть со сцены: ряды ступенями, задняя стена, луч проектора."""
    B = Heap()
    B.add(p6.room6()).add(back_())
    c = col_(t)
    B.light((0, -7.0, 4.6), c, 9.0, 0.55)
    B.light((-5.2, -11.0, 3.4), "ffc080", 4.0, 0.8)
    B.light((5.2, -11.0, 3.4), "ffc080", 4.0, 0.8)
    crowd(B, t, mode, rows=(2, 3, 4), lod=0.013, step=STEP)
    X.add(near_())
    return [Far((hallpl(), B, v, ((0, -8, 2), 10.0)), soft=far_soft), Near((pl12(), X, v, mid), line=0.012, key=key), lambda q: beam(q, v, t)]


def pl12():
    if "pl12" not in _K:
        atlas()
        _K["pl12"] = kab.place((0.64, 0.46, 0.62), fog=(70, 40, 60, 60.0, 260.0, 0.2, 40.0))
    return _K["pl12"]


def s12a(t):
    """Лица: зал ржёт."""
    X = Heap()
    crowd(X, t, "ржёт", rows=(0, 1), side=-1, step=STEP)
    X.light((-0.4, -2.6, 2.6), col_(t), 4.0, 0.45)
    w = cl((t - T12) / (T12b - T12))
    s = shake(t, [(T12, 0.03, 9)])
    v = (np.array([mix(-1.75, -1.95, w), mix(-1.75, -2.10, w), 1.95]) + s, np.array([-2.15, -5.2, 1.12]) + s, 44, -3.0 + 2 * w)

    def ha(c):
        k = c.getTotalMatrix().getScaleX()
        view = go.View(*v[:3], int(round(W * k)), int(round(H * k)), v[3])
        for a, x, dz, s_, d in HA:
            u = t - a
            if u <= 0:
                continue
            X_, Y_, D_ = V5.p2(view, k, (x, -4.7, 1.62 + dz + 0.30 * u))
            g = max(0.02, back(u, 0, 0.18, 2.2))
            c.save()
            b = lwid(s_, 84, BLACK()) / 2 + 40
            c.translate(cl(float(X_), b, 1080 - b), max(150.0, float(Y_))), c.rotate(d + 5 * sin(t * 31 + d)), c.scale(g, g)
            for p in (pt("2a1238", 1, 24), pt("ffe14a")):
                if p.getStrokeWidth() > 0:
                    p.setStyle(skia.Paint.kStrokeAndFill_Style), p.setStrokeJoin(skia.Paint.kRound_Join)
                lab(c, s_, 0, 0, 84, BLACK(), p)
            c.restore()

    return front(t, v, X, ((-2.1, -5.2, 0.9), 2.7), 65) + [ha]


def flag_(t):
    g = Geo()
    g.lathe([(0.035, 0), (0.035, 0.008), (0.006, 0.014), (0.004, 0.30), (0.007, 0.306), (0, 0.312)], V5.BRS, None, 14)
    n = 12
    for i in range(3):
        for j in range(n // 3):
            a, b = (i * n // 3 + j) / n, (i * n // 3 + j + 1) / n
            f = lambda u: 0.016 * u * sin(u * 7 - t * 5)
            P = [(0.004 + 0.20 * a, f(a), 0.165), (0.004 + 0.20 * b, f(b), 0.165), (0.004 + 0.20 * b, f(b), 0.298), (0.004 + 0.20 * a, f(a), 0.298)]
            g.face(P, FLAG[i]), g.face(P[::-1], FLAG[i])
    return g.done()


def s12b(t):
    """Ты стоишь над боссом из Парижа с папкой посёлка, он каменный… кивает и поднимает палец."""
    X = Heap()
    crowd(X, t, "ржёт" if t < NOD - 0.1 else "хлопает", rows=(0, 1), side=1, skip=("boss",), step=STEP)
    m = kto("boss")
    M = T_(1.15, -4.62, 0) @ R_("z", 4)
    k = Q_(io_(t, NOD, NOD + 0.30), 20)
    nod = sin(pi * cl((t - NOD + 0.12) / 0.46)) * 14
    ls = Q_(sin(t * 2.3), 6)
    z = io_(t, NOD - 0.55, NOD + 0.10)
    w = cl((t - T12b) / (T12c - T12b))
    E = vlerp((mix(0.62, 0.72, w), -1.15, 2.02), (0.95, -2.72, 1.50), z)
    a = vlerp((1.42, -4.4, 1.12), (1.13, -4.6, 1.02), z)
    p = seated(m, lean=1 + 4 * k, head=(0, 0, 0))
    if k > 0:
        h_ = p.at("wrist.R")
        p.arm("R", vlerp(h_, (0.24, 0.40, 1.12), k), el=(1, -0.5, -0.2 - 0.4 * k), hand="thumb" if k > 0.45 else "relax", dir_=vlerp((-0.15, 1, -0.10), (-0.75, 0.6, 0.0), k), palm=vlerp((0, 0, -1), (-0.2, -1.0, 0.0), k))
    see = own(M, vlerp((1.95, -3.3, 1.62), (0.95, -2.6, 1.46), z))
    p.look(see, 0.92, roll=-3 + 2 * ls)
    p.head(0, nod, 0)
    e = dict(press=0.5 * (1 - k), browL=0.8 * (1 - k), browdn=0.45 * (1 - k), smile=0.8 * k, lid=0.22)
    X.add(m.mesh(atlas(), p, e, (0, 0)), M)
    X.add(flag_(t), T_(0.80, -4.52, 0.63) @ R_("z", 184))
    # ты сбоку: папка с посёлком в руке, вторая рука объясняет
    q = kto("max")
    s, c = sin(t * 7.1), sin(t * 5.3 + 1)
    MM = T_(2.02, -3.42, 0) @ R_("z", 146)
    P_ = stand(q, L=dict(w=(-0.10, 0.44, 1.16 + 0.015 * c), el=(-1, -0.6, -0.7), hand="hold", dir_=(0.55, 0.85, 0.12), palm=(0.1, 0.0, 1)), R=dict(w=(0.36 + 0.05 * s, 0.34, 1.22 + 0.09 * s), el=(1, -0.6, -0.5), hand="flat", dir_=(0.05, 0.85, 0.5), palm=(-0.5, 0.1, 0.9)), head=(6 + 3 * c, 7, 3 * s), spine=(8, 0, 4 * s))
    X.add(q.mesh(atlas(), P_, None), MM)
    tp = tip(q, "L", 2)
    X.add(V5.folderm(atlas()), MM @ T_(tp[0] + 0.03, tp[1] + 0.06, tp[2] + 0.05) @ R_("z", 20) @ R_("x", 58))
    X.light((1.2, -2.2, 3.2), col_(t), 3.6, 0.40)
    v = (E, a, mix(47, 44, z), 0.0)
    return front(t, v, X, ((1.5, -4.4, 0.9), 2.4), 66, mode="ржёт" if t < NOD - 0.1 else "хлопает")


def s12c(t):
    """Экран: «КРЕДИТ ОДОБРЕН», под ним сама ложится твоя подпись; зал вскочил, конфетти."""
    w = cl((t - T12c) / (T13 - T12c))

    def fill_(N_):
        crowd(N_, t, "ура" if t > OK_ + 0.08 else "хлопает", rows=(0, 1, 2), k=0.85, lod=0.013)
        p6.confetti(N_, t)
        m = kto("max")
        up = Q_(io_(t, OK_ + 0.05, OK_ + 0.35), 12)
        a = lambda sg: dict(w=vlerp((sg * 0.30, 0.10, 0.95), (sg * 0.62, 0.06, 1.66), up), el=(sg, -0.6, -0.6 + 0.5 * up), hand="flat", dir_=vlerp((0, 0.4, -1), (sg * 0.6, 0.1, 0.8), up), palm=vlerp((-sg, 0, 0), (-sg * 0.2, 0.9, 0.3), up))
        N_.add(m.mesh(atlas(), stand(m, L=a(-1), R=a(1), head=(0, -6 * up, 0), gap=0.06), None, key=("ура", up)), T_(0.0, -1.5, 0.9) @ R_("z", 180), SILM)

    return hall(t, (mix(0.5, 0.1, w), mix(-10.6, -9.6, w), mix(2.4, 2.25, w)), (0, 0, mix(3.9, 4.25, w)), 50, fill_, sh=[(OK_ + 0.06, 0.20, 5.0)])[0]


def build():
    p6.build(), p6.room6(), seat_()
    for k in list(WHO) + CROWD:
        kto(k, 1 if k in WHO else 0)


for f_ in (s10a, s11a, s11b, s12a, s12b, s12c):
    f_.build = build
SHOTS = [(s10a, T10, None), (s11a, T11, None), (s11b, T11b, None), (s12a, T12, None), (s12b, T12b, None), (s12c, T12c, ("рывок", 0, 30, 0.12))]
DUR = T13

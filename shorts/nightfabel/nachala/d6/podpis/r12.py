"""К39–К43: пустое место Вадима → сумка едет к Лёше → реанимация → Юля толкает в бак → мусоровоз → «Давит!» и «дышите глубже»."""
from listy import *
from listy import _K
import mixkit as MX
import night, rooms, wheels
import sumka as SU
import dengi as DE
import palata as PA
import musor as Mu
import n2
import r03, r05, r07, r08, r09, r10, r11
from r08 import phone8, STEEL
from r10 import bagpl, vin

T39 = r11.T39
T39b = at("и ты везёшь") - 0.05
T40 = at("Но он в реанимации") - 0.06
T40b = at("и уже не проснётся") - 0.05
OFF40 = at("не проснётся") + 0.10  # ночник погас
T41 = at("Остаётся одна") - 0.08
TURN41 = at("одна Юля") + 0.05
SAY41 = (at("твоё место на помойке") - 0.06, to("твоё место на помойке") - 0.15)
SHOVE = at("помойке. Там") + 0.12  # ладони толкнули
T42 = at("Там ты и") - 0.05
LID = at("засыпаешь, а") + 0.42  # крышка захлопнулась
T42b = at("а просыпаешься") - 0.03
T43 = at("Ты кричишь") - 0.06
HELP, PRESSX, CALM43 = at("Помогите! Давит"), at("Давит!» А"), at("Дышите глубже")
T44 = at("И тут звонит") - 0.06


# ------------------------------------------------------------ рисунки
def platev(c):
    """Табличка «ВАДИМ» на рабочем месте."""
    w, h = 46, 11
    c.drawRect(skia.Rect.MakeWH(w, h), pt(sh=lin(0, 0, 0, h, ["ffe6a0", "e0a63c"])))
    c.drawPath(rr(1.1, 1.1, w - 2.2, h - 2.2, 1.0), pt("7a4a1c", 1, 0.45))
    lab(c, "ВАДИМ", w / 2, h / 2, 6.6, BLACK(), pt("3a2014"))


def taglesha(c):
    """Та же карточка: «ВАДИМУ» зачёркнуто, поверх — «ЛЁШЕ»."""
    w, h = 30, 14
    c.drawRect(skia.Rect.MakeWH(w, h), pt("fffaf0"))
    c.drawRect(skia.Rect.MakeXYWH(0.7, 0.7, w - 1.4, h - 1.4), pt("e0303c", 1, 0.6))
    lab(c, "ВАДИМУ", w / 2, 3.5, 3.6, BLACK(), pt("1b1838", 0.45))
    c.drawPath(kit.curve([(6.2, 3.9), (12, 3.2), (18, 3.9), (24, 3.1)]), pt("e0303c", 1, 0.75, cap=1))
    lab(c, "ЛЁШЕ", w / 2, 9.0, 6.6, BLACK(), pt("1b1838"))


POST = ("ЗЕМЛЯ|НЕ ПОМОЙКА", "ПОД НАМИ|ХИМИЯ", "НЕТ|ПОСЁЛКУ")
POSTC = (("fff6e4", "1b2350", "e0303c"), ("ffd23c", "23202e", "23202e"), ("ffffff", "c8202c", "1b2350"))


def placard(i):
    """Плакат 62×44."""

    def f(c):
        w, h = 62, 44
        bg, a, b = POSTC[i]
        c.drawRect(skia.Rect.MakeWH(w, h), pt(bg))
        c.drawPath(rr(1.6, 1.6, w - 3.2, h - 3.2, 1.6), pt(b, 1, 0.9))
        s = POST[i].split("|")
        for j, q in enumerate(s):
            z = min(15.0, 15.0 * (w - 8) / lwid(q, 15.0, BLACK()))
            lab(c, q, w / 2, 13.5 + 17.5 * j, z, BLACK(), pt((a, b)[j]))

    return f


def draw12(tx):
    tx.add("platev", 46, 11, platev, 20)
    for i in range(3):
        tx.add(f"post{i}", 62, 44, placard(i), 9)


V5.EXTRA5.append(draw12)


# ------------------------------------------------------------ пустое место Вадима
CH39 = np.array([1.24, 3.95])


def typist(X, t, D, nm, s, y):
    m = D["folk"][nm]
    M = T_(s * 0.99, y, 0) @ R_("z", 90 if s > 0 else -90)
    X.add(D["hall"]["chair"], M @ T_(0, 0.74, 0))
    u = Q_(t * 1.1 + y, 6)
    f = Q_(sin(t * 23 + y * 3), 2) * 0.008
    p = seated(m, lean=10, head=(3 * sin(u), 16, 0), L=dict(w=(-0.09, 0.40, 0.80 + f), el=(-1, -0.6, -0.3), hand="relax", dir_=(0.2, 1, -0.12), palm=(0, 0, -1)), R=dict(w=(0.09, 0.40, 0.80 - f), el=(1, -0.6, -0.3), hand="relax", dir_=(-0.2, 1, -0.12), palm=(0, 0, -1)))
    X.add(m.mesh(D["tx5"], p, None, (0, -14), key=("ноут", y, u, f)), M)
    X.add(D["lap"], M @ T_(0, 0.52, 0.762))


def pl39():
    if "p39" not in _K:
        atlas()
        _K["p39"] = kab.place((-0.60, -0.46, 0.65), fog=(150, 170, 210, 40.0, 300.0, 0.15, 40.0))
    return _K["p39"]


def platevm():
    if "pv39" not in _K:
        g = Geo()
        w, h = 0.32, 0.0765
        quad(g, (-w / 2, -0.024, 0.004), (1, 0, 0), unit((0, 0.24, 0.97)), w, h, r09.PLT30, atlas().full("platev"))
        g.prism([(-0.022, 0.0), (0.036, 0.0), (0.004, 0.079)], -w / 2 - 0.004, w / 2 + 0.004, V5.BRS, R_("z", 90))
        _K["pv39"] = g.done()
    return _K["pv39"]


def s39a(t):
    """Утро в банке: все на местах, стул Вадима пустой, на столе жужжит его телефон — «МАКС»."""
    D = r03.hall_()
    d = D["hall"]
    X = Heap()
    X.add(d["hall"]).add(D["table"])
    for nm, s, y in (("n8", 1, 2.15), ("n6", 1, 5.75), ("n4", 1, 7.6), ("n9", 1, 9.4), ("n9", -1, 7.6), ("n6", -1, 9.4)):
        typist(X, t, D, nm, s, y)
    n = t - T39
    X.add(d["chair"], T_(CH39[0], CH39[1], 0) @ R_("z", 90 + 34 - 26 * exp(-1.1 * n)) @ T_(0, 0.74, 0))
    X.light((0, 3.4, 2.6), "fff0d0", 5.5, 0.55)
    u = io_(t, T39, T39b + 0.2)
    E, a = np.array([-0.62 + 0.10 * u, 2.80 + 0.10 * u, 1.30 - 0.05 * u]), np.array([0.60, 4.02, 0.90])
    v = (E, a, mix(52, 47, u), 0.0)
    P_ = Heap()
    b = 0.5 + 0.5 * sin(n * 2 * pi / 0.9)
    j = 0.0016 * sin(t * 173) * (b > 0.25)
    A = R_("z", -45)
    PM = T_(0.10 + j + 0.018 * n, 3.36 + 0.010 * n, 0.772) @ A @ T_(0, 0, 0.060) @ R_("x", -38) @ R_("y", 2.5 * sin(t * 150) * (b > 0.25)) @ S_(1.55)
    P_.add(phone8("maxin"), PM)
    r08.rings8(P_, PM, t, T39 - 0.4, 0.8, 0.07, 0.17)
    P_.add(platevm(), T_(0.02, 3.86, 0.760) @ A @ S_(1.15))
    g = Geo()  # кружка с остывшим кофе
    P_.light((-0.4, 2.6, 1.6), "fff0d8", 1.8, 0.45)
    X.add(D["mug"], T_(0.44, 3.30, 0.760) @ R_("z", 200))
    return [Layer((D["pl5"], X, v, ((0.5, 4.2, 0.7), 3.4)), S=3072, line=0.010, key=130), Near((pl39(), P_, v, ((0.2, 3.5, 0.85), 0.4)), line=0.004, key=131), lambda c: vin(c, 0.42, 560, 860, 0.40, 1250, "0a1030")]


# ------------------------------------------------------------ сумка едет по больнице
def cart():
    """Каталка для лекарств: два поддона, стойки, колёса, ручка к нам."""
    if "cart12" not in _K:
        g = Geo()
        for z in (0.34, 0.80):
            g.box((0, 0, z), (0.52, 0.84, 0.03), STEEL, ch=0.008)
            for s in (-1, 1):
                g.tube([(s * 0.26, -0.42, z + 0.05), (s * 0.26, 0.42, z + 0.05)], 0.010, STEEL, 8)
            g.tube([(-0.26, 0.42, z + 0.05), (0.26, 0.42, z + 0.05)], 0.010, STEEL, 8)
        for s in (-1, 1):
            for k in (-1, 1):
                g.tube([(s * 0.25, k * 0.41, 0.10), (s * 0.25, k * 0.41, 0.88)], 0.014, STEEL, 10)
                g.lathe([(0.0, -0.014), (0.05, -0.014), (0.05, 0.014), (0.0, 0.014)], PA.RUBB, T_(s * 0.25, k * 0.41, 0.05) @ R_("y", 90), 20)
        g.tube([(-0.25, -0.41, 0.86), (-0.24, -0.50, 0.97), (0.24, -0.50, 0.97), (0.25, -0.41, 0.86)], 0.015, r08.PHB, 10)
        _K["cart12"] = g.done()
    return _K["cart12"]


def s39b(t):
    """Ты катишь сумку по ночному коридору, на карточке теперь «ЛЁШЕ»; лампы гаснут за спиной, впереди красная вывеска."""
    n, q = t - T39b, cl((t - T39b) / (T40 - T39b))
    y = 6.6 + 3.9 * n + 1.1 * n * n
    X = Heap()
    d = r08.hall8(X, t, 0.95, [1 - io_(t, T39b + 0.10 + 0.34 * i, T39b + 0.22 + 0.34 * i) for i in range(5)])
    b = 0.014 * sin(n * 12.5)
    E = np.array([0.03 + 0.05 * sin(n * 6.2), y, 1.60 + abs(b)])
    a = np.array([0.0, y + 2.4, 1.00])
    v = (E, a, 60, 1.2 * sin(n * 6.2))
    C = T_(0.02 * sin(n * 5), y + 1.22, 0.0) @ R_("z", 1.6 * sin(n * 7.0))
    X.add(cart(), C)
    pl, btx = bagpl("bg12", (-0.45, -0.60, 0.70))
    B_ = Heap()
    BM = C @ T_(0, 0.02, 0.822 + 0.004 * abs(sin(n * 31))) @ R_("z", 3)
    B_.add(SU.bag(btx, 0.44), BM)
    jolt = 0.006 * abs(sin(n * 31))
    DE.pile(B_, btx, BM @ T_(0, 0, -0.012 + jolt), lambda x: 1.0, None)
    TM = BM @ T_(-0.015, -0.035, 0.232 + jolt) @ R_("z", -4) @ R_("x", 30) @ R_("y", 2)
    B_.add(r10.tagm(), TM)
    c0 = C[:3, 3]
    B_.light((0.5, c0[1] - 0.7, 1.7), "e2f4ff", 1.8, 0.45), B_.light((-0.6, c0[1] + 0.8, 1.6), "ff6a58", 1.6, 0.25 + 0.35 * q)
    d["now"].tn = d["now"].tn * 0.45 + np.array([0.50, 0.55, 0.70]) * 0.55

    def card(c):
        k = c.getTotalMatrix().getScaleX()
        view = go.View(*v[:3], int(round(W * k)), int(round(H * k)), v[3])
        P = [(TM @ np.array([x_, y_, 0.0012, 1.0]))[:3] for x_, y_ in ((-0.1175, -0.055), (0.1175, -0.055), (0.1175, 0.055), (-0.1175, 0.055))]
        MX.pic(c, view, k, P, 30, 14, taglesha)

    return [Layer((d["now"], X, v, ((0, y + 2.6, 1.1), 5.0)), line=0.012, key=132), Near((pl, B_, v, (tuple(c0 + [0, 0, 1.0]), 0.7)), S=1536, line=0.006, key=133), card, lambda c: vin(c, 0.45, 540, 900, 0.40, 1280, "050818")]


# ------------------------------------------------------------ реанимация
def frame40():
    """Стекло реанимации: рама и подоконник, проём в y = −1.62."""
    if "fr40" not in _K:
        g = Geo()
        y, x, z0, z1_ = -1.62, 0.86, 0.72, 2.62
        for s in (-1, 1):
            g.box((s * (x + 0.05), y, (z0 + z1_) / 2), (0.10, 0.12, z1_ - z0 + 0.2), PA.DFR, ch=0.012)
            g.box((s * (x + 1.10), y, 1.6), (2.0, 0.10, 3.4), PA.WUP)
        g.box((0, y, z1_ + 0.05), (2 * x + 0.2, 0.12, 0.10), PA.DFR, ch=0.012), g.box((0, y, z0 - 0.05), (2 * x + 0.3, 0.20, 0.08), PA.DFR, ch=0.015)
        g.box((0, y, z0 - 0.60), (2 * x + 0.2, 0.10, 1.05), PA.WLO), g.box((0, y, z1_ + 0.65), (2 * x + 0.2, 0.10, 1.1), PA.WUP)
        _K["fr40"] = g.done()
    return _K["fr40"]


NOSE40 = np.array([0.02, 0.575, 0.775])


def ward40(t, v, soft):
    w = 1 - 0.92 * io_(t, OFF40, OFF40 + 0.10)
    B = Heap()
    B.add(r08.ward8())
    B.light((0.98, 0.70, 1.25), "ffcf80", 3.0, 1.15 * w), B.light((-1.2, 0.5, 1.8), "7fb0ff", 2.6, 0.75)
    p = kab.place((-0.4, -0.6, 0.7), fog=(58, 88, 168, 30.0, 200.0, 0.25, 40.0))
    p.tn = np.array([0.62, 0.70, 0.92]) * (0.62 + 0.38 * w)
    X = Heap()
    X.add(r08.bed8(True)).add(r08.drip8(), T_(-0.70, 0.62, 0))
    X.ball(r08.NOSER, NOSE40, 0.036)
    X.light((0.85, 0.35, 1.35), "ffd08a", 1.7, 0.85 * w), X.light((-1.1, 0.2, 1.9), "86b4ff", 2.2, 0.70)
    q = kab.place((-0.55, -0.42, 0.72), fog=(58, 88, 168, 40.0, 300.0, 0.25, 40.0))
    q.tn = np.array([0.66, 0.74, 0.96]) * (0.55 + 0.45 * w)
    return Far((p, B, v, ((0, 0.4, 1.2), 3.4)), soft=soft), Near((q, X, v, ((0, 0.1, 0.8), 1.3)), line=0.008, key=134)


def s40a(t):
    """За стеклом «РЕАНИМАЦИЯ» — заправленная кровать, на подушке красный нос."""
    u = cl((t - T40) / (T40b - T40))
    v = (np.array([0.22 - 0.16 * u, -3.35 + 0.55 * u, 1.62 - 0.05 * u]), np.array([0.0, 0.40, 1.12]), 44, 0.0)
    F_, N_ = ward40(t, v, 1.6)
    X = Heap()
    X.add(frame40())
    X.light((0, -2.6, 2.7), "ff5a48", 2.2, 0.75), X.light((0.8, -2.8, 1.9), "dff0ff", 2.2, 0.40)
    p = kab.place((-0.35, -0.75, 0.56), fog=(58, 88, 168, 40.0, 300.0, 0.25, 40.0))
    p.tn = np.array([0.66, 0.72, 0.92])

    def glass(c):
        k = c.getTotalMatrix().getScaleX()
        view = go.View(*v[:3], int(round(W * k)), int(round(H * k)), v[3])
        y = -1.63
        Q = [np.array(q) for q in ((-0.86, y, 0.72), (0.86, y, 0.72), (0.86, y, 2.62), (-0.86, y, 2.62))]

        def art(c_):
            c_.drawRect(skia.Rect.MakeWH(172, 190), pt("9fd0ff", 0.05))
            c_.drawPath(poly([(20, 0), (58, 0), (0, 150), (0, 62)]), pt("ffffff", 0.07)), c_.drawPath(poly([(78, 0), (90, 0), (14, 190), (0, 190), (0, 184)]), pt("ffffff", 0.05))
            c_.drawRect(skia.Rect.MakeXYWH(0, 40, 172, 17), pt("d3202e", 0.92))
            c_.drawRect(skia.Rect.MakeXYWH(0, 41.2, 172, 0.7), pt("ffffff", 0.85)), c_.drawRect(skia.Rect.MakeXYWH(0, 55.0, 172, 0.7), pt("ffffff", 0.85))
            lab(c_, "РЕАНИМАЦИЯ", 90, 48.3, 17.0 * min(1, 84 / lwid("РЕАНИМАЦИЯ", 17.0, BLACK())), BLACK(), pt("ffffff"))
        MX.pic(c, view, k, Q, 172, 190, art)

    return [F_, N_, glass, Near((p, X, v, ((0, -1.6, 1.6), 1.8)), line=0.008, key=135), lambda c: vin(c, 0.45, 540, 900, 0.40, 1280, "050818")]


def s40b(t):
    """Ближе: подушка и красный нос; ночник гаснет, остаётся только свет луны."""
    u = io_(t, T40b, T41)
    v = (np.array([0.10 - 0.05 * u, -0.42 + 0.14 * u, 1.24 - 0.04 * u]), np.array([0.02, 0.62, 0.86]), 44, 0.0)
    F_, N_ = ward40(t, v, 3.4)
    k = io_(t, OFF40, OFF40 + 0.10)
    return [F_, N_, lambda c: vin(c, 0.40 + 0.42 * k, 540, 1000, 0.26, 1150, "030612")]


# ------------------------------------------------------------ протест
PRO = (("n1", -0.98, 1.30, 12, 0), ("n4", 0.98, 1.20, -12, 1), ("n7", -0.34, 2.10, 4, 2), ("n9", 0.52, 2.30, -5, 0), ("n5", -1.55, 2.60, 14, 1), ("n8", 1.60, 2.70, -14, 2), ("n3", 0.05, 3.40, 0, 1), ("n6", -0.95, 3.70, 6, 2), ("n2", 1.05, 3.80, -6, 0))
STK = mat2("e8b878", "c08a50", "5c3a34", "24121c", "ffe4b8", "d8a060", hard=0, hiw=0.3, line=0.6)


def poster(i):
    if ("pst", i) not in _K:
        g = Geo()
        g.tube([(0, 0, -0.42), (0, 0, 0.98)], 0.013, STK, 8)
        w, h = 0.62, 0.44
        quad(g, (-w / 2, -0.016, 0.52), (1, 0, 0), (0, 0, 1), w, h, r08.PAPER8, atlas().full(f"post{i}"))
        g.box((0, 0, 0.52 + h / 2), (w, 0.022, h), STK, ch=0.004)
        _K["pst", i] = g.done()
    return _K["pst", i]


def fan(m, j):
    s = sin(2 * pi * j / 8)
    return stand(m, R=dict(w=(0.17, 0.27, 1.20 + 0.055 * s), el=(1, -0.6, -0.7), hand="fist", dir_=(-0.55, 0.85, 0.05), palm=(-0.8, -0.5, 0)), L=dict(w=(-0.27, 0.13, 1.44 + 0.03 * s) if (j % 2 == 0) or True else None, el=(-1, -0.4, -0.8), hand="fist", dir_=(0.05, 0.1, 1), palm=(0.3, 1, 0)), spine=(3 + 2 * s, 0, 0), head=(0, -4 + 3 * s, 0), gap=0.05)


def s41(t):
    """Протест: Юля в первом ряду оборачивается к тебе, говорит — и толкает ладонями; ты падаешь назад."""
    x, y = r07.YP
    x = x - 0.35
    tx = atlas()
    n = t - T41
    X = Heap()
    for i, (nm, dx, dy, a, k) in enumerate(PRO):
        j = int((t * 1.55 + i * 0.37) * 8) % 8
        s = sin(2 * pi * j / 8)
        M = T_(x + dx, y + dy, 0) @ R_("z", 180 + a)
        sh_ = (nm, 1) if i % 3 else (nm, 0)
        X.add(r05.person(nm, ("pro", j), lambda m, j=j: fan(m, j), dict(open=0.35 + 0.25 * (j % 4 > 1), browdn=0.5), lod=0.0 if dy < 1.6 else 0.005), M)
        X.add(poster(k), M @ T_(0.12, 0.335, 1.24 + 0.055 * s) @ R_("z", 180) @ R_("y", 4 * sin(t * 4 + i)))
    m = kto("yulia")
    tr = back(t, TURN41 - 0.20, TURN41 + 0.22, 1.2)
    pr0 = io_(t, SHOVE - 0.24, SHOVE)
    st = io_(t, SAY41[0] - 0.4, SAY41[0] + 0.1)  # шаг к тебе
    M = T_(x + 0.02, y - 0.30 * st - 0.40 * pr0, 0) @ R_("z", mix(104, 181, tr))
    u = cl(n / (SAY41[0] - T41))
    pr = io_(t, SHOVE - 0.17, SHOVE) * (1 - 0.7 * io_(t, SHOVE + 0.10, SHOVE + 0.5))
    fall = in_(t, SHOVE - 0.02, T42 + 0.12, 1.7)
    E = np.array([x + mix(0.30, 0.10, u), y - mix(2.05, 1.62, u) - 0.75 * fall, 1.36 - 0.85 * fall])
    a = np.array([x + 0.02, y, 1.30])
    if fall > 0:
        q = rad_(80 * fall)
        a = E + np.array([0.0, cos(q), sin(q)]) * 2.0
    v = (E, a, 50 + 8 * fall, 6 * fall)
    p = stand(m, spine=(2 + 6 * pr, 0, 0), head=(0, 2, 5 * sin(t * 2.0) * (1 - pr)), gap=0.04)
    if tr > 0.5:
        p.look(own(M, E), 0.85)
    sg_ = 1 if SAY41[0] < t < SAY41[1] else 0
    fold = io_(t, TURN41 + 0.1, TURN41 + 0.45) * (1 - io_(t, SHOVE - 0.30, SHOVE - 0.12))
    for q in "LR":
        sg = SIDE[q]
        rest = np.array([sg * 0.215, 0.06, 0.86])
        hips = np.array([sg * 0.175, 0.045, 1.015])
        w = vlerp(rest, hips, fold)
        if pr > 0.01:
            g_ = own(M, E + np.array([sg * -0.105, 0.30, -0.16]))
            w = vlerp((sg * 0.15, 0.20, 1.20), g_ - np.array([0, 0.0, 0.07]), pr)
            p.arm(q, w, el=(sg, -0.5, -0.8), hand="wide", dir_=(sg * 0.10, 0.15, 1), palm=(0, 1, -0.1))
        else:
            p.arm(q, w, el=vlerp((sg * 0.5, -1, 0), (sg, -0.35, 0.1), fold), hand="fist" if fold > 0.5 else "relax", dir_=vlerp((0, 0.15, -1), (-sg * 0.7, 0.5, -0.4), fold), palm=vlerp((-sg, 0, 0), (0, -0.6, -0.8), fold))
    e = dict(browdn=0.55, browin=0.30, press=0.35 * (1 - sg_))
    if sg_:
        e.update(talk(t, 0.42, 0.0), teeth=0.15)
    Y_ = Heap()
    Y_.add(m.mesh(tx, p, {k: Q_(v_, 10) for k, v_ in e.items()}), M)
    for Z in (X, Y_):
        Z.light((x + 1.2, y - 0.7, 2.2), "ffb870", 2.2, 0.55), Z.light((x - 1.3, y + 0.5, 2.3), "7fb0ff", 2.2, 0.60)
    L_ = [Far(r07.streetr(t, v), soft=2.2, dim=0.86)]
    L_ += [Near((r07.plJ(), X, v, ((x, y + 2.0, 1.2), 3.0)), line=0.010, key=136), Near((r07.plJ(), Y_, v, ((x, y, 1.0), 1.4)), line=0.010, key=137)]
    return L_ + [lambda c: c.drawPaint(pt("ffffff", 0.35 * max(0.0, 1 - abs(t - SHOVE) / 0.06)))]


# ------------------------------------------------------------ бак
BINM = mat2("5a9a80", "2f6454", "10302e", "04100e", "b0e8d0", "3c7a6c", hard=0, hiw=0.4, line=0.6)
BINR = mat2("7cc0a0", "43846c", "163c38", "061614", "d8fff0", "5a9c86", hard=0, hiw=0.8, line=0.8)
LIDM = mat2("444a70", "282c4a", "0e1126", "04050c", "9aa4d8", "444e80", hard=0, hiw=0.5, line=0.8)
BX, BY_, BH = 0.56, 0.98, 1.22
QB = T_(14.55, 6.2, 0.0)


def bak():
    """Мусорный бак изнутри и крышка: петли слева (x = −BX)."""
    if "bak" not in _K:
        g = Geo()
        t_ = 0.03
        for s in (-1, 1):
            g.box((s * BX, 0, BH / 2), (t_, 2 * BY_, BH), BINM), g.box((0, s * BY_, BH / 2), (2 * BX, t_, BH), BINM)
            for k in (-0.6, -0.2, 0.2, 0.6):
                g.box((s * (BX - 0.025), k * 1.2, BH / 2), (0.03, 0.06, BH - 0.1), BINR, ch=0.01)
            for k in (-0.28, 0.0, 0.28):
                g.box((k, s * (BY_ - 0.025), BH / 2), (0.06, 0.03, BH - 0.1), BINR, ch=0.01)
        g.tube([(-BX, -BY_, BH), (BX, -BY_, BH), (BX, BY_, BH), (-BX, BY_, BH), (-BX, -BY_, BH)], 0.032, BINR, 10)
        g.box((0, 0, 0.01), (2 * BX, 2 * BY_, 0.02), BINM)
        _K["bak"] = g.done()
        g = Geo()  # крышка: ноль — петля
        g.box((BX + 0.01, 0, 0.0), (2 * BX + 0.10, 2 * BY_ + 0.10, 0.035), LIDM, ch=0.01)
        for k in (-0.75, -0.25, 0.25, 0.75):
            g.box((BX + 0.01, k, -0.030), (2 * BX - 0.10, 0.05, 0.035), LIDM, ch=0.008)
        g.box((2 * BX + 0.03, 0, -0.03), (0.04, 0.34, 0.05), BINR, ch=0.01)
        _K["baklid"] = g.done()
    return _K["bak"]


def s42a(t):
    """Со дна бака: звёзды, край крыши, мешки по бокам — и крышка захлопывается."""
    Mu.init()
    d = night.street()
    X = Heap()
    MX.town(X)
    night.flow(X, t, seed=9, n=12, hole=None, eye=(14.5, 6.0))
    X.add(bak(), QB)
    n = t - T42
    a = 112 * (1 - in_(t, LID - 0.34, LID, 1.8))
    j = exp(-(t - LID) * 9) * sin((t - LID) * 46) * 2.2 if t > LID else 0.0
    X.add(_K["baklid"], QB @ T_(-BX, 0, BH + 0.035) @ R_("y", -max(0.0, a + abs(j))))
    J = Mu.junk()
    for i, (x, y, z, r, m) in enumerate(((-0.30, 0.56, 0.46, 0.30, 0), (0.31, 0.62, 0.50, 0.31, 1), (0.02, 0.76, 0.34, 0.30, 3), (-0.40, 0.10, 0.36, 0.25, 2), (0.42, 0.16, 0.36, 0.25, 0))):
        X.add(Mu.bag(i, m), QB @ T_(x, y, z) @ R_("z", 70 * i) @ S_(r))
    X.add(J["banana"], QB @ T_(-0.30, 0.44, 0.74) @ R_("z", 30) @ S_(1.5)), X.add(J["can0"], QB @ T_(0.10, 0.52, 0.62) @ R_("x", 70) @ S_(1.4))
    s = 0.02 * exp(-n * 6) * np.array([sin(n * 40), 0, sin(n * 33)]) + (0.012 * exp(-(t - LID) * 8) * np.array([sin(t * 70), 0, cos(t * 61)]) if t > LID else 0)
    E = np.array([0.0, -0.56, 0.42]) + s
    a_ = np.array([0.02, 0.10, 1.62]) + s * 2
    v = ((QB @ np.array([*E, 1.0]))[:3], (QB @ np.array([*a_, 1.0]))[:3], 70, 8 * exp(-n * 5) + 2)
    o = cl(a / 112)
    X.light((QB @ np.array([0.2, -0.4, 1.9, 1.0]))[:3], "ffc88a", 2.6, 0.75 * o), X.light((QB @ np.array([-0.3, 0.6, 1.0, 1.0]))[:3], "8fb4ff", 1.6, 0.45 * o)
    k = 1 - io_(t, LID - 0.10, LID + 0.03)

    def dark(c):
        c.drawPaint(pt("04060f", 0.86 * (1 - k)))
        vin(c, 0.55, 540, 860, 0.35, 1250, "03050c")

    return [Layer((d["pl"], X, v, ((QB @ np.array([0, 0.2, 0.8, 1.0]))[:3], 3.0)), line=0.008, key=138), dark]


# ------------------------------------------------------------ мусоровоз
MP42 = Map((T42b, 0.30), (at("в мусоровозе") + 0.20, n2.SLAM), (T43, 2.62))
MP43 = Map((T43, n2.T2 + 0.02), (HELP, 4.53), (PRESSX - 0.02, n2.PUSH), (PRESSX + 0.40, 5.60), (at("А тебе: «Дышите"), 5.95), (CALM43, 6.35), (T44, 7.78))


def cave(c, x, y, rx, ry, k=1.0):
    """В кузове горит только проём: всё вокруг пятна света уходит в синюю темноту."""
    m = skia.Matrix()
    m.setScale(rx, ry)
    m.postTranslate(x, y)
    C = [mix(1.0, q, k) for q in (1.0, 0.86, 0.44, 0.13)]
    col = [skia.Color4f(q, q * mix(1, 0.94, k), min(1.0, q * mix(1, 1.02 + 0.55 * (1 - q), k)), 1.0) for q in C]
    p = skia.Paint(Shader=skia.GradientShader.MakeRadial((0, 0), 1.35, [q.toColor() for q in col], [0, 0.34, 0.66, 1.0], skia.TileMode.kClamp, 0, m), BlendMode=skia.BlendMode.kMultiply, Dither=True)
    c.drawRect(skia.Rect.MakeWH(W, H), p)


def lampoff(c, x=545, y=200, r=330, a=0.72):
    """Лампа под потолком погашена: пятно темноты поверх неё."""
    c.drawCircle(x, y, r, pt(sh=rad(x, y, r, [p6.C_("0a0a24", a), p6.C_("0a0a24", a * 0.8), p6.C_("0a0a24", 0.0)], [0, 0.45, 1])))


def old(r, key, light, S=1536, line=0.012, scr=None, jit=None):
    """Сцена прежнего мусоровоза слоями: кузов, темнота, телефон поверх."""
    pl, X, v, sd = r[:4]
    ov = r[5]
    L_ = [Layer((pl, X, v, sd), line=line, S=S, key=key), light]
    if ov:
        def f(c):
            k = c.getTotalMatrix().getScaleX()
            keep = n2.screen
            if scr:
                n2.screen = scr
            c.save()
            if jit:
                c.translate(*jit)
            try:
                ov(c, go.View(*v[:3], int(round(W * k)), int(round(H * k)), v[3]), k)
            finally:
                n2.screen = keep
                c.restore()
        L_.append(f)
    return L_


def s42b(t):
    """Утро: ворона, твои ноги, улица в проёме — и падает плита пресса."""
    q = MP42(t)
    return old(n2.s1(q), 139, lambda c: (cave(c, 545, 640, 540, 690), lampoff(c)))


def s43(t):
    """Телефон перед плитой: «Помогите! Давит!» — и спокойный голос: вдох."""
    q = MP43(t)
    return old(n2.s2(q), 140, lambda c: cave(c, 545, 900, 520, 840))


SHOTS = [(s39a, T39, None), (s39b, T39b, ("рывок", 0, 30, 0.12)), (s40a, T40, None), (s40b, T40b, None), (s41, T41, ("рывок", 30, 0, 0.12)), (s42a, T42, None), (s42b, T42b, None), (s43, T43, ("рывок", 0, -26, 0.10))]
DUR = T44


def build():
    atlas(), r08.cor8(), bagpl("bg12", (-0.45, -0.60, 0.70)), kto("yulia")


def buildo():
    r03.hall_(), atlas()


def buildm():
    Mu.init(), n2.dawn(), n2.build()


for f_ in (s39b, s40a, s40b, s41):
    f_.build = build
s39a.build = buildo
for f_ in (s42a, s42b, s43):
    f_.build = buildm

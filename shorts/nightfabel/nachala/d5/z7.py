"""Концовка «Завтра»: снова окно и расписка, сумка, газ, рассвет в том же салоне, телефон на деньгах, следы ладоней.

Время t — от начала концовки. Слова — из konec.json. Салон — своя система z2: камера в −y, вправо x, вверх z."""
import copy, json
import z1, z2
from z1 import *
import sumka as S_
import dengi as D
import lyudi as Y
import telo as B_

J = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), os.environ.get("KONEC", "konec.json"))))
D0 = 0.12  # голос начинается чуть позже кадра
WD = [[(w, a + D0) for w, a in p["w"]] for p in J["P"]]
END9 = J["P"][-1]["b"] + D0 + 0.95
w_ = lambda i, j=0: WD[i][j][1]
H1, H2, H3 = 0.07, w_(1, 4) + 0.04, w_(2, 4) + 0.06  # ладони, ещё удар, расписка
TR = w_(3, 2) + 0.03  # красным вокруг «увольнение»
TB = w_(4) - 0.10  # сумка
TG = w_(6, 2) + 0.05  # газ
TD = w_(9) + 0.02  # рассвет
TP, TN = w_(10) - 0.12, w_(11, 2) + 0.02  # вызов, «нет ответа»
TE = w_(12) - 0.10  # следы ладоней
# konec2.json: между «протяни руку» и «жмёшь на газ» две фразы, почему ты уезжаешь. В konec.json их нет, и тогда всё как раньше.
NW = [[(w, a + D0) for w, a in p["w"]] for p in J.get("N", [])]
n_ = lambda i, j=0: NW[i][j][1]
NA, NB = (n_(0) - 0.08, n_(1) - 0.12) if NW else (TG, TG)  # ночь: деньги падают в сумку; снова стекло, Вадим показывает на тебя
_Q = {}


# ------------------------------------------------------------ расписка на стекле
PW, PH = 0.205, 0.150  # метры
INK = "141a3c"


def crumple(n=30, seed=7):
    """Мятый лист: треугольники, у каждого свой наклон к свету."""
    if "cr" not in _Q:
        from scipy.spatial import Delaunay

        q = rnd(seed)
        P = [(0, 0), (1230, 0), (1230, 900), (0, 900)] + [(q.uniform(0, 1230), v) for v in (0, 900) for _ in range(4)] + [(v, q.uniform(0, 900)) for v in (0, 1230) for _ in range(3)]
        P = np.array(P + [(q.uniform(60, 1170), q.uniform(60, 840)) for _ in range(n)])
        _Q["cr"] = [(P[t], q.uniform(-1, 1)) for t in Delaunay(P).simplices]
    return _Q["cr"]


def ring(c, x, y, a, b, k, col="e0203a"):
    """Красным маркером вокруг слова, k — сколько уже обведено."""
    n = int(90 * k)
    if n < 3:
        return
    u = np.linspace(0, 1.10, 91)[: n + 1]
    th = -2.3 - 2 * pi * u
    r = 1 + 0.05 * np.sin(5 * u + 1) + 0.10 * (u - 0.5)
    P = list(zip((x + a * r * np.cos(th)).tolist(), (y - b * r * np.sin(th)).tolist()))
    L.stroke(c, P, (9 + 7 * np.sin(u * 4 + 0.6) ** 2).tolist(), col, 0.94)


def raspiska(c, t):
    """Лист 1230×900: что взял Вадим и чем рискует."""
    q = rnd(11)
    n = 26
    e = [(1230 * i / n, 5 * q.random()) for i in range(n)] + [(1230 - 5 * q.random(), 900 * i / n) for i in range(n)] + [(1230 - 1230 * i / n, 900 - 6 * q.random()) for i in range(n)] + [(5 * q.random(), 900 - 900 * i / n) for i in range(n)]
    c.save()
    c.clipPath(poly(e), doAntiAlias=True)
    c.drawPaint(pt(sh=lin(0, 0, 1230, 900, ["f6f8ff", "d5def6", "a3b2e0"], [0, 0.45, 1])))
    for P, s in crumple():
        c.drawPath(poly(P.tolist()), pt("ffffff" if s > 0 else "41529c", 0.36 * s if s > 0 else -0.20 * s))
    for P, s in crumple():
        c.drawPath(poly(P.tolist()), pt("5366a8", 0.20, 1.6))
    f = MANR
    fit_ = lambda s, w, g: w / lwid(s, 1.0, g)  # высота букв, при которой строка шириной w
    lab(c, "КРЕДИТНЫЙ ДОГОВОР", 615, 84, fit_("КРЕДИТНЫЙ ДОГОВОР", 1080, f(800)), f(800), pt(INK))
    c.drawLine(70, 140, 1160, 140, pt(INK, 0.9, 5))
    lab(c, "Сотрудник: Вадим", 70, 196, 38, f(700), pt("33407e"), al=0)
    big = kit.font(f(800), 100)
    z = 1085 / big.measureText("300 000 $") * 100  # на огромном размере буквы слипаются, поэтому без уменьшения
    kit.text(c, "300 000 $", 615, 372 + z * 0.36, z, f(800), pt(INK))
    u = cl((t - H3 - 0.5) / 2.2)  # чернила потекли
    for i in range(11):
        x = 105 + 98 * i + 40 * q.random()
        m = (40 + 95 * q.random()) * u * (0.4 + 0.6 * q.random())
        if m > 3:
            L.stroke(c, [(x, 468), (x + 2, 468 + m * 0.6), (x + 1, 468 + m)], [9, 6, 3.5], "33407e", 0.55)
    c.drawLine(70, 606, 1160, 606, pt(INK, 0.35, 3))
    lab(c, "Не вернёт в срок:", 70, 662, 38, f(700), pt("33407e"), al=0)
    lab(c, "УВОЛЬНЕНИЕ", 70, 776, fit_("УВОЛЬНЕНИЕ", 700, f(800)), f(800), pt(cmix(INK, "c8142c", io_(t, TR - 0.05, TR + 0.12))), al=0)
    # подпись и печать
    P = [(872, 812), (900, 752), (925, 802), (950, 732), (970, 808), (1005, 764), (1030, 802), (1080, 772), (1150, 784)]
    c.drawPath(kit.curve(P), pt("2440a8", 0.95, 6))
    c.save()
    c.translate(1040, 712)
    c.rotate(-14)
    c.drawCircle(0, 0, 84, pt("2a4cc4", 0.42, 7))
    c.drawCircle(0, 0, 66, pt("2a4cc4", 0.42, 3))
    lab(c, "БАНК", 0, 2, 40, f(800), pt("2a4cc4", 0.5))
    c.restore()
    ring(c, 420, 776, 398, 84, cl((t - TR) / 0.26))
    c.drawPaint(pt(sh=lin(0, 0, 460, 0, [C("ffd08a", 0.30), C("ffd08a", 0.0)])))
    c.drawPaint(pt(sh=lin(1230, 0, 820, 0, [C("ff5a48", 0.22), C("ff5a48", 0.0)])))
    # мокрое: темнее снизу, блики стекла
    c.drawPath(kit.curve([(-40, 960), (-40, 700), (120, 760), (260, 850), (430, 838), (640, 884), (820, 850), (1010, 872), (1290, 780), (1290, 960)], True), pt("3a4c98", 0.20))
    c.drawPath(poly([(250, -20), (420, -20), (60, 920), (-110, 920)]), pt("ffffff", 0.13))
    c.drawPath(poly([(480, -20), (530, -20), (170, 920), (120, 920)]), pt("ffffff", 0.10))
    c.restore()


def list_(c, view, k, pt3, t):
    """Расписка взлетает снизу и прилипает к стеклу снаружи."""
    u = cl((t - (H3 - 0.24)) / 0.24)
    if u <= 0:
        return
    g = u * u
    z = mix(-0.33, -0.010, 1 - (1 - u) ** 2.2) + 0.0008 * sin(t * 3.1)
    y = 0.085 * (1 - g)
    a = rad_(mix(-24, -2.2, g))
    b = rad_(46 * (1 - g))
    X_ = np.array([cos(a), 0.0, sin(a)])
    Z_ = np.array([-sin(a) * cos(b), sin(b), cos(a) * cos(b)])
    o = np.array([0.001, y, z])
    P = [pt3(*(o + X_ * sx * PW / 2 + Z_ * sz * PH / 2)) for sx, sz in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
    pic(c, view, k, P, 1230, 900, lambda c: c.drawRect(skia.Rect.MakeLTRB(-6, -2, 1244, 926), pt("050a22", 0.55, blur=20)))
    pic(c, view, k, P, 1230, 900, lambda c: raspiska(c, t))
    s = t - H3
    if 0 <= s < 0.34:
        for i, (x, z_) in enumerate(((-0.09, 0.06), (0.09, 0.06), (-0.10, -0.03), (0.10, -0.04), (0.0, -0.085), (-0.05, -0.08), (0.05, -0.085))):
            q = p2(view, k, pt3(x, 0, z_))
            burst(c, float(q[0]), float(q[1]), s, 31 + i, 16, 74)


def act9(t):
    """Удар, крик, взгляд вниз за бумагой, лист на стекле."""
    br = sin(2 * pi * t * 0.62)
    hit = sum(spring((t - h) * 30, 0, 1.0, 0.24) * a for h, a in ((H1, 1.0), (H2, 0.7), (H3, 0.9)) if t >= h)
    d0 = 0.060 * (1 - in_(t, 0.0, H1, 1.6))
    b = io_(t, H2 - 0.34, H2 - 0.16) * (1 - in_(t, H2 - 0.13, H2, 1.8))  # замах одной рукой
    lo = io_(t, 3.22, 3.62)  # руки ушли вниз
    up = io_(t, H3 - 0.30, H3 - 0.02)
    away = 0.10 * lo * (1 - in_(t, H3 - 0.16, H3, 1.6))
    cry = io_(t, w_(1) - 0.16, w_(1) + 0.10) * (1 - io_(t, 2.95, 3.25))
    dig = lo * (1 - up)
    q = [w_(1, i) for i in range(5)]
    L_ = vlerp(vlerp((-0.104, -0.036, 6.0), (-0.100, -0.34, 2.0), lo), (-0.089, 0.012, 5.0), up)
    R_p = vlerp(vlerp((0.106, -0.084 + 0.034 * b, -9.0 - 6 * b), (0.102, -0.34, -2.0), lo), (0.091, 0.008, -6.0), up)
    return dict(
        head=(0.004 + 0.003 * sin(t * 1.7), 0.120 + 0.030 * (1 - io_(t, 0, 0.12)) - 0.009 * cry + 0.040 * dig + 0.004 * up - 0.004 * hit, 0.066 + 0.0035 * br - 0.005 * hit - 0.030 * dig + 0.026 * up),
        yaw=-7.0 + 5.0 * io_(t, 0.55, 0.95) + 3.0 * cry - 6.0 * dig + 1.5 * up,
        nod=3.0 - 4.0 * cry + 17.0 * dig + 1.0 * up,
        tilt=5.0 - 3.0 * io_(t, 0.55, 1.0) - 5.0 * cry + 2.0 * up,
        eyes=step(t, (0, "yell"), (0.85, "plea"), (q[0] - 0.05, "yell"), (2.95, "plea"), (3.26, "half"), (H3 - 0.10, "yell"), (H3 + 0.55, "plea"), (5.92, "half"), (5.96, "shut"), (6.03, "half"), (6.07, "plea")),
        mouth=step(t, (0, "yellM"), (0.42, "callM"), (0.60, "talkM"), (0.74, "gritM"), (q[0], "callM"), (q[1], "talkM"), (q[2], "callM"), (q[3], "talkM"), (q[4], "yellM"), (q[4] + 0.34, "gritM"), (3.3, "shutM"), (H3, "callM"), (H3 + 0.3, "shutM")),
        jaw=3.5 + 5.0 * io_(t, 0.02, 0.10) - 6.0 * io_(t, 0.42, 0.70) + 4.5 * io_(t, q[0] - 0.05, q[0] + 0.05) + 3.0 * io_(t, q[4], q[4] + 0.06) - 7.5 * io_(t, q[4] + 0.26, q[4] + 0.40),
        L=tuple(L_), R=tuple(R_p), dL=d0 + away, dR=d0 + 0.075 * b + away,
        fog=0.55 + 0.75 * io_(t, 0.10, 0.40) * (1 - io_(t, 0.7, 1.5)) + 1.0 * io_(t, q[0], q[4] + 0.2) * (1 - io_(t, 2.9, 3.5)) - 0.4 * up,
    )


def okno9(t):
    """То же окно, что в начале."""
    zf = [(0.0, (0, 0, 0.0, 24.0)), (w_(1) - 0.10, (0, 0, 0.002, 23.2)), (w_(1) + 0.22, (0.002, 0, 0.022, 19.6)), (H2 + 0.10, (0.002, 0, 0.026, 18.2)), (3.10, (0.002, 0, 0.022, 18.6)), (3.75, (0, 0, 0.0, 24.0)), (H3, (0, 0, 0.0, 23.6)), (TB, (0, 0, -0.004, 21.6))]
    hits = [(H1, 0.0065, 4.0, "LR"), (H2, 0.0055, 3.8, "R"), (H3, 0.0080, 4.2, "")]
    return z1.s1(t, act9(t), cam=tuple(key(t, zf)), hits=hits, pod=lambda c, view, k, pt3: list_(c, view, k, pt3, t))


# ------------------------------------------------------------ тот же салон: сумка, газ, рассвет, телефон
def way9(t):
    """Сколько проехала машина после рывка."""
    u = max(0.0, t - TG)
    return 0.9 * u + 2.7 * u * u


_N = 400
_u = np.linspace(0, 4, _N + 1)
_v = 5.2 * np.clip((_u - 0.22) / 0.40, 0, 1) * (1 - np.clip((_u - 1.75) / 0.8, 0, 1) ** 1.2)
_s = np.concatenate([[0], np.cumsum((_v[1:] + _v[:-1]) / 2 * (_u[1] - _u[0]))])


def run9(t):
    """Сколько пробежал Вадим и какой у него шаг."""
    u = cl((t - TG) / 4) * 4
    return float(np.interp(u, _u, _s)), float(np.interp(u, _u, _v))


def zarya(flip=False):
    """Та же улица на рассвете; flip — солнце впереди, а не сзади."""
    if ("z", flip) not in _Q:
        from n2 import dawnsky

        p = copy.copy(night.street()["pl"])
        SK, sk = dawnsky()
        p.SK, p.sk = (np.ascontiguousarray(np.roll(SK, SK.shape[1] // 2, axis=1)) if flip else SK), np.array(sk, "f8")
        a, e = rad_(-89.0 + 180 * flip), rad_(12.0)
        p.L = np.array([cos(e) * cos(a), cos(e) * sin(a), sin(e)])
        p.fog = np.array([255, 186, 140, 40.0, 210.0, 0.55, 46.0], "f8")
        p.tn = np.array([1.42, 1.10, 1.00])
        p.EV = np.clip(p.EV.astype("f8") * [1.0, 1.05, 1.35] + [18, 14, 26], 0, 255).astype("u1")
        p.lg = p.lg.copy()
        p.lg[6] = 0.0  # фонари погасли
        p.bias, p.gt = 0.03, p.gt.copy()
        p.gt[3] = 0.72
        _Q[("z", flip)] = p
    return _Q[("z", flip)]


def lit9(who):
    """Свет салона утром: солнце в заднее стекло."""
    if "l9" not in _Q:
        a, b, _ = z2.places(who)
        r = []
        for p, l_, tn in ((a, (0.14, 0.62, 0.77), (1.10, 0.92, 0.82)), (b, (0.10, 0.95, 0.10), (1.40, 1.05, 0.90))):
            p = copy.copy(p)
            p.L, p.tn = np.array(z2.BASE[:3, :3] @ un(np.array(l_))), np.array(tn)
            _Q.setdefault("l9", r).append(p)
    return _Q["l9"]


CAM = [
    (TB, (0.05, -0.80, 0.580), (0.0, 0.10, 0.310), 42.0),
    (w_(5) - 0.10, (0.03, -0.56, 0.60), (0.0, 0.02, 0.235), 43.0),
    (w_(5, 2) + 0.22, (0.012, -0.250, 0.425), (0.0, 0.035, 0.175), 47.0),
    (NA - 0.02, (0.010, -0.236, 0.412), (0.0, 0.035, 0.175), 46.5),
    (TG + 0.36, (0.020, -0.72, 0.660), (0.0, 0.10, 0.395), 41.0),
    (TG + 1.6, (0.012, -0.58, 0.690), (0.0, 0.30, 0.440), 40.0),
    (TD, (0.0, -0.30, 0.720), (0.0, 0.60, 0.545), 38.0),
    (TD + 0.95, (0.0, -0.24, 0.722), (0.0, 0.60, 0.560), 37.0),
    (TP + 0.02, (0.004, -0.150, 0.425), (0.002, 0.000, 0.205), 32.0),
    (TE, (0.002, -0.136, 0.400), (0.0, -0.002, 0.205), 30.5),
]
if NW:  # к стеклу и чуть ближе, пока он говорит; рывок газа отбрасывает от стекла
    CAM[4:4] = [(NB, (-0.02, -0.02, 0.735), (0.00, 1.50, 0.838), 24.0), (n_(1, 2) + 0.30, (-0.02, 0.050, 0.742), (0.00, 1.50, 0.838), 22.0), (TG - 0.02, (-0.02, 0.080, 0.745), (0.00, 1.50, 0.838), 21.0)]


def cam9(t):
    v = key(t, [(q, (*E, *A, f)) for q, E, A, f in CAM])
    return v[:3], v[3:6], float(v[6])


FC = np.array([0.0, -0.012, 0.214])  # середина телефона
FN, FY = un(np.array([0.03, -0.56, 0.83])), None
FX = un(np.cross(np.array([0.10, 0.83, 0.55]), FN))
FY = np.cross(FN, FX)
FW9, FH9 = 0.0660, 0.0660 * 1383 / 673
ROWS = ["7:01", "7:03", "7:06", "7:10"]


def ekran(c, t):
    """Экран 375×667: вызов, гудки, потом список вызовов без ответа, потом темнота."""
    W_, H_ = 375, 667
    off = io_(t, TE - 0.30, TE - 0.14)
    no = io_(t, TN - 0.06, TN + 0.10)
    f = MANR
    c.drawRect(skia.Rect.MakeWH(W_, H_), pt(sh=lin(0, 0, 0, H_, ["3f68b4", "243c78", "0e1838"], [0, 0.5, 1])))
    lab(c, "7:%02d" % (1 if t < TN else 12), W_ / 2, 15, 11, f(700), pt("ffffff"))
    c.drawPath(rr(W_ - 42, 9, 26, 12.5, 3.4), pt("ffffff", 1, 1.3))
    c.drawPath(rr(W_ - 40, 11, 15, 8.5, 1.6), pt("ffffff"))
    for i in range(4):
        c.drawPath(rr(12 + i * 5.6, 20 - (4 + 2.6 * i), 3.8, 4 + 2.6 * i, 1), pt("ffffff"))
    cx, cy = W_ / 2, 128
    for h in GUD:  # гудок расходится кругами
        for j in range(3):
            u = (t - h - 0.16 * j) / 0.95
            if 0 < u < 1:
                c.drawCircle(cx, cy, 58 + 92 * out(u), pt("bcd4ff", 0.60 * (1 - u) * (1 - no), 4.2 * (1 - u) + 1))
    c.drawCircle(cx, cy, 58, pt(sh=lin(cx, cy - 58, cx, cy + 58, ["ffd98a", "f0903c"])))
    lab(c, "В", cx, cy, 52, f(800), pt("3a1a2c"))
    lab(c, "Вадим", cx, 226, 38, f(800), pt("ffffff"))
    d = "." * (1 + int(t * 3.2) % 3)
    if no < 1:
        x = cx - lwid("вызов...", 20, f(700)) / 2
        lab(c, "вызов" + d, x, 276, 20, f(700), pt("cfe0ff", 1 - no), al=0)
    if no > 0:
        lab(c, "нет ответа", cx, 276, 22, f(800), pt("ff8a80", no))
    for i, s in enumerate(ROWS):
        u = K_pop(t, TN + 0.10 + 0.20 * i, 0.24)
        if u > 0:
            y = 336 + 62 * i
            c.save()
            c.translate(cx, y)
            c.scale(u, u)
            c.drawPath(rr(-165, -26, 330, 52, 13), pt("ffffff", 0.13))
            lab(c, s, -146, 0, 19, f(700), pt("ffffff"), al=0)
            lab(c, "нет ответа", 146, 0, 17, f(700), pt("ff8a80"), al=1)
            c.restore()
    if off > 0:
        c.drawRect(skia.Rect.MakeWH(W_, H_), pt("05070f", off))


K_pop = lambda t, a, d: pop(t, a, d, 1.3)
GUD = (w_(10) + 0.10, w_(11) - 0.10)


def telefon(c, t):
    """Телефон целиком, 673×1383."""
    c.drawPath(rr(-6, -6, 685, 1395, 98), pt("0a0c1a"))
    c.drawPath(rr(0, 0, 673, 1383, 92), pt(sh=lin(0, 0, 673, 0, ["b08a7a", "fff0dc", "c8a898", "6a4c50"], [0, 0.03, 0.5, 1])))
    c.drawPath(rr(9, 9, 655, 1365, 84), pt("0c0e18"))
    c.drawPath(rr(286, 70, 100, 13, 6.5), pt("2c3048"))
    c.drawCircle(250, 76, 7, pt("2a3560"))
    c.drawCircle(336, 1290, 47, pt("5a6288", 1, 4))
    c.save()
    c.translate(37, 158)
    c.scale(599 / 375, 599 / 375)
    c.clipRect(skia.Rect.MakeWH(375, 667), skia.ClipOp.kIntersect, True)
    ekran(c, t)
    c.restore()
    c.save()
    c.clipPath(rr(9, 9, 655, 1365, 84), skia.ClipOp.kIntersect, True)
    k = io_(t, TE - 0.30, TE - 0.10)
    c.drawPath(poly([(430, -10), (700, -10), (700, 560), (170, 1390), (-20, 1390)]), pt("ffd9b0", 0.05 + 0.16 * k))
    c.restore()


# купюры, вылетевшие от рывка: откуда; куда их прижало к спинке (x, высота 0–1, поворот); когда; как быстро сползает; какая
LOOSE = [((-0.10, 0.02, 0.23), (-0.31, 0.83, -16), 0.30, 1.00, 0), ((0.12, 0.04, 0.22), (0.265, 0.93, 13), 0.36, 0.80, 1), ((0.02, -0.04, 0.24), (0.055, 0.80, 58), 0.42, 1.25, 2), ((-0.16, -0.03, 0.22), (-0.125, 0.93, 24), 0.40, 0.90, 1),
         ((0.18, 0.0, 0.23), (0.43, 0.70, -34), 0.33, 1.10, 0), ((-0.05, 0.05, 0.23), (-0.47, 0.62, 21), 0.46, 0.70, 2), ((0.08, 0.0, 0.24), (0.17, 0.66, -9), 0.50, 1.15, 1)]


def lezhit(g, M, d):
    """Купюра ложится на спинку: ни одна точка не уходит в кожу глубже зазора d, изнанка — под лицом."""
    v = g["V"] @ M[:3, :3].T + M[:3, 3]
    v[:, 1] = np.minimum(v[:, 1], z2.spinka(v[:, 2]) - d + 0.0010 * (np.arange(len(v)) >= len(v) // 2))
    P = v.reshape(2, 25, 5, 3)
    n = np.cross(np.gradient(P, axis=1), np.gradient(P, axis=2))
    n /= np.maximum(np.linalg.norm(n, axis=-1, keepdims=True), 1e-9)
    n[1] *= -1
    return dict(V=v, N=n.reshape(-1, 3))


TK, TK2 = (n_(1, 2) + 0.06, n_(1, 7) + 0.05) if NW else (TG, TG)  # «решил», «заодно» — удары по багажнику


def obvinil(V_, tx, M, t, slip, br):
    """«Ты с ними заодно»: бьёт кулаками по багажнику, потом ещё раз одним. Замах виден по бокам от лица."""
    s1, s2 = (max(0.0, spring((t - q) * 30, 0, 1.0, 0.22)) if t >= q else 0.0 for q in (TK, TK2))
    A_, U = [], []
    for q in (-1, 1):
        up = 1 - in_(t, TK - 0.10, TK, 1.8)
        if q > 0:
            up = max(up, 0.80 * io_(t, TK2 - 0.42, TK2 - 0.16) * (1 - in_(t, TK2 - 0.10, TK2, 1.8)))
        U.append(up)
        A_.append((q, (q * (0.215 + 0.035 * up), 0.54 - 0.16 * up + 0.05 * slip, 1.165 + (0.40 + 0.05 * q) * up - 0.10 * slip), None, (q, -0.2, 0.2), "zero", tuple(vlerp((0.9, -0.6, -0.5), (0.75, 0.10, -1.0), up))))
    m = step(t, (0, "gritM"), (n_(1, 2) - 0.02, "yellM"), (n_(1, 3), "callM"), (n_(1, 4), "gritM"), (n_(1, 5), "callM"), (n_(1, 7), "yellM"), (n_(1, 7) + 0.30, "callM"), (n_(1, 7) + 0.46, "gritM"), (TG, "yellM"))
    jaw = 2.0 + 2.5 * (io_(t, n_(1, 2) - 0.05, n_(1, 2) + 0.05) - io_(t, n_(1, 3), n_(1, 3) + 0.08) + io_(t, n_(1, 7) - 0.04, n_(1, 7) + 0.06) - io_(t, n_(1, 7) + 0.28, n_(1, 7) + 0.42))
    k = io_(t, TK - 0.05, TK + 0.35)
    Y.stoit(V_, tx, M, "vadim", "navy", A_, tilt=25 - 6 * U[0] - 2.5 * U[1] * k - 7 * slip + 2.0 * k + 1.8 * (s1 + s2), eyes="yell", mouth=m, jaw=jaw, nod=6 + 1.5 * br - 3.0 * U[0] + 2.0 * (s1 + s2), turn=-3.0 * k + 5.0 * io_(t, TK2 - 0.30, TK2), roll=2 - 2.5 * k)


# ------------------------------------------------------------ та же сумка ночью: пачки падают, и на каждую новую вывеску — ещё горсть
OGNI = ("ff3a4e", "3a8cff", "ffb03a", "b04cff", "36d6a0")


def pada(X, tx, M, t, L_):
    """Пачки из dengi.pile, но каждая прилетает сверху к своему времени. L_ — времена ударов."""
    P = D.places("kucha")
    ids = np.argsort(P[:, 2, 3], kind="stable")
    q = rnd(5)
    n = math.ceil(len(ids) / len(L_))
    for r, i in enumerate(ids):
        w = [q.uniform(-1, 1) for _ in range(5)]
        s = L_[r // n] + 0.020 * (r % n) - t  # сколько ещё лететь
        if s > 0.34:
            continue
        m = P[i].copy()
        if m[2, 2] < 0:
            m = m @ T_(0, 0, D.BH) @ R_("x", 180)
        if s > 0:
            c = m[:3, 3].copy()
            m[:3, 3] = 0
            m = T_(*(c + np.array([0.10 * w[0], 0.30 + 0.12 * w[1], 1.3]) * s + np.array([0, 0, 4.9]) * s * s)) @ R_("z", 420 * w[2] * s) @ R_("x", 520 * w[3] * s) @ R_("y", 300 * w[4] * s) @ m
        X.add(D.bundle(tx, int(i) % 3), M @ m)


def noch(t):
    """«Всю ночь спасал их от мошенников»: та же точка над сумкой, но сумка пустая, и её наполняют."""
    d, who = night.street(), people()
    tx = who["tx"]
    y = 11.0 * (t - NA)
    BT = T_(0, y, 0) @ z2.BASE
    pt3 = lambda *v: (BT @ np.array([*v, 1.0]))[:3]
    X = Heap()
    town(X)
    n = len(OGNI)
    dl = (NB - NA - 0.30) / n
    L_ = [NA + 0.27 + dl * i for i in range(n)]
    hit = sum(spring((t - h) * 30, 0, 1.1, 0.26) for h in L_ if t >= h)
    k = io_(t, NA, NB)
    E = vlerp((0.030, -0.350, 0.560), (0.012, -0.262, 0.440), k)
    A = vlerp((0.0, 0.030, 0.150), (0.0, 0.035, 0.185), k) + np.array([0, 0.30, 0.42]) * in_(t, NB - 0.13, NB, 2.2)  # взгляд уходит вверх, к стеклу
    j = shake(t, [(h, 0.0045, 7.0) for h in L_])
    v = (pt3(*(np.array(E) + j)), pt3(*(np.array(A) - 0.5 * j)), 47.0, 1.2 * sin(t * 2.1))
    pl, pu, pv = z2.places(who)
    if "no" not in _Q:
        _Q["no"] = copy.copy(pl)
        _Q["no"].tn = np.array(pl.tn) * [0.66, 0.66, 0.86]
    N_ = Heap()
    N_.add(z2.back(tx), BT)
    Mb = BT @ T_(0, 0, -0.0025 * hit)
    N_.add(S_.bag(tx, 0.44), Mb)
    if "dno" not in _Q:
        g = Geo()
        g.box((0, 0, 0.040), (0.44, 0.215, 0.010), S_.LINE, ch=0.004)
        _Q["dno"] = g.done()
    N_.add(_Q["dno"], Mb)
    pada(N_, tx, Mb @ T_(0, 0, -0.012), t, L_)
    # вывески едут мимо окна: на каждый удар — новый цвет, свет проходит по сумке слева направо
    i = max(0, sum(t >= h - 0.10 for h in L_) - 1)
    z = (t - (L_[i] - 0.10)) / dl
    on = io_(z, 0.0, 0.22) * (1 - 0.65 * io_(z, 0.55, 1.0))
    N_.light(pt3(mix(-0.55, 0.55, cl(z)), 0.02, 0.62), OGNI[i], 1.05, 1.25 * on)
    N_.light(pt3(mix(-0.75, -0.10, cl(z)), -0.30, 0.45), OGNI[i], 0.80, 0.55 * on)
    N_.light(pt3(0.0, -0.10, 0.80), "ffd9a0", 1.10, 0.42)
    sd = (pt3(0, 0, 0.18), 0.62)

    def over(c):
        x = mix(-200, W + 200, cl(z))
        p_ = pt(sh=rad(x, 260, 1150, [C(OGNI[i], 0.34 * on), C(OGNI[i], 0.12 * on), C(OGNI[i], 0.0)], [0, 0.45, 1]))
        p_.setBlendMode(skia.BlendMode.kScreen)
        c.drawPaint(p_)
        c.drawRect(skia.Rect.MakeWH(W, H), pt(sh=rad(540, 860, 1260, [C("050818", 0.0), C("050818", 0.0), C("050818", 0.72)], [0, 0.46, 1])))

    return [Far((d["pl"], X, v, ((-9, y - 8, 2), 26.0), None), soft=5.0, dim=0.82), Near((_Q["no"], N_, v, sd, None), S=int(os.environ.get("TEN", 2048))), over]


def salon(t):
    """Одним ходом: сумка — рывок — окно, в котором Вадим всё меньше, — утро — телефон на деньгах."""
    d, who = night.street(), people()
    tx = who["tx"]
    day = t >= TD
    B0 = z2.BASE
    y = 0.0 if day else way9(t)
    BT = T_(0, y, 0) @ B0
    pt3 = lambda *v: (BT @ np.array([*v, 1.0]))[:3]
    w3 = lambda *v: (B0 @ np.array([*v, 1.0]))[:3]
    X = Heap()
    town(X)
    if not day:
        lamplight(X, y - 14, 1)
        night.flow(X, t, seed=9, n=24, hole=(-9.0, 14, 52), eye=(-9.0, y))
    E, A, f = cam9(t)
    u = t - TG
    gas = spring(u * 30, 0, 1.0, 0.16) if u > 0 else 0.0
    j = shake(t, [(TG, 0.010, 7.0)]) + (0.0016 * np.array([sin(t * 43), 0.4 * sin(t * 51), sin(t * 37 + 1)]) * io_(u, 0.2, 1.2) if 0 < u and not day else 0)
    if NW and NB <= t < NB + 0.20:
        A = A - np.array([0, 0.25, 0.55]) * (1 - (t - NB) / 0.20) ** 2.4
    if t < NA:  # рука не решается
        j = j + 0.0011 * np.array([sin(t * 23), 0, sin(t * 31)]) * io_(t, w_(5, 2), NA)
    if NW and NB <= t < TG:  # он бьёт по крышке багажника
        j = j + shake(t, [(TK, 0.0045, 6.0), (TK2, 0.0030, 6.0)])
    v = (pt3(*(E + j)), pt3(*(A - 0.5 * j)), f, 0.7 * sin(t * 1.3) + 1.5 * gas * (not day))
    pl, pu, pv = z2.places(who)
    if day:
        pl, pu = lit9(who)
    # за стеклом
    V_ = Heap()
    V_.add(z2.boot(), BT)
    if not day:
        s, vv = run9(t)
        if u < 0.16:  # стоит у багажника, ладони на стекле
            br = sin(2 * pi * t * 0.8)
            slip = in_(u, 0.0, 0.16)
            A_ = [(q, (q * 0.27, 0.52 + 0.05 * slip, 1.150 + 0.008 * br - 0.10 * slip), (q * -0.10, 1, 0.05), (0, 0.05, 1.0), "open2", (0.9, -0.6, -0.5)) for q in (-1, 1)]
            m = step(t, (0, "shutM"), (w_(4, 0), "talkM"), (w_(4, 1), "callM"), (w_(4, 3), "talkM"), (w_(4, 4) + 0.3, "shutM"), (w_(5), "callM"), (w_(5, 1), "talkM"), (w_(5, 2), "callM"), (w_(5, 2) + 0.4, "shutM"), (TG, "yellM"))
            if NW and t >= NB - 0.5:
                obvinil(V_, tx, B0 @ T_(0.02, 1.86, -0.565) @ R_("z", 180), t, slip, br)
            else:
                Y.stoit(V_, tx, B0 @ T_(0.02, 1.86, -0.565) @ R_("z", 180), "vadim", "navy", A_, tilt=22 - 4 * slip, mouth=m, jaw=2.5, nod=5 + 1.5 * br, roll=3)
        else:
            q = cl((u - 1.7) / 0.8)
            ph = s / 2.15
            M = T_(-9.02 + 0.05 * sin(2 * pi * ph), -2.34 + s, 0.0)
            Y.bezhit(V_, tx, M, ph, tilt=15.0 - 9 * q, reach=(0.5 + 0.5 * io_(u, 0.2, 0.6)) * (1 - io_(u, 1.9, 2.5)), A=0.42 * min(1.0, vv / 5.2) + 0.02, eyes="yell", mouth=step(u, (0, "yellM"), (0.8, "callM"), (1.0, "yellM"), (1.9, "callM"), (2.4, "shutM")), jaw=5.0)
            V_.light((-9.0, -2.34 + s - 2.2, 2.6), "ffd08a", 4.0, 0.55)
            sv = ((-9.02, -2.34 + s, 0.9), 1.7)
        V_.light(pt3(0, 1.55, 0.05), "ff2a34", 1.9 + 1.2 * io_(u, 0.1, 0.6), 1.05 * (1 - 0.35 * io_(u, 0.3, 1.2)))
        V_.light(pt3(-0.9, 1.5, 1.6), "ffc880", 3.0, 0.5)
        V_.light(pt3(0.9, 3.4, 1.2), "86b0ff", 3.0, 0.45)
    if day or u < 0.16:
        sv = (pt3(0, 1.7, 0.4), 1.5)
    # салон
    N_ = Heap()
    N_.add(z2.back(tx), BT)
    if NW:  # щель между стеклом и потолком
        if "schel" not in _Q:
            g = Geo()
            (_, _, _), (y1, z1_, w1) = z2.RW
            g.face([(-0.80, y1 + 0.004, z1_ - 0.004), (0.80, y1 + 0.004, z1_ - 0.004), (0.80, y1 - 0.02, z1_ + 0.075), (-0.80, y1 - 0.02, z1_ + 0.075)], z2.SHELF)
            _Q["schel"] = g.done()
        N_.add(_Q["schel"], BT)
    lean = -2.2 * gas * (not day)
    Mb = BT @ T_(0, 0.03, 0) @ R_("x", lean) @ T_(0, -0.03, 0)
    N_.add(S_.bag(tx, 0.44), Mb)
    D.pile(N_, tx, Mb @ T_(0, 0, -0.012 + 0.010 * max(0.0, gas) * (not day)), lambda x: io_((0.44 - x) / 0.17), None)
    if u > 0:  # рывок выбросил несколько купюр
        for i, (p, (x_, s_, al), ul, v_, k_) in enumerate(LOOSE):
            e_ = cl(u / ul)
            w = max(0.0, u - ul - 0.12)  # пока машина разгоняется, держит, потом ползёт быстрее
            s_ = max(s_ - v_ * (0.055 * w + 0.055 * w * w), 0.05 + 0.02 * (i % 3))
            Q = np.array([x_ + 0.02 * sin(1.7 * w + i) * min(1.0, w), 0.175 + 0.17 * s_ + 0.012 * sin(pi * s_), -0.01 + 0.50 * s_]) + np.array([0, -0.947, 0.322]) * (0.004 + 0.0006 * i)
            P = np.array(p) * (1 - e_) + Q * e_ + np.array([0, -0.05, 0.13]) * 4 * e_ * (1 - e_)
            g_ = (1 - e_) ** 1.2 * (-1) ** i
            N_.add(D.loose(tx, k_), BT, **lezhit(D.loose(tx, k_), T_(*P) @ R_("x", 71.2 - 330 * g_) @ R_("z", al + 200 * g_ + 9 * sin(0.8 * w + 2 * i) * min(1.0, w)), 0.0035 + 0.0006 * i))
    if day:
        N_.light(pt3(0.05, 0.30, 0.75), "ffc27a", 1.3, 0.42)
        N_.light(pt3(-0.7, -0.2, 0.60), "8fb4ff", 1.0, 0.28)
        on = io_(t, TP + 0.02, TP + 0.14) * (1 - io_(t, TE - 0.30, TE - 0.14))
        N_.light(pt3(*(FC + FN * 0.05)), "9cc0ff", 0.30, 0.8 * on)
    else:
        N_.light(pt3(0.0, -0.10, 0.80), "ffd9a0", 1.15, 0.62 * (1 - 0.45 * io_(u, 0.0, 0.5)))
        N_.light(pt3(0.10, 0.55, 0.62), "ff3a34", 0.75, 0.55)
        N_.light(pt3(-0.7, 0.0, 0.55), "6a9aff", 0.9, 0.35)
        q = 0.5 + 0.5 * sin(2 * pi * y / 32.0)  # фонари бегут над крышей
        N_.light(pt3(0.0, 0.35, 0.85), "ffc070", 0.9, 0.7 * q**3 * io_(u, 0.5, 1.5))
    U_ = Heap()
    U_.add(z2._Z["f"], BT)
    U_.light(pt3(0.0, 0.0, 0.70), "ffc890" if day else "ffd9a0", 0.55, 0.5)
    sd = (pt3(0, 0, 0.18), 0.62)

    def frame9(view, k):
        (y0, z0, w0), (y1, z1_, w1) = z2.RW
        q = np.array([pt3(-w0, y0, z0), pt3(w0, y0, z0), pt3(w1, y1, z1_), pt3(-w1, y1, z1_)])
        return (q, *p2(view, k, q))

    def glass(c):
        k = c.getTotalMatrix().getScaleX()
        view = View(*v[:3], int(round(W * k)), int(round(H * k)), v[3])
        q, x, y_, dd = frame9(view, k)
        if (dd < 0.05).any():
            return
        c.save()
        c.clipPath(poly(list(zip(x.tolist(), y_.tolist()))), doAntiAlias=True)
        ax, xx = un(q[3] + q[2] - q[0] - q[1]), un(q[1] - q[0])
        M = fr((q[0] + q[1] + q[2] + q[3]) / 4, xx, np.cross(ax, xx), ax)
        if day:
            g = float(p2(view, k, w3(0, 40, 6.6))[0]), float(p2(view, k, w3(0, 40, 6.6))[1])
            p_ = pt(sh=rad(*g, 620, [C("fff2c8", 0.95), C("ffc878", 0.50), C("ff9a5c", 0.0)], [0, 0.22, 1]))
            p_.setBlendMode(skia.BlendMode.kScreen)
            c.drawPaint(p_)
        else:
            c.drawPaint(pt("0a1434", 0.12))
            rain(c, view, k, t, v=(0, 3 + 9 * io_(u, 0.3, 2.0) * (u > 0), 0), n=260, seed=3, near=1.4, a=0.42)
        for i, (a_, b_, r_, v_, e_) in enumerate(z1._D1[:170 if not day else 120]):
            big = i % 7 == 0
            rr_ = 0.0052 + 0.002 * r_ if big else 0.0014 + 0.0034 * r_**2.2
            X_ = (a_ - 0.5) * 1.15
            Z_ = 0.23 - ((b_ + (0.05 + 0.12 * v_) * t * big * (0.3 if day else 1)) % 1.0) * 0.46
            P = (M @ np.array([[X_, 0, Z_, 1.0], [X_, 0, Z_ + rr_, 1.0]]).T).T[:, :3]
            px, py, _ = p2(view, k, P)
            q_ = float(py[0] - py[1])
            px, py = float(px[0]), float(py[0])
            if q_ < 0.6:
                continue
            if big:
                c.drawPath(L.taper([(px, py), (px + q_ * 0.5, py - q_ * 5), (px, py - q_ * 11)], [q_ * 1.2, q_ * 0.7, 0.3], 8), pt("ffe6c8" if day else "c4d6ff", 0.16))
            tone = [C("7a3a30", 0.55), C("d08050", 0.30), C("fff0c8", 0.85)] if day else [C("0a1230", 0.65), C("4a3050", 0.30), C("ffc8c0", 0.62)]
            c.drawPath(ell(px, py, q_ * 0.85, q_), pt(sh=lin(px, py - q_, px, py + q_, tone, [0, 0.55, 1])))
            c.drawPath(ell(px - q_ * 0.26, py - q_ * 0.30, q_ * 0.20, q_ * 0.24), pt("ffffff", 0.9))
        for i in range(9):  # нити обогрева
            s_ = (i + 0.7) / 9.4
            u_, z_, _ = p2(view, k, np.array([q[0] + (q[3] - q[0]) * s_, q[1] + (q[2] - q[1]) * s_]))
            c.drawLine(float(u_[0]), float(z_[0]), float(u_[1]), float(z_[1]), pt("c86a4a" if day else "ff9a80", 0.20, 1.6))
        if not day:
            g_ = (0.55 + 0.10 * sin(t * 9)) * (1 - 0.55 * io_(u, 0.2, 1.6) * (u > 0))
            p_ = pt(sh=rad(float(x[0] + x[1]) / 2, float(y_[0]) + 40, float(x[1] - x[0]) * 0.62, [C("ff2a30", g_), C("ff2038", g_ * 0.45), C("ff2038", 0.0)], [0, 0.5, 1]))
            p_.setBlendMode(skia.BlendMode.kScreen)
            c.drawPaint(p_)
        c.drawPath(poly([(x[0] + 60, y_[0]), (x[0] + 190, y_[0]), (x[3] + 330, y_[3]), (x[3] + 230, y_[3])]), pt("d5e6ff", 0.07))
        c.restore()

    def over(c):
        k = c.getTotalMatrix().getScaleX()
        view = View(*v[:3], int(round(W * k)), int(round(H * k)), v[3])
        if day:
            _, x, y_, dd = frame9(view, k)
            if (dd > 0.05).all():  # лучи из окна в салон
                a = float(p2(view, k, w3(0, 40, 6.6))[0]), float(p2(view, k, w3(0, 40, 6.6))[1])
                c.save()
                for i, (q0, q1, al) in enumerate(((0.04, 0.24, 0.10), (0.33, 0.42, 0.07), (0.55, 0.80, 0.11), (0.88, 0.97, 0.06))):
                    P0, P1 = (np.array([x[0] + (x[1] - x[0]) * q, y_[0] + (y_[1] - y_[0]) * q]) for q in (q0, q1))
                    dx = lambda P: (P[0] - a[0]) * 1.5
                    F_ = poly([tuple(P0), tuple(P1), (P1[0] + dx(P1), P1[1] + 1100), (P0[0] + dx(P0), P0[1] + 1100)])
                    p_ = pt(sh=lin(0, float(y_[0]), 0, float(y_[0]) + 1000, [C("ffd9a0", al * (1 + 0.15 * sin(t * 1.1 + i))), C("ffd9a0", 0.0)]), blur=10)
                    p_.setBlendMode(skia.BlendMode.kScreen)
                    c.drawPath(F_, p_)
                c.restore()
            if t > TP - 0.30:
                k_ = pop(t, TP - 0.02, 0.26, 1.1)
                o = FC + FN * (0.004 + 0.10 * (1 - min(1.0, k_)))
                for off, fn in ((np.array([0.010, -0.007, -0.010]), None), (-FN * 0.0085, 1), (0 * FN, 2)):
                    P = [pt3(*(o + off + FX * sx * FW9 / 2 + FY * sy * FH9 / 2)) for sx, sy in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
                    if t < TP - 0.02:
                        continue
                    if fn is None:
                        pic(c, view, k, P, 673, 1383, lambda c: c.drawPath(rr(0, 0, 673, 1383, 92), pt("2a0c10", 0.55, blur=46)))
                    elif fn == 1:
                        pic(c, view, k, P, 673, 1383, lambda c: c.drawPath(rr(-4, -4, 681, 1391, 96), pt("3a2a34")))
                    else:
                        pic(c, view, k, P, 673, 1383, lambda c: telefon(c, t))
            fl = max(0.0, 1 - (t - TD) / 0.42) ** 1.6  # вспышка солнца на переходе
            if fl > 0:
                c.drawPaint(pt("fff0cc", fl))
        else:
            fl = in_(t, TD - 0.16, TD, 2.2) * 0.75
            if fl > 0:
                p_ = pt(sh=rad(540, 830, 1300, [C("fff0cc", fl), C("ffc880", fl * 0.8), C("ff9a5c", fl * 0.4)], [0, 0.4, 1]))
                c.drawPaint(p_)
        c.drawRect(skia.Rect.MakeWH(W, H), pt(sh=rad(540, 860, 1260, [C("050818", 0.0), C("050818", 0.0), C("180810" if day else "050818", 0.55 if day else 0.66)], [0, 0.46, 1])))

    far = Far(((zarya() if day else d["pl"]), X, v, ((-9, y - 8, 2), 26.0), None), soft=4.0 if day else 5.0, dim=0.96 if day else 0.82)
    return [far, Near((pv, V_, v, sv, None), S=1024), glass, Near((pl, N_, v, sd, None), S=int(os.environ.get("TEN", 2048))), Near((pu, U_, v, sd, None), S=256), over]


# ------------------------------------------------------------ то же боковое окно утром: следы ладоней
def print_(s):
    """Отпечаток ладони: где стекло протёрто и где остались жирные следы. Картинка и её место в миллиметрах."""
    if ("p", s) not in _Q:
        pose = "open1"
        V, T, J_ = B_._hand(pose)
        x0, x1, y0, y1 = B_._box(pose)
        k = 5.0
        w, h = x1 - x0, y1 - y0
        ux = (lambda x: x1 - x) if s > 0 else (lambda x: x - x0)
        P = np.stack([ux(V[:, 0]), y1 - V[:, 1]], 1) * k
        m = np.zeros((int(h * k), int(w * k)), "u1")
        for q in np.round(P[T] * 16).astype("i4"):
            cv2.fillConvexPoly(m, q, 255, cv2.LINE_8, 4)
        soft = cv2.GaussianBlur(cv2.erode(m, np.ones((9, 9), "u1")), (0, 0), 5.0).astype("f4")
        yy, xx = np.mgrid[0:m.shape[0], 0:m.shape[1]].astype("f4") / k
        dx = (xx - float(ux(0.0))) / 34.0
        soft *= np.clip((y1 - 3.0 - 9.0 * dx * dx - yy) / 20.0, 0, 1) ** 0.8  # пята ладони легла мягко, запястье стекла не касалось
        img = np.zeros((*m.shape, 4), "u1")
        img[..., 3] = soft
        _Q[("p", s)] = skia.Image.fromarray(np.ascontiguousarray(img), colorType=skia.kRGBA_8888_ColorType), w, h, float(ux(0.0)), float(y1)
    return _Q[("p", s)]


STEK = {1: ((-0.026, 0.092, 9.0), (-0.009, 0.040, 6.5), (0.015, 0.070, 8.0)), -1: ((-0.020, 0.036, 6.5), (0.004, 0.085, 9.5), (0.021, 0.056, 7.0))}  # дорожки: где, длина, толщина
PALMS = ((1, (-0.071, 0.030, 5.0)), (-1, (0.068, 0.002, -7.0)))  # чуть ближе к середине, чем были ладони: оба следа целиком в кадре


def sled(t):
    """Окно без Вадима: солнце, капли, два следа там, где он держал ладони."""
    who = people()
    base = T_(*W0) @ R_("z", -AZ)
    pt3 = lambda *v: (base @ np.array([*v, 1.0]))[:3]
    u = t - TE
    X = Heap()
    town(X)
    N_ = Heap()
    N_.add(window(), base)
    N_.light(pt3(0.10, 0.25, 0.10), "ffb468", 1.0, 0.8)
    k0 = io_(u, 0.0, END9 - TE)
    v = (pt3(0.0, -GY + 0.012 - 0.035 * k0, 0.0), pt3(0.0, 0.0, 0.0), 24.0, 0.0)
    sd = (pt3(0, 0.2, 0), 1.3)
    SUN = (560.0, 610.0)

    def sky(c):
        p_ = pt(sh=rad(*SUN, 900, [C("fff6d8", 1.0), C("ffd890", 0.75), C("ffa868", 0.32), C("ff9a5c", 0.0)], [0, 0.16, 0.45, 1]))
        p_.setBlendMode(skia.BlendMode.kScreen)
        c.drawPaint(p_)
        c.drawCircle(*SUN, 92, pt("fffdf0", 1, blur=9))

    def over(c):
        k = c.getTotalMatrix().getScaleX()
        view = View(*v[:3], int(round(W * k)), int(round(H * k)), v[3])
        q = [pt3(-0.8, 0, 0.214 + 0.8 * math.tan(rad_(4.5))), pt3(0.8, 0, 0.214 - 0.8 * math.tan(rad_(4.5))), pt3(0.8, 0, -0.186 + 0.8 * math.tan(rad_(2))), pt3(-0.8, 0, -0.186 - 0.8 * math.tan(rad_(2)))]
        x, y, _ = p2(view, k, np.array(q))
        c.save()
        c.clipPath(poly(list(zip(x.tolist(), y.tolist()))), doAntiAlias=True)
        gone = io_(t, w_(12, 4), END9)  # на «никогда» следы затягивает
        # запотевшее стекло, в нём протёртые ладони
        c.saveLayer(None, None)
        c.drawPaint(pt(sh=rad(*SUN, 1500, [C("fff0d8", 0.48), C("ffe4d0", 0.62), C("dccfe6", 0.72)], [0, 0.4, 1])))
        for s, (px, pz, a) in PALMS:
            im, w, h, ox, oy = print_(s)
            fy = np.array([sin(rad_(a)), cos(rad_(a))])
            fx = np.array([cos(rad_(a)), -sin(rad_(a))])
            o = np.array([px, pz - 0.070])
            pos = lambda X_, Y_: o + (fx * (X_ - ox) + fy * (oy - Y_)) * 0.70e-3
            P = [pt3(q_[0], 0, q_[1]) for q_ in (pos(0, h), pos(w, h), pos(w, 0), pos(0, 0))]

            def wipe(c):
                p_ = skia.Paint(BlendMode=skia.BlendMode.kDstOut, AntiAlias=True, Alphaf=1 - 0.62 * gone)
                c.drawImageRect(im, skia.Rect.MakeWH(w * 8, h * 8), skia.SamplingOptions(skia.FilterMode.kLinear), p_)

            pic(c, view, k, P, w * 8, h * 8, wipe)
            for x_, n_, w0 in STEK[s]:  # из-под ладони текут дорожки
                n_ = n_ * (0.45 + 0.55 * io_(u, 0.0, 2.6))
                A_, B2 = o + fx * x_ + fy * 0.030, o + fx * x_ + np.array([0.0, -n_])
                x2, y2, _ = p2(view, k, np.array([pt3(A_[0], 0, A_[1]), pt3(B2[0], 0, B2[1])]))
                x2, y2 = x2.tolist(), y2.tolist()
                p_ = pt(sh=lin(0, y2[0], 0, y2[1], [C("000000", 0.0), C("000000", 0.85), C("000000", 0.85)], [0, 0.42, 1]))
                p_.setBlendMode(skia.BlendMode.kDstOut)
                c.drawPath(L.taper([(x2[0], y2[0]), (x2[0] + 2, mix(y2[0], y2[1], 0.35)), (x2[0] - 1.5, mix(y2[0], y2[1], 0.7)), (x2[1], y2[1])], [w0, w0 * 0.8, w0 * 0.7, w0], 16), p_)
        c.restore()
        for s, (px, pz, a) in PALMS:  # капли на концах дорожек
            fx = np.array([cos(rad_(a)), -sin(rad_(a))])
            o = np.array([px, pz - 0.070])
            for i, (x_, n_, w0) in enumerate(STEK[s]):
                n_ = n_ * (0.45 + 0.55 * io_(u, 0.0, 2.6))
                q_ = o + fx * x_ + np.array([0.0, -n_])
                x2, y2, _ = p2(view, k, pt3(q_[0], 0, q_[1]))
                X2, Y2, r = float(x2), float(y2), w0 * 0.85
                c.drawPath(ell(X2, Y2, r * 0.86, r * 1.15), pt(sh=lin(X2, Y2 - r, X2, Y2 + r, [C("9a4a34", 0.75), C("f0a060", 0.45), C("fff6d8", 0.95)], [0, 0.55, 1])))
                c.drawPath(ell(X2 - r * 0.25, Y2 - r * 0.35, r * 0.2, r * 0.25), pt("ffffff", 0.95))
        glassdrops(c, view, k, 2.0 + 0.4 * u, base)
        c.drawPath(poly([(-60, 1250), (300, -80), (440, -80), (60, 1400)]), pt("fff0d8", 0.10))
        c.drawPath(poly([(110, 1500), (520, -80), (560, -80), (150, 1540)]), pt("fff0d8", 0.08))
        c.restore()
        c.drawRect(skia.Rect.MakeWH(W, H), pt(sh=rad(540, 820, 1240, [C("180810", 0.0), C("180810", 0.0), C("180810", 0.50)], [0, 0.50, 1])))
        fl = max(0.0, 1 - u / 0.30) ** 1.6 * 0.55
        if fl > 0:
            c.drawPaint(pt("fff0cc", fl))

    if "sp" not in _Q:
        p = copy.copy(who["pl"])
        p.tn = np.array([1.30, 1.05, 0.92])
        _Q["sp"] = p
    return [Far((zarya(True), X, v, sd, None), soft=8.0, dim=0.96, over=sky), Near((_Q["sp"], N_, v, sd, None), S=2048), over]


SHOTS = [(okno9, 0.0, None), (salon, TB, None)] + ([(noch, NA, None), (salon, NB, None)] if NW else []) + [(sled, TE, None)]
TITLES = [
    ([("И", w_(0)), ("вот", w_(0, 1)), ("снова", w_(0, 2)), ("|это", w_(0, 3)), ("окно.", w_(0, 4))], w_(1) - 0.08),
    ([("«Ты", w_(1)), ("меня", w_(1, 1)), ("|в", w_(1, 2)), ("это", w_(1, 3)), ("втянул!»", w_(1, 4))], w_(2) - 0.08),
    ([("Ради", w_(2)), ("твоего", w_(2, 1)), ("|клуба", w_(2, 2))], w_(2, 3) - 0.03),
    ([("он", w_(2, 3)), ("влез", w_(2, 4)), ("в", w_(2, 5)), ("долги", w_(2, 6)), ("|на", w_(2, 7)), ("работе.", w_(2, 8))], w_(3) - 0.08),
    ([("Не", w_(3)), ("вернёт —", w_(3, 1)), ("|уволят.", w_(3, 2))], w_(4) - 0.08),
    ([("Деньги", w_(4)), ("у", w_(4, 1)), ("тебя", w_(4, 2)), ("|за", w_(4, 3)), ("спиной,", w_(4, 4))], w_(5) - 0.04),
    ([("просто", w_(5)), ("|протяни", w_(5, 1)), ("руку.", w_(5, 2))], (n_(0) if NW else w_(6)) - 0.08),
    *([
        ([("Но", n_(0)), ("ты", n_(0, 1)), ("всю", n_(0, 2)), ("|ночь", n_(0, 3)), ("спасал", n_(0, 4))], n_(0, 5) - 0.03),
        ([("их", n_(0, 5)), ("от", n_(0, 6)), ("|мошенников,", n_(0, 7))], n_(1) - 0.04),
        ([("а", n_(1)), ("он", n_(1, 1)), ("решил,", n_(1, 2))], n_(1, 3) - 0.03),
        ([("что", n_(1, 3)), ("ты", n_(1, 4)), ("с", n_(1, 5)), ("ними", n_(1, 6)), ("|заодно.", n_(1, 7))], w_(6) - 0.06),
    ] if NW else []),
    ([("И" if NW else "А", w_(6)), ("ты", w_(6, 1)), ("жмёшь", w_(6, 2)), ("|на", w_(6, 3)), ("газ:", w_(6, 4))], w_(7) - 0.05),
    ([("«Получишь", w_(7)), ("|завтра.", w_(7, 1))], w_(8) - 0.05),
    ([("Помучайся».", w_(8))], w_(9) - 0.20),
    ([("Завтра", w_(9)), ("|наступает.", w_(9, 1))], w_(10) - 0.10),
    ([("Ты", w_(10)), ("звонишь", w_(10, 1)), ("ему,", w_(10, 2))], w_(11) - 0.05),
    ([("а", w_(11)), ("он", w_(11, 1)), ("не", w_(11, 2)), ("берёт", w_(11, 3)), ("|трубку.", w_(11, 4))], w_(12) - 0.12),
    ([("И", w_(12)), ("больше", w_(12, 1)), ("не", w_(12, 2)), ("возьмёт", w_(12, 3)), ("|никогда.", w_(12, 4))], END9),
]
DUR = END9

"""К19–К22: шефу — подпись, Мише — деньги, Юле ничего → ей девятнадцать, это она подсунула диск → краска на богачей → визитка тебе."""
from listy import *
from listy import _K
from poza import FING
import night
import r04, r05, r06
import rooms

T19 = r06.T19
SIG_ = at("подпись, Мише") - 0.02
T19b = at("Мише — деньги") - 0.05
USD = at("деньги. А") - 0.02
T19c = at("А Юле") - 0.05
NIL = at("ничего. Ей") - 0.04
T20 = at("Ей девятнадцать") - 0.06
N19 = at("девятнадцать") + 0.10
T20b = at("это она") - 0.06
LAY = at("подсунула") + 0.10  # диск лёг на лоток
HIP = at("диск с бегемотами") + 0.02  # на экране бегемоты
T21 = at("Богачей в") - 0.10
CLK = at("Богачей в") + 0.30  # чокнулись
JUP = at("она обливает") - 0.12
POUR = at("обливает") + 0.02
HIT = POUR + 0.26  # краска долетела до голов
LENS = at("краской") + 0.30  # и залила стекло
T22 = at("а тебе") + 0.05
CARD = at("визитку") + 0.06
T23 = at("Ты звонишь") - 0.06


# ------------------------------------------------------------ рисунки
def sign6(c):
    """Договор в руке шефа: видно, где подписать."""
    w, h = 21, 29.7
    c.drawRect(skia.Rect.MakeWH(w, h), pt("fffdf6"))
    c.drawRect(skia.Rect.MakeWH(w, 4.2), pt("1f4ab0"))
    fit = lambda s, y, z, p, m=17.6: lab(c, s, w / 2, y, z * min(1, m / lwid(s, z, BLACK())), BLACK(), pt(p))
    fit("БАНК «МЕГАПОЛИС»", 2.2, 1.7, "ffffff"), fit("КРЕДИТ", 7.4, 3.6, "1b2350", 14.5), fit("24 000 000 €", 11.6, 3.0, "d8283c")
    for i in range(6):
        c.drawLine(2.2, 14.9 + i * 1.25, 18.8 - (5 if i == 5 else 0), 14.9 + i * 1.25, pt("9aa4cc", 1, 0.34))
    c.drawRect(skia.Rect.MakeXYWH(1.6, 22.2, 17.8, 4.5), pt("fff0a8"))
    c.drawLine(2.4, 26.0, 18.6, 26.0, pt("1b2350", 1, 0.22))
    fit("ТВОЯ ПОДПИСЬ", 27.9, 1.3, "6a74a4", 12)


def here6(c):
    """Стикер-стрелка «сюда»."""
    c.drawPath(poly([(0, 0), (9, 0), (12, 2.5), (9, 5), (0, 5)]), pt("ff4a4a"))
    lab(c, "СЮДА", 5.1, 2.6, 2.5 * min(1, 7.6 / lwid("СЮДА", 2.5, BLACK())), BLACK(), pt("ffffff"))


def draw7(tx):
    tx.add("sign6", 21, 29.7, sign6, 30), tx.add("here6", 12, 5, here6, 30)


V5.EXTRA5.append(draw7)
SHEET = mat2("ffffff", "f4eef6", "a8a0cc", "2a2450", "ffffff", "c8c0ec", hard=1, tex=1, line=0.6, hiw=0.1)
STICK = mat2("ffffff", "f0e4e8", "a89ac0", "4a1028", "ffffff", "e0b0b8", hard=1, tex=1, line=0.6, hiw=0.1)


def mixf(a, b, k):
    """Пальцы между двумя готовыми формами."""
    A, B = FING[a], FING[b]
    return [tuple(mix(x, y, k) for x, y in zip(p, q)) for p, q in zip(A[:5], B[:5])] + [mix(A[5], B[5], k)]


# ------------------------------------------------------------ шефу — подпись
def sheet6():
    if "sh6" not in _K:
        g = Geo()
        w, h, n = 0.262, 0.370, 9
        x = np.linspace(-w / 2, w / 2, n)
        for s in (-1, 1):  # лист чуть выгнут
            for i in range(n - 1):
                y = lambda v: 0.10 * v * v * 4 + s * 0.0006
                P = [(x[i], y(x[i]), 0), (x[i + 1], y(x[i + 1]), 0), (x[i + 1], y(x[i + 1]), h), (x[i], y(x[i]), h)]
                if s < 0:
                    u0, u1 = (x[i] + w / 2) / w * 21, (x[i + 1] + w / 2) / w * 21
                    g.face(P, SHEET, atlas().uv("sign6", (u0, 29.7), (u1, 29.7), (u1, 0), (u0, 0)))
                else:
                    g.face(P[::-1], V5.FOLDK[2])
        _K["sh6"] = g.done()
        g = Geo()
        k = 0.142 / 12
        A_ = [(0, 5), (9, 5), (12, 2.5), (9, 0), (0, 0)]
        g.face([(-0.138 + a_ * k, -0.010, 0.031 - b_ * k) for a_, b_ in A_], STICK, atlas().uv("here6", *A_))
        _K["hr6"] = g.done()
    return _K["sh6"], _K["hr6"]


def s19a(t):
    """Шеф за столом тянет тебе договор и ручку, на «подпись» прилипает стрелка «сюда»."""
    pl = p5.inplace("p8a", (-0.50, -0.50, 0.70))
    m = kto("shef")
    X = Heap()
    X.add(kab.boss(True), T_(*O7)).add(kab.curtains(1.0, t), T_(*O7))
    X.add(kab.chair(), T_(*L7(0.20, -1.75, 0.0)) @ R_("z", 196))
    X.light(L7(-0.51, -3.24, 1.03), "ffe6b0", 0.95, 0.75), X.light(L7(0.1, -3.6, 2.6), "ffd6a4", 2.2, 0.35, (0, -0.1, -1), 0.70)
    X.light(L7(1.5, -1.3, 2.2), "7fa4ff", 2.4, 0.60)
    u = cl((t - T19) / (T19b - T19))
    k = Q_(io_(t, T19 - 0.05, T19 + 0.42), 20)
    n = t - SIG_
    M = T_(*L7(0.04, -2.72, 0)) @ R_("z", 180)
    p = Poza(m)
    p.spine(8 + 17 * k, 0, -6 + 8 * k)
    p.look(own(M, L7(-0.02, -4.4, 1.36)), 0.92, roll=-4 + 3 * sin(t * 1.8))
    a = 0.012 * sin(t * 5) + (0.03 * sin(cl(n / 0.3) * pi) if n > 0 else 0)
    H1 = np.array([-0.075, mix(0.38, 0.62, k), mix(1.02, 1.055, k)])  # низ листа
    p.arm("L", H1 + [-0.055, -0.085, -0.035], el=(-1, -0.4, -0.5), hand="pinch", dir_=(0.42, 0.85, 0.32), palm=(0.55, -0.15, 0.62))
    H2 = np.array([0.225, mix(0.36, 0.70, k) + a, mix(1.0, 1.13, k)])
    p.arm("R", H2, el=(1, -0.5, -0.5), hand="pinch", dir_=(-0.30, 1, 0.22), palm=(-0.80, -0.1, -0.55))
    e = talk(t, 0.32, 0.45)
    e.update(browL=0.7, squint=0.25)
    X.add(m.mesh(atlas(), p, e), M)
    c = (tip(m, "R", 1) + tip(m, "R", 2)) / 2
    F_ = np.eye(4)
    ax = unit([-0.55, 0.62, 0.40])
    F_[:3, :3] = np.stack([unit(np.cross([0, 0, 1], ax)), np.cross(ax, unit(np.cross([0, 0, 1], ax))), ax], 1)
    F_[:3, 3] = c - ax * 0.055
    if "pn6" not in _K:
        _K["pn6"] = pen(0.150, 0.0068)
    X.add(_K["pn6"], M @ F_)
    s_, h_ = sheet6()
    S0 = M @ T_(H1[0] + 0.045, H1[1] + 0.012, H1[2] - 0.045) @ R_("z", 180) @ R_("z", -9) @ R_("x", 11) @ R_("y", 3 * sin(t * 2.3))
    X.add(s_, S0)
    if n > -0.02:
        q = back(t, SIG_, SIG_ + 0.16, 2.2)
        b = 0.010 * sin(max(0, n) * 11) * exp(-max(0, n) * 1.5)
        X.add(h_, S0 @ T_(0.030 + b, 0.0, 0.0655) @ S_(max(0.02, q)))
    E = vlerp(L7(-0.10, -4.36, 1.36), L7(-0.06, -4.06, 1.30), io_(u, 0, 1))
    at_ = vlerp(L7(-0.02, -3.0, 1.22), L7(0.0, -3.1, 1.185), io_(u, 0, 1))
    v = (E, at_, 45, 0.0)
    return [p5.far(v, 5.0), Near((pl, X, v, (L7(0, -3.0, 1.15), 1.6)), line=0.012, key=76)]


# ------------------------------------------------------------ Мише — деньги
USDM, USDS = lum("8cff7a", 0.85), mat2("3aa860", "1c6c48", "0a2c28", "041410", "c0ffd0", "2c9c60", hard=0, line=0.5, hiw=0.8)


def s19b(t):
    """Миша манит пальцами: «давай», над ладонью загорается доллар."""
    tx = atlas()
    m = kto("misha")
    X, B = Heap(), Heap()
    a, b = p7.bar()
    X.add(a).add(r06.ffloor(int(t / r06.BEAT) % 4)), B.add(b).add(r06.sgn(1), T_(0.02, 1.86, 3.02) @ R_("x", 8))
    M = T_(0.12, -0.74, 0) @ R_("z", 184)
    n = t - USD
    g_ = 0.5 - 0.5 * cos(2 * pi * (t - T19b) / 0.36)
    k = Q_(io_(t, T19b - 0.08, T19b + 0.22), 14)
    w = vlerp((0.27, 0.20, 1.02), (0.255, 0.52, 1.185), k)
    p = stand(m, L=dict(w=(-0.36, -0.06, 1.10), el=(-1, 0.1, 0.2), hand="flat", dir_=(-0.35, 1, -0.1), palm=(0, 0, -1)), R=dict(w=w, el=(1, -0.4, -0.7), hand=mixf("flat", "hold", Q_(0.75 * g_ * (n < 0.05), 8)), dir_=(-0.12, 1, 0.16), palm=(-0.05, -0.16, 1)), spine=(9 * k, 0, 6 * k), head=(-4, -7, 6), gap=0.05)
    e = dict(smile=0.9, browL=0.8, browup=0.3 * k, squint=0.3)
    X.add(m.mesh(tx, p, e), M)
    c = (M @ np.array([*((tip(m, "R", 3) + joint(m, "R", 3, 1) + joint(m, "R", 2, 1)) / 3), 1.0]))[:3]
    if n > -0.02:
        q = back(t, USD - 0.02, USD + 0.18, 2.0)
        if "usd6" not in _K:
            _K["usd6"] = text3("$", BLACK(), 0.165, 0.034, USDM, USDS).done()
        X.add(_K["usd6"], T_(*(c + [0, 0, 0.030 + 0.085 + 0.012 * sin(t * 6)])) @ R_("z", 16 * sin(n * 4.0)) @ S_(max(0.02, q)))
        X.light(c + [0, -0.05, 0.12], "7cff80", 0.62, 0.75 * cl(q))
    r06.barm(B, t, 1.15)
    X.light((-1.3, -0.4, 2.0), "ff60c0", 2.0, 0.5), X.light((1.3, -0.2, 1.8), "50c8ff", 2.0, 0.60)
    B.light((-1.4, 1.2, 2.4), "ff60c0", 3.0, 0.9), B.light((1.5, 1.2, 1.8), "50c8ff", 3.0, 0.8), B.light((0, 1.3, 1.2), "ffb060", 2.4, 0.7), B.light((0, 1.2, 3.0), "ffd060", 2.6, 0.9)
    u = cl((t - T19b) / (T19c - T19b))
    E = np.array([mix(-0.14, -0.04, u), mix(-2.36, -2.22, u), 1.46])
    v = (E, (0.0, -0.7, 1.365), 41, -2.0 + 2 * u)
    return [Far((r06.barpl("p14b", (-0.45, -0.66, 0.60)), B, v, ((0, 2.1, 1.8), 3.0)), soft=5.0, over=lambda c_: r06.spots(c_, t, 9)), Near((r06.barpl("p19b", (-0.62, -0.46, 0.63)), X, v, ((0, -0.8, 1.2), 1.0)), line=0.010, key=77)]


# ------------------------------------------------------------ а Юле ничего: ночной проспект
YP = np.array([14.9, 9.4])  # тротуар


def streetr(t, v, dim=1.0):
    d = night.street()
    X = Heap()
    X.add(d["low"]).add(d["front"]).add(d["high"]).add(d["street"])
    night.flow(X, t, seed=9, n=16, hole=None, eye=(float(v[0][0]), float(v[0][1])))
    X.light((17.0, 9.0, 3.2), "ffc890", 9.0, 0.6)
    return d["pl"], X, v, ((14, 20, 2), 26.0)


def plJ():
    if "p19c" not in _K:
        atlas()
        _K["p19c"] = kab.place((-0.64, -0.44, 0.63), fog=(58, 88, 168, 40.0, 300.0, 0.25, 40.0))
    return _K["p19c"]


def nearst(X):
    """Свет улицы на Юле."""
    x, y = YP
    X.light((x + 1.0, y - 0.3, 2.1), "ffb870", 1.7, 0.55)  # витрина справа
    X.light((x - 1.1, y + 0.7, 2.2), "7fb0ff", 1.8, 0.65)
    X.light((x - 0.2, y + 0.9, 2.3), "ffe2b0", 1.3, 0.55)


def s19c(t):
    """Юля на ночном проспекте: руки из карманов, пустые ладони, пожимает плечами."""
    m = kto("yulia")
    X = Heap()
    x, y = YP
    M = T_(x, y, 0) @ R_("z", 183)
    k = Q_(io_(t, NIL - 0.22, NIL + 0.12), 16)
    s = sin(t * 2.2)
    A = lambda sg: dict(w=vlerp((sg * 0.195, 0.135, 0.93), (sg * 0.335, 0.27, 1.105 + 0.02 * k), k), el=vlerp((sg, -0.75, -0.1), (sg * 0.7, -0.6, -0.6), k), hand="relax" if k < 0.3 else "flat", dir_=vlerp((-sg * 0.25, 0.35, -1), (sg * 0.62, 0.72, 0.10), k), palm=vlerp((-sg, 0.1, 0.1), (0, 0.10, 1), k))
    p = stand(m, L=A(-1), R=A(1), spine=(-1, 2 * s, 2 * s), head=(-5 + 3 * s, -1 + 2 * k, 4 + 7 * k), gap=0.03)
    if k > 0.02:  # плечи вверх
        for q in "LR":
            p.add("clavicle." + q, rot([0, 1, 0], -11 * k * SIDE[q]))
    e = dict(smile=0.35 + 0.35 * k, browup=0.55 * k, browin=0.35, lid=0.0)
    if 61.62 < t < 61.72:
        e["lid"] = 1.0
    X.add(m.mesh(atlas(), p, e), M)
    nearst(X)
    u = cl((t - T19c) / (T20 - T19c))
    E = np.array([x + mix(0.34, 0.12, io_(u, 0, 1)), y - mix(2.20, 1.92, u), 1.12])
    v = (E, (x - 0.02, y, 1.215), 45, 2.0 * (1 - u))
    return [Far(streetr(t, v), soft=2.6, dim=0.92), Near((plJ(), X, v, ((x, y, 1.0), 1.4)), line=0.010, key=78)]


GOLD19 = lum("ffbe3c", 0.45)


def s20a(t):
    """Крупно её лицо, вокруг вспыхивает «19»."""
    m = kto("yulia")
    X = Heap()
    x, y = YP
    M = T_(x, y, 0) @ R_("z", 180)
    u = cl((t - T20) / (T20b - T20))
    p = stand(m, L=None, R=None, spine=(1, 0, 3), head=(mix(-14, 2, io_(u, 0.0, 0.5)), 2 - 2 * u, mix(8, 4, u)), gap=0.03)
    n = t - N19
    e = dict(smile=mix(0.25, 0.7, io_(t, N19 - 0.05, N19 + 0.25)), browup=0.35 * io_(n, 0, 0.15), browin=0.35, lid=1.0 if 62.60 < t < 62.70 else 0.0)
    X.add(m.mesh(atlas(), p, {k: Q_(v_, 12) for k, v_ in e.items()}, (0, 0)), M)
    z = lico(m)[2]
    if "g19" not in _K:
        _K["g19"] = [text3(a, BLACK(), 0.205, 0.045, GOLD19, p9.GOLDSD).done() for a in "19"]
    for i, dx in enumerate((-0.205, 0.200)):
        k = back(t, N19 + 0.09 * i, N19 + 0.20 + 0.09 * i, 2.0)
        if k > 0.02:
            X.add(_K["g19"][i], T_(x + dx, y + 0.20, z + 0.055 + 0.010 * sin(t * 3 + i)) @ R_("z", -10 * (1 if i else -1)) @ S_(k))
            X.light((x + dx * 0.8, y - 0.05, z + 0.02), "ffc860", 0.40, 0.55 * cl(k))
    nearst(X)
    s = shake(t, [(N19, 0.006, 5.0)])
    E = np.array([x + mix(0.10, 0.02, u), y - mix(0.94, 0.80, io_(u, 0, 1)), z - 0.01])
    v = (E + s, np.array([x, y, z - 0.055]) + s, 41, 0.0)
    return [Far(streetr(t, v), soft=6.0, dim=0.92), Near((plJ(), X, v, ((x, y, z - 0.1), 0.55)), line=0.009, key=79)]


# ------------------------------------------------------------ это она подсунула диск
JB = r04.PY + np.array([0.40, 0.50, -r04.PY[2]])  # где стоит


def fake(t):
    """Время экрана в зале: до подмены посёлок, потом бегемоты."""
    return r05.GL - 0.6 + 0.1 * (t - T20b) if t < HIP else min(r05.T11b - 0.05, r05.GL + (t - HIP))


def s20b(t):
    """То же место, что при подмене, только теперь видно, чья рука: диск лёг, камера поднимается — Юля; за ней на экране бегемоты."""
    tx = atlas()
    a, b, D_ = r04.player_()
    m = kto("yulia")
    PY = r04.PY
    X = Heap()
    O = T_(*PY)
    X.add(a, O)
    sl = 0.155 * (1 - io_(t, LAY + 0.14, LAY + 0.32))
    TR = O @ T_(0, -sl, 0)
    X.add(b, TR)
    dc = TR @ T_(0, 0.076, 0.0305)
    c0 = PY + [0.02, -0.085, 0.175]
    lay = io_(t, LAY - 0.30, LAY)
    c = vlerp(c0, (T_(*PY) @ T_(0, -0.155 + 0.076, 0.0305) @ np.array([0, 0, 0, 1.0]))[:3], lay)
    tl = 68 * (1 - lay)
    Md = T_(*c) @ R_("x", tl) @ R_("z", -14 * (1 - lay))
    M = T_(*JB) @ R_("z", 150)
    up = io_(t, LAY + 0.10, LAY + 0.55)  # выпрямляется
    sh = Q_(io_(t, LAY + 0.20, LAY + 0.55) * (1 - io_(t, HIP + 0.62, HIP + 0.85)), 16)  # палец к губам
    g_ = Q_(io_(t, HIP + 0.10, HIP + 0.45), 16)  # оглянулась на экран
    p = Poza(m)
    p.spine(mix(30, 5, up), mix(-4, 0, up), mix(10, 0, up) + 6 * g_)
    face_ = own(M, PY + [-0.10, -1.6, 0.62])
    scr = own(M, (0.0, 0.0, 4.2))
    p.look(vlerp(own(M, c), face_, io_(t, LAY - 0.02, LAY + 0.30)), 0.9, roll=4 * sin(t * 2.1))
    e_ = (M @ np.array([0, 0, 0, 1.0]))[:3]
    # правая рука — у диска, затем к губам
    grip = own(M, (Md @ np.array([0.056, 0, 0, 1]))[:3])
    d_ = own(M, (Md @ np.array([0.0, 0, 0, 1]))[:3]) - own(M, (Md @ np.array([0.30, 0.10, 0.10, 1]))[:3])
    d_ = unit(d_)
    n_ = unit(own(M, (Md @ np.array([0, 0, 1.0, 1]))[:3]) - own(M, (Md @ np.array([0, 0, 0.0, 1]))[:3]))
    w1 = grip - d_ * 0.150 + n_ * 0.030
    mu = p.at("head") + p.g[BONES["head"]] @ np.array([0.0, 0.125, 0.020])
    w2 = mu + np.array([0.045, 0.048, -0.196])
    k = io_(t, LAY + 0.02, LAY + 0.42)
    w = vlerp(w1, w2, k) + np.array([0.10, 0.06, 0.0]) * sin(pi * k)
    if t < LAY:
        grab(p, "R", grip, el=(1, -0.3, -0.7), hand="pinch", dir_=d_, palm=-n_)
    else:
        q_ = Poza(m)
        q_.spine(30, -4, 10)
        grab(q_, "R", grip, el=(1, -0.3, -0.7), hand="pinch", dir_=d_, palm=-n_)
        w1 = q_.at("wrist.R")
        w = vlerp(w1, w2, k) + np.array([0.10, 0.06, 0.0]) * sin(pi * k)
        p.arm("R", w, el=(1, -0.3, -0.7), hand="pinch" if k < 0.25 else "point", dir_=vlerp(d_, (-0.18, 0.06, 1), k), palm=vlerp(-n_, (-0.55, -1, 0.1), k))
    p.arm("L", own(M, PY + [0.36, 0.14, 0.03]), el=(-1, -0.4, 0.2), hand="flat", dir_=(0.3, 1, -0.25), palm=(0, 0, -1)) if up < 0.05 and False else p.arm("L", (-0.23, 0.08, 0.86), el=(-0.6, -1, 0), hand="relax", dir_=(0, 0.3, -1), palm=(1, 0.1, 0))
    e = dict(smile=mix(0.25, 0.85, up), browL=0.6 * up, squint=0.25 * up, purse=0.35 * sh, lid=1.0 if 64.44 < t < 64.52 else 0.0)
    X.add(m.mesh(tx, p, {k_: Q_(v_, 12) for k_, v_ in e.items()}, (0, 0)), M)
    if t < LAY:
        X.add(D_[1], Md)
    elif sl > 0.0:
        X.add(D_[1], dc)
    on = t > LAY + 0.32
    gl = Geo()
    gl.box((0.155, 0.0015, 0.052), (0.066 if not on else 0.076, 0.002, 0.012), r04.LEDP if on else r04.LEDG)
    X.add(gl.done(), O)
    pk = io_(t, HIP, HIP + 0.12)
    X.light(PY + [0.1, -0.35, 0.55], "ffe2c0", 0.95, 0.95)
    X.light(PY + [0.155, -0.06, 0.05], "ff6ab0" if on else "6affb0", 0.28, 0.9)
    X.light(PY + [-0.5, 0.7, 0.75], cmix("8fb0ff", "ff6ab0", pk), 1.3, 0.85)
    X.light(PY + [0.35, 1.1, 1.0], cmix("ffd6a0", "ff80c0", pk), 1.0, 0.7)
    z = io_(t, LAY + 0.02, LAY + 0.60)
    q = cl((t - T20b) / (LAY - T20b))
    f = lico(m)[2]
    E = vlerp(PY + [mix(-0.03, 0.0, q), mix(-0.64, -0.56, q), mix(0.30, 0.275, q)], PY + [-0.05, -0.86, 0.50 + 0.03 * io_(t, HIP, T21)], z)
    at_ = vlerp(PY + [0.035, -0.02, mix(0.15, 0.125, q)], PY + [0.13, 0.45, 0.555], z)
    v = (E, at_, mix(43, 50, z), 0.0)
    s = shake(t, [(HIP, 0.010, 4.0)])
    v = (E + s, at_ + s, v[2], 0.0)
    ft = fake(t)
    return [Far(r05.hallr(ft, v), soft=mix(11.0, 3.0, z), over=lambda c_: r05.screen(c_, v, ft)), Near((p5.inplace("p20b", (-0.60, -0.46, 0.65)), X, v, (tuple(PY + [0.2, 0.2, 0.3]), 1.0)), line=0.010, key=80)]


# ------------------------------------------------------------ краска на людях
def drips(q, n, lo, hi, a0=-pi, a1=pi):
    """Нижний край краски вокруг оси: n потёков, длины случайные. Возвращает f(угол)."""
    c = np.linspace(a0, a1, n + 1)
    c = (c[:-1] + c[1:]) / 2 + q.uniform(-0.25, 0.25, n) * (a1 - a0) / n
    l_ = q.uniform(lo, hi, n)
    w_ = (a1 - a0) / n * q.uniform(0.17, 0.30, n)

    def f(a):
        r = np.zeros_like(a)
        for c_, l1, w in zip(c, l_, w_):
            d = (a - c_ + pi) % (2 * pi) - pi
            r = np.maximum(r, l1 * np.exp(-((np.abs(d) / w) ** 3)))
        return r

    return f


PAINTH, PAINT = p9.PAINTH, p9.PAINT


def painted(m, g, k, seed, fur=True, top=0.128, face_=0.085, body=(0.10, 0.42)):
    """Облить краской сетку g (из m.mesh): голову сверху до бровей с потёками, плечи и мех ниже. k 0…1 — сколько стекло."""
    if k <= 0:
        return [g]
    q = rnd(seed)
    f1, f2 = drips(q, 13, 0.03, face_), drips(q, 17, *body)
    A = headM(m)
    V = g["V"]
    L = (V - A[:3, 3]) @ A[:3, :3]
    an = np.arctan2(L[:, 0], L[:, 1])
    z0 = top - 0.050 * (1 - np.cos(an)) / 2  # сзади ниже
    zt = z0 - f1(an) * (0.25 + 0.75 * k)
    d1 = (L[:, 2] - zt) * (L[:, 2] > -0.05) + (L[:, 2] <= -0.05) * -1.0
    i = BONES["neck01"]
    nk = m.G[i] @ m.sk.h[i] + m.O[i]
    B = V - nk
    ab = np.arctan2(B[:, 0], B[:, 1])
    d2 = B[:, 2] - (-0.045 - f2(ab) * (0.12 + 0.88 * k))
    skin = (g["G"] == m.mskin) | (g["G"] == m.mface)
    T, G = g["T"], g["G"].copy()
    o = g["O"]
    c1, c2 = d1[T].mean(1), d2[T].mean(1)
    eye = o >= 60
    hd = L[T].mean(1)[:, 2] > -0.02
    rec = ~skin & ~eye & np.where(hd, c1 > 0, c2 > 0)
    G[rec] = np.where(hd[rec], PAINTH, PAINT)
    out = [dict(g, G=G)]
    # толщина на лице: та же кожа, приподнятая там, где краска
    s = skin & (L[T][:, :, 2].min(1) > -0.03)
    if s.any():
        T2 = T[s]
        us, inv = np.unique(T2, return_inverse=True)
        h = np.clip(d1[us] / 0.010, -1.0, 1.0)
        h = np.where(h > 0, 0.0052 * np.sqrt(np.abs(h)), 0.004 * h)
        N = g["N"][us]
        out.append(dict(V=V[us] + N * h[:, None], N=N, U=np.full((len(us), 2), -1.0), T=inv.reshape(T2.shape).astype("i4"), G=np.full(len(T2), PAINTH), O=np.full(len(T2), 71)))
    return out


def sheetp(n, P0):
    """Пелена краски летит из ведра на головы: n — секунды от выплеска."""
    U, E_ = np.linspace(-1, 1, 33), np.linspace(0, 1, 22)
    te = E_ * min(max(n, 0.0), 0.24)
    q = rnd(44)
    f = q.uniform(0, 6.28, 8)
    lobe = 0.5 + 0.5 * np.sin(U * 9 + f[0]) * np.sin(U * 4.3 + f[1])
    P, B_ = np.zeros((22, 33, 3)), np.zeros((22, 33))
    for i, a in enumerate(te):
        tau = np.maximum(0, n - a) * (1 + 0.16 * lobe * (1 - i / 21))
        vx = 1.42 * U
        P[i] = np.stack([P0[0] + 0.115 * U + vx * tau, P0[1] - (0.95 + 0.75 * lobe) * tau - 0.02 * np.cos(U * 1.5), P0[2] + 0.75 * tau - 4.9 * tau**2 + 0.018 * np.sin(U * 11 + i * 0.7 + f[2])], 1)
        s = i / 21
        B_[i] = 0.034 * np.sqrt(np.clip(1 - np.abs(U) ** 3, 0, 1)) * (0.35 + 0.65 * np.sin(pi * np.clip(0.10 + 0.9 * s, 0, 1)) ** 0.6) * (1 + 0.4 * np.sin(U * 14 + i * 0.9 + f[3]))
    du, dv = np.gradient(P, axis=1), np.gradient(P, axis=0)
    N = np.cross(du, dv)
    N /= np.linalg.norm(N, axis=2, keepdims=True) + 1e-9
    N[N[:, :, 2] < 0] *= -1
    g = Geo()
    p9.wheels.grid(g, P + N * B_[..., None], N, PAINT)
    p9.wheels.grid(g, P - N * B_[..., None], -N, PAINT)
    return g.done()


def gobs(X, n, P0, seed=5, m=26):
    """Капли вокруг пелены."""
    if "gob6" not in _K:
        g = Geo()
        g.lathe([(0, -1), (0.5, -0.86), (0.87, -0.5), (1, 0), (0.84, 0.5), (0.45, 0.95), (0, 1.35)], PAINT, None, 14, 80)
        _K["gob6"] = g.done()
    q = rnd(seed)
    for i in range(m):
        t0 = q.uniform(0, 0.16)
        v = np.array([q.uniform(-1.9, 1.9), q.uniform(-2.6, -0.5), q.uniform(0.3, 1.9)])
        r = q.uniform(0.010, 0.030)
        a = n - t0
        if a <= 0:
            continue
        p = P0 + v * a + np.array([0, 0, -4.9 * a * a])
        if p[2] > 0.76:
            d = v + np.array([0, 0, -9.8 * a])
            X.add(_K["gob6"], T_(*p) @ R_("y", math.degrees(math.atan2(d[0], d[2]))) @ S_(r, r, r * 1.3))


# ------------------------------------------------------------ ресторан
SEATS = dict(gent=(-0.36, 0.44, 176), lady=(0.36, 0.44, 185))
JP = np.array([0.02, 0.90])
DIN = [("n1", -2.95, 2.55, -62), ("n4", -1.85, 2.65, 70), ("n3", 1.75, 3.0, -66), ("n9", 2.85, 3.05, 72), ("n7", -0.38, 3.75, -60), ("n6", 0.80, 3.75, 66), ("n2", -3.9, 3.9, -40), ("n8", 3.9, 4.1, 40)]


def wineg():
    if "wg6" not in _K:
        g = Geo()
        p9.glassw(g, np.eye(4))
        _K["wg6"] = g.done()
        g = Geo()
        q = rnd(3)
        g.lathe([(0, 0), (0.24, 0), (0.24, 0.02), (0.03, 0.03), (0.03, 0.43), (0, 0.43)], p9.PANELR, None, 24)
        rooms.pillow(g, (0.52, 0.10, 0.62), p9.CHAIRR, T_(0, -0.24, 0.52), 4.2)
        rooms.pillow(g, (0.50, 0.50, 0.10), p9.CHAIRR, T_(0, 0, 0.42), 4.0)
        _K["ch6"] = g.done()
    return _K["wg6"]


def dine(X, t, shock):
    """Гости за дальними столиками."""
    wineg()
    for i, (nm, x, y, r) in enumerate(DIN):
        j = int((t * 0.8 + i * 0.37) * 6) % 6
        M = T_(x, y, 0) @ R_("z", r + 180)
        if shock:
            g = r05.person(nm, "ах", lambda m: seated(m, lean=-6, head=(0, -4, 0), L=dict(w=(-0.10, 0.24, 1.10), el=(-1, -0.3, -0.5), hand="flat", dir_=(0.4, 0.1, 1), palm=(0.2, -1, 0)), R=dict(w=(0.10, 0.24, 1.10), el=(1, -0.3, -0.5), hand="flat", dir_=(-0.4, 0.1, 1), palm=(-0.2, -1, 0))), dict(open=0.7, browup=0.8, wide=0.3), lod=0.016)
        else:
            s = sin(2 * pi * j / 6)
            g = r05.person(nm, ("ужин", j), lambda m: seated(m, lean=9 + 2 * s, head=(6 * s, 4, 3 * s), R=dict(w=(0.12, 0.38, 0.92 + 0.05 * s), el=(1, -0.4, -0.3), hand="hold", dir_=(-0.4, 1, 0.2), palm=(-0.5, 0, -1))), dict(smile=0.4), lod=0.016)
        X.add(_K["ch6"], M).add(g, M)


def rest6(t, v, shock, soft, dim=0.88):
    B = Heap()
    B.add(p9.rest())
    dine(B, t, shock)
    B.light((0.0, 2.7, 2.7), "ffcf80", 3.2, 0.80), B.light((-2.5, 3.9, 3.0), "ffc070", 2.8, 0.7), B.light((2.5, 3.9, 3.0), "ffc070", 2.8, 0.7)
    return Far((p9.inplace("p9", (-0.45, -0.62, 0.64)), B, v, ((0, 3.2, 1.6), 4.4)), soft=soft, dim=dim)


def richp(who, n, c, M=None):
    """Поза богача: n — секунды от удара краски, c — 0…1 бокал к середине."""
    m = kto(who)
    sg = 1 if who == "gent" else -1  # к середине стола: у господина своя левая рука, у дамы правая
    a, b = ("L", "R") if who == "gent" else ("R", "L")
    if n < 0:
        B = dict(w=(sg * 0.17, 0.33, 0.83), el=(sg, -0.4, -0.2), hand="relax", dir_=(-sg * 0.3, 1, 0), palm=(0, 0, -1))
        p = seated(m, z=0.50, lean=8 - 2 * c, head=(sg * (17 - 9 * c), 2 - 5 * c, -sg * 5 * c), side=0, L=None if a == "L" else B, R=None if a == "R" else B)
        to = vlerp((-sg * 0.17, 0.13, 1.02), (-sg * 0.049, 0.12, 1.16), c)
        grab(p, a, own(M, to), hub_, reach=0.09, el=(-sg, -0.5, -0.6), hand="hold", dir_=own(M, to + [sg * 0.8, -0.65, 0.1]) - own(M, to), palm=own(M, to + [-sg * 0.45, -0.75, -0.1]) - own(M, to))
        return m, p
    j = exp(-n * 3.2) * sin(n * 23)
    k = io_(n, 0.02, 0.20)
    A = lambda s_: dict(w=vlerp((s_ * 0.2, 0.33, 0.9), (s_ * ((0.335 if s_ == sg else 0.225) + 0.01 * j), 0.235, (1.13 if s_ == sg else 1.045) + 0.02 * j), k), el=(s_, -0.5, -0.9), hand="wide", dir_=(s_ * 0.55, 0.25, 1), palm=(-s_ * 0.2, 1, 0.1))
    dk = 7 * io_(n, 0, 0.06) * (1 - io_(n, 0.10, 0.30))
    return m, seated(m, z=0.50 - 0.02 * io_(n, 0, 0.06), lean=6 + dk + 3 * j, head=(sg * 5 + 4 * j, 8 * io_(n, 0, 0.06) * (1 - io_(n, 0.12, 0.34)) - 4, 3 * j), L=A(-1), R=A(1))


def s21(t):
    """Двое в мехах чокаются; за ними встаёт Юля и выплёскивает ведро краски."""
    tx = atlas()
    pl = p9.inplace("p21", (-0.62, -0.46, 0.63))
    X = Heap()
    n = t - HIT
    c = io_(t, CLK - 0.36, CLK) * (1 - 0.25 * io_(t, CLK + 0.03, CLK + 0.30))
    if "tabp" not in _K:
        _K["tabp"] = 1
    X.add(p9.table9())
    p9.flame9(X, T_(0.10, 0.02, 0.985), t)
    wineg()
    for w, (x, y, r) in SEATS.items():
        M = T_(x, y, 0) @ R_("z", r)
        m, p = richp(w, n, c, M)
        X.add(_K["ch6"], M)
        if n < 0:
            e = dict(smile=0.7, lid=0.25) if w == "lady" else dict(smile=0.75, open=0.22 * (t > CLK), lid=0.2)
        elif n < 0.13:
            e = dict(squint=1.0, lid=0.95, open=0.25, browdn=0.8)
        else:
            e = dict(open=Q_(0.85 + 0.12 * sin(n * 30), 8), browup=0.9, wide=0.55, lid=0.0, browin=0.4)
        g = m.mesh(tx, p, e, (0, 3 if n > 0.13 else 0))
        k = cl(n / 0.75) ** 0.7 if n > -0.03 else 0.0
        for q in painted(m, g, max(0.02, k) if n > -0.03 else 0, 50 if w == "lady" else 51):
            X.add(q, M)
        if w == "lady":  # меховая шапка
            h_ = truppa_hat()
            A = headM(m)
            if n > -0.03:
                h_ = _K["hatp"]
            X.add(h_, M @ A)
        if n < 0:  # бокал в руке
            q = "L" if w == "gent" else "R"
            b = (M @ np.array([*hub_(p, q), 1.0]))[:3]
            sg = 1 if w == "gent" else -1
            X.add(_K["wg6"], T_(*b) @ R_("y", sg * 9 * c) @ T_(0, 0, -0.085))
    if 0 <= t - CLK < 0.30:
        s = 1 - (t - CLK) / 0.30
        X.light((0, 0.10, 1.13), "fff0c0", 0.5, 1.2 * s)
    # Юля с ведром
    up = back(t, JUP, JUP + 0.30, 1.3)
    if t > JUP - 0.02:
        m = kto("yulia")
        lo = io_(t, HIT + 0.10, HIT + 0.45)
        sw = -io_(t, JUP + 0.18, POUR - 0.04) if t < POUR - 0.02 else mix(-1, 1, io_(t, POUR - 0.02, POUR + 0.16))
        a_, b_ = cl(-sw), cl(sw)
        M = T_(*JP, mix(-0.95, 0.47, up)) @ R_("z", 180)
        hz, hy = 1.11 + 0.05 * a_ + 0.07 * b_ - 0.12 * lo, 0.36 - 0.10 * a_ + 0.08 * b_
        an = (-26 * a_ + 118 * b_) * (1 - 0.45 * lo)
        Bk = T_(0, hy, hz) @ R_("x", -an) @ T_(0, 0, -0.14)
        P_ = lambda *q: (Bk @ np.array([*q, 1.0]))[:3]
        D_ = lambda *q: Bk[:3, :3] @ np.array(q, "f8")
        p = Poza(m)
        p.spine(4 - 10 * a_ + 14 * b_ - 6 * lo, 0, 0)
        p.head(4 * sin(t * 2), 12 - 5 * a_ + 4 * b_ - 10 * lo, 5)
        d1 = unit(D_(-0.25, 0.55, 0.8))
        p.arm("R", P_(0.150, -0.030, 0.17) - d1 * 0.075, el=(1, -0.6, -0.5), hand="hold", dir_=d1, palm=D_(-1, 0.1, 0))
        p.arm("L", P_(-0.150, -0.030, 0.15) - unit(D_(0.25, 0.55, 0.8)) * 0.075, el=(-1, -0.6, -0.5), hand="hold", dir_=D_(0.25, 0.55, 0.8), palm=D_(1, 0.1, 0))
        ha = t > HIT + 0.12
        e = dict(smile=0.95 if ha else 0.6, open=0.38 if ha else 0.0, browL=0.6 if not ha else 0.2, squint=0.35, browdn=0.3 if not ha else 0)
        X.add(m.mesh(tx, p, e, (0, -8)), M)
        bk, pn = p9.bucket()
        X.add(bk, M @ Bk)
        if t < POUR + 0.10:
            X.add(pn, M @ Bk)
        P0 = (M @ Bk @ np.array([0, 0.06, 0.27, 1]))[:3]
        if t > POUR + 0.04:
            _K["p021"] = P1 = np.array([0.02, 0.50, 1.68])
            nn = t - POUR - 0.04
            if nn < 0.46:
                X.add(sheetp(nn, P1))
            gobs(X, nn, P1)
    if n > 0:  # лужи и брызги на скатерти
        if "sp21" not in _K:
            g, q = Geo(), rnd(8)
            for i in range(34):
                p9.blot(g, T_(q.uniform(-0.74, 0.74), q.uniform(-0.28, 0.24), 0.7503), q.uniform(0.010, 0.050), q, 0.004)
            _K["sp21"] = g.done()
        X.add(_K["sp21"])
    X.light((0.10, -0.05, 1.10), "ffc878", 0.85, 0.55)
    X.light((-0.95, -0.2, 2.1), "ffdca8", 1.8, 0.30), X.light((1.1, 0.5, 2.0), "ff9a78", 1.6, 0.55), X.light((0.0, 1.5, 2.3), "ffd090", 1.4, 0.8)
    sp = io_(n, 0.12, 0.20)
    if sp > 0:
        X.light((0, -0.5, 1.5), "ffd8d0", 1.2, 0.25 * sp)
    q = shake(t, [(CLK, 0.004, 5.0), (HIT, 0.028, 4.5)])
    E = key(t, [(T21, (-0.16, -0.92, 1.12)), (CLK + 0.1, (-0.06, -0.98, 1.16)), (JUP + 0.25, (0.0, -1.24, 1.24)), (HIT, (0.0, -1.18, 1.26)), (T22, (0.04, -1.02, 1.24))])
    a = key(t, [(T21, (0.0, 0.40, 1.16)), (CLK + 0.1, (0.0, 0.40, 1.16)), (JUP + 0.25, (0.0, 0.45, 1.40)), (HIT, (0.0, 0.45, 1.38)), (T22, (0.0, 0.45, 1.33))])
    v = (np.asarray(E) + q, np.asarray(a) + q * 0.6, 50, 0.0)
    return [rest6(t, v, n > 0.05, 6.0), Near((pl, X, v, ((0, 0.4, 1.2), 1.5)), line=0.011, key=81), lens(t)]


def lens(t):
    """Краска залила стекло и стекает — на этом переход к твоему столу."""

    def f(c):
        o = p9.SPL
        p9.SPL = LENS
        n = t - LENS
        p9.splash(c, LENS + n * 1.25 if n > 0 else LENS + n)
        p9.SPL = o

    return f


def truppa_hat():
    if "hat7" not in _K:
        import truppa

        g = _K["hat7"] = truppa.furhat("lady", "snow")
        z = g["V"][g["T"]].mean(1)
        a = np.arctan2(z[:, 0], z[:, 1])
        f = drips(rnd(9), 9, 0.02, 0.075)
        G = g["G"].copy()
        G[z[:, 2] > 0.112 - f(a)] = PAINTH
        _K["hatp"] = dict(g, G=G)
    return _K["hat7"]


# ------------------------------------------------------------ визитка тебе
def s22(t):
    """Твой стол чистый, вокруг всё в краске; Юля наклоняется и кладёт визитку на пустую тарелку."""
    tx = atlas()
    pl = p9.inplace("p22", (-0.62, -0.40, 0.67))
    X = Heap()
    p9.tbl(X, t, (-0.33, 0.20), (0.33, 0.18))
    m = kto("yulia")
    n = t - CARD
    k = io_(t, T22 - 0.05, T22 + 0.40)  # наклонилась
    out = io_(n, 0.10, 0.45)
    M = T_(-0.03, 0.98, 0) @ R_("z", 180)
    p = Poza(m)
    p.spine(10 + 29 * k - 14 * out, 0, 10 * k - 8 * out)
    E = vlerp((0.02, -0.60, 1.40), (0.0, -0.42, 1.40), io_(t, CARD - 0.45, CARD + 0.25))
    p.look(own(M, vlerp(E, (0, 0, 0.75), 0.55 * io_(t, CARD - 0.45, CARD - 0.25) * (1 - io_(n, 0.05, 0.25)))), 0.9, roll=6)
    ps = io_(t, CARD - 0.42, CARD)
    c = vlerp((0.04, 0.04, 1.10), (0.0, 0.0, 0.7525), ps)
    tl = mix(80, 0, ps)
    Mc = T_(*c) @ R_("z", mix(-9, -4, ps)) @ R_("x", tl)
    g0 = (Mc @ np.array([-0.050, 0.042, 0, 1]))[:3]
    d_ = unit(own(M, (Mc @ np.array([-0.045, 0.0, 0, 1]))[:3]) - own(M, (Mc @ np.array([-0.045, 0.2, 0.12, 1]))[:3]))
    nn_ = unit(own(M, (Mc @ np.array([0, 0, 1.0, 1]))[:3]) - own(M, (Mc @ np.array([0, 0, 0, 1.0]))[:3]))
    if out <= 0:
        grab(p, "R", own(M, g0), el=(1, -0.4, -0.3), hand="pinch", dir_=d_, palm=-nn_)
    w = p.at("wrist.R") if out <= 0 else own(M, g0) - d_ * 0.13 + nn_ * 0.03
    w = vlerp(w, own(M, (-0.20, 0.55, 1.10)), out)
    p.arm("R", w, el=(1, -0.4, -0.3), hand="pinch" if out < 0.3 else "relax", dir_=vlerp(d_, (0, 0.6, -0.8), out), palm=vlerp(-nn_, (-0.8, 0, -0.4), out))
    p.arm("L", own(M, (0.30, 0.50, 0.80)), el=(-1, -0.3, 0.1), hand="flat", dir_=(0.15, 1, -0.05), palm=(0, 0, -1))
    e = dict(smile=mix(0.45, 0.85, io_(n, 0, 0.2)), browL=0.6, lidL=0.0, squint=0.2)
    X.add(m.mesh(tx, p, {a: Q_(b, 12) for a, b in e.items()}, (0, 0)), M)
    for q in spotsJ(m):
        X.add(q, M)
    X.add(p9.ycard(), Mc if n < 0 else T_(0, 0, 0.7525) @ R_("z", -4))
    z = io_(t, CARD - 0.45, CARD + 0.25)
    at_ = vlerp((0.0, 0.30, 1.13), (0.0, 0.035, 0.78), z)
    s = shake(t, [(CARD, 0.004, 5.0)])
    v = (E + s, at_ + s, mix(48, 40, z), 0.0)
    X.light((-0.9, 0.2, 1.9), "ffdca8", 1.6, 0.35), X.light((0.8, 1.5, 1.9), "ff9a78", 1.4, 0.6)
    return [rest6(t, v, True, 7.0), Near((pl, X, v, ((0, 0.4, 1.0), 1.2)), line=0.010, key=82), lens(t)]


def spotsJ(m):
    """Брызги краски на её куртке: ставятся по грудной кости, поэтому едут вместе с ней."""
    if "sj6" not in _K:
        g, q = Geo(), rnd(21)
        for x, z, r, d in ((-0.115, 0.045, 0.020, 1.5), (-0.080, -0.035, 0.011, 0.8), (0.105, 0.050, 0.014, 1.2), (0.125, -0.050, 0.022, 1.7), (0.060, -0.005, 0.007, 0)):
            p9.blot(g, T_(x, 0.0, z) @ R_("z", -40 * x / 0.15) @ R_("x", -90), r, q, 0.0022, d)
        _K["sj6"] = g.done()
    return []


def build():
    r05.build(), r04.player_(), sheet6()


def buildst():
    build(), night.street(), plJ()


def buildr():
    build(), p9.rest(), p9.table9(), p9.bucket(), truppa_hat()


s19a.build = s19b.build = s20b.build = build
s19c.build = s20a.build = buildst
s21.build = s22.build = buildr
SHOTS = [(s19a, T19, ("рывок", 30, 0, 0.12)), (s19b, T19b, ("смаз", 60, 0, 0.12)), (s19c, T19c, ("смаз", 60, 0, 0.12)), (s20a, T20, None), (s20b, T20b, ("рывок", 26, 0, 0.12)), (s21, T21, ("рывок", 30, 0, 0.12)), (s22, T22, None)]
DUR = T23

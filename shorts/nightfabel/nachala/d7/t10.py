"""Кресло уезжает в темноту → от клуба одна вывеска → очередь одинаковых ключей → ночь, машина → кукла отдаёт деньги →
навигатор и сумка под ремнём → двое, связанные одной ниткой → ладони на мокром стекле."""
from osnova import *
import figura as F
import kab, p5, p6, z1, night, wheels
import veshi5 as V5
import mixkit as MX
import sumka as SU
import dengi as DE
import r10
import t01, t04, t05, t06, t07
from t05 import pillow, FW
from t06 import GOL, STL
from t07 import lab_, CHRM, BLKG, PAPM
from t09 import placed

T0 = at("Кресла не") - 0.05
GO1 = at("не будет, остаётся") - 0.06
OFF1 = at("остаётся клуб") - 0.10
T2 = at("остаётся клуб") - 0.05
ON2 = T2 + 0.14
SNAP2 = at("голые стены") + 0.10  # провод лопнул, неон погас
BULB2 = at("Но там") + 0.02
T3 = at("и очередь") - 0.05
NK = 7
ARR = [at("очередь таких") + 0.10 + 0.205 * i for i in range(NK)]
T4 = at("Всю ночь") - 0.05
T5 = at("Мишу, забираешь") - 0.06
MON5 = at("забираешь деньги") + 0.02
T6 = at("и сразу") - 0.05
T7 = at("отдать его") - 0.05
TAG = at("его половину") + 0.02
BELT = at("половину. А") + 0.16
T8 = at("А он уже") - 0.05
TIE = (at("решил, что") - 0.10, at("Мишей заодно") + 0.10)
KNOT = at("заодно: «Ты") + 0.16
T9 = at("«Ты меня") - 0.05
HITS = (at("меня в") + 0.02, at("в это") + 0.06, at("втянул!»") + 0.12)
DUR = at("Его деньги") - 0.05
_D = {}

THRD = mat2("ff5a4c", "d8202c", "6c1024", "28040f", "ffd8cc", "ff6c5c", hard=0, hiw=0.7, line=0.7)
TAGM = mat2("ffffff", "e4dcd4", "7c6c94", "1c1840", "ffffff", "b8a8b8", tex=1, hiw=0.3, line=1.0)
KEYM = mat2("fff0b0", "f0b840", "8c4c24", "2c140c", "ffffff", "d89040", hard=0, hiw=1.1, line=0.9)
CONA = mat2("8494bc", "5c6a98", "242f5c", "0a1028", "c8d8fc", "5470b4", hiw=0.2, line=0.5)
CONB = mat2("7886b0", "525f8c", "202a54", "0a1028", "bccef4", "4c68a8", hiw=0.2, line=0.5)
CONH = mat2("2c3860", "1c2548", "0c1230", "05081a", "4c60a0", "28386c", hiw=0, line=0.3)
BELTM = mat2("3c4260", "242842", "0f1226", "05060e", "5a648e", "2c3454", hard=0, hiw=0.25, line=0.8)
BUCM = mat2("ff5a50", "cc2030", "601024", "20040c", "ffd0c8", "e84c4c", hard=0, hiw=0.9, line=0.8)
CLMP = mat2("8890b8", "4c5480", "181c3c", "06081a", "e0e8ff", "5c70b0", hard=0, hiw=1.0, line=0.7)
SPKM = lum("ffe8a0", 1.0, line=0)
BULM = lum("fff0c0", 1.0)
DARKW = lambda X: X


class own:
    """Сумка и пачки помнят один лист рисунков: у каждого листа своя память."""
    B = {}

    def __init__(s, key):
        s.key = key

    def __enter__(s):
        s.g, s.b = dict(SU._G), dict(DE._B)
        SU._G.clear(), DE._B.clear()
        g, b = own.B.setdefault(s.key, ({}, {}))
        SU._G.update(g), DE._B.update(b)

    def __exit__(s, *a):
        own.B[s.key] = (dict(SU._G), dict(DE._B))
        SU._G.clear(), DE._B.clear()
        SU._G.update(s.g), DE._B.update(s.b)


# ------------------------------------------------------------ 1. кресла не будет
def s1(t):
    t04.room()
    V5.atlas()
    X = Heap()
    k = max(0.0, t - GO1)
    y = 13.0 * k**1.7
    M = T_(0.0, y, 0.052) @ R_("z", 180 + 18 - 34 * io_(k, 0, 0.5))
    if y < 7:
        t04.seat(X, M)
    if "fl" not in _D:
        g = Geo()
        for i in range(24):
            for j in range(13):
                g.box((-4.4 + (i + 0.5) * 0.37, -3.4 + 1.2 * j + 0.4 * (i % 3), 0.03), (0.362, 1.19, 0.04), t04.FLR7 if (i + j) % 2 else t04.FLR7B, ch=0.004)
        _D["fl"] = g.done()
    X.add(_D["fl"])
    lit = 1 - io_(t, OFF1 - 0.12, OFF1)
    X.light((-0.7, -1.2, 3.0), "ffe6b4", 4.2, 1.25 * lit, tuple(unit(np.array([0.24, 0.42, -1.0]))), 0.84)
    X.light((1.8, 1.4, 1.6), "7fa4ff", 3.0, 0.8 * lit)
    pl = r10.betpl("t10d", (-0.42, -0.55, 0.72), (4, 6, 18, 3.2, 8.6, 1.0, 40.0))
    u = cl((t - T0) / (OFF1 - T0))
    v = (np.array([0.12 - 0.12 * u, -2.75 - 0.15 * u, 1.02]), np.array([0.0, 0.0, 0.52 + 0.04 * u]), 40, 1.5 - 1.5 * u)

    def over(c):
        c.drawPath(poly([(430, -20), (560, -20), (1010, 1350), (70, 1350)]), pt(sh=lin(0, 0, 0, 1350, [p6.C_("ffe8b8", 0.30 * lit), p6.C_("ffe8b8", 0.04 * lit)]), blur=26, mode="Plus"))
        r10.vin(c, 0.85, 540, 900, 0.34, 1150)
        c.drawPaint(pt("04050f", 1 - lit))

    return [lambda c: c.drawPaint(pt("04050e")), Near((pl, X, v, ((0, min(y, 3.0), 0.6), 2.3)), line=0.012, key=310), over]


# ------------------------------------------------------------ 2. вывеска и голый бетон
SGS = 0.195  # вывеска в метрах
SGP = np.array([0.0, 1.70, 1.98])


def sign2():
    if "brd" in _D:
        return
    t06.clubpl()
    t06.neon(Heap(), 0, False)
    g = Geo()
    g.box((0, 0.35, 0), (10.6, 0.5, 4.3), t06.BOXB, ch=0.25)
    for s in (-1, 1):
        g.lathe([(0.16, 0), (0.16, 0.35), (0.07, 0.42), (0.07, 0.7), (0, 0.72)], STL, T_(s * 4.4, 0.3, 2.12), 14)
    _D["brd"] = g.done()


def cable(P, r=0.011):
    g = Geo()
    g.tube([tuple(p) for p in P], r, r10.BLACKW, 8)
    return g.done()


def s2(t):
    """Неон «ВУДУ» горит в темноте; провод лопается, вывеска повисает на одном, лампочка: вокруг голый бетон."""
    sign2()
    X = Heap()
    X.add(r10.beton())
    n = t - SNAP2
    b = t06.lit_(t, BULB2)
    X.add(r10._K["lamp", int(b)], T_(*r10.BULB))
    L_ = SGP + np.array([-4.4 * SGS, 0.3 * SGS, 2.8 * SGS])
    a = 0.0 if n < 0 else 24 * (1 - math.exp(-3.2 * n) * cos(9.5 * n)) if n < 9 else 24
    B = T_(*L_) @ R_("y", a) @ T_(4.4 * SGS, -0.3 * SGS, -2.8 * SGS) @ S_(SGS)
    on = t06.lit_(t, ON2) and (n < 0 or 0.06 < n < 0.10 or 0.16 < n < 0.22)
    nm = "p" if on else "d"
    X.add(_D["brd"], B).add(t06._D["wrd", nm], B).add(t06._D["frm", nm], B)
    X.add(cable([L_, L_ + [-0.02, 0, 0.7], (L_[0], L_[1], 3.75)]))
    H_ = (B @ np.array([4.4, 0.3, 2.8, 1]))[:3]
    top_ = np.array([SGP[0] + 4.4 * SGS, L_[1], 3.75])
    if n < 0:
        X.add(cable([H_, top_]))
    else:  # лопнувший конец
        w = 0.55 * exp(-1.4 * n) * sin(11 * n)
        P = [top_ + np.array([sin(w * q * 1.6) * 1.05 * q, 0, -1.05 * q]) for q in np.linspace(0, 1, 7)]
        X.add(cable(P))
        X.add(cable([H_, H_ + [0.03, -0.04, 0.10], H_ + [0.10, -0.09, 0.06], H_ + [0.13, -0.10, -0.08]]))
        if n < 0.55:
            q = rnd(int(t * 30) % 7)
            for i in range(46):
                v0 = np.array([q.uniform(-1.6, 1.6), q.uniform(-1.8, 0.4), q.uniform(-0.2, 2.4)])
                s = n * q.uniform(0.4, 1.0)
                X.ball(SPKM, tuple(P[-1] + v0 * s - np.array([0, 0, 4.9 * s * s])), 0.010 * (1 - n / 0.55))
            X.light(tuple(P[-1]), "ffe8a0", 2.4, 1.2 * (1 - n / 0.55))
        q = rnd(9)
        for i in range(70):  # пыль с балки
            s = n - q.random() * 0.5
            if s > 0:
                p = np.array([q.uniform(-1.3, 1.3), 1.7 + q.uniform(-0.2, 0.4), 3.35 - 1.5 * s * s - 0.4 * s])
                if p[2] > 0.05:
                    X.ball(DST, tuple(p), 0.018 * q.uniform(0.4, 1.4) * max(0.0, 1 - s / 1.4))
    if on:
        X.light(tuple(SGP + [0, -0.7, 0.0]), "ff5cc0", 3.4, 1.25)
        X.light(tuple(SGP + [0, 0.25, 0.1]), "ff70c8", 2.2, 0.8)
    if b:
        X.light(r10.BULB, "ffe2a0", 6.5, 1.0), X.light(r10.BULB + [0, 0, -0.4], "ffd890", 2.0, 0.35)
        X.light((0.4, -1.4, 2.7), "c8d8ff", 6.5, 0.75)
    u = io_(t, BULB2 - 0.05, SNAP2 + 0.35)
    k = cl((t - T2) / (T3 - T2))
    E = vlerp((-0.35 + 0.25 * k, -1.05, 1.62), (0.30, -2.05 - 0.45 * k, 1.42), u)
    A = vlerp((0.0, 1.7, 1.82), (0.04, 2.2, 1.58), u)
    sh = shake(t, [(SNAP2 + 0.16, 0.022, 5.0)])
    dk = 0.0 if b else 0.62

    def over(c):
        c.drawPaint(pt("070312", dk * (0.55 if on else 1.0)))
        r10.vin(c, 0.80, 540, 720, 0.34, 1350)

    return [Layer((r10.betpl("b32"), X, (E + sh, A + sh * 0.6, 52, mix(-3.0, 0.0, u)), ((0, 2.0, 1.4), 5.0)), line=0.012, S=2048, key=311), over]


# ------------------------------------------------------------ 3. очередь владельцев
def tagart(i):
    def f(c):
        w, h = 18, 12.4
        c.drawPath(rr(0, 0, w, h, 1.0), pt("fff6e4"))
        c.drawPath(rr(0.5, 0.5, w - 1, h - 1, 0.8), pt("e0303c", 1, 0.42))
        c.drawCircle(w / 2, 1.75, 0.72, pt("6c4c70"))
        lab_(c, "ВЛАДЕЛЕЦ КЛУБА", w / 2, 4.3, 2.3, 15.4, "1b1838")
        lab_(c, f"№ {i + 1}", w / 2, 8.55, 5.4, 14, "d8202c")

    return f


KS = 0.44  # бирка: единиц сцены на рисованную


def init3():
    if "pl3" in _D:
        return
    tx = Tex(4096, 1500)
    for i in range(NK):
        tx.add(f"t{i}", 18, 12.4, tagart(i), 56)
    q = rnd(4)
    for i in range(NK):
        g = Geo()
        w, h = 18 * KS, 12.4 * KS
        g.box((0, 0, -h / 2 - 0.55), (w, 0.14, h), TAGM, ch=0.05)
        quad(g, (-w / 2, -0.076, -h - 0.55), (1, 0, 0), (0, 0, 1), w, h, TAGM, tx.full(f"t{i}"))
        a = np.linspace(0, 2 * pi, 29)
        g.tube([(0.0, 0.62 * sin(b), -0.62 + 0.95 * cos(b)) for b in a], 0.075, CHRM, 8)
        _D["tag", i] = g.done()
    g = Geo()  # ключ: висит головкой вверх
    a = np.linspace(0, 2 * pi, 49)
    for r, y0 in ((0.17, 0.0),):
        g.tube([(1.02 * cos(b), y0, -1.6 + 1.02 * sin(b)) for b in a], 0.27, KEYM, 14)
    for b in (90, 210, 330):
        g.lathe([(0, -0.16), (0.36, -0.12), (0.40, 0), (0.36, 0.12), (0, 0.16)], KEYM, T_(1.02 * cos(rad_(b)), 0, -1.6 + 1.02 * sin(rad_(b))) @ FW, 20)
    g.lathe([(0.0, 0), (0.42, 0.0), (0.46, 0.12), (0.30, 0.24), (0.24, 0.40), (0.24, 5.6), (0.32, 5.7), (0.30, 5.95), (0, 6.0)], KEYM, T_(0, 0, -2.75) @ R_("x", 180), 24)
    for z, w in ((-6.9, 1.25), (-7.5, 0.85), (-8.1, 1.25)):
        g.box((w / 2 + 0.1, 0, z), (w, 0.24, 0.42), KEYM, ch=0.05)
    g.lathe([(0.40, -0.10), (0.40, 0.10)], KEYM, T_(0, 0, -3.4), 24)
    _D["key"] = g.done()
    g = Geo()  # бетон и пол
    for i in range(12):
        for j in range(4):
            x, z = -46 + 8.4 * i, 4.6 + 9.2 * j
            g.box((x, 30.4, z), (8.3, 0.8, 9.1), CONA if (i + j) % 3 else CONB)
            for dx in (-2.4, 2.4):
                for dz in (-2.6, 2.6):
                    g.lathe([(0, 0.02), (0.34, 0.02), (0.34, 0)], CONH, T_(x + dx, 30.0, z + dz) @ FW, 12)
    for i in range(14):
        for j in range(8):
            g.box((-50 + 7.2 * i, -14 + 6.4 * j, 0.02), (7.1, 6.3, 0.10), CONB if (i * 3 + j) % 4 else CONA)
    _D["hall"] = g.done()
    _D["pl3"] = placed(tx, (0.80, 0.82, 0.98), L=(-0.56, -0.52, 0.65), hgt=22.0)


R0_, RD = np.array([-3.0, 0.0, 14.6]), unit(np.array([0.70, 0.72, 0.0]))
GAP3 = 7.4


def s3(t):
    """Ключи с бирками едут по перекладине и встают в очередь: владелец № 1, 2, 3… — всем продали одно и то же."""
    init3()
    X = Heap()
    X.add(_D["hall"])
    g = Geo()
    g.tube([tuple(R0_ - RD * 1.6), tuple(R0_ + RD * 75)], 0.26, STL, 18)
    g.lathe([(max(0, 0.48 * cos(b)), 0.48 * sin(b)) for b in np.linspace(-pi / 2, pi / 2, 13)], STL, T_(*(R0_ - RD * 1.6)), 20)
    X.add(g.done())
    for i in range(NK):
        n = t - ARR[i]
        f = 1 - in_(t, ARR[i] - 0.34, ARR[i], 1.3)
        s = GAP3 * i + 26 * f * (1 if n < 0 else 0)
        if n > 0:  # подпёрли следующие
            s += sum(0.10 * sin((t - ARR[j]) * 26) * exp(-(t - ARR[j]) * 9) for j in range(i + 1, NK) if t > ARR[j])
        if f >= 0.999 and n < 0:
            continue
        P = R0_ + RD * s
        sw = (18 * f if n < 0 else -15 * sin(n * 8.5) * exp(-n * 2.6))
        M = T_(*P) @ R_("z", 22 + 4 * sin(i * 2.1)) @ R_("y", sw) @ T_(0, 0, -0.12)
        X.add(_D["key"], M @ T_(1.4, 0.55, -0.35) @ R_("y", -11 - 0.35 * sw) @ R_("z", 22))
        X.add(_D["tag", i], M @ R_("y", 0.25 * sw))
    X.light((-9.0, -13.0, 21.0), "ffe2b4", 38.0, 0.95, tuple(unit(np.array([0.42, 0.66, -0.52]))), 0.55)
    X.light((13, 4, 17), "7fa4ff", 24.0, 0.7)
    u = cl((t - T3) / (T4 - T3))
    e = io_(u, 0, 1)
    E = vlerp((3.2, -14.6, 14.4), (7.6, -17.0, 17.6), e)
    A = vlerp((-1.6, 1.0, 9.6), (3.4, 8.0, 9.0), e)
    return _D["pl3"], X, (E, A, 45, mix(-3.0, 1.0, e)), ((3, 7.0, 9.0), 17.0), None


# ------------------------------------------------------------ 4. всю ночь
def s4(t):
    """Синее купе летит по мокрому проспекту вплотную к камере."""
    d = night.street()
    n = t - T4
    y = 24.0 * n
    X = Heap()
    MX.town(X)
    yw = 4 * sin(n * 5.0 + 0.6)
    MX.drive(X, -9.0, y, roll=-y / 0.35 * 57.3, brake=0.55, squat=-0.8, yaw=yw)
    MX.lamplight(X, y + 5, 1)
    night.flow(X, t, seed=9, n=24, hole=(-9.0, y, 30), eye=(-9.0, y), v0=8.0)
    k = io_(n, 0.0, T5 - T4)
    s = 0.010 * np.array([sin(t * 47), 0, sin(t * 61 + 1)])
    E = np.array([mix(-11.3, -10.4, k), y - mix(4.7, 6.0, k), mix(0.62, 1.05, k)]) + s
    a = np.array([mix(-8.7, -8.9, k), y + 1.6, mix(1.05, 1.00, k)])
    v = (E, a, 58, mix(-6, 2, k))

    def over(c):
        kk = c.getTotalMatrix().getScaleX()
        view = go.View(*v[:3], int(round(W * kk)), int(round(H * kk)), v[3])
        MX.rain(c, view, kk, t, v=(0, 24, 0), n=300, seed=4, near=0.6, a=0.45)
        for i in range(2):
            MX.spray(c, view, kk, (t * 1.0 + 0.17 * i) % 0.34, (-9.0 + 0.75 * (-1) ** i, y - 1.6, 0.05), (0.1 * (-1) ** i, -1, 0.35), n=130, seed=3 + i, sp=8.0, a=0.65)

    return [Layer((d["pl"], X, v, ((-9, y + 3, 1), 14.0)), line=0.02, S=2048, key=313), over]


# ------------------------------------------------------------ 5. кукла и деньги
def badgeart(c):
    """Карточка «ты»: силуэт в галстуке, кредитный отдел."""
    w, h = 13, 18
    c.drawPath(rr(0, 0, w, h, 0.9), pt(sh=lin(0, 0, 0, h, ["ffffff", "e0e6fa"])))
    c.drawRect(skia.Rect.MakeXYWH(0, 0, w, 3.0), pt("2450c0"))
    lab_(c, "КРЕДИТНЫЙ ОТДЕЛ", w / 2, 1.6, 1.3, 11.4, "ffffff")
    c.save()
    c.clipPath(rr(1.5, 3.9, 10, 9.3, 0.5), doAntiAlias=True)
    c.drawPaint(pt("b4c6f0"))
    c.drawPath(ell(6.5, 7.6, 1.85, 2.30), pt("28346c")), c.drawPath(ell(6.5, 14.2, 4.0, 3.9), pt("28346c"))
    c.drawPath(poly([(6.05, 10.6), (6.95, 10.6), (7.25, 13.2), (5.75, 13.2)]), pt("d83048"))
    c.restore()
    lab_(c, "ТЫ", w / 2, 15.6, 3.6, 10, "18204c")


def tagv(c):
    w, h = 20, 11
    c.drawPath(rr(0, 0, w, h, 0.8), pt("fff6e4"))
    c.drawPath(rr(0.45, 0.45, w - 0.9, h - 0.9, 0.6), pt("e0303c", 1, 0.40))
    lab_(c, "ВАДИМУ", w / 2, 4.0, 4.3, 17.6, "1b1838")
    lab_(c, "300 000 $", w / 2, 8.3, 3.0, 15, "1f8a4c")


def init5():
    if "pl5" in _D:
        return
    old, keep = t06.Tex, dict(t06._D)
    box = {}

    def big(w, h):
        tx = box["tx"] = Tex(4096, 4300)
        SU.drawings(tx)
        tx.add("you", 13, 18, badgeart, 62), tx.add("vad", 20, 11, tagv, 52)
        return tx

    t06.Tex = big
    t06._D.clear()
    try:
        t06.clubpl(), t06.doll()
        _D["club"] = dict(t06._D)
    finally:
        t06.Tex = old
        t06._D.clear()
        t06._D.update(keep)
    tx = _D["tx5"] = box["tx"]
    g = Geo()
    w, h = 13 * 0.36, 18 * 0.36
    g.box((0, 0, h / 2), (w, 0.20, h), PAPM, ch=0.05)
    quad(g, (-w / 2, -0.106, 0), (1, 0, 0), (0, 0, 1), w, h, TAGM, tx.full("you"))
    for s in (-1, 1):  # зажим сверху
        pass
    g.box((0, 0, h + 0.10), (1.3, 0.34, 0.50), CHRM, ch=0.05)
    _D["you"] = g.done()
    _D["pl5"] = _D["club"]["plc"]
    pl = placed(tx, (0.80, 0.84, 0.98), L=(-0.56, -0.50, 0.66), hgt=10.0)
    _D["pl8"] = pl


class inclub:
    """Кукла и зал сцены 6 со своим листом рисунков."""

    def __enter__(s):
        s.keep = dict(t06._D)
        t06._D.clear()
        t06._D.update(_D["club"])

    def __exit__(s, *a):
        t06._D.clear()
        t06._D.update(s.keep)


BS = 25.0  # сумка: единиц сцены на метр
NP = 11
_F5 = rnd(21).random((NP, 7))


def s5(t):
    """Кукла Миши на стойке; пачки из-под неё летят в твою сумку."""
    init5()
    X = Heap()
    with inclub(), own("t10"):
        tx = _D["tx5"]
        n = t - MON5
        hop = 0.5 * abs(sin(9 * (t - T5))) * exp(-4 * (t - T5))
        kick = sum(exp(-9 * (t - MON5 - 0.075 * i)) * sin(24 * (t - MON5 - 0.075 * i)) for i in range(NP) if t > MON5 + 0.075 * i)
        DM = T_(0.4, 5.0, 3.1 + 0.4 * hop + 0.10 * kick) @ R_("z", 4) @ R_("y", 3 * kick)
        t06.show_doll(X, DM, (-14 + 6 * kick, 6 * sin(t * 7), 5 * kick), 0.9)
        BM = T_(-0.2, -3.6, 0.05) @ R_("z", 6) @ S_(BS)
        X.add(SU.bag(tx, 0.44), BM)
        with_ = DE.pile
        X2 = Heap()
        with_(X, tx, BM @ T_(0, 0, -0.034 + 0.022 * cl(n / 0.9)), lambda x: 1.0, None)
        for i in range(12):  # стопка, на которой сидит кукла
            j, k = i % 4, i // 4
            u0 = MON5 + 0.075 * (NP - 1 - i) if i < NP else 1e9
            if t < MON5 + 0.075 * i:
                X.add(DE.bundle(tx, i % 3), T_(-4.0 + 2.9 * (j % 4), 4.0 + 0.1 * (i % 2), 0.05 + 0.98 * (2 - k)) @ R_("z", 88 + 5 * sin(i * 3)) @ S_(BS * 1.55))
        for i in range(NP):
            q = _F5[i]
            u = cl((t - MON5 - 0.075 * i) / 0.44)
            if u <= 0 or u >= 1:
                continue
            j, k = i % 4, i // 4
            x0 = np.array([-4.0 + 2.9 * j, 4.0, 0.05 + 0.98 * (2 - k)])
            x1 = np.array([-0.2 + 5.0 * (q[0] - 0.5), -3.6 + 1.4 * (q[1] - 0.5), 4.6])
            P = vlerp(x0, x1, u) + np.array([3 * (q[2] - 0.5), -1.0, 4.2 + 2.2 * q[3]]) * 4 * u * (1 - u)
            X.add(DE.bundle(tx, i % 3), T_(*P) @ R_("z", 88 * (1 - u) + 160 * (q[4] - 0.5) * u) @ R_("x", 360 * u) @ R_("y", 40 * sin(pi * u) * (q[5] - 0.5)) @ S_(BS * mix(1.55, 1.15, u)))
        X.light((-6, -11, 14), "ffe0c8", 28.0, 1.0, (0.36, 0.62, -0.70), 0.5)
        X.light((9, 1, 8), "5cc8ff", 16.0, 0.9)
        X.light((-9, 3, 7), "ff5cc0", 16.0, 0.7)
        u = io_(t, T5, T6)
        E = vlerp((2.2, -17.5, 11.5), (-1.6, -16.2, 12.6), u)
        A = vlerp((0.1, 0.6, 5.0), (0.0, 0.0, 4.6), u)
        return t06.club(t, X, (E, A, 45, mix(4.0, -2.0, u)), ((0, 0.5, 4.5), 11.0), 314, ball=(-24.0, 70.0, 40.0, 10.0))


# ------------------------------------------------------------ 6. к Вадиму
CX6 = r10.CARX
NAVM = T_(0.10, 0.50, 1.085) @ R_("z", 14) @ R_("x", -10)
NS = 0.078 / 390 * 2.1


def holder6():
    if "hld" not in _D:
        g = Geo()
        w, h = 195 * NS, 350 * NS
        g.box((0, 0.016, 0), (2 * w + 0.012, 0.018, 2 * h + 0.012), r10.DSH, ch=0.006)  # корпус телефона
        g.box((0, 0.034, -0.02), (0.075, 0.016, 0.10), CLMP, ch=0.004)
        for s in (-1, 1):  # щёчки зажима
            g.box((s * (w + 0.012), 0.010, -0.02), (0.014, 0.050, 0.060), CLMP, ch=0.004)
            g.box((s * (w + 0.002), -0.008, -0.02), (0.022, 0.008, 0.056), CLMP, ch=0.002)
        g.box((0, 0.006, -h - 0.014), (0.080, 0.046, 0.016), CLMP, ch=0.004)
        g.tube([(0, 0.045, -0.02), (0, 0.075, -0.07), (0, 0.095, -0.16)], 0.013, CLMP, 12)
        g.lathe([(0, 0), (0.050, 0), (0.054, 0.012), (0.040, 0.030), (0.016, 0.036), (0, 0.036)], BLKG, T_(0, 0.10, -0.175), 28)
        _D["hld"] = g.done()
    return _D["hld"]


def cabin(t, T_beg):
    d = night.street()
    n = t - T6
    y = 15.0 * n
    C0 = T_(CX6, y, 0.0)
    X = Heap()
    MX.town(X)
    MX.lamplight(X, y + 18, 1)
    night.flow(X, t, seed=9, n=26, hole=(CX6, y + 6, 14), eye=(CX6, y), v0=13.0)
    return d, X, C0, y, lambda q: (C0 @ np.array([*q, 1.0]))[:3]


def rainy(c, v, t, a=0.40):
    kk = c.getTotalMatrix().getScaleX()
    view = go.View(*v[:3], int(round(W * kk)), int(round(H * kk)), v[3])
    MX.rain(c, view, kk, t, v=(0, 15, 0), n=260, seed=6, near=1.2, a=a)
    return view, kk


def s6(t):
    """Навигатор закреплён на панели: «ВАДИМ, 6 минут», стрелка едет по маршруту."""
    d, X, C0, y, pt3 = cabin(t, T6)
    u = io_(t, T6, T7)
    j = 0.0016 * np.array([sin(t * 31), 0, sin(t * 43 + 1)])
    E, a = pt3(vlerp((-0.14, -0.12, 1.20), (-0.04, 0.02, 1.13), u)) + j, pt3(vlerp((0.09, 0.62, 1.10), (0.10, 0.56, 1.075), u)) + j * 0.5
    v = (E, a, 44, mix(-4, 1, u))
    N_ = Heap()
    N_.add(r10.salon10(), C0).add(holder6(), C0 @ NAVM)
    N_.light(pt3((0.05, 0.30, 1.16)), "8fc4ff", 0.60, 0.75), N_.light(pt3((-0.3, 0.1, 1.40)), "ffd9a0", 1.1, 0.85)
    q = 0.5 + 0.5 * sin(2 * pi * y / 16.0)
    N_.light(pt3((0.5, 0.4, 1.3)), "ffc070", 1.2, 0.9 * q**2)

    def top(c):
        kk = c.getTotalMatrix().getScaleX()
        view = go.View(*v[:3], int(round(W * kk)), int(round(H * kk)), v[3])
        P = [(C0 @ NAVM @ np.array([x * NS, 0.004, z * NS, 1.0]))[:3] for x, z in ((-195, -350), (195, -350), (195, 350), (-195, 350))]
        MX.pic(c, view, kk, P, 390, 700, lambda c: r10.navi(c, t + r10.T34 - T6))
        r10.vin(c, 0.45, 540, 820, 0.42, 1300)

    pl = r10.bagpl("sal10", (0.25, 0.42, 0.80))[0]
    return [Far((d["pl"], X, v, ((CX6, y + 16, 2), 24.0)), soft=6.0, dim=0.95), lambda c: rainy(c, v, t) and None, Near((pl, N_, v, (tuple(pt3((0.1, 0.4, 0.9))), 1.1)), line=0.005, S=2048, key=315), top]


def ribbon(P, w, side):
    g = Geo()
    F.limb(g, P, [(w, 0.0035)] * len(P), BELTM, 10, 60, side)
    return g


def tag7(c):
    w, h = 30, 14
    c.drawRect(skia.Rect.MakeWH(w, h), pt("fffaf0"))
    c.drawRect(skia.Rect.MakeXYWH(0.7, 0.7, w - 1.4, h - 1.4), pt("e0303c", 1, 0.6))
    lab(c, "ВАДИМУ", w / 2, 5.2, 6.2 * min(1, 26 / lwid("ВАДИМУ", 6.2, BLACK())), BLACK(), pt("1b1838"))
    lab(c, "300 000 $", w / 2, 10.6, 3.3, BLACK(), pt("2c8a4c"))


def s7(t):
    """Сумка на пассажирском кресле: встаёт бирка «ВАДИМУ», ремень защёлкивается."""
    d, X, C0, y, pt3 = cabin(t, T7)
    u = io_(t, T7, T8)
    j = 0.0016 * np.array([sin(t * 31), 0, sin(t * 43 + 1)])
    E, a = pt3(vlerp((0.02, 0.92, 1.18), (0.12, 0.86, 1.08), u)) + j, pt3(vlerp((0.44, 0.02, 0.60), (0.43, -0.02, 0.62), u)) + j * 0.5
    v = (E, a, 40, mix(5, 1, u))
    N_ = Heap()
    if "seat7" not in _D:
        g = Geo()
        P = t05.pillow
        import rooms

        rooms.pillow(g, (0.46, 0.60, 0.16), r10.SEATL, T_(0.42, 0.06, 0.40), 4.6, 44, 22)
        for s in (-1, 1):
            rooms.pillow(g, (0.13, 0.62, 0.21), r10.SEATS_, T_(0.42 + s * 0.265, 0.06, 0.42), 3.6, 36, 18)
        B_ = T_(0.42, -0.30, 0.78) @ R_("x", -12)
        for x in (-0.115, 0.0, 0.115):
            rooms.pillow(g, (0.125, 0.15, 0.70), r10.SEATL, B_ @ T_(x, 0, 0), 4.2, 30, 24)
        for s in (-1, 1):
            rooms.pillow(g, (0.13, 0.22, 0.66), r10.SEATS_, B_ @ T_(s * 0.245, 0.03, 0), 3.6, 36, 18)
        rooms.pillow(g, (0.30, 0.12, 0.20), r10.SEATL, B_ @ T_(0, 0, 0.48), 3.6)
        for x in (-0.07, 0.07):
            g.tube([(B_ @ np.array([x, 0, 0.30, 1]))[:3], (B_ @ np.array([x, 0, 0.42, 1]))[:3]], 0.008, CHRM, 8)
        g.box((0.02, 0.10, 0.36), (0.22, 1.2, 0.30), r10.DSH, ch=0.05)
        g.box((0.90, 0.0, 0.70), (0.12, 1.9, 0.90), r10.DSH, ch=0.04)
        rooms.pillow(g, (0.10, 0.62, 0.09), r10.DSH2, T_(0.81, 0.10, 0.80), 4)
        for x in (-0.42,):  # соседнее кресло
            rooms.pillow(g, (0.46, 0.17, 0.70), r10.SEATS_, T_(x, -0.30, 0.78) @ R_("x", -12), 4.2, 36, 20)
        g.box((0, -1.35, 0.55), (1.9, 0.2, 1.0), r10.DSH2, ch=0.05)
        g.box((0.18, 0.02, 0.50), (0.036, 0.05, 0.13), BUCM, R_("z", 0), ch=0.008)
        _D["seat7"] = g.done()
    N_.add(_D["seat7"], C0)
    tx = r10.bagpl()[1]
    k = back(t, BELT - 0.26, BELT, 0.6)
    n = t - BELT
    sq = 0.006 * sin(n * 30) * exp(-n * 9) if n > 0 else 0.0
    BM = C0 @ T_(0.42, 0.055, 0.476 + 0.003 * abs(sin(t * 9))) @ R_("z", 180) @ R_("z", 5) @ S_(1.0, 1.0, 1.0 - 0.02 * k + sq)
    with own("z1"):
        N_.add(SU.bag(tx, 0.44), BM)
        DE.pile(N_, tx, BM @ T_(0, 0, -0.012), lambda x: 1.0, None)
    f = in_(t, TAG - 0.24, TAG, 1.6)
    m = t - TAG
    tm = BM @ T_(0.0, -0.030, 0.232 + 0.35 * (1 - f)) @ R_("z", 4 + 30 * (1 - f)) @ R_("x", 20 + (10 * sin(m * 20) * exp(-m * 7) if m > 0 else 0)) @ R_("y", -4)
    if t > TAG - 0.24:
        N_.add(r10.tagm(), tm)
    # ремень: от стойки через сумку в замок
    B0 = np.array([0.70, -0.30, 1.16])
    P1 = [B0, vlerp((0.70, -0.14, 0.88), (0.67, 0.02, 0.80), k), vlerp((0.70, 0.02, 0.70), (0.60, 0.205, 0.640), k), vlerp((0.69, 0.08, 0.60), (0.45, 0.246, 0.575), k), vlerp((0.69, 0.11, 0.52), (0.30, 0.232, 0.545), k), vlerp((0.68, 0.12, 0.46), (0.150, 0.110, 0.530), k)]
    if t > BELT - 0.30:
        g = ribbon([tuple(pt3(p)) for p in P1], 0.027, tuple(vlerp((1, 0.1, 0.1), (0.62, 0.10, -0.78), k)))
        N_.add(g.done())
        g = Geo()
        g.box((0, 0, 0), (0.040, 0.010, 0.055), CHRM, T_(*pt3(P1[-1])) @ R_("y", 20 * (1 - k)), ch=0.003)
        N_.add(g.done())
    N_.light(pt3((0.10, 0.55, 1.36)), "ffdcaa", 1.3, 1.0, tuple(unit(np.array([0.36, -0.55, -0.72]))), 0.5), N_.light(pt3((0.8, 0.5, 1.2)), "6a9aff", 1.2, 0.7)
    q = 0.5 + 0.5 * sin(2 * pi * y / 16.0)
    N_.light(pt3((0.3, 0.7, 1.2)), "ffc070", 1.2, 0.6 * q**2)
    if 0 < n < 0.12:
        N_.light(pt3((0.2, 0.1, 0.58)), "ff6a5c", 0.4, 1.0 - n / 0.12)
    s_ = shake(t, [(TAG, 0.003, 5.0), (BELT, 0.006, 5.0)])
    v = (v[0] + s_, v[1] + s_ * 0.6, v[2], v[3])

    def top(c):
        if t > TAG - 0.24:
            kk = c.getTotalMatrix().getScaleX()
            MX.pic(c, go.View(*v[:3], int(round(W * kk)), int(round(H * kk)), v[3]), kk, [(tm @ np.array([x, y, 0.0012, 1.0]))[:3] for x, y in ((-0.1175, -0.055), (0.1175, -0.055), (0.1175, 0.055), (-0.1175, 0.055))], 30, 14, tag7)
        r10.vin(c, 0.45, 540, 820, 0.42, 1300)

    pl = r10.bagpl("t10s", (-0.35, 0.55, 0.76))[0]
    return [Far((d["pl"], X, v, ((CX6, y - 10, 2), 24.0)), soft=8.0, dim=0.75), Near((pl, N_, v, (tuple(pt3((0.42, 0.05, 0.62))), 0.8)), line=0.005, S=2048, key=316), top]


# ------------------------------------------------------------ 7. заодно
def loops(k, tight):
    """Красная нитка вокруг двоих: k — сколько намотано, tight — затянута."""
    N = 5.0
    a = np.linspace(0, 2 * pi * N * k, max(8, int(260 * k)))
    q = a / (2 * pi * N)
    ax, ay = mix(6.0, 4.55, tight), mix(2.9, 1.85, tight)
    e = lambda v: np.sign(v) * np.abs(v) ** 0.80
    x, y = -0.05 * (1 - tight) - 0.15 * tight + ax * e(np.cos(a + 0.6)), -0.35 - ay * e(np.sin(a + 0.6))
    z = 1.9 + 2.7 * q + 0.28 * np.sin(a * 1.0 + 1.0) + 0.10 * np.sin(a * 2.7)
    return np.stack([x, y, z], -1)


def s8(t):
    """Кукла Миши и карточка «ТЫ» рядом: красная нитка обматывает обоих и затягивается."""
    init5()
    X = Heap()
    k = cl((t - TIE[0]) / (TIE[1] - TIE[0]))
    g_ = back(t, KNOT - 0.20, KNOT, 1.6)
    n = t - KNOT
    wob = 5 * sin(n * 17) * exp(-n * 5) if n > 0 else 0.0
    f = 1 - in_(t, T8 - 0.12, T8 + 0.16, 1.4)
    m = t - T8 - 0.16
    ho = 0.22 * abs(sin(m * 13)) * exp(-m * 8) if m > 0 else 0
    with inclub():
        t06.show_doll(X, T_(mix(-3.3, -2.35, g_), 0.0, 0.0) @ R_("z", mix(-6, 12, g_)) @ R_("y", 5 * g_ + wob), (-6 * g_, 9 * g_, 8 * g_ - 26 * io_(t, T8 + 0.2, T8 + 0.5) * (1 - g_)), 0.5 + 0.4 * g_)
    X.add(_D["you"], T_(mix(3.0, 2.0, g_), mix(0.1, -0.7, g_), 0.03 + 7 * f + ho) @ R_("z", mix(10, -8, g_)) @ R_("y", -5 * g_ + wob * 0.8) @ R_("x", -7))
    if k > 0:
        P = loops(k, g_)
        g = Geo()
        g.tube([tuple(p) for p in P], 0.115, THRD, 9)
        if k < 1:  # клубок летит по кругу
            c_ = P[-1]
            for i in range(9):
                R = R_("z", 40 * i + 500 * t) @ R_("x", 37 * i)
                g.tube([(T_(*c_) @ R @ np.array([0.62 * cos(b), 0.62 * sin(b), 0, 1]))[:3] for b in np.linspace(0, 2 * pi, 25)], 0.12, THRD, 7)
            g.lathe([(max(0, 0.60 * cos(b)), 0.60 * sin(b)) for b in np.linspace(-pi / 2, pi / 2, 13)], THRD, T_(*c_), 24)
        else:  # бант
            q = np.array([0.15, -2.36 + 0.6 * (1 - g_), 3.3])
            for s in (-1, 1):
                L_ = [(0, 0, 0), (s * 0.8, -0.35, 0.75), (s * 1.75, -0.30, 0.55), (s * 1.5, -0.25, -0.10), (0, 0, 0)]
                g.tube([tuple(q + np.array(p) * (0.4 + 0.75 * g_)) for p in kit_smooth(L_)], 0.115, THRD, 9)
                E_ = [(0, 0, 0), (s * 0.5, -0.30, -0.8), (s * 0.95, -0.25, -1.7)]
                g.tube([tuple(q + np.array(p) * (0.4 + 0.75 * g_)) for p in kit_smooth(E_)], 0.115, THRD, 9)
            g.lathe([(max(0, 0.34 * cos(b)), 0.28 * sin(b)) for b in np.linspace(-pi / 2, pi / 2, 11)], THRD, T_(*q) @ FW, 18)
        X.add(g.done())
    X.light((-3.0, -12.0, 13.0), "ffdfae", 27.0, 0.95, (0.18, 0.70, -0.62), 0.46)
    X.light((9, 2, 7), "7fa4ff", 16.0, 0.8)
    X.light((0, -7, 3), "ff6a5c", 9.0, 0.35 * k)
    u = io_(t, T8, TIE[1])
    w = io_(t, KNOT - 0.25, KNOT + 0.15)
    E = vlerp((3.6, -17.4, 8.6), (-2.4, -17.6, 7.2), u)
    E = vlerp(E, (-0.4, -14.6, 6.4), w)
    A = vlerp((0.0, 0, 3.5), (0.0, 0, 3.4), u)
    sh = shake(t, [(T8 + 0.16, 0.08, 4.0), (KNOT, 0.14, 4.0)])
    return _D["pl8"], X, (E + sh, A + sh * 0.6, 45, mix(4.0, -1.0, u)), ((0, 0, 3.6), 9.5), None


def kit_smooth(P, n=10):
    P = np.array(P, "f8")
    return kit_cat(P, n)


def kit_cat(P, n):
    Q = np.vstack([P[:1] * 2 - P[1:2], P, P[-1:] * 2 - P[-2:-1]])
    o = []
    for i in range(1, len(Q) - 2):
        for s in np.linspace(0, 1, n, endpoint=False):
            a, b, c_, d = Q[i - 1 : i + 3]
            o.append(0.5 * (2 * b + (c_ - a) * s + (2 * a - 5 * b + 4 * c_ - d) * s * s + (3 * b - a - 3 * c_ + d) * s**3))
    o.append(P[-1])
    return np.array(o)


# ------------------------------------------------------------ 8. ладони на стекле
def palm(s, sc):
    """Кисть раскрытая: общий контур и подушечки, которые прижаты. s — +1: большой палец слева."""
    key = ("palm", s)
    if key not in _D:
        def cap(x, y, a, l, w, y0=0.0):
            q = skia.Path()
            q.addRoundRect(skia.Rect.MakeLTRB(-w, y0 - l, w, y0), w, w)
            m = skia.Matrix()
            m.setRotate(s * a), m.postTranslate(s * x, y)
            q.transform(m)
            return q

        out_ = kit.curve([(s * x, y) for x, y in ((-60, -34), (-22, -56), (26, -54), (62, -30), (70, 26), (54, 92), (36, 150), (-34, 150), (-50, 96), (-72, 40))], True)
        F_ = ((-45, -30, -15, 128, 20.5), (-14, -44, -4, 146, 21.5), (19, -42, 6, 135, 20.5), (50, -26, 17, 104, 17.5))
        pads = [kit.curve([(s * x, y) for x, y in ((-46, -28), (0, -42), (50, -26), (58, 0), (30, 16), (-30, 12))], True), kit.curve([(s * x, y) for x, y in ((-60, 34), (-34, 20), (-16, 60), (-26, 96), (-48, 88))], True), kit.curve([(s * x, y) for x, y in ((24, 34), (58, 18), (58, 60), (42, 94), (22, 84))], True)]
        for x, y, a, l, w in F_:
            out_ = skia.Op(out_, cap(x, y + 22, a, l + 22, w), skia.PathOp.kUnion_PathOp)
            pads += [cap(x, y, a, 0.30 * l, w - 5, -0.12 * l), cap(x, y, a, 0.24 * l, w - 5, -0.46 * l), cap(x, y, a, 0.25 * l, w - 3, -0.73 * l)]
        out_ = skia.Op(out_, cap(-46, 62, -47, 150, 23), skia.PathOp.kUnion_PathOp)
        pads += [cap(-46, 62, -47, 46, 17, -98), cap(-46, 62, -47, 40, 16, -50)]
        _D[key] = out_, pads
    o, P = _D[key]
    m = skia.Matrix()
    m.setScale(sc, sc)
    q = skia.Path(o)
    q.transform(m)
    L_ = []
    for p in P:
        p = skia.Path(p)
        p.transform(m)
        L_.append(p)
    return q, L_


def s9(t):
    """Запотевшее стекло, за ним тёмный силуэт; ладони бьют в стекло и оставляют отпечатки."""
    d, who = night.street(), z1.people()
    base = T_(*z1.W0) @ R_("z", -z1.AZ)
    pt3 = lambda *q: (base @ np.array([*q, 1.0]))[:3]
    X = Heap()
    MX.town(X)
    MX.lamplight(X, z1.W0[1], 1)
    night.flow(X, t, seed=9, n=24, hole=(z1.W0[0], 0, 16), eye=(z1.W0[0], 0))
    FR_ = Heap()
    FR_.add(z1.window(), base)
    FR_.light(pt3(0.05, -0.42, -0.30), "ffb070", 0.60, 0.35), FR_.light(pt3(-0.2, -0.3, 0.30), "8fb0ff", 0.60, 0.35)
    j = shake(t, [(h, a, 4.0) for h, a in zip(HITS, (0.006, 0.006, 0.012))])
    u = cl((t - T9) / (DUR - T9))
    z_ = 0.05 * u + 0.05 * io_(t, HITS[2] - 0.1, HITS[2] + 0.15)
    v = (pt3(j[0], -z1.GY - 0.02 + z_, j[2] + 0.004), pt3(j[0] * 0.4, 0.0, j[2] * 0.4 + 0.006), 27.0, j[1] * 300)
    sd = (pt3(0, 0.2, 0), 1.3)
    hit = sum(spring(t, h, 34, 9) * a for h, a in zip(HITS, (0.5, 0.5, 1.0)))

    def over(c):
        k = c.getTotalMatrix().getScaleX()
        view = go.View(*v[:3], int(round(W * k)), int(round(H * k)), v[3])
        q = [pt3(-0.8, 0, 0.214 + 0.8 * math.tan(rad_(4.5))), pt3(0.8, 0, 0.214 - 0.8 * math.tan(rad_(4.5))), pt3(0.8, 0, -0.186 + 0.8 * math.tan(rad_(2))), pt3(-0.8, 0, -0.186 - 0.8 * math.tan(rad_(2)))]
        x, y, _ = MX.p2(view, k, np.array(q))
        cx, cy = [float(a) for a in MX.p2(view, k, pt3(0.004, 0, 0.0))[:2]]
        PH = []  # ладони: место, когда, сила
        for (px, pz, s, hs, rot) in ((0.092, -0.024, 1, (HITS[0], HITS[2]), 10), (-0.090, -0.012, -1, (HITS[1], HITS[2]), -11)):
            for i, h in enumerate(hs):
                X_, Y_ = [float(a) for a in MX.p2(view, k, pt3(px + (-0.010 * s if i else 0), 0, pz + (0.030 if i else 0)))[:2]]
                PH.append((X_, Y_, s, h, rot + (4 * s if i else 0), i))
        c.save()
        c.clipPath(poly(list(zip(x.tolist(), y.tolist()))), doAntiAlias=True)

        def figure(b, col, dx=0.0, dy=0.0, a=1.0):
            """Силуэт: голова, плечи, руки к стеклу."""
            z = 1.0 + 0.05 * u + 0.05 * hit
            c.save()
            c.translate(cx + dx, cy + 40 + dy), c.scale(z, z)
            P = pt(col, a, blur=b)
            c.drawPath(ell(0, -250, 118, 152), P)
            c.drawPath(ell(-116, -240, 20, 36), P), c.drawPath(ell(116, -240, 20, 36), P)
            c.drawPath(kit.curve([(-62, -140), (-66, -70), (-190, -8), (-330, 40), (-420, 190), (-470, 520), (470, 520), (420, 190), (330, 40), (190, -8), (66, -70), (62, -140)], True), P)
            c.restore()
            for X_, Y_, s, h, rot, i in PH:  # предплечья
                if i and t < h:
                    continue
                if not i and t > HITS[2]:
                    continue
                o = 1 - io_(t, h - 0.13, h)
                c.save()
                c.translate(dx + 60 * s * o, dy + 70 * o)
                w = kit.curve([(X_ - 52, Y_ + 150), (X_ + 52, Y_ + 150), (X_ + 96 + 60 * s, Y_ + 420), (X_ + 90 + 40 * s, Y_ + 760), (X_ - 110 + 40 * s, Y_ + 760), (X_ - 86 + 60 * s, Y_ + 420)], True)
                c.drawPath(w, P)
                c.translate(X_, Y_), c.rotate(rot)
                c.drawPath(palm(s, 1.30 - 0.08 * o)[0], pt(col, a, blur=mix(3, b, min(1, o * 3)) if b < 15 else b))
                c.restore()

        figure(20, "ff8a50", 12, -9, 0.55), figure(20, "5c8cff", -14, -6, 0.55)
        figure(13, "070b20", 0, 0, 0.97)
        c.drawPath(poly([(cx - 34, cy - 70), (cx + 34, cy - 70), (cx + 46, cy + 330), (cx, cy + 390), (cx - 46, cy + 330)]), pt("a01c30", 0.55, blur=16))
        MX.rain(c, view, k, t, n=200, seed=3, near=0.75, a=0.34)
        # пар на стекле, ладони его стирают
        c.saveLayer(None, None)
        c.drawPaint(pt(sh=lin(0, cy - 700, 0, cy + 620, [p6.C_("90a8e0", 0.26), p6.C_("a4baec", 0.40), p6.C_("7c98d4", 0.34)], [0, 0.5, 1])))
        hole = lambda a, b=0: skia.Paint(AntiAlias=True, Color=skia.Color4f(0, 0, 0, a), BlendMode=skia.BlendMode.kDstOut, **(dict(MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, b)) if b else {}))
        qr = rnd(17)
        for i in range(11):  # дорожки стёкших капель
            X0, w0, y0 = qr.uniform(40, 1040), qr.uniform(3, 9), qr.uniform(-100, 700)
            L0 = 380 + 240 * ((t * qr.uniform(0.3, 1.1) + qr.random()) % 1.0)
            r_ = skia.Path()
            r_.moveTo(X0, y0), r_.cubicTo(X0 + 6, y0 + L0 * 0.3, X0 - 7, y0 + L0 * 0.6, X0 + 3, y0 + L0)
            c.drawPath(r_, skia.Paint(AntiAlias=True, Color=skia.Color4f(0, 0, 0, 0.8), BlendMode=skia.BlendMode.kDstOut, Style=skia.Paint.kStroke_Style, StrokeWidth=w0, StrokeCap=skia.Paint.kRound_Cap))
        for X_, Y_, s, h, rot, i in PH:
            n = t - h
            if n < 0:
                continue
            c.save()
            c.translate(X_, Y_), c.rotate(rot)
            c.drawPath(palm(s, 1.30)[0], hole(0.92, 5))
            c.restore()
            for e in range(4):  # потёки из-под ладони
                x1, l1 = X_ + (-48 + 32 * e) * 1.05, 210 * io_(n, 0.10 + 0.07 * e, 1.0 + 0.15 * e) * (0.6 + 0.4 * ((e * 7) % 3) / 2)
                if l1 > 4:
                    c.drawPath(rr(x1 - 3.5, Y_ + 90, 7, l1, 3.5), hole(0.85))
        c.restore()
        for X_, Y_, s, h, rot, i in PH:  # край отпечатка блестит водой
            n = t - h
            if n < 0:
                continue
            if i or t < HITS[2]:  # прижатые подушечки светлее
                c.save()
                c.translate(X_, Y_), c.rotate(rot)
                q, pads = palm(s, 1.30)
                c.save()
                c.clipPath(q, doAntiAlias=True)
                c.drawPaint(pt(sh=lin(0, 40, 0, 190, [p6.C_("8a5a5c", 1.0), p6.C_("0c1026", 1.0)], [0, 1])))
                for p in pads:
                    c.drawPath(p, pt("c48a7c", 0.75, blur=11))
                for p in pads:
                    c.drawPath(p, pt("efc0a8", 0.50, blur=8))
                c.drawPath(q, pt("3a2038", 0.65, 16, blur=8))  # к краю кисть уходит от стекла
                c.restore()
                c.drawPath(q, pt("0a0c20", 0.85, 2.6))
                c.restore()
            z1.burst(c, X_, Y_, n, 5 + 2 * i + (s > 0), 34, 190)
        z1.glassdrops(c, view, k, t, base, n=150)
        c.restore()

    top = lambda c: c.drawRect(skia.Rect.MakeWH(W, H), pt(sh=rad(540, 820, 1240, [p6.C_("050818", 0.0), p6.C_("050818", 0.0), p6.C_("050818", 0.62)], [0, 0.50, 1])))
    return [Far((d["pl"], X, v, sd), soft=13.0, dim=0.92), over, Near((who["pl"], FR_, v, sd), line=0.006, key=318), top]


SHOTS = [(s1, T0, None), (s2, T2, None), (s3, T3, ("рывок", 34, 0, 0.11)), (s4, T4, ("рывок", 40, 0, 0.12)), (s5, T5, None), (s6, T6, ("рывок", 40, 0, 0.12)), (s7, T7, None), (s8, T8, None), (s9, T9, None)]
TITLES = []


def top(c, t):
    pass

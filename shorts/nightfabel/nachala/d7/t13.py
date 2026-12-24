"""«Помогите! Давит!» → «Дышите глубже» → звонит Юля → силуэт за решёткой → снова три секунды, плита вверх → рассвет: пропуск «ТЫ» поднимается из лужи, поворачивается — «МАКС АНДРЕЕВ» → «ДУХLESS»."""
from osnova import *
import figura as F
import night, kab
import mixkit as MX
import n2, p6
import r08, r12, r13
import t01, t06, t07, t10, t11
from r10 import vin
from t07 import CHRM
from lyudi7 import kto, stand
from tolpa import own, grab, hub_, lico

T0 = r12.T43
T2, T3, T4, T5 = r13.T44, r13.T44b, r13.T45, r13.T46
RISE = (T5 + 0.12, at("Макс Андреев") + 0.10)  # лента натянулась, пропуск поднялся
TURN = (at("Макс Андреев") - 0.12, at("Макс Андреев") + 0.42)  # повернулся другой стороной
FILM = r13.FILM
DUR = r13.DUR
_D = {}


# ------------------------------------------------------------ 3. Юля в полиции
def bigbag():
    """Жёлтый рюкзак на лавке."""
    if "bp" not in _D:
        g = Geo()
        y1, y2 = mat2("ffd45c", "eca428", "8c5418", "3c200c", "fff0b4", "ffcc58"), mat2("ffb83c", "cc7c20", "6c3c14", "2c140a", "ffe0a0", "e8a040")
        import rooms

        rooms.pillow(g, (0.40, 0.24, 0.48), y1, T_(0, 0, 0.24), 4.0, 48, 28)
        rooms.pillow(g, (0.32, 0.10, 0.22), y2, T_(0, -0.13, 0.15), 4.0, 40, 20)
        rooms.pillow(g, (0.41, 0.25, 0.16), y2, T_(0, -0.01, 0.42) @ R_("x", 8), 3.4, 44, 20)
        g.tube([(-0.05, 0.02, 0.48), (-0.04, 0.02, 0.56), (0.04, 0.02, 0.56), (0.05, 0.02, 0.48)], 0.012, y2, 10)
        for s in (-1, 1):
            g.box((s * 0.09, -0.142, 0.36), (0.030, 0.012, 0.13), t07.BLKG, ch=0.003)
            g.box((s * 0.09, -0.150, 0.30), (0.045, 0.012, 0.030), CHRM, ch=0.003)
        g.lathe([(0.052, 0), (0.052, 0.008), (0.045, 0.012), (0, 0.012)], mat2("ff7cb8", "d84488", "6c1c48", "2c0a1c", "ffd0e8", "ff98c8"), T_(0.07, -0.188, 0.18) @ R_("x", 90), 28)
        _D["bp"] = g.done()
    return _D["bp"]


def s3(t):
    """За решёткой тёмный силуэт с телефоном у уха, на лавке жёлтый рюкзак; на «заберёшь» рука хватает прут."""
    X, P_ = Heap(), Heap()
    m = kto("yulia")
    fz = float(lico(m)[2])
    X.add(r13.cell()).add(bigbag(), T_(-0.62, 1.46, 0.485) @ R_("z", -10) @ S_(1.10))
    k = back(t, r13.ASK - 0.05, r13.ASK + 0.30, 1.1)
    u = cl((t - T3) / (T4 - T3))
    M = T_(0.10, 0.46 - 0.14 * k, 0) @ R_("z", 180)
    E = np.array([0.10 - 0.12 * u, -1.75 + 0.28 * io_(u, 0, 1), fz - 0.06])
    p = stand(m, spine=(3 + 4 * k, 0, 2 * sin(t * 1.6)), head=(0, 4, 6 + 6 * k), gap=0.04)
    p.look(own(M, E), 0.85, roll=6 + 6 * k)
    fy, hz = float(lico(m)[1]), float(lico(m)[2])
    ear = np.array([0.088, fy - 0.085, hz - 0.030 - 0.02 * k])
    grab(p, "R", ear + np.array([0.022, 0.0, -0.030]), pt=hub_, el=(0.50, 0.05, -1), hand="hold", dir_=(-0.10, -0.10, 1), palm=(-1, 0.15, 0.05), reach=0.10)
    if k > 0.02:
        grab(p, "L", own(M, vlerp((0.36, 0.20, hz - 0.75), (0.34, -0.004, hz - 0.28), k)), pt=hub_, el=(-0.55, -0.2, -1), hand="fist" if k > 0.8 else "wide", dir_=(0.45, 0.85, 0.10), palm=(0.85, -0.45, 0), reach=0.10)
    a = dict(m.mesh(_D.setdefault("tx", t11.r11.atlas()), p, None))
    a["U"], a["G"] = np.full((len(a["V"]), 2), -1.0), np.full(len(a["T"]), t11.SILV)
    X.add(a, M)
    c = hub_(p, "R")
    X.add(r08.phone8("yucall"), M @ T_(*(c + np.array([0.004, 0.012, 0.012]))) @ R_("z", 82) @ R_("x", 8) @ R_("y", 6))
    X.light((M @ np.array([*(ear + np.array([0.09, 0.02, 0.02])), 1.0]))[:3], "7cb8ff", 0.42, 1.0)
    X.add(r13._K["bars"]).add(r13._K["polsg"], T_(0.0, -0.05, fz + 0.52) @ S_(0.56))
    X.light((0.0, 1.0, 2.9), "ffe8b0", 2.8, 1.25), X.light((-0.9, 0.9, 1.9), "ffd890", 1.8, 0.55), X.light((0.95, 1.2, 2.2), "7fb0ff", 1.8, 0.45)
    v = (E, np.array([0.0, 0.4, fz - 0.14]), 37 - 4 * k, mix(-2.0, 1.0, u))
    p_ = r13.pl44()
    return [Layer((p_, X, v, ((0, 0.2, 1.2), 2.6)), S=3072, line=0.008, key=442), lambda c_: vin(c_, 0.50, 540, 800, 0.40, 1250, "060a20")]


# ------------------------------------------------------------ 4. снова три секунды
def s4(t):
    r = r13.s45(t)
    return r + [lambda c: r13.ring(c, t)]


# ------------------------------------------------------------ 5. рассвет
XY5 = np.array([n2.XL + 1.6, 40.0, 0.0])
BW, BHH = 0.150, 0.208


def named(c):
    """Другая сторона пропуска: имя."""
    w, h = 13, 18
    c.drawPath(rr(0, 0, w, h, 0.9), pt(sh=lin(0, 0, 0, h, ["ffffff", "e0e6fa"])))
    c.drawRect(skia.Rect.MakeXYWH(0, 0, w, 3.0), pt("2450c0"))
    lab(c, "БАНК «МЕГАПОЛИС»", w / 2, 1.6, 1.3 * min(1, 11.4 / lwid("БАНК «МЕГАПОЛИС»", 1.3, BLACK())), BLACK(), pt("ffffff"))
    for i, s in enumerate(("МАКС", "АНДРЕЕВ")):
        q = 4.4 if i == 0 else 3.0
        lab(c, s, w / 2, (6.3, 10.1)[i], q * min(1, 11.4 / lwid(s, q, BLACK())), BLACK(), pt("18204c"))
    lab(c, "кредитный отдел", w / 2, 12.9, 1.15 * min(1, 10.4 / lwid("кредитный отдел", 1.15, kit.SANS(True))), kit.SANS(True), pt("4c5a90"))
    c.save(), c.translate(6.5, 15.4), c.rotate(-5)
    c.drawPath(rr(-5.2, -1.45, 10.4, 2.9, 0.4), pt("d81c30", 1, 0.34))
    lab(c, "УВОЛЕН", 0, 0.05, 2.1 * min(1, 9.2 / lwid("УВОЛЕН", 2.1, BLACK())), BLACK(), pt("d81c30"))
    c.restore()


def init5():
    if "pl5" in _D:
        return
    tx = Tex(4096, 2100)
    tx.add("you", 13, 18, t10.badgeart, 110), tx.add("max", 13, 18, named, 110)
    g = Geo()
    w, h = BW, BHH
    g.box((0, 0, 0), (w + 0.012, 0.006, h + 0.012), t06.CRDB, ch=0.002)
    card = lum("ffffff", 0.0, tex=1)
    quad(g, (-w / 2, -0.0036, -h / 2), (1, 0, 0), (0, 0, 1), w, h, t06.CRD, tx.full("you"))
    quad(g, (w / 2, 0.0036, -h / 2), (-1, 0, 0), (0, 0, 1), w, h, t06.CRD, tx.full("max"))
    g.box((0, 0, h / 2 + 0.016), (0.034, 0.010, 0.026), CHRM, ch=0.002)
    g.tube([(0.010 * cos(a), 0, h / 2 + 0.036 + 0.010 * sin(a)) for a in np.linspace(0, 2 * pi, 17)], 0.0026, CHRM, 8)
    _D["pass"] = g.done()
    pl = Place(tx.done(), np.full((64, 64, 3), 60, "u1"), (-60.0, 60.0, 64 / 120.0), n2.dawn().SK, tuple(n2.dawn().sk), L=(-0.50, -0.50, 0.70), fog=(255, 190, 150, 90.0, 500.0, 1, 1), GW=np.full((256, 256), 255, "u1"), gw=(-100.0, 100.0, 256 / 200.0, 1.0), wet=0.0, hgt=10.0, dark=0.45)
    pl.tn = np.array([1.06, 0.96, 0.92])
    _D["pl5"] = pl
    a = np.linspace(0, 2 * pi, 97)[:-1]
    r = 0.50 + 0.06 * np.sin(2 * a + 0.2) + 0.045 * np.sin(3 * a + 1.0) + 0.02 * np.sin(5 * a + 1)
    _D["rim"] = np.stack([r * np.cos(a) * 0.95, r * np.sin(a) * 1.1 + 0.05, 0 * a + 0.002], -1)


_Q5 = rnd(9).random((40, 6))


def s5(t):
    """Рассвет, мокрый проспект. Пропуск «ТЫ» лежит в луже, лента тянет его вверх, он поворачивается: «МАКС АНДРЕЕВ. УВОЛЕН». Потом название."""
    init5()
    d = night.street()
    x, y, _ = XY5
    X = Heap()
    X.add(d["low"]).add(d["front"]).add(d["high"]).add(d["street"])
    night.flow(X, t, seed=11, n=16, hole=(x, y, 12.0), eye=(x, y))
    k = io_(t, *RISE)
    q = io_(t, *TURN)
    u = cl((t - T5) / (DUR - T5))
    zc = mix(0.012, 1.42, k)
    C_ = np.array([x, y + mix(0.06, 0.16, k), zc])
    n = t - TURN[1]
    sw = 6 * sin(max(0, n) * 6.5) * exp(-max(0, n) * 1.6)
    tilt = mix(-90, 0, min(1.0, 1.35 * k))  # лежал лицом вверх, повис
    M = T_(*C_) @ R_("z", mix(-14, 0, k) + 180 * q + sw) @ R_("x", tilt) @ R_("y", 5 * sin(t * 3.1) * k * (1 - 0.6 * q))
    N_ = Heap()
    N_.add(_D["pass"], M)
    top_ = (M @ np.array([0, 0, BHH / 2 + 0.046, 1]))[:3]
    A = np.array([x + 0.02, y + 0.22, zc + mix(2.4, 1.2, k)])
    g = Geo()
    for s in (-1, 1):  # две пряди ленты; сначала лежат петлёй, потом натянуты
        b = top_ + np.array([s * mix(0.10, 0.004, k), mix(0.16, 0.0, k), mix(0.0, 0.12, k)])
        e = top_ + np.array([s * mix(0.26, 0.022, k), mix(0.34, 0.01, k), mix(0.10, 0.42, k)])
        F.limb(g, [tuple(top_), tuple(b), tuple(e), tuple(A + [s * 0.05, 0, 0])], [(0.0095, 0.0016)] * 4, t06.LAN, 8, 40, (1, 0, 0))
    N_.add(g.done())
    N_.light(C_ + [-0.6, -0.7, 0.5], "ffe2c0", 1.8, 0.75), N_.light(C_ + [0.5, 0.4, 0.3], "ffb070", 1.2, 0.55)
    E = vlerp((x + 0.06, y - 0.62, 0.50), (x + 0.0, y - 0.47, 1.40), k) + np.array([0, 0.03 * u, 0])
    a = vlerp((x + 0.01, y + 0.30, 0.02), (x, y + 0.2, 1.445), k)
    v = (E, a, 44, mix(-4.0, 0.0, k))
    f0 = 1 - io_(t, T5, T5 + 0.30)

    def water(c):
        if k > 0.97:
            return
        kk = c.getTotalMatrix().getScaleX()
        view = go.View(*v[:3], int(round(W * kk)), int(round(H * kk)), v[3])
        xx, yy, dd = MX.p2(view, kk, _D["rim"] + XY5)
        if (dd < 0.08).any():
            return
        g_ = poly(list(zip(xx.tolist(), yy.tolist())))
        c.save(), c.clipPath(g_, doAntiAlias=True)
        c.drawPaint(pt(sh=lin(0, 600, 0, 1500, [p6.C_("ffd0a0", 0.40), p6.C_("a8b8f0", 0.28), p6.C_("2c3c80", 0.34)], [0, 0.45, 1])))
        th = np.linspace(0, 2 * pi, 33)
        for j in range(5):  # круги, когда пропуск вынули
            w = t - RISE[0] - 0.16 - 0.16 * j
            if 0 < w < 0.9:
                R = 0.05 + 0.42 * w
                xx, yy, _ = MX.p2(view, kk, XY5 + np.stack([R * np.cos(th), 0.06 + R * np.sin(th), 0 * th + 0.003], -1))
                c.drawPath(poly(list(zip(xx.tolist(), yy.tolist()))), pt("fff4e4", 0.75 * (1 - w / 0.9), 4))
        c.restore()
        c.drawPath(g_, pt("fff0e0", 0.55, 2.6))
        if k < 0.3:
            s_ = 1 - k / 0.3
            Q = np.array([[-0.085, -0.10, 0], [0.095, -0.10, 0], [0.095, 0.115, 0], [-0.085, 0.115, 0]]) @ R_("z", -14)[:3, :3].T
            xx, yy, _ = MX.p2(view, kk, Q + XY5 + [0.006, 0.054, 0.002])
            c.drawPath(poly(list(zip(xx.tolist(), yy.tolist()))), pt("141a40", 0.70 * s_, blur=9))

    def drip(c):  # с пропуска стекает вода
        kk = c.getTotalMatrix().getScaleX()
        view = go.View(*v[:3], int(round(W * kk)), int(round(H * kk)), v[3])
        for a_, b_, r0, v_, e_, o_ in _Q5:
            z_ = t - RISE[0] - 0.10 - 0.9 * o_
            if not 0 < z_ < 0.55:
                continue
            zz = mix(0.012, 1.42, io_(t - z_, *RISE)) - BHH * 0.48 - 4.9 * z_ * z_
            if zz < 0.01:
                continue
            xx, yy, dd = MX.p2(view, kk, np.array([[x + (a_ - 0.5) * BW, y + 0.14, zz], [x + (a_ - 0.5) * BW, y + 0.14, zz + 0.012 + 0.012 * r0]]))
            if (dd < 0.05).any():
                continue
            q_ = 5 + 6 * r0
            c.drawLine(float(xx[0]), float(yy[0]), float(xx[1]), float(yy[1]), pt("fff6ea", 0.85, q_, cap=1))
            c.drawCircle(float(xx[0]), float(yy[0]), q_ * 0.72, pt("ffffff", 0.95))

    def title(c):
        if f0 > 0.01:
            c.drawPaint(pt("fff3d8", f0))
        z = back(t, FILM - 0.06, FILM + 0.16, 1.7)
        if z <= 0.02:
            return
        c.drawRect(skia.Rect.MakeWH(W, 700), pt(sh=lin(0, 0, 0, 700, [p6.C_("1a0e28", 0.78 * min(1, z)), p6.C_("1a0e28", 0.0)])))
        c.save(), c.translate(540, 300), c.scale(z, z)
        s = 205 * 900 / lwid("ДУХLESS", 205, BLACK())
        wd = lwid("ДУХ", s, BLACK()) - 38
        x0 = -(wd + lwid("LESS", s, BLACK())) / 2
        for w_, o in (("ДУХ", x0), ("LESS", x0 + wd)):
            lab(c, w_, o, 9, s, BLACK(), pt("0d0a18", 0.50, blur=10), 0)
        lab(c, "ДУХ", x0, 0, s, BLACK(), pt("ffffff"), 0), lab(c, "LESS", x0 + wd, 0, s, BLACK(), pt("ff3b45"), 0)
        c.restore()
        j = io_(t, FILM + 0.14, FILM + 0.34)
        if j > 0.01:
            lab(c, "фильм 2012 года", 540, 452, 46, BLACK(), pt("ffffff", j))

    return [Far((n2.dawn(), X, v, ((x, y + 10, 2), 26.0)), soft=mix(0.8, 6.0, k), dim=1.0), water, Near((_D["pl5"], N_, v, (tuple(C_), 0.45)), S=1536, line=0.0016, key=445), drip, title]


SHOTS = [(r12.s43, T0, ("рывок", 0, -26, 0.10)), (r13.s44a, T2, None), (s3, T3, ("рывок", 30, 0, 0.12)), (s4, T4, ("рывок", 0, 30, 0.12)), (s5, T5, None)]
TITLES = []


def top(c, t):
    pass

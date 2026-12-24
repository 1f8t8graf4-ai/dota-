"""Сумка за спиной, пачка сползает к тебе → педаль → машина рвёт с места → зеркало, в нём силуэт Вадима → бейдж в луже, красный свет гаснет."""
from osnova import *
import figura as F
import night, wheels, rooms
import mixkit as MX
import z1, z2, z3, z4, p6
import sumka as SU
import dengi as DE
import r10, r11
import t05, t06, t07, t10
from r10 import CARX, bag34, vin
from t10 import tag7
from t07 import CHRM
from lyudi7 import kto, Poza, stand


T0 = at("Его деньги") - 0.05
SLIP = (at("просто протяни") - 0.05, at("протяни руку") + 0.10)  # пачка съезжает с горы
LAND = at("протяни руку") + 0.40  # шлёпнулась на край дивана
T2 = at("Но тебе обидно") - 0.05
GAS = at("жмёшь на") + 0.02
T3 = at("газ: «Получишь") + 0.30
T4 = at("Смотри внимательно: вон") - 0.05
STOP = at("Живым ты") - 0.25  # силуэт перестал бежать
T5 = at("больше не увидишь") - 0.10
DUR = at("Завтра отдавать") - 0.05
_D = {}

SILV = mat2("1c2446", "0e1430", "060818", "020308", "ffd9a0", "3a4c88", hard=0, hiw=0.9, line=0.4)
ASPH = mat2("34406c", "202a50", "0c1230", "050818", "8ca4e4", "2c3c74", hard=0, hiw=0.2, line=0.3, ref=0.5)


# ------------------------------------------------------------ 1. деньги за тобой
def s1(t):
    """Назад через плечо: сумка на диване, за стеклом дождь; верхняя пачка сползает и падает к самому зрителю."""
    d, who = night.street(), z1.people()
    z2.places(who)
    bk, _ = r11.back36()
    B0 = z2.BASE
    pt3 = lambda *q: (B0 @ np.array([*q, 1.0]))[:3]
    X = Heap()
    MX.town(X)
    MX.lamplight(X, -14, 1)
    night.flow(X, t, seed=9, n=24, hole=(-9.0, -4, 14), eye=(-9.0, 0))
    u = cl((t - T0) / (T2 - T0))
    w = io_(t, T0 - 0.05, T0 + 0.60)
    z = io_(t, SLIP[0], LAND)
    E = vlerp((0.36, -0.94, 0.66), (0.05, -0.84, 0.62), w) + np.array([0, 0.03 * u, 0.05 * z])
    a = vlerp(vlerp((0.62, -0.10, 0.30), (0.03, 0.06, 0.165), w), (0.04, -0.06, 0.085), z)
    v = (pt3(*E), pt3(*a), mix(46, 43, u), mix(-6, 0, w))
    BM = B0 @ T_(-0.02, 0.02, 0.0) @ R_("z", 4)
    N_, TM = bag34(t, BM)
    N_.add(bk, B0)
    tx = r10.bagpl()[1]
    k = in_(t, SLIP[0], SLIP[1], 1.8)
    f = in_(t, SLIP[1], LAND, 1.7)
    n = t - LAND
    P = vlerp((0.10, -0.03, 0.262), (0.125, -0.165, 0.235), k)
    P = vlerp(P, (0.115, -0.300, 0.062), f) + np.array([0, 0, 0.018 * sin(pi * f)])
    if n > 0:
        P = P + np.array([0, 0, 0.010 * abs(sin(n * 17)) * exp(-n * 9)])
    N_.add(DE.bundle(tx, 1), B0 @ T_(*P) @ R_("z", mix(18, -14, max(k * 0.3, f))) @ R_("x", mix(-6, -34, k) * (1 - f) + 8 * f) @ S_(1.25))
    N_.light(pt3(0.0, -0.10, 0.80), "ffd9a0", 1.15, 0.72), N_.light(pt3(0.10, 0.55, 0.62), "ff3a34", 0.75, 0.40), N_.light(pt3(-0.7, 0.0, 0.55), "6a9aff", 0.9, 0.35)
    sh = shake(t, [(LAND, 0.003, 5.0)])
    v = (v[0] + sh, v[1] + sh, v[2], v[3])
    (y0, z0, w0), (y1, z1_, w1) = z2.RW

    def glass(c):
        kk = c.getTotalMatrix().getScaleX()
        view = go.View(*v[:3], int(round(W * kk)), int(round(H * kk)), v[3])
        q = np.array([pt3(-w0, y0, z0), pt3(w0, y0, z0), pt3(w1, y1, z1_), pt3(-w1, y1, z1_)])
        x, y, dd = MX.p2(view, kk, q)
        if (dd < 0.05).any():
            return
        c.save()
        c.clipPath(poly(list(zip(x.tolist(), y.tolist()))), doAntiAlias=True)
        MX.rain(c, view, kk, t, n=200, seed=3, near=1.4, a=0.40)
        c.drawPaint(pt("ff2a34", 0.10, mode="Screen"))
        c.restore()

    def top(c):
        kk = c.getTotalMatrix().getScaleX()
        MX.pic(c, go.View(*v[:3], int(round(W * kk)), int(round(H * kk)), v[3]), kk, [(TM @ np.array([x, y, 0.0012, 1.0]))[:3] for x, y in ((-0.1175, -0.055), (0.1175, -0.055), (0.1175, 0.055), (-0.1175, 0.055))], 30, 14, tag7)
        vin(c, 0.55, 540, 860, 0.44, 1300, "050818")

    return [Far((d["pl"], X, v, ((-9, -8, 2), 26.0)), soft=6.0, dim=0.85), glass, Near((z2._Z["pl"], N_, v, (pt3(0, 0, 0.18), 0.75)), S=2048, line=0.006, key=412), top]


# ------------------------------------------------------------ 2. газ
MP2 = r11.Map((T2, 0.05), (GAS - 0.30, 0.36), (GAS, 0.73), (T3, 1.45))


def s2(t):
    """Сверху спидометр, снизу ботинок давит педаль."""
    return z3.s3(MP2(t))


# ------------------------------------------------------------ 3. с места в дождь
def way(t):
    n = max(0.0, t - T3 + 0.12)
    return 1.0 * n + 3.0 * n * n


def s3(t):
    """Купе рвёт с места: колесо буксует у самой камеры, веер воды, красные огни уходят в дождь."""
    d = night.street()
    X = Heap()
    MX.town(X)
    y = 3.4 + way(t)
    n = t - T3
    MX.drive(X, CARX + 0.1, y, roll=-(y + 6 * exp(-2 * max(0, n))) / 0.35 * 57.3, brake=0.55, squat=1.8 * exp(-1.6 * max(0, n)), yaw=3.5 * sin(n * 7) * exp(-1.8 * max(0, n)))
    MX.lamplight(X, 8, 1)
    night.flow(X, t, seed=9, n=22, hole=(CARX, 8, 44), eye=(CARX, 0), v0=9.0)
    k = cl(n / (T4 - T3))
    s = shake(t, [(T3, 0.035, 3.5)])
    E = np.array([CARX - 1.75 + 0.35 * k, -2.2 - 0.5 * k, 0.42 + 0.30 * k]) + s
    a = np.array([CARX + 0.10 + 0.1 * k, 4.6, 0.92 + 0.45 * k]) + s
    v = (E, a, 56, mix(-5.0, 0.0, k))

    w = t - WAVE

    def over(c):
        kk = c.getTotalMatrix().getScaleX()
        view = go.View(*v[:3], int(round(W * kk)), int(round(H * kk)), v[3])
        for i in range(18):
            b = T3 - 0.10 + 0.09 * i
            q = t - b
            if 0 < q < 0.50:
                yb = 3.4 + way(b)
                for s_ in (-1, 1):
                    MX.spray(c, view, kk, q, (CARX + 0.1 + 0.78 * s_, yb - 1.6, 0.05), (0.18 * s_, -1, 0.60), n=170, seed=4 + 2 * i + s_, sp=7.0, life=0.50, a=0.75)
        MX.rain(c, view, kk, t, n=360, seed=5, near=0.6, a=0.45)
        if w > -0.16:
            lens(c, w)

    return [Layer((d["pl"], X, v, ((CARX, 5, 1), 15.0)), line=0.02, key=413), over]


_L3 = rnd(77).random((90, 7))
WAVE = at("Помучайся") + 0.05  # волна от колёс накрывает камеру


def lens(c, w):
    """Волна воды накрывает стекло камеры и стекает каплями."""
    k = cl((w + 0.16) / 0.20)
    f = 1 - io_(w, 0.04, 0.34)
    if f > 0.01:  # сама волна: пелена и струи веером от колёс к стеклу
        c.drawPaint(pt(sh=lin(0, 0, 0, 1920, [p6.C_("dcebff", 0.10 * f * k), p6.C_("9cc0ff", 0.42 * f * k), p6.C_("4a72c8", 0.50 * f * k)], [0, 0.5, 1])))
        for i, (a, b, r, v_, e, h, o) in enumerate(_L3):
            g = (-0.5 + (i + a) / 90) * pi * 1.25  # от вертикали
            d0, d1 = 90 + 1700 * max(0.0, k - 0.22 - 0.25 * b), 90 + 1900 * k * (0.75 + 0.45 * v_)
            if d1 - d0 < 20:
                continue
            q = (8 + 34 * r**1.6) * (0.5 + 0.8 * k)
            X_ = lambda D: (560 + D * sin(g), 1120 - D * cos(g) * 1.05)
            c.drawLine(*X_(d0), *X_(d1), pt(sh=lin(*X_(d0), *X_(d1), [p6.C_("9cc0ff", 0.0), p6.C_(("e8f2ff", "c4d9ff", "a4c4fa")[i % 3], (0.40 + 0.30 * e) * f)], [0, 1]), w=q))
            c.drawCircle(*X_(d1 + q * (1.2 + 2 * o)), q * 0.42, pt("eef5ff", 0.6 * f))
    if w > 0:
        for i, (a, b, r, v_, e, h, o) in enumerate(_L3):
            q = 7 + 34 * r**2.4
            y = 60 + 1500 * b + (260 * v_ * max(0.0, w - 0.15 * o) * (1 if r > 0.45 else 0.10))
            x = a * 1080 + 5 * sin(y * 0.02 + 6 * e)
            z = min(1.0, w / 0.10)
            if r > 0.62:
                c.drawPath(rr(x - q * 0.30, y - 150 * v_ * min(1, w * 2), q * 0.60, 150 * v_ * min(1, w * 2), q * 0.30), pt("bcd2ff", 0.22 * z))
            c.drawPath(ell(x, y, q * 0.86, q), pt(sh=lin(x, y - q, x, y + q, [p6.C_("0a1230", 0.62 * z), p6.C_("4464a8", 0.28 * z), p6.C_("eaf2ff", 0.75 * z)], [0, 0.55, 1])))
            c.drawPath(ell(x - q * 0.28, y - q * 0.34, q * 0.18, q * 0.24), pt("ffffff", 0.95 * z))


# ------------------------------------------------------------ 4. он в зеркале
def rel(t):
    n = t - T4
    return 3.3 + 0.75 * n + 0.55 * n * n


def sil(m, p):
    """Человек одним тёмным силуэтом: от него остаётся только кромка света."""
    a = dict(m.mesh(_D.setdefault("tx", r11.atlas()), p, None))
    a["U"] = np.full((len(a["V"]), 2), -1.0)
    a["G"] = np.full(len(a["T"]), SILV)
    return a


def s4(t):
    """Боковое зеркало: в свете чужих фар бежит чёрный силуэт, отстаёт, останавливается."""
    d, who = night.street(), z1.people()
    n = t - T4
    y = 7.0 * n + 1.2 * n * n
    X0, XM = z4.X0, z4.XM
    X = Heap()
    MX.town(X)
    M = MX.drive(X, X0, y, roll=-y / 0.35 * 57.3, brake=0.0, squat=-0.5)
    MX.lamplight(X, y + 8, 1)
    night.flow(X, t, seed=9, n=24, hole=(X0, y, 40), eye=(X0, y), v0=8.0)
    c0 = (M @ np.array([*z4.CE, 1.0]))[:3]
    X.light(c0 + [-1.6, -1.3, 1.0], "ffc27a", 4.0, 0.55)
    k = io_(t, T4, T5)
    s = 0.0009 * np.array([sin(t * 47), 0, sin(t * 61 + 1)])
    E = c0 + vlerp((-0.050, -0.330, 0.045), (-0.016, -0.215, 0.020), k) + s
    a = c0 + vlerp((0.006, 0, -0.034), (0.0, 0.0, -0.026), k)
    v = (E, a, 46.0, mix(2.0, -1.0, k))
    G_ = go.View(E, a, 46.0, W, H, v[3])
    gx, gy, _ = MX.p2(G_, 1.0, c0[None] + z4.EDGE)
    fm = 40.0 - 8.0 * k
    fw = 540 / math.tan(rad_(fm / 2))
    ce = MX.p2(G_, 1.0, c0)
    r_ = rel(t)
    Em = np.array([XM, 0.0, 1.15])
    aim = unit(np.array([z4.VX * (1 - 0.5 * k), -r_ - 0.6, 0.94 - 1.15]))
    ax, ay = math.atan2(float(ce[0]) - 540, fw), math.atan2(960 - float(ce[1]), fw)
    yaw, pit = math.atan2(aim[0], aim[1]) - ax, math.asin(aim[2]) - ay
    vm = (Em, Em + np.array([sin(yaw) * cos(pit), cos(yaw) * cos(pit), sin(pit)]), fm, v[3] + 0.5 * sin(t * 31) * (1 - k))
    B_ = Heap()
    B_.add(d["low"]).add(d["front"]).add(d["high"]).add(d["street"], T_(0, -(y % night.LY), 0))
    MX.drive(B_, XM - 1.10, -0.70, roll=y / 0.35 * 57.3, brake=0.8, squat=-1.0)
    MX.lamplight(B_, -8, 1)
    for i, (x_, o, kk, p_) in enumerate(((XM + 1.1, 11.0, "sedan", 0), (XM - 3.6, 30.0, "van", 3), (XM + 4.9, 38.0, "sedan", 4))):
        yy = -(o + 0.80 * (r_ - 2.0))
        wheels.car(d["tx"], B_, kk, T_(x_, yy, 0), roll=t * 900, paint=d["pcar"][p_], far=o > 20)
        B_.light((x_, yy + 3.4, 0.7), "fff0c8", 8.0, 0.75)
    m = kto("vadim")
    gone = t > STOP
    j = int(((n * 1.65) % 1.0) * 20) % 20
    Mv = T_(XM + z4.VX, -r_, 0.0) @ R_("z", 2.0)
    P_ = Heap()
    if not gone:
        R = dict(w=(0.33 + 0.07 * sin(t * 8.5), 0.10, 1.80), el=(1, -0.3, -0.4), hand="wide", dir_=(0.12 * sin(t * 8.5), 0.10, 1), palm=(0, 1, 0))
        p = r11.shag(m, j / 20, run=True, lean=11, R=R)
    else:
        q = io_(t, STOP, STOP + 0.5)
        a_ = lambda sg: dict(w=(sg * 0.24, 0.06, 0.84), el=(sg * 0.35, -1, 0), hand="relax", dir_=(0, 0.12, -1), palm=(-sg, 0.1, 0))
        p = stand(m, L=a_(-1), R=a_(1), spine=(mix(12, 7, q), 0, 0), head=(0, 12 * q, 0), gap=0.07)
    P_.add(sil(m, p), Mv)
    P_.light((XM + 1.1, -r_ - 2.2, 1.0), "ffe8b8", 4.5, 1.2), P_.light((XM - 1.4, -r_ - 1.2, 1.8), "ffd08a", 3.4, 0.8)
    clip = list(zip(gx.tolist(), gy.tolist()))
    g_ = poly(clip)

    def glass(c):
        kk = c.getTotalMatrix().getScaleX()
        vm_ = go.View(*vm[:3], int(round(W * kk)), int(round(H * kk)), vm[3])
        view = go.View(*v[:3], int(round(W * kk)), int(round(H * kk)), v[3])
        c.save()
        c.clipPath(g_, doAntiAlias=True)
        hx, hy, hd = MX.p2(vm_, kk, np.array([XM + 1.1, -r_ - 6.0, 0.75]))  # свет фар в дожде за спиной
        if hd > 0.3:
            c.drawCircle(float(hx), float(hy), 330, skia.Paint(AntiAlias=True, Shader=skia.GradientShader.MakeRadial((float(hx), float(hy)), 330, [C("ffe6b0", 0.42), C("ffd08a", 0.14), C("ffd08a", 0.0)], [0, 0.35, 1]), BlendMode=skia.BlendMode.kScreen))
        MX.rain(c, vm_, kk, t, v=(0, 9, 0), n=300, seed=4, near=0.6, a=0.45)
        x0, x1, y0, y1 = min(gx), max(gx), min(gy), max(gy)
        c.drawPaint(pt(sh=lin(float(x0), float(y0), float(x1), float(y1), [p6.C_("7fa4ff", 0.14), p6.C_("7fa4ff", 0.02), p6.C_("0a1030", 0.18)], [0, 0.45, 1])))
        for i, (a_, b_, r0, vv, e_, h_) in enumerate(z4._D4[:110]):
            big = i % 6 == 0
            R0 = (0.0026 + 0.0014 * r0) if big else 0.0006 + 0.0017 * r0**2
            P = np.array([(a_ - 0.5) * 2 * z4.GW, -0.001, (0.5 - (b_ + 0.03 * vv * n * big) % 1.0) * 2 * z4.GH])
            X_, Y_, _ = MX.p2(view, kk, c0[None] + np.array([P, P + [0, 0, R0]]))
            q_, px, py = float(Y_[0] - Y_[1]), float(X_[0]), float(Y_[0])
            if abs(px - float(ce[0])) < 170 and abs(py - float(ce[1])) < 330:
                continue
            c.drawPath(ell(px, py, q_ * 0.92, q_), pt(sh=lin(px, py - q_, px, py + q_, [p6.C_("0a1230", 0.66), p6.C_("33508c", 0.24), p6.C_("e6f0ff", 0.66)], [0, 0.55, 1]))), c.drawPath(ell(px - q_ * 0.28, py - q_ * 0.32, q_ * 0.20, q_ * 0.25), pt("ffffff", 0.95))
        c.drawPath(g_, pt("050816", 0.75, 26, blur=9))
        c.restore()
        c.drawPath(g_, pt("0a0e20", 1, 9))
        c.drawPath(g_, pt(sh=lin(float(x0), float(y0), float(x1), float(y1), [p6.C_("cfe0ff", 0.95), p6.C_("5a74b0", 0.7), p6.C_("1a2448", 0.8), p6.C_("ff8a70", 0.8)], [0, 0.35, 0.7, 1]), w=3.2))
        MX.rain(c, view, kk, t, v=(0, 9, 0), n=220, seed=2, near=0.5, a=0.40)
        c.drawRect(skia.Rect.MakeWH(W, H), pt(sh=rad(540, 860, 1260, [p6.C_("050818", 0.0), p6.C_("050818", 0.0), p6.C_("050818", 0.60)], [0, 0.48, 1])))

    return [Layer((d["pl"], X, v, (tuple(c0), 3.2)), S=1024, key=414), Layer((d["pl"], B_, vm, ((XM, -6, 2), 14.0)), clip=clip, S=1024, key=415), In((r11.plV(), P_, vm, ((XM + z4.VX, -r_, 1.0), 1.7)), clip, S=1024, line=0.012, key=416), glass]


# ------------------------------------------------------------ 5. бейдж в луже
BP = np.array([CARX + 0.02, 0.0, 0.0])  # где лежит пропуск


def init5():
    if "pud" in _D:
        return
    tx = Tex(4096, 1500)
    tx.add("bdg", 17, 11, t06.badge(False), 130)
    a = np.linspace(0, 2 * pi, 97)[:-1]  # край лужи, метры
    r = 0.52 + 0.07 * np.sin(2 * a + 0.6) + 0.045 * np.sin(3 * a + 2.0) + 0.025 * np.sin(5 * a + 1)
    _D["rim"] = np.stack([r * np.cos(a) * 0.92, r * np.sin(a) * 1.05 + 0.02, 0 * a + 0.002], -1)
    g = Geo()
    w, h = 17 * 0.50, 11 * 0.50
    g.box((0, 0, 0.09), (w, h, 0.16), t06.CRDB, ch=0.05)
    g.face([(-w / 2 + 0.05, -h / 2 + 0.05, 0.176), (w / 2 - 0.05, -h / 2 + 0.05, 0.176), (w / 2 - 0.05, h / 2 - 0.05, 0.176), (-w / 2 + 0.05, h / 2 - 0.05, 0.176)], t06.CRD, tx.full("bdg"))
    g.box((0, h / 2 + 0.24, 0.16), (1.3, 0.72, 0.18), CHRM, ch=0.04)
    g.lathe([(0.30, 0), (0.30, 0.42), (0, 0.45)], CHRM, T_(0, h / 2 + 0.72, 0.04), 18)
    P = [(0, h / 2 + 0.8, 0.40), (-1.2, h / 2 + 2.4, 0.22), (-3.6, h / 2 + 3.2, 0.12), (-5.8, h / 2 + 1.0, 0.12), (-7.6, 0.2, 0.14), (-9.8, -2.2, 0.12), (-15, -3.6, 0.12)]
    F.limb(g, P, [(0.26, 0.05)] * 7, t06.LAN, 8, 60, (1, 0, 0))
    _D["bdg"] = g.done()
    sk = grad([(0, "0a1034"), (0.5, "1c2c6c"), (1, "3c3c7c")])
    pl = Place(tx.done(), np.full((64, 64, 3), 26, "u1"), (-60.0, 60.0, 64 / 120.0), sk, (180.0, 90.0, 0.02), L=(-0.42, 0.40, 0.81), fog=(14, 20, 54, 60.0, 200.0, 1, 1), GW=np.full((256, 256), 255, "u1"), gw=(-100.0, 100.0, 256 / 200.0, 1.0), wet=0.0, hgt=10.0, dark=0.45)
    pl.tn = np.array([0.78, 0.84, 1.0])
    _D["pud"] = pl


_Q5 = rnd(33).random((34, 5))


def s5(t):
    """Его пропуск лежит в луже на дороге; красные огни твоей машины уходят вдаль и гаснут."""
    init5()
    d = night.street()
    n = t - T5
    k = cl(n / (DUR - T5))
    X = Heap()
    MX.town(X)
    y = 6.5 + 13 * n + 10 * n * n
    MX.drive(X, CARX + 0.35, y, roll=-y / 0.35 * 57.3, brake=1.0)
    X.light((CARX + 0.35, y - 3.6, 0.5), "ff2a34", 7.0, 0.9)
    MX.lamplight(X, 9, 1)
    u = io_(t, T5 - 0.3, DUR + 0.2)
    E = BP + vlerp((0.10, -0.60, 0.50), (0.05, -0.50, 0.46), u)
    a = BP + vlerp((0.02, 0.30, 0.025), (0.01, 0.30, 0.015), u)
    v = (E, a, 46, mix(4.0, 1.5, k))
    red = exp(-0.055 * max(0.0, y - 6))
    BM = T_(*BP) @ T_(0.0, 0.05, 0.004 + 0.0012 * sin(t * 6)) @ R_("z", -9 + 0.5 * sin(t * 5)) @ R_("x", 1.0 * sin(t * 5)) @ S_(0.031)
    N_ = Heap()
    N_.add(_D["bdg"], BM)
    N_.light(BP + [0.25, 1.1, 0.30], "ff3040", 1.6, 1.3 * red)
    N_.light(BP + [-0.5, 0.3, 0.7], "ffd9a0", 1.6, 0.7)

    def water(c):
        kk = c.getTotalMatrix().getScaleX()
        view = go.View(*v[:3], int(round(W * kk)), int(round(H * kk)), v[3])
        px = lambda Q: (lambda x, y_, d_: poly(list(zip(x.tolist(), y_.tolist()))))(*MX.p2(view, kk, Q))
        g_ = px(_D["rim"] + BP)
        c.save()
        c.clipPath(g_, doAntiAlias=True)
        c.drawPaint(pt(sh=lin(0, 700, 0, 1500, [p6.C_("ff5060", 0.34 * red), p6.C_("6a86e0", 0.20), p6.C_("0c1440", 0.40)], [0, 0.4, 1])))
        c.restore()
        c.drawPath(g_, pt("a8bcf4", 0.45, 2.6))
        q4 = np.array([[-0.140, -0.102, 0], [0.150, -0.102, 0], [0.150, 0.095, 0], [-0.140, 0.095, 0]])  # тень под карточкой
        R = R_("z", -9)[:3, :3]
        c.drawPath(px(q4 @ R.T + BP + [0.006, 0.044, 0.002]), pt("040818", 0.75, blur=9))

    def drops(c):
        kk = c.getTotalMatrix().getScaleX()
        view = go.View(*v[:3], int(round(W * kk)), int(round(H * kk)), v[3])
        th = np.linspace(0, 2 * pi, 33)
        c.save()
        x, y_, _ = MX.p2(view, kk, _D["rim"] + BP)
        c.clipPath(poly(list(zip(x.tolist(), y_.tolist()))), doAntiAlias=True)
        for a_, b_, r0, p0, z_ in _Q5:  # круги от капель, мимо карточки
            q = (t * (1.0 + 0.5 * r0) + p0) % 1.0
            P = BP + np.array([(a_ - 0.5) * 1.0, (b_ - 0.5) * 1.05, 0.003])
            if abs(P[0] - BP[0]) < 0.18 and abs(P[1] - 0.05) < 0.14:
                continue
            for rr_, w_ in ((0.012 + 0.085 * q * (0.6 + 0.6 * z_), 3.0), (0.007 + 0.050 * q * (0.6 + 0.6 * z_), 1.8)):
                x, y_, _ = MX.p2(view, kk, P + np.stack([rr_ * np.cos(th), rr_ * np.sin(th), 0 * th], -1))
                c.drawPath(poly(list(zip(x.tolist(), y_.tolist()))), pt("dfe8ff", 0.50 * (1 - q) ** 1.6, w_))
            if q < 0.16:
                x, y_, _ = MX.p2(view, kk, np.array([P, P + [0, 0, 0.045 * sin(pi * q / 0.16)]]))
                c.drawLine(float(x[0]), float(y_[0]), float(x[1]), float(y_[1]), pt("f0f4ff", 0.8, 3.0))
        c.restore()
        MX.rain(c, view, kk, t, n=300, seed=5, near=0.5, a=0.45)
        vin(c, 0.55, 540, 860, 0.42, 1300, "040614")

    return [Layer((d["pl"], X, v, ((CARX, 8, 1), 16.0)), line=0.02, key=418), water, Near((_D["pud"], N_, v, (tuple(BP), 0.35)), line=0.0016, key=419), drops]


SHOTS = [(s1, T0, None), (s2, T2, None), (s3, T3, ("рывок", 0, 40, 0.12)), (s4, T4, ("рывок", 30, 0, 0.12)), (s5, T5, None)]
TITLES = []


def top(c, t):
    pass

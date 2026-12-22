"""Микс «Завтра»: объёмная ночная Москва, а Вадим, ты и шеф рисованные."""
from mixkit import *
import tl, rooms, river

Q = tl.cue("b")
cast, dcar, office = flatmods("cast", "car", "office")
X0 = -9.0  # где стоит машина
TX_ = {}

GANTRY = mat2("5b6cae", "35447c", "121a42", "060a22", "b9caff", "40559c", hiw=0.7, line=0.5)
WHTF = lum("fff6e4", 0.85)
WHTS = mat2("d9c8b8", "a08a94", "3c2f58", "1a1434", "ffffff", "8a7aa8", hiw=0.7, line=0.6)
BULB = lum("fff0c0", 1.0)


def _names(tx):
    TX_["on"] = 1


# ------------------------------------------------------------ 1. зеркало
def backdrop():
    """Улица за машиной, снятая тем же объёмом: её видно в зеркале."""
    if "back" in TX_:
        return TX_["back"]

    def s(t):
        X = Heap()
        d = town(X)
        lamplight(X, -14, 1)
        night.flow(X, 3.0, seed=9, n=24, hole=(X0, 0, 9))
        return d["pl"], X, ((X0 + 0.6, 0.6, 1.55), (X0 + 2.6, -30, 3.6), 74, 0), ((0, -30, 5), 60.0)

    im = paint(0.0, s, 0.75, 3)
    h, w = im.shape[:2]
    im = im[int(h * 0.16) : int(h * 0.16) + int(w / 1.5)]
    im = cv2.resize(im, (1080, 720), interpolation=cv2.INTER_CUBIC)[:, ::-1]
    im = cv2.GaussianBlur(im, (0, 0), 7).astype("f4") * 1.12
    im = np.clip(im, 0, 255).astype("u1")
    a = np.dstack([im[..., ::-1], np.full(im.shape[:2], 255, "u1")])
    TX_["back"] = skia.Image.fromarray(np.ascontiguousarray(a), colorType=skia.kRGBA_8888_ColorType)
    return TX_["back"]


_D = rnd(17).random((90, 5))


def mirror_pic(c, t):
    """Что видно в зеркале, 1080×720."""
    f = t * FPS
    c.drawImage(backdrop(), 0, 0, skia.SamplingOptions(skia.FilterMode.kLinear))
    for i, (x, y, r, col) in enumerate(((150, 210, 40, "ffc25a"), (236, 330, 26, "ffd98a"), (936, 250, 46, "ff4a52"), (850, 340, 28, "ff6a4e"), (1010, 420, 24, "ffcf6a"), (330, 130, 20, "ffe0a0"))):
        c.drawCircle(x - 0.5 * f, y, r, pt(col, 0.42, blur=3))
    q = rnd(5)
    for _ in range(46):
        x, y, v, s = q.uniform(-60, 1160), q.random(), q.uniform(34, 56), q.uniform(0.6, 1.2)
        yy = -120 + (y * 900 + v * f) % 900
        c.drawLine(x - 0.10 * yy, yy, x - 0.10 * (yy + 60 * s), yy + 60 * s, pt("ffe2b0", 0.30 * s, 2.6 * s))
    say = 0.66 * max(0, 1 - abs(f - 6.5) / 9.0) if f < 17 else 0
    bl = max(0, 1 - abs(f - 40) / 2.6) + max(0, 1 - abs(f - 78) / 2.6)
    plea = io_(t, Q["твой"] - 0.1, Q["друг"])
    near = out(t, 0.0, 0.3, 2)
    z = mix(1.02, 1.16, near) + 0.05 * io_(t, 0.5, 3.0)
    x, y = 556 + 5 * sin(f * 0.07), mix(330, 306, near) + 3 * sin(f * 0.13)
    tilt = -4 + 3.0 * plea + 0.8 * sin(f * 0.09)
    with at(c, x, y, z, tilt):
        cast.neck(c)
    with at(c, x, y, z):
        cast.bust(c, 1.5 * sin(f * 0.10))
    with at(c, x, y, z, tilt):
        cast.head(c, o=say, sad=mix(0.5, 1, plea), bi=mix(-11, -15, plea), bo=mix(-2, 3, plea), lid=mix(1.10, 0.98, plea) * (1 - min(1, bl)), look=(-2, 1))
    for i in range(3):  # пар изо рта
        u = (t * 0.9 + i / 3) % 1.0
        c.drawPath(ell(x + 60 + 150 * u, y + 150 - 60 * u, 26 + 70 * u, 18 + 44 * u), pt("e6efff", 0.20 * (1 - u) * min(1, 3 * u), blur=12))
    for i, (a, b, r, v, _) in enumerate(_D):  # капли на стекле
        r = 4 + 9 * r * r
        X_, Y_ = a * 1080, b * 720
        if i % 9 == 0:
            Y_ = (b * 760 + (30 + 60 * v) * t) % 760
            c.drawPath(kit.curve([(X_ + 2, max(0, Y_ - 120)), (X_ + 4 * sin(Y_ * 0.05), max(0, Y_ - 50)), (X_, Y_)]), pt("cfe6ff", 0.30, r))
        c.drawPath(ell(X_ + r * 0.15, Y_ + r * 0.3, r, r * 1.18), pt("070a24", 0.42))
        c.drawPath(ell(X_, Y_, r, r * 1.15), pt(sh=lin(X_, Y_ - r, X_, Y_ + r, [C("4a62b8", 0.45), C("ffe3b0", 0.85)])))
        c.drawPath(ell(X_ - r * 0.32, Y_ - r * 0.42, r * 0.28), pt("ffffff", 0.95))
    c.drawPath(poly([(690, 0), (860, 0), (560, 720), (390, 720)]), pt("d5e6ff", 0.07))
    c.drawRect(skia.Rect.MakeWH(1080, 720), pt(sh=skia.GradientShader.MakeRadial(skia.Point(540, 360), 700, [skia.ColorSetARGB(0, 4, 6, 26), skia.ColorSetARGB(0, 4, 6, 26), skia.ColorSetARGB(170, 4, 6, 26)], [0, 0.62, 1])))


GX, GZ = X0 - 1.045, 0.93  # левое зеркало
GP = [(GX - 0.126, 0.72 - 0.060, GZ + 0.020), (GX + 0.126, 0.72 - 0.060, GZ + 0.020), (GX + 0.126, 0.72 - 0.060, GZ + 0.188), (GX - 0.126, 0.72 - 0.060, GZ + 0.188)]
GCLIP = rr(8, 8, 1064, 704, 120)


def s1(t):
    X = Heap()
    d = town(X)
    drive(X, X0, 0.0, brake=0.0)
    lamplight(X, 6, 1)
    X.light((GX - 1.6, -0.6, 1.9), "ffc27a", 5.0, 0.55)
    night.flow(X, t, seed=9, n=24, hole=(X0, 0, 12), eye=(GX, 0))
    k = io_(t, 0.55, 3.0)
    s = shake(t, [(0.05, 0.004, 5)])
    ce = np.array([GX, 0.66, GZ + 0.104])
    E = ce + vlerp((0.004, -0.235, 0.012), (-0.205, -0.60, 0.125), k) + s
    a = ce + vlerp((0, 0, -0.012), (0.075, 0.6, 0.035), k)

    def over(c, view, z):
        pic(c, view, z, GP, 1080, 720, lambda q: mirror_pic(q, t), GCLIP)
        rain(c, view, z, t, n=300, seed=1, near=0.8)

    return d["pl"], X, (E, a, mix(42, 50, k), mix(0, -2.0, k)), ((X0 + 2, 8, 2), 26.0), None, over


# ------------------------------------------------------------ 3. газ
T3 = Q["так"]
TG = Q["жмёшь"] - 0.10


def run3(t):
    u = max(0.0, t - TG)
    return 0.9 * u + 6.4 * u * u


def s3(t):
    X = Heap()
    d = town(X)
    y = run3(t)
    spin = 360 * 2.4 * max(0, t - T3 - 0.12) ** 2 * 2.2
    M = drive(X, X0, y, roll=min(spin, 4000), squat=-1.6 * out(t, TG, TG + 0.25) + 0.25 * sin(t * 60) * (t > T3 + 0.2), brake=0.55)
    lamplight(X, 2, 1)
    night.flow(X, t, seed=9, n=24, hole=(X0, 6, 22), eye=(X0, 0))
    E = key(t, [(T3, (X0 - 2.05, -2.85, 0.44)), (TG, (X0 - 2.30, -3.10, 0.40)), (TG + 0.55, (X0 - 3.4, -9.2, 1.75)), (8.1, (X0 - 3.2, -9.0, 1.80))])
    a = key(t, [(T3, (X0 - 0.82, -1.10, 0.50)), (TG, (X0 - 0.80, -1.10, 0.52)), (TG + 0.55, (X0 + 0.8, 7.0, 1.55)), (8.1, (X0 + 1.4, 12.0, 1.65))])
    k = io_(t, TG, TG + 0.5)
    s = shake(t, [(T3 + 0.2, 0.012, 8), (TG, 0.03, 7)])
    for sx in (-1, 1):
        puffs(X, t, lambda b, sx=sx: (X0 + sx * 0.60, run3(b) - 2.35, 0.30), (0, -1, 0), T3 + 0.1, 8.0, n=20, seed=5 + sx, r=0.30, life=0.8)

    def over(c, view, z):
        g = cl((t - T3 - 0.16) / 0.12)
        if g > 0:
            for sx, sd in ((-1, 2), (1, 3)):
                spray(c, view, z, t, (X0 + sx * 0.82, y - 1.62, 0.03), (0.12 * sx, -1, 0), n=int(230 * g), seed=sd, sp=5.2, life=0.42, a=0.75 * (1 - 0.7 * k))
        if k > 0.02:
            man(c, view, z, (X0 - 2.3, -3.9, 0.0), 1.80, lambda q: dcar.stand(q, "fair", pose="call", f=t * FPS), wet=0.30)
        rain(c, view, z, t, n=420, seed=1)

    return d["pl"], X, (E + s, a + s * 0.5, mix(44, 52, k), 0), ((X0 + 2, 6, 2), 24.0), None, over


# ------------------------------------------------------------ 4. Москва, 2012
T4 = Q["москва"]
YS = 84.0  # где висит надпись


def gantry():
    if "gan" in TX_:
        return TX_["gan"]
    g = Geo()
    for sx in (-1, 1):
        for a, b in ((-0.6, -0.6), (0.6, -0.6), (0.6, 0.6), (-0.6, 0.6)):
            g.tube([(sx * 15.6 + a, YS + b, 0), (sx * 15.6 + a, YS + b, 26)], 0.11, GANTRY, 6)
        for i in range(13):
            z = 1 + i * 2
            g.tube([(sx * 15.6 - 0.6, YS - 0.6, z), (sx * 15.6 + 0.6, YS - 0.6, z + 2)], 0.06, GANTRY, 4)
            g.tube([(sx * 15.6 + 0.6, YS - 0.6, z), (sx * 15.6 - 0.6, YS - 0.6, z + 2)], 0.06, GANTRY, 4)
    for z in (14.6, 25.4):
        for b in (-0.5, 0.5):
            g.tube([(-16.4, YS + b, z), (16.4, YS + b, z)], 0.13, GANTRY, 6)
        for i in range(17):
            g.tube([(-16 + i * 2, YS - 0.5, z), (-15 + i * 2, YS + 0.5, z)], 0.06, GANTRY, 4)
    TX_["gan"] = g.done()
    L, w = [], 0.0
    for ch in "МОСКВА":
        s = sign3(night.street()["tx"], ch, 8.6, 1.5)
        L.append((s, w + s["w"] / 2))
        w += s["w"] + 0.55
    w -= 0.55
    k = min(1.0, 29.6 / w)
    TX_["let"] = [(s, (x - w / 2) * k, k) for s, x in L]
    L, w = [], 0.0
    for ch in "2012":
        s = sign3(night.street()["tx"], ch, 5.4, 1.2)
        L.append((s, w + s["w"] / 2))
        w += s["w"] + 0.5
    w -= 0.5
    TX_["num"] = [(s, x - w / 2) for s, x in L]
    return TX_["gan"]


def s4(t):
    X = Heap()
    d = town(X)
    u = t - T4
    y = 14 + 13.5 * u + 5.0 * max(0.0, t - Q["двенадцатый"]) ** 2
    drive(X, 0.0, y, roll=15 * u / 0.365 * 57.3, brake=0.75)
    g = gantry()
    X.add(g)
    WM = {towers.NUMF: WHTF, towers.NUMS: WHTS}
    for i, (s, x, k) in enumerate(TX_["let"]):
        on = t > T4 + 0.05 + i * 0.05
        X.add(s, T_(x, YS - 0.9, 15.6) @ S_(k), WM if on else {towers.NUMF: towers.SPAN, towers.NUMS: towers.SPAN})
    for i, (s, x) in enumerate(TX_["num"]):
        k = pop(t, (Q["две"] if i < 2 else Q["двенадцатый"]) + 0.06 * (i % 2), 0.34)
        if k > 0:
            X.add(s, T_(x, YS - 0.8, 8.6 + 5.4 * (1 - k)))
    lamplight(X, y + 8, 1)
    if t > T4 + 0.1:
        X.light((0, YS - 6, 14), "ffe2b0", 60.0, 0.55)
    night.flow(X, t, seed=21, n=36, v0=9.0, hole=(0, y, 400), eye=(0, y), y0=0, ahead=250)
    r = io_(t, Q["двенадцатый"] + 0.35, Q["тебе"] + 0.35)
    g = io_(t, T4 + 0.3, Q["двенадцатый"] + 0.4)
    ey = 14 + 13.5 * u - 7.2 - 1.6 * g
    E = np.array([mix(1.5, 0.0, io_(t, T4, 9.2)), ey, mix(1.15, 1.75, g) + 3.2 * r])
    a = np.array([0.0, ey + 24, mix(3.2, 3.6, g) + 9.0 * r])

    def over(c, view, z):
        for sx, sd in ((-1, 2), (1, 3)):
            spray(c, view, z, t, (sx * 0.84, y - 1.70, 0.03), (0.35 * sx, -1, 0), n=130, seed=sd, sp=4.4, life=0.36, a=0.60)
        rain(c, view, z, t, v=(0, 15, 0), n=520, seed=1)

    return d["pl"], X, (E, a, mix(52, 58, r), 1.2 * sin(u * 2.0)), ((0, y + 22, 4), 40.0), None, over


# ------------------------------------------------------------ 5. башня
T5 = Q["тебе"]
T6 = Q["из"] + 0.07
B = towers


def s5(t):
    X = Heap()
    d = town(X)
    off = 1 - io_(t, Q["банке"] - 0.05, Q["ты2"] + 0.12)  # «29» ушло вниз и погасло
    B.tower(X, d["tx"], pop(t, Q["двадцать"] - 0.06, 0.32) * off, pop(t, Q["девять"] - 0.06, 0.32) * off, pop(t, Q["полмиллиона"] - 0.05, 0.36), pop(t, Q["год"] - 0.05, 0.3))
    night.flow(X, t, seed=9, n=24, eye=(0, -400))
    E = key(t, [(T5, (B.BX - 13, B.BY - 27, 26.0)), (Q["девять"] + 0.1, (B.BX - 5, B.BY - 35, 51.0)), (Q["в"] - 0.02, (B.BX + 2, B.BY - 36, 72.0)), (Q["ты2"], (B.BX + 5, B.BY - 38, 92.0)), (Q["полмиллиона"], (B.BX + 5, B.BY - 43, 102.0)), (Q["год"] + 0.22, (B.BX - 1, B.BY - 43, 108.0)), (T6, (B.BX - 0.5, B.BY - 1.4, 131.2))])
    a = key(t, [(T5, (B.BX + 1, B.BY, 58.0)), (Q["девять"] + 0.1, (B.BX, B.BY, 69.0)), (Q["в"] - 0.02, (B.BX, B.BY, 92.0)), (Q["ты2"], (B.BX, B.BY, 109.0)), (Q["полмиллиона"], (B.BX, B.BY, 113.0)), (Q["год"] + 0.22, (B.BX, B.BY, 115.0)), (T6, (B.BX - 0.5, B.BY + 14, 131.6))])
    ro = key1(t, [(T5, -7), (Q["девять"], -3), (Q["полмиллиона"], 3), (15.4, 0)])

    def over(c, view, z):
        rain(c, view, z, t, v=(0, 0, 16), n=420, seed=1, near=1.2)

    return d["pl"], X, (E, a, 60, ro), ((B.BX, B.BY, 80), 120.0), None, over


# ------------------------------------------------------------ 2. сумка за спиной
T2 = Q["его"] - 0.02
BM = T_(X0 + 0.05, -0.42, 0.505) @ R_("z", -4)


def s2(t):
    X = Heap()
    d = town(X)
    tx = d["tx"]
    X.add(rooms.cabin(), T_(X0, 0, 0))
    k = io_(t, T2 + 0.12, Q["триста"] + 0.02)
    rooms.money(X, tx, k, BM)
    if "sum" not in TX_:
        TX_["sum"] = sign3(tx, "300 000 $", 0.118, 0.034, None, -0.01)
        g = Geo()
        quad(g, (0, 0, 0), (1, 0, 0), (0, 0, 1), 0.155, 0.090, rooms.PAPERT, tx.full("tag"))
        TX_["tag"] = g.done()
    q = pop(t, Q["триста"], 0.34)
    b = io_(t, Q["лежат"] - 0.20, Q["спиной"] - 0.05)
    if q > 0:
        s = TX_["sum"]
        X.add(s, T_(X0 + 0.05, -0.36, 0.80 + 0.012 * sin(t * 2.2) - 0.16 * (1 - q)) @ R_("x", mix(-38, -24, b)) @ S_(0.60 / s["w"] * max(q, 0.02)))
    X.add(TX_["tag"], BM @ T_(-0.085, -0.185, 0.075) @ R_("x", -20) @ R_("y", 5 + 5 * sin(t * 3)))
    p = out(t, T2, T2 + 0.7)
    O = np.array([X0, 0, 0])
    E = O + vlerp(vlerp((0.16, -1.02, 1.14), (0.10, -1.10, 1.24), p), (0.17, -1.42, 1.33), b)
    a = O + vlerp((0.045, -0.36, 0.585), (-0.03, 0.62, 0.725), b)
    X.light((X0 + 0.1, -0.75, 1.42), "ffe0b0", 2.3, 1.0)
    X.light((X0 - 0.1, 0.5, 1.30), "ffc890", 1.5, 0.45)
    for i in range(3):  # фары проезжающих машин скользят по салону
        u = (t - T2 - 0.2 - i * 1.15) / 0.9
        if 0 < u < 1:
            X.light((X0 + 2.0, mix(-3.4, 2.6, u), 1.35), "fff0d0" if i % 2 else "ffb870", 4.4, 1.3 * sin(pi * u))
    f = t * FPS

    def over(c, view, z):
        # капли на лобовом стекле
        for i, (a_, b_, r, v, _) in enumerate(_D):
            u_ = (b_ + (0.10 * v * t if i % 4 == 0 else 0)) % 1.0
            x, y, dd = p2(view, z, (X0 + mix(-0.70, 0.70, a_) * mix(1, 0.8, u_), 0.44 + 0.68 * (1 - u_), 0.98 + 0.38 * u_))
            if dd > 0.3:
                R_d = (0.0022 + 0.0040 * r * r) * view.F / z / dd
                c.drawPath(ell(float(x), float(y), R_d, R_d * 1.15), pt("cfe0ff", 0.38))
                c.drawPath(ell(float(x - R_d * 0.3), float(y - R_d * 0.35), R_d * 0.35), pt("ffffff", 0.85))
        # ты со спины: видно то, что выше спинки
        x, y, dd = p2(view, z, rooms.seat_edge() + O)
        if (dd > 0.1).all():
            c.save()
            P = skia.Path()
            P.moveTo(float(x[0]) - 400, -400)
            P.lineTo(float(x[0]) - 400, float(y[0]))
            for x_, y_ in zip(x, y):
                P.lineTo(float(x_), float(y_))
            P.lineTo(float(x[-1]) + 400, float(y[-1]))
            P.lineTo(float(x[-1]) + 400, -400)
            P.close()
            c.clipPath(P, skia.ClipOp.kIntersect, True)
            x, y, dd = p2(view, z, O + np.array([-0.43, 0.18, 1.02]))
            with at(c, float(x), float(y), 0.00086 * view.F / z / float(dd), 1.2 * sin(f * 0.08)):
                c.translate(-292, -668)
                dcar.driver(c, f)
            c.restore()

    return d["pl"], X, (E, a, mix(50, 66, b), 0), ((X0, -0.2, 0.7), 1.9), None, over


# ------------------------------------------------------------ 6. твой кабинет
T6 = Q["из"] + 0.07
O6 = np.array([B.BX, B.BY + B.BD, B.ZYOU])
OFFH = {night.GST: night.NSO[0], night.GSO: night.NSO[0], night.STRIP: river.OFFW}


def s6(t):
    X = Heap()
    d = night.street()
    X.add(d["low"]).add(d["street"])
    on = t > Q["видно"]
    X.add(d["high"], None, None if on else OFFH)
    X.add(rooms.mine(), T_(*O6))
    night.flow(X, t, seed=9, n=42, y0=190, ahead=430, eye=(64, -900))
    p = out(t, T6 - 0.2, T6 + 1.0, 3)
    w = io_(t, T6 + 0.4, 17.7)
    E = O6 + vlerp((0.0, -11.4, 1.8), (-0.10, -3.0, 2.25), p) + np.array([0.10 * w, 0.45 * w, 0.12 * w])
    a = E + np.array([-7.0, 60.0, mix(-4.0, -15.0, p)])
    for i in range(2):
        X.light(O6 + np.array([-3 + 5 * i, -3.0, 5.8]), "cfe4ff", 9.0, 0.42)
    if on:
        X.light((0, night.HY - 60, 60), "ffb040", 220.0, 0.9 * exp(-(t - Q["видно"]) * 1.4) + 0.25)

    def over(c, view, z):
        man(c, view, z, O6 + np.array([0.78, -0.50, 0.0]), 1.84, lambda q: dcar.stand(q, "dark", f=t * FPS, rim="ffc27a", rim2="8fb4ff"), wet=0.22)

    return d["pl"], X, (E, a, 62, 0), (tuple(O6 + np.array([0, 60, -40])), 150.0), None, over


# ------------------------------------------------------------ 7. кабинет шефа
T7 = Q["из2"] - 0.02
O7 = np.array([0.0, -95.0, 58.0])


def s7(t):
    X = Heap()
    K = river.place()
    on = t > Q["вторую"] + 0.10
    X.add(K["low"]).add(river.kreml(on)).add(river.bridge(on)).add(river.boat(), T_(-46 + 5.0 * (t - T7), 74, 0))
    X.add(rooms.boss(), T_(*O7))
    k = io_(t, Q["шефа"] - 0.25, Q["вторую"] + 0.35)
    for s in (-1, 1):
        X.add(rooms.curtain(k, s), T_(*O7))
    u = io_(t, T7 - 0.4, 20.2)
    E = O7 + vlerp((-0.95, -7.6, 1.95), (-0.35, -5.9, 2.05), u)
    a = E + np.array([2.0, 60.0, -8.5])
    X.light(O7 + np.array([-2.2, -3.6, 4.4]), "ffcf90", 11.0, 0.75)
    X.light(O7 + np.array([2.6, -3.4, 4.4]), "ffb070", 10.0, 0.55)

    def over(c, view, z):
        man(c, view, z, O7 + np.array([0.98, -1.75, 0.02]), 1.50, lambda q: (q.scale(-1, 1), office.throne(q, t * FPS)))

    return K["pl"], X, (E, a, 50, 0), ((0, 110, 20), 210.0), None, over


SHOTS = [(s1, 0.0, ""), (s2, T2, ("рывок", 70, -14, 0.14)), (s3, T3, ("рывок", -60, -10, 0.14)), (s4, T4, ("рывок", 20, 10, 0.12)), (s5, T5, ("рывок", 24, 60, 0.18)), (s6, T6, ""), (s7, T7, ("рывок", 80, 0, 0.18))]

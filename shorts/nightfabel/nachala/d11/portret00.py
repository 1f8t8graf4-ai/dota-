"""Удар на слове «мёртв» (30.12): чёрно-белый портрет Вадима с траурной лентой, стопка под куском хлеба, свеча, две гвоздики.
Стоит между двумя живыми кадрами в s00; снимок — тот же Вадим (foto_vad.py → foto_vadim.jpg)."""
from obsch14 import *
import os, kit
from forma import grid, rbox
from osnova import skydome

_O = {}
m2 = mat2
RIS_ = m2("d0ccd0", "a8a4b0", "54586c", "1c2030", "ffffff", "b0b0c4", tex=1, hard=0, hiw=0.06, line=0.0)
LAK = m2("0a080e", "06050a", "06040a", "020104", "e8c8b8", "161220", hard=0, hiw=0.9, line=0.35, ref=0.05)
ZOLR = m2("ffd880", "c08c3c", "5c3818", "241408", "fff8d8", "946428", hard=0, hiw=1.0, line=0.35, ref=0.3)
ATL = m2("1a1620", "0e0a14", "040308", "010102", "a89cb4", "16121c", hard=0, hiw=0.55, line=0.5)
PASP = m2("fbf6ec", "d8d0cc", "7c7484", "34304a", "ffffff", "b0a8b0", hard=0, hiw=0.05, line=0.25)
SKAT = m2("4c1c30", "34142a", "180a1a", "0a040c", "d88888", "28101f", hard=0, hiw=0.18, line=0.0)
VOSKS = m2("fff4d8", "f0cc98", "a87850", "583424", "ffffff", "d8a878", hard=0, hiw=0.35, line=0.35)
KORKA = m2("643420", "401e18", "200e0e", "100606", "d09870", "301612", hard=0, hiw=0.35, line=0.45)
MYAK = m2("c8b8b0", "a08c80", "6c4c40", "2c1c1c", "fff4e0", "a88c7c", tex=1, hard=0, hiw=0.08, line=0.3)
GVOZ = m2("ff4858", "d02840", "7c1430", "280414", "ffa0a0", "8c1430", hard=0, hiw=0.25, line=0.55)
STEB = m2("5c9c5c", "347048", "143828", "081a16", "c8f0b0", "24543c", hard=0, hiw=0.35, line=0.4)
LAT_ = m2("e09c50", "a0602c", "54301c", "20100c", "fff4c8", "8c5c28", hard=0, hiw=1.0, line=0.4, ref=0.3)
FL, FH, RM = 0.180, 0.240, 0.026  # снимок и ширина рамки, м
NAK = 9.0  # рамка чуть откинута
MR = T_(0.0, 0.0, 0.004) @ R_("x", -NAK)
ST, SV_ = np.array([-0.092, -0.105, 0.0]), np.array([0.128, -0.062, 0.0])
ZS = 0.062  # высота стопки


def foto_(c):
    im = skia.Image.open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "foto_vadim.jpg"))
    c.drawImageRect(im, skia.Rect.MakeWH(18, 24), skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear), skia.Paint(AntiAlias=True))
    c.drawRect(skia.Rect.MakeWH(18, 24), skia.Paint(Color=skia.ColorSetARGB(255, 138, 134, 142), BlendMode=skia.BlendMode.kMultiply))  # при свече бумага не белая


def hleb_(c):
    """Мякиш ржаного: поры и крошка."""
    c.drawRect(skia.Rect.MakeWH(8, 8), pt("a87048"))
    q = np.random.default_rng(4)
    for i in range(520):
        x, y, r = q.uniform(0, 8), q.uniform(0, 8), q.uniform(0.03, 0.17)
        c.drawPath(ell(x, y, r * q.uniform(0.8, 1.6), r), pt(("7c4a30", "c89060", "8c5638", "5c3424")[i % 4], 0.65))


def init():
    if _O:
        return
    tx = Tex(2048, 2048)
    tx.add("фото", 18, 24, foto_, 58), tx.add("хлеб", 8, 8, hleb_, 60)
    sk, sp = skydome([(0, "2c1428"), (1, "3c1c34")], None, None, horizon="3c1c34")
    pl = Place(tx.done(), np.full((8, 8, 3), (30, 14, 34), "u1"), (-1, 1, 1.0), sk, sp, L=(-0.42, -0.62, 0.62), fog=(40, 20, 44, 3.0, 9.0, 1, 1), dark=0.62)
    pl.tn = np.array([0.98, 0.94, 0.98, 1.0, 0.5])
    _O["pl"] = pl
    F = tx.full
    g = Geo()  # стол под тёмной скатертью: складки мягкие
    sk_ = lambda u, v: (-0.8 + 1.6 * u, -0.62 + 1.25 * v, 0.0012 + 0.0009 * np.sin(23 * u + 6 * v) * np.sin(11 * v + 3 * u))
    grid(g, sk_, 70, 56, SKAT), grid(g, sk_, 70, 56, SKAT, flip=True)
    _O["стол"] = g.done()
    g = Geo()  # рамка: чёрный лак, золотой кант внутри, паспарту, снимок
    a, b = FL / 2, FH
    for x0, z0, x1, z1 in ((-a - RM, RM / 2, a + RM, RM / 2), (-a - RM, b + 1.5 * RM, a + RM, b + 1.5 * RM)):
        rbox(g, ((x0 + x1) / 2, 0, z0), (x1 - x0, 0.020, RM), 0.0055, LAK, MR, n=4)
    for x in (-a - RM / 2, a + RM / 2):
        rbox(g, (x, 0, RM + b / 2), (RM, 0.020, b + 0.004), 0.0055, LAK, MR, n=4)
    for x0, z0, x1, z1 in ((-a, RM, a, RM), (-a, RM + b, a, RM + b), (-a, RM, -a, RM + b), (a, RM, a, RM + b)):
        g.tube([tuple((MR @ np.array([x, -0.0088, z, 1]))[:3]) for x, z in ((x0, z0), (x1, z1))], 0.0024, ZOLR, 12)
    g.face([tuple((MR @ np.array([x, -0.0052, z, 1]))[:3]) for x, z in ((-a, RM), (a, RM), (a, RM + b), (-a, RM + b))], RIS_, F("фото"))
    rbox(g, (0, 0.0105, RM + b / 2), (2 * a + RM, 0.004, b + RM), 0.001, LAK, MR, n=1)
    _O["рамка"] = g.done()
    g = Geo()  # атласная лента через правый нижний угол, края загнуты за рамку, сверху маленький узел с хвостами
    A, B = np.array([a + RM - 0.0005, 0.150]), np.array([0.004, 0.0015])
    d = un(np.append(B - A, 0))[:2]
    n = np.array([-d[1], d[0]])
    W2 = 0.0155

    def lent(u, v):
        s = u
        P = A[None, None] + (B - A)[None, None] * s[..., None] + n[None, None] * ((v - 0.5) * 2 * W2 * (1 + 0.07 * np.sin(9 * s) + 0.03 * np.sin(23 * s + 1)))[..., None]
        x, z = P[..., 0], P[..., 1]
        y = -0.0112 - 0.0050 * np.sin(pi * s) ** 0.5 - 0.0014 * np.sin(pi * v) - 0.0016 * np.sin(3 * pi * v + 5 * s) * np.sin(pi * s) - 0.0010 * np.sin(17 * s + 4 * v)
        zag = np.clip((0.06 - np.minimum(s, 1 - s)) / 0.06, 0, 1) ** 2
        y = y + 0.022 * zag
        Q = np.stack([x, y, z, np.ones_like(x)], -1) @ MR.T
        return Q[..., 0], Q[..., 1], Q[..., 2]

    grid(g, lent, 60, 18, ATL), grid(g, lent, 60, 18, ATL, flip=True)
    _O["лента"] = g.done()
    g = Geo()  # свеча в латунном подсвечнике
    M = T_(*SV_)
    g.lathe([(0, 0.0), (0.034, 0.0), (0.036, 0.004), (0.031, 0.008), (0.012, 0.012), (0.010, 0.022), (0.015, 0.027), (0.0165, 0.040), (0.0150, 0.042), (0.0120, 0.040)], LAT_, M, 48, 55)
    zz = np.linspace(0.036, 0.168, 14)
    g.lathe([(0.0112 + 0.0004 * sin(40 * z), z) for z in zz] + [(0.0108, 0.1705), (0.0085, 0.1690), (0, 0.1660)], VOSKS, M, 40, 60)
    for q_, h, l in ((-1.2, 0.165, 0.040), (-2.1, 0.166, 0.062), (-0.4, 0.166, 0.026)):  # потёки
        x, y = 0.0112 * cos(q_), 0.0112 * sin(q_)
        g.tube([tuple((M @ np.array([x, y, h - l * k, 1]))[:3]) for k in (0, 0.35, 0.7, 1.0)], 0.0021, VOSKS, 10), g.lathe([(cos(w) * 0.0029, sin(w) * 0.0036) for w in np.linspace(-pi / 2, pi / 2, 9)], VOSKS, M @ T_(x, y, h - l), 14, 80)
    g.tube([tuple((M @ np.array([p, 0, z, 1]))[:3]) for p, z in ((0, 0.166), (0.0004, 0.172), (0.0016, 0.177))], 0.0009, LAK, 8)
    _O["свеча"] = g.done()
    g = Geo()
    g.lathe([(0, 0), (0.0048, 0.005), (0.0062, 0.012), (0.0056, 0.020), (0.0034, 0.031), (0.0012, 0.041), (0, 0.045)], lum("ffc860", 1.0), None, 24, 80)
    _O["огонь"] = g.done()
    g = Geo()  # ломоть ржаного на стопке: корка по краю, верх чуть выпуклый
    M = T_(ST[0], ST[1], ZS + 0.0095) @ R_("z", 16) @ R_("x", 2)
    rbox(g, (0, 0, 0), (0.078, 0.066, 0.0150), 0.0065, KORKA, M, n=4)
    for s_, z in ((1, 0.00765), ):
        g.face([tuple((M @ np.array([x, y, z, 1]))[:3]) for x, y in ((-0.0335, -0.0275), (0.0335, -0.0275), (0.0335, 0.0275), (-0.0335, 0.0275))], MYAK, F("хлеб"))
    x0, y0, w_, h_ = 0, 0, 1, 1
    g.face([tuple((M @ np.array([x, -0.0332, z, 1]))[:3]) for x, z in ((-0.0330, -0.0052), (0.0330, -0.0052), (0.0330, 0.0052), (-0.0330, 0.0052))], MYAK, F("хлеб"))
    _O["хлеб"] = g.done()
    g = Geo()  # две гвоздики
    for i, (x, y, ug, l) in enumerate(((-0.012, -0.200, 160, 0.23), (0.026, -0.168, 172, 0.22))):
        M = T_(x, y, 0.0165 + 0.004 * i) @ R_("z", ug)
        L = [(0.0, 0, 0), (-0.05, 0.002, -0.002), (-0.12, -0.003, -0.008), (-l, 0.002, -0.012)]
        g.tube([tuple((M @ np.array([*p, 1]))[:3]) for p in L], 0.0021, STEB, 12)
        for k_ in (0.07, 0.13, 0.18):
            g.lathe([(0.0021, -0.003), (0.0034, 0), (0.0021, 0.003)], STEB, M @ T_(-k_, 0, -0.005 - 0.03 * k_) @ R_("y", 90), 14)
            for s in (-1, 1):
                g.tube([tuple((M @ np.array([-k_ + q0 * 0.042, s * q0 * 0.020, -0.005 + 0.010 * q0 * (1 - q0), 1]))[:3]) for q0 in (0, 0.35, 0.7, 1.0)], 0.0013, STEB, 8)
        Mb = M @ R_("y", 90)
        g.lathe([(0.0022, -0.004), (0.0058, 0.002), (0.0064, 0.012), (0.0056, 0.019)], STEB, Mb, 24)
        for r in range(5):  # ярусы бахромчатых лепестков
            f0, R0, zb, nap_ = 0.7 * r + i, 0.0275 - 0.0048 * r, 0.018 + 0.0032 * r, 0.10 + 0.21 * r

            def lep(u, v, f0=f0, R0=R0, zb=zb, nap_=nap_):
                a_ = 2 * pi * u
                bah = 0.0013 * np.sign(np.sin(34 * a_ + f0)) * np.abs(np.sin(34 * a_ + f0)) ** 0.7
                rr = 0.0036 + (R0 + 0.0026 * np.sin(5 * a_ + f0) + bah) * v
                z = zb + nap_ * 0.030 * v ** 1.2 + 0.0034 * np.sin(11 * a_ + 2 * f0) * v ** 1.5
                Q = np.stack([rr * np.cos(a_), rr * np.sin(a_), z, np.ones_like(z)], -1) @ Mb.T
                return Q[..., 0], Q[..., 1], Q[..., 2]

            grid(g, lep, 220, 7, GVOZ, cu=True), grid(g, lep, 220, 7, GVOZ, cu=True, flip=True)
    _O["гвоздики"] = g.done()


def stopka(v):
    """Гранёная стопка водки: стекло рисунком поверх готовой сцены, хлеб уже лежит сверху."""
    w = cam(v)

    def P2(p):
        d = w.R @ (np.asarray(p, "f8") - w.E)
        return w.W / 2 + w.F * d[0] / d[2], w.H / 2 - w.F * d[1] / d[2]

    def kr(r, z, n=72):
        return [P2((ST[0] + r * cos(a), ST[1] + r * sin(a), z)) for a in np.linspace(0, 2 * pi, n, endpoint=False)]

    def ob(*K):
        from scipy.spatial import ConvexHull
        Q = np.concatenate([np.array(k) for k in K])
        return kit.poly([tuple(q) for q in Q[ConvexHull(Q).vertices]])

    def f(c, *_):
        R = lambda z: 0.0165 + (0.0230 - 0.0165) * z / ZS
        W_ = np.hypot(*(np.array(P2((ST[0] + 0.0165, ST[1], 0))) - np.array(P2((ST[0] - 0.0165, ST[1], 0)))))
        telo, dno, vod = ob(kr(R(0), 0.0008), kr(R(ZS), ZS)), ob(kr(R(0), 0.0008), kr(R(0.011), 0.011)), ob(kr(R(0.012) - 0.0022, 0.012), kr(R(0.046) - 0.0022, 0.046))
        x0, y0 = P2((ST[0] + 0.020, ST[1] + 0.004, 0))
        c.drawPath(ell(x0, y0 + 0.02 * W_, 0.85 * W_, 0.24 * W_), pt("0c0410", 0.65, blur=0.12 * W_)), c.drawPath(ell(x0 + 0.25 * W_, y0 + 0.05 * W_, 0.30 * W_, 0.07 * W_), pt("ffd8a8", 0.55, blur=0.05 * W_, mode="Plus"))
        c.drawPath(telo, pt("c8d4f0", 0.16)), c.drawPath(vod, pt("e8f0ff", 0.17))
        A = np.array(kr(R(0.004), 0.004, 10)), np.array(kr(R(ZS - 0.010), ZS - 0.010, 10))
        c.save(), c.clipPath(telo, skia.ClipOp.kIntersect, True)
        for i in range(10):  # грани
            (xa, ya), (xb, yb) = A[0][i], A[1][i]
            per = i >= 5
            c.drawLine(float(xa), float(ya), float(xb), float(yb), pt("ffffff" if i % 2 else "a8b8e0", 0.55 if per else 0.18, 0.030 * W_))
        for i, (k, al) in enumerate(((5, 0.34), (7, 0.16), (8, 0.42))):
            j = (k + 1) % 10
            c.drawPath(kit.poly([tuple(A[0][k]), tuple(A[0][j]), tuple(A[1][j]), tuple(A[1][k])]), pt(("ffd8b0", "c0c8ff", "ffb070")[i], al, blur=0.02 * W_))
        c.restore()
        c.drawPath(dno, pt("ffffff", 0.22)), c.drawPath(dno, pt("ffffff", 0.75, 0.022 * W_))
        z = kit.poly(kr(R(0.046) - 0.0022, 0.046))
        c.drawPath(z, pt("ffffff", 0.35)), c.drawPath(z, pt("ffffff", 0.9, 0.018 * W_))
        c.drawPath(telo, pt("f4f8ff", 0.80, 0.026 * W_)), c.drawPath(telo, pt("30284c", 0.35, 0.010 * W_))
        a, b = P2((ST[0] - R(0.02) * 0.62, ST[1] - 0.012, 0.018)), P2((ST[0] - R(0.05) * 0.66, ST[1] - 0.014, 0.050))
        c.drawLine(*map(float, a), *map(float, b), pt("ffffff", 0.95, 0.055 * W_))

    return f


def kadr(t, T0):
    """t — время ролика, T0 — когда ударило слово."""
    init()
    n = t - T0
    ud = math.exp(-n / 0.055)
    k = 1 - math.exp(-n / 0.5)
    E = np.array([0.004 + 0.006 * k, -0.86 - 0.09 * ud * 0.0 + 0.028 * k, 0.222])
    v = (E, np.array([0.004, 0.0, 0.0945]), 21.4 - 1.0 * k - 2.4 * ud, 0.9 * ud)
    X = Kucha()
    X.add(_O["стол"]), X.add(_O["рамка"]), X.add(_O["лента"]), X.add(_O["свеча"]), X.add(_O["гвоздики"]), X.add(_O["хлеб"])
    kol = 1 + 0.30 * math.exp(-n / 0.25) * sin(31 * n)
    X.light((SV_[0] - 0.015, SV_[1] - 0.075, 0.225), "ffb868", 0.75, 0.95 + 0.10 * sin(11 * t)), X.light((-0.42, -0.50, 0.50), "b8a8ff", 0.95, 0.55), X.light((0.34, 0.10, 0.36), "ff5080", 0.55, 0.35)

    def fon(c, *_):
        c.drawRect(skia.Rect.MakeWH(1080, 1920), skia.Paint(Shader=skia.GradientShader.MakeRadial(skia.Point(760, 620), 1250, [C("5c2844"), C("2c1230"), C("0c0614")], [0, 0.5, 1])))
        q = np.random.default_rng(12)
        for i in range(26):  # огоньки зала далеко за портретом
            x, y, r = q.uniform(-20, 1100), q.uniform(40, 1080), q.uniform(22, 74)
            col = ("ffb060", "ff4c8c", "8c5cff", "ffd890")[i % 4]
            a = q.uniform(0.10, 0.34) * (0.8 + 0.2 * sin(3 * t + i))
            c.drawCircle(x, y, r, pt(col, a, blur=5)), c.drawCircle(x, y, r * 0.96, pt(col, 0.6 * a, 3.0, blur=2))

    def svet(c, *_):
        w = cam(v)
        d = w.R @ (np.array([SV_[0], SV_[1], 0.190]) - w.E)
        x, y = w.W / 2 + w.F * d[0] / d[2], w.H / 2 - w.F * d[1] / d[2]
        c.drawRect(skia.Rect.MakeWH(1080, 1920), skia.Paint(BlendMode=skia.BlendMode.kPlus, Shader=skia.GradientShader.MakeRadial(skia.Point(float(x), float(y)), 420, [C("ffb060", 0.34), C("ff8040", 0.09), C("ff8040", 0.0)], [0, 0.35, 1])))
        X0, Y0 = P3((SV_[0] + 0.0012, SV_[1], 0.1745))  # пламя: рыжий край, жёлтое тело, белое сердце, синий низ
        _, Y1 = P3((SV_[0] + 0.0012, SV_[1], 0.1745 + 0.046 * (1 + 0.12 * sin(11 * t) + 0.06 * sin(19 * t)) * kol))
        h, nk_ = Y0 - Y1, (0.16 * sin(4.7 * t + 1) - 0.55 * math.exp(-n / 0.16) * cos(20 * n))
        for kk, col, al, bl in ((1.0, "ff7a28", 0.85, 7), (0.90, "ffa838", 1.0, 2.5), (0.72, "ffd868", 1.0, 3), (0.46, "fffae0", 1.0, 4)):
            q_ = skia.Path()
            w_, H = 0.165 * h * kk, h * kk
            q_.moveTo(X0, Y0 + 2), q_.cubicTo(X0 - 1.25 * w_, Y0 - 0.10 * H, X0 - 0.95 * w_ + 0.3 * nk_ * H, Y0 - 0.52 * H, X0 + nk_ * H, Y0 - H), q_.cubicTo(X0 + 0.95 * w_ + 0.3 * nk_ * H, Y0 - 0.52 * H, X0 + 1.25 * w_, Y0 - 0.10 * H, X0, Y0 + 2), q_.close()
            c.drawPath(q_, pt(col, al, blur=bl))
        c.drawPath(ell(X0, Y0 - 0.06 * h, 0.09 * h, 0.075 * h), pt("4c7cff", 0.55, blur=4)), c.drawLine(X0, Y0 + 6, X0 + 1, Y0 - 0.16 * h, pt("30141c", 0.9, 4))
        g = (n - 0.10) / 0.62  # блик бежит по стеклу
        if 0 < g < 1:
            c.save()
            A = [d2(p) for p in ((-FL / 2, RM), (FL / 2, RM), (FL / 2, RM + FH), (-FL / 2, RM + FH))]
            c.clipPath(kit.poly(A), skia.ClipOp.kIntersect, True)
            xs = -400 + 1700 * g
            c.drawPath(kit.poly([(xs, 0), (xs + 130, 0), (xs - 470, 1920), (xs - 600, 1920)]), pt("ffffff", 0.20 * sin(pi * g), blur=14)), c.drawPath(kit.poly([(xs + 170, 0), (xs + 205, 0), (xs - 395, 1920), (xs - 430, 1920)]), pt("ffffff", 0.16 * sin(pi * g), blur=8))
            c.restore()

    def P3(p):
        w = cam(v)
        d = w.R @ (np.asarray(p, "f8") - w.E)
        return float(w.W / 2 + w.F * d[0] / d[2]), float(w.H / 2 - w.F * d[1] / d[2])

    def d2(p):
        w = cam(v)
        q = (MR @ np.array([p[0], -0.0052, p[1], 1]))[:3]
        d = w.R @ (q - w.E)
        return w.W / 2 + w.F * d[0] / d[2], w.H / 2 - w.F * d[1] / d[2]

    kino.look(vin=0.40, con=0.14, sat=1.04, bloom=0.16)
    return [fon, Near((_O["pl"], X, v, ((0.0, -0.05, 0.12), 0.34)), line=0.0011, key=941), stopka(v), svet]


kadr.build = init


def portret(T0):
    f = lambda t: kadr(t, T0)
    f.build = init
    return f


if __name__ != "__main__":
    DUR, TITLES = 0.86, []
    _k = lambda t: kadr(t, 0.0)
    _k.build = init
    SHOTS = [(_k, 0.0, None)]

    def top(c, t):
        pass

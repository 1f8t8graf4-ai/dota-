"""Финал, кадр 1. «Твой лучший друг мёртв. И он сидит напротив тебя.»
Балкон клуба: мокрый Вадим за маленьким чёрным столиком, за ним танцпол. Глаза опущены → на «мёртв» смотрит на нас → манжета и стакан → наклон."""
from p08 import *
import p08, go, kist10, klub11 as K, bar11 as B, obem11 as Ob, kozha11 as Zh
from obem11 import Obem
from p08 import _D

FL = 4.22  # пол балкона
ZT = 4.90  # верх столика
ST = np.array([-0.19, -0.05])  # столик слева, колени справа от него
RT = 0.33
SG = np.array([-0.045, 0.135])  # его стакан
MERT, MANZH, NAZAD, KAP = 0.82, 1.30, 2.02, 3.28  # поднял глаза, крупно манжета, снова лицо, сорвалась капля
DUR = 3.40
KOZHA_ = mat2("5a3a78", "3a2354", "180e2a", "080512", "c8a0f0", "4a2c78", hard=0, hiw=0.5, line=0.30)
STOLM = mat2("241a3a", "120c20", "07050e", "030208", "b89cf0", "2c1c50", hard=0, hiw=1.0, line=0.30, ref=0.40)
STK2 = mat2("e4eeff", "aabcf0", "6474b4", "34427c", "ffffff", "c8d4ff", hard=0, hiw=1.0, line=0.12, ref=0.2)
TKM = mat2("41648e", "284668", "101f36", "060e1c", "d4e8ff", "3c6490", hard=0, hiw=0.42, line=0.16, tex=1)  # мокрое сукно: темнее и блестит
VOM = mat2("b07e46", "7c5029", "3e2518", "28160e", "fff0c8", "8a5630", hard=0, hiw=0.75, line=0.12, tex=1)
VISK = mat2("ffd890", "d8923c", "7a421a", "2a140a", "fff4d0", "c07c38", hard=0, hiw=1.0, line=0.12, ref=0.15)
KAPL = mat2("e8f2ff", "a8c4f0", "5470a8", "2c3c68", "ffffff", "c0d8ff", hard=0, hiw=1.0, line=0.10)
for i_, q_ in enumerate((dict(index=(3, 10, 34, 30), middle=(0, 12, 36, 32), ring=(-2, 14, 38, 32), little=(-5, 18, 40, 30), thumb=(-6, 34, 6, 14, 14)),
                         dict(index=(3, 4, 26, 26), middle=(0, 5, 28, 28), ring=(-2, 7, 30, 28), little=(-5, 10, 32, 28), thumb=(6, 46, 4, 12, 12)),
                         dict(index=(3, 18, 44, 34), middle=(0, 20, 46, 36), ring=(-2, 22, 48, 36), little=(-5, 26, 50, 34), thumb=(-14, 50, 10, 20, 20)))):
    kist10.POZY.setdefault("стакан%d" % i_, q_)
Ob.K10.MOUTH.setdefault("rovno", (0.30, 0.0))
Ob.K10.MOUTH.setdefault("rovno2", (0.12, 0.30))
_F = {}


def put_(P):
    """Линия по точкам."""
    p = skia.Path()
    p.moveTo(*map(float, P[0]))
    for q in P[1:]:
        p.lineTo(*map(float, q))
    return p


_V = [int(__import__("os").environ.get("VAR", 1))]


def init():
    if "готово" in _F:
        return
    p08.init()
    g = Geo()
    g.lathe([(0, ZT - 0.030), (RT - 0.005, ZT - 0.030), (RT, ZT - 0.024), (RT, ZT - 0.006), (RT - 0.006, ZT), (0, ZT)], STOLM, T_(ST[0], ST[1], 0), 96, 50)
    g.lathe([(RT + 0.0005, ZT - 0.020), (RT + 0.0025, ZT - 0.015), (RT + 0.0005, ZT - 0.010)], K.ROZ, T_(ST[0], ST[1], 0), 96, 60)
    g.lathe([(0.030, FL), (0.030, ZT - 0.03)], B.HROM, T_(ST[0], ST[1], 0), 24, 60)
    _F["стол"] = g.done()
    g = Geo()  # пол, перила, диван
    g.box((0, -0.5, FL - 0.05), (9, 5.0, 0.10), K.KORP)
    Y = 1.42
    g.box((0, Y, 5.24), (9, 0.075, 0.045), PERIL, ch=0.01)
    g.box((0, Y + 0.045, 5.215), (9, 0.012, 0.012), K.GOL_)
    for i in range(6):
        g.tube([(-4.5, Y, 4.36 + 0.145 * i), (4.5, Y, 4.36 + 0.145 * i)], 0.0065, PERIL, 8)
    for x in np.arange(-4.15, 4.5, 1.1):
        rbox(g, (x, Y, 4.72), (0.030, 0.055, 0.98), 0.008, PERIL, n=2)
    rbox(g, (0.0, 0.76, FL + 0.21), (2.6, 0.70, 0.42), 0.06, KOZHA_, n=4)
    for i in range(-4, 5):  # спинка дивана подушками
        rbox(g, (0.30 * i, 1.10, FL + 0.60), (0.296, 0.17, 0.56), 0.055, KOZHA_, n=5)
    _F["зал"] = g.done()
    g = Geo()  # низкий стакан с тяжёлым дном: светлый край, дно и три блика по стенке
    g.lathe([(0.0408, 0.0900), (0.0422, 0.0915), (0.0432, 0.0920), (0.0440, 0.0908), (0.0430, 0.0893), (0.0408, 0.0900)], STK2, None, 72, 60)
    g.lathe([(0, 0), (0.0392, 0), (0.0408, 0.003), (0.0410, 0.011), (0.0398, 0.014), (0, 0.014)], STK2, None, 72, 60)
    g.lathe([(0.0396, 0.014), (0.0410, 0.050), (0.0400, 0.0512), (0, 0.0512)], VISK, None, 72, 60)
    _F["стакан"] = g.done()
    g = Geo()  # прозрачная стенка: двенадцать граней, кладётся отдельным слоем
    for i in range(12):
        a0, a1 = 2 * pi * i / 12, 2 * pi * (i + 1) / 12
        r0, r1 = 0.0412, 0.0436
        g.face([(r0 * cos(a0), r0 * sin(a0), 0.012), (r0 * cos(a1), r0 * sin(a1), 0.012), (r1 * cos(a1), r1 * sin(a1), 0.0905), (r1 * cos(a0), r1 * sin(a0), 0.0905)], STK2)
    _F["стенка"] = g.done()
    g = Geo()  # бёдра сидящего и колени: из-под стола виден человек, а не бюст
    for s_ in (-1, 1):
        g.tube([(s_ * 0.085, 0.62, FL + 0.50), (s_ * 0.105, 0.40, FL + 0.505), (s_ * 0.125, 0.18, FL + 0.50), (s_ * 0.130, 0.11, FL + 0.46), (s_ * 0.130, 0.10, FL + 0.30), (s_ * 0.130, 0.12, FL + 0.10)], 0.078, TKM, 20)
    _F["ноги"] = g.done()
    g = Geo()
    rbox(g, (0, 0, 0), (0.030, 0.030, 0.028), 0.005, B.LED_, n=3)
    _F["лёд"] = g.done()
    g = Geo()  # капля: круглый низ, вытянутый верх
    g.lathe([(max(0.0, 1.0 * sin(pi * a) * (1 - 0.62 * a) * 1.32), -1.0 + 2.9 * a**1.25) for a in np.linspace(0, 1, 26)], KAPL, None, 40, 60)
    _F["капля"] = g.done()
    _F["готово"] = 1


def stakan(X, p, t, s0=0.0, dr=0.0):
    M = T_(*p)
    X.add(_F["стакан"], M)
    for i, (x, y, z, a, b) in enumerate(((-0.013, -0.008, 0.050, 20, 14), (0.016, 0.006, 0.046, 62, -20), (-0.004, 0.018, 0.060, 40, 28))):
        X.add(_F["лёд"], M @ R_("z", s0 + 5 * dr) @ T_(x, y, z + 0.0015 * sin(3 * t + i)) @ R_("z", a) @ R_("x", b + 4 * dr))


def vadim(t):
    vz = io_(t, MERT - 0.06, MERT + 0.22)
    na = io_(t, NAZAD + 0.02, NAZAD + 1.05)
    mrg = gorb(t, MERT - 0.10, MERT + 0.12)
    mrg2 = gorb(t, 2.62, 2.78)
    nk = np.array([0.045 - 0.01 * na, 0.560 - 0.150 * na, 5.365 - 0.022 * na + 0.003 * sin(2.1 * t)])
    P = dict(look=0.02, lookY=0.75 * (1 - vz) + 0.05, open=(0.30 + 0.17 * vz) * (1 - 0.92 * min(1, mrg + mrg2)), mouth="rovno", **VAR[int(t * 1000 % 10) % 4 if _V[0] > 8 else _V[0]])
    m = Obem("vadim", nk, P, lean=7 + 9 * na, roll=1.2, yaw=-3 + 3 * vz, nod=13 * (1 - vz) - 6 * na - 2, tilt=2.5 - 3.5 * na, L=(-0.55, -0.40, 0.73))
    zs = ZT
    W = np.array([SG[0] - 0.090, SG[1] + 0.080, ZT + 0.046])
    m.ruka(-1, W, [("стакан1", 1.0)], un(np.array([0.92, -0.26, -0.05])), un(np.array([0.10, 0.97, 0.20])), None, (-0.95, 0.35, -0.55))
    m.ruka(1, (0.330, 0.330, FL + 0.60), [("relax", 1.0)], un(np.array([-0.45, -0.80, -0.40])), un(np.array([0.30, -0.30, 0.90])), None, (0.85, 0.50, -0.40))
    return m


def mokro(m, t):
    """Вода на лице и костюме: рисунок пера поверх готового листа. Волосы слиплись прядями, плечи потемнели."""
    M = Ob.MAT["vadim"]
    st = dict(M)
    M["tkan"], M["volos"] = TKM, VOM
    try:
        m.detali()
    finally:
        M.clear(), M.update(st)

    def list_(a, k, ox, oy, f):
        a = np.ascontiguousarray(a)
        al, a[..., 3] = a[..., 3].copy(), 255
        sf = skia.Surface(a, colorType=skia.kRGBA_8888_ColorType)
        c = sf.getCanvas()
        c.scale(k, k), c.translate(ox, oy)
        f(c)
        sf.flushAndSubmit()
        a[..., 3] = al
        return a

    def pryad(c, x0, y0, x1, y1, x2, y2, w, col="6a4526", bl="f6cf8a"):
        """Прядь: от корня к острому концу."""
        P = np.array([(1 - q) ** 2 * np.array([x0, y0]) + 2 * q * (1 - q) * np.array([x1, y1]) + q * q * np.array([x2, y2]) for q in np.linspace(0, 1, 24)], "f8")
        T = un(np.gradient(P, axis=0))
        n_ = np.stack([-T[:, 1], T[:, 0]], 1) * (w * (1 - np.linspace(0, 1, 24) ** 1.7) * 0.5)[:, None]
        c.drawPath(poly(np.concatenate([P + n_ + [1.6, 1.8], (P - n_ + [1.6, 1.8])[::-1]])), pt("3a1c14", 0.30, blur=1.3))
        c.drawPath(poly(np.concatenate([P + n_, (P - n_)[::-1]])), pt(col))
        c.drawPath(put_(P[2:19] - n_[2:19] * 0.35), pt(bl, 0.75, w=max(0.8, w * 0.16)))

    def kap(c, x, y, r):
        """Капля прозрачная: видна тонкой тенью снизу и одним бликом, а не белой бусиной."""
        c.drawPath(ell(x + 0.2 * r, y + 0.5 * r, r * 1.05, r * 1.30), pt("5a2c30", 0.30, blur=r * 0.35))
        c.drawPath(ell(x, y, r, r * 1.35), pt("ffe6dc", 0.20))
        c.drawPath(ell(x + 0.1 * r, y + 0.62 * r, r * 0.60, r * 0.42), pt("fff6f0", 0.42, blur=r * 0.25))
        c.drawPath(ell(x - 0.30 * r, y - 0.45 * r, r * 0.26, r * 0.36), pt("ffffff", 0.90))

    def struya(c, P, w=2.6):
        """След воды: мокрая кожа чуть темнее, по краю тонкий блик."""
        P = np.array(P, "f8")
        c.drawPath(put_(P), pt("8a4a40", 0.20, w=w, blur=0.7)), c.drawPath(put_(P + [-w * 0.32, 0]), pt("fff2ea", 0.22, w=w * 0.42, blur=0.6))

    def lico(c):
        # мокрые волосы темнее сухих
        V = skia.Path()
        V.moveTo(-74, 2), V.cubicTo(-88, -46, -84, -96, -38, -108), V.cubicTo(-2, -122, 44, -112, 58, -92), V.cubicTo(80, -76, 88, -48, 72, 4), V.cubicTo(62, -22, 60, -56, 40, -76)
        V.cubicTo(12, -56, -24, -58, -50, -40), V.cubicTo(-64, -30, -66, -10, -74, 2), V.close()
        c.drawPath(V, pt("4e2a14", 0.26, blur=2.0))
        # чёлка одним куском, внизу пять слипшихся концов: растёт из волос, а не лежит сверху
        F_ = skia.Path()
        F_.moveTo(42, -88), F_.quadTo(-8, -96, -60, -60)
        for q in ((-68, -36, -61, -11), (-54, -28, -45, -43), (-47, -27, -43, -15), (-31, -34, -24, -51), (-28, -34, -26, -19), (-13, -42, -4, -59), (-9, -43, -8, -27), (7, -50, 14, -67), (10, -55, 12, -41), (27, -62, 42, -88)):
            F_.quadTo(*q)
        F_.close()
        ten = skia.Path(F_)
        ten.offset(2.2, 3.4)
        c.drawPath(ten, pt("3a1614", 0.34, blur=1.6))
        k_ = [skia.ColorSetARGB(int(255 * al), int(h[:2], 16), int(h[2:4], 16), int(h[4:], 16)) for h, al in (("a06a3a", 0.0), ("98602f", 0.85), ("8a5429", 1.0), ("643a1e", 1.0))]
        p_ = skia.Paint(AntiAlias=True, Shader=skia.GradientShader.MakeLinear([skia.Point(14, -98), skia.Point(-16, -12)], k_, [0.0, 0.34, 0.60, 1.0]))
        c.drawPath(F_, p_)
        c.save(), c.clipPath(F_, True)
        for x0, y0, x1, y1, x2, y2 in ((34, -84, -30, -78, -46, -42), (36, -84, -10, -76, -25, -50), (38, -84, 6, -76, -5, -58), (40, -84, 22, -78, 13, -66)):  # границы между прядями
            q = np.linspace(0, 1, 24)[:, None]
            P = (1 - q) ** 2 * [x0, y0] + 2 * q * (1 - q) * np.array([x1, y1]) + q * q * [x2, y2]
            c.drawPath(put_(P), pt("4a2612", 0.55, w=1.9, blur=0.3)), c.drawPath(put_(P[6:] + [-2.4, -1.2]), pt("e8b878", 0.40, w=1.3, blur=0.3))
        for x, y in ((-61, -26), (-43, -29), (-26, -33), (-7, -41)):  # мокрый блик у конца каждой пряди
            c.drawPath(put_([(x + 5, y - 13), (x + 1.0, y - 3), (x, y + 6)]), pt("f0c890", 0.50, w=1.3, blur=0.25))
        c.restore()
        for x0, y0, x1, y1, x2, y2 in ((-64, -48, -40, -84, 24, -88), (-56, -62, -28, -96, 30, -96), (50, -82, 64, -66, 67, -30)):  # следы гребня на макушке
            P = [((1 - q) ** 2 * x0 + 2 * q * (1 - q) * x1 + q * q * x2, (1 - q) ** 2 * y0 + 2 * q * (1 - q) * y1 + q * q * y2) for q in np.linspace(0, 1, 20)]
            c.drawPath(put_(P), pt("4a2612", 0.40, w=2.4, blur=0.5)), c.drawPath(put_([(a, b - 2.6) for a, b in P]), pt("f0c890", 0.35, w=1.2, blur=0.3))
        d = 5.0 * t  # одна капля ползёт по виску, остальные стоят
        struya(c, [(-59, -8), (-58, 4), (-55.5, 14 + d)]), kap(c, -55.4, 17 + d, 2.8)
        struya(c, [(50, 12), (48.5, 24), (45, 42)], 2.4), kap(c, 44.8, 45, 2.6)
        struya(c, [(-26, -16), (-25, -10)], 2.0), kap(c, 5, 92, 3.2)

    def kost(c):
        q = rnd(9)
        for i in range(34):  # потёки: вода идёт от плеч вниз, рубашку почти не трогает
            x = q.uniform(6.5, 22) * (1 if q.random() < 0.5 else -1)
            y0, h_ = q.uniform(-3, 10), q.uniform(8, 26)
            c.drawPath(put_([(x, y0), (x + q.uniform(-0.5, 0.5), y0 + h_ * 0.5), (x + q.uniform(-0.7, 0.7), y0 + h_)]), pt("0c1c38", 0.12, w=q.uniform(0.6, 1.8), blur=0.4))
        for i in range(9):  # блик вдоль складки там, где сукно совсем мокрое
            x = q.uniform(8, 20) * (1 if i % 2 else -1)
            y0 = q.uniform(0, 14)
            c.drawPath(put_([(x, y0), (x - 0.3, y0 + q.uniform(3, 9))]), pt("b8d8ff", 0.10, w=0.45, blur=0.2))
        for i in range(22):
            x, y, r = q.uniform(8, 21) * (1 if i % 2 else -1), q.uniform(0, 40), 0.10 + 0.13 * q.random()
            c.drawPath(ell(x, y, r, r * 1.5), pt("b4d4ff", 0.30))

    m.lico = list_(m.lico, Ob.HT, -Ob.HB[0], -Ob.HB[1], lico)
    m.kost = list_(m.kost, Ob.TT, -Ob.TB[0], -Ob.TB[1] - Ob.K10.PLE, kost)
    return m


class Stol(go.Layer):
    """Чёрная столешница как зеркало: та же сцена, перевёрнутая через её плоскость, поверх стола, чуть размыто."""

    def __init__(s, r, clip, a=0.5, **k):
        super().__init__(r, clip=clip, **k)
        s.a = a

    def svoy(s, comp, mk, W_, H_, jit, sj, MT, FL_, k, full):
        g4 = go.go4
        cf = g4.clipmask(s.clip, 0, 0, W_, H_, k)
        im, mid = g4.one(s.r, W_, H_, jit, sj, MT, FL_, s.key, s.S, full, s.line, k, cm=cf, lut=np.zeros(len(go.MATS) + 1, "u1"))
        q = im[..., :3].astype("f4") * (mid > 0)[..., None]
        q = cv2.blur(q, (max(1, int(3 * k)), max(1, int(13 * k))))
        w_ = cf > 0 if mk is None else (cf > 0) & (mk >= 2)
        a = (cf[w_] / 255.0 * s.a)[:, None]
        b = comp[w_][:, :3].astype("f4")
        comp[w_, :3] = np.clip(255 - (255 - b) * (1 - q[w_] * a / 255), 0, 255).astype("u1")


def zerkalo(X):
    """Перевернуть кучу через плоскость стола."""
    Z = Kucha()
    M = T_(0, 0, 2 * ZT) @ np.diag([1.0, 1, -1, 1])
    for V_, N_, U_, T__, G_ in zip(X.V, X.N, X.U, X.T, X.G):
        Z.add(dict(V=V_, N=N_, U=U_, T=T__ - T__.min(), G=G_), M)
    for a, b in zip(X.B, X.K):
        Z.ball(b, (a[0], a[1], 2 * ZT - a[2]), a[3], (a[4], a[5], 2 * ZT - a[6]))
    for L in X.LT:
        Z.light((L[0], L[1], 2 * ZT - L[2]), "ffffff", L[6], L[7])
        Z.LT[-1][3:6] = L[3:6]
    return Z


def kaplya(X, m, t):
    """Капля на нижнем краю манжеты: набухает, дрожит и в самом конце срывается."""
    P = m.arms[0]["man"][3]  # край манжеты
    p = P[(P[:, 2] + 0.35 * P[:, 1] + 0.45 * P[:, 0]).argmin()] + np.array([0.002, -0.004, 0.002])
    n = t - KAP
    u = io_(t, MANZH - 0.7, KAP)
    r_ = 0.0040 + 0.0042 * u
    if n < 0:
        X.add(_F["капля"], T_(p[0], p[1], p[2] - r_ * (1.0 + 0.9 * u) + 0.0) @ S_(r_ * (1 + 0.03 * sin(23 * t))))
    else:
        X.add(_F["капля"], T_(p[0], p[1], p[2] - r_ * 1.9 - 0.004 - 4.9 * n * n) @ S_(r_ * 0.96))
    return p


def kam(t):
    k = io_(t, 0.0, DUR)
    p = np.array([SG[0] - 0.055, SG[1] + 0.05, ZT + 0.048])
    kr = lambda u: (p + np.array([0.16 - 0.02 * u, -0.470 + 0.025 * u, 0.13]), p + np.array([0.012, 0.02, -0.040]), 25.0, -3.0)
    if MANZH <= t < NAZAD:
        return kr((t - MANZH) / (NAZAD - MANZH))
    a = vlerp((0.150, -0.820, 5.440), (0.110, -0.745, 5.435), k), vlerp((0.022, 0.52, 5.245), (0.024, 0.45, 5.262), k), mix(22.8, 20.6, k), mix(1.2, 0.0, k)
    d = io_(t, KAP - 0.16, DUR - 0.03) ** 1.5  # взгляд падает за каплей
    if d <= 0:
        return a
    q = kr(1.0)
    return vlerp(a[0], q[0], d), vlerp(a[1], q[1] + np.array([-0.03, 0, -0.02]), d), mix(a[2], q[2], d), mix(a[3], q[3], d)


def zal_(t, v, soft):
    H_ = Heap()
    K.zal(H_, t, v[0], 0.0, "узор")
    return Far((K._K["pl"], H_, v, ((0, 14, 2), 16.0)), soft=soft, dim=0.92, over=(lambda f: lambda c: f(c))(K.luchi(v, t, 0.0, 0.7, True)))


VAR = [dict(bi=-0.10, bo=0.05, by=0.15), dict(bi=-0.15, bo=0.0, by=-0.1), dict(bi=-0.30, bo=0.25, by=0.25), dict(bi=-0.05, bo=-0.35, by=0.35)]


def s(t):
    init()
    v = kam(t)
    m = mokro(odin(("ф1", t), lambda: vadim(t)), t)
    pl = Ob.holst(_D["пл"])
    pl.L = np.array([-0.55, -0.40, 0.73])
    Ob.holst_kadr(("ф1", t), m)
    Zh.vkl((Ob.MAT["vadim"]["kozha"],), Zh.pyatna(m)[:6], (Ob.MAT["vadim"]["kist"],))

    def lampy(X):
        X.light((-0.62, -0.42, 5.95), "ff9ad8", 1.6, 0.42), X.light((0.80, 0.05, 5.80), "7cd0ff", 1.5, 0.70), X.light((0.15, -0.75, 5.60), "ffe6d8", 1.4, 0.46)
        return X

    X, A = Kucha(), Kucha()  # всё; то, что стоит на столе и над ним
    X.add(_F["стол"]).add(_F["зал"]).add(_F["ноги"], T_(0.03, 0, 0))
    for Q in (X, A):
        stakan(Q, (*SG, ZT), t, 10), stakan(Q, (0.045, -0.235, ZT), t, 70)
    m.v_scenu(X)
    kaplya(X, m, t), kaplya(A, m, t)
    G_s = Kucha()  # стенки стаканов
    G_s.add(_F["стенка"], T_(*SG, ZT) @ R_("z", 8)).add(_F["стенка"], T_(0.045, -0.235, ZT))
    lampy(G_s)
    for V_, N_, u_, T__, G_ in m.detali()[-3 * len(m.arms) :][:3]:
        A.add(dict(V=V_, N=N_, U=u_, T=T__, G=G_))
    lampy(X), lampy(A)
    Z = Kucha()
    m.v_scenu(Z)
    stakan(Z, (*SG, ZT), t, 10), stakan(Z, (0.045, -0.235, ZT), t, 70)
    lampy(Z)
    Z.add(_F["зал"])
    Z = zerkalo(Z)
    w = cam(v)
    ob = []
    for a_ in np.linspace(0, 2 * pi, 90, endpoint=False):
        d = w.R @ (np.array([ST[0] + (RT - 0.007) * cos(a_), ST[1] + (RT - 0.007) * sin(a_), ZT]) - w.E)
        z_ = max(d[2], 0.05)
        ob.append((w.W / 2 + w.F * d[0] / z_, w.H / 2 - w.F * d[1] / z_))
    kino.look(vin=0.32, con=0.18, sat=1.08, bloom=0.16)
    c_ = ((0, 0.3, 5.1), 1.05)
    return [zal_(t, v, 7.0), Near((pl, X, v, c_), line=0.006, key=131), Stol((pl, Z, v, ((0, 0.3, 4.8), 1.05)), ob, 0.55, line=0, key=132), Near((pl, A, v, c_), line=0.006, key=133), go.In((pl, G_s, v, c_), [(0, 0), (w.W, 0), (w.W, w.H), (0, w.H)], 0.26, line=0, key=134)]


s.build = init
Zh.install(go.r5)
SHOTS = [(s, 0.0, None)]
TITLES = []
top = lambda c, t: None

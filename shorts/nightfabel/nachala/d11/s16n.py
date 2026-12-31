"""Сцена 16, новые кадры и хваты (31.12): медсестра с живым лицом и в очках; рука на ручках сумки в одной глубине; ребёнок в койке
по-человечески — кисть из-под отворота простыни, датчик на пальце; пачки сыплются сверху, последнюю кладёт рука."""
from obsch14 import *
import copy, yulya14 as YU14
import s16_kadry as KC, f20 as _f, bolnitsa11 as BO, yulya11 as YU, hvat15 as H15, kozha11 as Zh, lesha11 as LE, grafika14 as GR, tapki14, s10_kadry as KD, s10n, lico16
from f20 import _Q
from forma import grid, rbox

_N = {}
OPRV = mat2("7c5038", "54301f", "24120f", "100808", "ffd0a0", "3c2018", hard=0, hiw=0.9, line=0.25)
STEKL = mat2("ffffff", "dcecff", "8cacd0", "48607c", "ffffff", "c4dcf8", hard=0, hiw=1.0, line=0.0)
VOLM = mat2("8c5a40", "6c402c", "38201a", "1c100e", "e0a47c", "543022", hard=0, hiw=0.22, line=0.25)
KREST = mat2("f07070", "d44048", "7c2030", "3c1018", "ffffff", "a83038", hard=0, hiw=0.1, line=0.2)
PROST16 = mat2("c4d0dc", "94a4b8", "485870", "202a3c", "e8f0f8", "748498", hard=0, hiw=0.03, line=0.30)
HAL16 = mat2("c0d4d8", "90acb4", "465e6c", "1e2c38", "e4f0f4", "708c98", hard=0, hiw=0.04, line=0.30)
FON = mat2("8ca0b8", "5c7088", "28344a", "121a28", "ffffff", "485c74", hard=0, hiw=0.6, line=0.35)


# ------------------------------------------------------------ медсестра: услышала вопрос и опустила глаза
OVALM = dict(tw=63.5, cw=65.5, jw=48.0, ch=15.0, jy=55, by=92, sq=0.50, jr=0.55)  # лет сорок, лицо круглее, чем у Юли
MYATN = mat2("8cc8c0", "5c9c98", "284c54", "122830", "dcfff4", "427c7c", hard=0, hiw=0.05, line=0.35)
PUGM = mat2("f4f8f8", "b8c8cc", "56707c", "24343e", "ffffff", "8ca4ac", hard=0, hiw=0.8, line=0.45)
STET = mat2("343c50", "20263a", "0c101c", "05070c", "a8b8e0", "181e2e", hard=0, hiw=0.8, line=0.35)


def na_tkan(m, x, y, d=0.0):
    """Точка на груди халата (мерка костюма) → мир; d — насколько выше ткани."""
    if "ткань" not in _N:
        from scipy.spatial import cKDTree

        Pf = Ob._forma_kostyuma("yulya", m.P)[0]
        z = cv2.GaussianBlur(Pf[..., 2].astype("f4"), (0, 0), 3, borderType=cv2.BORDER_REPLICATE)
        _N["ткань"] = cKDTree(Pf[..., :2].reshape(-1, 2)), np.maximum(z, Pf[..., 2]).ravel()
    T, z = _N["ткань"]
    d_, i = T.query([x, y], k=4)
    return m.at(x, y, float(z[i].max()) + d)


def halat(g, m):
    """Халат: отложной воротник, планка с пуговицами, карман с ручками, стетоскоп."""
    def lac(s):
        A, B, C, E = np.array([s * 4.0, 5.6]), np.array([s * 0.5, 17.5]), np.array([s * 6.2, 14.5]), np.array([s * 8.4, 4.8])
        n = 10
        for i in range(n):
            for j in range(n):
                P = []
                for a, b in ((i, j), (i + 1, j), (i + 1, j + 1), (i, j + 1)):
                    u, w = a / n, b / n
                    q = (A * (1 - u) + B * u) * (1 - w) + (E * (1 - u) + C * u) * w
                    P.append(tuple(na_tkan(m, *q, 0.35 + 0.75 * sin(pi * min(1, w * 1.05)) ** 0.7 * (1 - 0.5 * u))))
                g.face(P[:: -s], HAL16)
        g.tube([tuple(na_tkan(m, *(C * (1 - u) + B * u), 0.55)) for u in np.linspace(0, 1, 9)] , 0.0011, PUGM, 8), g.tube([tuple(na_tkan(m, *(E * (1 - u) + C * u), 0.55)) for u in np.linspace(0, 1, 9)], 0.0011, PUGM, 8)

    lac(1), lac(-1)
    g.tube([tuple(na_tkan(m, 1.7, y, 0.10)) for y in np.linspace(16, 46, 22)], 0.0012, PUGM, 8)
    for y in (20.5, 27.5, 34.5):
        a, b, c_ = na_tkan(m, 0.2, y, 0.25), na_tkan(m, 1.0, y, 0.25), na_tkan(m, 0.2, y + 1, 0.25)
        N_ = un(np.cross(b - a, c_ - a))
        N_ = N_ if N_[1] < 0 else -N_
        M = np.eye(4)
        M[:3, 0], M[:3, 2] = un(b - a), N_
        M[:3, 1], M[:3, 3] = np.cross(N_, un(b - a)), a
        g.lathe([(0, 0.0014), (0.0030, 0.0013), (0.0042, 0.0026), (0.0062, 0.0024), (0.0068, 0.0)], PUGM, M, 26, 50)
    W_, H_ = 5.6, 5.4  # карман справа от зрителя
    x0, y0 = 5.0, 21.5
    for i in range(6):
        for j in range(6):
            g.face([tuple(na_tkan(m, x0 + W_ * a / 6, y0 + H_ * b / 6, 0.42)) for a, b in ((i, j), (i, j + 1), (i + 1, j + 1), (i + 1, j))], HAL16)
    kr = [(x0, y0), (x0, y0 + H_), (x0 + W_ / 2, y0 + H_ + 0.7), (x0 + W_, y0 + H_), (x0 + W_, y0), (x0, y0)]
    g.tube([tuple(na_tkan(m, *(np.array(a) * (1 - u) + np.array(b) * u), 0.45)) for a, b in zip(kr[:-1], kr[1:]) for u in np.linspace(0, 0.9, 6)], 0.0010, PUGM, 6)
    for dx, k in ((1.3, KREST), (2.5, FON)):
        a, b = na_tkan(m, x0 + dx, y0 + 0.6, 0.62), na_tkan(m, x0 + dx + 0.2, y0 - 2.6, 0.62)
        g.tube([tuple(a), tuple(b)], 0.0030, k, 14), g.tube([tuple(b), tuple(b + (b - a) * 0.12)], 0.0018, PUGM, 10)
    for s in (-1, 1):
        L_ = [(s * 6.4, 1.5), (s * 7.2, 7), (s * 7.0, 14), (s * 5.4, 21), (s * 2.6, 26.5), (0.0, 28.8)]
        q = [np.array(L_[min(i, 4)]) * (1 - f) + np.array(L_[min(i, 4) + 1]) * f for i in range(5) for f in np.linspace(0, 1, 6)[:-1]] + [np.array(L_[-1])]
        for _ in range(4):
            q[1:-1] = [(a + 2 * b + c_) / 4 for a, b, c_ in zip(q[:-2], q[1:-1], q[2:])]
        g.tube([tuple(na_tkan(m, *p_, 1.15)) for p_ in q], 0.0036, STET, 12)


def golova_sestry(g, m):
    """Шапочка с крестиком, пучок, очки: одна и та же голова и вблизи, и в глубине коридора."""
    H = m.H
    u_ = np.linalg.norm(H[:3, 0])
    ax, ay, az = H[:3, 0] / u_, -H[:3, 1] / u_, H[:3, 2] / u_
    Hn = np.eye(4)
    Hn[:3, 0], Hn[:3, 1], Hn[:3, 2], Hn[:3, 3] = ax, -az, ay, m.lic(0, -70, -12)
    Hn = Hn @ np.diag([1.0, 1.20, 1.0, 1.0])
    R0 = 81 * u_
    g.lathe([(R0 * 1.00, -0.002), (R0 * 1.035, 0.004), (R0 * 1.045, 0.016), (R0 * 1.015, 0.027), (R0 * 0.99, 0.029), (R0 * 0.96, 0.048), (R0 * 0.83, 0.070), (R0 * 0.50, 0.086), (0, 0.090)], HAL16, Hn, 64, 50)
    for w_, h_ in ((0.026, 0.0085), (0.0085, 0.026)):  # красный крестик на отвороте
        Mk = np.eye(4)
        Mk[:3, 0], Mk[:3, 1], Mk[:3, 2], Mk[:3, 3] = ax, -az, ay, (Hn @ np.array([0, -R0 * 1.050, 0.0155, 1]))[:3]
        rbox(g, (0, 0, 0), (w_, 0.004, h_), 0.0015, KREST, Mk, n=1)
    # пучок волос сзади-снизу и пряди у висков
    g.lathe([(0.036 * sin(a), -0.034 * cos(a)) for a in np.linspace(0, pi, 16)], VOLM, T_(*m.lic(0, 6, -112)), 28, 60)
    # очки: две круглые оправы, перемычка, дужки
    zz = 84.0
    for s in (-1, 1):
        g.tube([tuple(m.lic(s * 29.5 + 19.0 * cos(a), 4 + 17.0 * sin(a), zz - 0.018 * (s * 29.5 + 19.0 * cos(a)) ** 2 * 0.35)) for a in np.linspace(0, 2 * pi, 49)], 1.35 * u_, OPRV, 10)
        g.tube([tuple(m.lic(s * 48.5, 0, zz - 14.8)), tuple(m.lic(s * 58, -2, 52)), tuple(m.lic(s * 61, 0, 20))], 1.2 * u_, OPRV, 8)
    g.tube([tuple(m.lic(x, 1.5 - 2.2 * (1 - (x / 10.5) ** 2), zz - 0.4)) for x in np.linspace(-10.5, 10.5, 9)], 1.35 * u_, OPRV, 8)


class oblik:
    """Лицо и гладкий халат медсестры вместо Юлиных: овал лица другой, вязки на груди нет."""

    def __enter__(s):
        s.o = dict(YU.YUL), Ob._KG, YU14.kosy
        YU.YUL.update(OVALM)
        Ob._KG, YU14.kosy = _N.setdefault("голова", {}), lambda x, y: np.zeros_like(np.asarray(x, "f8"))

    def __exit__(s, *a):
        YU.YUL.update(s.o[0])
        Ob._KG, YU14.kosy = s.o[1], s.o[2]


def sestra(t, T0, T1):
    o = dict(YU.YUL), Ob._KG, YU14.kosy
    YU.YUL.update(OVALM)
    Ob._KG, YU14.kosy = _N.setdefault("голова", {}), lambda x, y: np.zeros_like(np.asarray(x, "f8"))
    try:
        return _sestra(t, T0, T1)
    finally:
        YU.YUL.update(o[0])
        Ob._KG, YU14.kosy = o[1], o[2]


def _sestra(t, T0, T1):
    n = t - T0
    b = io_(n, 0.34, 0.78)
    mg = gorb(n, 0.12, 0.27)
    P = dict(look=0.02 - 0.10 * b, lookY=-0.02 + 0.52 * b, open=0.44 * (1 - 0.95 * mg) * (1 - 0.26 * b), mouth="spok", by=-0.05, bi=-0.30, bo=0.10, wi=0.0, browUp=0.0, ty=62.001)
    m = Obem("yulya", np.array([0.0, 13.42, _f.Z0 + 1.415 + 0.0014 * sin(2.3 * t)]), P, lean=2, roll=-1.0, yaw=5 - 3 * b, nod=1 + 7 * b, tilt=-3 - 3 * b, k=0.94, L=(-0.70, -0.55, 0.46))
    c = np.array([-0.01, 13.42 - 0.205, _f.Z0 + 1.10])
    for s in (1, -1):
        W = c + np.array([s * 0.085, -0.028, -0.030 + 0.02 * s])
        m.ruka(s, W, [("relax", 0.7), ("open2", 0.3)], un(np.array([-s * 0.80, -0.10, 0.45])), un(np.array([0.0, -0.95, 0.1])), None, (s * 0.7, 0.2, -0.7))
    K = Kucha()
    m.v_scenu(K)
    q = Ob.MAT["yulya"]
    zam = {q["tkan"]: HAL16, q["rub"]: MYATN, q["volos"]: VOLM, GR.SHEYA_D: q["kist"]}
    for i, G_ in enumerate(K.G):
        G2 = np.asarray(G_).copy()
        for a, z in zam.items():
            if a is not None:
                G2[np.asarray(G_) == a] = z
        K.G[i] = G2
    g = Geo()
    golova_sestry(g, m)
    # планшет у груди, стетоскоп на шее
    Mp = T_(*(c + np.array([0, -0.012, -0.055]))) @ R_("x", 8) @ R_("y", 2)
    rbox(g, (0, 0, 0), (0.235, 0.006, 0.325), 0.003, KC.DSP, Mp, n=2)
    rbox(g, (0, -0.004, 0.152), (0.090, 0.010, 0.022), 0.004, FON, Mp, n=3), rbox(g, (0, -0.007, 0.166), (0.050, 0.008, 0.020), 0.004, FON, Mp, n=3)
    halat(g, m)
    K.add(g.done())
    # коридор за ней: дверь и табло, не в фокусе
    st = _Q["коридор"]
    KC.koridor_s(t) if "кор0" not in KC._K else None
    _Q["коридор"] = KC._K["кор0"]
    try:
        F = _f.s20(max(t, 2.4))[0]
    finally:
        _Q["коридор"] = st
    z = io_(n, 0, T1 - T0)
    E = np.array([0.05 - 0.02 * z, 12.20 + 0.06 * z, _f.Z0 + 1.475])
    v = (E, np.array([0.008, 13.42, _f.Z0 + 1.420]), 23.5, 0.8)
    F.r = (F.r[0], F.r[1], v, *F.r[3:])
    F.soft = 2.4
    K.light((0.75, 14.2, _f.Z0 + 2.0), "ff6a58", 1.6, 1.0), K.light((-0.85, 12.6, _f.Z0 + 2.0), "dcecff", 1.9, 0.8)
    kino.look(vin=0.34, con=0.16, sat=1.06, bloom=0.10)
    q = Ob.holst(BO._Q["лицо каф"])
    q.L = np.array(BO._Q["лицо каф"].L)
    Ob.holst_kadr(("медсестра16", t), m)
    Zh.vkl((), (), (Ob.MAT["yulya"]["kist"],))
    return [F, Near((q, K, v, ((0, 13.4, _f.Z0 + 1.3), 0.6)), line=0.006, key=541)]


# ------------------------------------------------------------ рука и сумка в коридоре — одной кучей
def ruka_sumka(m, MS, tn=0.0):
    """Кулак вокруг обеих сведённых ручек: вершина ручек в осях сумки (0, 0, 0.352)."""
    h = H15.H("прут б", -1, 1.06)
    K = H15.Kp(h, (0.002, 0.0, 0.352), (-1.0, 0.0, 0.0), (0.0, 0.94, -0.34))
    h.na(K).ruka(m, MS, (0.75, -0.55, -0.35))


def sloy_sumka(D, R, v, H):
    q = Ob.holst(D["pl"])
    q.L = np.array(D["pl"].L, "f8")
    Zh.vkl((), (), (Ob.MAT["maks"]["kist"],))
    return Near((q, R, v, (tuple(H + [0, 0, -0.2]), 0.5)), line=0.003, key=502)


# ------------------------------------------------------------ койка: кисть из-под отворота простыни
def otvorot(g):
    """Белый отворот простыни поверх руки: бугор по предплечью, мягкие складки, край загнут."""
    def F(u, v):
        x = -1.35 + 1.165 * u + 0.006 * np.sin(14 * v)
        y = -0.115 + 0.62 * v
        bug = 0.082 * np.exp(-(np.abs((y - 0.135 + 0.10 * (x + 0.2)) / 0.080) ** 2.6)) * (0.90 + 0.10 * u)
        z = 1.700 + 0.012 + bug + 0.0045 * np.sin(23 * v + 5 * u) + 0.003 * np.sin(31 * u - 9 * v)
        kr = np.clip((u - 0.965) / 0.035, 0, 1)
        z = z + 0.006 * np.sin(pi * kr) - 0.012 * kr ** 2
        niz = np.clip((0.10 - v) / 0.10, 0, 1)
        return x, y - 0.012 * niz, z - 0.085 * niz ** 2
    for fl in (False, True):
        grid(g, F, 150, 60, PROST16, flip=fl)


def datchik(X, a):
    """Прищепка пульсометра на указательном пальце, красный огонёк, провод к монитору."""
    J = a["J"]
    p1, p2 = J[1][:3], J[2][:3]
    f = un(p2 - p1)
    up = np.array([0, 0, 1.0])
    up = un(up - f * (up @ f))
    M = np.eye(4)
    M[:3, 0], M[:3, 1], M[:3, 2], M[:3, 3] = np.cross(f, up), f, up, p2 + f * 0.007
    g = Geo()
    rbox(g, (0, 0, 0.0070), (0.0185, 0.036, 0.0080), 0.0034, KC.PLAS, M, n=3), rbox(g, (0, 0, -0.0070), (0.0185, 0.036, 0.0075), 0.0034, FON, M, n=3)
    rbox(g, (0, -0.013, 0.0), (0.0150, 0.006, 0.0130), 0.002, FON, M, n=1)
    g.lathe([(0, 0.0014), (0.0026, 0.0010), (0.0032, 0)], KREST, M @ T_(0, 0.010, 0.0110), 14, 60)
    q = (M @ np.array([0, 0.018, 0.004, 1]))[:3]
    g.tube([tuple(q), tuple(q + [0.05, 0.02, 0.012]), (0.11, 0.24, 1.735), (0.04, 0.48, 1.745), (-0.06, 0.72, 1.80), (-0.12, 0.93, 2.14)], 0.0022, KC.PLAS, 9)
    X.add(g.done())


def mo(t, T0, T1):
    """«Впал в кому»: кисть с браслетом и датчиком на одеяле, редкий пульс на экране, у койки тапки-зайцы."""
    KC.init_()
    n = t - T0
    u = io_(n, 0.0, T1 - T0)
    pl = KC.mesto()
    X, R = Kucha(), Kucha()
    X.add(KC._palata(), T_(0, 0, 1.0))
    for i, (x, y, a) in enumerate(((0.060, -0.215, 8), (0.195, -0.195, -4))):
        X.add(tapki14.tapok(1 if x > 0.1 else -1), T_(x, y, 1.0) @ R_("z", a) @ S_(1.12))
    m = Obem("lesha", np.array([-0.70, 0.30, 1.80]), dict(open=0.5), fwd=(1, 0, 0), lean=0, k=0.90)
    m.tolko = True
    a = m.ruka(-1, np.array([-0.115, 0.115, 1.727]), [("relax", 1.0)], un(np.array([0.985, -0.10, -0.09])), un(np.array([0.05, -0.16, 0.98])), None, (-0.2, -0.8, 0.3), r=(0.049, 0.043, 0.036), opora=lambda P: np.full(len(P), 1.702), lech=1.0)
    a = m.arms[-1]
    fo = un(a["W"] - a["E"])
    a["man"] = a["man"] - fo * 0.030
    m.v_scenu(R)
    for i, G_ in enumerate(R.G):
        G2 = np.asarray(G_).copy()
        for b in KC.RUKAV:
            G2[np.asarray(G_) == b] = KC.PIZHAMA
        G2[np.asarray(G_) == Ob.MAT["maks"]["kist"]] = Ob.MAT["lesha"]["kist"]
        R.G[i] = G2
    KD.braslet(R, a, 0.98), datchik(R, a)
    if "отворот" not in _N:
        g = Geo()
        otvorot(g)
        _N["отворот"] = g.done()
    R.add(_N["отворот"])
    pul = exp(-(((((t / 0.92) % 1.0) - 0.34) / 0.10) ** 2))
    for Q in (X, R):
        Q.light((-0.17, 0.70, 2.40), "4cf0a0", 1.3, 0.55 + 0.75 * pul), Q.light((0.9, -0.9, 2.9), "7ca4ff", 2.0, 0.55), Q.light((-0.10, -0.55, 1.95), "ffc890", 0.95, 0.60)
    v = (np.array([0.10 - 0.03 * u, -1.56 + 0.12 * u, 2.06]), np.array([0.010, 0.12, 1.655]), 36.0, 0.0)
    kino.look(vin=0.42, con=0.16, sat=1.06, bloom=0.14)
    ek = lambda c, w_, k_, *_: KC.Sa.na_ekran(c, w_, k_, T_(-0.17, 0.9085, 2.45), 0.48, 0.343, 420, 300, KC.monitor(t))
    te = lambda c: s10n.pyatno(c, v, (-0.05, 0.10, 1.703), 0.13, 0.065, 0.42, 16)
    return [Near((pl, X, v, ((0, 0.2, 1.7), 1.3), None, ek), line=0.004, key=531), te, v_sloy(BO._Q["лицо каф"], R, v, ((0, 0.0, 1.7), 0.5), 532, L=(-0.45, -0.60, 0.66), line=0.003)]


# ------------------------------------------------------------ последняя пачка: взял за торец, положил, пальцы вышли
def ruka_pachka(m, M, otp, uh, DG):
    h = H15.H("пачка", -1)
    K = H15.K_((DG.BA - 0.020, 0.004, DG.BH * 0.5), (-1.0, 0.10, 0.0), (0, 0, 1.0))
    W, f, b = h.na(K).mir_(M)
    W = W + np.array([0.050, -0.018, 0.010]) * otp + np.array([0.24, -0.46, 0.06]) * uh
    m.ruka(-1, W, [(h.imya, 1 - otp), ("relax", otp)], f, b, None, (0.80, -0.50, -0.35))

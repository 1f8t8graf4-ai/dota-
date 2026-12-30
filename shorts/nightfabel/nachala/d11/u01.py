"""Финал, начало заново целиком в рисовке первой части: Вадим за фиолетовым столиком в том же клубе «Вуду», в стакане настоящий напиток.
Вадим покачивает стакан, жидкость и лёд ходят вместе с ним → на «мёртв» поднимает глаза → стакан крупно → лицо ближе."""
from f01 import *
import f01, go, nogi11 as N11, ty11
from f01 import _D, _F
from ploskiy import cam

ZT = f01.ZT
ST = np.array([0.015, -0.020])
RT = 0.365
VZG, STEK, LICO, DUR = 0.86, 1.38, 2.36, 3.60  # поднял глаза; крупно стакан; крупно лицо
SG = f01.SG
GR = (0.0440, 0.0408, 0.0925, 0.0150)  # стакан: радиус края, радиус низа, высота, толщина дна
UR = 0.0560  # уровень напитка
# хват: углы найдены в d13/hvat13.py по касанию стекла
kist10.POZY["стакан2"] = dict(index=(1.7, 25.4, 7.0, 14.2), middle=(3.1, 29.7, 9.4, 13.4), ring=(-0.7, 25.3, 5.6, 12.9), little=(-1.0, 14.3, 4.0, 2.0), thumb=(27.4, 86.9, -6.0, -5.0, 8.9))
kist10.POZY.setdefault("lezh", dict(index=(-1, 7, 9, 5), middle=(0, 2, 11, 6), ring=(1, -2, 13, 7), little=(3, -5, 14, 8), thumb=(-24, 8, 2, 8, 8)))
SUK = mat2("5c86b2", "3a608a", "182c48", "0a1628", "b4d4ec", "3c6490", hard=0, hiw=0.08, line=0.18, tex=1)
_U = {}
SHOV = mat2("1c2242", "12162e", "0a0c1c", "060812", "3c4678", "1c2242", hard=0, hiw=0.05, line=0.05)
Ob.GUST, Ob.UHO_CHISTO = 3, True
Ob.NIZ_SHEI = ((13, 1.10, -1.6), (15, 1.08, -2.8), (18, 1.02, -5.0), (21, 0.95, -8.0))
_u0 = Ob._uho


def _uho(sd):
    """Ухо прижато к голове и чуть меньше."""
    V = _u0(sd).copy()
    V[..., 0] = sd * (np.abs(V[..., 0]) - 80) * 0.90 + sd * 73.0
    V[..., 1] = 11 + (V[..., 1] - 14) * 0.92
    V[..., 2] *= 0.8
    return V


Ob._uho = _uho


def init():
    if "готово" in _U:
        return
    f01.init()
    g = Geo()  # столик первой части: фиолетовый лак, светящаяся кромка
    g.lathe([(0, ZT - 0.030), (RT - 0.005, ZT - 0.030), (RT, ZT - 0.024), (RT, ZT - 0.006), (RT - 0.006, ZT), (0, ZT)], B.BARV, T_(ST[0], ST[1], 0), 96, 50)
    g.lathe([(RT + 0.0005, ZT - 0.020), (RT + 0.0025, ZT - 0.015), (RT + 0.0005, ZT - 0.010)], K.ROZ, T_(ST[0], ST[1], 0), 96, 60)
    g.lathe([(0.030, FL), (0.030, ZT - 0.03)], B.HROM, T_(ST[0], ST[1], 0), 24, 60)
    _U["стол"] = g.done()
    g = Geo()  # сидит: бёдра на диване, колени под столом, ботинки на полу
    N11.sidit(g, SUK, z=0.525, kn=(0.150, -0.420, 0.530), st=(0.165, -0.455), y0=-0.02, sm=0.05)
    _U["ноги"] = g.done()
    TS = Ob.MAT["ty"]["tkan"]
    g = Geo()
    tf = N11.tufla
    N11.tufla = lambda g_, M_, m_: tf(g_, M_, m_, krug=True)  # ботинки видно и сзади: пятка круглая

    def taz(u, w_):  # полы пиджака до пуфа
        r_ = np.sin(pi * np.clip(u, 0.02, 0.98)) ** 0.42
        return 0.192 * r_ * np.cos(2 * pi * w_), 0.020 + 0.138 * r_ * np.sin(2 * pi * w_), 0.445 + 0.26 * u

    N11.grid(g, taz, 24, 48, TS, None, None)
    N11.sidit(g, TS, z=0.552, kn=(0.140, -0.400, 0.530), st=(0.150, -0.430), y0=-0.045, sm=0.04)
    N11.tufla = tf
    ug_ = math.degrees(math.atan2(MF[0], -MF[1]))
    _U["ноги2"] = g.done()
    _U["М2"] = T_(MX[0] - 0.060 * MF[0], MX[1] - 0.060 * MF[1], FL) @ R_("z", ug_)
    g = Geo()  # круглый пуф под ним
    g.lathe([(0, 0.02), (0.225, 0.02), (0.245, 0.05), (0.250, 0.26), (0.246, 0.40), (0.225, 0.440), (0.150, 0.452), (0, 0.452)], KOZHA_, T_(MX[0] - 0.075 * MF[0], MX[1] - 0.075 * MF[1], FL), 72, 50)
    _U["пуф"] = g.done()
    _U["готово"] = 1


MX = np.array([0.300, -0.650])  # где сидит Макс: тот же столик, напротив Вадима
MF = un(np.array([0.045 - MX[0], 0.535 - MX[1], 0.0]))


def maks(t):
    """Ты со спины: тёмные короткие волосы, тёмный костюм, левая рука на том же столе. Лица не видно."""
    vz = io_(t, VZG + 0.10, VZG + 0.55)
    nk = np.array([MX[0], MX[1], 5.372 + 0.0035 * sin(2.1 * t + 1.2)])
    m = Obem("ty", nk, dict(look=0, lookY=0, open=0.4, mouth="line", tag=0), fwd=MF, lean=9 - 1.5 * vz, roll=-1.2, yaw=2, nod=9 - 5 * vz, tilt=-2.0)
    W1, lk = np.array([0.060, -0.330, ZT + 0.042]), (-0.12, -0.90, -0.70)
    ku = un(np.array([-0.1, 0.95, -0.06]))
    for i in range(2):
        a = m._ruka(1, W1, [("lezh", 1.0)], ku, un(np.array([0.0, 0.05, 1.0])), None, lk, 0.95, (0.0595, 0.0530, 0.0430))
        ku = un(un((a["W"] - a["E"]) * [1, 1, 0.0]) + [0, 0, -0.06])
    m.ruka(1, W1, [("lezh", 1.0)], ku, un(np.array([0.0, 0.05, 1.0])), None, lk)
    m.ruka(-1, (0.330, -0.335, ZT + 0.040), [("lezh", 1.0)], un(np.array([-0.60, 0.78, -0.06])), un(np.array([0.0, 0.05, 1.0])), ZT, (0.80, -0.45, -0.55))
    return m


def spina(m):
    """Макса видно только сзади: вместо рисунка лица и лацканов ровные краски, затылок с прядями, шов на спине."""
    niz_, Ob.NIZ_SHEI = Ob.NIZ_SHEI, ()
    D = [list(q) for q in m.detali()]
    Ob.NIZ_SHEI = niz_
    Mt = Ob.MAT["ty"]
    for i, q in enumerate(D[: len(D) - 3 * len(m.arms)]):
        q[2] = np.full_like(q[2], -1.0)
    Hi = np.linalg.inv(m.H)
    for q, shir in ((D[0], 150 * Ob.GUST + 1), (D[1], 81)):
        P = q[0] @ Hi[:3, :3].T + Hi[:3, 3]  # x вправо, y вниз, z вперёд
        T = q[3]
        c = P[T].mean(1)
        zad = c[:, 2] < 6
        niz = np.where(zad, 47 - 0.0022 * c[:, 0] ** 2, 6.0)  # край волос на затылке ниже посередине
        vol = c[:, 1] < niz
        if q is D[0]:
            vol = (q[4] == Mt["volos"]) | ((c[:, 2] < 34) & (c[:, 1] < 2)) | (c[:, 1] < -92)
        q[4] = np.where(vol, Mt["volos"], Mt["kist"])
        if q is D[1]:
            G_ = P.reshape(-1, shir, 3)[:: Ob.GUST]  # пряди тоньше, чем шаг сетки: по окружности точек вчетверо больше
            G_ = np.stack([cv2.resize(G_[..., j].astype("f4"), (321, len(G_)), interpolation=cv2.INTER_LINEAR) for j in range(3)], -1).astype("f8")
            kj = Ob._s(0, 26, np.minimum(np.arange(321), 320 - np.arange(321)))[None, :, None]  # у ушей край остаётся на месте, чтобы не было щели с лицом
            G_ = G_ * (1 - kj) + kj * np.stack([cv2.GaussianBlur(G_[..., j], (0, 0), 3, borderType=cv2.BORDER_REPLICATE) for j in range(3)], -1)
            fi = np.arctan2(G_[..., 0], -G_[..., 2] + 1e-6)
            y = G_[..., 1]
            kr_ = 47 - 0.0022 * G_[..., 0] ** 2
            e = Ob._s(-116, -70, y) * (1 - Ob._s(-10, 0, y - kr_))
            u_ = 15 * fi + 1.4 * np.sin(0.035 * y + 2 * fi) + 0.5 * np.sin(5 * fi)
            pr = 0.75 * np.cos(u_) + 0.45 * np.cos(2.3 * u_ + 0.03 * y)
            G_ = G_ + un_(G_ * [1, 0.2, 1]) * (e * pr + 2.6 * (1 - Ob._s(-20, 1, y - kr_)))[..., None] * kj
            n = Ob._norm(G_, False)
            if n[60, 160] @ [0, 0, -1] < 0:
                n = -n
            q[0] = G_.reshape(-1, 3) @ m.H[:3, :3].T + m.H[:3, 3]
            n = n.reshape(-1, 3) @ np.linalg.inv(m.H[:3, :3])
            q[1] = n / np.linalg.norm(n, axis=1, keepdims=True)
            q[2] = np.full((len(q[0]), 2), -1.0)
            q[3] = Ob._setka(len(G_), 321)
            cc = G_.reshape(-1, 3)[q[3]].mean(1)
            q[4] = np.where(cc[:, 1] < 47 - 0.0022 * cc[:, 0] ** 2, Mt["volos"], Mt["kist"])

    def polozh(P, mat, zam=False):  # кусок в единицах костюма
        n = Ob._norm(P, zam)
        c = P.reshape(-1, 3).mean(0)
        if ((P - c) * n).sum(-1).mean() < 0:
            n = -n
        D.insert(8, [P.reshape(-1, 3) @ m.B[:3, :3].T + m.B[:3, 3], un_(n.reshape(-1, 3) @ m.B[:3, :3].T), np.full((P.shape[0] * P.shape[1], 2), -1.0), Ob._setka(P.shape[0], P.shape[1], zam), np.full(len(Ob._setka(P.shape[0], P.shape[1], zam)), mat)])

    a_ = np.linspace(pi / 2 - 0.25, 3 * pi / 2 + 0.25, 80)  # воротник пиджака: поверх рубашечного, сзади ниже
    S_, C_ = np.sin(a_), np.cos(a_)
    zd = np.clip(-C_, 0, 1)
    pf = [(6.7, 7.9, 2.6, 2.6), (7.0, 8.4, 1.8, 1.7), (7.7, 9.2, 1.5, 1.5), (8.6, 9.9, 2.4, 1.9), (9.8, 10.7, 5.2, 2.7), (10.9, 11.1, 7.8, 3.6), (11.0, 10.9, 8.3, 4.0), (10.6, 9.9, 8.2, 4.4)]
    P = np.stack([np.stack([ax * S_, ys_ + (yz - ys_) * zd, az * C_ - 0.4], -1) for ax, az, yz, ys_ in pf])
    P = np.stack([cv2.resize(P[..., j].astype("f4"), (80, 40), interpolation=cv2.INTER_LINEAR) for j in range(3)], -1).astype("f8")
    polozh(P, Mt["tkan"])
    Pb = m.detali()[7][0] @ np.linalg.inv(m.B)[:3, :3].T + np.linalg.inv(m.B)[:3, 3]
    sh_ = Pb.reshape(-1, 61, 3)[:, 30][60:]  # средний шов спины
    u_ = np.linspace(0, 2 * pi, 8, endpoint=False)
    polozh(np.stack([np.stack([sh_[:, 0] + 0.16 * np.cos(q), sh_[:, 1], sh_[:, 2] - 0.02 + 0.13 * np.sin(q)], -1) for q in u_], 1), SHOV, True)
    return D


un_ = lambda q: q / np.maximum(np.linalg.norm(q, axis=-1, keepdims=True), 1e-9)


def ogib(t):
    """Насколько сильно он качает стакан: плавно начинает и отпускает."""
    return io_(t, 0.05, 0.45) * (1 - io_(t, 2.55, 3.25))


FAZA = lambda t: 2 * pi * (t / 1.02 + 0.08)  # круг примерно за секунду


def kacha(t):
    """Стакан наклонён и катится по кругу на краю дна: стол под ним не пустеет, над столом он не висит."""
    th = math.radians(7.5) * ogib(t)
    f = FAZA(t)
    o = np.array([-sin(f), cos(f), 0.0])
    c_, s_ = cos(th), sin(th)
    Kx = np.array([[0, -o[2], o[1]], [o[2], 0, -o[0]], [-o[1], o[0], 0]])
    M = np.eye(4)
    M[:3, :3] = np.eye(3) + s_ * Kx + (1 - c_) * Kx @ Kx
    M[:3, 3] = [SG[0] - 0.004 * ogib(t) * cos(f), SG[1] - 0.004 * ogib(t) * sin(f), ZT + GR[1] * s_]
    return M


def naklon(t):
    """Уклон поверхности напитка в мире: волна бежит за стаканом с отставанием, а когда рука замирает, ещё немного качается."""
    f = FAZA(t) - 1.05
    a = 0.150 * ogib(t - 0.06)
    q = max(0.0, t - 2.95)
    return np.array([a * cos(f), a * sin(f)]) + (0.045 * exp(-3.0 * q) * sin(13 * q) * np.array([0.8, 0.5]) if q > 0 else 0)


def hvat(ug=-12, df=0.088, db=0.064, hw=0.050):
    a = math.radians(ug)
    f = un(np.array([-math.sin(a), -math.cos(a), -0.04]))
    b = un(np.array([f[1], -f[0], 0.06]))
    b = un(b - f * (b @ f))
    return f, b, np.array([SG[0], SG[1], ZT + hw]) - f * df + b * db


def vadim(t):
    vz = io_(t, VZG - 0.06, VZG + 0.24)
    mrg = gorb(t, VZG - 0.09, VZG + 0.10) + gorb(t, 2.86, 3.02)
    vzd = 0.0035 * sin(2.3 * t)
    nk = np.array([0.060 + 0.004 * sin(1.3 * t), 0.535, 5.366 + 0.006 * vz + vzd])
    P = dict(look=-0.25 * (1 - vz), lookY=0.80 * (1 - vz) + 0.08, open=(0.34 + 0.10 * vz) * (1 - 0.94 * min(1, mrg)), mouth="line", bi=-0.34, bo=0.16, by=-0.05, tag=0)
    m = Obem("vadim", nk, P, lean=8 - 1.5 * vz, roll=1.6, yaw=-9 + 6 * vz, nod=15 * (1 - vz) + 4, tilt=3.5 - 1.5 * vz + 0.8 * sin(1.1 * t), L=(-0.55, -0.40, 0.73))
    f, b, W = hvat()
    D = kacha(t) @ T_(-SG[0], -SG[1], -ZT)  # кисть держит стакан и ходит вместе с ним
    f, b, W = D[:3, :3] @ f, D[:3, :3] @ b, (D @ np.r_[W, 1])[:3]
    m.ruka(-1, W, [("стакан2", 1.0)], f, b, None, (-0.42, 0.95, -0.55))
    W1 = (0.200, 0.165, ZT + 0.040)  # левая: предплечье лежит на столе, кисть его продолжает, запястье прямое
    ku, lk = un(np.array([-0.62, -0.78, -0.06])), (0.70, 0.55, -0.60)
    for i in range(2):
        a = m._ruka(1, W1, [("lezh", 1.0)], ku, un(np.array([0.0, -0.05, 1.0])), ZT, lk, 0.95, (0.0595, 0.0530, 0.0430))
        pr = un((a["W"] - a["E"]) * [1, 1, 0.0])
        ku = un(0.86 * pr + 0.14 * np.array([-0.75, -0.66, 0.0]) + [0, 0, -0.06])
    m.ruka(1, W1, [("lezh", 1.0)], ku, un(np.array([0.0, -0.05, 1.0])), ZT, lk)
    return m


# ------------------------------------------------------------ стакан: рисуется по настоящей проекции, напиток прозрачный
def krug(w, M, r, z, n=72, dx=0.0, dy=0.0, zerk=False):
    """Окружность стакана на экране: M — где стоит стакан, z — высота (число или своя для каждой точки), zerk — её отражение в столе."""
    a = np.linspace(0, 2 * pi, n, endpoint=False)
    P = np.stack([r * np.cos(a), r * np.sin(a), np.zeros(n) + z], 1) @ M[:3, :3].T + M[:3, 3] + [dx, dy, 0]
    if zerk:
        P[:, 2] = 2 * ZT - P[:, 2]
    c = (P - w.E) @ w.R.T
    return np.stack([w.W / 2 + w.F * c[:, 0] / c[:, 2], w.H / 2 - w.F * c[:, 1] / c[:, 2]], 1), a, c[:, 2]


def obol(*A):
    h = cv2.convexHull(np.concatenate(A).astype("f4"))[:, 0]
    p = skia.Path()
    p.moveTo(*map(float, h[0]))
    for q in h[1:]:
        p.lineTo(*map(float, q))
    p.close()
    return p


def krugP(P):
    p = skia.Path()
    p.moveTo(*map(float, P[0]))
    for q in P[1:]:
        p.lineTo(*map(float, q))
    p.close()
    return p


def rad(z):
    return GR[1] + (GR[0] - GR[1]) * z / GR[2]


class Stakan(go.Layer):
    """Стакан поверх готовой сцены: сквозь него видно то, что за ним, напиток красит и переворачивает фон, пальцы спереди остаются сверху."""

    def __init__(s, v, M, t, pal=None, uk=(0.0, 0.0), stol=None, **k):
        super().__init__(pal, clip=(), **k)
        s.v, s.M, s.t, s.pal, s.uk, s.stol = v, M, t, pal, uk, stol  # stol = (x, y, радиус): отражение и пятно света не выходят за край стола

    def ur(s, x, y):
        """Высота поверхности напитка в осях стакана."""
        n = s.M[:3, :3].T @ np.array([-s.uk[0], -s.uk[1], 1.0])
        return UR - (n[0] * x + n[1] * y) / n[2]

    def svoy(s, comp, mk, W_, H_, jit, sj, MT, FL_, k, full):
        w, M, t = cam(s.v), s.M, s.t
        C = M[:3, 3]
        Mf = T_(C[0], C[1], ZT)
        bylo = comp.copy()
        vz = w.E - C
        fr = math.atan2(vz[1], vz[0])  # с этой стороны на стакан смотрят
        T0, a, _ = krug(w, M, GR[0], GR[2])  # край снаружи
        T1 = krug(w, M, GR[0] - 0.0026, GR[2])[0]
        D0 = krug(w, M, GR[1], 0.0006)[0]
        D1 = krug(w, M, rad(GR[3]) - 0.0024, GR[3])[0]  # дно внутри
        a_u = np.linspace(0, 2 * pi, 72, endpoint=False)
        zu = s.ur(rad(UR) * np.cos(a_u), rad(UR) * np.sin(a_u))
        S1 = krug(w, M, rad(zu) - 0.0024, zu)[0]  # поверхность напитка
        S2 = krug(w, M, rad(zu) - 0.0024, zu - 0.0022)[0]
        body, voda, dno = obol(T0, D0), obol(S1, D1), obol(D1, D0)
        per = np.cos(a - fr) > 0  # передняя половина окружности
        x0, x1 = float(D0[:, 0].min()), float(D0[:, 0].max())
        X0, X1 = float(T0[:, 0].min()), float(T0[:, 0].max())
        Y0, Y1 = float(T0[:, 1].min()), float(D0[:, 1].max())
        U = (X1 - X0) / 100.0  # сотая доля ширины стакана: в ней все линии
        ys = float(S1[:, 1].mean())
        # фон сквозь напиток: перевёрнут слева направо, сжат и мягче
        i0, i1, j0, j1 = [int(q * k) for q in (X0 - 60 * U, X1 + 60 * U, Y0, Y1 + 2 * U)]
        i0, j0, i1, j1 = max(i0, 0), max(j0, 0), min(i1, W_), min(j1, H_)
        if i1 - i0 < 4 or j1 - j0 < 4:  # стакан за краем кадра
            return
        kus = np.ascontiguousarray(comp[j0:j1, i0:i1, :3][:, ::-1])
        kus = cv2.GaussianBlur(kus, (0, 0), max(0.6, 2.2 * U * k))
        cx = (X0 + X1) / 2 * k - i0
        yy, xx = np.mgrid[0 : j1 - j0, 0 : i1 - i0].astype("f4")
        h_ = kus.shape[1]
        fon = cv2.remap(kus, h_ - 1 - (cx + (xx - cx) * -1.5), yy, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE).astype("f4")
        lum_ = (fon @ np.array([0.11, 0.55, 0.34], "f4"))[..., None] / 255.0
        # янтарь: густой у краёв, светится ниже середины, где собирается свет
        u = np.clip((xx / k + i0 / k - (X0 + X1) / 2) / ((X1 - X0) / 2), -1, 1)[..., None]
        q = np.clip((yy / k + j0 / k - ys) / max(Y1 - ys, 1), -0.2, 1)[..., None]
        gust = np.array([[[16, 62, 150]]], "f4") * (1 - 0.40 * np.abs(u) ** 3)
        svet = np.array([[[88, 186, 255]]], "f4")
        w1 = np.exp(-(((u - 0.30) / 0.42) ** 2) - (((q - 0.60) / 0.34) ** 2))
        w2 = 0.42 * np.exp(-(((u + 0.45) / 0.25) ** 2) - (((q - 0.35) / 0.45) ** 2))
        amb = gust * (0.80 + 0.95 * lum_) * (1.12 - 0.35 * np.clip(q, 0, 1)) + 26 * lum_
        amb = amb + (svet - amb) * np.clip(0.80 * w1 + w2, 0, 0.86)
        zhid = np.zeros((H_, W_, 4), "u1")
        zhid[j0:j1, i0:i1, :3] = np.clip(amb, 0, 255)
        zhid[..., 3] = 255
        im_ = skia.Image.fromarray(zhid, colorType=skia.kBGRA_8888_ColorType)
        g_, comp[..., 3] = comp[..., 3].copy(), 255
        sf = skia.Surface(comp, colorType=skia.kBGRA_8888_ColorType)
        c = sf.getCanvas()
        c.scale(k, k)
        P_ = lambda col, al=1.0, w=None, blur=None: pt(col, al, w=w, blur=blur) if w else pt(col, al, blur=blur)

        def duga(P, m, col, al, w_, blur=None):
            """Дуга окружности: там, где m; на концах сходит на нет."""
            i = np.flatnonzero(m)
            if not len(i):
                return
            r = np.flatnonzero(np.diff(i) > 1)
            if len(r):
                i = np.r_[i[r[0] + 1 :], i[: r[0] + 1]]
            c.drawPath(put_(P[i]), pt(col, al, w=w_, blur=blur))

        # отражение стакана в лаке: тот же стакан вниз головой, бледнее
        Z0 = lambda r_, z: krug(w, M, r_, z, zerk=True)[0]
        c.save(), c.clipPath(body, skia.ClipOp.kDifference, True)
        if s.stol:
            c.clipPath(krugP(krug(w, T_(s.stol[0], s.stol[1], ZT), s.stol[2], 0.0)[0]), True)
        c.drawPath(obol(Z0(GR[0], GR[2]), Z0(GR[1], 0)), pt("8f86e0", 0.10, blur=0.8 * U))
        c.drawPath(obol(Z0(rad(zu) - 0.002, zu), Z0(rad(GR[3]) - 0.002, GR[3])), pt("d07a34", 0.34, blur=1.6 * U))
        c.drawPath(krugP(Z0(rad(zu) - 0.002, zu)), pt("ffc070", 0.22, blur=1.2 * U))
        duga(Z0(GR[0], GR[2]), per, "e6e0ff", 0.30, 1.4 * U, 0.7 * U), duga(Z0(GR[0], GR[2]), ~per, "e6e0ff", 0.18, 1.2 * U, 0.7 * U)
        # тень уходит от лампы вправо и вглубь, в ней пятно света, прошедшего сквозь напиток
        ten = obol(krug(w, Mf, 0.041, 0.0)[0], krug(w, Mf, 0.043, 0.0, dx=0.062, dy=0.034)[0])
        c.drawPath(ten, pt("0a0420", 0.50, blur=1.8 * U))
        c.drawPath(obol(krug(w, Mf, 0.030, 0.0, dx=0.012, dy=0.006)[0], krug(w, Mf, 0.024, 0.0, dx=0.064, dy=0.032)[0]), pt("e07a2a", 0.42, blur=2.6 * U))
        c.drawPath(krugP(krug(w, Mf, 0.017, 0.0, dx=0.060, dy=0.028)[0]), pt("ffb75c", 0.42, blur=2.4 * U))
        Q_, a_, _ = krug(w, Mf, 0.025, 0.0, dx=0.060, dy=0.030)  # яркая дуга там, где лучи сходятся
        duga(Q_, np.cos(a_ - 0.35) > 0.35, "ffe2a0", 0.75, 1.5 * U, 0.7 * U)
        c.restore()
        # стекло целиком: чуть холоднее и светлее того, что за ним
        c.drawPath(body, pt("b8c4ff", 0.13))
        # задний край видно сквозь стакан
        duga(T1, ~per, "e6ecff", 0.75, 1.1 * U), duga(T0, ~per, "8d96d8", 0.55, 0.9 * U)
        # толстое дно: стекло, в нём кольцами напиток и свет
        c.save(), c.clipPath(dno, True)
        c.drawPath(dno, pt("6a56b0", 0.60))
        for q_, r_, col, al, w_ in ((0.90, 0.985, "f0a048", 0.95, 3.2), (0.62, 0.95, "7a3410", 0.70, 2.2), (0.42, 0.93, "ffcf7c", 0.90, 2.0), (0.22, 0.90, "3a2270", 0.55, 1.8)):
            Q_ = krug(w, M, rad(GR[3] * q_) * r_, GR[3] * q_)[0]
            duga(Q_, per, col, al, w_ * U, 0.45 * U)
        c.restore()
        # напиток
        c.save(), c.clipPath(voda, True)
        c.scale(1 / k, 1 / k)
        c.drawImage(im_, 0, 0)
        c.restore()
        # лёд: кубики со скруглёнными рёбрами, нижняя часть в напитке
        kub = ((-0.0150, -0.006, UR - 0.004, 24, 13, 0.0215), (0.0140, 0.012, UR - 0.007, 58, -16, 0.0205))
        pv0 = 0.55 * ogib(t) * (FAZA(t) - FAZA(0.05)) + 0.25 * t
        dal = lambda q: (q[1][0] * cos(pv0) - q[1][1] * sin(pv0)) * vz[0] + (q[1][0] * sin(pv0) + q[1][1] * cos(pv0)) * vz[1]
        for i, (x, y, z, az, na, r) in sorted(enumerate(kub), key=dal):
            pv = 0.55 * ogib(t) * (FAZA(t) - FAZA(0.05)) + 0.25 * t  # лёд несёт по кругу вслед за напитком, медленнее
            x, y = x * cos(pv) - y * sin(pv), x * sin(pv) + y * cos(pv)
            x, y = x - 0.012 * s.uk[0], y - 0.012 * s.uk[1]
            Ml = M @ T_(x, y, z - UR + s.ur(x, y) + 0.0010 * sin(9 * t + 2 * i)) @ R_("z", az + math.degrees(pv)) @ R_("x", na + 60 * s.uk[1])
            r = r / 2
            for ax in (0, 1, 2):
                for sg in (-1, 1):
                    n_ = np.zeros(3)
                    n_[ax] = sg
                    nw = Ml[:3, :3] @ n_
                    ce = (Ml @ np.r_[n_ * r, 1])[:3]
                    if nw @ (w.E - ce) <= 0:
                        continue
                    b1, b2 = [q_ for q_ in (0, 1, 2) if q_ != ax]
                    Q = []
                    for th in np.linspace(0, 2 * pi, 40, endpoint=False):  # квадрат с мягкими углами
                        cs, sn = cos(th), sin(th)
                        l_ = (abs(cs) ** 6 + abs(sn) ** 6) ** (-1 / 6)
                        p = n_ * r
                        p[b1], p[b2] = r * 0.985 * l_ * cs, r * 0.985 * l_ * sn
                        Q.append((Ml @ np.r_[p, 1])[:3])
                    Q = np.array(Q)
                    cc = (Q - w.E) @ w.R.T
                    Q2 = np.stack([w.W / 2 + w.F * cc[:, 0] / cc[:, 2], w.H / 2 - w.F * cc[:, 1] / cc[:, 2]], 1)
                    p = krugP(Q2)
                    verh = nw[2] > 0.6
                    lev = nw[0] < 0
                    c.save(), c.clipPath(obol(T1, D1), True)
                    c.drawPath(p, pt("fbf6ff" if verh else "d9d2ff" if lev else "a99be6", 0.80 if verh else 0.62))
                    m_ = Q2.mean(0)
                    c.drawPath(krugP(m_ + (Q2 - m_) * 0.62), pt("ffffff" if verh else "efeaff", 0.35, blur=1.6 * U))
                    c.drawPath(p, pt("ffffff", 0.80 if verh else 0.42, w=0.75 * U))
                    c.restore()
        # то, что ниже поверхности, закрыто напитком: лёд сквозь него янтарный
        nizh = skia.Op(voda, krugP(S1), skia.PathOp.kDifference_PathOp)
        c.save(), c.clipPath(nizh, True)
        c.scale(1 / k, 1 / k)
        c.drawImage(im_, 0, 0, skia.SamplingOptions(), skia.Paint(Alphaf=0.70))
        c.restore()
        # поверхность: светлее толщи, по стеклу тонкий светлый валик
        c.save(), c.clipPath(krugP(S1), True)
        c.drawPath(krugP(S1), pt("ffc872", 0.24))
        c.drawPath(ell((X0 + X1) / 2 + 16 * U, float(S1[:, 1].min()) + 3 * U, 22 * U, 2.6 * U), pt("ff9ce0", 0.50, blur=1.6 * U))
        c.restore()
        duga(S2, per, "4a1c0c", 0.55, 1.3 * U, 0.5 * U), duga(S1, per, "ffe9b4", 0.95, 1.15 * U), duga(S1, ~per, "ffd48c", 0.60, 0.8 * U)
        c.save(), c.clipPath(nizh, True)  # свет собирается у дна дугой
        duga(krug(w, M, rad(GR[3]) - 0.004, GR[3] + 0.004)[0], per, "ffe7a8", 0.80, 1.8 * U, 0.8 * U)
        c.restore()
        # края стакана темнее середины, по ним тонкий свет
        c.save(), c.clipPath(body, True)
        for s_, col in ((-1, "ff8ad4"), (1, "86dcff")):
            A = [krug(w, M, rad(z), z)[0] for z in (0.004, 0.030, 0.060, GR[2])]
            K_ = np.array([q_[(s_ * q_[:, 0]).argmax()] for q_ in A])
            c.drawPath(put_(K_ - [s_ * 1.6 * U, 0]), pt("1a0c34", 0.55, w=2.2 * U, blur=0.9 * U)), c.drawPath(put_(K_ - [s_ * 0.5 * U, 0]), pt(col, 0.90, w=1.1 * U))
        # длинные блики по стенке: слева широкий, справа узкий
        for f0, f1, z0, z1, col, al in ((-0.66, -0.50, 0.016, 0.084, "ffffff", 0.46), (-0.44, -0.40, 0.020, 0.080, "ffffff", 0.34), (0.70, 0.78, 0.018, 0.082, "bfe8ff", 0.42)):
            def tk(f_, z):
                R_v = rad(z)
                p = C + M[:3, :3] @ (np.array([0, 0, z]) + R_v * (f_ * np.array([w.R[0][0], w.R[0][1], 0]) + math.sqrt(1 - f_ * f_) * np.array([cos(fr), sin(fr), 0])))
                q_ = w.R @ (p - w.E)
                return (w.W / 2 + w.F * q_[0] / q_[2], w.H / 2 - w.F * q_[1] / q_[2])
            Z_ = np.linspace(z0, z1, 12)
            c.drawPath(krugP(np.array([tk(f0, z) for z in Z_] + [tk(f1, z) for z in Z_[::-1]])), pt(col, al, blur=0.35 * U))
        c.restore()
        # передний край и низ
        duga(D0, per, "e8ecff", 0.75, 1.0 * U), duga(T1, per, "7a74c0", 0.60, 0.9 * U), duga(T0, per, "ffffff", 0.98, 1.7 * U)
        sf.flushAndSubmit()
        comp[..., 3] = g_
        # пальцы, которые лежат на стекле спереди, возвращаются поверх стакана
        zak = np.zeros((H_, W_), bool)
        if s.pal is not None:
            cf = go.go4.clipmask([(0, 0), (w.W, 0), (w.W, w.H), (0, w.H)], 0, 0, W_, H_, k)
            _, mid = go.go4.one(s.pal, W_, H_, jit, sj, MT, FL_, "пал", s.S, full, 0, k, cm=cf, lut=np.zeros(len(go.MATS) + 1, "u1"))
            zak = mid > 0
        if mk is not None:
            zak = zak | (mk < 2)
        comp[zak] = bylo[zak]


class StolR(Stol):
    """Отражение в столе, но не поверх рук: где стол закрыт рукой, картинка остаётся прежней."""

    def __init__(s, r, clip, a, ruki, **k):
        super().__init__(r, clip, a, **k)
        s.ruki = ruki

    def svoy(s, comp, mk, W_, H_, jit, sj, MT, FL_, k, full):
        g4 = go.go4
        cf = g4.clipmask(s.clip, 0, 0, W_, H_, k)
        _, mid = g4.one(s.ruki, W_, H_, jit, sj, MT, FL_, "руки", s.S, full, 0, k, cm=cf, lut=np.zeros(len(go.MATS) + 1, "u1"))
        q = np.where(mid > 0, 0, full if mk is None else mk).astype("u1")
        super().svoy(comp, q, W_, H_, jit, sj, MT, FL_, k, full)


class Bliz(go.Layer):
    """То, что у самой камеры: не в фокусе, край мягкий."""

    def __init__(s, r, soft, **k):
        super().__init__(r, clip=(), pop=range(1, len(go.MATS) + 1), **k)
        s.soft = soft

    def svoy(s, comp, mk, W_, H_, jit, sj, MT, FL_, k, full):
        im, mid = go.go4.one(s.r, W_, H_, jit, sj, MT, FL_, s.key, s.S, full, s.line, k, lut=np.ones(len(go.MATS) + 1, "u1"))
        a = (mid > 0).astype("f4")
        q = s.soft * k
        c = cv2.GaussianBlur(im[..., :3].astype("f4") * a[..., None], (0, 0), q)
        a = cv2.GaussianBlur(a, (0, 0), q)[..., None]
        comp[..., :3] = np.clip(comp[..., :3] * (1 - a) + c, 0, 255).astype("u1")


def pered(m, C, E):
    """Грани кисти, которые ближе к нам, чем ось стакана: они поверх стекла."""
    a = m.arms[0]
    X = Kucha()
    d = np.array([E[0] - C[0], E[1] - C[1]])
    d /= np.linalg.norm(d)
    ce = a["V"][a["T"]].mean(1)
    ok = (ce[:, :2] - C[:2]) @ d > 0.0
    T = np.ascontiguousarray(a["T"][ok]).astype("i4")
    X.add(dict(V=a["V"], N=a["N"], U=np.zeros((len(a["V"]), 2)), T=T, G=np.full(len(T), STK2, "i4")))
    return X


def kam(t):
    if t < STEK:
        k = io_(t, 0.0, STEK + 0.4)
        E = np.array([-0.400 + 0.03 * k, -2.050 + 0.12 * k, 5.800 - 0.02 * k])
        return E, np.array([0.105, 0.060, 5.115]), 29.6 - 0.9 * k, 0.6 * k
    if t < LICO:
        k = cl((t - STEK) / (LICO - STEK))
        p = np.array([SG[0], SG[1], ZT + 0.045])
        return p + np.array([0.105 - 0.05 * k, -0.560 + 0.05 * k, 0.215 - 0.02 * k]), p + np.array([0.012, 0, -0.022]), 24.0, -2.0 + 1.5 * k
    k = cl((t - LICO) / (DUR - LICO))
    return np.array([0.090 + 0.02 * k, -1.720 + 0.10 * k, 5.600]), np.array([0.115, 0.480, 5.330 + 0.006 * k]), 15.6 - 0.5 * k, -0.6 * k


def zal_(t, v, soft):
    if t < STEK:  # камера стоит сбоку: зал повёрнут так, чтобы экран «ВУДУ» остался над Вадимом
        u, E_ = math.radians(10.5), np.asarray(v[0], "f8")
        d = np.asarray(v[1], "f8") - E_
        v = (E_, E_ + np.array([d[0] * cos(u) - d[1] * sin(u), d[0] * sin(u) + d[1] * cos(u), d[2]]), *v[2:])
    H_ = Heap()
    K.zal(H_, t, v[0], 0.0, 1)
    return Far((K._K["pl"], H_, v, ((0, 14, 2), 16.0)), soft=soft, dim=0.95, over=(lambda f: lambda c: f(c))(K.luchi(v, t, 0.0, 0.7, True)))


def s(t):
    init()
    v = kam(t)
    tq = math.floor(t * 30 + 1e-6) / 30  # человек и стакан собираются раз на кадр, камера и зал — на каждый проход
    m = odin(("у1", tq), lambda: vadim(tq))
    pl = Ob.holst(_D["пл"])
    pl.L = np.array([-0.55, -0.40, 0.73])
    Ob.holst_kadr(("у1", tq), m)
    Zh.vkl((Ob.MAT["vadim"]["kozha"],), Zh.pyatna(m)[:6], (Ob.MAT["vadim"]["kist"],))

    def lampy(X):
        X.light((-0.62, -0.42, 5.95), "ffb4dc", 1.7, 0.50), X.light((0.80, 0.05, 5.80), "7cd0ff", 1.5, 0.60), X.light((0.15, -0.85, 5.75), "ffe6d0", 1.6, 0.66)
        return X

    m2 = odin(("у1м", tq), lambda: maks(tq))
    sp = odin(("у1сп", tq), lambda: spina(m2))

    def maks_v(X):
        for V_, N_, u_, T__, G_ in sp:
            X.add(dict(V=V_, N=N_, U=u_, T=T__, G=G_))
        return X.add(_U["ноги2"], _U["М2"]).add(_U["пуф"])

    X = Kucha()
    if t < STEK:
        maks_v(X)
    X.add(_U["стол"]).add(_F["зал"]).add(_U["ноги"], T_(0.060, 0.600, FL))
    m.v_scenu(X)
    lampy(X)
    Z = Kucha()
    m.v_scenu(Z)
    lampy(Z)
    Z.add(_F["зал"])
    Z = zerkalo(Z)
    w = cam(v)
    ob = [tuple(q) for q in krug(w, T_(ST[0], ST[1], ZT), RT - 0.007, 0.0, 90)[0]]
    kino.look(vin=0.32, con=0.18, sat=1.08, bloom=0.14)
    c_ = ((0, 0.3, 5.1), 1.05)
    A = Kucha()
    for V_, N_, u_, T__, G_ in m.detali()[-3 * len(m.arms) :]:
        A.add(dict(V=V_, N=N_, U=u_, T=T__, G=G_))
    if t < STEK:
        maks_v(A)
    lampy(A)
    M = kacha(tq)
    L_ = [zal_(t, v, 5.0 if t < STEK else 14.0 if t < LICO else 8.0), Near((pl, X, v, c_), line=0.006, key=131), StolR((pl, Z, v, ((0, 0.3, 4.8), 1.05)), ob, 0.42, (pl, A, v, c_), line=0, key=132), Stakan(v, M, tq, (pl, pered(m, M[:3, 3], w.E), v, c_), naklon(tq))]
    if t >= LICO:  # «напротив тебя»: смотрим через плечо Макса
        Y = lampy(maks_v(Kucha()))
        L_.append(Bliz((pl, Y, v, c_), 7.0, line=0.006, key=134))
    return L_


s.build = init
SHOTS = [(s, 0.0, None)]
TITLES = []
top = lambda c, t: None

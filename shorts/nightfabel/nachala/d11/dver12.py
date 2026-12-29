"""«Девушку»: она уходит по подъезду с жёлтым рюкзаком, дверь твоей тёмной квартиры захлопывается перед тобой."""
from u02 import *
import u02, copy, yulya11 as YU, nogi11 as N11, bolnitsa11 as BO
from u01 import _D

T3, HLOP, T4 = 4.16, 4.76, 5.02
_V = {}
W_ = "yulya"
DER = mat2("a8684c", "74402c", "301614", "140a0c", "ffd8a8", "90543c", hard=0, hiw=0.45, line=0.30)
DERT = mat2("7c4834", "502a20", "200e0e", "0e0708", "f0b888", "643828", hard=0, hiw=0.30, line=0.30)
OBOI = mat2("3c4c80", "26325c", "10162e", "080a18", "8ca4e0", "304070", hard=0, hiw=0.05, line=0.20)
NALI = mat2("d8dcf0", "a8b0d0", "4c5480", "1c2038", "ffffff", "8c98c4", hard=0, hiw=0.15, line=0.30)
KRASN = mat2("74bcb0", "4c988e", "1e4c50", "0e2428", "d8fff0", "5caa9e", hard=0, hiw=0.25, line=0.25)
POBEL = mat2("fff4dc", "f0dcb8", "a88468", "4c3428", "ffffff", "e0c49c", hard=0, hiw=0.05, line=0.20)
PLIT = mat2("d8a884", "b47c5c", "5c3428", "28140f", "ffe8c8", "c08c6c", hard=0, hiw=0.35, line=0.25)
PLIT2 = mat2("8c5c4c", "683c34", "301a18", "140b0b", "f0c8a8", "7c5044", hard=0, hiw=0.35, line=0.25)
LATD = mat2("ffe08c", "d8a040", "684014", "2c1808", "fffbe0", "c08830", hard=0, hiw=1.0, line=0.35)
DZH = mat2("6c8cd0", "4464ac", "1c2c5c", "0c1430", "d0e0ff", "5474bc", hard=0, hiw=0.08, line=0.25)
KEDY = mat2("ffffff", "e4e4f0", "8c8ca8", "2c2c40", "ffffff", "c8c8dc", hard=0, hiw=0.2, line=0.3)
ZHEL = mat2("fff07c", "ffd42c", "c08418", "5c340c", "fffce0", "ffc83c", hard=0, hiw=0.25, line=0.25)
RYT = mat2("c8860c", "94590a", "48260a", "1c0e04", "ffe070", "b0740c", hard=0, hiw=0.25, line=0.30)
VOL = Ob.MAT[W_]["volos"]


def init():
    if "готово" in _V:
        return
    u02.init()
    g = Geo()  # подъезд: крашеный низ, белёный верх, плитка, дверь соседей, окно в конце
    L = 6.2
    for s in (-1, 1):
        g.box((s * 1.02, L / 2 + 0.10, 0.75), (0.06, L, 1.50), KRASN)
        g.box((s * 1.02, L / 2 + 0.10, 2.10), (0.055, L, 1.20), POBEL)
        g.box((s * 0.985, L / 2 + 0.10, 1.505), (0.02, L, 0.022), KRASN, ch=0.004)
        g.box((s * 0.985, L / 2 + 0.10, 0.06), (0.03, L, 0.12), PLIT2)
    g.box((0, L / 2, 2.70), (2.2, L + 0.4, 0.06), POBEL)
    for i in range(16):
        for j in range(5):
            g.box((-0.80 + 0.40 * j, 0.22 + 0.40 * i, 0.014), (0.392, 0.392, 0.024), PLIT if (i + j) % 2 else PLIT2, ch=0.004)
    g.box((0, L + 0.13, 0.75), (2.1, 0.06, 1.5), KRASN), g.box((0, L + 0.13, 2.1), (2.1, 0.06, 1.2), POBEL)
    g.box((0.10, L + 0.09, 1.62), (0.86, 0.03, 1.06), NALI, ch=0.01)
    for a in (-1, 1):
        for b in (-1, 1):
            g.box((0.10 + a * 0.205, L + 0.070, 1.62 + b * 0.25), (0.36, 0.012, 0.46), lum("4c78d8", 0.45))
    for y in (1.75, 4.0):  # двери соседей
        g.box((0.975, y, 1.02), (0.05, 0.92, 2.04), DERT, ch=0.01)
        g.box((0.945, y, 1.40), (0.02, 0.62, 0.80), DER, ch=0.006), g.box((0.945, y, 0.52), (0.02, 0.62, 0.70), DER, ch=0.006)
        g.lathe([(0, -0.02), (0.022, -0.02), (0.026, 0.0), (0.020, 0.03), (0, 0.035)], LATD, T_(0.94, y - 0.36, 1.02) @ R_("y", -90), 24)
    for y in (1.2, 3.7):  # плафоны
        g.lathe([(0, -0.10), (0.05, -0.095), (0.10, -0.06), (0.115, -0.01), (0.115, 0.0)], lum("fff0c0", 1.0), T_(0.0, y, 2.66), 32)
        g.lathe([(0.112, -0.012), (0.135, -0.012), (0.135, 0.012), (0.112, 0.012)], LATD, T_(0.0, y, 2.66), 32)
    _V["подъезд"] = g.done()
    g = Geo()  # тёмная прихожая: обои, наличник, порог
    for s in (-1, 1):
        g.box((s * 1.05, -0.02, 1.35), (1.10, 0.10, 2.80), OBOI)
        g.box((s * 0.505, -0.085, 1.05), (0.105, 0.035, 2.13), NALI, ch=0.012)
        g.box((s * 0.462, -0.01, 1.05), (0.022, 0.12, 2.12), DERT)
    g.box((0, -0.02, 2.46), (1.2, 0.10, 0.62), OBOI), g.box((0, -0.085, 2.145), (1.12, 0.035, 0.105), NALI, ch=0.012)
    g.box((0, -0.01, 0.012), (0.94, 0.14, 0.024), DERT)
    g.box((-0.665, -0.082, 1.26), (0.085, 0.014, 0.085), NALI, ch=0.006), g.box((-0.665, -0.092, 1.262), (0.036, 0.010, 0.052), NALI, ch=0.005)  # выключатель
    _V["прихожая"] = g.done()
    g = Geo()  # полотно двери: петли в нуле, изнанка к нам
    w = 0.894
    g.box((w / 2, 0, 1.045), (w, 0.046, 2.07), DER, ch=0.006)
    for z, h in ((1.52, 0.86), (0.53, 0.78)):  # филёнки
        g.box((w / 2, -0.026, z), (0.66, 0.012, h), DERT, ch=0.004)
        rbox(g, (w / 2, -0.034, z), (0.56, 0.020, h - 0.10), 0.009, DER, n=2)
    g.box((w - 0.075, -0.030, 1.02), (0.058, 0.014, 0.25), LATD, ch=0.005)
    g.tube([(w - 0.075, -0.034, 1.045), (w - 0.075, -0.078, 1.045), (w - 0.085, -0.088, 1.045), (w - 0.200, -0.088, 1.040)], 0.0095, LATD, 16)
    g.lathe([(0, 0), (0.014, 0), (0.017, 0.004), (0.015, 0.010), (0.009, 0.011), (0, 0.008)], LATD, T_(w / 2, -0.024, 1.985) @ R_("x", 90), 28)  # глазок на верхней рейке
    g.box((w - 0.055, -0.030, 1.335), (0.085, 0.020, 0.052), LATD, ch=0.005)
    _V["дверь"] = g.done()
    g = Geo()  # рюкзак: x вправо, y назад, z вверх, метры
    R = ZHEL
    rbox(g, (0, 0.075, 0.0), (0.300, 0.150, 0.400), 0.070, R, n=7)
    rbox(g, (0, 0.158, -0.075), (0.235, 0.050, 0.195), 0.024, R, n=6)
    a = np.linspace(0, pi, 40)
    g.tube([(0.128 * cos(q), 0.143, -0.005 + 0.160 * sin(q)) for q in a], 0.0042, RYT, 10)  # молния
    g.tube([(0.100 * cos(q), 0.183, -0.085 + 0.085 * sin(q) ** 0.6) for q in a], 0.0032, RYT, 10)
    g.box((0.128, 0.148, -0.030), (0.010, 0.006, 0.034), LATD, ch=0.002), g.box((-0.100, 0.187, -0.110), (0.008, 0.005, 0.028), LATD, ch=0.002)
    g.tube([(0.035 * cos(q), 0.020, 0.190 + 0.050 * sin(q)) for q in a], 0.0075, RYT, 14)
    for s in (-1, 1):
        g.tube([(s * 0.085, 0.115, 0.185), (s * 0.098, 0.0, 0.200), (s * 0.108, -0.060, 0.190), (s * 0.112, -0.110, 0.150)], 0.012, R, 14)
    rbox(g, (0, 0.186, -0.095), (0.070, 0.006, 0.040), 0.002, RYT, n=2)
    _V["рюкзак"] = g.done()
    p = copy.copy(_D["пл"])
    p.L = np.array([-0.30, -0.35, 0.89])
    _V["пл"] = p
    _V["готово"] = 1


def zhgut(P, r, A):
    """Прядь: P — точки, r — толщина по длине; A — матрица головы."""
    P = np.asarray(P, "f8")
    q = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]
    e = np.linspace(0, q[-1], 48)
    C_ = np.stack([np.interp(e, q, P[:, i]) for i in range(3)], 1)
    for _ in range(10):
        C_[1:-1] = (C_[:-2] + 2 * C_[1:-1] + C_[2:]) / 4
    D_ = np.gradient(C_, axis=0)
    D_ /= np.linalg.norm(D_, axis=1, keepdims=True)
    u = np.cross(D_, [0.0, 0, 1.0])
    u /= np.maximum(np.linalg.norm(u, axis=1, keepdims=True), 1e-6)
    w = np.cross(D_, u)
    R_v = np.interp(np.linspace(0, 1, 48), np.linspace(0, 1, len(r)), r)
    a = np.linspace(0, 2 * pi, 18, endpoint=False)
    N_ = np.cos(a)[None, :, None] * u[:, None] + np.sin(a)[None, :, None] * w[:, None]
    V = C_[:, None] + R_v[:, None, None] * N_
    n = N_.reshape(-1, 3) @ np.linalg.inv(A[:3, :3])
    T = Ob._setka(48, 18, True)
    return dict(V=V.reshape(-1, 3) @ A[:3, :3].T + A[:3, 3], N=n / np.linalg.norm(n, axis=1, keepdims=True), U=np.full((48 * 18, 2), -1.0), T=T, G=np.full(len(T), VOL))


def szadi(X, m, t):
    """Она со спины: волосы собраны в хвост, лицо не видно, на спине рюкзак."""
    D = [list(q) for q in m.detali()]
    for q in D[: len(D) - 3 * len(m.arms)]:
        q[2] = np.full_like(q[2], -1.0)
    Hi = np.linalg.inv(m.H)
    BAZ = np.array([0.0, -34.0])  # откуда растёт хвост
    for i, q in enumerate(D[:2]):
        P = q[0] @ Hi[:3, :3].T + Hi[:3, 3]
        c = P[q[3]].mean(1)
        q[4] = np.where((c[:, 1] < 60) & (c[:, 2] < 40), VOL, Ob.MAT[W_]["kist"])
        if i == 1:
            fi = np.arctan2(P[:, 0] - BAZ[0], P[:, 1] - BAZ[1])
            ro = np.hypot(P[:, 0] - BAZ[0], P[:, 1] - BAZ[1])
            e = Ob._s(8, 40, ro) * (1 - Ob._s(52, 66, P[:, 1])) * (1 - Ob._s(0, 30, P[:, 2]))
            pr = (1.5 * np.cos(17 * fi + 0.8 * np.sin(ro * 0.05)) + 0.8 * np.cos(39 * fi)) * e
            P = P + un_(P * [1, 0.4, 1]) * (pr + 2.0 * e)[:, None]
            V = P @ m.H[:3, :3].T + m.H[:3, 3]
            Q = np.zeros_like(V)  # нормали по новой форме
            a, b, c_ = (V[q[3][:, j]] for j in range(3))
            n = np.cross(b - a, c_ - a)
            for j in range(3):
                np.add.at(Q, q[3][:, j], n)
            Q /= np.maximum(np.linalg.norm(Q, axis=1, keepdims=True), 1e-12)
            Q *= np.where(np.einsum("ij,ij->i", Q, q[1]).mean() < 0, -1.0, 1.0)
            q[0], q[1] = V, Q
    for V_, N_, u_, T__, G_ in D:
        X.add(dict(V=V_, N=N_, U=u_, T=T__, G=G_))
    k = 12 * sin(7.6 * (t - T3) + 0.6)  # хвост качается в шаг
    zb = -112.0
    for j in range(7):
        a = 2 * pi * j / 7
        dx, dz = 9 * cos(a), 8 * sin(a)
        X.add(zhgut([(dx * 0.5, -36, zb + 14), (dx * 0.8, -40, zb - 12 + dz * 0.5), (dx + 0.10 * k, -14, zb - 24 + dz), (dx * 1.5 + 0.45 * k, 34, zb - 22 + dz * 1.4), (dx * 1.3 + 0.85 * k, 84, zb - 12 + dz), (dx * 0.4 + 1.2 * k, 128 + 6 * sin(a), zb - 6)], [6.5, 9, 11, 12, 9, 2.0], m.H))
    g = Geo()
    g.tube([(12.5 * cos(a), -37 + 12.0 * sin(a), zb - 9) for a in np.linspace(0, 2 * pi, 30)], 4.0, YU.RYUK, 12)  # жёлтая резинка
    X.add(g.done(), m.H)
    B = m.B
    o = lambda i: B[:3, i] / np.linalg.norm(B[:3, i])
    M = np.eye(4)
    M[:3, 0], M[:3, 1], M[:3, 2] = o(0), -o(2), -o(1)
    if np.linalg.det(M[:3, :3]) < 0:
        M[:3, 0] *= -1
    M[:3, 3] = m.at(0, 27, -8.5)
    X.add(_V["рюкзак"], M @ R_("y", 1.6 * sin(7.6 * (t - T3))))


def ona(t):
    """Шаг за шагом от двери. → (человек, ноги)."""
    n = t - T3
    y = 1.02 + 1.25 * n
    f = 7.6 * n + 0.3
    zk = 0.012 * abs(cos(f))
    m = Obem(W_, np.array([0.115 + 0.012 * sin(f), y, 1.420 + zk]), dict(look=0, lookY=0, open=0.4, mouth="line", tag=0), fwd=(0, 1, 0), lean=4, roll=1.6 * sin(f), yaw=0, nod=5, tilt=-1.2 * sin(f), k=0.94)
    for s in (-1, 1):
        q = 0.13 * s * sin(f)
        m.ruka(s, np.array([0.115 - s * 0.225, y + 0.03 + q, 0.860 + 0.2 * abs(q)]), [("relax", 1.0)], un(np.array([0.0, 0.10 + q, -1.0])), un(np.array([-s * 1.0, 0.2, 0.0])), None, (-s * 0.7, -0.6, -0.2), r=(0.043, 0.038, 0.032))
    g = Geo()
    for s in (-1, 1):
        a = s * sin(f)
        x = 0.115 + s * 0.075
        kn = np.array([x, y + 0.03 + 0.13 * a, 0.49 + 0.02 * max(a, 0)])
        st = np.array([x, y + 0.02 + 0.24 * a - 0.10 * max(-a, 0), 0.09 + 0.09 * max(-a, 0)])
        N11.shtanina(g, [np.array([x * 0.9, y, 0.93]), np.array([x, y + 0.05 * a, 0.72]), kn, (kn + st) / 2, st], DZH, r=(0.088, 0.062, 0.050, 0.052), seed=3 + s, up=(0, 1, 0.25))
        rbox(g, (0, 0, 0), (0.085, 0.235, 0.085), 0.034, KEDY, T_(st[0], st[1] + 0.045, st[2] - 0.020) @ R_("x", -28 * max(-a, 0)), n=4)
    return m, g.done()


def ugol(t):
    """Насколько открыта дверь, градусов: идёт всё быстрее и бьёт в косяк."""
    u = cl((t - T3 + 0.10) / (HLOP - T3 + 0.10))
    n = t - HLOP
    return 90 * (1 - u ** 3.0) if n < 0 else 1.3 * abs(sin(n * 34)) * exp(-n * 15)


def s4(t):
    init()
    tq = math.floor(t * 30 + 1e-6) / 30
    n = t - T3
    ug = ugol(t)
    sh = shake(t, [(HLOP, 0.0110, 7.0)])
    k = cl(n / (T4 - T3))
    E = np.array([0.000, -1.180 + 0.08 * k, 1.42]) + sh
    v = (E, np.array([0.022, 0.6, 1.225]) + 0.6 * sh, 45.0, 1.0 - 1.0 * k)
    X = Kucha()
    X.add(_V["подъезд"]).add(_V["прихожая"]).add(_V["дверь"], T_(-0.447, 0.015, 0) @ R_("z", ug))
    m, ng = odin(("дв", tq), lambda: ona(tq))
    X.add(ng)
    szadi(X, m, tq)
    sv = cl(ug / 40) ** 0.7  # пока открыто, свет подъезда падает в прихожую
    X.light((0.0, 1.1, 2.45), "ffe0a8", 2.4, 1.10), X.light((0.0, 3.7, 2.45), "ffd090", 2.6, 0.90), X.light((0.05, -0.35, 1.9), "ffd8a0", 1.6, 0.55 * sv), X.light((-0.6, -1.3, 1.9), "6c8cf0", 2.0, 0.95), X.light((0.35, -1.0, 1.0), "8ca0ff", 1.3, 0.40)
    kino.look(vin=0.34, con=0.15, sat=1.06, bloom=0.16)
    Zh.vkl((), (), (Ob.MAT[W_]["kist"],))
    return [Near((_V["пл"], X, v, ((0, 0.9, 1.3), 1.6)), line=0.006, key=151)]


s4.build = init

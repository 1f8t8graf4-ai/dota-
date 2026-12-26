"""«…под ними полигон химического оружия»: срез земли под всеми тремя участками."""
from forma import *
import kino, mir, poligon11 as Z
from poligon11 import HS, HC, HF, X0, X1

T0 = at("под ними") - 0.05
QK = at("полигон")
HIM = at("химического")
ORU = at("оружия. Шеф всё")
PAD = ORU - 0.02
DUR = at("Шеф всё") - 0.05
SV = [QK + 0.02, QK + 0.20, QK + 0.38]  # пролёты загораются по одному


def gorit(t, i):
    """0 — темно, 1 — свет; лампы моргают, когда включаются."""
    n = t - SV[i]
    if n < 0:
        return 0.0
    return 1.0 if n > 0.24 else 0.75 if int(n * 30) % 3 else 0.15


PADT = 0.44  # сколько летит бочка
ISTOK = [(-12.6, 0.9), (3.4, 0.9), (12.6, 0.9), (-8.6, 0.0), (-1.2, 0.0), (7.6, 0.0)]  # откуда наверху идёт пар: три трубы и трещины


def kamera(t):
    a, b, c_ = io_(t, T0 - 0.05, QK + 0.12), io_(t, HIM - 0.10, ORU - 0.02), cl((t - T0) / (DUR - T0))
    E = vlerp((0.0, -28.6, 41.8), (0.0, -30.0, 30.2), a)
    A = vlerp((0.0, 4.0, 33.6), (0.0, 0.0, 29.0), a)
    k = cl((t - ORU + 0.10) / (DUR - ORU + 0.10))
    E, A = vlerp(E, (-0.95 + 0.30 * k, -4.10 + 0.55 * k, HF + 1.75), b), vlerp(A, (0.0, 6.0, HF + 1.08), b)
    return a, b, (np.asarray(E) + shake(t, [(s, 0.05, 6.0) for s in SV] + [(PAD, 0.16, 6.0)]), np.asarray(A), mix(50, 60, b), mix(-2.0, 0.0, a) - 3.0 * b)


def s1(t):
    D = Z.init()
    X = Heap()
    X.add(D["земля"]).add(D["зал"]).add(D["клад"]).add(D["лужи"])
    for i in range(3):
        X.add(D["пролёты"][i])
    X.add(D["щит"], T_(0, 19.7, HF + 6.0))
    Z.naverhu(X, t)
    a, b, v = kamera(t)
    for i, x in enumerate((-9.6, 0.0, 9.6)):
        k = gorit(t, i)
        if k > 0:
            m = 1.0 if b < 0.5 or int(t * 24) % 11 else 0.45  # лампы помаргивают
            for y in (2.4, 8.0):
                X.light((x, y, HC - 1.7), "e4f0c0", 12.0, mix(2.7, 1.15, b) * k * m)
            X.light((x, -0.8, HF + 5.5), "f4f0c8", 9.5, 1.3 * k * (1 - b))
            X.light((x, 1.0, HF + 0.8), "7cff4c", 6.5, 1.0 * k)
    kr = 0.5 + 0.5 * sin(t * 13.0)  # тревожная лампа
    X.light((0.0, 7.0, HF + 7.0), "ff3020", 13.0, 2.6 * b * kr)
    n = t - PAD  # верхняя бочка качнулась, сорвалась, ударилась и покатилась
    if n < 0:
        u = cl((n + PADT) / PADT)
        kk = 0.06 * sin(t * 9) * (1 - u) * cl((t - HIM) / 0.3)
        M = T_(-1.75 + 1.05 * u, 1.8 - 0.55 * u, HF + 0.16 + 2.40 - 2.16 * u ** 1.9) @ R_("z", 20 + 30 * u) @ R_("y", 100 * u ** 1.3 + 57 * kk) @ S_(1.04)
    else:
        z = HF + 0.42 + 0.16 * abs(sin(n * 12)) * exp(-n * 7)
        x = -0.42 + 0.34 * (1 - exp(-n * 3.0))
        M = T_(x, 1.10 - 0.15 * (1 - exp(-n * 3)), z) @ R_("z", 14) @ R_("y", 90 + 7 * sin(n * 20) * exp(-n * 7)) @ R_("z", 150 + 120 * (1 - exp(-n * 3.0))) @ S_(1.04) @ T_(0, 0, -0.57)
        Z.luzha(X, n - 0.02)
        q = rnd(3)
        if n < 0.7:  # брызги
            for i in range(46):
                w = q.uniform(size=5)
                f = 2 * pi * w[0]
                vz, vh = 1.6 + 3.6 * w[1], 0.6 + 2.6 * w[2]
                zz = vz * n - 7.0 * n * n
                if zz > -0.02:
                    X.ball(Z.KAPL, (0.10 + vh * n * cos(f), 0.85 + 0.7 * vh * n * sin(f), HF + 0.05 + zz), 0.018 + 0.05 * w[3] ** 2)
    X.add(D["бочка"][0], M)
    P = Z.tank(t, v)
    mir.merge(P, X)
    kino.look(vin=0.42, con=0.24, sat=1.12, bloom=0.20)

    def over(c, w, k_, *_):
        def na(x, y, z):
            d = w.R @ (np.array([x, y, z]) - w.E)
            if d[2] < 0.35:
                return None
            return float(w.W / 2 + w.F * d[0] / d[2]), float(w.H / 2 - w.F * d[1] / d[2]), float(w.F / d[2])

        c.save()
        c.scale(1 / k_, 1 / k_)
        for i in range(3):  # тёмные пролёты: пока лампа не горит, внутри почти чернота
            g = 1 - gorit(t, i)
            if g > 0.02 and b < 0.02:
                x0, x1 = X0 + 9.6 * i, X0 + 9.6 * (i + 1)
                tm = pt("0a0a1c", 0.90 * g)
                tm.setAntiAlias(False)
                c.drawPath(poly([na(x, -0.45, z)[:2] for x, z in ((x0, HF), (x1, HF), (x1, HC), (x0, HC))]), tm)
        if b < 0.55:
            zhily(c, na, t, 1 - cl(b / 0.55))
            naruzhu(c, na, t, 1 - cl(b / 0.55))
        if b > 0.45:
            vnutri(c, na, t, cl((b - 0.45) / 0.4))
        c.restore()

    return D["pl"], P, v, ((0, 6.0, 26.0), mix(24.0, 13.0, b)), None, over


def zhily(c, na, t, sila):
    """Светящиеся трещины бегут от склада к траве."""
    r = 9.6 * io_(t, T0 - 0.42, QK + 0.02)
    L = []
    for P, S, s0, w in Z.zhily():
        l = r - s0
        if l <= 0.05:
            continue
        n = int(np.searchsorted(S, l))
        Q = [tuple(p) for p in P[: max(1, n)]]
        if n < len(P):
            u = (l - S[n - 1]) / max(1e-6, S[n] - S[n - 1])
            Q.append(tuple(P[n - 1] + (P[n] - P[n - 1]) * u))
        T = [na(x, -0.16, z) for x, z in Q]
        if len(T) > 1 and all(T):
            L.append((kit.curve([p[:2] for p in T]) if len(T) > 2 else poly([p[:2] for p in T]), w * T[0][2]))
    pu = 0.85 + 0.15 * sin(t * 9)
    for k, col, a, bl, mode in ((5.0, "08060e", 0.62, 1.3, None), (4.2, "4cff30", 0.42 * pu, 1.5, skia.BlendMode.kPlus), (1.25, "143008", 0.9, 0, None), (0.95, "8cf53c", 1.0, 0, None), (0.34, "f0ffc0", 0.95 * pu, 0, None)):
        for p, w in L:
            q = pt(col, a * sila, w * k, blur=bl * w) if bl else pt(col, a * sila, w * k)
            if mode is not None:
                q.setBlendMode(mode)
            c.drawPath(p, q)


def naruzhu(c, na, t, sila):
    """Наверху: пар стелется по траве, из труб и трещин выходят черепа."""
    q = rnd(5)
    for i in range(34):
        x, f = q.uniform(-16, 16), q.uniform(0, 6)
        p = na(x + 0.5 * sin(t * 1.3 + f), -0.6, HS + 0.25 + 0.35 * q.random() + 0.12 * sin(t * 2 + f))
        if p:
            r = q.uniform(0.9, 1.9) * p[2]
            c.drawPath(ell(p[0], p[1], r * 1.5, r * 0.52), pt("8cf050", 0.17 * sila, blur=0.30 * r))
    for j, (x, z) in enumerate(ISTOK):
        gl = j < 3
        for k, u in Z.rozhd(t, 0.46 if gl else 0.62, 1.55, 0.13 * j - 0.7):
            f = 0.37 * j + 0.61 * k
            p = na(x + (0.35 + 0.8 * u) * sin(f * 9 + 2.4 * u), -0.8, HS + z + 0.5 + 6.2 * u ** 0.85)
            if p:
                r = (0.62 + 0.95 * u ** 0.6) * (1.0 if gl else 0.72) * p[2]
                Z.cherep_par(c, p[0], p[1], r, 0.95 * cl(u / 0.10) * (1 - u) ** 0.65 * sila, u, f % 7)


def vnutri(c, na, t, sila):
    """В складе: пар у пола, от луж и упавшей бочки вверх идут черепа."""
    q = rnd(9)
    for i in range(30):
        x, y, f = q.uniform(-3.2, 3.2), q.uniform(0.2, 9.0), q.uniform(0, 6)
        p = na(x + 0.3 * sin(t * 1.5 + f), y, HF + 0.22 + 0.18 * q.random())
        if p:
            r = q.uniform(0.5, 1.0) * p[2]
            c.drawPath(ell(p[0], p[1], r * 1.6, r * 0.42), pt("84ec48", 0.15 * sila, blur=0.30 * r))
    S = []
    for j, (x, y, r0) in enumerate(((0.55, 3.4, 0.26), (-0.75, 5.2, 0.26), (0.35, 7.6, 0.34), (-0.5, 11.0, 0.40), (3.4, 1.2, 0.26), (-3.4, 1.2, 0.26))):
        for k, u in Z.rozhd(t, 0.70, 1.9, 0.29 * j - 0.4):
            S.append((y, x, u, r0, 0.41 * j + 0.57 * k, 0.75))
    n = t - PAD
    if n > 0:
        for j in range(9):  # над упавшей бочкой: вразнобой, каждый со своей скоростью
            w_ = rnd(60 + j).uniform(size=4)
            u = (n - 0.02 - 0.30 * w_[0]) / (0.75 + 0.75 * w_[1])
            if 0 < u < 1:
                S.append((0.5 + 0.8 * w_[2], -1.05 + 2.3 * w_[3], u, 0.17 + 0.16 * w_[1], 0.77 * j + 0.2, 1.0))
        for i in range(24):
            a, f = q.uniform(-1.2, 1.2), q.uniform(0, 6)
            u = (n - q.uniform(0, 0.4)) / 1.0
            p = na(a + 0.25 * sin(u * 3 + f), 0.7, HF + 0.15 + 1.9 * max(0, u)) if 0 < u < 1 else None
            if p:
                r = q.uniform(0.22, 0.45) * p[2] * (1 + u)
                c.drawPath(ell(p[0], p[1], r, r * 0.8), pt("8cf050", 0.22 * cl(u / 0.2) * (1 - u) * sila, blur=0.3 * r))
    for y, x, u, r, f, a in sorted(S, reverse=True):
        p = na(x + (0.10 + 0.35 * u) * sin(f * 9 + 3 * u), y, HF + 0.25 + 3.4 * u ** 0.9)
        if p:
            Z.cherep_par(c, p[0], p[1], r * (0.75 + 0.6 * u) * p[2], a * cl(u / 0.12) * (1 - u) ** 0.6 * sila, u, f % 7)


s1.build = Z.init
SHOTS = [(s1, T0, ("нырок", 0.16))]
import baza

TITLES = [(q, min(e, DUR)) for q, e in baza.TITLES if T0 - 0.1 < q[0][1] < DUR - 0.1]
top = lambda c, t: None

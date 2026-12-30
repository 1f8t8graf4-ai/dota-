"""Юля: лет двадцать, каштановые волосы собраны в хвост на плече, светлый свитшот. Подключается к obem11, чужие файлы не трогает."""
from math import sin, cos, pi
import numpy as np, skia
import kostyum10 as K10, golovy10 as G10, obem11 as Ob
from risunok import *
from golovy10 import _kontur, kozha, lob, soyuz
import ruki10

W = "yulya"
SKIN[W] = dict(hi="ffe2ca", base="fbd3ba", mid="f0b9a2", shade="dc9c8a", deep="a8646a", glow="ffead0", ear="d29482", line="b87c74", crease="eebba8", nose="e2ab96", strip="fff6e8", lip="cc5a62", lipL="f6aaa2", socket="1ac07060")
TK = dict(hi="d8c4f4", base="b89ce0", mid="a084cc", shade="7c62a8", deep="4c3870", edge="f0e4ff", sh=("d8c4f4", "b89ce0", "8a70b8"))
ruki10.TKAN[W] = K10.TKAN[W] = TK
K10.MK[W] = dict(w=0.92, W=13.4, n=4.7, v=12.0, lt=3.0)
YUL = dict(tw=67.5, cw=68, jw=52, ch=15, jy=55, top=-104, by=90, sq=0.60, jr=0.26)  # лет двадцать с небольшим: лицо длиннее, скулы, щёки не круглые

LIN = ((-53, 44), (-65, 28, -74, 2), (-81, -40, -80, -88, -54, -108), (-30, -124, 28, -125, 52, -110), (79, -90, 81, -40, 74, 4), (69, 26, 57, 44), (61, 14), (66, -20, 57, -58, 18, -90), (-2, -60, -42, -50, -57, -24), (-64, -8, -60, 16, -53, 44))  # контур волос
PRY = ((18, -90, -20, -74, -62, -20, "4a2620", 2.2, 0.7), (18, -94, -30, -92, -72, -30, "4a2620", 1.8, 0.6), (16, -100, -34, -108, -80, -50, "4a2620", 1.6, 0.5), (20, -90, 52, -70, 66, -8, "3c1e1c", 2.2, 0.7), (22, -96, 62, -86, 76, -20, "3c1e1c", 1.8, 0.6),
       (14, -92, -26, -84, -68, -24, "e0a070", 2.0, 0.8), (12, -98, -36, -100, -78, -40, "e8ac7a", 2.6, 0.8), (24, -93, 56, -78, 71, -14, "a8684a", 1.8, 0.7), (10, -106, -30, -114, -70, -76, "e0a070", 1.6, 0.6))  # пряди


def golova(p, st, sv):
    T, J, pal, k = Turn(st["yaw"], 72), 6.0 * st["mo"], SKIN[W], YUL
    C = path(T.c(*_kontur(k, J)))
    kozha(p, T, C, {**pal, "shade": mixc(pal["shade"], pal["base"], 0.45)}, k, J, 0.76, 10)
    lob(p, T, C, pal, -70, -22, 0.7)
    p.clip(C)
    for s in (-1, 1):  # румянец
        x, y = T.one(s * 45, 27)
        p.E("ff8a80", x, y, 15, 9, a=0.20, blur=8)
    for s in (-1, 1):
        p.P(pal["shade"], *T((s * 64, 18), (s * 52, 40), (s * 37, 58), (s * 50, 62), (s * 66, 40)), a=0.12, blur=6)
    p.c.restore()
    q = dict(ex=28.5, ey=1, ez=1.13, eo=1.16, ir=1.12, lash=1.25, lashc="2c1a22", iris=("2c1a10", "7c4e28", "d6a262"), brow="6e4434", browL="a87a5e", bw=0.60, bin=0.4, bou=-2.4, bdy=-2.0)
    for s in (-1, 1):
        glaz(p, T, s, st, q, {**pal, "deep": "a8606a"})
    nos(p, T, {**pal, "nose": mixc(pal["nose"], pal["base"], 0.45)}, 0.56, 1, 30)
    rot(p, T, 53 + J * 0.2, st, {**pal, "crease": mixc(pal["crease"], pal["base"], 0.6)}, 0.78, 1.45)
    # волосы: косой пробор, прядь мягко уходит за ухо, дальше всё собрано назад
    H = lambda *z: T(*z, h=3)
    V = path(H(*LIN))  # волосы уже: широкая шапка делала лицо круглым
    p.P(D(-64, -110, 74, 0, "b0704a", "8a4f36", "643628", "472420"), V)
    p.clip(V)
    for x0, y0, x1, y1, x2, y2, c_, w_, a in PRY:
        p.T(c_, w_, *H((x0, y0), (x1, y1, x2, y2)), t0=0.1, t1=0.3, a=a)
    p.c.restore()
    return soyuz(C, V)


G10.GOL[W] = golova
Ob.PROF[W] = dict(
    y=[-126, -124, -120, -111, -96, -75, -50, -24, 0, 24, 47, 67, 78, 87, 94],
    f=[0, 20, 38, 55, 69, 78, 83, 84, 80, 80, 81, 79, 74, 62, 42],
    b=[0, 32, 55, 75, 93, 106, 111, 109, 101, 87, 71, 56, 48, 42, 36],
)
Ob.PROBOR[W] = (18, -92, 9.0, 1.3)
Ob.NOS[W] = 0.58
Ob.ZHIV[W] = ((-0.8, 0.2, 0.5, 1.03), (0.6, -0.2, -0.3, 0.97))
Ob.VOROT[W] = (0.0, 0.0)
Ob.SHEYA[W] = 2.4
VOL = ("b8764e", "8a4f36", "4c281e", "2c1614", "ffd0a0", "9a5a3e")
Ob.MAT[W] = Ob._odezh(W, ("d0b8f0", "b496dc", "7458a4", "3c2c60", "f4e8ff", "9c80c8"), ("d8c4f4", "bca2e4", "7c62a8", "3c2c60", "f4e8ff", "a488d0"), ("e8b84a", "a8741c", "4a2a0a", "241204", "fff0b8", "c08830"), ("d0b8f0", "b496dc", "7458a4", "3c2c60", "f4e8ff", "9c80c8"), VOL)
Ob.MAT[W]["kozha"] = Ob.mat2("ffe0c8", "fbd0b6", "e8ac98", "c88c7c", "ffeedc", "f4c0a8", hard=0, hiw=0.14, line=0.10, tex=1)
RYUK = Ob.mat2("ffd84a", "f0ac18", "a05c10", "4c2608", "fff6b8", "ffb830", hard=0, hiw=0.25, line=0.25, tex=1)  # жёлтая лямка

_kus, _od, _vor, _rel, _forma = Ob._odezhda_kuski, K10.odezhda, Ob._vorotnichok, Ob._relef, Ob._forma_kostyuma


def _kuski(who, zb):
    return [] if who == W else _kus(who, zb)


def _odezhda(p, who, P, sv):
    if who != W:
        return _od(p, who, P, sv)
    m, q, pal = K10.MK[W], TK, SKIN[W]
    B, n = K10.siluet(m, P), m["n"]
    p.P(X(-17, 17, q["hi"], q["base"], q["mid"], q["shade"]), B)
    p.clip(B)
    for a, b, c_, d_ in (((-15, 16), (-9, 20, -4, 19), (-9, 22), (-15, 19)), ((14, 18), (8, 23, 3, 22), (8, 25), (14, 21)), ((-13, 34), (-6, 38, 0, 36), (-6, 40), (-13, 37)), ((13, 40), (6, 44, 0, 43), (6, 46), (13, 43))):
        p.P(q["shade"], a, b, c_, d_, a=0.35, blur=0.4)
    p.c.restore()
    z = path([(-n - 0.4, 1), (-n * 0.86, 7.4, 0, 8.0), (n * 0.86, 7.4, n + 0.4, 1)])  # круглый ворот
    p.P("dea49e", z)
    p.L(q["shade"], 1.7, (-n - 0.5, 2.0), (-n * 0.92, 8.2, 0, 8.8), (n * 0.92, 8.2, n + 0.5, 2.0), a=0.8)
    p.L(q["hi"], 1.1, (-n - 0.6, 2.2), (-n * 0.94, 8.5, 0, 9.1), (n * 0.94, 8.5, n + 0.6, 2.2))
    return B


def _vorot(who):
    if who != W:
        return _vor(who)
    n = K10.MK[W]["n"]
    t = np.linspace(0, 2 * pi, 96, endpoint=False)
    S, C = np.sin(t), np.cos(t)
    R = []
    for i, u in enumerate(np.linspace(0, 1, 12)):  # мягкая резинка ворота
        a, d = n + 0.7 + 1.5 * u, 7.0 + 1.7 * u
        top = np.where(C > 0, 3.0 + 4.4 * np.abs(C) ** 1.6, 3.0 - 0.8 * C) - K10.PLE
        vz = 0.45 * sin(pi * u)
        R.append(np.stack([(a + vz) * S, top + 2.0 * u, (d + vz) * C - 0.6], -1))
    return np.array(R)


def _relef(x, y, J=0.0, who="shef"):
    if who != W:
        return _rel(x, y, J, who)
    return _rel(x * 1.08, np.where(y > 0, y * 1.10, y), J, who) * 0.42


def _forma_k(who, P):
    if who != W:
        return _forma(who, P)
    o = Ob._maski, Ob._skladki  # свитшот: без лацканов, кармана и пуговиц
    Ob._maski, Ob._skladki = (lambda w: np.full_like(o[0]("shef"), 0.95)), (lambda x, y, v: np.zeros_like(x))
    try:
        r = _forma(who, P)
    finally:
        Ob._maski, Ob._skladki = o
    return (*r[:4], [])


Ob._odezhda_kuski, K10.odezhda, Ob._vorotnichok, Ob._relef, Ob._forma_kostyuma = _kuski, _odezhda, _vorot, _relef, _forma_k


def pryadi(X, m, t=0.0):
    """Хвост через плечо и две тонкие пряди у висков: каждая из нескольких жгутов."""
    g = X
    M = Ob.MAT[W]["volos"]
    kach = 3.0 * sin(1.7 * t)

    def zhgut(P, r0, n=5, vit=1.6, konec=0.25, pl=1.0):
        P = np.array(P, "f8")
        q = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]
        s_ = np.linspace(0, q[-1], 60)
        C = np.stack([np.interp(s_, q, P[:, i]) for i in range(3)], 1)
        for _ in range(12):
            C[1:-1] = (C[:-2] + 2 * C[1:-1] + C[2:]) / 4
        D_ = np.gradient(C, axis=0)
        D_ /= np.linalg.norm(D_, axis=1, keepdims=True)
        u = np.cross(D_, [0.0, 0, 1])
        u /= np.maximum(np.linalg.norm(u, axis=1, keepdims=True), 1e-6)
        w = np.cross(D_, u)
        e = np.linspace(0, 1, 60)
        sh = r0 * (0.55 + 0.75 * np.sin(pi * np.clip(e * 0.9 + 0.12, 0, 1))) * (1 - (1 - konec) * e**3)
        for j in range(n):
            f = 2 * pi * j / n + vit * e
            c = C + (np.cos(f) * sh * 0.55)[:, None] * u + (np.sin(f) * sh * 0.55 * pl)[:, None] * w
            rr = sh * 0.62
            a = np.linspace(0, 2 * pi, 18, endpoint=False)
            V = c[:, None] + rr[:, None, None] * (np.cos(a)[None, :, None] * u[:, None] + np.sin(a)[None, :, None] * w[:, None])
            Nn = np.cos(a)[None, :, None] * u[:, None] + np.sin(a)[None, :, None] * w[:, None]
            yield V, Nn

    def polozhi(it):
        A = m.H[:3, :3]
        for V, Nn in it:
            t_ = Ob._setka(V.shape[0], V.shape[1], True)
            Q = V.reshape(-1, 3) @ A.T + m.H[:3, 3]
            q = Nn.reshape(-1, 3) @ np.linalg.inv(A)
            q /= np.linalg.norm(q, axis=1, keepdims=True)
            X.add(dict(V=Q, N=q, U=np.full((len(Q), 2), -1.0), T=t_, G=np.full(len(t_), M)))

    polozhi(zhgut([(30, 10, -88), (58, 52, -78), (76, 92, -40), (76 + kach, 128, 8), (66 + kach, 168, 34), (62 + 1.5 * kach, 214, 36)], 21, 6, 2.2, 0.15))
    for s in (-1, 1):
        polozhi(zhgut([(s * 68, -34, 40), (s * 73, 0, 38), (s * 70, 34, 40), (s * 60 + kach * 0.6, 64, 48), (s * 55 + kach, 80, 53)], 4.6, 3, 2.0, 0.12))

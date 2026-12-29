"""Лёша: мальчик лет девяти, лысый, клетчатая рубашка, голубая маска спущена на шею. Спокойный и с хитринкой. Подключается к obem11, чужие файлы не трогает."""
from math import sin, cos, pi
import numpy as np, skia
import kostyum10 as K10, golovy10 as G10, obem11 as Ob
from risunok import *
from golovy10 import _kontur, kozha, lob
import ruki10

W = "lesha"
Ob.LYS.add(W)
SKIN[W] = dict(hi="ffdcc6", base="f8cdb6", mid="edb6a0", shade="d89a88", deep="a4646a", glow="ffecd4", ear="d8988a", line="b07870", crease="e8b4a2", nose="dea490", strip="fff4e0", lip="c47c74", lipL="ecb0a2", socket="1cb06858")
TK = dict(hi="6fae80", base="4a8a62", mid="3a7052", shade="275040", deep="142c28", edge="a8dcb4", sh=("6fae80", "4a8a62", "2c5a48"))
ruki10.TKAN[W] = K10.TKAN[W] = TK
K10.MK[W] = dict(w=0.76, W=12.6, n=4.9, v=13.0, lt=3.0)
LES = dict(tw=75, cw=76, jw=60, ch=22, jy=50, top=-109, by=82, sq=0.60, jr=0.60)


def golova(p, st, sv):
    T, J, pal, k = Turn(st["yaw"], 74), 5.5 * st["mo"], SKIN[W], LES
    C = path(T.c(*_kontur(k, J)))
    kozha(p, T, C, {**pal, "shade": mixc(pal["shade"], pal["base"], 0.45)}, k, J, 0.92, 12)
    lob(p, T, C, pal, -76, -24, 0.35)
    p.clip(C)
    p.P("fff6e4", *T.c((-56, -58), (-52, -84, -30, -97, 0, -97), (-22, -88, -42, -76, -46, -54)), a=0.40, blur=5.0)  # мягкий блик на темени
    for s in (-1, 1):
        x, y = T.one(s * 44, 30)
        p.E("ff8a78", x, y, 17, 11, a=0.22, blur=6)
        for i, (dx, dy) in enumerate(((-8, -3), (-1, -6), (6, -2), (-4, 3), (3, 4))):  # веснушки
            x, y = T.one(s * 38 + dx, 25 + dy)
            p.E(pal["line"], x, y, 1.1, 1.0, a=0.34)
    p.c.restore()
    q = dict(ex=30, ey=7, ez=1.18, eo=1.26, ir=1.22, lash=0.72, iris=("1c2c34", "4f8494", "b4dcd8"), brow="b28872", browL="dcb8a4", bw=0.46, bin=0.0, bou=-0.8, bdy=-3.0)
    for s in (-1, 1):
        glaz(p, T, s, st, q, {**pal, "deep": "a4646a"})
    nos(p, T, {**pal, "nose": mixc(pal["nose"], pal["base"], 0.35)}, 0.62, 6, 33)
    rot(p, T, 53 + J * 0.2, st, {**pal, "crease": mixc(pal["crease"], pal["base"], 0.5)}, 0.88, 0.85)
    return C


G10.GOL[W] = golova
Ob.PROF[W] = dict(
    y=[-110, -108, -103, -94, -80, -60, -40, -20, 0, 23, 44, 61, 70, 78, 84],
    f=[0, 24, 45, 63, 78, 88, 91, 89, 84, 82, 82, 80, 75, 63, 44],
    b=[0, 34, 60, 80, 97, 110, 114, 111, 102, 86, 69, 54, 46, 41, 36],
)
Ob.NOS[W] = 0.58
Ob.ZHIV[W] = ((-1.0, 0.2, 0.4, 1.03), (1.4, -0.3, -0.4, 0.97))
Ob.VOROT[W] = (0.6, 0.5)
Ob.SHEYA[W] = 1.4
Ob.MAT[W] = Ob._odezh(W, ("6aa87c", "4a8a62", "24483a", "10241f", "c0f0cc", "3a7052"), ("7ab88c", "549468", "2a5444", "142c28", "d0f8d8", "3f7a5a"), ("e8b84a", "a8741c", "4a2a0a", "241204", "fff0b8", "c08830"), ("fff8e8", "e0d6c4", "9a9088", "4e4848", "ffffff", "c0b4a8"), ("f6cdb2", "f6cdb2", "bd8878", "7e4e58", "ffecd4", "dfab94"))
Ob.MAT[W]["kozha"] = Ob.MAT[W]["volos"] = Ob.mat2("ffdac2", "f8cab0", "e4a894", "c48878", "ffecdc", "f2bca4", hard=0, hiw=0.12, line=0.10, tex=1)
MASKA = Ob.mat2("d8f2ff", "9ed0ee", "5a8cb8", "2e4c70", "ffffff", "b8e0f8", hard=0, hiw=0.08, line=0.30, tex=1)
REZ = Ob.mat2("ffffff", "e8eef4", "a0aebc", "56606e", "ffffff", "d0dae4", hard=0, hiw=0.1, line=0.3)

_kus, _od, _rel, _forma = Ob._odezhda_kuski, K10.odezhda, Ob._relef, Ob._forma_kostyuma


def _kuski(who, zb):
    r = _kus(who, zb)
    return [q for q in r if q[1] == "rub"] if who == W else r


def kletka(p, x0=-60, x1=60, y0=-20, y1=90):
    """Клетка: широкие тёмные полосы, тонкие кремовая и рыжая."""
    for i in range(int((x1 - x0) / 5) + 1):
        x = x0 + i * 5.0
        p.L("1c4034", 1.7, (x, y0), (x, y1), a=0.55), p.L("f4ecc8", 0.34, (x + 2.5, y0), (x + 2.5, y1), a=0.75)
    for i in range(int((y1 - y0) / 5) + 1):
        y = y0 + i * 5.0
        p.L("1c4034", 1.7, (x0, y), (x1, y), a=0.55), p.L("f4ecc8", 0.34, (x0, y + 2.5), (x1, y + 2.5), a=0.75)


def _odezhda(p, who, P, sv):
    if who != W:
        return _od(p, who, P, sv)
    m, q, pal = K10.MK[W], TK, SKIN[W]
    B, n = K10.siluet(m, P), m["n"]
    p.P(X(-17, 17, q["hi"], q["base"], q["mid"], q["shade"]), B)
    p.clip(B)
    kletka(p)
    p.P(q["deep"], (-1.7, 12), (1.7, 12), (1.7, 90), (-1.7, 90), a=0.16)  # планка
    p.L(q["deep"], 0.24, (-1.8, 13), (-1.8, 90), a=0.7), p.L(q["deep"], 0.24, (1.8, 13), (1.8, 90), a=0.5)
    p.c.restore()
    z = path([(-n - 0.3, 1), (-n * 0.7, 9, 0, 14.0), (n * 0.7, 9, n + 0.3, 1)])
    p.P(D(-6, 2, 6, 14, pal["base"], pal["mid"], pal["shade"]), z)
    K10.sheya(p, m, pal)
    p.P(G(8, 14, "ffffff", "dfe4ec"), (-3.4, 9.0), (0, 11.0, 3.4, 9.0), (0.2, 14.4), (-0.2, 14.4))  # белая майка
    for s in (-1, 1):
        p.clip(path([(s * n * 0.93, 1.4), (s * (n + 1.7), 4.4), (s * (n * 0.80 + 0.3), 13.2), (s * 3.0, 10.0), (s * n * 0.80, 5.2)]))
        kletka(p)
        p.c.restore()
    return B


def _relef(x, y, J=0.0, who="shef"):
    if who != W:
        return _rel(x, y, J, who)
    return _rel(x * 1.04, np.where(y > 0, y * 1.08, y) - 2, J, who) * 0.40


Ob._odezhda_kuski, K10.odezhda, Ob._relef = _kuski, _odezhda, _relef

_ruki = Ob.Obem._ruki


def _ruki_kl(s, put, out, M):
    r = _ruki(s, put, out, M)
    if s.who != W:
        return r
    n = 0
    for a in s.arms:  # клетка на рукавах: рукав разворачивается на лист рубашки
        P = a["ruk"]
        L_ = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P.mean(1), axis=0), axis=1))] / Ob.U
        j = np.linspace(0, 2, P.shape[1], endpoint=False)
        x = 2.4 + 8.0 * np.abs(1 - j)
        x, y = np.broadcast_arrays(x[None], (18 + np.abs((L_ % 60) - 30))[:, None])
        i = len(out) - 3 * (len(s.arms) - n)
        V, N_, u, T, G = out[i]
        u = np.stack([(x.ravel() - Ob.TB[0]) * Ob.TT + Ob.TOX, (y.ravel() - Ob.TB[1]) * Ob.TT + Ob.HOY], 1).astype("f8")
        out[i] = (V, N_, u, T, G)
        n += 1
    return r


Ob.Obem._ruki = _ruki_kl


def maska(X, m):
    """Маска на шее: три складки, проволочка сверху, резинки уходят к ушам."""
    n = K10.MK[W]["n"]
    th, u = np.linspace(-1.25, 1.25, 70), np.linspace(0, 1, 46)
    tr = 0.30 * np.abs(((u * 3.5) % 1) * 2 - 1)
    r = 1.2 * np.sin(pi * np.clip(u * 0.92 + 0.05, 0, 1)) + tr
    S, C = np.sin(th), np.cos(th)
    x = (n + 2.1 + r[:, None]) * S[None]
    z = (8.0 + 1.5 * r[:, None]) * C[None] + 0.4
    y = (0.2 + 5.0 * u[:, None]) * np.ones_like(S)[None] + 2.2 * C[None] ** 2 - 1.0
    P = np.stack([x, y, z], -1)
    N_ = Ob._norm(P)
    if N_[23, 35, 2] < 0:
        N_ = -N_
    A = m.B[:3, :3]
    f = lambda Q: Q.reshape(-1, 3) @ A.T + m.B[:3, 3]
    q = N_.reshape(-1, 3) @ np.linalg.inv(A)
    q /= np.linalg.norm(q, axis=1, keepdims=True)
    t = Ob._setka(P.shape[0], P.shape[1])
    X.add(dict(V=f(P), N=q, U=np.full((len(q), 2), -1.0), T=t, G=np.full(len(t), MASKA)))
    g = Ob_Geo()
    kr = [f(np.array([P[0, i] + [0, 0, 0.1]]))[0] for i in range(0, 70, 3)]
    g.tube(kr, 0.0016, REZ, 8)
    for s, j in ((-1, 0), (1, -1)):
        for i, dy in ((3, -4), (42, 10)):
            a = f(P[i, j][None])[0]
            b = m.lic(s * 77, 14 + dy, -8)
            g.tube([a, 0.5 * (a + b) + m.r * s * 0.004, b], 0.0011, REZ, 8)
    X.add(g.done())


def Ob_Geo():
    from lib import Geo

    return Geo()

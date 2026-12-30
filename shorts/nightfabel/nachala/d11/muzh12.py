"""Чужой мужик из клуба: лет сорока пяти, узкое длинное лицо, тёмные кудри, бордовый вельвет, расстёгнутый ворот, перстень.
Новый человек: от лиц первой части ничего не взято. Подключается к obem11, чужие файлы не трогает. kudri(X, m) — кудри поверх головы."""
from math import sin, cos, pi
import math
import numpy as np, skia
import kostyum10 as K10, golovy10 as G10, obem11 as Ob
from risunok import *
from golovy10 import _kontur, kozha, lob, soyuz
import ruki10

W = "muzh"
SKIN[W] = dict(hi="f8c8a0", base="e4b08c", mid="c88c72", shade="9c6458", deep="663640", glow="ffdcb4", ear="b4705e", line="7c4644", crease="8c5048", nose="b87862", strip="ffe0bc", lip="a45c54", lipL="d09480", socket="40402030")
TK = dict(hi="943040", base="6a1a2c", mid="501022", shade="340a16", deep="1c050c", edge="e08890", sh=("e8dcd8", "b8a8b0", "70607c"))
ruki10.TKAN[W] = K10.TKAN[W] = TK
K10.MK[W] = dict(w=0.96, W=15.6, n=5.6, v=30.0, lt=4.4)
MUZ = dict(tw=65, cw=68, jw=50, ch=19, jy=66, top=-106, by=111, sq=0.60, jr=0.0)


def golova(p, st, sv):
    T, J, pal, k = Turn(st["yaw"], 72), 7.0 * st["mo"], SKIN[W], MUZ
    C = path(T.c(*_kontur(k, J)))
    kozha(p, T, C, pal, k, J, 1.0, 10)
    lob(p, T, C, pal, -72, -24)
    ln = pal["line"]
    p.clip(C)
    for s in (-1, 1):  # впалые щёки
        p.P(pal["shade"], *T((s * 66, 16), (s * 52, 36), (s * 32, 60), (s * 40, 78), (s * 58, 60), (s * 68, 40)), a=0.42, blur=4)
    p.P(D(-50, 40, 20, 110, "00403038", "36403038"), *T((-90, 24), (-56, 44, -30, 50), (0, 44), (30, 50, 56, 44, 92, 24)), (120, 150), (-120, 150))  # щетина
    p.c.restore()
    p.T(ln, 1.2, *T((-28, -44), (-8, -49, 6, -45), (18, -42, 30, -46)), t0=0.1, t1=0.1, a=0.40)
    q = dict(ex=28.5, ey=1, ez=0.94, eo=0.92, lid=0.42, iris=("20140e", "50341e", "8c6438"), brow="1e1618", browL="5a4440", bw=1.16, bin=1.2, bou=0.4, bdy=1.5)
    for s in (-1, 1):
        glaz(p, T, s, st, q, pal)
        p.T(ln, 1.3, *T((s * 18, 15), (s * 28, 20, s * 39, 14)), t0=0.35, t1=0.3, a=0.42)
        for j in range(2):
            p.T(ln, 1.0, *T((s * 47, 1 + j * 5), (s * 54, 0 + j * 7, s * 58, 4 + j * 8)), t0=0.2, t1=0.5, a=0.38)
    nos(p, T, pal, 1.06, -10, 41)
    for s in (-1, 1):
        p.T(ln, 1.3, *T((s * 18, 41), (s * 27, 47, s * 31, 60 + J * 0.4)), t0=0.5, t1=0.25, a=0.34)
    rot(p, T, 66 + J * 0.2, st, pal, 0.92, 0.78)
    p.T(ln, 1.4, *T((-11, 90 + J), (0, 93.5 + J, 11, 90 + J)), t0=0.3, t1=0.3, a=0.6)
    H = lambda *z: T(*z, h=3)  # под кудрями тёмная шапка волос, виски чуть седые
    V = path(H((-66, 6), (-76, -30, -78, -76, -58, -102), (-34, -122, 34, -122, 58, -102), (78, -76, 76, -30, 66, 6), (59, -6), (62, -36, 56, -60, 40, -72), (16, -66, -16, -66, -40, -72), (-56, -60, -62, -36, -59, -6)))
    p.P(D(-60, -110, 60, -40, "4a3a3c", "302428", "20181e", "141016"), V)
    p.clip(V)
    for s in (-1, 1):
        p.P(X(*((-80, -58) if s < 0 else (58, 80)), *(("8c8088", "00706068") if s < 0 else ("00706068", "8c8088"))), *H((s * 90, 14), (s * 90, -34), (s * 58, -40), (s * 58, 14)), a=0.6)
    p.c.restore()
    return soyuz(C, V)


G10.GOL[W] = golova
Ob.PROF[W] = dict(
    y=[-128, -126, -122, -114, -100, -78, -52, -26, 0, 30, 58, 82, 95, 105, 112],
    f=[0, 20, 38, 55, 70, 80, 86, 88, 85, 84, 84, 85, 83, 72, 50],
    b=[0, 30, 52, 72, 90, 103, 110, 109, 103, 91, 77, 64, 55, 48, 41],
)
Ob.PROBOR[W] = (0, -60, 11.0, 0.8)
Ob.NOS[W] = 1.30
Ob.ZHIV[W] = ((-1.4, 0.4, 0.7, 1.03), (1.0, -0.2, -0.4, 0.94))
Ob.VOROT[W] = (1.8, 1.2)
Ob.SHEYA[W] = 2.0
VOL = ("5a4844", "33272a", "1a1318", "0c090c", "b0948c", "42343a")
Ob.MAT[W] = Ob._odezh(W, ("94303e", "68192a", "300a14", "14040a", "ff9c9c", "76242f"), ("f0e4e0", "c4b4bc", "6c5c74", "2c2438", "ffffff", "a898a8"), ("e8b84a", "a8741c", "4a2a0a", "241204", "fff0b8", "c08830"),
                      ("d8a860", "8a5a28", "3c2010", "1c0e08", "ffe8b0", "a87838"), VOL)
KUD = Ob.mat2(*VOL, hard=0, hiw=0.45, line=0.22)

_o_kuski, _o_od, _o_sh = Ob._odezhda_kuski, K10.odezhda, K10.sheya


def _kuski(who, zb):
    r = _o_kuski(who, zb)
    return [q for q in r if q[1] != "gal"] if who == W else r


def _grud(p, m, pal):
    """Грудь в расстёгнутом вороте белой рубашки, без цепочки."""
    n = m["n"]
    z = path([(-n - 0.2, 1), (-n * 0.60, 9, -0.3, 17.0), (n * 0.54, 9, n + 0.2, 1)])
    p.P(D(-7, 4, 6, 18, pal["base"], pal["mid"], pal["shade"]), z)
    p.clip(z)
    p.P(pal["shade"], (0.9, 0), (12, 0), (12, 24), (-0.3, 24), (0.4, 14), a=0.45)
    p.P(pal["deep"], (-12, -2), (12, -2), (12, 5.0), (0.8, 8.8), (-12, 4.4), a=0.50)
    p.c.restore()


def _odezhda(p, who, P, sv):
    if who != W:
        return _o_od(p, who, P, sv)

    def sh(p_, m, pal, y=7.6):
        _grud(p_, m, pal), _o_sh(p_, m, pal, y)

    K10.sheya = sh
    try:
        return _o_od(p, who, {**P, "loose": 1.1}, sv)
    finally:
        K10.sheya = _o_sh


Ob._odezhda_kuski, K10.odezhda = _kuski, _odezhda


def _kudri():
    """Кудри по форме головы: спереди от линии лба назад, на висках короче, лоб открыт."""
    r = np.random.default_rng(7)
    R, F = [], Ob.PROF[W]
    Y = [-128, -122, -114, -100, -78, -52, -26, 0, 40]
    sh = lambda y: np.interp(y, Y, [4, 32, 48, 63, 73, 76, 74, 71, 66])

    def tochka(y, f):
        zz = np.interp(y, F["y"], F["f"]) if cos(f) > 0 else np.interp(y, F["y"], F["b"])
        return np.array([sh(y) * sin(f), y, (zz + 3) * cos(f)])

    y = -127.0
    while y < 34:
        n_ = max(3, int(2 * pi * max(18, sh(y)) / 12.0))
        for j in range(n_):
            f = 2 * pi * (j + 0.5 * (int(y) % 2) + r.uniform(-0.25, 0.25)) / n_
            c_, y1 = cos(f), y + r.uniform(-4, 4)
            if y1 > (-74 + 10 * abs(sin(f)) if c_ > 0.45 else -34 if c_ > 0.12 else -20 if c_ > -0.25 else 34):
                continue
            c = tochka(y1, f)
            e = 0.04
            n = np.cross(tochka(y1, f + e) - tochka(y1, f - e), tochka(y1 + 1.5, f) - tochka(y1 - 1.5, f))
            n = un_(n * (1 if n @ (c - [0, -50, 0]) > 0 else -1))
            vis = y1 > -44  # на висках мельче
            kr = r.uniform(8.5, 13.0) * (0.62 if vis else 1.0)
            a = un_(np.cross(n, np.array([0.5 * sin(3.1 * f), 1.0, 0.5 * cos(2.3 * f)]) + 0.7 * r.normal(size=3)))
            b = np.cross(n, a)
            t = np.linspace(0, 2 * pi * r.uniform(0.75, 1.25), 28)
            s_ = kr * (1.0 - 0.50 * t / t[-1])
            P = c + n * (2.0 if vis else r.uniform(2.0, 9.0)) + (np.cos(t) * s_)[:, None] * a + (np.sin(t) * s_)[:, None] * b + (4.5 * np.sin(t * 0.5 + r.uniform(0, 6)) + 3 * t / t[-1])[:, None] * n
            R.append((P, r.uniform(3.1, 4.3) * (0.72 if vis else 1.0)))
        y += 8.0
    return R


un_ = lambda q: q / np.linalg.norm(q)
_KU = []


def kudri(X, m):
    if not _KU:
        for P, rr in _kudri():
            D_ = np.gradient(P, axis=0)
            D_ /= np.linalg.norm(D_, axis=1, keepdims=True)
            u = np.cross(D_, [0.31, 0.52, 0.80])
            u /= np.linalg.norm(u, axis=1, keepdims=True)
            w = np.cross(D_, u)
            a = np.linspace(0, 2 * pi, 10, endpoint=False)
            e = np.linspace(0, 1, len(P))
            q = rr * np.clip(np.minimum(e, 1 - e) * 7 + 0.15, 0, 1) ** 0.6
            Nn = np.cos(a)[None, :, None] * u[:, None] + np.sin(a)[None, :, None] * w[:, None]
            _KU.append((P[:, None] + q[:, None, None] * Nn, Nn))
    A = m.H[:3, :3]
    for V, Nn in _KU:
        t_ = Ob._setka(V.shape[0], V.shape[1], True)
        Q = V.reshape(-1, 3) @ A.T + m.H[:3, 3]
        n = Nn.reshape(-1, 3) @ np.linalg.inv(A)
        n /= np.linalg.norm(n, axis=1, keepdims=True)
        X.add(dict(V=Q, N=n, U=np.full((len(Q), 2), -1.0), T=t_, G=np.full(len(t_), KUD)))
    return X


_v_sc = Ob.Obem.v_scenu


def _v_scenu(m, X, *a, **k):
    r = _v_sc(m, X, *a, **k)
    if m.who == W:
        kudri(X, m)
    return r


Ob.Obem.v_scenu = _v_scenu

# губы и подносье той же лепки, что у главных героев, только рот ниже
import lyudi12

_f1 = Ob._forma_golovy


def _forma_g(who, P):
    r = _f1(who, P)
    if who != W:
        return r
    st = K10.mimika({**P, "dx": 0})
    Pf = r[0].copy()
    J, x, y = 6.5 * st["mo"], Pf[..., 0], Pf[..., 1]
    ax, g, S_ = np.abs(x), Ob._g, Ob._s
    # в основе губы и подбородок стоят под рот на y=57, а у него рот на 66: вместо губ выпирало место под носом. Переставить ниже
    z = -4.5 * g(x, y, 0, 58 + J * 0.3, 27, 15) + 2.0 * g(ax, y, 47, 58, 22, 20)
    z += 2.0 * g(x, y, 0, 74 + J, 18, 5) - 7.0 * g(x, y, 0, 89 + J, 21, 11) + 6.0 * g(x, y, 0, 97 + J, 19, 10)
    z += 2.4 * np.exp(-(((ax - (19 + 15 * S_(30, 66, y))) / 4.0) ** 2)) * S_(28, 38, y) * (1 - S_(62, 76, y))  # борозды у носа убрать: ловили белую дугу
    Q = Pf.copy()
    Q[..., 1] -= 9.0
    yq = Q[..., 1]
    z += lyudi12.guby(Q, J, st) - 1.7 * np.exp(-(((ax - (19 + 15 * S_(30, 66, yq))) / 4.0) ** 2)) * S_(28, 38, yq) * (1 - S_(62, 76, yq))
    Pf[..., 2] += z
    return (Pf, *r[1:])


Ob._forma_golovy = _forma_g

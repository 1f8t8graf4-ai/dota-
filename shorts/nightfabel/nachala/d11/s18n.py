"""Сцена 18 заново (31.12): лепная толпа вместо плоских спин; Юля стоит в ней спиной с плакатом, оборачивается на тебя — вся, с руками и ногами."""
from obsch14 import *
import tolpa16 as TT, s10n, ulitsa11 as Ul, bolnitsa11 as BO, yulya11 as YU, yulya14 as YU14, hvat15 as H15, lico16, kozha11 as Zh
from forma import Heap

class Razm:
    """Всё, что уже в кадре, уходит из фокуса."""

    def __init__(s, r):
        s.rr = r

    def svoy(s, comp, mk, W_, H_, jit, sj, MT, FL_, k, full):
        q = cv2.GaussianBlur(comp[..., :3], (0, 0), max(0.3, s.rr * k))
        w_ = np.ones(comp.shape[:2], bool) if mk is None else mk >= 2
        comp[w_, :3] = q[w_]


class Myag(go.Layer):
    """Ближний план не в фокусе: свои мягкие края поверх кадра."""

    def __init__(s, r, soft, **k):
        super().__init__(r, clip=(), pop=range(1, len(go.MATS) + 1), **k)
        s.soft = soft

    def svoy(s, comp, mk, W_, H_, jit, sj, MT, FL_, k, full):
        g4 = go.go4
        lut = np.zeros(len(go.MATS) + 1, "u1")
        lut[1:] = 1
        im, mid = g4.one(s.r, W_, H_, jit, sj, MT, FL_, s.key, s.S, full, s.line, k, lut=lut)
        a = (mid > 0).astype("f4")
        q = cv2.GaussianBlur(np.dstack([im[..., :3].astype("f4") * a[..., None], a]), (0, 0), max(0.3, s.soft * k))
        w_ = np.ones(a.shape, bool) if mk is None else mk >= 2
        comp[w_, :3] = np.clip(comp[w_, :3] * (1 - q[w_][:, 3:]) + q[w_][:, :3], 0, 255).astype("u1")


O18 = np.array([-9.0, 14.6, 0.0])  # где на улице стоит сцена: x и y Юли в своих осях + сюда
ESHE = ((4, -0.62, -0.80, 5, 1.0, None), (6, 0.60, -1.30, -6, 1.03, None))
C0 = np.array([0.02, 0.60, 0.0])


def fon(t, v, soft=1.6, tolpa_soft=0.0, blizkie=False, dim=1.0, bez=()):
    """Улица, свет, тени и толпа — всё в одних осях с Юлей."""
    H = Heap()
    Ul.town(H), Ul.svet(H, 26, 1)
    vs = (np.asarray(v[0]) + O18, np.asarray(v[1]) + O18, *v[2:])
    L = [go.Far((Ul.init()["pl"], H, vs, ((-9.0, 24, 2), 22.0)), soft=soft + 1.2)]
    pl = TT.mesto18()
    X = Kucha()
    TT.tolpa(X, t, np.eye(4), bez=bez)

    def teni(c):
        c.drawPaint(pt("0c0a24", 0.30))
        for i, x, y, *_ in TT.RYAD:
            s10n.pyatno(c, v, (x, y, 0.0), 0.24, 0.17, 0.55, 14)

    L.append(teni)
    a, b = migi(t)
    X.light((-1.6, 0.2, 2.3), "ffd0a0", 3.2, 0.55), X.light((-1.9, 2.0, 2.0), "4c7cff", 3.0, 0.30 + 1.2 * a), X.light((2.0, 1.8, 2.0), "ff4c58", 3.0, 0.25 + 0.9 * b)
    L.append(Near((pl, X, v, ((0, 1.8, 1.2), 3.0)), line=0.005, key=911))
    if tolpa_soft > 0:
        L.append(Razm(tolpa_soft))
    return L


def migi(t):
    return max(0.0, sin(2 * pi * 1.15 * t)) ** 2, max(0.0, sin(2 * pi * 1.15 * t + pi)) ** 2


def blizkie(t, v, soft):
    pl = TT.mesto18()
    X = Kucha()
    TT.tolpa(X, t, np.eye(4), bez=range(len(TT.RYAD)), eshe=ESHE)
    X.light((-0.9, -1.8, 2.1), "9cb4ff", 2.0, 0.5), X.light((1.6, -0.2, 2.0), "ff6c60", 2.0, 0.7)
    return Myag((pl, X, v, ((0, -1.0, 1.2), 1.2)), soft, line=0.005, key=912)


def shest(m, X, G, t):
    """Рейка плаката в её левой руке: кулак вокруг рейки, плакат над головой."""
    P = np.array([0.285, 0.420, 1.085])
    h = H15.H("прут б", 1, m.k)
    K = H15.Kp(h, P, (0, 0, 1.0), (-0.30, -1.0, 0.0))
    import ruka17 as R17
    st = Obem("yulya", C0 + np.array([0, 0, 1.400]), dict(open=0.4), fwd=(0, -1, 0), lean=2, k=0.94)
    I = np.eye(4)
    W, f, b = R17.dovernut(st, 1, h.na(K), I, P, P + [0.1, -1.6, 0.35], os=(0, 0, 1.0), kluch="рейка", pole=(0.55, 0.25, -0.75), r=0.012)
    W, f, b = (G @ np.r_[W, 1])[:3], G[:3, :3] @ f, G[:3, :3] @ b
    m.ruka(1, W, [(h.imya, 1.0)], f, b, None, tuple(G[:3, :3] @ np.array([0.55, 0.45, -0.75])))
    return G @ T_(*P)


def yulya_rost(t, v, T0, T1):
    """Спиной, услышала, обернулась: вся фигура."""
    n = t - T0
    q = 1.0 if n >= 0 else 0.0  # 31.12: на месте не крутится. Спина, склейка, и она уже лицом: доворачивает только голову
    gol = 1.0
    dg = 1 - io_(n, 0.0, 0.34)
    ug = 176 * (1 - q)
    G = T_(*C0) @ R_("z", ug) @ T_(*(-C0))
    a = rad_(ug)
    f = np.array([sin(a), -cos(a), 0.0])
    mg = gorb(n, 0.86, 1.02)
    P = dict(look=0.45 * dg * q, lookY=0.02, open=0.48 * (1 - 0.95 * mg), mouth="spok", wi=0.0, by=-0.12, bi=-0.20, bo=0.05, browUp=0.0)
    m = Obem("yulya", C0 + np.array([0, 0, 1.400 + 0.002 * sin(2.2 * t)]), P, fwd=tuple(f), lean=2, roll=-1.0, yaw=(4 - 26 * dg) * q, nod=1, tilt=(-4 + 5 * dg) * q, k=0.94, L=(-0.70, -0.55, 0.46))
    X = Kucha()
    MP = shest(m, X, G, t)
    w = G[:3, :3]
    m.ruka(-1, (G @ np.array([-0.205, 0.575, 0.830, 1]))[:3], [("relax", 1.0)], un(w @ np.array([-0.05, -0.12, -1.0])), un(w @ np.array([-1.0, -0.2, 0.0])), None, tuple(w @ np.array([-0.6, 0.7, -0.2])))
    m.v_scenu(X), YU.pryadi(X, m, t)
    s10n.nogi_yuli(X, G @ T_(0.026, 0.615, 0))
    return m, X, MP


def plakat_yuli(t, v, MP):
    """Её плакат лежит на том же листе, что у толпы."""
    pl = TT.mesto18()
    X = Kucha()
    X.add(TT.plakat3(0), MP @ R_("y", 2.0 * sin(2.1 * t)))
    X.light((-0.8, -0.3, 2.6), "ffd8b0", 2.4, 0.5)
    return Near((pl, X, v, (tuple(MP[:3, 3] + [0, 0, 0.8]), 0.8)), line=0.004, key=913)

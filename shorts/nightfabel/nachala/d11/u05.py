"""Финал, сцены 6–7: «Попробуй что-нибудь новое» говорит Вадим → «Всего один шаг. Крошечный»: его стакан делает шажок и чокается с твоим →
«И кладёт руку тебе на колено» одним движением → «Вадим бы так не сделал»: рука крупно → ты моргаешь → та же рука, но рукав бордовый и перстень →
взгляд вверх: чужой мужик."""
from u04 import *
import u04, u02, f01, f08, muzh12 as MZ, nogi11 as N11
from u01 import _U, _D, _F

A1, A2, A3, ZAKR, OTKR, LIC, DUR = 2.10, 3.72, 5.46, 7.52, 7.80, 8.10, 9.50
f08.ZAKR, f08.OTKR = ZAKR, OTKR
SLOVA5 = [("Попробуй", 0.14, 0.62), ("что-нибудь", 0.66, 1.12), ("новое", 1.16, 1.62), ("Всего", 2.16, 2.42), ("один", 2.46, 2.68), ("шаг", 2.72, 3.02), ("Крошечный", 3.16, 3.66)]
_lp = u04.lampy4
u04.lampy4 = lambda X, who: _lp(X, "vadim" if who == "muzh" else who)
DX = np.array([-0.52, 0.25, 0.0])  # на диване вы сидите углом: в кадрах с коленом стол левее


# ------------------------------------------------------------ он говорит
def v1(t):
    """«Попробуй что-нибудь новое»: Вадим через стол, чуть ближе; к концу взгляд опускается на стаканы."""
    init4()
    tq = tq_(t)
    o, f = rot_slov(tq, SLOVA5)
    q = io_(tq, 1.62, 2.0)
    m = odin(("у5в", tq), lambda: govorit(tq, o, q))
    k = io_(t, -0.2, A1 + 0.2)
    v = (np.array([0.075, -1.120 + 0.050 * k, 5.335 - 0.002 * k]), np.array([0.052, 0.240, 5.252]), 18.0 - 0.6 * k, -0.5 + 0.7 * k)  # по пояс: титр ложится на пиджак, а не на стакан
    return mesto(tq, v, m)[0]


def govorit(t, o, q=0.0):
    u04.SLOVA_, s_ = None, u04.SLOVA[:]
    u04.SLOVA[:] = [(w, a, b) for w, a, b in SLOVA5]
    r_, u04.RECH = u04.RECH, -1.0
    try:
        return vadim4(t, 1.0 + 0.05 * sin(1.1 * t), nod=2.0 * q)
    finally:
        u04.SLOVA[:], u04.RECH = s_, r_


# ------------------------------------------------------------ шажок стакана
SH0, SH1 = 2.62, 3.16  # стакан пошёл; чокнулся
S2 = np.array([0.062, -0.300])  # твой стакан


def v2(t):
    """«Всего один шаг. Крошечный»: он двигает стакан к твоему. На «Крошечный» стаканы чокаются."""
    init4()
    tq = tq_(t)
    k = io_(t, A1 - 0.1, A2 + 0.1)
    p = io_(tq, SH0, SH1) ** 1.3
    y0, y1 = 0.050, S2[1] + 0.0905
    C = np.array([mix(SG[0] + 0.030, S2[0] - 0.012, p), mix(y0, y1, p)])
    zv = max(0.0, tq - SH1)
    kol = 0.16 * exp(-4.5 * zv) * sin(24 * zv) if zv > 0 else -0.14 * sin(pi * cl((tq - SH0) / (SH1 - SH0)))
    M1 = T_(C[0], C[1], ZT + 0.0006)
    M2 = T_(S2[0], S2[1] - 0.004 * (1 - exp(-9 * zv)), ZT + 0.0032)
    m = odin(("у5ш", tq), lambda: Obem("vadim", np.array([0.080, 0.400, 5.330]), dict(open=0.4), lean=24, L=(-0.45, -0.62, 0.64)))
    if not m.arms:
        fk, b, W = hvat()
        D_ = M1 @ T_(-SG[0], -SG[1], -ZT)
        m.ruka(-1, (D_ @ np.r_[W, 1])[:3], [("стакан2", 1.0)], D_[:3, :3] @ fk, D_[:3, :3] @ b, None, (-0.42, 0.60, -0.55))
    v = (np.array([0.480 - 0.020 * k, -0.560 + 0.020 * k, ZT + 0.255]), np.array([0.040, -0.215, ZT + 0.004]), 26.5 - 1.5 * k, 2.0 - 2.0 * k)  # сбоку: видно, как стаканы сходятся
    st_, sv_ = ZH.STAKAN2, u04.kacha4
    L, pl, c_ = mesto2(tq, v, m)
    L.append(Stakan(v, M1, tq, (pl, pered(m, M1[:3, 3], cam(v).E), v, c_), np.array([0.0, kol]), line=0, key=191))
    L.append(Stakan(v, M2, tq, pusto(pl, v, c_), np.array([0.0, 0.9 * kol if zv > 0 else 0.0]), line=0, key=192))
    return L


def pusto(pl, v, c_):
    return (pl, Kucha().add(ZH.init()["огонь"], T_(0, 0, -50)), v, c_)


def mesto2(t, v, m):
    """Тот же стол без стаканов: mesto с выключенным вторым стаканом."""
    s_, ZH.STAKAN2 = ZH.STAKAN2, tuple(S2)
    try:
        L, pl, c_ = mesto(t, v, m, stak=False)
    finally:
        ZH.STAKAN2 = s_
    return [q for q in L if getattr(q, "S", None) != 157 and not (isinstance(q, Stakan))], pl, c_


# ------------------------------------------------------------ колено
def telo(t, kto):
    """Корпус рядом с тобой, правая у стакана, левая ложится на колено; у обоих одна поза."""
    t1 = min(t, ZAKR)
    kv = io_(t1, 6.46, 6.62) * (1 - io_(t1, 6.70, 6.95))
    vz = io_(t, LIC + 0.45, LIC + 0.95) if kto == "muzh" else 0.0
    P = dict(look=0.0, lookY=0.05, open=0.48 + 0.10 * vz, mouth="spok", talk=0.0, bi=-0.10 * vz, bo=0.05, by=-0.05 - 0.45 * vz, tag=0)
    nk = np.array([0.035, 0.370, 5.330 + 0.003 * sin(2.1 * t)])
    m = Obem(kto, nk, P, lean=21, roll=1.2, yaw=0 if kto == "vadim" else 3, nod=-12, tilt=-2 + 4 * vz, L=(-0.45, -0.62, 0.64))
    m.ruka(-1, (-0.175, 0.045, ZT + 0.040), [("lezh", 1.0)], un(np.array([0.35, -0.93, -0.05])), un(np.array([0.0, -0.05, 1.0])), ZT, (-0.95, 0.45, -0.50))
    k = io_(t, A2 + 0.18, A2 + 1.22)
    L = np.array([0.222, -0.098, 4.915])
    W = vlerp((0.345, 0.230, 5.020), L, k) + np.array([0, 0, 0.060 * sin(pi * k)])
    fing, back = un(np.array([-0.16, -0.97, -0.10 - 0.22 * (1 - k)])), un(np.array([0.10, -0.12, 0.98]))
    poza = [("press", k), ("relax", 1 - k)] if k < 1 else [("press", 1.0)]
    if A3 + 0.35 < t < ZAKR:  # большой палец поглаживает
        q = 0.5 - 0.5 * cos(2 * pi * (t - A3 - 0.35) / 0.80)
        poza = [("press", 1 - 0.55 * q), ("open2", 0.55 * q)]
    m.ruka(1, W, poza, fing, back, None, (0.95, 0.10, -0.35), opora=f08.opora(0.0) if k >= 1 else None, lech=1.0)
    return m


def kolenki(t):
    init4(), f01.init()
    tq = tq_(t)
    kto = "vadim" if t < 0.5 * (ZAKR + OTKR) else "muzh"
    if t < A3:  # опускаешь глаза
        k = io_(t, A2 - 0.1, A2 + 0.9)
        v = (vlerp((0.085, -0.660, 5.430), (0.100, -0.610, 5.370), k), vlerp((0.120, -0.060, 4.860), (0.165, -0.140, 4.810), k), mix(38.0, 33.0, k), -4.0 + 1.0 * k)
    else:
        k, d = io_(t, A3 - 0.1, LIC), io_(t, LIC, LIC + 0.24)
        a = (vlerp((-0.060, -0.575, 5.075), (-0.035, -0.550, 5.060), k), np.array([0.205, -0.090, 4.862]), 25.5 - 1.5 * k, -2.0 + 1.0 * k)
        b = (np.array([0.105, -0.735, 5.440]), np.array([0.026, 0.440, 5.300]), 22.0 - 0.6 * io_(t, LIC + 0.2, DUR), 0.0)
        v = (vlerp(a[0], b[0], d), vlerp(a[1], b[1], d), mix(a[2], b[2], d), mix(a[3], b[3], d))
    m = odin(("у5к", tq), lambda: telo(tq, kto))
    pl = Ob.holst(_D["пл"])
    pl.L = np.array((-0.45, -0.62, 0.64))
    Ob.holst_kadr(("у5к", tq), m)
    Zh.vkl((Ob.MAT[kto]["kozha"],), [(*q[:4], 0.10 * q[4]) for q in Zh.pyatna(m)[:6]], (Ob.MAT[kto]["kist"],))
    kr = 1.0 if kto == "muzh" else 0.0
    X = Kucha()
    X.add(_U["стол"], T_(*DX)).add(_F["зал"]).add(nogi_ego(kto), T_(0.03, 0.430, FL))
    f08.nogi(X, 0.0)
    m.v_scenu(X)
    if kto == "muzh":
        f08.persten(X, m)
    J = ZH.init()
    W_ = Kucha()
    W_.add(J["бутылка"], T_(-0.330, 0.150, ZT) @ R_("z", 14)).add(J["свеча"], T_(-0.130, 0.200, ZT)).add(J["огонь"], T_(-0.130, 0.200, ZT + 0.05) @ np.diag([1, 1, 1 + 0.14 * sin(9.3 * t), 1])).add(J["подставка"], T_(-0.110, -0.235, ZT))

    def lam(Q):
        u04.lampy4(Q, "vadim"), Q.light((0.30, -0.42, 5.55), "ffe2c8", 1.3, 0.50), Q.light((-0.13, 0.19, ZT + 0.09), "ffa050", 0.42, 0.55)
        return Q

    lam(X), lam(W_)
    kino.look(vin=0.30, con=0.16, sat=1.06, bloom=0.14)
    c_ = ((0.05, 0.1, 5.0), 1.20)
    H_ = Heap()
    K2.zal(H_, t, v[0], krasn=0.6 * kr)
    S_l = ZH.sosedi(Kucha(), t)
    L = [Far((K2._R["pl"], H_, v, ((0, 14, 2), 16.0)), soft=7.0, dim=0.82, over=(lambda f: lambda c: f(c))(K2.luchi(v, t))), Bliz((J["пл"], S_l, v, ((0, 2.8, 5.1), 2.0)), 5.0, line=0.004, key=195)]
    L += [Near((pl, X, v, c_), line=0.006, key=193), Near((J["пл"], W_, v, c_), line=0.004, key=194)]
    L.append(Stakan(v, T_(-0.110, -0.235, ZT + 0.0030), t, (pl, X_ruk(m), v, c_), np.zeros(2), line=0, key=196))
    return L


def nogi_ego(kto):
    """Ноги того, кто рядом: брюки под его пиджак, на полу ботинки."""
    k = "ноги " + kto
    if k not in _U:
        g = Geo()
        N11.sidit(g, Ob.MAT[kto]["tkan"], z=0.500, kn=(0.128, -0.420, 0.505), st=(0.135, -0.440), y0=0.02, sm=0.05)
        _U[k] = g.done()
    return _U[k]


def X_ruk(m):
    """Обе руки: там, где они перед стаканом, стакан закрыт."""
    X = Kucha()
    for V_, N_, u_, T__, G_ in m.detali()[-3 * len(m.arms) :]:
        X.add(dict(V=V_, N=N_, U=u_, T=T__, G=G_))
    return X


for f_ in (v1, v2, kolenki):
    f_.build = init4
SHOTS = [(v1, 0.0, None), (v2, A1, None), (kolenki, A2, None)]
TITLES = []
top = f08.veki

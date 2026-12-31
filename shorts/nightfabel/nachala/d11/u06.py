"""Финал, сцена 8: «И ты бьёшь его так» твой кулак, голова уходит → «будто это он вчера» локоть сбивает стакан, тот съезжает к краю →
«нажал на газ» педаль, но штанина бордовая → стакан об пол."""
from u05 import *
from u01 import _U, _D, _F, krugP
import u05, u04, f01, f08, muzh12 as MZ, chasy12 as CH12, pedali11 as Pd, salon11 as Sa

UD, B1, B2, B3, DUR = 0.56, 1.02, 2.24, 3.14, 3.80  # удар; стол; педаль; пол
LOK, KRAI = 1.18, 1.70  # локоть задел стакан; стакан на краю
NAZH = 2.62  # педаль пошла вниз
OB = 3.30  # об пол
kist10.POZY.setdefault("kulak", dict(index=(1, 58, 78, 40), middle=(0, 62, 80, 42), ring=(-1, 66, 82, 42), little=(-3, 68, 82, 42), thumb=(-6, 46, 6, 34, 30)))
CS = np.array([-0.110, -0.235])
BUT = (-0.330, 0.150)
OT = un(np.array([CS[0] - (ST[0] + DX[0]), CS[1] - (ST[1] + DX[1]), 0.0]))  # от середины стола к ближнему краю


D_KR = RT - 0.030 - np.hypot(CS[0] - (ST[0] + DX[0]), CS[1] - (ST[1] + DX[1]))  # сколько стакану ехать до края


def polet(t):
    """После удара: 0 — сидит, 1 — отлетел на спинку."""
    n = t - UD
    return 0.0 if n < 0 else 1 - exp(-n * 7.5)


def skol(t):
    return 1 - (1 - cl((t - LOK) / (KRAI - LOK))) ** 1.8


def muzh8(t):
    p, n = polet(t), max(t - UD, 0.0)
    if t >= B1:
        return hlop(t)
    q = io_(t, 0.04, 0.30)  # увидел кулак
    P = dict(look=0.10 * q * (1 - p) - 0.3 * p, lookY=0.05, open=mix(0.60 + 0.30 * q, 0.05, min(1, p * 1.6)), mouth="spok", talk=0.35 * p, bi=0.05, bo=0.05, by=-0.5 * q + 0.9 * p, tag=0)
    nk = np.array([0.035, 0.370, 5.330]) + p * np.array([-0.150, 0.210, -0.055])
    kr = exp(-n * 5) * sin(n * 21) if n > 0 else 0
    m = Obem("muzh", nk, P, lean=21 - 30 * p, roll=1.2 - 20 * p, yaw=3 - 50 * p - 7 * kr, nod=-12 + 4 * p + 5 * kr, tilt=-2 - 17 * p, L=(-0.45, -0.62, 0.64))
    a = io_(t, LOK - 0.16, LOK + 0.34)
    W = vlerp((-0.175, 0.045, ZT + 0.040), (-0.330, 0.020, ZT + 0.120), p) + a * np.array([0.10, -0.06, -0.05])
    m.ruka(-1, W, [("lezh", 1 - p), ("open2", p)] if 0 < p < 1 else [("lezh", 1.0)] if p == 0 else [("open2", 1.0)], un(vlerp((0.35, -0.93, -0.05), (-0.45, -0.80, 0.45), p)), un(vlerp((0, -0.05, 1), (-0.35, 0.25, 0.9), p)), None if p else ZT, (-0.95, 0.45, -0.50))
    u = min(1.0, io_(t, 0.16, 0.42) * 0.35 + p)  # левая уходит с колена и взлетает
    W = vlerp((0.222, -0.098, 4.935), (0.330, 0.060, 5.020), u)  # левая остаётся внизу: взлетев, она торчала трубой
    m.ruka(1, W, [("press", 1 - u), ("open2", u)] if 0 < u < 1 else [("press", 1.0)] if u == 0 else [("open2", 1.0)], un(vlerp((-0.16, -0.97, -0.10), (0.30, -0.45, 0.85), u)), un(vlerp((0.10, -0.12, 0.98), (0.10, 0.90, 0.40), u)), None, (0.95, 0.10, -0.35))
    return m


def hlop(t):
    """Валится на стол, ладонь хлопает рядом со стаканом и сгребает его к краю."""
    q, a = io_(t, B1 - 0.10, LOK), io_(t, LOK, KRAI)
    nk = vlerp((-0.120, 0.500, 5.330), (-0.150, 0.360, 5.255), a)
    m = Obem("muzh", nk, dict(look=-0.3, open=0.1, mouth="spok", talk=0.3), lean=20 + 8 * a, roll=-8, yaw=-20, nod=6, tilt=-6, L=(-0.45, -0.62, 0.64))
    W = vlerp((-0.300, 0.020, ZT + 0.150), (-0.262, -0.075, ZT + 0.040), q) + OT * D_KR * min(skol(t), 0.72) * (t > LOK) + np.array([0, 0, 0.012]) * a
    m.ruka(-1, W, [("open2", 1 - q), ("lezh", q)] if 0 < q < 1 else [("lezh", 1.0)] if q else [("open2", 1.0)], un(vlerp((0.30, -0.90, 0.25), (0.55, -0.83, -0.04), q)), un(vlerp((-0.1, 0.1, 1), (0, -0.05, 1), q)), None if q < 1 else ZT, (-0.95, 0.45, -0.20))
    m.ruka(1, (0.300, 0.150, 4.960), [("press", 1.0)], un(np.array([0.1, -0.97, -0.10])), un(np.array([0.10, -0.12, 0.98])), None, (0.95, 0.10, -0.35))
    return m


def kulak8(t, E):
    """Твоя правая: сжалась внизу кадра, отошла и ушла вперёд."""
    zam = io_(t, 0.10, 0.34)
    k = cl((t - 0.40) / (UD - 0.40)) ** 1.7
    ot = io_(t, UD + 0.05, UD + 0.40)
    W = vlerp(vlerp(vlerp((0.255, -0.330, 5.170), (0.290, -0.470, 5.285), zam), (0.092, 0.160, 5.372), k), (0.225, -0.260, 5.215), ot)
    m = Obem("vadim", np.array([E[0] + 0.02, E[1] - 0.05, E[2] - 0.13]), dict(open=0.5), fwd=(0, 1, 0), lean=10)
    m.tolko = True
    s_ = max(zam, k)
    m.ruka(-1, W, [("kulak", 1.0)], un(vlerp((-0.10, 0.80, 0.58), (-0.20, 0.97, 0.06), s_)), un(vlerp((0.30, -0.30, 0.90), (0.16, -0.02, 0.98), s_)), None, (0.75, -0.25, -0.60))
    return m


def dvor(t, v, m, stak=None, kulak=None):
    """Стол углом, диван, соседи — как в u05.kolenki; stak — место твоего стакана и наклон виски."""
    pl = Ob.holst(_D["пл"])
    pl.L = np.array((-0.45, -0.62, 0.64))
    Ob.holst_kadr(("у6м", tq_(t)), m)
    Zh.vkl((Ob.MAT["muzh"]["kozha"],), [(*q[:4], 0.10 * q[4]) for q in Zh.pyatna(m)[:6]], (Ob.MAT["muzh"]["kist"],))
    X = Kucha()
    X.add(_U["стол"], T_(*DX)).add(_F["зал"]).add(nogi_ego("muzh"), T_(0.03, 0.430, FL))
    f08.nogi(X, 0.0)
    m.v_scenu(X)
    f08.persten(X, m)
    J = ZH.init()
    dr = 0.004 * exp(-max(t - LOK, 0) * 6) * sin(max(t - LOK, 0) * 50) if t > LOK else 0  # стол вздрогнул
    W_ = Kucha()
    W_.add(J["бутылка"], T_(*(BUT if t < B1 else (-0.660, -0.150)), ZT) @ R_("x", 300 * dr) @ R_("z", 14)).add(J["свеча"], T_(-0.130, 0.200, ZT)).add(J["огонь"], T_(-0.130, 0.200, ZT + 0.05) @ np.diag([1, 1, 1 + 0.14 * sin(9.3 * t), 1])).add(J["подставка"], T_(*CS, ZT))
    for Q in (X, W_):
        u04.lampy4(Q, "vadim"), Q.light((0.30, -0.42, 5.55), "ffe2c8", 1.3, 0.50), Q.light((-0.13, 0.19, ZT + 0.09), "ffa050", 0.42, 0.55)
    kino.look(vin=0.30, con=0.16, sat=1.06, bloom=0.14)
    c_ = ((0.05, 0.1, 5.0), 1.20)
    H_ = Heap()
    K2.zal(H_, t, v[0], krasn=0.6)
    L = [Far((K2._R["pl"], H_, v, ((0, 14, 2), 16.0)), soft=7.0, dim=0.82, over=(lambda f: lambda c: f(c))(K2.luchi(v, t))), Bliz((J["пл"], ZH.sosedi(Kucha(), t), v, ((0, 2.8, 5.1), 2.0)), 5.0, line=0.004, key=195)]
    L += [Near((pl, X, v, c_), line=0.006, key=193), Near((J["пл"], W_, v, c_), line=0.004, key=194)]
    if stak:
        L.append(Stakan(v, stak[0], t, (pl, X_ruk(m), v, c_) if t < B1 else pusto(pl, v, c_), stak[1], stol=(ST[0] + DX[0], ST[1] + DX[1], RT - 0.012), line=0, key=196))
    if kulak:
        Y = Kucha()
        kulak.v_scenu(Y)
        u04.lampy4(Y, "vadim"), Y.light((0.30, -0.42, 5.75), "ffe2c8", 1.3, 0.70)
        L.append(Near((pl, Y, v, c_), line=0.007, key=197))
    return L


def init6():
    init4(), f01.init(), Pd.init()


# ------------------------------------------------------------ удар
def u1(t):
    init6()
    tq = tq_(t)
    n = max(t - UD, 0.0)
    sh = np.array([-0.020 * sin(n * 44), 0, 0.016 * sin(n * 37 + 1)]) * exp(-n * 8) if n else np.zeros(3)
    k, p = io_(t, 0.0, 0.40), polet(t)
    v = (np.array([0.105, -0.735 + 0.10 * cl((t - 0.42) / 0.16), 5.440]) + 0.4 * sh, vlerp((0.026, 0.440, 5.300), (0.050, 0.440, 5.270), k) + np.array([-0.07, 0, -0.03]) * p + sh, mix(21.4, 30.0, k), 0.0 + 5.0 * p * exp(-n * 3))
    m = odin(("у6м", tq), lambda: muzh8(tq))
    ku = odin(("у6к", tq), lambda: kulak8(tq, v[0]))
    L = dvor(t, v, m, (T_(*CS, ZT + 0.0030), np.zeros(2)), ku)
    return L


def vspyshka(c, t):
    """Удар: один кадр света."""
    n = t - UD
    if -0.004 <= n < 0.075:
        c.drawRect(skia.Rect.MakeWH(1080, 1920), pt("fff0dc", 0.62 * (1 - n / 0.075)))


# ------------------------------------------------------------ стакан едет к краю
def put_st(t):
    """Где стакан: толчок, скольжение к краю стола, повис и накренился."""
    s_ = skol(t)
    d = D_KR * s_
    a = 44.0 * in_(t, KRAI - 0.06, B2, 1.7) + (5.0 * sin((t - LOK) * 26) * exp(-(t - LOK) * 5) if t > LOK else 0)
    P = np.array([*CS, ZT + 0.0008 + 0.0022 * (1 - s_)]) + OT * d
    u = math.degrees(math.atan2(OT[0], -OT[1]))  # ось наклона: через нижний край со стороны пола
    r = 0.0400
    M = T_(*P) @ R_("z", u) @ T_(0, -r, 0) @ R_("x", a) @ T_(0, r, 0) @ R_("z", -u)
    v_ = 0.22 * sin((t - LOK) * 17) * exp(-(t - LOK) * 3.0) if t > LOK else 0
    return M, OT[:2] * v_  # уклон виски в мире: сам напиток остаётся ровным


def u2(t):
    init6()
    tq = tq_(t)
    k = io_(t, B1, B2)
    sh = 0.005 * exp(-max(t - LOK, 0) * 7) * np.array([sin(t * 60), 0, sin(t * 47)]) * (t > LOK)
    P = np.array([*CS, ZT]) + OT * 0.05
    v = (P + np.array([0.330 - 0.03 * k, -0.330 + 0.02 * k, 0.150 - 0.030 * k]) + sh, P + np.array([-0.010, 0.0, 0.012 - 0.022 * k]) + sh, 30.0 - 2.5 * k, -4.0 + 8.0 * k)
    m = odin(("у6м", tq), lambda: muzh8(tq))
    return dvor(t, v, m, put_st(tq))


# ------------------------------------------------------------ педаль
def u3(t):
    """Та самая педаль, но жмёт бордовая штанина."""
    init6()
    n = t - NAZH
    nj = in_(t, NAZH, NAZH + 0.13, 1.7)
    ot = 0.05 * exp(-(n - 0.13) * 14) * sin((n - 0.13) * 50) if n > 0.13 else 0
    ug = mix(41 + 1.2 * sin(t * 13), 16.0, nj) + 25 * ot
    k = cl((t - B2) / (B3 - B2))
    dr = (0.0024 if n > 0.10 else 0.0007) * np.array([sin(t * 83), 0, sin(t * 97)])
    C0 = np.array([0.0, 0.150, 0.110])
    az, el, R_k = math.radians(-24 + 5 * k), math.radians(19), 0.600 - 0.05 * io_(k, 0, 1)
    sh = 0.006 * exp(-max(n - 0.12, 0) * 7) * np.array([sin(n * 55), 0, sin(n * 44)]) * (n > 0.12)
    E = C0 + R_k * np.array([cos(az) * cos(el), sin(az) * cos(el), sin(el)]) + sh + dr
    X = Heap()
    b_, Pd.BRUM = Pd.BRUM, Ob.MAT["muzh"]["tkan"]
    try:
        Pd.polozhi(X, np.eye(4), ug)
    finally:
        Pd.BRUM = b_
    X.light((0.42, -0.22, 0.60), "ffd8b4", 1.6, 1.05), X.light((-0.30, 0.34, 0.55), "7c9cff", 1.5, 1.05), X.light((0.10, 0.40, 0.42), "ff6450", 0.9, 0.18 + 0.50 * nj)
    kino.look(vin=0.36, con=0.16, sat=1.08, bloom=0.12)
    return [Near((Sa.init()["pl"], X, (E, C0 + 0.6 * sh, 50 - 3 * k, 2.0 - 2.0 * k), ((0, 0.15, 0.15), 0.62), None), line=0.003, key=198)]


# ------------------------------------------------------------ об пол
SDV = np.array([0.0, 0.0, ZT - FL])  # стакан умеет отражаться на высоте стола: поднимаем пол к ней
PAD = np.array([*(CS + OT[:2] * 0.115), ZT])


def _oskolki():
    r = np.random.default_rng(11)
    R = []
    for i in range(34):
        a, h = r.uniform(0, 2 * pi), r.uniform(0.004, 0.085)
        n_, L_ = r.integers(3, 6), r.uniform(0.007, 0.021)
        P = np.array([[L_ * r.uniform(0.6, 1.2) * cos(q), L_ * r.uniform(0.6, 1.6) * sin(q), 0] for q in np.sort(r.uniform(0, 2 * pi, n_))])
        V = np.array([cos(a), sin(a), 0]) * r.uniform(0.25, 1.05) + [0, 0, r.uniform(0.35, 1.55)]
        R.append((np.array([0.036 * cos(a), 0.036 * sin(a), h]), P, V, un(r.normal(size=3)), r.uniform(200, 900), r.uniform(0, 360)))
    K = [(np.array([0.02 * cos(a), 0.02 * sin(a), 0.03]), np.array([cos(a), sin(a), 0]) * r.uniform(0.15, 0.8) + [0, 0, r.uniform(0.5, 1.7)], r.uniform(0.0022, 0.0068)) for a in r.uniform(0, 2 * pi, 46)]
    return R, K


OSK = _oskolki()


def _let(p, V, n, z0=0.003):
    """Полёт с тяжестью и одним низким отскоком."""
    q = p + V * n + np.array([0, 0, -4.9 * n * n])
    if q[2] < z0:
        t0 = (V[2] + math.sqrt(max(V[2] ** 2 + 19.6 * (p[2] - z0), 0))) / 9.8
        n2, v2 = n - t0, 0.22 * abs(V[2] - 9.8 * t0)
        h = max(v2 * n2 - 4.9 * n2 * n2, 0)
        q = p + V * t0 + V * [1, 1, 0] * 0.25 * (1 - exp(-6 * n2)) / 1.5
        q[2] = z0 + h
    return q


def luzha(n):
    a = np.linspace(0, 2 * pi, 60, endpoint=False)
    r = 0.105 * (1 - exp(-n * 9)) * (1 + 0.20 * np.sin(3 * a + 1) + 0.13 * np.sin(5 * a + 2.2) + 0.08 * np.sin(8 * a))
    return np.stack([1.25 * r * np.cos(a), r * np.sin(a), 0 * a + 0.0006], 1) + PAD


def bryzgi(v, n):
    """Осколки, капли и лужа поверх кадра."""
    w = cam(v)

    def pr_(P):
        c = (np.atleast_2d(P) - w.E) @ w.R.T
        return np.stack([w.W / 2 + w.F * c[:, 0] / c[:, 2], w.H / 2 - w.F * c[:, 1] / c[:, 2]], 1), c[:, 2]

    def f(c):
        L_ = krugP(pr_(luzha(n))[0])
        c.drawPath(L_, pt("0a0410", 0.45, blur=14)), c.drawPath(L_, pt("b8651c", 0.62)), c.drawPath(L_, pt("ffd08a", 0.75, w=3.0))
        q = krugP(pr_(PAD + (luzha(n) - PAD) * [0.62, 0.55, 1] + [0.012, 0.010, 0])[0])
        c.drawPath(q, pt("ffb650", 0.42, blur=9))
        d = []
        for p0, V, r in OSK[1]:
            q = PAD + _let(p0, V, n, 0.001)
            d.append((np.linalg.norm(q - w.E), 0, q, r, None))
        for p0, P, V, o, sk, f0 in OSK[0]:
            q = PAD + _let(p0, V, n)
            lez = q[2] < ZT + 0.004
            d.append((np.linalg.norm(q - w.E), 1, q, P, (Rotation(o, f0 + sk * min(n, 0.32)) if not lez else Rotation(np.array([0, 0, 1.0]), f0))))
        for _, tip, q, P, R_o in sorted(d, key=lambda e: -e[0]):
            if tip == 0:
                xy, zz = pr_(q)
                r = w.F * P / zz[0]
                x, y = map(float, xy[0])
                c.drawPath(ell(x, y, r, r * 1.12), pt("c06a1c", 0.92)), c.drawPath(ell(x - r * 0.3, y - r * 0.35, r * 0.34, r * 0.3), pt("ffe6b0", 0.95))
                continue
            G_ = pr_(q + P @ R_o.T)[0]
            t_ = krugP(G_)
            k = abs((R_o @ np.array([0, 0, 1.0])) @ un(w.E - q))
            c.drawPath(t_, pt("a9b6f4", 0.22 + 0.30 * k)), c.drawPath(t_, pt("ffffff", 0.95, w=2.2)), c.drawLine(*map(float, G_[0]), *map(float, G_[1]), pt("8fe0ff", 1, w=3.6))

    return f


def Rotation(o, ug):
    a = math.radians(ug)
    K_ = np.array([[0, -o[2], o[1]], [o[2], 0, -o[0]], [-o[1], o[0], 0]])
    return np.eye(3) + sin(a) * K_ + (1 - cos(a)) * K_ @ K_


def u4(t):
    init6()
    n = t - OB
    nm = 0.72 * max(n, 0)  # чуть медленнее жизни, чтобы успеть разглядеть
    sh = np.array([-0.004 * sin(n * 60), 0, 0.006 * sin(n * 47)]) * exp(-n * 9) if n > 0 else np.zeros(3)
    k = cl((t - B3) / (DUR - B3))
    v = (PAD + np.array([0.200, -0.520 + 0.05 * k, 0.135]) + sh, PAD + np.array([0.0, 0.0, 0.030]) + sh, 40.0 - 2 * k, 5.0 - 3 * k)
    pl = Ob.holst(_D["пл"])
    pl.L = np.array((-0.45, -0.62, 0.64))
    Sd = T_(*SDV)
    X = Kucha()
    X.add(_U["стол"], Sd @ T_(*DX)).add(_F["зал"], Sd).add(nogi_ego("muzh"), Sd @ T_(0.03, 0.430, FL))
    if n > 0:
        r = np.random.default_rng(3)
        for i in range(3):
            a = 2.1 * i + 0.4
            q = PAD + _let(np.array([0.012 * cos(a), 0.012 * sin(a), 0.03]), np.array([0.42 * cos(a), 0.42 * sin(a), 0.9 + 0.25 * i]), nm, 0.012)
            X.add(_F["лёд"], T_(*q) @ R_("z", 70 * i + 300 * min(nm, 0.3)) @ R_("x", 20 * i + 420 * min(nm, 0.3)))
    X.light(tuple(PAD + [0.35, -0.45, 0.55]), "ffe2c8", 1.4, 0.95), X.light(tuple(PAD + [-0.45, 0.10, 0.40]), "ff9a5c", 1.1, 0.55), X.light(tuple(PAD + [0.5, 0.5, 0.5]), "8c9cff", 1.4, 0.55)
    c_ = (tuple(PAD + [0, 0.2, 0.1]), 1.0)
    kino.look(vin=0.34, con=0.16, sat=1.06, bloom=0.14)
    L = [Far(pusto(pl, v, c_), soft=1.0), Near((pl, X, v, c_), line=0.005, key=199)]  # без Far движок берёт старый путь и стакан не рисует
    if n < 0:
        M = T_(*(PAD + [0, 0, 0.012 - 3.7 * n - 4.9 * n * n])) @ R_("x", 24) @ R_("y", 16)
        L.append(Stakan(v, M, t, pusto(pl, v, c_), np.array([0.25, 0.1]), line=0, key=200))
    else:
        L.append(bryzgi(v, nm))
        if n < 0.05:
            L.append(lambda c: c.drawRect(skia.Rect.MakeWH(1080, 1920), pt("fff0dc", 0.30 * (1 - n / 0.05))))
    return L


for f_ in (u1, u2, u3, u4):
    f_.build = init6
SHOTS = [(u1, 0.0, None), (u2, B1, None), (u3, B2, None), (u4, B3, None)]
TITLES = []
top = vspyshka

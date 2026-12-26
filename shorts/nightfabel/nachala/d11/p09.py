"""«Поэтому он открывает новый. Здесь, в Москве. Твоя доля — шестьсот тысяч долларов. Половина у тебя есть, а вторую берёт в кредит на работе твой лучший друг Вадим. Не вернёт — уволят и его»."""
from forma import *
import kino, maket11 as MK
from go import Far, Near

T0 = at("Поэтому он") - 0.05
PAD = at("новый. Здесь") + 0.02  # куб клуба встал
VOL = at("Здесь, в") - 0.02  # пошли огни
BUK = at("в Москве") + 0.02
T2 = at("Твоя доля") - 0.05


def kam1(t):
    u, w = cl((t - T0) / (VOL - T0)), io_(t, VOL - 0.10, VOL + 0.52)
    z = MK.ZM
    u = u * u * (3 - 2 * u) * 0.5 + u * 0.5
    E0, A0 = vlerp((0.30, -0.76, z + 0.175), (0.075, -0.560, z + 0.120), u), vlerp((0.02, -0.06, z + 0.005), (-0.004, -0.17, z + 0.052), u)
    s = cl((t - VOL) / (T2 - VOL))
    E1, A1 = np.array([0.03, -2.06 - 0.05 * s, z + 1.18 + 0.04 * s]), np.array([0.0, -0.20, z - 0.06])
    sh = shake(t, [(PAD, 0.0045, 5.0)])
    return vlerp(E0, E1, w) + sh, vlerp(A0, A1, w) + sh * 0.5, mix(44, 45, w), mix(5 * (1 - u), 0, w)


def s1(t):
    """Низко над макетом Москвы; на пустую площадку сверху падает новый клуб, вспыхивает неон, по кольцам бегут огни."""
    X = Heap()
    v = kam1(t)
    n = t - PAD
    f = in_(t, PAD - 0.30, PAD, 1.9)
    z = 0.62 * (1 - f) if n < 0 else 0.016 * abs(sin(n * 17)) * exp(-n * 10)
    K = T_(*MK.SITE, MK.ZM + z) @ R_("z", 34 * (1 - f)) @ R_("y", 9 * (1 - f)) if t > PAD - 0.34 else None
    neon = n > 0.10 and not (0.16 < n < 0.21 or 0.26 < n < 0.29)
    MK.gorod(X, t, VOL, K, neon, BUK, PAD)
    if 0 < n < 0.5:  # пыль из-под куба
        q = rnd(9)
        for i in range(150):
            a, k = 2 * pi * i / 150, q.uniform(0.4, 1.3)
            e = 1 - (1 - n / 0.5) ** 2.4
            x, y = 0.068 * max(-1, min(1, 1.4 * cos(a))), 0.050 * max(-1, min(1, 1.4 * sin(a)))
            X.ball(MK.BELK, (MK.SITE[0] + x + 0.05 * e * k * cos(a), MK.SITE[1] + y + 0.05 * e * k * sin(a), MK.ZM + 0.002 + 0.012 * e * k * q.random()), 0.0022 * q.uniform(0.5, 1.3) * (1 - n / 0.5))
    if t < VOL + 0.15:
        kino.focus(v[0], (*MK.SITE, MK.ZM + 0.04), near=0.16, far=0.22, rf=9, rn=8, k=0.7)
    else:
        kino.focus(v[0], (0, -0.2, MK.ZM), near=1.0, far=1.0, rf=6, rn=4, k=0.6)
    kino.look(vin=0.32, con=0.18, sat=1.10, bloom=0.16)
    return MK._K["pl_"], X, v, ((0, 0.0, MK.ZM), 1.35), None


s1.build = MK.init

# ------------------------------------------------------------ «Твоя доля — шестьсот тысяч долларов. Половина у тебя есть»: кейс на стойке клуба
import p08 as P8, klub11 as K, keys11 as KS, bar11 as B

OTK = at("доля —") - 0.12, at("доля —") + 0.26  # крышка
NUM = at("шестьсот") - 0.02, at("Половина у") - 0.28  # счёт на табло
HALF = at("Половина у") - 0.02, at("есть, а") - 0.18  # пачки в левую половину
NET = at("есть, а") + 0.02  # правая пустая
T3 = at("а вторую") - 0.05
_D = {}
ZS = P8.ZS
KM_ = T_(0.0, -0.215, ZS)


def init2():
    if "к" in _D:
        return
    P8.init()
    tx = Tex(4096, 4096)
    _D["к"] = KS.risunki(tx)
    p = Place.__new__(Place)
    p.__dict__.update(P8._D["пл"].__dict__)
    p.TX = tx.done()
    p.tn = np.array([0.90, 0.78, 1.0, 1.0, 0.5])
    _D["пл"] = p


def s2(t):
    """Кейс въезжает по стойке, крышка вверх, табло набирает 600 000; пачки падают в левую половину, правая пустая."""
    init2()
    D = _D["к"]
    X = Heap()
    X.add(B.stoyka(), T_(0, 0, ZS))
    u = io_(t, T2 - 0.12, T2 + 0.24)
    M = T_(0.55 * (1 - u) ** 1.5, 0, 0) @ KM_ @ R_("z", 22 * (1 - u) - 0.0)
    k = back(t, *OTK, 0.9)
    n = 0 if t < NUM[0] else min(5, 1 + int(4.999 * cl((t - NUM[0]) / (NUM[1] - NUM[0]))))
    KS.polozh(X, D, M, mix(90, -15, k), n)
    if k > 0.05:
        KS.pachki(X, D, M, -1, t, HALF, seed=1)
    g = 0 if t < HALF[0] + 0.1 else min(6, int(6.99 * cl((t - HALF[0] - 0.1) / (HALF[1] - HALF[0] - 0.1))))
    r = t > NET and (t < NET + 0.10 or t > NET + 0.16)
    pp = io_(t, OTK[1] - 0.1, OTK[1] + 0.2)
    for s, nm in ((-1, f"есть{g}"), (1, "нет1" if r else "нет0")):
        X.add(D[nm], T_(s * 0.113, -0.452, ZS + 0.002 - 0.07 * (1 - pp)))
    if n:
        X.light((0, -0.20, ZS + 0.30), "ffc860", 0.55, 0.75 - 0.35 * io_(t, HALF[0], HALF[0] + 0.3))
    if g:
        X.light((-0.13, -0.50, ZS + 0.05), "5cffa0", 0.22, 0.9)
    if r:
        X.light((0.13, -0.50, ZS + 0.05), "ff5868", 0.24, 1.0), X.light((0.115, -0.21, ZS + 0.10), "ff5868", 0.20, 0.7)
    V = T_(-0.46, -0.06, ZS)
    X.add(B.vedro(), V).add(B._B["бут"], V @ T_(0.012, -0.006, 0.075) @ R_("y", 13) @ R_("x", 4) @ R_("z", 30)), X.add(B.bokal(), T_(0.42, -0.06, ZS))
    X.light((-0.30, -0.75, ZS + 0.80), "ffe6cc", 1.60, 1.05 - 0.50 * io_(t, HALF[0], HALF[0] + 0.3), (0.30, 0.60, -0.74), 0.40), X.light((0.60, -0.1, ZS + 0.40), "5cc8ff", 0.95, 0.95), X.light((-0.60, 0.0, ZS + 0.36), "ff5cc0", 0.95, 0.85)
    a, w = cl((t - T2) / (HALF[0] - T2)), io_(t, HALF[0] - 0.30, HALF[0] + 0.25)
    z = cl((t - HALF[0]) / (T3 - HALF[0]))
    E = vlerp(vlerp((0.17, -1.22, ZS + 0.46), (0.07, -1.16, ZS + 0.50), a), (0.03 + 0.03 * z, -1.12 + 0.03 * z, ZS + 0.74), w)
    A = vlerp((0.0, -0.10, ZS - 0.020), (0.0, -0.225, ZS - 0.012), w)
    v = (E, A, mix(34, 33, w), mix(-2.5, 1.0, a) * (1 - w))
    kino.look(vin=0.30, con=0.18, sat=1.10, bloom=0.16)
    return [P8.zalfar(t, v, 7.0), Near((_D["пл"], X, v, ((0, -0.2, ZS + 0.15), 0.85)), line=0.005, key=121)]


s2.build = init2

# ------------------------------------------------------------ «а вторую берёт в кредит на работе твой лучший друг Вадим»
import ofis11 as O
import gorod7
from lyudi11 import *
from lyudi9 import *
from t06p import svet

KLAD = at("берёт в") - 0.52, at("берёт в") + 0.14  # опускает брикет в пустую половину
OTP = KLAD[1] + 0.10, KLAD[1] + 0.52  # руки отпускают и ложатся на стол
VYV = at("на работе") - 0.04  # загорается название
VZG = at("твой лучший") - 0.10  # поднимает глаза на тебя
T4 = at("Не вернёт") - 0.05
PECH = at("уволят и его") + 0.03
DUR = to("и его") + 0.13
SHEYA = np.array([0.02, 0.50, 1.500])


def vadim(t, v):
    """Стоит за столом: опускает деньги в кейс, руки на стол, смотрит на тебя и виновато улыбается."""
    k = io_(t, *KLAD)
    o = io_(t, *OTP)
    vz = io_(t, VZG, VZG + 0.26)
    n = 0.030 * io_(t, KLAD[0] + 0.1, KLAD[1]) * (1 - io_(t, OTP[0], OTP[1]))
    kiv = gorb(t, at("Вадим. Не") - 0.04, at("Вадим. Не") + 0.34)
    mrg = gorb(t, VZG + 0.05, VZG + 0.21) + gorb(t, VZG + 0.78, VZG + 0.93)
    P = dict(nogi=1, _beg=1, ty=62, tag=0, loose=0.5, dx=0.5 * (1 - vz) * sin(t * 1.1), look=0.08 * sin(t * 1.3), lookY=0.62 * (1 - vz), nod=1.5 * (1 - vz) + 1.3 * kiv, tilt=0.035 * sin(t * 1.7) + 0.045 * vz,
             open=(0.44 - 0.12 * (1 - vz)) * (1 - 0.95 * min(1, mrg)), mouth="smile" if t > VZG + 0.10 else "line", by=-0.35 * vz, bi=0.45 * vz, bo=0.1)
    m = Chel(v, "vadim", SHEYA + np.array([0, -0.6 * n, -n + 0.003 * sin(t * 2.2)]), P, k=1.0, svet=svet("ffdca8", "8c9cff", "1a1a2c", (0.16, 0.12, 0.26)), L=(-0.55, -0.45, 0.70), rim=("#ffd8a0", -2.4, 1.4, 0.45))
    B = brik(t)
    R = []
    for s in (-1, 1):
        W0 = B + np.array([s * 0.182, 0.010, 0.066])  # держит брикет с торцов
        W1 = np.array([-0.335 if s < 0 else 0.475, 0.175, O.DT + 0.040])
        W = vlerp(W0, W1, o) + np.array([s * 0.05, 0, 0.10]) * sin(pi * o)
        fi, ba = un(vlerp((-s * 0.10, -0.98, -0.16), (-s * 0.14, -0.96, -0.12), o)), un(vlerp((s * 0.97, 0.0, 0.25), (0, -0.12, 1), o))
        R.append(dict(side=s, W=W, ps=[("open1", 1 - o), ("press", o)], fing=fi, back=ba, pole=(s, 0.1, -0.8), left=s > 0, z=1))
    m.ruki(R)
    return m


def brik(t):
    """Где брикет: середина низа."""
    k = io_(t, *KLAD)
    c = (O.KEYS @ np.array([KS.LX, 0, KS.DNO + 0.001, 1]))[:3]
    return vlerp(c + np.array([-0.075, 0.055, 0.285]), c, k) + np.array([0, 0.02, 0]) * sin(pi * k)


def s3(t):
    """Табачная компания «Три листа»: Вадим кладёт в кейс вторую половину."""
    D = O.init()
    X = Kucha()
    sv = t > VYV and not (VYV + 0.07 < t < VYV + 0.12)
    O.set_(X, sv)
    X.add(D["ноги"])
    KS.polozh(X, D["кейс"], O.KEYS, -14, 5)
    KS.pachki(X, D["кейс"], O.KEYS, -1, seed=1)
    KS.kirpich(X, D["кейс"], T_(*brik(t)) @ R_("z", 90))
    X.add(D["заём"], T_(-0.27, -0.17, O.DT + 0.0006) @ R_("z", 9))

    def kam(t):
        a, b = cl((t - T3) / (T4 - T3)), io_(t, VZG - 0.35, VZG + 0.45)
        return vlerp((0.40 - 0.18 * a, -2.62 + 0.25 * a, 1.50), (0.12, -1.52, 1.53), b), vlerp((0.0, 0.25, 0.93), (0.03, 0.25, 0.945), b), mix(39, 42, b), mix(1.6, -0.6, a)

    v, tq = kam(t), kadr(t)
    m = odin(("в3", tq), lambda: vadim(tq, kam(tq)))
    X.shade = m.ten()
    kino.look(vin=0.30, con=0.18, sat=1.06, bloom=0.12)
    return [gorod7.okno(v, gorod7.moskva(2.0, False), 6.0, turn=20, zoom=0.80, soft=2.0), Near((D["pl"], X, v, ((0, 0.5, 1.2), 2.0)), line=0.006, key=131), sloy11(m, 131, v)]


# ------------------------------------------------------------ «Не вернёт — уволят и его»
def s4(t):
    """Договор займа и пропуск Вадима на бюваре, рядом кейс с деньгами; сверху бьёт та же красная печать."""
    D = O.init()
    X = Heap()
    n = t - PECH
    j = 0.004 * abs(sin(n * 36)) * exp(-n * 14) if n > 0 else 0
    X.add(D["комната"]).add(D["буквы"][1]).add(D["стол"]).add(D["бювар"], T_(0.0, -0.03, O.DT))
    zb = O.DT + 0.0052
    X.add(D["заём"], T_(-0.020, 0.055, zb) @ R_("z", 5))
    KS.polozh(X, D["кейс"], T_(0.335, 0.225, O.DT) @ R_("z", 66), -16, 5)
    KS.pachki(X, D["кейс"], T_(0.335, 0.225, O.DT) @ R_("z", 66), -1, seed=1), KS.pachki(X, D["кейс"], T_(0.335, 0.225, O.DT) @ R_("z", 66), 1, seed=2)
    X.add(D["листок"], T_(-0.175, -0.150, O.DT + 0.012) @ R_("z", 152) @ R_("x", -84))
    PR = T_(0.040, -0.088, zb + 0.0022 + j) @ R_("z", -5)
    X.add(D["пропуск"][int(n > 0)], PR)
    # лента пропуска
    g = O.lenta([(0.0, 0.062, 0.004), (0.004, 0.074, 0.008), (0.040, 0.094, 0.008), (0.088, 0.090, 0.003), (0.126, 0.056, 0.0012), (0.138, 0.004, -0.001), (0.118, -0.052, -0.001), (0.060, -0.084, -0.001), (-0.030, -0.092, -0.001), (-0.110, -0.078, -0.001), (-0.190, -0.090, -0.001)], 0.0105, O.LENT)
    g.lathe([(0.0055, 0), (0.0055, 0.004), (0.003, 0.0055), (0, 0.0055)], O.LATUN, T_(0.0, 0.062, 0.002), 18)
    rbox(g, (0, 0.0550, 0.0042), (0.020, 0.012, 0.0022), 0.0008, O.LATUN, n=1)
    X.add(g.done(), PR)
    if t > PECH - 0.26:
        f = in_(t, PECH - 0.26, PECH, 1.8)
        up = io_(t, PECH + 0.20, PECH + 0.55)
        h = 0.42 * (1 - f) if n < 0 else 0.55 * up
        S = PR @ T_((O.PX_ - 7.5) / 100, (5.25 - O.PY_) / 100, 0.0030) @ R_("z", 5) @ T_(0.22 * up, 0.10 * up, h) @ R_("y", 22 * up) @ R_("x", -10 * (1 - f))
        X.add(D["печать"], S @ S_(O.PW_ / 100 / (t01.SW * CM)))
    if 0 < n < 0.4:
        q = rnd(4)
        for i in range(90):
            a, k = 2 * pi * i / 90, q.uniform(0.3, 1.2)
            e = 1 - (1 - n / 0.4) ** 2.4
            p = PR @ np.array([(O.PX_ - 7.5) / 100 + (0.046 + 0.030 * e * k) * cos(a), (5.25 - O.PY_) / 100 + (0.020 + 0.030 * e * k) * sin(a), 0.004 + 0.010 * e * k * q.random(), 1])
            X.ball(O.BUMAG, tuple(p[:3]), 0.0011 * q.uniform(0.5, 1.4) * (1 - n / 0.4))
    X.light((-0.68, 0.16, O.DT + 0.34), "ffdc9c", 1.3, 0.6), X.light((-0.30, -0.30, O.DT + 0.50), "ffe0b0", 0.80, 0.34), X.light((0.4, 0.9, 1.6), "7c8cff", 1.5, 0.5)
    a, w = cl((t - T4) / (PECH - T4)), io_(t, PECH - 0.55, PECH - 0.02)
    z = cl((t - PECH) / (DUR - PECH))
    sh = shake(t, [(PECH, 0.0055, 7.0)])
    E = vlerp((0.000 + 0.012 * a, -0.355, O.DT + 0.455), (0.052 + 0.006 * z, -0.300 - 0.008 * z, O.DT + 0.300 + 0.010 * z), w) + sh
    A = vlerp((0.012, 0.000, O.DT), (0.044, -0.098, O.DT), w) + sh * 0.5
    kino.look(vin=0.34, con=0.18, sat=1.06, bloom=0.08)
    kino.focus(E, A, near=0.10, far=0.16, rf=7, rn=6, k=0.6)
    return D["pl"], X, (E, A, mix(38, 36, w), mix(-3, 2.0, w)), ((0.03, -0.05, O.DT), 0.42), None


def init3():
    init2()
    O.init()


import t01

s3.build = s4.build = init3
SHOTS = [(s1, T0, ("рывок", 46, 0, 0.11)), (s2, T2, ("рывок", -20, 0, 0.11)), (s3, T3, ("рывок", 0, 40, 0.11)), (s4, T4, ("рывок", -40, 0, 0.10))]
import baza

TITLES = [(q, min(e, DUR)) for q, e in baza.TITLES if T0 - 0.1 < q[0][1] < DUR - 0.1]
top = lambda c, t: None

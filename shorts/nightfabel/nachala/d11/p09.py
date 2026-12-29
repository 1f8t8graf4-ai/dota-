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


VST, DLV = 320.0, 1.05  # вставка: кран несёт новый клуб, своё место на шкале сцен
VIS = 0.150  # на какой высоте клуб висел, когда трос отпустил


def kryuk(X, M, t):
    """Крюк крана: жёлтый блок, трос вверх, четыре стропы к углам крыши. M — место клуба."""
    g = Geo()
    P = lambda *q: tuple((M @ np.array([*q, 1.0]))[:3])
    B = P(0, 0, 0.175)
    for x in (-0.050, 0.050):
        for y in (-0.034, 0.034):
            g.tube([P(x, y, 0.066), B], 0.0011, STROP, 6)
    g.tube([B, (B[0], B[1], B[2] + 2.0)], 0.0016, STROP, 8)
    rbox(g, (B[0], B[1], B[2] + 0.018), (0.020, 0.013, 0.030), 0.004, KRAN, n=3)
    X.add(g.done())


STROP = mat2("3c4058", "20243c", "0c0e20", "04050c", "a8b4e0", "2c3458", hard=0, hiw=0.8, line=0.2)
KRAN = mat2("ffc83c", "d88c1c", "6c3c1c", "2c180c", "fff0b0", "b07028", hard=0, hiw=0.7, line=0.4)


def s1(t):
    """Низко над макетом Москвы; на пустую площадку сверху падает новый клуб, вспыхивает неон, по кольцам бегут огни."""
    X = Heap()
    m = DLV  # секунда вставки
    if t >= VST:
        m, t = t - VST, T0
    v = kam1(t)
    b_ = 1 - m / DLV
    v = (v[0] + np.array([0.050, -0.085, 0.030]) * b_, v[1] + np.array([0.0, 0.0, 0.055]) * b_ ** 1.5, *v[2:])  # подъезжаем издали
    n = t - PAD
    f = in_(t, PAD - 0.20, PAD, 1.9)
    vys = VIS + 0.30 * (1 - io_(m, 0.0, DLV * 1.05)) - 0.012 * io_(t, T0, PAD - 0.2)
    z = vys * (1 - f) if n < 0 else 0.016 * abs(sin(n * 17)) * exp(-n * 10)
    ts = m - DLV + (t - T0)
    kach = (1 - f) * (n < 0)
    K = T_(*MK.SITE, MK.ZM + z) @ R_("z", (10 + 9 * sin(ts * 1.9)) * kach) @ R_("y", 3.2 * sin(ts * 3.3) * kach)
    if t < PAD - 0.20:
        kryuk(X, K, t)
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
from ves11 import Tyazh, kadr, lezhit, svet_komnaty

KLAD = at("берёт в") - 0.52, at("берёт в") + 0.14  # опускает брикет в пустую половину
OTP = KLAD[1] + 0.10, KLAD[1] + 0.52  # руки отпускают и ложатся на стол
VYV = at("на работе") - 0.04  # загорается название
VZG = at("твой лучший") - 0.10  # поднимает глаза на тебя
T4 = at("Не вернёт") - 0.05
PECH = at("уволят и его") + 0.03
DUR = to("и его") + 0.13
BROS = KLAD[1] - 0.13  # выпустил брикет из рук


def vadim(t, v):
    """Стоит за столом: опускает деньги, бросает в кейс и наваливается на стол — рука на столешнице, рука на кейсе. Поднял глаза, виновато улыбнулся."""
    k = io_(t, KLAD[0], BROS)
    o = io_(t, BROS + 0.02, OTP[0] + 0.24)
    vz = io_(t, VZG, VZG + 0.26)
    kiv = gorb(t, at("Вадим. Не") - 0.04, at("Вадим. Не") + 0.34)
    mrg = gorb(t, VZG + 0.05, VZG + 0.21) + gorb(t, VZG + 0.78, VZG + 0.93)
    hlop = gorb(t, VZG + 0.34, VZG + 0.54) + gorb(t, VZG + 0.58, VZG + 0.78)  # похлопал по кейсу
    ves = 0.012 * gorb(t, OTP[0] + 0.14, OTP[0] + 0.46)  # лёг на руки — просел
    nk = np.array([mix(mix(0.090, 0.110, k), 0.045, o), mix(mix(0.425, 0.365, k), 0.392, o), mix(mix(1.425, 1.318, k), 1.345, o) + 0.004 * sin(t * 2.2) - ves - 0.004 * hlop])
    P = dict(nogi=1, _beg=1, ty=62, tag=0, loose=0.5, dx=0.5 * (1 - vz) * sin(t * 1.1), look=0.08 * sin(t * 1.3) + 0.10 * (1 - vz), lookY=0.62 * (1 - vz), nod=1.7 * (1 - vz) + 1.3 * kiv, tilt=0.035 * sin(t * 1.7) + 0.045 * vz,
             open=(0.44 - 0.12 * (1 - vz)) * (1 - 0.95 * min(1, mrg)), mouth="smile" if t > VZG + 0.10 else "line", by=-0.35 * vz, bi=0.45 * vz, bo=0.1)
    m = Tyazh(v, "vadim", nk, P, k=1.0, svet=svet_komnaty(teplo="ffd698", holod="5cc4a4", fon=0.80, lampa=(-30, 10), okno=(30, -8), kt=0.32, kh=0.18, niz=0.34, nizy=(16, 58), gran=0.22), L=(-0.55, -0.45, 0.70), rim=("#ffd8a0", -2.4, 1.4, 0.45), roll=1.4 * vz)
    B = brik(min(t, BROS))
    R = []
    for s in (-1, 1):
        W0 = B + np.array([s * 0.180, 0.078, 0.040])  # держит брикет с торцов
        W1 = np.array([-0.215, 0.205, O.DT + KS.HB + 0.047]) if s < 0 else np.array([0.330, 0.222, O.DT + KS.HB + 0.046 + 0.030 * hlop])
        W = np.asarray(vlerp(W0, W1, o)) + np.array([s * 0.055, 0.02, 0.085]) * sin(pi * o)
        f0, b0 = np.array([-s * 0.14, -0.95, -0.24]), np.array([s * 0.95, -0.05, 0.30])
        f1, b1 = ((0.34, -0.93, -0.13), (0.03, -0.12, 1)) if s < 0 else ((-0.42, -0.86, -0.30 + 0.25 * hlop), (0.02, -0.26, 0.96))
        A = lezhit(s, W, [("open1", 1 - o), ("press" if s < 0 else "relax", o)] if 0 < o < 1 else [("open1", 1.0)] if o == 0 else [("press", 0.75), ("relax", 0.25)] if s < 0 else [("relax", 0.8), ("press", 0.2)],
                   vlerp(f0, f1, o), vlerp(b0, b1, o), O.DT, pole3=vlerp((s * 1.0, 0.25, -0.85), (s * 1.0, 0.30, -0.30), o), left=s > 0, z=1)
        A.pop("stol")
        R.append(A)
    m.ruki(R)
    return m


def brik(t):
    """Где брикет: середина низа. Донёс до края кейса и отпустил — падает на дно."""
    c = (O.KEYS @ np.array([KS.LX, 0, KS.DNO + 0.001, 1]))[:3]
    if t <= BROS:
        k = io_(t, KLAD[0], BROS)
        return np.asarray(vlerp(c + np.array([-0.050, 0.090, 0.290]), c + np.array([0, 0, 0.098]), k)) + np.array([0, 0.02, 0]) * sin(pi * k)
    u = cl((t - BROS) / (KLAD[1] - BROS))
    n = t - KLAD[1]
    return c + np.array([0, 0, 0.098 * (1 - u * u) + (0.006 * abs(sin(n * 34)) * exp(-n * 16) if n > 0 else 0)])


def s3(t):
    """Табачная компания «Три листа»: Вадим кладёт в кейс вторую половину."""
    D = O.init()
    X = Kucha()
    sv = t > VYV and not (VYV + 0.07 < t < VYV + 0.12)
    O.set_(X, sv)
    n = t - KLAD[1]
    M = O.KEYS @ T_(0, 0, 0.0045 * abs(sin(n * 38)) * exp(-n * 15) if n > 0 else 0)  # кейс подпрыгнул от денег
    KS.polozh(X, D["кейс"], M, -97, 5)
    KS.pachki(X, D["кейс"], M, -1, seed=1)
    KS.kirpich(X, D["кейс"], T_(*brik(t)) @ R_("z", 90))
    X.add(D["заём"], T_(-0.480, 0.070, O.DT + 0.0006) @ R_("z", 11))

    def kam(t):
        a, b = cl((t - T3) / (T4 - T3)), io_(t, VZG - 0.40, VZG + 0.45)
        sh = shake(t, [(KLAD[1], 0.0035, 5.0)])
        ru = np.array([sin(t * 2.2) + 0.5 * sin(t * 4.9 + 1), 0, 0.8 * sin(t * 2.6 + 2)]) * 0.0024
        E = vlerp((0.50 - 0.16 * a, -1.98 + 0.30 * a, 1.70), (0.10 + 0.05 * a, -1.42 + 0.10 * a, 1.60), b)
        A = vlerp((0.02, 0.22, 0.955), (0.035, 0.25, 0.945), b)
        return np.asarray(E) + sh + ru, np.asarray(A) + sh * 0.6 + ru * 0.4, mix(41, 40, b), mix(2.0, -0.6, a) + 0.25 * sin(t * 1.5)

    v, tq = kam(t), kadr(t)
    m = odin(("в3", tq), lambda: vadim(tq, kam(tq)))
    X.add(D["ноги"], T_(m.neck[0] - 0.02, m.neck[1] - 0.52, 0) @ S_(0.90, 1, 0.77))
    X.shade = m.ten()
    kino.look(vin=0.32, con=0.18, sat=1.06, bloom=0.12)
    return [gorod7.okno(v, gorod7.moskva(2.0, False), 6.0, turn=20, zoom=0.80, soft=2.0), O.doma(v), Near((D["pl"], X, v, ((0, 0.5, 1.2), 2.0)), line=0.006, key=131), m.kontakt(131, v, O.DT + KS.HB + 0.003), sloy11(m, 131, v)]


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

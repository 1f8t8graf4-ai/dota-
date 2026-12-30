"""Сцены 4–5 в новом виде (30.12): наклон по частям, глаза на тебя, рты по буквам, головы в кадре целиком, твой рот закрыт пропуском, чужих спин у камеры нет."""
from vid14 import *
import vid14, u04 as _u, rty14 as RT_
from u04 import *
from u01 import _U, _D, _F
from u03 import _W

GLAZ = [np.array([0.070, -1.31, 5.30])]  # где сейчас камера: туда и смотрит
SILA = {"А": 0.0, "Я": 0.6, "потерял": 1.0, "единственного": 0.7, "друга": 1.0, "Работу": 0.9, "Девушку": 0.9, "всё": 1.0, "Это": 0.5, "я": 0.9, "сказал": 0.7}


def vadim4(t, na=None, nod=0.0, dz=0.0):
    """Наклон по частям: сначала глаза, потом предплечье, плечо, голова последней. na=None — уже наклонился."""
    o, f, zh = RT_.rech(t, _u.SLOVA)
    if t < _u.RECH - 0.1:
        o = f = zh = 0.0
    n1 = n2 = n3 = n4 = 1.0
    if na is not None:
        sg = lambda a, b: -0.34 + 1.34 * io_(t, a, b)
        n1, n2, n3, n4 = sg(0.22, 1.00), sg(0.34, 1.16), sg(0.46, 1.34), io_(t, 0.0, 0.20)
    u_ = RT_.akcent(t, _u.SLOVA, SILA)
    nk = np.array([0.050 + 0.030 * n2, 0.600 - 0.235 * n2, 5.352 - 0.032 * n2 + 0.0030 * sin(2.3 * t) + dz])
    mrg = gorb(t, 0.34, 0.48) + gorb(t, 3.10, 3.24) 
    P = dict(open=0.46 * (1 - 0.94 * min(1, mrg)) + 0.03 * u_, mouth="spok", talk=1.20 * o, wi=f, szh=zh, bi=0.02 - 0.30 * u_, bo=0.02 + 0.10 * u_, by=-0.03 - 0.10 * u_, tag=0)
    m = Obem("vadim", nk, P, lean=-4 + 28 * n2, roll=0.4 + 0.8 * u_, yaw=5 + 3 * n3 - 3.0 * u_, nod=3.0 - 19.0 * n3 + 1.2 * o + 3.0 * u_ + nod, tilt=0.8 * sin(1.1 * t) - 1.6 * u_, L=(-0.45, -0.62, 0.64))
    RT_.vzglyad(m, GLAZ[0], n4)
    fk, b, W = hvat()
    D = kacha4(t) @ T_(-SG[0], -SG[1], -ZT)
    fk, b, W = D[:3, :3] @ fk, D[:3, :3] @ b, (D @ np.r_[W, 1])[:3]
    m.ruka(-1, W, [("стакан2", 1.0)], fk, b, None, (-0.42, 0.95 - 0.35 * n1, -0.55))
    W1 = (0.165 + 0.02 * n1, 0.225 - 0.190 * io_(t, 0.30, 1.14), ZT + 0.037)
    ku, lk = un(np.array([-0.90, -0.42, -0.05])), (0.95, -0.05, -0.60)
    for i in range(2):
        a = m._ruka(1, W1, [("lezh", 1.0)], ku, un(np.array([0.0, -0.05, 1.0])), ZT, lk, 0.95, (0.0595, 0.0530, 0.0430))
        ku = un(0.90 * un((a["W"] - a["E"]) * [1, 1, 0.0]) + 0.10 * np.array([-0.90, -0.42, 0.0]) + [0, 0, -0.06])
    m.ruka(1, W1, [("lezh", 1.0)], ku, un(np.array([0.0, -0.05, 1.0])), ZT, lk)
    return m


_u.vadim4 = vadim4


def k1(t):
    """Нашёл тебя глазами, лёг на предплечье, подался вперёд; к «потерял» лицо почти во весь кадр."""
    init4()
    tq = tq_(t)
    k, q = io_(t, 0.20, 1.50), io_(t, 0.95, T1 + 0.25)
    v = (np.array([0.070 + 0.006 * q, -1.420 + 0.150 * io_(t, 0.30, 1.40) + 0.040 * q, 5.300 + 0.075 * q]), np.array([0.034 + 0.034 * q, 0.200 + 0.10 * q, 5.045 + 0.195 * q]), 24.6 - 10.0 * q, 0.6 - 0.6 * k)
    GLAZ[0] = v[0]
    m = odin(("у4в", tq), lambda: vadim4(tq, 1))
    s_, ZH.STAKAN2 = ZH.STAKAN2, (-0.040, -0.765)
    try:
        return _u.mesto(tq, v, m)[0]
    finally:
        ZH.STAKAN2 = s_


def pr_kart(t):
    k = io_(t, T4 + 0.06, T4 + 0.56)
    dr = 0.0009 * io_(t, T4 + 0.6, T4 + 0.8)
    a = math.radians(9.0 * (1 - k) - 3.0 * k)
    C_ = np.array([PC[0] - 0.016 * k, PC[1] - 0.080 * k, ZT + 0.006 + 0.168 * k]) + dr * np.array([sin(31 * t), 0, sin(27 * t + 1)])
    return C_, np.array([0.10 * k, -0.94 * k, 1.0 - 0.70 * k]), np.array([-sin(a), cos(a) * (1 - 0.7 * k), 0.95 * k])


_u.pr_kart = pr_kart
_k5 = _u.k5
_cam5 = []


def k5(t):
    """«Я всё потерял»: оба снимка и пропуск в одном кадре, он над ними смотрит на тебя: голова видна целиком."""
    k = io_(t, T4 - 0.1, T5)
    v = (np.array([0.145 - 0.012 * k, -1.120 + 0.030 * k, 5.330]), np.array([0.060, 0.050, 5.008]), 37.0 - 1.2 * k, -1.0 + 1.0 * k)
    GLAZ[0] = v[0]
    m0 = _u.mesto

    def mesto5(tq, v_, m, **k_):
        return m0(tq, v, m, **k_)

    F = {n: _u.__dict__[n] for n in ("mesto", "ten", "veshi", "cherta", "Near", "Myagko")}
    # k5 сам считает прежнюю камеру: подменяется только она
    try:
        _u.mesto = mesto5
        _u.ten = lambda v_, *a: F["ten"](v, *a)
        _u.veshi = lambda v_, *a: F["veshi"](v, *a)
        _u.cherta = lambda v_, *a: F["cherta"](v, *a)
        _u.Myagko = lambda l, a, b, s_: F["Myagko"](l, 0, 1010, 3.6)
        _u.Near = lambda r, **q: F["Near"]((r[0], r[1], v, *r[3:]), **q)
        return _k5(t)
    finally:
        _u.__dict__.update(F)


KC = np.array([0.256, -0.722, 5.340])  # пропуск закрывает рот: видны глаза и лоб


def maks4(t):
    o, f, zh = RT_.rech(t, TVOI)
    na, ud = io_(t, T5 - 0.1, T5 + 0.30), io_(t, 7.16, 7.34) - 0.5 * io_(t, 7.7, 8.05)
    nk = np.array([MX2[0] - 0.02, MX2[1] - 0.075, 5.366 + 0.003 * sin(2.1 * t)])
    mrg = gorb(t, 7.02, 7.15)
    P = dict(open=(0.44 + 0.20 * ud) * (1 - 0.94 * mrg), mouth="spok", talk=1.0 * o, wi=f, by=-0.35 * ud, bi=-0.30 * ud, tag=0)
    m = Obem("ty", nk, P, fwd=un(np.array([-0.10, 1.0, 0])), lean=4, roll=-0.6, yaw=-3 - 3 * ud, nod=7 - 8 * na + 1.8 * o - 2 * ud, tilt=-2.0 + 1.0 * na + 2.0 * ud)
    return RT_.vzglyad(m, (-0.10, 0.72, 5.40))  # на Вадима, чуть мимо камеры


def k6(t):
    """«Я что, это вслух сказал?»: рот закрыт пропуском «ТЫ УВОЛЕН», над ним глаза."""
    init4()
    tq = tq_(t)
    k = io_(t, T5 - 0.2, T6 + 0.2)
    v = (np.array([-0.330 + 0.030 * k, 0.720 - 0.03 * k, 5.420]), np.array([0.262, -0.800, 5.378 + 0.006 * k]), 15.0 - 1.4 * k, 1.2 - 1.6 * k)
    m = odin(("у4т", tq), lambda: maks4(tq))
    if not m.arms:
        p = io_(tq, T5 - 0.15, T5 + 0.30)
        dr = 0.0008 * io_(tq, 7.2, 7.5)
        C_ = KC + np.array([dr * sin(33 * tq), 0, -0.020 * (1 - p) + dr * sin(29 * tq + 1)])
        nz, vv = un(np.array([-0.36, 1.0, 0.02])), np.array([0.07 + 0.05 * (1 - p), 0.0, 1.0])
        m.K_ = _u.karta_v_ruke(m, C_, nz, vv, 1, (0.012, -CH / 2 + 0.013), (0.55, 0.10, -1.0), ug=KUG, poza="снизу")
        m.ruka(-1, (0.420, -0.500, ZT + 0.040), [("lezh", 1.0)], un(np.array([-0.60, 0.78, -0.06])), un(np.array([0.0, 0.05, 1.0])), ZT, (0.80, -0.45, -0.55))
    r = R_("z", 180)[:3, :3]
    za = (r @ v[0], r @ np.array([v[1][0] - 0.75, v[1][1], v[1][2] - 0.10]), v[2] * 1.5, v[3])
    L, pl, c_ = _u.mesto(tq, v, m, zad=za, vesh=[CH12.nadet(m, 0)], stak=False, zerk=False, L_=(-0.42, 0.62, 0.66))
    Q = lampy4(Kucha(), "ty").add(_U["карта", 1], m.K_ @ T_(0, 0, -0.0012))
    for V_, N_, u_, T__, G_ in m.detali()[-3 * len(m.arms) :][:3]:
        Q.add(dict(V=V_, N=N_, U=u_, T=T__, G=G_))
    Q.add(*CH12.nadet(m, 0))
    if "вещи2" not in _W:
        _W["вещи2"] = copy.copy(_W["вещи"])
        _W["вещи2"].L = np.array([-0.42, 0.62, 0.66])
    L.append(Near((_W["вещи2"], Q, v, (tuple(m.K_[:3, 3]), 0.45)), line=0.003, key=164))
    return L


def k7(t):
    """«Это я сказал»: лицо целиком, смотрит на тебя, в конце чуть улыбается одним углом."""
    init4()
    tq = tq_(t)
    kv = io_(tq, 8.42, 8.56) * (1 - io_(tq, 8.60, 8.95))
    k = io_(t, T6 - 0.1, DUR)
    v = (np.array([0.085 - 0.008 * k, -1.330 + 0.050 * k, 5.420]), np.array([0.090, 0.300, 5.232]), 16.2 - 1.0 * k, -0.6 + 0.6 * k)
    GLAZ[0] = v[0]
    m = odin(("у4ф", tq), lambda: ulybka(vadim4(tq, nod=2.0 * kv), io_(tq, 9.02, 9.30)))
    return _u.mesto(tq, v, m)[0]


def ulybka(m, k):
    m.P["mouth"] = "тихо"
    Ob.K10.MOUTH["тихо"] = (0.42 + 0.30 * k, 0.10 + 0.42 * k)
    return m


DUR, TITLES, top = _u.DUR, _u.TITLES, _u.top
for f_ in (k1, k5, k6, k7):
    f_.build = init4
_u.SHOTS = [(k1, 0.0, None), (s2, T1, None), (s3, T2, None), (s4r, T3, None), (k5, T4, None), (k6, T5, None), (k7, T6, None)]
SHOTS = vid14.scena(_u)

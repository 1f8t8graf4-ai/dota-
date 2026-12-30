"""Сцены 4–5 в новом виде (30.12): наклон по частям, глаза на тебя, рты по буквам, головы в кадре целиком, твой рот закрыт пропуском, чужих спин у камеры нет."""
from vid14 import *
from vid14 import init14
import vid14, maks14, u04 as _u, rty14 as RT_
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


DV = -0.006, 0.008, 103, 0.30, 0.35, -1.0  # где большой палец на пропуске, поворот кисти, куда смотрит локоть
import kist10
kist10.POZY["снизу"] = dict(kist10.POZY["снизу"], thumb=(-4, 28, 6, 10, 8))
KC = np.array([0.256, -0.722, 5.340])  # пропуск закрывает рот: видны глаза и лоб


def maks4(t):
    o, f, zh = RT_.rech(t, TVOI)
    na, ud = io_(t, T5 - 0.1, T5 + 0.30), io_(t, 7.16, 7.34) - 0.5 * io_(t, 7.7, 8.05)
    nk = np.array([MX2[0] - 0.02, MX2[1] - 0.075, 5.366 + 0.003 * sin(2.1 * t)])
    mrg = gorb(t, 7.02, 7.15)
    P = dict(open=(0.44 + 0.20 * ud) * (1 - 0.94 * mrg), mouth="spok", talk=1.0 * o, wi=f, by=-0.35 * ud, bi=-0.30 * ud, tag=0)
    m = Obem("ty", nk, P, fwd=un(np.array([-0.10, 1.0, 0])), lean=4, roll=-0.6, yaw=-3 - 3 * ud, nod=7 - 8 * na + 1.8 * o - 2 * ud, tilt=-2.0 + 1.0 * na + 2.0 * ud)
    return RT_.vzglyad(m, (-0.10, 0.72, 5.40))  # на Вадима, чуть мимо камеры


def lozha(t, k):
    """За тобой не танцпол, а тёмная ложа: бархат каналами, над ним полка бара с бутылками, всё вне фокуса. Свет зала приходит слева, в долю."""
    p, cv = bit(t)
    a = math.exp(-3.5 * p)
    r = np.random.default_rng(21)
    B = [(x + r.uniform(-8, 8), r.uniform(26, 40), r.uniform(120, 176), int(r.integers(0, 5)), r.uniform(0.5, 1.0), int(j)) for j in range(3) for x in range(-60, 1200, 74) if r.random() < 0.86]
    dx = -26 * k

    def f(c):
        c.drawRect(skia.Rect.MakeWH(1080, 1920), pt(sh=lin(0, 0, 0, 1920, [C("1a0a16"), C("16070f"), C("080308")], [0, 0.35, 1])))
        for j in range(3):  # полки: тёплая подсветка снизу, бутылки силуэтами с бликом
            y = 60 + 215 * j
            c.drawRect(skia.Rect.MakeLTRB(-20, y - 190, 1100, y + 6), pt(sh=lin(0, y - 190, 0, y + 6, [C("ff9a40", 0.0), C("ff9a40", 0.20)])))
        for x, w, h, q, s_, j in B:
            y, x = 60 + 215 * j, x + dx
            col = ("8c3c14", "3c1c10", "1e4a34", "a86a20", "3a2230")[q]
            c.drawRoundRect(skia.Rect.MakeLTRB(x - w, y - h * 0.68, x + w, y), 8, 8, pt(col, 0.75 * s_, blur=6))
            c.drawRoundRect(skia.Rect.MakeLTRB(x - w * 0.32, y - h, x + w * 0.32, y - h * 0.6), 5, 5, pt(col, 0.75 * s_, blur=6))
            c.drawOval(skia.Rect.MakeLTRB(x - w * 0.75, y - h * 0.62, x - w * 0.35, y - h * 0.1), pt("ffd29a", 0.42 * s_, blur=6, mode="Plus"))
        for j in range(3):
            y = 60 + 215 * j
            c.drawRect(skia.Rect.MakeLTRB(-20, y, 1100, y + 12), pt("c87830", 0.55, blur=5))
        yb = 610  # спинка ложи
        c.drawRect(skia.Rect.MakeLTRB(-20, yb, 1100, 1920), pt("1c0712", 1.0, blur=5))
        for i in range(-1, 10):
            x0, x1 = i * 132 + dx * 1.5, (i + 1) * 132 + dx * 1.5
            c.drawRoundRect(skia.Rect.MakeLTRB(x0 + 4, yb + 6, x1 - 4, 2000), 54, 54, pt(sh=lin(x0, 0, x1, 0, [C("1a0610"), C("5e1830"), C("36101f"), C("12040b")], [0, 0.30, 0.62, 1]), blur=5))
        c.drawRect(skia.Rect.MakeLTRB(-20, yb - 8, 1100, yb + 5), pt("d89a50", 0.65, blur=4))
        c.drawRect(skia.Rect.MakeLTRB(0, yb, 1080, 1920), pt(sh=lin(0, yb, 0, 1920, [C("06020a", 0.0), C("06020a", 0.75)])))
        c.drawRect(skia.Rect.MakeWH(1080, 1920), pt(sh=lin(0, 0, 760, 0, [C(cv, 0.10 + 0.20 * a), C(cv, 0.0)]), mode="Plus"))

    return f


def k6(t):
    """«Я что, это вслух сказал?»: рот закрыт пропуском «ТЫ УВОЛЕН», над ним глаза."""
    init4()
    tq = tq_(t)
    k = io_(t, T5 - 0.2, T6 + 0.2)
    v = (np.array([-0.330 + 0.030 * k, 0.720 - 0.03 * k, 5.420]), np.array([0.262, -0.800, 5.378 + 0.006 * k]), 15.0 - 1.4 * k, 1.2 - 1.6 * k)
    m = odin(("у4т", tq), lambda: maks4(tq))
    if not m.arms:
        _u.NAK = 0.44  # пальцы уходят за пропуск, а не сквозь него
        p = io_(tq, T5 - 0.15, T5 + 0.30)
        dr = 0.0008 * io_(tq, 7.2, 7.5)
        C_ = KC + np.array([dr * sin(33 * tq), 0, -0.020 * (1 - p) + dr * sin(29 * tq + 1)])
        nz, vv = un(np.array([-0.36, 1.0, 0.02])), np.array([0.07 + 0.05 * (1 - p), 0.0, 1.0])
        m.K_ = _u.karta_v_ruke(m, C_, nz, vv, 1, (DV[0], -CH / 2 + DV[1]), DV[3:], ug=DV[2], poza="снизу")
        m.ruka(-1, (0.420, -0.500, ZT + 0.040), [("lezh", 1.0)], un(np.array([-0.60, 0.78, -0.06])), un(np.array([0.0, 0.05, 1.0])), ZT, (0.80, -0.45, -0.55))
    r = R_("z", 180)[:3, :3]
    za = (r @ v[0], r @ np.array([v[1][0] - 0.75, v[1][1], v[1][2] - 0.10]), v[2] * 1.5, v[3])
    L, pl, c_ = _u.mesto(tq, v, m, zad=za, vesh=[CH12.nadet(m, 0)], stak=False, zerk=False, L_=(-0.42, 0.62, 0.66))
    L[0] = lozha(tq, k)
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


import vremya14, stol_kadry14 as SK
from stol_kadry14 import karta, po

DUR, TITLES = vremya14.DUR["s04"], []
# новая речь: между старыми репликами появились подводки, поэтому кадры растянуты по словам, а подводки закрывают руки и стаканы
K_ = karta([(0, 0), (1.20, 1.34), (1.96, 1.52), (2.23, 1.62), (2.40, 1.78), (2.72, 2.18), (2.88, 2.26), (3.44, 2.84), (3.52, 2.90), (4.12, 3.34), (4.18, 3.46), (4.90, 4.08), (4.98, 4.26), (5.72, 5.00), (5.78, 5.10), (5.92, 5.26), (6.80, 6.42)])
K6 = karta([(8.42, 6.46), (8.544, 6.60), (8.72, 6.74), (8.88, 7.02), (9.04, 7.22), (9.36, 7.56), (9.89, 7.94), (10.02, 8.06)])
K7 = karta([(11.45, 8.08), (11.664, 8.24), (12.0, 8.46), (12.08, 8.68), (12.56, 9.06), (12.70, 9.30)])
IS, SP = (6.80, 8.42), (10.02, 11.45)
ispug, spokoen = lambda t: SK.ispug(t, *IS), lambda t: SK.spokoen(t, *SP)
ispug.build = spokoen.build = init14
for f_ in (k1, k5, k6, k7):
    f_.build = init4
_u.SHOTS = maks14.tolko_v([(po(k1, K_), 0.0, None), (po(s2, K_), 2.83, None), (po(s3, K_), 4.14, None), (po(s4r, K_), 4.95, None), (po(k5, K_), 5.74, None), (ispug, IS[0], None), (k6_ := po(k6, K6), IS[1], None), (spokoen, SP[0], None), (po(k7, K7), SP[1], None)], k6_)
SHOTS = vid14.scena(_u)


def top(c, t):
    if t < IS[0]:
        _u.top(c, K_(t))


BYSTRO = [(4.23, 4.60, 12), (2.80, 3.0, 12), (3.0, 3.9, 5), (4.1, 4.95, 5), (4.95, 5.7, 6), (6.80, 8.42, 4)]

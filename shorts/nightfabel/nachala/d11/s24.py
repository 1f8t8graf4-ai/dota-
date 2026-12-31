"""Сцена 24, самый конец (30.12): океан на закате, «ДУХLESS» и год; Макс в костюме на доске под большой волной; доска в песке, «ПОДПИСЫВАЙСЯ», туфли и красный нос у воды.
Намёк на настроение второго фильма: ни одного кадра из него."""
from obsch14 import *
import math, skia, kit, f12, s14 as S14, okean24 as OK, begun11 as Bg, vremya14 as VR, p21, nebo11, f02
from begun11 import Begun3, Obem as _Ob, VPER, BED, GOL, TAZ, U, LU, LF, _tufli
from hlam20 import m2
from svalka23 import stai
from forma import grid

import serf24 as SF

SM = 1.34  # Макс крупнее, чем по метрам: он тут главный
DUR = VR.DUR["s24"]
T1, T2 = 3.66, 5.98
_D = {}
KREM = m2("fff4e0", "ecd0c0", "a07898", "4c3060", "ffffff", "d8b0b0", hard=1, hiw=0.30, line=0.45, tex=1)
KRAY = m2("ffe8d0", "d8a8a0", "805c88", "3c2850", "ffffff", "c09098", hard=1, hiw=0.35, line=0.45)
KRSN = m2("f03c44", "c02040", "701438", "300c28", "ffb0a0", "a02848", hard=1, hiw=0.30, line=0.45)
GALST = m2("5468c8", "34409c", "1c2060", "0c0c30", "c0c8ff", "2c3888", hard=0, hiw=0.18, line=0.45)
GALSP = m2("e8d8b0", "c0a08c", "705878", "302448", "ffffff", "a08890", hard=0, hiw=0.18, line=0.0)
PLN, SHIR = 1.95, 0.55


def _shirina(u):
    """Половина ширины доски по длине: u 0 хвост … 1 нос."""
    return SHIR / 2 * max(0.0, 1 - abs(2 * u - 0.96) ** 2.7 / 1.12) ** 0.62


def paluba(c):
    """Верх доски 55 × 195 см: лак, полосы, солнце, надпись во всю длину."""
    c.drawRect(skia.Rect.MakeWH(55, 195), pt(sh=lin(0, 0, 0, 195, ["fff2dc", "ffe8cc", "ffeed8"])))
    c.drawRect(skia.Rect.MakeWH(55, 21), pt("e83848")), c.drawRect(skia.Rect.MakeXYWH(0, 22.4, 55, 2.0), pt("f8a038")), c.drawRect(skia.Rect.MakeXYWH(0, 25.6, 55, 1.2), pt("18a0a0"))
    c.drawRect(skia.Rect.MakeXYWH(0, 146, 55, 60), pt("18888c")), c.drawRect(skia.Rect.MakeXYWH(0, 142.6, 55, 2.0), pt("f8a038")), c.drawRect(skia.Rect.MakeXYWH(0, 139.6, 55, 1.2), pt("e83848"))
    c.save(), c.translate(27.5, 86), c.rotate(-90)
    s = 21 * 99 / lwid("ПОДПИСЫВАЙСЯ", 21, BLACK())
    lab(c, "ПОДПИСЫВАЙСЯ", 0.7, 1.0, s, BLACK(), pt("f8a038")), lab(c, "ПОДПИСЫВАЙСЯ", 0, 0, s, BLACK(), pt("d81c38"))
    c.restore()
    c.drawLine(27.5, 0, 27.5, 26, pt("8c5040", 0.55, 0.5)), c.drawLine(27.5, 146, 27.5, 195, pt("0c4c58", 0.55, 0.5))
    q = np.random.default_rng(5)
    for _ in range(46):  # царапины и воск
        x, y = q.uniform(6, 49), q.uniform(20, 190)
        c.drawLine(x, y, x + q.uniform(-3, 3), y + q.uniform(-7, 7), pt("ffffff" if q.random() < 0.7 else "a07860", 0.35, q.uniform(0.15, 0.4)))


def doska(tx=None):
    """Доска: длина по z (0 хвост … PLN нос), верх смотрит к нам, −y. Борта круглые, нос загнут."""
    g = Geo()
    izg = lambda u: 0.13 * cl((u - 0.55) / 0.45) ** 2.2 + 0.03 * cl((0.25 - u) / 0.25) ** 2

    def verh(u, v):
        w = np.vectorize(_shirina)(v)
        x = (2 * u - 1) * w
        return x, -0.030 + 0.016 * (2 * u - 1) ** 2 - np.vectorize(izg)(v), v * PLN

    def niz(u, v):
        w = np.vectorize(_shirina)(v)
        x = (1 - 2 * u) * w
        return x, 0.030 - 0.022 * (2 * u - 1) ** 2 - np.vectorize(izg)(v), v * PLN

    if tx is None:
        grid(g, verh, 14, 60, KREM_, cu=False)
    else:
        x0, y0, k, w_, h_ = tx.r["доска"]
        grid(g, verh, 18, 80, KREM, uv=(x0, y0 + h_ * k, w_ * k, -h_ * k))
    grid(g, niz, 14, 60, KRAY)
    for sd in (-1, 1):  # борт
        P = [(sd * _shirina(u), -izg(u), u * PLN) for u in np.linspace(0.004, 0.996, 46)]
        g.tube([tuple(p) for p in P], 0.021, KRAY, 10)
    return g


KREM_ = m2("fff4e0", "ecd0c0", "a07898", "4c3060", "ffffff", "d8b0b0", hard=1, hiw=0.30, line=0.45)


def _ik(h, a, l1, l2, pole):
    d = a - h
    L = min(np.linalg.norm(d), (l1 + l2) * 0.999)
    e = un(d)
    x = (l1 ** 2 - l2 ** 2 + L ** 2) / (2 * L)
    p = un(np.asarray(pole, float) - e * (np.asarray(pole, float) @ e))
    return h + e * x + p * math.sqrt(max(0.0, l1 ** 2 - x ** 2))


class Serf(Begun3):
    """Стоит на доске спиной к нам, лицом к волне: колени согнуты, руки в стороны. pr — присед 0…1, bal — перекос."""

    def __init__(s, p, pr=0.6, bal=0.0, mah=0.0):
        s.szadi = True
        T = np.array([p[0] + 0.02, p[1] - 0.14 - 0.06 * pr, mix(0.80, 0.56, pr) + 0.03])
        s.nogi = []
        for sd, ax, ay in ((-1, -0.36, 0.02), (1, 0.38, 0.05)):
            h = T + np.array([sd * 0.088, 0, 0])
            a = np.array([p[0] + ax, p[1] + ay - 0.05, 0.125])
            kn = _ik(h, a, BED, GOL, (sd * 0.75, 0.9, 0.15))
            f = un(np.array([0.16 if sd > 0 else -0.10, 1.0, -0.02]))
            s.nogi.append((sd, h, kn, a, f, un(a - kn)))
        s.T = T
        lean, roll = 20.0 + 8 * pr, 7 * bal
        kw = dict(fwd=(0, 1, 0), lean=lean, roll=roll, yaw=-24, nod=-0.55 * lean, tilt=-0.7 * roll)
        m = _Ob("vadim", (0, 0, 0), dict(ty=68.5), **kw)
        s.m = m = _Ob("vadim", T + m.up * (TAZ * U * 0.978) + np.array([0, 0.015, 0]), m.P, **kw)
        for sd in (-1, 1):
            sO = -sd
            S_ = m.at(sO * (20.3 * Ob.K10.MK["vadim"]["w"] + 0.9 - 0.0595 / U), 6.7 + 0.0595 / U, 0.6)
            if sd > 0:
                u, f = un(np.array([0.86, 0.34, 0.06 - 0.30 * bal + 0.1 * mah])), un(np.array([0.90, 0.34, 0.20 - 0.25 * bal]))
            else:
                u, f = un(np.array([-0.88, 0.10, 0.22 + 0.34 * bal + 0.1 * mah])), un(np.array([-0.62, 0.10, 0.66 + 0.2 * bal]))
            E = S_ + u * LU * U
            W3 = E + f * LF * U
            m.ruka(sO, W3, [("relax", 0.55), ("open2", 0.45)], un(f + np.array([0.12 * sd, 0, -0.25])), un(np.array([0.10 * sd, -0.30, 0.95])), None, E - (S_ + W3) / 2, h=0.93)
        s._heap()
        s.X.add(_D["доска г"], T_(p[0] - 0.96, p[1], 0.055) @ R_("x", 15) @ R_("y", 90) @ R_("z", 90))


ZAR = 0.350  # насколько доска вкопана, м


def init():
    if "готово" in _D:
        return
    f12.init(), S14.init(), OK.tkani()
    tx = Tex(1024, 2700)
    tx.add("доска", 55, 195, paluba, 13)
    sk = nebo11.vse()[1].astype("f4")  # то же небо, что в фильме, но теплее: огонь у воды, лиловый верх
    M = np.array([[1.10, 0.10, 0.02], [0.10, 0.92, -0.06], [0.06, 0.02, 0.84]], "f4")
    sk = np.clip(sk[..., :3] @ M.T + np.array([6, -4, -4], "f4"), 0, 255).astype("u1")
    fog = (255, 170, 120, 40.0, 400.0, 0.8, 16.0)
    r0 = int((nebo11.Bs.SK_[1] - 3.4) * 30)  # лесок у горизонта не нужен: тут только вода
    sk[r0:] = np.clip(sk[r0 - 6:r0].mean(0)[None] * np.linspace(1, 1.03, len(sk) - r0)[:, None, None], 0, 255)
    Tx = tx.done()
    for nm, gr in (("а", 14.0), ("б", 27.5)):  # солнце неба ставим туда, где оно в кадре
        pl = Place(Tx, np.full((8, 8, 3), (120, 92, 116), "u1"), (-5, 5, 1.0), np.ascontiguousarray(np.roll(sk, -int(gr * 30), 1)), np.array(f02._skp(), "f8"), L=(-0.35, -0.62, 0.55), fog=fog, dark=0.52)
        pl.tn = np.array([1.06, 0.95, 0.90, 1.0, 0.5])
        _D["pl" + nm] = pl
    g = Geo()
    grid(g, lambda u, v_: (800 * u - 400, 300 + 1.0 * v_, 0 * u), 3, 3, KRAY)
    _D.update(pl=_D["plа"], край=g.done())
    _D["доска т"], _D["доска г"] = doska(tx).done(), doska().done()
    d_ = _D["доска т"]  # хвост доски в песке: ниже уровня песка её не рисуем
    q_ = np.asarray(d_["V"])[np.asarray(d_["T"])]
    kr = (q_[..., 2] - 0.0875 * q_[..., 0]).max(1) > ZAR
    _D["доска в песке"] = dict(d_, T=np.asarray(d_["T"])[kr], G=np.asarray(d_["G"])[kr])
    q = np.random.default_rng(7)
    _D["зыбь"] = OK.volny(q, [(30, 1.35, 5), (17, 0.62, -13), (8.2, 0.24, 22), (4.6, 0.11, -30), (2.7, 0.05, 12), (1.6, 0.026, -48), (0.95, 0.014, 40), (0.6, 0.007, -10)])
    _D["мелкая"] = OK.volny(q, [(9, 0.06, 6), (4.6, 0.05, -30), (2.7, 0.03, 12), (1.6, 0.018, -48), (0.95, 0.010, 40), (0.6, 0.006, -10)])
    B, SS = np.zeros(8), np.zeros(5)
    OK.more(np.zeros((16, 9, 4), "u1"), 0.0, 0.0, 1.3, 9.0, 0.0, _D["зыбь"], B, SS, 0.0, 0.1, *OK.tkani(), OK.NEBO, OK.TELO)  # собрать до рабочих
    _D["готово"] = 1


def nebo(v, nm="а"):
    X = Kucha()
    X.add(_D["край"])
    return Far((_D["pl" + nm], X, v, ((0, 60, 3), 60.0)), soft=0.5, dim=1.0)


rovno = lambda E, fov: (np.asarray(E, float), np.asarray(E, float) + np.array([0, 1.0, 0]), fov, 0.0)


def chayki(c, t, g, n=7, seed=2):
    q = np.random.default_rng(seed)
    for i in range(n):
        x, y, z = q.uniform(-9, 9) + 0.9 * t, q.uniform(28, 60), q.uniform(6, 17)
        X, Y, m = g(g.E[0] + x, g.E[1] + y, z + 0.4 * sin(t + i))
        a = 0.55 * sin(5.5 * t + 2 * i)
        s = m * 0.55
        p = skia.Path()
        p.moveTo(X - s, Y - s * a), p.quadTo(X - 0.45 * s, Y - s * (0.42 + 0.3 * a), X, Y), p.quadTo(X + 0.45 * s, Y - s * (0.42 + 0.3 * a), X + s, Y - s * a)
        c.drawPath(p, pt("2c1c44", 0.9, max(1.6, 0.13 * s)))


# ------------------------------------------------------------ океан и название
def o1(t):
    init()
    E = np.array([0.25 * sin(0.5 * t), 1.6 * t, 2.35 + 0.22 * sin(1.1 * t + 0.6)])
    fov, sl = 50.0, (0.0, 0.108)
    v, g = rovno(E, fov), OK.Glaz(E, fov)

    def f(c, *_):
        OK.solnce(c, g, *sl, r=104), chayki(c, t, g)
        OK.voda(c, t, E, fov, _D["зыбь"], solnce=sl)
        OK.blesk(c, g, t, sl[0], n=520, y0=26, y1=420, sh=0.055, z=0.55)
        OK.list_palmy(c, -60, -40, 38, 620, t, seed=1), OK.list_palmy(c, 60, -90, 66, 560, t, seed=4)
        OK.list_palmy(c, 1130, -30, 140, 560, t, seed=2), OK.list_palmy(c, 1010, -110, 112, 480, t, seed=5)

    kino.look(vin=0.20, con=0.10, sat=1.10, bloom=0.30)
    return [nebo(v), f]


# ------------------------------------------------------------ волна
XB = -2.55


def _na_volne(x, hr, t, B):
    """Точка на передней стороне волны, где высота — доля hr от гребня."""
    SH = OK.tkani()[1]
    ys = np.linspace(B[0] + 0.1, B[0] - 4.2, 240)
    H = OK.val(x, B[0], t, B, SH)[1]
    for y in ys:
        z = OK.val(x, float(y), t, B, SH)
        if z[2] > 0 and z[0] <= hr * H:
            return float(y), z[0]
    return float(ys[-1]), 0.0


def put_serfa(t):
    """Где он на волне: доля высоты и x. Спуск, поворот у подошвы, снова вверх."""
    n = t - T1
    hr = 0.60 - 0.36 * io_(n, 0.05, 0.95) + 0.34 * io_(n, 1.05, 2.2)
    return -0.55 + 0.95 * io_(n, 0.0, 1.6), hr


def o2(t):
    init()
    n = t - T1
    E = np.array([-0.12 + 0.12 * n, 0.0, 1.12 + 0.05 * sin(1.7 * t)])
    fov, sl = 43.0 - 1.5 * io_(n, 0, 2.3), (0.13, 0.285)
    v, g = rovno(E, fov), OK.Glaz(E, fov)
    B = np.array([6.6 - 0.10 * n, 2.75, XB + 0.10 * n, 3.1, 0.012, 4.0, 3.4, 14.0])
    SH = OK.tkani()[1]

    def kub(c, *_):
        OK.solnce(c, g, *sl, r=112), chayki(c, t, g, 5, 6)
        q = np.random.default_rng(11)  # брызги с гребня: ветер с берега сдувает их назад
        for i in range(420):
            u = (t * q.uniform(0.7, 1.3) + q.random()) % 1.0
            x = q.uniform(-4.2, 2.6)
            b = OK.val(x, B[0], t, B, SH)
            k = OK.cl_(1 - (x - B[2]) / 6.5)
            z = b[1] - 0.05 + (0.55 * u - 0.55 * u * u + 0.42 * u * q.random()) * (0.35 + 0.9 * k)
            X, Y, m = g(x - 0.5 * u, B[0] + 0.3 + 1.4 * u, z)
            r = m * q.uniform(0.004, 0.022) * (1 + 1.4 * u)
            c.drawCircle(X, Y, r, pt("fff2cc", (1 - u) * 0.95 * (0.5 + 0.5 * k)))
            if i % 4 == 0:
                c.drawPath(ell(X, Y, r * 6, r * 3.4), pt("ffe4b8", 0.20 * (1 - u) * (0.3 + 0.7 * k), blur=8))
        OK.voda(c, t, E, fov, _D["мелкая"], B, solnce=sl)

    def sled(c, *_):
        """Белый след за доской: вода в кадре едет назад и вверх по склону."""
        P = []
        for i in range(40):
            a = 0.020 * i
            x0, hr = put_serfa(max(T1 - 0.4, t - a)) if t - a > T1 - 0.4 else put_serfa(T1)
            x = x0 - 1.10 - 3.4 * a
            y, z = _na_volne(x, min(0.90, hr * (1 + 0.5 * a) + 0.01), t, B)
            X, Y, m = g(x, y - 0.02, z)
            P.append((X, Y, m * (0.030 + 0.16 * a ** 0.7) * (1 - 0.35 * a)))
        q = np.random.default_rng(5)
        for w, k, al in ((1.25, "bfe8dc", 0.45), (0.80, "fff4e4", 0.92)):
            A = [(x, y - w * h * (1 + 0.30 * sin(1.7 * i - 14 * t))) for i, (x, y, h) in enumerate(P)] + [(x, y + 0.7 * w * h * (1 + 0.35 * sin(2.3 * i + 11 * t))) for i, (x, y, h) in list(enumerate(P))[::-1]]
            c.drawPath(kit.poly(A), pt(k, al))
        X, Y, h = P[0]
        for i in range(120):  # веер брызг из-под борта
            u = (2.4 * t * q.uniform(0.8, 1.2) + q.random()) % 1.0
            a, s = math.radians(q.uniform(18, 74)), q.uniform(90, 330)
            x, y = X + 120 * q.random() - s * u * cos(a), Y - s * u * sin(a) + 260 * u * u
            c.drawCircle(x, y, q.uniform(1.6, 6.5) * (1 - 0.6 * u), pt("fffaf0" if i % 3 else "8ce0d0", 0.95 * (1 - u ** 2)))

    def serf(c, *_):
        x, hr = put_serfa(t)
        y, z = _na_volne(x, hr, t, B)
        x2, h2 = put_serfa(t + 0.05)
        X, Y, m = g(x, y, z)
        m *= SM
        ug = -math.degrees(math.atan2((h2 - hr) * B[1] * 1.2, 0.30)) * 0.55 + 2.5 * sin(3.1 * n)
        pr = 0.50 + 0.45 * gorb(n, 0.35, 1.45) - 0.22 * io_(n, 1.4, 2.2)
        c.drawPath(ell(X, Y + 0.05 * m, 0.95 * m, 0.10 * m), pt("06283c", 0.45, blur=10))
        SF.risuy(c, X, Y, m, ug, t, pr, ves=0.35 * sin(2.6 * n + 0.4) + 0.25 * gorb(n, 0.3, 1.3), ruk=0.55 * sin(3.3 * n + 1.1))
        q = np.random.default_rng(8)  # вода через нос доски
        for k in range(46):
            u = (2.0 * t + q.random()) % 1.0
            c.drawCircle(X + m * (0.55 - 1.1 * u + 0.35 * q.random()), Y - m * (0.02 + 0.24 * u * (1 - u) * q.random()) + 8, m * q.uniform(0.004, 0.014), pt("ffffff", 0.9 * (1 - u)))

    def kapli_(c, *_):  # капли на стекле камеры
        q = np.random.default_rng(21)
        for i in range(12):
            x, y, r = q.uniform(40, 1040), q.uniform(60, 1860), q.uniform(9, 26)
            y += 26 * n * q.random()
            c.drawPath(ell(x, y, r, r * 1.15), pt("ffffff", 0.13)), c.drawPath(ell(x, y, r, r * 1.15), pt("ffffff", 0.30, 2)), c.drawCircle(x - 0.35 * r, y - 0.4 * r, 0.22 * r, pt("ffffff", 0.75))

    kino.look(vin=0.22, con=0.10, sat=1.10, bloom=0.26)
    return [nebo(v), kub, sled, serf]


# ------------------------------------------------------------ берег
def o3(t):
    init()
    n = t - T2
    E = np.array([0.05 - 0.05 * n, 0.0, 1.22 + 0.02 * n])
    fov, sl = 46.0, (-0.24, 0.108)
    v, g = rovno(E, fov), OK.Glaz(E, fov)
    nak = 3.6 - 2.45 * io_(n, 0.05, 1.45) + 0.12 * io_(n, 1.5, 2.2)  # накат добегает до доски
    B = np.array([12.4 - 0.9 * n, 0.95, 1.8 - 0.5 * n, 1.3, 0.004, 2.4, 0.0, 16.0])
    SP = np.array([1.0, 7.5, 0.055, nak, 0.0])
    SH = OK.tkani()[1]
    ps = lambda x, y: OK.pesok(x, y, SP, SH)
    DB, NB_ = np.array([0.045, 2.02]), np.array([0.41, 1.70])

    def fon(c, *_):
        OK.solnce(c, g, *sl, r=104), chayki(c, t, g, 6, 9)
        OK.voda(c, t, E, fov, _D["мелкая"], B, SP, solnce=sl)
        OK.blesk(c, g, t, sl[0], n=260, y0=15, y1=300, sh=0.06)
        # длинные тени к нам: солнце за вещами
        for x, y, w, h, a in ((DB[0], DB[1], 0.24, 1.6, 0.40), (-0.40, 1.78, 0.13, 0.10, 0.34), (-0.52, 1.92, 0.13, 0.10, 0.34), (NB_[0], NB_[1], 0.022, 0.05, 0.40)):
            L = min(h / sl[1], y - 0.62)
            P = [(x - w, y), (x + w, y), (x + w * 0.9 - sl[0] * L, y - L), (x - w * 0.9 - sl[0] * L, y - L)]
            c.drawPath(kit.poly([g(px, py, ps(px, py))[:2] for px, py in P]), pt("3c1c50", a, blur=7))

        for x, y, rx, ry, a in ((-0.345, 1.775, 0.165, 0.060, 0.55), (-0.340, 1.785, 0.135, 0.040, 0.72), (-0.460, 1.905, 0.165, 0.060, 0.55), (-0.455, 1.915, 0.135, 0.040, 0.72), (NB_[0], NB_[1] - 0.022, 0.036, 0.022, 0.80), (NB_[0], NB_[1] - 0.022, 0.024, 0.014, 0.60), (DB[0], DB[1] - 0.02, 0.27, 0.06, 0.55)):  # тень прямо под вещами: лежат, а не висят
            XX, Y, m = g(x, y, ps(x, y))
            XY2 = g(x, y - ry, ps(x, y - ry))[1]
            c.drawPath(ell(XX, Y, rx * m, max(3.0, abs(XY2 - Y))), pt("2c1238", a, blur=5))
        for i in range(7):  # босые следы от туфель к воде
            y = 2.06 + 0.20 * i
            x = -0.34 + 0.050 * i + (0.055 if i % 2 else -0.055)
            a = 0.62 * cl((OK.kraj(x, t, SP, SH) - y) / 0.10)
            if a <= 0:
                continue
            XX, Y, m = g(x, y, ps(x, y))
            h_ = abs(g(x, y - 0.12, ps(x, y - 0.12))[1] - Y)
            c.drawPath(ell(XX, Y + 0.30 * h_, 0.034 * m, 0.42 * h_), pt("5c3050", a, blur=2)), c.drawPath(ell(XX + 2, Y - 0.42 * h_, 0.042 * m, 0.36 * h_), pt("5c3050", a, blur=2))
            for j in range(5):
                c.drawPath(ell(XX + (0.034 - 0.017 * j) * m * (1 if i % 2 else -1), Y - (0.98 - 0.05 * abs(j - 1)) * h_, 0.0085 * m, 0.11 * h_), pt("5c3050", a, blur=1))
            c.drawPath(ell(XX, Y + 0.86 * h_, 0.040 * m, 0.10 * h_), pt("ffd8b8", 0.5 * a, blur=2))

    X = Kucha()
    zb = ps(*DB)
    kach = 0.5 * sin(1.9 * t)
    Md = T_(DB[0], DB[1], zb - 0.36) @ R_("y", 5.0 + 0.2 * kach) @ R_("x", -4)
    X.add(_D["доска в песке"], Md)
    # галстук на доске: узел сбоку, концы полощет ветер
    gt = Geo()
    zu = 1.665
    w = _shirina(zu / PLN) + 0.022
    kol = [(w * 1.04 * cos(a), -0.075 + 0.052 * sin(a), zu + 0.02 * cos(a)) for a in np.linspace(0, 2 * pi, 34)]
    gt.tube([tuple((Md @ np.array([*p_, 1.0]))[:3]) for p_ in kol], 0.014, GALST, 8)
    uz = (Md @ np.array([w * 0.98, -0.095, zu, 1.0]))[:3]
    rboxs = lambda q_, m_: grid(gt, q_, 10, 26, m_, cu=False)
    for L_, dz, fz, wd in ((0.46, -0.05, 0.0, 0.040), (0.30, 0.03, 1.4, 0.026)):
        def lenta_(u, v_, L_=L_, dz=dz, fz=fz, wd=wd):
            s_ = v_ * L_
            b_ = 0.055 * v_ * np.sin(7.5 * v_ - 9 * t + fz)
            sh = wd * (0.45 + 0.75 * v_) * np.where(v_ > 0.88, (1 - v_) / 0.12 * 0.95 + 0.05, 1.0)
            return uz[0] + s_ * 0.93, uz[1] - 0.012 + b_ + 0.006 * np.cos(3 * u), uz[2] + dz * v_ - 0.10 * v_ * v_ + 0.045 * v_ * np.sin(6 * v_ - 8 * t + fz) + (2 * u - 1) * sh
        rboxs(lenta_, GALST)
        def iznanka(u, v_, f_=lenta_):
            x, y, z = f_(1 - u, v_)
            return x, y + 0.004, z
        rboxs(iznanka, GALST)
        for k_ in (0.35, 0.55, 0.75):
            def pol_(u, v_, f_=lenta_, k_=k_):
                x, y, z = f_(u, k_ + 0.05 * v_ + 0.05 * u)
                return x, y - 0.002, z
            grid(gt, pol_, 6, 3, GALSP, cu=False)
    grid(gt, lambda u, v_: (uz[0] + 0.026 * np.cos(2 * pi * u) * np.sin(pi * v_), uz[1] - 0.004 + 0.022 * np.sin(2 * pi * u) * np.sin(pi * v_), uz[2] - 0.031 * np.cos(pi * v_)), 16, 10, GALST, cu=True)
    X.add(gt.done())
    for x, y, a, l_ in ((-0.40, 1.78, 118, 0), (-0.52, 1.92, 104, 0)):  # его туфли ждут на песке
        X.add(f12._Q["ботинок"], T_(x, y, ps(x, y) - 0.013) @ R_("z", a))
    # нос: вода подхватывает его и катит
    vs = io_(t, T2 + 0.95, T2 + 1.55)
    xn, yn = NB_[0] + 0.05 * vs, NB_[1] - 0.06 * vs
    X.add(S14.nos_model(), T_(xn, yn, ps(xn, yn) + 0.021 + 0.014 * vs + 0.004 * vs * sin(7 * t)) @ R_("z", -30 + 35 * vs) @ R_("x", -112 + 16 * vs) @ S_(1.2))
    X.light((-0.9, 2.9, 1.6), "ffb070", 2.4, 1.0), X.light((0.3, 0.7, 1.7), "d0a8ff", 1.8, 0.55)
    Ln = Near((_D["pl"], X, v, ((0.0, 1.8, 0.8), 1.1)), line=0.0035, key=981)

    def pered(c, *_):
        ye = lambda x: OK.kraj(x, t, SP, SH)
        # холмик песка у основания доски
        XX, Y, m = g(DB[0] - 0.015, DB[1] - 0.035, zb)
        q = np.random.default_rng(9)
        a_ = 1 - 0.75 * cl((DB[1] - ye(DB[0])) / 0.4)
        P = [(XX + m * 0.33 * cos(b), Y + 6 - (m * 0.050 if sin(b) > 0 else m * 0.032) * sin(b) * (1 + 0.16 * sin(7 * b + 1))) for b in np.linspace(0, 2 * pi, 60, endpoint=False)]
        yv = min(p_[1] for p_ in P)
        c.drawPath(kit.poly(P), pt(sh=lin(0, yv, 0, Y + 6 + 0.034 * m, [C("f0bca0", a_), C("c48c8c", a_), C("a07080", 0.0)])))
        for _ in range(70):
            b, r_ = q.uniform(0, 2 * pi), q.uniform(0, 0.95) ** 0.5
            c.drawCircle(XX + m * 0.31 * r_ * cos(b), Y + 6 - m * 0.034 * r_ * sin(b), q.uniform(0.8, 2.6), pt("ffe0c0" if q.random() < 0.5 else "7c4c64", 0.55 * a_))
        if ye(DB[0]) < DB[1] - 0.02:  # пена обтекает доску
            a = cl((DB[1] - ye(DB[0])) / 0.4)
            XX, Y, m = g(DB[0] - 0.02, DB[1] - 0.03, zb)
            q = np.random.default_rng(4)
            for i in range(44):
                u = q.uniform(-1, 1)
                c.drawPath(ell(XX + 0.27 * m * u, Y + 4 + 16 * q.random() + 9 * (1 - u * u), m * q.uniform(0.012, 0.034), m * q.uniform(0.006, 0.014)), pt("fff8f0" if i % 3 else "e8b8c0", 0.95 * a))
        if ye(NB_[0]) < NB_[1]:
            a = cl((NB_[1] - ye(NB_[0])) / 0.2)
            XX, Y, m = g(xn, yn, ps(xn, yn))
            c.drawPath(ell(XX, Y + 2, 0.034 * m, 0.008 * m), pt("fff4ec", 0.9 * a)), c.drawPath(ell(XX + 3, Y + 5, 0.05 * m, 0.010 * m), pt("ffffff", 0.7 * a, 3))
        OK.list_palmy(c, -90, -60, 44, 640, t, seed=1), OK.list_palmy(c, 40, -120, 72, 520, t, seed=4), OK.list_palmy(c, 1170, -90, 142, 620, t, seed=2)

    kino.look(vin=0.22, con=0.10, sat=1.10, bloom=0.24)
    return [nebo(v, "б"), fon, Ln, pered]


SHOTS = [(o1, 0.0, None), (o2, T1, None), (o3, T2, None)]
for g_ in (o1, o2, o3):
    g_.build = init
BYSTRO = [(3.6, 6.0, 4)]
TITLES = []


def top(c, t):
    b = 1 - io_(t, 0.0, 0.55)  # из солнечной засветки
    if b > 0:
        q = pt("ffd890", 0.95 * b)
        q.setBlendMode(skia.BlendMode.kScreen), c.drawPaint(q)
    if 1.10 < t < T1 + 0.02:  # название: зажглось, мигнуло, горит
        k = io_(t, 1.12, 1.24) * (0.55 if 1.27 < t < 1.31 or 1.38 < t < 1.41 else 1.0)
        c.save(), c.translate(552, 470), c.scale(0.98 + 0.02 * io_(t, 1.1, 3.6), 0.98 + 0.02 * io_(t, 1.1, 3.6)), c.scale(k * 0.04 + 0.96, k * 0.04 + 0.96)
        if k > 0.02:
            c.saveLayerAlpha(None, int(255 * k)), p21.nazvanie(c, sv=k), c.restore()
        a = io_(t, 1.86, 2.10)
        if a > 0:
            [lab(c, "ФИЛЬМ 2012 ГОДА", 0, y_, 56, BLACK(), p_) for y_, p_ in ((172, pt("6c1c5c", 0.85 * a, 20, blur=9)), (175, pt("4c1048", a, 9)), (170, pt("fff8e4", a)))]
        c.restore()

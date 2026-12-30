"""Сцены 14–15 в новом виде: ночной мост, на ту же сумку рука вешает новую бирку «ЛЁШЕ 600 000 $» →
салонное зеркало: на первом «Лёша» улыбка сбивается, на «очень хороший клоун» получается; на торпеде лежит красный нос."""
from obsch14 import *
import f18 as _f, p17, bolnitsa11 as BO, u00, golovy10 as G10, s09
from f18 import *
from f18 import _E, _Q
from p17 import CX, mashina
from risunok import Pero

import salon14 as S14, kozha14
import dengi14 as DE
from hvat14 import Hvat, shar, korob

DUR = VR.DUR["s14"]
T14B, T15, TNS, TZR = 2.52, 3.86, 6.50, 7.78  # две бирки вплотную; зеркало; нос на торпеде; зеркало с носом
VES, OTP = 1.40, 1.72  # бирка повисла; рука отпустила
YAMKI = [(1.95, 0.22), (2.95, 0.26)]  # стыки моста: деньги подпрыгивают
_H = {}


def h_birka():
    """Твоя правая держит карточку за край: большой спереди, указательный и средний сзади. Оси карточки: x вправо, y вверх, z к зрителю, метры."""
    if "б" not in _H:
        f = un(np.array([-0.95, -0.30, 0.0]))
        kr = np.array([0.0677, 0.020, -0.0015])
        _H["б"] = Hvat("бирка14", -1, kr - f * 0.126 + np.array([0, 0, -0.0115]), f, np.array([0.0, 0.0, -1.0]), korob(0.1354, 0.0790, 0.0030, T_(0, 0.0057, 0)), prizhat=False, tolko=("index", "middle"), maxi=(14, 30, 24), start=(-4, 4, 2))
    return _H["б"]


def h_nos():
    """Нос берут щепотью: большой с ближней стороны, указательный и средний с дальней, шарик между подушечками. Оси мира, центр — нос."""
    if "н" not in _H:
        f = un(np.array([-0.30, 0.78, -0.55]))
        b = un(np.array([0.16, 0.50, 0.85]))
        b = un(b - f * (b @ f))
        l = -np.cross(f, b)  # куда смотрит большой у правой руки
        # место шарика в кисти найдено перебором: большой против указательного и среднего, все три подушечки касаются
        _H["н"] = Hvat("нос14", -1, -f * 0.120 + b * 0.040 - l * 0.046, f, b, shar((0, 0, 0), 0.0250), prizhat=False, tolko=("index", "middle"), maxi=(60, 75, 50), start=(0, 6, 6), razv=(3, -2, -5, -9))
    return _H["н"]


def nos_model():
    """Клоунский нос из мягкой резины: шов по кругу, сзади прорезь с тёмным нутром и валиком по краю."""
    if "нм" not in _H:
        g = Geo()
        R0 = 0.025
        g.lathe([(R0 * sin(a), -R0 * cos(a)) for a in np.linspace(0, pi * 0.80, 26)], BO.NOSM, None, 48, 60)
        a1 = pi * 0.80
        g.lathe([(R0 * sin(a1) + 0.0010 * cos(q) - 0.0004, -R0 * cos(a1) + 0.0010 * sin(q)) for q in np.linspace(-1.2, 3.6, 9)], NKR, None, 40, 40)
        g.lathe([(R0 * sin(a1) - 0.0008, -R0 * cos(a1)), (R0 * 0.55, 0.004), (0, -0.006)], NNU, None, 40, 40)
        g.lathe([(R0 + 0.00035, -0.0006), (R0 + 0.00055, 0.0), (R0 + 0.00035, 0.0006)], NKR, None, 60, 40)
        _H["нм"] = g.done()
    return _H["нм"]


NKR = mat2("ff5c4c", "c81c1c", "6c0810", "34040a", "ffd0c0", "a01418", hard=0, hiw=0.5, line=0.2)
NNU = mat2("5c0c10", "34060a", "180206", "0c0104", "8c2020", "2c0408", hard=0, hiw=0.0, line=0.0)
K10 = G10.K10 if hasattr(G10, "K10") else __import__("kostyum10")
_i0 = _f.init


def init():
    if "с14" in _E:
        return
    _i0(), BO.init(), Sa.init(), u00.rezhim(0)
    _E["с14"] = 1


def j1(t):
    """Та же сумка на том же диване, за стеклом мост. Рука вешает поверх старой бирки новую."""
    init()
    D = Sa.init()
    O = lambda x, dy, z: np.array([CX + x, dy, z])
    f_, gde = _f.faza(t)
    tr = 0.0012 * sin(t * 23) + 0.0008 * sin(t * 37)
    k = io_(t, 0.0, T14B + 0.4)
    DE.DV.update(t=t, ud=YAMKI, bok=0.5 * sin(1.1 * t), drozh=0.6)
    M0 = Sa.mesto(-0.034 * 1.08 + 0.006)
    MB = mashina(0.0) @ M0
    tg = (MB @ D["бирка_м"])[:3, 3]
    E = vlerp(O(0.050, -0.420, 1.150), tg + np.array([0.05, 0.60, 0.33]), k) + [0, 0, tr]
    A = vlerp(O(Sa.SX + 0.02, -1.25, 0.660), tg + np.array([0.0, 0, -0.030]), k) + [0, 0, tr]
    v = (E, A, 45.0 - 5.0 * k, 1.0 * sin(0.9 * t))
    if t >= T14B:  # вплотную: новая бирка качнулась, за ней старая
        u = io_(t, T14B, T15)
        v = (tg + np.array([0.075 - 0.05 * u, 0.335, 0.115]) + [0, 0, 1.5 * tr], tg + np.array([-0.004, 0, -0.004]), 31.0 - 2.0 * u, 3.0 - 3.0 * u)
    z = io_(t, 0.28, VES)
    kc = 9 * exp(-max(t - OTP, 0) * 1.9) * sin(max(t - OTP, 0) * 7.5) if t > OTP else 0.0
    for u_, s_ in YAMKI:
        if t > u_:
            kc += 62 * s_ * exp(-(t - u_) * 1.5) * sin((t - u_) * 6.2)
    Mn = MB @ D["бирка_м"]
    Mt = T_(*(np.array([0.20, 0.30, -0.10]) * (1 - z))) @ T_(*(np.array([-0.012, 0.016, -0.006]))) @ Mn @ T_(0, 0.060, 0) @ R_("z", kc + 24 * (1 - z)) @ T_(0, -0.060, 0) @ S_(1.10)
    R1 = Kucha()
    h = io_(t, OTP, OTP + 0.55)
    if h < 1:
        Mc = np.eye(4)
        for a_ in range(3):
            Mc[:3, a_] = un(Mt[:3, a_])
        Mc[:3, 3] = Mt[:3, 3]
        H = h_birka()
        m = pov(O(0.02, -0.50, 1.12), fwd=(0, -1, 0), dz=-0.17, dy=-0.10)
        W, ff, bb = H.mir_(Mc)
        m.ruka(-1, W + (Mc[:3, 0] * 0.20 + Mc[:3, 1] * -0.10 + Mc[:3, 2] * 0.10) * h, [(H.imya, 1.0)] if h == 0 else [(H.imya, 1 - h), ("relax", h)], ff, bb, None, (-0.75, 0.35, -0.45))
        m.v_scenu(R1)
    sv = lambda Q: (Q.light(tuple(O(0.35 - 0.5 * gde, -0.62 - 0.35 * gde, 1.28)), "ffc88c", 1.2, 0.30 + 0.75 * f_), Q.light(tuple(O(-0.45, -0.85, 1.05)), "7ca4ff", 0.9, 0.60))

    def vesh(X, M):
        Sa.sumka(X, M @ M0, birka=True)
        X.add(D["бирка2"], Mt)
        sv(X)

    sv(R1)
    kino.look(vin=0.36, con=0.16, sat=1.06, bloom=0.14)
    L = [_f.most_(v, t, 521, 3.0), lambda c: p17.steklo_szadi(c, v, 0.0, t, 0.0), p17.zad_(t, v, vesh, 1.08, 522, sv=0.45 + 0.5 * f_)]
    if h < 1:
        L.append(v_sloy(D["pl"], R1, v, (tuple(tg), 0.8), 523))
    return L


# ------------------------------------------------------------ зеркало
def glaza15(t, k):
    """Твои глаза: улыбка сбивается на первом «Лёша» и выходит в конце."""
    a = io_(t, 4.60, 4.86) * (1 - io_(t, 5.30, 5.58)) + 0.8 * io_(t, 5.98, 6.16) * (1 - io_(t, 6.34, 6.50))  # первая и вторая попытка
    b = io_(t, 7.95, 8.35)
    pust = gorb(t, 5.36, 5.95)  # сбился: взгляд в сторону
    mig = gorb(t, 4.20, 4.36) + gorb(t, 5.52, 5.68) + gorb(t, 7.86, 8.02) + gorb(t, 8.95, 9.10)
    ns = t >= TNS

    def f(c):
        w, h = 1040, 250
        c.save(), c.clipRect(skia.Rect.MakeWH(w, h))
        c.drawRect(skia.Rect.MakeWH(w, h), pt(sh=lin(0, 0, 0, h, ["0c1028", "070918"])))
        c.drawPath(rr(560, 26, 440, 128, 30), pt(sh=lin(0, 26, 0, 154, ["1c2c70", "3c4c9c"])))
        c.save(), c.clipPath(rr(560, 26, 440, 128, 30), doAntiAlias=True)
        for i in range(12):
            u = ((i / 12 + 0.30 * t) % 1.0) ** 1.7
            for s in (-1, 1):
                c.drawCircle(780 + s * (24 + 210 * (1 - u)), 100 - 62 * (1 - u), 4 + 11 * (1 - u), pt("ffd08c", 0.75, blur=3.5))
        c.restore()
        P = dict(open=(0.47 - 0.05 * a - 0.10 * b) * (1 - 0.95 * min(1, mig)), look=0.08 + 0.42 * pust, lookY=0.05 - 0.18 * pust, bi=0.18 * pust + 0.10 * a - 0.10 * b, bo=-0.05 + 0.30 * a + 0.12 * b, by=0.06 - 0.62 * a - 0.42 * b + 0.10 * pust, mouth="lyb" if a + b > 0.3 else "line", talk=0, tag=0)
        c.save(), c.translate(410 + 2.0 * sin(t * 2.3), (94 if ns else 138) + 1.2 * sin(t * 19) - 3.0 * b), c.rotate(-1.5 + 5.0 * a + 3.0 * b + (2.5 * sin(2.4 * t) if ns else 0))
        st = K10.mimika(P)
        st["yaw"] = 0.16
        c.scale(*((3.6, 3.6) if ns else (4.1, 4.1)))
        G10.GOL["ty"](Pero(c, 1.0), st, dict(warm="ffb060", rim="4c7cff", k=0.7))
        for s in (-1, 1):  # щёки поднимаются под глазами: улыбку видно и без рта
            for q in (a * 0.7, b):
                if q > 0.02:
                    c.drawPath(put_f([(s * 14, 19 - 3 * q), (s * 28, 23 - 5 * q), (s * 43, 17 - 4 * q)]), pt("8c4c3c", 0.55 * q, 2.0))
        if ns:  # нос на месте
            x_, y_, r_ = 6.0, 33.0 - 1.2 * b, 16.5
            c.drawCircle(x_, y_ + 2.0, r_ + 1.5, pt("3c1018", 0.45, blur=2.2))
            c.drawCircle(x_, y_, r_, pt(sh=skia.GradientShader.MakeRadial(skia.Point(x_ - 6, y_ - 7), r_ * 1.5, [C("ff7a64", 1), C("dc241c", 1), C("7c0a10", 1)], [0, 0.42, 1])))
            c.drawPath(ell(x_ - 6.0, y_ - 7.5, 3.6, 2.6), pt("ffe8e0", 0.9, blur=0.5)), c.drawArc(skia.Rect.MakeLTRB(x_ - r_ + 1.2, y_ - r_ + 1.2, x_ + r_ - 1.2, y_ + r_ - 1.2), -40, 100, False, pt("7ca0ff", 0.55, 1.3))
        c.restore()
        fo = 0.5 + 0.5 * sin(t * 4.6)
        c.drawRect(skia.Rect.MakeWH(w, h), pt("1c2860", 0.40 - 0.14 * fo))
        x = (t * 700) % 1700 - 300
        c.drawRect(skia.Rect.MakeWH(w, h), pt(sh=skia.GradientShader.MakeLinear([skia.Point(x - 220, 0), skia.Point(x + 220, 0)], [C("ffc070", 0.0), C("ffc070", 0.30), C("ffc070", 0.0)], [0, 0.5, 1]), mode="Plus"))
        c.drawRect(skia.Rect.MakeWH(w, h), pt(sh=lin(0, 0, 0, h, [C("000000", 0.35), C("000000", 0.0), C("000000", 0.45)], [0, 0.35, 1])))
        c.restore()

    return f


def put_f(P):
    p = skia.Path()
    p.moveTo(*P[0]), p.quadTo(*P[1], *P[2])
    return p


def j2(t):
    init()
    D, M = Sa.init(), mashina(0.0)
    n = t - T15
    f_, gde = _f.faza(t)
    tr = 0.0010 * sin(t * 23) + 0.0006 * sin(t * 37)
    q = io_(n, 0.0, TNS - T15)
    v = (np.array([CX - 0.045 + 0.016 * q, -0.060 + 0.075 * q, 1.196 + tr]), np.array([CX - 0.004, 0.335, 1.128 + tr]), 45.0 - 1.5 * q, 0.0)
    if t >= TZR:  # зеркало вплотную
        q = io_(t, TZR, DUR)
        v = (np.array([CX - 0.030, -0.060 + 0.045 * q, 1.205 + tr]), np.array([CX - 0.003, 0.335, 1.172 + 0.6 * tr]), 36.0 - 2.0 * q, 1.0)
    Y = Heap()
    Y.add(D["перёд"], M).add(D["капот"], M), Y.add(D["руль"], M @ Sa.RULM), M14.shitok(Y, M, 62.0, 2.1)
    if "засл" not in _E:
        g = Geo()
        g.box((0, 0.372, 1.395), (1.42, 0.012, 0.170), Sa.PLAS), rbox(g, (0, 0.03, 1.272), (1.36, 0.56, 0.030), 0.012, POTN, n=2), [rbox(g, (sx * 0.345, 0.175, 1.254), (0.42, 0.170, 0.018), 0.008, POTK, n=2) for sx in (-1, 1)]
        _E["засл"] = g.done()
    Y.add(_E["засл"], M)
    kat = 0.010 * sin(1.15 * t)
    if t < TNS:
        Y.add(nos_model(), M @ T_(0.052 + kat, NOS_Y, NOS_Z) @ R_("y", 2290 * kat) @ R_("x", -115))
    Y.light((CX - 0.3 * gde, -0.25, 1.02), "ffc070", 1.0, 0.10 + 0.50 * f_), Y.light((CX + 0.45, 0.20, 1.10), "7c98ff", 1.1, 0.5), Y.light((CX - 0.35 * gde, -0.05, 0.98), "ffb878", 1.0, 0.25 + 0.80 * f_), Y.light((CX + 0.50, 0.05, 0.98), "9c90ff", 1.1, 0.90)
    Y.light((CX + 0.10, 0.20, 1.16), "ffd0b0", 0.45, 0.75)

    def ekr(c, w_, k_, *_):
        Sa.na_ekran(c, w_, k_, M @ Sa.TELM, 0.0735, 0.1565, 390, 830, Sa.telefon(lambda q_: _f.karta_b(q_, n)))
        Sa.na_ekran(c, w_, k_, M @ M14.ZM, 0.242, 0.0582, 1040, 250, glaza15(t, k_), y=-0.0088)

    Zh.vkl((), (), ())
    kino.look(vin=0.36, con=0.15, sat=1.06, bloom=0.14)
    return [_f.most_(v, t, 531, 5.0, nazad=False), Near((D["pl"], Y, v, ((CX, 0.3, 1.15), 0.8), None, ekr), line=0.003, key=532)]


def j3(t):
    """Нос на торпеде вплотную: катается на поворотах; пальцы берут его и несут к твоему лицу."""
    init()
    D, M = Sa.init(), mashina(0.0)
    n = t - TNS
    f_, gde = _f.faza(t)
    tr = 0.0008 * sin(t * 23) + 0.0005 * sin(t * 37)
    O = lambda x, y, z: np.array([CX + x, y, z])
    h = io_(n, 0.10, 0.50)  # рука пришла
    up = in_(n, 0.60, 1.26, 1.7)  # унесла к тебе
    kat = 0.012 * sin(5.2 * n + 0.4) * (1 - h)
    c0 = O(0.052 + kat, NOS_Y, NOS_Z)
    E = O(0.006, 0.120, 1.135 + tr)
    c = vlerp(c0, E + np.array([0.004, 0.045, -0.030]), up) + np.array([0, 0, 0.012 * gorb(n, 0.58, 1.0)])
    v = (E, vlerp(O(0.040, 0.515, 0.990), O(0.03, 0.515, 1.03), up) + [0, 0, tr], 34.0, 2.0)
    Y, R = Heap(), Kucha()
    Y.add(D["перёд"], M).add(D["капот"], M)
    Mo = T_(*c) @ R_("y", 2290 * kat) @ R_("x", -115 + 200 * io_(n, 0.70, 1.20))
    R.add(nos_model(), Mo)
    H = h_nos()
    m = pov(O(0.16, -0.12, 1.24), dz=-0.20, dy=-0.05)
    W, ff, bb = H.mir_(T_(*c))
    m.ruka(-1, W + np.array([0.10, -0.17, 0.02]) * (1 - h), [(H.imya, h), ("relax", 1 - h)] if h < 1 else [(H.imya, 1.0)], ff, bb, None, (0.7, -0.3, -0.5))
    if n > 0.06:
        m.v_scenu(R)
    for Q in (Y, R):
        Q.light(tuple(O(-0.35 * gde, 0.05, 1.20)), "ffb878", 1.0, 0.35 + 0.85 * f_), Q.light(tuple(O(0.45, 0.25, 1.10)), "8c90ff", 1.0, 0.7)
    R.light(tuple(E + [-0.16, 0.10, 0.16]), "ffe8d0", 0.7, 1.7), R.light(tuple(c0 + [0.10, -0.16, 0.16]), "ffd8b8", 0.4, 0.9)
    if up < 0.02:  # тень и красный отсвет под носом
        Y.light(tuple(c0 + [0, -0.03, 0.012]), "ff3020", 0.10, 0.35)

    def ten_(c_):
        w = cam(v)
        if h < 1 or up < 0.6:
            for r, al, bl in ((0.021, 0.55, 10), (0.010, 0.75, 4)):
                P = []
                for q in np.linspace(0, 2 * pi, 24, endpoint=False):
                    x, y = c0[0] + r * cos(q) + 0.004, c0[1] + r * sin(q) * 0.9
                    d = w.R @ (np.array([x, y, 0.9447 + 0.16 * (y - 0.515)]) - w.E)
                    P.append((540 + 1080 * w.F / w.W * d[0] / d[2], 960 - 1080 * w.F / w.W * d[1] / d[2]))
                c_.drawPath(kit.poly(P), pt("06040c", al * (1 - io_(up, 0, 0.4)), blur=bl))

    def ekr(c_, w_, k_, *_):
        Sa.na_ekran(c_, w_, k_, M @ Sa.TELM, 0.0735, 0.1565, 390, 830, Sa.telefon(lambda q_: _f.karta_b(q_, n)))

    Zh.vkl((), (), ())
    kino.look(vin=0.38, con=0.15, sat=1.06, bloom=0.16)
    return [_f.most_(v, t, 541, 7.0, nazad=False), Near((D["pl"], Y, v, (tuple(c0), 0.7), None, ekr), line=0.003, key=542), ten_, v_sloy(D["pl"], R, v, (tuple(c), 0.35), 543)]


NOS_Y, NOS_Z = 0.515, 0.9697
j1.build = j2.build = j3.build = init
from krupno15 import krupno
SHOTS = [(j1, 0.0, None), (j1, T14B, None), (j2, T15, None), (krupno(j2, 440, 930, 0.44, 5, 0.06, 5.42), 5.42, None), (j3, TNS, None), (j2, TZR, None)]
BYSTRO = [(0, 2.4, 4), (7.0, 7.8, 5)]
TITLES = []


def top(c, t):
    if t < 0.09:
        c.drawPaint(pt("04040c", 1 - t / 0.09))

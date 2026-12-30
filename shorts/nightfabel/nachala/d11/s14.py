"""Сцены 14–15 в новом виде: ночной мост, на ту же сумку рука вешает новую бирку «ЛЁШЕ 600 000 $» →
салонное зеркало: на первом «Лёша» улыбка сбивается, на «очень хороший клоун» получается; на торпеде лежит красный нос."""
from obsch14 import *
import f18 as _f, p17, bolnitsa11 as BO, u00, golovy10 as G10, s09
from f18 import *
from f18 import _E, _Q
from p17 import CX, mashina
from risunok import Pero

DUR, T15 = VR.DUR["s14"], 3.16
VES, OTP = 1.18, 1.55  # бирка повисла; рука отпустила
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
    k = io_(t, 0.0, T15)
    M0 = Sa.mesto(-0.034 * 1.08 + 0.006)
    MB = mashina(0.0) @ M0
    tg = (MB @ D["бирка_м"])[:3, 3]
    E = vlerp(O(0.050, -0.420, 1.150), tg + np.array([0.05, 0.60, 0.33]), k) + [0, 0, tr]
    A = vlerp(O(Sa.SX + 0.02, -1.25, 0.660), tg + np.array([0.0, 0, -0.030]), k) + [0, 0, tr]
    v = (E, A, 45.0 - 5.0 * k, 1.0 * sin(0.9 * t))
    z = io_(t, 0.28, VES)
    kc = 9 * exp(-max(t - OTP, 0) * 1.9) * sin(max(t - OTP, 0) * 7.5) if t > OTP else 0.0
    Mn = MB @ D["бирка_м"]
    Mt = T_(*(np.array([0.20, 0.30, -0.10]) * (1 - z))) @ T_(*(np.array([-0.012, 0.016, -0.006]))) @ Mn @ T_(0, 0.060, 0) @ R_("z", kc + 24 * (1 - z)) @ T_(0, -0.060, 0) @ S_(1.10)
    R1 = Kucha()
    h = io_(t, OTP, OTP + 0.62)
    if h < 1:
        Pt = (Mt @ np.array([-0.086 if (Mt[:3, 0] @ [1, 0, 0]) > 0 else 0.086, 0.030, 0.0, 1.0]))[:3]
        ff, bb = un(np.array([0.72, -0.42, -0.30])), un(np.array([0.30, 0.30, 0.90]))
        W = Pt - ff * 0.155 + bb * 0.018 + np.array([-0.26, 0.24, -0.06]) * h
        m = pov(O(0.02, -0.50, 1.12), fwd=(0, -1, 0), dz=-0.17, dy=-0.10)
        m.ruka(-1, W, [("shchepot14", 1.0)] if h == 0 else [("shchepot14", 1 - h), ("relax", h)], ff, bb, None, (-0.75, 0.35, -0.45))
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
    a = io_(t, 4.72, 4.95) * (1 - io_(t, 5.16, 5.42))  # первая попытка
    b = io_(t, 5.95, 6.35)
    pust = gorb(t, 5.20, 5.75)  # сбился: взгляд в сторону
    mig = gorb(t, 3.62, 3.78) + gorb(t, 5.36, 5.52)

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
        c.save(), c.translate(410 + 2.0 * sin(t * 2.3), 138 + 1.2 * sin(t * 19) - 3.0 * b), c.rotate(-1.5 + 5.0 * a + 3.0 * b)
        st = K10.mimika(P)
        st["yaw"] = 0.16
        c.scale(4.1, 4.1)
        G10.GOL["ty"](Pero(c, 1.0), st, dict(warm="ffb060", rim="4c7cff", k=0.7))
        for s in (-1, 1):  # щёки поднимаются под глазами: улыбку видно и без рта
            for q in (a * 0.7, b):
                if q > 0.02:
                    c.drawPath(put_f([(s * 14, 19 - 3 * q), (s * 28, 23 - 5 * q), (s * 43, 17 - 4 * q)]), pt("8c4c3c", 0.55 * q, 2.0))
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
    q = io_(n, 0.0, DUR - T15)
    v = (np.array([CX - 0.045 + 0.016 * q, -0.060 + 0.075 * q, 1.196 + tr]), np.array([CX - 0.004, 0.335, 1.128 + tr]), 45.0 - 1.5 * q, 0.0)
    Y = Heap()
    Y.add(D["перёд"], M).add(D["капот"], M), Y.add(D["руль"], M @ Sa.RULM), M14.shitok(Y, M, 62.0, 2.1)
    if "засл" not in _E:
        g = Geo()
        g.box((0, 0.372, 1.395), (1.42, 0.012, 0.170), Sa.PLAS), rbox(g, (0, 0.03, 1.272), (1.36, 0.56, 0.030), 0.012, POTN, n=2), [rbox(g, (sx * 0.345, 0.175, 1.254), (0.42, 0.170, 0.018), 0.008, POTK, n=2) for sx in (-1, 1)]
        _E["засл"] = g.done()
    Y.add(_E["засл"], M)
    kat = 0.010 * sin(1.15 * t)
    Y.add(BO._Q["нос"], M @ T_(0.062 + kat, NOS_Y, NOS_Z) @ R_("y", -900 * kat) @ S_(1.25))
    Y.light((CX - 0.3 * gde, -0.25, 1.02), "ffc070", 1.0, 0.10 + 0.50 * f_), Y.light((CX + 0.45, 0.20, 1.10), "7c98ff", 1.1, 0.5), Y.light((CX - 0.35 * gde, -0.05, 0.98), "ffb878", 1.0, 0.25 + 0.80 * f_), Y.light((CX + 0.50, 0.05, 0.98), "9c90ff", 1.1, 0.90)
    Y.light((CX + 0.10, 0.20, 1.16), "ffd0b0", 0.45, 0.75)

    def ekr(c, w_, k_, *_):
        Sa.na_ekran(c, w_, k_, M @ Sa.TELM, 0.0735, 0.1565, 390, 830, Sa.telefon(lambda q_: _f.karta_b(q_, n)))
        Sa.na_ekran(c, w_, k_, M @ M14.ZM, 0.242, 0.0582, 1040, 250, glaza15(t, k_), y=-0.0088)

    Zh.vkl((), (), ())
    kino.look(vin=0.36, con=0.15, sat=1.06, bloom=0.14)
    return [_f.most_(v, t, 531, 5.0, nazad=False), Near((D["pl"], Y, v, ((CX, 0.3, 1.15), 0.8), None, ekr), line=0.003, key=532)]


NOS_Y, NOS_Z = 0.385, 0.984
j1.build = j2.build = init
SHOTS = [(j1, 0.0, None), (j2, T15, None)]
TITLES = []


def top(c, t):
    if t < 0.09:
        c.drawPaint(pt("04040c", 1 - t / 0.09))

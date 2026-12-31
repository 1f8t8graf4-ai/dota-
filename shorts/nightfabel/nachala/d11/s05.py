"""Сцены 6–7 в новом виде (30.12), 8,80 с. Рука на колене больше не висит в кадре четыре секунды:
легла (секунда) → спокойное лицо Вадима: «Вадим бы так не сделал» → рука на полсекунды, ты моргаешь, рукав и перстень чужие → взгляд вверх: чужой мужик там же, где только что был Вадим."""
from vid14 import *
import vid14, s04, u05 as _u, rty14 as RT_, muzh14
from u05 import *
from u01 import _U, _D, _F
from vid14 import _S

LIC, A3, A4, ZAKR, OTKR, DUR = 7.28, 4.95, 6.46, 6.70, 6.92, 8.80  # взгляд доехал до лица на ударе бочки (7,52), и удар в сцене 8 тоже попадает в бочку
f08.ZAKR, f08.OTKR = ZAKR, OTKR
TK0, TK1, TK2 = 3.80, 4.50, 4.68  # рука пошла; ладонь легла; пальцы легли
NAKL = np.array([0.030, -0.088, -0.050])
VZD = 4.70  # колено дёрнулось от чужой руки
SLOVA5, POD = _u.SLOVA5, vid14.POD


# ------------------------------------------------------------ «Попробуй что-нибудь новое»
def v1(t):
    """Лицо почти во весь кадр, смотрит в глаза; договорил, и одним углом рта улыбнулся."""
    init4()
    tq = tq_(t)
    k = io_(t, -0.2, A1 + 0.2)
    v = (np.array([0.078, -1.180 + 0.060 * k, 5.390]), np.array([0.070, 0.300, 5.222 + 0.004 * k]), 17.4 - 0.9 * k, -0.4 + 0.6 * k)
    s04.GLAZ[0] = v[0]

    def telo():
        s_, r_ = u04.SLOVA[:], u04.RECH
        u04.SLOVA[:], u04.RECH = list(SLOVA5), -1.0
        s04.SILA.update({"Попробуй": 0.6, "что-нибудь": 0.4, "новое": 1.0})
        try:
            return s04.ulybka(s04.vadim4(tq, nod=0.8 * io_(tq, 1.5, 1.9)), io_(tq, 1.42, 1.90))
        finally:
            u04.SLOVA[:], u04.RECH = s_, r_

    return u04.mesto(tq, v, odin(("у5в", tq), telo))[0]


def stol14(X):
    return X.add(_S["стол14"]).add(_S["зал14"])


# ------------------------------------------------------------ «Всего один шаг. Крошечный»
def v2(t):
    init14()
    tq = tq_(t)
    k = io_(t, A1 - 0.1, A2 + 0.1)
    p = io_(tq, SH0, SH1) ** 1.3
    y0, y1 = 0.050, S2[1] + 0.0905
    Ce = np.array([mix(SG[0] + 0.030, S2[0] - 0.012, p), mix(y0, y1, p)])
    zv = max(0.0, tq - SH1)
    kol = 0.16 * exp(-4.5 * zv) * sin(24 * zv) if zv > 0 else -0.14 * sin(pi * cl((tq - SH0) / (SH1 - SH0)))
    M1 = T_(Ce[0], Ce[1], ZT + 0.0006)
    M2 = T_(S2[0], S2[1] - 0.004 * (1 - exp(-9 * zv)), ZT + POD + 0.0004)
    m = odin(("п14ш", tq), lambda: Obem("vadim", np.array([0.080, 0.400, 5.330]), dict(open=0.4), lean=24, L=(-0.45, -0.62, 0.64)))
    if not m.arms:
        fk, b, W = hvat()
        D_ = M1 @ T_(-SG[0], -SG[1], -ZT)
        m.ruka(-1, (D_ @ np.r_[W, 1])[:3], [("стакан2", 1.0)], D_[:3, :3] @ fk, D_[:3, :3] @ b, None, (-0.42, 0.60, -0.55))
    v = (np.array([0.440 - 0.030 * k, -0.640 + 0.020 * k, ZT + 0.215 - 0.010 * k]), np.array([0.028, -0.205, ZT + 0.020]), 25.5 - 1.5 * k, 1.5 - 1.5 * k)
    pl = Ob.holst(_D["пл"])
    pl.L = np.array((-0.45, -0.62, 0.64))
    pl.tn = np.array([0.94, 0.86, 0.90, 1.0, 0.5])
    Ob.holst_kadr(("п14ш", round(t, 5)), m)
    Zh.vkl((), (), (Ob.MAT["vadim"]["kist"],))
    c_ = ((0.05, 0.0, 5.0), 0.90)
    X = stol14(Kucha())
    m.v_scenu(X), lampy14(X, t), X.add(_S["подставка14"], T_(S2[0], S2[1], ZT))
    J = ZH.init()
    W_ = svecha(Kucha(), t, -0.215, -0.100)
    lampy14(W_, t)
    X.light((-0.215, -0.11, ZT + 0.085), "ff9a4c", 0.46, 0.65)
    kino.look(vin=0.34, con=0.18, sat=1.06, bloom=0.12)
    H_ = Heap()
    K13.zal(H_, t, v[0])
    L = [vid13._Far((K13._R["pl"], H_, v, ((0, 14, 2), 16.0)), soft=7.0, dim=0.62, over=luchi14(v, t)), Near((pl, X, v, c_), line=0.006, key=401), Near((J["пл"], W_, v, c_), line=0.004, key=402)]
    s1 = Stakan14(v, M1, tq, (pl, pered(m, M1[:3, 3], cam(v).E), v, c_), np.array([0.0, kol]), line=0, key=403)
    s2 = Stakan14(v, M2, tq, pusto(pl, v, c_), np.array([0.0, 0.9 * kol if zv > 0 else 0.0]), line=0, key=404)
    s2.led, s2.pod = 1, POD
    return L + [s1, s2]


# ------------------------------------------------------------ колено
def zhivoy(t):
    """31.12: «почему он каменный». Полторы секунды лица расписаны: смотрит на свою руку → поднимает глаза на тебя → бровь вверх →
    моргнул → голова набок, ухмылка. Возвращает доли: вниз, бровь, веки, наклон."""
    n = t - A3
    vn = 1 - io_(n, 0.10, 0.34)
    br = io_(n, 0.42, 0.62) * (1 - 0.55 * io_(n, 1.10, 1.35))
    mg = gorb(n, 0.10, 0.24) + gorb(n, 0.80, 0.92)
    nb = io_(n, 0.62, 1.15)
    return vn, br, min(1.0, mg), nb


def telo14(t, kto, zh=None):
    t1 = min(t, ZAKR)
    vz = io_(t, LIC + 0.45, LIC + 0.95) if kto == "muzh" else 0.0
    P = dict(look=0.0, lookY=0.05, open=0.48 + 0.10 * vz, mouth="spok", talk=0.0, bi=-0.10 * vz, bo=0.05, by=-0.05 - 0.45 * vz, tag=0)
    # тянется к колену всем телом: без наклона рука не доставала и движок растягивал её на 15 %
    nk = np.array([0.035, 0.370, 5.330 + 0.003 * sin(2.1 * t)]) + NAKL * io_(t, TK0 - 0.16, TK1)
    m = Obem(kto, nk, P, lean=21, roll=1.2, yaw=0 if kto == "vadim" else 3, nod=-12, tilt=-2 + 4 * vz, L=(-0.45, -0.62, 0.64))
    if zh:
        vn, br, mg, nb = zh
        P.update(open=0.48 * (1 - 0.95 * mg) - 0.10 * vn * (1 - mg) + 0.05 * br, bo=0.05 + 0.34 * br, bi=0.10 * br, by=-0.05 + 0.10 * br - 0.06 * nb)
        nk = nk + np.array([0.004 * nb, -0.018 * nb, 0.0035 * sin(3.1 * t)])
        m = Obem(kto, nk, P, lean=21 + 2.0 * nb, roll=1.2 + 1.2 * nb, yaw=5.0 * vn - 2.5 * nb, nod=-12 + 9.0 * vn + 1.5 * nb, tilt=-2 + 7.0 * nb + 0.6 * sin(2.6 * t), L=(-0.45, -0.62, 0.64))
    m.ruka(-1, (-0.175, 0.045, ZT + 0.040), [("lezh", 1.0)], un(np.array([0.35, -0.93, -0.05])), un(np.array([0.0, -0.05, 1.0])), ZT, (-0.95, 0.45, -0.50))
    k, q = io_(t, TK0, TK1), io_(t, TK1 - 0.05, TK2)
    W = vlerp((0.345, 0.230, 5.020), KO.W_L, k) + np.array([0, 0, 0.060 * sin(pi * k)]) + sdvig(t)
    fing, back = un(vlerp((-0.16, -0.95, -0.34), KO.FING, k)), un(vlerp((0.10, -0.32, 0.94), KO.BACK, k))
    szh = 0.0 if t < VZD else exp(-(t - VZD) * 5.0) * cl((t - VZD) / 0.08)  # на рывке пальцы чуть сжались
    poza = [("relax", 1 - k), ("nad", k * (1 - q)), ("kolen", k * q)]
    poza = [a for a in poza if a[1] > 1e-3]
    m.ruka(1, W, poza, fing, back, None, (0.95, 0.10, -0.35))
    if kto == "vadim":  # светлая кромка карманов сверху видна обрывками: здесь она не нужна
        D = m.detali()
        m._d = [d for i, d in enumerate(D) if i != len(D) - 3 * len(m.arms) - 1]
    return m


def persten14(X, m):
    """Крупный перстень с синим камнем на безымянном: по нему сразу видно, что рука чужая."""
    if "перстень14" not in _S:
        g = Geo()
        r = 0.0088
        g.tube([(r * cos(u), 0, r * sin(u)) for u in np.linspace(0, 2 * pi, 48)], 0.0022, Ob.ZOLOT, 14)
        rbox(g, (0, 0, r + 0.0016), (0.0142, 0.0122, 0.0040), 0.0018, Ob.ZOLOT, n=4)
        rbox(g, (0, 0, r + 0.0044), (0.0108, 0.0090, 0.0030), 0.0014, m2("5a6cff", "2430a0", "0c1040", "060820", "ffffff", "4a5cf0", hard=0, hiw=1.2, line=0.2), n=4)
        _S["перстень14"] = g.done()
    a = m.arms[1]
    p, q = a["J"][9, :3], a["J"][10, :3]
    y = un(q - p)
    z = un(a["R"][:, 2] - y * (a["R"][:, 2] @ y))
    M = np.eye(4)
    M[:3, 0], M[:3, 1], M[:3, 2], M[:3, 3] = np.cross(y, z), y, z, mix(p, q, 0.58)
    X.add(_S["перстень14"], M)



def sdvig(t):
    """Колено дёрнулось от руки и вернулось; рука осталась на нём."""
    if t < VZD:
        return np.zeros(3)
    a, b = cl((t - VZD) / 0.09), io_(t, VZD + 0.16, VZD + 0.95)
    return np.array([0.014, 0.0, -0.013]) * (a * a * (3 - 2 * a)) * (1 - b)


def scena_kol(t, v, m, kto, c_, bliz):
    """Диван, стол углом, ноги, тело m и клуб за ним: общий набор для всех трёх видов."""
    tq = tq_(t)
    pl = Ob.holst(_D["пл"])
    pl.L = np.array((-0.45, -0.62, 0.64))
    pl.tn = np.array([0.94, 0.86, 0.90, 1.0, 0.5])
    Ob.holst_kadr(("с5к", tq), m)
    Zh.vkl((), (), (Ob.MAT[kto]["kist"],))
    X = Kucha()
    X.add(_S["стол14"], T_(*DX)).add(_S["зал14"]).add(nogi14(kto), T_(0.03, 0.430, FL))
    KO.noga(X, t, io_(t, TK1 - 0.10, TK2), sdvig(tq))
    m.v_scenu(X)
    if kto == "muzh":
        persten14(X, m)
    G1, G2 = np.array([-0.110, -0.235]), np.array([-0.095, -0.140])
    X.add(_S["подставка14"], T_(*G1, ZT))
    X.light((-0.30, -0.02, ZT + 0.12), "ff9a4c", 0.62, 0.50)
    X.light((-0.12, -0.36, 4.93), "ffa868", 0.60, 0.85)
    X.light((0.62, -0.22, 5.02), bit(t)[1], 0.60, 1.10)
    lampy14(X, t, kto, (0.20, -0.15, 4.95) if bliz else (0.05, 0.15, 5.05), 0.8 if bliz else 1.0)
    kino.look(vin=0.34, con=0.18, sat=1.06, bloom=0.12)
    H_ = Heap()
    K13.zal(H_, t, v[0])
    L = [vid13._Far((K13._R["pl"], H_, v, ((0, 14, 2), 16.0)), soft=6.0, dim=0.62, over=luchi14(v, t)), Near((pl, X, v, c_), line=0.006, key=411)]
    s1 = Stakan14(v, T_(*G1, ZT + POD + 0.0004), t, (pl, X_ruk(m), v, c_), np.zeros(2), line=0, key=412)
    s2 = Stakan14(v, T_(*G2, ZT + 0.0006), t, (pl, X_ruk(m), v, c_), np.zeros(2), line=0, key=413)
    s1.led, s1.pod = 1, POD
    return L + [s2, s1]


VLIC = (np.array([0.105, -0.735, 5.440]), np.array([0.026, 0.440, 5.278]))


def lico(t, kto, q):
    """Тело с лицом: Вадим и чужой сидят в одной позе и в одном кадре, меняется только человек."""
    zh = zhivoy(t) if kto == "vadim" and t < A4 else None
    m = telo14(t, kto, zh)
    if kto == "vadim":
        s04.ulybka(m, 0.55 + 0.45 * io_(t, A3 + 0.35, A3 + 1.1))
    if zh:  # сперва глаза на собственной руке, потом на тебе
        return RT_.vzglyad(m, vlerp(VLIC[0], np.array([0.30, -0.35, 4.90]), zh[0]))
    return RT_.vzglyad(m, VLIC[0])


def k_a(t):
    """Опускаешь глаза: рука легла, колено дёрнулось. Чуть больше секунды."""
    init14(), f01.init()
    tq = tq_(t)
    k = io_(t, A2 - 0.1, A2 + 0.85)
    d = 0.0016 * np.array([sin(t * 7.1), 0, sin(t * 9.3)])
    v = (vlerp((0.085, -0.660, 5.430), (0.100, -0.665, 5.360), k) + d, vlerp((0.140, -0.080, 4.860), (0.200, -0.200, 4.830), k), mix(37.0, 29.0, k) - 0.8 * (t - A2), -4.0 + 1.0 * k)
    return scena_kol(t, v, odin(("с5к", tq), lambda: telo14(tq, "vadim")), "vadim", ((0.05, 0.1, 5.0), 1.20), True)


def k_b(t):
    """«Так. Вадим бы так не сделал»: он смотрит тебе в глаза и чуть улыбается, как будто ничего не происходит."""
    init14(), f01.init()
    tq = tq_(t)
    k = cl((t - A3) / (A4 - A3))
    v = (VLIC[0] + np.array([0, 0.045 * k, 0]), VLIC[1], 21.0 - 1.2 * k, -0.8 * k)
    return scena_kol(t, v, odin(("с5л", tq), lambda: lico(tq, "vadim", k)), "vadim", ((0.05, 0.1, 5.0), 1.20), False)


def k_b2(t):
    """То же лицо ближе и чуть снизу: бровь, моргнул, ухмылка."""
    init14(), f01.init()
    tq = tq_(t)
    k = cl((t - A3 - 0.55) / (A4 - A3 - 0.55))
    v = (VLIC[0] + np.array([-0.070, 0.050 + 0.05 * k, -0.075]), VLIC[1] + np.array([0.030, 0, 0.050]), 15.2 - 0.8 * k, 3.4 - 1.6 * k)
    return scena_kol(t, v, odin(("с5л", tq), lambda: lico(tq, "vadim", k)), "vadim", ((0.05, 0.1, 5.0), 1.20), False)


def k_c(t):
    """Снова вниз: рука, веки сомкнулись, открылись: рукав бордовый, на пальце перстень. И сразу вверх, на лицо."""
    init14(), f01.init()
    tq = tq_(t)
    kto = "vadim" if t < 0.5 * (ZAKR + OTKR) else "muzh"
    k, d = cl((t - A4) / (LIC - A4)), io_(t, LIC, LIC + 0.22)
    a = (vlerp((-0.085, -0.640, 5.085), (-0.050, -0.605, 5.055), k), np.array([0.196, -0.155, 4.862]), 25.5 - 2.4 * k, -2.0 + 1.4 * k)
    b = (VLIC[0], VLIC[1], 21.6 - 1.4 * cl((t - LIC) / (DUR - LIC)), 0.0)
    v = (vlerp(a[0], b[0], d), vlerp(a[1], b[1], d), mix(a[2], b[2], d), mix(a[3], b[3], d))
    m = odin(("с5к", tq), lambda: lico(tq, kto, 0.0))
    return scena_kol(t, v, m, kto, ((0.05, 0.1, 5.0), 1.20) if t > LIC else ((0.16, -0.10, 4.95), 0.62), t < LIC)


import vremya14, stol_kadry14 as SK
from stol_kadry14 import karta, po

for f_ in (v1, v2, k_a, k_b, k_b2, k_c):
    f_.build = init14
DUR_, DUR = DUR, vremya14.DUR["s05"]
B0 = 1.02  # этикетка сменяется его лицом
V1 = karta([(B0, 0.04), (1.13, 0.14), (1.54, 0.66), (1.94, 1.16), (2.44, 1.64), (2.52, 1.74)], 0.06)
V2 = karta([(2.52, 2.10), (2.58, 2.16), (2.82, 2.46), (3.14, 2.72), (3.62, 3.06), (3.70, 3.16), (4.50, 3.70)], 0.06)
KA = karta([(4.50, 3.72), (5.34, 4.50), (5.55, 4.70), (6.10, 4.95)], 0.06)
KB = karta([(6.10, 4.95), (8.32, 6.46)], 0.06)
KC = karta([(8.32, 6.46), (8.80, 6.70), (9.06, 6.92), (9.50, 7.28), (11.0333, 8.80)], 0.06)
drug = lambda t: SK.drug(t, 0.0, B0)
drug.build = init14
TITLES, top = [], lambda c, t: _u.top(c, KC(t) if t > 8.32 else 0.5)
_u.SHOTS = [(drug, 0.0, None), (po(v1, V1), B0, None), (po(v2, V2), 2.52, None), (po(k_a, KA), 4.50, None), (po(k_b, KB), 6.10, None), (po(k_b2, KB), 7.17, None), (po(k_c, KC), 8.32, None)]
SHOTS = vid14.scena(_u, 0.16)
BYSTRO = [(3.1, 3.8, 5), (4.5, 5.6, 5), (8.7, 9.1, 4), (9.48, 9.78, 10)]

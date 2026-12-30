"""Проба 1 (30.12): стаканы, рука на колене, моргание — сцена u05 с 2,4 по 8,4 с в новом виде.
G14=1 bash pusk.sh кадры proba1 out.png 1.0 3 3.3 6.2 8.0"""
import os

os.environ["G14"] = "1"
import n05
from n05 import *
import n05 as _n, u05 as U5, u04, u02, u01, vid13, kino, klub13 as K13, zhizn12 as ZH, f08, kozha11 as Zh
from u01 import _U, _D, _F
from vid13 import _S
import grafika14 as GR, ruki14, koleno14 as KO, steklo14 as ST14
from steklo14 import Stakan14, _miks

m2 = Ob.mat2
BT = K13.BT
LIC = 8.65  # только для пробы: на перстне держим дольше, чужое лицо в новом виде ещё не сделано (в ролике было 8.10)
# ------------------------------------------------------------ краски: темнее, одежда ровными тонами
Ob.MAT["vadim"]["kozha"] = GR.ROVNO["vadim"]
Ob.MAT["ty"]["tkan"] = m2("343c5c", "20273f", "0c1020", "05070f", "8494c4", "1c2440", hard=0, hiw=0.0, line=0.40, tex=1)
Ob.MAT["muzh"]["tkan"] = m2("84283a", "5c1626", "260812", "100308", "f08c90", "44101e", hard=0, hiw=0.0, line=0.40, tex=1)
Ob.MAT["muzh"]["rub"] = m2("d9d4cc", "aaa8b4", "605c74", "2a2438", "f0ece4", "7c7890", hard=0, hiw=0.0, line=0.40, tex=1)
KO.KOLT[0] = m2("747e9c", "525b78", "2e344c", "181c2e", "9ca8cc", "444c66", hard=0, hiw=0.0, line=0.35)
KO.KOLT[1] = np.array([112.0, 116.0, 142.0])
GR.TKANI[KO.KOLT[0]] = 1
BRUKI = dict(vadim=m2("22324e", "1a2740", "0c1424", "060a14", "50688c", "142036", hard=0, hiw=0.0, line=0.35), muzh=m2("54182a", "40101e", "1c080e", "0c0406", "a05060", "300c18", hard=0, hiw=0.0, line=0.35))
for n_ in BRUKI.values():
    GR.TKANI[n_] = 1
KO.install()
DOP = [KO.KOLT[0], *BRUKI.values()]
for w_, n_ in (("ty", "tkan"), ("muzh", "tkan"), ("muzh", "rub")):
    GR.TKANI[Ob.MAT[w_][n_]] = 1
    DOP.append(Ob.MAT[w_][n_])
_vkl = Zh.vkl
Zh.vkl = lambda mats, pyatna, kisti=(): _vkl(mats, pyatna, tuple(kisti) + tuple(DOP))
BARH = m2("5c1230", "360a1e", "14040e", "070208", "ff7c98", "2c0818", hard=0, hiw=0.22, line=0.20)  # диван почти уходит в темноту
LAK = m2("3a2030", "20101c", "0c060e", "040206", "e0b0d0", "281424", hard=0, hiw=0.55, line=0.20, ref=0.10)


# ------------------------------------------------------------ свет клуба
CVET = ("9a4cff", "3c7cff", "ff2f7c")


def bit(t):
    """Доля от начала бита 0…1 и цвет зала: на каждый второй бит новый, переход за 0,1 с."""
    n = t / BT
    j, p = int(math.floor(n)), n % 1.0
    a, b = CVET[(j // 2 - 1) % 3], CVET[(j // 2) % 3]
    return p, _miks(a, b, cl(p * BT / 0.10) if j % 2 == 0 else 1.0)


def blik(t, T0=2.35, T=2.6):
    """Один холодный блик медленно идёт слева направо: по рукаву, стеклу, костяшкам."""
    return -1.3 + 2.6 * (((t - T0) / T) % 1.0)


ST14.LUCHI[0] = lambda t: ("ffcd94", bit(t)[1], blik(t))


def lampy14(X, t, kto="vadim", c0=(0.0, -0.1, ZT + 0.05), sil=1.0):
    p, cv = bit(t)
    X.light((0.95, 1.10, 5.70), cv, 2.60, (1.5 + 0.7 * math.exp(-5 * p)) * sil)  # край от зала
    b = blik(t)
    X.light((c0[0] + 0.55 * b, c0[1] - 0.10, c0[2] + 0.42), "a8ccff", 0.50, 0.55 * max(0.0, 1 - abs(b)) * sil)  # бегущий холодный блик
    X.light((0.9 * sin(0.75 * t + 0.6), 0.62, 5.62), cv, 0.75, 0.9 + 0.6 * math.exp(-4 * p))  # цвет зала ходит по дивану
    return X


def luchi14(v, t):
    """Лучи над танцполом ходят и вспыхивают на бит; в дымке огни."""
    w = cam(v)

    def pr(q):
        d = (np.asarray(q, "f8") - w.E) @ w.R.T
        return None if d[2] < 0.3 else (d[0] / d[2] * w.F + w.W / 2, w.H / 2 - d[1] / d[2] * w.F, d[2])

    def f(c, *_):
        p, cv = bit(t)
        for i in range(6):
            A = pr((-7.0 + 2.8 * i, 15.0, 11.2))
            B = pr((-7.0 + 2.8 * i + 5.5 * sin(1.15 * t + 1.9 * i), 8.0 + 2.0 * cos(0.9 * t + i), 4.9))
            if A is None or B is None:
                continue
            d = np.array([B[0] - A[0], B[1] - A[1]])
            n = np.array([-d[1], d[0]]) / max(1.0, float(np.hypot(*d)))
            col = cv if i % 2 else _miks(cv, "ff5a78", 0.6)
            k = (0.34 + 0.34 * math.exp(-4 * p)) * (1.0 if (i + int(t / BT)) % 3 else 0.35)
            for q, o in ((1.0, 0.5), (0.45, 0.5)):
                r0, r1 = 0.08 * q / A[2] * w.F, 0.75 * q / B[2] * w.F
                P = [(A[0] - n[0] * r0, A[1] - n[1] * r0), (A[0] + n[0] * r0, A[1] + n[1] * r0), (B[0] + n[0] * r1, B[1] + n[1] * r1), (B[0] - n[0] * r1, B[1] - n[1] * r1)]
                sh = skia.GradientShader.MakeLinear([skia.Point(A[0], A[1]), skia.Point(B[0], B[1])], [C(col, cl(k * o)), C(col, cl(0.5 * k * o)), C(col, 0.0)], [0, 0.6, 1])
                c.drawPath(poly(P), skia.Paint(AntiAlias=True, Shader=sh, BlendMode=skia.BlendMode.kPlus, MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 14.0 * q)))

    return f


def zerno_ognej(t, y0=0, y1=620, n=26, sid=3, sila=1.0):
    """Огни зала не в фокусе: круги разной величины, на бит ярче."""
    q = np.random.default_rng(sid)
    A = [(q.uniform(0, 1080), q.uniform(y0, y1), q.uniform(16, 52), q.integers(0, 4), q.uniform(0, 1)) for _ in range(n)]

    def f(c, *_):
        p, cv = bit(t)
        for x, y, r, i, h in A:
            col = (cv, _miks(cv, "ff5a78", 0.7), "ffb070", "7cc4ff")[int(i)]
            a = (0.10 + 0.20 * h) * (0.75 + 0.45 * math.exp(-4 * ((p + h * 0.3) % 1.0))) * sila
            x_, y_ = x + 10 * sin(0.7 * t + 6 * h), y + 6 * cos(0.6 * t + 5 * h)
            c.drawPath(ell(x_, y_, r), pt(col, a, blur=2.0, mode="Plus")), c.drawPath(ell(x_, y_, r), pt(_miks(col, "ffffff", 0.4), a * 0.7, w=2.0, blur=1.0, mode="Plus"))

    return f


def init14():
    vid13.init4()
    if "п14" in _S:
        return
    _S["п14"] = 1
    g = Geo()
    g.box((0, -0.5, FL - 0.05), (9, 5.0, 0.10), K13.POLV)
    rbox(g, (0.0, 0.76, FL + 0.21), (3.4, 0.70, 0.42), 0.06, BARH, n=5)
    for i in range(-9, 10):
        rbox(g, (0.185 * i + 0.05, 1.10, FL + 0.62), (0.183, 0.18, 0.66), 0.070, BARH, n=6)
    g.tube([(-4.5, 1.62, 5.20), (4.5, 1.62, 5.20)], 0.016, K13.LAT, 12)
    _S["зал14"] = g.done()
    g = Geo()
    g.lathe([(0, ZT - 0.040), (RT - 0.006, ZT - 0.040), (RT, ZT - 0.034), (RT, ZT - 0.006), (RT - 0.006, ZT), (0, ZT)], LAK, T_(ST[0], ST[1], 0), 160, 60)
    g.lathe([(RT + 0.0005, ZT - 0.031), (RT + 0.004, ZT - 0.027), (RT + 0.004, ZT - 0.012), (RT + 0.0005, ZT - 0.008)], K2.LAT, T_(ST[0], ST[1], 0), 160, 60)
    g.lathe([(0.34, FL), (0.34, FL + 0.02), (0.06, FL + 0.05), (0.045, ZT - 0.04)], K2.LAT, T_(ST[0], ST[1], 0), 48, 60)
    _S["стол14"] = g.done()
    g = Geo()  # подставка: толстый тёмный картон со скруглением, стоит на месте
    g.lathe([(0, 0), (0.0500, 0), (0.0512, 0.0010), (0.0512, 0.0030), (0.0500, 0.0040), (0, 0.0040)], m2("4a1c2c", "2c0e1a", "10050a", "060204", "ffa0b0", "24101a", hard=0, hiw=0.15, line=0.40), None, 72, 60)
    g.lathe([(0.0465, 0.00405), (0.0474, 0.0043), (0.0483, 0.00405)], K13.LAT, None, 72, 60)
    _S["подставка14"] = g.done()
    J = ZH.init()
    g = Geo()  # свеча: тёмно-красное стекло, светится изнутри плавно
    zz = np.linspace(0.0, 0.058, 46)
    rr = np.interp(zz, [0, 0.004, 0.018, 0.058], [0.027, 0.031, 0.034, 0.0365])
    for z0, z1, r0, r1 in zip(zz, zz[1:], rr, rr[1:]):
        q = exp(-(((z0 - 0.036) / 0.016) ** 2))
        g.lathe([(r0, z0), (r1, z1)], lum("%02x%02x%02x" % (int(58 + 190 * q), int(8 + 88 * q), int(16 + 22 * q)), 0.25 + 0.45 * q), None, 56, 80)
    g.lathe([(0.0365, 0.058), (0.0362, 0.0605), (0.0340, 0.0600), (0.0335, 0.040), (0, 0.040)], m2("a83c40", "701c28", "300a14", "120408", "ffd0b0", "8c2c34", hard=0, hiw=0.6, line=0.25), None, 56, 60)
    _S["свеча14"] = g.done()


POD = 0.0040


def stol14(X, sv=(-0.205, 0.060), t=0.0):
    X.add(_S["стол14"]).add(_S["зал14"])
    return X


def svecha(X, t, x, y):
    pl_ = 1 + 0.12 * sin(9.3 * t) + 0.07 * sin(17 * t)
    X.add(_S["свеча14"], T_(x, y, ZT)).add(ZH.init()["огонь"], T_(x, y, ZT + 0.044) @ R_("x", 4 * sin(5.1 * t)) @ R_("y", 6 * sin(3.7 * t + 1)) @ np.diag([0.9, 0.9, pl_, 1]))
    X.light((x, y - 0.01, ZT + 0.085), "ff9a4c", 0.46, 0.70 * (0.9 + 0.1 * pl_))
    return X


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
    Ob.holst_kadr(("п14ш", math.floor(t * 30 + 1e-6)), m)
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
TK0, TK1, TK2 = 3.92, 4.84, 5.10  # рука пошла; ладонь легла; пальцы легли
NAKL = np.array([0.030, -0.088, -0.050])
VZD = 6.02  # «Так»: колено дёрнулось


def telo14(t, kto):
    t1 = min(t, ZAKR)
    vz = io_(t, LIC + 0.45, LIC + 0.95) if kto == "muzh" else 0.0
    P = dict(look=0.0, lookY=0.05, open=0.48 + 0.10 * vz, mouth="spok", talk=0.0, bi=-0.10 * vz, bo=0.05, by=-0.05 - 0.45 * vz, tag=0)
    # тянется к колену всем телом: без наклона рука не доставала и движок растягивал её на 15 %
    nk = np.array([0.035, 0.370, 5.330 + 0.003 * sin(2.1 * t)]) + NAKL * io_(t, TK0 - 0.10, TK1)
    m = Obem(kto, nk, P, lean=21, roll=1.2, yaw=0 if kto == "vadim" else 3, nod=-12, tilt=-2 + 4 * vz, L=(-0.45, -0.62, 0.64))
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


def nogi14(kto):
    k = "ноги14 " + kto
    if k not in _S:
        g = Geo()
        N11.sidit(g, BRUKI[kto], z=0.500, kn=(0.128, -0.420, 0.505), st=(0.135, -0.440), y0=0.02, sm=0.05)
        _S[k] = g.done()
    return _S[k]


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


def kolenki(t):
    init14(), f01.init()
    tq = tq_(t)
    kto = "vadim" if t < 0.5 * (ZAKR + OTKR) else "muzh"
    if t < A3:
        k = io_(t, A2 - 0.1, A2 + 0.9)
        v = (vlerp((0.085, -0.660, 5.430), (0.100, -0.665, 5.360), k), vlerp((0.140, -0.080, 4.860), (0.200, -0.200, 4.830), k), mix(37.0, 30.0, k), -4.0 + 1.0 * k)
    else:
        k, d = io_(t, A3 - 0.1, LIC), io_(t, LIC, LIC + 0.24)
        a = (vlerp((-0.085, -0.640, 5.075), (-0.060, -0.615, 5.060), k), np.array([0.196, -0.155, 4.862]), 25.5 - 1.5 * k, -2.0 + 1.0 * k)
        b = (np.array([0.105, -0.735, 5.440]), np.array([0.026, 0.440, 5.300]), 22.0 - 0.6 * io_(t, LIC + 0.2, DUR), 0.0)
        v = (vlerp(a[0], b[0], d), vlerp(a[1], b[1], d), mix(a[2], b[2], d), mix(a[3], b[3], d))
    m = odin(("п14к", tq), lambda: telo14(tq, kto))
    pl = Ob.holst(_D["пл"])
    pl.L = np.array((-0.45, -0.62, 0.64))
    pl.tn = np.array([0.94, 0.86, 0.90, 1.0, 0.5])
    Ob.holst_kadr(("п14к", tq), m)
    Zh.vkl((), (), (Ob.MAT[kto]["kist"],))
    X = Kucha()
    X.add(_S["стол14"], T_(*DX)).add(_S["зал14"]).add(nogi14(kto), T_(0.03, 0.430, FL))
    KO.noga(X, t, io_(t, TK1 - 0.10, TK2), sdvig(tq))
    m.v_scenu(X)
    if kto == "muzh":
        persten14(X, m)
    G1, G2 = np.array([-0.110, -0.235]), np.array([-0.095, -0.140])  # два стакана остались на столе рядом
    X.add(_S["подставка14"], T_(*G1, ZT))
    X.light((-0.30, -0.02, ZT + 0.12), "ff9a4c", 0.62, 0.50)
    X.light((-0.12, -0.36, 4.93), "ffa868", 0.60, 0.85)  # тёплый свет свечи по внутреннему боку ноги
    X.light((0.62, -0.22, 5.02), bit(t)[1], 0.60, 1.10)  # цвет зала по внешнему краю: нога отделяется от темноты
    lampy14(X, t, kto, (0.20, -0.15, 4.95), 0.8)
    kino.look(vin=0.34, con=0.18, sat=1.06, bloom=0.12)
    c_ = ((0.05, 0.1, 5.0), 1.20) if t < A3 or t > LIC else ((0.16, -0.10, 4.95), 0.62)
    H_ = Heap()
    K13.zal(H_, t, v[0])
    L = [vid13._Far((K13._R["pl"], H_, v, ((0, 14, 2), 16.0)), soft=6.0, dim=0.62, over=luchi14(v, t)), u04.Near((pl, X, v, c_), line=0.006, key=411)]
    s1 = Stakan14(v, T_(*G1, ZT + POD + 0.0004), t, (pl, X_ruk(m), v, c_), np.zeros(2), line=0, key=412)
    s2 = Stakan14(v, T_(*G2, ZT + 0.0006), t, (pl, X_ruk(m), v, c_), np.zeros(2), line=0, key=413)
    s1.led, s1.pod = 1, POD
    return L + [s2, s1]


for f_ in (v2, kolenki):
    f_.build = init14
SHOTS = [(U5.v1, 0.0, None), (v2, A1, None), (kolenki, A2, None)]
DUR, TITLES, top = n05.DUR, [], n05.top

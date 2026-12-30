"""Новый вид на все сцены финала 1–8 (30.12): клуб на бит, тяжёлые стаканы, новая кисть, без лампы с абажуром, тёмный стол, новая бутылка.
Сцены не переписаны: подменены те же имена, что в vid13. Подключать после n00, n04, n05, n06; кадры — через s00, s04, s05, s06."""
import os

os.environ["G14"] = "1"
import n00, n04, n05, n06
from n05 import *
import u00, u01, u02, u03, u04, u05, u06, vid13, kino, klub13 as K13, zhizn12 as ZH, f08, kozha11 as Zh
from u01 import _U, _D, _F
from vid13 import _S
import grafika14 as GR, ruki14, koleno14 as KO, steklo14 as ST14
from steklo14 import Stakan14, _miks
import volosy14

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


DOLYA = [0.0]  # когда в сцене первый удар бочки: свет вспыхивает вместе со звуком


def bit(t):
    """Доля от начала бита 0…1 и цвет зала: на каждый второй бит новый, переход за 0,1 с."""
    n = (t - DOLYA[0]) / BT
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


def svecha(X, t, x, y):
    pl_ = 1 + 0.12 * sin(9.3 * t) + 0.07 * sin(17 * t)
    X.add(_S["свеча14"], T_(x, y, ZT)).add(ZH.init()["огонь"], T_(x, y, ZT + 0.044) @ R_("x", 4 * sin(5.1 * t)) @ R_("y", 6 * sin(3.7 * t + 1)) @ np.diag([0.9, 0.9, pl_, 1]))
    X.light((x, y - 0.01, ZT + 0.085), "ff9a4c", 0.46, 0.70 * (0.9 + 0.1 * pl_))
    return X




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


# ------------------------------------------------------------ бутылка: тяжёлая, квадратная, тёмное стекло, фольга на горле
def _butylka():
    tx = Tex(1024, 1024)

    def etik(c):
        w, h = 10, 9
        c.drawRect(skia.Rect.MakeWH(w, h), pt(sh=lin(0, 0, 0, h, ["f0dcae", "d8bc84"])))
        for d, k, col in ((0.28, 0.12, "2c1410"), (0.50, 0.05, "8c2430")):
            c.drawRect(skia.Rect.MakeLTRB(d, d, w - d, h - d), pt(col, w=k, cap=False))
        lab(c, "ВИСКИ", w / 2, 4.05, 1.62, BLACK(), pt("2c1410"))
        c.drawRect(skia.Rect.MakeXYWH(1.2, 4.75, w - 2.4, 0.10), pt("8c2430"))
        lab(c, "12 ЛЕТ", w / 2, 7.25, 1.56, BLACK(), pt("9c1c2c"))

    tx.add("эт", 10, 9, etik, 80)
    STEKLO = m2("4c2210", "2a1008", "100604", "060302", "ffd8a0", "50240e", hard=0, hiw=1.0, line=0.30, ref=0.16)
    VNIZ = m2("7c3c12", "4a1e0a", "1a0a05", "080403", "ffd8a0", "7c4014", hard=0, hiw=1.0, line=0.30, ref=0.16)
    FOL = m2("d8a848", "94682c", "38220e", "160c06", "fff4c8", "a87c34", hard=0, hiw=1.1, line=0.30, ref=0.20)
    PRB = m2("3a2030", "20101a", "0c060a", "040204", "e0b0c0", "281420", hard=0, hiw=0.6, line=0.30)
    BM = m2("e8d8b4", "c8b48c", "74604c", "2c2018", "fff4dc", "9c8866", hard=0, hiw=0.05, line=0.30, tex=1)
    g = Geo()
    a, b = 0.082, 0.066
    rbox(g, (0, 0, 0.011), (a, b, 0.022), 0.006, STEKLO, n=5)  # толстое дно
    rbox(g, (0, 0, 0.070), (a - 0.002, b - 0.002, 0.104), 0.010, VNIZ, n=6)
    rbox(g, (0, 0, 0.128), (a, b, 0.030), 0.012, STEKLO, n=6)
    g.lathe([(0.032, 0.138), (0.029, 0.147), (0.019, 0.156), (0.0150, 0.164), (0.0145, 0.176)], STEKLO, None, 48, 60)
    g.lathe([(0.0150, 0.172), (0.0156, 0.173), (0.0152, 0.206), (0.0172, 0.208), (0.0172, 0.216), (0.0150, 0.217)], FOL, None, 48, 70)
    g.lathe([(0.0150, 0.216), (0.0205, 0.218), (0.0210, 0.240), (0.0190, 0.244), (0, 0.244)], PRB, None, 48, 60)
    x, z0, z1, y = 0.034, 0.026, 0.108, -b / 2 - 0.0004
    P = [(-x, y, z0), (x, y, z0), (x, y, z1), (-x, y, z1)]
    g.add(P, [(0, 1, 2), (0, 2, 3)], BM, [(0, -1, 0)] * 4, tx.uv("эт", (0, 9), (10, 9), (10, 0), (0, 0)))
    J = ZH.init()
    J["бутылка"] = g.done()
    J["пл"] = ZH.copy_pl(tx)


# ------------------------------------------------------------ подмена имён в сценах
PUSTO = TN0 = None


def init_vse():
    init14()
    if "вид14" in _S:
        return
    _S["вид14"] = 1
    global PUSTO
    _butylka()
    J = ZH.init()
    J["свеча"], J["подставка"] = _S["свеча14"], _S["подставка14"]
    g = Geo()
    g.box((0, 0, -90), (0.01, 0.01, 0.01), LAK)
    PUSTO = g.done()
    _U["стол"], _U["лампа"], _F["зал"] = _S["стол14"], PUSTO, _S["зал14"]


class St(Stakan14):
    """Стакан сам знает, на чём стоит: 3 мм над столом — это подставка."""

    def __init__(s, v, M, t, *a, **k):
        h = M[2, 3] - ZT
        if 0.0025 < h < 0.0035:
            M = M.copy()
            M[2, 3] = ZT + POD + 0.0004
            s.led, s.pod = 1, POD
        super().__init__(v, M, t, *a, **k)


def lampy4(X, who="vadim"):
    t = VREMYA[0]
    if who == "ty":  # лицом к Вадиму: цвет зала сзади, со стороны бара
        p, cv = bit(t)
        X.light((-0.80, -1.60, 5.75), cv, 2.60, 1.6 + 0.6 * math.exp(-5 * p)), X.light((SVE_[0], SVE_[1], ZT + 0.12), "ff9a4c", 0.75, 0.40)
        return X
    X.light((SVE_[0], SVE_[1] - 0.01, ZT + 0.10), "ff9a4c", 0.62, 0.40)
    return lampy14(X, t, who, (0.05, 0.15, 5.05))


def lampy_v(X):
    """Вещи и руки на столе: свеча сбоку и блик клуба."""
    X.light((SVE_[0], SVE_[1] - 0.01, ZT + 0.12), "ff9a4c", 0.75, 0.45), X.light((-0.30, -0.60, 5.75), "fff0e0", 1.70, 0.22)
    return X


SVE_ = ZH.SVE
VREMYA = [0.0]


def daleko(r, soft=0.0, dim=1.0, over=None, **k):
    if r[0] is K13._R.get("pl"):
        dim = 0.60
        soft = min(soft, 6.0)
    return _Far0(r, soft=soft, dim=dim, over=over, **k)


def otrazh(r, clip, a, ruki, **k):
    return _StolR0(r, clip, a * 0.45, ruki, **k)


_Far0, _StolR0, _look0, _C0 = vid13._Far, u01.StolR, kino.look, u04.C


def look(**k):
    if k.get("bloom") in (0.14, 0.08):
        k.update(vin=0.34, con=0.18, sat=1.06, bloom=0.12)
    _look0(**k)


kino.look = look
K13.luchi = lambda v, t, t0=0.0, sila=1.0: luchi14(v, t)
for m_ in (u02, u03, u04, u05, u06, u00):
    for n_, f_ in (("Stakan", St), ("Far", daleko), ("StolR", otrazh), ("lampy4", lampy4), ("lampy", lampy_v), ("nogi_ego", nogi14)):
        if hasattr(m_, n_):
            setattr(m_, n_, f_)
u05.u04.lampy4 = lampy4
u04.C = u00.C = lambda h, a=1.0: _C0(h, 0.0 if h == "35141a" else a)  # затемнение низа ложилось и на кисти: новый стол и так тёмный


def scena(m, dolya=0.0):
    """Сцены модуля с новым видом: перед каждым кадром ставится время для ламп."""
    def ob(f, b):
        def g(t):
            VREMYA[0], DOLYA[0] = tq_(t), dolya
            pl = Ob.holst(_D["пл"])
            pl.tn = TN0
            return f(t)

        def bd():
            b()
            init_vse()
            global TN0
            if TN0 is None:
                TN0 = np.array(Ob.holst(_D["пл"]).tn, "f8")

        g.build = bd
        g.__name__ = getattr(f, "__name__", "s")
        return g

    return [(ob(s_[0], s_[0].build), *s_[1:]) for s_ in m.SHOTS]

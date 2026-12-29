"""Финал, кадры 20–22. «А Лёша где?» — «В реанимации. Впал в кому». «Ты молча выкладываешь на стол всё, до последней пачки.» «И вместо шутки выходит только: „Извините“.»
Ночной коридор несётся навстречу и встаёт у красной лампы → пост дежурной: пачки ложатся на журнал, последняя с биркой Вадима → рука ушла, тишина, на детском рисунке улыбается клоун."""
from p08 import *
import copy, kino, go, f01, f05, salon11 as Sa, bolnitsa11 as BO, kit
from f01 import STOLM, put_
from obem11 import Obem
import obem11 as Ob, kozha11 as Zh, kist10
from osnova import skydome
from salon11 import SU, DG

STOP, T21, PAK, T22, DUR = 1.28, 3.10, 5.30, 6.50, 9.60  # встал; стол; легла последняя; «И вместо шутки»
UHOD = 6.75  # рука уходит
Z0 = 6.0
_Q = {}
kist10.POZY.setdefault("kulak", dict(index=(1, 58, 78, 40), middle=(0, 62, 80, 42), ring=(-1, 66, 82, 42), little=(-3, 68, 82, 42), thumb=(-6, 46, 6, 34, 30)))
kist10.POZY.setdefault("pachka", dict(index=(3, 30, 30, 14), middle=(0, 32, 32, 15), ring=(-2, 34, 33, 16), little=(-5, 36, 34, 16), thumb=(-10, 44, 8, 12, 14)))
STEN = mat2("f0f4f4", "c4d0d8", "7888a0", "3c4868", "ffffff", "a8b8cc", hard=0, hiw=0.2, line=0.0, tex=1)
POL = mat2("9cb0bc", "6c8094", "344460", "141c34", "e8f4ff", "5c7090", hard=0, hiw=0.9, line=0.0, tex=1)
POTOL = mat2("d0d8e0", "a4b0c0", "5c6880", "2c3450", "f0f8ff", "8898b0", hard=0, hiw=0.1, line=0.3)
PANEL, KRASN = lum("f4fbff", 1.0), lum("ff3a30", 1.0, tex=1)
DVERB = mat2("d4e0e4", "a0b4c0", "50647c", "1c2840", "ffffff", "8098ac", hard=0, hiw=0.4, line=0.0, tex=1)
OTB = mat2("6cb8b4", "3c8c90", "1c4c58", "0a2430", "d0fff8", "3c8890", hard=0, hiw=0.4, line=0.35)
LITSO_S = mat2("f4d8a8", "d8a870", "8c5c44", "44282c", "fff4d4", "b88860", hard=0, hiw=0.35, line=0.25)  # светлое дерево поста
BUM = mat2("fffaf0", "f0e4d4", "a898a0", "5c5468", "ffffff", "d8ccc4", hard=0, hiw=0.05, line=0.15, tex=1)
KRUZH = mat2("fff4ec", "e8d4cc", "9c8490", "504458", "ffffff", "d0b8b8", hard=0, hiw=0.9, line=0.25)
OBL = mat2("4c78a8", "2c5080", "142c50", "081428", "b8d8ff", "3c6494", hard=0, hiw=0.4, line=0.3)
LAMPN, ABAZH = lum("fff0c8", 1.0), mat2("78b8a0", "408870", "1c4840", "0c2424", "e0fff0", "3c8870", hard=0, hiw=0.8, line=0.35)
TENM = lum("000000", 0.0)


def stena(c):
    """Стена коридора 4,8 × 2,7: белый верх, бирюзовый низ, рисунки, доска."""
    c.drawRect(skia.Rect.MakeWH(4.8, 2.7), pt(sh=lin(0, 0, 0, 2.7, ["f4f8f8", "e4ecee"])))
    c.drawRect(skia.Rect.MakeXYWH(0, 1.45, 4.8, 1.25), pt("5cb0ac")), c.drawRect(skia.Rect.MakeXYWH(0, 1.42, 4.8, 0.045), pt("fffdf4")), c.drawRect(skia.Rect.MakeXYWH(0, 2.58, 4.8, 0.12), pt("3c6c74"))
    for x, y, i in ((0.35, 0.55, 0), (0.85, 0.62, 3), (2.70, 0.52, 1), (3.22, 0.64, 2), (3.72, 0.54, 4)):
        BO.ris_det(c, x, y, i, 0.42)


def dver_r(c):
    """Двойная дверь 1,8 × 2,2 с окошками и табличкой."""
    c.drawRect(skia.Rect.MakeWH(1.8, 2.2), pt("c4d4dc"))
    for x in (0.03, 0.915):
        c.drawPath(rr(x, 0.03, 0.855, 2.14, 0.02), pt(sh=lin(0, 0, 0, 2.2, ["eef6f8", "ccdce4"])))
        c.drawPath(rr(x + 0.24, 0.32, 0.375, 0.56, 0.05), pt("2c3c5c")), c.drawPath(rr(x + 0.26, 0.34, 0.335, 0.52, 0.04), pt(sh=lin(0, 0.34, 0, 0.86, ["7c2430", "38142c"])))
        c.drawRect(skia.Rect.MakeXYWH(x, 1.72, 0.855, 0.30), pt("9cb0bc"))
        c.drawRect(skia.Rect.MakeXYWH(x + (0.72 if x < 0.5 else 0.06), 1.02, 0.07, 0.30), pt("8c9cac"))
    c.drawPath(rr(0.36, 1.00, 1.08, 0.27, 0.03), pt("d82c30")), c.drawPath(rr(0.385, 1.022, 1.03, 0.226, 0.022), pt("ffffff", 1, 0.010))
    lab(c, "НЕ ВХОДИТЬ", 0.90, 1.135, 0.13 * min(1, 0.94 / lwid("НЕ ВХОДИТЬ", 0.13, BLACK())), BLACK(), pt("ffffff"))


def tablo(c):
    """Горящее табло 24 × 5."""
    c.drawRect(skia.Rect.MakeWH(24, 5), pt(sh=lin(0, 0, 0, 5, ["ff5444", "d81c20"])))
    lab(c, "РЕАНИМАЦИЯ", 12, 2.45, 3.1 * min(1, 21.5 / lwid("РЕАНИМАЦИЯ", 3.1, BLACK())), BLACK(), pt("fff6ec"))


def lino(c):
    """Линолеум 2,4 × 2,4 м: квадраты двух тонов."""
    for i in range(4):
        for j in range(4):
            c.drawRect(skia.Rect.MakeXYWH(i * 0.6, j * 0.6, 0.6, 0.6), pt("eef2f4" if (i + j) % 2 else "d4dee4")), c.drawPath(rr(i * 0.6, j * 0.6, 0.6, 0.6, 0.001), pt("8c9cac", 0.8, 0.007))


def klass(c):
    """Стена за постом 2,4 × 1,5: тёплая, в рисунках."""
    c.drawRect(skia.Rect.MakeWH(2.4, 1.5), pt(sh=lin(0, 0, 0, 1.5, ["e4d4c8", "c8b4ac"])))


def list_(w, h, fn):
    def f(c):
        c.drawRect(skia.Rect.MakeWH(w, h), pt("fffdf4"))
        fn(c)

    return f


def kloun(c):
    """Детский рисунок клоуна 10 × 13 фломастером: красный нос, рыжие волосы, улыбка."""
    F = lambda col, w=0.42: pt(col, 1, w)
    for s in (-1, 1):  # кудри
        for a in range(4):
            c.drawPath(ell(5 + s * (3.0 + 0.35 * sin(a * 2.0)), 3.5 + a * 0.95, 1.0, 0.82), pt(("ff7a1c", "f86410")[a % 2]))
    c.drawPath(ell(5.05, 5.4, 3.0, 3.35), pt("ffe8d8")), c.drawPath(ell(5.0, 5.45, 3.05, 3.3), F("30283c", 0.24))
    c.drawPath(kit.poly([(3.3, 2.5), (6.9, 2.4), (5.3, 0.45)]), pt("3c84e0")), c.drawPath(ell(5.3, 0.55, 0.45, 0.45), pt("ffd030"))
    for s in (-1, 1):
        c.drawPath(ell(5 + s * 1.15, 4.6, 0.30, 0.46), pt("20182c")), c.drawPath(put_([(5 + s * 0.7, 3.65), (5 + s * 1.2, 3.35), (5 + s * 1.7, 3.6)]), F("30283c", 0.20))
    c.drawPath(ell(5.05, 5.75, 0.92, 0.88), pt("f02c24"))
    p = skia.Path()
    p.moveTo(2.95, 6.7), p.quadTo(5.0, 9.4, 7.1, 6.6), p.quadTo(5.0, 7.9, 2.95, 6.7), p.close()
    c.drawPath(p, pt("f02c24")), c.drawPath(put_([(3.4, 7.0), (5.0, 8.0), (6.7, 6.95)]), F("8c1014", 0.18))
    for i, q in enumerate(("48b850", "ffd030", "3c84e0", "ff6ca0")):  # воротник
        c.drawPath(ell(2.6 + i * 1.6, 9.35, 1.05, 0.70), pt(q))
    for i, (w, q) in enumerate((("Л", "e83c3c"), ("Ё", "3c84e0"), ("Ш", "48a850"), ("А", "f08c1c"))):  # подпись автора
        lab(c, w, 2.9 + i * 1.45, 11.45 + 0.15 * (-1) ** i, 1.55, BLACK(), pt(q))


def zhurnal(c):
    """Раскрытый журнал 42 × 29: линейки, строчки, цифры."""
    c.drawRect(skia.Rect.MakeWH(42, 29), pt("fffaf0"))
    q = rnd(8)
    for s in (0, 21):
        for j in range(17):
            y = 4.2 + j * 1.4
            c.drawLine(s + 1.2, y, s + 19.8, y, pt("9cb4d8", 0.8, 0.07))
            if j < 14 and (s == 0 or j < 6):
                x = s + 1.6
                P = [(x, y - 0.3)]
                e = s + q.uniform(11, 18)
                while x < e:
                    x += 0.16
                    P.append((x, y - 0.30 - 0.32 * abs(sin(x * 3.1 + j)) * (0.4 + 0.6 * (q.random() if hasattr(q, "random") else 0.5))))
                c.drawPath(put_(P), pt("2c3c8c", 0.85, 0.13))
        c.drawLine(s + 4.4, 2.2, s + 4.4, 27.6, pt("e07878", 0.7, 0.08))
        c.drawRect(skia.Rect.MakeXYWH(s + (17 if s == 0 else 0), 0, 4, 29), pt(sh=lin(17 if s == 0 else 25, 0, 21, 0, [C("a89888", 0.0), C("8c7c78", 0.55)])))


def sumka_zak(tx_s):
    """Та же сумка, но застёгнута: выпуклый верх с молнией, обе ручки сведены в руке."""
    ru, k2 = SU.RUCHKI, dict(SU._G)
    SU._G.clear()
    H_ = lambda s: [(-0.182, s * 0.137, 0.070), (-0.180, s * 0.138, 0.125), (-0.152, s * 0.120, 0.205), (-0.085, s * 0.048, 0.318), (0.0, s * 0.012, 0.352), (0.085, s * 0.048, 0.318), (0.152, s * 0.120, 0.205), (0.180, s * 0.138, 0.125), (0.182, s * 0.137, 0.070)]
    SU.RUCHKI = ((-1, H_(-1)), (1, H_(1)))
    b = SU.bag(tx_s, 0.44)
    SU.RUCHKI = ru
    SU._G.clear(), SU._G.update(k2)
    g = Geo()
    u = np.linspace(0, 2 * pi, 91)
    Rm = SU.wall(u, np.ones_like(u), 0.44)
    ce = np.array([0, 0, Rm[:, 2].mean() + 0.030])

    def kr(a, r):
        a, r = np.broadcast_arrays(a, r)
        P = SU.wall(a * 2 * pi, np.ones_like(a), 0.44)
        k = r[..., None]
        Q = ce * (1 - k) + P * k
        z = Q[..., 2] + 0.020 * np.sin(pi * r) * (1 + 0.3 * np.sin(5 * a * 2 * pi)) - 0.004 * r
        return Q[..., 0], Q[..., 1], z

    grid(g, kr, 90, 16, SU.LEAR, None, flip=True)
    xs = np.linspace(-0.215, 0.215, 60)
    zt = lambda x: ce[2] + 0.0045 + 0.010 * np.sin(pi * np.clip(np.abs(x) / 0.22, 0, 1)) - 0.030 * np.clip(np.abs(x) / 0.22, 0, 1) ** 3
    g.tube([(x, 0.0, zt(x)) for x in xs], 0.0085, SU.TAPE, 10)
    for x in np.linspace(-0.20, 0.20, 74):
        g.box((x, 0, zt(x) + 0.0088), (0.0030, 0.0085, 0.0030), SU.BRASS)
    return b, g.done()


def init():
    if "готово" in _Q:
        return
    f01.init(), BO.init(), Sa.init()
    tx = Tex(2048, 2048)
    tx.add("стена", 4.8, 2.7, stena, 190), tx.add("дверь", 1.8, 2.2, dver_r, 330), tx.add("табло", 24, 5, tablo, 36), tx.add("лино", 2.4, 2.4, lino, 150)
    sk, sp = skydome([(0, "0a1024"), (1, "101830")], None, None, horizon="101830")
    pl = Place(tx.done(), np.full((8, 8, 3), (40, 52, 76), "u1"), (-5, 5, 1.0), sk, sp, L=(-0.20, -0.62, 0.76), fog=(28, 44, 76, 9.0, 40.0, 1, 1), dark=0.50)
    pl.tn = np.array([0.80, 0.90, 1.02, 1.0, 0.5])
    _Q["кор"] = pl
    YE, W2, HP = 15.0, 1.22, 2.62
    g = Geo()
    for j in range(-1, 7):
        for i in (0, 1):
            x = -W2 if i == 0 else 0.0
            g.face([(x, 2.44 * j, 0), (x + W2, 2.44 * j, 0), (x + W2, 2.44 * j + 2.44, 0), (x, 2.44 * j + 2.44, 0)], POL, tx.uv("лино", (0, 2.4), (1.2, 2.4), (1.2, 0), (0, 0)))
    _Q["пол"] = g.done()
    g = Geo()
    for j in range(-1, 4):
        y = 4.8 * j
        g.face([(-W2, y, 0), (-W2, y + 4.8, 0), (-W2, y + 4.8, HP), (-W2, y, HP)], STEN, tx.full("стена"))
        g.face([(W2, y + 4.8, 0), (W2, y, 0), (W2, y, HP), (W2, y + 4.8, HP)], STEN, tx.full("стена"))
        for s in (-1, 1):
            rbox(g, (s * (W2 - 0.03), y + 1.95 + 0.4 * s, 1.03), (0.06, 0.98, 2.06), 0.01, OTB, n=1)  # двери палат
            rbox(g, (s * (W2 - 0.045), y + 1.95 + 0.4 * s, 1.03), (0.05, 0.84, 1.98), 0.01, POTOL, n=1)
    g.box((0, 6.0, HP + 0.05), (2 * W2, 19.0, 0.10), POTOL)
    for y in np.arange(-1.0, YE, 2.0):
        rbox(g, (0, y, HP - 0.01), (0.66, 1.05, 0.05), 0.01, POTOL, n=1)
        g.box((0, y, HP - 0.036), (0.56, 0.95, 0.006), PANEL)
    g.box((0, YE + 0.06, HP / 2), (2 * W2, 0.10, HP), POTOL)
    quad(g, (-0.90, YE - 0.004, 0.0), (1, 0, 0), (0, 0, 1), 1.8, 2.12, DVERB, tx.full("дверь"))
    for s in (-1, 1):
        rbox(g, (s * 0.94, YE - 0.02, 1.08), (0.08, 0.10, 2.16), 0.01, OTB, n=1)
    rbox(g, (0, YE - 0.02, 2.16), (1.96, 0.10, 0.08), 0.01, OTB, n=1)
    rbox(g, (0, YE - 0.07, 2.385), (1.50, 0.12, 0.34), 0.02, OTB, n=2)
    quad(g, (-0.71, YE - 0.134, 2.24), (1, 0, 0), (0, 0, 1), 1.42, 0.29, KRASN, tx.full("табло"))
    _Q["коридор"] = g.done()
    _Q["сумка"], _Q["крышка"] = sumka_zak(Sa._K["tx"])
    # пост
    tx = Tex(2048, 3072)
    tx.add("стена", 2.4, 1.5, klass, 90), tx.add("клоун", 10, 13, list_(10, 13, kloun), 62), tx.add("журнал", 42, 29, zhurnal, 30)
    for i in range(3):
        tx.add(f"р{i}", 1, 1.3, lambda c, i=i: (c.rotate(-(-5, 4, -2, 6, 3)[(0, 3, 1)[i]]), BO.ris_det(c, 0, 0, (0, 3, 1)[i], 1.0)), 330)
    p2 = Place(tx.done(), np.full((8, 8, 3), (60, 48, 60), "u1"), (-5, 5, 1.0), sk, sp, L=(-0.30, -0.42, 0.86), fog=(40, 30, 50, 9.0, 40.0, 1, 1), dark=0.40)
    p2.tn = np.array([0.60, 0.58, 0.74, 1.0, 0.5])
    _Q["пост"] = p2
    g = Geo()
    YW = 0.44
    quad(g, (-1.2, YW, 0.70), (1, 0, 0), (0, 0, 1), 2.4, 1.5, STEN, tx.full("стена"))
    for nm, x, z, w, a in (("клоун", 0.045, 1.130, 0.250, 3), ("р1", 0.315, 1.09, 0.170, -4), ("р2", -0.245, 1.20, 0.150, 4)):
        h = w * 1.3
        M = T_(x, YW - 0.004, z) @ R_("y", a)
        g.face([tuple((M @ [sx * w / 2, 0, sz * h / 2, 1])[:3]) for sx, sz in ((-1, -1), (1, -1), (1, 1), (-1, 1))], BUM, tx.full(nm))
        g.box((x, YW - 0.007, z + h / 2 - 0.012), (0.045, 0.004, 0.018), mat2("fff0a0", "e8d070", "a08850", "504028", "fff8d0", "c8a860", hard=0, line=0.2))
    rbox(g, (0, 0.02, 0.735), (2.4, 0.86, 0.05), 0.012, LITSO_S, n=2)
    rbox(g, (0, -0.82, 0.482), (2.4, 0.80, 0.045), 0.02, OTB, n=2)  # скамья, на ней стоит сумка
    g.box((0, -0.36, 0.60), (2.4, 0.02, 0.24), LITSO_S)
    rbox(g, (0, 0.425, 0.785), (2.4, 0.04, 0.09), 0.012, LITSO_S, n=2)
    # журнал раскрыт: листы чуть выгнуты
    MJ = T_(0.015, 0.02, 0.760) @ R_("z", 4)
    rbox(g, (0, 0, 0.004), (0.45, 0.315, 0.008), 0.004, OBL, MJ, n=2)
    x_ = lambda u: 0.42 * (u - 0.5)
    grid(g, lambda u, v: (x_(u), 0.29 * (0.5 - v), 0.011 + 0.016 * np.sin(pi * np.clip(np.abs(u - 0.5) * 2, 0, 1)) ** 0.7 * (1 - 0.4 * np.abs(u - 0.5) * 2)), 48, 2, BUM, rect(tx, "журнал"), MJ, flip=False)
    # кружка
    g.lathe([(0, 0), (0.036, 0), (0.040, 0.006), (0.041, 0.085), (0.0385, 0.088), (0.036, 0.084), (0.035, 0.02), (0, 0.018)], KRUZH, T_(0.300, 0.265, 0.76), 44, 55)
    g.tube([(0.340, 0.265, 0.832), (0.370, 0.265, 0.826), (0.373, 0.265, 0.795), (0.339, 0.265, 0.780)], 0.0058, KRUZH, 12)
    g.lathe([(0, 0.066), (0.0355, 0.066)], mat2("8c5030", "5c3018", "2c140c", "140808", "ffc890", "5c3018", hard=0, hiw=0.8, line=0), T_(0.300, 0.265, 0.76), 40)
    # лампа
    ML = T_(-0.300, 0.300, 0.76)
    g.lathe([(0, 0), (0.075, 0), (0.078, 0.010), (0.060, 0.020), (0.012, 0.026), (0.010, 0.05)], ABAZH, ML, 44, 50)
    g.tube([(-0.300, 0.300, 0.80), (-0.300, 0.300, 0.96), (-0.292, 0.288, 1.035), (-0.255, 0.250, 1.055)], 0.0075, SU.BRASS, 12)
    Mk = T_(-0.225, 0.220, 1.025) @ R_("z", -38) @ R_("x", 26)
    g.lathe([(0.018, 0.052), (0.040, 0.044), (0.075, 0.012), (0.090, -0.020), (0.087, -0.020), (0.070, 0.008), (0.036, 0.036)], ABAZH, Mk, 48, 60)
    g.lathe([(0.036 * sin(a), 0.004 - 0.036 * cos(a)) for a in np.linspace(0, pi, 14)], LAMPN, Mk, 24, 60)
    _Q["столик"] = g.done()
    ru, k2 = SU.RUCHKI, dict(SU._G)
    SU._G.clear()
    SU.RUCHKI = (ru[0], (1, [(x, -y, z_) for x, y, z_ in ru[0][1]]))  # обе ручки свисают наружу
    _Q["раскрыта"] = SU.bag(Sa._K["tx"], 0.44)
    g = Geo()  # дно с подкладкой: в пустой сумке его видно
    u = np.linspace(0, 2 * pi, 61)
    Dn = [SU.wall(u, np.full_like(u, 0.10), 0.44) * [k, k, 1.0] for k in (0.97, 0.0)]
    P = np.stack([Dn[0] * [1, 1, 0] + [0, 0, 0.012], Dn[1] * [1, 1, 0] + [0, 0, 0.006]], 1)
    N_ = np.zeros_like(P)
    N_[..., 2] = 1
    from wheels import grid as setka
    setka(g, P, N_, SU.LINE), setka(g, P[:, ::-1], N_, SU.LINE)
    _Q["дно"] = g.done()
    SU.RUCHKI = ru
    SU._G.clear(), SU._G.update(k2)
    _Q["готово"] = 1


# ------------------------------------------------------------ коридор
def kam20(t):
    q = t / STOP
    y = 10.6 * (1 - (1 - cl(q)) ** 1.55)
    n = max(t - STOP, 0)
    shag = (1 - io_(t, STOP - 0.12, STOP + 0.02))
    b = np.array([0.018 * sin(2 * pi * 1.45 * t), 0, 0.022 * abs(sin(2 * pi * 1.45 * t))]) * shag
    y += 0.055 * exp(-n * 5) * sin(n * 15) if n > 0 else 0
    E = np.array([0.0, y, Z0 + 1.60]) + b
    A = E + np.array([0.0, 1.0, -0.155 - 0.020 * io_(n, 0.05, 0.9)])
    return E, A, mix(52.0, 45.5, io_(n, 0.10, 1.75)), 1.2 * sin(2 * pi * 0.72 * t) * shag


def s20(t):
    """Коридор несётся, на «в реанимации» встаём; сумка качнулась и повисла."""
    init()
    v = kam20(t)
    E = np.asarray(v[0])
    n = max(t - STOP, 0)
    kac = 7 * sin(2 * pi * 1.45 * t) * (1 - io_(t, STOP - 0.1, STOP)) + (26 * exp(-n * 2.3) * sin(n * 6.4) if n > 0 else 0)
    pl = _Q["кор"]
    U = T_(0, 0, Z0)
    X, Z = Kucha(), Kucha()
    D_ = Kucha()
    D_.add(_Q["коридор"])
    f05.perenos(Z, D_, U @ np.diag([1.0, 1.0, -1.0, 1.0])), D_.add(_Q["пол"]), f05.perenos(X, D_, U)
    i0 = math.floor((E[1] + 1.0) / 2.0)
    for Q, zn in ((X, 1), (Z, -1)):
        for i in range(i0, i0 + 3):
            Q.light((0, -1.0 + 2.0 * i + 1.0, Z0 + zn * 2.25), "dcecff", 1.5, 0.60)
        Q.light((0, 14.3, Z0 + zn * 2.1), "ff3c30", 1.7, 1.5)
    w = cam(v)
    ob = [(0, 0), (w.W, 0), (w.W, w.H), (0, w.H)]
    yy = max(E[1] + 0.62, -2.0)
    P = []
    for x, y in ((-1.22, yy), (1.22, yy), (1.22, 15.0), (-1.22, 15.0)):
        d = w.R @ (np.array([x, y, Z0]) - w.E)
        P.append((w.W / 2 + w.F * d[0] / max(d[2], 0.05), w.H / 2 - w.F * d[1] / max(d[2], 0.05)))
    # рука с сумкой
    SK, G_ = Kucha(), Kucha()
    H = np.array([0.075, E[1] + 0.545, Z0 + 1.190 + (E[2] - Z0 - 1.60)])
    MS = T_(*H) @ R_("x", kac) @ R_("z", 8) @ S_(1.0) @ T_(0, 0, -0.352)
    D = Sa.init()
    SK.add(_Q["сумка"], MS).add(_Q["крышка"], MS)
    m = Obem("vadim", E + np.array([0.0, -0.06, -0.15]), dict(open=0.5), fwd=(0, 1, 0), lean=4)
    m.tolko = True
    m.ruka(-1, H + np.array([0.012, -0.088, 0.036]), [("kulak", 1.0)], un(np.array([-0.12, 1.0, -0.34])), un(np.array([0.05, 0.34, 1.0])), None, (0.75, -0.55, -0.35))
    m.v_scenu(G_)
    for Q in (SK, G_):
        Q.light(tuple(H + [-0.3, -0.1, 0.8]), "e8f2ff", 0.8, 0.9), Q.light(tuple(H + [0.1, 0.9, 0.4]), "ff5040", 0.8, 0.9 * io_(t, 0.7, STOP))
    kino.look(vin=0.30, con=0.16, sat=1.06, bloom=0.16)
    Zh.vkl((), (), (Ob.MAT["maks"]["kist"],))
    pk = Ob.holst(_Q["кор"])
    pk.L = np.array([-0.35, -0.55, 0.75])
    c_ = (tuple(E + [0, 4.0, -0.4]), 5.0)
    return [Far((pl, X, v, c_), soft=0.0, dim=1.0), f01.Stol((pl, Z, v, (tuple(E + [0, 4.0, -2.8]), 5.0)), P, 0.42, line=0, key=501), Near((D["pl"], SK, v, (tuple(H + [0, 0, -0.2]), 0.5)), line=0.003, key=502), Near((pk, G_, v, (tuple(H), 0.6)), line=0.006, key=503)]


# ------------------------------------------------------------ стол
KP = 1.0


def ukladka():
    """Куда и когда ложится каждая пачка: ряды на журнале, потом гора. → [(время, место)]"""
    q = rnd(21)
    L = []
    BA, BB, BH = DG.BA, DG.BB, DG.BH * 1.16
    # первые пять в ритм слов, дальше быстрее
    T = [0.0, 0.60, 1.05, 1.42, 1.72] + list(1.90 + 0.40 * (np.arange(43) / 42) ** 0.85)
    M = []
    for z in range(6):
        nx, ny = ((3, 4), (3, 4), (3, 3), (2, 3), (2, 2), (1, 2))[z]
        for j in range(ny):
            for i in range(nx):
                M.append(((i - (nx - 1) / 2) * (2 * BA + 0.004) + q.uniform(-0.006, 0.006), (j - (ny - 1) / 2) * (2 * BB + 0.003) + q.uniform(-0.003, 0.003), z, q.uniform(-4, 4)))
    por = [4, 7, 1, 10, 5] + [i for i in range(len(M)) if i not in (4, 7, 1, 10, 5)]
    for tt, i in zip(T, por):
        x, y, z, a = M[i]
        L.append((T21 + 0.10 + tt, T_(0.015 + x * 0.92, 0.015 + y, 0.782 + z * BH) @ R_("z", 4 + a), i % 3, z))
    return L


def s21(t):
    """Пост дежурной: журнал, пачки одна за другой, последняя с биркой; рука ушла, тишина."""
    init()
    if "укл" not in _Q:
        _Q["укл"] = ukladka()
    D = Sa.init()
    n = t - T21
    q = io_(t, T21, DUR)
    sh = 0.0016 * sum(exp(-max(t - a, 0) * 16) * sin(max(t - a, 0) * 70) for a, *_ in _Q["укл"][:5] if t > a)
    v = (np.array([0.110 - 0.02 * q, -0.640 + 0.035 * q, 1.610 + sh]), np.array([0.035, 0.030, 0.832 + 0.010 * q + sh]), 41.0 - 2.0 * q, -1.0)
    pl = _Q["пост"]
    X, P_, R1 = Kucha(), Kucha(), Kucha()
    X.add(_Q["столик"])
    for a, M, vid, z in _Q["укл"]:
        u = t - a + 0.11
        if u <= 0:
            continue
        k = cl(u / 0.11)
        P_.add(D["пачка"][vid], T_(0.03 * (1 - k), -0.30 * (1 - k), 0.16 * sin(pi * k) + 0.02 * (1 - k)) @ M @ R_("x", 20 * (1 - k)))
    # раскрытая сумка у края стола: пачки берутся из неё, куча внутри тает
    MB = T_(0.06, -0.555, 0.505) @ R_("z", 3)
    P_.add(_Q["раскрыта"], MB).add(_Q["дно"], MB)
    ost = 1 - sum(t > a - 0.11 for a, *_ in _Q["укл"]) / len(_Q["укл"])
    qq = rnd(5)
    for i in range(int(round(26 * ost))):
        l = i // 6
        P_.add(D["пачка"][i % 3], MB @ T_((i % 3 - 1) * 0.105 + qq.uniform(-0.012, 0.012), ((i // 3) % 2 - 0.5) * 0.100, 0.075 + l * 0.034) @ R_("z", 90 + qq.uniform(-12, 12)) @ S_(0.92))
    # последняя пачка с биркой: рука кладёт, держит и разжимает
    zt = 0.782 + 6 * DG.BH * 1.16
    MP = T_(0.018, 0.012, zt) @ R_("z", 10)
    a = io_(t, PAK - 0.62, PAK)
    otp = io_(t, PAK + 0.62, PAK + 0.95)
    if t > PAK - 0.66:
        d = np.array([0.10, -0.34, 0.10 + 0.10 * a]) * (1 - a)
        M = T_(*d) @ MP
        P_.add(D["пачка"][1], M)
        P_.add(D["бирка"], M @ T_(-0.022, -DG.BB + 0.002, DG.BH * 1.16 + 0.003) @ R_("x", mix(48, 20, a)) @ T_(0, -0.046, 0) @ S_(0.80))
        uh = io_(t, UHOD, UHOD + 0.75)
        W = (M @ np.array([0.135, -0.062, 0.052, 1]))[:3] + np.array([0.025, -0.01, 0.014]) * otp + np.array([0.24, -0.46, 0.04]) * uh
        m = Obem("vadim", np.array([0.46, -0.80, 1.40]), dict(open=0.5), fwd=(0, 1, 0), lean=12)
        m.tolko = True
        m.ruka(-1, W, [("pachka", 1 - otp), ("relax", otp)], un(np.array([-0.90, 0.36, -0.24])), un(np.array([0.06, 0.32, 0.95])), None, (0.80, -0.50, 0.25))
        m.v_scenu(R1)
    # тень дежурной на стене
    tn = io_(t, T22 - 0.5, T22 + 0.5)
    for Q in (X, P_, R1):
        Q.light((-0.215, 0.170, 1.02), "ffcc80", 0.66, 2.3), Q.light((0.0, 0.05, 1.20), "ffc888", 0.62, 0.95), Q.light((0.35, -0.40, 1.30), "7c98ff", 0.9, 0.40)

    def over(c):
        pass

    kino.look(vin=0.40, con=0.16, sat=1.06, bloom=0.16)
    Zh.vkl((), (), (Ob.MAT["maks"]["kist"],))
    pk = Ob.holst(pl)
    pk.L = pl.L
    dg = copy.copy(D["pl"])
    dg.L, dg.tn, dg.fog = pl.L, pl.tn, pl.fog
    c_ = ((0.0, 0.1, 0.95), 0.75)
    return [Near((pl, X, v, c_), line=0.003, key=511), lambda c: ten_med(c, v, tn, t), Near((dg, P_, v, c_), line=0.0024, key=512), Near((pk, R1, v, c_), line=0.005, key=513)]


def ten_med(c, v, k, t):
    """Тень медсестры на стене: шапочка, голова, плечи. Она стоит и молчит."""
    if k <= 0.01:
        return
    w = cam(v)

    def P(x, z):
        d = w.R @ (np.array([x, 0.432, z]) - w.E)
        return (1080 * (0.5 + w.F * d[0] / d[2] / w.W), 1920 * (0.5 - w.F * d[1] / d[2] / w.H))

    x0 = 0.42 - 0.12 * k + 0.004 * sin(1.7 * t)
    pr = [(0.30, 0.74), (0.30, 0.90), (0.235, 0.985), (0.095, 1.030), (0.058, 1.062), (0.100, 1.125), (0.108, 1.200), (0.092, 1.268), (0.112, 1.345), (0.045, 1.372)]
    q = [(x0 - 0.80 * a, 0.80 + 0.86 * (b - 0.74)) for a, b in pr] + [(x0 + 0.80 * a, 0.80 + 0.86 * (b - 0.74)) for a, b in pr[::-1]]
    c.drawPath(kit.poly([P(*a) for a in q]), pt("1c1030", 0.42 * k, blur=9))


s20.build = s21.build = init
SHOTS = [(s20, 0.0, None), (s21, T21, None)]
TITLES = []


def top(c, t):
    if t < 0.12:
        c.drawPaint(pt("f4fbff", 0.8 * (1 - t / 0.12)))

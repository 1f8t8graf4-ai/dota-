"""Машина в новом виде (30.12): приборы со стрелками, тёмный капот, тиснёная «ВУДУ» вместо жёлтой, хват по ободу, удар кулаком сверху, твои глаза в салонном зеркале.
Подключить ДО первого Sa.init(): краски и лист рисунков берутся при сборке."""
import math
from math import sin, cos, pi, exp
import numpy as np, skia
import salon11 as Sa, golovy10 as G10, kostyum10 as K10, kist10
from salon11 import *
from risunok import Pero

Sa.KAPOT = mat2("1c2a5c", "101a40", "060a1c", "02040c", "c8d4ff", "2c3c78", hard=0, hiw=1.0, line=0.35, ref=0.34)
STREL = lum("ff5a3c", 0.95)
PW, PH = 380, 165
KR = ((98, 8, 1, 6.4, "×1000"), (282, 260, 20, 200, "км/ч"))


def _pribor(c):
    c.drawRect(skia.Rect.MakeWH(PW, PH), pt("05070f"))
    for cx, mx, st, red, name in KR:
        cy, R = 84, 70
        c.drawCircle(cx, cy, R + 6, pt("4c7cff", 0.35, blur=7)), c.drawCircle(cx, cy, R + 4, pt(sh=lin(cx - R, cy - R, cx + R, cy + R, ["dfe8ff", "50609c", "a8b8e8"]), w=3.0))
        c.drawCircle(cx, cy, R, pt(sh=skia.GradientShader.MakeRadial((cx, cy), R, [C("18245c", 1), C("0a1030", 1), C("060918", 1)], [0, 0.7, 1])))
        an = lambda q: rad_(140 + 260 * q / mx)
        for i in range(2 * int(mx / st) + 1):
            q = i * st / 2
            a, big = an(q), i % 2 == 0
            col = "ff5c4c" if q >= red else "eaf2ff"
            c.drawLine(cx + (R - 4) * cos(a), cy + (R - 4) * sin(a), cx + (R - (15 if big else 9)) * cos(a), cy + (R - (15 if big else 9)) * sin(a), pt(col, 1, 2.8 if big else 1.2))
            if big and (mx < 100 or i % 4 == 0):
                lab(c, str(int(q)), cx + (R - 27) * cos(a), cy + (R - 27) * sin(a), 12.5 if mx > 100 else 15, BLACK(), pt(col))
        c.drawArc(skia.Rect.MakeLTRB(cx - R + 2, cy - R + 2, cx + R - 2, cy + R - 2), 140 + 260 * red / mx, 260 * (1 - red / mx), False, pt("ff3c34", 0.95, 4))
        lab(c, name, cx, cy + 40, 10, BLACK(), pt("9cb4ff"))
    c.drawPath(rr(178, 30, 24, 26, 6), pt("ffc83c")), lab(c, "D", 190, 43, 20, BLACK(), pt("1a1430"))
    lab(c, "23:41", 190, 122, 15, BLACK(), pt("9cd8ff"))


def _vudu(c):
    """Тиснение по тёмной коже: читается вблизи, но не спорит с биркой."""
    w, h = 300, 88
    c.drawRect(skia.Rect.MakeWH(w, h), pt(sh=lin(0, 0, w, h, ["3c1a1c", "2a1016", "1c0a10"], [0, 0.5, 1])))
    s = 82.0 * min(1, 250 / lwid("ВУДУ", 82.0, BLACK()))
    lab(c, "ВУДУ", w / 2 + 1.6, h / 2 + 2.4, s, BLACK(), pt("0c0408", 0.85)), lab(c, "ВУДУ", w / 2 - 1.2, h / 2 - 0.8, s, BLACK(), pt("b07c50", 0.55)), lab(c, "ВУДУ", w / 2, h / 2 + 0.6, s, BLACK(), pt("5c2c24"))


Sa.vudu = _vudu
_draw = Sa.draw


def draw(tx):
    _draw(tx)
    tx.add("приб", PW, PH, _pribor, 3.0)


Sa.draw = draw
_pered = Sa.pered
MP = T_(-0.360, 0.392, 0.912) @ R_("x", -11.5)
PS = 0.345 / PW


def shitok(X, M, sk=118.0, ob=5.2):
    """Щиток и две стрелки: стоят в глубине за рулём, руки и обод их закрывают по-настоящему."""
    D = Sa._K
    if "щиток" not in D:
        g = Geo()
        quad(g, (-PW * PS / 2, 0, -PH * PS / 2), (1, 0, 0), (0, 0, 1), PW * PS, PH * PS, EKRS, D["tx"].full("приб"), None)
        D["щиток"] = gotovo(g, D["tx"])
        g = Geo()
        g.tube([(0, -0.0050, -0.010), (0, -0.0050, 0.048)], 0.00135, STREL, 8), g.lathe([(0.0070, 0), (0.0070, 0.004), (0, 0.0055)], PLAS, R_("x", 90), 24)
        D["стрелка"] = gotovo(g, D["tx"])
    X.add(D["щиток"], M @ MP)
    for (cx, mx, *_), v in zip(KR, (ob, sk)):
        X.add(D["стрелка"], M @ MP @ T_((cx - PW / 2) * PS, 0, (PH / 2 - 84) * PS) @ R_("y", 140 + 260 * v / mx + 90))
    return X


RN = Sa.RULM[:3, 2]  # от руля к водителю
kist10.POZY["обод14"] = dict(index=(2, 40, 74, 44), middle=(0, 42, 76, 46), ring=(-2, 44, 76, 46), little=(-4, 46, 74, 44), thumb=(6, 30, 10, 26, 22))
kist10.POZY["кулак14"] = dict(index=(1, 72, 92, 52), middle=(0, 76, 94, 54), ring=(-1, 80, 94, 54), little=(-3, 82, 92, 52), thumb=(-6, 44, 8, 40, 38))


def hvat(m, sd, o, ug, fi=14.0, pov=0.0, pole=None):
    """Кисть на ободе под углом ug: пальцы обхватывают его снаружи внутрь. Запястье подбирается так, чтобы обод был в середине обхвата."""
    a = rad_(ug + pov)
    ra = Sa.RULM[:3, :3] @ np.array([cos(a), sin(a), 0.0])
    P = o + (Sa.RULM @ np.array([0.186 * cos(a), 0.186 * sin(a), 0.0, 1.0]))[:3]
    f, b = cos(rad_(fi)) * -RN + sin(rad_(fi)) * ra, cos(rad_(fi)) * ra + sin(rad_(fi)) * RN
    W = P - f * 0.095 + b * 0.02
    pole = pole or (0.85 if sd < 0 else -0.85, -0.20, -0.60)
    for _ in range(4):
        q = m._ruka(sd, W, [("обод14", 1.0)], un(f), un(b), None, pole, 0.95, (0.0595, 0.0530, 0.0430))
        J = q["J"][:, :3]
        A, B, D_ = [np.mean([J[3 * i + j] for i in (1, 2, 3)], 0) for j in range(3)]
        T = D_ + un(D_ - B) * 0.018
        c = (A + B + D_ + T) / 4 + 0.10 * (A - b * 0.03 - (A + B + D_ + T) / 4)
        W = W + (P - c)
    return m.ruka(sd, W, [("обод14", 1.0)], un(f), un(b), None, pole)


def glaza(t, k, mig=0.0, krik=0.0):
    """Рисунок в салонном зеркале: твои глаза и брови, за ними заднее стекло с огнями. Лицо целиком не видно. 1040 × 250."""
    def f(c):
        w, h = 1040, 250
        c.save(), c.clipRect(skia.Rect.MakeWH(w, h))
        c.drawRect(skia.Rect.MakeWH(w, h), pt(sh=lin(0, 0, 0, h, ["0c1028", "070918"])))
        c.drawPath(rr(560, 26, 440, 128, 30), pt(sh=lin(0, 26, 0, 154, ["1c2c70", "3c4c9c"])))  # заднее стекло
        c.save(), c.clipPath(rr(560, 26, 440, 128, 30), doAntiAlias=True)
        q = np.random.default_rng(4)
        for i in range(26):
            s = ((q.uniform() + 0.55 * t) % 1.0) ** 1.6
            x, y = 780 + (1 if i % 2 else -1) * (40 + 230 * (1 - s)), 96 - 44 * (1 - s) * q.uniform(0.2, 1.0)
            c.drawCircle(x, y, 5 + 15 * (1 - s), pt(("ffc878", "ff6c5c", "a8c8ff", "ffe8b8")[i % 4], 0.65, blur=4))
        c.restore()
        P = dict(open=0.50 * (1 - 0.95 * mig) + 0.10 * krik, look=0.10, lookY=0.05, bi=0.55, bo=-0.10, by=0.42 - 0.25 * krik, mouth="line", talk=0.8 * krik, tag=0)
        dy = 3.0 * krik + 1.4 * sin(t * 31) + 1.2 * sin(t * 47)
        c.save(), c.translate(410 + 3 * sin(t * 23), 136 + dy), c.rotate(-2.5 + 1.5 * krik)
        st = K10.mimika(P)
        st["yaw"] = 0.16
        c.scale(4.1, 4.1)
        G10.GOL["ty"](Pero(c, 1.0), st, dict(warm="ffb060", rim="4c7cff", k=0.7))
        c.restore()
        fo = 0.5 + 0.5 * sin(t * 9.5)
        c.drawRect(skia.Rect.MakeWH(w, h), pt("1c2860", 0.42 - 0.16 * fo))  # ночь; фонари пробегают тёплым
        x = (t * 1500) % 1700 - 300
        c.drawRect(skia.Rect.MakeWH(w, h), pt(sh=skia.GradientShader.MakeLinear([skia.Point(x - 220, 0), skia.Point(x + 220, 0)], [C("ffc070", 0.0), C("ffc070", 0.34), C("ffc070", 0.0)], [0, 0.5, 1]), mode="Plus"))
        c.drawRect(skia.Rect.MakeWH(w, h), pt(sh=lin(0, 0, 0, h, [C("000000", 0.35), C("000000", 0.0), C("000000", 0.45)], [0, 0.35, 1])))
        c.drawPath(poly([(0, 0), (260, 0), (120, h), (0, h)]), pt("ffffff", 0.05))
        c.restore()

    return f


ZM = T_(0.0, 0.335, 1.222) @ R_("z", 13) @ R_("x", 6)


def zaplata():
    """Щель между потолком и рамкой заднего стекла закрыта."""
    D = Sa._K
    if "заплата" not in D:
        g = Geo()
        rbox(g, (0, -1.452, 1.330), (1.44, 0.075, 0.070), 0.020, TEMN, n=4)
        D["заплата"] = gotovo(g, D["tx"])
    return D["заплата"]

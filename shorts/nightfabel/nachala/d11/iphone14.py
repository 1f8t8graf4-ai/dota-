"""Телефон как настоящий (30.12): стекло и рамка из металла со скруглением, кнопки, полоски антенн, матовая спинка, блок из трёх камер. Экран — рисунок на стекле, пальцы закрывают его по-честному.
Оси телефона: x вправо, z вверх, экран смотрит в −y. Размеры в метрах, 71,5 × 147,8 × 8 мм.
  mesto("имя", dict(экран=функция(c), …)) → Place со своими экранами;  telefon("имя", "экран") → вещь."""
from math import sin, cos, pi
import numpy as np, skia
from bolnitsa11 import *
from forma import grid, rbox
from hvat14 import Hvat, korob

W_, H_, D_ = 0.0715, 0.1478, 0.0080
FW, FH = 410, 848  # лицо телефона в точках рисунка: стекло вместе с чёрной каймой
RAMKA_M = mat2("d4d8e0", "8a909c", "343a46", "14181f", "ffffff", "a8b0bc", hard=0, hiw=1.0, line=0.35, ref=0.16)
SPINA = mat2("5a6474", "3c4452", "1e242e", "0c1016", "b8c4d4", "4c5666", hard=0, hiw=0.35, line=0.30)
LINZA = mat2("30343c", "14161c", "08090c", "040406", "ffffff", "4c5c78", hard=0, hiw=1.0, line=0.25, ref=0.20)
KOLC = mat2("dce0e8", "9aa0ac", "444a56", "1c2028", "ffffff", "b4bcc8", hard=0, hiw=1.0, line=0.3)
SHCHEL = mat2("20242c", "14181e", "0a0c10", "040406", "50586a", "20242c", hard=0, hiw=0.0, line=0.0)
_M = {}


def obvod(w, h, r, n=14):
    """Скруглённый прямоугольник против часовой в плоскости xz."""
    P = []
    for cx, cz, a0 in ((w / 2 - r, h / 2 - r, 0), (-w / 2 + r, h / 2 - r, pi / 2), (-w / 2 + r, -h / 2 + r, pi), (w / 2 - r, -h / 2 + r, 1.5 * pi)):
        P += [(cx + r * cos(a0 + a), cz + r * sin(a0 + a)) for a in np.linspace(0, pi / 2, n)]
    return np.array(P)


def front(fn, vremya="23:41", temno=True):
    """Кайма, экран, часы, связь, остров камеры."""

    def f(c):
        c.drawRect(skia.Rect.MakeWH(FW, FH), pt("050608"))
        c.save(), c.clipPath(rr(11, 11, FW - 22, FH - 22, 50), doAntiAlias=True)
        c.translate(11, 11)
        fn(c)
        k = "ffffff" if temno else "101418"
        lab(c, vremya, 62, 30, 21, BOLD(), pt(k))
        for i in range(4):
            c.drawPath(rr(296 + 6.5 * i, 32 - 3.2 * i, 4.4, 5 + 3.2 * i, 1.2), pt(k))
        for r in (3.4, 8, 12.4):
            c.drawArc(skia.Rect.MakeLTRB(335 - r, 36.5 - r, 335 + r, 36.5 + r), 225, 90, False, pt(k, 1, 2.6))
        c.drawPath(rr(352, 23.5, 25, 13, 4), pt(k, 0.55, 1.4)), c.drawPath(rr(354.2, 25.7, 14, 8.6, 2.2), pt(k)), c.drawPath(rr(378.4, 27.8, 2.2, 4.6, 1), pt(k, 0.55))
        c.drawPath(rr(FW / 2 - 11 - 54, 13, 108, 31, 15.5), pt("000000")), c.drawCircle(FW / 2 - 11 + 36, 28.5, 6.5, pt("10182c")), c.drawCircle(FW / 2 - 11 + 34.5, 27, 2, pt("4c68a8"))
        c.drawPath(rr(FW / 2 - 11 - 66, 812, 132, 5, 2.5), pt(k, 0.9))
        c.drawPath(kit.poly([(0, 0), (120, 0), (-150, FH), (-200, FH)]), pt("ffffff", 0.05))  # блик стекла
        c.restore()

    return f


def mesto(imya, ekrany, L=(-0.5, -0.5, 0.75), tn=(0.86, 0.88, 0.98), nebo=((0, "2c3450"), (0.5, "50506c"), (1, "7c6068"))):
    if imya in _M:
        return _M[imya]["pl"]
    tx = Tex(4096, 4096)
    for k, fn in ekrany.items():
        tx.add(k, FW, FH, fn, 1.96)
    sk, sp = skydome(list(nebo), None, None, horizon="6c5c68")
    pl = Place(tx.done(), np.full((8, 8, 3), (90, 80, 90), "u1"), (-5, 5, 1.0), sk, sp, L=L, fog=(90, 90, 120, 30.0, 160.0, 1, 1), dark=0.62)
    pl.tn = np.array([*tn, 1.0, 0.5])
    _M[imya] = dict(pl=pl, tx=tx, t={})
    return pl


def telefon(imya, ekran, treshch=False):
    q = _M[imya]
    if ekran in q["t"]:
        return q["t"][ekran]
    tx, g = q["tx"], Geo()
    P = np.vstack([obvod(W_, H_, 0.0112), obvod(W_, H_, 0.0112)[:1]])
    s = np.r_[0, np.cumsum(np.hypot(*np.diff(P, axis=0).T))]
    s /= s[-1]
    X_, Z_ = (lambda u: np.interp(u, s, P[:, 0])), (lambda u: np.interp(u, s, P[:, 1]))
    N_ = np.gradient(P, axis=0)
    N_ = np.stack([N_[:, 1], -N_[:, 0]], 1)
    N_ /= np.linalg.norm(N_, axis=1, keepdims=True)
    nx, nz = (lambda u: np.interp(u, s, N_[:, 0])), (lambda u: np.interp(u, s, N_[:, 1]))
    pr = np.array([(0.0013, -0.5), (0.0004, -0.46), (0.0, -0.36), (0.0, 0.0), (0.0, 0.36), (0.0004, 0.46), (0.0013, 0.5)])
    vv = np.linspace(0, 1, len(pr))
    ins, yy = (lambda v: np.interp(v, vv, pr[:, 0])), (lambda v: D_ * np.interp(v, vv, pr[:, 1]))
    for fl in (False, True):
        grid(g, lambda u, v: (X_(u) - nx(u) * ins(v), yy(v), Z_(u) - nz(u) * ins(v)), 112, 6, RAMKA_M, flip=fl, cu=True)
    I = obvod(W_ - 0.0026, H_ - 0.0026, 0.0100, 10)
    U = lambda x, z: tx.uv(ekran, (FW * (x / W_ + 0.5), FH * (0.5 - z / H_)))[0]
    g.face([(x, -D_ / 2 - 0.00002, z) for x, z in I], EKR, [U(x, z) for x, z in I])
    g.face([(x, D_ / 2 + 0.00002, z) for x, z in I[::-1]], SPINA)
    for z, l in ((0.0375, 0.0075), (0.0215, 0.0115), (0.0060, 0.0115)):
        rbox(g, (-W_ / 2 - 0.0002, 0, z), (0.0012, 0.0026, l), 0.0005, RAMKA_M, n=2)
    rbox(g, (W_ / 2 + 0.0002, 0, 0.0165), (0.0012, 0.0026, 0.0180), 0.0005, RAMKA_M, n=2)
    for sx in (-1, 1):
        for z in (-0.056, 0.056):  # антенны
            rbox(g, (sx * W_ / 2, 0, z), (0.0003, D_ * 0.86, 0.0011), 0.0001, SHCHEL, n=1)
    rbox(g, (0, 0, -H_ / 2), (0.0088, 0.0028, 0.0004), 0.0002, SHCHEL, n=2)
    rbox(g, (0.0150, D_ / 2 + 0.0008, 0.0515), (0.0345, 0.0022, 0.0355), 0.0010, SPINA, n=2)  # блок камер
    for x, z in ((0.0235, 0.0600), (0.0235, 0.0430), (0.0068, 0.0515)):
        Mk = T_(x, D_ / 2 + 0.0018, z) @ R_("x", -90)
        g.lathe([(0.0072, 0.0), (0.0074, 0.0016), (0.0070, 0.0020), (0.0058, 0.0020)], KOLC, Mk, 32, 40), g.lathe([(0.0058, 0.0018), (0.0030, 0.0013), (0.0, 0.0012)], LINZA, Mk, 28, 40)
    q["t"][ekran] = g.done()
    return q["t"][ekran]


EKR = lum("ffffff", 0.10, tex=1)
SDF = korob(W_, D_, H_, s=0.0035)


def v_ruke(sd, vniz=0.030, naklon=0.55, imya="тел"):
    """Телефон лежит на пальцах, край в ладони, пальцы обошли дальнюю кромку, большой — сбоку спереди. sd: 1 — твоя левая (слева в кадре), −1 — правая."""
    k = (imya, sd, vniz, naklon)
    if k not in _M:
        s = -1.0 if sd > 0 else 1.0  # с какой стороны запястье
        f = np.array([-s * naklon, 0.10, (1 - naklon**2) ** 0.5])
        _M[k] = Hvat(f"{imya}{sd}", sd, np.array([s * 0.046, D_ / 2 + 0.016, -vniz - 0.062]), f, np.array([s * 0.30, 0.95, 0.0]), SDF, razv=(5, 1, -2, -6))
    return _M[k]


# ------------------------------------------------------------ экраны
def levo(c, s, x, y, k, f, p):
    lab(c, s, x + lwid(s, k, f) / 2, y, k, f, p)


def _puzyr(c, x, y, w, h, cv, sv):
    c.drawPath(rr(x, y, w, h, 20), pt(cv))
    q = skia.Path()
    X0 = x + w - 10 if sv else x + 10
    d = 1 if sv else -1
    q.moveTo(X0 - d * 12, y + h - 18), q.quadTo(X0 + d * 2, y + h - 2, X0 + d * 16, y + h + 1), q.quadTo(X0 + d * 2, y + h + 3, X0 - d * 14, y + h - 2)
    c.drawPath(q, pt(cv))


def ava_yuli(c, x, y, r):
    """Аватарка: Юля с красным носом — тёмные длинные волосы на прямой пробор, сиреневый свитер."""
    c.save(), c.clipPath(ell(x, y, r, r), doAntiAlias=True)
    c.drawRect(skia.Rect.MakeLTRB(x - r, y - r, x + r, y + r), pt("8c74c8"))
    P = lambda *q: kit.curve([(x + a * r, y + b * r) for a, b in q], True)
    c.drawPath(P((0, -0.74), (0.42, -0.58), (0.56, -0.10), (0.60, 0.45), (0.66, 1.05), (-0.66, 1.05), (-0.60, 0.45), (-0.56, -0.10), (-0.42, -0.58)), pt("1e1314"))  # волосы сзади
    c.drawRect(skia.Rect.MakeLTRB(x - r * 0.13, y + r * 0.40, x + r * 0.13, y + r * 0.80), pt("d8a284"))
    c.drawPath(ell(x, y + r * 1.06, r * 0.66, r * 0.40), pt("6c48a8")), c.drawPath(ell(x, y + r * 0.72, r * 0.22, r * 0.09), pt("c4acf0"))
    c.drawPath(ell(x, y + r * 0.02, r * 0.38, r * 0.52), pt("f4cbae"))
    for e in (-1, 1):  # пряди: от пробора вдоль щеки на грудь
        c.drawPath(P((0, -0.70), (e * 0.30, -0.56), (e * 0.50, -0.14), (e * 0.54, 0.40), (e * 0.56, 1.02), (e * 0.30, 1.02), (e * 0.36, 0.42), (e * 0.36, 0.0), (e * 0.24, -0.32), (0, -0.52)), pt("342320"))
        c.drawPath(kit.curve([(x + e * r * 0.12, y - r * 0.60), (x + e * r * 0.38, y - r * 0.24), (x + e * r * 0.45, y + r * 0.40), (x + e * r * 0.44, y + r * 0.96)]), pt("5a4036", 1, r * 0.035))
        c.drawPath(ell(x + e * r * 0.16, y - r * 0.01, r * 0.055, r * 0.075), pt("2c1a1c"))
        c.drawPath(kit.curve([(x + e * r * 0.08, y - r * 0.15), (x + e * r * 0.17, y - r * 0.19), (x + e * r * 0.25, y - r * 0.14)]), pt("342320", 1, r * 0.035))
    c.drawPath(ell(x, y + r * 0.15, r * 0.11, r * 0.11), pt("e83028")), c.drawPath(ell(x - r * 0.03, y + r * 0.115, r * 0.03, r * 0.025), pt("ffb0a4"))
    c.drawPath(kit.curve([(x - r * 0.17, y + r * 0.30), (x, y + r * 0.385), (x + r * 0.17, y + r * 0.30)]), pt("a03c3c", 1, r * 0.055))
    c.restore()


def chat(n, tochki=0):
    """Переписка: n сообщений видно, tochki — «печатает»."""

    def f(c):
        w = FW - 22
        c.drawRect(skia.Rect.MakeWH(w, FH), pt("0b0d14"))
        c.drawRect(skia.Rect.MakeWH(w, 150), pt("171b26")), c.drawRect(skia.Rect.MakeXYWH(0, 149, w, 1.4), pt("2c3242"))
        c.drawPath(kit.curve([(30, 84), (19, 96), (30, 108)]), pt("4c9cff", 1, 4)), ava_yuli(c, 84, 98, 31)
        c.drawCircle(106, 121, 7.5, pt("171b26")), c.drawCircle(106, 121, 5.2, pt("3cd070"))
        levo(c, "Юля", 130, 86, 27, BLACK(), pt("ffffff")), levo(c, "в сети" if not tochki else "печатает…", 130, 114, 17, BOLD(), pt("8c98b0" if not tochki else "4cc878"))
        c.drawPath(rr(306, 86, 32, 24, 6), pt("4c9cff")), c.drawPath(kit.poly([(341, 94), (354, 86), (354, 110), (341, 102)]), pt("4c9cff"))
        lab(c, "Сегодня", w / 2, 184, 16, BOLD(), pt("7c879c"))
        S = [(1, ["Сходим", "куда-нибудь?"], "23:38"), (1, ["Столик на двоих,", "я угощаю"], "23:38"), (0, ["Давай лучше ко мне", "на работу"], "23:40"), (0, ["Завтра в 10:00"], "23:41")]
        y = 214
        for sv, st, vr in S[:n]:
            k = 20
            b = max(lwid(a, k, BOLD()) for a in st) + 40
            h = 29 * len(st) + 40
            x = w - 18 - b if sv else 18
            _puzyr(c, x, y, b, h, "2f7cf6" if sv else "262c3a", sv)
            for i, a in enumerate(st):
                levo(c, a, x + 20, y + 25 + 29 * i, k, BOLD(), pt("ffffff"))
            lab(c, vr, x + b - 34, y + h - 14, 13, BOLD(), pt("c4dcff" if sv else "8c98b0"))
            y += h + 14
        if tochki:
            _puzyr(c, 18, y, 92, 50, "262c3a", 0)
            for i in range(3):
                c.drawCircle(42 + 22 * i, y + 25 - 4 * ((tochki + i) % 3 == 0), 6.5, pt("a8b4cc" if (tochki + i) % 3 == 0 else "6c7890"))
        c.drawRect(skia.Rect.MakeXYWH(0, 742, w, 100), pt("171b26")), c.drawPath(rr(60, 754, 262, 42, 21), pt("0b0d14")), c.drawPath(rr(60, 754, 262, 42, 21), pt("343c50", 1, 1.6))
        levo(c, "Сообщение", 80, 775, 19, BOLD(), pt("6c7890"))
        c.drawPath(rr(20, 773, 24, 4, 2), pt("4c9cff")), c.drawPath(rr(30, 763, 4, 24, 2), pt("4c9cff"))
        c.drawPath(rr(346, 758, 13, 24, 6.5), pt("4c9cff")), c.drawArc(skia.Rect.MakeLTRB(340, 760, 365, 789), 0, 180, False, pt("4c9cff", 1, 3)), c.drawLine(352.5, 789, 352.5, 796, pt("4c9cff", 1, 3))

    return front(f)

"""Общий лист рисунков для кабинетов, презентации, клуба и ресторана: бумаги и вывески прежней минуты + лица новых героев."""
from baza import *
import kab
import veshi5 as V5
import p5, p6, p7, p8, p9
import gippo
from kab import _K
from p5 import L7, O7

for _m in (p7.G, p8.L, p8.B, p9.G):  # прежние лица больше не рисуем
    _m.drawings = lambda *a, **k: None
WHO = dict(shef=5.0, boss=5.0, misha=5.0, vadim=5.0, yulia=5.0, lady=4.0, gent=4.0, max=5.0, lesha=5.0)


def discart(n):
    """Диск презентации: 0 — посёлок, 1 — бегемоты. 12 см."""

    def f(c):
        with clip(c, ell(6, 6, 5.95, 5.95)):
            if n == 0:
                c.drawRect(skia.Rect.MakeWH(12, 12), pt(sh=lin(0, 0, 0, 12, ["4a86f0", "2450b8"])))
                for x, s in ((2.6, 0.9), (5.9, 1.15), (9.3, 0.9)):
                    c.drawRect(skia.Rect.MakeXYWH(x - 1.2 * s, 5.0 - 1.5 * s, 2.4 * s, 1.9 * s), pt("fff6ec"))
                    c.drawPath(poly([(x - 1.6 * s, 5.0 - 1.5 * s), (x, 5.0 - 3.0 * s), (x + 1.6 * s, 5.0 - 1.5 * s)]), pt("e2384c"))
                    c.drawRect(skia.Rect.MakeXYWH(x - 0.35 * s, 5.0 - 0.7 * s, 0.7 * s, 1.1 * s), pt("ffc25a"))
                c.drawRect(skia.Rect.MakeXYWH(0, 7.3, 12, 2.6), pt("fff6ec"))
                lab(c, "ПОСЁЛОК", 6, 8.6, 1.55, BLACK(), pt("1b2350"))
            else:
                c.drawRect(skia.Rect.MakeWH(12, 12), pt(sh=rad(6, 6, 6, ["ff9ac4", "e23a78"])))
                q = rnd(3)
                for i in range(14):
                    c.drawPath(gippo.heart(q.uniform(0.6, 11.4), q.uniform(0.6, 11.4), q.uniform(0.25, 0.55)), pt("ffffff", 0.75))
                for f_, kind in ((1, "he"), (-1, "she")):
                    c.save()
                    c.translate(6 - f_ * 2.75, 9.6)
                    c.scale(0.0185, 0.0185)
                    gippo.hippo(c, kind, 0, 0, 1.0, f_, kiss=1.0, blink=0.9)
                    c.restore()
        c.drawPath(ell(6, 6, 5.85, 5.85), pt("ffffff", 0.8, 0.16))
        c.drawPath(ell(6, 6, 0.95, 0.95), pt("dfe6ff"))
        c.drawPath(ell(6, 6, 0.72, 0.72), pt("141a38"))

    return f


def vudu(c):
    """Вывеска над баром."""
    w, h = 100, 24
    c.drawPath(rr(0, 0, w, h, 4), pt("14112c"))
    q = rr(2.2, 2.2, w - 4.4, h - 4.4, 3)
    c.drawPath(q, pt("ff4fa8", 0.5, 3, 1.2)), c.drawPath(q, pt("ff4fa8", 1, 1.1)), c.drawPath(q, pt("ffd8ec", 1, 0.45))
    p7.tubes(c, "МИША ВУДУ", w / 2, h / 2 + 0.6, 14, "ffd23c", 86)


def vudud(c):
    w, h = 100, 24
    c.drawPath(rr(0, 0, w, h, 4), pt("14112c"))
    c.drawPath(rr(2.2, 2.2, w - 4.4, h - 4.4, 3), pt("54527c", 1, 1.0))
    p7.tubes(c, "МИША ВУДУ", w / 2, h / 2 + 0.6, 14, "ffd23c", 86, True)


def extra6(tx):
    tx.add("vudu", 100, 24, vudu, 10), tx.add("vudud", 100, 24, vudud, 10)
    for i in (0, 1):
        tx.add(f"disc{i}", 12, 12, discart(i), 44)
    for k, v in WHO.items():
        m = kto(k)
        m.look["tk"] = v
        m.tex(tx)
    for k in [*CROWD, "doc", "cop", "kid2", "kid3"]:
        m = kto(k, 0)
        m.look["tk"] = 2.8
        m.tex(tx)


V5.EXTRA5.append(extra6)
V5.Tex = lambda *a: Tex(6144, 12600)
atlas = V5.atlas


def talk(t, a=0.42, s=0.25, v=7.3):
    """Рот говорит: ритм слогов."""
    return dict(open=Q_(a * abs(sin(t * v * 1.57 + 0.4 * sin(t * 5.1))) ** 0.8, 10), smile=s)


def hat_():
    """Праздничный колпак в осях головы."""
    if "hat6" not in _K:
        g = Geo()
        g.lathe([(0.062, 0.0), (0.066, 0.003), (0.062, 0.006), (0.002, 0.185), (0, 0.186)], HATM, None, 36, 80)
        for i, (z0, m) in enumerate(((0.022, HATS), (0.066, HATS), (0.110, HATS), (0.150, HATS))):
            r = lambda z: 0.0625 * (1 - (z - 0.006) / 0.18) + 0.0012
            g.lathe([(r(z0), z0), (r(z0 + 0.014), z0 + 0.014)], m, None, 36, 80)
        for i in range(12):
            a = i * 2 * pi / 12
            g.lathe([(0, -0.012), (0.010, -0.006), (0.012, 0.0), (0.010, 0.006), (0, 0.012)], HATS, T_(0.010 * cos(a), 0.010 * sin(a), 0.190 + 0.008 * (i % 3 - 1)), 8)
        g.tube([(sx * 0.061 * 1.0, 0.0, z) for sx, z in ((1, 0.0), (1.28, -0.06), (1.22, -0.13))], 0.0012, HATS, 5)
        g.tube([(-sx * 0.061 * 1.0, 0.0, z) for sx, z in ((1, 0.0), (1.28, -0.06), (1.22, -0.13))], 0.0012, HATS, 5)
        _K["hat6"] = g.done()
    return _K["hat6"]


HATM = F_K(("ff6a7c", "e23a58", "7c1c44", "2c0a1c", "ffd0d0", "d04868"), 0.8)
HATS = F_K(("fff0b0", "ffcf4a", "b0682c", "3a2018", "fffbe0", "ffb050"), 0.8)


def smoke(c_, v, P0, n, t, th=0.005, h0=0.14, al=0.42, blur=2.2):
    """Дымок над погасшими свечами: P0 — точки фитилей в мире, n — сколько прошло."""
    if n < 0.05:
        return
    k_ = c_.getTotalMatrix().getScaleX()
    view = go.View(*v[:3], int(round(W * k_)), int(round(H * k_)), v[3])
    for i, o in enumerate(P0):
        m = 16
        h = np.linspace(0, 1, m)
        P = np.stack([o[0] + 0.006 * np.sin(h * 8 - t * 5 + i) * h + 0.012 * h, o[1] + 0 * h, o[2] + (0.05 + h0 * cl(n / 0.7)) * h], 1)
        x, y, dd = V5.p2(view, k_, P)
        if dd.min() < 0.2:
            continue
        sc = 1080 / (2 * math.tan(rad_(v[2] / 2)) * dd[0])
        a = al * cl(n / 0.15) * (1 - cl((n - 0.5) / 0.7))
        c_.saveLayer(None, skia.Paint(ImageFilter=skia.ImageFilters.Blur(blur, blur)))
        for j in range(m - 1):
            c_.drawLine(float(x[j]), float(y[j]), float(x[j + 1]), float(y[j + 1]), pt("e4ecff", a * (1 - h[j]), th * sc * (0.6 + 1.4 * h[j]), cap=1))
        c_.restore()

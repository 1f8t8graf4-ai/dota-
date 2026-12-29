"""Ночной проспект подробнее: дома из настоящих окон с наличниками, карнизами и балконами, витрины, неон, деревья с листвой.
Метры, проспект вдоль y, край дороги x = ±13, дома от x = ±23. Дальний город, высотка, небо и мокрый асфальт — из d3/night.py.

    D = init(); town(X, t); potok(X, t, …)
"""
from forma import *
import yaz
import kit, city, wheels, towers, night
import mixkit as MX
from night import RW, SW, LY, LX, LZ

FX = SW + 2.0  # плоскость фасадов
FH, F1 = 3.5, 4.9  # этаж, первый этаж
_K = {}
PAL = [  # стена, выступы, тень, тёмный низ
    ("a88c7c", "e0c8ac", "6c5260", "4c3a4c"), ("8c96b4", "c8d0e4", "525a80", "384060"), ("b0887c", "e4c0a8", "704c58", "50344a"),
    ("a49a84", "ddd0b0", "66606a", "46424e"), ("7c98a0", "b8d0cc", "48606e", "304452")]
WALL = mat2("ffffff", "e4e4f0", "9094c4", "1a1c3c", "ffffff", "a4a8d8", tex=1, hard=0, hiw=0.05, line=0.2)
TRIM = [mat2(cmix(p[1], "ffffff", 0.25), p[1], p[2], "1a1c3c", "ffffff", p[0], hard=0, hiw=0.2, line=0.35) for p in PAL]
SVETO = lum("ffffff", 0.34, tex=1)
VITR = lum("ffffff", 0.42, tex=1)
NEON = lum("ffffff", 1.0, tex=1, cut=1)
RESH = mat2("5c6488", "3c4468", "181c3c", "0a0c20", "c0ccf4", "4c5888", tex=1, cut=1, hard=0, hiw=0.3, line=0)
LIST = [mat2(a, b, c, "0a1424", "ffffff", b, tex=1, cut=1, hard=0, hiw=0.0, line=0) for a, b, c in (("ffffff", "d8e4d8", "7c8cb0"), ("ffffff", "e4dcc8", "8c84a8"))]
KROV = mat2("6c7498", "444c74", "1a2048", "0a0c24", "ccd4f4", "4c588c", hard=0, hiw=0.5, line=0.4)
TRUB = mat2("8c94b4", "5c6488", "262c50", "0c1024", "ffffff", "64709c", hard=0, hiw=0.7, line=0.35)
STVOL = mat2("5c5468", "3c384c", "181830", "0a0a1c", "a49cb8", "444460", hard=0, hiw=0.15, line=0.3)
STOLB = mat2("4c5880", "2c3658", "10142c", "060818", "b0c0ec", "344070", hard=0, hiw=0.7, line=0.35, ref=0.15)
FONAR = lum("ffe6b4", 1.0)
PLIT = mat2("ffffff", "d8dcf0", "8088b8", "1a1c3c", "ffffff", "98a0cc", tex=1, hard=0, hiw=0.1, line=0.1, ref=0.10)


# ------------------------------------------------------------ рисунки
def _shum(c, q, w, h, n, a=0.10):
    for _ in range(n):
        c.drawPath(ell(q.uniform(0, w), q.uniform(0, h), q.uniform(0.01, 0.05), q.uniform(0.01, 0.04)), pt("ffffff" if q.random() < 0.4 else "201830", a))


def okno(pal, v):
    """Модуль стены 3,4 × 3,5 с тёмным окном."""

    def f(c):
        w, h = 3.4, FH
        st, li, te, _ = PAL[pal]
        q = rnd(pal * 20 + v)
        c.drawRect(skia.Rect.MakeWH(w, h), pt(sh=lin(0, 0, 0, h, [cmix(st, "ffffff", 0.05), st, cmix(st, te, 0.22)], [0, 0.6, 1])))
        _shum(c, q, w, h, 260)
        for _ in range(3):  # потёки
            x = q.uniform(0, w)
            c.drawRect(skia.Rect.MakeXYWH(x, 0, q.uniform(0.03, 0.12), q.uniform(0.6, 2.2)), pt(te, 0.18, blur=0.03))
        x0, y0, ww, hh = 0.95, 0.62, 1.5, 2.12
        c.drawRect(skia.Rect.MakeXYWH(x0 - 0.20, y0 - 0.16, ww + 0.52, hh + 0.42), pt(te, 0.42, blur=0.07))  # тень наличника
        c.drawRect(skia.Rect.MakeXYWH(x0 - 0.22, y0 - 0.22, ww + 0.44, hh + 0.40), pt(sh=lin(x0, 0, x0 + ww, 0, [cmix(li, "ffffff", 0.15), li, cmix(li, te, 0.35)])))
        c.drawRect(skia.Rect.MakeXYWH(x0 - 0.10, y0 - 0.10, ww + 0.20, hh + 0.16), pt(cmix(li, te, 0.45)))
        c.drawRect(skia.Rect.MakeXYWH(x0 - 0.36, y0 - 0.42, ww + 0.72, 0.20), pt(li)), c.drawRect(skia.Rect.MakeXYWH(x0 - 0.36, y0 - 0.24, ww + 0.72, 0.05), pt(te, 0.7))
        c.drawRect(skia.Rect.MakeXYWH(x0 - 0.34, y0 + hh + 0.10, ww + 0.68, 0.16), pt(li)), c.drawRect(skia.Rect.MakeXYWH(x0 - 0.30, y0 + hh + 0.26, ww + 0.60, 0.10), pt(te, 0.6, blur=0.03))
        for s in (0, 1):
            c.drawRect(skia.Rect.MakeXYWH(x0 - 0.26 + s * (ww + 0.34), y0 + hh + 0.26, 0.18, 0.26), pt(li))
        steklo(c, x0, y0, ww, hh, None, q)
        if v == 1:  # кондиционер
            c.drawRect(skia.Rect.MakeXYWH(x0 + 0.42, y0 + hh + 0.24, 0.86, 0.56), pt(te, 0.6, blur=0.05))
            c.drawPath(rr(x0 + 0.38, y0 + hh + 0.20, 0.84, 0.54, 0.05), pt("d4d8e8")), c.drawCircle(x0 + 0.68, y0 + hh + 0.47, 0.21, pt("5c6488")), c.drawCircle(x0 + 0.68, y0 + hh + 0.47, 0.05, pt("d4d8e8"))
            for i in range(5):
                c.drawLine(x0 + 0.98, y0 + hh + 0.28 + 0.08 * i, x0 + 1.17, y0 + hh + 0.28 + 0.08 * i, pt("8088a8", 1, 0.025))
        if v == 2:  # лепнина под окном
            for i in range(3):
                c.drawPath(ell(x0 + 0.35 + 0.4 * i, y0 + hh + 0.52, 0.13, 0.13), pt(li, 0.9)), c.drawPath(ell(x0 + 0.35 + 0.4 * i, y0 + hh + 0.54, 0.08, 0.08), pt(te, 0.8))

    return f


def steklo(c, x, y, w, h, svet, q):
    """Оконный переплёт. svet — None, тёмное стекло, или номер комнаты со светом."""
    if svet is None:
        c.drawRect(skia.Rect.MakeXYWH(x, y, w, h), pt(sh=lin(x, y, x + w, y + h, ["2c3c70", "18224c", "0c1230"], [0, 0.45, 1])))
        c.drawPath(poly([(x, y), (x + w * 0.55, y), (x + w * 0.10, y + h), (x, y + h)]), pt("7c94d4", 0.16))
        c.drawPath(rr(x + 0.06, y + 0.03, 0.30, h - 0.10, 0.02), pt("5c6a9c", 0.35)), c.drawPath(rr(x + w - 0.30, y + 0.03, 0.24, h - 0.10, 0.02), pt("5c6a9c", 0.28))
    else:
        a, b, d = (("fff0c0", "ffc868", "c87838"), ("ffe4a8", "f4a850", "9c5838"), ("e8f4ff", "a8d0f4", "5478b0"), ("ffd8a0", "e88c50", "843c38"), ("fff4d4", "ffd890", "d08c4c"), ("ffc8d8", "d870a8", "5c2c68"))[svet % 6]
        c.drawRect(skia.Rect.MakeXYWH(x, y, w, h), pt(sh=lin(x, y, x, y + h, [a, b, d], [0, 0.45, 1])))
        c.drawPath(ell(x + w * 0.5, y + 0.34, 0.55, 0.40), pt("ffffff", 0.55, blur=0.16))
        c.save(), c.clipRect(skia.Rect.MakeXYWH(x, y, w, h))
        z = pt(cmix(d, "201030", 0.45), 0.75)
        if svet in (0, 4):  # люстра и шкаф
            c.drawLine(x + w * 0.5, y, x + w * 0.5, y + 0.26, pt("5c3830", 1, 0.03)), c.drawPath(poly([(x + 0.52, y + 0.42), (x + 0.98, y + 0.42), (x + 0.86, y + 0.24), (x + 0.64, y + 0.24)]), pt("fffbe4"))
            c.drawRect(skia.Rect.MakeXYWH(x + 0.95, y + 0.95, 0.5, h), z)
            for i in range(4):
                c.drawRect(skia.Rect.MakeXYWH(x + 0.98, y + 1.20 + 0.26 * i, 0.44, 0.03), pt(b, 0.8))
        if svet == 1:  # цветы на окне
            for i, (dx, hh) in enumerate(((0.32, 0.5), (0.72, 0.72), (1.12, 0.42))):
                c.drawPath(poly([(x + dx - 0.10, y + h - 0.20), (x + dx + 0.10, y + h - 0.20), (x + dx + 0.07, y + h), (x + dx - 0.07, y + h)]), pt("5c2c28"))
                for j in range(9):
                    an = -pi / 2 + (j - 4) * 0.33
                    c.drawPath(ell(x + dx + hh * 0.36 * cos(an), y + h - 0.24 + hh * 0.62 * sin(an), 0.055, 0.11), pt("2c5038", 0.9))
        if svet == 2:  # телевизор в темноте
            c.drawRect(skia.Rect.MakeXYWH(x + 0.25, y + 1.05, 0.95, 0.56), pt("ffffff", 0.9)), c.drawRect(skia.Rect.MakeXYWH(x + 0.2, y + 1.66, 1.05, 0.5), z)
        if svet == 3:  # торшер
            c.drawLine(x + 1.06, y + 1.0, x + 1.06, y + h, pt("40202c", 1, 0.035)), c.drawPath(poly([(x + 0.82, y + 1.06), (x + 1.30, y + 1.06), (x + 1.18, y + 0.72), (x + 0.94, y + 0.72)]), pt("fff4cc"))
        for s in ((0, 1) if svet != 2 else (0,)):  # шторы складками
            ws = (0.34, 0.26)[s] if svet != 3 else 0.44
            for i in range(5):
                xx = x + (i * ws / 5 if s == 0 else w - ws + i * ws / 5)
                c.drawPath(poly([(xx, y), (xx + ws / 5, y), (xx + ws / 5 * 0.8, y + h), (xx - 0.0, y + h)]), pt((("d88858", "a85c44"), ("f4d8b0", "d0a880"), ("8c9cd0", "6474b0"))[svet % 3][i % 2], 0.85))
        c.restore()
    r = "e8e4e4" if svet is None else "f4e4cc"
    for q_ in ((x, y, w, 0.07), (x, y + h - 0.07, w, 0.07), (x, y, 0.07, h), (x + w - 0.07, y, 0.07, h), (x + w / 2 - 0.045, y, 0.09, h), (x, y + h * 0.30, w, 0.07)):
        c.drawRect(skia.Rect.MakeXYWH(*q_), pt(r, 0.88 if svet is not None else 0.62))
    c.drawRect(skia.Rect.MakeXYWH(x, y, w, 0.10), pt("100c24", 0.40)), c.drawRect(skia.Rect.MakeXYWH(x, y, 0.06, h), pt("100c24", 0.30))


def rust(pal, v):
    """Второй этаж: стена под крупный камень и окно с аркой."""

    def f(c):
        w, h = 3.4, FH
        st, li, te, ni = PAL[pal]
        q = rnd(pal * 31 + v + 5)
        c.drawRect(skia.Rect.MakeWH(w, h), pt(cmix(st, te, 0.35)))
        _shum(c, q, w, h, 220)
        for j in range(7):
            y = j * 0.5
            c.drawRect(skia.Rect.MakeXYWH(0, y, w, 0.05), pt(ni)), c.drawRect(skia.Rect.MakeXYWH(0, y + 0.05, w, 0.03), pt(li, 0.5))
            for i in range(4):
                x = i * 0.95 + (0.47 if j % 2 else 0)
                c.drawRect(skia.Rect.MakeXYWH(x, y, 0.05, 0.5), pt(ni)), c.drawRect(skia.Rect.MakeXYWH(x + 0.05, y + 0.06, 0.025, 0.42), pt(li, 0.35))
        x0, y0, ww, hh = 0.95, 0.75, 1.5, 2.15
        p = skia.Path()
        p.addPath(rr(x0 - 0.24, y0 - 0.40, ww + 0.48, hh + 0.60, 0.42))
        c.drawPath(p, pt(li)), c.drawPath(rr(x0 - 0.10, y0 - 0.24, ww + 0.20, hh + 0.32, 0.30), pt(te))
        c.drawPath(poly([(x0 + ww / 2 - 0.16, y0 - 0.50), (x0 + ww / 2 + 0.16, y0 - 0.50), (x0 + ww / 2 + 0.10, y0 - 0.06), (x0 + ww / 2 - 0.10, y0 - 0.06)]), pt(li))
        steklo(c, x0, y0, ww, hh, None, q)

    return f


def svetok(v):
    return lambda c: steklo(c, 0, 0, 1.5, 2.12, v, rnd(v))


SHOPS = (("АПТЕКА", "24", "eafff4", "14784c", "c8ffe4"), ("КНИГИ", "", "ffe8b4", "7c2834", "ffd894"), ("ЦВЕТЫ", "", "ffeef4", "b83068", "ffd0e0"), ("КОФЕ", "", "fff0d4", "5c3424", "ffc478"),
         ("ПРОДУКТЫ", "24", "ffffff", "c83a30", "fff0c8"), ("БАНК", "", "ffffff", "2450b4", "c8e0ff"), ("ПЕКАРНЯ", "", "fff4dc", "b0702c", "ffc880"), ("ОПТИКА", "", "ffffff", "30409c", "d8ecff"))


def vitrina(i):
    """Витрина 4,8 × 4,9: вывеска, большое окно с товаром, дверь."""
    s, s2, ink, bg, gl = SHOPS[i]

    def f(c):
        q = rnd(60 + i)
        w, h = 4.8, F1
        c.drawRect(skia.Rect.MakeWH(w, h), pt("3c3a58"))
        for j in range(10):  # камень цоколя
            c.drawRect(skia.Rect.MakeXYWH(0, j * 0.5, w, 0.03), pt("201e38")), c.drawRect(skia.Rect.MakeXYWH(0, j * 0.5 + 0.03, w, 0.02), pt("6c6a90", 0.5))
        c.drawRect(skia.Rect.MakeXYWH(0.20, 0.42, w - 0.40, 0.94), pt("0c0a20", 0.6, blur=0.06))
        c.drawPath(rr(0.18, 0.34, w - 0.36, 0.92, 0.06), pt(sh=lin(0, 0.34, 0, 1.26, [cmix(bg, "ffffff", 0.18), bg, cmix(bg, "000010", 0.3)])))
        hh = 0.50 * min(1, 3.3 / lwid(s, 0.50, BLACK()))
        c.drawPath(rr(0.5, 0.45, w - 1.0, 0.7, 0.3), pt(ink, 0.30, blur=0.14))
        lab(c, s, w / 2, 0.80, hh, BLACK(), pt(ink))
        y0, y1 = 1.60, 4.35
        for x, b in ((0.30, 2.72),):
            c.drawRect(skia.Rect.MakeXYWH(x - 0.08, y0 - 0.08, b + 0.16, y1 - y0 + 0.16), pt("1c1a34"))
            c.drawRect(skia.Rect.MakeXYWH(x, y0, b, y1 - y0), pt(sh=lin(0, y0, 0, y1, [cmix(gl, "ffffff", 0.45), gl, cmix(gl, "8c4c3c", 0.40)], [0, 0.4, 1])))
            for k in range(5):  # лампы
                c.drawPath(ell(x + 0.3 + 0.53 * k, y0 + 0.12, 0.10, 0.05), pt("ffffff")), c.drawPath(poly([(x + 0.25 + 0.53 * k, y0 + 0.14), (x + 0.35 + 0.53 * k, y0 + 0.14), (x + 0.58 + 0.53 * k, y1), (x + 0.02 + 0.53 * k, y1)]), pt("ffffff", 0.10))
            c.save(), c.clipRect(skia.Rect.MakeXYWH(x, y0, b, y1 - y0))
            for j in range(4):  # полки
                yy = y0 + 0.86 + j * 0.56
                c.drawRect(skia.Rect.MakeXYWH(x, yy, b, 0.05), pt("6c4038", 0.85)), c.drawRect(skia.Rect.MakeXYWH(x, yy + 0.05, b, 0.06), pt("2c1828", 0.35))
                xx = x + 0.05
                while xx < x + b - 0.1:
                    d, e = q.uniform(0.08, 0.24), q.uniform(0.16, 0.42)
                    col = ("b8483c", "3c5c9c", "dca040", "4c8c6c", "8c4c7c", "f0e4d0", "d87848")[int(q.integers(7))]
                    if i == 2:  # букеты
                        c.drawPath(poly([(xx + 0.05, yy), (xx + 0.17, yy), (xx + 0.20, yy - 0.18), (xx + 0.02, yy - 0.18)]), pt("5c3c44"))
                        for _ in range(7):
                            c.drawPath(ell(xx + 0.11 + q.normal(0, 0.07), yy - 0.26 + q.normal(0, 0.05), 0.055, 0.05), pt(("ff6c94", "ffd05c", "ffffff", "d050a0")[int(q.integers(4))]))
                        d = 0.22
                    elif i in (3, 6):
                        c.drawPath(ell(xx + 0.10, yy - 0.07, 0.11, 0.08), pt(("d89850", "b8703c", "ecc070")[int(q.integers(3))])), c.drawPath(ell(xx + 0.08, yy - 0.10, 0.05, 0.025), pt("fff0c8", 0.7))
                        d = 0.22
                    else:
                        c.drawPath(rr(xx, yy - e, d, e, 0.015), pt(col, 0.9)), c.drawRect(skia.Rect.MakeXYWH(xx + 0.02, yy - e * 0.65, d - 0.04, e * 0.22), pt("ffffff", 0.5))
                    xx += d + 0.03
            c.drawPath(poly([(x, y0), (x + 0.9, y0), (x + 0.1, y1), (x, y1)]), pt("ffffff", 0.14)), c.drawPath(poly([(x + 1.3, y0), (x + 1.7, y0), (x + 0.9, y1), (x + 0.5, y1)]), pt("ffffff", 0.10))
            c.restore()
            c.drawRect(skia.Rect.MakeXYWH(x + b / 2 - 0.03, y0, 0.06, y1 - y0), pt("1c1a34"))
        x = 3.30  # дверь
        c.drawRect(skia.Rect.MakeXYWH(x - 0.08, 1.52, 1.28, h - 1.52), pt("1c1a34"))
        c.drawRect(skia.Rect.MakeXYWH(x, 1.60, 1.12, h - 1.66), pt(sh=lin(0, 1.6, 0, h, [cmix(gl, "ffffff", 0.3), cmix(gl, "8c4c3c", 0.3)])))
        c.drawRect(skia.Rect.MakeXYWH(x + 0.10, 2.05, 0.92, 2.0), pt("ffffff", 0.18)), c.drawRect(skia.Rect.MakeXYWH(x, 1.94, 1.12, 0.07), pt("1c1a34"))
        c.drawRect(skia.Rect.MakeXYWH(x, 4.2, 1.12, 0.62), pt(cmix(bg, "101020", 0.35))), c.drawPath(rr(x + 0.10, 2.9, 0.06, 0.66, 0.03), pt("fff4d8"))
        if s2:
            c.drawPath(rr(x + 0.28, 2.3, 0.56, 0.42, 0.06), pt("0c1428")), lab(c, s2, x + 0.56, 2.51, 0.24, BLACK(), pt("ffe45c"))

    return f


def arka(c):
    """Арка во двор 4,8 × 4,9: ворота, лампа, темнота."""
    w, h = 4.8, F1
    c.drawRect(skia.Rect.MakeWH(w, h), pt("3c3a58"))
    for j in range(10):
        c.drawRect(skia.Rect.MakeXYWH(0, j * 0.5, w, 0.03), pt("201e38")), c.drawRect(skia.Rect.MakeXYWH(0, j * 0.5 + 0.03, w, 0.02), pt("6c6a90", 0.5))
    p = skia.Path()
    p.moveTo(0.7, h), p.lineTo(0.7, 2.3), p.cubicTo(0.7, 0.5, 4.1, 0.5, 4.1, 2.3), p.lineTo(4.1, h), p.close()
    c.drawPath(p, pt("8c88ac", 1, 0.30)), c.drawPath(p, pt(sh=lin(0, 0.9, 0, h, ["5c3c44", "241c34", "0c0a1c"])))
    c.drawPath(ell(2.4, 1.75, 0.9, 0.7), pt("ffb864", 0.45, blur=0.35)), c.drawPath(ell(2.4, 1.55, 0.13, 0.17), pt("fff0c0"))
    for i in range(17):
        c.drawLine(0.9 + 0.19 * i, 2.35, 0.9 + 0.19 * i, h, pt("14122a", 1, 0.045)), c.drawPath(poly([(0.86 + 0.19 * i, 2.35), (0.94 + 0.19 * i, 2.35), (0.90 + 0.19 * i, 2.15)]), pt("14122a"))
    for y in (2.6, 3.5, 4.6):
        c.drawLine(0.75, y, 4.05, y, pt("14122a", 1, 0.07))


def reshetka(c):
    """Кованая решётка балкона 3,0 × 1,05."""
    p = pt("ffffff", 1, 0.035)
    c.drawLine(0, 0.04, 3, 0.04, pt("ffffff", 1, 0.07)), c.drawLine(0, 1.0, 3, 1.0, pt("ffffff", 1, 0.06)), c.drawLine(0, 0.24, 3, 0.24, p)
    for i in range(21):
        x = 0.02 + i * 0.148
        c.drawLine(x, 0.04, x, 1.0, p)
        if i % 3 == 1:
            c.drawPath(ell(x, 0.62, 0.11, 0.17), p), c.drawCircle(x, 0.62, 0.035, pt("ffffff"))


def listva(k):
    """Ветка с листьями 3 × 3 м, под вырез."""
    cols = (("3c6c54", "5c9468", "7cb47c", "2c5048", "a4cc8c"), ("7c6c44", "a4884c", "c8a45c", "544c40", "e4c878"))[k // 3]

    def f(c):
        q = rnd(k + 70)
        for lay in range(3):
            for _ in range(330):
                a, r = q.uniform(0, 2 * pi), 1.36 * q.random() ** 0.55
                r *= 1 + 0.10 * sin(5 * a + k)
                x, y = 1.5 + r * cos(a), 1.5 + r * sin(a) * 0.94
                li = cl(0.5 - (y - 1.5) * 0.30 - (x - 1.5) * 0.14 + q.normal(0, 0.16) + 0.16 * (lay - 1))
                col = cols[3] if li < 0.25 else cols[0] if li < 0.48 else cols[1] if li < 0.70 else cols[2] if li < 0.88 else cols[4]
                s, an = q.uniform(0.07, 0.135), q.uniform(0, 360)
                c.save(), c.translate(x, y), c.rotate(an)
                p = skia.Path()
                p.moveTo(-s, 0), p.quadTo(-s * 0.1, -s * 0.72, s, 0), p.quadTo(-s * 0.1, s * 0.72, -s, 0)
                c.drawPath(p, pt(col)), c.drawLine(-s * 0.7, 0, s * 0.7, 0, pt(cmix(col, "ffffff", 0.35), 0.6, 0.010))
                c.restore()

    return f


NEONY = (("КЛУБ", 1.5, 5.4, "ff4fb4", "4fe0ff"), ("БАР", 1.5, 4.2, "ffb43c", "ff5c5c"), ("DISCO", 1.5, 6.4, "8c6cff", "ff6cc4"), ("НОЧЬ", 1.5, 5.4, "4fe0ff", "ff4fb4"), ("ROOF", 1.5, 5.4, "ff5c5c", "ffd45c"), ("24", 1.8, 2.0, "5cff9c", "4fe0ff"))


def neon(i):
    """Вывеска столбиком: рамка трубкой, буквы трубкой, свечение."""
    s, w, h, a, b = NEONY[i]
    s = yaz.T(s)

    def f(c):
        c.drawPath(rr(0.12, 0.12, w - 0.24, h - 0.24, 0.22), pt("140c2c")), c.drawPath(rr(0.12, 0.12, w - 0.24, h - 0.24, 0.22), pt(b, 0.25))
        c.drawPath(rr(0.22, 0.22, w - 0.44, h - 0.44, 0.18), pt(b, 0.75, 0.16, blur=0.07)), c.drawPath(rr(0.22, 0.22, w - 0.44, h - 0.44, 0.18), pt(cmix(b, "ffffff", 0.55), 1, 0.055))
        st = (h - 0.9) / len(s) if len(s) > 2 else 0
        for j, z in enumerate(s if len(s) > 2 else (s,)):
            y = 0.45 + st * (j + 0.5) if st else h / 2
            hh = min(0.72, st * 0.72) if st else 0.8
            for al, bl, col in ((0.8, 0.09, a), (1.0, 0, cmix(a, "ffffff", 0.62))):
                lab(c, z, w / 2, y, hh, BLACK(), pt(col, al, blur=bl) if bl else pt(col, al))

    return f


def trotuar(c):
    """Плитка тротуара 8 × 8."""
    q = rnd(3)
    c.drawRect(skia.Rect.MakeWH(8, 8), pt("5c6490"))
    for i in range(16):
        for j in range(16):
            c.drawRect(skia.Rect.MakeXYWH(i * 0.5 + 0.012, j * 0.5 + 0.012, 0.476, 0.476), pt(("6c74a0", "646c98", "747ca8", "5c6490")[int(q.integers(4))]))
            c.drawLine(i * 0.5 + 0.02, j * 0.5 + 0.02, i * 0.5 + 0.48, j * 0.5 + 0.02, pt("a4acd4", 0.35, 0.012))


def draw(tx):
    for p in range(5):
        for v in range(3):
            tx.add(f"о{p}{v}", 3.4, FH, okno(p, v), 92)
        for v in range(2):
            tx.add(f"р{p}{v}", 3.4, FH, rust(p, v), 92)
    for v in range(6):
        tx.add(f"с{v}", 1.5, 2.12, svetok(v), 110)
    for i in range(8):
        tx.add(f"в{i}", 4.8, F1, vitrina(i), 112)
    tx.add("арка", 4.8, F1, arka, 100), tx.add("реш", 3.0, 1.05, reshetka, 110), tx.add("трот", 8, 8, trotuar, 60)
    for k in range(6):
        tx.add(f"л{k}", 3, 3, listva(k), 120)
    for i, n in enumerate(NEONY):
        tx.add(f"н{i}", n[1], n[2], neon(i), 110)


# ------------------------------------------------------------ дом
def ram(sx, y0, y1, x=FX):
    """Рамка фасада: по X — вдоль дома, к зрителю −Y."""
    M = np.eye(4)
    if sx < 0:
        M[:3, 0], M[:3, 1], M[:3, 3] = (0, 1, 0), (-1, 0, 0), (-x, y0, 0)
    else:
        M[:3, 0], M[:3, 1], M[:3, 3] = (0, -1, 0), (1, 0, 0), (x, y1, 0)
    return M


def dom(g, tx, sx, y0, y1, fl, pal, seed, blizko=True):
    q = rnd(seed)
    L, D_ = y1 - y0, 15.0
    M = ram(sx, y0, y1)
    n = max(3, int(round(L / 3.4)))
    bw = L / n
    tr = TRIM[pal]
    H = F1 + FH * fl
    m = max(2, int(round(L / 4.8)))
    sh = [int(k) for k in q.permutation(8)]
    for i in range(m):  # первый этаж
        w = L / m
        nm = "арка" if i == m // 2 else f"в{sh[i % 8]}"
        quad(g, (i * w, 0, 0.12), (1, 0, 0), (0, 0, 1), w, F1 - 0.12, VITR if nm != "арка" else WALL, tx.full(nm), M)
        if nm != "арка" and blizko and q.random() < 0.55:  # маркиза
            c0 = AWN[int(q.integers(3))]
            for k in range(8):
                a, b = i * w + 0.35 + k * (0.60 * w - 0.2) / 8, i * w + 0.35 + (k + 1) * (0.60 * w - 0.2) / 8
                g.face([(a, -1.15, 2.98), (b, -1.15, 2.98), (b, -0.02, 3.42), (a, -0.02, 3.42)], c0[k % 2], None, M), g.face([(a, -1.15, 2.78), (b, -1.15, 2.78), (b, -1.15, 2.98), (a, -1.15, 2.98)], c0[k % 2], None, M)
    for f in range(fl):
        z = F1 + FH * f
        for i in range(n):
            v = int(q.integers(0, 3))
            quad(g, (i * bw, 0, z), (1, 0, 0), (0, 0, 1), bw, FH, WALL, tx.full(f"р{pal}{v % 2}" if f == 0 else f"о{pal}{v}"), M)
            k = bw / 3.4
            yo = 0.75 if f == 0 else 0.62
            if q.random() < 0.40:
                hh = 2.15 if f == 0 else 2.12
                quad(g, ((i + 0.95 / 3.4) * bw, -0.02, z + FH - yo - hh), (1, 0, 0), (0, 0, 1), 1.5 * k, hh, SVETO, tx.full(f"с{int(q.integers(0, 6))}"), M)
            if blizko and f:
                cx = (i + 0.5) * bw
                g.box((cx, -0.11, z + FH - 0.32), (2.30 * k, 0.24, 0.17), tr, M), g.box((cx, -0.10, z + 0.62), (2.20 * k, 0.22, 0.12), tr, M)
                if (i % 4 == 1 or i % 4 == 2) and f in (2, 4) and (seed + i // 4) % 2 == 0:  # балкон
                    g.box((cx, -0.55, z + 0.02), (3.0, 1.1, 0.16), tr, M)
                    for s in (-1, 1):
                        g.box((cx + s * 1.1, -0.30, z - 0.22), (0.16, 0.55, 0.32), tr, M)
                        g.face([(cx + s * 1.5, 0, z + 0.10), (cx + s * 1.5, -1.08, z + 0.10), (cx + s * 1.5, -1.08, z + 1.15), (cx + s * 1.5, 0, z + 1.15)][:: -s], RESH, tx.uv("реш", (0, 1.05), (1.08, 1.05), (1.08, 0), (0, 0))[:: -s], M)
                    quad(g, (cx - 1.5, -1.09, z + 0.10), (1, 0, 0), (0, 0, 1), 3.0, 1.05, RESH, tx.full("реш"), M)
    # пояса, карниз, столбы, трубы
    g.box((L / 2, -0.16, F1 + 0.02), (L + 0.2, 0.36, 0.26), tr, M), g.box((L / 2, -0.12, F1 + FH), (L + 0.1, 0.26, 0.20), tr, M)
    for dz, d, h in ((0.12, 0.30, 0.30), (0.40, 0.62, 0.26), (0.62, 0.82, 0.18)):
        g.box((L / 2, D_ / 2 - d / 2, H + dz), (L + d * 1.6, D_ + d, h), tr, M)
    if blizko:
        for i in range(int(L / 0.85)):
            g.box((0.42 + 0.85 * i, -0.36, H + 0.12), (0.30, 0.42, 0.20), tr, M)
        for i in range(0, n + 1, 4):
            g.box((min(L - 0.3, max(0.3, i * bw)), -0.09, F1 + FH + (H - F1 - FH) / 2), (0.62, 0.20, H - F1 - FH), tr, M)
            g.box((min(L - 0.3, max(0.3, i * bw)), -0.14, H - 0.30), (0.86, 0.32, 0.42), tr, M)
        for x in (0.75, L - 0.75):
            g.tube([(M @ np.array([x, -0.20, z, 1.0]))[:3] for z in (0.3, H - 0.6)], 0.075, TRUB, 7)
    for s, x in ((-1, 0.0), (1, L)):  # торцы
        o, d = ((0, D_, 0), (0, -1, 0)) if s < 0 else ((L, 0, 0), (0, 1, 0))
        for f in range(fl):
            for i in range(4):
                p = np.array(o, "f8") + np.array(d) * (i * D_ / 4) + [0, 0, F1 + FH * f]
                quad(g, p, d, (0, 0, 1), D_ / 4, FH, WALL, tx.full(f"о{pal}{(i + f) % 3}"), M)
        quad(g, o, d, (0, 0, 1), D_, F1, tr, None, M)
    # крыша с окошками и трубами
    a, h = 1.6, 3.0
    P = [(0.3, 0.2), (L - 0.3, 0.2), (L - 0.3, D_ - 0.2), (0.3, D_ - 0.2)]
    Q = [(0.3 + a, a), (L - 0.3 - a, a), (L - 0.3 - a, D_ - a), (0.3 + a, D_ - a)]
    for i in range(4):
        j = (i + 1) % 4
        g.face([(*P[i], H + 0.7), (*P[j], H + 0.7), (*Q[j], H + 0.7 + h), (*Q[i], H + 0.7 + h)], KROV, None, M)
    g.face([(*p, H + 0.7 + h) for p in Q], KROV, None, M)
    if blizko:
        for i in range(2, n - 1, 3):
            x = (i + 0.5) * bw
            g.box((x, 0.9, H + 1.75), (1.7, 1.7, 1.9), tr, M), g.box((x, 0.75, H + 2.80), (2.1, 2.1, 0.22), KROV, M)
            quad(g, (x - 0.55, 0.03, H + 1.05), (1, 0, 0), (0, 0, 1), 1.1, 1.45, SVETO, tx.full(f"с{int(q.integers(0, 6))}"), M)
        for i in range(3):
            x, y = q.uniform(4, L - 4), q.uniform(5, 10)
            g.box((x, y, H + 4.6), (1.2, 0.8, 2.2), tr, M), g.box((x, y, H + 5.75), (1.4, 1.0, 0.16), KROV, M)
        x = q.uniform(5, L - 5)
        for p in (((x, 7, H + 3.5), (x, 7, H + 8.0)), ((x - 0.9, 7, H + 7.4), (x + 0.9, 7, H + 7.4)), ((x - 0.6, 7, H + 6.7), (x + 0.6, 7, H + 6.7))):
            g.tube([(M @ np.array([*r, 1.0]))[:3] for r in p], 0.03, TRUB, 4)
    return H


AWN = [[mat2(a, b, c, "1a1028", "ffffff", b, hard=0, hiw=0.3, line=0.35) for a, b, c in z] for z in ((("e8584c", "b8342c", "4c1428"), ("fff0dc", "d8c4b4", "6c5870")), (("e8b050", "b87c30", "4c2c28"), ("fff0dc", "d8c4b4", "6c5870")), (("4ca894", "2c7868", "143844"), ("fff0dc", "d8c4b4", "6c5870")))]


def derevo(tx, k):
    """Дерево с листвой: ствол, ветки, полтора десятка веток-листов."""
    q = rnd(k + 500)
    g = Geo()
    h = q.uniform(6.4, 8.6)
    P = [(0, 0, 0), (q.normal(0, 0.10), q.normal(0, 0.10), h * 0.25), (q.normal(0, 0.18), q.normal(0, 0.18), h * 0.52)]
    F_ = lambda A, B, r0, r1: g.tube([tuple(A), tuple((np.array(A) + B) / 2 + q.normal(0, 0.08, 3)), tuple(B)], (r0 + r1) / 2, STVOL, 7)
    F_(P[0], P[1], 0.19, 0.15), F_(P[1], P[2], 0.14, 0.10)
    T = np.array(P[2])
    for i in range(9):
        a, e = 2 * pi * i / 9 + q.uniform(-0.3, 0.3), q.uniform(0.3, 1.2)
        l = q.uniform(1.4, 2.4)
        B = T + np.array([cos(a) * cos(e), sin(a) * cos(e), sin(e)]) * l + [0, 0, q.uniform(-0.6, 0.6)]
        F_(T + [0, 0, -0.8 * (i % 3) / 2], B, 0.06, 0.03)
        for _ in range(2):
            s = q.uniform(2.1, 3.0)
            c = B + q.normal(0, 0.45, 3)
            z = q.uniform(0, pi)
            X_, Y_ = np.array([cos(z), sin(z), 0]), unit(np.array([0.35 * -sin(z), 0.35 * cos(z), 1.0]))
            n = np.cross(X_, Y_)
            for sg in (1, -1):
                o = c - X_ * s / 2 * sg - Y_ * s / 2
                quad(g, o, X_ * sg, Y_, s, s, LIST[(k // 3) % 2], tx.full(f"л{(k // 3) % 2 * 3 + int(q.integers(0, 3))}"))
    g.lathe([(0.9, 0.0), (0.9, 0.06), (0, 0.06)], STVOL, None, 20)
    return g.done()


def fonar(g, x, y, sx):
    """Фонарь на два рожка с литым подножием."""
    g.lathe([(0.34, 0), (0.34, 0.12), (0.26, 0.20), (0.22, 0.75), (0.26, 0.82), (0.16, 0.95), (0.12, 1.5), (0.10, 7.6), (0.14, 7.7), (0.07, 7.9), (0.05, 9.7), (0.09, 9.8), (0, 10.1)], STOLB, T_(x, y, 0), 14)
    for s, l in ((-sx, 2.4), (sx, 1.6)):
        g.tube([(x, y, 8.2), (x + s * 0.35 * l, y, 9.1), (x + s * 0.72 * l, y, 9.72), (x + s * l, y, 9.86)], 0.055, STOLB, 8)
        M = T_(x + s * l, y, LZ + 0.12)
        g.lathe([(0.0, 0.34), (0.10, 0.28), (0.34, 0.06), (0.40, 0.0), (0.38, -0.05)], STOLB, M, 18), g.lathe([(0.36, -0.05), (0.32, -0.20), (0.20, -0.32), (0, -0.36)], FONAR, M, 18)


def init():
    if "pl" in _K:
        return _K
    D = _K
    tx = D["tx"] = Tex(8192, 8192)
    draw(tx)
    for k in city.FAC:
        w, h = city.FAC[k][:2]
        tx.add(k, w, h, night.nfacade(k), 20, bg="5f78bc" if k != "st3" else "ff9c22"), tx.add(k + "L", w, h, city.lights(k), 20)
    tx.add("clight", 1.3, 1.9, night.citylight, 90)
    wheels.drawings(tx), towers.drawings(tx)
    night._N["tx"] = tx  # машины берут рисунки отсюда
    old = city.STONE[:], city.STON[:], city.GOLDR
    city.STONE[:], city.STON[:] = night.NST + [night.GST], night.NSO + [night.GSO]
    q = rnd(31)
    G = Geo()
    y, i, D["doma"] = -250.0, 0, []
    while y < 420:
        L = [q.uniform(40, 62) for _ in range(2)][0]
        for sx in (-1, 1):
            fl = int(q.integers(5, 9))
            dom(G, tx, sx, y, y + L - (0.0 if (i + (sx > 0)) % 3 else 7.0), fl, (i * 2 + (sx > 0) * 3) % 5, i * 10 + (sx > 0), -130 < y < 190)
        y += L
        i += 1
    for _ in range(150):  # кварталы за ними
        x, y = q.uniform(-330, 330), q.uniform(-420, 620)
        w, d, h = q.uniform(24, 58), q.uniform(16, 26), q.uniform(18, 52)
        if abs(x) - w / 2 < 44 or abs(x) < 110 and y > 340:
            continue
        city.block(G, tx, x - w / 2, y - d / 2, x + w / 2, y + d / 2, h, f"st{q.integers(0, 3)}", q.integers(0, 3), night.NROOF, cor=False)
    for _ in range(300):
        x, y = q.uniform(-700, 760), q.uniform(470, 1250)
        city.block(G, tx, x - 20, y - 10, x + 20, y + 10, q.uniform(18, 54), f"st{q.integers(0, 3)}", q.integers(0, 3), night.NROOF, cor=False)
    for _ in range(120):
        x, y = q.uniform(-500, 500), q.uniform(-900, -430)
        city.block(G, tx, x - 20, y - 10, x + 20, y + 10, q.uniform(18, 60), f"st{q.integers(0, 3)}", q.integers(0, 3), night.NROOF, cor=False)
    D["doma"] = G.done()
    G = Geo()
    city.highrise(G, tx, 0, night.HY, night.HS, 3)
    D["vys"] = G.done()
    city.STONE[:], city.STON[:] = old[0], old[1]
    G = Geo()
    night.nlanes(G, -260, 400)
    for iy in range(-8, 13):
        for sx in (-1, 1):
            fonar(G, sx * LX, iy * LY, sx)
    for sx in (-1, 1):  # тротуар плиткой
        for k in range(-30, 45):
            quad(G, (sx * (RW + 0.3) if sx > 0 else -FX, 8 * k, 0.17), (1, 0, 0), (0, 1, 0), FX - RW - 0.3, 8, PLIT, tx.uv("трот", (0, 8), (8, 8), (8, 0), (0, 0)))
    for y in np.arange(-236, 300, 58.0):  # афиши
        for sx in (-1, 1):
            quad(G, (sx * 16.2 - 0.65, y, 0.9), (1, 0, 0), (0, 0, 1), 1.3, 1.9, night.CITYL, tx.full("clight"))
            G.box((sx * 16.2, y + 0.09, 1.85), (1.5, 0.14, 2.1), STOLB, ch=0.02), G.box((sx * 16.2, y + 0.09, 0.45), (0.3, 0.12, 0.7), STOLB)
    D["ulitsa"] = G.done()
    der = [derevo(tx, k) for k in range(6)]
    from r01 import moved

    G = []
    for y in np.arange(-190, 300, 16.0):
        for sx in (-1, 1):
            if q.random() < 0.82:
                G.append(moved(der[int(q.integers(0, 6))], T_(sx * (RW + 3.2), y + 8, 0.15) @ R_("z", q.uniform(0, 360)) @ S_(q.uniform(0.8, 1.05))))
    D["der"] = skleit([(a, np.eye(4)) for a in G])
    a = tx.done()
    gr, gp, wm, wp = night.nground()
    sk, skp = night.nightsky()
    p = night.dress(Place(a, gr, gp, sk, skp, L=(-0.62, -0.50, 0.60), fog=(44, 58, 118, 60.0, 330.0, 0.42, 60.0), GW=wm, gw=wp, hgt=60.0, dark=0.62, bias=0.10, far=2600.0))
    towers.dress(p, tx)
    p.tn = np.array([0.62, 0.66, 1.00, 1.0, 0.6])
    D["pl"] = night._N["pl"] = p
    night._N["pcar"] = [wheels.paints(c) for c in ("eef2ff", "ffc62e", "c9d4f4", "3f8f8a", "b8323f", "2c3560")]
    return D


def town(X, dy=0.0, der=True):
    D = init()
    M = T_(0, dy, 0)
    X.add(D["doma"], M).add(D["vys"]).add(D["ulitsa"], M)
    if der:
        X.add(D["der"], M)
    return D


def svet(X, y, r=1, k=0.42):
    """Тёплый свет ближних фонарей на дорогу и стены."""
    i0 = round(y / LY)
    for i in range(i0 - r, i0 + r + 1):
        for s in (-1, 1):
            X.light((s * (LX - 2.4), i * LY, LZ), "ffcc84", 30.0, k), X.light((s * (LX + 1.6), i * LY, LZ - 0.4), "ffc078", 24.0, 0.8 * k)


def potok(X, t, v0=9.0, seed=5, n=24, hole=None, eye=None, lod=34.0, ahead=230.0):
    init()
    night.flow(X, t, seed=seed, n=n, hole=hole, eye=eye, v0=v0, lod=lod, ahead=ahead)

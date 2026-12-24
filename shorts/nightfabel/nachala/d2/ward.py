"""Больничный коридор: дверь «РЕАНИМАЦИЯ», лампы гаснут одна за другой."""
from base import *

FO, HZ = 1500.0, 742.0  # фокус и линия глаз
CAM = 1.36  # глаза, м
HWID, HCEI = 1.62, 2.95  # полуширина и потолок
ZD = 5.0  # до двери
LAMPS = (2.15, 2.95, 3.75, 4.55)


def P(X, Y, Z):
    return 540 + X * FO / Z, HZ + (CAM - Y) * FO / Z


def quad(a, b, d, e):
    return poly([P(*a), P(*b), P(*d), P(*e)])


def hall(c):
    """Коридор при полном свете."""
    z0 = 1.05
    # потолок, пол, стены
    c.drawPath(quad((-HWID, HCEI, z0), (HWID, HCEI, z0), (HWID, HCEI, ZD), (-HWID, HCEI, ZD)), pt(sh=lin(0, -400, 0, P(0, HCEI, ZD)[1], ["8fc8c8", "d8f4e8"])))
    c.drawPath(quad((-HWID, 0, z0), (HWID, 0, z0), (HWID, 0, ZD), (-HWID, 0, ZD)), pt(sh=lin(0, P(0, 0, ZD)[1], 0, 1920, ["bfe6dc", "5aa8a8", "2a6a80"])))
    for g in (-1, 1):
        x = g * HWID
        c.drawPath(quad((x, 0, z0), (x, HCEI, z0), (x, HCEI, ZD), (x, 0, ZD)), pt(sh=lin(P(x, 0, 1.6)[0], 0, P(x, 0, ZD)[0], 0, ["7ab8bc", "d8f0e6"] if g < 0 else ["5a98a4", "b8dcd6"])))
        c.drawPath(quad((x, 0, z0), (x, 1.32, z0), (x, 1.32, ZD), (x, 0, ZD)), pt(sh=lin(P(x, 0, 1.6)[0], 0, P(x, 0, ZD)[0], 0, ["1f7a80", "3aa89c"] if g < 0 else ["165e6c", "2a8a88"])))
        c.drawPath(quad((x, 1.32, z0), (x, 1.37, z0), (x, 1.37, ZD), (x, 1.32, ZD)), pt("f4fff4"))
        c.drawPath(quad((x, 0.86, z0), (x, 0.94, z0), (x, 0.94, ZD), (x, 0.86, ZD)), pt("ffcf6a"))
        c.drawPath(quad((x, 0.86, z0), (x, 0.875, z0), (x, 0.875, ZD), (x, 0.86, ZD)), pt("a8642c"))
        c.drawPath(quad((x, 0, z0), (x, 0.12, z0), (x, 0.12, ZD), (x, 0, ZD)), pt("0f4252"))
        # боковая дверь с номером
        zc = 3.35
        c.drawPath(quad((x, 0, zc - 0.55), (x, 2.12, zc - 0.55), (x, 2.12, zc + 0.55), (x, 0, zc + 0.55)), pt("f4fff4"))
        c.drawPath(quad((x, 0, zc - 0.46), (x, 2.04, zc - 0.46), (x, 2.04, zc + 0.46), (x, 0, zc + 0.46)), pt("e8c89a" if g < 0 else "c8a07a"))
        c.drawPath(quad((x, 1.35, zc - 0.22), (x, 1.85, zc - 0.22), (x, 1.85, zc + 0.22), (x, 1.35, zc + 0.22)), pt("9fe0e8"))
    # плитка пола
    for i in range(1, 12):
        z = 1.05 * 1.155**i
        if z < ZD:
            a, b = P(-HWID, 0, z), P(HWID, 0, z)
            c.drawLine(*a, *b, pt("1f6a78", 0.35, 3))
    for i in range(-3, 4):
        a, b = P(i * 0.46, 0, z0), P(i * 0.46, 0, ZD)
        c.drawLine(*a, *b, pt("1f6a78", 0.30, 3))
    # лампы и их отражения
    for z in LAMPS:
        c.drawPath(quad((-0.62, HCEI - 0.01, z - 0.13), (0.62, HCEI - 0.01, z - 0.13), (0.62, HCEI - 0.01, z + 0.13), (-0.62, HCEI - 0.01, z + 0.13)), pt("ffffff"))
        c.drawPath(quad((-0.5, 0, z - 0.16), (0.5, 0, z - 0.16), (0.5, 0, z + 0.16), (-0.5, 0, z + 0.16)), pt("ffffff", 0.42, blur=7))
    # дальняя стена
    x0, y0 = P(-HWID, HCEI, ZD)
    x1, y1 = P(HWID, 0, ZD)
    c.drawRect(skia.Rect.MakeLTRB(x0, y0, x1, y1), pt(sh=lin(0, y0, 0, y1, ["e8fff0", "b8e0d6"])))
    c.drawRect(skia.Rect.MakeLTRB(x0, P(0, 1.32, ZD)[1], x1, y1), pt(sh=lin(0, y0, 0, y1, ["3aa89c", "2a8a88"])))
    c.drawRect(skia.Rect.MakeLTRB(x0, y1 - 26, x1, y1), pt("0f4252"))


def doors(c):
    """Двустворчатая дверь: м -> экран на ZD."""
    s = FO / ZD
    X = lambda x: 540 + x * s
    Y = lambda y: HZ + (CAM - y) * s
    c.drawRect(skia.Rect.MakeLTRB(X(-1.13), Y(2.23), X(1.13), Y(0)), pt("f4fff4"))
    for g in (-1, 1):
        a, b = sorted((X(g * 0.02), X(g * 1.04)))
        c.drawRect(skia.Rect.MakeLTRB(a, Y(2.13), b, Y(0)), pt(sh=lin(a, 0, b, 0, ["7fd0d0", "4aa8b0"] if g < 0 else ["5ab8bc", "2f8494"])))
        c.drawRect(skia.Rect.MakeLTRB(a, Y(0.42), b, Y(0.04)), pt(sh=lin(0, Y(0.42), 0, Y(0.04), ["eef4ff", "9aa4c8"])))
        cx = X(g * 0.53)
        c.drawPath(rr(cx - 66, Y(1.86), 132, 168, 20), pt("1f5a6a"))
        c.drawPath(rr(cx - 56, Y(1.86) + 10, 112, 148, 14), pt(sh=lin(0, Y(1.86), 0, Y(1.3), ["fffbe0", "ffe2a0"])))
        c.drawPath(poly([(cx - 30, Y(1.86) + 10), (cx + 8, Y(1.86) + 10), (cx - 28, Y(1.86) + 158), (cx - 56, Y(1.86) + 158)]), pt("ffffff", 0.55))
        c.drawPath(rr(X(g * 0.16) - 9, Y(1.16), 18, 96, 9), pt("f4f8ff"))
    c.drawRect(skia.Rect.MakeLTRB(X(0) - 4, Y(2.13), X(0) + 4, Y(0)), pt("1f5a6a"))


def sign(c, on=1.0):
    """Световая табличка над дверью."""
    y0, y1 = 336, 456
    P_ = rr(196, y0, 688, y1 - y0, 14)
    if on > 0.05:
        glow(c, 540, 396, 620, "ff3a4a", 0.55 * on)
    c.drawPath(P_, pt(cmix("5a1f3a", "f0283c", on)))
    c.drawPath(rr(206, y0 + 10, 668, y1 - y0 - 20, 8), pt(cmix("8a5a6a", "ffd0c0", on), 1, 4))
    text(c, "РЕАНИМАЦИЯ", 540, 422, 74, RUBIK(900), pt(cmix("a87a88", "ffffff", on)), 0.5, 0.03)


def corridor(c, f, L, s):
    """L — четыре лампы от ближней к дальней (1 — горит), s — табличка."""
    put(c, "hall", W, H, lambda q: (hall(q), doors(q)), 0, 0, 1.15)
    Z = [1.05, 2.55, 3.35, 4.15, ZD]
    for i in range(4):
        d = 1 - L[i]
        if d <= 0.01:
            continue
        a, b = Z[i], Z[i + 1]
        x0, y0 = P(-HWID, HCEI, a)
        x1, y1 = P(HWID, 0, a)
        u0, v0 = P(-HWID, HCEI, b)
        u1, v1 = P(HWID, 0, b)
        R = skia.Path()
        R.addRect(skia.Rect.MakeLTRB(x0 - 2, y0 - 2, x1 + 2, y1 + 2))
        if i < 3:
            R.addRect(skia.Rect.MakeLTRB(u0, v0, u1, v1))
            R.setFillType(skia.PathFillType.kEvenOdd)
        c.drawPath(R, pt("0a1240", 0.80 * d))
        z = LAMPS[i]
        c.drawPath(quad((-0.62, HCEI - 0.01, z - 0.13), (0.62, HCEI - 0.01, z - 0.13), (0.62, HCEI - 0.01, z + 0.13), (-0.62, HCEI - 0.01, z + 0.13)), pt("46608a", d))
    if L[3] < 0.99:  # в темноте светятся окна двери
        for g in (-1, 1):
            cx = 540 + g * 0.53 * FO / ZD
            glow(c, cx, HZ + (CAM - 1.58) * FO / ZD, 190, "ffd98a", 0.55 * (1 - L[3]))
            c.drawPath(rr(cx - 56, HZ + (CAM - 1.86) * FO / ZD + 10, 112, 148, 14), pt("ffe2a0", 0.75 * (1 - L[3])))
    sign(c, s)

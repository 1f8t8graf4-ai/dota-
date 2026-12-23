"""Отдельная рука героя: кисть с рукавом, как она видна в кадре «от тебя», и вещи в ней."""
from truppa import *

PENB = F_K(("4a5aa8", "26346e", "0e1638", "05081c", "d8e4ff", "4a64b0"), 1.0)
PENM = F_K(("f4f0ff", "b8bcd8", "5a6090", "1c2248", "ffffff", "9aa8dc"), 1.0)
PENG = F_K(("ffe6a0", "d8a848", "7a4e34", "2c1a20", "fffbe0", "e0a050"), 1.0)


def ONLY(q, x=0.24):
    sg = SIDE[q]
    return lambda P, n: (P[:, 0] * sg > x)


def pen(L=0.138, r=0.0052):
    """Шариковая ручка: кончик в нуле, вдоль +z, метры."""
    g = Geo()
    g.lathe([(0.00035, 0.0), (0.0007, 0.002), (0.0022, 0.0075), (r * 0.72, 0.017)], PENM, n=14)
    g.lathe([(r * 0.86, 0.017), (r, 0.024), (r, 0.060)], PENB, n=16)
    g.lathe([(r * 1.10, 0.060), (r * 1.10, 0.064)], PENG, n=16)
    g.lathe([(r, 0.064), (r * 0.98, L - 0.012)], PENB, n=16)
    g.lathe([(r * 1.08, L - 0.012), (r * 1.08, L - 0.006), (r * 0.5, L)], PENG, n=16)
    g.box((0, r * 1.45, L - 0.034), (0.0032, 0.0016, 0.046), PENG)
    return g.done()


def tip(man, q, f):
    """Кончик пальца f в последней позе."""
    i = BONES[f"finger{f}-3.{q}"]
    return man.G[i] @ man.sk.t[i] + man.O[i]


def joint(man, q, f, j):
    i = BONES[f"finger{f}-{j}.{q}"]
    return man.G[i] @ man.sk.h[i] + man.O[i]


def frameM(d, up, o):
    """Матрица: +z вещи вдоль d, +y к up, начало в o."""
    d = unit(d)
    y = np.asarray(up, "f8") - d * (np.asarray(up, "f8") @ d)
    y = unit(y)
    A = np.eye(4)
    A[:3, 0], A[:3, 1], A[:3, 2], A[:3, 3] = np.cross(y, d), y, d, o
    return A

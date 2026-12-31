"""Деньги в сумке, второй заход (30.12): пачки свалены внутрь ниже молнии, каждая лежит на том, что под ней, и живёт отдельно —
на ямке подлетает и падает на своё место, на повороте всю кучу тащит вбок. Одинокой пачки, приставленной сверху, больше нет. Бирка — как настоящая багажная, 15 см.
  DV.update(t=миг, ud=[(миг удара, сила)], bok=сдвиг вбок −1…1)  — перед кадром; иначе лежат спокойно."""
import math
from math import sin, cos, pi, exp
import numpy as np
import salon11 as Sa, dengi as DG, sumka as SU
from salon11 import *

VP = DG.BH * Sa.KP * 1.10
DV = dict(t=None, ud=(), bok=0.0, drozh=0.0)
N_NIZ = 2


def ryady():
    """31.12, заново: сумка набита ровно. Пачки лежат рядами, торцом к тебе, вровень с молнией; ничего не торчит и не лежит на ручке.
    Андрей: «почему у тебя деньги летают». Нижние слои — одним куском, верхние живут отдельно (сыпь) и только вздрагивают на ямках."""
    q = np.random.default_rng(41)
    KP = Sa.KP
    a, b = 2 * DG.BA * KP, 2 * DG.BB * KP
    SH = b + 0.0022
    n = 5  # сколько пачек в ряд по длине сумки
    top = 0.152  # верх денег: чуть ниже молнии по концам и вровень с ней посередине
    L, R_l = [], []
    for sl in range(4):
        for i in range(n):
            x = (i - (n - 1) / 2) * SH
            niz = 0.006 * (abs(x) / 0.17) ** 2 + (0.0035 if (i * 7 + sl) % 3 == 0 else 0.0)  # ряды осели чуть по-разному
            for j in (-1, 1) if a < 0.125 else (0,):
                M = T_(x + q.uniform(-0.0008, 0.0008), j * (a / 2 + 0.001) + 0.004 + q.uniform(-0.004, 0.004), top - niz - VP * (sl + 1)) @ R_("z", 90 + q.uniform(-1.6, 1.6) + 180 * int(q.integers(2))) @ S_(KP)
                if sl < 1:
                    R_l.append((M, (i + j) % 3, M[2, 3]))
                else:
                    L.append((M, i + sl))
    for x, y, k, rz in ((-0.098, 0.062, 0, 1.2), (0.092, 0.058, 0, -1.8), (-0.090, 0.127, -0.7, -0.8), (0.096, 0.126, -0.7, 1.0), (-0.012, 0.078, 1, 2.6)):  # к спинке выше на пачку: лежат поперёк, плашмя, друг на друге
        M = T_(x, y, top + 0.0006 + (VP + 0.0004) * k) @ R_("z", rz + 180 * (int(k > 0) + int(x > 0))) @ S_(KP)
        R_l.append((M, 1 if k > 0 else 0, M[2, 3] + 0.012))
    Sa._K["сыпь"] = R_l
    Sa._K["верх"] = R_l[-1][0]
    Sa._K["бирка_м"] = T_(0.030, -0.1560, 0.2480) @ R_("y", -4) @ R_("x", 80) @ S_(0.60)
    return L


Sa.ryady = ryady


def pryzhok(n, v, g=9.8, otsk=0.34):
    """Высота предмета через n секунд после толчка: подлетел, упал, раз-другой отскочил."""
    z = 0.0
    while n > 0 and v > 0.05:
        T = 2 * v / g
        if n < T:
            return v * n - g * n * n / 2
        n, v = n - T, v * otsk
    return 0.0


def _sdvig(i, h, m):
    """Насколько пачка i отошла от своего места прямо сейчас."""
    t = DV["t"]
    if t is None:
        return np.eye(4)
    q = np.random.default_rng(100 + i)
    k = (h - 0.125) / 0.060  # выше лежит — свободнее
    z, a1, a2 = 0.0, 0.0, 0.0
    for u, s in DV["ud"]:
        n = t - u - q.uniform(0, 0.03)
        if n <= 0:
            continue
        d = pryzhok(n, 0.55 * s * (0.25 + 0.75 * cl(k)) * q.uniform(0.75, 1.10))
        z, a1, a2 = max(z, d), a1 + 160 * d * q.uniform(-1, 1), a2 + 200 * d * q.uniform(-1, 1)
    dr = DV["drozh"] * (0.3 + 0.7 * cl(k))
    z += 0.0016 * dr * abs(sin(t * q.uniform(38, 56) + i))
    a2 += 1.1 * dr * sin(t * q.uniform(34, 50) + 2 * i)
    dx = DV["bok"] * (0.002 + 0.010 * cl(k)) * q.uniform(0.7, 1.2)
    return T_(dx, 0.35 * abs(dx) * q.uniform(-1, 1), z - 0.10 * abs(dx)) @ T_(*m[:3, 3]) @ R_("x", a1) @ R_("y", a2 + 60 * dx) @ T_(*(-m[:3, 3]))


def sumka(X, M, birka=True, skok=0.0, pach=None, sq=1.0):
    """Прежняя сумка, верхние пачки — каждая сама по себе."""
    D = Sa.init()
    M = M @ S_(2 - sq, 2 - sq, sq) if sq != 1 else M
    X.add(D["сумка"], M), X.add(D["деньги"], M)
    for i, (m, v, h) in enumerate(D["сыпь"]):
        X.add(D["пачка"][v], M @ T_(0, 0, skok) @ _sdvig(i, h, m) @ m)
    if birka is not False:
        X.add(D["бирка"], M @ D["бирка_м"] @ (birka if isinstance(birka, np.ndarray) else np.eye(4)))
    X.add(D["ярлык"], M)
    if pach is not None:
        X.add(D["пачка"][1], pach)


Sa.sumka = sumka

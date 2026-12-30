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
    """Снизу ровные слои, их почти не видно; сверху 26 пачек, брошенных как попало. Возвращает нижние, верхние — отдельно в Sa._K["сыпь"]."""
    q = np.random.default_rng(41)
    KP = Sa.KP
    top = 0.108  # верх ровных слоёв: край сумки посередине на 0,146, по концам на 0,208
    L = []
    for sl in range(N_NIZ):
        for i in range(5):
            x = (i - 2) * (2 * DG.BB * KP + 0.0016) + q.uniform(-0.001, 0.001)
            L.append((T_(x, q.uniform(-0.004, 0.004), top - VP * (sl + 1)) @ R_("z", 90 + q.uniform(-1.5, 1.5)) @ S_(KP), i + sl))
    K = Sa.Kucha_(top)
    a, b = DG.BA * KP, DG.BB * KP
    R_l = []
    for i in range(26):
        l = None
        for _ in range(110):
            x, y, rz = q.uniform(-0.20, 0.20), q.uniform(-0.09, 0.09), q.normal(90, 34) if i % 3 else q.uniform(0, 180)
            r = K.proba(x, y, rz, a, b, mak=0.62)
            if r is None:
                continue
            n = r[0] + 0.018 * (x / 0.17) ** 2 + 0.010 * (y / 0.075) ** 2 + q.uniform(0, 0.010)
            if l is None or n < l[0]:
                l = (n, x, y, rz)
        if l:
            M = K.polozhi(*l[1:], a, b, VP)
            R_l.append((M @ R_("z", 180 * int(q.integers(2))) @ S_(KP), i % 3, M[2, 3]))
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
    k = (h - 0.108) / 0.060  # выше лежит — свободнее
    z, a1, a2 = 0.0, 0.0, 0.0
    for u, s in DV["ud"]:
        n = t - u - q.uniform(0, 0.03)
        if n <= 0:
            continue
        d = pryzhok(n, s * (0.25 + 0.75 * cl(k)) * q.uniform(0.65, 1.15))
        z, a1, a2 = max(z, d), a1 + 420 * d * q.uniform(-1, 1), a2 + 520 * d * q.uniform(-1, 1)
    dr = DV["drozh"] * (0.3 + 0.7 * cl(k))
    z += 0.0016 * dr * abs(sin(t * q.uniform(38, 56) + i))
    a2 += 1.1 * dr * sin(t * q.uniform(34, 50) + 2 * i)
    dx = DV["bok"] * (0.006 + 0.030 * cl(k)) * q.uniform(0.7, 1.2)
    return T_(dx, 0.35 * abs(dx) * q.uniform(-1, 1), z - 0.10 * abs(dx)) @ T_(*m[:3, 3]) @ R_("x", a1) @ R_("y", a2 + 160 * dx) @ T_(*(-m[:3, 3]))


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

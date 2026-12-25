"""45,3–49,5 с: вместо куклы — сам Миша Вуду. Выскакивает из-за стойки, говорит с тобой, на «Миша Вуду» очки падают на нос; потом его укачивает вместе с клубом, и он ныряет под стойку, а очки остаются.

Клуб, вывеска, стакан и свет — из ../d7/t06.py; Миша — obyom/lica3.py, движение — obyom/klip_misha.py.
"""
import t06 as q
from t06 import *
from sprayt import sprayt

P0, KM = np.array([0.0, 4.4, -19.7]), 20.0  # где стоит Миша и сколько единиц сцены в метре
FOV = 28  # у куклы было 45: человека снимаем длиннее, чтобы не гнуло лицо
VYV = T_(0, 4.6, 11.55) @ S_(0.72)


class Sdvig:
    """Поставить вещь прежней сцены в другое место."""

    def __init__(s, X, d):
        s.X, s.d = X, np.asarray(d, "f8")

    def add(s, g, M=None, **k):
        s.X.add(g, T_(*s.d) @ (np.eye(4) if M is None else M), **k)
        return s

    def ball(s, m, p, r, c=None):
        s.X.ball(m, tuple(np.asarray(p, "f8") + s.d), r, *(() if c is None else (tuple(np.asarray(c, "f8") + s.d),)))


def stoyka():
    """Стойка уже прежней: за ней помещается человек."""
    clubpl(), q.bottle7()
    if "barn" not in q._D:
        g = Geo()
        g.box((0, -3.2, -0.55), (70, 8.4, 1.2), BART, ch=0.15)
        g.box((0, -7.3, 0.05), (70, 0.22, 0.12), BARE)
        g.box((0, 0.88, 0.10), (70, 0.24, 0.20), BARC)
        g.box((0, -1.6, -8.0), (70, 5.0, 13.6), BOXB)
        for i in range(-9, 10):
            g.box((3.4 * i, -4.25, -7.5), (0.22, 0.12, 11.0), BARC if i % 2 else BARE)
        q._D["barn"] = q._D["bar"] = g.done()


def butylka(X):
    """Шампанское в ведёрке с края стойки — то самое, что открыли кадром раньше."""
    B = T_(-4.15, -1.5, 0) @ S_(0.52)
    X.add(q._D["ice"], B).add(q._D["btl"], B @ T_(0.25, -0.1, 2.5) @ R_("y", 9) @ R_("x", 2) @ R_("z", 30))


def s2(t):
    stoyka()
    X = Heap()
    neon(X, t, lit_(t, NEON), None, VYV)
    butylka(X)
    X.light((-6, -10, 13), "ffe0c8", 26.0, 1.0, (0.40, 0.62, -0.68), 0.45)
    X.light((8, 2, 7), "5cc8ff", 16.0, 1.0)
    X.light((-8, 3, 6), "ff5cc0", 16.0, 0.8)
    u = io_(t, T2 + 0.10, NEON + 0.15)
    E, A = vlerp((2.6, -15.4, 5.8), (-1.5, -16.4, 5.7), u), vlerp((0.3, 0, 4.7), (0.0, 0.5, 6.0), u)
    zal, vesh = club(t, X, (E, A, FOV, mix(-4.0, 2.0, u)), ((0, 1.0, 6.5), 11.0), 92, ball=(-24.0, 70.0, 40.0, 10.0))
    return [zal, sprayt("misha", t, T2, ("6c3cc0", 0.05), svet=[("ff5cc8", 0.42 if lit_(t, NEON) else 0.0, (540, 330), 820)]), vesh]


def s3(t):
    """Клуб качается вместе с Мишей, в конце взгляд вниз — на очки на стойке."""
    stoyka()
    X = Heap()
    n, m = t - T3, t - FALL
    fl = int(t * 15) % 4 != 0 if t < FALL else 0.10 < m < 0.16
    neon(X, t, fl, "g", VYV)
    q.tumbler(Sdvig(X, (-1.75, -0.9, 0)), t)
    X.light((-6, -10, 13), "d8ffc0", 26.0, 0.95, (0.40, 0.62, -0.68), 0.45)
    X.light((8, 2, 7), "7cff9c", 16.0, 0.9)
    X.light((-8, 3, 6), "b05cff", 16.0, 0.8)
    f, u = io_(t, FALL - 0.20, FALL + 0.24), io_(t, T3, FALL)
    sh = shake(t, [(FALL - 0.02, 0.10, 5.0)])
    E, A = np.array([-2.4 + 1.8 * u + 0.5 * f, -14.6 + 0.6 * u + 1.0 * f, 6.8 - 0.6 * u + 1.2 * f]), np.array([-0.05, 0.6, 5.5 - 3.7 * f])
    zal, vesh = club(t, X, (E + sh, A + sh * 0.6, FOV, 8.0 * sin(n * 3.4) * (1 - 0.9 * f)), ((0, 0, 5.0), 11.0), 93, ball=(26.0, 66.0, 34.0, 12.0), soft=9.0)
    return [zal, sprayt("misha", t, T2, ("3c6cc0", 0.05), svet=[("7cff9c", 0.30 * fl, (540, 260), 820)]), vesh, sprayt("ochki", t, T2)]


SHOTS, DUR, top, TITLES = [(s2, T2, None), (s3, T3, None)], T4, (lambda c, t: None), []

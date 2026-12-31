"""Время позы, 31.12. Человек собирается раз на кадр фильма, а не раз на 1/30 растянутого времени сцены.
Раньше кадр растягивали под голос (po(кадр, карта)), а поза округлялась уже после растяжки: при растяжке 0,68 тело двигалось
два кадра из трёх, камера — каждый кадр, и герой дёргался. Теперь vid14.scena кладёт сюда, насколько миг выдержки отстоит
от начала кадра, po переводит это в своё время, а tq_ возвращает время позы для этого кадра."""
import math

D = [None]  # сдвиг мига от начала кадра, в том времени, в котором сейчас живёт сцена; None — сцена его не дала
BYSTR = [False]  # быстрое место: поза своя у каждого мига выдержки


def nachalo(T):
    """Начало кадра фильма, в который попал миг T."""
    return math.floor(T * 30 + 1e-6) / 30


def tq_(t):
    if BYSTR[0]:
        return t
    return nachalo(t) if D[0] is None else round(t - D[0], 7)


def po(f, K):
    """Кадр в растянутом времени: K — новое время → старое."""

    def g(t):
        d = D[0]
        if d is not None:
            D[0] = K(t) - K(t - d)
        try:
            return f(K(t))
        finally:
            D[0] = d

    g.build, g.__name__ = f.build, getattr(f, "__name__", "k")
    return g


def karta(P, sg=0.0):
    """Ломаная: P — [(новое время, время в старой сцене), …]. sg — на сколько секунд сгладить изломы скорости: без этого
    на каждом слове герой то ускорялся, то вставал."""
    import numpy as np

    a, b = np.array(P, "f8").T
    if not sg:
        return lambda t: float(np.interp(t, a, b)) if t <= a[-1] else float(b[-1] + (t - a[-1]))
    n0, n1 = (b[1] - b[0]) / (a[1] - a[0]), (b[-1] - b[-2]) / (a[-1] - a[-2])
    lom = lambda t: np.where(t < a[0], b[0] + (t - a[0]) * n0, np.where(t > a[-1], b[-1] + (t - a[-1]) * n1, np.interp(t, a, b)))
    x = np.arange(a[0], a[-1] + 0.6, 0.005)
    u = np.linspace(-2.5, 2.5, 41)
    w = np.exp(-u * u / 2)
    y = (lom(x[:, None] + u[None] * sg) * (w / w.sum())).sum(1)
    return lambda t: float(np.interp(t, x, y))

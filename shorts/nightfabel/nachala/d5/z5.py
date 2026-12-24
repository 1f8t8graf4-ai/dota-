"""Кадры 5 и 6: «Москва, 2012» и башня банка. Улица, надпись и башня — из ../d3, камера и свет заново."""
import towers
from lib import *


def _gold(tx, old=towers.drawings):  # золото светлее, без желтизны
    old(tx)
    tx.add("goldg", 4, 40, lambda c: c.drawRect(skia.Rect.MakeLTRB(-1, -1, 5, 41), pt(sh=lin(0, 0, 0, 40, ["ffffff", "fff8e2", "ffe7ac", "ffd07a"], [0, 0.35, 0.72, 1]))), 12)


towers.drawings, towers.NUMF = _gold, lum("ffe9b8", 0.42, tex=1)
import mixkit
from mixkit import *
import mb

Q = mb.Q
T4, T5, T6 = mb.T4, mb.T5, Q["из"]


def msk(t):
    """Машина уходит от зрителя вплотную, камера поднимается и открывает проспект с надписью."""
    X = Heap()
    d = town(X)
    u = t - T4
    y = 14 + 15.5 * u
    drive(X, 0.0, y, roll=16 * u / 0.365 * 57.3, brake=0.85, squat=-1.0 * (1 - io_(u, 0, 0.8)))
    X.add(mb.gantry())
    WM = {towers.NUMF: mb.WHTF, towers.NUMS: mb.WHTS}
    for i, (s, x, k) in enumerate(mb.TX_["let"]):
        on = t > T4 + 0.02 + i * 0.075
        X.add(s, T_(x, mb.YS - 0.9, 15.6) @ S_(k), WM if on else {towers.NUMF: towers.SPAN, towers.NUMS: towers.SPAN})
    for i, (s, x) in enumerate(mb.TX_["num"]):
        k = pop(t, (Q["две"] if i < 2 else Q["двенадцатый"]) + 0.06 * (i % 2), 0.34)
        if k > 0:
            X.add(s, T_(x, mb.YS - 0.8, 8.6 + 5.4 * (1 - k)))
    lamplight(X, y + 8, 1)
    X.light((0, mb.YS - 6, 14), "ffe2b0", 60.0, 0.55 * io_(u, 0.02, 0.5))
    night.flow(X, t, seed=21, n=36, v0=9.0, hole=(0, y, 400), eye=(0, y), y0=0, ahead=250)
    r = io_(t, Q["двенадцатый"] + 0.45, Q["тебе"] + 0.35)
    ks = [(0.0, (1.30, -4.70, 0.52), (0.15, 9.0, 1.30), 62), (0.45, (0.85, -6.00, 0.78), (0.0, 16.0, 2.30), 57), (1.25, (0.0, -8.40, 1.75), (0.0, 16.0, 3.65), 53), (2.6, (-0.25, -8.80, 1.95), (0.0, 16.0, 4.0), 52)]
    E = key(u, [(a, b) for a, b, _, _ in ks]) + [0, y, 3.2 * r]
    a = key(u, [(a, c) for a, _, c, _ in ks]) + [0, y, 9.0 * r]
    f = key1(u, [(a, f) for a, _, _, f in ks]) + 6 * r
    s = shake(t, [(T4, 0.022, 6)]) + 0.004 * np.array([sin(t * 41), 0, sin(t * 53 + 1)]) * (1 - io_(u, 0.4, 1.4))

    def over(c, view, z):
        k = 1 - io_(u, 0.2, 1.2)
        for sx, sd in ((-1, 2), (1, 3)):
            spray(c, view, z, t, (sx * 0.84, y - 1.70, 0.03), (0.35 * sx, -1, 0), n=int(130 + 110 * k), seed=sd, sp=4.4 + 1.4 * k, life=0.38, a=0.62)
        rain(c, view, z, t, v=(0, 15, 0), n=520, seed=1)
        if k > 0:  # вода из-под колёс попадает на объектив
            q = rnd(91).random((26, 4))
            for a_, b_, r_, w_ in q:
                g = cl(1 - (u - 0.05 - 0.4 * w_) / 0.55) * (u > 0.05 + 0.4 * w_)
                if g > 0:
                    c.drawPath(ell(1080 * a_, 1920 * b_ + 60 * (1 - g), 7 + 26 * r_**2, 9 + 34 * r_**2), pt("dcebff", 0.30 * g, blur=3))

    return d["pl"], X, (E + s, a + s * 0.4, f, 1.6 * sin(u * 1.8)), ((0, y + 22, 4), 40.0), None, over


def bash(t):
    """Башня банка: как в ../d3/mb.py, но «В ГОД» зажигается раньше, чтобы его успели прочитать до наезда."""
    pl, X0_, cam, sd, lamp, over = mb.s5(t)
    if not Q["евро"] - 0.1 < t < Q["год"] + 0.4:
        return pl, X0_, cam, sd, lamp, over
    a = towers.tower
    towers.tower = mb.B.tower = lambda X, tx, k2, k9, k5, kg, name=1.0: a(X, tx, k2, k9, k5, pop(t, Q["евро"] + 0.16, 0.24), name)
    try:
        return mb.s5(t)
    finally:
        towers.tower = mb.B.tower = a


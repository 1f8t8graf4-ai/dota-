"""Стенд новых вещей: каждый кадр — своя секунда."""
from obsch14 import *
import s10n as N, bolnitsa14, bolnitsa11 as BO, s10, lico16


def init():
    s10.init(), N.init_nogi()


def k1(t):
    init()
    return N.sharik(t, 0.0, 1.93)


def k2(t):
    init()
    return N.mytyo(t, 2.0, 2.87, 3.64, s10)


def k3(t):
    init()
    return N.vhod(t, 4.0, 5.98)


for f_ in (k1, k2, k3):
    f_.build = init
DUR, SHOTS, TITLES = 6.0, [(k1, 0.0, None), (k2, 2.0, None), (k3, 4.0, None)], []
top = lambda c, t: None

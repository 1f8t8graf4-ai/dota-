"""Стенд: как руки держат прутья (угол кисти вокруг прута)."""
import numpy as np, hvat15 as H15, s23_kadry as SK
from math import sin, cos, radians
UG = (0, 25, -25, -50)

def kadr(t):
    i = int(t)
    for sd in (1, -1):
        h_, a = H15.H("прут б", sd), radians(UG[i])
        SK._K["прут16", sd] = h_.na(H15.Kp(h_, (0, 0, 0), (0, 0, 1), (sin(a) * sd, cos(a), 0.0)))
    return SK.ot2(9.1, 8.6, 10.2)

kadr.build = getattr(SK, "init", None)
SHOTS, DUR, TITLES = [(kadr, 0.0, None)], 4.0, []
top = lambda c, t: None

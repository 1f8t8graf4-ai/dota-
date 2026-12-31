"""Стенд хватов hvat15: каждая секунда — свой хват, половина секунды — вид с другой стороны. HV='нос,бирка' — какие показывать."""
import os
from obsch14 import *
import otdel23 as OT
import hvat15 as HV
import iphone14 as IP, bolnitsa11 as BO

IM = [q for q in os.environ.get("HV", "нос").split(",") if q]
SER = mat2("c8ccd8", "8c90a4", "50546c", "24263c", "ffffff", "6c7088", hard=0, hiw=0.2, line=0.25)
DUR = max(1.0, 1.0 * len(IM))
TITLES = []
_V = {}


def init():
    if "и" in _V:
        return
    OT.init() if hasattr(OT, "init") else None
    BO.init()
    _V["и"] = 1


def vesh(imya):
    if imya not in _V:
        g = Geo()
        d = HV.ZAK[imya].get("vid", ("шар", 0.025))
        if d[0] == "шар":
            g.lathe([(d[1] * sin(a), -d[1] * cos(a)) for a in np.linspace(0, pi, 40)], BO.NOSM, None, 48, 60)
        elif d[0] == "короб":
            rbox(g, (0, d[4], 0), tuple(d[1:4]), min(d[1:4]) * 0.2, SER, n=2)
        elif d[0] == "столб":
            g.lathe([(0, d[2]), (d[1], d[2]), (d[1], d[3]), (0, d[3])], SER, None, 48, 60)
        elif d[0] == "труба":
            g.tube([np.array(p) for p in d[2]], d[1], SER, 24)
        _V[imya] = g.done()
    return _V[imya]


def k(t):
    init()
    i = min(int(t), len(IM) - 1)
    n = t - i
    imya = IM[i]
    O = np.array([0.0, 0.0, 1.30])
    storona = 0 if n < 0.33 else 1 if n < 0.66 else 2
    h = HV.H(imya, -1)
    # вид 0 — ладонь к нам, 1 — тыл к нам, 2 — сбоку от большого; пальцы вверх
    b = np.array([(0.05, 0.99, 0.10), (0.05, -0.99, 0.12), (0.98, 0.10, 0.12)][storona], "f8")
    f = un(np.array([0.0, 0.0, 1.0]) - un(b) * un(b)[2])
    b = un(b - f * (b @ f))
    Rm = np.stack([np.cross(f, b), f, b], 1)  # оси кисти в мире
    M = np.eye(4)
    M[:3, :3] = Rm @ h.R.T
    M[:3, 3] = O
    m = pov(O + np.array([0.25, -0.30, 0.25]))
    X = Kucha()
    h.ruka(m, M, (0.6, 0.2, -0.8))
    m.v_scenu(X)
    X.add(vesh(imya), M)
    X.light((-0.5, -0.8, 1.9), "fff0dc", 1.4, 0.9), X.light((0.6, -0.4, 1.0), "7ca4ff", 1.0, 0.4)
    v = (O + np.array([0.0, -0.62, 0.05]), O + np.array([0.0, 0.0, -0.035]), 15.0, 0.0)
    kino.look(vin=0.1, con=0.10, sat=1.0, bloom=0.05)

    def fon(c):
        c.drawRect(skia.Rect.MakeWH(1080, 1920), pt(sh=lin(0, 0, 0, 1920, [C("4c5478"), C("262c48")])))

    return [fon, v_sloy(OT._O["pl"], X, v, (tuple(O), 0.4), ("стенд", imya, storona), L=(-0.4, -0.7, 0.6))]


k.build = init
SHOTS = [(k, 0.0, None)]


def top(c, t):
    pass

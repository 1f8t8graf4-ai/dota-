"""«Но там голые стены и очередь таких же владельцев»: полотно «Скоро открытие» срывается — за ним пустой бетон;
на тросе через зал висят одинаковые ключи, твой — сорок восьмой."""
from forma import *
import kino, goly11 as G11, shef11 as Q
from goly11 import KP, KD, KS, NK

T0 = at("Но там") - 0.05
REL = at("голые") - 0.10
T2 = at("очередь таких") - 0.02
OCH = at("очередь таких")
VLA = at("владельцев. Всю")
DUR = at("Всю ночь") - 0.05


def baza_(X, t, tolk=0.0):
    D = G11.init()
    X.add(D["зал"]).add(D["мусор"])
    G11.lampochki(X, t, 1.0, tolk)
    X.light((-4.4, 2.4, 1.95), "ffe4b0", 18.0, 0.9, unit(np.array([0.42, 0.86, 0.12])), 0.35)
    X.light((0, -4.0, 6.0), "ffd8b8", 20.0, 0.22)
    return D


def s1(t):
    X = Heap()
    k = 0 if t < REL else 0.05 * exp(-(t - REL) * 1.6)
    D = baza_(X, t, k)
    if t < REL + 1.1:
        X.add(G11.polotno(D["tx"], t, REL))
        for x in (-3.6, 3.6):  # подсветка полотна снизу
            X.light((x, -2.6, 0.5), "ffe8d0", 17.0, 1.25, unit(np.array([-0.10 * x, 6.0, 4.4])), 0.30)
    a = cl((t - T0) / (T2 - T0))
    E, A = vlerp((0.5, -7.5, 2.4), (0.2, -5.6, 2.2), a), vlerp((0.0, 3.4, 4.3), (0.6, 20.0, 4.6), io_(t, REL + 0.05, REL + 0.8))
    v = (np.asarray(E) + shake(t, [(REL + 0.55, 0.05, 6.0)]), np.asarray(A), 58, mix(-1.5, 0, a))
    kino.look(vin=0.34, con=0.16, sat=1.06, bloom=0.16)

    ray = G11.luchi(v, io_(t, REL + 0.25, REL + 0.6))

    def pyl(c, w, k_, *_):  # пыль поднимается, когда полотно ложится
        n = t - REL - 0.42
        if t > REL + 0.25:
            ray(c)
        if n <= 0:
            return
        c.save(), c.scale(1 / k_, 1 / k_)
        q = rnd(5)
        for i in range(260):
            x, z, y = q.uniform(-8, 8), q.uniform(0.1, 1.0), q.uniform(1.5, 4.5)
            d = w.R @ (np.array([x + q.normal(0, 0.8) * n, y - 1.6 * n * q.random(), z + q.uniform(0.3, 2.6) * n]) - w.E)
            if d[2] > 0.5:
                c.drawCircle(float(w.W / 2 + w.F * d[0] / d[2]), float(w.H / 2 - w.F * d[1] / d[2]), q.uniform(0.8, 2.4), pt("fff0d8", 0.55 * max(0, 1 - n / 1.2)))
        c.restore()

    return D["pl"], X, v, ((0, 9.0, 4.0), 21.0), None, pyl


def visit(X, D, i, t, sw, s):
    """Ключ № NK−i на тросе в точке s."""
    P = KP + KD * s
    M = T_(*P) @ R_("z", -6) @ T_(0, 0, 0.0052) @ S_(1.95) @ R_("y", sw)
    X.add(D["кц"], M @ R_("z", 62))
    X.add(D["кл"], M @ T_(0.016, 0.006, -0.026) @ R_("y", -2 - 0.5 * sw) @ R_("z", 24))
    X.add(D["в", i], M @ T_(-0.005, -0.006, -0.0315) @ R_("y", -0.3 * sw) @ R_("z", 3 * sin(i * 2.3)))


SI = np.array([KD[1], -KD[0], 0.0])  # поперёк троса, вправо
NEW = VLA - 0.10  # твой ключ въезжает последним


PR = 2.5  # сколько метров ряда проезжаем: длиннее, и вывески сливаются в полосы


def s2(t):
    """Камера пятится вдоль ряда: владелец № 30, 40, 47… и твой, сорок восьмой, въезжает и толкает всю очередь."""
    X = Heap()
    D = baza_(X, t)
    G11.tros(X)
    q = rnd(31)
    e = io_(t, T2 - 0.12, NEW - 0.05)
    s0 = mix(PR, 0.0, e)
    vel = (mix(PR, 0.0, io_(t + 0.02, T2 - 0.12, NEW - 0.05)) - s0) / 0.02
    for i in range(NK):
        a0, ph = q.uniform(1.5, 3.5), q.uniform(0, 6)
        s = KS * i
        sw = a0 * sin(t * 4.4 + ph) + 9 * exp(-0.9 * abs(s - s0 - 0.3)) * sin(t * 15 + 0.7 * i) * min(1, abs(vel) / 2)
        n = t - NEW - 0.012 * i
        if i and n > 0:
            sw += 17 * exp(-0.05 * i) * exp(-n * 3.4) * sin(n * 13)
            s += 0.05 * exp(-0.12 * i) * (1 - exp(-n * 14)) + 0.02 * exp(-0.12 * i) * exp(-n * 7) * sin(n * 24)
        if i == 0:
            n = t - NEW
            if n < 0:
                k = cl((n + 0.24) / 0.24)
                if k <= 0:
                    continue
                s -= 0.9 * (1 - k) ** 1.2
                sw = 26 * k ** 0.6
            else:
                sw += 24 * exp(-n * 3.0) * cos(n * 10.5)
        visit(X, D, i, t, sw, s)
    B = KP + KD * s0 + np.array([0, 0, -0.095])
    n = max(0.0, t - NEW)
    E = B + np.array([0.02, -mix(0.50, 0.43, cl(n / 0.6)), mix(0.03, 0.045, e)])
    r = rad_(mix(13.0, 7.5, e))
    A = E + np.array([sin(r), cos(r), mix(-0.10, -0.075, e)])
    X.light(tuple(E + np.array([-0.35, -0.15, 0.50])), "ffe6c0", 3.0, 0.8)
    kino.look(vin=0.36, con=0.16, sat=1.08, bloom=0.16)
    kino.dof(0.75, 3.2, 7.0, 0.04, 0.25, 6.0)
    v = (E + shake(t, [(NEW, 0.004, 8.0)]), A, 47, mix(-1.5, 0.0, e))
    ray = G11.luchi(v, 0.8)
    return D["pl"], X, v, (tuple(B + KD * 1.0 + np.array([0, 0, -0.2])), 3.0), None, lambda c, *_: ray(c)


s1.build = s2.build = G11.init
SHOTS = [(s1, T0, None), (s2, T2, ("рывок", 34, 0, 0.11))]
import baza

TITLES = [(q, min(e, DUR)) for q, e in baza.TITLES if T0 - 0.1 < q[0][1] < DUR - 0.1]
top = lambda c, t: None

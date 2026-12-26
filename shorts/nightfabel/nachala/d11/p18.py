"""«А он уже решил, что вы с Мишей заодно: «Ты меня в это втянул!»
Доска Вадима: красная нить сама бежит от снимка Миши к тебе и натягивается; потом его ладони на мокром стекле."""
from forma import *
import kino, doska11 as D11
import t10p as P10
from go import Far, Near
import go

T0 = at("А он уже") - 0.05
S0 = at("решил, что") - 0.10  # нить пошла
S1 = at("Мишей заодно") + 0.02  # дошла до твоей кнопки
Z1 = at("заодно: «Ты") + 0.03  # бумажка приколота
T1 = at("«Ты меня") - 0.05
DUR = at("Его деньги") - 0.05
PM, PT = np.array(D11.PM), np.array(D11.PT)


def init():
    D11.init()


def niti(t):
    """Живая нить: конец летит по дуге, наматывается на кнопку, струна дрожит и затихает."""
    g = Geo()
    u = io_(t, S0, S1)
    n = t - S1
    y0 = -0.023
    a = np.array([PM[0], y0, PM[1]])
    b = np.array([PT[0], y0, PT[1]])
    tip = a + (b - a) * u + np.array([0, -0.060 * sin(pi * u), 0.055 * sin(pi * u)])
    s = np.linspace(0, 1, 60)
    P = a + (tip - a) * s[:, None]
    tug = io_(n, 0.0, 0.16)
    prov = 0.050 * (1 - tug) * min(1.0, u * 1.6)
    P[:, 2] -= prov * 4 * s * (1 - s)
    if n < 0:
        w = 0.010 * u * (1 - 0.3 * u)
        P[:, 2] += w * np.sin(17 * s - 34 * (t - S0)) * s
        P[:, 1] += 0.5 * w * np.cos(13 * s - 30 * (t - S0)) * s
    else:
        P[:, 2] += 0.0085 * exp(-6.5 * n) * sin(52 * n) * np.sin(pi * s) * tug
    D11.nit(g, P)
    if n > 0:
        k = cl(n / 0.16)
        D11.petlya(g, PT[0], PT[1], y=0.022, vit=max(0.4, 2.0 * k))
        h = np.linspace(0, 1, 14)  # хвостик свисает
        q = 0.012 * exp(-5 * n) * sin(20 * n)
        D11.nit(g, np.stack([PT[0] + 0.004 + 0.018 * h + q * h, -0.024 - 0.004 * h, PT[1] - 0.052 * h * k], 1))
    D11.petlya(g, *PM)
    return g.done()


def s1(t):
    D = D11.init()
    X = Heap()
    n = t - S1
    ryv = exp(-5.5 * n) * sin(26 * n) if n > 0 else 0.0
    X.add(D["доска"]).add(D["листы"]).add(D["нити"])
    pr = 1.6 * io_(n, 0, 0.14) if n > 0 else 0.0
    X.add(D["миша"], T_(PM[0], 0, PM[1]) @ R_("y", 3.5 + 0.6 * sin(t * 1.7) - pr - 2.2 * ryv))
    X.add(D["ты"], T_(PT[0], 0, PT[1]) @ R_("y", -3.0 + pr + 2.6 * ryv))
    if t > S0:
        X.add(niti(t))
    z = t - Z1
    if z > -0.20:  # бумажка прилетает на середину нити
        f = cl(-z / 0.20)
        M = T_(0.0 + 0.10 * f, -0.020 - 0.62 * f**1.3, 1.690 + 0.16 * f) @ R_("y", 2.0 + 26 * f + (2.0 * exp(-7 * z) * sin(24 * z) if z > 0 else 0)) @ R_("x", -38 * f)
        X.add(D["заодно"], M)
        g = Geo()
        kn = cl(-(z - 0.05) / 0.12)
        D11.bulavka(g, 0.0, 1.727, "ж", y=0.026, vyl=0.45 * kn**1.4)
        X.add(g.done())
    k0 = cl((t - T0) / (S0 - T0))
    k1 = io_(t, S0 + 0.02, S1 + 0.06)
    k2 = io_(t, S1 + 0.05, Z1 + 0.12)
    kd_ = cl((t - Z1) / (T1 - Z1))
    E = vlerp((-0.300 + 0.020 * k0, -0.500 + 0.022 * k0, 1.585), (0.055, -0.500, 1.600), k1)
    A = vlerp((-0.170, 0, 1.655), (0.150, 0, 1.640), k1)
    E, A = vlerp(E, (0.030 - 0.02 * kd_, -0.755 + 0.030 * kd_, 1.565), k2), vlerp(A, (0.0, 0, 1.615), k2)
    sh = shake(t, [(S1, 0.0030, 6.0), (Z1, 0.0060, 6.0)])
    v = (E + sh, A + 0.7 * sh, mix(43.0, 45.0, k2), mix(-4.0, 1.0, max(k1 * 0.6, k2)))
    X.light((-0.62, -0.52, 1.18), "ffc88c", 1.7, 0.80), X.light((0.70, -0.62, 2.10), "7c9cff", 1.9, 0.42), X.light((0.0, -0.60, 1.72), "ffe4c0", 1.1, 0.26)
    kino.look(vin=0.42, con=0.16, sat=1.06, bloom=0.10)
    return D["pl"], X, v, ((float(A[0]), 0.0, float(A[2])), 0.75), None


s1.build = init
s2 = P10.s9
SHOTS = [(s1, T0, None), (s2, T1, ("рывок", 0.0, -1.0, 0.14))]
import baza

TITLES = [(q, min(e, DUR)) for q, e in baza.TITLES if T0 - 0.1 < q[0][1] < DUR - 0.1]
top = lambda c, t: None

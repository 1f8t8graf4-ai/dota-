"""«Получишь завтра. Помучайся». Смотри внимательно: вон он, в зеркале. Живым ты его больше не увидишь."""
from forma import *
import kino, ulitsa11 as Ul, spina11 as Sp
import mixkit as MX, night, go
from beg10 import Zerk

T0 = at("«Получишь") - 0.05
POM = at("Помучайся")
T2 = at("Смотри внимательно: вон") - 0.05
CX = -9.0
DUR = T2


def kadr(t):
    return round(t * 60) / 60


def way(t):
    n = max(0.0, t - T0 + 0.16)
    return 1.6 * n + 4.4 * n * n


def bryzgi(c, v, t, put, x, z0=0.04, sila=1.0):
    """Вода из-под задних колёс: короткий веер капель и мелкая пелена за машиной. put(t) — где задняя ось."""
    kk = c.getTotalMatrix().getScaleX()
    w = go.View(*v[:3], int(round(W * kk)), int(round(H * kk)), v[3])
    F_, E_ = w.F / kk, w.E
    q = rnd(17)
    N_ = 420
    U_ = q.random((N_, 6))
    for i in range(N_):
        a = U_[i]
        life = 0.30 + 0.30 * a[0]
        ph = (t / life + a[1]) % 1.0
        b = t - ph * life
        if b < T0 - 0.15:
            continue
        s = -1 if i % 2 else 1
        n = ph * life
        sp = min(1.0, 0.35 + 0.5 * (b - T0 + 0.15))
        p = np.array([x + s * (0.80 + (0.25 + 1.0 * a[2]) * n), put(b) - 1.5 + (put(b + 0.02) - put(b)) / 0.02 * 0.35 * n - 2.0 * a[3] * n, z0 + (1.2 + 3.0 * a[4]) * sp * n - 4.9 * n * n])
        if p[2] < 0:
            continue
        d = w.R @ (p - E_)
        if d[2] < 0.6:
            continue
        X_, Y_ = W / 2 + F_ * d[0] / d[2], H / 2 - F_ * d[1] / d[2]
        r = (0.010 + 0.020 * a[5] ** 2) * F_ / d[2]
        c.drawCircle(float(X_), float(Y_), float(max(r, 0.7)), pt("e4eeff", 0.62 * sila * (1 - ph) ** 0.7))
    for i in range(16):  # пелена
        b = t - 0.035 * i
        if b < T0 - 0.1:
            break
        for s in (-1, 1):
            p = np.array([x + s * (0.80 + 0.02 * i), put(b) - 1.7, 0.10 + 0.020 * i])
            d = w.R @ (p - E_)
            if d[2] < 0.8:
                continue
            X_, Y_ = W / 2 + F_ * d[0] / d[2], H / 2 - F_ * d[1] / d[2]
            r = (0.16 + 0.030 * i) * F_ / d[2]
            c.drawPath(ell(float(X_), float(Y_), float(r * 1.3), float(r)), pt("b8ccf4", 0.10 * sila * (1 - i / 16), blur=float(r * 0.55)))


def s1(t):
    """Машина уходит в дождь, он остаётся: руки раскинуты, потом хватается за голову."""
    X = Heap()
    Ul.town(X)
    y = 3.0 + way(t)
    n = t - T0
    MX.drive(X, CX + 0.1, y, roll=-(y + 6 * exp(-2 * max(0, n))) / 0.35 * 57.3, brake=0.55, squat=1.8 * exp(-1.6 * max(0, n)), yaw=3.0 * sin(n * 7) * exp(-1.8 * max(0, n)))
    Ul.svet(X, 8, 1)
    Ul.potok(X, t, seed=9, n=22, hole=(CX, 8, 60), eye=(CX, 0), v0=9.0)
    k = cl(n / (T2 - T0))
    E = np.array([CX - 0.80 + 0.10 * k, -5.7 - 0.35 * k, 1.42]) + shake(t, [(T0, 0.03, 3.0)])
    A = E + np.array([0.05 + 0.015 * k, 1.0, -0.170])
    v = (E, A, 46, mix(-1.5, 0.5, k))
    kino.look(vin=0.36, con=0.16, sat=1.08, bloom=0.18)
    tq = kadr(t)
    op = io_(tq, POM - 0.12, POM + 0.34)
    P = (CX - 1.17, -2.72)

    def over(c, *a):
        if len(a) >= 2:
            c.save(), c.scale(1 / a[1], 1 / a[1]) if False else None
        kk = c.getTotalMatrix().getScaleX()
        bryzgi(c, v, t, lambda q: 3.0 + way(q), CX + 0.1)
        fig = lambda ppm, w, h: (lambda k_: Sp.Spina(Zerk(3.2, ppm, w, h), op=op, drozh=0.8 * sin(tq * 9) * (1 - op), naklon=1.5 * sin(tq * 3) + 2.0 * op, dysh=sin(tq * 9), kiv=4 * op + 2 * sin(tq * 5)).draw(k_))
        Sp.postavit(c, v, P, fig, ("ak", tq), temno=0.42)
        view = go.View(*v[:3], int(round(W * kk)), int(round(H * kk)), v[3])
        MX.rain(c, view, kk, t, n=420, seed=5, near=0.5, a=0.42)

    return [go.Layer((Ul.init()["pl"], X, v, ((CX, 5, 1), 15.0)), line=0.02, key=413), over]


s1.build = Ul.init
SHOTS = [(s1, T0, None)]
import baza

TITLES = [(q, min(e, DUR)) for q, e in baza.TITLES if T0 - 0.1 < q[0][1] < DUR - 0.1]
top = lambda c, t: None

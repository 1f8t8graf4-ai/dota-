"""«…под ними полигон химического оружия»: срез земли под всеми тремя участками."""
from forma import *
import kino, mir, poligon11 as Z
from poligon11 import HS, HC, HF, X0, X1

T0 = at("под ними") - 0.05
QK = at("полигон")
HIM = at("химического")
ORU = at("оружия. Шеф всё")
PAD = ORU - 0.02
DUR = at("Шеф всё") - 0.05
SV = [QK + 0.02, QK + 0.20, QK + 0.38]  # пролёты загораются по одному


def gorit(t, i):
    """0 — темно, 1 — свет; лампы моргают, когда включаются."""
    n = t - SV[i]
    if n < 0:
        return 0.0
    return 1.0 if n > 0.24 else 0.75 if int(n * 30) % 3 else 0.15


def s1(t):
    D = Z.init()
    X = Heap()
    X.add(D["земля"]).add(D["зал"])
    for i in range(3):
        X.add(D["пролёты"][i])
    X.add(D["щит"], T_(0, 19.7, HF + 6.3))
    Z.naverhu(X, t)
    a, b, c_ = io_(t, T0 - 0.05, QK + 0.12), io_(t, HIM - 0.10, ORU - 0.02), cl((t - T0) / (DUR - T0))
    E = vlerp((0.0, -28.6, 41.8), (0.0, -30.0, 28.5), a)
    A = vlerp((0.0, 4.0, 33.0), (0.0, 0.0, 27.2), a)
    E, A = vlerp(E, (-2.4 + 1.2 * c_, -5.6 + 0.8 * c_, HF + 3.6), b), vlerp(A, (-0.4, 7.0, HF + 3.0), b)
    v = (np.asarray(E) + shake(t, [(s, 0.05, 6.0) for s in SV] + [(PAD, 0.10, 5.0)]), np.asarray(A), mix(50, 58, b), mix(-2.0, 0.0, a) + 1.5 * b)
    for i, x in enumerate((-9.6, 0.0, 9.6)):
        k = gorit(t, i)
        if k > 0:
            for y in (2.4, 8.0):
                X.light((x, y, HC - 1.7), "f0f4c0", 12.0, mix(3.2, 1.9, b) * k)
            X.light((x, -0.8, HF + 5.5), "f4f0c8", 9.5, 1.5 * k * (1 - b))
            X.light((x, 1.0, HF + 0.8), "8cff5c", 6.0, 0.7 * k)
    n = t - PAD  # бочка сорвалась со штабеля, ударилась и покатилась к нам
    if n < 0:
        k = in_(t, PAD - 0.36, PAD, 1.7)
        M = T_(-1.75 + 0.55 * k, 1.8 - 1.25 * k, HF + 0.16 + 1.20 - 0.96 * k + 0.25 * sin(pi * k)) @ R_("z", 12 * k) @ R_("x", 90 * k) @ S_(1.04)
    else:
        y = 0.55 - 0.62 * (1 - exp(-n * 3.0))
        M = T_(-1.20, y, HF + 0.41 + 0.10 * abs(sin(n * 13)) * exp(-n * 7)) @ R_("z", 78) @ R_("x", 90) @ R_("z", 200 * (1 - exp(-n * 3.0))) @ S_(1.04)
        Z.luzha(X, n - 0.02)
    X.add(D["бочка"][0], M)
    P = Z.tank(t, v)
    mir.merge(P, X)
    kino.look(vin=0.32, con=0.20, sat=1.08, bloom=0.12)

    def over(c, w, k_, *_):
        def na(x, y, z):
            d = w.R @ (np.array([x, y, z]) - w.E)
            return float(w.W / 2 + w.F * d[0] / d[2]), float(w.H / 2 - w.F * d[1] / d[2]), float(w.F / d[2])

        c.save()
        c.scale(1 / k_, 1 / k_)
        for i in range(3):  # тёмные пролёты: пока лампа не горит, внутри почти чернота
            g = 1 - gorit(t, i)
            if g > 0.02 and b < 0.02:
                x0, x1 = X0 + 9.6 * i, X0 + 9.6 * (i + 1)
                tm = pt("0a0a1c", 0.90 * g)
                tm.setAntiAlias(False)
                c.drawPath(poly([na(x, -0.45, z)[:2] for x, z in ((x0, HF), (x1, HF), (x1, HC), (x0, HC))]), tm)
        if n > 0:  # зелёный пар ползёт от лужи вверх
            q = rnd(9)
            for i in range(26):
                a, z, r, f = q.uniform(-1.5, 1.3), q.uniform(0.1, 0.5), q.uniform(0.35, 0.8), q.uniform(0, 6)
                u = n - q.uniform(0, 0.55)
                if u > 0:
                    x, y, s = na(a + 0.25 * sin(u * 2 + f), 0.1, HF + z + 1.6 * u)
                    c.drawPath(ell(x, y, r * s * (1 + 0.9 * u), r * s * 0.72 * (1 + 0.9 * u)), pt("9cff5c", 0.13 * cl(u / 0.25) * max(0.0, 1 - u / 1.5), blur=0.32 * r * s))
        c.restore()

    return D["pl"], P, v, ((0, 6.0, 26.0), mix(24.0, 13.0, b)), None, over


s1.build = Z.init
SHOTS = [(s1, T0, ("нырок", 0.16))]
import baza

TITLES = [(q, min(e, DUR)) for q, e in baza.TITLES if T0 - 0.1 < q[0][1] < DUR - 0.1]
top = lambda c, t: None

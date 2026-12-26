"""«…но ты уговариваешь босса из Парижа, и кредит дают под твою подпись»."""
from forma import *
import kino, gorod7, parizh11 as Z
from go import Near
from lyudi11 import *

T0 = at("но ты уговариваешь") - 0.05
LIST = (at("ты уговариваешь") + 0.02, at("уговариваешь") + 0.42)  # заявка съезжает к нему
VZ = at("уговариваешь") + 0.72  # глянул на сумму
SCH = at("босса из") + 0.02  # щёлкнул по табличке
OUI = at("Парижа, и") + 0.16
T1 = at("и кредит") - 0.05
DUR = at("Вечером") - 0.05
KM = T_(0, -0.03, 0) @ R_("z", 180)
DZ = Z.DZ


def ugol(t):
    """Табличка: два с половиной оборота и качание на месте."""
    k = cl((t - SCH) / (OUI - SCH))
    a = 900 * (1 - (1 - k) ** 2.4)
    s = t - OUI
    return a + (10 * sin(20 * s) * exp(-5.5 * s) if s > 0 else 0) + 5 * sin(9 * t) * (t < SCH - 0.1) * io_(t, T0, T0 + 0.1)


def kam(t):
    n = io_(t, T0 + 0.10, VZ + 0.05)
    z = io_(t, SCH - 0.05, OUI + 0.10)
    E = vlerp((-0.30, -3.45, 0.98), (0.06, -2.34, 1.34), n)
    A = vlerp((0.02, -0.2, 1.06), (0.05, -0.3, 0.95), n)
    E, A = vlerp(E, (0.07, -2.04, 1.28), z), vlerp(A, (0.07, -0.3, 0.94), z)
    sh = shake(t, [(OUI, 0.004, 5.0)])
    return np.asarray(E) + sh, np.asarray(A) + sh * 0.6, mix(46, 42, n), mix(-2, 0, n)


def boss(t, v):
    g, f = io_(t, *LIST), io_(t, SCH - 0.26, SCH) * (1 - io_(t, SCH + 0.06, SCH + 0.40))
    ok = io_(t, OUI - 0.05, OUI + 0.12)
    br = 0.5 * sin(t * 1.9)
    p = seated(kto("boss"), z=0.415, foot=0.30, lean=1 + 8 * f + 3 * io_(t, VZ - 0.2, VZ) * (1 - ok) - 3 * ok + br, tw=-5 * f)
    low = io_(t, LIST[1] - 0.12, VZ) * (1 - io_(t, SCH - 0.05, SCH + 0.10))
    p.look(own(KM, vlerp((0.05, -2.4, 1.20), (-0.28, -0.9, 0.85), 0.55 * low)), 0.92, roll=0)
    no = (1 - io_(t, LIST[1], VZ)) * sin((t - T0) * 2 * pi * 1.7)
    p.arm("R", own(KM, (-0.262, -0.575, DZ + 0.060)), el=(1, -0.45, -0.1), hand="flat", dir_=(-0.15, 1, -0.16), palm=(0, 0.05, -1))
    h = vlerp((0.245, -0.545, DZ + 0.058), (0.150, -0.790, DZ + 0.262), f) + np.array([0, 0.0, 0.05 * sin(pi * cl(f))])
    h = h + np.array([0, -0.05, -0.05]) * gorb(t, SCH - 0.05, SCH + 0.12)
    P = dict(dx=1.4 * no, look=0.30 * no, lookY=0.42 * low, tilt=0.02 - 0.03 * ok, nod=0.9 * low + 0.9 * gorb(t, OUI + 0.02, OUI + 0.34), open=0.42 * morg(t, VZ - 0.1, OUI + 0.01) + 0.06 * ok,
             furrow=0.8 * (1 - ok), mouth="smile" if t > OUI else "line", by=-0.35 * ok)
    pal = vlerp((0.55, 0.85, -0.12), (0.05, 0.92, -0.38), f)
    m = Chel(v, "parizh", podborodok(p, KM), P, [
        ruka(p, KM, "R", -1, [("press", 1.0)], (-0.15, 1, -0.16), (0, 0.05, -1), pole=(-1, 0.25, -0.55)),
    ], svet=okna(), L=(-0.60, -0.48, 0.64), rim=KANT)
    r = ruka(p, KM, "L", 1, [("relax", 1 - f), ("open1", f)] if 0 < f < 1 else [("open1", 1.0)] if f else [("relax", 0.6), ("press", 0.4)], pal, (0, 0.05, -1), pole=(1, 0.25, -0.55), z=2 if f > 0.2 else 1)
    r["W"] = h
    m.ruki([r])
    return m


def s1(t):
    """Табличка «NON». Заявка подъезжает, босс смотрит на сумму, щёлкает — «OUI»."""
    X = Kucha()
    g = io_(t, *LIST)
    M = T_(*vlerp((-0.46, -1.75, DZ + 0.30), (-0.300, -0.745, DZ), g)) @ R_("z", mix(38, 9, g)) @ R_("x", 22 * (1 - g))
    D = Z.set_(X, ugol(t), 13 * abs(sin(t * 7.5)) * (t < OUI), M)
    v = kam(t)
    tq = kadr(t)
    m = odin(("б", tq), lambda: boss(tq, kam(tq)))
    X.shade = m.ten()
    kino.look(vin=0.34, con=0.20, sat=1.08)
    return [gorod7.okno(v, gorod7.parizh(5.0), 7.0, turn=2, zoom=1.0, soft=2.0), Near((D["pl"], X, v, ((0, -0.6, 0.9), 1.7)), line=0.006, key=113), sloy11(m, 113, v)]


s1.build = Z.init

# ------------------------------------------------------------ «и кредит дают под твою подпись»: хранилище открывается, ручка подписывает
import hran11 as N_

SHT = (T1 + 0.02, T1 + 0.36)  # штурвал
OTK = (T1 + 0.30, T1 + 0.92)  # дверь
PIS = (at("твою подпись") - 0.10, at("подпись. Вечером") + 0.16)


def pishet(t):
    u = cl((t - PIS[0]) / (PIS[1] - PIS[0]))
    return u + 0.022 * sin(2 * pi * 4 * u) * (1 - u)


def s2(t):
    """Круглая дверь отпирается, изнутри золотой свет и пачки; ручка подписывает договор."""
    D = N_.init()
    X = Heap()
    o = io_(t, *OTK)
    X.add(D["стена"]).add(D["внутри"]).add(D["пачки"]).add(D["стол"])
    N_.dveri(X, 112 * o ** 1.25, -330 * io_(t, *SHT), 1 - io_(t, SHT[0] + 0.14, SHT[1]))
    k = pishet(t)
    Q = N_.list_(X, k, max(0, pishet(t - 0.13)))
    # ручка: спускается к строке и пишет сама
    a, b = D["at"](k), D["at"](cl(k + 0.05)) - D["at"](cl(k - 0.05))
    b = b / max(np.linalg.norm(b), 1e-6) * (PIS[0] < t < PIS[1])
    d = np.array([0.60 - 0.05 * b[0], -0.20 - 0.05 * b[1], 0.80])
    up = 1 - io_(t, PIS[0] - 0.42, PIS[0]) + 0.35 * out(t, PIS[1], PIS[1] + 0.25, 1.8)
    p = np.array([a[0], a[1], 0.0245]) + np.array([1.6, -0.5, 2.6]) * up
    X.add(D["pen"], Q @ T_(*p) @ p01_face(d, 24 + 5 * sin(t * 3)))
    # свет: холодный зал, из хранилища тёплый
    X.light((0, N_.YW + 0.5, 2.5), "ffd880", 3.6, 1.9), X.light((0, N_.YW + 1.6, 2.4), "ffca60", 3.0, 1.5)
    X.light((0.0, N_.YW - 0.7, 1.6), "ffca70", 2.8, 1.25 * o), X.light((0.1, 0.62, 1.20), "ffd890", 1.3, 0.75 * o)
    X.light((-1.6, -0.6, 2.8), "b0c4ff", 4.6, 0.85), X.light((1.8, 1.2, 2.6), "7c8cff", 3.4, 0.5)
    zel = t > SHT[1] - 0.04  # лампа над дверью: красная, потом зелёная
    X.ball(N_.GRNL if zel else N_.REDL, (0, N_.YW - 0.20, N_.ZC + N_.R0 + 0.80), 0.055), X.light((0, N_.YW - 0.45, N_.ZC + N_.R0 + 0.80), "60ff9c" if zel else "ff4050", 1.4, 0.9)
    S = (Q @ np.r_[np.mean([D["at"](cl(k + e)) for e in np.linspace(-0.2, 0.2, 7)], 0), 0.02, 1])[:3]
    S = S * [0.7, 1, 1]
    w = io_(t, OTK[1] - 0.22, PIS[0] + 0.12)
    e = cl((t - T1) / (OTK[1] - T1))
    E0, A0 = vlerp((0.12, -1.52, 1.58), (0.0, -1.26, 1.53), e), (0.0, 3.0, 0.70)
    u = cl((t - PIS[0]) / (DUR - PIS[0]))
    E1, A1 = S + [0.045 - 0.05 * u, -0.235 + 0.015 * u, 0.150], S + [0, 0.030, 0.012]
    E, A = vlerp(E0, E1, w), vlerp(A0, A1, w)
    sh = shake(t, [(SHT[1], 0.010, 5.0), (OTK[1] - 0.05, 0.006, 4.0)]) * (1 - w)
    if w > 0.3:
        kino.focus(E, tuple(S), near=0.10, far=0.16, rf=17 * (w - 0.3) / 0.7, rn=10 * w, k=0.6)
    kino.look(vin=0.34, con=0.20, sat=1.10, warm=0.02)
    return D["pl"], X, (E + sh, np.asarray(A) + sh, mix(47, 44, w), mix(1.5, -5, w)), ((0, 1.8, 1.2), 3.6) if w < 0.6 else (tuple(S), 0.5), None


def p01_face(d, spin):
    import p01

    return p01.face_to(d, (-0.10, -1.0, 0.75), spin)


s2.build = N_.init
SHOTS = [(s1, T0, ("рывок", -34, 0, 0.11)), (s2, T1, ("рывок", 0, 30, 0.11))]
import baza

TITLES = [(q, min(e, DUR)) for q, e in baza.TITLES if T0 - 0.1 < q[0][1] < DUR - 0.1]
top = lambda c, t: None

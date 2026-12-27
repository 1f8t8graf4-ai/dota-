"""«…но ты уговариваешь босса из Парижа, и кредит дают под твою подпись»."""
from forma import *
import kino, gorod7, parizh11 as Z
from go import Near
from lyudi11 import *
from ves11 import Tyazh, kadr, lezhit, svet_komnaty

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
    A = vlerp((0.02, -0.2, 1.06), (0.05, -0.3, 0.98), n)
    E, A = vlerp(E, (0.05, -2.00, 1.27), z), vlerp(A, (0.05, -0.3, 0.97), z)
    e = max(0.0, t - VZ)
    E = np.asarray(E) + np.array([-0.05, 0.06, 0.0]) * min(e, 1.6)  # камера не стоит: тихо подъезжает
    sh = shake(t, [(OUI, 0.004, 5.0), (LIST[1], 0.0022, 4.0)])
    ru = np.array([sin(t * 2.1) + 0.5 * sin(t * 4.7 + 1), 0, 0.8 * sin(t * 2.7 + 2)]) * 0.0020
    return E + sh + ru, np.asarray(A) + sh * 0.6 + ru * 0.4, mix(46, 42, n), mix(-2, 0, n) + 0.22 * sin(t * 1.6)


def boss(t, v):
    """Навалился на стол, предплечья лежат. Заявка подъехала — прижал её ладонью, прочёл сумму, другой рукой щёлкнул по табличке."""
    f = io_(t, SCH - 0.26, SCH) * (1 - io_(t, SCH + 0.08, SCH + 0.46))
    ok = io_(t, OUI - 0.05, OUI + 0.12)
    no = (1 - io_(t, LIST[1] - 0.10, LIST[1] + 0.10)) * sin((t - T0) * 2 * pi * 1.7)
    low = io_(t, LIST[1] - 0.02, VZ) * (1 - io_(t, SCH - 0.10, SCH + 0.08))
    prz = io_(t, LIST[1] - 0.16, LIST[1] + 0.02)  # прижал лист
    otk = io_(t, OUI + 0.10, OUI + 0.62)  # решил и откинулся
    nk = np.array([0.004 + 0.010 * no + 0.020 * f - 0.022 * low, -0.225 - 0.075 * low - 0.060 * f + 0.085 * otk, 1.128 - 0.044 * low - 0.022 * f + 0.022 * otk + 0.004 * sin(t * 1.9) - 0.007 * gorb(t, LIST[1] - 0.04, LIST[1] + 0.22)])
    P = dict(dx=1.4 * no, look=0.30 * no, lookY=0.46 * low, tilt=0.02 - 0.03 * ok + 0.03 * low, nod=1.1 * low + 0.9 * gorb(t, OUI + 0.02, OUI + 0.34), open=0.42 * morg(t, VZ - 0.1, OUI + 0.01) + 0.06 * ok,
             furrow=0.8 * (1 - ok), mouth="smile" if t > OUI else "line", by=-0.35 * ok)
    m = Tyazh(v, "parizh", nk, P, svet=svet_komnaty(teplo="ffc070", kt=0.27, fon=0.86, niz=0.34, nizy=(20, 60)), L=(-0.60, -0.48, 0.64), rim=KANT, roll=-1.6 * low + 2.2 * f)
    # правая рука лежит у листа, потом накрывает его нижний край
    A0, A1 = np.array([-0.165, -0.560, DZ + 0.046]), np.array([-0.235, -0.600, DZ + 0.047])
    m.ruki([lezhit(-1, vlerp(A0, A1, prz) + np.array([0, 0, 0.030]) * sin(pi * prz), [("press", 0.6 + 0.35 * prz), ("relax", 0.4 - 0.35 * prz)], vlerp((0.55, -0.82, -0.12), (-0.02, -1.0, -0.10), prz), (0.05, -0.12, 1.0), DZ, pole3=(-1.0, 0.22, -0.40))])
    # левая лежит, щёлкает по верху таблички и ложится обратно
    B0, B1 = np.array([0.185, -0.560, DZ + 0.046]), np.array([0.190, -0.690, DZ + 0.262])
    W = vlerp(B0, B1, f) + np.array([0, 0.02, 0.05]) * sin(pi * f) + np.array([0, -0.05, -0.050]) * gorb(t, SCH - 0.05, SCH + 0.12)
    ps = [("relax", 0.55 * (1 - f)), ("press", 0.45 * (1 - f)), ("open1", f)] if 0 < f < 1 else [("open1", 1.0)] if f else [("relax", 0.55), ("press", 0.45)]
    m.ruki([lezhit(1, W, ps, vlerp((-0.60, -0.78, -0.12), (-0.18, -0.94, -0.30), f), (0.0, -0.10, 1.0), DZ, pole3=vlerp((1.0, 0.22, -0.40), (1.0, 0.10, -0.75), f), z=2)])
    return m


def s1(t):
    """Табличка «NON». Заявка подъезжает, босс смотрит на сумму, щёлкает — «OUI»."""
    X = Kucha()
    g = 1 - (1 - cl((t - T0 + 0.12) / (LIST[1] - T0 + 0.12))) ** 2.3
    M = T_(*vlerp((-0.56, -2.35, DZ + 0.34), (-0.245, -0.800, DZ), g)) @ R_("z", mix(38, 7, g)) @ R_("x", 22 * (1 - g))
    D = Z.set_(X, ugol(t), 13 * abs(sin(t * 7.5)) * (t < OUI), M)
    v = kam(t)
    tq = kadr(t)
    m = odin(("б", tq), lambda: boss(tq, kam(tq)))
    X.shade = m.ten()
    kino.look(vin=0.34, con=0.20, sat=1.08)
    return [gorod7.okno(v, gorod7.parizh(5.0), 7.0, turn=2, zoom=1.0, soft=2.0), Near((D["pl"], X, v, ((0, -0.6, 0.9), 1.7)), line=0.006, key=113), m.kontakt(113, v, DZ), sloy11(m, 113, v)]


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

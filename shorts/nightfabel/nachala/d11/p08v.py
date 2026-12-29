"""Миша за стойкой целиком из форм: руки лежат на стойке, уходит вниз весь, остаются очки. Действие, свет зала и камера — из p08."""
from p08 import *
import p08, go, kist10, obem11 as Ob, kozha11 as Zh
from obem11 import Obem
from scipy.spatial import cKDTree
from p08 import _D

kist10.POZY["lezh"] = dict(index=(-1, 7, 9, 5), middle=(0, 2, 11, 6), ring=(1, -2, 13, 7), little=(3, -5, 14, 8), thumb=(-24, 8, 2, 8, 8))  # ладонь спокойно лежит, пальцы вместе
kist10.POZY["lezh2"] = dict(index=(-1, 10, 12, 7), middle=(0, 6, 14, 8), ring=(1, 2, 16, 9), little=(3, -1, 18, 10), thumb=(-26, 10, 2, 8, 8))  # накрывает другую руку

UP = T2 - 0.44  # к первому кадру он уже за стойкой: руки лежат, машет, а не вылезает руками вперёд
GOV = [(UP + 0.46, 8, OCH - 0.10 - UP - 0.46)]
SNOS = FALL - 0.10  # лицо почти у стойки: очки соскочили с носа

GL = np.array([0.0, 0.055, 0.0])  # грудь теперь впереди оси: тело чуть дальше от стойки
LX, LY0, LY1 = 2.4, -0.466, 0.058  # столешница


def opora(P):
    """Высота стойки под точкой."""
    return np.where((np.abs(P[:, 0]) < LX) & (P[:, 1] > LY0) & (P[:, 1] < LY1), ZS, -9.0)


def poverh(a):
    """Опора для верхней руки: стойка, а над нижней рукой — сама эта рука."""
    Q = np.concatenate([a["V"], a["man"].reshape(-1, 3), a["ruk"][40:].reshape(-1, 3)])
    T = cKDTree(Q[:, :2])

    def f(P):
        z = opora(P)
        d, i = T.query(P[:, :2], k=12, distance_upper_bound=0.009)
        q = np.where(np.isfinite(d), np.r_[Q[:, 2], -9.0][i], -9.0).max(1)
        return np.maximum(z, q - 0.004)

    return f


def lob_(m, k):
    """Место золотых очков: k = 0 — на лбу, 1 — на носу."""
    A = m.osi_lica()
    y, z = mix(-58, 3.0, k), mix(93, 103, k)
    a = math.radians(mix(30, 0, k))  # на лбу лежат вдоль лба
    R = np.eye(4)
    R[:3, :3] = np.array([[1, 0, 0], [0, cos(a), -sin(a)], [0, sin(a), cos(a)]])
    A = A @ R
    A[:3, 3] = m.lic(0, y, z)
    return A


def misha(t):
    """Сидит за стойкой, машет; вскинул голову — очки упали на нос. Мутит: зажал рот, навалился на руку и ушёл вниз весь."""
    n = t - T3
    kach = min(1, max(0, n) * 2.2) * (1 - io_(t, FALL - 0.30, FALL - 0.10))
    up, dn = back(t, UP + 0.12, UP + 0.50, 1.3), max(0.0, (t - DN) / 0.26) ** 2.0 if t > DN else 0.0
    dn = min(1.0, dn)
    sad = io_(t, T3 + 0.05, T3 + 0.70)
    gl = gorb(t, SLIP + 0.16, SLIP + 0.38) + gorb(t, FALL - 0.32, FALL - 0.10)
    talk = rech(t, slogi(*GOV)) if UP + 0.46 < t < OCH - 0.08 else 0.0
    d = min(1.0, max(0.0, (t - OCH - 0.17) / 0.12)) ** 1.6
    kiv = io_(t, OCH + 0.02, OCH + 0.15) * (1 - io_(t, OCH + 0.19, OCH + 0.30))
    m_ = t - OCH - 0.29
    och = d - (0.10 * abs(sin(m_ * 24)) * exp(-m_ * 10) if m_ > 0 else 0)
    ver = 1 - min(1.0, up)
    x = 0.016 * sin(t * 1.35) * (1 - ver) + 0.034 * sin(n * 5.6 + 0.4) * kach
    z = 0.300 - 0.62 * ver - 0.80 * dn - 0.022 * gl + 0.004 * sin(t * 2.3) - 0.012 * sad
    P = dict(look=0.12 * sin(t * 1.7) * (1 - sad), talk=0.95 * talk + 0.25 * gl, teeth=1 if OCH + 0.30 < t < T3 + 0.05 else 0, mouth="sick" if sad > 0.3 else "smile",
             open=(0.44 - 0.20 * sad) * morg(t, UP + 0.62, OCH - 0.02, T3 + 0.30, SLIP + 0.30), by=-0.7 * kiv - 0.35 * talk, bi=-1.1 * sad, bo=0.7 * sad, sw=0)
    nk = np.array([x, 0.205 + 0.05 * ver + 0.06 * dn, z + ZS]) + GL
    m = Obem("misha", nk, P, lean=7 * (1 - ver) + 5 * sad - 12 * dn, roll=3.0 * sin(n * 5.6 + 0.4) * kach, yaw=11 * sin((t - UP) * 5.2) * (talk > 0.05) * (1 - sad) - 6 * sad,
             nod=2 + 3.5 * talk - 13 * kiv + 7 * gorb(t, OCH + 0.24, OCH + 0.52) + 9 * sad + 8 * gl, tilt=3 * sin(t * 2.1) * (1 - sad) - 4 * sad)
    h = ZS + 0.034
    sn = io_(t, DN - 0.05, DN + 0.13)  # ладони съезжают со стойки вместе с ним

    def lad(s_, x0, y0, t0):
        a, b = io_(t, t0, t0 + 0.10), io_(t, t0 + 0.07, t0 + 0.17)
        p = np.array([s_ * 0.245, 0.215, ZS - 0.26])
        p = vlerp(p, (s_ * 0.235, 0.190, ZS + 0.170), a)
        p = np.asarray(vlerp(p, (x0, y0, h), b))
        p = np.asarray(vlerp(p, (x0 * 1.15, 0.150, ZS + 0.085), min(1, sn * 1.6)))  # назад над краем
        return p + np.array([0, 0.10, -0.62]) * max(0.0, dn) ** 1.0 * (sn > 0.4)

    # правая для нас: лежит и держит вес, пока он не уходит
    B = lad(1, 0.120, -0.120, UP + 0.03)
    f2, b2 = (-0.97, -0.22, -0.10), (-0.08, 0.02, 1)
    hv = io_(t, UP + 0.12, UP + 0.20) * (1 - sn)
    f2, b2 = vlerp((-0.10, -0.35, 0.95), f2, hv), vlerp((0.0, 1.0, 0.25), b2, hv)
    lezh = hv > 0.99
    pr = m.ruka(1, B, [("lezh", 1.0)], un(np.asarray(f2)), un(np.asarray(b2)), ZS if lezh else None, vlerp((0.6, 0.0, -1.0), (1.0, 0.25, -0.30), hv), opora=opora if dn < 0.02 else None, lech=1.0 if lezh else 0.0)
    # левая для нас: машет, ложится, потом зажимает рот
    wv = io_(t, UP + 0.40, UP + 0.58) * (1 - io_(t, OCH - 0.12, OCH + 0.12))
    a = 0.30 * sin((t - UP) * 11)
    A = lad(-1, -0.092, -0.110, UP) + np.array([0, 0, 0.030])
    A = np.asarray(vlerp(A, nk + np.array([-0.285, -0.150, 0.000]), wv))
    rt = io_(t, SLIP - 0.04, SLIP + 0.16)  # ладонь ко рту
    A = np.asarray(vlerp(A, m.lic(-66, 100, 128), rt)) + np.array([-0.03, -0.05, 0]) * sin(pi * rt)
    f, k_ = vlerp((0.96, -0.25, -0.06), (0.10 + 0.5 * a, -0.10, 1.0), wv), vlerp((0.02, -0.02, 1), (0.05, 1.0, 0.12), wv)
    hv = io_(t, UP + 0.09, UP + 0.17)
    f, k_ = vlerp((0.10, -0.25, 1.0), f, hv), vlerp((0.0, 1.0, 0.25), k_, hv)
    f, k_ = vlerp(f, (0.86, -0.06, 0.52), rt), vlerp(k_, (0.20, -0.98, -0.05), rt)
    if rt > 0.5:
        ps = [("relax", 1.0)]
    elif rt > 0:
        ps = [("lezh2", 1 - 2 * rt), ("relax", 2 * rt)]
    else:
        ps = [("lezh2", 1 - wv), ("open2", wv)] if wv > 0 else [("lezh2", 1.0)]
    lezh = hv > 0.99 and wv < 0.02 and rt < 0.02 and sn < 0.02
    m.ruka(-1, A, ps, un(np.asarray(f)), un(np.asarray(k_)), ZS if lezh else None, vlerp(vlerp((-1.0, 0.25, -0.30), (-0.75, 0.0, -1.0), wv), (-0.70, -0.25, -1.0), rt), opora=poverh(pr) if dn < 0.02 and rt < 0.02 else None, lech=1.0 if lezh else 0.0)
    return m, lob_(m, och)


def ochki3(t):
    """Очки соскочили с носа у самой стойки, скользнули вперёд, подпрыгнули и лежат дужками назад."""
    n = t - SNOS
    u = cl(n / 0.17)
    z = 0.066 * (1 - u * u) + 0.040 * sin(pi * u) if u < 1 else 0.020 * abs(sin((n - 0.17) * 17)) * exp(-(n - 0.17) * 10)
    k = 15 * exp(-max(0, n) * 8) * sin(n * 20)
    return T_(-0.02, mix(0.134, -0.090, u), ZS + 0.0405 + z) @ R_("z", -14 * u + 0.5 * k) @ R_("y", k) @ R_("x", 10 * u)


def chelovek(X, t, v, key):
    """Человек в кучу сцены; возвращает место с его рисунком на листе."""
    tq = kadr(t)
    m, A = odin((key, tq), lambda: misha(tq))
    pl = Ob.holst(_D["пл"])
    pl.L = np.array([-0.55, -0.40, 0.73])
    Ob.holst_kadr((key, tq), m)
    m.v_scenu(X)
    Zh.vkl((Ob.MAT["misha"]["kozha"],), Zh.pyatna(m)[:6], (Ob.MAT["misha"]["kist"],))
    M = np.eye(4)
    if tq > SNOS:
        M = ochki3(tq) @ S_(U * 1.02)
    else:
        M[:3, :3], M[:3, 3] = A[:3, :3] * U * 1.02, A[:3, 3]
    X.add(Ob.shades3(), M)
    return pl


def svet_misha(X, sad):
    """Клуб на человеке: слева розовый, справа голубой край."""
    X.light((-0.75, -0.75, ZS + 0.62), "ff9ad8" if sad < 0.5 else "d8ffb0", 1.5, 0.35), X.light((0.80, -0.20, ZS + 0.55), "7cd0ff" if sad < 0.5 else "9cffb8", 1.3, 0.70)


def s2(t):
    """Миша за стойкой машет тебе, загорается вывеска, очки падают на нос."""
    X = Kucha()
    X.add(B.stoyka(), T_(0, 0, ZS))
    n = t - NEON
    B.vyveska(X, VYV @ R_("y", 1.6 * sin(t * 2.1)), n > 0 and (n < 0.05 or 0.10 < n < 0.15 or n > 0.20) or t < NEON - 0.35 and int(t * 11) % 3 == 0)
    meloch(X, t)
    X.light((-0.32, -0.55, ZS + 0.70), "ffe0c8", 1.40, 0.45, (0.40, 0.62, -0.68), 0.45), X.light((0.50, 0.05, ZS + 0.36), "5cc8ff", 0.95, 0.5), X.light((-0.50, 0.10, ZS + 0.34), "ff5cc0", 0.95, 0.9)
    svet_misha(X, 0)
    u = io_(t, T2 + 0.05, OCH + 0.10)
    v = VV + vlerp((0.13, -1.46, 0.37), (-0.05, -1.62, 0.38), u), VV + vlerp((0.02, 0.1, 0.20), (0.0, 0.1, 0.245), u), mix(27.5, 29, u), mix(-3.0, 1.0, u)
    pl = chelovek(X, t, v, "м2")
    kino.look(vin=0.30, con=0.18, sat=1.10, bloom=0.16)
    return [zalfar(t, v, 5.0), Near((pl, X, v, ((0, 0.0, ZS + 0.2), 0.95)), line=0.006, key=118)]


def s3(t):
    """Клуб качается вместе с Мишей, он уходит под стойку весь, очки остаются лежать."""
    X = Kucha()
    n = t - T3
    X.add(B.stoyka(), T_(0, 0, ZS))
    B.vyveska(X, VYV @ R_("y", 4 * sin(n * 3.4 + 0.6)), int(t * 15) % 9 != 0, "з")
    meloch(X, t)
    B.stakan(X, (0.345, -0.215, ZS), t, T3 + 0.30)
    X.light((-0.32, -0.55, ZS + 0.70), "dcffc8", 1.40, 0.45, (0.40, 0.62, -0.68), 0.45), X.light((0.50, 0.05, ZS + 0.36), "7cff9c", 0.95, 0.45), X.light((-0.50, 0.10, ZS + 0.34), "b05cff", 0.95, 0.9)
    svet_misha(X, 1)
    f, u = io_(t, FALL - 0.20, FALL + 0.24), io_(t, T3, FALL)
    sh = shake(t, [(FALL - 0.02, 0.006, 5.0)])
    v = VV + np.array([-0.07 + 0.05 * u, -1.60 + 0.06 * u + 0.10 * f, 0.40 + 0.03 * u + 0.10 * f]) + sh, VV + np.array([0.0, 0.08, 0.235 - 0.17 * f]) + sh * 0.6, 29, 7.0 * sin(n * 3.4) * (1 - 0.9 * f)
    pl = chelovek(X, t, v, "м3")
    kino.look(vin=0.34, con=0.18, sat=1.02, bloom=0.16)
    return [zalfar(t, v, 8.0), Near((pl, X, v, ((0, 0.0, ZS + 0.2), 0.95)), line=0.006, key=119)]


ZN0, ZN1 = T3 - 0.30, T3 + 0.425  # между двумя появлениями Миши — его вывеска: неон зеленеет, её перекашивает


def znak(t):
    """Вывеска «ВУДУ» крупно: розовая, на слове «Его» заморгала, позеленела и повисла криво."""
    X = Kucha()
    X.add(B.stoyka(), T_(0, 0, ZS))
    n, k = t - T3, io_(t, ZN0, ZN1)
    kr = 1.6 * sin(t * 2.1) if n < 0 else 9.0 * (1 - exp(-n * 7) * cos(n * 17))
    gor = not (-0.05 < n < 0.0 or 0.05 < n < 0.085 or 0.14 < n < 0.165)
    B.vyveska(X, VYV @ R_("y", kr), gor, "р" if n < 0 else "з")
    X.light((-0.4, -0.6, ZS + 1.1), "e8c8ff" if n < 0 else "d0ffc0", 0.9, 0.8)
    sh = shake(t, [(T3, 0.006, 7.0)])
    v = VV + vlerp((0.17, -0.74, 0.62), (0.10, -0.64, 0.63), k) + sh, VV + vlerp((0.02, 0.30, 0.675), (0.0, 0.30, 0.685), k) + 0.6 * sh, 42, -2.0 + 1.0 * k
    kino.look(vin=0.30, con=0.18, sat=1.08, bloom=0.20)
    return [zalfar(t, v, 9.0), Near((_D["пл"], X, v, ((0, 0.3, ZS + 0.74), 0.5)), line=0.006, key=127)]


Zh.install(go.r5)
znak.build = s2.build = s3.build = init
SHOTS = [p08.SHOTS[0], (s2, *p08.SHOTS[1][1:]), (znak, ZN0, None), (s3, ZN1, None)]

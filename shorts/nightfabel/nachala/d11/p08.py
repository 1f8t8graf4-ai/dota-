"""«Вечером ты отмечаешь это в клубе. А это твой старый друг Миша Вуду. Его уже тошнит от ночных клубов»."""
from forma import *
import kino, klub11 as K, bar11 as B
from go import Far, Near
from lyudi11 import *
from lyudi9 import *
from t06p import svet
from ves11 import Tyazh, kadr, lezhit, svet_komnaty
import ploskiy as PL

T0 = at("Вечером ты") - 0.05
POP = at("отмечаешь") + 0.02
SALUT = at("это в клубе") + 0.02  # залп конфетти над танцполом
T2 = at("А это твой") - 0.05
NEON = T2 + 0.42
OCH = at("Миша Вуду") + 0.02  # очки падают на нос
T3 = at("Его уже") - 0.05
SLIP = at("тошнит") + 0.02
FALL = at("ночных клубов") + 0.12
DUR = at("Поэтому он") - 0.05
_D = {}
ZB = 4.94  # верх столика на балконе
PERIL = mat2("8890c4", "4c5490", "1c2048", "0a0c1e", "ffffff", "6c74c0", hard=0, hiw=1.0, line=0.3, ref=0.3)


# ------------------------------------------------------------ балкон над танцполом
def init():
    if "готово" in _D:
        return
    D = K.init()
    tx = D["tx"]
    if "этикетка" not in tx.r:
        tx.add("этикетка", 16, 9, B.etiket, 40)
        D["pl"].TX = tx.done()
    B.butyl(tx), B.vedro(), B.bokal()
    g = Geo()  # столик, перила, диван
    g.lathe([(0, ZB - 0.030), (0.415, ZB - 0.030), (0.420, ZB - 0.024), (0.420, ZB - 0.006), (0.414, ZB), (0, ZB)], B.BARV, None, 96, 50)
    g.lathe([(0.4205, ZB - 0.020), (0.4225, ZB - 0.015), (0.4205, ZB - 0.010)], K.ROZ, None, 96, 60)
    g.lathe([(0.030, ZB - 0.72), (0.030, ZB - 0.03)], B.HROM, None, 24, 60)
    g.box((0, -1.0, 4.17), (9, 4.0, 0.10), K.KORP)
    g.box((0, 1.0, 5.22), (9, 0.075, 0.045), PERIL, ch=0.01)
    g.box((0, 1.045, 5.195), (9, 0.012, 0.012), K.GOL_)
    for i in range(6):  # тросы вместо стекла: танцпол виден насквозь
        g.tube([(-4.5, 1.0, 4.36 + 0.145 * i), (4.5, 1.0, 4.36 + 0.145 * i)], 0.0065, PERIL, 8)
    for x in np.arange(-4.4, 4.5, 1.1):
        rbox(g, (x, 1.0, 4.72), (0.030, 0.055, 0.98), 0.008, PERIL, n=2)
    g.box((0, 1.12, 4.235), (9, 0.03, 0.03), K.ROZ)
    _D["балкон"] = g.done()
    pl = Place.__new__(Place)
    pl.__dict__.update(D["pl"].__dict__)
    pl.tn = np.array([0.86, 0.74, 1.0, 1.0, 0.5])
    pl.fog = np.array([74, 30, 128, 9.0, 80.0, 1, 1], "f8")
    _D["пл"] = pl
    _D["готово"] = 1


def kam1(t):
    a, w = cl((t - T0) / (POP - T0)), io_(t, POP - 0.04, T2 - 0.35)
    z = cl((t - POP) / (T2 - POP))
    E0, A0 = vlerp((0.36, -0.86, 5.17), (0.26, -0.80, 5.20), a), vlerp((0.03, 0.10, 5.100), (0.03, 0.10, 5.125), a)
    E1, A1 = np.array([0.05, -0.86, 5.86]) + np.array([0, 0.30, 0.10]) * z, np.array([0.02, 7.0, 3.60 + 0.2 * z])
    sh = shake(t, [(POP, 0.010, 5.0), (SALUT, 0.008, 4.0)])
    return vlerp(E0, E1, w) + sh, vlerp(A0, A1, w) + sh, mix(38, 60, w), mix(4, -1.5, w)


def s1(t):
    """Пробка вылетает в зал, пена бьёт, камера поднимается: внизу сотни людей и экран «ВУДУ»."""
    init()
    D = K._K
    X = Heap()
    v = kam1(t)
    n = t - POP
    K.zal(X, t, v[0], POP)
    X.add(_D["балкон"])
    V = T_(0.235, 0.150, ZB)
    X.add(B.vedro(), V).add(B._B["бут"], V @ T_(0.012, -0.006, 0.060) @ R_("y", 15) @ R_("x", -6) @ R_("z", 120))
    dr = 0.0025 * sin(t * 75) * io_(t, T0 + 0.1, POP) if n < 0 else 0.008 * sin(n * 40) * exp(-n * 6)
    M = T_(-0.075 + dr, -0.02, ZB) @ R_("y", 40 * dr) @ R_("z", 14)
    X.add(B._B["бут"], M)
    o, d = (M @ np.array([0, 0, 0.312, 1]))[:3], M[:3, :3] @ np.array([0, 0, 1.0])
    if n < 0:
        X.add(B._B["пробка"], M @ T_(0, 0, 0.318 + 0.010 * io_(t, T0 + 0.1, POP)) @ R_("y", 300 * dr))
    elif n < 1.6:  # летит над перилами к экрану
        p = o + d * 0.9 * min(n, 0.05) + np.array([0.9 * n, 10.5 * n, 3.3 * n - 2.2 * n * n])
        X.add(B._B["пробка"], T_(*p) @ R_("x", 900 * n) @ R_("z", 260 * n) @ S_(1 + 2.4 * min(n, 1)))
    for i, (x, y) in enumerate(((0.155, -0.155), (0.235, -0.085), (-0.235, 0.075))):
        X.add(B.bokal(), T_(x, y, ZB) @ R_("z", 40 * i))
    if n > 0:  # пена: струя каплями и потёки по горлышку
        q = rnd(21)
        k0 = 1.0 if n < 0.55 else max(0.18, 1 - 1.1 * (n - 0.55))
        for i in range(620):
            b = n - 0.0019 * i
            if b <= 0:
                q.uniform(size=5)
                continue
            b = b % 0.62
            u = q.uniform(size=5)
            sp = (1.35 + 1.15 * u[2]) * k0
            vv = d * sp + np.array([(u[0] - 0.5) * 0.52, (u[1] - 0.5) * 0.52, 0]) * (0.5 + 0.8 * u[3])
            p = o + vv * b - np.array([0, 0, 4.9]) * b * b
            r = (0.0016 + 0.0034 * u[4] ** 2) * (1.0 if b < 0.45 else (0.62 - b) / 0.17)
            if p[2] > ZB:
                X.ball(B.PENA, tuple(p), max(r, 1e-4))
        for i in range(520):  # пузырьки по стеклу
            u = q.uniform(size=4)
            z = 0.312 - min(0.16 * u[1], 0.30 * max(0, n - 0.03) * (0.25 + u[1]))
            r = float(np.interp(z, (0.140, 0.162, 0.184, 0.206, 0.226, 0.246, 0.266, 0.310), (0.0442, 0.0427, 0.0387, 0.0322, 0.0270, 0.0216, 0.0184, 0.0188)))
            a = 2 * pi * u[0]
            p = (M @ np.array([r * cos(a), r * sin(a), z, 1]))[:3]
            X.ball(B.PENA, tuple(p), 0.0016 + 0.0036 * u[2] ** 1.5, tuple((M @ np.array([0.4 * r * cos(a), 0.4 * r * sin(a), z - 0.002, 1]))[:3]))
    s = t - SALUT
    if s > -0.02:  # конфетти из пушек по краям сцены
        q = rnd(5)
        g = Geo()
        for i in range(520):
            u = q.uniform(size=8)
            sd = -1 if i % 2 else 1
            v0 = np.array([sd * (-1.2 - 5.5 * u[0]), -3.0 - 11.0 * u[1], 7.5 + 7.5 * u[2]])
            e = (1 - exp(-1.6 * max(s, 0))) / 1.6
            p = np.array([sd * 8.4, K.HY - 7.0, 1.6]) + v0 * e * 1.5 - np.array([0, 0, 1.7]) * max(s, 0) ** 2
            a = R_("z", 360 * u[3] + 500 * s * (u[4] - 0.5)) @ R_("x", 700 * s * u[5] + 90 * u[6])
            z = 0.075 + 0.055 * u[7]
            P = [tuple(p + a[:3, :3] @ np.array(c)) for c in ((-z, -z * 0.6, 0), (z, -z * 0.6, 0), (z, z * 0.6, 0), (-z, z * 0.6, 0))]
            m = (K.ROZ, K.GOL_, K.ZOL, K.FIO, K.SVT)[i % 5]
            g.face(P, m), g.face(P[::-1], m)
        for i in range(260):  # и прямо перед балконом
            u = q.uniform(size=8)
            p = np.array([-4.5 + 9 * u[0], 1.6 + 9.0 * u[1], 9.6 + 3.5 * u[2] - (3.2 + 1.4 * u[3]) * max(s, 0)]) + 0.10 * np.array([sin(5 * s + 9 * u[4]), cos(4 * s + 7 * u[5]), 0])
            a = R_("z", 360 * u[3] + 400 * s * (u[4] - 0.5)) @ R_("x", 600 * s * u[5] + 90 * u[6])
            z = 0.026 + 0.018 * u[7]
            P = [tuple(p + a[:3, :3] @ np.array(c)) for c in ((-z, -z * 0.6, 0), (z, -z * 0.6, 0), (z, z * 0.6, 0), (-z, z * 0.6, 0))]
            m = (K.ROZ, K.GOL_, K.ZOL, K.FIO, K.SVT)[i % 5]
            g.face(P, m), g.face(P[::-1], m)
        X.add(g.done())
        X.light((0, 24, 5), "ffd8f0", 16, 0.9 * max(0, 1 - 2.2 * s))
    X.light((-0.5, -0.7, ZB + 0.75), "ffd2ec", 1.9, 0.95), X.light((0.75, 0.35, ZB + 0.55), "5ccaff", 1.5, 0.95), X.light((-0.75, 0.5, ZB + 0.5), "ff5cc0", 1.5, 0.9)
    if 0 < n < 0.4:
        X.light(tuple(o + d * 0.05), "fff0d0", 0.9, 1.1 * (1 - n / 0.4))
    w = io_(t, POP + 0.18, POP + 0.85)
    if w < 0.98:
        kino.focus(v[0], (0, 0.02, ZB + 0.22), near=0.25, far=0.30, rf=15 * (1 - w), rn=8 * (1 - w), k=0.9)
    else:
        z = float(np.linalg.norm(v[0] - np.array([0, 0, ZB + 0.2])))
        kino.dof(300, 400, 0.1, z + 0.2, z + 3.0, 5.0)
    kino.look(vin=0.30, con=0.20, sat=1.12, bloom=0.16)
    return _D["пл"], X, v, ((0, 0.0, ZB), 1.4), None, K.luchi(v, t, POP, 0.55 + 0.45 * w)


s1.build = init

# ------------------------------------------------------------ Миша Вуду
UP, DN = T2 - 0.02, FALL - 0.24
GOV = [(UP + 0.46, 8, OCH - 0.10 - UP - 0.46)]
ZS = 1.14  # верх стойки над полом
VV = np.array([0.0, 0.0, ZS])
HAL = np.array([-2.6, 7.0, 1.01])  # где стойка стоит в большом зале


def svet_kluba(sad=0.0, vsp=0.0):
    """Свет клуба на человеке: слева розовый, справа голубой, посередине темнее. sad — всё зеленеет, vsp — вспышка."""
    smes = lambda a, b, u: "".join("%02x" % int(round(int(a[i : i + 2], 16) * (1 - u) + int(b[i : i + 2], 16) * u)) for i in (0, 2, 4))
    return svet_komnaty(teplo=smes("ff58b4", "c8ff70", 0.75 * sad), holod=smes("48b8ff", "58e08c", 0.6 * sad), fon=0.62 + 0.10 * vsp, lampa=(-27, 2), okno=(27, -6), kt=0.50 + 0.16 * vsp, kh=0.52, r=36, niz=0.30, nizy=(26, 60), gran=0.55)


def misha(t, v):
    """Хлопнул ладонями по стойке, подтянулся и навалился на неё; говорит, вскинул голову — очки упали на нос.
    Потом его мутит: одной рукой держится за стойку, другой зажал рот и ушёл вниз. Рука так и осталась на стойке."""
    n = t - T3
    kach = min(1, max(0, n) * 2.2) * (1 - io_(t, FALL - 0.30, FALL - 0.10))
    up, dn = back(t, UP + 0.12, UP + 0.50, 1.3), max(0.0, (t - DN) / 0.24) ** 2.2 if t > DN else 0.0
    dn = min(1.0, dn)
    sad = io_(t, T3 + 0.05, T3 + 0.70)
    gl = gorb(t, SLIP + 0.16, SLIP + 0.38) + gorb(t, FALL - 0.32, FALL - 0.10)
    talk = rech(t, slogi(*GOV)) if UP + 0.46 < t < OCH - 0.08 else 0.0
    d = min(1.0, max(0.0, (t - OCH - 0.17) / 0.12)) ** 1.6
    kiv = io_(t, OCH + 0.02, OCH + 0.15) * (1 - io_(t, OCH + 0.19, OCH + 0.30))
    m_ = t - OCH - 0.29
    sh_ = d - (0.10 * abs(sin(m_ * 24)) * exp(-m_ * 10) if m_ > 0 else 0) + 0.10 * max(0.0, back(t, SLIP - 0.08, SLIP + 0.16, 1.3))
    ver = 1 - min(1.0, up)
    x = 0.016 * sin(t * 1.35) * (1 - ver) + 0.040 * sin(n * 5.6 + 0.4) * kach
    z = 0.292 - 0.62 * ver - 0.64 * dn - 0.022 * gl + 0.004 * sin(t * 2.3) - 0.012 * sad
    P = dict(dx=1.1 * sin((t - UP) * 5.2) * (talk > 0.05) * (1 - sad), look=0.1 * sin(t * 1.7), nod=1.1 * talk - 2.4 * kiv + 1.2 * gorb(t, OCH + 0.24, OCH + 0.52) + 1.2 * sad + 2.2 * gl, tilt=0.05 * sin(t * 2.1) * (1 - sad) - 0.05 * sad,
             talk=0.95 * talk + 0.25 * gl, teeth=1 if OCH + 0.30 < t < T3 + 0.05 else 0, mouth="sick" if sad > 0.3 else "smile", open=(0.42 - 0.20 * sad) * morg(t, UP + 0.62, OCH - 0.02, T3 + 0.30, SLIP + 0.30) + 0.35 * io_(t, SLIP + 0.16, SLIP + 0.30) * (1 - io_(t, SLIP + 0.36, SLIP + 0.6)),
             by=-0.7 * kiv - 0.3 * talk, bi=-1.1 * sad, bo=0.7 * sad, shades=sh_, sw=0.7 * sin(t * 5.6) * (0.3 + kach))
    nk = np.array([x, 0.205 + 0.05 * ver - 0.045 * dn, z + ZS])
    m = Tyazh(v, "misha", nk, P, k=1.0, roll=4.0 * sin(n * 5.6 + 0.4) * kach, svet=svet_kluba(sad, 1 - io_(t, NEON, NEON + 0.35) if t > NEON else 0.0), L=(-0.55, -0.40, 0.73), rim=("#8fe4ff", -2.6, 1.4, 0.55))
    h = ZS + 0.046
    # ладони ложатся на стойку через её дальний край: сначала вверх, потом вперёд и вниз — удар
    def lad(s_, x0, y0, t0):
        a, b = io_(t, t0, t0 + 0.10), io_(t, t0 + 0.07, t0 + 0.17)
        p = np.array([s_ * 0.225, 0.165, ZS - 0.26])
        p = vlerp(p, (s_ * 0.215, 0.150, ZS + 0.155), a)
        return np.asarray(vlerp(p, (x0, y0, h), b))

    # левая для нас: машет, ложится, потом зажимает рот
    wv = io_(t, UP + 0.40, UP + 0.58) * (1 - io_(t, OCH - 0.12, OCH + 0.12))
    a = 0.30 * sin((t - UP) * 11)
    A = lad(-1, -0.135, -0.075, UP)
    A = np.asarray(vlerp(A, nk + np.array([-0.275, -0.115, 0.010]), wv)) + np.array([0, 0, 0.0])
    rt = io_(t, SLIP - 0.04, SLIP + 0.16)  # ладонь ко рту
    Ug = m.at(-9.5, 9.0, 0.105)  # запястье у подбородка сбоку
    A = np.asarray(vlerp(A, Ug, rt)) + np.array([-0.03, -0.05, 0]) * sin(pi * rt)
    f, k_ = vlerp((0.42, -0.90, -0.13), (0.10 + 0.5 * a, -0.10, 1.0), wv), vlerp((0.05, -0.13, 1), (0.05, 1.0, 0.12), wv)
    hv = io_(t, UP + 0.09, UP + 0.17)  # пока поднимаются, пальцы смотрят вверх
    f, k_ = vlerp((0.10, -0.25, 1.0), f, hv), vlerp((0.0, 1.0, 0.25), k_, hv)
    f, k_ = vlerp(f, (0.90, 0.02, 0.46), rt), vlerp(k_, (0.10, -1.0, 0.12), rt)
    if rt > 0.5:
        ps = [("relax", 1.0)]
    elif rt > 0:
        ps = [("press", 0.5 - rt), ("relax", 0.5 + rt)]
    else:
        ps = [("press", 0.55 * (1 - wv)), ("relax", 0.45 * (1 - wv)), ("open2", wv)] if wv > 0 else [("press", 0.55), ("relax", 0.45)]
    R1 = lezhit(-1, A, ps, f, k_, ZS if rt < 0.5 else None, pole3=vlerp(vlerp((-1.0, 0.15, -0.45), (-0.75, 0.0, -1.0), wv), (-0.65, -0.10, -1.0), rt), z=2, left=False)
    if R1["stol"] is None:
        R1.pop("stol")
    # правая для нас: лежит и держит вес до самого конца
    s_ = io_(t, FALL - 0.02, FALL + 0.16)
    B = lad(1, 0.150, -0.060, UP + 0.03) + np.array([0.030 * s_, 0.018 * s_, 0.0])
    f2, b2 = vlerp((-0.46, -0.88, -0.13), (-0.30, -0.94, -0.16), s_), (-0.05, -0.13, 1)
    hv = io_(t, UP + 0.12, UP + 0.20)
    f2, b2 = vlerp((-0.10, -0.25, 1.0), f2, hv), vlerp((0.0, 1.0, 0.25), b2, hv)
    # ушёл вниз: предплечье так и лежит на стойке, плечо уже за ней
    R2 = lezhit(1, B, [("press", 0.55 + 0.35 * s_), ("relax", 0.45 - 0.35 * s_)], f2, b2, ZS, pole3=vlerp((1.0, 0.15, -0.45), (0.55, 1.0, 0.35), dn), lu=1 + 1.1 * dn, z=1)
    if t < UP + 0.18:  # ещё тянется снизу: локоть под стойкой
        R2.pop("stol")
        R2["pole3"] = (0.6, 0.0, -1.0)
    m.ruki([R1, R2])
    return m


def ochki(t, v):
    """Очки Миши подпрыгнули и лежат на стойке."""
    n = t - FALL + 0.04
    z = 0.052 + (0.17 * max(0.0, 1 - (n / 0.16) ** 2) if n < 0.16 else 0.030 * abs(sin((n - 0.16) * 16)) * exp(-(n - 0.16) * 9))
    return Chel(v, "mochki", np.array([-0.02, -0.075, z + ZS]), {}, k=0.95, roll=-7 + 26 * exp(-max(0, n) * 8) * sin(n * 20), noarm=0) if n > 0 else None


VYV = T_(0, 0.30, ZS + 0.74)


def zalfar(t, v, soft, sila=0.8, ekr=None):
    """Большой зал за спиной у Миши."""
    H = Heap()
    E, A = np.asarray(v[0], "f8") + HAL, np.asarray(v[1], "f8") + HAL
    w = (E, A, v[2], v[3])
    K.zal(H, t, E, T2, "узор" if ekr is None else ekr)
    return Far((K._K["pl"], H, w, ((0, 14, 2), 16.0)), soft=soft, dim=0.96, over=(lambda f: lambda c: f(c))(K.luchi(w, t, T2, sila, True)))


def meloch(X, t):
    """Что стоит на стойке: ведёрко с той же бутылкой, бокал, стакан."""
    V = T_(-0.550, 0.012, ZS)  # подальше от локтя
    X.add(B.vedro(), V).add(B._B["бут"], V @ T_(0.012, -0.006, 0.075) @ R_("y", 13) @ R_("x", 4) @ R_("z", 30))
    X.add(B.bokal(), T_(0.455, -0.03, ZS) @ R_("z", 20))


def s2(t):
    """Миша выскакивает из-за стойки, загорается вывеска, очки падают на нос."""
    X = Kucha()
    X.add(B.stoyka(), T_(0, 0, ZS))
    n = t - NEON
    B.vyveska(X, VYV @ R_("y", 1.6 * sin(t * 2.1)), n > 0 and (n < 0.05 or 0.10 < n < 0.15 or n > 0.20) or t < NEON - 0.35 and int(t * 11) % 3 == 0)
    meloch(X, t)
    X.light((-0.32, -0.55, ZS + 0.70), "ffe0c8", 1.40, 1.0, (0.40, 0.62, -0.68), 0.45), X.light((0.50, 0.05, ZS + 0.36), "5cc8ff", 0.95, 1.0), X.light((-0.50, 0.10, ZS + 0.34), "ff5cc0", 0.95, 0.9)

    def kam(t):
        u = io_(t, T2 + 0.05, OCH + 0.10)
        return VV + vlerp((0.13, -1.46, 0.37), (-0.05, -1.62, 0.38), u), VV + vlerp((0.02, 0.1, 0.20), (0.0, 0.1, 0.245), u), mix(27.5, 29, u), mix(-3.0, 1.0, u)

    v, tq = kam(t), kadr(t)
    m = odin(("м2", tq), lambda: misha(tq, kam(tq)))
    X.shade = m.ten()
    kino.look(vin=0.30, con=0.18, sat=1.10, bloom=0.16)
    return [zalfar(t, v, 5.0), Near((_D["пл"], X, v, ((0, 0.0, ZS + 0.2), 0.95)), line=0.006, key=118), m.kontakt(118, v, ZS), sloy11(m, 118, v)]


def s3(t):
    """Клуб качается вместе с Мишей, он ныряет под стойку, очки остаются лежать."""
    X = Kucha()
    n, m_ = t - T3, t - FALL
    X.add(B.stoyka(), T_(0, 0, ZS))
    B.vyveska(X, VYV @ R_("y", 4 * sin(n * 3.4 + 0.6)), int(t * 15) % 9 != 0, "з")
    meloch(X, t)
    B.stakan(X, (0.345, -0.215, ZS), t, T3 + 0.30)
    X.light((-0.32, -0.55, ZS + 0.70), "dcffc8", 1.40, 0.95, (0.40, 0.62, -0.68), 0.45), X.light((0.50, 0.05, ZS + 0.36), "7cff9c", 0.95, 0.8), X.light((-0.50, 0.10, ZS + 0.34), "b05cff", 0.95, 0.9)

    def kam(t):
        n = t - T3
        f, u = io_(t, FALL - 0.20, FALL + 0.24), io_(t, T3, FALL)
        sh = shake(t, [(FALL - 0.02, 0.006, 5.0)])
        return VV + np.array([-0.07 + 0.05 * u, -1.60 + 0.06 * u + 0.10 * f, 0.40 + 0.03 * u + 0.10 * f]) + sh, VV + np.array([0.0, 0.08, 0.235 - 0.17 * f]) + sh * 0.6, 29, 7.0 * sin(n * 3.4) * (1 - 0.9 * f)

    v, tq = kam(t), kadr(t)
    m = odin(("м3", tq), lambda: misha(tq, kam(tq)))
    o = odin(("о3", tq), lambda: ochki(tq, kam(tq)))
    X.shade = m.ten()
    kino.look(vin=0.34, con=0.18, sat=1.02, bloom=0.16)
    return [zalfar(t, v, 8.0), Near((_D["пл"], X, v, ((0, 0.0, ZS + 0.2), 0.95)), line=0.006, key=119), m.kontakt(119, v, ZS), sloy11(m, 119, v)] + ([sloy11(o, 119, v, eps=0.1)] if o is not None else [])


s2.build = s3.build = init
SHOTS = [(s1, T0, ("рывок", 40, 0, 0.11)), (s2, T2, ("рывок", 0, -34, 0.11)), (s3, T3, None)]
import baza

TITLES = [(q, min(e, DUR)) for q, e in baza.TITLES if T0 - 0.1 < q[0][1] < DUR - 0.1]
top = lambda c, t: None

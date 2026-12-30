"""Сцена 23, новые кадры (30.12): пакет съезжает с лица; полигон до горизонта и Москва; телефон звонит в мусоре; звонок «Юля» в руке; отдел полиции; ботинок с мусора на асфальт; нос на ладони; человек идёт к городу обычным шагом."""
from obsch14 import *
import figury15  # новая Юля: тёмные длинные волосы
import copy, kit, skia, svalka23 as SV, otdel23 as OT, iphone14 as IP, hlam20 as HL, musor as Mu, f12, f20, yulya11 as YU, yulya14 as YU14, bolnitsa11 as BO, rty14 as RT_, kozha11 as Zh, nogi11 as N11, begun11 as Bg, hodba23 as HD, s14 as S14, vremya14 as VR
from svalka23 import H, DX, vorony, stai
from s20_kadry import tresk, trub
from f12 import _Q as DV
import hvat14 as HV
from hvat14 import Hvat, palka
from forma import grid, rbox

import kist10

_K = {}
kist10.POZY.setdefault("gnezdo14", dict(index=(5, 20, 26, 16), middle=(0, 22, 28, 18), ring=(-5, 26, 30, 20), little=(-10, 32, 32, 22), thumb=(6, 14, 6, 22, 20)))


# ------------------------------------------------------------ экраны
def fon_zv(c, w=388):
    c.drawRect(skia.Rect.MakeWH(w, 826), pt(sh=lin(0, 0, 0, 826, ["6c4cb8", "c0588c", "3c1c54"])))
    for x, y, r, k in ((70, 640, 150, "ff9c70"), (330, 380, 170, "8c7cf0"), (200, 760, 130, "ff6c94")):
        c.drawCircle(x, y, r, pt(k, 0.35, blur=60))


def vhod(i):
    """Входящий: «Юля», две кнопки; i — такт дрожания."""

    def f(c):
        fon_zv(c)
        for r, a in ((112 + 9 * (i % 3), 0.16), (96 + 6 * (i % 3), 0.22)):
            c.drawCircle(194, 262, r, pt("ffffff", a))
        IP.ava_yuli(c, 194, 262, 82)
        lab(c, "Юля", 194, 408, 66, BLACK(), pt("ffffff")), lab(c, "звонит…", 194, 462, 25, BOLD(), pt("ffe4f0"))
        for x, k, a, s in ((92, "ff3b30", 135, "Отклонить"), (296, "34c759", 0, "Ответить")):
            z = 1 + (0.05 * (i % 2) if x > 200 else 0)
            c.drawCircle(x, 676, 41 * z, pt(k)), trub(c, x, 678, a, 1.05), lab(c, s, x, 742, 17, BOLD(), pt("ffffff"))
        tresk(c, 285, 190, 7, 9)

    return f


def razg(sek, vol):
    """Разговор: таймер, голос полосками."""

    def f(c):
        fon_zv(c)
        IP.ava_yuli(c, 194, 216, 74)
        lab(c, "Юля", 194, 346, 62, BLACK(), pt("ffffff")), lab(c, f"00:{sek:02d}", 194, 398, 26, BOLD(), pt("ffe4f0"))
        q = np.random.default_rng(vol + 3)
        for i in range(15):
            a = 10 + (62 * q.random() * sin(pi * (i + 0.5) / 15) if vol else 0)
            c.drawPath(rr(194 - 7 * 16 + 16 * i - 4.5, 480 - a / 2, 9, a, 4.5), pt("ffffff", 0.92))
        for i, s in enumerate(("звук", "текст", "динамик")):
            x = 194 + 104 * (i - 1)
            c.drawCircle(x, 592, 32, pt("ffffff", 0.18 if i < 2 else 0.92)), lab(c, s, x, 642, 14, BOLD(), pt("ffe4f0"))
            kr = pt("ffffff" if i < 2 else "4c2050", 1, 3)
            if i == 0:
                c.drawPath(rr(x - 6, 576, 12, 21, 6), kr), c.drawArc(skia.Rect.MakeLTRB(x - 12, 582, x + 12, 605), 0, 180, False, kr), c.drawLine(x, 605, x, 611, kr)
            elif i == 1:
                [c.drawCircle(x - 9 + 9 * a, 584 + 9 * b, 2.4, pt("ffffff")) for a in range(3) for b in range(3)]
            else:
                c.drawPath(kit.poly([(x - 13, 587), (x - 6, 587), (x + 2, 579), (x + 2, 605), (x - 6, 597), (x - 13, 597)]), pt("4c2050")), c.drawArc(skia.Rect.MakeLTRB(x - 6, 582, x + 10, 602), -50, 100, False, kr)
        c.drawCircle(194, 724, 39, pt("ff3b30")), trub(c, 194, 727, 135)
        tresk(c, 285, 190, 7, 9)

    return f


def init():
    if "готово" in _K:
        return
    SV.init(), OT.init(), BO.init(), f12.init(), S14.init()
    e = {f"з{i}": IP.front(vhod(i), "06:12") for i in range(3)}
    e.update({f"р{i}": IP.front(razg(1 + i // 2, 0 if i == 0 else i), "06:12") for i in range(4)})
    e.update({f"к{i}": IP.front(razg(5 + i // 2, 0 if i == 0 else i), "06:12") for i in range(3)})
    IP.mesto("юля23", e, tn=(1.0, 0.92, 0.92), nebo=((0, "6c5ca8"), (0.5, "d08ca0"), (1, "ffc890")))
    _K["готово"] = 1


# ------------------------------------------------------------ полигон слоями
def poligon(t, v, blizh=(), soft=0.0, dim=1.0, st=True, key=901, Y=None, bd=True):
    """Небо, Москва с солнцем, горы, ближний мусор."""
    pl = SV._S["pl"]
    X, Y = Kucha(), Y or Kucha()
    SV.vid(X, t, bd=bd)
    Y.add(SV._S["земля"]).add(SV._S["вещи"])
    for k in blizh:
        Y.add(SV._S[k])
    n0 = SV.nebo_(v)
    n0.soft = max(0.5, soft)
    E = np.asarray(v[0])
    L = [n0, lambda c, *_: SV.gorod_(c, t, v)]
    if st:
        L.append(lambda c, *_: stai(c, t, v))
    c1, c2 = ((DX, E[1] + 20, 3), 18.0), ((DX, E[1] + 3.4, 1.0), 4.6)
    L += [Near((pl, X, v, c1), line=0.004, key=key, **({"soft": soft} if False else {})), Near((pl, Y, v, c2), line=0.004, key=key + 1)]
    return L


ZL = float(H(0, 0))
PT = np.array([0.20, 1.18])  # где лежит телефон
M_T = lambda dz=0.0, a=0.0: T_(PT[0], PT[1], float(H(*PT)) + 0.118 + dz) @ R_("z", 10 + a) @ R_("x", -56) @ R_("y", 5 + a)


def vokrug(Y, t, zv=True):
    """Что лежит вокруг телефона."""
    z = float(H(*PT))
    dr = 0.0012 * sin(95 * t) if zv else 0.0
    q = lambda nm, x, y, h, a, k=1.0: Y.add(HL.vesh(nm), T_(PT[0] + x, PT[1] + y, z + h) @ R_("z", a[2]) @ R_("x", a[0]) @ R_("y", a[1]) @ S_(k))
    for x, y, r_, k, nm in ((0.02, 0.00, 20, 1.0, "газета"), (-0.20, 0.06, 74, 1.0, "газета"), (0.22, -0.10, -30, 1.0, "газета"), (-0.04, -0.26, 10, 1.1, "газета"), (-0.30, -0.22, 130, 1.0, "газета"), (0.30, 0.20, 50, 1.1, "газета"), (0.02, 0.30, -12, 1.2, "газета"), (0.24, -0.38, 80, 1.1, "газета"), (-0.10, -0.52, 30, 1.2, "газета")):
        q(nm, x, y, 0.045 + 0.004 * (r_ % 3), (3 + r_ % 5, r_ % 7 - 3, r_), k)
    q("пицца", -0.27, 0.24, 0.06, (16, 6, 24), 0.85), q("кожура", -0.128 + dr, -0.075, 0.075, (4, -6, 140), 0.95), q("банка", 0.155, 0.02, 0.095, (90, 0, 62)), q("чипсы", 0.17, 0.17, 0.10, (30, -10, -30), 0.9)
    q("бутылкак", -0.20, 0.10, 0.09, (84, 0, 40), 0.95), q("молоко", 0.25, -0.12, 0.08, (80, 20, 30), 0.9), q("банка", -0.16, -0.24, 0.085, (90, 0, 118), 0.95), q("вода", 0.10, 0.34, 0.09, (86, 0, 70), 0.9)
    Y.add(SV.meshok(2, 1, 60, 34), T_(PT[0] + 0.44, PT[1] + 0.32, z + 0.16) @ R_("z", 40) @ R_("x", 14) @ S_(0.26)), Y.add(SV.meshok(1, 2, 60, 34), T_(PT[0] - 0.52, PT[1] + 0.42, z + 0.15) @ R_("z", 200) @ R_("x", 10) @ S_(0.27)), Y.add(SV.meshok(0, 3, 60, 34), T_(PT[0] - 0.02, PT[1] + 0.60, z + 0.20) @ R_("z", 100) @ R_("x", 8) @ S_(0.30))


# ------------------------------------------------------------ 1: темнота, пакет, небо
def neb(t, TS, T1):
    """Чёрное. Пакет съезжает с лица — рассветное небо, над тобой ходят птицы."""
    init()
    n = t - TS
    k = io_(t, TS + 0.15, T1)
    E = np.array([0.0, 0.0, ZL + 0.26 + 0.004 * sin(2.4 * t)])
    v = (E, np.array([0.10, mix(1.30, 2.6, k), ZL + mix(3.0, 2.4, k)]), 60.0, 4.0 * (1 - k))
    L = poligon(t, v, ("мелочь",))
    u = in_(n, -0.12, 0.52, 1.6)
    if u < 1:  # мешок лежал на лице: ткань у самых глаз, потом уходит вбок
        Z = Kucha()
        d = un(v[1] - E)
        r_ = un(np.cross(d, [0, 0, 1]))
        p = E + d * (0.50 + 0.10 * u) + r_ * (1.05 * u) - np.array([0, 0, 0.16 * u])
        Z.add(Mu.bag(2, 2), T_(*p) @ R_("y", 58 * u) @ R_("x", 62) @ S_(0.56))
        Z.light(tuple(E + [0.10, 0.05, 0.05]), "ffb890", 0.9, 1.3), Z.light(tuple(p + [0.4, 0.4, 0.6]), "ffd0a0", 1.2, 1.2)
        L.append(Near((SV._S["pl"], Z, v, (tuple(p), 0.8)), line=0.004, key=911))

    def par(c, *_):  # тёплое дыхание на холоде
        a = gorb(t, TS + 1.0, TS + 2.1)
        for i in range(6):
            c.drawPath(ell(540 + 40 * sin(2 * i) + 30 * n * i, 1500 - 150 * n - 95 * i, 150 + 26 * i + 60 * n, 90 + 18 * i), pt("ffe8e8", 0.10 * a, blur=46))

    kino.look(vin=0.30, con=0.12, sat=1.08, bloom=0.26)
    return [*L, par]


def mir_(t, T0, T1):
    """«Ты живой»: сел. Горы мусора, бульдозер, вороны, а за всем этим Москва."""
    init()
    n = t - T0
    k = io_(n, 0.0, 0.85)
    E = np.array([0.0, 0.0, ZL + mix(0.50, 1.02, k) + 0.004 * sin(2.6 * t)])
    v = (E, np.array([0.45, 9.0, ZL + mix(2.8, 1.75, k)]), mix(56.0, 50.0, io_(n, 0, T1 - T0)), 1.5 * (1 - k))
    Y = Kucha()
    vk = [(-1.7, 3.3, 0, 40, T0 + 0.75), (-1.25, 3.9, 0, -20, T0 + 0.85), (1.6, 4.2, 0, 200, None), (2.5, 5.0, 0, 120, T0 + 1.0)]
    vorony(Y, t, [(x, y, float(H(x, y)) + 0.30, a, tv) for x, y, _, a, tv in vk])
    kino.look(vin=0.26, con=0.12, sat=1.10, bloom=0.26)
    return poligon(t, v, ("мелочь",), Y=Y, key=903)


# ------------------------------------------------------------ 2: телефон в мусоре
def tm(t, T0, T1, TZV):
    """«И где-то в мусоре звонит твой телефон»: взгляд ищет, под газетой светится и дрожит экран, рядом ворона."""
    init()
    n = t - T0
    k = io_(n, 0.10, 0.95)
    z0 = float(H(*PT))
    A = vlerp(np.array([1.25, 1.75, z0 + 0.15]), np.array([PT[0] + 0.01, PT[1], z0 + 0.10]), k)
    E = vlerp(np.array([0.42, 0.12, ZL + 0.86]), np.array([0.17, 0.82, z0 + 0.44]), io_(n, 0.10, 1.35))
    v = (E + np.array([0, 0, 0.003 * sin(5 * t)]), A, mix(46.0, 34.0, k), -2.0 + 3 * k)
    zv = t > TZV and (t - TZV) % 1.1 < 0.72
    dr = sin(92 * t) if zv else 0.0
    pl = SV._S["pl"]
    Y, R = Kucha(), Kucha()
    Y.add(SV._S["земля"]).add(SV._S["вещи"]).add(SV._S["мелочь"]), vokrug(Y, t, zv)
    vz = T0 + 1.55
    vorony(Y, t, [(PT[0] - 0.27, PT[1] + 0.26, z0 + 0.115, 215, vz)])
    Mt = M_T(0.0016 * abs(dr), 1.6 * dr)
    sv = 0.9 if zv else 0.45
    p = (Mt @ np.array([0, -0.10, 0.02, 1]))[:3]
    if t > TZV - 0.05:
        Y.light(tuple(p), "ff8cc8", 0.36, 0.55 * sv)
    R.add(IP.telefon("юля23", f"з{int(t * 8) % 3}"), Mt)
    R.light(tuple(p), "ffc0d8", 0.3, 0.5)
    X = Kucha()
    SV.vid(X, t)
    kino.look(vin=0.36, con=0.14, sat=1.08, bloom=0.20)
    ob = io_(t, TZV - 0.10, TZV + 0.12)
    q = v_sloy(IP._M["юля23"]["pl"], R, v, (tuple(p), 0.4), 914, L=(0.30, -0.60, 0.72), line=0.002)
    G = Kucha()  # кожура лежит на углу телефона
    G.add(HL.vesh("кожура"), Mt @ T_(-0.046, -0.010, -0.082) @ R_("x", 90) @ R_("z", 190) @ S_(0.42))
    G.light(tuple(p), "ff8cc8", 0.36, 0.4 * sv)

    def temno(c, *_):
        if ob < 1:
            c.drawPaint(pt("100818", 0.0))

    return [Near((pl, X, v, ((DX, 18, 2), 16.0)), line=0.004, key=912), Near((pl, Y, v, (tuple(A), 1.2)), line=0.003, key=913), q, Near((pl, G, v, (tuple(p), 0.4)), line=0.003, key=915)]


# ------------------------------------------------------------ 3: телефон в руке
def tel(v, Mt, ekran, sd=1, key=922, R=None, pole=None):
    R = Kucha() if R is None else R
    R.add(IP.telefon("юля23", ekran), Mt)
    m = pov(np.asarray(v[0]), dz=-0.26, dy=-0.10, lean=4)
    IP.v_ruke(sd).ruka(m, Mt, pole or (-0.8 if sd > 0 else 0.8, -0.2, -0.6))
    m.v_scenu(R)
    p = (Mt @ np.array([0, -0.14, 0.02, 1.0]))[:3]
    R.light(tuple(p), "ffb0cc", 0.40, 0.6), R.light(tuple(p + [0.5, 0.35, 0.45]), "ffc890", 1.1, 0.9), R.light(tuple(p + [-0.4, -0.3, 0.4]), "c8b8ff", 0.9, 0.35)
    return v_sloy(IP._M["юля23"]["pl"], R, v, (tuple(p), 0.4), key, L=(0.35, -0.60, 0.72), line=0.0025)


def razmyto(L, s):
    """Слои полигона не в фокусе: собираем их в один и размываем."""

    def f(c, w_=None, k_=None, *a):
        pass

    return L


def dal_fon(t, v, s=14.0, bd=True):
    """Полигон позади руки, вне фокуса: небо и Москва мягкие, горы тоже."""
    pl = SV._S["pl"]
    X = Kucha()
    SV.vid(X, t, bd=bd), X.add(SV._S["земля"]).add(SV._S["вещи"])
    w = SV._S["пл мск"] if "пл мск" in SV._S else None
    X.add(SV._S["москва2"])
    return Far((pl, X, v, ((DX, 14, 2.5), 14.0)), soft=s, dim=1.0)


def vr(t, T0, T1, TOT):
    """Берёшь телефон: экран разбит, «Юля звонит…», сдвигаешь зелёную — пошёл разговор."""
    init()
    n = t - T0
    E = np.array([0.0, 0.0, ZL + 1.02])
    v = (E + np.array([0.002 * sin(2 * t), 0, 0.003 * sin(2.3 * t)]), E + np.array([0.0, 1.0, mix(-0.24, -0.20, io_(n, 0, 1.2))]), mix(48.0, 42.0, io_(n, 0.2, T1 - T0)), 1.0 * sin(1.3 * t))
    pod = 1 - (1 - cl(n / 0.42)) ** 2.4
    zv = t < TOT and (t * 1.0) % 1.1 < 0.72
    dr = sin(92 * t) if zv else 0.0
    Mt = T_(E[0] + 0.004 + 0.0008 * dr, E[1] + 0.300 - 0.02 * io_(n, 0.3, 1.6), E[2] - 0.070 - 0.34 * (1 - pod)) @ R_("z", 5) @ R_("x", -12 - 26 * (1 - pod)) @ R_("y", -5 + 1.2 * sin(1.7 * t) + 0.5 * dr)
    ek = f"з{int(t * 8) % 3}" if t < TOT else f"р{1 + int(t * 7) % 3 if t > TOT + 0.35 else 0}"
    kino.look(vin=0.32, con=0.13, sat=1.08, bloom=0.20)
    return [dal_fon(t, v, 12.0), tel(v, Mt, ek)]


# ------------------------------------------------------------ 4: отдел полиции
def _yulin(R, L):
    """Рукава и кожа невидимого тела становятся Юлиными."""
    Z = {Ob.MAT["maks"]["tkan"]: YU_T(), Ob.MAT["maks"]["rub"]: YU_M(), Ob.MAT["maks"]["kist"]: Ob.MAT["yulya"]["kist"]}
    for i in range(L, len(R.G)):
        G2 = np.array(R.G[i])
        for a, b in Z.items():
            G2[np.asarray(R.G[i]) == a] = b
        R.G[i] = G2


SVIT = mat2("8c5cd0", "5c3898", "2c1858", "180c34", "d8b8ff", "4c2c84", hard=0, hiw=0.08, line=0.45)
MANZ = mat2("b48cf0", "8460c4", "402878", "201440", "f0dcff", "6c4cac", hard=0, hiw=0.08, line=0.45)
YU_T, YU_M = lambda: SVIT, lambda: MANZ


def ot1(t, T0, T1):
    """«Это Юля»: стол дежурного. Протокол на Юлю, фуражка, наручники; трубка снята, витой шнур натянут за край кадра."""
    init()
    n = t - T0
    k = io_(n, 0, T1 - T0)
    X = Kucha()
    OT.komnata(X, t, bez=("решётка",))
    X.add(OT.shnur((-0.32, 1.80, 0.82), (-0.02, 1.18, 1.22 + 0.006 * sin(6 * t)), 30, 0.0095, 0.10))
    X.light((-0.95, 1.80, 1.15), "ffe0a8", 0.9, 0.9), X.light((-0.30, 1.25, 1.65), "fff4e0", 1.7, 1.0)
    v = (np.array([-0.42 + 0.03 * k, 0.99 + 0.05 * k, 1.34 - 0.05 * k]), np.array([-0.44 + 0.02 * k, 1.665, 0.80]), 45.0 - 3 * k, 2.0 - 1.5 * k)
    kino.look(vin=0.36, con=0.15, sat=1.06, bloom=0.12)
    return [Near((OT._O["pl"], X, v, ((-0.5, 1.7, 0.9), 0.9)), line=0.003, key=931)]


def ot2(t, T0, T1):
    """«Я в полиции»: решётка, её рука держит прут; за ней вывеска, плакат с митинга, мигалка в окне."""
    init()
    n = t - T0
    k = io_(n, 0, T1 - T0)
    X, R = Kucha(), Kucha()
    OT.komnata(X, t)
    v = (np.array([0.16 - 0.05 * k, -0.40 + 0.05 * k, 1.46]), np.array([0.05, 2.4, 1.34]), 50.0 - 2 * k, 0.0)
    m = pov(np.array([0.06, -0.02, 1.52]), dz=-0.22, dy=-0.10, lean=2)  # тело ближе камеры: иначе рука не достаёт до прута
    for sd, x, z in ((1, -0.13, 1.30), (-1, 0.26, 1.38)):
        if ("прут", sd) not in _K:
            f = un(np.array([0.42 * sd, 0.90, 0.10]))
            _K["прут", sd] = Hvat(f"прут{sd}", sd, np.array([-0.050 * sd, -0.078, -0.01]), f, un(np.array([-0.90 * sd, 0.42, 0.0])), palka([(0, 0, -0.4), (0, 0, 0.4)], 0.0105), razv=(3, 0, -2, -5))
        if sd == 1:
            _K["прут", sd].ruka(m, T_(x, 0.40, z + 0.004 * sin(3 * t)), (-0.7, -0.6, -0.5))
    m.v_scenu(R)
    _yulin(R, 0)
    s = 0.5 + 0.5 * sin(2 * pi * 1.25 * t)
    R.light((-0.6, -0.1, 1.9), "f0f4ff", 1.2, 0.8), R.light((0.7, 0.9, 1.8), "4c7cff" if s > 0.5 else "ff4c50", 1.1, 0.5 + 1.2 * abs(s - 0.5))
    X.add(OT._O["решётка"]) if False else None
    kino.look(vin=0.38, con=0.16, sat=1.06, bloom=0.12)
    return [Near((OT._O["pl"], X, v, ((0, 1.6, 1.4), 2.4)), line=0.003, key=932), v_sloy(OT._O["pl"], R, v, ((-0.1, 0.35, 1.3), 0.6), 933, L=(-0.5, -0.5, 0.75), tn=(0.86, 0.84, 0.98, 1.0, 0.5))]


TRK, TRS = 0.86, -1.0  # размер трубки; с какой стороны ручки пальцы


def _trubka_u_uha(m):
    """Матрица трубки: верхняя чашка лежит на ухе, нижняя у рта, ручка снаружи щеки."""
    uh, rt, sr = m.lic(-80, 14, 8), m.lic(-58, 84, 96), m.lic(0, 14, 8)
    ax = un(uh - rt)
    z = uh - sr
    z = un(z - ax * (z @ ax))
    M = np.eye(4)
    M[:3, 0], M[:3, 1], M[:3, 2] = ax, np.cross(z, ax), z
    M[:3, 3] = uh - ax * 0.088 * TRK + z * 0.032 * TRK
    return M


def yul(t, T0, T1, SL):
    """«Заберёшь меня?»: Юля живая, один раз и коротко. Трубка у уха, шнур, за спиной решётка и мигалка."""
    init()
    k = io_(t, T0, T1)
    o, f, zh = RT_.rech(t, SL)
    v = (np.array([0.06 - 0.03 * k, -0.62 + 0.07 * k, 1.455]), np.array([0.035, 1.0, 1.415]), 23.0 - 1.4 * k, 0.0)
    mrg = max(gorb(t, T0 + 0.18, T0 + 0.33), gorb(t, T0 + 0.86, T0 + 1.0))
    P = dict(open=0.48 * (1 - 0.94 * mrg), mouth="spok", talk=0.95 * o, wi=f, szh=zh, by=-0.05 - 0.10 * io_(t, T0 + 0.5, T0 + 0.8), bi=-0.42, bo=0.10, browUp=0.0, look=mix(-0.35, 0.02, io_(t, T0 + 0.30, T0 + 0.42)), lookY=mix(0.16, 0.02, io_(t, T0 + 0.30, T0 + 0.42)))
    m = Obem("yulya", np.array([0.02, 0.60, 1.40 + 0.003 * sin(2.2 * t)]), P, lean=2, roll=-1.0, yaw=mix(15, 7, io_(t, T0 + 0.3, T0 + 0.7)), nod=mix(8, 2, io_(t, T0 + 0.3, T0 + 0.7)) + 1.5 * o, tilt=-7, k=0.94, L=(-0.70, -0.55, 0.46))
    Mt = _trubka_u_uha(m)
    if "трубка" not in _K:  # рука обнимает ручку: ладонь снаружи, четыре пальца спереди, большой сзади
        k_ = TRK
        ruchka = np.array([(x, 0, 0.0245 * (1 - (abs(x) / 0.088) ** 2.4)) for x in np.linspace(-0.085, 0.085, 25)]) * k_
        _K["трубка"] = Hvat("трубка", -1, np.array([-0.012, TRS * -0.078, 0.052]), un(np.array([0.16, TRS, 0.0])), un(np.array([0.0, 0.10 * TRS, 1.0])), HV.vmeste(palka(ruchka, 0.0118 * k_), HV.shar((-0.088 * k_, 0, -0.008 * k_), 0.0275 * k_), HV.shar((0.088 * k_, 0, -0.008 * k_), 0.0275 * k_)), razv=(3, 0, -2, -5))
    _K["трубка"].ruka(m, Mt, (-0.55, 0.05, -1.0))
    m.ruka(1, np.array([0.235, 0.56, 0.86]), [("relax", 1.0)], un(np.array([0.0, -0.10, -1.0])), un(np.array([1.0, -0.2, 0.0])), None, (0.6, 0.7, -0.2))
    X = Kucha()
    m.v_scenu(X), YU.pryadi(X, m, t)
    X.add(OT.trubka_(), Mt @ S_(TRK))
    A = (Mt @ np.array([-0.110 * TRK, 0, -0.012 * TRK, 1]))[:3]
    X.add(OT.shnur(A, A + np.array([-0.10, 0.06, -0.42]), 26, 0.0085, -0.02))
    s = 0.5 + 0.5 * sin(2 * pi * 1.25 * t)
    X.light((-0.75, 0.10, 1.75), "ffe8d0", 1.5, 0.45), X.light((0.80, 0.95, 1.75), "5c8cff" if s > 0.5 else "ff5058", 1.3, 0.35 + 0.9 * abs(s - 0.5))
    q = Ob.holst(BO._Q["лицо каф"])
    q.L, q.tn = np.array([-0.62, -0.60, 0.50]), np.array([0.74, 0.76, 0.88, 1.0, 0.5])
    Ob.holst_kadr(("юп", t), m)
    Zh.vkl((), (), (Ob.MAT["yulya"]["kist"],))
    Z = Kucha()
    OT.komnata(Z, t, bez=("стол", "фуражка", "аппарат", "наручники", "мелочи"))
    # решётка у неё за спиной
    v2 = (v[0] + np.array([0.2, -1.1, 0.0]), np.array([0.25, 2.4, 1.45]), 34.0, 0.0)
    kino.look(vin=0.36, con=0.15, sat=1.05, bloom=0.10)
    return [Far((OT._O["pl"], Z, v2, ((0, 1.6, 1.4), 2.4)), soft=9.0, dim=0.85), Near((q, X, v, ((0, 0.6, 1.3), 0.6)), line=0.004, key=671)]


# ------------------------------------------------------------ 5: с мусора на асфальт
def bot(t, T0, T1, TST):
    """«И ты отвечаешь: Буду»: ботинок сходит с мусора на дорогу. Впереди Москва и солнце."""
    init()
    n = t - T0
    q = io_(n, 0, T1 - T0)
    Y0 = 6.55
    E = np.array([DX - 0.16, Y0 - 1.30 + 0.12 * q, 0.33])
    v = (E, np.array([DX + 0.06, Y0 + 1.6, -0.27 + 0.05 * q]), 33.0, 0.0)
    Y = Kucha()
    rz = lambda nm, x, y, a, k=1.0, h=0.0: Y.add(HL.vesh(nm), T_(DX + x, Y0 + y, max(0.035, float(H(DX + x, Y0 + y))) + h) @ R_("z", a[2]) @ R_("x", a[0]) @ R_("y", a[1]) @ S_(k))
    rz("банка", 0.36, -0.12, (90, 0, 30), 1.0, 0.03), rz("бутылка", -0.46, -0.20, (90, 0, 62), 1.0, 0.035), rz("газета", 0.00, -0.14, (3, 0, 14), 1.2, 0.012), rz("газета", 0.16, -0.34, (0, 2, 60), 1.1, 0.0), rz("кожура", 0.50, 0.12, (0, 0, 60), 1.1), rz("газета", -0.62, 0.10, (2, 0, -20), 1.0, 0.0), rz("чипсы", 0.60, -0.34, (0, 10, 10), 1.0, 0.03), rz("молоко", -0.32, -0.46, (90, 0, 20), 1.0, 0.03)
    Y.add(SV.meshok(1, 1, 60, 34), T_(DX - 0.95, Y0 - 0.02, 0.24) @ R_("z", 70) @ S_(0.30)), Y.add(SV.meshok(2, 3, 60, 34), T_(DX + 1.05, Y0 + 0.02, 0.26) @ R_("z", 160) @ S_(0.32))
    k = io_(t, TST - 0.52, TST)
    k2 = io_(t, TST + 0.32, TST + 0.90)
    z0 = max(0.035, float(H(DX - 0.02, Y0 - 0.12))) + 0.05
    F = vlerp((DX - 0.02, Y0 - 0.12, z0), (DX + 0.10, Y0 + 0.62, 0.035), k) + np.array([0, 0, 0.17 * sin(pi * k) ** 1.15])
    F2 = vlerp((DX - 0.17, Y0 + 0.10, max(0.035, float(H(DX - 0.17, Y0 + 0.10))) + 0.01), (DX - 0.10, Y0 + 1.30, 0.035), k2) + np.array([0, 0, 0.15 * sin(pi * k2) ** 1.15])
    ns = lambda u: 26 * sin(pi * cl(u * 1.7)) * (u < 0.60) - 18 * io_(u, 0.55, 0.85) * (1 - io_(u, 0.93, 1.0))
    hp = vlerp((DX, Y0 - 0.10, 0.99), (DX, Y0 + 0.36, 0.96), k) + np.array([0, 0.55 * k2, 0])
    for i, (F_, u, dx) in enumerate(((F, k, 0.07), (F2, k2, -0.08))):
        Mf = T_(*F_) @ R_("z", -5 if i == 0 else 6) @ T_(0, 0.10, 0) @ R_("x", -ns(u)) @ T_(0, -0.10, 0)
        Y.add(DV["ботинок"], Mf)
        A = (Mf @ np.array([0, 0.036, 0.074, 1.0]))[:3]
        h = hp + [dx, 0, 0]
        Kn = (h + A) / 2 + np.array([0, 0.04 + 0.17 * sin(pi * u), 0.03])
        g = Geo()
        N11.shtanina(g, [tuple(h), tuple(mix(h, Kn, 0.5)), tuple(Kn + [0, 0, 0.03]), tuple(Kn + [0, 0, -0.06]), tuple((Kn + A) / 2), tuple(A)], BRUR, seed=i + 3)
        Y.add(g.done())
    Y.light((DX + 0.9, Y0 + 1.6, 0.9), "ffb878", 1.8, 1.0), Y.light((DX - 0.8, Y0 - 0.9, 0.9), "c0a8ff", 1.5, 0.6)
    if "мелочь2" not in _K:
        _K["мелочь2"] = SV._legk(SV.melochi(9, 150, DX - 1.1, DX + 1.1, 5.55, 6.42, bez=lambda x, y: abs(x - DX - 0.02) < 0.16 and y > 6.1, imena=("газета", "газета", "газета", "банка", "кожура", "чипсы", "бутылка")))
    Y.add(_K["мелочь2"])
    L = poligon(t, v, (), Y=Y, key=941)

    def pyl(c, *_):  # пыль и крошка от шага
        for tt, y in ((TST, 0.62), (TST + 0.90, 1.30)):
            u = t - tt
            if 0 < u < 0.6:
                w = cam(v)
                qn = np.random.default_rng(int(y * 10))
                for i in range(26):
                    a, s = qn.uniform(0, 2 * pi), qn.uniform(0.2, 1.0)
                    p = np.array([DX + (0.10 if y < 1 else -0.10) + 0.55 * s * u * cos(a) + 0.04 * cos(a), Y0 + y + 0.1 + 0.4 * s * u * sin(a), 0.04 + max(0, 0.9 * s * u - 4.9 * u * u * 0.6)])
                    d = w.R @ (p - w.E)
                    kk = 1080 * w.F / w.W / max(d[2], 0.1)
                    c.drawCircle(540 + kk * d[0], 960 - kk * d[1], 0.004 * kk * (0.5 + s), pt("ffd8c0", 0.7 * (1 - u / 0.6)))

    kino.look(vin=0.28, con=0.12, sat=1.10, bloom=0.28)
    return [*L, pyl]


BRUR = mat2("5c5c94", "3c3868", "1c1a3c", "0a0a1c", "ffc8b0", "4c4478", hard=0, hiw=0.25, line=0.4)


# ------------------------------------------------------------ 6: «Правда?»
def pr(t, T0, T1, TNO):
    """«А она не верит: „Правда?“»: идёшь по дороге, в одной руке её звонок, на другой ладони красный нос."""
    init()
    n = t - T0
    sh = 2 * pi * 1.75 * t
    E = np.array([DX - 0.05 + 0.012 * sin(sh / 2), 8.2 + 1.25 * n, 1.64 + 0.016 * abs(sin(sh / 2))])
    v = (E, E + np.array([0.02, 1.0, -0.27]), 52.0, 0.5 * sin(sh / 2))
    kach = np.array([0.004 * sin(sh / 2 + 0.6), 0, 0.005 * abs(sin(sh / 2 + 0.5))])
    Mt = T_(*(E + np.array([-0.095, 0.330, -0.085]) + kach)) @ R_("z", 11) @ R_("x", -14) @ R_("y", -7)
    a = io_(t, TNO - 0.55, TNO - 0.05)
    R = Kucha()
    # нос на ладони
    m = pov(E, dz=-0.26, dy=-0.10, lean=4)
    f, up = un(np.array([-0.46, 0.82, 0.18])), un(np.array([0.10, -0.42, 0.90]))
    up = un(up - f * (up @ f))
    W = E + np.array([0.128, 0.225, -0.180 - 0.24 * (1 - a)]) + kach * 1.3
    m.ruka(-1, W, [("gnezdo14", 1.0)], f, -up, None, (0.8, -0.3, -0.6))
    J = m.arms[-1]["J"]
    c = J[[0, 3, 9, 6], :3].mean(0) + f * 0.010 + up * 0.0365
    m.v_scenu(R)
    R.add(S14.nos_model(), T_(*c) @ R_("x", -30) @ R_("y", 20))
    R.light(tuple(c + [0.25, 0.30, 0.25]), "ffc890", 0.8, 0.9), R.light(tuple(c + [-0.2, -0.3, 0.2]), "d8c8ff", 0.7, 0.5)
    ek = f"к{0 if t < TNO else 1 + int(t * 7) % 2}"
    kino.look(vin=0.30, con=0.12, sat=1.10, bloom=0.22)
    return [dal_fon(t, v, 7.0), v_sloy(SV._S["pl"], R, v, (tuple(c), 0.4), 951, L=(0.35, -0.60, 0.72), line=0.0025), tel(v, Mt, ek, key=952)]


# ------------------------------------------------------------ 7: идёт к городу
def idu(t, T0, T1):
    """«Тебя зовут Макс Андреев»: обычный шаг по дороге к Москве, вороны взлетают, солнце в лицо."""
    init()
    n = t - T0
    V = 1.36 / 1.06  # метров в секунду
    p = (DX - 0.45, 11.0 + V * n)
    q = io_(n, 0, T1 - T0)
    v = (np.array([DX + 0.55, 6.9 + 0.55 * V * n, 0.62 + 0.25 * q]), np.array([DX - 0.20, 16.0, 1.62 + 0.22 * q]), 42.0, 0.0)
    Y = Kucha()
    vorony(Y, t, [(DX + 0.9, 13.2, 0.04, 60, T0 + 0.35), (DX + 1.5, 14.0, 0.04, 110, T0 + 0.50), (DX - 1.6, 15.2, 0.04, -40, T0 + 0.8), (DX + 0.4, 15.6, 0.04, 10, T0 + 0.62)])
    L = poligon(t, v, (), Y=Y, key=961)

    def fig(c, w_=None, k_=None, *_):
        ph = V * n / HD.SHAG
        i = int(ph * 32)
        d = 0.52
        c.saveLayer(None, skia.Paint(ColorFilter=skia.ColorFilters.Matrix([d, 0.08, 0, 0, 0.10, 0.02, d, 0, 0, 0.045, 0, 0.05, d * 1.15, 0, 0.14, 0, 0, 0, 1, 0])))
        Bg.postavit3(c, v, p, ("ход", i, int(n * 7.5)), SV._S["pl"], lambda: HD.Hodba(p, (i / 32) % 1.0), rost=1.75, ten=0.0, otr=0.0, temno=0.0)
        c.restore()

    def ten(c, *_):  # длинная тень к нам: солнце впереди
        w = cam(v)
        P = []
        for dx, dy in ((-0.17, 0.05), (0.17, 0.05), (0.42, -3.6), (0.10, -4.0), (-0.28, -3.6)):
            d = w.R @ (np.array([p[0] + dx + (0.25 if dy < -1 else 0), p[1] + dy, 0.035]) - w.E)
            kk = 1080 * w.F / w.W / max(d[2], 0.2)
            P.append((540 + kk * d[0], 960 - kk * d[1]))
        c.drawPath(kit.poly(P), pt("2c1840", 0.42, blur=9))

    kino.look(vin=0.28, con=0.12, sat=1.10, bloom=0.32)
    return [*L, ten, fig]

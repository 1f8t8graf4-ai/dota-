"""Сцены 18–19 в новом виде: ночной митинг против посёлка, толпа спиной, одна Юля лицом к тебе. Твоя ладонь протягивает красный нос →
она берёт его, говорит и бросает → нос летит в бак."""
from obsch14 import *
import bolnitsa14, bolnitsa11 as BO, ulitsa11 as Ul, u00, rty14 as RT_, yulya11 as YU, yulya14 as YU14, s20
from forma import Heap
from bolnitsa11 import _Q as BQ

DUR = VR.DUR["s18"]
T19, VZ, BR, TK = 3.62, 4.02, 6.72, 7.02  # ближе; взяла нос; бросила; бак
SL_Y = VR.rot("s18", "r19b", "r19c")
kist10.POZY.setdefault("shchepot14", dict(index=(-2, 44, 40, 14), middle=(0, 48, 44, 18), ring=(-1, 56, 50, 22), little=(-3, 62, 52, 24), thumb=(-2, 40, 4, 12, 10)))


def init():
    bolnitsa14.init(), Ul.init(), u00.rezhim(0), s20.init()


def mig(t):
    """Синяя мигалка: мягкие вспышки, 0…1."""
    return max(0.0, sin(2 * pi * 1.15 * t)) ** 2, max(0.0, sin(2 * pi * 1.15 * t + pi)) ** 2


PLAK = ("НЕТ|ПОСЁЛКУ!", "ЛЕС —|ЛЮДЯМ", "НЕ|ПРОДАЁТСЯ", "ГОРОД —|НАШ")


def chelovechek(c, x, y, h, i, t, col, kr):
    """Силуэт со спины: голова, плечи, поднятая рука. y — низ кадра фигуры, h — рост головы над ним."""
    q = rnd(100 + i)
    w = h * q.uniform(0.30, 0.38)
    dy = 0.012 * h * sin(2 * pi * (0.9 + 0.3 * q.random()) * t + 6 * q.random())
    yt = y - h + dy
    r = 0.095 * h
    p = skia.Path()
    p.moveTo(x - w * 0.62, y + 40), p.cubicTo(x - w * 0.60, yt + h * 0.40, x - w * 0.52, yt + h * 0.25, x - r * 0.7, yt + h * 0.215)
    p.lineTo(x + r * 0.7, yt + h * 0.215), p.cubicTo(x + w * 0.52, yt + h * 0.25, x + w * 0.60, yt + h * 0.40, x + w * 0.62, y + 40), p.close()
    c.drawPath(p, pt(col)), c.drawPath(p, pt(kr, 0.55, 0.010 * h))
    k = i % 4
    c.drawPath(ell(x, yt + r, r * 0.95, r * 1.12), pt(col)), c.drawPath(ell(x, yt + r, r * 0.95, r * 1.12), pt(kr, 0.55, 0.010 * h))
    c.drawRect(skia.Rect.MakeLTRB(x - r * 0.45, yt + r * 1.6, x + r * 0.45, yt + h * 0.24), pt(col))
    if k == 0:  # шапка
        c.drawPath(rr(x - r, yt - r * 0.25, 2 * r, r * 1.2, r * 0.5), pt(col)), c.drawCircle(x, yt - r * 0.35, r * 0.28, pt(col))
    elif k == 1:  # капюшон
        c.drawPath(ell(x, yt + r * 1.15, r * 1.25, r * 1.5), pt(col))
    elif k == 2:  # хвост
        c.drawPath(ell(x + r * 0.2, yt + r * 2.1, r * 0.42, r * 1.2), pt(col))
    if q.random() < 0.42:  # кулак вверх
        s = 1 if q.random() < 0.5 else -1
        u = 0.5 + 0.5 * sin(2 * pi * 0.95 * t + i)
        x1, y1 = x + s * w * 0.62, yt - h * (0.10 + 0.05 * u)
        c.drawLine(x + s * w * 0.42, yt + h * 0.32, x1, yt + h * 0.10, pt(col, 1, 0.085 * h)), c.drawLine(x1, yt + h * 0.10, x1 - s * 0.03 * h, y1, pt(col, 1, 0.075 * h)), c.drawCircle(x1 - s * 0.03 * h, y1, 0.055 * h, pt(col))


def plakat(c, x, y, w, i, t, s, svet):
    a = 3.0 * sin(2 * pi * 0.45 * t + 1.7 * i) + (-5, 4, -3, 6)[i % 4]
    c.save(), c.translate(x, y + 8 * sin(2 * pi * 0.9 * t + i)), c.rotate(a)
    h = w * 0.62
    c.drawLine(0, 0, 0, h * 2.4, pt("1c1420", 1, w * 0.035))
    c.drawPath(rr(-w / 2, -h / 2, w, h, w * 0.02), pt(sh=lin(0, -h / 2, 0, h / 2, [C("e8dcd0", 1), C("a898a8", 1)])))
    L = PLAK[s].split("|")
    for j, q in enumerate(L):
        z = min(h * 0.40, 0.86 * w / max(0.1, lwid(q, 1.0, BLACK())))
        lab(c, q, 0, (-0.21 + 0.42 * j) * h, z, BLACK(), pt("b8202c" if (j + s) % 2 == 0 else "241c34"))
    c.drawPath(rr(-w / 2, -h / 2, w, h, w * 0.02), pt("10081c", 1 - svet))
    c.restore()


def tolpa18(c, t, dx, z):
    """Три ряда спин и плакаты; z — приближение камеры."""
    a, b = mig(t)
    c.save(), c.translate(540, 900), c.scale(z, z), c.translate(-540 + dx, -900)
    c.saveLayer(None, skia.Paint(ImageFilter=skia.ImageFilters.Blur(3.0, 3.0)))
    for i in range(13):
        chelovechek(c, -60 + 100 * i + 0.3 * dx, 1040, 330 + 30 * ((i * 7) % 3), 40 + i, t, "2a2350", "6c74c8")
    for i, (x, y, w, s) in enumerate(((120, 560, 190, 3), (905, 575, 185, 1))):
        plakat(c, x + 0.3 * dx, y, w, i + 7, t, s, 0.52)
    c.restore()
    c.saveLayer(None, skia.Paint(ImageFilter=skia.ImageFilters.Blur(4.5, 4.5)))
    for i in range(8):
        if i in (3, 4):
            continue
        chelovechek(c, -40 + 166 * i + 0.8 * dx, 1300, 560 + 40 * ((i * 5) % 3), 70 + i, t, "17132f", "5c6cd8" if i < 4 else "d86c74")
    for i, (x, y, w, s) in enumerate(((235, 400, 330, 0), (850, 430, 310, 2))):
        plakat(c, x + 0.8 * dx, y, w, i, t, s, 0.74)
    c.restore()
    c.restore()


def ulica18(t, v):
    X = Heap()
    Ul.town(X), Ul.svet(X, 26, 1)
    return go.Far((Ul.init()["pl"], X, v, ((-9.0, 24, 2), 22.0)), soft=7.0)


def svet18(Q, t, sil=1.0):
    a, b = mig(t)
    Q.light((-0.80, 0.05, 1.70), "ffd8b0", 1.5, 0.42 * sil), Q.light((-0.75, 1.15, 1.75), "4c7cff", 1.5, (0.35 + 1.5 * a) * sil), Q.light((0.85, 1.05, 1.70), "ff4c58", 1.4, (0.30 + 1.0 * b) * sil)


def rama(t):
    """Камера к Юле: общий, потом ближе."""
    k = io_(t, 0.0, T19)
    z = io_(t, T19, BR)
    if t < T19:
        E = np.array([0.03, mix(-0.80, -0.66, k), 1.47])
        return (E, np.array([0.02, 1.0, 1.415]), mix(26.0, 24.5, k), 0.5 * sin(0.8 * t))
    E = np.array([0.03, mix(-0.62, -0.54, z), 1.47])
    return (E, np.array([0.022, 1.0, 1.425]), mix(23.5, 22.0, z), 0.4 * sin(0.8 * t))


def yu18(t):
    """Юля и твоя ладонь; возвращает слои без фона."""
    v = rama(t)
    E = v[0]
    o, f, zh = RT_.rech(t, SL_Y)
    mg = max(gorb(t, 1.35, 1.52), gorb(t, 3.30, 3.46), gorb(t, 5.52, 5.70))
    vn = io_(t, 1.7, 2.3) * (1 - io_(t, 4.25, 4.55))  # смотрит вниз на нос
    zl = io_(t, 4.2, 4.6)
    P = dict(look=-0.06 + 0.04 * vn, lookY=0.02 + 0.42 * vn, open=(0.46 - 0.06 * vn) * (1 - 0.95 * min(1, mg)), mouth="spok", talk=0.95 * o, wi=f - 0.10, szh=zh, by=0.02 + 0.06 * zl, bi=-0.30 + 0.24 * zl, bo=0.06 - 0.06 * zl, browUp=0.0)
    m = Obem("yulya", np.array([0.02, 0.60, 1.40]), P, lean=1 + 2 * io_(t, VZ, 4.4), roll=-1.0, yaw=6 - 2 * vn, nod=1 + 5 * vn + 1.5 * o, tilt=-3 + 2 * zl, k=0.94, L=(-0.70, -0.55, 0.46))
    m.ruka(1, np.array([0.225, 0.58, 0.82]), [("relax", 1.0)], un(np.array([0.0, -0.10, -1.0])), un(np.array([1.0, -0.2, 0.0])), None, (0.6, 0.7, -0.2))
    R, X = Kucha(), Kucha()
    # твоя ладонь с носом
    up = io_(t, 1.55, 2.35)
    dn = io_(t, VZ + 0.45, VZ + 1.05)
    N = None
    if 0 < up and dn < 1:
        mm = pov(E, dz=-0.26, dy=-0.10, lean=8)
        Wt = np.array([0.075, -0.30, 1.302]) if t < T19 else np.array([0.070, -0.205, 1.318])
        W = Wt + np.array([0.02, -0.12, -0.20]) * (1 - up) + np.array([0.02, -0.10, -0.22]) * dn + np.array([0, 0, 0.0022 * sin(9 * t)])
        ff = un(np.array([-0.34, 0.92, 0.10]))
        mm.ruka(-1, W, [("open2", 0.70), ("relax", 0.30)], ff, un(np.array([0.06, 0.12, -0.98])), None, (0.8, -0.3, -0.5))
        mm.v_scenu(R)
        N = mm.arms[-1]["J"][[0, 3, 9, 6], :3].mean(0) + np.array([0.0, 0.004, 0.032])
        if t < VZ:
            R.add(BQ["нос"], T_(*N))
    # её рука берёт нос и держит у груди
    h = io_(t, VZ - 0.42, VZ)
    pod = io_(t, VZ + 0.04, VZ + 0.52)
    br = in_(t, BR - 0.16, TK, 1.6)
    f0, b0 = un(np.array([0.30, -0.90, 0.10])), un(np.array([-0.40, 0.05, 0.92]))
    f1, b1 = un(np.array([0.72, -0.62, 0.42])), un(np.array([-0.55, -0.62, 0.40]))
    N1 = np.array([-0.045, 0.300, 1.262 + 0.003 * sin(2.2 * t)])
    if t >= VZ - 0.42:
        Ns = vlerp(Np0(), N1, pod)
        Ns = Ns + np.array([-0.24, -0.16, 0.12]) * br
        ff_, bb_ = un(vlerp(f0, f1, pod)), un(vlerp(b0, b1, pod))
        W = Ns - ff_ * 0.128 + bb_ * 0.022
        W = vlerp(np.array([-0.24, 0.50, 0.90]), W, h)
        m.ruka(-1, W, [("shchepot14", h), ("relax", 1 - h)] if h < 1 else [("shchepot14", 1.0)], ff_, bb_, None, (-0.75, 0.3, -0.6))
        if t >= VZ and t < TK:
            fl = max(0.0, t - (BR + 0.12))
            X.add(BQ["нос"], T_(*(Ns + np.array([-1.6 * fl, -0.6 * fl, 1.2 * fl]))))
    else:
        m.ruka(-1, np.array([-0.225, 0.58, 0.82]), [("relax", 1.0)], un(np.array([0.0, -0.10, -1.0])), un(np.array([-1.0, -0.2, 0.0])), None, (-0.6, 0.7, -0.2))
    m.v_scenu(X), YU.pryadi(X, m, t)
    svet18(X, t), svet18(R, t, 0.8)
    q = Ob.holst(BQ["лицо день"])
    q.L, q.tn = np.array([-0.70, -0.55, 0.46]), np.array([0.78, 0.76, 0.92, 1.0, 0.5])
    Ob.holst_kadr(("юля18", t), m)
    Zh.vkl((), (), (Ob.MAT["yulya"]["kist"],))
    L = [Near((q, X, v, ((0, 0.6, 1.3), 0.6)), line=0.006, key=901)]
    if 0 < up and dn < 1:
        L.append(v_sloy(BQ["лицо день"], R, v, ((0.0, -0.2, 1.3), 0.4), 902, L=(-0.6, -0.5, 0.6), tn=(0.80, 0.76, 0.90, 1.0, 0.5)))
    return L


_NP = {}


def Np0():
    """Где лежит нос на ладони в миг, когда его берут (план «ближе»)."""
    if "n" not in _NP:
        E = rama(VZ)[0]
        mm = pov(E, dz=-0.26, dy=-0.10, lean=8)
        mm.ruka(-1, np.array([0.070, -0.205, 1.318 + 0.0022 * sin(9 * VZ)]), [("open2", 0.70), ("relax", 0.30)], un(np.array([-0.34, 0.92, 0.10])), un(np.array([0.06, 0.12, -0.98])), None, (0.8, -0.3, -0.5))
        _NP["n"] = mm.arms[-1]["J"][[0, 3, 9, 6], :3].mean(0) + np.array([0.0, 0.004, 0.032])
    return _NP["n"]


def m1(t):
    init()
    a, b = mig(t)
    k = io_(t, 0.0, T19) if t < T19 else 1.0
    z = (1.0 + 0.12 * k) if t < T19 else 1.24 + 0.05 * io_(t, T19, BR)
    vs = (np.array([-9.0, 12.0 + 1.2 * k, 1.6]), np.array([-9.0, 40.0, 3.4]), 46.0, 0.0)
    kino.look(vin=0.36, con=0.16, sat=1.08, bloom=0.12)

    def dym(c):
        c.drawRect(skia.Rect.MakeWH(1080, 1920), pt("120c2c", 0.38))
        for x, y, r, kr, s in ((60, 900, 620, "3c68ff", 0.10 + 0.42 * a), (1040, 880, 600, "ff3c4c", 0.10 + 0.30 * b), (560, 1050, 560, "ffb070", 0.16)):
            c.drawCircle(x, y, r, pt(sh=skia.GradientShader.MakeRadial(skia.Point(x, y), r, [C(kr, s), C(kr, 0.0)]), mode="Plus"))

    def niz_(c):
        c.drawRect(skia.Rect.MakeLTRB(0, 1250, 1080, 1920), pt(sh=lin(0, 1250, 0, 1920, [C("0c081c", 0.0), C("0c081c", 0.85)])))

    return [ulica18(t, vs), dym, lambda c: tolpa18(c, t, -26 * k, z), niz_, *yu18(t)]


def m2(t):
    """Нос влетает в бак: дальше та же камера в сцене 20."""
    init()
    n = t - TK
    P1 = s20.NOS20
    u = cl(n / 0.30)
    if n < 0.30:
        N = vlerp(np.array([0.62, -0.72, 1.62]), P1 + [0.03, 0, 0], u) + np.array([0, 0, 0.42 * 4 * u * (1 - u) * 0.5])
    else:
        q = cl((n - 0.30) / 0.24)
        N = P1 + np.array([0.03 * (1 - q), 0, 0.10 * 4 * q * (1 - q)])
    return s20.e1(t - DUR, nos=N)


for f_ in (m1, m2):
    f_.build = init
SHOTS = [(m1, 0.0, None), (m1, T19, None), (m2, TK, None)]
TITLES = []


def top(c, t):
    if t < 0.10:
        c.drawPaint(pt("04040c", 1 - t / 0.10))

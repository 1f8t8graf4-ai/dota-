"""«Шеф находит на твоём столе снег. Хотя окна в башне не открываются.» Твой стол, пакетик под папкой; окно башни снаружи."""
from forma import *
import kino, gorod7, tvoi11 as TV
from go import Near
from lyudi11 import *
from lyudi9 import *
from ves11 import Tyazh

T0 = at("шеф находит") - 0.05
LIFT = at("находит") - 0.06, at("на твоём") + 0.30  # папка пошла вверх
SNOW = at("снег. Хотя") + 0.0
T2 = at("Хотя") - 0.05
GAS = at("не открываются") - 0.02, at("открываются") + 0.42  # гаснут чужие окна
DUR = at("Но уволит") - 0.05


def papka_m(t):
    """Папку прижали ладонью и отодвинули влево, к себе."""
    k = io_(t, LIFT[0], LIFT[1])
    return T_(-0.385 * k, -0.150 * k, -0.0165 * io_(k, 0.30, 0.55)) @ TV.PAP @ R_("z", 5 + 19 * k)


def ruka_(t, v):
    """Рука шефа: ладонь легла на папку и сдвигает её в сторону; локоть согнут."""
    M = T_(0, 0, TV.Z0) @ papka_m(t)
    f = out(t, T0 - 0.20, LIFT[0] - 0.03, 2.0)
    da = 0.0035 * exp(-max(0, t - LIFT[0] + 0.03) * 16) * (f >= 1)
    W_ = (M @ np.array([0.012, -0.092, 0.0175, 1]))[:3] + np.array([0, 0, 0.027 - da]) + np.array([-0.05, -0.10, 0.12]) * (1 - f)
    k = io_(t, LIFT[0], LIFT[1])
    fi, ba = un(np.array([0.34 - 0.30 * k, 0.92, -0.16 - 0.10 * (1 - f)])), un(np.array([0.06, 0.16, 1.0]))
    el = W_ + np.array([-0.118 + 0.05 * k, -0.192, 0.050])
    sh = el + np.array([-0.03, -0.18, 0.17])
    r = Ruka10(cam(v), "shef", sh, el, W_, [("press", 0.62), ("relax", 0.38)], fi, ba, left=True, L=(-0.45, 0.30, 0.84), r=(0.060, 0.050, 0.0385), kist_=1.0, sc=16.0, rim="8cb8ff", warm="ffe0b8")
    return Ruki(v, W_ + np.array([0, 0.02, 0.0]), [r], svet=svet_pov("ffe2b4", "7c9cff"))


def s1(t):
    """Папку отодвинули ладонью, под ней пакетик; лампа бьёт на него, камера ныряет вниз."""
    TV.init()
    X = Kucha()
    n = t - SNOW
    TV.set_(X, papka_m(t), 1.0 if n < 0 else 1.5 if (n > 0.10 or n < 0.05) else 0.6)

    def kam(t):
        a, b, z = io_(t, T0 - 0.1, LIFT[1]), io_(t, SNOW - 0.36, SNOW + 0.08), cl((t - SNOW) / 0.6)
        E = vlerp(vlerp((0.10, -0.80, 0.74), (-0.07, -0.64, 0.62), a), (-0.225, -0.345 - 0.008 * z, 0.300 + 0.008 * z), b)
        A = vlerp(vlerp((-0.05, 0.03, 0.06), (-0.15, -0.02, 0.03), a), (-0.246, -0.128, 0.0), b)
        d = (1 - b) * max(0, t - T0) * np.array([-0.012, 0.050, -0.044])  # камера не замирает между двумя движениями
        s = shake(t, [(SNOW, 0.0045, 5.0)]) + d
        o = np.array([0, 0, TV.Z0])
        return E + o + s, A + o + s * 0.5, mix(52, 36, b), mix(-3.5, 2.0, a) * (1 - b) + 1.5 * b

    v = kam(t)
    try:
        r = ruka_(t, v)
        m = [Tyazh.kontakt(r, 141, v, TV.Z0 + papka_m(t)[2, 3] + 0.0008), r.sloy(141, v)]
    except ValueError:  # рука уже за кадром
        m = []
    kino.look(vin=0.32, con=0.20, sat=1.08, bloom=0.10)
    pl = TV.init()["pl"]
    return [gorod7.okno(v, gorod7.moskva(2.0, False), 7.0, turn=6, zoom=0.80, soft=2.0), Near((pl, X, v, ((-0.2, 0.0, TV.Z0 + 0.1), 0.75)), line=0.004, key=141), *m]


VST = 330.0  # «Ну, ты понял»: своё место на шкале сцен
MIG = 0.50, 0.80  # когда окно мигает
# ------------------------------------------------------------ «Хотя окна в башне не открываются»: сквозь стекло наружу, башня гаснет
def gor(t):
    """Какие окна ещё горят."""
    if "g0" not in TV._K:
        q = rnd(17)
        TV._K["g0"] = {(i, j): (q.random() < 0.80, q.uniform(-0.06, 0.06)) for i in range(TV.NW) for j in range(*TV.NE)}
    G0 = TV._K["g0"]

    def f(i, j):
        on, d = G0[i, j]
        r = math.hypot(2.5 * (i - TV.I0), 3.6 * j) / 34.0
        return on and t < GAS[0] + (GAS[1] - GAS[0]) * (1 - min(1, r)) + d

    return f


def steklo(c, v, k, a):
    """Блики на стекле: косые полосы, привязаны к раме."""
    if a < 0.01:
        return
    w = cam(v)
    z = c.getBaseLayerSize()
    q = z.width() / 1080.0

    def P(x, zz):
        d = w.R @ (np.array([x, TV.YG + 0.03, TV.ZF + zz]) - w.E)
        return w.W / 2 + w.F * d[0] / d[2], w.H / 2 - w.F * d[1] / d[2]

    c.save()
    p = skia.Path()
    e = [P(-1.2, 0.12), P(1.2, 0.12), P(1.2, 3.07), P(-1.2, 3.07)]
    p.moveTo(*map(float, e[0]))
    for a_ in e[1:]:
        p.lineTo(*map(float, a_))
    p.close()
    c.clipPath(p, skia.ClipOp.kIntersect, True)
    for x, d, al in ((0.72, 0.30, 0.13), (0.30, 0.09, 0.16), (-0.42, 0.46, 0.10)):
        z_ = [P(x, 0.1), P(x + d, 0.1), P(x + d - 1.05, 3.1), P(x - 1.05, 3.1)]
        c.drawPath(poly([tuple(map(float, b)) for b in z_]), pt("dfe8ff", al * a))
    c.restore()


def okno_moe(c, v, gorit, a):
    """Твоё окно: горит тёплым с ореолом или погасло — тогда оно как все вокруг."""
    w = cam(v)
    F_ = lambda x, zz: (lambda d: (float(w.W / 2 + w.F * d[0] / d[2]), float(w.H / 2 - w.F * d[1] / d[2])))(w.R @ (np.array([x, TV.YG + 0.03, TV.ZF + zz]) - w.E))
    P = poly([F_(-1.2, 0.12), F_(1.2, 0.12), F_(1.2, 3.07), F_(-1.2, 3.07)])
    if gorit < 1:
        c.drawPath(P, pt(sh=lin(*F_(0, 3.07), *F_(0, 0.12), ["2c3488", "2e2a62"]))), c.drawPath(P, pt("0a0c2c", 0.30))
        return
    x, y = F_(0, 1.6)
    R = 2.6 * abs(F_(1.2, 1.6)[0] - F_(-1.2, 1.6)[0])
    c.drawPath(P, skia.Paint(AntiAlias=True, Color=C("ffc060", 0.30 * a), BlendMode=skia.BlendMode.kOverlay)) if hasattr(skia.BlendMode, "kOverlay") else None
    c.drawCircle(x, y, R, skia.Paint(AntiAlias=True, Shader=skia.GradientShader.MakeRadial((x, y), R, [C("ffcf80", 0.34 * a), C("ffb050", 0.10 * a), C("ffb050", 0.0)], [0, 0.40, 1]), BlendMode=skia.BlendMode.kScreen))


def s2(t):
    """Пакетик на столе за глухим стеклом; камера улетает от окна, вся башня гаснет, горит только твоё."""
    m = t - VST  # секунда вставки: башня уже тёмная, камера всё так же отъезжает
    gorit = 1.0
    if m >= 0:
        t = DUR - 0.03 + 0.55 * m
        gorit = 0.0 if MIG[0] < m < MIG[0] + 0.13 or MIG[1] < m < MIG[1] + 0.13 else 1.0
    D = TV.init()
    X = Heap()
    S, F = T_(0, 0, TV.Z0), T_(0, 0, TV.ZF)
    X.add(D["комната"], F).add(D["стол"], S).add(D["стопка"], S).add(D["кресло"], F @ T_(0.15, -0.75, 0) @ R_("z", 28))
    a, h = D["лампа"]
    L0 = S @ T_(-0.50, 0.24, 0)
    X.add(a, L0), X.add(h, L0 @ T_(0, 0, 0.400) @ R_("z", 8) @ R_("y", 7))
    q, w_ = sin(rad_(18)), cos(rad_(18))  # пакетик прислонён к ножке экрана
    M = np.eye(4)
    M[:3, 0], M[:3, 1], M[:3, 2], M[:3, 3] = (-1, 0, 0), (0, -q, w_), (0, w_, q), (0.02, 0.352 - 0.077 * q, 0.0135 + 0.077 * w_)
    X.add(D["пакет"], S @ M @ S_(1.40))
    X.add(D["папка"], S @ T_(0.36, -0.05, 0.0) @ R_("z", 170))
    X.add(D["табл"], F @ T_(-0.02, TV.YG - 0.045, 1.385) @ S_(0.86))
    X.add(D["каркас"], F).add(TV.fasad(D["tx"], gor(t)), F)
    u = cl((t - T2) / (DUR - T2))
    k = io_(t, T2 + 0.50, GAS[1] + 0.10)
    if gorit < 1:
        X.LT = []  # свет в кабинете погас
    X.light((-0.22, 0.62, TV.Z0 + 0.30), "fff0d0", 0.85, 1.5 * gorit), X.light((0.0, -0.9, TV.ZF + 1.45), "fff0d4", 5.4, 1.0 * gorit), X.light((0.2, -2.2, TV.ZF + 1.6), "ffe8c0", 4.2, 1.0 * gorit)
    X.light((-0.1, TV.YG + 1.4, TV.ZF + 1.2), "ffc880", 5.0, (0.55 * k + 0.12) * gorit)
    d = 0.50 * (17.0 / 0.50) ** k  # отлёт ровный на глаз
    E = np.array([-0.10 + 0.05 * u + 6.0 * k ** 2.4, TV.YG + d, TV.ZF + 1.34 - 6.5 * k ** 2.2])
    A = np.array([mix(0.0, 1.5, k ** 1.3), mix(0.33, TV.YG, k), TV.ZF + mix(1.04, 2.7, k ** 1.4)])
    naez = io_(m, 0.0, 0.46)  # взгляд сам находит единственное горящее окно
    A = vlerp(A, (0.0, TV.YG, TV.ZF + 1.25), naez)
    v = (E, A, mix(mix(54, 60, k) - 7.0 * max(0.0, t - GAS[1]) ** 1.5, 25 - 1.5 * max(m, 0), naez), mix(1.5, -3.0, k) * (1 - 0.6 * naez))  # после темноты кадр не замирает
    kino.look(vin=0.32, con=0.20, sat=1.10, bloom=0.14)
    return [gorod7.okno(v, gorod7.moskva(2.0, False), 4.0, turn=180, zoom=1.0, soft=1.4), Near((D["pl_"], X, v, ((0, 0.4, TV.ZF + 1.2), mix(2.2, 20.0, k))), line=0.004 if k < 0.3 else 0.012, key=142), lambda c: steklo(c, v, 1, 1 - 0.7 * k), lambda c: okno_moe(c, v, gorit, io_(k, 0.55, 1.0))]


s1.build = s2.build = TV.init
SHOTS = [(s1, T0, ("рывок", 0, -36, 0.11)), (s2, T2, ("рывок", 30, 0, 0.11)), (s2, VST, None)]
import baza

TITLES = [(q, min(e, DUR)) for q, e in baza.TITLES if T0 - 0.1 < q[0][1] < DUR - 0.1]
top = lambda c, t: None

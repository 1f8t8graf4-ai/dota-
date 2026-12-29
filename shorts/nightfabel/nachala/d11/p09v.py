"""Клуб, доля и Вадим: он целиком из форм, кладёт деньги и закрывает кейс, ладони лежат, а не давят. Сумма на табло встаёт к слову «шестьсот», над пропуском нависает печать."""
from p09 import *
import yaz
import t01, p09, go, kist10, obem11 as Ob, kozha11 as Zh
from obem11 import Obem

kist10.POZY.setdefault("lezh", dict(index=(-1, 7, 9, 5), middle=(0, 2, 11, 6), ring=(1, -2, 13, 7), little=(3, -5, 14, 8), thumb=(-24, 8, 2, 8, 8)))
kist10.POZY.setdefault("kraj", dict(index=(1, 30, 40, 16), middle=(0, 30, 42, 17), ring=(-1, 30, 44, 18), little=(-3, 30, 44, 18), thumb=(-10, 42, 6, 10, 10)))  # держит за край, большой снизу
KR0 = at("на работе") - 0.16  # взялся за крышку
KR1 = KR0 + 0.40  # подал её вверх и толкнул
KR2 = KR1 + 0.24  # хлопнула
VZ = KR2 + 0.10  # поднимает глаза
KON = O.KEYS @ T_(0, KS.HD, KS.HB + 0.003)


def ugol(t):
    """Наклон крышки: −97 лежит раскрытая, 90 закрыта."""
    if t <= KR1:
        return mix(-97, 14, io_(t, KR0, KR1))
    if t <= KR2:
        return mix(14, 90, ((t - KR1) / (KR2 - KR1)) ** 1.7)
    n = t - KR2
    return 90 - 3.0 * abs(sin(n * 26)) * exp(-n * 16)


def krai(t, x=0.150):
    """Точка на дальнем ребре крышки, за которую он берётся."""
    return (KON @ R_("x", ugol(t)) @ np.array([x, 0.022, 2 * KS.HD, 1]))[:3]


def opora(t):
    """Стол, раскрытая крышка, закрытый кейс."""
    q = np.linalg.inv(O.KEYS)
    a = ugol(t)

    def f(P):
        z = np.where((np.abs(P[:, 0]) < 0.81) & (np.abs(P[:, 1]) < 0.39), O.DT, -9.0)
        L = P @ q[:3, :3].T + q[:3, 3]
        k = (np.abs(L[:, 0]) < KS.HW + 0.003) & (np.abs(L[:, 1]) < KS.HD + 0.004)
        if a > 80:
            z = np.where(k, O.DT + KS.HB + 0.0525, z)
        else:
            z = np.where(k & ~((np.abs(L[:, 0]) < KS.HW - 0.02) & (np.abs(L[:, 1]) < KS.HD - 0.02)), O.DT + KS.HB + 0.004, z)
        return z

    return f


def vadim3(t):
    """Опустил деньги, взял крышку за край, закрыл; одна ладонь лежит на столе, другая на кейсе. Поднял глаза, улыбка виноватая."""
    k = io_(t, KLAD[0], BROS)
    o = io_(t, BROS + 0.02, OTP[0] + 0.20)
    zk = gorb(t, KR0 - 0.05, KR1 + 0.10)
    vz = io_(t, VZ, VZ + 0.26)
    kiv = gorb(t, at("Вадим. Не") - 0.04, at("Вадим. Не") + 0.34)
    mrg = gorb(t, VZ + 0.05, VZ + 0.19) + gorb(t, VZ + 0.86, VZ + 1.00)
    vzd = 0.004 * sin(t * 2.2)
    nk = np.array([mix(0.090, 0.055, o) - 0.030 * zk, mix(mix(0.500, 0.455, k), 0.480, o) - 0.020 * zk, mix(mix(1.400, 1.335, k), 1.365, o) - 0.016 * zk + vzd])
    P = dict(look=0.10 * (1 - vz) - 0.35 * zk, lookY=0.45 * (1 - vz), open=(0.46 - 0.10 * (1 - vz)) * (1 - 0.95 * min(1, mrg)), mouth="smile" if t > VZ + 0.12 else "line", by=-0.30 * vz, bi=0.55 * vz, bo=0.12)
    m = Obem("vadim", nk, P, lean=mix(5, 9, k) - 2 * vz + 2 * zk, roll=1.4 * zk + 0.8 * sin(t * 0.9), yaw=-13 * zk + 5 * (1 - vz) - 3 * vz, nod=15 * (1 - vz) + 7 * kiv, tilt=1.5 * sin(t * 1.7) + 4.0 * vz)
    b_, op = brik(min(t, BROS)), opora(t)
    for s in (-1, 1):
        W0 = b_ + np.array([s * 0.182, 0.070, 0.040])  # держит брикет с торцов
        f0, b0 = np.array([-s * 0.16, -0.95, -0.24]), np.array([s * 0.95, -0.05, 0.30])
        if s < 0:
            W1, f1, b1 = np.array([-0.235, 0.255, O.DT + 0.045]), (0.30, -0.94, -0.11), (0.02, -0.02, 1)
        else:
            W1, f1, b1 = np.array([0.430, 0.265, O.DT + 0.045]), (-0.24, -0.96, -0.11), (0.0, -0.02, 1)
        W = np.asarray(vlerp(W0, W1, o)) + np.array([s * 0.050, 0.02, 0.085]) * sin(pi * o)
        ps, f_, b1_ = [("open1", 1 - o), ("lezh", o)], vlerp(f0, f1, o), vlerp(b0, b1, o)
        lech = 1.0 if o > 0.995 else 0.0
        pole = vlerp((s * 1.0, 0.25, -0.85), (s * 1.0, 0.30, -0.45), o)
        if s < 0:  # крышка
            h0, h1 = io_(t, KR0 - 0.24, KR0), io_(t, KR1 - 0.02, KR1 + 0.34)
            if h0 > 0 and h1 < 1:
                g_ = krai(min(t, KR1))
                a = math.radians(ugol(min(t, KR1)))
                n_ = np.array([-math.cos(a) * 0 - 0.0, 0.0, 0.0])
                Wk = g_ + np.array([-0.020, 0.118, 0.030]) + np.array([-0.030, 0, 0.020]) * io_(t, KR0, KR1)
                fk, bk = (0.18, -0.96, -0.16), vlerp((-0.55, -0.10, 0.80), (-0.92, -0.12, 0.35), io_(t, KR0, KR1))
                W = np.asarray(vlerp(W, Wk, h0)) + np.array([0, 0, 0.05]) * sin(pi * h0)
                f_, b1_, ps = vlerp(f_, fk, h0), vlerp(b1_, bk, h0), [("lezh", 1 - h0), ("kraj", h0)]
                if h1 > 0:
                    W = np.asarray(vlerp(W, W1, h1)) + np.array([-0.06, 0, 0.04]) * sin(pi * h1)
                    f_, b1_, ps = vlerp(fk, f1, h1), vlerp(bk, b1, h1), [("kraj", 1 - h1), ("lezh", h1)]
                lech = 0.0
        else:
            h = io_(t, KR2 + 0.06, KR2 + 0.42)  # ладонь ложится на закрытый кейс
            if h > 0:
                W2 = np.array([0.300, 0.200, O.DT + KS.HB + 0.0525 + 0.040])
                W = np.asarray(vlerp(W, W2, h)) + np.array([0.02, 0, 0.060]) * sin(pi * h)
                f_ = vlerp(f_, (-0.45, -0.88, -0.11), h)
                lech = 1.0 if h > 0.995 else 0.0
        m.ruka(s, W, ps, un(np.asarray(f_)), un(np.asarray(b1_)), O.DT, pole, opora=op, lech=lech)
    return m


def s3(t):
    """Табачная компания «Три листа»: Вадим кладёт в кейс вторую половину и закрывает его."""
    D = O.init()
    X = Kucha()
    sv = t > VYV and not (VYV + 0.07 < t < VYV + 0.12)
    O.set_(X, sv)
    n, n2 = t - KLAD[1], t - KR2
    M = O.KEYS @ T_(0, 0, (0.0045 * abs(sin(n * 38)) * exp(-n * 15) if n > 0 else 0) + (0.003 * abs(sin(n2 * 38)) * exp(-n2 * 16) if n2 > 0 else 0))
    a = ugol(t)
    KS.polozh(X, D["кейс"], M, a, 5)
    if a < 88:
        KS.pachki(X, D["кейс"], M, -1, seed=1)
        KS.kirpich(X, D["кейс"], T_(*brik(t)) @ R_("z", 90))
    X.add(D["заём"], T_(-0.520, 0.020, O.DT + 0.0006) @ R_("z", 11))
    a_, b = cl((t - T3) / (T4 - T3)), io_(t, VZ - 0.45, VZ + 0.40)
    sh = shake(t, [(KLAD[1], 0.0030, 5.0), (KR2, 0.0045, 6.0)])
    ru = np.array([sin(t * 2.2) + 0.5 * sin(t * 4.9 + 1), 0, 0.8 * sin(t * 2.6 + 2)]) * 0.0020
    E = vlerp((0.46 - 0.14 * a_, -1.72 + 0.24 * a_, 1.68), (0.10 + 0.05 * a_, -1.34 + 0.08 * a_, 1.56), b)
    A = vlerp((0.03, 0.24, 1.000), (0.045, 0.28, 0.965), b)
    v = np.asarray(E) + sh + ru, np.asarray(A) + sh * 0.6 + ru * 0.4, mix(39, 37, b), mix(2.0, -0.6, a_)
    tq = kadr(t)
    m = odin(("в3о", tq), lambda: vadim3(tq))
    pl = Ob.holst(D["pl"])
    pl.L = np.array([-0.52, -0.56, 0.64])
    Ob.holst_kadr(("в3", tq), m)
    m.v_scenu(X)
    X.add(D["ноги"], T_(m.nk[0] - 0.012, m.nk[1] - 0.43, 0) @ S_(0.76, 0.9, 0.83))
    X.light((-0.30, -0.62, 1.72), "ffe6c8", 1.35, 0.42)
    Zh.vkl((Ob.MAT["vadim"]["kozha"],), Zh.pyatna(m), (Ob.MAT["vadim"]["kist"],))
    kino.look(vin=0.32, con=0.18, sat=1.06, bloom=0.12)
    return [gorod7.okno(v, gorod7.moskva(2.0, False), 6.0, turn=20, zoom=0.80, soft=2.0), O.doma(v), Near((pl, X, v, ((0, 0.4, 1.1), 1.6)), line=0.006, key=131)]


Zh.install(go.r5)
s3.build = init3
def s2(t):
    """Кейс въезжает по стойке, крышка вверх, табло сразу загорается: 600 000; пачки падают в левую половину, правая пустая."""
    p09.init2()
    D = p09._D["к"]
    X = Heap()
    X.add(B.stoyka(), T_(0, 0, ZS))
    u = io_(t, T2 - 0.12, T2 + 0.24)
    M = T_(0.55 * (1 - u) ** 1.5, 0, 0) @ KM_ @ R_("z", 22 * (1 - u) - 0.0)
    k = back(t, *OTK, 0.9)
    n = 0 if t < NUM[0] or 0.05 < t - NUM[0] < 0.09 else 5  # вся доля сразу, к слову «шестьсот»
    KS.polozh(X, D, M, mix(90, -15, k), n)
    if k > 0.05:
        KS.pachki(X, D, M, -1, t, HALF, h0=0.16, seed=1)
    g = 0 if t < HALF[0] + 0.1 else min(6, int(6.99 * cl((t - HALF[0] - 0.1) / (HALF[1] - HALF[0] - 0.1))))
    r = n and not (NET + 0.04 < t < NET + 0.10)  # мигнуло: столько всё ещё не хватает
    pp = io_(t, NUM[0] - 0.05, NUM[0] + 0.22)  # таблички встают вместе с суммой: есть 0, не хватает всех 600 000; пачки падают — счёт идёт
    for s, nm in ((-1, f"есть{g}"), (1, f"нет{g}")):
        X.add(D[nm], T_(s * 0.113, -0.452, ZS + 0.002 - 0.07 * (1 - pp)))
    if n:
        X.light((0, -0.20, ZS + 0.30), "ffc860", 0.55, 0.75 - 0.35 * io_(t, HALF[0], HALF[0] + 0.3))
    if g:
        X.light((-0.13, -0.50, ZS + 0.05), "5cffa0", 0.22, 0.9)
    if r:
        X.light((0.13, -0.50, ZS + 0.05), "ff5868", 0.24, 1.0), X.light((0.115, -0.21, ZS + 0.10), "ff5868", 0.20, 0.7)
    V = T_(-0.46, -0.06, ZS)
    X.add(B.vedro(), V).add(B._B["бут"], V @ T_(0.012, -0.006, 0.075) @ R_("y", 13) @ R_("x", 4) @ R_("z", 30)), X.add(B.bokal(), T_(0.42, -0.06, ZS))
    X.light((-0.30, -0.75, ZS + 0.80), "ffe6cc", 1.60, 1.05 - 0.50 * io_(t, HALF[0], HALF[0] + 0.3), (0.30, 0.60, -0.74), 0.40), X.light((0.60, -0.1, ZS + 0.40), "5cc8ff", 0.95, 0.95), X.light((-0.60, 0.0, ZS + 0.36), "ff5cc0", 0.95, 0.85)
    a, w = cl((t - T2) / (HALF[0] - T2)), io_(t, HALF[0] - 0.30, HALF[0] + 0.25)
    z = cl((t - HALF[0]) / (T3 - HALF[0]))
    E = vlerp(vlerp((0.17, -1.22, ZS + 0.46), (0.07, -1.16, ZS + 0.50), a), (0.03 + 0.03 * z, -1.12 + 0.03 * z, ZS + 0.74), w)
    A = vlerp((0.0, -0.10, ZS - 0.020), (0.0, -0.225, ZS - 0.012), w)
    v = (E, A, mix(34, 33, w), mix(-2.5, 1.0, a) * (1 - w))
    kino.look(vin=0.30, con=0.18, sat=1.10, bloom=0.16)
    return [P8.zalfar(t, v, 7.0), Near((p09._D["пл"], X, v, ((0, -0.2, ZS + 0.15), 0.85)), line=0.005, key=121)]


s2.build = p09.init2


SLOVO = yaz.T("УВОЛЕН")
NB = {"": 4, "en": 4, "de": 5}[yaz.YAZ]  # сколько букв успевает лечь
BUKV = [at("уволят и его") + 0.02 + 0.86 / NB * i for i in range(NB)]  # У, В, О, Л — и кадр обрывается, слово не дописано
SHB = 5.3  # высота букв, см


def _bukvy_mesta():
    w = [lwid(x, SHB, BLACK()) for x in SLOVO]
    k = 13.5 / (sum(w) + 0.40 * (len(w) - 1))
    x, R = 0.95, []
    for z in w:
        R.append((x + z * k / 2, z * k)), (x := x + (z + 0.40) * k)
    return k, R


def kraska_(c, i, a):
    """Буква i кровавой краской, a — сколько секунд ей: проступила, набухла, потекла."""
    k, R = _bukvy_mesta()
    x, w = R[i]
    z = 1 + 0.20 * exp(-a * 22)
    h, VYS = SHB * k, 1.75  # размер букв и во сколько раз они вытянуты вверх
    q = rnd(70 + i)
    c.save(), c.translate(x, 6.1), c.scale(z, z)
    for d in range(3):  # подтёки: растут, на конце капля
        dx, L_, v = (d - 1) * w * 0.30 + q.uniform(-0.1, 0.1), q.uniform(1.0, 3.3), q.uniform(1.5, 3.0)
        L = L_ * (1 - exp(-max(0.0, a - 0.05 - 0.05 * d) * v))
        if L < 0.05:
            continue
        r = q.uniform(0.11, 0.18)
        y0 = h * 0.36 * VYS
        p = poly([(dx - r * 1.7, y0 - 0.5), (dx + r * 1.7, y0 - 0.5), (dx + r * 0.8, y0 + 0.35), (dx + r * 0.7, y0 + L), (dx - r * 0.7, y0 + L), (dx - r * 0.8, y0 + 0.35)])
        for col, e in (("7c0a18", 0.07), ("d01626", 0.0)):
            f = pt(col, 1, 2 * e) if e else pt(col)
            c.drawPath(p, f), c.drawPath(ell(dx, y0 + L, r * 1.25 + e, r * 1.55 + e), pt(col))
        c.drawPath(ell(dx - r * 0.4, y0 + L - r * 0.2, r * 0.28, r * 0.5), pt("ffc8c0", 0.9))
    s_ = SLOVO[i]
    c.save(), c.scale(1, VYS)
    lab(c, s_, 0.10, 0.14, h, BLACK(), pt("3c0814", 0.55, blur=0.12))
    lab(c, s_, 0, 0.05, h, BLACK(), pt("7c0a18", 1, 0.16)), lab(c, s_, 0, 0, h, BLACK(), pt("d01626"))
    c.save(), c.translate(-0.05, -0.07), lab(c, s_, 0, 0, h, BLACK(), pt("ff6a62", 0.55, 0.05)), c.restore()  # мокрый край
    c.restore()
    for _ in range(9):  # брызги
        b, e = q.uniform(0, 2 * pi), w * q.uniform(0.55, 0.95) * out(a, 0, 0.10, 2)
        r = q.uniform(0.04, 0.13)
        c.drawPath(ell(e * cos(b), 1.25 * e * sin(b), r, r), pt("d01626"))
    c.restore()


def ugroza(v, M, t):
    """Поверх кадра: буквы лежат на пропуске, в его перспективе."""
    import mixkit as MX

    def f(c, *_):
        kk = c.getTotalMatrix().getScaleX()
        view = go.View(*v[:3], int(round(W * kk)), int(round(H * kk)), v[3])
        P = (M @ np.array([[-0.075, 0.0525, 0.0033, 1], [0.075, 0.0525, 0.0033, 1], [0.075, -0.0525, 0.0033, 1], [-0.075, -0.0525, 0.0033, 1]]).T).T[:, :3]
        X_, Y_, _z = MX.p2(view, kk, P)
        m = skia.Matrix()
        m.setPolyToPoly([skia.Point(0, 0), skia.Point(15, 0), skia.Point(15, 10.5), skia.Point(0, 10.5)], [skia.Point(float(a), float(b)) for a, b in zip(X_, Y_)])
        c.save(), c.concat(m)
        c.clipPath(rr(0, 0, 15, 10.5, 0.8), skia.ClipOp.kIntersect, True)
        c.translate(7.5, 5.5), c.rotate(-4), c.translate(-7.5, -5.5)
        for i, b in enumerate(BUKV):
            if t > b:
                kraska_(c, i, t - b)
        c.restore()

    return f


# печать над пропуском: подошва мокрая от краски, капля за каплей и пишет слово
KRM = mat2("e8222f", "c51525", "74091a", "3a0510", "ffe0d8", "e8606c", hard=0, hiw=1.0, line=0.30, ref=0.22)
PSH, PX0 = 0.118, 0.0635  # ширина печати, м; её середина по пропуску от левого края
PAD_ = 0.13  # столько капля летит
KAPL = [(0, 2.3), (0.16, 1.6), (0.48, 0.75), (0.86, 0.1), (1.0, -0.35), (0.86, -0.85), (0.48, -1.2), (0, -1.32)]


def pechat_(X, D, PR, t):
    """Печать пришла сверху и зависла над пропуском; с передней кромки срывается капля под каждую букву, последняя не успевает."""
    f = out(t, T4 + 0.06, BUKV[0] - 0.34, 2.6)
    if t < T4 + 0.06:
        return
    k = PSH / (t01.SW * CM)
    tolch = sum(0.0040 * exp(-(t - b + PAD_) * 13) * sin((t - b + PAD_) * 34) for b in BUKV if t > b - PAD_)
    h = mix(0.30, 0.058, f) + 0.0011 * sin(t * 23) * f + tolch
    S = PR @ T_(PX0 - 0.075 + 0.10 * (1 - f), 0.036 + 0.10 * (1 - f), h) @ R_("z", 1.5 + 14 * (1 - f)) @ R_("x", -24 + 1.5 * sin(t * 3.1) + 16 * (1 - f)) @ R_("y", 1.2 * sin(t * 2.3) - 12 * (1 - f)) @ S_(k)
    X.add(D["печать"], S)
    a, b = t01.SW * CM, t01.SH * CM
    q = rnd(31)
    g = Geo()  # краска на подошве: слой с неровным верхом и валик по нижней кромке
    rbox(g, (0, 0, 0.060), (a * 1.035, b * 1.06, 0.30), 0.10, KRM, n=5)
    X.add(g.done(), S)
    kr = lambda x: (S @ np.array([x, -b * 0.475, -0.050, 1.0]))[:3]
    g = Geo()
    for i, (u, L, r) in enumerate(((0.035, 5, 2.4), (0.10, 11, 3.0), (0.155, 4, 1.9), (0.27, 7, 2.6), (0.33, 3, 2.0), (0.42, 12, 2.8), (0.55, 5, 2.2), (0.61, 9, 2.7), (0.74, 4, 2.1), (0.80, 13, 3.1), (0.91, 6, 2.3), (0.965, 9, 2.6))):  # висят и медленно тянутся вниз
        L, r = L / 1000 * (0.45 + 0.75 * io_(t, T4 + 0.1, DUR + 0.3)) * (0.3 + 0.7 * f), r / 1000
        g.lathe([(0, 0.003), (r * 2.6, 0.001), (r * 2.1, -0.0022), (r * 1.25, -0.0045), (r * 0.80, -0.0045 - L * 0.45), (r * 0.72, -0.0045 - L * 0.8), (r * 1.0, -0.0045 - L - r * 0.5), (r * 1.08, -0.0045 - L - r * 1.2), (r * 0.75, -0.0045 - L - r * 1.9), (0, -0.0045 - L - r * 2.25)], KRM, T_(*kr((u - 0.5) * a)), 16)
    kk, R = _bukvy_mesta()
    for i in range(min(len(BUKV) + 1, len(R))):  # капли-буквы
        tb = BUKV[0] + (BUKV[1] - BUKV[0]) * i if i < len(BUKV) else DUR + 0.02
        x, y = R[i][0] / 100 - 0.075, (5.25 - 6.1) / 100
        c, s = cos(4 * pi / 180), sin(4 * pi / 180)
        x, y = x * c - y * s, x * s + y * c
        p1 = (PR @ np.array([x, y, 0.004, 1.0]))[:3]
        p0 = kr(cl((x + 0.075 - PX0) / PSH + 0.5, 0.03, 0.97) * a - a / 2) - np.array([0, 0, 0.005])
        n = t - tb + PAD_
        if n < 0:  # набухает
            u = io_(t, tb - PAD_ - 0.34, tb - PAD_)
            if u > 0 and f > 0.6:
                r = 0.0062 * (0.35 + 0.65 * u)
                g.lathe([(r * w_, r * z_ - r * 2.0 * u) for w_, z_ in KAPL] if u < 0.999 else [(r * w_, r * z_ - 2 * r) for w_, z_ in KAPL], KRM, T_(*p0), 18)
        elif n < PAD_:  # летит
            u = (n / PAD_) ** 1.7
            r = 0.0062
            p = p0 * (1 - u) + p1 * u - np.array([0, 0, 2 * r * (1 - u)])
            g.lathe([(r * 0.88 * w_, r * z_ * 1.35) for w_, z_ in KAPL], KRM, T_(*p), 18)
        elif n < PAD_ + 0.26:  # шлёпнулась: брызги короной
            m, q2 = n - PAD_, rnd(90 + i)
            for _ in range(11):
                an, v, w0 = q2.uniform(0, 2 * pi), q2.uniform(0.05, 0.17), q2.uniform(0.25, 0.62)
                z = w0 * m - 3.4 * m * m
                if z > 0:
                    X.ball(KRM, (p1[0] + v * m * cos(an), p1[1] + v * m * sin(an), p1[2] + z), q2.uniform(0.0007, 0.0017))
    X.add(g.done())


def bumagi_(X, D):
    X.add(D["комната"]).add(D["буквы"][1]).add(D["стол"]).add(D["бювар"], T_(0.0, -0.03, O.DT))
    KS.polozh(X, D["кейс"], T_(0.335, 0.225, O.DT) @ R_("z", 66), 90, 5)
    X.add(D["листок"], T_(-0.175, -0.150, O.DT + 0.012) @ R_("z", 152) @ R_("x", -84))


def lenta_(X, PR):
    g = O.lenta([(0.0, 0.062, 0.004), (0.004, 0.074, 0.008), (0.040, 0.094, 0.008), (0.088, 0.090, 0.003), (0.126, 0.056, 0.0012), (0.138, 0.004, -0.001), (0.118, -0.052, -0.001), (0.060, -0.084, -0.001), (-0.030, -0.092, -0.001), (-0.110, -0.078, -0.001), (-0.190, -0.090, -0.001)], 0.0105, O.LENT)
    g.lathe([(0.0055, 0), (0.0055, 0.004), (0.003, 0.0055), (0, 0.0055)], O.LATUN, T_(0.0, 0.062, 0.002), 18)
    rbox(g, (0, 0.0550, 0.0042), (0.020, 0.012, 0.0022), 0.0008, O.LATUN, n=1)
    X.add(g.done(), PR)


def s4(t):
    """Пропуск Вадима: над ним мокрая красная печать, с неё падают капли и складываются в «У В О Л», слово обрывается склейкой."""
    D = O.init()
    X = Heap()
    zb = O.DT + 0.0052
    bumagi_(X, D)
    X.add(D["заём"], T_(-0.020, 0.055, zb) @ R_("z", 5))
    u = out(t, T4 - 0.02, T4 + 0.30, 2.4)  # пропуск бросили на договор
    PR = T_(0.020 + 0.10 * (1 - u), -0.088 - 0.16 * (1 - u), zb + 0.0022 + 0.05 * (1 - u)) @ R_("z", -4 - 30 * (1 - u))
    X.add(D["пропуск"][0], PR)
    lenta_(X, PR)
    pechat_(X, D, PR, t)
    kr = sum(0.22 * io_(t, b, b + 0.08) for b in BUKV)
    X.light((0.02, -0.16, O.DT + 0.10), "ff4048", 0.24, 0.9 * kr)
    X.light((-0.68, 0.16, O.DT + 0.34), "ffdc9c", 1.3, 0.6), X.light((-0.30, -0.30, O.DT + 0.50), "ffe0b0", 0.80, 0.34 * (1 - 0.5 * kr)), X.light((0.4, 0.9, 1.6), "7c8cff", 1.5, 0.5)
    a, w = cl((t - T4) / (BUKV[0] - T4)), io_(t, BUKV[0] - 0.34, BUKV[0] - 0.02)
    z = cl((t - BUKV[0]) / (DUR - BUKV[0]))
    sh = shake(t, [(T4 + 0.26, 0.0012, 5.0)] + [(b, 0.0022 + 0.0006 * i, 6.0) for i, b in enumerate(BUKV)])
    E = vlerp((0.000 + 0.012 * a, -0.355, O.DT + 0.455), (0.020, -0.372 + 0.016 * z, O.DT + 0.290 - 0.022 * z), w) + sh
    A = vlerp((0.012, 0.000, O.DT), (0.020, -0.082, O.DT + 0.016), w) + sh * 0.5
    kino.look(vin=0.34 + 0.10 * kr, con=0.18, sat=1.06, bloom=0.08)
    kino.focus(E, A, near=0.10, far=0.16, rf=7, rn=6, k=0.6)
    v = (E, A, mix(38, 32, w), mix(-3, 2.5, w))
    return D["pl"], X, v, ((0.03, -0.05, O.DT), 0.42), None, ugroza(v, PR, t)


VST = 340.0  # «а вторую берёт в кредит на работе твой»: своё место на шкале сцен
UDAR, KIRP = 0.86, 1.30  # печать «ВЫДАНО», следом деньги


def s5(t):
    """Договор займа: печать бьёт «ВЫДАНО», рядом ложатся триста тысяч. Вадима ещё не видно."""
    D = O.init()
    X = Heap()
    m = t - VST
    n = m - UDAR
    zb = O.DT + 0.0052
    bumagi_(X, D)
    Z_ = T_(-0.020, 0.030, zb + (0.004 * abs(sin(n * 30)) * exp(-n * 12) if n > 0 else 0)) @ R_("z", 4)
    X.add(D["заём"] if n >= 0 else D["заём0"], Z_)
    b = Z_ @ T_((5.6 - 10.5) / 100, (14.85 - 22.6) / 100, 0.0015) @ R_("z", 8)
    if n < 0:
        z = 0.30 * (1 - in_(m, UDAR - 0.30, UDAR, 2.0)) + 0.02 * sin(pi * io_(m, UDAR - 0.60, UDAR - 0.30))
        S = b @ T_(0.10 * (z / 0.30), 0.05 * (z / 0.30), z) @ R_("x", -10 * z / 0.30) @ R_("y", 8 * z / 0.30)
    else:
        z = 0.42 * in_(m, UDAR + 0.10, UDAR + 0.42, 1.7)
        S = b @ T_(0.55 * z, 0.28 * z, z) @ R_("x", 16 * io_(m, UDAR + 0.08, UDAR + 0.22)) @ R_("y", 20 * z)
    if z < 0.40:
        X.add(D["печать"], S @ S_(0.074 / (t01.SW * CM)))
    f = in_(m, KIRP - 0.22, KIRP, 1.8)
    if f > 0:
        k = m - KIRP
        KS.kirpich(X, D["кейс"], T_(0.130, -0.020, zb + 0.24 * (1 - f) + (0.006 * abs(sin(k * 26)) * exp(-k * 13) if k > 0 else 0)) @ R_("z", 78 + 26 * (1 - f)) @ R_("x", 12 * (1 - f)))
    X.light((-0.68, 0.16, O.DT + 0.34), "ffdc9c", 1.3, 0.6), X.light((-0.30, -0.30, O.DT + 0.50), "ffe0b0", 0.80, 0.34), X.light((0.4, 0.9, 1.6), "7c8cff", 1.5, 0.5)
    a, w = cl(m / UDAR), io_(m, KIRP - 0.42, KIRP + 0.12)
    sh = shake(m, [(UDAR, 0.0040, 6.0), (KIRP, 0.0030, 6.0)])
    E = vlerp((-0.015 + 0.03 * a, -0.375 + 0.03 * a, O.DT + 0.43 - 0.05 * a), (0.050, -0.420, O.DT + 0.40 - 0.02 * cl(m - KIRP)), w) + sh
    A = vlerp((-0.018, 0.055 - 0.035 * a, O.DT), (0.045, -0.005, O.DT + 0.01), w) + sh * 0.5
    kino.look(vin=0.34, con=0.18, sat=1.06, bloom=0.08)
    kino.focus(E, A, near=0.12, far=0.20, rf=6, rn=5, k=0.6)
    return D["pl"], X, (E, A, 39, mix(4, -3, w)), ((0.03, -0.02, O.DT), 0.46), None


s5.build = p09.init3
s4.build = p09.init3
SHOTS = [(p09.s1, p09.T0, None), (s2, *p09.SHOTS[1][1:]), (s3, *p09.SHOTS[2][1:]), (s4, *p09.SHOTS[3][1:]), (p09.s1, p09.VST, p09.SHOTS[0][2]), (s5, VST, None)]

"""Финал, кадры 18, 19 и 23. «Теперь ты везёшь ему все шестьсот тысяч, и свои, и Вадима.» «Всю дорогу ты репетируешь: „Лёша, я, кажется, очень хороший клоун“.» «Остаётся вернуть Юлю.»
Обе половины в одной сумке, молния закрывается над ними → ночной мост бежит в заднем стекле → зеркало, в нём твои глаза и брови: пробуешь смешное. Кадр 23: та же сумка пустая, по коже проходит синяя мигалка."""
from f20 import *
from f20 import _Q
import f20, p17, naber11 as Nb, f01, go
from p17 import CX, zad_, mashina
from forma import Heap
from f01 import odin
import ty11

ZIP0, ZIP1, OKNO, T19, DUR = 1.42, 2.36, 2.62, 4.10, 7.90  # молния; взгляд в окно; зеркало
VB, ZB, PR = 13.0, 9.0, 48.0  # скорость на мосту, высота проезжей части над водой, пролёт
_E = {}
ASF = mat2("5c6088", "363a60", "161a38", "080a1c", "c0c8ff", "4c5488", hard=0, hiw=0.9, line=0.0, tex=1)
FERM = mat2("8c7ca8", "54486e", "221c3c", "0c0a1c", "ffd8a8", "6c64a0", hard=0, hiw=0.7, line=0.3)
POTN = mat2("7c70ac", "50487c", "2c2850", "100e24", "b8b0f0", "5c5490", hard=0, hiw=0.1, line=0.3)
POTK = mat2("9488c0", "645a94", "383260", "141230", "d0c8ff", "746aa4", hard=0, hiw=0.2, line=0.35)
LAMPM = lum("ffd89a", 1.0)
GIR = lum("ffc070", 1.0)
VODA_ = mat2("20305c", "14204a", "0a1030", "060a20", "a0b0f0", "3c4c90", hard=0, hiw=1.0, line=0)


def asfalt(c):
    """Полотно 14 × 12 м: мокрый асфальт, разметка, пятна света."""
    c.drawRect(skia.Rect.MakeWH(14, 12), pt("8088a8"))
    q = rnd(3)
    for _ in range(300):
        x, y = q.uniform(0, 14), q.uniform(0, 12)
        c.drawPath(ell(x, y, q.uniform(0.1, 0.5), q.uniform(0.3, 1.4)), pt("5c6488" if q.random() < 0.5 else "a8b0d0", 0.12, blur=0.1))
    for x in (3.6, 10.4):
        c.drawRect(skia.Rect.MakeXYWH(x - 0.08, 2.0, 0.16, 4.5), pt("f4f0ff")), c.drawRect(skia.Rect.MakeXYWH(x - 0.08, 8.0, 0.16, 4.0), pt("f4f0ff"))
    for x in (6.85, 7.15):
        c.drawRect(skia.Rect.MakeXYWH(x - 0.07, 0, 0.14, 12), pt("ffe0a0"))


def init():
    if "готово" in _E:
        return
    f20.init()
    im, skp = Nb.reka()
    tx = Tex(1024, 1024)
    tx.add("асф", 14, 12, asfalt, 60)
    pl = Place(tx.done(), np.full((8, 8, 3), (22, 30, 64), "u1"), (-5, 5, 1.0), im, np.array(skp, "f8"), L=(-0.45, -0.40, 0.80), fog=(52, 44, 96, 60.0, 260.0, 1, 1), dark=0.55)
    pl.tn = np.array([0.66, 0.62, 0.86, 1.0, 0.5])
    _E["мост"] = pl
    g = Geo()  # один пролёт: полотно, перила, арка с подвесками и лампами
    for j in range(4):
        y = -PR / 2 + 12 * j
        g.face([(-7, y, 0), (7, y, 0), (7, y + 12, 0), (-7, y + 12, 0)], ASF, tx.uv("асф", (0, 12), (14, 12), (14, 0), (0, 0)))
    for s in (-1, 1):
        x = s * 7.6
        g.box((s * 8.6, 0, 0.10), (2.4, PR, 0.24), FERM)
        for z in (0.55, 0.85, 1.12):
            g.tube([(s * 9.6, -PR / 2, z), (s * 9.6, PR / 2, z)], 0.035, FERM, 6)
        for y in np.arange(-PR / 2 + 1, PR / 2, 2.0):
            g.box((s * 9.6, y, 0.66), (0.06, 0.06, 0.92), FERM)
        ar = lambda y: 0.6 + 10.5 * (1 - (2 * y / PR) ** 2)
        Y_ = np.linspace(-PR / 2, PR / 2, 49)
        g.tube([(x, y, ar(y)) for y in Y_], 0.32, FERM, 10)
        g.tube([(x, y, ar(y) - 1.1 * cos(pi * y / PR)) for y in Y_], 0.16, FERM, 8)
        for y in np.arange(-PR / 2 + 3, PR / 2, 3.0):
            g.tube([(x, y, 0.2), (x, y, ar(y) - 1.0 * cos(pi * y / PR))], 0.055, FERM, 6)
            g.lathe([(0.10 * sin(a), -0.10 * cos(a)) for a in np.linspace(0, pi, 8)], GIR, T_(x - s * 0.36, y, ar(y) - 0.1), 10)
        for y in np.arange(-PR / 2 + 6, PR / 2, 12.0):  # фонари
            g.tube([(s * 7.5, y, 0.2), (s * 7.5, y, 6.4), (s * 6.9, y, 7.0), (s * 5.9, y, 7.1)], 0.075, FERM, 8)
            g.lathe([(0.0, 0.0), (0.34, 0.02), (0.26, 0.14), (0, 0.17)], LAMPM, T_(s * 5.7, y, 6.98), 16)
    for y in np.arange(-PR / 2 + 6, PR / 2, 12.0):
        g.box((0, y, 11.2 - 10.5 * (2 * y / PR) ** 2), (15.2, 0.30, 0.30), FERM)
    _E["пролёт"] = g.done()
    # пустая сумка: борта осели, рот раскрыт
    k2 = dict(SU._G)
    SU._G.clear()
    ru = SU.RUCHKI
    SU.RUCHKI = (ru[0], (1, [(x, -y, z_) for x, y, z_ in ru[0][1]]))
    _E["пустая"] = SU.bag(Sa._K["tx"], 0.44)
    SU.RUCHKI = ru
    SU._G.clear(), SU._G.update(k2)
    _E["готово"] = 1


def faza(t):
    """Сколько света фонаря сейчас над машиной: 0..1, и где он по ходу: −1 спереди … 1 сзади."""
    q = ((VB * t) / 12.0 + 0.35) % 1.0
    return exp(-(((q - 0.5) / 0.20) ** 2)), 2 * q - 1


def most_(v, t, key=0, soft=1.6, nazad=True, x0=-3.6, over=None):
    """Мост вокруг машины: v — глаз в осях машины (CX, 0). Полотно лежит на высоте ZB над водой."""
    X, Q = Kucha(), Kucha()
    sd = (VB * t) % PR
    for i in range(-5, 2) if nazad else range(-1, 6):
        Q.add(_E["пролёт"], T_(0, PR * i - sd, 0))
    f05.perenos(X, Q, T_(0, 0, ZB))
    D_ = np.array([x0 - CX, 0, ZB])
    v2 = (np.asarray(v[0]) + D_, np.asarray(v[1]) + D_, v[2], v[3])
    s = -1 if nazad else 1
    for i in range(3):
        y = s * (6 + 12 * i) - (sd % 12.0)
        X.light((-5.0, y, ZB + 6.2), "ffc078", 9.0, 0.9), X.light((5.0, y, ZB + 6.2), "ffc078", 9.0, 0.6)
    return Far((_E["мост"], X, v2, ((x0, s * 20.0, ZB + 2), 26.0)), soft=soft, over=over, key=key)


# ------------------------------------------------------------ сумка
def yarlyk(xs):
    """Нашивка на коже при таком положении бегунка."""
    k = round(xs * 50) / 50
    if ("я", k) not in _E:
        kr = _E.setdefault("ярлык0", None)
        d0, d1 = SU.wall, None
        from scipy.interpolate import griddata
        import cv2

        U_, V_ = np.meshgrid(np.linspace(pi + 0.05, 2 * pi - 0.05, 200), np.linspace(0.0, 1.0, 70), indexing="ij")
        P, P0 = SU.wall(U_, V_, k).reshape(-1, 3), SU.wall(U_, V_, 0.44).reshape(-1, 3)
        q = Sa.VU
        xs_, zs_ = np.meshgrid(np.linspace(q[0], q[1], 61), np.linspace(q[2], q[3], 21), indexing="ij")
        f = [cv2.GaussianBlur(griddata(A[:, [0, 2]], A[:, 1], (xs_, zs_), method="linear", fill_value=-0.14), (0, 0), 1.6) for A in (P, P0)]
        _E["я", k] = (f[0] - f[1]).astype("f4")
    dy = _E["я", k]
    import cv2

    e = dict(Sa._K["ярлык"])
    V = np.array(e["V"], "f8")
    sh = V.shape
    V = V.reshape(-1, 3)
    q = Sa.VU
    i, j = (V[:, 0] - q[0]) / (q[1] - q[0]) * 60, (V[:, 2] - q[2]) / (q[3] - q[2]) * 20
    V[:, 1] += cv2.remap(dy, np.clip(j, 0, 20).astype("f4").reshape(-1, 1), np.clip(i, 0, 60).astype("f4").reshape(-1, 1), cv2.INTER_LINEAR).ravel()
    e["V"] = V.reshape(sh).astype(np.asarray(Sa._K["ярлык"]["V"]).dtype)
    return e


def s18(t):
    init()
    D = Sa.init()
    O = lambda x, dy, z: np.array([CX + x, dy, z])
    f_, gde = faza(t)
    tr = 0.0012 * sin(t * 23) + 0.0008 * sin(t * 37)
    b, a = io_(t, 0.0, 2.4), io_(t, OKNO - 0.10, OKNO + 0.75)
    E = vlerp(vlerp(O(0.010, -0.420, 1.190), O(-0.020, -0.470, 1.165), b), O(-0.010, -0.86, 1.150), a) + [0, 0, tr]
    A = vlerp(vlerp(O(-0.060, -1.235, 0.600), O(-0.060, -1.245, 0.592), b), O(-0.015, -2.60, 1.205), a) + [0, 0, tr]
    v = (E, A, mix(mix(43.0, 42.0, b), 50.0, a), 1.0 * sin(0.9 * t) * (1 - a))
    z = io_(t, ZIP0, ZIP1)
    xs = mix(0.44, -0.24, z) if t > ZIP0 else 0.44
    xs = mix(0.30, -0.24, z) if t > ZIP0 else 0.30
    sel = -0.004 - 0.082 * io_(t, ZIP0 - 0.42, ZIP0 + 0.22)  # пачки утрясаются, чтобы молния сошлась
    M0 = Sa.mesto(-0.034 * 1.06 + 0.006)

    def vesh(X, M):
        MB = M @ M0
        k2, ru = dict(SU._G), SU.RUCHKI
        SU._G.clear()
        SU.RUCHKI = ((-1, [(-0.182, -0.137, 0.070), (-0.184, -0.139, 0.120), (-0.168, -0.143, 0.190), (-0.110, -0.147, 0.262), (0.0, -0.150, 0.288), (0.110, -0.147, 0.262), (0.168, -0.143, 0.190), (0.184, -0.139, 0.120), (0.182, -0.137, 0.070)]), ru[1])
        k = round(xs * 200) / 200
        if ("б", k) not in _E:
            if len([q for q in _E if isinstance(q, tuple) and q[0] == "б"]) > 6:
                for q in [q for q in _E if isinstance(q, tuple) and q[0] == "б"]:
                    del _E[q]
            _E["б", k] = SU.bag(D["tx"], k)
        SU.RUCHKI = ru
        SU._G.clear(), SU._G.update(k2)
        X.add(_E["б", k], MB)
        if xs > -0.235:
            sz = S_(1.0, 1 - 0.55 * io_(z, 0.0, 0.55), 1.0)  # борта сходятся и поджимают кучу
            X.add(D["деньги"], MB @ T_(0, 0, sel) @ sz), X.add(D["пачка"][1], MB @ T_(0, 0.02 * z, sel - 0.03 * z) @ D["верх"])
        X.add(yarlyk(xs), MB)
        for nm, x, kr in (("бирка2", 0.088, 3.0), ("бирка", -0.088, -4.0)):  # твоя и Вадима
            kc = 2.5 * sin(2.3 * t + x * 20)
            X.add(D[nm], MB @ T_(x, -0.1610, 0.2335 - 0.030 * (x / 0.11) ** 2) @ R_("y", kr + kc) @ R_("x", 77) @ S_(0.72))
        X.light(O(0.30 - 0.5 * gde, -0.75 - 0.35 * gde, 1.25), "ffc070", 1.15, 0.25 + 1.55 * f_), X.light(O(-0.40, -0.90, 1.05), "7ca4ff", 0.9, 0.55)

    kino.look(vin=0.34, con=0.15, sat=1.08, bloom=0.20)
    L = [most_(v, t, 521, 3.0 - 1.6 * a), lambda c: p17.steklo_szadi(c, v, 0.0, t, 0.25), zad_(t, v, vesh, 1.06, 522, sv=0.45 + 0.5 * f_)]
    return L


# ------------------------------------------------------------ зеркало
SLOG = ((0.95, 1.20), (1.22, 1.40), (1.42, 1.58), (1.60, 1.84), (1.86, 2.02), (2.06, 2.26), (2.28, 2.44), (2.48, 2.66), (2.68, 2.90))


def s19(t):
    """Глаза в салонном зеркале: сначала на дорогу, потом брови пробуют смешное."""
    init()
    D, M = Sa.init(), mashina(0.0)
    n = t - T19
    f_, gde = faza(t)
    tr = 0.0010 * sin(t * 23) + 0.0006 * sin(t * 37)
    q = io_(n, 0.0, DUR - T19)
    E = np.array([CX - 0.030 + 0.006 * q, -0.030 + 0.045 * q, 1.196 + tr])
    v = (E, np.array([CX - 0.004, 0.335, 1.122 + tr]), 47.0, 0.0)  # взгляд ниже: навигатор выше титров
    Mz = M @ T_(0.0, 0.335, 1.222) @ R_("z", 13) @ R_("x", 6)
    w = cam(v)

    def P(p):
        d = w.R @ (np.asarray(p) - w.E)
        return (540 + 1080 * w.F / w.W * d[0] / d[2], 960 - 1920 * w.F / w.H * d[1] / d[2])

    Y = Heap()
    Y.add(D["перёд"], M).add(D["капот"], M), Y.add(D["руль"], M @ Sa.RULM)
    if "засл" not in _E:  # люк закрыт шторкой: ночью он не светится
        g = Geo()
        g.box((0, 0.372, 1.395), (1.42, 0.012, 0.170), Sa.PLAS), rbox(g, (0, 0.03, 1.272), (1.36, 0.56, 0.030), 0.012, POTN, n=2), [rbox(g, (sx * 0.345, 0.175, 1.254), (0.42, 0.170, 0.018), 0.008, POTK, n=2) for sx in (-1, 1)]
        _E["засл"] = g.done()
    Y.add(_E["засл"], M)
    Y.light((CX - 0.3 * gde, -0.25, 1.02), "ffc070", 1.0, 0.10 + 0.60 * f_), Y.light((CX + 0.45, 0.20, 1.10), "7c98ff", 1.1, 0.5), Y.light((CX - 0.35 * gde, -0.05, 0.98), "ffb878", 1.0, 0.30 + 1.10 * f_), Y.light((CX + 0.50, 0.05, 0.98), "9c90ff", 1.1, 1.10)
    hw, hh, r = 0.121, 0.029, 0.016
    kr = [P((Mz @ np.array([sx * (hw - r) + r * cos(a), -0.0092, sz * (hh - r) + r * sin(a), 1]))[:3]) for sx, sz, a0 in ((1, 1, 0), (-1, 1, pi / 2), (-1, -1, pi), (1, -1, 1.5 * pi)) for a in np.linspace(a0, a0 + pi / 2, 7)]
    x_, y_ = np.array(kr).T
    ce, sh = np.array([x_.mean(), y_.mean()]), x_.max() - x_.min()
    # лицо: брови и глаза
    sm = io_(n, 1.05, 1.35) * (1 - 0.35 * io_(n, 2.95, 3.3))
    br = sm * (0.55 + 0.45 * sin(2 * pi * 1.15 * (n - 1.1)))
    mor = max(gorb(n, 0.55, 0.72), gorb(n, 2.02, 2.18), gorb(n, 3.30, 3.46))
    vz = -0.55 * (1 - io_(n, 0.70, 0.95)) + 0.35 * gorb(n, 1.4, 2.0)
    LP = dict(look=vz, lookY=0.10 * (1 - io_(n, 0.7, 0.95)), open=0.62 * (1 - 0.94 * mor) + 0.10 * sm, mouth="lyb", talk=0, bi=-0.15 + 0.75 * br, bo=0.10 + 0.55 * br, by=-0.55 * br)
    m = odin(("глаза", t), lambda: Obem("ty", (0, 0, 0), LP, lean=2, yaw=-5 + 5 * io_(n, 0.7, 0.95), nod=0, tilt=1.5 + 3.5 * sin(2.2 * n) * sm, L=(-0.45, -0.60, 0.45)))
    pk = Ob.holst(_Q["кор"])
    pk.L, pk.tn = np.array([-0.45, -0.62, 0.62]), np.array([0.90, 0.76, 0.92, 1.0, 0.5])
    Ob.holst_kadr(("глаза", t), m)
    Q = Kucha()
    m.v_scenu(Q)
    gl = 0.5 * (m.lic(-30, 0, 60) + m.lic(30, 0, 60))
    Q.light(tuple(gl + [-0.30 + 0.5 * gde, -0.45, 0.28]), "ffb078", 0.75, 0.35 + 1.15 * f_), Q.light(tuple(gl + [0.35, -0.35, 0.05]), "8ca4ff", 0.7, 0.75)
    Zh.vkl((Ob.MAT["ty"]["kozha"],), (), ())
    # своя камера: ширина зеркала = 0,245 м на лице; глаз сдвинут так, чтобы лицо попало в стекло
    Fp = sh / 0.232 * 0.9  # точек на метр × расстояние 0,9
    fov = 2 * math.degrees(math.atan(540 / Fp))
    ax, ay = math.atan2(540 - ce[0], Fp), math.atan2(960 - ce[1], Fp)
    c0 = gl + np.array([0, 0, 0.004])
    Em = c0 + np.array([0, -0.9, 0.0])
    vm = (Em, Em + np.array([sin(ax) * cos(ay), cos(ax) * cos(ay), -sin(ay)]), fov, 0.0)

    def za_golovoy(c):
        """В зеркале за тобой: заднее стекло и огни моста назад."""
        c.save(), c.clipPath(poly_(kr), doAntiAlias=True)
        c.drawRect(skia.Rect.MakeWH(1080, 1920), pt("0c1028"))
        X0, Y0, R_l = ce[0], ce[1], sh
        c.drawPath(rr(X0 - 0.46 * R_l, Y0 - 0.15 * R_l, 0.92 * R_l, 0.17 * R_l, 20), pt(sh=lin(0, Y0 - 0.15 * R_l, 0, Y0 + 0.03 * R_l, ["2c2c64", "70508c"])))
        for i in range(12):
            u = ((i / 12 + VB * t / 144.0) % 1.0)  # фонари уходят назад и сходятся
            s_ = 1.0 / (0.6 + 7 * (1 - u) if False else 0.6 + 7 * u)
            for sg in (-1, 1):
                x, y, r_ = X0 + sg * 0.42 * R_l * s_ * 1.2, Y0 - 0.02 * R_l - 0.13 * R_l * s_, 0.022 * R_l * (0.35 + s_)
                c.drawCircle(x, y, r_ * 2.2, pt("ffb45c", 0.35, blur=r_)), c.drawCircle(x, y, r_ * 0.8, pt("ffe4b0", 0.9, blur=r_ * 0.25))
        c.restore()

    def blik(c):
        c.save(), c.clipPath(poly_(kr), doAntiAlias=True)
        x0 = ce[0] - 0.5 * sh + sh * (0.5 + 0.8 * gde)
        c.drawPath(kit.poly([(x0, ce[1] - 200), (x0 + 0.10 * sh, ce[1] - 200), (x0 - 0.02 * sh, ce[1] + 200), (x0 - 0.12 * sh, ce[1] + 200)]), pt("fff0d0", 0.16 * f_, blur=6))
        c.drawPath(poly_(kr), pt("0a0c20", 0.55, 5)), c.restore()

    kino.look(vin=0.36, con=0.15, sat=1.08, bloom=0.20)
    c_ = (tuple(gl), 0.35)
    return [most_(v, t, 531, 5.0, nazad=False), Near((D["pl"], Y, v, ((CX, 0.3, 1.15), 0.8), None, lambda c, w_, k_, *_: Sa.na_ekran(c, w_, k_, M @ Sa.TELM, 0.0735, 0.1565, 390, 830, Sa.telefon(lambda q: karta_b(q, n)))), line=0.003, key=532), za_golovoy, go.In((pk, Q, vm, c_), kr, line=0.004, key=533), blik]


def karta_b(c, n):
    """Навигатор: куда едем и сколько осталось."""
    c.drawRect(skia.Rect.MakeWH(390, 830), pt("141c38"))
    for i in range(7):
        c.drawLine(-20, 330 + i * 95, 410, 270 + i * 95, pt("2c3a68", 1, 12)), c.drawLine(20 + i * 70, 260, 60 + i * 70, 830, pt("243058", 1, 9))
    c.drawPath(kit.poly([(0, 560), (390, 470), (390, 560), (0, 660)]), pt("2c5c98"))
    p = skia.Path()
    p.moveTo(90, 800), p.lineTo(130, 610), p.lineTo(250, 540), p.lineTo(286, 330)
    c.drawPath(p, pt("ffc438", 1, 18)), c.drawCircle(286, 330, 26, pt("ff4038")), c.drawCircle(286, 330, 10, pt("ffffff"))
    c.drawPath(rr(14, 40, 362, 190, 28), pt("1e8a54"))
    lab(c, "БОЛЬНИЦА", 195, 100, 46 * min(1, 316 / lwid("БОЛЬНИЦА", 46, BLACK())), BLACK(), pt("ffffff")), lab(c, "4 мин", 195, 178, 46, BLACK(), pt("d8ffe4"))


def poly_(P):
    return kit.poly(P)


s18.build = s19.build = init
SHOTS = [(s18, 0.0, None), (s19, T19, None)]
TITLES = []


def top(c, t):
    pass

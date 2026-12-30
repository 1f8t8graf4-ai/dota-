"""Сцена 16, предметы и медсестра (30.12): в коридоре у двери стоит медсестра с планшетом — тёмная фигура против красной лампы, лица не видно; карта больного; тапочки у койки и монитор; стол дежурной с её вещами."""
from obsch14 import *
import tapki14, f20 as _f, bolnitsa14, bolnitsa11 as BO, yulya11 as YU, lesha11 as LE, kozha11 as Zh, nogi11 as N11, kit, s10, s10_kadry as KD, f15
from f20 import *
from f20 import _Q
from forma import grid, rbox
from hvat14 import Hvat, korob
from osnova import skydome
import grafika14 as GR

m2 = mat2
HAL = m2("dcecec", "a8c8cc", "50707c", "22343f", "ffffff", "84a8b0", hard=0, hiw=0.05, line=0.30)  # халат
SHAP = m2("e8f4f4", "b8d4d8", "587880", "26363f", "ffffff", "90b0b8", hard=0, hiw=0.05, line=0.30)
KOZH = m2("d8a484", "b47c60", "6c4040", "382028", "ffd8b0", "94604e", hard=0, hiw=0.0, line=0.35)
VOLO = m2("6c4030", "4c2a22", "241414", "120a0c", "c88c60", "3c2220", hard=0, hiw=0.1, line=0.3)
SHTAN = m2("7cb0b4", "548c94", "284850", "122228", "d0f0f0", "447880", hard=0, hiw=0.05, line=0.30)
HROM = s10.HROM
KOZHZ = m2("4c8c90", "306870", "143840", "081c20", "a8dce0", "28585e", hard=0, hiw=0.4, line=0.35)
PLAS = m2("e8ecf0", "b8c0cc", "5c6880", "2c3448", "ffffff", "98a4b8", hard=0, hiw=0.5, line=0.35)
REZI = m2("4c5060", "2c303c", "12141c", "08090e", "a0a8bc", "343846", hard=0, hiw=0.3, line=0.3)
PROST = m2("e4ecf4", "b0c0d0", "566880", "28344a", "ffffff", "8ca0b8", hard=0, hiw=0.05, line=0.25)
ODEY = m2("7c9ce0", "506cb4", "24346c", "101a3c", "c8d8ff", "40589c", hard=0, hiw=0.05, line=0.25, tex=1)
BUMK = m2("fffaf0", "ece4d8", "a49aa4", "585064", "ffffff", "d4ccc8", hard=0, hiw=0.05, line=0.20, tex=1)
DSP = m2("a86c44", "84502f", "44281e", "20120f", "ffc890", "6c4028", hard=0, hiw=0.2, line=0.35)
RAST = m2("dcf0fc", "a8d0e8", "4c7c9c", "203c54", "ffffff", "84b4d0", hard=0, hiw=1.0, line=0.35)
_K = {}


def sliv(*A):
    """Несколько вещей одной сеткой: их отдают туда, где ждут одну."""
    V, N, U, T, G, k = [], [], [], [], [], 0
    for q in A:
        g, M = q if isinstance(q, tuple) else (q, None)
        if isinstance(g, Heap):
            P = [(a, b, c_, d - d.min() if len(d) else d, e) for a, b, c_, d, e in zip(g.V, g.N, g.U, g.T, g.G)]
        else:
            P = [(g["V"], g["N"], g["U"], g["T"], g["G"])]
        for v, n, u, t, e in P:
            if M is not None:
                v, n = v @ M[:3, :3].T + M[:3, 3], n @ np.linalg.inv(M[:3, :3])
            V.append(v), N.append(n), U.append(u), T.append(t + k), G.append(e)
            k += len(v)
    return dict(V=np.concatenate(V), N=np.concatenate(N), U=np.concatenate(U), T=np.concatenate(T), G=np.concatenate(G))


# ------------------------------------------------------------ медсестра
def medsestra(t, xy, ug, nod, tilt=0.0, planshet=1.0):
    """Фигура в полный рост у себя в осях: пол z = 0. ug — куда стоит лицом: 0 к тебе, 180 к двери."""
    K = Kucha()
    a = rad_(ug)
    f = np.array([sin(a), -cos(a), 0.0])
    r = np.array([cos(a), sin(a), 0.0])
    nk = np.array([xy[0], xy[1], 1.425 + 0.002 * sin(1.9 * t)])
    m = Obem("yulya", nk, dict(open=0.40, mouth="line", look=0, lookY=0.2, by=0, bi=0, bo=0, browUp=0.0), fwd=tuple(f), lean=2 + 0.10 * nod, nod=nod, tilt=tilt, k=0.95)
    c = nk + f * 0.215 + np.array([0, 0, -0.300])  # планшет прижат к груди
    for s in (1, -1):
        W = c + r * s * 0.105 + f * 0.018 + np.array([0, 0, -0.050 + 0.02 * s])
        ff, bb = un(-r * s * 0.80 + np.array([0, 0, 0.42]) + f * 0.10), un(f * 0.95 + np.array([0, 0, 0.1]))
        m.ruka(s, W + r * s * 0.03, [("relax", 0.7), ("open2", 0.3)], ff, bb, None, tuple(r * s * 0.7 - f * 0.2 + np.array([0, 0, -0.7])))
    m.v_scenu(K)
    q = Ob.MAT["yulya"]
    zam = {q["tkan"]: HAL, q["rub"]: HAL, q["volos"]: VOLO, q["kozha"]: KOZH, q["kist"]: KOZH, GR.SHEYA_D: KOZH}
    for i, G_ in enumerate(K.G):
        G2 = np.asarray(G_).copy()
        for b, n in zam.items():
            if b is not None:
                G2[np.asarray(G_) == b] = n
        K.G[i] = G2
    g = Geo()
    # шапочка: купол по голове, спереди отворот
    H = m.H
    Hn = np.eye(4)
    u_ = np.linalg.norm(H[:3, 0])
    ax, ay, az = H[:3, 0] / u_, -H[:3, 1] / u_, H[:3, 2] / u_
    Hn[:3, 0], Hn[:3, 1], Hn[:3, 2], Hn[:3, 3] = ax, -az, ay, m.lic(0, -62, -12)
    Hn = Hn @ np.diag([1.0, 1.18, 1.0, 1.0])
    R0 = 88 * u_
    g.lathe([(R0 * 1.02, 0.0), (R0 * 1.04, 0.012), (R0 * 1.00, 0.022), (R0 * 0.99, 0.024), (R0 * 0.97, 0.045), (R0 * 0.84, 0.070), (R0 * 0.50, 0.086), (0, 0.090)], SHAP, Hn, 48, 50)
    # маска: выпуклый лист от переносицы до подбородка
    X_ = lambda u, v: np.stack([(u - 0.5) * 2 * 62, 14 + 62 * v, 78 + 14 * np.sin(pi * v) - 62 * np.abs(u * 2 - 1) ** 2.4 + 2.5 * np.sin(4 * pi * v)], -1)
    def F(u, v):
        P = X_(u, v)
        Q = P.reshape(-1, 3) @ H[:3, :3].T + H[:3, 3]
        Q = Q.reshape(P.shape)
        return Q[..., 0], Q[..., 1], Q[..., 2]
    grid(g, F, 24, 14, SHAP), grid(g, F, 24, 14, SHAP, flip=True)
    # халат ниже пояса, ноги, туфли
    Mb = np.eye(4)
    Mb[:3, 0], Mb[:3, 1], Mb[:3, 3] = r, f, (xy[0], xy[1], 0)
    def Y(p, v):
        A = 2 * pi * p
        kr = 1 + 0.06 * v * np.sin(7 * A + 0.6) + 0.03 * v * np.sin(3 * A)
        z = 1.092 - 0.55 * v  # халат идёт от самой талии по бёдрам, без щели
        rx, ry = (np.interp(v, (0, 0.06, 0.30, 0.55, 1.0), q) for q in ((0.083, 0.087, 0.122, 0.142, 0.168), (0.094, 0.098, 0.126, 0.138, 0.156)))
        return rx * kr * np.cos(A), ry * kr * np.sin(A) + 0.002, z
    grid(g, Y, 72, 26, HAL, None, Mb, cu=True), grid(g, Y, 72, 26, HAL, None, Mb, cu=True, flip=True)

    def Po(p, v):  # пояс
        A, w = 2 * pi * p, 2 * pi * v
        return (0.0865 + 0.0045 * np.cos(w)) * np.cos(A), (0.0975 + 0.0045 * np.cos(w)) * np.sin(A) + 0.002, 1.084 + 0.015 * np.sin(w)
    grid(g, Po, 72, 10, HAL, None, Mb, cu=True), grid(g, Po, 72, 10, HAL, None, Mb, cu=True, flip=True)
    K.add(g.done())
    if "ноги" not in _K:
        g = Geo()
        for i, s in enumerate((-1, 1)):
            N11.shtanina(g, [(s * 0.075, 0.0, 0.64), (s * 0.078, 0.0, 0.50), (s * 0.080, 0.0, 0.34), (s * 0.082, 0.0, 0.20), (s * 0.084, 0.0, 0.075)], SHTAN, r=(0.068, 0.062, 0.058, 0.060), seed=i)
            rbox(g, (s * 0.086, 0.045, 0.034), (0.088, 0.235, 0.066), 0.030, PLAS, n=5), rbox(g, (s * 0.086, 0.045, 0.008), (0.094, 0.242, 0.016), 0.007, REZI, n=2)
        _K["ноги"] = g.done()
    K.add(_K["ноги"], Mb)
    g = Geo()
    Mp = np.eye(4)
    Mp[:3, 0], Mp[:3, 1], Mp[:3, 2], Mp[:3, 3] = r, f, (0, 0, 1), c
    Mp = Mp @ R_("x", -10)
    rbox(g, (0, 0, 0), (0.235, 0.006, 0.325), 0.003, DSP, Mp, n=2), rbox(g, (0, -0.005, 0.010), (0.212, 0.003, 0.290), 0.001, PLAS, Mp, n=1), rbox(g, (0, -0.007, 0.150), (0.100, 0.014, 0.026), 0.004, HROM, Mp, n=2)
    K.add(g.done())
    return K




def mebel():
    """Коридор обжит: стулья для родителей, каталка, капельница, поручень, флакон на стене, ведро с табличкой."""
    if "мебель" in _K:
        return _K["мебель"]
    g = Geo()
    for i in range(3):  # стулья слева, на одной раме
        y = 11.95 + 0.52 * i
        rbox(g, (-0.92, y, 0.44), (0.44, 0.46, 0.045), 0.020, KOZHZ, n=3), rbox(g, (-1.135, y, 0.70), (0.045, 0.46, 0.42), 0.020, KOZHZ, T_(0, 0, 0), n=3)
    for y in (11.75, 13.25):
        g.tube([(-0.74, y, 0.0), (-0.76, y, 0.40), (-1.12, y, 0.40), (-1.16, y, 0.0)], 0.014, HROM, 12)
    g.tube([(-0.92, 11.72, 0.405), (-0.92, 13.28, 0.405)], 0.016, HROM, 12)
    for s in (-1, 1):  # поручень вдоль стен
        g.tube([(s * 1.155, 0.0, 0.92), (s * 1.155, 14.6, 0.92)], 0.020, DSP, 14)
        for y in np.arange(0.6, 14.6, 1.6):
            g.tube([(s * 1.22, y, 0.90), (s * 1.17, y, 0.905)], 0.010, HROM, 8)
    # каталка справа
    yk = 12.45
    rbox(g, (0.88, yk, 0.80), (0.54, 1.80, 0.090), 0.030, KOZHZ, n=3), rbox(g, (0.88, yk, 0.735), (0.56, 1.84, 0.035), 0.010, HROM, n=2), rbox(g, (0.88, yk + 0.62, 0.875), (0.42, 0.34, 0.075), 0.035, PLAS, n=4)
    for sx in (-1, 1):
        g.tube([(0.88 + sx * 0.285, yk - 0.60, 0.74), (0.88 + sx * 0.285, yk - 0.60, 1.00), (0.88 + sx * 0.285, yk + 0.60, 1.00), (0.88 + sx * 0.285, yk + 0.60, 0.74)], 0.011, HROM, 10)
        for sy in (-1, 1):
            g.tube([(0.88 + sx * 0.23, yk + sy * 0.74, 0.72), (0.88 + sx * 0.23, yk + sy * 0.74, 0.14)], 0.015, HROM, 10)
            g.lathe([(0, -0.016), (0.062, -0.016), (0.070, -0.008), (0.070, 0.008), (0.062, 0.016), (0, 0.016)], REZI, T_(0.88 + sx * 0.23, yk + sy * 0.74, 0.070) @ R_("y", 90), 26, 50)
    g.tube([(0.65, yk - 0.74, 0.22), (0.65, yk + 0.74, 0.22), (1.11, yk + 0.74, 0.22), (1.11, yk - 0.74, 0.22), (0.65, yk - 0.74, 0.22)], 0.012, HROM, 8)
    # флакон с антисептиком и коробка перчаток на левой стене
    rbox(g, (-1.17, 10.9 + 0.5, 1.28), (0.09, 0.11, 0.24), 0.012, PLAS, n=2), rbox(g, (-1.10, 11.4, 1.18), (0.05, 0.05, 0.03), 0.006, REZI, n=2), rbox(g, (-1.18, 11.85, 1.36), (0.08, 0.24, 0.12), 0.006, SHTAN, n=2)
    kapelnica(g, 0.62, 13.72)
    _K["мебель"] = g.done()
    return _K["мебель"]


def kapelnica(g, x, y, h=1.86, k=1.0):
    g.tube([(x, y, 0.09), (x, y, h)], 0.0095, HROM, 12)
    for i in range(5):
        a = 2 * pi * i / 5 + 0.3
        ex, ey = x + 0.24 * cos(a), y + 0.24 * sin(a)
        g.tube([(x, y, 0.105), (ex, ey, 0.070)], 0.010, HROM, 8)
        g.lathe([(0, -0.010), (0.026, -0.010), (0.030, -0.004), (0.030, 0.004), (0.026, 0.010), (0, 0.010)], REZI, T_(ex, ey, 0.030) @ R_("y", 90), 18, 50)
    g.tube([(x - 0.10, y, h + 0.03), (x - 0.10, y, h - 0.01), (x, y, h), (x + 0.10, y, h - 0.01), (x + 0.10, y, h + 0.03)], 0.006, HROM, 8)
    # пакет: пузатый, с жидкостью, снизу камера и трубка
    M = T_(x - 0.10, y, h - 0.14)
    grid(g, lambda u, v: (0.062 * (2 * u - 1), -0.022 * np.sin(pi * u) ** 0.6 * np.sin(pi * np.clip(v, 0.02, 0.98)) ** 0.5, 0.11 - 0.22 * v), 16, 12, RAST, None, M), grid(g, lambda u, v: (0.062 * (2 * u - 1), 0.022 * np.sin(pi * u) ** 0.6 * np.sin(pi * np.clip(v, 0.02, 0.98)) ** 0.5, 0.11 - 0.22 * v), 16, 12, RAST, None, M, flip=True)
    g.lathe([(0.010, 0.0), (0.010, -0.055), (0.004, -0.062)], RAST, T_(x - 0.10, y, h - 0.262), 16, 50)


def koridor_s(t):
    """Сетка коридора вместе с мебелью и медсестрой: отражаются в полу вместе."""
    if "кор0" not in _K:
        _K["кор0"] = sliv(_Q["коридор"], mebel())
    a = io_(t, 1.15, 2.05)
    b = io_(t, 3.95, 4.60)
    K = medsestra(t, (0.13 - 0.02 * a, 13.55), mix(168, 62, a) - 14 * b, 4 + 9 * io_(t, 0.0, 1.0) * (1 - a) + 21 * b, tilt=-4 * a)
    if "меб" not in _K:
        _K["меб"] = sliv(mebel())
    _K["стоит"] = sliv(_K["меб"], K)
    return sliv(_K["кор0"], K)


# ------------------------------------------------------------ свой лист рисунков
def monitor(t):
    """Монитор у койки: пульс редкий, цифры мелко живут."""

    def f(c):
        w, h = 420, 300
        c.drawRect(skia.Rect.MakeWH(w, h), pt("04080c"))
        levo = lambda s, x, y, k, col: lab(c, s, x + lwid(s, k, BLACK()) / 2, y, k, BLACK(), pt(col))
        c.drawRect(skia.Rect.MakeWH(w, 34), pt("10242c")), levo("ЛЁША, 9 лет", 12, 17, 19, "d8f4ff"), levo("койка 2", 330, 17, 15, "7ca8b8")
        for i in range(1, 9):
            c.drawLine(0, 34 + 30 * i, 300, 34 + 30 * i, pt("12303a", 1, 0.8))
        for i in range(11):
            c.drawLine(30 * i, 34, 30 * i, h, pt("12303a", 1, 0.8))
        P = 0.92  # удар раз в столько секунд
        for (y0, am, col, kind) in ((104, 46, "4cf08c", 0), (190, 26, "5cd0ff", 1), (258, 18, "ffd060", 2)):
            pts = []
            x_now = (t * 110) % 300
            for x in range(0, 300, 2):
                if 0 < (x - x_now) % 300 < 22:
                    if len(pts) > 1:
                        c.drawPath(put_(pts), pt(col, 1, 3.0)), c.drawPath(put_(pts), pt(col, 0.35, 9, blur=5))
                    pts = []
                    continue
                tt = t - ((x_now - x) % 300) / 110
                u = (tt / P) % 1.0
                if kind == 0:
                    y = -0.12 * exp(-(((u - 0.18) / 0.035) ** 2)) + 0.16 * exp(-(((u - 0.285) / 0.012) ** 2)) - 1.0 * exp(-(((u - 0.315) / 0.013) ** 2)) + 0.30 * exp(-(((u - 0.345) / 0.013) ** 2)) - 0.22 * exp(-(((u - 0.56) / 0.055) ** 2))
                elif kind == 1:
                    y = -0.9 * exp(-(((u - 0.45) / 0.11) ** 2)) - 0.32 * exp(-(((u - 0.70) / 0.07) ** 2))
                else:
                    y = -0.8 * sin(2 * pi * tt / 3.4)
                pts.append((x, y0 + am * y))
            if len(pts) > 1:
                c.drawPath(put_(pts), pt(col, 1, 3.0)), c.drawPath(put_(pts), pt(col, 0.35, 9, blur=5))
        for s, n, y, col in (("48", "ЧСС", 86, "4cf08c"), ("93", "SpO₂".replace("₂", "2"), 172, "5cd0ff"), ("12", "ЧД", 250, "ffd060")):
            lab(c, s, 362, y + 6, 56, BLACK(), pt(col)), lab(c, n, 362, y - 32, 14, BOLD(), pt(col, 0.85))

    return f


def karta(c):
    """Карта больного на планшете, 21 × 29."""
    c.drawRect(skia.Rect.MakeWH(21, 29), pt("fffaf0"))
    c.drawRect(skia.Rect.MakeXYWH(0, 0, 21, 4.0), pt("2c8c94")), lab(c, "КАРТА БОЛЬНОГО", 10.5, 2.5, 1.28, BLACK(), pt("ffffff"))
    for i, (a, b) in enumerate((("Имя", "ЛЁША"), ("Возраст", "9 лет"), ("Отделение", "онкология"))):
        y = 6.2 + 2.6 * i
        ka = min(0.90, 0.90 * 5.9 / lwid(a, 0.90, BOLD()))
        lab(c, a, 1.2 + lwid(a, ka, BOLD()) / 2, y, ka, BOLD(), pt("6c7488")), lab(c, b, 8.9 + lwid(b, min(1.75, 1.75 * 10.2 / lwid(b, 1.75, BLACK())), BLACK()) / 2, y - 0.1, min(1.75, 1.75 * 10.2 / lwid(b, 1.75, BLACK())), BLACK(), pt("1c2c6c")), c.drawLine(7.8, y + 1.0, 19.6, y + 1.0, pt("9cb0c8", 1, 0.08))
    lab(c, "Палата", 1.2 + lwid("Палата", 0.95, BOLD()) / 2, 14.0, 0.95, BOLD(), pt("6c7488")), lab(c, "№ 7", 10.4, 13.9, 1.9, BLACK(), pt("1c2c6c"))
    c.drawLine(8.0, 14.3, 13.0, 13.3, pt("d8242c", 1, 0.34)), c.drawLine(8.1, 13.4, 13.1, 14.4, pt("d8242c", 1, 0.30))
    c.save(), c.translate(10.5, 18.6), c.rotate(-7)
    c.drawPath(rr(-8.6, -2.1, 17.2, 4.2, 0.5), pt("d8242c", 0.92, 0.34)), lab(c, "РЕАНИМАЦИЯ", 0, 0, 2.05 * 15.6 / lwid("РЕАНИМАЦИЯ", 2.05, BLACK()), BLACK(), pt("d8242c", 0.95))
    c.restore()
    q = np.random.default_rng(6)
    for j in range(4):
        y, x = 23.0 + 1.35 * j, 1.4
        P = [(x, y)]
        while x < (18.5 if j < 3 else 9.0):
            x += 0.17
            P.append((x, y - 0.30 * abs(sin(3.3 * x + j)) * (0.4 + 0.6 * q.random())))
        c.drawPath(put_(P), pt("2c3c8c", 0.9, 0.15))


def odeyalo(c):
    """Детское одеяло 1,4 × 0,8 м: ракеты и звёзды."""
    c.drawRect(skia.Rect.MakeWH(1.4, 0.8), pt("4460ac"))
    q = np.random.default_rng(2)
    for i in range(9):
        for j in range(5):
            x, y = 0.08 + 0.16 * i + 0.08 * (j % 2), 0.09 + 0.16 * j
            if (i + 2 * j) % 3:
                a0, r = q.uniform(0, 1), 0.020
                c.drawPath(kit.poly([(x + (r if k % 2 == 0 else 0.45 * r) * cos(a0 + k * pi / 5), y + (r if k % 2 == 0 else 0.45 * r) * sin(a0 + k * pi / 5)) for k in range(10)]), pt("ffd860"))
            else:
                c.save(), c.translate(x, y), c.rotate(28)
                c.drawPath(kit.poly([(-0.018, 0.018), (-0.028, 0.034), (0.028, 0.034), (0.018, 0.018)]), pt("e8483c")), c.drawPath(ell(0, -0.002, 0.016, 0.034), pt("f4f4fa")), c.drawCircle(0, -0.008, 0.0065, pt("3c8ce0"))
                c.restore()
    for x in np.arange(0, 1.4, 0.0125):
        c.drawLine(x, 0, x, 0.8, pt("2c4080", 0.35, 0.0012))


def mesto():
    if "pl" in _K:
        return _K["pl"]
    tx = _K["tx"] = Tex(2048, 2048)
    tx.add("карта", 21, 29, karta, 44), tx.add("одеяло", 1.4, 0.8, odeyalo, 720), tx.add("лино", 2.4, 2.4, lino, 260), tx.add("стена", 4.8, 2.7, stena, 200)
    sk, sp = skydome([(0, "0a1024"), (1, "182840")], None, None, horizon="101830")
    pl = Place(tx.done(), np.full((8, 8, 3), (40, 52, 76), "u1"), (-5, 5, 1.0), sk, sp, L=(-0.45, -0.60, 0.66), fog=(20, 34, 60, 9.0, 40.0, 1, 1), dark=0.50)
    pl.tn = np.array([0.56, 0.70, 0.92, 1.0, 0.5])
    _K["pl"] = pl
    return pl


# ------------------------------------------------------------ планшет вплотную
def _hv_pl(sd):
    k = ("пл", sd)
    if k not in _K:
        s = 1.0 if sd < 0 else -1.0
        f = un(np.array([-s * 0.80, 0.10, 0.58]))
        _K[k] = Hvat(f"планшет{sd}", sd, np.array([s * 0.158, 0.018, -0.085]), f, np.array([s * 0.10, 1.0, 0.0]), korob(0.235, 0.0075, 0.325, s=0.002), razv=(5, 1, -2, -6))
    return _K[k]


def kk(t, T0):
    """«А она отвечает»: её руки держат карту, большой палец ложится рядом с печатью."""
    init_(), mesto()
    n = t - T0
    u = io_(n, 0.0, 1.05)
    tx = _K["tx"]
    M = T_(0, 0, 1.10) @ R_("x", 14 - 3 * u) @ R_("z", 2.0 - 3 * u) @ R_("y", -2 + 1.5 * u + 0.5 * sin(15 * n) * gorb(n, 0.3, 0.8))
    X, R = Kucha(), Kucha()
    if "дощ" not in _K:
        g = Geo()
        rbox(g, (0, 0, 0), (0.235, 0.0060, 0.325), 0.003, DSP, n=2)
        for i in range(3):
            rbox(g, (0.001 * i, -0.0040 - 0.0004 * i, -0.006 - 0.001 * i), (0.210, 0.0006, 0.292), 0.0002, PLAS, n=1)
        g.face([(-0.105, -0.0056, -0.152), (0.105, -0.0056, -0.152), (0.105, -0.0056, 0.138), (-0.105, -0.0056, 0.138)], BUMK, tx.full("карта"))
        rbox(g, (0, -0.0075, 0.146), (0.112, 0.012, 0.024), 0.004, HROM, n=3), g.tube([(-0.045, -0.014, 0.150), (-0.030, -0.020, 0.166), (0.030, -0.020, 0.166), (0.045, -0.014, 0.150)], 0.0026, HROM, 12)
        for s in (-1, 1):
            g.lathe([(0, 0.0016), (0.0028, 0.0012), (0.0034, 0)], HROM, T_(s * 0.030, -0.0138, 0.142) @ R_("x", 90), 14, 50)
        _K["дощ"] = g.done()
    R.add(_K["дощ"], M)
    m = Obem("yulya", np.array([0.0, 0.34, 1.42]), dict(open=0.5), fwd=(0, -1, 0), lean=4)
    m.tolko = True
    zam = {Ob.MAT["maks"]["tkan"]: HAL, Ob.MAT["maks"]["rub"]: HAL, Ob.MAT["maks"]["kist"]: Ob.MAT["yulya"]["kist"]}
    # её руки: пальцы за доской, большие спереди
    for sd in (1, -1):
        H = _hv_pl(sd)
        W, f, b = H.mir_(M)
        s = 1.0 if sd < 0 else -1.0
        m.ruka(-sd if False else sd, W, [(H.imya, 1.0)], f, b, None, (s * 0.9, 0.3, -0.4))
    m.v_scenu(R)
    for i, G_ in enumerate(R.G):
        G2 = np.asarray(G_).copy()
        for a, b in zam.items():
            G2[np.asarray(G_) == a] = b
        R.G[i] = G2
    g = Geo()
    grid(g, lambda p, v: (0.60 * (p - 0.5), 0.10 + 0.05 * np.cos(2.6 * (p - 0.5)) * -1 + 0.006 * np.sin(24 * p + 3 * v), 1.42 - 0.75 * v), 60, 20, HAL)  # халат за планшетом
    for z in (1.33, 1.02, 0.80):
        g.lathe([(0, 0.004), (0.009, 0.0035), (0.011, 0.0)], PLAS, T_(0.012, 0.048, z) @ R_("x", 90), 20, 50)
    X.add(g.done())
    for Q in (X, R):
        Q.light((0.45, -0.35, 1.45), "ff5044", 0.9, 0.9), Q.light((-0.40, -0.45, 1.50), "dcecff", 0.9, 0.95)
    v = (np.array([0.02 - 0.02 * u, -0.40 + 0.05 * u, 1.17]), np.array([0.0, 0.0, 1.085]), 36.0, -2.0 + 2.0 * u)
    kino.look(vin=0.38, con=0.16, sat=1.04, bloom=0.10)
    pl = mesto()
    return [Near((pl, X, v, ((0, 0, 1.1), 0.5)), line=0.003, key=521), v_sloy(pl, R, v, ((0, 0, 1.1), 0.35), 522, L=(-0.45, -0.60, 0.66), line=0.003)]


# ------------------------------------------------------------ тапочки у койки
def _palata():
    if "палата" in _K:
        return _K["палата"]
    pl = mesto()
    tx = _K["tx"]
    g = Geo()
    for i in range(-1, 2):
        for j in range(-1, 2):
            g.face([(2.4 * i - 1.2, 2.4 * j - 1.6, 0), (2.4 * i + 1.2, 2.4 * j - 1.6, 0), (2.4 * i + 1.2, 2.4 * j + 0.8, 0), (2.4 * i - 1.2, 2.4 * j + 0.8, 0)], POL, tx.full("лино"))
    g.face([(-2.4, 1.25, 0), (2.4, 1.25, 0), (2.4, 1.25, 2.7), (-2.4, 1.25, 2.7)], STEN, tx.full("стена"))
    rbox(g, (0.0, 0.42, 0.565), (1.96, 0.86, 0.13), 0.040, PROST, n=4), rbox(g, (0.0, 0.42, 0.475), (2.00, 0.88, 0.045), 0.012, PLAS, n=2)
    for x in (-0.92, 0.92):
        for y in (0.08, 0.76):
            g.tube([(x, y, 0.46), (x, y, 0.13)], 0.018, HROM, 12)
            g.lathe([(0, -0.015), (0.050, -0.015), (0.056, -0.008), (0.056, 0.008), (0.050, 0.015), (0, 0.015)], REZI, T_(x, y - 0.02, 0.056) @ R_("y", 90), 26, 50)
            rbox(g, (x, y - 0.02, 0.122), (0.050, 0.070, 0.030), 0.010, PLAS, n=2)
    for z in (0.70, 0.79, 0.88):  # бортик
        g.tube([(0.12, -0.035, z), (0.92, -0.035, z)], 0.010, HROM, 12)
    for x in (0.12, 0.38, 0.66, 0.92):
        g.tube([(x, -0.035, 0.47), (x, -0.035, 0.89)], 0.011, HROM, 12)
    x0, y0, k0, w0, h0 = tx.r["одеяло"]
    def O(u, v):  # одеяло: по ногам бугром, край свисает складками
        x = 1.60 * (u - 0.5) + 0.12
        s = v * 1.02
        ver = s < 0.74
        y = np.where(ver, 0.80 - s * 1.04, 0.80 - 0.74 * 1.04 - 0.045 * np.sin(np.clip((s - 0.74) / 0.06, 0, 1) * pi / 2) - 0.010 * np.sin(26 * u) * np.clip((s - 0.74) / 0.2, 0, 1) - 0.030)
        nog = 0.095 * np.exp(-(((y - 0.36) / 0.10) ** 2)) + 0.090 * np.exp(-(((y - 0.55) / 0.09) ** 2))
        z = np.where(ver, 0.640 + nog * (0.6 + 0.4 * np.cos(2.2 * u)) + 0.006 * np.sin(17 * u + 9 * v) + 0.004 * np.sin(41 * u - 12 * v), 0.640 - np.maximum(s - 0.74, 0) * 1.0 + 0.008 * np.sin(9 * u))
        return x, y, z
    for fl in (False, True):
        grid(g, O, 120, 60, ODEY, uv=(x0, y0, w0 * k0, h0 * k0), flip=fl)
    kapelnica(g, 0.70, -0.16, h=1.78)
    g.tube([(0.60, -0.16, 1.46), (0.59, -0.17, 1.20), (0.52, -0.12, 0.92), (0.30, -0.02, 0.76), (0.02, 0.02, 0.705)], 0.0035, RAST, 10)
    # монитор на кронштейне
    rbox(g, (-0.17, 0.98, 1.44), (0.56, 0.12, 0.42), 0.022, PLAS, n=3), rbox(g, (-0.17, 0.915, 1.45), (0.50, 0.012, 0.36), 0.004, REZI, n=2)
    g.tube([(-0.17, 1.05, 1.24), (-0.17, 1.08, 1.05), (-0.17, 1.24, 1.02)], 0.022, HROM, 12)
    for i in range(5):
        g.lathe([(0, 0.006), (0.011, 0.005), (0.013, 0)], KRUZH if i else OTB, T_(-0.37 + 0.10 * i, 0.920, 1.253) @ R_("x", 90), 18, 50)
    for i, x in enumerate((-0.31, -0.25, -0.19)):  # провода к койке
        g.tube([(x, 0.96, 1.23), (x + 0.02, 0.86, 1.00), (x - 0.03 + 0.05 * i, 0.70, 0.80), (x + 0.02, 0.55, 0.735)], 0.0042, (REZI, OTB, KNOP_)[i], 10)
    _K["палата"] = g.done()
    return _K["палата"]


KNOP_ = m2("f07068", "c83c3c", "5c1c24", "2c0c14", "ffd0c8", "a03034", hard=0, hiw=0.4, line=0.3)


PIZHAMA = m2("8ce0dc", "58b4b8", "24606c", "103038", "e8ffff", "4898a0", hard=0, hiw=0.05, line=0.35)
RUKAV = {Ob.MAT["maks"][k] for k in ("tkan", "rub")}


def init_():
    bolnitsa14.init(), s10.init()


def mo(t, T0, T1):
    """«Впал в кому»: у койки стоят тапки-зайцы, на экране редкий пульс, рука с браслетом на одеяле."""
    init_()
    n = t - T0
    u = io_(n, 0.0, T1 - T0)
    pl = mesto()
    X, R = Kucha(), Kucha()
    U = T_(0, 0, 1.0)
    X.add(_palata(), U)
    for i, (x, y, a) in enumerate(((0.000, -0.215, 8), (0.135, -0.195, -4))):
        X.add(tapki14.tapok(1 if x > 0 else -1), T_(x, y, 1.0) @ R_("z", a) @ S_(1.12))
    # рука на одеяле
    m = Obem("lesha", np.array([-0.62, 0.36, 1.83]), dict(open=0.5), fwd=(1, 0, 0), lean=0, k=0.90)
    m.tolko = True
    op = lambda P: np.full(len(P), 1.702)
    m.ruka(-1, np.array([-0.080, 0.075, 1.728]), [("relax", 1.0)], un(np.array([0.97, -0.16, -0.10])), un(np.array([0.05, -0.30, 0.95])), None, (-0.2, -0.8, 0.3), r=(0.049, 0.043, 0.036), opora=op, lech=1.0)
    a = m.arms[-1]
    fo = un(a["W"] - a["E"])
    a["man"] = a["man"] - fo * 0.030
    m.v_scenu(R)
    for i, G_ in enumerate(R.G):  # рукав больничной пижамы
        G2 = np.asarray(G_).copy()
        for b in RUKAV:
            G2[np.asarray(G_) == b] = PIZHAMA
        G2[np.asarray(G_) == Ob.MAT["maks"]["kist"]] = Ob.MAT["lesha"]["kist"]
        R.G[i] = G2
    KD.braslet(R, a, 0.98)
    pul = exp(-(((((t / 0.92) % 1.0) - 0.34) / 0.10) ** 2))
    for Q in (X, R):
        Q.light((-0.17, 0.70, 2.40), "4cf0a0", 1.3, 0.55 + 0.75 * pul), Q.light((0.9, -0.9, 2.9), "7ca4ff", 2.0, 0.55), Q.light((-0.10, -0.55, 1.75), "ffc890", 0.95, 0.55)
    v = (np.array([0.12, -1.62 + 0.10 * u, 1.98]), np.array([0.045, 0.10, 1.565]), 37.0, 0.0)
    kino.look(vin=0.42, con=0.16, sat=1.06, bloom=0.16)
    ek = lambda c, w_, k_, *_: Sa.na_ekran(c, w_, k_, T_(-0.17, 0.9085, 2.45), 0.48, 0.343, 420, 300, monitor(t))
    return [Near((pl, X, v, ((0, 0.2, 1.7), 1.3), None, ek), line=0.004, key=531), v_sloy(BO._Q["лицо каф"], R, v, ((0, 0.0, 1.7), 0.5), 532, L=(-0.45, -0.60, 0.66), line=0.003)]


# ------------------------------------------------------------ вещи дежурной
def melochi():
    """На столе: бювар, стетоскоп, ручка, телефон, таблетки, стопка карт, печать."""
    if "мел" in _K:
        return _K["мел"]
    g = Geo()
    Z = 0.7600
    rbox(g, (0.010, -0.045, Z + 0.0015), (0.640, 0.470, 0.004), 0.002, BYUV, n=2)
    for s in (-1, 1):
        rbox(g, (0.010 + s * 0.300, -0.045, Z + 0.0042), (0.030, 0.470, 0.0030), 0.001, BYUV2, n=1)
    # стетоскоп: петля трубки, головка
    P = [(-0.335, -0.10), (-0.390, -0.02), (-0.420, 0.08), (-0.370, 0.14), (-0.325, 0.08), (-0.345, -0.03), (-0.300, -0.13), (-0.225, -0.17)]
    g.tube([(x, y, Z + 0.0075) for x, y in N11.put_([(a, b) for a, b in P], 8)] if False else [(x, y, Z + 0.0075) for x, y in P], 0.0058, KOZHZ, 12)
    g.lathe([(0, 0.0), (0.024, 0.0), (0.0255, 0.004), (0.024, 0.009), (0.013, 0.012), (0.009, 0.020), (0, 0.021)], HROM, T_(-0.215, -0.175, Z + 0.004), 36, 50)
    for s in (-1, 1):
        g.tube([(-0.335, -0.10, Z + 0.008), (-0.355 + s * 0.035, -0.17, Z + 0.009), (-0.360 + s * 0.045, -0.225, Z + 0.009), (-0.360 + s * 0.028, -0.250, Z + 0.011)], 0.0030, HROM, 10)
        g.lathe([(0.0055 * sin(a), -0.0055 * cos(a)) for a in np.linspace(0, pi, 9)], REZI, T_(-0.360 + s * 0.028, -0.252, Z + 0.011), 12, 60)
    # ручка с колпачком
    Mp = T_(0.255, -0.060, Z + 0.0085) @ R_("z", 62) @ R_("y", 90)
    g.lathe([(0, -0.070), (0.0015, -0.068), (0.0042, -0.055), (0.0045, 0.020), (0.0050, 0.021), (0.0052, 0.064), (0.0030, 0.068), (0, 0.068)], RUCHKAM, Mp, 18, 50), rbox(g, (0.0055, 0, 0.045), (0.0016, 0.003, 0.036), 0.0006, HROM, Mp, n=1)
    # таблетки в блистере
    Mb = T_(0.330, -0.165, Z + 0.002) @ R_("z", -22)
    rbox(g, (0, 0, 0), (0.095, 0.040, 0.0016), 0.0008, HROM, Mb, n=2)
    for i in range(5):
        for j in range(2):
            if (i, j) != (4, 1):
                g.lathe([(0.0065 * sin(a), 0.0040 * cos(a)) for a in np.linspace(0, pi / 2, 7)], RAST if (i + j) % 3 == 0 else KRUZH, Mb @ T_(-0.036 + 0.018 * i, -0.010 + 0.020 * j, 0.0008), 16, 60)
    # телефон с трубкой на проводе
    Mt = T_(-0.455, 0.205, Z) @ R_("z", 16)
    rbox(g, (0, 0, 0.022), (0.165, 0.190, 0.044), 0.016, PLAS, Mt, n=3), rbox(g, (-0.048, 0, 0.060), (0.046, 0.205, 0.026), 0.012, PLAS, Mt, n=4)
    for s in (-1, 1):
        rbox(g, (-0.048, s * 0.078, 0.047), (0.050, 0.050, 0.030), 0.012, PLAS, Mt, n=3)
    for i in range(3):
        for j in range(4):
            rbox(g, (0.018 + 0.021 * i, -0.055 + 0.024 * j, 0.046), (0.015, 0.016, 0.007), 0.003, REZI if j else OTB, Mt, n=2)
    # стопка карт и печать
    for i in range(5):
        rbox(g, (0.500 + 0.004 * (-1) ** i, 0.080 + 0.003 * i, Z + 0.004 + 0.0075 * i), (0.215, 0.300, 0.0068), 0.002, (BUMP, OTB, BUMP, KNOP_, BUMP)[i], T_(0.5, 0.08, 0) @ R_("z", (-4, 3, -2, 5, -3)[i]) @ T_(-0.5, -0.08, 0), n=1)
    Ms = T_(0.455, -0.120, Z)
    g.lathe([(0, 0), (0.021, 0), (0.021, 0.012), (0.012, 0.018), (0.008, 0.032), (0.014, 0.046), (0.013, 0.058), (0, 0.064)], DSP, Ms, 28, 50)
    _K["мел"] = g.done()
    return _K["мел"]


BYUV = m2("3c7468", "24544a", "0e2a28", "061414", "8cc8b8", "1c463e", hard=0, hiw=0.2, line=0.30)
BYUV2 = m2("6c3c28", "4c281c", "24120e", "100808", "c88c64", "3c2016", hard=0, hiw=0.3, line=0.30)
RUCHKAM = m2("4c78e0", "2c50b0", "14245c", "08102c", "c8d8ff", "24409c", hard=0, hiw=0.9, line=0.30)
BUMP = m2("fff6e8", "e4d8cc", "988c98", "50485c", "ffffff", "ccc0c0", hard=0, hiw=0.05, line=0.25)


def podpis_stola(c, w_, k_):
    """Бумажки на столе: записка на жёлтом листке и список на лампе."""

    def zap(q):
        q.drawRect(skia.Rect.MakeWH(76, 76), pt("ffe070")), q.drawRect(skia.Rect.MakeWH(76, 12), pt("f4cc50"))
        for i, s in enumerate(("Лёша", "ждёт", "клоуна")):
            lab(q, s, 38, 26 + 18 * i, 15, BOLD(), pt("28388c"))

    Sa.na_ekran(c, w_, k_, T_(-0.262, 0.040, 0.7665) @ R_("z", 9) @ R_("x", -90), 0.076, 0.076, 76, 76, zap, y=0.0)

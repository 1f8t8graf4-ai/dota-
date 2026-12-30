"""Полигон для сцены 23 (30.12): тонны мусора горами, дорога между ними, бульдозер, вороны, Москва на горизонте.
Земля и горы — рельеф с рисунком сплошного хлама, поверх лежат настоящие вещи: мешки, холодильники, шины, коробки. Метры, z вверх, ты лежишь у нуля, дорога идёт в +y."""
from obsch14 import *
import musor as Mu, nebo11, f02, hlam20 as HL, copy
from forma import grid, rbox, skleit
from hlam20 import *

_S = {}
HLAMM = m2("fff4e8", "c0a0a8", "584868", "1c1430", "ffffff", "a88898", tex=1, hard=0, hiw=0.15, line=0.0)
DORM = m2("fff0e8", "b8a0b4", "584c70", "1c1830", "ffffff", "a890a8", tex=1, hard=0, hiw=0.5, line=0.0)
GORM = lum("ffffff", 0.05, tex=1)
SCHM = m2("ffffff", "d8c0c8", "78648c", "1c1830", "ffffff", "b8a0b4", tex=1, hard=0, hiw=0.1, line=0.45)
BULD = m2("ffc43c", "d8842c", "6c3428", "2c1420", "fff0b0", "b8602c", hard=0, hiw=0.4, line=0.5)
GUSM = m2("5c5468", "3c3448", "1c1628", "0c0814", "c8b8d0", "4c4458", hard=0, hiw=0.3, line=0.4)
STBM = m2("80687c", "50425c", "241c34", "0c0a18", "ffd8b8", "605070", hard=0, hiw=0.3, line=0.4)
OKN = m2("8cb0dc", "4c6ca4", "1c2c58", "0c1430", "ffffff", "5c80b8", hard=0, hiw=1.0, line=0.4, ref=0.2)
DX = 0.75  # дорога сдвинута вправо от тебя
_q = np.random.default_rng(5)
_F = [(_q.uniform(0.25, 1.6), _q.uniform(0, 2 * pi), _q.uniform(0, 2 * pi), _q.uniform(0.02, 0.11)) for _ in range(16)]


def bugry(x, y):
    """Мелкие бугры хлама."""
    r = 0
    for k, a, p, h in _F:
        r = r + h / (0.5 + k) * np.sin(k * 2.2 * (x * cos(a) + y * sin(a)) + p)
    return r


def H(x, y):
    """Высота мусора: вдоль дороги ложбина, по бокам горы, у твоих ног куча."""
    x, y = np.asarray(x, "f8"), np.asarray(y, "f8")
    d = np.abs(x - DX)
    st = np.clip((d - 2.9) / 7.0, 0, 1)
    st = st * st * (3 - 2 * st)
    gora = 4.6 + 1.5 * np.sin(0.17 * y + 0.6 * np.sign(x - DX)) + 0.9 * np.sin(0.41 * y + 2 + 1.7 * np.sign(x - DX))
    dal = np.clip((y + 2) / 14, 0.25, 1)
    z = st * gora * dal * np.clip(1 - (d - 11) / 60, 0.3, 1)
    kucha = 0.85 * np.exp(-((x / 3.4) ** 2 + ((y - 0.2) / 3.0) ** 2))  # на чём ты лежишь
    doroga_ = np.clip(1 - (d - 2.35) / 0.9, 0, 1) * np.clip((y - 5.6) / 1.5, 0, 1)
    z = z + kucha + bugry(x, y) * (0.5 + 0.8 * st) + 0.16
    return z * (1 - doroga_) - 0.10 * doroga_


def _nakl(x, y):
    """Поворот вещи по склону."""
    e = 0.15
    dx, dy = float(H(x + e, y) - H(x - e, y)) / (2 * e), float(H(x, y + e) - H(x, y - e)) / (2 * e)
    return math.degrees(math.atan(dy)), -math.degrees(math.atan(dx))


class _LGeo(Geo):
    """Та же сетка, но тела вращения реже: узел мешка вдали не нужен гладким."""
    ch = 1.0

    def lathe(s, P, m, M=None, k=24, *a, **kw):
        if len(P) == 17:  # колечко-завязка
            P = P[:: 4 if _LGeo.ch < 0.4 else 2]
        return super().lathe(P, m, M, max(8, int(k * _LGeo.ch)), *a, **kw)


def _hvost(g, m, q, z, *a, **k):
    """Ушки мешка: раструб с волной, легче прежних."""
    n = 14 if _LGeo.ch < 0.4 else 26
    f1, f2 = q.uniform(0, 6, 2)

    def F_(u, v):
        A = 2 * pi * u
        r = 0.062 + (0.30 + 0.09 * np.sin(3 * A + f1) + 0.07 * np.sin(5 * A + f2)) * v ** 1.3
        h = 0.10 + (0.34 + 0.10 * np.sin(2 * A + f2) + 0.07 * np.sin(7 * A)) * v
        return r * np.cos(A), r * np.sin(A), z - 0.02 + h

    for fl in (False, True):
        grid(g, F_, n, 3, m, cu=True, flip=fl)


def meshok(s, m, u, v):
    """Мешок нужной подробности: u ≥ 60 — прежний, вплотную; меньше — лёгкий, для куч."""
    k = ("мш", s, m, u)
    if k not in _S:
        st = Mu._M.pop(("bag", s, m), None)
        G0, T0 = Mu.Geo, Mu.tuft
        if u < 60:
            _LGeo.ch = 0.55 if u > 30 else 0.18
            Mu.Geo, Mu.tuft = _LGeo, _hvost
        try:
            _S[k] = Mu.bag(s, m, u, v)
        finally:
            Mu.Geo, Mu.tuft = G0, T0
        Mu._M.pop(("bag", s, m), None)
        if st is not None:
            Mu._M[("bag", s, m)] = st
    return _S[k]


ROST = {"холодильник": 1.42, "телик": 0.48, "стиралка": 0.84, "кресло": 1.0, "велик": 0.8, "шина": 0.2, "стул": 0.9, "коробка": 0.4, "ведро": 0.3}


def veschi(seed, n, x0, x1, y0, y1, dal=False, krup=0.12, bez=None):
    """n вещей по рельефу. dal — издали: сетка мешков редкая, мелочи нет."""
    q, L = np.random.default_rng(seed), []
    mel = ("пицца", "бутылка", "бутылкак", "банка", "кожура", "чипсы", "молоко", "газета")
    sred = ("коробка", "коробка", "ведро", "шина", "стул", "поддон", "коробка")
    kr = ("холодильник", "телик", "стиралка", "кресло", "велик")
    for _ in range(n):
        x, y = q.uniform(x0, x1), q.uniform(y0, y1)
        if abs(x - DX) < 2.75 and y > 5.4 or abs(x - DX) < 1.0 and y > 4.4 or (bez and bez(x, y)):
            continue
        z = float(H(x, y))
        ax, ay = _nakl(x, y)
        N = T_(x, y, z) @ R_("x", ax) @ R_("y", ay)
        r = q.random()
        if r < krup:
            nm = kr[int(q.integers(len(kr)))]
            L.append((HL.vesh(nm), N @ T_(0, 0, -0.10) @ R_("z", q.uniform(0, 360)) @ R_("x", q.choice([0, 0, 90, -70, 25]) + q.uniform(-12, 12)) @ R_("y", q.uniform(-15, 15))))
        elif r < krup + (0.62 if dal else 0.46):
            k = q.uniform(0.26, 0.46) * (1.25 if dal else 1)
            L.append((meshok(int(q.integers(4)), int(q.integers(4)), 22 if dal else 40, 14 if dal else 24), N @ T_(0, 0, 0.42 * k) @ R_("z", q.uniform(0, 360)) @ R_("x", q.uniform(-38, 38)) @ S_(k)))
        elif r < krup + 0.72 or dal:
            nm = sred[int(q.integers(len(sred)))]
            L.append((HL.vesh(nm), N @ T_(0, 0, -0.03) @ R_("z", q.uniform(0, 360)) @ R_("x", q.uniform(-40, 40)) @ R_("y", q.uniform(-25, 25)) @ S_(q.uniform(0.8, 1.15))))
        else:
            nm = mel[int(q.integers(len(mel)))]
            L.append((HL.vesh(nm), N @ T_(0, 0, 0.02) @ R_("z", q.uniform(0, 360)) @ R_("x", 90 * (nm in ("бутылка", "бутылкак", "банка") and q.random() < 0.8) + q.uniform(-14, 14)) @ S_(q.uniform(1.0, 1.25))))
    return L


def melochi(seed, n, x0, x1, y0, y1, bez=None, imena=None):
    """У самых ног: плотный слой мелкого хлама, ни пятна голой земли."""
    q, L = np.random.default_rng(seed), []
    N = ("газета", "газета", "пицца", "коробка", "бутылка", "бутылкак", "банка", "банка", "кожура", "чипсы", "чипсы", "молоко", "вода")
    N = imena or N
    for i in range(n):
        x, y = q.uniform(x0, x1), q.uniform(y0, y1)
        if bez and bez(x, y):
            continue
        nm = N[int(q.integers(len(N)))]
        ax, ay = _nakl(x, y)
        M = T_(x, y, float(H(x, y)) + q.uniform(0.0, 0.05)) @ R_("x", ax) @ R_("y", ay) @ R_("z", q.uniform(0, 360))
        if nm in ("бутылка", "бутылкак", "банка", "молоко"):
            M = M @ T_(0, 0, 0.03) @ R_("x", 90 + q.uniform(-15, 15))
        elif nm == "коробка":
            M = M @ T_(0, 0, -0.16) @ R_("x", q.uniform(-30, 30)) @ R_("y", q.uniform(-30, 30)) @ S_(q.uniform(0.45, 0.75))
        else:
            M = M @ R_("x", q.uniform(-14, 14)) @ R_("y", q.uniform(-14, 14))
        L.append((HL.vesh(nm), M))
    return L


def relef(x0, x1, y0, y1, nx, ny):
    g, tx = Geo(), HL._H["tx"]
    # рисунок 5 × 5 м кладём плитками: каждая плитка — своя сетка, соседние зеркальны
    k, ox, oy = 5.0, 1.9, 1.3
    for i in range(math.floor((x0 - ox) / k), math.ceil((x1 - ox) / k)):
        for j in range(math.floor((y0 - oy) / k), math.ceil((y1 - oy) / k)):
            a, b, c_, d = max(x0, ox + i * k), min(x1, ox + i * k + k), max(y0, oy + j * k), min(y1, oy + j * k + k)
            if b - a < 0.01 or d - c_ < 0.01:
                continue
            n1, n2 = max(2, int(nx * (b - a) / k)), max(2, int(ny * (d - c_) / k))
            X_ = np.linspace(a, b, n1 + 1)
            Y_ = np.linspace(c_, d, n2 + 1)
            gx, gy = np.meshgrid(X_, Y_, indexing="ij")
            gz = H(gx, gy)
            u_ = (X_ - ox - i * k) / k
            v_ = (Y_ - oy - j * k) / k
            u_ = 1 - u_ if i % 2 else u_
            v_ = 1 - v_ if j % 2 else v_
            for p in range(n1):
                for q in range(n2):
                    P = [(gx[p, q], gy[p, q], gz[p, q]), (gx[p + 1, q], gy[p + 1, q], gz[p + 1, q]), (gx[p + 1, q + 1], gy[p + 1, q + 1], gz[p + 1, q + 1]), (gx[p, q + 1], gy[p, q + 1], gz[p, q + 1])]
                    U_ = [(5 * min(max(u_[s], 0.004), 0.996), 5 * min(max(v_[w], 0.004), 0.996)) for s, w in ((p, q), (p + 1, q), (p + 1, q + 1), (p, q + 1))]
                    g.face(P, HLAMM, tx.uv("хлам", *U_))
    m = g.done()
    # гладкая нормаль по рельефу
    V = np.asarray(m["V"], "f8")
    e = 0.12
    nx_, ny_ = (H(V[:, 0] - e, V[:, 1]) - H(V[:, 0] + e, V[:, 1])) / (2 * e), (H(V[:, 0], V[:, 1] - e) - H(V[:, 0], V[:, 1] + e)) / (2 * e)
    N = np.stack([nx_, ny_, np.ones(len(V))], 1)
    return dict(m, N=N / np.linalg.norm(N, axis=1, keepdims=True))


def buldozer():
    """Жёлтый бульдозер: отвал, кабина со стёклами, гусеницы, труба. Нос в −y, стоит на нуле."""
    if "бд" in _S:
        return _S["бд"]
    g = Geo()
    rbox(g, (0, 0.2, 1.35), (1.5, 3.2, 1.0), 0.08, BULD, n=3), rbox(g, (0, 0.95, 2.35), (1.5, 1.5, 1.35), 0.08, BULD, n=3), rbox(g, (0, 0.95, 3.08), (1.75, 1.75, 0.12), 0.04, BULD, n=2)
    for s in (-1, 1):
        rbox(g, (s * 1.05, 0.3, 0.50), (0.52, 3.6, 0.95), 0.42, GUSM, n=5)
        for i in range(15):
            rbox(g, (s * 1.05, -1.35 + 0.235 * i, 0.985), (0.56, 0.08, 0.05), 0.01, STALN, n=1), rbox(g, (s * 1.05, -1.35 + 0.235 * i, 0.02), (0.56, 0.08, 0.05), 0.01, STALN, n=1)
        for i in range(5):
            g.lathe([(0.26, 0), (0.27, 0.05), (0.12, 0.07), (0, 0.07)], STALN, T_(s * 1.32, -1.0 + 0.62 * i, 0.42) @ R_("y", s * 90), 24, 50)
        rbox(g, (s * 0.76, 0.95, 2.42), (0.02, 1.15, 0.85), 0.05, OKN, n=3), g.tube([(s * 0.95, 0.2, 0.7), (s * 0.95, -1.9, 0.6)], 0.09, BULD, 10), g.tube([(s * 0.45, -0.9, 1.5), (s * 0.45, -1.9, 1.1)], 0.055, HROMS, 10)
        g.lathe([(0, 0), (0.10, 0.0), (0.10, 0.06), (0, 0.07)], VILF, T_(s * 0.55, 0.05, 3.10) @ R_("x", 90), 20, 50)
    rbox(g, (0, 0.17, 2.42), (1.25, 0.02, 0.85), 0.05, OKN, n=3)
    grid(g, lambda u, v: (2.1 * (u - 0.5) * 1.55, -2.05 - 0.28 * np.sin(pi * v), 0.02 + 1.25 * v), 16, 10, STALN, None), grid(g, lambda u, v: (2.1 * (u - 0.5) * 1.55, -2.00 - 0.28 * np.sin(pi * v), 0.02 + 1.25 * v), 16, 10, BULD, None, flip=True)
    for i in range(6):
        rbox(g, (0, -1.44, 1.05 + 0.12 * i), (1.0, 0.02, 0.05), 0.01, GUSM, n=1)
    g.tube([(0.45, -0.6, 1.8), (0.45, -0.6, 2.7), (0.45, -0.52, 2.8)], 0.06, GUSM, 12)
    g.lathe([(0, 0.0), (0.07, 0.0), (0.07, 0.10), (0, 0.13)], PLOR if "PLOR" in globals() else KRFON, T_(0, 0.95, 3.14), 18, 50)
    _S["бд"] = g.done()
    return _S["бд"]


VILF = lum("fff0c0", 0.9)
KRFON = lum("ff9030", 0.8)


def _legk(X):
    """Склеить и ужать числа: миллион треугольников в двойной точности не помещается в память трёх рабочих."""
    m = skleit(X)
    return dict(m, V=np.asarray(m["V"], "f4"), N=np.asarray(m["N"], "f4"), U=np.asarray(m["U"], "f4"), G=np.asarray(m["G"], "i4"), O=np.asarray(m["O"], "i4"))


def init():
    if "готово" in _S:
        return
    f02.init(), HL.atlas()
    pl = Place(HL._H["png"], np.full((8, 8, 3), (120, 92, 116), "u1"), (-5, 5, 1.0), nebo11.vse()[1], np.array(f02._skp(), "f8"), L=(0.52, 0.74, 0.42), fog=(250, 176, 156, 22.0, 190.0, 0.80, 16.0), dark=0.50)
    pl.tn = np.array([1.02, 0.86, 0.88, 1.0, 0.6])
    _S["pl"] = pl
    tx = HL._H["tx"]
    u_tel = lambda x, y: (x - 0.20) ** 2 + (y - 1.18) ** 2 < 0.50 ** 2 or abs(x - 0.18) < 0.34 and 0.4 < y < 1.2  # тут звонит телефон
    blizko = lambda x, y: x * x / 0.8 + (y - 0.55) ** 2 < 0.9 or (x - 0.20) ** 2 + (y - 1.18) ** 2 < 0.85 ** 2
    _S["земля"] = skleit([(relef(-6, 7, -2.5, 9, 46, 46), None)])
    _S["вещи"] = _legk(veschi(1, 430, -5.6, 6.6, 0.4, 9.5, bez=blizko))
    _S["мелочь"] = _legk(melochi(6, 260, -1.7, 1.9, -0.7, 2.6, bez=u_tel))
    _S["склоны"] = _legk([(relef(-34, -6, -2.5, 60, 12, 12), None), (relef(7, 36, -2.5, 60, 12, 12), None), (relef(-6, 7, 9, 60, 14, 12), None)] + veschi(2, 520, -15, 17, 7, 26, dal=True, krup=0.07) + veschi(3, 260, -26, 28, 24, 52, dal=True, krup=0.05))
    g = Geo()
    for j in range(0, 14):
        y = 6.2 + 12 * j
        g.face([(DX - 2.6, y, 0.03), (DX + 2.6, y, 0.03), (DX + 2.6, y + 12, 0.03), (DX - 2.6, y + 12, 0.03)], DORM, tx.uv("дорога", (0.4, 12), (5.6, 12), (5.6, 0), (0.4, 0)))
    _S["дорога"] = g.done()
    g = Geo()
    quad(g, (-85, 128, -1.5), (1, 0, 0), (0, 0, 1), 170, 46, GORM, tx.full("москва"))
    _S["москва"] = g.done()
    g = Geo()  # силуэт города сеткой: для кадров, где полигон не в фокусе
    qg = np.random.default_rng(77)
    X0 = lambda u: DX + (u - 68.0) * 1.9
    for x, w, z0, h, k in [(22, 5.0, 0, 27, 0), (28.1, 4.4, 0, 33, 1), (33.6, 4.0, 0, 24, 2), (38.7, 5.2, 0, 34, 0), (45, 4.4, 0, 29, 1), (50.5, 3.8, 0, 21, 2), (64.6, 2.8, 0, 9, 1), (65.4, 1.2, 9, 25, 1), (64.9, 2.2, 25, 28, 1), (65.7, 0.6, 28, 40, 1), (77.5, 17, 0, 9, 2), (80.7, 10.5, 0, 14, 2), (83, 6, 0, 20, 2), (84.8, 2.4, 20, 25, 2), (85.7, 0.6, 25, 34, 2), (103, 24, 0, 6, 0), (116, 3, 0, 14, 0)] + [(5.9 * i - 4, 6, 0, 3 + 5 * float(qg.random()), i % 3) for i in range(30)]:
        g.box((X0(x + w / 2), 126, (z0 + h) * 0.95), (w * 1.9, 0.5, (h - z0) * 1.9), GORS[k])
    _S["москва2"] = g.done()
    g = Geo()  # поле до города
    for i in range(-3, 3):
        g.face([(40 * i, 56, 0.0), (40 * i + 40, 56, 0.0), (40 * i + 40, 127.8, 0.0), (40 * i, 127.8, 0.0)], POLE)
    _S["поле"] = g.done()
    g = Geo()  # столбы и провода вдоль дороги
    for s, x in ((-1, DX - 3.6), (1, DX + 3.9)):
        T0 = None
        for j in range(6):
            y = 11 + 15 * j + (4 if s > 0 else 0)
            g.tube([(x, y, -0.3), (x, y, 6.4)], 0.085, STBM, 10), rbox(g, (x, y, 6.0), (1.1, 0.08, 0.08), 0.01, STBM, n=1)
            if s < 0:
                g.tube([(x, y, 5.6), (x + 0.6, y, 6.6), (x + 1.7, y, 6.7)], 0.035, STBM, 8), rbox(g, (x + 1.9, y, 6.66), (0.5, 0.16, 0.08), 0.03, STBM, n=2)
            N0 = {}
            for d in (-0.45, 0.45):
                g.lathe([(0.03, 0), (0.035, 0.05), (0.02, 0.10), (0, 0.11)], KNOPB, T_(x + d, y, 6.04), 10)
                p = np.array([x + d, y, 6.15])
                if T0 is not None:
                    o = T0[d]
                    g.tube([tuple(o + (p - o) * u + np.array([0, 0, -0.55 * 4 * u * (1 - u)])) for u in np.linspace(0, 1, 9)], 0.010, GUSM, 4)
                N0[d] = p
            T0 = N0
    _S["столбы"] = g.done()
    g = Geo()
    quad(g, (-4.6, 0, 0.0), (1, 0, 0), (0, 0, 1), 9.2, 4.6, SCHM, tx.full("щит")), g.box((0, 0.12, 2.3), (9.3, 0.20, 4.7), STBM)
    for x in (-3.2, 3.2):
        rbox(g, (x, 0.32, -2.4), (0.26, 0.26, 9.4), 0.02, STBM, n=1), g.tube([(x, 0.4, 2.0), (x, 3.2, -6.0)], 0.09, STBM, 10)
    _S["щит"] = g.done()
    _S["готово"] = 1


GORS = [lum(k, 0.0) for k in ("a06c98", "94649c", "b07894")]
KNOPB = m2("f0ece8", "b8a8b8", "5c4c6c", "241c34", "ffffff", "9c8ca0", hard=0, hiw=0.7, line=0.3)
POLE = m2("c89c98", "8c6484", "4c3860", "1c1430", "ffe0d0", "986c88", hard=0, hiw=0.0, line=0.0)


def vorony(X, t, spis):
    """[(x, y, z, поворот, когда взлетит | None)]"""
    for i, (x, y, z, rz, tv) in enumerate(spis):
        kl = 0.6 * max(0, sin(5 * t + 2 * i)) ** 6
        if tv is None or t < tv:
            nk = 9 * max(0, sin(2.3 * t + 1.7 * i)) ** 3
            Mu.putcrow(X, T_(x, y, z) @ R_("z", rz) @ R_("x", -nk) @ S_(1.25), None, kl)
        else:
            u = t - tv
            a = rad_(rz)
            Mu.putcrow(X, T_(x - sin(a) * 2.6 * u, y + cos(a) * 2.6 * u, z + 1.5 * u + 0.3 * u * u) @ R_("z", rz) @ R_("x", 14) @ S_(1.25), 42 * sin(2 * pi * 4.2 * u + i), kl)


def gorod_(c, t, v):
    """Москва на горизонте: рисунок ставим в мир поверх неба, под горы. За Останкино встаёт солнце."""
    if "мск" not in _S:
        k = 22
        im = np.zeros((46 * k, 170 * k, 4), "u1")
        sf = skia.Surface.MakeRasterDirect(skia.ImageInfo.Make(im.shape[1], im.shape[0], skia.kBGRA_8888_ColorType, skia.kPremul_AlphaType), im)
        q = sf.getCanvas()
        q.scale(k, k), HL.moskva(q), sf.flushAndSubmit()
        _S["мск"] = skia.Image.fromarray(im, colorType=skia.kBGRA_8888_ColorType, alphaType=skia.kPremul_AlphaType, copy=True)
    im, w = _S["мск"], cam(v)
    m, x0, y0 = 1.9, 68.0, 128.0  # крупнее рисунка; эта точка рисунка — над дорогой

    def P(x, z):
        d = w.R @ (np.array([DX + (x - x0) * m, y0, z]) - w.E)
        k = 1080 * w.F / w.W / max(d[2], 0.5)
        return 540 + k * d[0], 960 - k * d[1]

    sx, sy = P(58.5, 13.0)
    for r, a in ((560, 0.55), (300, 0.75), (150, 0.9)):
        c.drawCircle(sx, sy, r, skia.Paint(Shader=skia.GradientShader.MakeRadial(skia.Point(sx, sy), r, [C("fff0b8", a), C("ffb070", a * 0.45), C("ff8c70", 0)], [0, 0.35, 1]), BlendMode=skia.BlendMode.kScreen))
    c.drawCircle(sx, sy, 46, pt("fff8dc")), c.drawCircle(sx, sy, 58, pt("fff0c0", 0.7, blur=10))
    A = [P(0, 46 * m - 1.5), P(170, 46 * m - 1.5), P(170, -1.5), P(0, -1.5)]
    M = skia.Matrix()
    M.setPolyToPoly([skia.Point(0, 0), skia.Point(im.width(), 0), skia.Point(im.width(), im.height()), skia.Point(0, im.height())], [skia.Point(*p) for p in A])
    c.save(), c.concat(M), c.drawImage(im, 0, 0, skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear)), c.restore()


def nebo_(v):
    """Нижний слой: только небо."""
    X = Kucha()
    X.add(_S["поле"])
    return Far((_S["pl"], X, v, ((0, 60, 3), 60.0)), soft=0.5, dim=1.0)


def vid(X, t, blizh=True, bd=True, sch=True):
    """Весь полигон в две кучи: X дальняя."""
    X.add(_S["поле"]).add(_S["склоны"]).add(_S["дорога"]).add(_S["столбы"])
    if sch:
        X.add(_S["щит"], T_(8.6, 27.0, 5.6) @ R_("z", 12))
    if bd:
        x, y = -7.4 + 0.32 * t, 19.5
        X.add(buldozer(), T_(x, y, float(H(x, y)) + 0.05 + 0.02 * sin(31 * t)) @ R_("z", 78) @ R_("x", 1.2 * sin(3 * t)))


def stai(c, t, v, n=16, seed=4, kr="3c2c50"):
    """Стая вдали: птицы машут, кружат."""
    w, q = cam(v), np.random.default_rng(seed)
    for i in range(n):
        x, y, z, r, ph, sk = q.uniform(-16, 18), q.uniform(24, 60), q.uniform(9, 22), q.uniform(2, 7), q.uniform(0, 6.3), q.uniform(0.35, 0.8)
        p = np.array([x + r * cos(sk * t + ph), y + r * sin(sk * t + ph), z + 0.8 * sin(0.7 * t + ph)])
        d = w.R @ (p - w.E)
        if d[2] < 1:
            continue
        k = 1080 * w.F / w.W / d[2]
        X_, Y_, m = 540 + k * d[0], 960 - k * d[1], 0.55 * k
        f = 0.55 * sin(2 * pi * (2.6 + 0.8 * sk) * t + ph)
        P = skia.Path()
        P.moveTo(X_ - m, Y_ - m * f), P.quadTo(X_ - 0.4 * m, Y_ - 0.35 * m - 0.2 * m * f, X_, Y_), P.quadTo(X_ + 0.4 * m, Y_ - 0.35 * m - 0.2 * m * f, X_ + m, Y_ - m * f)
        P.quadTo(X_ + 0.35 * m, Y_ + 0.02 * m, X_, Y_ + 0.16 * m), P.quadTo(X_ - 0.35 * m, Y_ + 0.02 * m, X_ - m, Y_ - m * f)
        c.drawPath(P, pt(kr, 0.9))

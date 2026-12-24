"""«Подпись», пункт 9: ресторан, Юля с ведром краски, богачи в шубах; на твою чистую тарелку ложится визитка."""
import p8
from p8 import *
from kab import _K
import geroi as G
from kab import FLOORK, MAHS
from go import NOSH

TR = s_(26) - 0.12
JY = s_(26, 2) - 0.10  # «Юля»: поднимается за спинами
SW1 = s_(26, 3) + 0.06  # «обливает»: замах
SPL = s_(26, 4) + 0.10  # «краской»: краска долетела
TV9 = s_(27) - 0.12
LAND9 = s_(27, 3) + 0.04  # «визитку»: легла на тарелку
TJ = s_(28) - 0.12
TW9 = s_(29) - 0.10
WANT = [s_(29, 1) + 0.02, s_(29, 2) + 0.02, s_(29, 3) + 0.12]  # чужие бумаги
AWAY = s_(29, 5) - 0.04  # «ничего»: их сдувает
END9 = 63.5667

PAINT = mat2("ff4438", "d81c2c", "6c0c28", "26040f", "fff0e8", "b02040", hard=0, line=0.7, hiw=1.2)
PAINTL = lum("ff8a78", 0.15)
PAINTH = mat2("ff4438", "d81c2c", "6c0c28", "26040f", "fff0e8", "b02040", hard=0, line=0.71, hiw=1.2)  # на голове: тень от неё не падает, иначе чернеет всё лицо
NOSH.add(PAINTH)
CLOTH9 = mat2("fffaf0", "ded6ee", "7c78b8", "2a285c", "ffffff", "aeb2ee", hard=0, line=0.6, hiw=0.3)
PLATE9 = mat2("ffffff", "dcdcf4", "7c80c0", "2a2c5c", "ffffff", "b0b8f4", hard=0, line=0.6, hiw=1.0)
WALLR = mat2("84404c", "562a46", "281434", "10081a", "ffb088", "643c5c", hard=0, line=0.5, hiw=0.3)
PANELR = mat2("c47c48", "8a4c3c", "402036", "180c1a", "ffdc9c", "8c5c50", hard=0, line=0.5, hiw=0.7)
GLASSW = mat2("eaf2ff", "b0c0ec", "5a68b0", "20264e", "ffffff", "b8ccff", hard=0, line=0.7, hiw=1.4)
WINE = mat2("e04060", "a01c40", "4c0c30", "1c0414", "ffb0c0", "80284c", hard=0, line=0.6, hiw=0.9)
FURB = mat2("d29a68", "8a5544", "3c2036", "1a0a18", "ffe0b4", "7c4c58", hard=0, line=0.55, hiw=0.35)
FURB2 = mat2("a86c50", "683c3c", "2c1630", "12060f", "f0bc90", "603850", hard=0, line=0.55, hiw=0.3)
FURW = mat2("fffaf4", "d8d0ec", "7870b4", "2a2454", "ffffff", "a8a0e4", hard=0, line=0.55, hiw=0.4)
FURW2 = mat2("ece4f4", "b8aee0", "605898", "221c48", "ffffff", "9088cc", hard=0, line=0.55, hiw=0.3)
PEARL = mat2("ffffff", "e8e0f8", "9c90c8", "38305c", "ffffff", "c8c0f0", hard=0, line=0.6, hiw=1.4)
BUCK = mat2("dce6fa", "94a4cc", "44527c", "181e38", "ffffff", "88a0dc", hard=0, line=0.7, hiw=1.2)
CARDM = mat2("ffffff", "f2ecf8", "a8a0d0", "2a2450", "ffffff", "c0b8ec", hard=0, tex=1, line=0.7, hiw=0.1)
CREAMW = mat2("ffe8c4", "e0b48c", "7c5468", "2c1a34", "ffffff", "b08c98", hard=0, line=0.5, hiw=0.4)
CLOTHN = mat2("34448a", "222e66", "11183c", "060920", "90a4ec", "32448e", hard=0, line=0.6, hiw=0.25)
CREASE = mat2("4c60b0", "2e3e80", "182050", "0a0e2a", "a8b8f4", "4456a4", hard=0, line=0, hiw=0.25)
CHAIRR = mat2("a03048", "6c2040", "30102c", "120510", "ff9aa8", "7c2c50", hard=0, line=0.6, hiw=0.5)


# ------------------------------------------------------------ рисунки
def cardart(c):
    w, h = 27, 16
    c.drawRect(skia.Rect.MakeWH(w, h), pt(sh=lin(0, 0, w, h, ["ffdc50", "ffc42c"])))
    c.drawPath(rr(0.75, 0.75, w - 1.5, h - 1.5, 0.5), pt("2a1238", 1, 0.26))
    lab(c, "ЮЛЯ", 12.6, 6.7, 7.6 * min(1, 19.5 / lwid("ЮЛЯ", 7.6, BLACK())), BLACK(), pt("2a1238"))
    c.drawPath(kit.curve([(4.2, 11.4), (8, 10.9), (12.6, 11.3), (17, 10.8), (21, 11.2)]), pt("d4182e", 1, 0.6, cap=1))
    lab(c, "позвони", 12.6, 13.4, 2.2, BLACK(), pt("2a1238"))
    q = rnd(3)
    for x, y, r in ((24.0, 3.0, 1.35), (22.6, 1.8, 0.42), (25.2, 5.3, 0.40), (24.5, 6.6, 0.22)):
        c.drawPath(kit.curve([(x + r * q.uniform(0.85, 1.15) * cos(a), y + r * q.uniform(0.85, 1.15) * sin(a)) for a in np.linspace(0, 2 * pi, 11)[:-1]], True), pt("d4182e"))


def noteart(head, big, col, sub):
    def f(c):
        w, h = 21, 28
        c.drawRect(skia.Rect.MakeWH(w, h), pt("fffaf0"))
        c.drawRect(skia.Rect.MakeWH(w, 5.4), pt(col))
        lab(c, head, w / 2, 2.8, 2.5 * min(1, 18 / lwid(head, 2.5, BLACK())), BLACK(), pt("ffffff"))
        lab(c, big, w / 2, 12.4, 6.4 * min(1, 18.4 / lwid(big, 6.4, BLACK())), BLACK(), pt(col))
        lab(c, sub, w / 2, 17.6, 2.7 * min(1, 18 / lwid(sub, 2.7, BLACK())), BLACK(), pt("1b2350"))
        for i in range(3):
            c.drawLine(3, 21.2 + i * 1.7, 18 - 3 * (i == 2), 21.2 + i * 1.7, pt("a8a4c8", 1, 0.5))
        c.drawPath(rr(0.5, 0.5, w - 1, h - 1, 0.4), pt("1b2350", 0.7, 0.2))

    return f


NOTES = [("БАНК", "ПОДПИШИ", "2438a4", "кредит 24 000 000 €"), ("МИША ВУДУ", "ВЛОЖИ", "b4287c", "600 000 $"), ("ВАДИМ", "ВЕРНИ", "16855a", "300 000 $")]


def draw9(tx):
    G.drawings(tx, "yulia"), G.drawings(tx, "mister"), G.drawings(tx, "lady")
    import dog

    tx.add("ycard", 27, 16, cardart, 44), tx.add("loop5", dog.PW, dog.PH, dog.paper5, 40)
    for i, (a, b, c_, d) in enumerate(NOTES):
        tx.add(f"want{i}", 21, 28, noteart(a, b, c_, d), 30)


V5.EXTRA5.append(draw9)


def blot(g, M, r, q, h=0.004, drip=0.0):
    """Клякса краски на поверхности z = 0; drip — подтёк в сторону +y."""
    n = 36
    a = np.linspace(0, 2 * pi, n, endpoint=False)
    f = q.uniform(0, 6.28, 3)
    R = r * (1 + 0.16 * np.sin(a * 3 + f[0]) + 0.12 * np.sin(a * 5 + f[1]) + 0.08 * np.sin(a * 8 + f[2]))
    for w, l in ((pi / 2, drip), (pi / 2 + 0.75, drip * 0.45)):
        R = R + r * l * np.exp(-(((a - w) / 0.15) ** 2))
    d = np.stack([np.cos(a), np.sin(a)], 1)
    V = np.concatenate([np.c_[d * R[:, None], np.zeros(n)], np.c_[d * (R - min(0.35 * r, 0.006))[:, None], np.full(n, h)], [[0, 0, h * 1.15]]])
    N = np.concatenate([np.c_[d, np.full(n, 0.4)], np.c_[d * 0.35, np.ones(n)], [[0, 0, 1.0]]])
    i = np.arange(n)
    j = (i + 1) % n
    T = np.concatenate([np.stack([i, j, n + j], 1), np.stack([i, n + j, n + i], 1), np.stack([n + i, n + j, np.full(n, 2 * n)], 1)])
    g.add(V, T, PAINT, N / np.linalg.norm(N, axis=1, keepdims=True), None, M)


# ------------------------------------------------------------ шубы
def tufts(g, f, n, m, seed, L=(0.035, 0.06), w=0.012, down=0.55):
    """Мех: изогнутые клинья по поверхности f(u, v) → (точка, нормаль)."""
    q = rnd(seed)
    P, T, N = [], [], []
    for i in range(n):
        p, nn = f(q.random(), q.random())
        d = un(nn * (1 - down) + np.array([q.uniform(-0.35, 0.35), q.uniform(-0.2, 0.2), -down * 1.6]))
        s = un(np.cross(d, nn))
        l_, w_ = q.uniform(*L), w * q.uniform(0.7, 1.3)
        a, b = p - s * w_ - nn * 0.012, p + s * w_ - nn * 0.012
        mid = p + d * l_ * 0.5 + nn * w_ * 1.1
        tip = p + d * l_ - nn * 0.004
        o = len(P)
        P += [a, b, mid, tip]
        N += [nn - s * 0.6, nn + s * 0.6, nn, nn]
        T += [(o, o + 1, o + 2), (o, o + 2, o + 3), (o + 2, o + 1, o + 3)]
    g.add(np.array(P), np.array(T), m, np.array([un(x) for x in N]))


def bodyf(k=1.0, z0=0.80, z1=1.50):
    """Поверхность шубы: грузное тело с покатыми плечами."""
    Z = np.array([0.70, 0.95, 1.20, 1.34, 1.42, 1.49, 1.53])
    WX = np.array([0.34, 0.335, 0.32, 0.30, 0.255, 0.165, 0.10]) * k
    WY = np.array([0.24, 0.235, 0.22, 0.20, 0.17, 0.13, 0.10]) * k

    def f(u, v):
        a, z = 2 * pi * u, mix(z0, z1, v**0.8)
        wx, wy = np.interp(z, Z, WX), np.interp(z, Z, WY)
        n = un(np.array([cos(a) / wx, sin(a) / wy, 1.2 + 6 * max(0, z - 1.38)]) * [1, 1, 0.8])
        return np.array([wx * cos(a), wy * sin(a), z]), n

    return f, (Z, WX, WY)


def coat(kind):
    """Шуба сидящего: тело, рукава, воротник. Ноль — пол, лицо в −y."""
    k = "coat" + kind
    if k in _K:
        return _K[k]
    A, B2 = (FURB, FURB2) if kind == "mister" else (FURW, FURW2)
    s_k = 1.10 if kind == "mister" else 0.92
    g = Geo()
    f, (Z, WX, WY) = bodyf(s_k)
    a = np.linspace(0, 2 * pi, 48, endpoint=False)
    F.shell([np.stack([WX[i] * np.cos(a), WY[i] * np.sin(a), np.full(48, Z[i])], 1) for i in range(len(Z))], B2, g, True, True)
    tufts(g, f, 900, A, 11), tufts(g, f, 420, B2, 12, (0.03, 0.05))
    for s in (-1, 1):  # рукава на стол
        P = [(s * 0.25 * s_k, -0.02, 1.36), (s * 0.40 * s_k, -0.10, 1.12), (s * 0.30, -0.38, 0.90)]
        R = [0.105, 0.115, 0.095]
        F.limb(g, P, R, B2, 24, 16)
        from scipy.interpolate import PchipInterpolator

        c_ = PchipInterpolator([0, 0.5, 1], np.array(P))
        r_ = PchipInterpolator([0, 0.5, 1], np.array(R))

        def fs(u, v, c_=c_, r_=r_):
            d = un(c_(min(1, v + 0.02)) - c_(max(0, v - 0.02)))
            x = un(np.cross(d, [0, 1, 0.2]))
            y = np.cross(d, x)
            n = cos(2 * pi * u) * x + sin(2 * pi * u) * y
            return c_(v) + n * r_(v), n

        tufts(g, fs, 300, A, 20 + s), tufts(g, fs, 130, B2, 25 + s, (0.03, 0.05))

    def col(u, v):  # большой воротник
        a = 2 * pi * u
        b = 2 * pi * v
        R0, r = 0.150 * s_k, 0.078
        c0 = np.array([R0 * 1.08 * cos(a), R0 * 0.88 * sin(a) + 0.005, 1.505 - 0.05 * max(0, -sin(a))])
        n = np.array([cos(a) * cos(b), sin(a) * cos(b), sin(b)])
        return c0 + n * r, n

    a, b = np.meshgrid(np.linspace(0, 1, 37), np.linspace(0, 1, 17), indexing="ij")
    P = np.array([[col(x, y)[0] for y in b[0]] for x in a[:, 0]])
    N = np.array([[col(x, y)[1] for y in b[0]] for x in a[:, 0]])
    wheels.grid(g, P, N, B2)
    tufts(g, col, 640, A, 31, (0.04, 0.07), 0.014, 0.35), tufts(g, col, 220, B2, 32, (0.03, 0.05), 0.012, 0.35)
    _K[k] = g.done()
    return _K[k]


def furhat():
    """Меховая шапка дамы: в осях головы (ноль между глаз, метры)."""
    if "hat9" not in _K:
        g = Geo()

        def f(u, v):
            a, b = 2 * pi * u, pi * (0.02 + 0.62 * v)
            n = np.array([sin(b) * cos(a), sin(b) * sin(a), cos(b)])
            return np.array([0, 0.012, 0.062]) + n * [0.112, 0.122, 0.098], un(n)

        a, b = np.meshgrid(np.linspace(0, 1, 41), np.linspace(0, 1, 17), indexing="ij")
        P = np.array([[f(x, y)[0] for y in b[0]] for x in a[:, 0]])
        N = np.array([[f(x, y)[1] for y in b[0]] for x in a[:, 0]])
        wheels.grid(g, P, N, FURW2)
        tufts(g, f, 620, FURW, 41, (0.030, 0.052), 0.011, 0.45), tufts(g, f, 200, FURW2, 42, (0.025, 0.04), 0.010, 0.45)
        _K["hat9"] = g.done()
    return _K["hat9"]


# ------------------------------------------------------------ краска
def glaze(kind, k):
    """Краска стекает с головы и плеч: k 0…1 — насколько стекла."""
    k = round(k * 10) / 10
    key_ = f"glz{kind}{k}"
    if key_ in _K:
        return _K[key_]
    g = Geo()
    q = rnd(50 if kind == "mister" else 51)

    def drip(R, z0, n, l0, l1, top, cx=0.0, cy=0.0, sq=1.0, a0=0.0, a1=2 * pi):
        a = np.linspace(a0, a1, n * 8)
        L_ = np.interp(a, np.linspace(a0, a1, n + 1), q.uniform(l0, l1, n + 1)) * (0.30 + 0.70 * np.abs(np.sin((a - a0) / (a1 - a0) * pi * n)) ** 0.6) * (0.25 + 0.75 * k)
        A, V = np.meshgrid(a, np.linspace(0, 1, 11), indexing="ij")
        l_ = L_[:, None]
        r = R(z0 - V * l_) + 0.010 - 0.006 * np.clip((V - 0.8) / 0.2, 0, 1) ** 2
        P = np.stack([cx + r * np.cos(A), cy + r * sq * np.sin(A), z0 - V * l_], -1)
        N = np.stack([np.cos(A), np.sin(A), 0.25 - 0.6 * V], -1)
        m = PAINTH if kind in ("head", "bald") else PAINT
        wheels.grid(g, P, N, m)
        g.lathe([(R(z0) + 0.010, 0), (R(z0) * 0.75, top * 0.62), (R(z0) * 0.4, top * 0.92), (0, top)], m, T_(cx, cy, z0) @ S_(1, sq, 1), 48)

    if kind == "head":  # в осях головы дамы и господина
        drip(lambda z: 0.118 * np.sqrt(np.clip(1 - ((z - 0.055) / 0.125) ** 2, 0.05, 1)), 0.112, 11, 0.05, 0.15, 0.052, 0, 0.012, 1.08)
    elif kind == "bald":
        drip(lambda z: 0.089 * np.sqrt(np.clip(1 - ((z - 0.020) / 0.125) ** 2, 0.05, 1)), 0.088, 9, 0.04, 0.12, 0.044, 0, 0.012, 1.14)
    else:  # с плеч вниз по меху
        kk = 1.10 if kind == "mister" else 0.92
        drip(lambda z: kk * np.interp(z, [0.95, 1.20, 1.34, 1.42, 1.50, 1.56], [0.375, 0.362, 0.345, 0.312, 0.262, 0.200]), 1.555, 15, 0.12, 0.44, 0.018, 0, 0.004, 0.72)
    _K[key_] = g.done()
    return _K[key_]


def splash(c, t):
    """Краска бьёт в стекло камеры и стекает: много круглых капель с хвостами сливаются в одну лужу."""
    n = t - (SPL - 0.17)
    if not 0 < n < 1.35:
        return
    q = rnd(6)
    a = cl(n / 0.15) ** 1.6
    L_ = []
    for i in range(96):
        b, r = q.uniform(0, 2 * pi), math.sqrt(q.random())
        x, y, R = 540 + 660 * r * cos(b), 900 + 1120 * r * sin(b), q.uniform(95, 235) * (1.12 - 0.45 * r)
        w = 0.24 + 0.34 * cl(y / 1920) + 0.16 * q.random()
        f = cl((n - w) / q.uniform(0.34, 0.60))
        k = cl(a * 1.35 - 0.35 * r)
        if k <= 0 or f >= 1:
            continue
        X_, Y_ = 540 + (x - 540) * (0.25 + 0.75 * k), 760 + (y - 760) * (0.25 + 0.75 * k) + 620 * f**1.6
        z = R * k * (1 - f**1.8)
        p = ell(X_, Y_, z, z * 1.04)
        if f > 0.02:  # хвост
            l = 300 * f**0.8 * (1 - f) ** 0.5 + z
            p.addPath(kit.curve([(X_ - z * 0.62, Y_ - z * 0.5), (X_ - z * 0.20, Y_ - l * 0.7), (X_, Y_ - l * 1.25), (X_ + z * 0.20, Y_ - l * 0.7), (X_ + z * 0.62, Y_ - z * 0.5), (X_, Y_ + z * 0.2)], True))
        L_.append((p, X_, Y_, z, i))
    for i in range(34 if n > 0.10 else 0):  # мелкие брызги разлетаются
        b, r = q.uniform(0, 2 * pi), q.uniform(0.5, 1.35) * (cl(n / 0.20) ** 0.7)
        x, y, z = 540 + 800 * r * cos(b), 800 + 1150 * r * sin(b) + 900 * max(0, n - 0.12) ** 2, q.uniform(8, 34) * (1 - cl((n - 0.3) / 0.4))
        if z > 1:
            L_.append((ell(x, y, z, z * 1.2), x, y, z, 1))
    e = pt("5c0a24", 1, 18)
    e.setStyle(skia.Paint.kStrokeAndFill_Style)
    if n > 0.12:  # раньше под ней ещё волна того же цвета, контур внутри неё лишний
        for p, *_ in L_:
            c.drawPath(p, e)
    m = pt(sh=rad(330, 420, 1700, ["ff5c4a", "e2222e", "a4102c"], [0, 0.45, 1]))
    for p, *_ in L_:
        c.drawPath(p, m)
    for p, x, y, z, i in L_:
        if i % 3 == 0 and z > 40:
            c.drawPath(kit.curve([(x - z * 0.55, y - z * 0.12), (x - z * 0.42, y - z * 0.50), (x - z * 0.05, y - z * 0.66), (x - z * 0.34, y - z * 0.36)], True), pt("ffd2c4", 0.85))


def crown(c, v, o, t):
    """Краска вылетает из ведра одной волной: рваная масса, несколько гнутых языков и капли, всё растёт на зрителя."""
    n = t - (SPL - 0.31)
    if not 0 < n < 0.34:
        return
    k_ = c.getTotalMatrix().getScaleX()
    x0, y0, d_ = p2(View(*v[:3], int(round(W * k_)), int(round(H * k_)), v[3]), k_, np.asarray(o))
    a = cl(n / 0.26)
    R = 60 + 900 * a**2.2
    x0, y0 = mix(float(x0), 540, a**1.5), mix(float(y0) - 10, 760, a**1.5)
    q = rnd(5)
    L_ = []
    for i in range(24):  # масса
        b, r = q.uniform(0, 2 * pi), math.sqrt(q.random())
        x, y, z = x0 + 0.72 * R * r * cos(b), y0 + 0.62 * R * r * sin(b), R * q.uniform(0.17, 0.36) * (1.15 - 0.5 * r)
        L_.append((ell(x, y, z, z * q.uniform(0.86, 1.0)), x, y, z, i))
    for i, b in enumerate((-2.75, -2.15, -1.62, -1.18, -0.42, 0.62, 2.55)):  # языки
        b += q.uniform(-0.16, 0.16)
        l, h = R * (1.55, 1.05, 1.62, 1.12, 1.48, 0.98, 1.10)[i], q.uniform(0.16, 0.42) * (1 if cos(b) > 0 else -1)
        w = np.linspace(0, 1, 9)
        A = b + h * w**1.6
        C = np.stack([x0 + l * w * np.cos(A), y0 + l * w * np.sin(A)], 1)
        T = np.gradient(C, axis=0)
        T /= np.linalg.norm(T, axis=1)[:, None]
        E = np.stack([-T[:, 1], T[:, 0]], 1)
        z = R * np.interp(w, [0, 0.35, 0.62, 0.80, 0.93, 1], [0.34, 0.23, 0.095, 0.060, 0.092, 0.05]) * (0.8, 1.25, 0.9, 0.75, 1.0, 1.1, 1.0)[i]
        P = [tuple(p) for p in C + E * z[:, None]] + [tuple(C[-1] + T[-1] * z[-1] * 1.1)] + [tuple(p) for p in (C - E * z[:, None])[::-1]]
        L_.append((kit.curve(P, True), *C[4], float(z[4]), 1))
        for j in range(2):  # оторвались от языка
            u, y = 1.12 + 0.20 * j + q.uniform(0, 0.08), R * q.uniform(0.022, 0.050)
            x_ = x0 + l * u * math.cos(b + h * u**1.6), y0 + l * u * math.sin(b + h * u**1.6)
            L_.append((ell(*x_, y, y), *x_, y, 1))
    for i in range(16):
        b, l, z = q.uniform(0, 2 * pi), q.uniform(0.95, 1.7), R * q.uniform(0.010, 0.034) + 2
        x, y = x0 + R * l * cos(b), y0 + 0.9 * R * l * sin(b)
        L_.append((ell(x, y, z, z), x, y, z, 1))
    e = pt("5c0a24", 1, 15)
    e.setStyle(skia.Paint.kStrokeAndFill_Style), e.setStrokeJoin(skia.Paint.kRound_Join)
    for w, *_ in L_:
        c.drawPath(w, e)
    m_ = pt(sh=rad(x0 - R * 0.30, y0 - R * 0.45, R * 1.5 + 60, ["ff6450", "e2222e", "a4102c"], [0, 0.42, 1]))
    for w, *_ in L_:
        c.drawPath(w, m_)
    for w, x, y, z, i in L_:
        if i % 3 == 0 and z > 14:
            c.drawPath(kit.curve([(x - z * 0.55, y - z * 0.12), (x - z * 0.42, y - z * 0.50), (x - z * 0.05, y - z * 0.66), (x - z * 0.34, y - z * 0.36)], True), pt("ffd2c4", 0.85))


# ------------------------------------------------------------ зал ресторана
def glassw(g, M, wine=True):
    """Бокал."""
    g.lathe([(0, 0), (0.036, 0), (0.036, 0.003), (0.006, 0.007), (0.0045, 0.075), (0.012, 0.086), (0.034, 0.110), (0.040, 0.140), (0.034, 0.182)], GLASSW, M, 24)
    if wine:
        g.lathe([(0.0, 0.092), (0.026, 0.102), (0.037, 0.122), (0.0395, 0.142), (0, 0.142)], WINE, M @ T_(0, -0.0008, 0) @ S_(1.03, 1.03, 1), 24)


def rest():
    """Дальний план: стена с окнами, люстры, столики с гостями."""
    if "rest" in _K:
        return _K["rest"]
    g = Geo()
    g.box((0, 5.2, 4.2), (14, 0.3, 9.4), WALLR)
    g.box((0, 5.02, 0.5), (12, 0.1, 1.1), PANELR)
    for i in range(5):
        x = -4.4 + i * 2.2
        g.box((x, 5.0, 2.45), (1.25, 0.10, 2.7), PANELR, ch=0.03)
        g.box((x, 4.94, 2.45), (1.05, 0.04, 2.5), NIGHTW)
        for j in range(3):
            for m in range(5):
                if (i * 3 + j * 5 + m * 7) % 4:
                    g.box((x - 0.33 + j * 0.33, 4.915, 1.55 + m * 0.42), (0.16, 0.01, 0.22), WINL)
        for s in (-1, 1):
            g.lathe([(0.0, 0), (0.06, 0.05), (0.10, 0.16), (0.08, 0.17)], LAMPG, T_(x + 1.1, 4.86, 2.3), 16) if s > 0 else None
    for x, y, z0, k_ in ((0.0, 2.7, 2.62, 1.25), (-2.5, 3.9, 3.05, 1.0), (2.5, 3.9, 3.05, 1.0)):  # люстры
        g.tube([(x, y, z0 + 4.0), (x, y, z0 + 0.45 * k_)], 0.018, GOLDSD, 6)
        for r, z, n in ((0.56, 0.0, 16), (0.38, 0.20, 12), (0.20, 0.38, 8)):
            r, z = r * k_, z0 + z * k_
            for i in range(n):
                b = 2 * pi * i / n
                g.lathe([(0, 0), (0.030, 0.02), (0.036, 0.08), (0, 0.14)], LAMPG, T_(x + r * cos(b), y + r * sin(b), z), 10)
                g.lathe([(0, -0.10), (0.014, -0.07), (0, -0.02)], LAMPG, T_(x + r * cos(b + 0.2), y + r * sin(b + 0.2), z - 0.02), 8)
            g.lathe([(r - 0.022, 0), (r + 0.022, 0), (r + 0.022, -0.035), (r - 0.022, -0.035), (r - 0.022, 0)], GOLDSD, T_(x, y, z), 40)
    for x, y in ((-2.4, 2.6), (2.3, 3.0), (0.2, 3.7)):  # столики
        g.lathe([(0, 0.74), (0.55, 0.74), (0.60, 0.70), (0.64, 0.30), (0.62, 0.28)], CLOTH9, T_(x, y, 0), 36)
        g.lathe([(0, 0), (0.05, 0.02), (0.07, 0.10), (0.06, 0.11)], LAMPG, T_(x, y, 0.75), 14)
        for s in (-1, 1):
            glassw(g, T_(x + s * 0.25, y - 0.1, 0.742))
    _K["rest"] = g.done()
    return _K["rest"]


NIGHTW, WINL, LAMPG = lum("1c3478", 0.0), lum("ffcf70", 0.35), lum("ffe9b0", 1.0)


def guests(X, t, shock=0.0):
    for i, (x, y, r, s, h) in enumerate(((-2.95, 2.7, -70, "teal", "dark"), (-1.80, 2.6, 80, "navy", "fair"), (1.72, 3.0, -75, "grey", "red"), (2.90, 3.1, 80, "wine", "black"), (-0.35, 3.8, -70, "navy", "grey"), (0.78, 3.8, 80, "teal", "dark"))):
        F.person(X, T_(x, y, -0.36 + 0.08 * shock * abs(sin(t * 9 + i))) @ R_("z", r + 20 * shock * (1 if r < 0 else -1)), s, h, [], tilt=3 + 2 * sin(t * 1.6 + i) - 8 * shock, leg=False, low=True)


def table9():
    if "tab9" not in _K:
        g = Geo()
        g.box((0, 0, 0.735), (1.60, 0.62, 0.03), CLOTH9, ch=0.012)
        n = 60
        A = np.linspace(-0.80, 0.80, n)
        P = np.stack([np.stack([A, np.full(n, -0.312) - 0.018 * np.sin(A * 34) * v_ - 0.03 * v_, np.full(n, 0.742 - 0.55 * v_)], 1) for v_ in np.linspace(0, 1, 8)], 1)
        N = np.stack([np.stack([-0.6 * np.cos(A * 34), np.full(n, -1.0), np.zeros(n)], 1)] * 8, 1)
        wheels.grid(g, P, N, CLOTH9)
        for x in (-0.36, 0.38):
            g.lathe([(0, 0.004), (0.085, 0.004), (0.13, 0.018), (0.132, 0.021), (0.085, 0.009), (0, 0.009)], PLATE9, T_(x, -0.10, 0.75), 40)
            g.lathe([(0, 0.0), (0.05, 0.0), (0.045, 0.02), (0.02, 0.032), (0, 0.034)], CHERRY, T_(x + 0.01, -0.10, 0.76), 20)
            for i in range(5):
                g.lathe([(0, 0), (0.012, 0.004), (0.010, 0.014), (0, 0.020)], CREAM, T_(x + 0.065 * cos(i * 1.25), -0.10 + 0.065 * sin(i * 1.25), 0.76), 8)
        glassw(g, T_(-0.13, -0.16, 0.75)), glassw(g, T_(0.60, -0.14, 0.75))
        g.lathe([(0, 0), (0.028, 0), (0.030, 0.014), (0.010, 0.022), (0.008, 0.10), (0.016, 0.11), (0.016, 0.115), (0, 0.115)], GOLDSD, T_(0.10, 0.02, 0.75), 18)
        g.lathe([(0, 0.115), (0.010, 0.115), (0.010, 0.235), (0, 0.238)], CREAMW, T_(0.10, 0.02, 0.75), 14)
        _K["tab9"] = g.done()
    return _K["tab9"]


def bucket():
    if "buck" not in _K:
        g = Geo()
        g.lathe([(0, 0), (0.105, 0), (0.108, 0.01), (0.140, 0.265), (0.147, 0.270), (0.147, 0.280), (0.134, 0.278), (0.104, 0.02)], BUCK, None, 40)
        for z in (0.07, 0.20):
            g.lathe([(0.109 + 0.12 * z, z - 0.006), (0.117 + 0.12 * z, z), (0.109 + 0.12 * z, z + 0.006)], BUCK, None, 40)
        a = g.done()
        g = Geo()
        g.lathe([(0.129, 0.225), (0.125, 0.232), (0, 0.232)], PAINT, None, 40)
        _K["buck"] = a, g.done()
    return _K["buck"]


SEAT9 = dict(mister=(-0.325, 0.42, 1.0), lady=(0.325, 0.44, 0.96))
BIG = 1.22  # головы крупнее: лица должны читаться


def flame9(X, S, t):
    g = Geo()
    M = S @ R_("y", 6 * sin(t * 11)) @ S_(1.6)
    g.lathe([(0, 0), (0.0058, 0.006), (0.0062, 0.012), (0.0034, 0.024), (0, 0.036)], V5.FLAMEO, M, 14, 80)
    X.add(g.done())


def rich(X, t, who, n):
    """Богач за столом: n — секунды после краски."""
    tx = V5.atlas()
    x, y, k = SEAT9[who]
    q = 1 if who == "mister" else -1
    j = exp(-max(0, n) * 3.0) * sin(max(0, n) * 24) if n > 0 else 0.0
    M = T_(x, y, -0.315 + 0.05 * io_(n, 0, 0.08) * (1 - io_(n, 0.3, 0.9)) + 0.010 * j) @ R_("z", -7 * q)
    X.add(coat(who), M)
    H_ = M @ T_(0, -0.012, 1.708) @ R_("z", mix(15, 9, io_(n, -0.4, -0.15)) * q + 5 * j) @ R_("x", 9 * io_(n, 0, 0.1) * (1 - io_(n, 0.4, 0.9))) @ R_("y", 4 * j) @ S_(BIG)
    e = "calm" if n < -0.35 else "wide" if n < -0.02 else "shut" if n < 0.95 else "wide"
    m = "shut" if n < -0.02 else "yell" if n < 1.3 else "shut"
    X.add(G.L.head(tx, who, e, m + "M", 5.0 if m == "yell" else 0.0), H_)
    if who == "lady":
        X.add(furhat(), H_)
        if "ear9" not in _K:
            g = Geo()
            for s in (-1, 1):
                g.lathe([(0, 0.014), (0.010, 0.010), (0.014, 0), (0.010, -0.010), (0, -0.014)], PEARL, T_(s * 0.088, 0.0, -0.052), 14)
            _K["ear9"] = g.done()
        X.add(_K["ear9"], H_)
    if n > 0.0:
        d = io_(n, 0.0, 1.5) ** 0.7
        X.add(glaze("head" if who == "lady" else "bald", d), H_), X.add(glaze(who, d), M)
        if who == "mister":  # краска закрыла светлый лоб, без подсветки лицо кажется чёрным
            X.light((x - 0.05, y - 0.40, 1.40), "ffe0c0", 0.6, 1.5 * io_(n, 0, 0.25))
    return M, H_


JM = (0.02, 1.02)


SLIM = dict(puff=-0.55)  # лицо Юли у́же книзу: ей девятнадцать


def yulia9(X, t, up, sw, low=0.0):
    """Юля за спинами гостей: up — поднялась на стул, sw — ведро: −1 замах, +1 вылила, low — опустила пустое."""
    tx = V5.atlas()
    M = T_(*JM, mix(-0.75, 0.30, up)) @ R_("z", 180)
    a, b = cl(-sw), cl(sw)
    hz, hy = 1.13 + 0.10 * a + 0.16 * b - 0.10 * low, 0.36 - 0.10 * a + 0.12 * b - 0.02 * low
    ang = (-34 * a + 116 * b) * (1 - 0.75 * low)  # наклон ведра к нам
    A_ = [(1, (0.17, hy - 0.02, hz + 0.05), (-0.55, 0.8, 0.1), (0.9, 0.35, 0.2), "fist", (0.9, -0.7, -0.3)), (-1, (-0.17, hy - 0.02, hz - 0.02), (0.55, 0.8, 0.1), (-0.9, 0.35, 0.2), "fist", (0.9, -0.7, -0.3))]
    n = t - SPL
    ey = "sly" if n < -0.45 or n > 0.6 else "calm"
    U, H_ = stoit(X, tx, M, "yulia", "must", A_, tilt=2 - 6 * a + 8 * b, eyes=ey, mouth="smileM" if n < -0.5 or n > 0.6 else "shutM", jaw=0.0, nod=9 - 4 * a + 3 * b, leg=False, hk=G.HKJ, roll=-3 + 4 * a, turn=4 * sin(t * 1.7), shape=SLIM)
    X.add(G.locks(), H_ @ S_(*G.HKJ))
    bk, pn = bucket()
    B_ = M @ T_(0, hy + 0.04, hz) @ R_("x", -ang) @ T_(0, 0, -0.16)
    X.add(bk, B_)
    if sw < 0.30 and low == 0:
        X.add(pn, B_)
    return (B_ @ np.array([0, 0.0, 0.26, 1]))[:3]


def hall9(t, v, shock, soft):
    """Зал не в фокусе: люстры, окна, гости."""
    B_ = Heap()
    B_.add(rest())
    guests(B_, t, shock)
    B_.light((0.0, 2.7, 2.7), "ffcf80", 3.2, 0.80), B_.light((-2.5, 3.9, 3.0), "ffc070", 2.8, 0.7), B_.light((2.5, 3.9, 3.0), "ffc070", 2.8, 0.7)
    return Far((inplace("p9", (-0.45, -0.62, 0.64)), B_, v, ((0, 3.2, 1.6), 4.4)), soft=soft, dim=0.86)


def s9a(t):
    """Богачи ужинают; за их спинами поднимается Юля и выплёскивает ведро краски на шубы и в зрителя."""
    pl = inplace("p9", (-0.45, -0.62, 0.64))
    n = t - SPL
    X = Heap()
    up = back(t, JY, JY + 0.34, 1.2)
    sw = -io_(t, SW1, SW1 + 0.26) if t < SPL - 0.36 else mix(-1, 1, io_(t, SPL - 0.36, SPL - 0.14))
    low = io_(n, 0.45, 0.80)
    X.add(table9())
    flame9(X, T_(0.10, 0.02, 0.985), t)
    o = yulia9(X, t, up, sw, low) if t > JY - 0.02 else None
    for w in ("mister", "lady"):
        rich(X, t, w, n)
    if "ch9" not in _K:
        import rooms

        g = Geo()
        rooms.pillow(g, (0.56, 0.12, 0.90), CHAIRR, T_(0, 0, 0.80), 4.2)
        _K["ch9"] = g.done()
    for x in (-0.34, 0.34):  # спинки стульев
        X.add(_K["ch9"], T_(x, 0.80, -0.10))
    if n > -0.05:  # брызги на скатерти
        if "spots9" not in _K:
            g, q = Geo(), rnd(8)
            for i in range(30):
                blot(g, T_(q.uniform(-0.72, 0.72), q.uniform(-0.27, 0.22), 0.7503), q.uniform(0.008, 0.036), q, 0.003)
            _K["spots9"] = g.done()
        X.add(_K["spots9"])
    X.light((0.10, -0.05, 1.10), "ffc878", 0.85, 0.80)
    X.light((-0.9, -0.7, 2.1), "ffdca8", 2.0, 0.42), X.light((1.0, -0.4, 2.0), "ff9a78", 1.8, 0.40)
    X.light((0.0, 0.25, 2.5), "ffe6c0", 1.5, 0.40)
    E = key(t, [(TR, (-0.24, -1.26, 1.26)), (JY + 0.3, (-0.05, -1.02, 1.34)), (SPL - 0.1, (0.0, -0.94, 1.34)), (SPL + 0.25, (0.04, -1.10, 1.38)), (TV9, (0.10, -0.94, 1.42))])
    a = key(t, [(TR, (0.0, 0.45, 1.24)), (JY + 0.3, (0.0, 0.50, 1.47)), (SPL + 0.2, (0.0, 0.50, 1.50)), (TV9, (0.0, 0.50, 1.48))])
    s = shake(t, [(SPL, 0.030, 4.5)])
    v = (np.asarray(E) + s, np.asarray(a) + s * 0.6, 50, 0.0)
    return [hall9(t, v, io_(n, 0, 0.2), 6.0), Near((pl, X, v, ((0, 0.3, 1.1), 1.35)), line=0.012, key=91), lambda c: o is not None and crown(c, v, o, t), lambda c: splash(c, t)]


# ------------------------------------------------------------ твой стол
def yourtable():
    if "yt9" not in _K:
        g = Geo()
        g.lathe([(0, 0.74), (0.62, 0.74), (0.66, 0.725), (0.70, 0.40), (0.69, 0.38)], CLOTHN, None, 72)
        g.lathe([(0.596, 0.7405), (0.604, 0.7420), (0.612, 0.7405)], GOLDSD, None, 72)
        for i in range(-2, 3):  # заглаженные складки скатерти
            l = 2 * math.sqrt(0.59**2 - (0.115 + 0.23 * i if i < 2 else 0.5) ** 2) if i < 2 else 0
            if l:
                g.box((0.115 + 0.23 * i, 0, 0.7403), (0.0022, l, 0.0012), CREASE), g.box((0, 0.05 + 0.23 * i, 0.7403), (2 * math.sqrt(max(0.01, 0.59**2 - (0.05 + 0.23 * i) ** 2)), 0.0022, 0.0012), CREASE)
        g.lathe([(0, 0.0), (0.092, 0.0), (0.150, 0.016), (0.152, 0.020), (0.094, 0.0065), (0, 0.0055)], PLATE9, T_(0, 0, 0.741), 56)
        g.lathe([(0.128, 0.0135), (0.1295, 0.0148), (0.131, 0.0150)], GOLDSD, T_(0, 0, 0.7425), 56)
        for s, k in ((-1, 0), (1, 1)):  # вилка и нож
            M = T_(s * 0.195, -0.005, 0.744)
            g.box((0, -0.05, 0.002), (0.011, 0.115, 0.004), SILV, M, ch=0.001)
            if k:
                g.box((0.002, 0.055, 0.002), (0.017, 0.105, 0.003), SILV, M, ch=0.001)
            else:
                g.box((0, 0.028, 0.002), (0.020, 0.045, 0.003), SILV, M, ch=0.001)
                for i in range(4):
                    g.box((-0.0075 + i * 0.005, 0.070, 0.002), (0.0026, 0.045, 0.003), SILV, M)
        _K["yt9"] = g.done()
        g = Geo()
        glassw(g, T_(0, 0, 0.741), True)
        _K["ytg"] = g.done()
        g = Geo()
        g.lathe([(0, 0), (0.030, 0), (0.032, 0.014), (0.010, 0.022), (0.008, 0.08), (0.018, 0.09), (0, 0.095)], GOLDSD, T_(0, 0, 0.741), 18)
        g.lathe([(0, 0.09), (0.011, 0.09), (0.011, 0.19), (0, 0.193)], CREAMW, T_(0, 0, 0.741), 14)
        _K["ytc"] = g.done()
    return _K["yt9"]


GOLD19 = lum("ffb636", 0.30)


def ycard():
    if "yc9" not in _K:
        g = Geo()
        w, h = 0.170, 0.1007
        g.box((0, 0, -0.0011), (w, h, 0.002), FOLDK[2])
        quad(g, (-w / 2, -h / 2, 0.0002), (1, 0, 0), (0, 1, 0), w, h, CARDM, V5.atlas().full("ycard"))
        quad(g, (w / 2, -h / 2, -0.0024), (-1, 0, 0), (0, 1, 0), w, h, CARDM, V5.atlas().full("ycard"))
        _K["yc9"] = g.done()
    return _K["yc9"]


def want(i):
    k = f"want{i}"
    if k not in _K:
        g = Geo()
        w, h = 0.200, 0.2667
        g.box((0, 0, -0.0012), (w, h, 0.002), FOLDK[2])
        quad(g, (-w / 2, -h / 2, 0.0002), (1, 0, 0), (0, 1, 0), w, h, CARDM, V5.atlas().full(k))
        _K[k] = g.done()
    return _K[k]


def floor9():
    if "fl9" not in _K:
        g = Geo()
        q = rnd(15)
        for i in range(15):  # паркет
            for j in range(-1, 5):
                g.box((-3.1 + (i + 0.5) * 0.44, -3.2 + (j + 0.5) * 1.4 + (i % 2) * 0.6, 0.01), (0.43, 1.385, 0.04), FLOORK if q.random() < 0.75 else MAHS)
        for i in range(46):  # пол вокруг забрызган, твой стол — нет
            a, r = q.uniform(0, 2 * pi), q.uniform(0.78, 2.2)
            blot(g, T_(r * cos(a), r * sin(a), 0.034), q.uniform(0.03, 0.15), q, 0.010)
        _K["fl9"] = g.done()
    return _K["fl9"]


def tbl(X, t, c=(-0.25, 0.27), b=(0.25, 0.23)):
    """Твой стол: c — свеча, b — бокал."""
    X.add(yourtable()).add(floor9()).add(_K["ytg"], T_(*b, 0)).add(_K["ytc"], T_(*c, 0))
    flame9(X, T_(*c, 0.741 + 0.193), t)
    X.light((*c, 1.02), "ffb868", 0.80, 1.15 + 0.06 * sin(t * 15))
    X.light((-0.5, -0.6, 1.9), "ffe0b4", 1.6, 0.60), X.light((0.6, 0.3, 1.7), "ffb890", 1.4, 0.45)


def s9b(t):
    """Твой стол чист; визитка прилетает, крутится и ложится на пустую тарелку."""
    pl = inplace("p9b", (-0.50, 0.40, 0.77))
    X = Heap()
    tbl(X, t)
    n = t - LAND9
    k = cl((n + 0.62) / 0.62)
    if k > 0:
        z = 0.0085 + 0.62 * (1 - k) ** 1.3 + (0.010 * abs(sin(n * 17)) * exp(-n * 8) if n > 0 else 0)
        o = 1 - k
        X.add(ycard(), T_(0.001 + 0.42 * o**1.2, 0.0 + 0.36 * o, 0.7445 + z) @ R_("z", -5 + 430 * o) @ R_("x", 26 * sin(o * 9) * o) @ R_("y", 30 * o))
    w = io_(t, TV9, TJ)
    E = np.array([mix(0.05, 0.0, w), mix(-0.62, -0.36, w), mix(1.62, 1.36, w)])
    s = shake(t, [(LAND9, 0.004, 5.0)])
    v = (E + s, (0.0, mix(0.02, 0.005, w), 0.75), 40, 0.0)
    return [Near((pl, X, v, ((0, 0, 0.8), 0.9)), line=0.010, key=93)]


def s9c(t):
    """Юля крупно: на куртке брызги, спокойно улыбается; за спиной вспыхивает «19»."""
    pl = inplace("p9", (-0.45, -0.62, 0.64))
    tx = V5.atlas()
    u = t - TJ
    X = Heap()
    M = T_(0, 0, 0) @ R_("z", 180)
    bl = 0.52 < u < 0.60
    U, H_ = stoit(X, tx, M, "yulia", "must", (), tilt=1, eyes="shut" if bl else "sly" if u > 0.62 else "calm", mouth="shutM" if u < 0.20 else "smileM", nod=3 + 1.5 * sin(t * 2.2), turn=-9 + 12 * io_(u, 0.1, 0.7), roll=4 - 3 * io_(u, 0.1, 0.7), leg=False, hk=G.HKJ, shape=SLIM)
    X.add(G.locks(), H_ @ S_(*G.HKJ))
    if "sp9c" not in _K:  # пятна краски на куртке
        g, q = Geo(), rnd(21)
        for x, z, r, d in ((-0.155, 1.375, 0.026, 1.7), (-0.115, 1.29, 0.013, 0.8), (0.135, 1.400, 0.017, 1.2), (0.165, 1.295, 0.030, 1.9), (-0.195, 1.235, 0.018, 1.0), (0.105, 1.235, 0.012, 0.6), (0.075, 1.335, 0.008, 0), (-0.075, 1.225, 0.020, 1.4), (-0.055, 1.355, 0.007, 0)):
            blot(g, T_(x, 0.153 - 0.42 * x * x, z) @ R_("z", -52 * x / 0.2) @ R_("x", -90), r, q, 0.0022, d)
        _K["sp9c"] = g.done()
    X.add(_K["sp9c"], U)
    if "n19" not in _K:
        for i, a in enumerate("19"):
            _K["n19", i] = text3(a, BLACK(), 0.31, 0.09, GOLD19, GOLDSD).done()
        _K["n19"] = 1
    for i, x in enumerate((-0.335, 0.285)):
        k = back(t, s_(28, 1) - 0.06 + 0.09 * i, s_(28, 1) + 0.16 + 0.09 * i, 1.8)
        if k > 0.02:
            X.add(_K["n19", i], T_(x, 0.62, 1.70 + 0.02 * sin(t * 3 + i)) @ R_("z", -8 * (1 if i else -1)) @ S_(k))
    X.light((-0.8, -0.9, 2.0), "ffe2b8", 1.8, 0.45), X.light((0.9, 0.2, 1.9), "ff9a78", 1.4, 0.5)
    w = cl(u / (TW9 - TJ))
    v = ((mix(0.10, 0.02, w), mix(-0.86, -0.74, w), 1.63), (0.0, 0.0, 1.615), 40, 0.0)
    return [hall9(t, v, 0.6, 9.0), Near((pl, X, v, ((0, 0, 1.55), 0.6)), line=0.010, key=94)]


SPT = [(-0.175, 0.125, 13), (0.180, 0.105, -11), (0.02, -0.185, 4)]


FALL9 = (END9 - 0.52, END9 - 0.17)  # договор падает на стол и закрывает кадр
QUAD9 = ((33, 1559), (1051, 1554), (980, 265), (102, 257))  # углы договора на первом кадре ролика


def unproj(E, a, fov, X_, Y_, d):
    """Точка кадра (X, Y) на глубине d."""
    f = un(np.asarray(a, "f8") - E)
    r = un(np.cross(f, [0, 0, 1]))
    F_ = 540 / math.tan(math.radians(fov / 2))
    return E + d * (f + r * (X_ - 540) / F_ + np.cross(r, f) * (960 - Y_) / F_)


def s9d(t):
    """Чужие бумаги «подпиши», «вложи», «верни» наползают со всех сторон; их сдувает, остаётся её визитка. В конце ложится договор — ролик замыкается."""
    pl = inplace("p9b", (-0.50, 0.40, 0.77))
    tx = V5.atlas()
    X = Heap()
    tbl(X, t, (-0.40, 0.33), (0.40, 0.27))
    X.add(ycard(), T_(0.001, 0.0, 0.753) @ R_("z", -5))
    for i, ((x, y, r), a) in enumerate(zip(SPT, WANT)):
        k = 1 - (1 - cl((t - a + 0.20) / 0.24)) ** 2.2
        if k <= 0:
            continue
        o = cl((t - AWAY - 0.05 * i) / 0.50)
        d = un(np.array([x, y, 0.0]))
        p = np.array([x, y, 0.0]) + d * (0.95 * (1 - k)) + d * 1.5 * o**1.6
        z = 0.7620 + 0.0032 * i + 0.10 * (1 - k) + 0.40 * o**1.2
        X.add(want(i), T_(p[0], p[1], z) @ R_("z", r + 60 * (1 - k) * (-1) ** i + 160 * o * (-1) ** i) @ R_("x", 50 * o * (1 if y > 0 else -1)) @ R_("y", 30 * o * (-1) ** i))
    w = io_(t, TW9, AWAY)
    z = io_(t, AWAY + 0.10, END9 - 0.30)
    E = np.array([0.0, mix(mix(-0.30, -0.24, w), -0.15, z), mix(mix(1.66, 1.60, w), 1.27, z)])
    at_ = np.array([0.0, 0.004, 0.75])
    v = (E, at_, 42, 0.0)
    f = cl((t - FALL9[0]) / (FALL9[1] - FALL9[0]))
    if f > 0:  # углы листа в конце — там же, где на первом кадре
        F_ = 540 / math.tan(math.radians(21))
        D_ = [F_ * 0.21 / 1018, F_ * 0.21 / 1018, F_ * 0.21 / 878, F_ * 0.21 / 878]
        P = np.array([unproj(E, at_, 42, *q, d) for q, d in zip(QUAD9, D_)])
        c = P.mean(0)
        q = 1 - f**1.7
        x_, y_ = un(P[1] - P[0]), un(P[3] - P[0])
        g = Geo()
        M = T_(*(c + y_ * 0.62 * q + np.array([0, 0, 0.05 * q]))) @ R_("z", 26 * q) @ R_("x", -34 * q)
        g.face([tuple((M @ np.array([*(p - c), 1.0]))[:3]) for p in P], PAGE, tx.full("loop5"))
        X.add(g.done())
    return [Near((pl, X, v, ((0, 0, 0.8), 0.9)), line=0.010, key=95)]


SHOTS9 = [(s9a, TR, ("рывок", 30, 0, 0.12)), (s9b, TV9, ("рывок", 0, 30, 0.12)), (s9c, TJ, None), (s9d, TW9, ("рывок", 0, 26, 0.12))]

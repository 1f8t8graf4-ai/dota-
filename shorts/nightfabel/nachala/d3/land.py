"""Три участка на чертеже: пшеничное поле, ферма, старая воинская часть. Рука примеряет домик, потом считает три секунды."""
from lib import *
import desk
import base as Bs

# участок в сцене: середина и размер (в плане на договоре они там же, 1 см плана = 2 единицы)
PX = (-11.1, 0.0, 11.1)
PWD = (8.8, 9.6, 8.8)
PY, PD, TH = -0.2, 12.8, 1.5  # середина, глубина, толщина среза
Z0 = TH

SOIL = mat2("b98a5e", "96683f", "4e3340", "2a1a26", "ffdcae", "b0704c", tex=1, hiw=0.35)
WHEATG = mat2("e8b95a", "c8923c", "6e4a48", "3a2430", "ffe9a8", "e0a050", hiw=0.4)
WHEAT = mat2("ffdf72", "f0b83e", "a8683c", "6a3c2c", "fff6c0", "ffc050", hard=0, line=0.0, hiw=0.0)
WHEATD = mat2("ffd05a", "dc9c34", "8e5538", "5a3028", "fff0b0", "ffb050", hard=0, line=0.0, hiw=0.0)
STALK = mat2("d8a648", "b67f34", "6a4438", "3a2430", "ffe9a8", "e0a050", hard=0, line=0.0, hiw=0.0)
LAWN = mat2("92e07a", "4fb868", "20685c", "0f3c40", "e8ffc4", "4fd0a0", hiw=0.4)
LAWN2 = mat2("7bd070", "3fa25c", "1b5a52", "0f3c38", "d8ffb0", "4fc090", hard=0, line=0.0)
CONC = mat2("c3cce2", "98a5c8", "48578a", "1c2a55", "f0f5ff", "6f8ac8", tex=1, hiw=0.4)
BARN = mat2("f0604c", "cc3a42", "701f3c", "3c1026", "ffb89a", "ff7a5a", tex=1)
BARNR = mat2("7f8fc0", "566596", "26325e", "10183a", "dbe6ff", "5a78c0")
BARNW = mat2("ffffff", "f3ecf0", "9f9cc4", "3c3a66", "ffffff", "ffc8b0")
HAYL = mat2("ffd878", "e6a944", "8e5a3c", "4a2a24", "fff2b8", "ffb050", hard=0, hiw=0.4)
SILO = mat2("e2ecff", "aebedf", "50639c", "1b2a58", "ffffff", "86a8e8", hard=0, hiw=0.6)
SILOB = mat2("6f8ed0", "4f6cb0", "22356e", "101c44", "cfe0ff", "5f8ae0")
COWW = mat2("ffffff", "f2eef4", "9a9ac8", "2c2c50", "ffffff", "ffc8b0")
COWB = mat2("4a4c68", "2c2d48", "15162c", "0a0a1c", "9fb0e0", "4a5a98")
COWP = mat2("ffb6a8", "f08e88", "9c4c66", "5a2440", "ffe0d8", "ff9a90")
GATE = mat2("6fa06a", "47785a", "1f4248", "0c2430", "cfeeb0", "4f98a0", tex=1)
STARR = mat2("ff5a4e", "e8323f", "8e1c38", "560f25", "ffc0a8", "ff6a5a")
RUST = mat2("d08a58", "a05c3c", "50303c", "28161f", "ffd0a0", "c0704c")
NUMB = mat2("ffffff", "fff6e8", "a596b8", "24346e", "ffffff", "ffc8a0", tex=1)
POLE = mat2("dfe8fb", "aebbdc", "4d5e94", "1a2650", "ffffff", "86a8e8", hard=0)
TREEG = mat2("6fd07a", "3fa25c", "1d5c4c", "0f3c38", "c8ffb0", "4fc090", hiw=0.5)
TRUNK = mat2("a8714c", "7f4f3a", "3e2434", "20121e", "e8b890", "a86a50")
BIRD = mat2("ffffff", "ffffff", "9fb0dc", "24346e", "ffffff", "ffffff", line=0)


# ------------------------------------------------------------ рисунки
def soil(c, w, s):
    """Срез земли: дёрн, слои, камни — и крышки бочек, если смотреть внимательно."""
    q = rnd(40 + s)
    h = TH
    c.drawRect(skia.Rect.MakeWH(w, h), pt("8a5c3e"))
    for y, col in ((0.18, "a06c44"), (0.62, "7a4c3a"), (1.02, "5e3a3c")):
        P = [(x, y + 0.05 * sin(x * 1.9 + s) + 0.04 * sin(x * 4.3 + y * 9)) for x in np.linspace(-0.2, w + 0.2, 60)]
        c.drawPath(poly(P + [(w + 1, h + 1), (-1, h + 1)]), pt(col))
    for _ in range(int(w * 7)):
        x, y, r = q.uniform(0, w), q.uniform(0.3, h), q.uniform(0.02, 0.07)
        c.drawPath(ell(x, y, r * 1.5, r), pt("c89a74" if q.random() < 0.5 else "3e2632", 0.8))
    for _ in range(int(w * 1.3)):  # корешки
        x = q.uniform(0, w)
        c.drawPath(kit.curve([(x, 0.05), (x + q.uniform(-0.1, 0.1), 0.25), (x + q.uniform(-0.25, 0.25), 0.5)]), pt("d8b080", 0.7, 0.025))
    for i, x in enumerate(np.linspace(0.16, 0.84, max(2, int(w / 3.2))) * w + q.uniform(-0.3, 0.3, max(2, int(w / 3.2)))):
        y, r = 0.98 + 0.12 * (i % 2), 0.36
        col = ("b89a3c", "7f8f52", "a8623c")[(i + s) % 3]
        c.drawCircle(x, y, r + 0.05, pt("2c1a26"))
        c.drawCircle(x, y, r, pt(col))
        c.drawCircle(x, y, r - 0.07, pt(cmix(col, "2c1a26", 0.35), 1, 0.045))
        c.drawCircle(x + 0.13, y - 0.12, 0.055, pt("2c1a26"))
        c.drawPath(ell(x - 0.1, y + 0.14, 0.14, 0.07), pt("70402e", 0.8))
        c.drawPath(poly([(x - r - 0.1, y - 0.12), (x + r + 0.1, y - 0.2), (x + r + 0.1, y - r - 0.1), (x - r - 0.1, y - r - 0.1)]), pt("7a4c3a", 0.96))
    c.drawRect(skia.Rect.MakeWH(w, 0.10), pt(("d89c3c", "57b85e", "6f7fae")[s]))


def planks(c):
    """Стена сарая 4.6 на 3.4."""
    c.drawRect(skia.Rect.MakeWH(4.6, 3.6), pt(sh=lin(0, 0, 0, 3.6, ["e24a46", "c4333f"])))
    for i in range(18):
        c.drawLine(i * 0.27, 0, i * 0.27, 3.6, pt("701f3c", 0.55, 0.028))
        c.drawLine(i * 0.27 + 0.03, 0, i * 0.27 + 0.03, 3.6, pt("ff9a80", 0.35, 0.018))


def gatel(c):
    """Створка ворот 1.95 на 2.5: зелёная жесть, ржавчина."""
    c.drawRect(skia.Rect.MakeWH(1.95, 2.5), pt(sh=lin(0, 0, 0, 2.5, ["5c9468", "3d6c56"])))
    c.drawRect(skia.Rect.MakeXYWH(0.09, 0.09, 1.77, 2.32), pt("24484a", 1, 0.05))
    c.drawLine(0.1, 0.62, 1.85, 0.62, pt("24484a", 0.8, 0.045))
    c.drawLine(0.1, 1.92, 1.85, 1.92, pt("24484a", 0.8, 0.045))
    q = rnd(9)
    for _ in range(16):
        x, y = q.uniform(0.1, 1.85), q.uniform(1.9, 2.5)
        c.drawPath(ell(x, y, q.uniform(0.03, 0.15), q.uniform(0.02, 0.07)), pt("9a5a3c", 0.85))
    for x in (0.35, 1.2, 1.6):
        c.drawLine(x, 0.62, x + 0.02, 0.62 + q.uniform(0.2, 0.6), pt("9a5a3c", 0.7, 0.03))


def slabs(c):
    """Бетонные плиты двора 8.8 на 12.8: швы, трещины, трава."""
    c.drawRect(skia.Rect.MakeWH(8.8, 12.8), pt("98a5c8"))
    q = rnd(12)
    for i in range(5):
        for j in range(7):
            c.drawRect(skia.Rect.MakeXYWH(i * 1.76, j * 1.83, 1.72, 1.79), pt(("a2aed0", "8f9cc2", "9aa7ca")[(i * 3 + j) % 3]))
    for i in range(6):
        c.drawLine(i * 1.76 - 0.02, 0, i * 1.76 - 0.02, 12.8, pt("46568c", 1, 0.05))
    for j in range(8):
        c.drawLine(0, j * 1.83 - 0.02, 8.8, j * 1.83 - 0.02, pt("46568c", 1, 0.05))
    for _ in range(11):
        x, y = q.uniform(0.4, 8.4), q.uniform(0.4, 12.4)
        P = [(x, y)]
        for _ in range(5):
            x, y = x + q.uniform(-0.45, 0.45), y + q.uniform(-0.1, 0.5)
            P.append((x, y))
        c.drawPath(poly(P, False), pt("3c4a7e", 0.9, 0.04))
    for _ in range(70):
        i, y = q.integers(0, 6), q.uniform(0, 12.8)
        x = i * 1.76 - 0.02 + q.uniform(-0.05, 0.05)
        for a in (-0.09, 0, 0.09):
            c.drawLine(x, y, x + a, y - q.uniform(0.10, 0.22), pt("5fae7a", 1, 0.03))


def numb(n):
    def f(c):
        c.drawCircle(1, 1, 1.0, pt("24428c"))
        c.drawCircle(1, 1, 0.86, pt("ffffff"))
        lab(c, str(n), 1, 1, 1.05, BLACK(), pt("e2313c"))

    return f


def sign(c):
    c.drawRect(skia.Rect.MakeWH(4.2, 0.78), pt("d8323c"))
    c.drawRect(skia.Rect.MakeXYWH(0.05, 0.05, 4.1, 0.68), pt("ffe9c8", 1, 0.03))
    lab(c, "ВОЙСКОВАЯ ЧАСТЬ", 2.1, 0.39, 0.33 * min(1, 3.8 / lwid("ВОЙСКОВАЯ ЧАСТЬ", 0.33, kit.RUSSO())), kit.RUSSO(), pt("fff6e6"))


def blueprint(n=4000, w=80.0):
    """Земля — тот же чертёж, что на договоре."""
    k = n / w
    a = np.zeros((n, n, 4), "u1")
    s = skia.Surface(a, colorType=skia.kRGBA_8888_ColorType)
    c = s.getCanvas()
    c.scale(k, k)
    c.drawRect(skia.Rect.MakeWH(w, w), pt("2348a4"))
    c.translate(w / 2, w / 2)
    st = 17.2 * 2 / 26
    for i in range(-32, 33):
        x = i * st
        p = lambda q: pt("7fa4f0", 0.42 if i % 2 else 0.75, 0.05 if i % 2 else 0.075)
        c.drawLine(x, -w, x, w, p(0))
        c.drawLine(-w, x, w, x, p(0))
    for x, d in zip(PX, PWD):  # очерк участков, размеры, стрелки
        r = skia.Rect.MakeXYWH(x - d / 2 - 0.45, -PY - PD / 2 - 0.45, d + 0.9, PD + 0.9)
        c.drawRect(r, pt("173478", 0.75))
        c.drawRect(r, pt("ffffff", 0.95, 0.12))
        y = -PY + PD / 2 + 1.25
        c.drawLine(x - d / 2, y, x + d / 2, y, pt("cfe0ff", 0.9, 0.06))
        for sx in (-1, 1):
            c.drawLine(x + sx * d / 2, y - 0.3, x + sx * d / 2, y + 0.3, pt("cfe0ff", 0.9, 0.06))
            c.drawPath(poly([(x + sx * d / 2, y), (x + sx * (d / 2 - 0.5), y - 0.16), (x + sx * (d / 2 - 0.5), y + 0.16)]), pt("cfe0ff", 0.9))
        lab(c, "120 м", x, y + 0.62, 0.46, kit.SANS(True), pt("cfe0ff", 0.9))
    s.flushAndSubmit()
    return a[..., :3].copy(), (-w / 2, w / 2, k)


def daysky():
    """Небо чертежа: синее, к горизонту светлее, плоские облака."""
    w, h, k = 5400, 1350, 15.0
    a = np.zeros((h, w, 4), "u1")
    s = skia.Surface(a, colorType=skia.kRGBA_8888_ColorType)
    c = s.getCanvas()
    Y = lambda el: (80 - el) * k
    c.drawRect(skia.Rect.MakeWH(w, h), pt(sh=lin(0, Y(70), 0, Y(0), ["16327c", "2552b4", "4b86dc", "a6d0f8", "7eb0f0"], [0, 0.40, 0.72, 0.93, 1])))
    q = rnd(18)
    for i in range(26):
        x, y, L = i * w / 26 + q.uniform(-60, 60), Y(q.uniform(7, 34)), q.uniform(120, 330)
        for dx, dy, l in ((0, 0, 1), (0.22, -0.55, 0.55), (-0.2, 0.5, 0.62)):
            c.drawPath(rr(x + dx * L - L * l / 2, y + dy * 30 - 13, L * l, 26, 13), pt("ffffff", 0.42))
    c.drawRect(skia.Rect.MakeLTRB(0, Y(0.25), w, h), pt("7eb0f0"))
    s.flushAndSubmit()
    return a[..., :3].copy(), (180.0, 80.0, k)


# ------------------------------------------------------------ сетки
def slab(tx, i, top, uv=None):
    """Кусок земли: верх и четыре среза."""
    g = Geo()
    w, d, h = PWD[i], PD, TH
    x, y = w / 2, d / 2
    P = [(-x, -y), (x, -y), (x, y), (-x, y)]
    g.face([(a, b, h) for a, b in P], top, uv)
    for j, L in enumerate((w, d, w, d)):
        a, b = P[j], P[(j + 1) % 4]
        n = "soilw" if L == w else "soild"
        g.face([(*a, 0), (*b, 0), (*b, h), (*a, h)], SOIL, tx.uv(f"{n}{i}", (0, TH), (L, TH), (L, 0), (0, 0)))
    return g


def wheat():
    """Колосья рядами; W — насколько точку качает ветер."""
    q = rnd(6)
    V, T, G, W_, n = [], [], [], [], 0
    w, d = PWD[0] - 0.35, PD - 0.35
    for iy in range(46):
        for ix in range(30):
            x, y = -w / 2 + (ix + q.uniform(0.2, 0.8)) * w / 30, -d / 2 + (iy + q.uniform(0.2, 0.8)) * d / 46
            r = math.hypot((x - 1.4) / 1.3, (y - 3.4) / 1.0)
            if r < 0.9 or math.hypot(x + 2.6, y - 0.6) < 0.95:
                continue
            h = q.uniform(0.62, 0.98) * (0.55 + 0.45 * min(1, abs(y + d / 2) / 1.2))
            a = q.uniform(0, 3.14)
            dx, dy = cos(a) * 0.035, sin(a) * 0.035
            lx, ly = q.uniform(-0.10, 0.10), q.uniform(-0.10, 0.10)
            z = Z0
            b = [(x - dx, y - dy, z), (x + dx, y + dy, z), (x + lx * 0.7, y + ly * 0.7, z + h * 0.72)]
            e = 0.062
            t = (x + lx, y + ly, z + h + 0.12)
            mx, my, mz = x + lx * 0.8, y + ly * 0.8, z + h * 0.78
            k = [(x + lx * 0.7, y + ly * 0.7, z + h * 0.62), (mx - e, my, mz), (mx, my - e, mz), (mx + e, my, mz), (mx, my + e, mz), t]
            V += b + k
            W_ += [0, 0, 0.7] + [0.6, 0.8, 0.8, 0.8, 0.8, 1.1]
            T += [(n, n + 1, n + 2)] + [(n + 3, n + 3 + j, n + 4 + j % 4) for j in range(1, 5)] + [(n + 8, n + 4 + j % 4, n + 3 + j) for j in range(1, 5)]
            G += [STALK] + [WHEAT if (ix + iy) % 3 else WHEATD] * 8
            n += 9
    V, T = np.array(V, "f8"), np.array(T, "i4")
    f = np.cross(V[T[:, 1]] - V[T[:, 0]], V[T[:, 2]] - V[T[:, 0]])
    N = np.zeros_like(V)
    for i in range(3):
        np.add.at(N, T[:, i], f)
    N[:, 2] += 1e-3
    return dict(V=V, N=N, U=np.full((len(V), 2), -1.0), T=T, G=np.array(G), O=np.ones(len(T)), W=np.array(W_))


def bale(g, x, y, z, r, L, a):
    M = T_(x, y, z + r) @ R_("z", a) @ R_("y", 90)
    g.lathe([(0, -L / 2), (r * 0.45, -L / 2), (r * 0.45, -L / 2 - 0.03), (r * 0.72, -L / 2 - 0.03), (r * 0.72, -L / 2), (r * 0.94, -L / 2), (r, -L / 2 + 0.06), (r, L / 2 - 0.06), (r * 0.94, L / 2), (r * 0.72, L / 2), (r * 0.72, L / 2 + 0.03), (r * 0.45, L / 2 + 0.03), (r * 0.45, L / 2), (0, L / 2)], HAYL, M, 26)
    for k in (-0.25, 0.25):
        g.lathe([(r + 0.012, k * L - 0.03), (r + 0.012, k * L + 0.03)], STALK, M, 26)


def tree(g, x, y, z, h, s=0):
    q = rnd(70 + s)
    g.lathe([(0.10 * h / 3, 0), (0.075 * h / 3, h * 0.45)], TRUNK, T_(x, y, z), 7)
    for i, (dx, dy, dz, r) in enumerate(((0, 0, 0.66, 0.30), (0.17, 0.05, 0.50, 0.21), (-0.17, -0.06, 0.53, 0.22), (0.02, -0.12, 0.84, 0.19))):
        n = 7
        a0 = q.uniform(0, 1)
        P = [(0, -r * h * 0.92)] + [(r * h * cos(t), r * h * 0.92 * sin(t)) for t in (-0.75, 0.0, 0.7)] + [(0, r * h * 0.92)]
        g.lathe(P, TREEG, T_(x + dx * h, y + dy * h, z + dz * h) @ R_("z", a0 * 50), n, 10)


def cow():
    """Корова мордой в −x, стоит в нуле."""
    g = Geo()
    g.box((0.05, 0, 0.98), (1.55, 0.72, 0.74), COWW, ch=0.17)
    for x in (-0.50, 0.62):
        for y in (-0.22, 0.22):
            g.box((x, y, 0.34), (0.19, 0.18, 0.68), COWW, ch=0.03)
            g.box((x, y, 0.05), (0.22, 0.21, 0.11), COWB, ch=0.02)
    g.box((0.44, 0, 0.60), (0.36, 0.34, 0.16), COWP, ch=0.05)
    for sy in (-1, 1):  # пятна
        for P in ([(-0.35, 1.22), (0.12, 1.28), (0.20, 0.96), (-0.08, 0.80), (-0.40, 0.92)], [(0.42, 1.18), (0.74, 1.12), (0.72, 0.78), (0.46, 0.86)]):
            g.face([(a, sy * 0.366, b) for a, b in P], COWB)
    g.face([(-0.28, -0.18, 1.356), (0.18, -0.22, 1.356), (0.26, 0.10, 1.356), (-0.10, 0.18, 1.356)], COWB)
    t = np.linspace(0, 1, 9)
    g.tube(np.stack([0.84 + 0.10 * t, 0.05 * np.sin(t * 5), 1.24 - 0.70 * t], 1), 0.030, COWW, 6)
    g.lathe([(0, -0.09), (0.06, 0), (0, 0.10)], COWB, T_(0.94, -0.04, 0.52), 7)
    return g.done()


def cowhead():
    """Голова отдельно, чтобы кивала. Шея в нуле."""
    g = Geo()
    M = R_("y", 24)
    g.box((-0.16, 0, 0.02), (0.46, 0.40, 0.44), COWW, M, 0.10)
    g.box((-0.52, 0, 0.0), (0.50, 0.38, 0.38), COWB, M, 0.08)
    g.box((-0.80, 0, -0.05), (0.20, 0.40, 0.28), COWP, M, 0.06)
    g.face([(-0.72, -0.07, 0.196), (-0.30, -0.09, 0.196), (-0.30, 0.09, 0.196), (-0.72, 0.07, 0.196)], COWW, M=M)
    for s in (-1, 1):
        g.box((-0.45, s * 0.20, 0.07), (0.09, 0.03, 0.11), COWW, M)
        g.box((-0.46, s * 0.216, 0.06), (0.05, 0.02, 0.07), COWB, M)
        g.box((-0.27, s * 0.32, 0.12), (0.09, 0.26, 0.13), COWB, M, 0.03)
        g.lathe([(0.045, 0), (0.035, 0.12), (0, 0.24)], HAYL, M @ T_(-0.28, s * 0.13, 0.16) @ R_("x", -s * 28), 7)
        g.box((-0.905, s * 0.08, -0.02), (0.02, 0.06, 0.07), COWB, M)
    return g.done()


def farm(tx):
    g = slab(tx, 1, LAWN)
    z = Z0
    q = rnd(3)
    for _ in range(150):  # травинки
        x, y = q.uniform(-4.5, 4.5), q.uniform(-6.1, 6.1)
        for a in (-0.06, 0, 0.06):
            g.face([(x + a - 0.02, y, z), (x + a + 0.02, y, z), (x + a * 2.2, y, z + q.uniform(0.12, 0.24))], LAWN2)
    # сарай
    bx, by, w, d = -0.95, 3.1, 4.6, 4.2
    P = [(-w / 2, 0), (w / 2, 0), (w / 2, 2.15), (1.55, 3.35), (0, 4.0), (-1.55, 3.35), (-w / 2, 2.15)]
    uv = lambda L: tx.uv("planks", *[(a + 2.3, 3.6 - min(b, 3.55)) for a, b in L])
    M = T_(bx, by, z)
    for sy in (-1, 1):
        L = P if sy < 0 else P
        g.face([(a, sy * d / 2, b) for a, b in L], BARN, uv(L), M)
    for sx in (-1, 1):
        g.face([(sx * w / 2, -d / 2, 0), (sx * w / 2, d / 2, 0), (sx * w / 2, d / 2, 2.15), (sx * w / 2, -d / 2, 2.15)], BARN, tx.uv("planks", (0, 3.6), (4.2, 3.6), (4.2, 1.45), (0, 1.45)), M)
    R = [(-w / 2 - 0.32, 1.92), (-1.62, 3.44), (0, 4.14), (1.62, 3.44), (w / 2 + 0.32, 1.92)]
    for a, b in zip(R, R[1:]):  # крыша с толщиной
        n = un(np.array([-(b[1] - a[1]), b[0] - a[0]]))
        e = d / 2 + 0.34
        A = [(a[0], a[1]), (b[0], b[1]), (b[0] + n[0] * 0.16, b[1] + n[1] * 0.16), (a[0] + n[0] * 0.16, a[1] + n[1] * 0.16)]
        g.prism(A, -e, e, BARNR, M)
        for i in range(1, 9):
            t = -e + i * 2 * e / 9
            g.prism([(A[3][0], A[3][1]), (A[2][0], A[2][1]), (A[2][0] + n[0] * 0.05, A[2][1] + n[1] * 0.05), (A[3][0] + n[0] * 0.05, A[3][1] + n[1] * 0.05)], t - 0.03, t + 0.03, BARNR, M)
    yf = -d / 2
    for a, b in zip(R, R[1:]):  # белая кромка фронтона
        v = un(np.subtract(b, a))
        n = np.array([-v[1], v[0]])
        L = np.linalg.norm(np.subtract(b, a))
        g.box((L / 2, 0, -0.06), (L, 0.06, 0.16), BARNW, M @ fr((a[0], yf - 0.35, a[1]), (v[0], 0, v[1]), (0, 1, 0), (n[0], 0, n[1])))
    for sx in (-1, 1):  # двери с крестами
        x0 = sx * 0.78
        g.box((x0, yf - 0.05, 0.98), (1.50, 0.07, 1.96), BARN, M)
        for c_, s_ in (((x0, yf - 0.10, 0.06), (1.50, 0.06, 0.12)), ((x0, yf - 0.10, 1.90), (1.50, 0.06, 0.12)), ((x0 - 0.69, yf - 0.10, 0.98), (0.12, 0.06, 1.96)), ((x0 + 0.69, yf - 0.10, 0.98), (0.12, 0.06, 1.96)), ((x0, yf - 0.10, 0.98), (1.50, 0.06, 0.12))):
            g.box(c_, s_, BARNW, M)
        for zc in (0.52, 1.44):
            for s in (-1, 1):
                g.box((0, 0, 0), (1.52, 0.05, 0.10), BARNW, M @ T_(x0, yf - 0.10, zc) @ R_("y", s * 31))
    g.box((0, yf - 0.04, 2.95), (0.95, 0.08, 0.85), COWB, M)
    for c_, s_ in (((0, yf - 0.09, 2.52), (1.12, 0.07, 0.10)), ((0, yf - 0.09, 3.38), (1.12, 0.07, 0.10)), ((-0.51, yf - 0.09, 2.95), (0.10, 0.07, 0.95)), ((0.51, yf - 0.09, 2.95), (0.10, 0.07, 0.95))):
        g.box(c_, s_, BARNW, M)
    g.box((0.02, yf - 0.10, 2.70), (0.74, 0.22, 0.32), HAYL, M, 0.06)
    # силосная башня
    M = T_(2.75, 3.6, z)
    g.lathe([(1.05, 0), (1.05, 4.7), (0.98, 4.95), (0.72, 5.35), (0.36, 5.62), (0, 5.72)], SILO, M, 30, 40)
    for i in range(6):
        g.lathe([(1.05, 0.55 + i * 0.75), (1.09, 0.58 + i * 0.75), (1.09, 0.66 + i * 0.75), (1.05, 0.69 + i * 0.75)], SILOB, M, 30)
    for i in range(11):
        g.box((-0.55, -0.99, 0.4 + i * 0.42), (0.34, 0.05, 0.05), SILOB, M)
    for s in (-1, 1):
        g.box((-0.55 + s * 0.18, -0.97, 2.4), (0.05, 0.05, 4.6), SILOB, M)
    # забор, поилка, рулон
    for sx in (-1, 1):
        for i in range(8):
            y = -5.9 + i * 1.25
            g.box((sx * 4.55, y, z + 0.42), (0.13, 0.13, 0.84), BARNW, ch=0.02)
        for h in (0.34, 0.66):
            g.box((sx * 4.55, -1.52, z + h), (0.06, 8.9, 0.10), BARNW)
    bale(g, 3.0, 0.7, z, 0.62, 0.95, 24)
    g.box((-3.35, -0.3, z + 0.22), (1.5, 0.62, 0.42), SILOB, ch=0.05)
    g.box((-3.35, -0.3, z + 0.40), (1.30, 0.44, 0.10), SILO)
    return g.done()


def field(tx):
    g = slab(tx, 0, WHEATG)
    z = Z0
    bale(g, 1.4, 3.4, z, 0.92, 1.35, -28)
    bale(g, -2.6, 0.6, z, 0.80, 1.2, 40)
    for i, (x, y, h) in enumerate(((-3.6, 5.6, 3.3), (-2.0, 5.9, 2.7), (3.5, 5.7, 3.6), (2.1, 6.0, 2.6), (0.2, 5.95, 2.9))):
        tree(g, x, y, z, h, i)
    return g.done()


def tower(g, x, y, z, top=4.3):
    """Караульная вышка."""
    c = [(-1, -1), (1, -1), (1, 1), (-1, 1)]
    leg = lambda h: 0.88 - 0.07 * h
    M = T_(x, y, z)
    for a, b in c:
        g.loft([(a * leg(0) + u * 0.08, b * leg(0) + v * 0.08, 0) for u, v in c], [(a * leg(top) + u * 0.07, b * leg(top) + v * 0.07, top) for u, v in c], Bs.TOWER, M=M)
    for i in range(3):
        z0, z1 = 0.1 + i * 1.36, 0.1 + (i + 1) * 1.36
        for k in range(4):
            (a, b), (d, e) = c[k], c[(k + 1) % 4]
            u, v = leg(z0), leg(z1)
            for p, r in (((a * u, b * u, z0), (d * v, e * v, z1)), ((d * u, e * u, z0), (a * v, b * v, z1))):
                g.tube([p, r], 0.04, Bs.TOWER, 5, M)
    g.box((0, 0, top + 0.06), (2.2, 2.2, 0.12), Bs.TOWER, M)
    for sx, sy, lx, ly in ((0, -1, 2.1, 0.07), (0, 1, 2.1, 0.07), (-1, 0, 0.07, 2.1), (1, 0, 0.07, 2.1)):
        g.box((sx * 1.03, sy * 1.03, top + 0.46), (lx, ly, 0.68), Bs.ROOFB, M)
        g.box((sx * 0.78, sy * 0.78, top + 1.12), (lx * 0.72, ly * 0.72, 0.66), Bs.WIN, M)
    for a, b in c:
        g.box((a * 0.94, b * 0.94, top + 1.1), (0.10, 0.10, 1.35), Bs.TOWER, M)
    g.loft([(a * 1.42, b * 1.42, top + 1.72) for a, b in c], [(a * 0.25, b * 0.25, top + 2.4) for a, b in c], Bs.ROOFB, True, True, M)


def army(tx):
    w, d = PWD[2], PD
    g = slab(tx, 2, CONC, tx.uv("slabs", (0, d), (w, d), (w, 0), (0, 0)))
    z = Z0
    yw = 1.2
    M0 = T_(0, 0, z)
    g.M = M0
    for x0, x1 in ((-4.3, -2.25), (2.25, 4.3)):
        Bs.fence(g, (x0, yw), (x1, yw), 2.1)
    Bs.fence(g, (-4.28, yw), (-4.28, 6.2), 2.1)
    Bs.fence(g, (4.28, yw), (4.28, 6.2), 2.1)
    g.M = np.eye(4)
    for sx in (-1, 1):  # столбы и створки; правая чуть приоткрыта
        g.box((sx * 2.18, yw, z + 1.45), (0.46, 0.52, 2.9), Bs.CON, ch=0.05)
        g.box((sx * 2.18, yw, z + 2.98), (0.62, 0.68, 0.16), Bs.CON, ch=0.04)
        M = T_(sx * 1.95, yw - 0.05, z + 0.12) @ R_("z", -sx * (4 if sx < 0 else 17))
        x = -sx
        P = [(0, 0), (x * 1.95, 0), (x * 1.95, 2.5), (0, 2.5)]
        uv = tx.uv("gate", *[((a if x > 0 else 1.95 + a), 2.5 - b) for a, b in P])
        for y in (-0.05, 0.05):
            g.face([(a, y, b) for a, b in P], GATE, uv, M)
        for a, b in ((0, 0.02), (0, 2.48)):
            g.box((x * 0.975, 0, b), (1.95, 0.12, 0.10), GATE, M)
        for a in (0.03, 1.92):
            g.box((x * a, 0, 1.25), (0.09, 0.12, 2.5), GATE, M)
        g.star(0.62, STARR, M @ fr((x * 0.975, -0.07, 1.27), (1, 0, 0), (0, 0, 1), (0, -1, 0)))
    # вывеска над воротами
    for sx in (-1, 1):
        g.box((sx * 1.9, yw, z + 3.35), (0.09, 0.09, 0.7), STEEL)
    g.box((0, yw, z + 3.86), (4.36, 0.12, 0.92), RUST, ch=0.03)
    quad(g, (-2.1, yw - 0.075, z + 3.47), (1, 0, 0), (0, 0, 1), 4.2, 0.78, SIGNW, tx.full("vch"))
    # будка в полоску
    M = T_(-3.35, -0.35, z)
    for i in range(7):
        g.box((0, 0, 0.17 + i * 0.32), (1.05, 1.0, 0.32), BARNW if i % 2 else STARR, M)
    g.box((0.02, -0.51, 1.15), (0.56, 0.05, 1.85), COWB, M)
    g.loft([(a * 0.68, b * 0.66, 2.25) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))], [(a * 0.08, b * 0.08, 2.9) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))], Bs.ROOFB, True, True, M)
    # шлагбаум поднят
    M = T_(2.9, -0.5, z)
    g.box((0, 0, 0.5), (0.34, 0.34, 1.0), YEL, M, 0.04)
    B_ = M @ T_(0, -0.22, 0.92) @ R_("y", -62)
    for i in range(8):
        g.box((0, 0, 0.25 + i * 0.46), (0.11, 0.13, 0.46), STARR if i % 2 else BARNW, B_)
    # казарма и вышка за забором
    g.box((1.1, 4.5, z + 1.15), (5.2, 2.2, 2.3), Bs.TOWER)
    g.loft([(-1.7, 3.2, z + 2.3), (3.9, 3.2, z + 2.3), (3.9, 5.8, z + 2.3), (-1.7, 5.8, z + 2.3)], [(-1.5, 4.4, z + 3.3), (3.7, 4.4, z + 3.3), (3.7, 4.6, z + 3.3), (-1.5, 4.6, z + 3.3)], Bs.ROOFB, True, True)
    for i in range(5):
        g.box((-0.9 + i * 1.0, 3.38, z + 1.55), (0.5, 0.06, 0.72), Bs.WIN if i != 2 else COWB)
    tower(g, -2.7, 4.3, z)
    # трава сквозь плиты
    q = rnd(33)
    for _ in range(26):
        x, y = q.uniform(-4.2, 4.2), q.uniform(-6.2, 0.6)
        for a in (-0.1, -0.03, 0.05, 0.1):
            g.face([(x + a - 0.025, y, z), (x + a + 0.025, y, z), (x + a * 2, y + 0.03, z + q.uniform(0.16, 0.4))], LAWN2)
    return g.done()


SIGNW = mat2("ffffff", "fff6e6", "9a88b0", "3a2448", "ffffff", "ffffff", tex=1, hiw=0.3, line=0)


def flag(tx, i):
    """Круглая табличка с номером на столбике, лицом в −y."""
    g = Geo()
    g.lathe([(0.075, 0), (0.075, 2.3), (0, 2.3)], POLE, None, 10)
    M = T_(0, -0.09, 2.6) @ R_("x", 90)
    g.lathe([(0, -0.10), (0.84, -0.10), (0.90, -0.05), (0.90, 0.05), (0.84, 0.07)], POLE, M, 36)
    a = np.arange(36) / 36 * 2 * pi
    g.face([(0.86 * cos(t), -0.165, 2.6 + 0.86 * sin(t)) for t in a], NUMB, tx.uv(f"num{i}", *[(1 + 0.98 * cos(t), 1 - 0.98 * sin(t)) for t in a]))
    return g.done()


_L = {}


def init():
    if _L:
        return _L
    tx = Tex(4096, 4096)
    # фасад, стены, крыша домика — из прошлой пробы, на те же места листа
    old = Bs.atlas()
    for i, (w, d) in enumerate(zip(PWD, (PD,) * 3)):
        tx.add(f"soilw{i}", w, TH, lambda c, w=w, i=i: soil(c, w, i), 100)
        tx.add(f"soild{i}", d, TH, lambda c, w=d, i=i: soil(c, w, i), 100)
    tx.add("planks", 4.6, 3.6, planks, 120)
    tx.add("gate", 1.95, 2.5, gatel, 150)
    tx.add("slabs", 8.8, 12.8, slabs, 80)
    tx.add("vch", 4.2, 0.78, sign, 170)
    for i in range(3):
        tx.add(f"num{i}", 2, 2, numb(i + 1), 170)
    a = tx.done()
    y0 = tx.y + tx.h + 4
    A = np.zeros((max(4096, y0 + 1600), 4096, 4), "u1")
    A[: a.shape[0]] = a
    A[y0 : y0 + 1600, :1700] = old[:1600, :1700]
    P = {}
    h = Bs.house3()
    h["U"] = np.where(h["U"] >= 0, h["U"] + [0, y0], -1.0)
    H = Bs.hand3()
    for a in ("V", "V2"):  # рукав длиннее: конец всегда за кадром
        v = H[a].copy()
        c0 = v[H["T"][H["G"] == CUFF]].reshape(-1, 3).mean(0)
        s_ = v[H["T"][H["G"] == SUIT]].reshape(-1, 3)
        ax = un(s_[np.argmax(((s_ - c0) ** 2).sum(1))] - c0)
        q = (v - c0) @ ax
        m = q > q.max() * 0.62
        v[m] += ax * (q[m] - q.max() * 0.62)[:, None] * 7.0
        H[a] = v
    P["house"], P["hand"] = h, H
    P["field"], P["farm"], P["army"], P["wheat"] = field(tx), farm(tx), army(tx), wheat()
    P["cow"], P["cowh"] = cow(), cowhead()
    P["flag"] = [flag(tx, i) for i in range(3)]
    gt, gp = blueprint()
    sk, skp = daysky()
    _L.update(P)
    _L["pl"] = Place(A, gt, gp, sk, skp, L=(-0.60, -0.55, 0.72), fog=(126, 176, 240, 34.0, 90.0, 1, 1), hgt=9.0, dark=0.52)
    _L["count"] = chain(["three", "three-two-1", "three-two-2", "three-two-3", "two", "two-one-1", "two-one-2", "two-one-3", "one", "one-zero-1", "one-zero-2", "one-zero-3", "zero"])
    g = _L["count"](0)
    k = (g["G"] == SKINM) | (g["G"] == NAILM)
    v = g["V"][np.unique(g["T"][k])]
    _L["hc"] = (v.min(0) + v.max(0)) / 2
    return _L


HS, PIN, HANDK = 0.80, 3.14, 33.5


def land(X, t, up=(1, 1, 1), ghost=False):
    """Участки: up — насколько вырос каждый (0..1, можно с перелётом)."""
    d = init()
    for i, n in enumerate(("field", "farm", "army")):
        k = up[i]
        if k <= 0.02:
            continue
        M = T_(PX[i], PY, 0) @ S_(min(1, 0.72 + 0.28 * k), min(1, 0.72 + 0.28 * k), k)
        X.add(d[n], M)
        if i == 0:
            w = d["wheat"]
            s = np.sin(w["V"][:, 0] * 0.9 + w["V"][:, 1] * 0.5 - t * 4.2) * 0.16 + np.sin(w["V"][:, 1] * 1.7 - t * 2.6) * 0.05 + 0.08
            V = w["V"].copy()
            V[:, 0] += s * w["W"]
            V[:, 2] -= abs(s) * w["W"] * 0.12
            X.add(w, M, V=V)
        if i == 1:
            for j, (x, y, a) in enumerate(((-2.0, -0.9, 14), (1.9, -1.6, 196), (3.1, -3.9, 160))):
                C_ = M @ T_(x, y, Z0) @ R_("z", a)
                X.add(d["cow"], C_)
                X.add(d["cowh"], C_ @ T_(-0.70, 0, 1.18) @ R_("y", -26 * (0.5 + 0.5 * sin(t * 1.7 + j * 2.1)) + 6) @ R_("z", 8 * sin(t * 1.1 + j)))
        X.add(d["flag"][i], M @ T_(-PWD[i] / 2 + 1.15, -PD / 2 + 0.75, Z0) @ R_("z", (8, -6, 5)[i]))


def hold(X, p, yaw=0.0, sw=0.0, go=0.0):
    """Домик в руке: p — низ домика; go — рука отпустила и уходит."""
    d = init()
    H0 = T_(*p) @ R_("z", yaw) @ S_(HS) @ T_(0, 0, PIN) @ R_("y", sw)
    X.add(d["house"], H0 @ T_(0, 0, -PIN))
    h = d["hand"]
    k = io_(go, 0, 0.35)
    q = in_(go, 0.2, 1, 1.8)
    M = T_(1.5 * q, -3.0 * q, 12 * q) @ H0 @ S_(HANDK)
    X.add(h, M, V=h["V"] * (1 - k) + h["V2"] * k, N=h["N"] * (1 - k) + h["N2"] * k)

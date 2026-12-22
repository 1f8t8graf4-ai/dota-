"""Внутри: заднее сиденье с сумкой, твой кабинет, кабинет шефа. Метры."""
from mixkit import *
import bag, river

CREAM = mat2("fff0da", "e0c8b0", "8a6f78", "2e2040", "ffffff", "b08aa0", hard=0, line=0.5, hiw=0.7)
CREAMD = mat2("ecd4be", "bea090", "6a5468", "241a38", "fff0e0", "94749a", hard=0, line=0.5, hiw=0.5)
DARKL = mat2("4a5690", "2c3464", "10163a", "060a20", "a8b8f0", "3a4a88", hard=0, line=0.5, hiw=0.7)
DARKP = mat2("33406f", "1f284e", "0c1230", "050818", "8f9fe0", "2c3868", hard=0, line=0.5, hiw=0.5)
STITCH = mat2("ffd890", "e0a85c", "8a5a4a", "3a2030", "fff0c8", "e0a85c", line=0, hiw=0)
SUITM = mat2("4a5c9c", "2a3668", "10183e", "060a20", "a8bcf4", "3a4c90", hard=0, line=0.6, hiw=0.6)
BUCK = lum("ff4a3c", 0.7)
PAPERT = mat2("fffaf0", "f0e6dc", "8a80a8", "2a2448", "ffffff", "c8c0e0", tex=1, line=0.7, hiw=0)
FLOORB = mat2("5a6cae", "2c3a74", "121a42", "060a20", "b8c8ff", "34468a", hard=0, line=0.4, hiw=0, ref=0.42)
CEIL = mat2("8296d4", "4a5a9c", "1c2658", "0a1030", "d8e4ff", "4a5ca0", line=0.4)
PANEL = lum("dff0ff", 1.0)
SCREEN = lum("8fd8ff", 0.7, tex=1)
DESKM = mat2("d8925c", "9c5c40", "3a1f38", "180c1c", "ffd8a8", "8a5a70", hard=0, line=0.5, ref=0.18)
WOODP = mat2("c87a4c", "8e4a34", "3c1c34", "1a0c1c", "ffcf98", "7a4a60", hard=0, line=0.5, hiw=0.6, ref=0.10)
PARQ = mat2("b86a48", "7c3c34", "331a34", "160a1a", "ffc898", "6a3c58", hard=0, line=0.35, hiw=0, ref=0.34)
CARPET = mat2("e04a50", "a82840", "481434", "1e0818", "ff9a8a", "7a2c50", line=0.4, hiw=0.3)
VELV = mat2("f04a50", "a81e3c", "42102e", "1c0616", "ffa08a", "7a1c44", hard=0, line=0.35, hiw=0.35)
GOLDT = mat2("ffe08a", "e0a043", "7a4632", "321a22", "fffbe0", "d89a4c", hard=0, line=0.5, hiw=0.9, ref=0.30)
_R3 = {}


def pillow(g, s, m, M, p=3.4, nu=28, nv=14):
    """Подушка: скруглённый со всех сторон брусок."""
    u, v = np.linspace(0, 2 * pi, nu + 1), np.linspace(-pi / 2, pi / 2, nv + 1)
    w = lambda x: np.sign(x) * np.abs(x) ** (2 / p)
    U, V = np.meshgrid(u, v, indexing="ij")
    X_, Y_, Z_ = w(np.cos(V)) * w(np.cos(U)), w(np.cos(V)) * w(np.sin(U)), w(np.sin(V))
    P = np.stack([X_ * s[0] / 2, Y_ * s[1] / 2, Z_ * s[2] / 2], -1)
    e = 2 - 2 / p
    n = lambda x: np.sign(x) * np.abs(x) ** e
    N = np.stack([n(np.cos(V)) * n(np.cos(U)) / s[0], n(np.cos(V)) * n(np.sin(U)) / s[1], n(np.sin(V)) / s[2]], -1)
    N /= np.maximum(np.linalg.norm(N, axis=-1, keepdims=True), 1e-9)
    return wheels.grid(g, P, N, m, None, M)


def quilt(g, f, w, h, m, s=0.115, amp=0.020, nu=112, nv=44, buttons=True):
    """Стёганая кожа по поверхности f(u, v) → (точка, нормаль); u ∈ ±w/2, v ∈ 0…h."""
    u, v = np.linspace(-w / 2, w / 2, nu + 1), np.linspace(0, h, nv + 1)
    U, V = np.meshgrid(u, v, indexing="ij")
    P, N = f(U, V)
    b = np.abs(np.sin(pi * (U + V) / s)) * np.abs(np.sin(pi * (U - V) / s))
    ed = np.clip(np.minimum(np.minimum(U + w / 2, w / 2 - U), np.minimum(V, h - V)) / 0.03, 0, 1) ** 0.5
    P = P + N * (amp * b**0.42 * ed + 0.018 * (ed - 1))[..., None]
    n = np.cross(np.gradient(P, axis=0), np.gradient(P, axis=1))
    n /= np.maximum(np.linalg.norm(n, axis=-1, keepdims=True), 1e-9)
    n = np.where((n * N).sum(-1, keepdims=True) < 0, -n, n)
    wheels.grid(g, P, n, m)
    if buttons:
        for i in range(-20, 21):
            for j in range(0, 20):
                x, y = i * s / 2, j * s / 2
                if (i + j) % 2 == 0 and abs(x) < w / 2 - 0.03 and 0.03 < y < h - 0.03:
                    a, c = f(np.array([[x]]), np.array([[y]]))
                    q = c[0, 0]
                    t = un(np.cross(q, [1, 0, 0.0]))
                    g.lathe([(0, 0.004), (0.004, 0.003), (0.0055, 0)], STITCH, fr(a[0, 0] + q * 0.002, un(np.cross(t, q)), t, q), 8)


def tag(c):
    c.drawPath(poly([(10, 0), (120, 0), (120, 70), (10, 70), (0, 58), (0, 12)]), pt("fff6e6"))
    c.drawPath(poly([(10, 0), (120, 0), (120, 70), (10, 70), (0, 58), (0, 12)]), pt("c8a07a", 1, 2.4))
    c.drawCircle(13, 35, 5, pt("8a5a4a"))
    text(c, "Вадим", 68, 47, 44, kit.HAND(), pt("2a3a9c"), 0.5)


def chart(c):
    c.drawRect(skia.Rect.MakeWH(64, 36), pt("16306c"))
    for i in range(5):
        c.drawRect(skia.Rect.MakeXYWH(3, 5 + i * 6, 58, 0.4), pt("4a7ac0"))
    c.drawPath(kit.curve([(4, 30), (16, 24), (26, 26), (40, 14), (60, 6)]), pt("ffe07a", 1, 2.2))
    for i in range(8):
        h = (6, 9, 8, 12, 14, 13, 18, 22)[i]
        c.drawRect(skia.Rect.MakeXYWH(6 + i * 7, 33 - h * 0.7, 4, h * 0.7), pt("7fd8ff", 0.55))


night.EXTRA.append(lambda tx: (tx.add("tag", 120, 70, tag, 2.2), tx.add("chart", 64, 36, chart, 5), tx.add("map", 54, 30.4, citymap, 5), bag.drawings(tx)))


# ------------------------------------------------------------ салон
def cabin():
    """Салон в разрезе: сзади диван с сумкой, впереди спинки кресел, руль, приборы, стойки. (0, 0) — середина машины на земле."""
    if "cab" in _R3:
        return _R3["cab"]
    g = Geo()
    seat = lambda U, V: (np.stack([U, -0.80 + V, 0.455 + 0.05 * V / 0.62 - 0.07 * np.clip((V - 0.50) / 0.12, 0, 1) ** 2], -1), np.broadcast_to(un([0, -0.08, 1.0]), (*U.shape, 3)))
    quilt(g, seat, 1.44, 0.62, CREAM, s=0.135, amp=0.030)
    g.box((0, -0.50, 0.24), (1.50, 0.66, 0.40), CREAMD, ch=0.02)
    g.box((0, 0.2, 0.10), (1.60, 2.6, 0.10), DARKP)
    for s in (-1, 1):
        g.box((s * 0.79, -0.20, 0.62), (0.10, 2.0, 0.62), DARKL, ch=0.03)
        pillow(g, (0.12, 0.62, 0.07), CREAMD, T_(s * 0.73, -0.45, 0.72))
        g.face([(s * 0.80, 0.95, 0.93), (s * 0.80, -1.4, 0.93), (s * 0.60, -1.2, 1.34), (s * 0.60, 0.42, 1.36)][:: -s], GLASSI)
        g.tube([(s * 0.81, 1.10, 0.92), (s * 0.81, -1.4, 0.93)], 0.024, CHRI, 6)
        g.tube([(s * 0.80, 1.16, 0.93), (s * 0.70, 0.78, 1.18), (s * 0.60, 0.42, 1.37)], 0.045, DARKP, 8)
        g.tube([(s * 0.60, 0.42, 1.37), (s * 0.62, -1.4, 1.36)], 0.04, DARKP, 8)
        g.tube([(s * 0.79, -0.02, 0.92), (s * 0.60, -0.10, 1.36)], 0.045, DARKP, 8)
    g.tube([(-0.62, 0.42, 1.37), (0, 0.46, 1.385), (0.62, 0.42, 1.37)], 0.045, DARKP, 8)
    g.face([(-0.62, 0.02, 1.40), (0.62, 0.02, 1.40), (0.62, 0.44, 1.39), (-0.62, 0.44, 1.39)][::-1], DARKP)
    # спинки, подголовник пассажира, тоннель
    for s in (-1, 1):
        M = T_(s * 0.43, 0.13, 0.70) @ R_("x", -10)
        pillow(g, (0.54, 0.17, 0.60), CREAMD, M)
        pillow(g, (0.40, 0.05, 0.44), DARKL, M @ T_(0, -0.075, -0.01))
    M = T_(0.43, 0.13, 0.70) @ R_("x", -10)
    pillow(g, (0.27, 0.11, 0.18), CREAMD, M @ T_(0, 0.02, 0.43))
    for q in (-0.05, 0.05):
        g.tube([(M @ np.array([q, 0.02, 0.27, 1.0]))[:3], (M @ np.array([q, 0.02, 0.38, 1.0]))[:3]], 0.008, CHRI, 6)
    pillow(g, (0.24, 1.0, 0.26), DARKL, T_(0, 0.42, 0.42), 4.5)
    # приборная доска, экран, руль
    pillow(g, (1.62, 0.44, 0.26), DARKL, T_(0, 1.02, 0.80), 4.5)
    pillow(g, (0.46, 0.20, 0.10), DARKP, T_(-0.42, 0.90, 0.93), 3)
    g.box((0.02, 0.785, 0.80), (0.30, 0.03, 0.19), DARKP, R_("x", 0), ch=0.01)
    quad(g, (-0.115, 0.768, 0.722), (1, 0, 0), (0, 0, 1), 0.27, 0.152, SCREEN, night.street()["tx"].full("map"))
    M = T_(-0.42, 0.66, 0.88) @ R_("x", 62)
    t = np.linspace(0, 2 * pi, 25)
    g.tube([(M @ np.array([0.185 * cos(q), 0.185 * sin(q), 0, 1.0]))[:3] for q in t], 0.017, DARKP, 8)
    for q in (0, 180, 270):
        g.tube([M[:3, 3], (M @ np.array([0.18 * cos(rad_(q)), 0.18 * sin(rad_(q)), 0, 1.0]))[:3]], 0.016, CHRI, 6)
    pillow(g, (0.12, 0.12, 0.05), DARKP, M)
    pillow(g, (0.25, 0.045, 0.075), DARKP, T_(0.02, 0.52, 1.27) @ R_("x", 8))
    _R3["cab"] = g.done()
    return _R3["cab"]


def seat_edge():
    """Верхний край спинки водителя: по нему срезан нарисованный человек."""
    x = np.linspace(-0.30, 0.30, 25)
    return np.stack([-0.43 + x, np.full(25, 0.03), 0.985 - 0.30 * np.clip(np.abs(x) / 0.29, 0, 1) ** 5], 1)


def citymap(c):
    c.drawRect(skia.Rect.MakeWH(54, 30.4), pt("123a5c"))
    for q in ([(-2, 24), (20, 20), (30, 8), (56, 4)], [(-2, 6), (56, 26)], [(12, -2), (20, 32)], [(40, -2), (36, 32)]):
        c.drawPath(kit.curve(q), pt("6fd0d8", 0.8, 1.1))
    c.drawPath(kit.curve([(14, 27), (17, 20.5), (24, 17), (30, 8), (40, 6)]), pt("ffd23c", 1, 1.8))
    c.drawCircle(14, 27, 2.0, pt("ffffff"))
    c.drawCircle(40, 6, 2.2, pt("ff5a4a"))


GLASSI = mat2("2a3c78", "1c2a58", "0e1638", "060a20", "a8c0ff", "2c4488", hard=0, line=0.4, hiw=0, ref=0.75)
CHRI = mat2("eef4ff", "a0b0dc", "36427a", "141c40", "ffffff", "8fa8e8", hard=0, line=0.4, hiw=0.7, ref=0.4)


def money(X, tx, k, M, digits=0.0, d3=None):
    """Сумка на сиденье; k — насколько расстёгнута."""
    k = round(k * 40) / 40
    X.add(bag.shell(k), M)
    if k > 0.05:
        X.add(bag.cash(tx, 72, 3, 0.055, 3, 3), M)
        for x, y, z, r in ((-0.10, -0.02, 0.170, 24), (0.09, 0.03, 0.170, -16), (0.01, -0.04, 0.184, 6)):
            X.add(bag.bundle(tx), M @ T_(x, y, z * k + 0.02 * (1 - k)) @ R_("z", r) @ R_("x", 4))


# ------------------------------------------------------------ твой кабинет
def mine():
    """Окно во всю стену смотрит вдоль +y; пол z = 0, стекло y = 0, x ±6."""
    if "mine" in _R3:
        return _R3["mine"]
    tx = night.street()["tx"]
    g = Geo()
    tiles(g, (-7, -12, 0), (1, 0, 0), (0, 1, 0), 14, 12, FLOORB, 14, 12)
    g.box((0, -6, 6.9), (14, 12, 0.3), CEIL)
    for i in range(4):
        g.box((-4.5 + i * 3, -4.0, 6.72), (1.5, 5.0, 0.08), PANEL)
    for i in range(8):
        x = -7 + i * 2.0
        g.box((x, 0.0, 3.4), (0.10, 0.22, 6.8), towers.STEEL)
    for z, h in ((0.12, 0.24), (3.55, 0.10), (6.6, 0.3)):
        g.box((0, 0.0, z), (14, 0.2, h), towers.STEEL)
    g.box((0, -0.05, 0.27), (14, 0.05, 0.03), towers.CYANL)
    for s in (-1, 1):
        g.box((s * 6.6, -6, 3.4), (0.3, 12, 6.8), CEIL)
    g.box((0, -12.2, 3.4), (14, 0.3, 6.8), CEIL)
    # стол, монитор, стопка дел
    M = T_(-1.45, -1.55, 0) @ R_("z", 14)
    g.box((0, 0, 0.74), (1.9, 0.82, 0.06), DESKM, M, ch=0.012)
    for s in (-1, 1):
        g.box((s * 0.88, 0, 0.36), (0.06, 0.74, 0.72), CHRI, M)
    g.box((-0.30, 0.10, 1.12), (0.78, 0.04, 0.47), DARKP, M, ch=0.012)
    quad(g, (-0.66, 0.075, 0.915), (1, 0, 0), (0, 0, 1), 0.72, 0.41, SCREEN, tx.full("chart"), M)
    g.box((-0.30, 0.13, 0.83), (0.06, 0.04, 0.16), CHRI, M)
    g.box((-0.30, 0.10, 0.775), (0.30, 0.20, 0.015), CHRI, M)
    q = rnd(3)
    for i in range(7):
        g.box((0.52 + q.uniform(-0.02, 0.02), 0.02, 0.785 + i * 0.034), (0.30, 0.23, 0.028), FOLD[i % 3], M @ T_(0, 0, 0), ch=0.004)
    _R3["mine"] = g.done()
    return _R3["mine"]


FOLD = [mat2("ff9a7a", "d8503c", "5a1c3c", "240a1c", "ffd0b8", "c05060"), mat2("fff4e0", "dccfd0", "5c5488", "241c40", "ffffff", "9a90c0"), mat2("7fd0c0", "3a9088", "173e58", "081a30", "d0fff0", "4a90a0")]


# ------------------------------------------------------------ кабинет шефа
def curtain(k, side):
    """Штора: k = 1 — раздвинута. Складки собираются."""
    k = round(k * 60) / 60
    q = ("cu", k, side)
    if q in _R3:
        return _R3[q]
    g = Geo()
    x0, w = side * 5.0, mix(5.02, 1.55, k)
    u, v = np.linspace(0, 1, 121), np.linspace(0, 1, 9)
    U, V = np.meshgrid(u, v, indexing="ij")
    A = mix(0.07, 0.17, k)
    P = np.stack([x0 - side * U * w, -0.55 + A * np.sin(U * 2 * pi * 11 + 0.5 * np.sin(V * 3)) * (0.8 + 0.2 * V), 6.5 - V * 6.42], -1)
    n = np.cross(np.gradient(P, axis=0), np.gradient(P, axis=1))
    n /= np.maximum(np.linalg.norm(n, axis=-1, keepdims=True), 1e-9)
    n = np.where(n[..., 1:2] > 0, -n, n)
    wheels.grid(g, P, n, VELV)
    E_ = P[:, -2:]
    wheels.grid(g, E_ + n[:, -2:] * 0.012, n[:, -2:], GOLDT)
    _R3[q] = g.done()
    return _R3[q]


def boss():
    if "boss" in _R3:
        return _R3["boss"]
    g = Geo()
    q = rnd(6)
    for i in range(28):
        for j in range(7):
            g.box((-7 + (i + 0.5) * 0.5, -12 + (j + 0.5) * 1.75 + (i % 2) * 0.8, -0.02), (0.485, 1.73, 0.04), PARQ if q.random() < 0.7 else WOODP)
    g.box((0.3, -4.2, 0.012), (4.2, 6.2, 0.03), CARPET)
    for s in (-1, 1):
        g.box((0.3 + s * 1.95, -4.2, 0.03), (0.10, 5.9, 0.012), GOLDT)
    g.box((0.3, -1.25, 0.03), (3.9, 0.10, 0.012), GOLDT)
    g.box((0, -6, 7.0), (14, 12, 0.3), WOODP)
    for x in (-4.9, -2.45, 0.0, 2.45, 4.9):
        g.box((x, 0, 3.4), (0.15, 0.22, 6.8), GOLDT, ch=0.03)
    for z, h in ((0.13, 0.26), (4.6, 0.12), (6.75, 0.4)):
        g.box((0, 0, z), (14, 0.24, h), WOODP if h > 0.2 else GOLDT)
    g.tube([(-6, -0.55, 6.55), (6, -0.55, 6.55)], 0.05, GOLDT, 8)
    g.box((0, -12.2, 3.4), (14, 0.3, 6.8), WOODP)
    for s in (-1, 1):
        g.box((s * 6.9, -6, 3.4), (0.3, 12, 6.8), WOODP)
    for s in (-1, 1):  # колонны
        g.lathe([(0.55, 0), (0.55, 0.35), (0.44, 0.5), (0.40, 6.0), (0.52, 6.2), (0.60, 6.7)], WOODP, T_(s * 5.6, -0.9, 0), 20)
        g.lathe([(0.57, 0.33), (0.47, 0.52)], GOLDT, T_(s * 5.6, -0.9, 0), 20)
    _R3["boss"] = g.done()
    return _R3["boss"]

"""Сумка с деньгами: молния расходится, клапаны откидываются. Метры; сумка вдоль x, дно в нуле."""
from lib import *
from man import nrm, ss_

LEA = mat2("b8573a", "7f3328", "3a1626", "1c0a16", "ffc89a", "b04a50", hard=0, hiw=0.7)
LEAD = mat2("8a3f30", "5c2422", "2a1020", "14070f", "f0a880", "8a3a48", hard=0, hiw=0.5)
LEAH = mat2("a04a34", "6c2b26", "321324", "180913", "ffc89a", "a04450")
LIN = mat2("5a4a78", "3a3058", "1c1838", "0c0a1c", "a898d8", "5a4e88", hard=0, hiw=0.2)
ZIP = mat2("ffe08a", "e0a63c", "8f5a26", "54300f", "fffbe0", "ffbf5a", hiw=0.9)
STI = mat2("ffb878", "e08a50", "8a4a48", "4a2430", "ffe0b0", "e08a50", line=0, hiw=0)
BILL = mat2("e4f4cc", "bcd8a4", "5c8a80", "2c4c50", "ffffff", "9cc8a8", tex=1, hiw=0.4)
EDGE = mat2("f4f6e0", "d4dcc0", "76948c", "46645c", "ffffff", "b8d0b8", tex=1, hiw=0.2)
BAND = mat2("ffd878", "f0b040", "a0683c", "5a3420", "fff4c8", "f0b050", tex=1, hiw=0.5)
L_, W_, H_ = 0.56, 0.29, 0.26


def note(c):
    """Купюра в общих чертах: рамка, овал, сотня. 156 × 66."""
    c.drawRect(skia.Rect.MakeWH(156, 66), pt("c4deac"))
    c.drawPath(rr(4, 4, 148, 58, 3), pt("5f9472", 1, 1.6))
    c.drawPath(rr(8, 8, 140, 50, 2), pt("7fae88", 1, 0.8))
    for i in range(9):
        c.drawPath(ell(112, 33, 8 + i * 3.0, 3 + i * 2.4), pt("8ab890", 0.7, 0.7))
    c.drawPath(ell(60, 33, 17, 22), pt("a8cc9c"))
    c.drawPath(ell(60, 33, 17, 22), pt("4d8466", 1, 1.6))
    c.drawPath(ell(60, 27, 6.6, 8.4), pt("6fa07c"))
    c.drawPath(kit.curve([(46, 50), (52, 39), (60, 37), (68, 39), (74, 50)], True), pt("6fa07c"))
    for x, y, h in ((20, 16, 9), (136, 50, 9), (136, 16, 9), (20, 50, 9)):
        lab(c, "100", x, y, h, BOLD(), pt("3f7458"))
    lab(c, "100", 110, 34, 17, TALL(), pt("3f7458"))


def edge(c):
    c.drawRect(skia.Rect.MakeWH(156, 12), pt("dfe6cc"))
    q = rnd(4)
    for i in range(22):
        y = 0.4 + i * 0.53
        c.drawLine(q.uniform(-4, 8), y, 156 - q.uniform(-4, 8), y, pt("8fae98", q.uniform(0.35, 0.9), 0.24))


def drawings(tx):
    tx.add("note", 156, 66, note, 3.0)
    tx.add("edge", 156, 12, edge, 3.0)
    tx.add("band", 34, 66, lambda c: (c.drawRect(skia.Rect.MakeWH(34, 66), pt("f6bd4c")), c.drawRect(skia.Rect.MakeXYWH(3, 0, 1.6, 66), pt("c47f2c")), c.drawRect(skia.Rect.MakeXYWH(29.4, 0, 1.6, 66), pt("c47f2c")), c.save(), c.translate(17, 33), c.rotate(-90), lab(c, "10 000 $", 0, 0, 10, BOLD(), pt("7a3f1c")), c.restore()), 3.0)


_B = {}


def bundle(tx, h=0.0115):
    """Пачка в банковской ленте, середина низа в нуле."""
    if "b" in _B:
        return _B["b"]
    g = Geo()
    a, b = 0.078, 0.033
    F_ = tx.full("note")
    E_ = tx.full("edge")
    g.face([(-a, -b, h), (a, -b, h), (a, b, h), (-a, b, h)], BILL, F_)
    for P in ([(-a, -b, 0), (a, -b, 0), (a, -b, h), (-a, -b, h)], [(a, b, 0), (-a, b, 0), (-a, b, h), (a, b, h)], [(a, -b, 0), (a, b, 0), (a, b, h), (a, -b, h)], [(-a, b, 0), (-a, -b, 0), (-a, -b, h), (-a, b, h)]):
        g.face(P, EDGE, E_)
    w, e, x0 = 0.017, 0.0006, 0.006
    g.face([(x0 - w, -b - e, h + e), (x0 + w, -b - e, h + e), (x0 + w, b + e, h + e), (x0 - w, b + e, h + e)], BAND, tx.full("band"))
    for s in (-1, 1):
        P = [(x0 - w * s * -1, s * (b + e), 0), (x0 - w * s, s * (b + e), 0), (x0 - w * s, s * (b + e), h + e), (x0 + w * s, s * (b + e), h + e)]
        g.face(P, BAND, tx.uv("band", (4, 62), (30, 62), (30, 64), (4, 64)))
    _B["b"] = g.done()
    return _B["b"]


def cash(tx, n=30, seed=3, z0=0.02, nx=3, ny=3):
    """Пачки рядами, чуть вразнобой."""
    k = ("c", n, seed, nx, ny)
    if k in _B:
        return _B[k]
    q = rnd(seed)
    L = []
    for i in range(n):
        l, r = divmod(i, nx * ny)
        x, y = r % nx, r // nx
        j = 1.0 if l >= n // (nx * ny) - 1 else 0.3
        M = T_((x - (nx - 1) / 2) * 0.159 + q.uniform(-0.004, 0.004) * j, (y - (ny - 1) / 2) * 0.069 + q.uniform(-0.002, 0.002) * j, z0 + l * 0.0122) @ R_("z", q.uniform(-4, 4) * j + 180 * (q.random() < 0.5)) @ R_("x", q.uniform(-2, 2) * j)
        L.append((bundle(tx), M))
    _B[k] = inst(L)
    return _B[k]


def shell(k=0.0, zs=None):
    """Кожа сумки. k — насколько открыта 0..1; молния бежит слева направо."""
    k = round(float(k), 3)
    if ("s", k) in _B:
        return _B[("s", k)]
    g = Geo()
    nx = 29
    X = np.linspace(-L_ / 2, L_ / 2, nx)
    # борта и дно: одна лента поперёк, протянутая вдоль
    S = [(0.0, 0.0), (0.09, 0.0), (0.125, 0.010), (0.142, 0.035), (0.148, 0.09), (0.146, 0.145), (0.136, 0.185)]
    P = [(-y, z) for y, z in S[::-1]] + S[1:]
    P = np.array(P)
    wv = 1 + 0.012 * np.sin(X * 47)[:, None]
    bend = 1 - 0.10 * (np.abs(X) / (L_ / 2)) ** 6
    V = np.stack([np.repeat(X[:, None], len(P), 1), P[None, :, 0] * wv * bend[:, None], np.repeat(P[None, :, 1], nx, 0)], 2)
    n = len(P)
    i, j = np.meshgrid(np.arange(nx - 1), np.arange(n - 1), indexing="ij")
    a = (i * n + j).ravel()
    T = np.concatenate([np.stack([a, a + n, a + n + 1], 1), np.stack([a, a + n + 1, a + 1], 1)])
    v = V.reshape(-1, 3)
    N = nrm(v, T)
    if (N[:, 1] * v[:, 1]).sum() < 0:
        T, N = T[:, ::-1], -N
    g.add(v, T, LEA, N)
    g.add(v * [0.985, 0.94, 1] + [0, 0, 0.004], T[:, ::-1], LIN, -N)
    # торцы
    for s in (-1, 1):
        top = [(0.136 * cos(u), 0.185 + 0.075 * sin(u)) for u in np.linspace(0, pi, 11)]
        R = [(y * 0.90, z) for y, z in np.concatenate([P, np.array([(-y, z) for y, z in top[1:-1]])[::-1][::-1]])]
        C_ = np.array([(s * L_ / 2, y, z) for y, z in R])
        O_ = np.array([(s * (L_ / 2 + 0.016), y * 0.80, 0.12 + (z - 0.12) * 0.80) for y, z in R])
        c = np.array([s * (L_ / 2 + 0.022), 0, 0.12])
        m = len(C_)
        for i in range(m):
            j = (i + 1) % m
            g.face([C_[i], C_[j], O_[j], O_[i]][:: s], LEAD)
            g.face([O_[i], O_[j], c][:: s], LEA)
    # клапаны
    xs = -L_ / 2 - 0.12 + (L_ + 0.30) * k
    th = np.radians(128) * ss_(xs - X, -0.02, 0.20)
    nu = 9
    for s in (-1, 1):
        u = np.linspace(0, 1, nu)
        cy, cz = 0.136 * np.cos(u * pi / 2), 0.075 * np.sin(u * pi / 2)  # закрыт: четверть дуги к середине
        r = np.hypot(cy - 0.136, cz)
        f = np.arctan2(cz, 0.136 - cy)
        F_ = pi - f[None] - th[:, None] * (0.75 + 0.25 * u[None])  # откинут наружу
        y = 0.136 + r[None] * np.cos(F_)
        z = 0.185 + r[None] * np.sin(F_)
        V = np.stack([np.repeat(X[:, None], nu, 1), s * y * bend[:, None], z], 2)
        i, j = np.meshgrid(np.arange(nx - 1), np.arange(nu - 1), indexing="ij")
        a = (i * nu + j).ravel()
        T = np.concatenate([np.stack([a, a + nu, a + nu + 1], 1), np.stack([a, a + nu + 1, a + 1], 1)])
        v = V.reshape(-1, 3)
        N = nrm(v, T)
        mid = N.reshape(nx, nu, 3)[-1, 1]
        if mid[1] * s < 0:
            T, N = T[:, ::-1], -N
        g.add(v, T, LEA, N)
        g.add(v - N * 0.004, T[:, ::-1], LIN, -N)
        # молния по краю клапана
        E_ = V[:, -1]
        q = V[:, -2]
        d = E_ - q
        d /= np.linalg.norm(d, axis=1, keepdims=True)
        for a in range(nx - 1):
            g.face([E_[a] - d[a] * 0.010, E_[a + 1] - d[a + 1] * 0.010, E_[a + 1] + d[a + 1] * 0.004, E_[a] + d[a] * 0.004], ZIP)
            g.face([E_[a] - d[a] * 0.010 - [0, 0, 0.004], E_[a + 1] - d[a + 1] * 0.010 - [0, 0, 0.004], E_[a + 1] + d[a + 1] * 0.004 - [0, 0, 0.004], E_[a] + d[a] * 0.004 - [0, 0, 0.004]][::-1], ZIP)
        # строчка вдоль борта
        for a in np.linspace(-L_ / 2 + 0.02, L_ / 2 - 0.02, 34):
            g.box((a, s * 0.1425, 0.170), (0.009, 0.003, 0.0022), STI)
        # ручка: дуга над бортом; у открытой сумки падает наружу
        q = (0.25 + 0.95 * k) if k > 0 else 0.25
        A = [np.array([x, s * (0.147 + 0.17 * h * sin(q * 1.25)), 0.125 + 0.17 * h * cos(q * 1.25)]) for x, h in ((-0.115, -0.45), (-0.112, 0.0), (-0.100, 0.50), (-0.060, 0.88), (0.0, 1.0), (0.060, 0.88), (0.100, 0.50), (0.112, 0.0), (0.115, -0.45))]
        g.tube(A, 0.0085, LEAH, 8)
        for x in (-0.114, 0.114):
            g.box((x, s * 0.1495, 0.085), (0.034, 0.006, 0.070), LEAH, ch=0.002)
            for z in (0.064, 0.106):
                g.lathe([(0, 0.005), (0.005, 0.004), (0.006, 0)], ZIP, T_(x, s * 0.1525, z) @ R_("x", -90 * s), 10)
    # бегунок
    if k < 0.98:
        x = float(np.clip(xs, -L_ / 2 + 0.01, L_ / 2 - 0.01))
        g.box((x, 0, 0.264), (0.024, 0.016, 0.010), ZIP, ch=0.003)
        g.box((x - 0.026, 0, 0.262), (0.034, 0.008, 0.004), ZIP, ch=0.001)
    _B[("s", k)] = g.done()
    return _B[("s", k)]

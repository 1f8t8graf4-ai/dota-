"""«Завтра», кадр 2: молния, триста тысяч, и Вадим за задним стеклом. Один ход камеры.

Своя система: камера в −y, вправо x, вверх z; ноль — на сиденье под серединой сумки."""
import z1
from z1 import *
import rooms
import sumka as S_
import dengi as D
import lyudi as Y

LQ = mat2("ffffff", "d8c4cc", "5a4070", "14091a", "ffcf9c", "7a5c9c", hard=0, tex=1, line=0.6, hiw=0.18)
LP = mat2("b8603e", "7e3f36", "36182a", "120810", "ffc890", "6a4470", hard=0, line=0.6, hiw=0.7)
SHELF = mat2("4a3c50", "2e2438", "150f20", "08060f", "a08aa8", "3e3458", hard=0, line=0.5, hiw=0.25)
ROOF = mat2("3a3450", "241f38", "110e1e", "07060e", "8478a8", "34305a", hard=0, line=0.4, hiw=0.1)
GOLD = mat2("ffd766", "f7ac34", "9a5426", "2e1614", "fff6cc", "ffb04a", hard=0, line=0.9, hiw=1.0, ref=0.10)
GOLDS = mat2("c87a30", "8e4c24", "44201e", "200e10", "ffe8a8", "c07a3c", hard=0, line=0.6, hiw=0.8)
BOOT = mat2("3a66cc", "1e3e92", "0c1a48", "050a24", "dbe8ff", "3560d0", hard=0, line=0.5, hiw=0.4, ref=0.5)
BASE = T_(-9.0, -0.42, 0.505) @ R_("z", 180)
_Z = {}


def cloth(g, f, nu, nv, m, tx=None, name=None, k=836.0, o=None, M=None):
    """Поверхность f(u, v) → точки; рисунок стёжки ложится по метрам."""
    u, v = np.linspace(0, 1, nu + 1), np.linspace(0, 1, nv + 1)
    U, V = np.meshgrid(u, v, indexing="ij")
    P = f(U, V)
    n = np.cross(np.gradient(P, axis=0), np.gradient(P, axis=1))
    n /= np.maximum(np.linalg.norm(n, axis=-1, keepdims=True), 1e-9)
    uv = None
    if name:
        x, y, s, w, h = tx.r[name]
        a = np.concatenate([np.zeros((1, nv + 1)), np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=-1), 0)], 0)
        b = np.concatenate([np.zeros((nu + 1, 1)), np.cumsum(np.linalg.norm(np.diff(P, axis=1), axis=-1), 1)], 1)
        a = a - a[nu // 2 : nu // 2 + 1] + w / 2 / k
        uv = np.stack([x + np.clip(a * k, 2, w - 2) * s, y + np.clip(h - 4 - b * k, 2, h - 2) * s], -1)
    return wheels.grid(g, P, n, m, uv, M)


# заднее стекло: низ и верх, полуширины
RW = ((0.78, 0.565, 0.62), (0.47, 0.905, 0.51))


def back(tx):
    """Задний диван, полка, стекло без самого стекла, стойки, потолок и спинки передних кресел."""
    if "b" in _Z:
        return _Z["b"]
    g = Geo()
    # подушка: перед скруглён вниз
    def cush(U, V):
        a = np.clip(V / 0.42, 0, 1) * pi / 2
        y = np.where(V < 0.42, -0.30 - 0.085 * np.cos(a), -0.30 + (V - 0.42) / 0.58 * 0.50)
        z = np.where(V < 0.42, -0.085 + 0.085 * np.sin(a) - 0.20 * np.clip(0.12 - V, 0, 1) / 0.12, 0.0 - 0.012 * np.sin(np.clip((V - 0.42) / 0.58, 0, 1) * pi))
        x = (U - 0.5) * 1.46
        return np.stack([x, y, z + 0.012 * (np.abs(x) / 0.73) ** 4], -1)

    g.o = 70
    cloth(g, cush, 40, 26, LQ, tx, "quilt")

    def rest(U, V):
        x = (U - 0.5) * 1.46
        q = np.clip((V - 0.80) / 0.20, 0, 1) * pi / 2
        s = np.minimum(V, 0.80) / 0.80
        y = 0.175 + 0.17 * s + 0.075 * (1 - np.cos(q)) + 0.012 * np.sin(s * pi)
        z = -0.01 + 0.50 * s + 0.055 * np.sin(q)
        return np.stack([x, y, z], -1)

    g.o = 71
    cloth(g, rest, 40, 24, LQ, tx, "quilt")
    for x in (-0.245, 0.245):  # канты средней вставки
        g.tube([(x, 0.170 + 0.17 * q - 0.004, -0.01 + 0.50 * q) for q in np.linspace(0, 1, 9)], 0.0050, LP, 6)
        g.tube([(x, -0.382, -0.10), (x, -0.350, -0.022), (x, -0.30, 0.004), (x, 0.0, -0.006), (x, 0.18, 0.004)], 0.0050, LP, 6)
    g.o = 72
    for s in (-1, 1):  # подголовники
        rooms.pillow(g, (0.25, 0.085, 0.13), LP, T_(s * 0.43, 0.385, 0.615) @ R_("x", -14))
    # полка
    (y0, z0, w0), (y1, z1_, w1) = RW
    g.o = 73
    g.face([(-0.78, 0.40, 0.545), (0.78, 0.40, 0.545), (0.78, y0 + 0.03, z0 - 0.012), (-0.78, y0 + 0.03, z0 - 0.012)], SHELF)
    # стойки и потолок
    for s in (-1, 1):
        q = [(s * w0, y0, z0), (s * w1, y1, z1_), (s * 0.70, y1 - 0.55, z1_ - 0.02), (s * 0.80, y0 - 0.75, z0 - 0.02)]
        g.face(q if s > 0 else q[::-1], SHELF)
    up_ = Geo()
    n = 13
    x = np.linspace(-0.74, 0.74, n)
    for i, (ya, yb) in enumerate(((y1, 0.10), (0.10, -0.40), (-0.40, -1.10))):
        P = np.stack([np.stack([x, np.full(n, y_), z1_ + 0.015 + 0.045 * (1 - (x / 0.74) ** 2) * (0.35 if y_ == y1 else 1.0) - 0.06 * (np.abs(x) / 0.74) ** 6], -1) for y_ in (ya, yb)], 1)
        N = np.broadcast_to(np.array([0, 0, -1.0]), P.shape)
        wheels.grid(up_, P, N, ROOF)
    # резинка вокруг стекла
    R_c = [(-w0, y0, z0), (w0, y0, z0), (w1, y1, z1_), (-w1, y1, z1_)]
    L_ = []
    for i in range(4):
        a, b, c = (np.array(R_c[(i + j) % 4], "f8") for j in (-1, 0, 1))
        for q in np.linspace(0, 1, 7):
            L_.append((1 - q) ** 2 * (b + (a - b) * 0.10) + 2 * q * (1 - q) * b + q * q * (b + (c - b) * 0.10))
    g.o = 74
    g.tube([tuple(p) for p in L_] + [tuple(L_[0])], 0.015, RUBBER, 8)
    up_.o = 75
    rooms.pillow(up_, (0.17, 0.10, 0.018), SHELF, T_(0, 0.02, z1_ + 0.052))
    up_.box((0, 0.02, z1_ + 0.041), (0.10, 0.05, 0.004), lum("ffe6b4", 0.9), ch=0.001)
    _Z["b"] = g.done()
    g = up_
    for s in (-1, 1):  # спинки передних кресел
        M = T_(s * 0.440, -0.52, 0.20) @ R_("x", -10)
        rooms.pillow(g, (0.54, 0.16, 0.66), LP, M)
        rooms.pillow(g, (0.29, 0.11, 0.19), LP, M @ T_(0, 0.02, 0.44))
        for q in (-0.05, 0.05):
            g.tube([(M @ np.array([q, 0.02, 0.30, 1.0]))[:3], (M @ np.array([q, 0.02, 0.38, 1.0]))[:3]], 0.008, rooms.CHRI, 6)
    _Z["f"] = g.done()
    return _Z["b"]


def boot():
    if "t" not in _Z:
        g = Geo()
        rooms.pillow(g, (1.62, 1.05, 0.34), BOOT, T_(0, 1.32, 0.365) @ R_("x", -2), p=5.0, nu=48, nv=20)
        _Z["t"] = g.done()
    return _Z["t"]


def digits(k):
    """Золотые «300», «000», «$» — отдельными вещами: каждая падает на своё слово."""
    if "d" not in _Z:
        _Z["d"] = []
        for s in ("300", "000", "$"):
            g = Geo()
            text3(s, kit.face("new/Montserrat[wght].ttf", 900), 0.066, 0.030, GOLD, GOLDS, track=0.03, g=g)
            _Z["d"].append((g.done(), g.w))
    return _Z["d"]


Q = {"посл": 0.29, "триста": 0.82, "тысяч": 1.12, "долл": 1.41, "лежат": 1.83, "тебя": 2.28, "спиной": 2.73}  # от начала кадра (3.05)


def behind(X, tx, t):
    """Вадим у багажника: замахнулся, ударил ладонями, зовёт."""
    hit = Q["тебя"] + 0.10
    up = out(t, hit - 0.42, hit - 0.16) * (1 - in_(t, hit - 0.12, hit, 2))
    sh = spring((t - hit) * 30, 0, 1.3, 0.18) if t > hit else 0.0
    M = BASE @ T_(0.02, 1.86, -0.565) @ R_("z", 180)
    A_ = []
    for s in (-1, 1):
        A_.append((s, (s * 0.29, 0.52 - 0.10 * up, 1.135 + 0.42 * up), (s * -0.10, 1 - 0.7 * up, 0.05 + 0.9 * up), (0, -0.6 * up, 1.0 - 0.7 * up), "open2", (0.9, -0.6, -0.5)))
    q = (t * 3.1) % 1
    m, j = ("yellM", 6.0) if q < 0.42 else ("callM", 2.5) if q < 0.80 else ("talkM", 1.0)
    Y.stoit(X, tx, M, "vadim", "navy", A_, tilt=23 - 10 * up + 2.0 * sh, mouth=m, jaw=j, nod=6 + 4 * up, roll=3)


def zipx(t):
    """Где бегунок."""
    return mix(-0.225, 0.44, io_(t, 0.10, 1.02) ** 0.85)


def cam2(t):
    x = min(zipx(t), 0.26)
    a = (np.array([x * 0.72 + 0.05, -0.300, 0.420]), np.array([x * 0.80 - 0.035, 0.0, 0.185]), 40.0)
    b = (np.array([0.03, -0.50, 0.700]), np.array([0.0, -0.045, 0.165]), 44.0)
    c = (np.array([0.05, -0.80, 0.580]), np.array([0.0, 0.10, 0.310]), 42.0)
    k1, k2 = io_(t, 0.66, 1.42), io_(t, Q["лежат"] - 0.10, Q["лежат"] + 0.95)
    E, A, f = (mix_(a[i], b[i], k1) for i in range(3))
    return mix_(E, c[0], k2), mix_(A, c[1], k2), mix_(f, c[2], k2) - 1.6 * io_(t, 2.7, 3.6)


mix_ = lambda a, b, k: a + (b - a) * k


def places(who):
    """Свет салона: pl — диван и сумка, pu — потолок и спинки против света, pv — за задним стеклом."""
    if "pl" not in _Z:
        import desk
        from r5 import Place

        sk, skp = desk.plainsky("18264e", "31508c")
        l_ = BASE[:3, :3] @ un(np.array([-0.42, -0.62, 0.86]))
        _Z["pl"] = Place(who["a"], np.full((8, 8, 3), 40, "u1"), (-5, 5, 1.0), sk, skp, L=tuple(l_), fog=(58, 88, 168, 80.0, 390.0, 0.38, 60.0))
        l_ = BASE[:3, :3] @ un(np.array([0.10, 0.95, 0.10]))  # потолок и спинки кресел — против света
        _Z["pu"] = Place(who["a"], np.full((8, 8, 3), 40, "u1"), (-5, 5, 1.0), sk, skp, L=tuple(l_), fog=(58, 88, 168, 80.0, 390.0, 0.38, 60.0))
        l_ = BASE[:3, :3] @ un(np.array([-0.55, -0.50, 0.70]))
        _Z["pv"] = Place(who["a"], np.full((8, 8, 3), 40, "u1"), (-5, 5, 1.0), sk, skp, L=tuple(l_), fog=(58, 88, 168, 80.0, 390.0, 0.38, 60.0))
    return _Z["pl"], _Z["pu"], _Z["pv"]


def s2(t):
    d, who = night.street(), people()
    tx = who["tx"]
    places(who)
    pt3 = lambda *v: (BASE @ np.array([*v, 1.0]))[:3]
    X = Heap()
    town(X)
    lamplight(X, -14, 1)
    night.flow(X, t, seed=9, n=24, hole=(-9.0, -4, 14), eye=(-9.0, 0))
    jolt = sum(spring((t - q) * 30, 0, 1.5, 0.25) * a for q, a in ((Q["триста"] + 0.10, 0.0035), (Q["тысяч"] + 0.10, 0.0035), (Q["долл"] + 0.10, 0.004), (Q["тебя"] + 0.10, 0.006)) if t >= q)
    E, A, f = cam2(t)
    v = (pt3(*(E + [0, 0, jolt])), pt3(*(A + [0, 0, -jolt * 0.6])), f, 0.6 * sin(t * 1.3))
    # за стеклом
    V_ = Heap()
    behind(V_, tx, t)
    V_.add(boot(), BASE)
    V_.light(pt3(0, 1.55, 0.05), "ff2a34", 1.9, 1.05)
    V_.light(pt3(-0.9, 1.5, 1.6), "ffc880", 3.0, 0.5)
    V_.light(pt3(0.9, 3.4, 1.2), "86b0ff", 3.0, 0.45)
    # салон
    N_ = Heap()
    N_.add(back(tx), BASE)
    xs = zipx(t)
    N_.add(S_.bag(tx, xs), BASE)
    jump = sum(max(0.0, spring((t - q) * 30, 0, 0.9, 0.20)) * 0.010 for q in (Q["триста"] + 0.10, Q["тысяч"] + 0.10, Q["долл"] + 0.10) if t >= q)
    D.pile(N_, tx, BASE @ T_(0, 0, -0.012 + jump), lambda x: io_((xs - x) / 0.17), S_.fit(xs) if xs < 0.43 else None)
    # цифры
    x0 = (-0.148, 0.060, 0.196)
    for i, ((g, w), w_) in enumerate(zip(digits(1), ("триста", "тысяч", "долл"))):
        u = t - (Q[w_] - 0.10)
        if u < 0:
            continue
        fall = max(0.0, 1 - (u / 0.20) ** 2)
        b = 0.018 * abs(sin((u - 0.20) * 13)) * exp(-(u - 0.20) * 9) if u > 0.20 else 0.0
        N_.add(g, BASE @ T_(x0[i] - 0.010, 0.050, 0.290 + 0.36 * fall + b) @ R_("y", 1.5) @ R_("x", -24 + 26 * fall))
    N_.light(pt3(0.0, -0.10, 0.80), "ffd9a0", 1.15, 0.62)  # плафон
    N_.light(pt3(0.10, 0.55, 0.62), "ff3a34", 0.75, 0.55)  # стоп-сигналы через стекло
    N_.light(pt3(-0.7, 0.0, 0.55), "6a9aff", 0.9, 0.35)
    U_ = Heap()
    U_.add(_Z["f"], BASE)
    U_.light(pt3(0.0, 0.0, 0.70), "ffd9a0", 0.55, 0.5)
    sd = (pt3(0, 0, 0.18), 0.62)
    sdv = (pt3(0, 1.7, 0.4), 1.5)

    def glass(c):
        k = c.getTotalMatrix().getScaleX()
        view = View(*v[:3], int(round(W * k)), int(round(H * k)), v[3])
        (y0, z0, w0), (y1, z1_, w1) = RW
        q = np.array([pt3(-w0, y0, z0), pt3(w0, y0, z0), pt3(w1, y1, z1_), pt3(-w1, y1, z1_)])
        x, y, dd = p2(view, k, q)
        if (dd < 0.05).any():
            return
        c.save()
        c.clipPath(poly(list(zip(x.tolist(), y.tolist()))), doAntiAlias=True)
        c.drawPaint(pt("0a1434", 0.16))
        rain(c, view, k, t, n=220, seed=3, near=1.4, a=0.40)
        ax = un(q[3] + q[2] - q[0] - q[1])  # вверх по стеклу
        xx = un(q[1] - q[0])
        M = fr((q[0] + q[1] + q[2] + q[3]) / 4, xx, np.cross(ax, xx), ax)
        for i, (a_, b_, r_, v_, e_) in enumerate(z1._D1[:170]):
            big = i % 7 == 0
            rr_ = 0.0052 + 0.002 * r_ if big else 0.0014 + 0.0034 * r_**2.2
            X_ = (a_ - 0.5) * 1.15
            Z_ = 0.23 - ((b_ + (0.05 + 0.12 * v_) * t * big) % 1.0) * 0.46
            P = (M @ np.array([[X_, 0, Z_, 1.0], [X_, 0, Z_ + rr_, 1.0]]).T).T[:, :3]
            px, py, _ = p2(view, k, P)
            q_ = float(py[0] - py[1])
            px, py = float(px[0]), float(py[0])
            if q_ < 0.6:
                continue
            if big:
                c.drawPath(L.taper([(px, py), (px + q_ * 0.5, py - q_ * 5), (px, py - q_ * 11)], [q_ * 1.2, q_ * 0.7, 0.3], 8), pt("c4d6ff", 0.16))
            c.drawPath(ell(px, py, q_ * 0.85, q_), pt(sh=lin(px, py - q_, px, py + q_, [C("0a1230", 0.65), C("4a3050", 0.30), C("ffc8c0", 0.62)], [0, 0.55, 1])))
            c.drawPath(ell(px - q_ * 0.26, py - q_ * 0.30, q_ * 0.20, q_ * 0.24), pt("ffffff", 0.9))
        for i in range(9):  # нити обогрева
            s_ = (i + 0.7) / 9.4
            a_, b_ = q[0] + (q[3] - q[0]) * s_, q[1] + (q[2] - q[1]) * s_
            u_, w_, _ = p2(view, k, np.array([a_, b_]))
            c.drawLine(float(u_[0]), float(w_[0]), float(u_[1]), float(w_[1]), pt("ff9a80", 0.20, 1.6))
        g_ = 0.55 + 0.10 * sin(t * 9)
        p_ = pt(sh=rad(float(x[0] + x[1]) / 2, float(y[0]) + 40, float(x[1] - x[0]) * 0.62, [C("ff2a30", g_), C("ff2038", g_ * 0.45), C("ff2038", 0.0)], [0, 0.5, 1]))
        p_.setBlendMode(skia.BlendMode.kScreen)
        c.drawPaint(p_)
        c.drawPath(poly([(x[0] + 60, y[0]), (x[0] + 190, y[0]), (x[3] + 330, y[3]), (x[3] + 230, y[3])]), pt("d5e6ff", 0.07))
        c.restore()

    def over(c):
        c.drawRect(skia.Rect.MakeWH(W, H), pt(sh=rad(540, 860, 1260, [C("050818", 0.0), C("050818", 0.0), C("050818", 0.66)], [0, 0.46, 1])))

    return [Far((d["pl"], X, v, ((-9, -8, 2), 26.0), None), soft=6.0, dim=0.80), Near((_Z["pv"], V_, v, sdv, None), S=1024), glass, Near((_Z["pl"], N_, v, sd, None), S=2048), Near((_Z["pu"], U_, v, sd, None), S=256), over]


SHOTS = [(s2, 0.0, None)]
TITLES = [([("Его", 0.0), ("последние", Q["посл"])], Q["триста"]), ([("триста", Q["триста"]), ("тысяч", Q["тысяч"]), ("|долларов", Q["долл"])], Q["лежат"]), ([("лежат", Q["лежат"]), ("у", 2.12), ("тебя", Q["тебя"]), ("|за", 2.56), ("спиной", Q["спиной"])], 3.36)]
DUR = 3.36

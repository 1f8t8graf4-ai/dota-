"""Мягкая кожаная сумка с молнией и заднее сиденье. Метры; сумка вдоль x, дно в нуле, к зрителю — сторона −y."""
import dengi as D
import lica as L
from lib import *
from wheels import grid

LEAT = mat2("ffffff", "e6dce6", "6e5a86", "0e0710", "ffd8b0", "7f8fd8", hard=0, tex=1, line=0.75, hiw=0.42)
LEAR = mat2("7a4538", "4a2830", "20121f", "0b060d", "ffd2a0", "5c64a8", hard=0, line=0.75, hiw=0.95)
LINE = mat2("5a2c34", "341a28", "160c18", "08060e", "8a7aa0", "3a3458", hard=0, line=0.5, hiw=0.1)
BRASS = mat2("ffe9a6", "d8a044", "7a4a2c", "2e1a14", "fffbe6", "e8b868", hard=0, line=0.6, hiw=1.0, ref=0.25)
TAPE = mat2("4a3a3c", "2c2228", "15101a", "08060c", "8a7078", "3a3048", hard=0, line=0.5, hiw=0.2)
STIT = mat2("ffd9a0", "e0a868", "8a5a50", "3a2028", "fff0d0", "e0a868", line=0, hiw=0)

A0, B0 = 0.252, 0.122  # половина длины и ширины
NU, NV = 168, 22


# ------------------------------------------------------------ рисунок кожи, миллиметры: обход 0..1200, высота 0..260 (0 — верхний край)
def hide(c):
    c.drawRect(skia.Rect.MakeWH(1200, 260), pt(sh=lin(0, 0, 0, 260, ["6b3a35", "5a2f30", "43232b", "2a1622"], [0, 0.30, 0.68, 1])))
    q = rnd(12)
    for i in range(150):  # потёртости
        x, y, r = q.uniform(0, 1200), q.uniform(0, 250), q.uniform(10, 46)
        c.drawPath(ell(x, y, r, r * q.uniform(0.3, 0.7)), pt("b0644c" if i % 3 else "1c0c16", q.uniform(0.05, 0.13), blur=6))
    for i in range(46):  # складки: тёмная впадина и светлый гребень рядом
        x = 26 * i + q.uniform(-14, 14)
        y0, y1 = q.uniform(26, 90), q.uniform(120, 235)
        d = q.uniform(-34, 34)
        P = [(x, y0), (x + d * 0.35, (y0 * 2 + y1) / 3), (x + d * 0.8, (y0 + y1 * 2) / 3), (x + d, y1)]
        w = q.uniform(2.5, 7)
        L.stroke(c, P, [0.2, w, w * 0.8, 0.2], "180a14", q.uniform(0.40, 0.75))
        L.stroke(c, [(a - w * 0.9, b) for a, b in P], [0.2, w * 0.55, w * 0.5, 0.2], "b8705a", q.uniform(0.30, 0.62))
    for i in range(9):  # мягкие заломы вдоль
        x, y = q.uniform(0, 1200), q.uniform(70, 200)
        l = q.uniform(60, 150)
        P = [(x, y), (x + l * 0.4, y + q.uniform(4, 16)), (x + l, y + q.uniform(-10, 8))]
        L.stroke(c, P, [0.2, 5, 0.2], "180a14", 0.55)
        L.stroke(c, [(a, b - 4) for a, b in P], [0.2, 3, 0.2], "b8705a", 0.45)
    for y in (9, 15):  # двойная строчка под краем
        for i in range(200):
            c.drawLine(i * 6, y, i * 6 + 3.6, y, pt("f0c890", 0.95, 1.4))
    c.drawRect(skia.Rect.MakeXYWH(0, 3.2, 1200, 1.6), pt("180a14", 0.6))
    c.drawRect(skia.Rect.MakeXYWH(0, 20, 1200, 1.6), pt("180a14", 0.55))
    c.drawRect(skia.Rect.MakeXYWH(0, 21.6, 1200, 1.4), pt("b8705a", 0.5))
    c.drawRect(skia.Rect.MakeWH(1200, 260), pt(sh=lin(0, 170, 0, 260, [C("30141e", 0), C("30141e", 0.55)])))


def quiltd(c, W_=1300, H_=760, s=92.0, r=1.32, A="d8744a", B="a34c3a", D_="54263c", seam="220d1a"):
    """Стёжка ромбами: свет и тень каждого ромба нарисованы."""
    c.drawRect(skia.Rect.MakeLTRB(-20, -20, W_ + 20, H_ + 20), pt(seam))
    h = s * r
    for j in range(-1, int(H_ / h * 2) + 3):
        for i in range(-1, int(W_ / s) + 2):
            x = i * s + (s / 2 if j % 2 else 0)
            y = j * h / 2
            g = 4.2
            P = [(x, y - h / 2 + g), (x + s / 2 - g * 0.72, y), (x, y + h / 2 - g), (x - s / 2 + g * 0.72, y)]
            Q = []
            for k in range(4):
                a, b, d = np.array(P[k - 1]), np.array(P[k]), np.array(P[(k + 1) % 4])
                Q += [tuple(b + (a - b) * 0.14), tuple(b + (d - b) * 0.14)]
            R_ = kit.curve(Q, True, 1 / 9)
            c.drawPath(R_, pt(sh=lin(x - s * 0.30, y - h * 0.32, x + s * 0.30, y + h * 0.34, [A, B, D_], [0.05, 0.50, 1])))
            c.save()
            c.clipPath(R_, doAntiAlias=True)
            c.drawPath(ell(x - s * 0.10, y - h * 0.13, s * 0.19, h * 0.17), pt("ffbf8a", 0.42, blur=9))
            c.drawPath(kit.curve([(x - s * 0.40, y - 2), (x - s * 0.20, y - h * 0.26), (x, y - h * 0.44)]), pt("ffcf9c", 0.65, 2.4))
            c.restore()
    c.drawRect(skia.Rect.MakeWH(W_, H_), pt(sh=lin(0, 0, 0, H_, [C("ffcf9a", 0.10), C("ffcf9a", 0), C("140a1c", 0.45)], [0, 0.4, 1])))


def drawings(tx):
    """Рисунки кожи, стёжки и денег."""
    tx.add("hide", 1200, 260, hide, 1.7)
    tx.add("quilt", 1300, 760, quiltd, 1.25)
    D.drawings(tx)


# ------------------------------------------------------------ форма
_G = {}
se = lambda v, p: np.sign(v) * np.abs(v) ** p


def opened(u, xs):
    """Насколько разошлись края у места u: бегунок стоит в xs и едет слева направо."""
    q = np.clip((xs - A0 * se(np.cos(u), 0.62)) / 0.19, 0, 1)
    return q * q * (3 - 2 * q)


def rim(u, xs=9.0):
    """Край горловины: u — угол 0..2π; xs — где бегунок. Концы подтянуты, середина провисла."""
    k = opened(u, xs)
    c_, s_ = np.cos(u), np.sin(u)
    ends = np.abs(c_) ** 5
    x = A0 * se(c_, 0.62) * (1.0 - 0.02 * k)
    y = B0 * se(s_, 0.80) * (0.085 + 0.935 * k) * (1 + 0.05 * np.sin(5 * u + 0.7) * (1 - ends))
    z = 0.215 - 0.057 * k + (0.050 * k + 0.004) * ends - 0.012 * k * np.exp(-(((u % (2 * pi)) - 4.45) / 0.55) ** 2) + 0.006 * np.sin(4 * u + 1.0) * (1 - ends) * k + 0.0035 * np.sin(9 * u + 0.3) * k
    return np.stack([x, y, z], -1)


def wall(u, v, xs=9.0):
    """Борт: v = 0 у дна, 1 у края. Кожа выпирает снизу и ложится складками."""
    c_, s_ = np.cos(u), np.sin(u)
    R_ = rim(u, xs)
    bx, by = (A0 - 0.004) * se(c_, 0.42), (B0 + 0.006) * se(s_, 0.42)
    e = 0.5 - 0.5 * np.cos(np.clip(v, 0, 1) * pi)
    q = np.clip(v / 0.16, 0, 1)
    r = 1 - 0.10 * (1 - np.sqrt(np.clip(1 - (1 - q) ** 2, 0, 1)))
    x, y = bx * r * (1 - e) + R_[..., 0] * e, by * r * (1 - e) + R_[..., 1] * e
    b = 0.020 * np.sin(pi * np.clip(v, 0, 1) ** 0.75) ** 1.4  # пузо
    n = np.stack([se(c_, 0.9) / A0, se(s_, 0.9) / B0], -1)
    n /= np.linalg.norm(n, axis=-1, keepdims=True)
    w = np.sin(pi * np.clip(v * 1.02, 0, 1)) ** 0.8
    f = 0.0042 * np.sin(17 * u + 6.0 * v + 0.6) * w + 0.0030 * np.sin(29 * u - 9 * v) * w + 0.0052 * np.sin(7 * u + 11 * v + 2.0) * w
    x, y = x + n[..., 0] * (b + f), y + n[..., 1] * (b + f)
    z = R_[..., 2] * np.clip(v, 0, 1) ** 1.02 + 0.0035 * np.sin(13 * u + 8 * v) * w * v
    return np.stack([x, y, z], -1)


def fit(xs, gap=0.007):
    """Пока молния не разошлась, пачка не должна проткнуть кожу. Возвращает f(m, полуразмеры) → место, где пачка помещается, или None."""
    J = 40
    v = np.linspace(0.04, 1, J)
    F_ = []
    for a in (pi, 0.0):  # перед и зад
        U, V = np.meshgrid(np.linspace(a + 0.02, a + pi - 0.02, 120), v, indexing="ij")
        P = wall(U, V, xs)
        o = np.argsort(P[..., 0], axis=0)
        F_.append(np.take_along_axis(P, o[..., None], 0))

    def lim(P):
        """Полуширина спереди и сзади в точках P и верх кожи над ними."""
        R = []
        for G in F_:
            y = np.array([np.interp(P[:, 0], G[:, j, 0], G[:, j, 1]) for j in range(J)])
            z = np.maximum.accumulate(np.array([np.interp(P[:, 0], G[:, j, 0], G[:, j, 2]) for j in range(J)]), 0)
            R.append((np.array([np.interp(P[i, 2], z[:, i], y[:, i]) for i in range(len(P))]), z[-1], y[-1]))
        return R

    def f(m, a, b, h):
        q = np.array([(i * a, j * b, k) for i in np.linspace(-1, 1, 7) for j in (-1, 1) for k in (0.0, h)])
        m = m.copy()
        for _ in range(26):
            P = q @ m[:3, :3].T + m[:3, 3]
            (y0, z0, t0), (y1, z1, t1) = lim(P)
            shut = (t1 - t0) < 0.030  # здесь молния ещё закрыта
            top = np.where(shut, P[:, 2] - (np.minimum(z0, z1) - 0.012), -1.0).max()
            fr_, bk = (y0 + gap - P[:, 1]).max(), (P[:, 1] - y1 + gap).max()
            if top <= 0 and fr_ <= 0 and bk <= 0:
                return m
            if top > 0 or (fr_ > 0 and bk > 0):
                if m[2, 3] < 0.012:
                    return None
                m[2, 3] = max(0.006, m[2, 3] - max(0.006, min(top, 0.03)))
            else:
                m[1, 3] += fr_ if fr_ > 0 else -bk
        return None

    return f


def _norm(P):
    n = np.cross(np.gradient(P, axis=0), np.gradient(P, axis=1))
    return n / np.maximum(np.linalg.norm(n, axis=-1, keepdims=True), 1e-9)


def band(g, P, side, w, th, m, uv=None):
    """Ремень: лента шириной w и толщиной th вдоль ломаной P; side — куда смотрит ширина."""
    P = np.asarray(P, "f8")
    d = np.gradient(P, axis=0)
    d /= np.linalg.norm(d, axis=1, keepdims=True)
    s = np.broadcast_to(np.asarray(side, "f8"), P.shape)
    s = s - d * (s * d).sum(1, keepdims=True)
    s /= np.linalg.norm(s, axis=1, keepdims=True)
    n = np.cross(d, s)
    a = np.linspace(0, 2 * pi, 17)
    ca, sa = se(np.cos(a), 0.5), se(np.sin(a), 0.8)
    V = P[:, None] + s[:, None] * (ca * w / 2)[None, :, None] + n[:, None] * (sa * th / 2)[None, :, None]
    N = s[:, None] * (ca / w)[None, :, None] + n[:, None] * (sa / th)[None, :, None]
    N /= np.maximum(np.linalg.norm(N, axis=-1, keepdims=True), 1e-9)
    grid(g, V, N, m)
    return s, n


def spline(P, n=40):
    """Гладкая линия через точки."""
    P = np.asarray(P, "f8")
    Q = np.vstack([2 * P[0] - P[1], P, 2 * P[-1] - P[-2]])
    out_ = []
    for i in range(1, len(Q) - 2):
        t = np.linspace(0, 1, max(3, n // (len(P) - 1)), endpoint=i == len(Q) - 3)[:, None]
        a, b, c, d = Q[i - 1], Q[i], Q[i + 1], Q[i + 2]
        out_.append(0.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t**2 + (3 * b - a - 3 * c + d) * t**3))
    return np.vstack(out_)


RUCHKI = ((-1, [(-0.098, -0.1415, 0.070), (-0.100, -0.143, 0.118), (-0.092, -0.158, 0.166), (-0.055, -0.196, 0.192), (0.0, -0.214, 0.188), (0.055, -0.200, 0.186), (0.094, -0.160, 0.162), (0.102, -0.143, 0.116), (0.098, -0.1415, 0.070)]), (1, [(-0.098, 0.1415, 0.080), (-0.101, 0.142, 0.150), (-0.088, 0.146, 0.232), (-0.048, 0.150, 0.284), (0.0, 0.152, 0.298), (0.048, 0.150, 0.286), (0.088, 0.146, 0.236), (0.101, 0.142, 0.150), (0.098, 0.1415, 0.080)]))


def bag(tx, xs=9.0):
    """Сумка. xs — где бегунок: −0.24 закрыта, 0.44 раскрыта вся."""
    k = round(float(min(max(xs, -0.24), 0.44)) * 200) / 200
    if ("g", k) in _G:
        return _G[("g", k)]
    g = Geo()
    u, v = np.linspace(0, 2 * pi, NU + 1), np.linspace(0, 1, NV + 1)
    U, V = np.meshgrid(u, v, indexing="ij")
    P = wall(U, V, k)
    N = _norm(P)
    N[0] = N[-1] = un(N[0] + N[-1]) if False else (N[0] + N[-1]) / np.maximum(np.linalg.norm(N[0] + N[-1], axis=-1, keepdims=True), 1e-9)
    if (N[:, NV // 2, :2] * P[:, NV // 2, :2]).sum() < 0:
        N = -N
    x_a, y_a, k_, w_, h_ = tx.r["hide"]
    uv = np.stack([x_a + U / (2 * pi) * w_ * k_, y_a + (1 - V) * h_ * k_], -1)
    g.o = 60
    grid(g, P, N, LEAT, uv)
    I = P - N * 0.004
    g.o = 61
    grid(g, I, -N, LINE)
    # молния по краю: тесьма внутрь и вверх, на ней зубцы
    R_ = rim(u, k)
    c_ = np.stack([-se(np.cos(u), 0.62) * 0.35, -se(np.sin(u), 0.8), 0 * u], -1)
    c_ /= np.linalg.norm(c_, axis=1, keepdims=True)
    up = np.array([0, 0, 1.0])
    g.o = 62
    g.tube(R_ + [0, 0, 0.0005], 0.0034, LEAR, 8)
    T0 = R_ + c_ * 0.002
    T1 = R_ + c_ * 0.0095 + up * 0.0055
    n = np.cross(np.gradient(T0, axis=0), T1 - T0)
    n /= np.linalg.norm(n, axis=1, keepdims=True)
    n = np.where(n[:, 2:3] < 0, -n, n)
    grid(g, np.stack([T0, T1], 1), np.stack([n, n], 1), TAPE)
    grid(g, np.stack([T0, T1], 1) - n[:, None] * 0.0008, -np.stack([n, n], 1), TAPE)
    s = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(T1, axis=0), axis=1))])
    m = int(s[-1] / 0.0052)
    g.o = 63
    for i in range(m):
        q = (i + 0.5) / m * s[-1]
        a = [np.interp(q, s, T1[:, j]) for j in range(3)]
        b = [np.interp(q, s, T0[:, j]) for j in range(3)]
        t = np.array([np.interp(q + 0.002, s, T1[:, j]) - np.interp(q - 0.002, s, T1[:, j]) for j in range(3)])
        t, w_ = un(t), un(np.array(a) - np.array(b))
        z_ = un(np.cross(t, w_))
        g.box((0, 0.0004, 0), (0.0029, 0.0056, 0.0030), BRASS, fr(np.array(a), t, w_, z_))
    # ручки: одна стоит дугой, другая упала наружу
    for s_, H in RUCHKI:
        g.o = 64 + s_
        S_ = spline(H, 64)
        band(g, S_, (0, 0, 1) if False else np.cross(np.gradient(S_, axis=0), np.array([0, 1.0, 0.0]) if s_ > 0 else np.array([0, 0.55, 0.85])) , 0.0105, 0.0125, LEAR)
        for sx in (-1, 1):  # накладка, кольцо, заклёпки
            y = s_ * 0.1440
            M = fr(np.array([sx * (H[-1][0] + 0.001), y, 0.082]), np.array([1.0, 0, 0]), np.array([0, 0, 1.0]), np.array([0, -1.0 * (1 if s_ < 0 else -1), 0]))
            g.box((0, 0, 0.001), (0.030, 0.052, 0.006), LEAR, M, ch=0.002)
            for y_ in (-0.016, 0.004):
                g.lathe([(0, 0.0072), (0.0030, 0.0066), (0.0042, 0.0040)], BRASS, M @ T_(0, y_, 0), 12)
            a = np.linspace(0, 2 * pi, 25)
            g.tube([(M @ np.array([0.0115 * cos(q), 0.024 + 0.0085 * sin(q), 0.0065, 1.0]))[:3] for q in a], 0.0020, BRASS, 6)
    x_ = float(np.clip(k, -0.225, 0.222))
    slider(g, T_(x_, 0, float(rim(np.array([math.acos(np.clip((x_ / A0) ** (1 / 0.62) if x_ > 0 else -((-x_ / A0) ** (1 / 0.62)), -1, 1))]), k)[0, 2]) + 0.006))
    _G[("g", k)] = g.done()
    return _G[("g", k)]


def slider(g, M):
    """Бегунок с язычком: ноль на зубцах, вдоль x."""
    g.box((0, 0, 0.0022), (0.017, 0.0125, 0.0078), BRASS, M, ch=0.0022)
    g.box((0.002, 0, 0.0068), (0.009, 0.0036, 0.0030), BRASS, M, ch=0.001)
    m = M @ T_(0.006, 0, 0.0070) @ R_("y", 24)
    g.box((0.0145, 0, 0), (0.029, 0.0078, 0.0018), BRASS, m, ch=0.0008)
    g.lathe([(0.0022, 0.0012), (0.0022, -0.0012)], TAPE, m @ T_(0.024, 0, 0), 10)

"""Гладкие формы для слоя d11: скруглённые ящики, подушки, стёганая кожа, поверхности по формуле."""
from osnova import *
import kit

_n = lambda v: v / np.maximum(np.linalg.norm(v, axis=-1, keepdims=True), 1e-12)


def grid(g, f, nu, nv, m, uv=None, M=None, flip=False, cu=False, cv=False):
    """Поверхность f(u, v) → x, y, z на сетке; uv — (x0, y0, ширина, высота) на листе рисунков; cu, cv — замкнута по u или v."""
    u, v = np.meshgrid(np.linspace(0, 1, nu + 1), np.linspace(0, 1, nv + 1), indexing="ij")
    P = np.stack(np.broadcast_arrays(*f(u, v)), -1).astype("f8")
    du = np.gradient(np.concatenate([P[-2:-1], P, P[1:2]]), axis=0)[1:-1] if cu else np.gradient(P, axis=0)
    dv = np.gradient(np.concatenate([P[:, -2:-1], P, P[:, 1:2]], 1), axis=1)[:, 1:-1] if cv else np.gradient(P, axis=1)
    N = _n(np.cross(du, dv)) * (-1 if flip else 1)
    n = nv + 1
    a = (np.arange(nu)[:, None] * n + np.arange(nv)).ravel()
    T = np.concatenate([np.stack([a, a + n, a + n + 1], 1), np.stack([a, a + n + 1, a + 1], 1)])
    U = None
    if uv is not None:
        x, y, w, h = uv
        U = np.stack([x + u.ravel() * w, y + v.ravel() * h], 1)
    return g.add(P.reshape(-1, 3), T[:, ::-1] if flip else T, m, N.reshape(-1, 3), U, M)


def rbox(g, c, d, r, m, M=None, n=4, warp=None, uv=None):
    """Ящик со скруглением r. warp(P, N) → P сдвигает точки (подушка, складки); uv — рисунок на верхней грани."""
    h = np.asarray(d, "f8") / 2
    r = min(r, *(h * 0.999))
    M = T_(*c) if M is None else M @ T_(*c)
    q = np.tan(np.linspace(0, pi / 4, n + 1))
    ax = []
    for i in range(3):
        k = max(1, int(2 * (h[i] - r) / max(r * 2.5, h.min() * 0.5))) if warp else 1
        core = np.linspace(-(h[i] - r), h[i] - r, k + 1)
        band = r * np.r_[q[1:n], 1.0]
        ax.append(np.r_[-(h[i] - r) - band[::-1], core, h[i] - r + band])
    for a in range(3):
        b, e = (a + 1) % 3, (a + 2) % 3
        for s_ in (-1, 1):
            u, v = np.meshgrid(ax[b], ax[e], indexing="ij")
            P = np.zeros((*u.shape, 3))
            P[..., a], P[..., b], P[..., e] = s_ * h[a], u, v
            co = np.clip(P, -(h - r), h - r)
            N = _n(P - co)
            V = co + r * N
            if warp:
                V = warp(V, N)
                N = _n(np.cross(np.gradient(V, axis=0), np.gradient(V, axis=1))) * s_
            i, j = u.shape
            t = (np.arange(i - 1)[:, None] * j + np.arange(j - 1)).ravel()
            T = np.concatenate([np.stack([t, t + j, t + j + 1], 1), np.stack([t, t + j + 1, t + 1], 1)])
            U = None
            if uv is not None and a == 2 and s_ > 0:
                x, y, w_, h_ = uv
                U = np.stack([x + (V[..., 0].ravel() / d[0] + 0.5) * w_, y + (0.5 - V[..., 1].ravel() / d[1]) * h_], 1)
            g.add(V.reshape(-1, 3), T if s_ > 0 else T[:, ::-1], m, N.reshape(-1, 3), U, M)
    return g


def rect(tx, name):
    """Место рисунка на листе для grid и rbox."""
    x, y, k, w, h = tx.r[name]
    return x, y, w * k, h * k


def tuft(x, y, w, h, nx, ny, deep=0.05, s=0.16):
    """Стёжка ромбом: глубина в точке (0 — выпукло, меньше — ямка у пуговицы или складка между ними)."""
    dx, dy = w / nx, h / ny
    u, v = x / dx, y / dy
    a, b = (u + v) % 1.0, (u - v) % 1.0
    fold = np.exp(-((np.minimum(a, 1 - a) / 0.09) ** 2)) + np.exp(-((np.minimum(b, 1 - b) / 0.09) ** 2))
    i, j = np.round(u - 0.5) + 0.5, np.round(v - 0.5) + 0.5
    r1 = np.hypot((u - i) * dx, (v - j) * dy)
    r2 = np.hypot((u - np.round(u)) * dx, (v - np.round(v)) * dy)
    pit = np.exp(-((np.minimum(r1, r2) / (s * dx)) ** 2))
    return -deep * (0.42 * np.minimum(fold, 1) + 0.9 * pit)


def buttons(w, h, nx, ny):
    """Где пуговицы у стёжки tuft."""
    dx, dy = w / nx, h / ny
    L = [(i * dx, j * dy) for i in range(-nx, nx + 1) for j in range(-ny, ny + 1)]
    L += [((i + 0.5) * dx, (j + 0.5) * dy) for i in range(-nx, nx) for j in range(-ny, ny)]
    return [(x, y) for x, y in L if abs(x) < w / 2 - 0.2 * dx and abs(y) < h / 2 - 0.2 * dy]


def ribbon(P, W_, k, m, z, k0=0.0):
    """Плоская линия на бумаге от доли k0 до k: ширина своя в каждой точке."""
    s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]
    a, n = int(np.searchsorted(s, k0 * s[-1])), max(3, int(np.searchsorted(s, k * s[-1])))
    a = min(a, n - 3)
    p = P[a:n]
    d = np.gradient(p, axis=0)
    d /= np.maximum(np.linalg.norm(d, axis=1, keepdims=True), 1e-9)
    e = np.stack([-d[:, 1], d[:, 0]], 1) * W_[a:n, None]
    e *= np.minimum(1, (np.arange(len(p)) + 1) / 4)[:, None]
    V = np.zeros((len(p) * 2, 3))
    V[0::2, :2], V[1::2, :2], V[:, 2] = p - e, p + e, z
    i = np.arange(len(p) - 1) * 2
    T = np.concatenate([np.stack([i, i + 2, i + 3], 1), np.stack([i, i + 3, i + 1], 1)])
    return Geo().add(V, T, m, (0, 0, 1)).done()


def stack(g, w, h, z, n, m, M=None, seed=0, t=0.004, jit=0.012, bend=0.0, group=6):
    """Стопка листов: пачки по group листов чуть сдвинуты и повёрнуты, край живой. Возвращает высоту."""
    q = rnd(seed)
    M = np.eye(4) if M is None else M
    for i in range(0, n, group):
        k = min(group, n - i) * t
        g.box((0, 0, k / 2), (w, h, k * 0.86), m, M @ T_(q.normal(0, jit), q.normal(0, jit), z) @ R_("z", q.normal(0, 0.5)))
        z += k
    return z


def scr(w, h, seed=0, s=60, oct_=4):
    """Мягкий шум 0…1 листом h × w."""
    from nebo11 import fbm

    return fbm(h, w, s, seed, oct_)


def noise_img(a, amp, seed=0, s=40, oct_=4):
    """Подмешать шум в рисунок RGB (массив u1)."""
    n = scr(a.shape[1], a.shape[0], seed, s, oct_)[..., None] - 0.5
    return np.clip(a.astype("f4") * (1 + amp * 2 * n), 0, 255).astype("u1")


def skleit(X):
    """Склеить вещи [(геометрия, место)] в одну: неподвижное считается один раз."""
    V, N, U, T, G, O, a, o = [], [], [], [], [], [], 0, 0
    for g, M in X:
        v, n = np.asarray(g["V"], "f8"), np.asarray(g["N"], "f8")
        if M is not None:
            v = v @ M[:3, :3].T + M[:3, 3]
            n = n @ np.linalg.inv(M[:3, :3])
            n = n / np.maximum(np.linalg.norm(n, axis=1, keepdims=True), 1e-9)
        V.append(v), N.append(n), U.append(g["U"]), T.append(np.asarray(g["T"]) + a), G.append(g["G"])
        k = np.asarray(g["O"])
        O.append(k + o)
        a, o = a + len(v), o + (int(k.max()) + 1 if len(k) else 1)
    return dict(V=np.concatenate(V), N=np.concatenate(N), U=np.concatenate(U), T=np.concatenate(T), G=np.concatenate(G), O=np.concatenate(O))

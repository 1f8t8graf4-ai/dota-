"""Рисунок по скелету: плоская заливка, одна граница тени, тонкие линии, световой штрих.

Сетка здесь только подсказка, где какая линия. Кадр кисти получается картинкой с прозрачностью,
которую сцены двигают как обычный рисунок.
"""
import os
import cv2
import numba as nb
import numpy as np

POD = os.environ.get("POD", "pod")
u = lambda a: np.asarray(a, "f8") / np.linalg.norm(a)


@nb.njit(cache=True, fastmath=True)
def raster(P, N, T, G, W, H):
    """Буфер глубины: ближняя точка, нормаль, номер детали."""
    Z = np.full((H, W), 1e9, np.float32)
    M = np.zeros((H, W, 3), np.float32)
    I = np.full((H, W), -1, np.int32)
    for i in range(len(T)):
        a, b, c = T[i]
        x0, y0, z0 = P[a]
        x1, y1, z1 = P[b]
        x2, y2, z2 = P[c]
        d = (x1 - x0) * (y2 - y0) - (x2 - x0) * (y1 - y0)
        if abs(d) < 1e-9:
            continue
        X0, X1 = max(0, int(min(x0, x1, x2))), min(W - 1, int(max(x0, x1, x2)) + 1)
        Y0, Y1 = max(0, int(min(y0, y1, y2))), min(H - 1, int(max(y0, y1, y2)) + 1)
        for y in range(Y0, Y1 + 1):
            for x in range(X0, X1 + 1):
                w1 = ((x - x0) * (y2 - y0) - (x2 - x0) * (y - y0)) / d
                w2 = ((x1 - x0) * (y - y0) - (x - x0) * (y1 - y0)) / d
                w0 = 1 - w1 - w2
                if w0 < -1e-4 or w1 < -1e-4 or w2 < -1e-4:
                    continue
                z = w0 * z0 + w1 * z1 + w2 * z2
                if z < Z[y, x]:
                    Z[y, x] = z
                    I[y, x] = G[i]
                    for k in range(3):
                        M[y, x, k] = w0 * N[a, k] + w1 * N[b, k] + w2 * N[c, k]
    return Z, M, I


def normals(v, t):
    a, b, c = v[t[:, 0]], v[t[:, 1]], v[t[:, 2]]
    f = np.cross(b - a, c - a)
    n = np.zeros_like(v)
    for i in range(3):
        np.add.at(n, t[:, i], f)
    return n / np.maximum(np.linalg.norm(n, axis=1, keepdims=True), 1e-12)


class Mesh:
    def __init__(self):
        self.v, self.t, self.g, self.n, self.o = [], [], [], [], 0

    def add(self, v, t, g, n=None):
        v, t = np.asarray(v, "f8"), np.asarray(t, "i4")
        self.v.append(v)
        self.n.append(normals(v, t) if n is None else n)
        self.t.append(t + self.o)
        self.g.append(np.full(len(t), g, "i4") if np.isscalar(g) else g)
        self.o += len(v)
        return self

    def done(self):
        return np.concatenate(self.v), np.concatenate(self.n), np.concatenate(self.t).astype("i4"), np.concatenate(self.g).astype("i4")


def grid(fn, nu, nv, wrap=True):
    """Поверхность fn(i/nu, j/nv) -> точка."""
    v = np.array([fn(i / nu, j / (nv - 1)) for j in range(nv) for i in range(nu if wrap else nu + 1)])
    m = nu if wrap else nu + 1
    t = []
    for j in range(nv - 1):
        for i in range(nu):
            a, b = j * m + i, j * m + (i + 1) % m if wrap else j * m + i + 1
            t += [(a, b, a + m), (b, b + m, a + m)]
    return v, np.array(t)


def lathe(prof, p, d, nu=64, curve=0):
    """Тело вращения: prof = [(радиус, вдоль оси)], ось p + d·h."""
    d = u(d)
    if curve:
        from scipy.interpolate import PchipInterpolator as Pc

        q = np.asarray(prof, "f8")
        k = np.r_[0, np.cumsum(np.hypot(*np.diff(q, axis=0).T))]
        x = np.linspace(0, k[-1], curve)
        prof = np.stack([Pc(k, q[:, 0])(x), Pc(k, q[:, 1])(x)], 1)
    a = u(np.cross(d, [0.3, 0.9, 0.2]))
    b = np.cross(d, a)
    prof = np.asarray(prof, "f8")
    v = np.concatenate([p + d * h + r * (np.cos(np.arange(nu) / nu * 2 * np.pi)[:, None] * a + np.sin(np.arange(nu) / nu * 2 * np.pi)[:, None] * b) for r, h in prof])
    t = []
    for j in range(len(prof) - 1):
        i = np.arange(nu)
        k = (i + 1) % nu
        t += [np.stack([j * nu + i, j * nu + k, (j + 1) * nu + i], 1), np.stack([j * nu + k, (j + 1) * nu + k, (j + 1) * nu + i], 1)]
    return v, np.concatenate(t)


def box(M, s):
    """Ящик s=(x,y,z) в системе M, грани с резкими рёбрами."""
    v, t, n = [], [], []
    for ax in range(3):
        for sg in (-1, 1):
            b, c = (ax + 1) % 3, (ax + 2) % 3
            q = np.zeros((4, 3))
            q[:, ax] = sg * s[ax] / 2
            q[:, b] = np.array([-1, 1, 1, -1]) * s[b] / 2
            q[:, c] = np.array([-1, -1, 1, 1]) * s[c] / 2
            o = len(v)
            m = np.zeros(3)
            m[ax] = sg
            v += list(q)
            n += [m] * 4
            t += [(o, o + 1, o + 2), (o, o + 2, o + 3)]
    v, n = np.array(v), np.array(n)
    return v @ M[:3, :3].T + M[:3, 3], np.array(t), n @ M[:3, :3].T


def hexc(h):
    h = h.lstrip("#")
    return np.array([int(h[i : i + 2], 16) for i in (4, 2, 0)], "f4")  # BGR


# краски: свет, основа, тень, линия, штрих, отсвет
SKIN = dict(lt="f8cf9f", md="e9a87c", sh="a9565a", ln="6d2c37", hi="fff0cf", bk="ff8d6a")
SKIN2 = dict(lt="f0c096", md="d99a72", sh="96504f", ln="5e2a33", hi="ffe9c6", bk="e98a78")
NAIL = dict(lt="ffdcc0", md="f3b394", sh="c2746c", ln="9a4b4b", hi="fff8ea", bk="f3b394")
WHITE = dict(lt="ffffff", md="eef0f6", sh="a3b1d0", ln="5d6b91", hi="ffffff", bk="cfe0ff", hiw=0)
NAVY = dict(lt="35508c", md="22386a", sh="111c40", ln="0a1128", hi="8fb0ea", bk="3c5fae", hiw=0, seam=(9, 5, 0.75))
COAL = dict(lt="4a4f63", md="2f3345", sh="171a28", ln="0c0e18", hi="aab4d6", bk="4d5b88", hiw=0, seam=(9, 5, 0.75))


def smooth(a, m, s):
    """Размыть a внутри маски m."""
    w = cv2.GaussianBlur(m, (0, 0), s)
    b = cv2.GaussianBlur(a * (m[..., None] if a.ndim == 3 else m), (0, 0), s)
    return b / np.maximum(w[..., None] if a.ndim == 3 else w, 1e-4)


def step(x, a, b):
    k = np.clip((x - a) / (b - a), 0, 1)
    return k * k * (3 - 2 * k)


def draw(mesh, mats, view, up, size, scale, light=(-0.55, 0.62, 0.56), centre=(0, 0, 0), ss=2, lines=(), persp=0.0, line_w=1.0, shadow=True, zones=None, tag=None):
    """mesh — (v, n, t, g). view — куда смотрим, up — верх. size — (ш, в), scale — пикселей на метр."""
    v, n, t, g = mesh
    W, H = size[0] * ss, size[1] * ss
    f = u(view)
    r = u(np.cross(f, up))
    q = np.cross(r, f)
    R = np.stack([r, q, -f])
    c = (v - np.asarray(centre)) @ R.T
    k = 1 / (1 - c[:, 2:] * persp)
    P = np.empty((len(v), 3), "f8")
    P[:, 0] = W / 2 + c[:, 0] * k[:, 0] * scale * ss
    P[:, 1] = H / 2 - c[:, 1] * k[:, 0] * scale * ss
    P[:, 2] = -c[:, 2] * 1000
    M = (n @ R.T).astype("f4")
    Z, B, I = raster(P, M, t, g, W, H)
    hit = I >= 0
    B /= np.maximum(np.linalg.norm(B, axis=2, keepdims=True), 1e-6)
    B[B[..., 2] < 0] *= -1
    L = u(light).astype("f4")
    col = np.zeros((H, W, 3), "f4")
    s = ss * scale / 6000.0  # размер штриха идёт за размером рисунка
    zone = I if zones is None else zones(I)
    lit = np.zeros((H, W), "f4")
    # свет от лампы: тень одной детали на другой
    cast = np.zeros((H, W), "f4")
    if shadow:
        lr = u(np.cross(-L, [0, 1, 0.01]))
        lu = np.cross(lr, -L)
        Q = np.stack([lr, lu, L.astype("f8")])
        k2 = 0.5 * scale * ss
        p = c @ Q.T
        lo = p[:, :2].min(0)
        S = np.empty_like(P)
        S[:, 0] = (p[:, 0] - lo[0]) * k2 + 4
        S[:, 1] = (p[:, 1] - lo[1]) * k2 + 4
        S[:, 2] = -p[:, 2] * 1000
        w2, h2 = int(S[:, 0].max()) + 6, int(S[:, 1].max()) + 6
        ZL, _, _ = raster(S, M, t, g, w2, h2)
        yy, xx = np.nonzero(hit)
        z = -Z[yy, xx] / 1000
        kk = 1 / (1 - z * persp)
        cx, cy = (xx - W / 2) / (scale * ss) / kk, (H / 2 - yy) / (scale * ss) / kk
        q3 = np.stack([cx, cy, z], 1) @ Q.T
        sx = np.clip(((q3[:, 0] - lo[0]) * k2 + 4).astype(int), 0, w2 - 1)
        sy = np.clip(((q3[:, 1] - lo[1]) * k2 + 4).astype(int), 0, h2 - 1)
        cast[yy, xx] = (-q3[:, 2] * 1000 - ZL[sy, sx] > 2.2).astype("f4")
    for a in np.unique(zone[hit]):
        m = (zone == a) & hit
        gid = int(np.bincount(I[m]).argmax())
        C = mats[gid]
        ys, xs = np.nonzero(m)
        pad = int(26 * s) + 4
        y0, y1, x0, x1 = max(0, ys.min() - pad), min(H, ys.max() + pad), max(0, xs.min() - pad), min(W, xs.max() + pad)
        mm = m[y0:y1, x0:x1].astype("f4")
        nn = B[y0:y1, x0:x1]
        hard = C.get("hard", False)
        n1 = nn if hard else smooth(nn, mm, max(1.0, 7 * s))
        n2 = nn if hard else smooth(nn, mm, max(1.0, 16 * s))
        l1, l2 = n1 @ L, n2 @ L
        cs = cast[y0:y1, x0:x1]
        cs = cs * (nn @ L > 0.16)  # на скользящем свету карта теней рвётся
        cs = step(smooth(cs.astype("f4"), mm, max(1.0, 5.5 * s)), 0.44, 0.56)
        w = 0.018 if hard else 0.022 / max(s, 0.3) * 0.6
        tr = C.get("term", 0.10)
        sh = 1 - step(l1, tr - w, tr + w)
        sh = np.maximum(sh, cs)[..., None]
        lt, md, sd, ln, hi, bk = (hexc(C[k]) for k in ("lt", "md", "sh", "ln", "hi", "bk"))
        base = md + (lt - md) * step(l2, 0.25, 0.95)[..., None]
        dark = sd + (md - sd) * 0.30 * step(l2, -0.5, 0.35)[..., None]
        x = base * (1 - sh) + dark * sh
        # отсвет вдоль тёмного края и световой штрих вдоль светлого
        if not hard:
            e = n1[..., 2]
            sd2 = (n1[..., 0] * L[0] + n1[..., 1] * L[1]) / np.hypot(L[0], L[1])
            bk_ = step(-sd2, 0.62, 0.70) * C.get("bkw", 0.42) * (1 - cs)
            x = x * (1 - bk_[..., None]) + bk * bk_[..., None]
            far = 1 - step(cv2.GaussianBlur(sh[..., 0], (0, 0), max(1.0, 5 * s)), 0.02, 0.10)  # штрих не лезет в тень
            h0, h1 = C.get("band", (0.70, 0.86))
            hi_ = step(sd2, h0, h0 + 0.03) * step(h1 - sd2, 0.0, 0.03) * far * C.get("hiw", 0.75)
            x = x * (1 - hi_[..., None]) + hi * hi_[..., None]
        sub = col[y0:y1, x0:x1]
        sub[mm > 0] = x[mm > 0]
    # линии там, где одна деталь заходит за другую
    Zf = np.where(hit, Z, 1e6).astype("f4")
    rr = max(1, int(round(2.6 * s * line_w)))
    K = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * rr + 1, 2 * rr + 1))
    near = cv2.erode(Zf, K)
    dz = Zf - near
    e = np.where(hit, step(dz, 1.6, 4.2), 0).astype("f4")
    # плоскости под острым углом сами дают перепад — убираем
    e *= np.clip(1.3 - np.clip((0.42 - B[..., 2]) / 0.42, 0, 1) * 1.2, 0, 1)
    e = cv2.GaussianBlur(e, (0, 0), max(0.6, 0.9 * s))
    e = step(e, 0.30, 0.75)
    lc = np.zeros((H, W, 3), "f4")
    for a in np.unique(I[hit]):
        lc[I == a] = hexc(mats[a]["ln"])
    col = col * (1 - e[..., None]) + lc * e[..., None]
    al = hit.astype("f4")
    # контур: чуть глаже сетки и тонкая линия того же тона
    al = step(cv2.GaussianBlur(al, (0, 0), max(0.7, 1.6 * s)), 0.40, 0.60)
    hole = ~hit & (al > 0)
    if hole.any():
        f1 = cv2.GaussianBlur(col * hit[..., None], (0, 0), 3 * s + 1)
        w1 = cv2.GaussianBlur(hit.astype("f4"), (0, 0), 3 * s + 1)
        col[hole] = (f1 / np.maximum(w1, 1e-4)[..., None])[hole]
    for a in np.unique(I[hit]):
        C = mats[a]
        if not C.get("seam"):
            continue
        m = (cv2.GaussianBlur((I == a).astype("f4"), (0, 0), 3 * s + 0.6) > 0.5).astype("u1")
        d = cv2.GaussianBlur(cv2.distanceTransform(m, cv2.DIST_L2, 5), (0, 0), 1.5 * s + 0.5)
        gy, gx = cv2.Sobel(d, cv2.CV_32F, 0, 1, ksize=5), cv2.Sobel(d, cv2.CV_32F, 1, 0, ksize=5)
        q = np.hypot(gx, gy) + 1e-6
        f_ = (-gx * L[0] + gy * L[1]) / q / np.hypot(L[0], L[1])
        f_ = cv2.GaussianBlur(f_, (0, 0), 4 * s + 0.5)
        o, w_ = C["seam"][0] * s, C["seam"][1] * s
        k = step(d, o - 0.8, o + 0.4) * step(o + w_ - d, -0.4, 0.8) * step(f_, 0.55, 0.75) * C["seam"][2]
        col = col * (1 - k[..., None]) + hexc(C["hi"]) * k[..., None]
    im = np.dstack([np.clip(col, 0, 255) * al[..., None], al * 255])
    im = cv2.resize(im, size, interpolation=cv2.INTER_AREA)
    to2d = lambda p: ((lambda c_: (size[0] / 2 + c_[..., 0] / (1 - c_[..., 2] * persp) * scale, size[1] / 2 - c_[..., 1] / (1 - c_[..., 2] * persp) * scale, c_[..., 2]))((np.asarray(p, "f8") - np.asarray(centre)) @ R.T))
    return im.astype("u1"), to2d, (Z, I)

"""Рисованные люди «Завтра» на объёме (2.5D).

Голова и тело заданы объёмом: сечения по высоте (полуширина, глубина спереди и сзади,
квадратность) и выпуклости по центру лица (нос, губы, подбородок). Сам объём на экран
не попадает. Из него берутся только видимые области, контуры, тень от формы и падающая
тень, и всё это превращается в плоские векторные формы skia. Черты лица (глаза, брови,
рот, щетина) нарисованы векторами в плоскости анфаса и натянуты на объём, поэтому при
повороте и при любом свете это тот же человек.

Генераторы изображений не используются. Картинок на входе нет.

Оси мира: x вправо, y вниз, z к зрителю. Единица — примерно 1 мм у взрослого человека
(голова от макушки до подбородка ≈ 236).
"""

import ctypes, os, subprocess
from math import sin, cos, pi, radians, sqrt
import numpy as np
import cv2, skia
from scipy.interpolate import PchipInterpolator
from skimage import measure

cv2.setNumThreads(2)
HERE = os.path.dirname(os.path.abspath(__file__))


# ---------- маленькие помощники ----------

def curve(points):
    """Плавная функция по опорным точкам [(y, значение), ...]."""
    ys, vs = zip(*points)
    f = PchipInterpolator(np.array(ys, float), np.array(vs, float), extrapolate=True)
    lo, hi = ys[0], ys[-1]
    return lambda y: f(np.clip(y, lo, hi))


def smooth(x, a, b):
    t = np.clip((np.asarray(x, float) - a) / (b - a), 0, 1)
    return t * t * (3 - 2 * t)


def gauss(x, s):
    return np.exp(-((np.asarray(x, float) / s) ** 2))


def rot(yaw=0.0, pitch=0.0, roll=0.0):
    """Поворот: сначала вокруг вертикали (yaw > 0 — лицо смотрит вправо по кадру),
    потом кивок (pitch > 0 — вниз), потом наклон к плечу (roll > 0 — по часовой)."""
    a, b, c = radians(yaw), radians(pitch), radians(roll)
    Ry = np.array([[cos(a), 0, sin(a)], [0, 1, 0], [-sin(a), 0, cos(a)]])
    Rx = np.array([[1, 0, 0], [0, cos(b), sin(b)], [0, -sin(b), cos(b)]])
    Rz = np.array([[cos(c), -sin(c), 0], [sin(c), cos(c), 0], [0, 0, 1]])
    return Rz @ Rx @ Ry


def unit(v):
    v = np.asarray(v, float)
    return v / np.linalg.norm(v)


def hexc(h, a=1.0):
    h = h.lstrip("#")
    return np.array([int(h[i : i + 2], 16) / 255 for i in (0, 2, 4)] + [a])


def col4(rgb, a=1.0):
    r, g, b = [int(np.clip(v, 0, 1) * 255 + 0.5) for v in rgb[:3]]
    return skia.Color4f(r / 255, g / 255, b / 255, a)


def mix(a, b, t):
    return np.asarray(a) * (1 - t) + np.asarray(b) * t


# ---------- z-буфер ----------

_LIB = None


def lib():
    global _LIB
    if _LIB is None:
        cache = os.environ.get("RIG_CACHE", "/tmp")
        so = os.path.join(cache, "zbuf_misha.so")
        src = os.path.join(HERE, "zbuf.cpp")
        if not os.path.exists(so) or os.path.getmtime(so) < os.path.getmtime(src):
            subprocess.check_call(["g++", "-O3", "-shared", "-fPIC", "-o", so, src])
        _LIB = ctypes.CDLL(so)
        _LIB.zr.argtypes = [ctypes.c_int] * 3 + [ctypes.c_void_p] * 6 + [ctypes.c_int]
    return _LIB


def zraster(w, h, tri, attrs=None, ids=None, depth=None):
    """tri: (n,3,3) экранные x, y и глубина (больше — ближе). attrs: (n,3,k)."""
    tri = np.ascontiguousarray(tri, np.float32)
    n = len(tri)
    if depth is None:
        depth = np.full((h, w), -1e30, np.float32)
    idb = np.full((h, w), -1, np.int32) if ids is not None else None
    na = 0 if attrs is None else attrs.shape[2]
    at = None if attrs is None else np.ascontiguousarray(attrs, np.float32)
    ab = np.zeros((h, w, max(na, 1)), np.float32)
    idsa = None if ids is None else np.ascontiguousarray(ids, np.int32)
    lib().zr(
        w, h, n, tri.ctypes.data,
        None if at is None else at.ctypes.data,
        None if idsa is None else idsa.ctypes.data,
        depth.ctypes.data,
        None if idb is None else idb.ctypes.data,
        ab.ctypes.data, na,
    )
    return depth, idb, ab


# ---------- контуры из масок ----------

def mask_path(mask, ox, oy, ss, sigma=0.9, level=0.5):
    """Маска в буфере с запасом ss → векторный путь в координатах кадра."""
    ys, xs = np.nonzero(mask)
    path = skia.Path()
    path.setFillType(skia.PathFillType.kEvenOdd)
    if len(xs) == 0:
        return path
    pad = int(3 * sigma + 3)
    y0, y1 = max(0, ys.min() - pad), min(mask.shape[0], ys.max() + pad + 1)
    x0, x1 = max(0, xs.min() - pad), min(mask.shape[1], xs.max() + pad + 1)
    m = mask[y0:y1, x0:x1].astype(np.float32)
    if sigma > 0:
        m = cv2.GaussianBlur(m, (0, 0), sigma)
    m = np.pad(m, 1)
    if m.max() < level:
        return path
    for cnt in measure.find_contours(m, level):
        if len(cnt) < 4:
            continue
        yy = oy + (cnt[:, 0] - 1 + y0 + 0.5) / ss
        xx = ox + (cnt[:, 1] - 1 + x0 + 0.5) / ss
        path.moveTo(float(xx[0]), float(yy[0]))
        for x, y in zip(xx[1:], yy[1:]):
            path.lineTo(float(x), float(y))
        path.close()
    return path


# ---------- камеры ----------

class Ortho:
    """Плоская камера для листа персонажа: масштаб s, центр (cx, cy) в кадре."""

    persp = False

    def __init__(self, cx, cy, s, R=None, at=(0, 0, 0)):
        self.cx, self.cy, self.s = cx, cy, s
        self.R = np.eye(3) if R is None else R
        self.at = np.asarray(at, float)

    def cam(self, P):
        return (np.asarray(P) - self.at) @ self.R.T

    def proj(self, P):
        c = self.cam(P)
        return np.stack([self.cx + self.s * c[..., 0], self.cy + self.s * c[..., 1], c[..., 2]], -1)

    def unproj(self, x, y, d):
        c = np.stack([(x - self.cx) / self.s, (y - self.cy) / self.s, d], -1)
        return c @ self.R + self.at

    def view_dir(self, P):
        v = np.zeros(np.shape(P))
        v[...] = self.R[2]
        return v


class Persp:
    """Камера с перспективой. pos — где стоит, look — куда смотрит, f — фокус в пикселях."""

    persp = True

    def __init__(self, pos, look, f, cx, cy, roll=0.0, up=(0, -1, 0)):
        self.pos = np.asarray(pos, float)
        fwd = unit(np.asarray(look, float) - self.pos)
        right = unit(np.cross(fwd, -np.asarray(up, float)))
        down = np.cross(right, fwd)  # мир: y вниз
        # камера смотрит вдоль -z, поэтому третья ось — назад
        R = np.stack([right, down, -fwd])
        if roll:
            R = rot(0, 0, roll) @ R
        self.R, self.f, self.cx, self.cy = R, f, cx, cy

    def cam(self, P):
        return (np.asarray(P) - self.pos) @ self.R.T

    def proj(self, P):
        c = self.cam(P)
        dist = np.maximum(-c[..., 2], 1e-3)
        return np.stack(
            [self.cx + self.f * c[..., 0] / dist, self.cy + self.f * c[..., 1] / dist, 1.0 / dist], -1
        )

    def unproj(self, x, y, d):
        dist = 1.0 / np.maximum(d, 1e-9)
        c = np.stack([(x - self.cx) * dist / self.f, (y - self.cy) * dist / self.f, -dist], -1)
        return c @ self.R + self.pos

    def view_dir(self, P):
        v = self.pos - np.asarray(P)
        return v / np.maximum(np.linalg.norm(v, axis=-1, keepdims=True), 1e-9)

    def scale_at(self, P):
        """Сколько пикселей в одной единице на этой глубине."""
        c = self.cam(P)
        return self.f / max(-c[2], 1e-3)


# ---------- сетки ----------

class Mesh:
    """Сетка R×T (замкнута по T), вершины в своих координатах части тела."""

    def __init__(self, V, part, closed=True, N=None):
        self.V = np.asarray(V, float)
        self.part = part
        self.closed = closed
        self.N = self.normals() if N is None else N

    def normals(self):
        V = self.V
        if self.closed:
            dt = np.roll(V, -1, 1) - np.roll(V, 1, 1)
        else:
            dt = np.gradient(V, axis=1)
        dy = np.gradient(V, axis=0)
        n = np.cross(dt, dy)
        ln = np.linalg.norm(n, axis=-1, keepdims=True)
        n = n / np.maximum(ln, 1e-9)
        return n

    def tris(self):
        R, T = self.V.shape[:2]
        i, j = np.meshgrid(np.arange(R - 1), np.arange(T if self.closed else T - 1), indexing="ij")
        j1 = (j + 1) % T
        a = np.stack([i * T + j, (i + 1) * T + j, i * T + j1], -1).reshape(-1, 3)
        b = np.stack([i * T + j1, (i + 1) * T + j, (i + 1) * T + j1], -1).reshape(-1, 3)
        return np.concatenate([a, b])


def lathe(ys, sec, T=144):
    """Тело вращения с переменным сечением: sec(y, t) → (x, z) для углов t (0 — спереди)."""
    t = np.linspace(0, 2 * pi, T, endpoint=False)
    rows = []
    for y in ys:
        x, z = sec(y, t)
        rows.append(np.stack([x, np.full_like(t, y), z], -1))
    return np.stack(rows)


def spow(u, p):
    return np.sign(u) * np.abs(u) ** p


def superellipse(a, f, b, n, t):
    """Сечение: полуширина a, глубина вперёд f и назад b, квадратность n (2 — эллипс)."""
    s, c = np.sin(t), np.cos(t)
    x = a * spow(s, 2 / n)
    z = np.where(c >= 0, f, b) * spow(c, 2 / n)
    return x, z


# ---------- сцена из частей и отрисовка ----------

class Part:
    """Часть тела в мире: сетка, поворот R, сдвиг t, номер области id."""

    def __init__(self, mesh, R, t, pid, name):
        self.mesh, self.R, self.t, self.pid, self.name = mesh, R, np.asarray(t, float), pid, name

    def world(self, P=None):
        P = self.mesh.V if P is None else P
        return P @ self.R.T + self.t

    def wnormals(self):
        return self.mesh.N @ self.R.T


class Frame:
    """Один кадр персонажей: растеризация объёма, тени, области → векторные формы."""

    def __init__(self, cam, box, ss=2.0):
        # box — прямоугольник кадра, который считаем (x0, y0, x1, y1)
        self.cam, self.ss = cam, ss
        self.x0, self.y0 = int(np.floor(box[0])), int(np.floor(box[1]))
        self.w = max(8, int(np.ceil((box[2] - self.x0) * ss)))
        self.h = max(8, int(np.ceil((box[3] - self.y0) * ss)))
        self.parts = []

    def add(self, part):
        part.pid = len(self.parts)
        self.parts.append(part)
        return part

    def build(self, light, shadow_res=1400):
        tris, attrs, ids, worlds = [], [], [], []
        for p in self.parts:
            W = p.world()
            N = p.wnormals()
            L = p.mesh.V
            S = self.cam.proj(W)
            S[..., 0] = (S[..., 0] - self.x0) * self.ss
            S[..., 1] = (S[..., 1] - self.y0) * self.ss
            idx = p.mesh.tris()
            flatS = S.reshape(-1, 3)
            A = np.concatenate([N, L], -1).reshape(-1, 6)
            tris.append(flatS[idx])
            attrs.append(A[idx])
            ids.append(np.full(len(idx), p.pid, np.int32))
            worlds.append(W.reshape(-1, 3)[idx])
        tri = np.concatenate(tris)
        att = np.concatenate(attrs)
        idv = np.concatenate(ids)
        wt = np.concatenate(worlds)
        depth, idb, ab = zraster(self.w, self.h, tri, att, idv)
        self.depth, self.id, self.attr = depth, idb, ab
        self.N = ab[..., :3]
        nl = np.linalg.norm(self.N, axis=-1, keepdims=True)
        self.N = self.N / np.maximum(nl, 1e-9)
        self.L = ab[..., 3:6]
        # мировые координаты видимых точек
        yy, xx = np.mgrid[0 : self.h, 0 : self.w]
        sx = self.x0 + (xx + 0.5) / self.ss
        sy = self.y0 + (yy + 0.5) / self.ss
        self.P = self.cam.unproj(sx, sy, depth)
        self.V = self.cam.view_dir(self.P)
        self.light = unit(light)
        self.ndl_raw = np.einsum("hwk,k->hw", self.N, self.light)
        # для рисованной тени — сглаженные нормали: крупные простые пятна вместо ряби
        self.ndl = self.soft_ndl(self.ndl_raw)
        self.cast = self._shadow(wt, shadow_res)

    def soft_ndl(self, ndl, px=5.0):
        import cv2
        m = (self.id >= 0).astype(np.float32)
        sig = px * self.ss
        a = cv2.GaussianBlur(np.where(self.id >= 0, ndl, 0).astype(np.float32), (0, 0), sig)
        b = cv2.GaussianBlur(m, (0, 0), sig)
        out = a / np.maximum(b, 1e-4)
        return np.where(self.id >= 0, out, ndl)

    def islands(self, mask, min_px=60):
        """Убрать мелкие пятна тени: художник их не рисует."""
        import cv2
        n, lab, st, _ = cv2.connectedComponentsWithStats(mask.astype(np.uint8), 8)
        keep = np.zeros(n, bool)
        keep[1:] = st[1:, cv2.CC_STAT_AREA] >= min_px * self.ss * self.ss
        return keep[lab]

    def _shadow(self, wt, res):
        """Падающая тень: глубина со стороны света и сравнение для каждой видимой точки."""
        Lz = self.light
        up = np.array([0, -1, 0.0]) if abs(Lz[1]) < 0.9 else np.array([0, 0, 1.0])
        right = unit(np.cross(up, Lz))
        upv = np.cross(Lz, right)
        M = np.stack([right, upv, Lz])
        Q = wt @ M.T
        lo = Q[..., :2].reshape(-1, 2).min(0)
        hi = Q[..., :2].reshape(-1, 2).max(0)
        span = max(hi - lo) + 1e-6
        k = (res - 4) / span
        S = np.empty_like(Q)
        S[..., 0] = (Q[..., 0] - lo[0]) * k + 2
        S[..., 1] = (Q[..., 1] - lo[1]) * k + 2
        S[..., 2] = Q[..., 2]
        dmap, _, _ = zraster(res, res, S)
        mask = self.id >= 0
        q = self.P @ M.T
        q = np.nan_to_num(q)
        u = np.clip(((q[..., 0] - lo[0]) * k + 2), 0, res - 1).astype(int)
        v = np.clip(((q[..., 1] - lo[1]) * k + 2), 0, res - 1).astype(int)
        # запас против «ряби»: чем ближе к касательной, тем больше
        bias = 2.5 + 6.0 * (1 - np.clip(self.ndl_raw, 0, 1))
        sh = (dmap[v, u] > q[..., 2] + bias) & mask
        return sh

    # --- области ---

    def region(self, sel):
        return sel & (self.id >= 0)

    def path(self, mask, sigma=0.9):
        return mask_path(mask, self.x0, self.y0, self.ss, sigma * self.ss / 2)

    def lit(self, k=0.08):
        """1 — освещено ключевым светом, 0 — в тени (форма или падающая тень)."""
        return (self.ndl > k) & ~self.cast

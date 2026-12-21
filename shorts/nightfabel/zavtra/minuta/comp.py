"""Сборка кадра из слоёв рендера. Камера едет по настоящей глубине, свет меняется по группам."""
import os, json, math
from functools import lru_cache
from pathlib import Path
import numpy as np, cv2, OpenEXR
from numba import njit
from scipy.ndimage import distance_transform_edt

A = Path(os.environ["NF_ASSETS"])
OUT = Path(os.environ.get("NF_OUT", A / "R"))
W, H = 1080, 1920
cv2.setNumThreads(int(os.getenv("NF_CV", 1)))


def S(t, a=0.0, b=1.0):
    x = min(1.0, max(0.0, (t - a) / (b - a)))
    return x * x * (3 - 2 * x)


def lerp(a, b, k):
    return a + (b - a) * k


def ease(t, a=0.0, b=1.0, p=3.0):
    """Быстрый старт и мягкая остановка."""
    x = min(1.0, max(0.0, (t - a) / (b - a)))
    return 1 - (1 - x) ** p


def _exr(p):
    with OpenEXR.File(str(p)) as e:
        c = e.channels()
        return np.asarray(next(iter(c.values())).pixels, "f4")


class Cam:
    def __init__(s, eye, target=None, fov=40.0, roll=0.0, rot=None, w=W, h=H, f=None):
        s.eye = np.asarray(eye, "f8")
        s.w, s.h = w, h
        s.f = f if f else h / 2 / math.tan(math.radians(fov / 2))
        if rot is not None:
            s.R = np.asarray(rot, "f8")
        else:
            d = np.asarray(target, "f8") - s.eye
            z = -d / np.linalg.norm(d)
            x = np.cross((0, 0, 1.0), z)
            x /= np.linalg.norm(x)
            y = np.cross(z, x)
            a = math.radians(roll)
            s.R = np.stack([x * math.cos(a) + y * math.sin(a), y * math.cos(a) - x * math.sin(a), z], 1)

    def project(s, p):
        q = s.R.T @ (np.asarray(p, "f8") - s.eye)
        return s.w / 2 + s.f * q[0] / -q[2], s.h / 2 - s.f * q[1] / -q[2]

    def scale(s, p):
        """Точек на метр в глубине p."""
        q = s.R.T @ (np.asarray(p, "f8") - s.eye)
        return s.f / -q[2]


@njit(cache=True, fastmath=True)
def _solve(mx, my, D, step, sw, sh, fs, A, b, ft, tw, th, it):
    """Для каждой точки кадра находит точку исходного слоя: s + (q - P(s))."""
    n, m = mx.shape
    dh, dw = D.shape
    kx = dw / sw
    ky = dh / sh
    for j in range(n):
        for i in range(m):
            qx = (i + 0.5) * step
            qy = (j + 0.5) * step
            sx = mx[j, i]
            sy = my[j, i]
            for _ in range(it):
                u = min(max(sx * kx - 0.5, 0.0), dw - 1.001)
                v = min(max(sy * ky - 0.5, 0.0), dh - 1.001)
                x0 = int(u)
                y0 = int(v)
                fx = u - x0
                fy = v - y0
                z = (D[y0, x0] * (1 - fx) + D[y0, x0 + 1] * fx) * (1 - fy) + (D[y0 + 1, x0] * (1 - fx) + D[y0 + 1, x0 + 1] * fx) * fy
                X = (sx - sw * 0.5) / fs * z
                Y = -(sy - sh * 0.5) / fs * z
                Z = -z
                x = A[0, 0] * X + A[0, 1] * Y + A[0, 2] * Z + b[0]
                y = A[1, 0] * X + A[1, 1] * Y + A[1, 2] * Z + b[1]
                w = -(A[2, 0] * X + A[2, 1] * Y + A[2, 2] * Z + b[2])
                if w < 1e-3:
                    w = 1e-3
                px = tw * 0.5 + ft * x / w
                py = th * 0.5 - ft * y / w
                k = (fs / z) / (ft / w)
                sx += (qx - px) * k
                sy += (qy - py) * k
            mx[j, i] = sx
            my[j, i] = sy


_lut = np.load(A / "P/agx.npy").astype("f4")


@njit(cache=True, fastmath=True)
def _tone(src, lut, gain, out):
    n = lut.shape[0]
    h, w = src.shape[:2]
    for j in range(h):
        for i in range(w):
            a = src[j, i, 3]
            out[j, i, 3] = a
            if a <= 0.0005:
                out[j, i, 0] = out[j, i, 1] = out[j, i, 2] = 0
                continue
            r = max(src[j, i, 0] / a * gain, 1e-6)
            g = max(src[j, i, 1] / a * gain, 1e-6)
            b = max(src[j, i, 2] / a * gain, 1e-6)
            x = min(max((np.log2(r) + 12) / 17, 0.0), 1.0) * (n - 1.001)
            y = min(max((np.log2(g) + 12) / 17, 0.0), 1.0) * (n - 1.001)
            z = min(max((np.log2(b) + 12) / 17, 0.0), 1.0) * (n - 1.001)
            x0 = int(x); y0 = int(y); z0 = int(z)
            u = x - x0; v = y - y0; t = z - z0
            for c in range(3):
                p = ((lut[z0, y0, x0, c] * (1 - u) + lut[z0, y0, x0 + 1, c] * u) * (1 - v)
                     + (lut[z0, y0 + 1, x0, c] * (1 - u) + lut[z0, y0 + 1, x0 + 1, c] * u) * v)
                q = ((lut[z0 + 1, y0, x0, c] * (1 - u) + lut[z0 + 1, y0, x0 + 1, c] * u) * (1 - v)
                     + (lut[z0 + 1, y0 + 1, x0, c] * (1 - u) + lut[z0 + 1, y0 + 1, x0 + 1, c] * u) * v)
                out[j, i, c] = (p * (1 - t) + q * t) * a


def tone(lin, exposure=0.0):
    """Линейный премножённый слой → экранный премножённый (0…1)."""
    o = np.empty(lin.shape, "f4")
    _tone(lin, _lut, 2.0**exposure, o)
    return o


def over(top, bot):
    k = 1 - top[..., 3:4]
    return top + bot * k


# Заплатки рендера: (y0, y1, x0, x1, сдвиг по x), откуда взять чистое дерево.
PATCH = {("maq-cut", "file"): (1757, 1872, 940, 1086, -165)}


def patch(a, p):
    """Закрывает битый прямоугольник соседним куском того же материала."""
    y0, y1, x0, x1, dx = p
    h, w = y1 - y0, x1 - x0
    k = np.zeros((h, w), "f4")
    k[7:-7, 14:-14] = 1
    k = cv2.GaussianBlur(k, (0, 0), 4)
    k = k[..., None] if a.ndim == 3 else k
    a[y0:y1, x0:x1] = a[y0:y1, x0:x1] * (1 - k) + a[y0:y1, x0 + dx : x1 + dx] * k


# Кольцо-логотип на крышке ноутбука и его отражение у края кадра читались как случайная буква «О».
LOGO = {("max-wide", "stuff"): (1470, 1540, 1208, 1296), ("max-wide", "desk"): (1798, 1876, 1196, 1284)}


def wipe(a, p, m):
    """Заливает отмеченные точки цветом соседей."""
    y0, y1, x0, x1 = p
    k = 1 - m.astype("f4")
    q = a[y0:y1, x0:x1]
    w = cv2.GaussianBlur(k, (0, 0), 11)[..., None] + 1e-4
    f = cv2.GaussianBlur(q * k[..., None], (0, 0), 11) / w
    s = cv2.GaussianBlur(1 - k, (0, 0), 1.2)[..., None]
    a[y0:y1, x0:x1] = q * (1 - s) + f * s
    return a


def unglare(a, y0, y1):
    """Белый отсвет лампы на ядовитой воде заменяет цветом самой воды."""
    q = a[y0:y1]
    w = (q[..., 2] > 0.22 * np.maximum(q[..., 1], 1e-4)) & (q[..., 3] > 0.5)
    for y in range(len(q)):
        ok = ~w[y] & (q[y, :, 3] > 0.5) & (q[y, :, 1] > 1.3 * q[y, :, 0])
        if w[y].any() and ok.sum() > 60:
            q[y, w[y], :3] = np.median(q[y, ok, :3], 0)
    k = cv2.GaussianBlur(cv2.dilate(w.astype("f4"), np.ones((9, 9))), (0, 0), 4)[..., None]
    q[..., :3] = q[..., :3] * (1 - k) + cv2.GaussianBlur(q[..., :3], (0, 0), 9) * k
    return a


class Layer:
    def __init__(s, shot, name):
        s.name, s.shot = name, shot
        g = {}
        for k in shot.groups:
            p = OUT / f"{shot.name}.{name}.{k}.0001.exr"
            g[k] = _exr(p)
            if (shot.name, name) in PATCH:
                g[k] = g[k].copy()
                patch(g[k], PATCH[shot.name, name])
            if (shot.name, name) in LOGO:
                g[k] = g[k].copy()
            if (shot.name, name, k) == ("maq-low", "soil", "front"):
                g[k] = unglare(g[k].copy(), 1600, 1800)
        if (shot.name, name) in LOGO:
            p = y0, y1, x0, x1 = LOGO[shot.name, name]
            q = sum(v[y0:y1, x0:x1, :3] for v in g.values())
            u = cv2.dilate((q.min(2) > 0.16 + 2.2 * np.median(q.min(2))).astype("u1"), np.ones((7, 7), "u1"))
            for v in g.values():
                wipe(v, p, u)
        first = next(iter(g.values()))
        s.alpha = np.clip(first[..., 3], 0, 1)
        s.groups = {k: v[..., :3].astype("f2") for k, v in g.items()}
        z = _exr(OUT / f"{shot.name}.{name}.z.0001.exr")[..., 0]
        bad = (z > 200) | (z < 0.005) | ~np.isfinite(z)
        if bad.any() and not bad.all():
            i = distance_transform_edt(bad, return_distances=False, return_indices=True)
            z = z[tuple(i)]
        if (shot.name, name) in PATCH:
            z = z.copy()
            patch(z, PATCH[shot.name, name])
        h, w = z.shape
        # Глубина на половинной сетке: ближний край чуть расширен и сглажен, силуэт едет целиком.
        q = cv2.erode(z, np.ones((3, 3), "u1"))
        q = cv2.resize(q, (w // 2, h // 2), interpolation=cv2.INTER_NEAREST)
        s.z = cv2.GaussianBlur(q, (0, 0), 1.6).astype("f8")
        s.zfull = z
        s._mix = None

    def mix(s, wt):
        key = tuple(sorted((k, round(float(v), 3) if np.isscalar(v) else tuple(round(float(x), 3) for x in v)) for k, v in wt.items()))
        if s._mix and s._mix[0] == key:
            return s._mix[1]
        o = np.zeros((*s.alpha.shape, 4), "f4")
        for k, v in s.groups.items():
            a = wt.get(k, 1.0)
            if np.isscalar(a):
                if a:
                    o[..., :3] += v.astype("f4") * np.float32(a)
            else:
                o[..., :3] += v.astype("f4") * np.asarray(a, "f4")
        o[..., 3] = s.alpha
        s._mix = (key, o)
        return o


class Shot:
    def __init__(s, name):
        s.name = name
        j = json.loads((OUT / f"{name}.json").read_text())
        s.groups = j["groups"]
        s.w, s.h, s.f = j["w"], j["h"], j["f"]
        s.eye = np.array(j["eye"])
        s.R = np.array(j["rot"])
        s.names = list(j["layers"])
        s.layers = {}
        s.home = Cam(s.eye, rot=s.R, f=s.f * H / s.h * j["over"])
        s.over = j["over"]

    def layer(s, n):
        if n not in s.layers:
            s.layers[n] = Layer(s, n)
        return s.layers[n]

    def warp(s, name, cam, wt=None, move=(0, 0, 0), spin=0.0, pivot=(0, 0, 0), it=7, rot=None):
        """Слой с точки зрения cam. move и spin двигают сам предмет в мире (метры, градусы)."""
        l = s.layer(name)
        src = l.mix(wt or {})
        a = math.radians(spin)
        M = np.array([[math.cos(a), -math.sin(a), 0], [math.sin(a), math.cos(a), 0], [0, 0, 1]])
        if rot is not None:  # произвольный поворот предмета
            M = np.asarray(rot, "f8") @ M
        pv = np.asarray(pivot, "f8")
        T = pv + np.asarray(move, "f8") - M @ pv
        # камера слоя → мир → сдвиг предмета → камера кадра
        AA = cam.R.T @ M @ s.R
        b = cam.R.T @ (M @ s.eye + T - cam.eye)
        step = 4.0
        gw, gh = int(cam.w / step), int(cam.h / step)
        X, Y = np.meshgrid((np.arange(gw) + 0.5) * step, (np.arange(gh) + 0.5) * step)
        k = s.f / cam.f
        mx = (X - cam.w / 2) * k + s.w / 2
        my = (Y - cam.h / 2) * k + s.h / 2
        _solve(mx, my, l.z, step, float(s.w), float(s.h), s.f, AA, b, cam.f, float(cam.w), float(cam.h), it)
        mx = cv2.resize(mx.astype("f4"), (cam.w, cam.h), interpolation=cv2.INTER_LINEAR) - 0.5
        my = cv2.resize(my.astype("f4"), (cam.w, cam.h), interpolation=cv2.INTER_LINEAR) - 0.5
        return cv2.remap(src, mx, my, cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE if l.alpha.min() > 0.5 else cv2.BORDER_CONSTANT)


def bloom(img, k=0.35, thr=0.72, r=26):
    """Ореол вокруг ярких мест, экранный кадр."""
    q = cv2.resize(img[..., :3], (W // 4, H // 4), interpolation=cv2.INTER_AREA)
    l = q.max(2, keepdims=True)
    b = q * np.clip((l - thr) / (1 - thr), 0, 1)
    a = cv2.GaussianBlur(b, (0, 0), r / 4) + 0.6 * cv2.GaussianBlur(b, (0, 0), r)
    a = cv2.resize(a, (W, H), interpolation=cv2.INTER_LINEAR)
    img[..., :3] = 1 - (1 - np.clip(img[..., :3], 0, 1)) * (1 - np.clip(a * k, 0, 1))
    return img


@lru_cache(1)
def _vig():
    y, x = np.mgrid[0:H, 0:W].astype("f4")
    d = np.hypot((x - W / 2) / (W * 0.86), (y - H * 0.47) / (H * 0.66))
    return (1 - 0.55 * np.clip(d - 0.42, 0, 1) ** 1.6)[..., None].astype("f4")


def finish(img, i, vig=1.0, grain=0.016):
    """Виньетка и плёночное зерно, uint8 RGB."""
    a = img[..., :3] * (1 - vig + vig * _vig())
    if grain:
        r = np.random.default_rng(1000 + i)
        n = r.normal(0, 1, (H // 2, W // 2)).astype("f4")
        n = cv2.GaussianBlur(cv2.resize(n, (W, H), interpolation=cv2.INTER_LINEAR), (0, 0), 0.7)
        l = a.mean(2, keepdims=True)
        a = a + n[..., None] * grain * (0.35 + 1.3 * np.sqrt(np.clip(l * (1 - l), 0, 1)))
    return (np.clip(a, 0, 1) * 255 + 0.5).astype("u1")

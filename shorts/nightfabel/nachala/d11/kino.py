"""Оптика кадра: резкость по глубине, свет к краям, единый цвет.

Сцена в начале работы зовёт dof(...) и look(...); если не позвала — кадр целиком резкий, цвет общий."""
import math
import numpy as np, cv2
import go
from r5 import NJ

go4 = go.go4
r5 = go4.r5
BASE = dict(vin=0.26, con=0.16, sat=1.05, bloom=0.10, warm=0.0, cold=0.0, up=0.46)
NOW, FOC = {}, [None]
_old = go.paint


def look(**k):
    """vin — темнее к краям, con — контраст, sat — сочность, bloom — сияние светлого, warm — теплее свет, cold — холоднее тень."""
    NOW.update(k)


def dof(f0, f1, rf=9.0, n0=0.0, n1=0.0, rn=12.0):
    """С глубины f0 даль начинает размываться, с f1 размыта на rf точек; ближе n1 мягко, ближе n0 — на rn точек."""
    FOC[0] = (n0, n1, f0, f1, rf, rn)


def focus(E, p, near=0.0, far=1.0, rf=9.0, rn=12.0, k=0.35):
    """Резко вокруг точки p: near и far — запас до неё и за ней; k — как быстро дальше мягчает (доля расстояния)."""
    z = float(np.linalg.norm(np.asarray(p, "f8") - np.asarray(E, "f8")))
    dof(z + far, z + far + max(k * z, 0.05), rf, max(0.0, z - near - k * z), max(0.0, z - near), rn)


@NJ
def gather(M, S, D, cnt, im, dep, mk, first, d):
    """Сложить проход тремя кучками: резкое, ближнее мягкое, дальнее мягкое."""
    H, W = cnt.shape
    for y in range(H):
        for x in range(W):
            if not first and mk[y, x] < 2:
                continue
            z = dep[y, x]
            f = 0.0 if z <= d[2] else 1.0 if z >= d[3] else (z - d[2]) / (d[3] - d[2])
            n = 0.0 if z >= d[1] else 1.0 if z <= d[0] else (d[1] - z) / (d[1] - d[0])
            f, n = f * f * (3 - 2 * f), n * n * (3 - 2 * n)
            m = 1.0 - f - n
            for c in range(3):
                v = im[y, x, c]
                M[y, x, c] += m * v
                D[y, x, c] += f * v
                S[y, x, c] += n * v
            D[y, x, 3] += f
            S[y, x, 3] += n
            cnt[y, x] += 1


def disk(a, q):
    """Размыть кружком радиуса q (точки этого листа)."""
    n = int(math.ceil(q)) * 2 + 1
    y, x = np.mgrid[:n, :n] - (n - 1) / 2
    K = np.clip(q + 0.5 - np.hypot(x, y), 0, 1).astype("f4")
    return cv2.filter2D(a, -1, K / K.sum(), borderType=cv2.BORDER_REPLICATE)


def soft(a, r, k, norm):
    """Мягкий фокус листа «цвет × доля, доля»: яркие точки расплываются кружками."""
    H, W = a.shape[:2]
    q = r * k
    z = 4 if q > 14 else 2 if q > 3 else 1
    if z > 1:
        a = cv2.resize(a, (W // z, H // z), interpolation=cv2.INTER_AREA)
    A = a[..., 3:]
    c = np.where(A > 1e-3, a[..., :3] / np.maximum(A, 1e-3), 0) / 255
    b = np.dstack([np.clip(c, 0, 1) ** 2.6 * A, A]).astype("f4")
    b = disk(b, max(1.0, q / z))
    A = b[..., 3:]
    c = np.clip(b[..., :3] / np.maximum(A, 1e-3), 0, 1) ** (1 / 2.6) * 255
    b = np.dstack([c if norm else c * A, A]).astype("f4")
    return cv2.resize(b, (W, H), interpolation=cv2.INTER_LINEAR) if z > 1 else b


def solo(t, scene, k, n, open_):
    """Кадр одной сцены: проходы копятся с глубиной, потом мягчают даль и близь."""
    W_, H_ = int(round(go4.W * k)), int(round(go4.H * k))
    MT, FL = np.array(go4.MATS, "f4"), np.array(go4.FLG, "f4")
    A = r5.Sum(W_, H_)
    d = FOC[0]
    if d:
        M, S, D, cnt = np.zeros((H_, W_, 3), "f4"), np.zeros((H_, W_, 4), "f4"), np.zeros((H_, W_, 4), "f4"), np.zeros((H_, W_), "f4")
        dd = np.array(d[:4], "f8")
        dd[1], dd[3] = max(dd[1], dd[0] + 1e-6), max(dd[3], dd[2] + 1e-6)
        no = np.zeros((1, 1), "u1")
    for i in range(n):
        q = t + open_ / go4.FPS * ((i * 0.6180339887 + 0.5) % 1.0)
        jit = (go4.tent(go4.halton(i + 1, 2)) * 0.85, go4.tent(go4.halton(i + 1, 3)) * 0.85)
        sj = (go4.halton(i + 1, 5) - 0.5, go4.halton(i + 1, 7) - 0.5)
        mk = A.mask()
        im, _ = go4.one(scene(q), W_, H_, jit, sj, MT, FL, mk=mk, k=k)
        if d:
            gather(M, S, D, cnt, im, go4.shot(0, W_, H_, 2048).a.dep, no if mk is None else mk, mk is None, dd)
        A.add(im)
        if A.i == A.K and A.mask() is not None and not (A.mk == 2).any():
            break
    S_ = A.done()
    im, g = S_[..., :3], S_[..., 3] / 255.0
    if d:
        c = cnt[..., None]
        M, S, D = M / c, S / c, D / c
        if D[..., 3].max() > 0.01 and d[4] * k > 0.7:
            im = M + S[..., :3] + D[..., 3:] * soft(D, d[4], k, True)[..., :3]
        if S[..., 3].max() > 0.01 and d[5] * k > 0.7:
            b = im - S[..., :3]
            a = 1 - S[..., 3:]
            e = soft(np.dstack([b, a]), d[5], k, True)[..., :3]
            b = np.where(a > 0.05, b / np.maximum(a, 0.05), e)
            s = soft(S, d[5], k, False)
            im = b * (1 - s[..., 3:]) + s[..., :3]
    if g.max() > 0.01:
        z = 4
        a = cv2.resize((im * g[..., None]).astype("f4"), (W_ // z, H_ // z), interpolation=cv2.INTER_AREA)
        b = cv2.GaussianBlur(a, (0, 0), 3.2 * k) * 0.42 + cv2.GaussianBlur(a, (0, 0), 14 * k) * 0.55
        b = cv2.resize(b, (W_, H_), interpolation=cv2.INTER_LINEAR)
        im = 255 - (255 - im) * (1 - np.clip(b, 0, 255) / 255)
    return np.clip(im, 0, 255)


_V = {}


def grade(im, q):
    """Общий цвет кадра: мягкое сияние, контраст, сочность, тёплый свет и холодная тень, темнее к краям."""
    H, W = im.shape[:2]
    v = im.astype("f4") / 255
    if q["bloom"] > 0:
        a = cv2.resize(v, (W // 4, H // 4), interpolation=cv2.INTER_AREA)
        l = np.clip((a.max(2, keepdims=True) - 0.70) / 0.30, 0, 1)
        b = cv2.resize(cv2.GaussianBlur(a * l, (0, 0), W / 4 * 0.022), (W, H), interpolation=cv2.INTER_LINEAR)
        v = 1 - (1 - v) * (1 - np.clip(b, 0, 1) * q["bloom"] * 2.2)
    v = np.clip(v, 0, 1)
    v += q["con"] * (v * v * (3 - 2 * v) - v)
    y = v @ np.array([0.114, 0.587, 0.299], "f4")
    v = y[..., None] + (v - y[..., None]) * q["sat"]
    if q["warm"] or q["cold"]:
        h, s = np.clip(y * 1.5 - 0.35, 0, 1), np.clip(1 - y * 2.4, 0, 1)
        v[..., 2] += q["warm"] * h
        v[..., 0] += q["cold"] * s - q["warm"] * 0.9 * h
    if q["vin"] > 0:
        key = (H, W, q["vin"], q["up"])
        if key not in _V:
            if len(_V) > 24:
                _V.clear()
            y_, x_ = np.mgrid[:H, :W].astype("f4")
            r = np.sqrt(((x_ - W / 2) / (0.66 * W)) ** 2 + ((y_ - q["up"] * H) / (0.66 * H)) ** 2)
            r = np.clip((r - 0.45) / 0.65, 0, 1)
            _V[key] = 1 - q["vin"] * (r * r * (3 - 2 * r))[..., None]
        v = v * _V[key]
    return np.clip(v, 0, 1) * 255


def paint(t, scene, k=1.0, n=9, open_=go4.OPEN):
    NOW.clear()
    FOC[0] = None
    r = scene(t)
    q = {**BASE, **NOW}
    im = _old(t, scene, k, n, open_) if isinstance(r, list) else solo(t, scene, k, n, open_)
    return grade(im, q)


def install():
    go4.paint = paint

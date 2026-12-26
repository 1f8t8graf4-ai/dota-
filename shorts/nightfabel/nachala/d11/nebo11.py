"""Небо слоя d11: объёмные облака вместо полосок, день, закат и ночь с луной. Лист тот же, что у ../d7/osnova.skydome (RGB)."""
from osnova import *
import t02


def fbm(h, w, s, seed, oct_=5, ax=1.0):
    """Шум 0…1, крупность s точек, ax — вытянутость вбок."""
    q = np.random.default_rng(seed)
    o, a, t = np.zeros((h, w), "f4"), 1.0, 0.0
    for i in range(oct_):
        n = max(2, int(h / s) + 2), max(2, int(w / (s * ax)) + 2)
        o += a * cv2.resize(q.random(n).astype("f4"), (w, h), interpolation=cv2.INTER_CUBIC)
        t += a
        a, s = a * 0.52, max(2.0, s / 2.1)
    return o / t


def st(a, b, x):
    k = np.clip((x - a) / (b - a), 0, 1)
    return k * k * (3 - 2 * k)


rgb = lambda h: np.array([int(h[i : i + 2], 16) for i in (0, 2, 4)], "f4")


def kuchevye(im, L_, lit, mid, sh, rim, al=1.0, light=(-0.62, -0.78), seed=1):
    """Кучевые облака: L_ = [(азимут, угол низа, ширина, высота) в градусах]. Свет сверху сбоку, низ в тени."""
    z = 2
    H_, W_ = im.shape[0] // z, im.shape[1] // z
    k = Bs.SK_[2] / z
    q = np.random.default_rng(seed)
    D = np.zeros((H_, W_), "f4")
    B = np.zeros((H_, W_), "f4")  # высота над низом облака, 0…1
    wx, wy = (fbm(H_, W_, 46, seed + 5, 4) - 0.5) * 34, (fbm(H_, W_, 46, seed + 6, 4) - 0.5) * 26
    for az, el, bw, bh in L_:
        cx, by, w, h = (Bs.SK_[0] - az) * k, (Bs.SK_[1] - el) * k, bw * k, bh * k
        x0, x1, y0, y1 = [int(v) for v in (max(0, cx - w * 0.75), min(W_, cx + w * 0.75), max(0, by - h * 1.5), min(H_, by + h * 0.35))]
        if x1 <= x0 or y1 <= y0:
            continue
        X, Y = np.meshgrid(np.arange(x0, x1), np.arange(y0, y1))
        X, Y = X + wx[y0:y1, x0:x1], Y + wy[y0:y1, x0:x1]
        d = np.zeros(X.shape, "f4")
        n = int(12 + 2.2 * bw / max(bh, 0.5))
        for i in range(n):
            u = (i + 0.5) / n * 2 - 1 + q.uniform(-0.08, 0.08)
            top = (1 - abs(u) ** 1.8) * (0.55 + 0.45 * q.random())
            for j in range(3):
                r = h * q.uniform(0.22, 0.36) * (1 - 0.35 * abs(u))
                yy = by - r * 0.45 - top * h * (j / 2) * 0.95
                d += np.exp(-(((X - cx - u * w / 2) / r) ** 2 + ((Y - yy) / r) ** 2) * 1.5)
        d *= 1 - st(by - h * 0.02, by + h * 0.13, Y)  # ровный низ
        D[y0:y1, x0:x1] = np.maximum(D[y0:y1, x0:x1], d)
        b = np.clip((by - Y) / h, 0, 1)
        B[y0:y1, x0:x1] = np.where(d > 0.05, np.maximum(B[y0:y1, x0:x1], b), B[y0:y1, x0:x1])
    nz = fbm(H_, W_, 26, seed + 9, 5)
    D = D + (nz - 0.5) * 0.9 * (D > 0.02)
    A = st(0.42, 0.86, D)
    lx, ly = light
    S_ = np.zeros_like(D)
    for r, a in ((5, 0.8), (14, 1.0), (34, 0.9)):  # откуда свет — туда плотность падает
        g = cv2.GaussianBlur(np.minimum(D, 2.0), (0, 0), r * 0.6)
        M = np.float32([[1, 0, -lx * r], [0, 1, -ly * r]])
        S_ += a * (g - cv2.warpAffine(g, M, (W_, H_), borderMode=cv2.BORDER_REPLICATE))
    s = np.clip(0.46 + 0.75 * S_ + 0.34 * (B - 0.45) + 0.16 * (nz - 0.5), 0, 1)
    s = s[..., None]
    lit, mid, sh, rim = (rgb(c) for c in (lit, mid, sh, rim))
    col = np.where(s < 0.5, sh + (mid - sh) * st(0.0, 0.5, s), mid + (lit - mid) * st(0.5, 1.0, s))
    e = (st(0.42, 0.62, D) * (1 - st(0.66, 1.05, D)))[..., None] * np.clip(S_ * 1.4, 0, 1)[..., None]
    col = col + (rim - col) * e * 0.75
    A = cv2.resize(A * al, (im.shape[1], im.shape[0]), interpolation=cv2.INTER_LINEAR)[..., None]
    col = cv2.resize(col.astype("f4"), (im.shape[1], im.shape[0]), interpolation=cv2.INTER_LINEAR)
    return np.clip(im * (1 - A) + col * A, 0, 255).astype("u1")


def peristye(im, col, al, seed, y0, y1, s=70, ax=7.0):
    """Тонкие вытянутые облака высоко."""
    h, w = im.shape[0] // 4, im.shape[1] // 4
    n = fbm(h, w, s / 4, seed, 5, ax)
    M = np.float32([[1, 0.22, 0], [0, 1, 0]])
    n = cv2.warpAffine(n, M, (w, h), borderMode=cv2.BORDER_REFLECT)
    y = (Bs.SK_[1] - np.arange(h) * 4 / Bs.SK_[2])[:, None]
    a = st(0.52, 0.74, n) * st(y0, y0 + 6, y) * (1 - st(y1 - 14, y1, y)) * al
    a = cv2.resize(a.astype("f4"), (im.shape[1], im.shape[0]), interpolation=cv2.INTER_LINEAR)[..., None]
    return np.clip(im * (1 - a) + rgb(col) * a, 0, 255).astype("u1")


def profil(w, s, seed, oct_=5):
    """Неровная линия 0…1 длиной w."""
    return fbm(3, w, s, seed, oct_)[1]


def polosa(im, col, h0, h1, s, seed, dy=0, tree=0.0, lit=None):
    """Полоса у горизонта: холмы или посадка. h0, h1 — высота в градусах, tree — рваный край крон, lit — светлый верх."""
    H_, W_ = im.shape[:2]
    k = Bs.SK_[2]
    y0 = Bs.SK_[1] * k + dy
    p = h0 + (h1 - h0) * profil(W_, s, seed, 4)
    if tree:
        x = np.arange(W_)
        q = np.random.default_rng(seed)
        c = np.zeros(W_)  # кроны: полукруги разной величины и мелкие зубцы листвы
        for cx in np.cumsum(q.uniform(26, 74, 200)):
            r, hh = q.uniform(30, 66), q.uniform(0.5, 1.0)
            m = np.abs(x - cx) < r
            c[m] = np.maximum(c[m], hh * np.sqrt(np.clip(1 - ((x[m] - cx) / r) ** 2, 0, 1)))
        p = p + tree * (c + 0.32 * (profil(W_, 11, seed + 3, 3) - 0.5) + 0.16 * (profil(W_, 4, seed + 4, 2) - 0.5))
    top = y0 - p * k
    y = np.arange(int(y0 - (h1 + tree * 1.4 + 1) * k), H_)
    a = np.clip(y[:, None] - top[None] + 0.5, 0, 1)[..., None]
    C_ = np.broadcast_to(rgb(col), (len(y), W_, 3)).copy()
    if lit:  # сверху посветлее, внизу темнее; внутри — пятна крон
        d = np.clip((y[:, None] - top[None]) / (0.9 * k), 0, 1)[..., None]
        n = fbm(len(y), W_, 22, seed + 7, 4)[..., None]
        C_ = rgb(lit) + (C_ - rgb(lit)) * np.clip(d * 1.1 + (n - 0.5) * 1.5, 0, 1)
    b = im[y[0] :].astype("f4")
    im[y[0] :] = np.clip(b * (1 - a) + C_ * a, 0, 255).astype("u1")
    return im


def opory(im, col):
    """Опоры линии электропередачи с проводами."""
    k = Bs.SK_[2]
    b = np.dstack([im, np.full(im.shape[:2], 255, "u1")])
    b = np.ascontiguousarray(b)
    sf = skia.Surface(b, colorType=skia.kRGBA_8888_ColorType)
    c = sf.getCanvas()
    X, Y = (lambda az: (Bs.SK_[0] - az) * k), (lambda el: (Bs.SK_[1] - el) * k)
    P = [(X(az), h) for az, h in ((140, 90), (128, 120), (112, 150), (98, 190), (80, 250), (55, 330), (26, 420))]
    for x, h in P:
        y = Y(0) + 6
        for s in (-1, 1):
            c.drawLine(x + s * h * 0.13, y, x + s * h * 0.022, y - h, pt(col, 1, 4.4))
        for j in range(7):
            a_, b_ = 0.13 - 0.108 * j / 7, 0.13 - 0.108 * (j + 1) / 7
            c.drawLine(x - h * a_, y - h * j / 7, x + h * b_, y - h * (j + 1) / 7, pt(col, 1, 2.4))
            c.drawLine(x + h * a_, y - h * j / 7, x - h * b_, y - h * (j + 1) / 7, pt(col, 1, 2.4))
        for z, w in ((0.98, 0.20), (0.84, 0.27), (0.70, 0.20)):
            c.drawLine(x - h * w, y - h * z, x + h * w, y - h * z, pt(col, 1, 4))
            for s in (-1, 1):
                c.drawLine(x + s * h * w, y - h * z, x + s * h * w, y - h * z + h * 0.045, pt(col, 1, 4.6))
    for (x0, h0), (x1, h1) in zip(P, P[1:]):
        for z, w in ((0.94, 0.2), (0.80, 0.27), (0.66, 0.2), (0.94, -0.2), (0.80, -0.27), (0.66, -0.2)):
            a_, b_ = (x0 + w * h0, Y(0) + 6 - h0 * z), (x1 + w * h1, Y(0) + 6 - h1 * z)
            c.drawPath(kit.curve([a_, ((a_[0] + b_[0]) / 2, (a_[1] + b_[1]) / 2 + 0.12 * (h0 + h1) / 2), b_]), pt(col, 0.75, 1.8))
    sf.flushAndSubmit()
    return b[..., :3].copy()


def den():
    a, _ = skydome([(0, "0f2f74"), (0.40, "2560b4"), (0.70, "5b9ade"), (0.90, "a8d0ee"), (1, "ece8dc")], None, None)
    a = peristye(a, "e6f1ff", 0.55, 3, 24, 66)
    a = kuchevye(a, [(122, 6.0, 26, 9), (97, 4.5, 22, 7), (72, 7.5, 30, 11), (48, 5, 20, 6), (146, 5, 24, 8), (22, 8, 26, 9), (108, 19, 17, 5), (82, 25, 20, 6), (60, 20, 15, 4), (134, 24, 18, 5)], "ffffff", "dfeaf8", "8fb0dc", "ffffff", 0.96, seed=4)
    a = polosa(a, "9cbfe2", 0.9, 3.4, 620, 31)
    a = polosa(a, "7fa8d2", 0.5, 2.2, 380, 32)
    a = opory(a, "4f78ac")
    a = polosa(a, "4a7494", 0.25, 0.7, 260, 33, 0, 1.25, "7ea6b0")
    return polosa(a, "6f94c4", -0.15, -0.14, 200, 1)


def zakat():
    def sun(c, X, Y, k):
        for r, al in ((520, 0.10), (360, 0.16), (235, 0.26)):
            c.drawCircle(X(76), Y(5.2), r, pt("ffd8a0", al, blur=40))
        c.drawCircle(X(76), Y(5.2), 128, pt("fff0cc"))

    s, _ = skydome([(0, "201a5c"), (0.38, "4a3796"), (0.66, "9a5cae"), (0.86, "f08c94"), (0.96, "ffc08c"), (1, "ffdca4")], None, sun)
    s = peristye(s, "ffb8a8", 0.60, 13, 16, 62)
    s = kuchevye(s, [(126, 7, 26, 8), (101, 9, 22, 6), (52, 8, 30, 9), (84, 15, 26, 6), (28, 6, 26, 8), (150, 6, 24, 8), (112, 22, 20, 5), (66, 24, 22, 5)], "ffe2b8", "f4a0a0", "7a4c9c", "fff2d0", 0.94, light=(0.35, 0.94), seed=14)
    s = polosa(s, "c47ca8", 0.9, 3.6, 640, 41)
    s = polosa(s, "9a5c9e", 0.5, 2.3, 400, 42)
    s = polosa(s, "4e3a78", 0.25, 0.8, 240, 43, 0, 1.35, "8a5490")
    return polosa(s, "6e4a98", -0.15, -0.14, 200, 1)


def noch():
    old = Bs.sky()
    st_ = [(0, "070d2c"), (0.42, "101d50"), (0.72, "1d3a80"), (0.90, "3a66b0"), (1, "6fa6d6")]
    a, _ = skydome(st_, None, None, stars=0)
    s = old.copy()
    q = rnd(3)
    # полоски облаков прежнего неба закрасить: там, где старая картинка отличается от чистого перехода и это не звёзды, луна и лес
    k = Bs.SK_[2]
    X, Y = (lambda az: (Bs.SK_[0] - az) * k), (lambda el: (Bs.SK_[1] - el) * k)
    for az, el, L in ((60, 10, 420), (20, 16, 560), (2, 9, 480), (30, 24, 380), (112, 25, 460), (80, 20, 380), (-14, 14, 420)):
        x, y = X(az), Y(el)
        for dx, dy, l in ((0, 0, 1), (90, -26, 0.62), (-70, 22, 0.7)):
            x0, x1, y0, y1 = [int(v) for v in (x + dx - L * l / 2 - 3, x + dx + L * l / 2 + 3, y + dy - 15, y + dy + 15)]
            x0, x1 = max(0, x0), min(s.shape[1], x1)
            if x1 > x0:
                s[y0:y1, x0:x1] = a[y0:y1, x0:x1]
    keep = s.copy()
    yy = np.arange(s.shape[0])[:, None]
    wood = (np.abs(s.astype("i2") - a.astype("i2")).max(2) > 3) & (yy > (Bs.SK_[1] - 7.5) * k)
    s = peristye(s, "6f98dc", 0.42, 23, 12, 60)
    s = kuchevye(s, [(128, 9, 26, 6), (92, 8, 24, 6), (62, 10, 30, 7), (30, 9, 28, 6), (2, 10, 30, 7), (118, 24, 22, 5), (78, 26, 24, 5), (44, 23, 22, 5), (12, 25, 26, 5), (150, 12, 24, 6)], "a8c6f4", "4a70b8", "1c3472", "e4f0ff", 0.62, light=(0.2, -0.9), seed=24)
    # луна поверх облаков, с мягким сиянием
    mx, my = X(103.5), Y(13.5)
    r = np.hypot(np.arange(s.shape[1])[None] - mx, np.arange(s.shape[0])[:, None] - my)
    g = np.exp(-np.clip(r - 134, 0, None) / 150)[..., None] * 0.42
    s = np.clip(s + (rgb("cfe2ff") - s) * g, 0, 255)
    d = (r < 134)[..., None]
    s = np.where(d, keep, s)
    return np.where(wood[..., None], keep, s).astype("u1")


def vse():
    src = os.path.abspath(__file__)
    p = os.path.join(os.environ.get("KESH", "/tmp"), f"nebo11-{int(os.path.getmtime(src))}.npz")
    if os.path.exists(p):
        z = np.load(p)
        return [z["a"], z["b"], z["c"]]
    L = [np.ascontiguousarray(f()) for f in (den, zakat, noch)]
    np.savez(p + f".{os.getpid()}.npz", a=L[0], b=L[1], c=L[2])
    os.replace(p + f".{os.getpid()}.npz", p)
    return L


if __name__ == "__main__":
    L = vse()
    y0, y1 = int((Bs.SK_[1] - 50) * 30), int((Bs.SK_[1] + 3) * 30)
    cv2.imwrite(sys.argv[1], np.vstack([cv2.resize(a[y0:y1, 600:4600, ::-1], None, fx=0.45, fy=0.45, interpolation=cv2.INTER_AREA) for a in L]), [1, 90])

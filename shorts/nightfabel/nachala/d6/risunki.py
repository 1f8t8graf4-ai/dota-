"""Картинки для реалистичной сцены: купюра (рисунок свой, из ../d5/dengi.py), банковская лента, ночные огни за стеклом. python risunki.py папка"""
import math, os, sys

H = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(H, "../d5"), os.path.join(H, "../d4")]
import go  # noqa: сначала движок
from lib import *
import dengi as D

OUT = sys.argv[1] if len(sys.argv) > 1 else "."


def save(name, w, h, fn, k=1.0, bg=None):
    s = skia.Surface(int(w * k), int(h * k))
    c = s.getCanvas()
    c.clear(skia.Color(*[int(bg[i : i + 2], 16) for i in (0, 2, 4)]) if bg else 0)
    c.scale(k, k)
    fn(c)
    s.makeImageSnapshot().save(os.path.join(OUT, name), skia.kPNG)


def strap(c):
    """Лента на 10 000 $: горчичная бумага с печатью. 320 × 1600, вдоль высоты — вокруг пачки."""
    c.drawRect(skia.Rect.MakeWH(320, 1600), pt("d9a93e"))
    for x in (16, 28, 292, 304):
        c.drawRect(skia.Rect.MakeXYWH(x - 2, 0, 4, 1600), pt("7a4d12", 0.85))
    f = kit.SERIF(True)
    for y in range(60, 1600, 260):
        c.save()
        c.translate(160, y + 70)
        c.rotate(90)
        c.restore()
        lab(c, "$10,000", 160, y + 60, 46, f, pt("6b3f0c"))
        lab(c, "10 × 1 000", 160, y + 108, 22, f, pt("6b3f0c", 0.8))
        c.drawRect(skia.Rect.MakeXYWH(60, y + 140, 200, 3), pt("7a4d12", 0.6))


def bokeh(seed, n, W_=6144, H_=1024, warm=0.6, y0=0.35, r=(26, 70)):
    """Огни улицы не в фокусе: круги с чуть более яркой кромкой, лента по кругу бесшовная."""
    q = np.random.default_rng(seed)

    def f(c):
        c.drawRect(skia.Rect.MakeWH(W_, H_), pt(sh=lin(0, 0, 0, H_, ["070c1c", "0d1630", "1a1c34", "120f1c"], [0, 0.4, 0.68, 1])))
        for i in range(n):
            x, y = q.uniform(0, W_), H_ * np.clip(q.normal(y0 + 0.22, 0.17), 0.02, 0.98)
            R = q.uniform(*r) * (0.6 + 0.8 * q.random())
            u = q.random()
            col = ["ffb45e", "ffc988", "ff9a3c", "ffe2b8"][q.integers(4)] if u < warm else ["9cc4ff", "e8f1ff", "ff4a3a", "ff6a55", "5cf0c0", "7a9cff"][q.integers(6)]
            a = q.uniform(0.16, 0.75)
            for dx in (-W_, 0, W_):
                p = kit.ell(x + dx, y, R, R)
                c.drawPath(p, pt(col, a, blur=2.2))
                c.drawPath(p, pt("ffffff", a * 0.35, 3.0, blur=1.6))
                c.drawPath(kit.ell(x + dx, y, R * 1.9, R * 1.9), pt(col, a * 0.10, blur=26))

    return f


def grav(name, fn, k=2.3, oval=(683, 312, 252, 278), ink=("1c2a26", "ece9d8"), per=5.2, hue=None, frame=None):
    """Рисунок купюры — под гравюру: тон внутри овала собран из линий разной толщины, по кайме тонкая сетка, бумага с волокнами."""
    import cv2

    W_, H_ = 1560, 664
    s = skia.Surface(int(W_ * k), int(H_ * k))
    c = s.getCanvas()
    c.scale(k, k)
    fn(c)
    a = s.toarray(colorType=skia.kRGBA_8888_ColorType)[..., :3].astype("f4") / 255
    h, w = a.shape[:2]
    L = a @ np.array([0.30, 0.59, 0.11], "f4")
    Y, X = np.mgrid[0:h, 0:w].astype("f4")
    A, B = (np.array([int(q[i : i + 2], 16) for i in (0, 2, 4)], "f4") / 255 for q in ink)
    soft = cv2.GaussianBlur(L, (0, 0), 9 * k / 2)
    d = np.clip((0.93 - L) / 0.80, 0, 1)
    aa = lambda ph, th: np.clip((th - np.abs((ph % 1.0) - 0.5) * 2) * per / 2.2 + 0.5, 0, 1)
    f1 = aa((Y + 34 * k / 2 * soft + 5 * np.sin(X / (70 * k))) / per, 0.10 + 0.86 * d)
    f2 = aa((0.80 * X + 0.60 * Y - 26 * k / 2 * soft) / (per * 1.12), np.clip((d - 0.42) * 1.35, 0, 1))
    f3 = aa((0.80 * X - 0.60 * Y + 26 * k / 2 * soft) / (per * 1.25), np.clip((d - 0.68) * 1.7, 0, 1))
    line = np.maximum(np.maximum(f1, f2), f3)
    ox, oy, rx, ry = (q * k for q in oval)
    r = np.sqrt(((X - ox) / rx) ** 2 + ((Y - oy) / ry) ** 2)
    m = np.clip((0.955 - r) * 60, 0, 1)
    edge = np.clip(np.abs(L - soft) * 3.0 - 0.35, 0, 1)  # черты лица и контуры остаются сплошными
    line = np.maximum(line, edge * (d > 0.45))
    base = cv2.GaussianBlur(a, (0, 0), 0.6)
    tone = B * (1 - line[..., None]) + A * line[..., None]
    out = base * (1 - m[..., None]) + tone * m[..., None]
    # тонкие волны по светлому полю и светлая сетка по тёмной кайме
    g1 = np.abs(np.sin((Y + 9 * k * np.sin(X / (38 * k))) * math.pi / (4.4 * k)))
    g2 = np.abs(np.sin((X * 0.5 + Y + 13 * k * np.sin(X / (21 * k) + Y / (60 * k))) * math.pi / (5.5 * k)))
    lt = np.clip((soft - 0.62) * 6, 0, 1) * (1 - m)
    out *= 1 - (0.11 * np.clip(1 - g1 * 3.4, 0, 1) * lt)[..., None]
    dk = np.clip((0.36 - soft) * 7, 0, 1) * np.clip((0.42 - L) * 7, 0, 1) * (1 - m)
    out += (0.26 * np.clip(1 - g2 * 2.6, 0, 1) * dk)[..., None]
    # бумага: пятна, волокна, лёгкие заломы
    q = np.random.default_rng(3)
    n = cv2.resize(q.normal(0, 1, (h // 24, w // 24)).astype("f4"), (w, h), interpolation=cv2.INTER_CUBIC)
    n2 = q.normal(0, 1, (h, w)).astype("f4")
    out *= (1 + 0.020 * n + 0.022 * cv2.GaussianBlur(n2, (0, 0), 0.8))[..., None]
    lay = np.zeros((h, w, 3), "f4")
    for _ in range(150):
        x, y, t = q.uniform(0, w), q.uniform(0, h), q.uniform(0, 6.28)
        P = np.array([[x + i * 7 * math.cos(t + 0.09 * i * q.normal()), y + i * 7 * math.sin(t)] for i in range(5)], "i4")
        cv2.polylines(lay, [P], False, [(0.10, 0.28, 0.24), (0.30, 0.20, 0.06)][q.integers(2)], 2, cv2.LINE_AA)
    out -= lay * 0.55
    if hue:
        out = out * (1 - hue[1]) + hue[1] * np.array([int(hue[0][i : i + 2], 16) / 255 for i in (0, 2, 4)], "f4") * out.mean(-1, keepdims=True) * 1.15
    cv2.imwrite(os.path.join(OUT, name), (np.clip(out, 0, 1)[..., ::-1] * 255 + 0.5).astype("u1"))


if __name__ == "__main__":
    grav("note_f.png", D.note)
    grav("note_b.png", D.back_, oval=(780, 353, 592, 236), ink=("2f5f4c", "e6ead6"))
    save("strap.png", 320, 1600, strap, 1.0)
    save("bokeh1.png", 6144, 1024, bokeh(4, 260), 1.0)
    save("bokeh2.png", 6144, 1024, bokeh(9, 150, r=(50, 130)), 1.0)
    print("готово", sorted(os.listdir(OUT)))

"""Основа кадра «Подписи» v2: холст 1080×1920, камера, слои с размытием, свет, частицы, титры, обработка.

Люди рисуются головами «Драйва 2» (zavtra/drive2/heads.py) — на тот же холст m.c, что и всё остальное.
"""
import os
import sys
from functools import lru_cache
from math import cos, exp, pi, sin
from pathlib import Path

import cv2
import numpy as np
import skia

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "zavtra" / "drive2"))
sys.path.insert(0, str(HERE.parent / "d7"))
os.environ.setdefault("DUET", "/tmp/duet-d8")
import heads as Hd  # noqa: E402
from figure import G, L, P, R, X, glow, m, mix, paint, pop, tr  # noqa: E402

W, H, FPS = 1080, 1920, 30
FONTS = HERE / "fonts"
cv2.setNumThreads(1)


# ——— время ———

def S(t, a=0.0, b=1.0):
    """Плавный шаг 0…1 между a и b."""
    if b == a:
        return 1.0 if t >= b else 0.0
    x = min(1.0, max(0.0, (t - a) / (b - a)))
    return x * x * (3 - 2 * x)


def E3(x):
    """Ease-out cubic."""
    x = min(1.0, max(0.0, x))
    return 1 - (1 - x) ** 3


def bump(t, a, r):
    return exp(-(((t - a) / r) ** 2))


def noise(t, seed=0.0):
    """Гладкий шум −1…1 для ручной камеры."""
    return (sin(t * 1.31 + seed) * 0.5 + sin(t * 2.17 + seed * 1.7) * 0.3 + sin(t * 3.73 + seed * 2.3) * 0.2)


def col(h):
    """'rrggbb' или 'aarrggbb' → int skia."""
    return int(("ff" if len(h) == 6 else "") + h, 16)


def lerpc(a, b, t):
    """Смешать два цвета 'rrggbb'."""
    a, b = [int(a[i:i + 2], 16) for i in (0, 2, 4)], [int(b[i:i + 2], 16) for i in (0, 2, 4)]
    return "".join(f"{int(round(x + (y - x) * t)):02x}" for x, y in zip(a, b))


# ——— холст ———

def begin(bg="000000"):
    m.begin(W, H)
    c = m.c
    c.clear(col(bg))
    return c


def snapshot():
    return m.v.C.s.makeImageSnapshot()


def pixels():
    """Кадр как массив RGB."""
    return m.v.C.b[:, :, :3].copy()


class Layer:
    """Отдельный прозрачный слой: рисуем туда, потом кладём на кадр с размытием и прозрачностью."""

    def __init__(self, w=W, h=H):
        self.surf = skia.Surface(w, h)
        self.c = self.surf.getCanvas()
        self.c.clear(0)

    def __enter__(self):
        # подменяем холст «Драйва», чтобы P, L, головы рисовали сюда
        self.saved = (m.c, m.v.c, m.v.C, m.E, m.v.E)
        holder = _Holder(self.c)
        m.c = m.v.c = self.c
        m.v.C = holder
        m.E = m.v.E = holder.oval
        return self.c

    def __exit__(self, *a):
        m.c, m.v.c, m.v.C, m.E, m.v.E = self.saved

    def put(self, blur=0.0, alpha=1.0, mode=skia.BlendMode.kSrcOver, x=0, y=0, scale=1.0):
        img = self.surf.makeImageSnapshot()
        p = skia.Paint(Alphaf=alpha, BlendMode=mode, AntiAlias=True)
        if blur > 0.3:
            p.setImageFilter(skia.ImageFilters.Blur(blur, blur, skia.TileMode.kDecal))
        c = m.c
        c.save()
        c.translate(x, y)
        c.scale(scale, scale)
        c.drawImage(img, 0, 0, skia.SamplingOptions(skia.FilterMode.kLinear), p)
        c.restore()


class _Holder:
    """То, что «Драйв» ждёт от m.v.C: path, paint, oval, c."""

    def __init__(self, c):
        self.c = c

    def paint(self, color, w=0):
        p = skia.Paint(AntiAlias=True)
        if type(color) == list:
            x, y, u, v, cols = color
            p.setShader(skia.GradientShader.MakeLinear([(x, y), (u, v)], [m.color(j) for j in cols]))
        else:
            p.setColor(m.color(color))
        if w > 0:
            p.setStyle(skia.Paint.kStroke_Style)
            p.setStrokeWidth(w)
            p.setStrokeCap(skia.Paint.kRound_Cap)
        return p

    def path(self, color, ps, w=0):
        p = skia.Path()
        p.moveTo(*ps[0])
        for q in ps[1:]:
            if len(q) == 2:
                p.lineTo(*q)
            elif len(q) == 4:
                p.quadTo(*q)
            else:
                p.cubicTo(*q)
        if not w:
            p.close()
        self.c.drawPath(p, self.paint(color, w))

    def oval(self, color, x, y, r, s, w=0):
        self.c.drawOval(skia.Rect.MakeXYWH(x - r, y - s, 2 * r, 2 * s), self.paint(color, w))


def blurred(fn, blur, alpha=1.0, mode=skia.BlendMode.kSrcOver):
    """Нарисовать fn() в своём слое и положить с размытием (передний или дальний план)."""
    Ly = Layer()
    with Ly:
        fn()
    Ly.put(blur, alpha, mode)


# ——— примитивы ———

def rect(c, x0, y0, x1, y1, color):
    c.drawRect(skia.Rect.MakeLTRB(x0, y0, x1, y1), skia.Paint(Color=col(color), AntiAlias=True))


def vgrad(c, x0, y0, x1, y1, stops, pos=None):
    """Вертикальный градиент в прямоугольнике."""
    sh = skia.GradientShader.MakeLinear([(0, y0), (0, y1)], [col(s) for s in stops], pos)
    c.drawRect(skia.Rect.MakeLTRB(x0, y0, x1, y1), skia.Paint(Shader=sh))


def radial(c, x, y, r, color, a=1.0, falloff=(1, 0.5, 0.2, 0.05, 0)):
    """Мягкое пятно света."""
    base = int(color[-6:], 16)
    sh = skia.GradientShader.MakeRadial((x, y), max(r, 1), [(int(255 * a * f) << 24) + base for f in falloff])
    c.drawCircle(x, y, r, skia.Paint(Shader=sh))


def poly(c, pts, color, blur=0.0, stroke=0.0):
    p = skia.Path()
    p.moveTo(*pts[0])
    for q in pts[1:]:
        p.lineTo(*q)
    p.close()
    pa = skia.Paint(Color=col(color), AntiAlias=True)
    if stroke:
        pa.setStyle(skia.Paint.kStroke_Style)
        pa.setStrokeWidth(stroke)
    if blur:
        pa.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, blur))
    c.drawPath(p, pa)


def ray(c, x, y, ang, spread, length, color, a=0.25):
    """Луч света веером из точки."""
    p = skia.Path()
    p.moveTo(x, y)
    p.lineTo(x + cos(ang - spread) * length, y + sin(ang - spread) * length)
    p.lineTo(x + cos(ang + spread) * length, y + sin(ang + spread) * length)
    p.close()
    base = int(color[-6:], 16)
    sh = skia.GradientShader.MakeRadial((x, y), length, [(int(255 * a) << 24) + base, (int(255 * a * 0.35) << 24) + base, base])
    c.drawPath(p, skia.Paint(Shader=sh, AntiAlias=True, MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 18)))


# ——— частицы ———

def specks(c, t, n, seed, box, color, rmin=1.5, rmax=4.0, a=0.6, drift=(8, -14), twinkle=True):
    """Пылинки в луче: плывут и мерцают."""
    rng = np.random.default_rng(seed)
    x0, y0, x1, y1 = box
    xs, ys = rng.uniform(x0, x1, n), rng.uniform(y0, y1, n)
    rs, ph = rng.uniform(rmin, rmax, n), rng.uniform(0, 2 * pi, n)
    sp = rng.uniform(0.5, 1.5, n)
    for i in range(n):
        x = x0 + (xs[i] - x0 + drift[0] * t * sp[i] + 12 * sin(t * 0.7 + ph[i])) % (x1 - x0)
        y = y0 + (ys[i] - y0 + drift[1] * t * sp[i]) % (y1 - y0)
        k = a * (0.55 + 0.45 * sin(t * 2.3 * sp[i] + ph[i])) if twinkle else a
        radial(c, x, y, rs[i] * 2.4, color, k)


def bokeh(c, t, n, seed, box, colors, rmin=18, rmax=60, a=0.35, drift=(6, 0)):
    """Крупные круги расфокуса на дальнем или ближнем плане."""
    rng = np.random.default_rng(seed)
    x0, y0, x1, y1 = box
    for i in range(n):
        x = x0 + (rng.uniform(0, x1 - x0) + drift[0] * t * rng.uniform(0.5, 1.5)) % (x1 - x0)
        y = y0 + (rng.uniform(0, y1 - y0) + drift[1] * t) % (y1 - y0)
        r = rng.uniform(rmin, rmax)
        cc = colors[i % len(colors)]
        k = a * (0.6 + 0.4 * sin(t * rng.uniform(0.8, 1.8) + i))
        radial(c, x, y, r, cc, k, (1, 0.9, 0.75, 0.3, 0))


def rain(c, t, n, seed, color="a0c8e6", a=0.35, slant=0.18, speed=2600, length=70, box=(0, 0, W, H)):
    rng = np.random.default_rng(seed)
    x0, y0, x1, y1 = box
    pa = skia.Paint(AntiAlias=True, StrokeWidth=2.0, Style=skia.Paint.kStroke_Style, StrokeCap=skia.Paint.kRound_Cap)
    for i in range(n):
        x = rng.uniform(x0, x1)
        y = y0 + (rng.uniform(0, y1 - y0) + speed * t * rng.uniform(0.8, 1.2)) % (y1 - y0)
        ln = length * rng.uniform(0.6, 1.3)
        pa.setColor((int(255 * a * rng.uniform(0.4, 1)) << 24) + int(color, 16))
        c.drawLine(x, y, x - slant * ln, y - ln, pa)


# ——— камера ———

class Cam:
    """Камера кадра: сдвиг, зум и наклон вокруг центра (cx, cy)."""

    def __init__(self, zoom=1.0, x=0.0, y=0.0, rot=0.0, cx=W / 2, cy=H / 2):
        self.z, self.x, self.y, self.r, self.cx, self.cy = zoom, x, y, rot, cx, cy

    def push(self, depth=1.0):
        """Слой на глубине depth: 1 — как камера, 0 — не двигается, >1 — ближе к нам."""
        c = m.c
        c.save()
        z = 1 + (self.z - 1) * depth
        c.translate(self.cx, self.cy)
        c.rotate(self.r * depth)
        c.scale(z, z)
        c.translate(-self.cx - self.x * depth, -self.cy - self.y * depth)

    @staticmethod
    def pop():
        m.c.restore()


def shake(t, amp, seed=0.0, freq=1.0):
    return amp * noise(t * freq * 6, seed), amp * noise(t * freq * 6, seed + 9.3), amp * 0.003 * noise(t * freq * 4, seed + 4.1)


# ——— текст ———

@lru_cache(None)
def face(name):
    return skia.Typeface.MakeFromFile(str(FONTS / name))


def text_path(s, size, fontname="Oswald-Bold.ttf", spacing=0.0):
    f = skia.Font(face(fontname), size)
    f.setEdging(skia.Font.Edging.kAntiAlias)
    blob = skia.TextBlob.MakeFromString(s, f)
    w = f.measureText(s) + spacing * max(0, len(s) - 1)
    return f, blob, w


def text(c, s, x, y, size, color="ffffff", fontname="Oswald-Bold.ttf", align="c", shadow=0.6, stroke=0.0, stroke_col="000000", alpha=1.0, spacing=0.0, glowc=None):
    f = skia.Font(face(fontname), size)
    f.setEdging(skia.Font.Edging.kAntiAlias)
    w = f.measureText(s)
    x0 = x - w / 2 if align == "c" else (x - w if align == "r" else x)
    if shadow:
        pa = skia.Paint(Color=(int(255 * shadow * alpha) << 24), AntiAlias=True, MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, size * 0.09))
        c.drawString(s, x0 + size * 0.02, y + size * 0.05, f, pa)
    if glowc:
        pa = skia.Paint(Color=(int(150 * alpha) << 24) + int(glowc, 16), AntiAlias=True, MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, size * 0.22))
        c.drawString(s, x0, y, f, pa)
    if stroke:
        pa = skia.Paint(Color=(int(255 * alpha) << 24) + int(stroke_col, 16), AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=stroke, StrokeJoin=skia.Paint.kRound_Join)
        c.drawString(s, x0, y, f, pa)
    pa = skia.Paint(Color=(int(255 * alpha) << 24) + int(color[-6:], 16), AntiAlias=True)
    c.drawString(s, x0, y, f, pa)
    return w


def gold(c, s, x, y, size, alpha=1.0, fontname="Oswald-Bold.ttf", top="fff1b8", mid="f6c14d", low="b66a1c"):
    """Крупная золотая цифра, как у «Династии»: градиент, тёмная обводка, свечение."""
    f = skia.Font(face(fontname), size)
    f.setEdging(skia.Font.Edging.kAntiAlias)
    w = f.measureText(s)
    x0 = x - w / 2
    a8 = int(255 * alpha) << 24
    c.drawString(s, x0, y, f, skia.Paint(Color=(int(170 * alpha) << 24) + 0xffb347, AntiAlias=True, MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, size * 0.28)))
    c.drawString(s, x0 + size * 0.025, y + size * 0.05, f, skia.Paint(Color=(int(200 * alpha) << 24) + 0x2a1405, AntiAlias=True, MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, size * 0.04)))
    c.drawString(s, x0, y, f, skia.Paint(Color=a8 + 0x3a1d08, AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=size * 0.06, StrokeJoin=skia.Paint.kRound_Join))
    sh = skia.GradientShader.MakeLinear([(0, y - size * 0.78), (0, y)], [a8 + int(top, 16), a8 + int(mid, 16), a8 + int(low, 16)], [0, 0.55, 1])
    c.drawString(s, x0, y, f, skia.Paint(Shader=sh, AntiAlias=True))
    sh2 = skia.GradientShader.MakeLinear([(0, y - size * 0.78), (0, y - size * 0.4)], [(int(180 * alpha) << 24) + 0xffffff, 0x00ffffff])
    c.drawString(s, x0, y, f, skia.Paint(Shader=sh2, AntiAlias=True))
    return w


def tag(c, s, x, y, size=26, color="f6c14d", alpha=1.0, bg="d0140d08"):
    """Маленькая плашка-подпись под цифрой."""
    f = skia.Font(face("Oswald-Medium.ttf"), size)
    w = f.measureText(s)
    pa = skia.Paint(Color=(int(int(bg[:2], 16) * alpha) << 24) + int(bg[2:], 16), AntiAlias=True)
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(x - w / 2 - 14, y - size * 0.95, x + w / 2 + 14, y + size * 0.38), 6, 6), pa)
    c.drawString(s, x - w / 2, y, f, skia.Paint(Color=(int(255 * alpha) << 24) + int(color, 16), AntiAlias=True))


# ——— обработка кадра ———

@lru_cache(None)
def _grain(seed):
    rng = np.random.default_rng(seed)
    g = rng.normal(0, 1, (H // 2, W // 2)).astype(np.float32)
    return cv2.resize(g, (W, H), interpolation=cv2.INTER_LINEAR)


@lru_cache(None)
def _vign(strength):
    y, x = np.mgrid[0:H, 0:W].astype(np.float32)
    d = np.sqrt(((x - W / 2) / (W * 0.62)) ** 2 + ((y - H / 2) / (H * 0.58)) ** 2)
    return np.clip(1 - strength * np.clip(d - 0.45, 0, None) ** 1.6, 0, 1)[..., None]


def finish(img, i, bloom=0.35, vign=0.85, grain=0.035, lift=(0, 0, 0), gain=(1, 1, 1), sat=1.0, ca=0.0, top_bot=0.55):
    """Свечение светлого, цвет сцены, виньетка (сверху и снизу сильнее, как у «Династии»), зерно."""
    f = img.astype(np.float32) / 255
    if bloom:
        sm = cv2.resize(f, (W // 4, H // 4), interpolation=cv2.INTER_AREA)
        hi = np.clip(sm - 0.55, 0, None) * 2.2
        hi = cv2.GaussianBlur(hi, (0, 0), 9) + cv2.GaussianBlur(hi, (0, 0), 26) * 0.7
        f = f + bloom * cv2.resize(hi, (W, H), interpolation=cv2.INTER_LINEAR)
    if sat != 1.0:
        g = f.mean(axis=2, keepdims=True)
        f = g + (f - g) * sat
    f = f * np.array(gain, np.float32) + np.array(lift, np.float32) * (1 - f)
    if ca:
        s = int(ca)
        f[:, :, 0] = np.roll(f[:, :, 0], s, axis=1)
        f[:, :, 2] = np.roll(f[:, :, 2], -s, axis=1)
    f = f * _vign(vign)
    if top_bot:
        y = np.linspace(0, 1, H, dtype=np.float32)[:, None, None]
        band = 1 - top_bot * (np.clip(1 - y / 0.16, 0, 1) ** 2 + np.clip((y - 0.84) / 0.16, 0, 1) ** 2)
        f = f * band
    if grain:
        g = np.roll(_grain(i % 7), (i * 37) % 200, axis=0)
        f = f + grain * g[..., None] * (0.35 + 0.65 * f)
    return np.clip(f * 255, 0, 255).astype(np.uint8)


def motion_blur(img, dx, dy):
    """Смаз по направлению движения камеры (пиксели за кадр)."""
    n = int(max(abs(dx), abs(dy)))
    if n < 2:
        return img
    n = min(n, 140)
    k = np.zeros((2 * n + 1, 2 * n + 1), np.float32)
    for j in range(-n, n + 1):
        x = int(round(n + dx * j / (2 * n)))
        y = int(round(n + dy * j / (2 * n)))
        k[y, x] = 1
    k /= k.sum()
    return cv2.filter2D(img, -1, k, borderType=cv2.BORDER_REFLECT)


def zoom_blur(img, amount, cx=W / 2, cy=H / 2, steps=8):
    """Радиальный смаз при влёте в кадр."""
    if amount < 0.004:
        return img
    acc = img.astype(np.float32)
    for k in range(1, steps):
        s = 1 + amount * k / steps
        M = np.float32([[s, 0, cx - s * cx], [0, s, cy - s * cy]])
        acc += cv2.warpAffine(img, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
    return (acc / steps).astype(np.uint8)

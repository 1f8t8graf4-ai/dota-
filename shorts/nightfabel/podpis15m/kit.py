"""Общее для сцен: кисти, краски, время, рисунки рук. Всё рисует skia, плоско и с одной тенью."""
import io, json, math, os
import cv2
import numpy as np
import skia

W, H, FPS, N = 1080, 1920, 30, 450
POD = os.environ.get("POD", "pod")
FONTS = os.environ.get("FONTS", "fonts")
sin, cos, pi, exp = math.sin, math.cos, math.pi, math.exp


# ---------------------------------------------------------------- время
def cl(x, a=0.0, b=1.0):
    return a if x < a else b if x > b else x


def k01(t, a, b):
    return cl((t - a) / (b - a)) if b != a else float(t >= a)


def io_(t, a=0, b=1):
    k = k01(t, a, b)
    return k * k * (3 - 2 * k)


def out(t, a=0, b=1, p=3):
    return 1 - (1 - k01(t, a, b)) ** p


def in_(t, a=0, b=1, p=3):
    return k01(t, a, b) ** p


def back(t, a=0, b=1, s=1.9):
    """Влёт с перелётом."""
    k = k01(t, a, b) - 1
    return k * k * ((s + 1) * k + s) + 1


def spring(t, a, w=1.1, d=0.16):
    """Затухающая дрожь после удара на кадре a: 1 -> 0."""
    n = t - a
    return 0.0 if n < 0 else cos(n * w) * exp(-n * d)


def mix(a, b, k):
    if isinstance(a, (tuple, list)):
        return tuple(x + (y - x) * k for x, y in zip(a, b))
    return a + (b - a) * k


def rnd(*s):
    return np.random.default_rng([int(abs(x) * 1000) + 7 for x in s])


# ---------------------------------------------------------------- краски
def C(h, a=1.0):
    if isinstance(h, int):
        return h
    h = h.lstrip("#")
    return skia.Color(int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16), int(round(cl(a) * 255)))


def cmix(a, b, k):
    f = lambda h: [int(h.lstrip("#")[i : i + 2], 16) for i in (0, 2, 4)]
    return "%02x%02x%02x" % tuple(int(round(cl(x + (y - x) * k, 0, 255))) for x, y in zip(f(a), f(b)))


def lin(x0, y0, x1, y1, cs, ps=None):
    return skia.GradientShader.MakeLinear([skia.Point(x0, y0), skia.Point(x1, y1)], [c if isinstance(c, int) else C(c) for c in cs], ps)


def rad(x, y, r, cs, ps=None):
    return skia.GradientShader.MakeRadial(skia.Point(x, y), max(r, 0.01), [c if isinstance(c, int) else C(c) for c in cs], ps)


def pt(c="000000", a=1.0, w=None, blur=0, mode=None, cap=True, sh=None):
    p = skia.Paint(AntiAlias=True)
    if sh is not None:
        p.setShader(sh)
        p.setAlphaf(cl(a))
    else:
        p.setColor(C(c, a))
    if w is not None:
        p.setStyle(skia.Paint.kStroke_Style)
        p.setStrokeWidth(w)
        if cap:
            p.setStrokeCap(skia.Paint.kRound_Cap)
        p.setStrokeJoin(skia.Paint.kRound_Join)
    if blur:
        p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, blur))
    if mode:
        p.setBlendMode(getattr(skia.BlendMode, "k" + mode))
    return p


# ---------------------------------------------------------------- формы
def poly(q, close=True):
    p = skia.Path()
    p.moveTo(*map(float, q[0]))
    for a in q[1:]:
        p.lineTo(*map(float, a))
    if close:
        p.close()
    return p


def curve(q, close=False, k=1 / 6):
    """Гладкая линия через точки."""
    q = [np.asarray(a, "f8") for a in q]
    n = len(q)
    g = (lambda i: q[i % n]) if close else (lambda i: q[min(max(i, 0), n - 1)])
    p = skia.Path()
    p.moveTo(*map(float, q[0]))
    for i in range(n if close else n - 1):
        a, b, c, d = g(i - 1), g(i), g(i + 1), g(i + 2)
        p.cubicTo(*map(float, (*(b + (c - a) * k), *(c - (d - b) * k), *c)))
    if close:
        p.close()
    return p


def rr(x, y, w, h, r=0):
    p = skia.Path()
    p.addRoundRect(skia.Rect.MakeXYWH(x, y, w, h), r, r)
    return p


def ell(x, y, rx, ry=None):
    p = skia.Path()
    ry = rx if ry is None else ry
    p.addOval(skia.Rect.MakeXYWH(x - rx, y - ry, 2 * rx, 2 * ry))
    return p


class at:
    """with at(c, x, y, s, r): сдвиг, размер, поворот в градусах."""

    def __init__(self, c, x=0, y=0, s=1.0, r=0.0, sy=None, skew=0.0):
        self.c, self.a = c, (x, y, s, r, sy, skew)

    def __enter__(self):
        x, y, s, r, sy, k = self.a
        self.c.save()
        self.c.translate(x, y)
        if r:
            self.c.rotate(r)
        if k:
            self.c.skew(k, 0)
        self.c.scale(s, s if sy is None else sy)
        return self.c

    def __exit__(self, *_):
        self.c.restore()


class clip:
    def __init__(self, c, p, aa=True):
        self.c, self.p, self.aa = c, p, aa

    def __enter__(self):
        self.c.save()
        if isinstance(self.p, skia.Path):
            self.c.clipPath(self.p, skia.ClipOp.kIntersect, self.aa)
        else:
            self.c.clipRect(self.p, skia.ClipOp.kIntersect, self.aa)
        return self.c

    def __exit__(self, *_):
        self.c.restore()


def obj(c, p, sh, dark=None, dc="000000", da=0.35, line=None, lw=2.0, la=1.0, rim=(), rc="fff2cf", rw=5.0, ra=0.85):
    """Предмет: заливка, форма тени внутри, тонкая линия, световые штрихи."""
    c.drawPath(p, pt(sh=sh) if isinstance(sh, skia.Shader) else pt(sh))
    if dark is not None:
        with clip(c, p):
            for d in dark if isinstance(dark, (list, tuple)) else [dark]:
                c.drawPath(d, pt(dc, da) if not isinstance(dc, skia.Shader) else pt(sh=dc, a=da))
    if line:
        c.drawPath(p, pt(line, la, lw))
    for r in rim:
        c.drawPath(r if isinstance(r, skia.Path) else curve(r), pt(rc, ra, rw))


# ---------------------------------------------------------------- буквы
_F = {}


def face(name, wght=None):
    k = (name, wght)
    if k not in _F:
        p = os.path.join(FONTS, name)
        if wght:
            from fontTools.ttLib import TTFont
            from fontTools.varLib import instancer

            b = io.BytesIO()
            instancer.instantiateVariableFont(TTFont(p), {"wght": wght}).save(b)
            _F[k] = skia.Typeface.MakeFromData(skia.Data.MakeWithCopy(b.getvalue()))
        else:
            _F[k] = skia.Typeface.MakeFromFile(p)
        assert _F[k], p
    return _F[k]


RUBIK = lambda w=800: face("Rubik[wght].ttf", w)
RUSSO = lambda: face("RussoOne-Regular.ttf")
SERIF = lambda b=False: face("PT_Serif-Web-Bold.ttf" if b else "PT_Serif-Web-Regular.ttf")
SANS = lambda b=False: face("PT_Sans-Web-Bold.ttf" if b else "PT_Sans-Web-Regular.ttf")
HAND = lambda: face("Caveat[wght].ttf", 700)


def font(f, size):
    x = skia.Font(f, size)
    x.setSubpixel(True)
    x.setEdging(skia.Font.Edging.kAntiAlias)
    return x


def text(c, s, x, y, size, f=None, p=None, al=0.5, gap=0.0):
    """y — базовая линия; al: 0 слева, 0.5 середина, 1 справа; gap — разрядка в долях размера."""
    f = font(f or RUBIK(), size)
    p = p or pt("ffffff")
    if gap:
        w = [f.measureText(k) + gap * size for k in s]
        x -= (sum(w) - gap * size) * al
        for k, d in zip(s, w):
            c.drawString(k, x, y, f, p)
            x += d
        return
    c.drawString(s, x - f.measureText(s) * al, y, f, p)


# ---------------------------------------------------------------- картинки
_I, _A = {}, {}


def bitmap(a):
    """BGRA с умноженной прозрачностью -> картинка с уменьшенными копиями."""
    a = np.ascontiguousarray(a)
    im = skia.Image.fromarray(a, colorType=skia.kBGRA_8888_ColorType, copy=True)
    return im.withDefaultMipmaps() or im


SAMP = skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear)


def hand(c, n, x, y, s=1.0, r=0.0, flip=False, a=1.0, shadow=None, tint=None):
    """Рисунок руки: опорная точка (кончик пера, подошва печати...) в (x, y)."""
    if n not in _I:
        if not _A:
            _A.update(json.load(open(POD + "/spr/at.json")))
        _I[n] = bitmap(cv2.imread(f"{POD}/spr/{n}.png", -1))
    im, (ax, ay) = _I[n], _A[n]
    c.save()
    if shadow:
        dx, dy, bl, al = shadow
        k = f"{n}.sh{int(bl / s / 8)}"
        if k not in _I:  # тень размывается один раз и мелко
            q = cv2.imread(f"{POD}/spr/{n}.png", -1)[..., 3]
            m = 160
            q = cv2.copyMakeBorder(q, m, m, m, m, cv2.BORDER_CONSTANT)
            q = cv2.resize(q, None, fx=0.2, fy=0.2, interpolation=cv2.INTER_AREA)
            q = cv2.GaussianBlur(q, (0, 0), max(0.6, bl / s * 0.2))
            _I[k] = skia.Image.fromarray(np.dstack([q] * 4).copy(), colorType=skia.kBGRA_8888_ColorType, copy=True)
        c.save()
        c.translate(x + dx, y + dy)
        c.rotate(r)
        c.scale(-s if flip else s, s)
        c.translate(-ax - 160, -ay - 160)
        c.scale(5, 5)
        p = skia.Paint(AntiAlias=True)
        p.setColorFilter(skia.ColorFilters.Blend(C("120a1c", al), skia.BlendMode.kSrcIn))
        c.drawImage(_I[k], 0, 0, SAMP, p)
        c.restore()
    c.translate(x, y)
    c.rotate(r)
    c.scale(-s if flip else s, s)
    p = skia.Paint(AntiAlias=True)
    p.setAlphaf(a)
    if tint:
        p.setColorFilter(skia.ColorFilters.Blend(C(*tint), skia.BlendMode.kSrcATop))
    c.drawImage(im, -ax, -ay, SAMP, p)
    c.restore()


def cached(key, w, h, fn, s=1.0):
    """Неподвижное рисуется один раз."""
    if key not in _I:
        q = skia.Surface(int(w * s), int(h * s))
        c = q.getCanvas()
        c.scale(s, s)
        fn(c)
        im = q.makeImageSnapshot()
        _I[key] = im.withDefaultMipmaps() or im
    return _I[key]


def put(c, key, w, h, fn, x=0, y=0, s=1.0, p=None):
    im = cached(key, w, h, fn, s)
    c.save()
    c.translate(x, y)
    c.scale(1 / s, 1 / s)
    c.drawImage(im, 0, 0, SAMP, p)
    c.restore()


# ---------------------------------------------------------------- фактура
def _noise(seed, n=512):
    r = np.random.default_rng(seed)
    a = r.normal(0, 1, (n, n)).astype("f4")
    b = cv2.GaussianBlur(np.tile(a, (3, 3)), (0, 0), 0.7)[n : 2 * n, n : 2 * n]
    return b / b.std()


def grain(c, p, col="ffffff", a=0.10, size=1.0, seed=1, thr=0.6):
    """Зерно кистью внутри формы."""
    k = f"grain{seed}{thr}"
    if k not in _I:
        z = np.clip((_noise(seed) - thr) * 200, 0, 255).astype("u1")
        im = skia.Image.fromarray(np.dstack([z] * 4).copy(), colorType=skia.kBGRA_8888_ColorType, copy=True)
        _I[k] = im
    q = pt(sh=_I[k].makeShader(skia.TileMode.kRepeat, skia.TileMode.kRepeat, SAMP, skia.Matrix.Scale(size, size)), a=a)
    q.setColorFilter(skia.ColorFilters.Blend(C(col), skia.BlendMode.kSrcIn))
    if isinstance(p, skia.Path):
        c.drawPath(p, q)
    else:
        c.drawRect(p, q)


def grainshade(c, p, sh, seed=2, size=1.0):
    """Мягкая тень точками, как мелом: видна там, где непрозрачен градиент sh."""
    k = f"stip{seed}"
    if k not in _I:
        z = np.clip(_noise(seed) * 110 + 128, 0, 255).astype("u1")
        _I[k] = skia.Image.fromarray(np.dstack([z] * 4).copy(), colorType=skia.kBGRA_8888_ColorType, copy=True)
    g = _I[k].makeShader(skia.TileMode.kRepeat, skia.TileMode.kRepeat, SAMP, skia.Matrix.Scale(size, size))
    q = skia.Paint(AntiAlias=True)
    q.setShader(skia.Shaders.Blend(skia.BlendMode.kDstIn, sh, g))
    c.drawPath(p, q)


def glow(c, x, y, r, col, a=0.6):
    c.drawCircle(x, y, r, pt(sh=rad(x, y, r, [C(col, a), C(col, a * 0.35), C(col, 0)], [0, 0.4, 1]), mode="Screen"))


def lines_burst(c, x, y, r0, r1, n, col, a, seed, w=0.012, rot=0.0):
    """Скоростные линии от точки."""
    q = rnd(seed)
    for i in range(n):
        t = 2 * pi * (i + q.uniform(-0.3, 0.3)) / n + rot
        k = q.uniform(0.6, 1)
        ww = w * q.uniform(0.4, 1.6)
        a0, b0 = r0 * q.uniform(0.9, 1.5), r1 * k
        p = poly([(x + a0 * cos(t), y + a0 * sin(t)), (x + b0 * cos(t - ww), y + b0 * sin(t - ww)), (x + b0 * cos(t + ww), y + b0 * sin(t + ww))])
        c.drawPath(p, pt(col, a))


def star(x, y, r, n=14, seed=1, q=0.55, rot=0.0):
    """Рваная вспышка."""
    g = rnd(seed)
    p = []
    for i in range(2 * n):
        t = pi * i / n + rot
        k = r * (g.uniform(0.82, 1.12) if i % 2 == 0 else q * g.uniform(0.85, 1.1))
        p.append((x + k * cos(t), y + k * sin(t)))
    return poly(p)

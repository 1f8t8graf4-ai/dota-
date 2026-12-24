"""Фигура героя: суставы считаются в объёме, рисуется всё плоскими формами со светом, как Вадим A2.

Единицы: 700 точек на метр, x вправо, y вниз, z к зрителю. Ноль между глаз, плечи на y = 132.
"""

import os
import sys
from math import atan2, cos, degrees, hypot, pi, sin
from pathlib import Path

import numpy as np
import skia

HERE = Path(__file__).resolve().parent
os.environ.setdefault("DUET", str(HERE / "out"))
Path(os.environ["DUET"]).mkdir(parents=True, exist_ok=True)
sys.path.insert(0, str(HERE.parent / "rush"))
sys.path.insert(0, str(HERE))
import moderngl  # noqa: E402

_ctx = None
_make = moderngl.create_standalone_context


def shared(**kw):
    """Один контекст OpenGL на улицу и кисти. В Linux без экрана работает через EGL."""
    global _ctx
    if _ctx is None:
        _ctx = _make(**({} if os.name == "nt" else dict(backend="egl")))
    return _ctx


moderngl.create_standalone_context = shared

from PIL import ImageFont  # noqa: E402

_font = ImageFont.truetype


def font(name=None, *a, **kw):
    """Вывески «Драйва» просят шрифты Windows; без них берётся Montserrat из репозитория."""
    try:
        return _font(name, *a, **kw)
    except OSError:
        return _font(str(HERE.parents[3] / "tools/tt_demo_fonts/Montserrat-700.ttf"), *a, **kw)


ImageFont.truetype = font
import mirror as m  # noqa: E402  краски, градиенты и слой исходного «Драйва»
import hand  # noqa: E402

P, L, R, G, X, tr, pop, glow = m.P, m.L, m.R, m.G, m.X, m.tr, m.pop, m.glow
U = 700.0


def mix(a, b, t):
    return a + (b - a) * t


def S(t, a=0.0, b=1.0):
    x = min(1, max(0, (t - a) / (b - a)))
    return x * x * (3 - 2 * x)


def v(*p):
    return np.array(p, "f8")


def spath(pts, close=True):
    p = skia.Path()
    p.moveTo(*map(float, pts[0]))
    for q in pts[1:]:
        p.lineTo(*map(float, q))
    if close:
        p.close()
    return p


def paint(col, blur=0.0, width=0.0, cap=True):
    a = int(col if len(col) == 8 else "ff" + col, 16)
    q = skia.Paint(AntiAlias=True, Color=a)
    if width:
        q.setStyle(skia.Paint.kStroke_Style)
        q.setStrokeWidth(width)
        q.setStrokeJoin(skia.Paint.kRound_Join)
        if cap:
            q.setStrokeCap(skia.Paint.kRound_Cap)
    if blur:
        q.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, blur))
    return q


def bone(a, b, l1, l2, pole):
    """Средний сустав по двум длинам. pole — куда смотрит локоть или колено."""
    d = b - a
    n = np.linalg.norm(d)
    n2 = min(n, (l1 + l2) * 0.999)
    d = d / (n + 1e-9)
    x = (l1 * l1 - l2 * l2 + n2 * n2) / (2 * n2)
    h = max(0.0, l1 * l1 - x * x) ** 0.5
    p = pole - d * pole.dot(d)
    p /= np.linalg.norm(p) + 1e-9
    return a + d * x + p * h, a + d * n2


class Lens:
    """Проекция суставов: ближнее крупнее."""

    def __init__(self, dist=2100.0, cy=250.0):
        self.d, self.cy = dist, cy

    def __call__(self, p):
        k = self.d / (self.d - p[2])
        return v(p[0] * k, self.cy + (p[1] - self.cy) * k), k


def spine(pts, rad, n=44, cut=0.24):
    """Сглаженная ось через суставы: точки, радиусы, нормали."""
    q = [np.append(a, r) for a, r in zip(pts, rad)]
    for k in range(4):
        o = [q[0]]
        c = cut if k == 0 else 0.25
        for i in range(len(q) - 1):
            if i:
                o.append(q[i] + (q[i + 1] - q[i]) * c)
            if i < len(q) - 2:
                o.append(q[i] + (q[i + 1] - q[i]) * (1 - c))
        o.append(q[-1])
        q = o
    q = np.array(q)
    s = np.r_[0, np.cumsum(np.hypot(*np.diff(q[:, :2], axis=0).T) + 1e-6)]
    t = np.linspace(0, s[-1], n + 1)
    q = np.column_stack([np.interp(t, s, q[:, j]) for j in range(3)])
    d = np.gradient(q[:, :2], axis=0)
    d /= np.linalg.norm(d, axis=1, keepdims=True) + 1e-9
    return q[:, :2], q[:, 2], np.column_stack([-d[:, 1], d[:, 0]]), t


CLOTH = {
    "navy": dict(deep="0a1222", dark="16243c", base="263d59", lit="3d5b78", hi="7fa0b8", line="8ca9bf"),
    "blue": dict(deep="0a1530", dark="152950", base="264479", lit="3d62a0", hi="86aede", line="8fb4e0"),
    "coal": dict(deep="0c0a14", dark="1d1a28", base="322d3f", lit="4d465b", hi="8a8299", line="9d94ab"),
    "linen": dict(deep="6f6a92", dark="a7a6c4", base="dcdbe6", lit="f5f1ec", hi="fffaf0", line="ffffff"),
    "trouser": dict(deep="080d19", dark="111b2e", base="1c2b42", lit="2c4059", hi="55738b", line="6f8da6"),
    "black": dict(deep="07060c", dark="14121c", base="211f2b", lit="33303f", hi="5d586b", line="6f697d"),
}


def tube(pts, rad, cl, light=(-0.75, -0.66), cut=0.24, folds=(), rimcol=None, n=44, caps=(False, False), ends=(0.06, 0.95)):
    """Рукав или штанина: силуэт, тень с одной стороны, свет с другой, складки у сгиба."""
    c = m.c
    q, r, nn, t = spine(pts, rad, n, cut)
    L_ = v(*light) / hypot(*light)
    k = nn @ L_
    k = np.convolve(np.pad(k, 5, "edge"), np.ones(11) / 11, "valid")
    sd = np.where(np.abs(k) < 0.12, np.sign(k.mean() or 1), np.sign(k))
    sd = np.sign(np.convolve(np.pad(sd, 5, "edge"), np.ones(11) / 11, "valid") + 1e-6)
    A, B = q + nn * r[:, None], q - nn * r[:, None]
    an = np.linspace(0, pi, 15)[1:-1, None]
    d0, d1 = v(nn[0][1], -nn[0][0]), v(nn[-1][1], -nn[-1][0])
    e1 = [q[-1] + (nn[-1] * np.cos(an) + d1 * np.sin(an)) * r[-1]] if caps[1] else []
    e0 = [q[0] + (-nn[0] * np.cos(an) - d0 * np.sin(an)) * r[0]] if caps[0] else []
    out = spath(np.vstack([A, *e1, B[::-1], *e0]))
    c.drawPath(out, paint(cl["base"]))
    c.save()
    c.clipPath(out, True)
    w = float(np.mean(r))
    lit = nn * sd[:, None]
    q0, r0_, lit0 = q, r, lit
    q = np.vstack([q[0] - d0 * r[0], q, q[-1] + d1 * r[-1]]) if (caps[0] or caps[1]) else q
    if len(q) != len(r):
        r, lit = np.r_[r[0], r, r[-1]], np.vstack([lit[0], lit, lit[-1]])
    sh = np.vstack([q - lit * (r * 0.10)[:, None], (q - lit * (r * 1.6)[:, None])[::-1]])
    c.drawPath(spath(sh), paint(cl["dark"], w * 0.16))
    sh2 = np.vstack([q - lit * (r * 0.62)[:, None], (q - lit * (r * 1.7)[:, None])[::-1]])
    c.drawPath(spath(sh2), paint(cl["deep"], w * 0.13))
    li = np.vstack([q + lit * (r * 0.50)[:, None], (q + lit * (r * 0.92)[:, None])[::-1]])
    c.drawPath(spath(li), paint(cl["lit"], w * 0.10))
    q, r, lit = q0, r0_, lit0
    for f in folds:
        i, a, b, ln, th = f
        j = int(np.clip(i * n, 1, n - 1))
        g = nn[j]
        tdir = v(g[1], -g[0])
        p0, p2 = q[j] + g * r[j] * a, q[j] + g * r[j] * b + tdir * ln * r[j]
        pm = (p0 + p2) / 2 + tdir * ln * r[j] * 0.22 + g * 0.0
        e = (p2 - p0) / (np.linalg.norm(p2 - p0) + 1e-6)
        o = v(-e[1], e[0]) * th * r[j]
        for col, sgn, off in ((cl["deep"], 1, 0), (cl["lit"], -1, 1.0)):
            z = skia.Path()
            s0 = p0 + o * off * sgn
            z.moveTo(*map(float, s0))
            z.quadTo(*map(float, pm + o * (1 + off) * sgn), *map(float, p2 + o * off * sgn))
            z.quadTo(*map(float, pm + o * (off - 0.1) * sgn), *map(float, s0))
            c.drawPath(z, paint(("d0" if sgn > 0 else "a0") + col, 0.6))
    c.restore()
    e = q + lit * (r * 0.965)[:, None]
    a, b = int(n * ends[0]), int(n * ends[1])
    c.drawPath(spath(e[a:b], False), paint("9a" + cl["line"], 0, max(1.1, w * 0.045)))
    if rimcol:
        e = q - lit * (r * 0.955)[:, None]
        c.drawPath(spath(e[int(n * max(0.12, ends[0])) : int(n * min(0.92, ends[1]))], False), paint(rimcol, 0.6, max(1.6, w * 0.075)))
    return q, r, nn


def put_hand(pose, side, at, k, y, palm, skin=hand.SKIN, size=1.0, rim_k=0.5):
    """Кисть у запястья: y — направление пальцев, palm — куда смотрит ладонь (y вверх)."""
    mt = m.c.getTotalMatrix()
    sc = hypot(mt.getScaleX(), mt.getSkewY())
    px = U * k * size
    s, (x, y0), q = hand.sprite(pose, side, hand.basis(y, palm), max(24, round(px * sc / 4) * 4), skin, rim_k=rim_k)
    q = px / q
    img = skia.Image.fromarray(s, colorType=skia.kRGBA_8888_ColorType, alphaType=skia.kPremul_AlphaType)
    m.c.drawImageRect(img, skia.Rect.MakeXYWH(at[0] + x * q, at[1] + y0 * q, s.shape[1] * q, s.shape[0] * q), skia.SamplingOptions(skia.FilterMode.kLinear))


def arm(side, S0, W0, lens, cl, pose, finger, palm, pole=None, skin=hand.SKIN, l1=205, l2=186, rolled=False, watch=False, rim=None, wide=1.0, hand_size=1.06, shirt="d5dbe0"):
    """Рука целиком. side = −1 слева в кадре. finger и palm заданы в осях x вправо, y вниз, z к зрителю."""
    pole = v(side * 0.55, 0.9, -0.55) if pole is None else pole
    E, W = bone(S0, W0, l1, l2, pole)
    (s2, ks), (e2, ke), (w2, kw) = lens(S0), lens(E), lens(W)
    inner = s2 + v(-side * 20, -6)
    f3 = v(finger[0], -finger[1], finger[2])
    p3 = v(palm[0], -palm[1], palm[2])
    fore = (w2 - e2) / (np.linalg.norm(w2 - e2) + 1e-6)
    fd = v(finger[0], finger[1])
    fl = np.linalg.norm(fd)
    base = w2 + (fd / (fl + 1e-6)) * 2 * kw * min(1, fl)
    # sx: у левой в кадре руки большой палец справа, когда ладонь к зрителю
    hs = -1 if side < 0 else 1
    hs = -hs
    toward = W[2] > E[2] + 60
    away = finger[2] < -0.75

    def paw():
        put_hand(pose, hs, base, kw, f3, p3, skin, hand_size)

    def cuff():
        d = fore if np.linalg.norm(w2 - e2) > 30 else fd / (fl + 1e-6)
        g = v(-d[1], d[0])
        a, b = w2 - d * 6 * kw, w2 + d * 9 * kw
        r0 = 31.5 * kw * wide
        c = m.c
        p = spath([a + g * r0, b + g * r0 * 0.95, b - g * r0 * 0.95, a - g * r0])
        c.drawPath(p, paint(shirt))
        c.drawPath(spath([a - g * r0 * 0.1, b - g * r0 * 0.05, b - g * r0 * 0.95, a - g * r0]), paint("8c98b4"))
        c.drawPath(spath([b + g * r0 * 0.9, b - g * r0 * 0.9], False), paint("d0ffffff", 0, 1.3))

    def sleeve():
        # рукав рисуется отдельным слоем, у проймы растворяется в пиджаке: шара на плече нет
        m.c.saveLayer(None, None)
        body_()
        q = skia.Paint(AntiAlias=True)
        q.setBlendMode(skia.BlendMode.kDstOut)
        at = s2 + v(-side * 50 * ks, 30 * ks)
        q.setShader(skia.GradientShader.MakeRadial((float(at[0]), float(at[1])), float(82 * ks), [0xFF000000, 0xFF000000, 0x00000000], [0.0, 0.42, 1.0]))
        m.c.drawCircle(float(at[0]), float(at[1]), float(82 * ks), q)
        m.c.restore()

    def body_():
        r = [44 * ks, 54 * ks * wide, 45 * ke * wide, 36 * kw * wide]
        en = w2 - fore * 7 * kw
        bend = 1 - max(-1, min(1, float(np.dot((e2 - s2) / (np.linalg.norm(e2 - s2) + 1e-6), fore))))
        f = [(0.16, 0.95, -0.2, 0.9, 0.10), (0.30, -0.9, 0.1, 0.7, 0.08)]
        if bend > 0.25:
            f += [(0.55, 1.0, -0.35, 0.35, 0.13), (0.60, 1.0, -0.15, -0.35, 0.12), (0.51, -1.0, 0.3, -0.3, 0.11), (0.66, -0.95, 0.25, 0.45, 0.09)]
        f += [(0.86, 0.9, -0.3, 0.3, 0.09)]
        if rolled:
            c0 = e2 + (w2 - e2) * 0.20
            sk = dict(deep=skin["deep"], dark=skin["shade"], base=skin["base"], lit=skin["hi"], hi=skin["hi"], line=skin["hi"])
            tube([e2, e2 + (w2 - e2) * 0.45, w2 + fore * 4], [38 * ke, 36 * (ke + kw) / 2, 24.5 * kw], sk, cut=0.3, n=30)
            tube([inner, s2, e2, c0], [46 * ks, 56 * ks * wide, 48 * ke * wide, 46 * ke], cl, folds=f[:2] + [(0.72, 1, -0.3, 0.3, 0.11), (0.78, -1, 0.3, -0.2, 0.1)], rimcol=rim, caps=(True, False), ends=(0.12, 0.95))
            g = v(-fore[1], fore[0])
            for o, rr in ((0, 49), (13, 47)):
                b = c0 + fore * o
                m.c.drawPath(spath([b + g * rr * ke, b + fore * 15 + g * (rr - 1) * ke, b + fore * 15 - g * (rr - 1) * ke, b - g * rr * ke]), paint(cl["lit"]))
                m.c.drawPath(spath([b - g * 5, b + fore * 15 - g * 5, b + fore * 15 - g * (rr - 1) * ke, b - g * rr * ke]), paint(cl["dark"], 2))
                m.c.drawPath(spath([b + fore * 15 + g * (rr - 1) * ke, b + fore * 15 - g * (rr - 1) * ke], False), paint("90" + cl["deep"], 0, 1.6))
        elif bend > 0.75:
            # острый сгиб: плечо и предплечье отдельными формами, ближнее сверху
            up = lambda: tube([inner, s2, e2], [46 * ks, 54 * ks * wide, 45 * ke * wide], cl, folds=f[:2] + [(0.86, 1.0, -0.2, -0.4, 0.12), (0.80, -1.0, 0.2, -0.4, 0.10)], rimcol=rim, caps=(True, True), ends=(0.14, 0.97), n=34)
            lo = lambda: tube([e2, (e2 + en) / 2, en], [45.5 * ke * wide, 42 * (ke + kw) / 2 * wide, r[3]], cl, folds=[(0.16, 1.0, -0.3, 0.5, 0.12), (0.26, -1.0, 0.2, 0.4, 0.11), (0.80, 0.9, -0.3, 0.3, 0.09)], rimcol=rim, caps=(True, False), ends=(0.05, 0.95), n=30)
            if W[2] > E[2] - 20:
                up()
                g0 = v(-fore[1], fore[0])
                m.c.drawPath(spath([e2 + g0 * 40 * ke, en + g0 * 34 * kw, en - g0 * 34 * kw, e2 - g0 * 40 * ke]), paint("70" + cl["deep"], 9))
                lo()
            else:
                lo(), up()
            g = v(-fore[1], fore[0])
            for j in range(3):
                b = en - fore * (15 + j * 11) * kw - g * side * 20 * kw * wide
                m.c.drawCircle(float(b[0]), float(b[1]), 2.7 * kw, paint(cl["hi"]))
        else:
            tube([inner, s2, e2, en], [46 * ks] + r[1:], cl, folds=f, rimcol=rim, caps=(True, False), ends=(0.12, 0.95))
            g = v(-fore[1], fore[0])
            for j in range(3):
                b = en - fore * (15 + j * 11) * kw - g * side * 20 * kw * wide
                m.c.drawCircle(float(b[0]), float(b[1]), 2.7 * kw, paint(cl["hi"]))

    if toward and not away and finger[2] > 0.2:
        sleeve()
        if not rolled:
            cuff()
        paw()
    else:
        if not rolled:
            cuff()
        paw()
        sleeve()
    if watch:
        g = v(-fore[1], fore[0])
        b = w2 - fore * (2 if rolled else -4) * kw
        m.c.drawPath(spath([b + g * 27 * kw, b - g * 27 * kw], False), paint("2b1a18", 0, 12 * kw, False))
        for r0, col in ((14.5, "d8a84f"), (12, "0f1724")):
            m.c.drawCircle(float(b[0]), float(b[1]), r0 * kw, paint(col))
        for a in (-0.6, 1.4):
            m.c.drawLine(float(b[0]), float(b[1]), float(b[0] + cos(a) * 8 * kw), float(b[1] + sin(a) * 8 * kw), paint("f5e6c0", 0, 1.8 * kw))
    return E, W


def shoe(ank, toe, k, front):
    """Туфля: ankle → toe в кадре. front — видна носком к зрителю."""
    c = m.c
    d = toe - ank
    n = hypot(*d) + 1e-6
    d /= n
    g = v(-d[1], d[0])
    w = 37 * k
    if front:  # носок к зрителю, подошва внизу
        x, y = toe
        tr(float(x), float(y), float(k))
        P(G(-44, 30, "2c2430", "15111c", "08070d"), (-35, 14), (-40, -16, -27, -48, 0, -50), (27, -48, 40, -16, 35, 14), (30, 27, -30, 27, -35, 14))
        P("0b0910", (-36, 13), (-20, 25, 20, 25, 36, 13), (36, 22), (22, 34, -22, 34, -36, 22))
        L("7fb7a4b8", 2.2, (-24, -10), (-20, -30, -8, -36, 4, -36))
        L("ff4a3f50", 1.6, (-22, -22), (0, -14, 22, -22))
        pop()
        return
    pts = [ank + g * w * 0.85 - d * 24 * k, ank + g * w * 0.95 + d * 10 * k, toe + g * w * 0.92 - d * 30 * k, toe + g * w * 0.5 + d * 8 * k, toe - g * w * 0.5 + d * 8 * k, toe - g * w * 0.92 - d * 30 * k, ank - g * w * 0.95 + d * 10 * k, ank - g * w * 0.85 - d * 24 * k]
    q = np.array(pts)
    for _ in range(3):
        q = np.vstack([np.stack([a * 0.75 + b * 0.25, a * 0.25 + b * 0.75]) for a, b in zip(q, np.roll(q, -1, 0))])
    p = spath(q)
    c.drawPath(p, paint("17121d"))
    c.save()
    c.clipPath(p, True)
    c.drawPath(spath([ank + g * w * 0.35, toe + g * w * 0.3, toe + g * w * 1.2, ank + g * w * 1.2]), paint("3b3040", 6 * k))
    c.restore()


def leg(side, H0, A0, toe, lens, cl, front, pole=None, rim=None):
    K, A = bone(H0, A0, 292, 288, v(side * 0.10, -0.1, 1.0) if pole is None else pole)
    (h2, kh), (k2, kk), (a2, ka) = lens(H0), lens(K), lens(A)
    (t2, kt) = lens(A + toe)
    shoe(a2, t2, kt, front)
    f = [(0.10, 1.0, -0.4, 0.5, 0.08), (0.46, 1.0, -0.2, 0.2, 0.09), (0.55, -1.0, 0.2, 0.25, 0.09), (0.62, 1.0, -0.1, -0.3, 0.08), (0.90, -1.0, 0.4, -0.2, 0.09), (0.95, 1.0, -0.4, -0.2, 0.09)]
    tube([h2 + v(0, -20), k2, a2 + (a2 - k2) / (np.linalg.norm(a2 - k2) + 1e-6) * 24 * ka], [72 * kh, 57 * kk, 44 * ka], cl, cut=0.2, folds=f, rimcol=rim) if np.dot(k2 - h2, a2 - k2) > 0 else (tube([h2 + v(0, -20), h2 * 0.5 + k2 * 0.5, k2], [72 * kh, 64 * kh, 57 * kk], cl, folds=f[:2], rimcol=rim, caps=(False, True)), tube([k2, (k2 + a2) / 2, a2 + (a2 - k2) * 0.08], [54 * kk, 50 * ka, 44 * ka], cl, folds=f[-2:], rimcol=rim, caps=(True, False)))
    return K, A

"""Сцены ../d9/t10p.py без правок, кроме Вадима за мокрым стеклом: ладони, манжеты и рукава — той же рисовкой, что остальные руки (ruki10.py)."""
import importlib.util, math, os, sys
import numpy as np
import skia

D9 = os.environ.get("D9") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "d9")
_s = importlib.util.spec_from_file_location("t10p9", os.path.join(D9, "t10p.py"))
T9_ = importlib.util.module_from_spec(_s)
sys.modules["t10p9"] = T9_
_s.loader.exec_module(T9_)
globals().update({k: v for k, v in T9_.__dict__.items() if not k.startswith("__")})

import kist10
from kostyum10 import MK, PLE
from risunok import argb
from ruki10 import Ruka10, proyma

UM = 0.0092  # единица рисунка, м
LAD = 1.24  # ладонь у самого стекла ближе к камере, чем лицо, — во столько раз крупнее
CEN = 0.080  # от запястья до точки удара, м
_L10 = {}


class Lico:
    """Камера прямо в лицо, почти без перспективы: x — вправо, z — вверх, y — от зрителя; метр = ppm точек кадра."""

    def __init__(s, ppm):
        d = 60.0
        s.E, s.R, s.F, s.W, s.H = np.array([0, -d, 0.0]), np.array([[1.0, 0, 0], [0, 0, 1], [0, 1, 0]]), ppm * d, W, H
        s.ppm = ppm

    def mir(s, x, y, dep=0.0):
        """Точка кадра → мир; dep — насколько ближе к зрителю, м."""
        k = (60.0 - dep) / 60.0
        return np.array([(x - s.W / 2) / s.ppm * k, -dep, (s.H / 2 - y) / s.ppm * k])


def ruka_k_steklu(cx, cy, s, X_, Y_, rot, sd, kr=1.0):
    """Рука целиком: плечо у пиджака, локоть вниз, ладонь у стекла. s — точек в единице рисунка, (cx, cy) — подбородок."""
    key = (round(cx - X_), round(cy - Y_), round(s, 1), round(rot, 1), sd, round(kr, 2))
    if key not in _L10:
        while len(_L10) > 24:
            _L10.pop(next(iter(_L10)))
        v = Lico(s / UM)
        a = math.radians(rot)
        f = np.array([math.sin(a), 0.10, math.cos(a)])  # куда пальцы: вверх
        h = LAD * kr
        d = CEN * h * v.ppm
        x0, y0 = W / 2, H / 2  # рисуем около середины, на место ставит сдвиг
        W2 = np.array([x0 - math.sin(a) * d, y0 + math.cos(a) * d])
        m = MK["vadim"]
        ru = 0.0555 / UM
        S2 = np.array([x0 + cx - X_ + sd * (20.3 * m["w"] + 0.9 - ru) * s, y0 + cy - Y_ + (6.7 + ru) * s])
        E2 = np.array([max(sd * S2[0], sd * W2[0]) * sd + sd * 2.0 * s, max(S2[1] + 25.5 * s, W2[1] + 19 * s)])
        R = Ruka10(v, "vadim", v.mir(*S2, 0.0), v.mir(*E2, 0.05), v.mir(*W2, 0.16), "open1", f, np.array([0, 1.0, 0.0]), left=sd > 0, k=1.0, L=(-0.62, -0.42, 0.66), r=(0.0555, 0.0535, 0.0455 * h / 1.1), kist_=h, sc=s, rim="8fb4ff", warm="ffd9a8", th=-0.06)
        M = skia.Matrix().setAll(s, 0, float(S2[0] - sd * (20.3 * m["w"] + 0.9 - ru) * s), 0, s, float(S2[1] - (6.7 + ru) * s), 0, 0, 1)
        R.pr = proyma(M, s, sd * (20.3 * m["w"] + 0.9 - ru), 6.7 + ru, ru, sd, "vadim")[:2]
        _L10[key] = R
    return _L10[key], (X_ - W / 2, Y_ - H / 2)


def palm(sd, sc):
    """Силуэт прижатой ладони около (0, 0) и подушечки — вместо прежней перчатки. sc — как в сцене: 1,30 — ладонь у стекла."""
    kr = sc / 1.30
    key = ("p", sd, round(kr, 3))
    if key not in _L10:
        R, _ = ruka_k_steklu(540, 900, 13.2, 540 + sd * 300, 1100, 0.0, sd, kr)
        q = skia.Path(R.fill["hand"])
        q.offset(-W / 2, -H / 2)
        _L10[key] = q
    return skia.Path(_L10[key]), []


def podushechki(c, R, rot, col, a, blur):
    """Где кожа прижата к стеклу, она светлее: кончики пальцев, бугры ладони."""
    p = skia.Paint(AntiAlias=True, Color=argb(col, a), MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, blur))
    J, v = R.Js, R.v
    x = lambda q: (v.W / 2 + q[0] * v.ppm, v.H / 2 - q[2] * v.ppm)
    for i in range(5):
        A, B = np.array(x(J[3 * i + 2, :3])), np.array(x(J[3 * i + 2, 3:]))
        m, r = A * 0.35 + B * 0.65, 0.0085 * R.h * v.ppm
        c.drawOval(skia.Rect.MakeLTRB(*(m - r), *(m + r)), p)
    for q, r in R.bugry:
        m, r = x(q), np.array(r) * R.h * v.ppm
        c.save(), c.translate(*m), c.rotate(rot)
        c.drawOval(skia.Rect.MakeLTRB(-r[0], -r[1], r[0], r[1]), p)
        c.restore()


def za_steklom(c, t, cx, cy, u, hit, PH, HITS):
    """Вадим кричит, ладони упёрты в стекло; чуть не в резкости, потому что за водой."""
    k = 1.0 + 0.05 * u + 0.05 * hit
    s = 13.2 * k
    r = max([0.0] + [sin(pi * cl((t - a) / 0.17)) for a in KRIK])
    r = max(r, 0.45 * (KRIK[0] < t < KRIK[-1] + 0.15))
    P = dict(talk=1.7 * r, mouth="sad", open=0.70 - 0.15 * r, by=-0.2, bi=-0.55, bo=0.35, furrow=0.6, tilt=0.03 * sin(t * 9) + 0.02, nod=0.7 * r, tag=0, loose=0.9, ty=78, look=0.05 * sin(t * 13), _ruk=(-1, 1), _sv=dict(warm="ffd9a8", rim="8fb4ff", k=0.9))
    ops = pero.ask("vadim", round(s, 1), P)
    c.saveLayer(None, skia.Paint(ImageFilter=skia.ImageFilters.Blur(0.9, 0.9)))
    c.save()
    c.translate(cx, cy - 40), c.scale(s, s)
    pero.play(c, ops)
    c.restore()
    for X_, Y_, sd, h, rot, i in PH:
        if (i and t < h) or (not i and t > HITS[2]):
            continue
        o = 1 - io_(t, h - 0.13, h)
        R, (dx, dy) = ruka_k_steklu(cx, cy - 40, s, X_ + 60 * sd * o, Y_ + 70 * o, rot, sd, 1 - 0.09 * o)
        c.save()
        c.translate(dx, dy)
        R.draw(c, *R.pr)
        c.restore()
    c.drawRect(skia.Rect.MakeWH(W, H), skia.Paint(BlendMode=skia.BlendMode.kSrcATop, Shader=skia.GradientShader.MakeLinear([(0, cy - 420), (0, cy + 620)], [skia.Color4f(0.10, 0.16, 0.42, 0.10).toColor(), skia.Color4f(0.04, 0.05, 0.20, 0.50).toColor()])))
    c.restore()


def ladon(c, t, X_, Y_, sd, rot, cx, cy, u, hit):
    """Прижатая ладонь поверх запотевшего стекла: чистая, ниже манжеты рукав уходит в туман."""
    s = 13.2 * (1.0 + 0.05 * u + 0.05 * hit)
    R, (dx, dy) = ruka_k_steklu(cx, cy - 40, s, X_, Y_, rot, sd)
    c.saveLayer(None, None)
    c.translate(dx, dy)
    R.draw(c, *R.pr)
    podushechki(c, R, rot, "ffe6cf", 0.34, 9)
    c.drawPaint(skia.Paint(Color=argb("1c2c6c", 0.26), BlendMode=skia.BlendMode.kSrcATop))  # свет ночной улицы
    w = CEN * R.h * R.v.ppm
    c.translate(W / 2, H / 2), c.rotate(rot)
    c.drawRect(skia.Rect.MakeLTRB(-900, w + 36, 900, 2600), skia.Paint(BlendMode=skia.BlendMode.kDstIn, Shader=skia.GradientShader.MakeLinear([(0, w + 40), (0, w + 230)], [0xFF000000, 0x00000000])))
    c.restore()


_src = T9_._src
_src = _src.replace("        manzhety(c, t, PH, HITS)\n", "")
_a = _src.index("            if i or t < HITS[2]:  # прижатые подушечки светлее")
_b = _src.index("            z1.burst(c, X_, Y_, n,")
_src = _src[:_a] + "            if i or t < HITS[2]:\n                ladon(c, t, X_, Y_, s, rot, cx, cy, u, hit)\n" + _src[_b:]
_ns = dict(q.__dict__, za_steklom=za_steklom, ladon=ladon, palm=palm)
exec(compile(_src, "t10p10.s9", "exec"), _ns)
s9 = _ns["s9"]
if hasattr(q.s9, "build"):
    s9.build = q.s9.build

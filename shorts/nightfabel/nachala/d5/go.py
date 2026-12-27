"""Просчёт роликов этой папки: программа ../d4/go.py и одно добавление — мягкий дальний план (Far)."""
import os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
D4 = os.path.join(HERE, "..", "d4")
if len(sys.argv) > 1 and sys.argv[1] in ("видео", "лист"):
    os.environ.setdefault("NUMBA_NUM_THREADS", "1")
sys.path[:0] = [HERE, os.path.join(HERE, "..", "d3"), os.path.join(HERE, "..")]
if __name__ == "__main__":  # модуль нужен один на всех: сцены берут отсюда Far и Near
    import go

    go.go4.main()
    sys.exit()
import importlib.util

_s = importlib.util.spec_from_file_location("go4", os.path.join(D4, "go.py"))
sys.path.insert(1, D4)
go4 = importlib.util.module_from_spec(_s)
sys.modules["go4"] = go4
_s.loader.exec_module(go4)
sys.path.remove(HERE)
sys.path.insert(0, HERE)
from go4 import *
from okno import Layer

NOSH = set()  # из чего тень не падает: потёки краски на лице и прочее тонкое, что лежит вплотную
_depth, _shot, _G = go4.r5.depth, go4.r5.Shot.go, [None]


def _dep(X, Y, Q, T, Z):
    g = _G[0]
    _depth(X, Y, Q, T if g is None or not NOSH else T[~np.isin(g, list(NOSH))], Z)


def _go(s, view, X, *a, **k):
    _G[0] = X[3] if len(X[3]) == len(X[2]) else None
    return _shot(s, view, X, *a, **k)


go4.r5.depth, go4.r5.Shot.go = _dep, _go


class Far(Layer):
    """Дальний план не в фокусе: soft — радиус в точках кадра 1080, dim — сколько света оставить, grade(картинка, масштаб) — свет поверх."""

    def __init__(s, r, soft=9.0, dim=1.0, over=None, grade=None, **k):
        super().__init__(r, **k)
        s.soft, s.dim, s.over, s.grade = soft, dim, over, grade


class Near(Layer):
    """Вещи первого плана поверх уже сложенного: земля и небо этой сцены не рисуются."""

    def __init__(s, r, **k):
        super().__init__(r, clip=(), pop=range(1, len(MATS) + 1), **k)


class In(Layer):
    """Вещи внутри чужого окна: clip — форма окна, a — непрозрачность. Земля и небо этой сцены не рисуются."""

    def __init__(s, r, clip, a=1.0, **k):
        super().__init__(r, clip=clip, pop=(), **k)
        s.a = a


def bokeh(im, r, k, z=None):
    """Мягкий фокус: яркие точки расплываются кружками, а не пятнами."""
    z = z or (2 if r * k > 3 else 1)
    a = im[..., :3].astype("f4") / 255
    if z > 1:
        a = cv2.resize(a, (im.shape[1] // z, im.shape[0] // z), interpolation=cv2.INTER_AREA)
    a = a**3.2  # в этом виде яркое весит больше
    q = max(1.0, r * k / z)
    n = int(math.ceil(q)) * 2 + 1
    y, x = np.mgrid[:n, :n] - (n - 1) / 2
    K = np.clip(q + 0.5 - np.hypot(x, y), 0, 1).astype("f4")
    a = cv2.filter2D(a, -1, K / K.sum(), borderType=cv2.BORDER_REPLICATE)
    a = np.clip(a, 0, 1) ** (1 / 3.2)
    if z > 1:
        a = cv2.resize(a, (im.shape[1], im.shape[0]), interpolation=cv2.INTER_LINEAR)
    return a * 255


def paint(t, scene, k=1.0, n=9, open_=OPEN):
    """То же, что go4.paint, но понимает Far: у дальнего плана свой лист, он размывается отдельно от первого."""
    W_, H_ = int(round(W * k)), int(round(H * k))
    r0 = scene(t)
    if not (isinstance(r0, list) and any(isinstance(l, (Far, In)) for l in r0)):
        return paint4(t, scene, k, n, open_)
    MT, FL = np.array(MATS, "f4"), np.array(FLG, "f4")
    # дальний план: своя сумма проходов, он всё равно мягкий
    A = r5.Sum(W_, H_)
    comp = np.zeros((H_, W_, 4), "u1")
    full = np.full((H_, W_), 2, "u1")
    F_ = {}
    for i, l in enumerate(r0):
        if isinstance(l, Far):
            m = max(5, min(n, 9))
            pz = 2 if l.soft * k >= 2.5 else 1  # размытое всё равно сводится к половине точек: сразу и считаем вполовину, вчетверо быстрее
            w2, h2 = W_ // pz, H_ // pz
            B = r5.Sum(w2, h2)
            fu = full if pz == 1 else np.full((h2, w2), 2, "u1")
            for i_ in range(m):
                q = t + open_ / FPS * ((i_ * 0.6180339887 + 0.5) % 1.0)
                jit = (tent(halton(i_ + 1, 2)) * 0.85, tent(halton(i_ + 1, 3)) * 0.85)
                im, _ = one(scene(q)[i].r, w2, h2, jit, (halton(i_ + 1, 5) - 0.5, halton(i_ + 1, 7) - 0.5), MT, FL, f"far{i}", l.S, fu, l.line, k / pz)
                B.add(im)
            S_ = B.done()
            a, g = S_[..., :3], S_[..., 3:] / 255.0
            a = np.clip(a * (1 + 0.55 * g), 0, 255)
            a = (bokeh(a, l.soft, k / pz, 1 if pz > 1 else None) if l.soft > 0.6 else a) * l.dim
            if pz > 1:
                a, g = (cv2.resize(q_, (W_, H_), interpolation=cv2.INTER_LINEAR) for q_ in (a.astype("f4"), g.astype("f4")))
                g = g.reshape(H_, W_, 1)
            a = np.dstack([np.clip(a, 0, 255), np.clip(g[..., 0] * 90, 0, 255)])
            if l.grade:
                a = l.grade(a, k)
            a = a.astype("u1")
            if l.over:
                a = np.ascontiguousarray(a)
                g_, a[..., 3] = a[..., 3].copy(), 255
                sf = skia.Surface(a, colorType=skia.kBGRA_8888_ColorType)
                c = sf.getCanvas()
                c.scale(k, k)
                l.over(c)
                sf.flushAndSubmit()
                a[..., 3] = g_
            F_[i] = a
    for i in range(n):
        q = t + open_ / FPS * ((i * 0.6180339887 + 0.5) % 1.0)
        jit = (tent(halton(i + 1, 2)) * 0.85, tent(halton(i + 1, 3)) * 0.85)
        sj = (halton(i + 1, 5) - 0.5, halton(i + 1, 7) - 0.5)
        mk = A.mask()
        for j, l in enumerate(scene(q)):
            if isinstance(l, Far):
                if mk is None:
                    comp[:] = F_[j]
                else:
                    w_ = mk >= 2
                    comp[w_] = F_[j][w_]
                continue
            if callable(l):
                keep = None if mk is None else comp.copy()
                g, comp[..., 3] = comp[..., 3].copy(), 255
                sf = skia.Surface(comp, colorType=skia.kBGRA_8888_ColorType)
                c = sf.getCanvas()
                c.scale(k, k)
                l(c)
                sf.flushAndSubmit()
                comp[..., 3] = g
                if keep is not None:
                    w_ = mk < 2
                    comp[w_] = keep[w_]
                continue
            if hasattr(l, "svoy"):  # слой, который кладёт себя в кадр сам: отражение в зеркале
                l.svoy(comp, mk, W_, H_, jit, sj, MT, FL, k, full)
                continue
            lut = np.zeros(len(MATS) + 1, "u1")
            lut[[z for z in l.pop if z <= len(MATS)]] = 1
            cm = clipmask(l.clip, 0, 0, W_, H_, k)
            m = full if mk is None else mk
            im, mid = one(l.r, W_, H_, jit, sj, MT, FL, (l.key or j + 1), l.S, np.ascontiguousarray(m), l.line, k, cm=cm, lut=lut)
            if isinstance(l, In):
                cm = np.where(mid > 0, (cm * l.a).astype("u1"), 0).astype("u1")
            compose(comp, im, mid, 0, 0, cm, lut, m, False)
        A.add(comp)
        if A.i == A.K and A.mask() is not None and not (A.mk == 2).any():
            break
    S_ = A.done()
    im, g = S_[..., :3], S_[..., 3] / 255.0
    if g.max() > 0.01:
        z = 4
        a = cv2.resize(im * g[..., None], (W_ // z, H_ // z), interpolation=cv2.INTER_AREA)
        b = cv2.GaussianBlur(a, (0, 0), 3.2 * k) * 0.42 + cv2.GaussianBlur(a, (0, 0), 14 * k) * 0.55
        b = cv2.resize(b, (W_, H_), interpolation=cv2.INTER_LINEAR)
        im = 255 - (255 - im) * (1 - np.clip(b, 0, 255) / 255)
    return np.clip(im, 0, 255)


if not hasattr(go4, "_paint4"):
    go4._paint4 = go4.paint
paint4 = go4._paint4
go4.paint = paint
if "NOCAP" in os.environ:  # чистовой просчёт без титров: их кладёт titry.py, когда готов голос
    go4.Caps.draw = lambda s, c, t: None

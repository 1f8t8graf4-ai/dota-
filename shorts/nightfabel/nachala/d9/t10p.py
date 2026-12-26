"""107–122 с (общая шкала) с плоскими людьми: Миша отдаёт сумку, Миша и «ТЫ» связаны красной ниткой, Вадим бьёт в мокрое стекло. Сцены — ../d7/t10.py."""
import inspect
import t06p  # раньше сцен: фото на пропуске
from t06p import KM_, stoyka, svet
import t10 as q
from t10 import *
from lyudi9 import *
from okno import Layer
import pero


# ------------------------------------------------------------ Миша и сумка
def misha5(t, v):
    n = t - MON5
    kick = sum(exp(-9 * (t - MON5 - 0.075 * i)) * abs(sin(24 * (t - MON5 - 0.075 * i))) for i in range(NP) if t > MON5 + 0.075 * i)
    k = back(t, T5 - 0.10, T5 + 0.30, 1.2)
    dal = io_(t, MON5 - 0.15, MON5 + 0.20)
    P = dict(look=0.1, lookY=0.30 * dal, nod=1.0 * dal + 0.25 * kick, tilt=0.03 * sin(t * 3), open=0.36 * morg(t, T5 + 0.45), mouth="sad", talk=0.5 * rech(t, slogi((T5 + 0.22, 3, 0.45))), bi=-0.4, shades=0.0, sw=0.3 * sin(t * 6))
    m = Chel(v, "misha", np.array([0.2, 4.4, 9.0 - 7.0 * (1 - k) + 0.05 * sin(t * 2)]), P, k=KM_, svet=svet("ff5cc0", "5cc8ff"), L=(-0.55, -0.40, 0.73), rim=("#8fe4ff", -2.6, 1.4, 0.55))
    d = 0.7 * dal
    m.ruki([dict(side=s, W=np.array([0.0 + s * (5.6 - 0.3 * dal), 0.4 - 1.2 * d, 5.6 + 0.4 * kick * (s > 0) - 5 * (1 - k)]), ps=[("relax", 0.5), ("press", 0.5)], fing=un((-s * 0.35, -0.92, -0.10)), back=un((s * 0.45, -0.1, 1)), pole=(s, 0.2, -0.8), left=s > 0, z=2) for s in (-1, 1)])
    return m


def s5(t):
    init5()
    _D = q._D
    f = q.t06.show_doll
    q.t06.show_doll = lambda *a, **k: None
    H0, q.Heap = q.Heap, Kucha
    try:
        with inclub():
            stoyka()
            _K["bar"] = q.t06._D["barn"]
            _D["club"]["bar"] = _D["club"]["barn"] = q.t06._D["barn"]
        r = q.s5(t)
    finally:
        q.t06.show_doll, q.Heap = f, H0
    v, tq = r[-1].r[2], kadr(t)
    u = lambda t: io_(t, T5, T6)
    kam = lambda t: (np.array(vlerp((2.2, -17.5, 11.5), (-1.6, -16.2, 12.6), u(t))), np.array(vlerp((0.1, 0.6, 5.0), (0.0, 0.0, 4.6), u(t))), 45, mix(4.0, -2.0, u(t)))
    m = odin(("m5", tq), lambda: misha5(tq, kam(tq)))
    r[-1].r[1].shade = m.ten()
    return list(r) + [m.sloy(314, v)]


_K = {}


# ------------------------------------------------------------ заодно: две карточки, одна нитка
def kartochka(c):
    """Карточка Миши — как карточка «ты», только с лицом."""
    w, h = 13, 18
    c.drawPath(rr(0, 0, w, h, 0.9), pt(sh=lin(0, 0, 0, h, ["ffffff", "e0e6fa"])))
    c.drawRect(skia.Rect.MakeXYWH(0, 0, w, 3.0), pt("7a2ab0"))
    lab_(c, "КЛУБ «ВУДУ»", w / 2, 1.6, 1.3, 11.4, "ffffff")
    c.save()
    c.clipPath(rr(1.0, 3.7, 11, 10.0, 0.5), doAntiAlias=True)
    c.drawPaint(pt(sh=lin(0, 3, 0, 14, ["2c1460", "7a2a90"])))
    c.translate(6.5, 10.35)
    c.scale(0.235, 0.235)
    pero.play(c, pero.ask("misha", 14, dict(ty=62, shades=0, mouth="smile", teeth=1)))
    c.restore()
    lab_(c, "МИША", w / 2, 15.9, 3.0, 11, "18204c")


KM8 = T_(-0.42, 0, 0.03) @ R_("x", -7) @ S_(1.04)


def init8():
    init5()
    if "mk" not in _K:
        tx = Tex(900, 1300)
        tx.add("mk", 13, 18, kartochka, 62)
        g = Geo()
        w, h = 13 * 0.36, 18 * 0.36
        g.box((0, 0, h / 2), (w, 0.20, h), PAPM, ch=0.05)
        g.box((0, 0, h + 0.10), (1.3, 0.34, 0.50), CHRM, ch=0.05)
        _K["mk"], _K["wh"] = g.done(), (w, h)


_s8 = inspect.getsource(q.s8).replace("3.3])", "2.35])")  # бант ниже
_n8 = dict(q.__dict__)
_l0 = q.loops


def _petli(k, g):
    P = _l0(k, g)
    P[:, 2] = 1.66 + (P[:, 2] - 1.9) * 0.50
    return P


_n8["loops"] = _petli
exec(compile(_s8, "t10p.s8", "exec"), _n8)


def s8(t):
    """Миша и ты: красная нитка обматывает обе карточки и затягивается."""
    init8()
    f = q.t06.show_doll
    mesto = []
    q.t06.show_doll = lambda X, M, *a, **k: (mesto.append(M), X.add(_K["mk"], M @ KM8))
    try:
        pl, X, v, mid, _ = _n8["s8"](t)
    finally:
        q.t06.show_doll = f
    w, h = _K["wh"]
    A = mesto[0] @ KM8

    def lico(c):  # лицо карточки — рисунком, под ниткой по глубине
        V = cam(v)
        P = np.array([(-w / 2, -0.106, h, 1), (w / 2, -0.106, h, 1), (w / 2, -0.106, 0, 1), (-w / 2, -0.106, 0, 1)]) @ A.T
        from ploskiy import proj

        a, z = proj(V, P[:, :3])
        z_ = c.getBaseLayerSize()
        W_, H_ = z_.width(), z_.height()
        kk = W_ / W
        dep = go4._S.get((97, W_, H_, 2048)).a.dep
        M_ = skia.Matrix()
        M_.setPolyToPoly([skia.Point(0, 0), skia.Point(13, 0), skia.Point(13, 18), skia.Point(0, 18)], [skia.Point(float(x), float(y)) for x, y in a])
        c.saveLayer(None, None)
        c.save(), c.concat(M_), kartochka(c), c.restore()
        # нитка и всё, что ближе карточки
        ys = np.linspace(0, 1, H_)
        n_ = np.cross(P[1, :3] - P[0, :3], P[3, :3] - P[0, :3])
        gx, gy = np.meshgrid((np.arange(W_) + 0.5) / kk, (np.arange(H_) + 0.5) / kk)
        d_ = np.stack([(gx - V.W / 2) / V.F, (V.H / 2 - gy) / V.F, np.ones_like(gx)], -1) @ V.R
        zc = ((P[0, :3] - V.E) @ n_) / (d_ @ n_)
        b = np.zeros((H_, W_, 4), "u1")
        b[..., 3] = np.where(dep > zc - 0.05, 255, 0)
        c.save(), c.resetMatrix()
        c.drawImage(skia.Image.fromarray(b, colorType=skia.kBGRA_8888_ColorType, alphaType=skia.kPremul_AlphaType, copy=True), 0, 0, skia.SamplingOptions(), skia.Paint(BlendMode=skia.BlendMode.kDstIn))
        c.restore(), c.restore()

    return [Layer((pl, X, v, mid), S=2048, key=97), lico]


s8.build = init8


# ------------------------------------------------------------ Вадим за мокрым стеклом
def zapyastye(X_, Y_, rot, d=196):
    a = math.radians(rot)
    return X_ - d * sin(a), Y_ + d * cos(a)


def trubka(A, B, w0, w1):
    """Кусок рукава: сужается, на сгибе круглый."""
    A, B = np.array(A, "f8"), np.array(B, "f8")
    d = (B - A) / max(np.linalg.norm(B - A), 1e-6)
    n = np.array([-d[1], d[0]])
    p = skia.Path()
    p.addPath(poly([tuple(A + n * w0), tuple(B + n * w1), tuple(B - n * w1), tuple(A - n * w0)]))
    for q_, w in ((A, w0),):
        o = skia.Path()
        o.addOval(skia.Rect.MakeLTRB(q_[0] - w, q_[1] - w, q_[0] + w, q_[1] + w))
        p = skia.Op(p, o, skia.PathOp.kUnion_PathOp)
    return p


def manzhety(c, t, PH, HITS):
    """Белая манжета и край рукава поверх запястья — ладонь не висит сама по себе."""
    F = KTO["vadim"]
    for X_, Y_, sd, h, rot, i in PH:
        n = t - h
        if n < 0 or not (i or t < HITS[2]):
            continue
        c.save()
        c.translate(X_, Y_), c.rotate(rot)
        z = kit.curve([(-58, 168), (0, 176), (58, 168), (62, 226), (0, 236), (-62, 226)], True)
        c.drawPath(z, pt("d4def4")), c.drawPath(z, pt("0c0f17", 1, 4))
        z = kit.curve([(-66, 196), (0, 206), (66, 196), (76, 330), (74, 460), (-74, 460), (-76, 330)], True)
        cs = [p6.C_(F["cl"]["c"][1:], 1.0), p6.C_(F["cl"]["c"][1:], 0.85), p6.C_(F["cl"]["c"][1:], 0.0)]
        c.drawPath(z, pt(sh=lin(0, 200, 0, 440, cs, [0, 0.35, 1])))
        ln = skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=4, Shader=skia.GradientShader.MakeLinear([(0, 200), (0, 420)], [skia.Color4f(0.05, 0.06, 0.09, 1).toColor(), skia.Color4f(0.05, 0.06, 0.09, 0).toColor()]))
        c.drawPath(z, ln)
        c.restore()


def za_steklom(c, t, cx, cy, u, hit, PH, HITS):
    """Вместо силуэта — сам Вадим: кричит, ладони упёрты в стекло; чуть не в резкости, потому что за водой."""
    k = 1.0 + 0.05 * u + 0.05 * hit
    s = 13.2 * k
    r = max([0.0] + [sin(pi * cl((t - a) / 0.17)) for a in KRIK])
    r = max(r, 0.45 * (KRIK[0] < t < KRIK[-1] + 0.15))
    P = dict(talk=1.7 * r, mouth="sad", open=0.70 - 0.15 * r, by=-0.2, bi=-0.55, bo=0.35, furrow=0.6, tilt=0.03 * sin(t * 9) + 0.02, nod=0.7 * r, tag=0, loose=0.9, ty=78, look=0.05 * sin(t * 13))
    ops = pero.ask("vadim", round(s, 1), P)
    c.saveLayer(None, skia.Paint(ImageFilter=skia.ImageFilters.Blur(0.9, 0.9)))
    c.save()
    c.translate(cx, cy - 40), c.scale(s, s)
    pero.play(c, ops)
    c.restore()
    F = KTO["vadim"]
    for X_, Y_, sd, h, rot, i in PH:  # рукава к ладоням: плечо, потом предплечье
        if (i and t < h) or (not i and t > HITS[2]):
            continue
        o = 1 - io_(t, h - 0.13, h)
        e = 1 if X_ > cx else -1
        c.save()
        c.translate(60 * sd * o, 70 * o)
        S0 = (cx + e * 16.6 * s, cy - 40 + 17.5 * s)
        x1, y1 = zapyastye(X_, Y_, rot)
        E_ = (S0[0] * 0.35 + x1 * 0.65 + e * 30, max(S0[1], y1) + 330)
        for A_, B_, w0, w1 in ((S0, E_, 64, 66), (E_, (x1, y1), 72, 50)):
            z = trubka(A_, B_, w0, w1)
            c.drawPath(z, pt(F["cl"]["c"][1:])), c.save(), c.clipPath(z, doAntiAlias=True)
            c.translate(34, 6), c.drawPath(z, pt(F["cl"]["s"][1:], 0.75)), c.restore()
            c.drawPath(z, pt("0c0f17", 1, 4.5))
        if t < h:  # ладонь ещё летит к стеклу
            c.save(), c.translate(X_, Y_), c.rotate(rot)
            z = palm(sd, 1.30 - 0.10 * o)[0]
            c.drawPath(z, pt("b98472")), c.drawPath(z, pt("0c0f17", 1, 4.5))
            z = rr(-60, 168, 120, 44, 10)
            c.drawPath(z, pt("d4def4")), c.drawPath(z, pt("0c0f17", 1, 4.5))
            c.restore()
        c.restore()
    c.drawRect(skia.Rect.MakeWH(W, H), skia.Paint(BlendMode=skia.BlendMode.kSrcATop, Shader=skia.GradientShader.MakeLinear([(0, cy - 420), (0, cy + 620)], [skia.Color4f(0.10, 0.16, 0.42, 0.10).toColor(), skia.Color4f(0.04, 0.05, 0.20, 0.50).toColor()])))
    c.restore()


from ploskiy import KTO

KRIK = [at("«Ты меня") + 0.05, at("меня в") + 0.04, at("меня в") + 0.22, at("это втянул!»") + 0.05, at("втянул!»") + 0.06, at("втянул!»") + 0.30]
_src = inspect.getsource(q.s9)
_a, _b = _src.index('        figure(20, "ff8a50"'), _src.index("        MX.rain(c, view, k, t, n=200")
_src = _src[:_a] + "        za_steklom(c, t, cx, cy, u, hit, PH, HITS)\n" + _src[_b:]
_src = _src.replace('p6.C_("8a5a5c", 1.0), p6.C_("0c1026", 1.0)', 'p6.C_("c98f78", 1.0), p6.C_("a5705f", 1.0)').replace('c.drawPath(q, pt("3a2038", 0.65, 16, blur=8))', 'c.drawPath(q, pt("6a3a44", 0.45, 14, blur=8))')
_src = _src.replace('        z1.glassdrops(', '        manzhety(c, t, PH, HITS)\n        z1.glassdrops(')
_src = _src.replace('p6.C_("90a8e0", 0.26), p6.C_("a4baec", 0.40), p6.C_("7c98d4", 0.34)', 'p6.C_("90a8e0", 0.08), p6.C_("a4baec", 0.12), p6.C_("7c98d4", 0.20)')
_ns = dict(q.__dict__, za_steklom=za_steklom, manzhety=manzhety)
exec(compile(_src, "t10p.s9", "exec"), _ns)
s9 = _ns["s9"]
if hasattr(q.s9, "build"):
    s9.build = q.s9.build

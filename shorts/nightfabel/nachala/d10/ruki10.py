"""Рука рисовкой лица: рукав — ткань гранями и мягким переходом, манжета, кисть с тем же светом, что щёки. Чёрного контура нет.

Объём (трубки рукава и сетка кисти из kist10) нужен для глубины и света, на экран идут формы: переход, грань тени, грань света, тонкие линии цвета кожи.
"""
import math
import cv2
import numpy as np
import skia
import kist10
from kist import _outer, _path, _runs, _soft, _topo, axes, un
from ruka import _fill, _normals, bend, tube
from risunok import SKIN, Pero, argb, mix, mixc, path

CUFF, UPR, FOR = 16, 17, 18  # части после 0…15 (кисть): манжета, плечо, предплечье

# ткань: свет, основа, полутень, тень, глубина, светлая кромка складки; рубашка: свет, основа, тень
TKAN = dict(
    shef=dict(hi="5f6b92", base="414b70", mid="303859", shade="212842", deep="12162a", edge="a7b6de", sh=("f3efe6", "d8d6d6", "8f96ab")),
    parizh=dict(hi="b0485f", base="8c3048", mid="70243a", shade="4e172a", deep="2c0c19", edge="f0a0a8", sh=("f6efe2", "dcd6d2", "98939f")),
    misha=dict(hi="fbf6f4", base="dfe1ec", mid="b7bed6", shade="8a93b4", deep="4d5578", edge="ffffff", sh=("5b4486", "3c2c60", "1d1536")),
    vadim=dict(hi="6b93bd", base="3f6690", mid="2c4c70", shade="1c3352", deep="0e1c33", edge="b4d4ec", sh=("eef3f6", "c5d2e0", "7f92ad")),
)


def hexrgb(h):
    h = h[-6:]
    return np.array([int(h[i : i + 2], 16) for i in (0, 2, 4)], "f8")


def lut(stops):
    """[(место −1…1, цвет), …] → таблица 256×3 (BGR)."""
    x = np.linspace(-1, 1, 256)
    X_, C = [s[0] for s in stops], np.array([hexrgb(s[1]) for s in stops])
    return np.stack([np.interp(x, X_, C[:, i]) for i in (2, 1, 0)], 1).round().clip(0, 255).astype("u1")


def lut_tkan(q, rim):
    return lut([(-1, mixc(q["deep"], rim, 0.12)), (-0.93, q["deep"]), (-0.60, mixc(q["shade"], q["deep"], 0.35)), (-0.27, q["shade"]), (-0.24, q["mid"]), (0.12, mixc(q["mid"], q["base"], 0.6)), (0.42, q["base"]), (0.60, mixc(q["base"], q["hi"], 0.35)), (0.63, mixc(q["base"], q["hi"], 0.75)), (0.90, q["hi"]), (1, mixc(q["hi"], q["edge"], 0.35))])


class Ruka10:
    """v — камера; S, E, W — плечо, локоть, запястье в мире; ps, fing, back — поза и куда смотрит кисть; k — метр в единицах мира; sc — точек кадра в единице рисунка."""

    def __init__(s, v, who, S, E, W, ps, fing, back, left=False, k=1.0, L=(-0.62, -0.42, 0.66), r=(0.066, 0.058, 0.044), kist_=1.0, res=1.0, dark=0.0, sc=10.0, rim="f37259", warm="ffbf78", th=0.16):
        s.k, s.v, s.who, s.sc, s.rim, s.warm = k, v, who, sc, rim.lstrip("#"), warm.lstrip("#")
        s.pal, s.tk = SKIN[who], TKAN[who]
        V, J, N = kist10.pose(ps)
        T, PA, NA = _topo()
        keep = np.all(V[T][:, :, 1] > -0.015, axis=1)  # глубже в манжете кисти нет
        T, PA, NA = T[keep], PA[keep], NA[keep]
        if left:
            V, J, N = V * [-1, 1, 1], J * [-1, 1, 1, -1, 1, 1], N * [-1, 1, 1]
        s.R = R = axes(fing, back)
        S, E, W = (np.asarray(x, "f8") for x in (S, E, W))
        h = s.h = kist_ * k
        s.Js = np.concatenate([J[:, :3] @ R.T * h + W, J[:, 3:6] @ R.T * h + W], 1)
        s.bugry = [(np.array(q) * [(-1 if left else 1), 1, 1] @ R.T * h + W, r_) for q, r_ in (((-0.026, 0.036, -0.012), (0.013, 0.021)), ((0.024, 0.036, -0.012), (0.011, 0.023)), ((0.002, 0.080, -0.012), (0.034, 0.010)))]  # бугры ладони: место, полуоси
        L = un(L)
        P, G, TT, NN = [V @ R.T * h + W], [PA.astype("i4")], [T], [NA]
        lt = [_normals(P[0], T if not left else T[:, ::-1]) @ L]
        n0 = len(V)
        # свет на экране: по нему ткань светлее с одной стороны
        l2 = np.array([L @ v.R[0], L @ v.R[1]])
        l2 = l2 / max(np.linalg.norm(l2), 1e-6)
        lc = l2[0] * v.R[0] + l2[1] * v.R[1]
        s.l2 = np.array([l2[0], -l2[1]])  # в точках кадра (y вниз)

        def add(C, rad, part, flat=1.0, up=(0, 0, 1.0), ie=None):
            nonlocal n0
            C, rad = np.asarray(C, "f8"), np.asarray(rad, "f8")
            a, t = tube(C, rad, flat=flat, up=up)
            m, n = len(C), 26
            cc = np.concatenate([np.repeat(C, n, 0), C[:1], C[-1:]])
            rr = np.concatenate([np.repeat(rad, n), rad[:1], rad[-1:]])
            q = ((a - cc) @ lc) / np.maximum(rr, 1e-9)
            g = np.full(len(t), part, "i4")
            if ie is not None:
                ring = np.concatenate([np.repeat(np.arange(m - 1), n)] * 2 + [np.zeros(n, int), np.full(n, m - 1)])
                g[:] = np.where(ring < ie, UPR, FOR)
            P.append(a), TT.append(t + n0), G.append(g), NN.append(np.zeros(len(t), bool)), lt.append(q)
            n0 += len(a)

        f = un(W - E)
        X_, ie = bend(S, E, W - f * 0.030 * k, 0.058 * k)
        l_ = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(X_, axis=0), axis=1))])
        u = l_ / l_[-1]
        ue = u[ie]
        r = (r[0], max(r[1], 0.0425 * kist_), max(r[2], 0.0415 * kist_))  # манжета всегда внутри рукава
        rad = np.where(u < ue, r[0] + (r[1] - r[0]) * u / ue, r[1] + (r[2] - r[1]) * np.clip((u - ue) / (1 - ue), 0, 1) ** 1.1) * k
        rad = rad * (1 + 0.05 * np.exp(-(((u - ue) / 0.07) ** 2)))
        ph = np.linspace(math.radians(84), math.radians(16), 6)
        d0 = un(X_[1] - X_[0])
        add(np.concatenate([X_[0] - d0 * (np.sin(ph) * r[0] * k)[:, None], X_]), np.concatenate([np.cos(ph) * r[0] * k, rad]), UPR, ie=6 + ie)
        if dark:  # рука с теневой стороны: у плеча темнее
            q_ = np.clip(((P[-1] - S) @ un(E - S)) / np.linalg.norm(E - S), 0, 1)
            lt[-1] = lt[-1] - dark * (1 - q_) ** 0.8
        s.cl, s.rad, s.ie, s.r = X_, rad, ie, r
        C = np.array([W - f * a * k for a in (0.060, 0.035, 0.010, 0.002)])
        add(C, np.array([0.0375, 0.038, 0.0385, 0.0385]) * h, CUFF, flat=0.90, up=R[:, 2])
        P, T, G, NA, lt = np.concatenate(P), np.concatenate(TT).astype("i4"), np.concatenate(G).astype("i2"), np.concatenate(NN).astype("u1"), np.concatenate(lt).astype("f4")
        c = (P - v.E) @ v.R.T
        z = np.where(c[:, 2] > 0.02 * k, c[:, 2], np.nan)
        x, y = v.W / 2 + v.F * c[:, 0] / z, v.H / 2 - v.F * c[:, 1] / z
        q = np.where(np.isnan(z), -1.0, 1 / np.where(np.isnan(z), 1.0, z))
        i = np.unique(T)
        i = i[q[i] > 0]
        x0, x1, y0, y1 = max(x[i].min(), -500), min(x[i].max(), v.W + 500), max(y[i].min(), -500), min(y[i].max(), v.H + 500)
        s.box = (x0, y0, x1, y1)
        a = s.a = max(min(3.0, 900.0 / max(x1 - x0, y1 - y0, 1)) * res, 0.8)
        o = s.o = np.array([x0 - 6 / a, y0 - 6 / a])
        W_, H_ = max(int((x1 - x0) * a), 1) + 14, max(int((y1 - y0) * a), 1) + 14
        Z, I, K, B = _fill(np.nan_to_num((x - o[0]) * a, nan=-1e6), np.nan_to_num((y - o[1]) * a, nan=-1e6), q, T, G, lt, NA, H_, W_)
        s.Z, s.I = Z, I
        dep = np.where(I >= 0, 1 / np.maximum(Z, 1e-9), 1e6) / k  # метры
        sg = 1.5 * a
        bk = lambda P_: P_ / a + o
        E3 = np.ones((3, 3), "u1")
        s.sil = _path([bk(p) for p in _outer((I >= 0).astype("u1") * 255, sg)])
        parts = [(g, (I == g)) for g in range(0, 19) if (I == g).sum() > 30]
        hand = (I >= 0) & (I <= 15)
        s.fill, s.hbox = {}, None
        for nm, mk in (("upr", I == UPR), ("fore", I == FOR), ("cuff", I == CUFF), ("hand", hand)):
            if mk.sum() < 30:
                continue
            f_ = cv2.dilate(mk.astype("u1") * 255, E3, iterations=1 if nm != "hand" else 1)
            s.fill[nm] = _path([bk(p) for p in _outer(f_, sg, 20)])
            s.fill[nm].setFillType(skia.PathFillType.kEvenOdd)
        # ткань: цвет по стороне света картинкой, край ровный — вырезкой по контуру
        s.im = None
        tk = (I == UPR) | (I == FOR) | (I == CUFF)
        if tk.sum() > 30:
            q_ = np.clip((K * 0.5 + 0.5) * 255, 0, 255).astype("u1")
            c_ = np.zeros((H_, W_, 3), "f4")
            m1 = (I == UPR) | (I == FOR)
            c_[m1] = lut_tkan(s.tk, s.rim)[q_[m1]]
            sh = s.tk["sh"]
            m2 = I == CUFF
            c_[m2] = lut([(-1, mixc(sh[2], s.rim, 0.25)), (-0.5, sh[2]), (-0.2, mixc(sh[1], sh[2], 0.5)), (0.2, sh[1]), (0.7, sh[0]), (1, sh[0])])[q_[m2]]
            for m_ in (m1, m2):  # цвет чуть за край, чтобы у контура не было каймы
                if not m_.any():
                    continue
            w_ = tk.astype("f4")
            b_ = cv2.blur(np.dstack([c_ * w_[..., None], w_]), (2 * int(3 * a) + 3,) * 2)
            out_ = ~tk & (b_[..., 3] > 1e-4)
            c_[out_] = (b_[..., :3] / np.maximum(b_[..., 3:], 1e-6))[out_]
            s.im = np.dstack([c_, np.where(tk | out_, 255, 0)]).round().astype("u1")
        # кисть: грани тени и света по фалангам
        g3 = {n_: np.zeros((H_, W_), "u1") for n_ in ("t", "g", "s")}
        for g, mk in parts:
            if g > 15:
                continue
            yy, xx = np.where(mk)
            b = 7.0 * a
            p_ = int(2 * b)
            ya, yb, xa, xb = max(yy.min() - p_, 0), min(yy.max() + p_, H_), max(xx.min() - p_, 0), min(xx.max() + p_, W_)
            q_ = 3 if b > 7 else 2 if b > 3 else 1
            M_ = mk[ya:yb, xa:xb].astype("f4")
            sz = (max((xb - xa) // q_, 1), max((yb - ya) // q_, 1))
            f1 = cv2.resize(M_, sz, interpolation=cv2.INTER_AREA)
            f2 = cv2.resize(K[ya:yb, xa:xb] * M_, sz, interpolation=cv2.INTER_AREA)
            A = cv2.GaussianBlur(f2, (0, 0), b / q_) / np.maximum(cv2.GaussianBlur(f1, (0, 0), b / q_), 1e-3)
            A = cv2.resize(A, (xb - xa, yb - ya), interpolation=cv2.INTER_LINEAR)
            for n_, t_ in (("t", A < th), ("g", A < th - 0.42), ("s", A > 0.74)):
                g3[n_][ya:yb, xa:xb] |= (t_ & (M_ > 0)).astype("u1") * 255
        s.shade = {}
        for n_, w_ in g3.items():
            s.shade[n_] = _path([bk(p) for p in _outer(w_, sg * 1.3, int(18 * a))])
            s.shade[n_].setFillType(skia.PathFillType.kEvenOdd)
        # линии: где часть ближе того, что за ней, и по стыкам кожа — манжета — рукав
        lim = [[W_ - 1], [H_ - 1]]
        s.ln = dict(hand=[], cloth=[])
        for g, mk in parts:
            C, _ = cv2.findContours(mk.astype("u1"), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
            for c_ in C:
                p = c_[:, 0]
                if len(p) < 24:
                    continue
                D = np.roll(p, -4, 0) - np.roll(p, 4, 0)
                n = np.stack([D[:, 1], -D[:, 0]], 1) / np.maximum(np.linalg.norm(D, axis=1), 1e-6)[:, None]
                qx, qy = np.clip((p + n * max(2.0, 1.2 * a)).round().astype(int).T, 0, lim)
                if (I[qy, qx] == g).mean() > 0.5:
                    n = -n
                    qx, qy = np.clip((p + n * max(2.0, 1.2 * a)).round().astype(int).T, 0, lim)
                own, th_, I2 = dep[p[:, 1], p[:, 0]], dep[qy, qx], I[qy, qx]
                j_ = (I2 >= 0) & (I2 != g)
                on = j_ & (th_ - own > (0.0040 if g < 16 else 0.012))
                if g >= 16:
                    on |= j_ & (I2 < g) & (I2 < 17)
                on = cv2.morphologyEx(np.concatenate([on] * 3).astype("u1")[None], cv2.MORPH_CLOSE, np.ones((1, 9), "u1"))[0][len(on) : 2 * len(on)] > 0
                for i_, l in _runs(on):
                    if l >= 8 * a:
                        s.ln["hand" if g < 16 else "cloth"].append(bk(_soft(p[(i_ + np.arange(l)) % len(p)].astype("f8"), sg, l == len(p))))
        s.nails = _path([bk(p) for g in (3, 6, 9, 12, 15) for p in (lambda f_: _outer(f_, 1.2 * a, 12) if (f_ > 0).sum() > 40 * a * a else [])(((I == g) & (B > 0)).astype("u1") * 255)])
        if hand.any():
            yy, xx = np.where(hand)
            s.hbox = np.array([[xx.min(), yy.min()], [xx.max(), yy.max()]]) / a + o
        # осевая рукава на экране — для складок
        cam_ = (X_ - v.E) @ v.R.T
        s.cx = np.stack([v.W / 2 + v.F * cam_[:, 0] / cam_[:, 2], v.H / 2 - v.F * cam_[:, 1] / cam_[:, 2]], 1)
        s.cr = rad * v.F / cam_[:, 2]
        s.u = np.where(u < ue, u / ue, 1 + (u - ue) / (1 - ue))

    # ------------------------------------------------------------------ складки: место вдоль рукава u (0 плечо, 1 локоть, 2 край), поперёк a (1 — внутренняя сторона сгиба)
    def _na_rukave(s):
        D = np.gradient(s.cx, axis=0)
        n = np.stack([-D[:, 1], D[:, 0]], 1) / np.maximum(np.linalg.norm(D, axis=1), 1e-6)[:, None]
        A, B, C = s.cx[0], s.cx[s.ie], s.cx[-1]
        m = (A + C) / 2 - B
        e = n[s.ie] @ m
        if abs(e) < 3:
            e = -(n[s.ie] @ s.l2)
        n = n * (1 if e > 0 else -1)

        def f(u, a):
            c = np.array([np.interp(u, s.u, s.cx[:, i]) for i in (0, 1)])
            n_ = np.array([np.interp(u, s.u, n[:, i]) for i in (0, 1)])
            n_ /= max(np.linalg.norm(n_), 1e-6)
            return tuple(c + n_ * np.interp(u, s.u, s.cr) * a)

        return f

    def draw(s, c, rez=None, nit=None):
        """rez(c) — срезать верх плеча по пройме, nit(c) — провести шов."""
        q, pal, sc = s.tk, s.pal, s.sc
        P = lambda col, a=1.0: skia.Paint(AntiAlias=True, Color=argb(col, a))
        w1 = lambda w: max(w * sc, 0.85)

        def st(p, col, w, a=1.0):
            g = P(col, a)
            g.setStyle(skia.Paint.kStroke_Style), g.setStrokeWidth(float(w)), g.setStrokeCap(skia.Paint.kRound_Cap), g.setStrokeJoin(skia.Paint.kRound_Join)
            c.drawPath(p, g)

        def krai(nm, col, a):
            """Теневая сторона ловит цветной отсвет: полоска по силуэту."""
            q_ = skia.Path(s.sil)
            q_.offset(float(s.l2[0] * 0.24 * sc), float(s.l2[1] * 0.24 * sc))
            c.save()
            c.clipPath(s.fill[nm], skia.ClipOp.kIntersect, True)
            c.clipPath(q_, skia.ClipOp.kDifference, True)
            c.drawPaint(P(col, a))
            c.restore()

        def kontur(nm, col, w, a):
            c.save()
            c.clipPath(s.sil, skia.ClipOp.kIntersect, True), c.clipPath(s.fill[nm], skia.ClipOp.kIntersect, True)
            st(s.sil, col, w1(w), a)
            c.restore()

        im = None if s.im is None else skia.Image.fromarray(s.im, colorType=skia.kBGRA_8888_ColorType, alphaType=skia.kPremul_AlphaType, copy=True)
        M = skia.Matrix().setAll(1 / s.a, 0, float(s.o[0]), 0, 1 / s.a, float(s.o[1]), 0, 0, 1)
        at = s._na_rukave()

        def tkan(nm):
            c.save()
            c.clipPath(s.fill[nm], skia.ClipOp.kIntersect, True)
            c.save(), c.concat(M), c.drawImage(im, 0, 0, skia.SamplingOptions(skia.FilterMode.kLinear), None), c.restore()
            k2 = lambda *pts: _krivaya([at(*x) if len(x) == 2 else (*at(*x[:2]), *at(*x[2:])) for x in pts])
            if nm == "upr":
                SK = [((0.90, 1.05), (0.80, 0.55, 0.70, -0.30), (0.84, 0.35, 0.99, 1.05)), ((1.02, 1.05), (0.93, 0.35, 0.90, -0.62), (0.97, 0.15, 1.08, 0.9)), ((0.34, 1.05), (0.38, 0.45, 0.50, -0.05), (0.44, 0.62, 0.44, 1.05))]
            else:
                SK = [((1.06, 1.05), (1.14, 0.45, 1.24, -0.34), (1.20, 0.50, 1.20, 1.05)), ((0.97, 1.05), (1.03, 0.30, 1.02, -0.60), (1.07, 0.30, 1.06, 1.05)), ((1.84, -1.05), (1.80, -0.3, 1.74, 0.25), (1.78, -0.45, 1.75, -1.05))]
            for z in SK:
                c.drawPath(k2(*z, z[0]), P(q["deep"], 0.40))
                st(k2(z[0], z[1]), q["edge"], w1(0.10), 0.32)
            c.restore()

        c.save()
        if "upr" in s.fill:
            if rez:
                c.saveLayer(None, None)
            tkan("upr"), krai("upr", s.rim, 0.42), kontur("upr", q["deep"], 0.24, 0.70)
            if rez:
                rez(c), c.restore()
            if nit:
                nit(c)
        if "fore" in s.fill:
            tkan("fore"), krai("fore", s.rim, 0.50), kontur("fore", q["deep"], 0.24, 0.70)
        if "cuff" in s.fill:
            c.save()
            c.clipPath(s.fill["cuff"], skia.ClipOp.kIntersect, True)
            c.save(), c.concat(M), c.drawImage(im, 0, 0, skia.SamplingOptions(skia.FilterMode.kLinear), None), c.restore()
            if s.who in ("shef", "parizh") and sc > 5:  # запонка
                f_ = s.cx[-1] - s.cx[-3]
                f_ = f_ / max(np.linalg.norm(f_), 1e-6)
                x_, y_ = np.array(at(2.0, 0.0)) + f_ * 0.95 * sc - s.l2 * 0.5 * sc
                c.drawCircle(float(x_), float(y_), 0.46 * sc, P("8a5a1e"))
                c.drawCircle(float(x_), float(y_), 0.34 * sc, P("f2c25a"))
            c.restore()
            krai("cuff", s.rim, 0.35), kontur("cuff", s.tk["sh"][2], 0.20, 0.80)
        if "hand" in s.fill:
            (x0, y0), (x1, y1) = s.hbox
            m, r_ = np.array([(x0 + x1) / 2, (y0 + y1) / 2]), np.hypot(x1 - x0, y1 - y0) / 2
            a_, b_ = m + s.l2 * r_ * 0.72, m - s.l2 * r_ * 0.78
            g = skia.Paint(AntiAlias=True, Shader=skia.GradientShader.MakeLinear([tuple(map(float, a_)), tuple(map(float, b_))], [argb(pal["hi"]), argb(pal["base"]), argb(pal["mid"])], [0, 0.45, 1]))
            c.drawPath(s.fill["hand"], g)
            c.save()
            c.clipPath(s.fill["hand"], skia.ClipOp.kIntersect, True)
            c.drawPath(s.shade["s"], P(pal["glow"], 0.38))
            c.drawPath(s.shade["t"], P(mixc(pal["shade"], pal["mid"], 0.12), 0.80))
            c.drawPath(s.shade["g"], P(pal["deep"], 0.30))
            c.drawPath(s.nails, P(pal["glow"], 0.50))
            st(s.nails, pal["line"], w1(0.07), 0.45)
            c.restore()
            for p_ in s.ln["hand"]:
                c.drawPath(_nazhim(p_, w1(0.17), 0.85), P(pal["line"], 0.95))
            krai("hand", s.rim, 0.62), kontur("hand", pal["line"], 0.22, 0.70)
        for p_ in s.ln["cloth"]:
            st(_path([p_], False), q["deep"], w1(0.15), 0.80)
        c.restore()


def proyma(M, sc, x, y, r, side, who):
    """Пройма: верх рукава срезан по шву от плеча к подмышке, дальше рукав лежит поверх пиджака.
    M — рисунок → экран, (x, y, r) — плечевой сустав и радиус рукава в единицах рисунка. Возвращает срез, строчку и срезанную область на экране."""
    f = lambda *z: [tuple(x + side * v * r if i % 2 == 0 else y + v * r for i, v in enumerate(q)) for q in z]
    Z = f((0.62, -0.86), (0.02, -0.66, -0.50, -0.20, -0.72, 0.36), (-0.84, 0.68, -0.96, 0.86, -1.12, 1.02))
    q, sr = path(Z + f((-1.9, 1.02), (-1.9, -1.9), (0.62, -1.9))), path(Z + f((-1.9, 1.5), (-1.9, -1.9), (0.62, -1.9)))
    sr.transform(M)
    t = TKAN[who]

    def rez(c):
        c.save(), c.concat(M)
        c.drawPath(q, skia.Paint(AntiAlias=True, BlendMode=skia.BlendMode.kDstOut))
        c.restore()

    def nit(c):
        c.save(), c.concat(M)
        p = Pero(c, sc)
        p.T(t["deep"], 0.24, *Z, a=0.75, t0=0.5, t1=0.2)
        c.translate(side * 0.34, 0.10)
        p.T(t["edge"], 0.15, *Z, a=0.45 if side < 0 else 0.22, t0=0.5, t1=0.2)
        c.restore()

    return rez, nit, sr


def _krivaya(pts):
    p = skia.Path()
    p.moveTo(*map(float, pts[0]))
    for q in pts[1:]:
        (p.lineTo if len(q) == 2 else p.quadTo)(*map(float, q))
    return p


def _nazhim(P, w, k=0.8):
    """Линия с нажимом по точкам: к концам сходит на нет."""
    P = np.asarray(P, "f8")
    if len(P) > 60:
        P = P[np.linspace(0, len(P) - 1, 60).round().astype(int)]
    n = len(P)
    D = np.gradient(P, axis=0)
    N = np.stack([-D[:, 1], D[:, 0]], 1) / np.maximum(np.linalg.norm(D, axis=1), 1e-6)[:, None]
    u = np.linspace(0, 1, n)
    t = np.minimum(1, np.minimum(u, 1 - u) / 0.28)
    r = np.maximum(w * (1 - k + k * t * (2 - t)) / 2, 0.32)[:, None]
    A, B = P + N * r, P - N * r
    p = skia.Path()
    p.addPoly([skia.Point(float(x), float(y)) for x, y in np.concatenate([A, B[::-1]])], True)
    return p

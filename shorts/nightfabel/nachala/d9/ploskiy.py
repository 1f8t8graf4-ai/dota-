"""Плоский человек пером nightB в объёмной сцене: голова, костюм и руки — один рисунок, а свет, тень и загораживание — от сцены.

    m = Chel(v, "shef", neck, P=dict(talk=…, look=…), arms=[dict(side=-1, W=…, ps="press", fing=…, back=…, pole=…)], veshi=[…])
    X.shade = m.ten()                                    # тень на кресло и стол
    [..., Near((pl, X, v, mid), key=91), m.sloy(91, v)]  # стол и вещи закрывают его по глубине

neck — подбородок в мире, k — метр в единицах мира. Рисунок считается один раз на кадр, проходы смаза только сдвигают его вместе с камерой.
Лица и костюмы — pero/golovy.js, рукава и кисти — pero/ruka.py.
"""
import math, os, sys
import cv2
import numpy as np
import skia
from go import go4
from baza import *
from sprayt import Kucha

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "pero"))
import pero
from kist import axes, pose
from ruka import Ruka, elbow, tube, un

U = 0.0092  # единица рисунка, м
KTO = {
    "shef": dict(F=dict(sk="#d9a48d", ss="#8c5c56", sd="#5a3a3a", rim="#ffd2a6"), cl=dict(c="#343b56", s="#1b2033", d="#0d101c"), sh=("#ece8df", "#a29d9a"), w=1.17),
    "parizh": dict(F=dict(sk="#e0bca6", ss="#8d6a68", sd="#5b4247", rim="#ffd2a6"), cl=dict(c="#7a2a3e", s="#431526", d="#240a14"), sh=("#efece6", "#a8a3a4"), w=0.95),
    "misha": dict(F=dict(sk="#cf9c80", ss="#835550", sd="#533639", rim="#ffb0e0"), cl=dict(c="#d5dae8", s="#7f88a8", d="#4b5274"), sh=("#3a2c56", "#1f1734"), w=1.10),
    "vadim": dict(F=dict(sk="#e2b49b", ss="#93656a", sd="#5e4249", rim="#dcecff"), cl=dict(c="#34539a", s="#1c2f60", d="#101c3d"), sh=("#c4d8f0", "#7f95b8"), w=0.93),
}


def cam(v):
    return v if isinstance(v, View) else View(v[0], v[1], v[2], W, H, v[3] if len(v) > 3 else 0.0)


def proj(v, P):
    c = (np.atleast_2d(np.asarray(P, "f8")) - v.E) @ v.R.T
    z = np.maximum(c[:, 2], 1e-6)
    return np.stack([v.W / 2 + v.F * c[:, 0] / z, v.H / 2 - v.F * c[:, 1] / z], 1), c[:, 2]


def shar(c, r, n=14):
    a, b = np.meshgrid(np.linspace(0, math.pi, n), np.linspace(0, 2 * math.pi, 2 * n, endpoint=False), indexing="ij")
    V = np.stack([np.sin(a) * np.cos(b), np.sin(a) * np.sin(b), np.cos(a)], -1).reshape(-1, 3) * r + c
    m = 2 * n
    i, j = np.meshgrid(np.arange(n - 1), np.arange(m), indexing="ij")
    A, B = i * m + j, i * m + (j + 1) % m
    return V, np.concatenate([np.stack([A, A + m, B], -1).reshape(-1, 3), np.stack([B, A + m, B + m], -1).reshape(-1, 3)]).astype("i4")


def shchepot(ps, fing, back, left=False, h=1.0):
    """Где у кисти сходятся большой и указательный: от запястья, в осях мира. h — метр в единицах мира."""
    J = pose(ps)[1]
    p = (J[2, 3:] + J[5, 3:]) / 2 * ([-1, 1, 1] if left else [1, 1, 1])
    return axes(fing, back) @ p * h


class Chel:
    def __init__(s, v, who, neck, P=None, arms=(), k=1.0, ty=62.0, size=1.0, L=(-0.86, -0.30, 0.41), roll=0.0, F=None, lw=2.3, rim=None, svet=None, veshi=(), fwd=None, noarm=1):
        s.v = v = cam(v)
        q = KTO[who]
        s.who, s.k, s.neck, s.size = who, k, np.asarray(neck, "f8"), size
        s.F, s.cl, s.shirt, s.lw, s.svet, s.rim, s.veshi = {**q["F"], **(F or {})}, q["cl"], q["sh"], lw, svet, rim, veshi
        u = U * k * size
        f = un((v.E - s.neck) * [1, 1, 0]) if fwd is None else un(np.asarray(fwd, "f8") * [1, 1, 0])  # рисунок стоит лицом к камере, вверх по z мира
        r = np.array([-f[1], f[0], 0.0])
        a = math.radians(roll)
        up = np.array([0, 0, 1.0]) * math.cos(a) + r * math.sin(a)
        r = r * math.cos(a) - np.array([0, 0, 1.0]) * math.sin(a)
        s.f, s.r, s.up, s.u = f, r, up, u
        q_, z = proj(v, np.stack([s.neck, s.neck + r * u, s.neck - up * u]))
        s.z = z[0]
        ex, ey = q_[1] - q_[0], q_[2] - q_[0]
        s.sc = float(np.hypot(*ex))
        s.M = skia.Matrix().setAll(float(ex[0]), float(ey[0]), float(q_[0, 0]), float(ex[1]), float(ey[1]), float(q_[0, 1]), 0, 0, 1)
        P = {"noarm": noarm, "ty": ty, **(P or {})}
        P["F"] = s.F
        s.P = P
        s.ops = pero.ask(who, s.sc, P, lw=lw)
        g = k * size
        s.sv = [(s.neck - up * u * 13, (0.185 * g, 0.13 * g, 0.10 * g)), (s.neck - up * u * 40, (0.17 * g, 0.12 * g, 0.30 * g)), (s.neck + up * u * 13, (0.085 * g, 0.10 * g, 0.125 * g))]
        s.arms, s.L = [], L
        s.ruki(arms)

    def ruki(s, arms):
        """Добавить руки: запястье, поза кисти, куда пальцы и тыльная сторона — в мире."""
        v, r, up, g, k, size = s.v, s.r, s.up, s.k * s.size, s.k, s.size
        shx, shy = 19.0 * KTO[s.who]["w"], 15.8
        for a in arms:
            sd = a["side"]
            S = s.at(sd * shx + a.get("sx", 0), shy + a.get("sy", 0), a.get("sf", 0.03))
            Wr = np.asarray(a["W"], "f8")
            E = np.asarray(a["E"], "f8") if "E" in a else elbow(S, Wr, a.get("pole", r * sd - up), a.get("Lu", 0.30) * g, a.get("Lf", 0.265) * g)
            R = Ruka(v, S, E, Wr, a["ps"], a["fing"], a["back"], left=a.get("left", sd > 0), k=k, L=a.get("L", s.L), size=a.get("size", 1.0) * size, r=tuple(x * size for x in a.get("r", (0.066, 0.060, 0.047))), dark=a.get("dark", 0.75 if sd > 0 else 0.0), th=a.get("th", 0.04))
            seam = skia.Path()
            w = shx + 0.6
            seam.addRect(skia.Rect.MakeLTRB(-w if sd < 0 else -6, 4, 6 if sd < 0 else w, 40))
            circ = skia.Path()
            circ.addCircle(sd * shx, shy, 9.6)
            seam = skia.Op(seam, circ, skia.PathOp.kIntersect_PathOp)
            seam.transform(s.M)
            s.arms.append((R, seam, a.get("z", 1)))
        s._kk = None

    def at(s, x, y, f=0.0):
        """Точка рисунка (x, y) в мире, f метров к камере."""
        return s.neck + s.r * x * s.u - s.up * y * s.u + s.f * f * s.k

    # ---------------------------------------------------------- тень на вещи сцены
    def ten(s):
        V, T, n = [], [], 0
        A = np.stack([s.r, s.f, s.up])
        for c, r in s.sv:
            a, t = shar(np.zeros(3), 1.0)
            V.append((a * np.array(r)) @ A + c), T.append(t + n)
            n += len(a)
        for R, *_ in s.arms:
            a, t = tube(R.cl, R.rad, 12)
            V.append(a), T.append(t + n)
            n += len(a)
            a, t = shar(np.zeros(3), 1.0, 8)
            V.append((a * np.array([0.045, 0.085, 0.022]) * s.k * s.size) @ R.R.T + R.cl[-1] + R.R[:, 1] * 0.115 * s.k), T.append(t + n)
            n += len(a)
        return np.concatenate(V), np.concatenate(T).astype("i4")

    # ---------------------------------------------------------- рисунок
    def _kartinki(s, k):
        """Готовые картинки в размере кадра: тело, руки по очереди, вещи в руках."""
        if getattr(s, "_kk", None) != k:
            s._kk, s._im = k, []
            w, h = int(round(W * k)), int(round(H * k))

            def one(draw, nm="telo"):
                a = np.zeros((h, w, 4), "u1")
                sf = skia.Surface.MakeRasterDirect(skia.ImageInfo.Make(w, h, skia.kBGRA_8888_ColorType, skia.kPremul_AlphaType), a)
                c = sf.getCanvas()
                c.scale(k, k)
                draw(c)
                if s.svet:
                    s.svet(c, s, nm)
                sf.flushAndSubmit()
                return skia.Image.fromarray(a, colorType=skia.kBGRA_8888_ColorType, alphaType=skia.kPremul_AlphaType, copy=True)

            def telo(c):
                c.save()
                c.concat(s.M)
                pero.play(c, s.ops)
                c.restore()

            ruka = lambda i: (lambda c: s.arms[i][0].draw(c, s.F, s.cl, s.shirt, s.lw, s.arms[i][1], s.rim))
            L = [("telo", 0, one(telo), None, None)]
            for i, (R, _, z) in enumerate(s.arms):
                im = one(ruka(i), "ruka")
                if z > 0:
                    L.append(("ruka", -1, im, R, None))
                    L.append(("ruka", z, im, R, s._pered(R)))
                else:
                    L.append(("ruka", z, im, R, None))
            L += [("vesh", z, one(d, "vesh"), Z, None) for z, d, Z in s.veshi]
            s._im = sorted(L, key=lambda q: q[1])
        return s._im

    @staticmethod
    def _pered(R):
        """Что от руки лежит перед пиджаком: всё, кроме плеча до локтя (в растре руки)."""
        h, w = R.Z.shape
        y, x = np.mgrid[:h, :w]
        z = 1 / np.maximum(R.Z, 1e-9)
        v = R.v
        C = np.stack([((x / R.a + R.o[0]) - v.W / 2) * z / v.F, (v.H / 2 - (y / R.a + R.o[1])) * z / v.F, z], -1)
        P = C @ v.R + v.E
        X, ie = R.cl, R.ie
        d = lambda a, b: np.linalg.norm(P - a - np.clip(((P - a) @ (b - a)) / ((b - a) @ (b - a)), 0, 1)[..., None] * (b - a), axis=-1)
        up = (R.I == 17) & (d(X[0], X[ie]) < d(X[ie], X[-1]))
        m = ((R.Z > 0) & ~up).astype("u1")
        return cv2.dilate(m, np.ones((3, 3), "u1"), iterations=max(1, int(round(1.6 * R.a))))

    def sloy(s, key, v=None, S=1024, eps=0.0):
        """Слой кадра: key — ключ Near, чья глубина закрывает человека; v — камера этого прохода."""
        D = np.array([[1.0, 0, 0], [0, 1.0, 0]])
        if v is not None:
            v1 = cam(v)
            Q = np.stack([s.neck, s.at(20, 0), s.at(0, 40)])
            a, _ = proj(s.v, Q)
            b, _ = proj(v1, Q)
            D = np.linalg.solve(np.hstack([a, np.ones((3, 1))]), b).T

        def l(c):
            z_ = c.getBaseLayerSize()
            w, h = z_.width(), z_.height()
            k = w / W
            sh = go4._S.get((key, w, h, S))
            dep = None if sh is None else sh.a.dep
            m = skia.Matrix().setAll(float(D[0, 0]), float(D[0, 1]), float(D[0, 2] * k), float(D[1, 0]), float(D[1, 1]), float(D[1, 2] * k), 0, 0, 1)
            sm = skia.SamplingOptions(skia.FilterMode.kLinear)
            c.save()
            c.resetMatrix()
            for nm, _, im, R, pered in s._kartinki(k):
                if dep is None and pered is None:
                    c.save(), c.concat(m), c.drawImage(im, 0, 0, sm, None), c.restore()
                    continue
                if nm == "ruka":
                    B = np.hstack([D[:, :2] * k / R.a, (k * (D[:, :2] @ R.o + D[:, 2]))[:, None]]).astype("f4")  # точка растра руки → точка кадра
                    ok = np.ones((h, w), bool)
                    if dep is not None:
                        Z = cv2.warpAffine(cv2.dilate(R.Z, np.ones((7, 7), "u1")), B, (w, h), flags=cv2.INTER_NEAREST, borderValue=0)
                        vid = ((Z > 0) & (1 / np.maximum(Z, 1e-9) < dep + 0.012 * s.k + eps)).astype("u1")
                        q = max(3, int(round(9 * k)) | 1)  # крошки кисти, проглядывающие сквозь край вещи, убираем
                        yadro = cv2.erode(vid, np.ones((q, q), "u1"))
                        vid &= cv2.dilate(yadro, np.ones((3 * q, 3 * q), "u1"))
                        q = int(round(16 * k)) | 1  # линия чуть шире самой руки: рядом с видимым её оставляем, рядом со спрятанным — нет
                        ok = (vid > 0) | ((Z <= 0) & (cv2.dilate(vid, np.ones((q, q), "u1")) > 0))
                    if pered is not None:
                        ok &= cv2.warpAffine(pered, B, (w, h), flags=cv2.INTER_NEAREST, borderValue=0) > 0
                elif nm == "telo":
                    ok = dep > s.z - 0.10 * s.k - eps
                else:
                    ok = dep > (s.z - 0.45 * s.k if R is None else R - 0.03 * s.k)
                if ok.all():
                    c.save(), c.concat(m), c.drawImage(im, 0, 0, sm, None), c.restore()
                    continue
                a = np.zeros((h, w, 4), "u1")
                a[..., 3] = np.where(ok, 255, 0)
                c.saveLayer(None, None)
                c.save(), c.concat(m), c.drawImage(im, 0, 0, sm, None), c.restore()
                c.drawImage(skia.Image.fromarray(a, colorType=skia.kBGRA_8888_ColorType, alphaType=skia.kPremul_AlphaType, copy=True), 0, 0, skia.SamplingOptions(), skia.Paint(BlendMode=skia.BlendMode.kDstIn))
                c.restore()
            c.restore()

        return l


# ------------------------------------------------------------ очки, которые можно снять: та же оправа, что на лице, но из точек мира
def _plavno(P, n=40):
    from scipy.interpolate import PchipInterpolator

    P = np.asarray(P, "f8")
    t = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))])
    return PchipInterpolator(t / t[-1], P)(np.linspace(0, 1, n))


class Ochki:
    """Прямоугольная оправа шефа пером. Место задаёт матрица A (оси: вправо, к зрителю, вверх; длины — в единицах рисунка)."""

    KR, ZOL, L = "#15120f", "#e0a94a", 0.62

    def __init__(s):
        t = np.linspace(0, 2 * math.pi, 48, endpoint=False)
        p = lambda v, e: np.sign(v) * np.abs(v) ** e
        s.st = [np.stack([q * 3.95 + 3.1 * p(np.cos(t), 0.42), 0 * t, 2.05 * p(np.sin(t), 0.48)], 1) for q in (-1, 1)]
        s.du = [_plavno([(q * 7.05, 0, 0.95), (q * 9.4, -1.2, 0.85), (q * 10.2, -5.0, 0.7), (q * 10.2, -11.0, 0.3), (q * 9.9, -14.6, -1.8)]) for q in (-1, 1)]
        s.mo = _plavno([(-0.9, 0, 0.55), (-0.45, 0.2, 0.85), (0, 0.25, 0.95), (0.45, 0.2, 0.85), (0.9, 0, 0.55)], 12)

    def sloi(s, v, A, u, z0=None, z=1.5, ten=None):
        """Слои для Chel.veshi: что перед плоскостью рисунка (глубина z0) — поверх человека, что за ней — позади. ten — (точка стола, свет) для тени под очками."""
        v = cam(v)
        g = lambda P: proj(v, (np.asarray(P) * u) @ A[:3, :3].T + A[:3, 3])
        w = s.L * u * v.F / g(np.zeros((1, 3)))[1][0]
        P_ = lambda col, w_, a=1.0: skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=float(w_), StrokeCap=skia.Paint.kRound_Cap, StrokeJoin=skia.Paint.kRound_Join, Color4f=pero.color(col, a))

        def put(c, x, zam, paint):
            if len(x) < 2:
                return None
            q = skia.Path()
            q.addPoly([skia.Point(float(a), float(b)) for a, b in x], zam)
            c.drawPath(q, paint)
            return q

        def perednie(c):
            if ten is not None:  # тень на столе: те же линии, сдвинутые по свету
                z_, L = ten
                h = lambda P: (lambda Q: proj(v, Q - np.asarray(L) * ((Q[:, 2:] - z_) / L[2]))[0])((np.asarray(P) * u) @ A[:3, :3].T + A[:3, 3])
                for x in s.st:
                    put(c, h(x), True, P_("#1a0a10", w * 1.3, 0.35))
                for x in s.du:
                    put(c, h(x), False, P_("#1a0a10", w * 1.2, 0.35))
            for x in s.du:
                b, d = g(x)
                put(c, b[d <= z0] if z0 is not None else b, False, P_(s.KR, w * 0.95))
            for x in s.st:
                q = put(c, g(x)[0], True, skia.Paint(AntiAlias=True, Color4f=pero.color("rgba(190,214,255,.14)")))
                sg = 1 if x[:, 0].mean() > 0 else -1
                put(c, g([(sg * 3.95 + a, 0, z__) for a, z__ in ((-1.9, -1.35), (-0.2, 1.35), (0.7, 1.35), (-1.0, -1.35))])[0], True, skia.Paint(AntiAlias=True, Color4f=pero.color("rgba(255,255,255,.17)")))
                put(c, g(x)[0], True, P_(s.KR, w))
            put(c, g(s.mo)[0], False, P_(s.KR, w))
            for q in (-1, 1):
                put(c, g([(q * 6.95, 0.1, 0.95), (q * 7.45, 0.05, 0.94)])[0], False, skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=float(w * 1.45), Color4f=pero.color(s.ZOL)))

        def zadnie(c):
            for x in s.du:
                b, d = g(x)
                i = np.where(d > z0)[0]
                if len(i):
                    put(c, b[max(i[0] - 1, 0) :], False, P_(s.KR, w * 0.95))

        return [(z, perednie, None)] + ([(-0.5, zadnie, None)] if z0 is not None else [])

"""Вес у рисованных людей: руки с настоящими костями и локтем, который ложится на стол, и тень там, где рука касается столешницы.

    m = Tyazh(v, "shef", neck, P, svet=okna())
    m.ruki([lezhit(m, 1, W=…, ps=…, fing=…, back=…, stol=0.76)])     # локоть ищется сам: наружу и вниз, но не сквозь стол
    [gorod(v), Near(…, key=111), m.kontakt(111, v, 0.76), sloy11(m, 111, v)]
"""
import json
import math
import os
import cv2
import numpy as np
import skia
import lyudi9
import ploskiy as P_
from ploskiy import Chel, KM, KP, MK, P9, SKIN, TOLSH, U, LF, LU, Ruka10, cam, proj, un
from go import go4


_KT = sorted(json.load(open(os.environ["KARTA"]))["t"]) if os.environ.get("KARTA") else None


def kadr(t):
    """Человек рисуется один раз на кадр ролика. С голосом кадры идут по карте: прежняя сетка в 1/30 старой секунды
    попадала внутрь выдержки, и на быстрых движениях в одном кадре было видно сразу два рисунка."""
    if _KT is None:
        return lyudi9.kadr(t)
    return _KT[max(0, int(np.searchsorted(_KT, t + 1e-6, "right")) - 1)]


def _neprem():
    """toarray() у skia отдаёт цвет без умножения на прозрачность: проверяем один раз."""
    a = np.zeros((1, 1, 4), "u1")
    a[0, 0] = (100, 100, 100, 128)
    return skia.Image.fromarray(a, colorType=skia.kBGRA_8888_ColorType, alphaType=skia.kPremul_AlphaType, copy=True).toarray(colorType=skia.kBGRA_8888_ColorType)[0, 0, 0] > 150


_NEP = bool(_neprem())


def lokot(S, W, a, b, pole, zmin=None):
    """Локоть по длине костей a и b: на окружности возможных мест тот, что дальше всего в сторону pole; не ниже zmin."""
    S, W = np.asarray(S, "f8"), np.asarray(W, "f8")
    d = W - S
    L = np.linalg.norm(d)
    if L >= (a + b) * 0.999:
        return S + d * a / (a + b), L / (a + b)
    u = d / L
    x = (a * a - b * b + L * L) / (2 * L)
    r = math.sqrt(max(a * a - x * x, 0.0))
    e = np.asarray(pole, "f8") - u * (np.asarray(pole, "f8") @ u)
    e = un(e)
    n = np.cross(u, e)
    best = None
    for q in np.radians(np.arange(0, 181, 3)):
        for s in (-1, 1):
            p = S + u * x + r * (e * math.cos(q) + n * math.sin(q) * s)
            if zmin is None or p[2] >= zmin - 1e-4:
                k = q
                if best is None or k < best[0]:
                    best = (k, p)
        if best is not None:
            break
    if best is None:  # весь круг ниже стола: локоть прямо на столе
        p = S + u * x + r * np.array([0, 0, 1.0])
        best = (0, np.array([p[0], p[1], max(p[2], zmin)]))
    return best[1], 1.0


class Tyazh(Chel):
    """Плоский человек, у которого руки лежат: плечо на пиджаке, локоть и кисть — точки мира, кости не тянутся."""

    def ruki(s, arms):
        old = [a for a in arms if "stol" not in a and "pole3" not in a]
        new = [a for a in arms if "stol" in a or "pole3" in a]
        if old:
            super().ruki(old)
        s._kk = None
        if not new:
            return
        v, k, size = s.v, s.k, s.size
        m = MK[s.who]
        tl = TOLSH.get(s.who, 1.0)
        z0 = s.z
        s.ops.P["_ruk"] = tuple(set(s.ops.P.get("_ruk") or ()) | {a["side"] for a in new})
        g = k * size
        for a in new:
            sd, ps, left = a["side"], a["ps"], a.get("left", a["side"] > 0)
            r = tuple(x * tl for x in a.get("r", (0.060, 0.0535, 0.0430)))
            ru = r[0] / U
            shx, shy = 20.3 * m["w"] + 0.9 - ru, 6.7 + ru
            S2 = np.array([sd * shx + a.get("sx", 0), shy + a.get("sy", 0)])
            S3 = s.at(S2[0], S2[1], a.get("sf", 0.04))
            W3 = np.asarray(a["W"], "f8")
            fing, back = np.asarray(a["fing"], "f8"), np.asarray(a["back"], "f8")
            A = P9.axes(fing, back)
            pen = ps == "pen" or (not isinstance(ps, str) and dict(ps).get("pen", 0) > 0.4)
            kr = s._pl(W3 + A @ np.array([0, 0.09, 0]) * k)[1]
            c = a.get("size", 1.0) * KM * min(1.0, a.get("kp", 1.16) / max(kr, 1e-3))
            o = P9.shchepot(ps, fing, back, left, k) if pen else A @ np.array([0, 0.095, -0.012]) * k
            W3 = W3 + o * (1 - c)
            a_, b_ = LU * U * g * a.get("lu", 1.0), LF * U * g * a.get("lf", 1.0)
            zm = None if a.get("stol") is None else a["stol"] + r[1] * 0.80 * g
            pole = np.asarray(a.get("pole3", s.r * sd * 1.0 - s.up * 0.9 + s.f * 0.15), "f8")
            d = np.linalg.norm(W3 - S3)
            if d > (a_ + b_) * 0.97:  # тянется плечом
                S3 = S3 + (W3 - S3) / d * min(0.05 * g, d - (a_ + b_) * 0.97)
            E3, tyan = lokot(S3, W3, a_, b_, pole, zm)
            zs, ze, zw = (proj(v, q)[1][0] for q in (S3, E3, W3))
            r = tuple(x * size for x in r)
            r = (r[0], r[1] * min(1.0, 1.16 / (z0 / ze)), r[2] * min(1.0, 1.16 / (z0 / zw)))
            R = Ruka10(v, s.who if s.who in SKIN else "misha", S3, E3, W3, ps, fing, back, left=left, k=k, L=s.L, kist_=c * size, r=r, dark=a.get("dark", 0.45 if sd > 0 else 0.0), sc=s.sc, rim=s._sv["rim"], warm=s._sv["warm"])
            R.side, R.shov, R.tyan, R.kosti = sd, (S2[0], S2[1], ru), tyan, (S3, E3, W3)
            s.arms.append((R, None, a.get("z", 1)))

    def _kartinki(s, k):
        if getattr(s, "_kk", None) == k:
            return s._im
        q = s.svet
        if not getattr(q, "umnozh", False):
            return super()._kartinki(k)
        s.svet = None
        try:
            I = super()._kartinki(k)
        finally:
            s.svet = q
        out = []
        for nm, z, im, R, pered in I:
            if nm != "vesh":
                a = im.toarray(colorType=skia.kBGRA_8888_ColorType).copy()
                a[..., :3] = (a[..., :3].astype("u2") * a[..., 3:] // 255).astype("u1") if im.alphaType() != skia.kPremul_AlphaType or _NEP else a[..., :3]
                im = skia.Image.fromarray(q(a, s, nm, k), colorType=skia.kBGRA_8888_ColorType, alphaType=skia.kPremul_AlphaType, copy=True)
            out.append((nm, z, im, R, pered))
        s._im = out
        return out

    # ---------------------------------------------------------- тень касания
    def kontakt(s, key, v, z, a=0.62, krai=0.055, L=(-0.30, -0.22, 1.0), S=1024, ruki=None, col=(10, 6, 16)):
        """Слой между столом и человеком: тёмное пятно прямо под рукой, где она лежит, и мягкое рядом, где поднята."""
        w_ = cam(v)
        L = np.asarray(L, "f8")

        def l(c):
            q = c.getBaseLayerSize()
            w, h = q.width(), q.height()
            k = w / P_.W
            sh = go4._S.get((key, w, h, S))
            if sh is None:
                return
            dep = sh.a.dep
            M1, M2 = np.zeros((h, w), "u1"), np.zeros((h, w), "u1")
            for i, (R, *_) in enumerate(s.arms):
                if ruki is not None and i not in ruki:
                    continue
                X_, rad = R.cl, R.rad
                P, Q = [], []
                for p, r in zip(X_, rad):
                    P.append(p), Q.append(r)
                for j in R.Js:  # кости кисти
                    for u in (0.0, 0.5, 1.0):
                        P.append(j[:3] * (1 - u) + j[3:] * u), Q.append(0.0105 * R.h)
                P, Q = np.array(P), np.array(Q)
                H = np.maximum(P[:, 2] - Q - z, 0) / s.k  # зазор под рукой, м
                nad = np.clip((P[:, 2] + Q - z) / np.maximum(Q, 1e-4), 0, 1)  # рука, ушедшая под крышку стола, на крышке тени не оставляет
                for M_, l_, mx in ((M1, np.array([0, 0, 1.0]), 0.030), (M2, L, 0.16)):
                    T = P - l_ * ((P[:, 2] - z) / l_[2])[:, None]
                    a_, d_ = proj(w_, T)
                    rr = Q * w_.F / d_ * k
                    n0 = len(X_)
                    seg = [(i0, i0 + 1) for i0 in range(n0 - 1)] + [(n0 + 3 * j + e, n0 + 3 * j + e + 1) for j in range(len(R.Js)) for e in (0, 1)]
                    for i0, i1 in seg:
                        f = (1 - min(H[i0], H[i1]) / mx) * max(nad[i0], nad[i1])
                        if f <= 0:
                            continue
                        p0, p1 = a_[i0] * k, a_[i1] * k
                        if not (np.abs(p0) < 4000).all() or not (np.abs(p1) < 4000).all():
                            continue
                        t = np.zeros_like(M_)
                        cv2.line(M_, tuple(int(x * 8) for x in p0), tuple(int(x * 8) for x in p1), int(255 * f), max(1, int(round(2 * min(rr[i0], rr[i1])))), cv2.LINE_AA, 3)
            if not M1.any() and not M2.any():
                return
            y, x = np.mgrid[:h, :w]
            D = np.stack([(x / k - w_.W / 2) / w_.F, (w_.H / 2 - y / k) / w_.F, np.ones((h, w))], -1) @ w_.R
            t = (z - w_.E[2]) / np.where(np.abs(D[..., 2]) > 1e-6, D[..., 2], 1e-6)
            na = ((np.abs(dep - t) < 0.030 * s.k) & (t > 0)).astype("f4")
            na = cv2.GaussianBlur(na, (0, 0), 0.8)
            sg = s.sc * k
            A = 1 - (1 - a * cv2.GaussianBlur(M1, (0, 0), max(0.55 * sg, 0.7)).astype("f4") / 255) * (1 - a * 0.45 * cv2.GaussianBlur(M2, (0, 0), max(1.7 * sg, 1.5)).astype("f4") / 255)
            A = A * na
            im = np.zeros((h, w, 4), "u1")
            for i in range(3):
                im[..., i] = (col[2 - i] * A).astype("u1")
            im[..., 3] = (A * 255).astype("u1")
            c.save()
            c.resetMatrix()
            c.drawImage(skia.Image.fromarray(im, colorType=skia.kBGRA_8888_ColorType, alphaType=skia.kPremul_AlphaType, copy=True), 0, 0)
            c.restore()

        return l


def lezhit(side, W, ps, fing, back, stol, **k):
    """Рука, которая может лечь на стол высотой stol."""
    return dict(side=side, W=W, ps=ps, fing=un(np.asarray(fing, "f8")), back=un(np.asarray(back, "f8")), stol=stol, **k)


def _rgb(q):
    return np.array([int(q[i : i + 2], 16) / 255 for i in (4, 2, 0)], "f4")  # BGR


def svet_komnaty(teplo="ffb060", holod="7088ff", fon=0.80, lampa=(-30, 6), okno=(30, -24), kt=0.62, kh=0.34, r=46, niz=0.42, nizy=(16, 62), gran=0.30):
    """Свет места на рисунке. Краски умножаются на свет, поэтому синий пиджак остаётся синим, а не сереет.
    lampa, okno — откуда светит, в единицах рисунка от подбородка; r — как далеко хватает; niz — насколько темнее у стола; gran — полоса холодного света по дальнему краю."""
    T, H_ = _rgb(teplo), _rgb(holod)

    def f(a, m, nm, k):
        """a — картинка BGRA с умноженной прозрачностью в размере кадра, k — точек картинки в точке кадра."""
        h, w = a.shape[:2]
        ys, xs = np.where(a[..., 3] > 0)
        if not len(ys):
            return a
        y0, y1, x0, x1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1
        M = m.M
        A = np.array([[M.getScaleX(), M.getSkewX()], [M.getSkewY(), M.getScaleY()]]) * k
        t = np.array([M.getTranslateX(), M.getTranslateY()]) * k
        B = np.linalg.inv(A)
        y, x = np.mgrid[y0:y1, x0:x1].astype("f4")
        px, py = B[0, 0] * (x - t[0]) + B[0, 1] * (y - t[1]), B[1, 0] * (x - t[0]) + B[1, 1] * (y - t[1])
        W_ = np.exp(-(((px - lampa[0]) ** 2 + (py - lampa[1]) ** 2) / (r * r)).astype("f4"))
        C_ = np.exp(-(((px - okno[0]) ** 2 + (py - okno[1]) ** 2) / (r * r * 0.8)).astype("f4"))
        L = fon + kt * W_[..., None] * T + kh * C_[..., None] * H_
        q = np.clip((py - nizy[0]) / (nizy[1] - nizy[0]), 0, 1)
        L = L * (1 - niz * (0.45 if nm == "ruka" else 1.0) * q * q * (3 - 2 * q))[..., None]
        p = a[y0:y1, x0:x1].astype("f4")
        p[..., :3] *= L
        if gran:  # холодная кромка со стороны окна
            al = p[..., 3] / 255
            d = np.array([lampa[0] - okno[0], lampa[1] - okno[1]], "f4")
            d = d / np.linalg.norm(d) * 0.85 * m.sc * k
            sdv = cv2.warpAffine(al, np.float32([[1, 0, d[0]], [0, 1, d[1]]]), (al.shape[1], al.shape[0]))
            e = cv2.GaussianBlur(np.clip(al - sdv, 0, 1), (0, 0), max(0.30 * m.sc * k, 0.5)) * al
            p[..., :3] += (H_ * 255 * gran * (0.6 if nm == "ruka" else 1.0)) * e[..., None]
        p[..., :3] = np.minimum(p[..., :3], p[..., 3:])
        o = a.copy()
        o[y0:y1, x0:x1] = p.round().astype("u1")
        return o

    f.umnozh = True
    return f

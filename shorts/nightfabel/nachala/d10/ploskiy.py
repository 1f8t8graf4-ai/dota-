"""Те же плоские люди в объёмных сценах, что в ../d9/ploskiy.py, но лица, костюмы, руки и кисти — приёмом Вадима из зеркала.

Файл подменяет ../d9/ploskiy.py: сцены ../d9 (t04p … t10p) не меняются, d10/pusk.sh просто ставит эту папку раньше.
    лица      golovy10.py      костюмы  kostyum10.py      рукава и кисти  ruki10.py      позы кисти  kist10.py
Руки: длина плеча и предплечья на экране не больше настоящей (кости не тянутся), локоть у корпуса, кисть у камеры не раздувается.
"""
import importlib.util, math, os, sys
import cv2
import numpy as np
import skia

HERE = os.path.dirname(os.path.abspath(__file__))
D9 = os.environ.get("D9") or os.path.join(HERE, "..", "d9")
sys.path[1:1] = [q for q in (HERE,) if q not in sys.path]
_s = importlib.util.spec_from_file_location("ploskiy9", os.path.join(D9, "ploskiy.py"))
P9 = importlib.util.module_from_spec(_s)
sys.modules["ploskiy9"] = P9
_s.loader.exec_module(P9)
globals().update({k: v for k, v in P9.__dict__.items() if not k.startswith("__")})

import pero
import kist10
import kostyum10
from kostyum10 import MK, PLE, SV
from ruki10 import Ruka10, proyma
from risunok import SKIN, argb

P9.pose = pose = kist10.pose  # щепоть и сетки — новые
_ask, _play = pero.ask, pero.play
SVOI = {"shef", "parizh", "misha", "vadim", "mochki"}


class Ris:
    """Вместо списка команд холста: кто и как, рисует kostyum10.chelovek."""

    def __init__(s, who, sc, P):
        s.who, s.sc, s.P = who, sc, P


def ask(who, s, P, **S):
    return Ris(who, float(s), dict(P)) if who in SVOI else _ask(who, s, P, **S)


def play(c, ops):
    if isinstance(ops, Ris):
        kostyum10.chelovek(c, ops.who, ops.sc, ops.P)
    else:
        _play(c, ops)


pero.ask, pero.play = ask, play

LU, LF = 28.5, 25.5  # плечо и предплечье в единицах рисунка: голова — 25…27
KM = 0.93  # кисть чуть меньше настоящей
KP = 1.10  # больше, чем во столько раз, кисть у камеры не растёт
TOLSH = dict(shef=0.99, parizh=0.92, misha=1.02, vadim=0.92)  # толщина рукава


def svet_lica(who, rim):
    """Края лица и рукавов под свет сцены."""
    if who == "misha":
        return dict(warm="ffb48e", rim="66ccff", k=0.95)
    if who == "vadim" and rim:
        return dict(warm="ffc987", rim="a08cff", k=0.9)
    return SV


class Chel(P9.Chel):
    def __init__(s, v, who, neck, P=None, *a, rim=None, **k):
        s._sv = svet_lica(who, rim)
        super().__init__(v, who, neck, {"_sv": s._sv, **(P or {})}, *a, rim=rim, **k)

    # ---------------------------------------------------------- руки
    def _pl(s, Q):
        """Мир → единицы рисунка и во сколько раз там всё крупнее, чем в плоскости рисунка."""
        a, z = P9.proj(s.v, Q)
        M = s.M
        A = np.array([[M.getScaleX(), M.getSkewX()], [M.getSkewY(), M.getScaleY()]])
        return np.linalg.solve(A, a[0] - np.array([M.getTranslateX(), M.getTranslateY()])), s.z / z[0]

    def _mir(s, p, z):
        """Единицы рисунка и глубина → мир."""
        M, v = s.M, s.v
        x, y = M.getScaleX() * p[0] + M.getSkewX() * p[1] + M.getTranslateX(), M.getSkewY() * p[0] + M.getScaleY() * p[1] + M.getTranslateY()
        return v.E + np.array([(x - v.W / 2) / v.F * z, (v.H / 2 - y) / v.F * z, z]) @ v.R

    def ruki(s, arms):
        s._kk = None
        if not arms:
            return
        v, k, size = s.v, s.k, s.size
        m = MK[s.who]
        tl = TOLSH.get(s.who, 1.0)
        z0 = s.z
        s.ops.P["_ruk"] = tuple(set(s.ops.P.get("_ruk") or ()) | {a["side"] for a in arms})
        for a in arms:
            sd, ps, left = a["side"], a["ps"], a.get("left", a["side"] > 0)
            r = tuple(x * tl for x in a.get("r", (0.060, 0.0525, 0.0425)))
            ru = r[0] / U
            shx, shy = 20.3 * m["w"] + 0.9 - ru, 6.7 + ru  # верх рукава продолжает линию плеча
            S2 = np.array([sd * shx + a.get("sx", 0), shy + a.get("sy", 0)])
            W3 = np.asarray(a["W"], "f8")
            fing, back = np.asarray(a["fing"], "f8"), np.asarray(a["back"], "f8")
            A = P9.axes(fing, back)
            pen = ps == "pen" or (not isinstance(ps, str) and dict(ps).get("pen", 0) > 0.4)
            # кисть меняет размер вокруг того, чего касается: щепоть — вокруг пальцев, ладонь — вокруг середины
            kr = s._pl(W3 + A @ np.array([0, 0.09, 0]) * k)[1]
            c = a.get("size", 1.0) * KM * min(1.0, KP / max(kr, 1e-3))
            o = P9.shchepot(ps, fing, back, left, k) if pen else A @ np.array([0, 0.095, -0.012]) * k
            W3 = W3 + o * (1 - c)
            W2, kw = s._pl(W3)
            D_ = W2 - S2
            d = np.hypot(*D_)
            lim = (LU + LF) * 0.90
            if d > lim and not pen and not a.get("nado"):  # не дотянуться — кладёт ближе, по той же высоте
                T_ = s._mir(S2 + D_ * lim / d, z0 / kw)
                T_[2] = W3[2]
                W3 = T_
                W2, kw = s._pl(W3)
                D_ = W2 - S2
                d = np.hypot(*D_)
            g = max(1.0, d / ((LU + LF) * 0.97))
            if g > 1:  # тянется всем плечом
                S2 = S2 + D_ / d * min(3.5, d - (LU + LF) * 0.97)
                D_ = W2 - S2
                d = np.hypot(*D_)
                g = max(1.0, d / ((LU + LF) * 0.97))
            Lu, Lf = LU * g, LF * g
            # локоть: висит у корпуса, чуть наружу и немного вслед за кистью
            dx = sd * 3.0 + 0.30 * max(-6.0, min(26.0, sd * D_[0])) * sd
            if sd * dx < 1.5:
                dx = sd * 1.5
            vis = Lu * 0.93
            E2 = S2 + np.array([dx, math.sqrt(max(vis * vis - dx * dx, 1.0))])
            w_ = min(1.0, max(0.0, (D_[1] - 1.0) / 8.0))  # кисть ниже плеча: локоть не провисает под неё, рукав виден целиком
            E2[1] = min(E2[1], W2[1] + 5.0 + 32.0 * (1 - w_ * w_ * (3 - 2 * w_)))
            q = E2 - W2
            n = np.hypot(*q)
            if n > Lf:
                E2 = W2 + q / n * Lf
            for _ in range(12):  # в пределах обеих костей
                q = E2 - S2
                n = np.hypot(*q)
                if n > Lu:
                    E2 = S2 + q / n * Lu
                q = E2 - W2
                n = np.hypot(*q)
                if n > Lf:
                    E2 = W2 + q / n * Lf
            S3 = s.at(S2[0], S2[1], 0.03)
            zs, zw = P9.proj(v, S3)[1][0], z0 / kw
            E3 = s._mir(E2, zs + (zw - zs) * 0.42)
            r = tuple(x * size for x in r)
            ke, kww = z0 / (zs + (zw - zs) * 0.42), kw
            r = (r[0], r[1] * min(1.0, 1.10 / ke), r[2] * min(1.0, 1.10 / kww))
            R = Ruka10(v, s.who if s.who in SKIN else "misha", S3, E3, W3, ps, fing, back, left=left, k=k, L=s.L, kist_=c * size, r=r, dark=a.get("dark", 0.45 if sd > 0 else 0.0), sc=s.sc, rim=s._sv["rim"], warm=s._sv["warm"])
            R.side, R.shov = sd, (S2[0], S2[1], ru)
            s.arms.append((R, None, a.get("z", 1)))

    # ---------------------------------------------------------- рисунок
    def _kartinki(s, k):
        if getattr(s, "_kk", None) != k:
            s._kk, s._im = k, []
            w, h = int(round(P9.W * k)), int(round(P9.H * k))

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

            def ten(c, Rs, col="070a16", a=0.40):
                """Мягкая тень руки на том, что уже нарисовано."""
                for R in Rs:
                    q = skia.Path(R.sil)
                    if getattr(R, "sr", None) is not None:
                        q = skia.Op(q, R.sr, skia.PathOp.kDifference_PathOp) or q
                    q.offset(float(-R.l2[0] * 1.0 * s.sc), float(1.25 * s.sc))
                    c.drawPath(q, skia.Paint(AntiAlias=True, Color=argb(col, a), BlendMode=skia.BlendMode.kSrcATop, MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, max(0.55 * s.sc, 0.6))))

            def telo(c):
                c.save()
                c.concat(s.M)
                pero.play(c, s.ops)
                c.restore()
                ten(c, [R for R, _, z in s.arms if z > 0])

            def shov(R):
                x, y, r = R.shov
                rez, nit, R.sr = proyma(s.M, s.sc, x, y, r, R.side, s.who if s.who in kostyum10.TKAN else "misha")
                return rez, nit

            def ruka(i):
                def f(c):
                    s.arms[i][0].draw(c, *SH[i])
                    ten(c, [R for j, (R, _, z) in enumerate(s.arms) if z > s.arms[i][2]])
                return f

            SH = [shov(R) for R, _, _ in s.arms]
            L = [("telo", 0, one(telo), None, None)]
            for i, (R, _, z) in enumerate(s.arms):
                L.append(("ruka", z, one(ruka(i), "ruka"), R, None))
            L += [("vesh", z, one(d, "vesh"), Z, None) for z, d, Z in s.veshi]
            s._im = sorted(L, key=lambda q: q[1])
        return s._im

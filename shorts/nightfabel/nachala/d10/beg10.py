"""Вадим в полный рост: бежит на зрителя, машет «постой», останавливается и опускает руки. Голова и пиджак — kostyum10.py, руки — ruki10.py, ноги и ботинки — здесь, тем же приёмом.

Мерка: единица рисунка U = 1,03 см (рост 1,80 м), x — вправо по экрану, y — от зрителя, z — вверх от земли, метры. Чистое время бега — фаза ph: 1 — два шага.
"""
import math
import cv2
import numpy as np
import skia
from scipy.interpolate import CubicSpline
import kist10
import pero
from kist import _outer, _path, un
from kostyum10 import MK, PLE, SV
from risunok import Pero, argb, cl, mix, mixc, path
from ruka import _fill, bend, tube
from ruki10 import TKAN, Ruka10, lut, lut_tkan, proyma

U = 0.0103
ROST = 150.0  # от земли до подбородка, единиц
TAZ = 72.0  # от подбородка до сустава бедра
BED, GOL, LOD = 0.385, 0.375, 0.062  # бедро, голень, щиколотка над землёй, м
LU, LF = 28.0 * U, 25.0 * U

kist10.POZY.setdefault("kulak", dict(index=(1, 58, 78, 40), middle=(0, 62, 80, 42), ring=(-1, 66, 82, 42), little=(-3, 68, 82, 42), thumb=(-6, 46, 6, 34, 30)))

# фаза ноги → бедро вперёд, сгиб колена, носок вниз (градусы)
_K = np.array([(0.00, 27, 20, -10), (0.14, 6, 38, 2), (0.34, -22, 18, 48), (0.47, -10, 84, 74), (0.60, 26, 108, 58), (0.76, 54, 84, 28), (0.90, 44, 36, 0), (1.00, 27, 20, -10)], "f8")
_S = CubicSpline(_K[:, 0], _K[:, 1:], bc_type="periodic")


class Zerk:
    """Камера смотрит ему в лицо с расстояния d; ppm — точек холста в метре там, где он стоит; h0 — высота камеры, м."""

    def __init__(s, d, ppm, w, h, h0=1.15):
        s.E, s.R, s.F, s.W, s.H, s.ppm, s.h0 = np.array([0.0, -d, h0]), np.array([[1.0, 0, 0], [0, 0, 1], [0, 1, 0]]), ppm * d, w, h, ppm, h0

    def xy(s, Q):
        Q = np.asarray(Q, "f8")
        k = s.F / (Q[..., 1] - s.E[1])
        return np.stack([s.W / 2 + Q[..., 0] * k, s.H / 2 - (Q[..., 2] - s.h0) * k], -1)

    def mir(s, x, y, dep):
        """Точка холста → мир на глубине dep (y мира)."""
        k = (dep - s.E[1]) / s.F
        return np.array([(x - s.W / 2) * k, dep, s.h0 - (y - s.H / 2) * k])


def napr(sd, vper, otv=0.0):
    """Направление звена, висящего вниз: vper — градусов вперёд, к зрителю; otv — в сторону."""
    a, b = math.radians(vper), math.radians(otv)
    return np.array([sd * math.sin(b), -math.sin(a) * math.cos(b), -math.cos(a) * math.cos(b)])


def nogi(ph, b):
    """Углы обеих ног: b — насколько уже стоит (0 бежит, 1 стоит)."""
    out = []
    for i, sd in enumerate((-1, 1)):
        q = _S((ph + 0.5 * i) % 1.0)
        st = np.array([(3.0, 5.0, 0.0), (-3.0, 3.0, 0.0)][i])
        out.append(q * (1 - b) + st * b)
    return out


class Noga10:
    """Штанина и ботинок: трубки в объёме, на экран — перелив ткани, складки у колена, стрелка."""

    def __init__(s, v, sd, V0, H, K_, A, nos, sc, L=(-0.62, -0.42, 0.66), rim="8fb4ff", dark=0.0):
        s.sc, s.rim, s.v = sc, rim, v
        q = s.q = dict(TKAN["vadim"])
        L = un(L)
        X_, ie = bend(H, K_, A, 0.085)
        t = np.linspace(0, 1, 5)[:, None]  # верх штанины уходит под пиджак
        V1 = X_[1]
        X_ = np.concatenate([(1 - t) ** 2 * V0 + 2 * t * (1 - t) * H + t * t * V1, X_[2:]])
        ie += 3
        l_ = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(X_, axis=0), axis=1))])
        u = l_ / l_[-1]
        ue = u[ie]
        r = np.where(u < ue, 0.088 + (0.064 - 0.088) * (u / ue) ** 1.1, 0.064 + (0.056 - 0.064) * (u - ue) / (1 - ue))
        r = r * (1 + 0.05 * np.exp(-(((u - ue) / 0.06) ** 2)))
        P, T, G, Q, n0 = [], [], [], [], 0
        lc = np.array([L[0], 0, L[2]]) / math.hypot(L[0], L[2])

        def add(C, rad, part, flat=1.0, up=(0, 1.0, 0)):
            nonlocal n0
            C, rad = np.asarray(C, "f8"), np.asarray(rad, "f8")
            a, t = tube(C, rad, flat=flat, up=up)
            n, m = 26, len(C)
            cc, rr = np.concatenate([np.repeat(C, n, 0), C[:1], C[-1:]]), np.concatenate([np.repeat(rad, n), rad[:1], rad[-1:]])
            P.append(a), T.append(t + n0), Q.append(((a - cc) @ lc) / np.maximum(rr, 1e-9))
            g = np.full(len(t), part, "i4")
            if part == 17:
                ring = np.concatenate([np.repeat(np.arange(m - 1), n)] * 2 + [np.zeros(n, int), np.full(n, m - 1)])
                g[:] = np.where(ring < ie, 17, 18)
            G.append(g)
            n0 += len(a)

        add(X_, r, 17)
        Q[-1] = Q[-1] - dark
        f = un(nos)
        g_ = un(A - K_)  # куда смотрит голень
        up = un(-g_ - f * (-g_ @ f))
        B = A + g_ * 0.030  # пятка под щиколоткой
        t_ = np.array([-0.055, -0.030, 0.02, 0.08, 0.135, 0.175, 0.200])
        add(B + f * t_[:, None] + up * np.array([0.012, 0.010, 0.006, -0.004, -0.012, -0.018, -0.022])[:, None], [0.022, 0.036, 0.042, 0.043, 0.043, 0.034, 0.016], 16, flat=0.80, up=up)
        add([A - g_ * 0.05, A + g_ * 0.03], [0.036, 0.036], 15)  # носок
        P, T, G, Q = np.concatenate(P), np.concatenate(T).astype("i4"), np.concatenate(G).astype("i2"), np.concatenate(Q).astype("f4")
        p, z = v.xy(P), P[:, 1] - v.E[1]
        x0, y0, x1, y1 = *np.maximum(p.min(0), -200), *np.minimum(p.max(0), [v.W + 200, v.H + 200])
        a = s.a = max(min(3.0, 900.0 / max(x1 - x0, y1 - y0, 1)), 0.8)
        o = s.o = np.array([x0 - 6 / a, y0 - 6 / a])
        W_, H_ = max(int((x1 - x0) * a), 1) + 14, max(int((y1 - y0) * a), 1) + 14
        Z, I, K, _ = _fill((p[:, 0] - o[0]) * a, (p[:, 1] - o[1]) * a, 1 / np.maximum(z, 0.05), T, G, Q, np.zeros(len(T), "u1"), H_, W_)
        s.dep = float(np.mean(X_[:, 1]))
        bk = lambda P_: P_ / a + o
        s.fill = {}
        for nm, mk in (("vse", I >= 0), ("tkan", I >= 17), ("bed", I == 17), ("gol", I == 18), ("bot", I == 16), ("nosok", I == 15)):
            if mk.sum() > 20:
                s.fill[nm] = _path([bk(w) for w in _outer((mk.astype("u1") * 255) if nm in ("vse", "tkan") else cv2.dilate(mk.astype("u1") * 255, np.ones((3, 3), "u1")), 1.5 * a, 20)])
        c_ = np.zeros((H_, W_, 3), "f4")
        i_ = np.clip((K * 0.5 + 0.5) * 255, 0, 255).astype("u1")
        w_ = np.zeros((H_, W_), "f4")
        d_ = dict(hi=mixc(q["hi"], q["base"], 0.45), base=mixc(q["base"], q["mid"], 0.35), mid=q["mid"], shade=q["shade"], deep=q["deep"], edge=q["edge"])
        for mk, t in ((I >= 17, lut_tkan(d_, rim)), (I == 16, lut([(-1, "060910"), (-0.3, "0b1020"), (0.30, "161d34"), (0.55, "26304e"), (0.72, "8a9cc8"), (0.80, "2c3658"), (1, "3a4670")])), (I == 15, lut([(-1, "080c18"), (0.4, "1a2340"), (1, "2a3558")]))):
            c_[mk], w_[mk] = t[i_[mk]], 1
        b_ = cv2.blur(np.dstack([c_ * w_[..., None], w_]), (2 * int(3 * a) + 3,) * 2)
        out = (w_ == 0) & (b_[..., 3] > 1e-4)
        c_[out] = (b_[..., :3] / np.maximum(b_[..., 3:], 1e-6))[out]
        s.im = np.dstack([c_, np.where((w_ > 0) | out, 255, 0)]).round().astype("u1")
        s.cx, s.u, s.cr = v.xy(X_), np.where(u < ue, u / ue, 1 + (u - ue) / (1 - ue)), r * v.F / (X_[:, 1] - v.E[1])
        s.sd = sd

    def draw(s, c):
        q, sc = s.q, s.sc
        P = lambda col, a=1.0: skia.Paint(AntiAlias=True, Color=argb(col, a))

        def st(p, col, w, a):
            g = P(col, a)
            g.setStyle(skia.Paint.kStroke_Style), g.setStrokeWidth(max(w * sc, 0.85)), g.setStrokeCap(skia.Paint.kRound_Cap), g.setStrokeJoin(skia.Paint.kRound_Join)
            c.drawPath(p, g)

        im = skia.Image.fromarray(s.im, colorType=skia.kBGRA_8888_ColorType, alphaType=skia.kPremul_AlphaType, copy=True)
        M = skia.Matrix().setAll(1 / s.a, 0, float(s.o[0]), 0, 1 / s.a, float(s.o[1]), 0, 0, 1)
        D = np.gradient(s.cx, axis=0)
        n = np.stack([-D[:, 1], D[:, 0]], 1) / np.maximum(np.linalg.norm(D, axis=1), 1e-6)[:, None]

        def at(u, a):  # u: 0 бедро, 1 колено, 2 край; a — поперёк, 1 — влево по экрану
            i = lambda y: np.interp(u, s.u, y)
            m = np.array([i(n[:, 0]), i(n[:, 1])])
            return tuple(np.array([i(s.cx[:, 0]), i(s.cx[:, 1])]) + m / max(np.linalg.norm(m), 1e-6) * i(s.cr) * a)

        kr = lambda *z: path([at(*x) if len(x) == 2 else (*at(*x[:2]), *at(*x[2:])) for x in z], False)
        c.save()
        for nm in ("nosok", "bot", "gol", "bed"):
            if nm not in s.fill:
                continue
            c.save()
            c.clipPath(s.fill[nm], skia.ClipOp.kIntersect, True)
            c.save(), c.concat(M), c.drawImage(im, 0, 0, skia.SamplingOptions(skia.FilterMode.kLinear), None), c.restore()
            if nm in ("gol", "bed"):
                st(kr((0.25, 0.05), (0.6, 0.04, 0.95, 0.05)) if nm == "bed" else kr((1.05, 0.05), (1.5, 0.04, 2.0, 0.02)), q["edge"], 0.22, 0.42)  # стрелка
                Z = [((0.86, 1.0), (0.80, 0.4, 0.74, -0.25), (0.86, 0.35, 0.94, 1.0)), ((0.97, -1.0), (0.93, -0.4, 0.90, 0.2), (0.99, -0.4, 1.04, -1.0))] if nm == "bed" else [((1.08, 1.0), (1.16, 0.4, 1.22, -0.3), (1.20, 0.4, 1.20, 1.0)), ((1.88, -1.0), (1.84, -0.2, 1.78, 0.4), (1.82, -0.4, 1.80, -1.0))]
                for z in Z:
                    c.drawPath(kr(*z, z[0]), P(q["deep"], 0.38))
                    st(kr(z[0], z[1]), q["edge"], 0.12, 0.30)
            c.restore()
        # цветной край справа, тёплый слева, тонкий тёмный контур внутри
        for nm, col, dx, a in (("vse", s.rim, -0.42, 0.75), ("tkan", "ffd9a8", 0.30, 0.35)):
            if nm in s.fill:
                z = skia.Path(s.fill[nm])
                z.offset(dx * sc, 0.1 * sc)
                c.save()
                c.clipPath(s.fill[nm], skia.ClipOp.kIntersect, True), c.clipPath(z, skia.ClipOp.kDifference, True)
                c.drawPaint(P(col, a))
                c.restore()
        c.save(), c.clipPath(s.fill["vse"], skia.ClipOp.kIntersect, True)
        st(s.fill["vse"], q["deep"], 0.22, 0.55)
        c.restore(), c.restore()


def smes(A, B, k, cherez=None):
    """Направление от A к B; cherez — мимо чего провести, чтобы рука не шла сквозь тело."""
    A, B = np.asarray(A, "f8"), np.asarray(B, "f8")
    if cherez is None:
        return un(A * (1 - k) + B * k)
    C = np.asarray(cherez, "f8")
    return un((1 - k) ** 2 * A + 2 * k * (1 - k) * 1.5 * C + k * k * B)


def podnyata(M, sc, x, y, r, sd, u):
    """Пройма поднятой руки: шов идёт поперёк рукава, внутри пиджака рукава нет. u — куда смотрит плечо."""
    k = cl((u[2] + 0.35) / 0.6)
    a = math.atan2(-u[2], u[0] * sd) * (1 if sd > 0 else 1)  # угол плеча от горизонтали наружу, вниз плюс
    e, n = np.array([math.cos(a), math.sin(a)]), np.array([-math.sin(a), math.cos(a)])  # вдоль рукава, поперёк (к подмышке)
    f = lambda l, w: (x + sd * float(e[0] * l + n[0] * w) * r, y + float(e[1] * l + n[1] * w) * r)
    A, B, C = f(0.10 - 0.30 * k, -1.25), f(-0.62 + 0.10 * k, 0.0), f(0.42 + 0.10 * k, 1.35)
    q = path([A, (*B, *C), f(-3.0, 1.35), f(-3.0, -1.25)])
    t = TKAN["vadim"]

    def rez(c):
        c.save(), c.concat(M)
        c.drawPath(q, skia.Paint(AntiAlias=True, BlendMode=skia.BlendMode.kDstOut))
        c.restore()

    def nit(c):
        c.save(), c.concat(M)
        p = Pero(c, sc)
        p.T(t["deep"], 0.26, A, (*B, *C), a=0.7, t0=0.3, t1=0.3)
        c.restore()

    return rez, nit


class Begun:
    """ph — фаза бега, b — 0 бежит, 1 встал; mah — качание поднятой кисти −1…1, op — опустил руку 0…1; P — лицо (словарь сцен d9)."""

    def __init__(s, v, ph, b=0.0, mah=0.0, op=0.0, P=None, rim="8fb4ff", warm="ffd9a8", naklon=0.0, vdoh=0.0):
        s.v, m = v, MK["vadim"]
        sw = math.sin(2 * math.pi * (ph - 0.62)) * (1 - b)  # какая нога впереди: +1 — левая от зрителя
        N = nogi(ph, b)
        T0 = np.array([0.0, 0.0, 0.0])
        J = []
        for (bd, kl, ns), sd in zip(N, (-1, 1)):
            H = T0 + np.array([sd * 0.090, -0.02 * sw * -sd, 0.0])
            K_ = H + napr(sd, bd, mix(1.0, 3.5, b)) * BED
            g = napr(sd, bd - kl, mix(-5.0, 2.0, b))
            A = K_ + g * GOL
            e = math.radians(ns)
            f = un(np.array([sd * mix(0.10, 0.32, b), -math.cos(e), -math.sin(e)]))
            niz = min((A + g * 0.03 + f * t)[2] - h for t, h in ((-0.05, 0.030), (0.13, 0.042), (0.19, 0.020)))
            J.append([H, K_, A, f, niz, sd])
        hop = 0.045 * (1 - b) * max(0.0, math.sin(2 * math.pi * ((ph * 2 - 0.68) % 1.0) / 0.64)) if (ph * 2 - 0.68) % 1.0 < 0.32 else 0.0
        z = -min(j[4] for j in J) + hop
        for j in J:
            for i in (0, 1, 2):
                j[i] = j[i] + [0, 0, z]
        s.zem = hop
        d = -v.E[1]
        sc = s.sc = v.ppm * U * d / (d - 0.06)
        tl = math.radians(mix(3.6 * sw, 0.0, b) + naklon)  # корпус качается навстречу бедру
        cx, cz = -math.sin(tl) * TAZ * U + 0.010 * sw, z + TAZ * U * math.cos(tl) * mix(0.985, 0.975, b) - 0.012 * vdoh
        s.taz = v.xy([0, 0, z])
        px = v.xy([cx, -0.06, cz])
        s.M = skia.Matrix()
        s.M.setTranslate(float(px[0]), float(px[1])), s.M.preRotate(math.degrees(tl)), s.M.preScale(sc, sc)
        pd = lambda sd: (lambda q: v.mir(q.x(), q.y(), 0.0))(s.M.mapXY(sd * 7.4, 55.0))  # верх штанины — под пиджаком, куда бы ни качнулся корпус
        s.nogi = [Noga10(v, j[5], pd(j[5]), j[0], j[1], j[2], j[3], sc, rim=rim, dark=0.12 if j[5] > 0 else 0.0) for j in J]
        s.P = dict(tag=0, loose=1.0, ty=65, nogi=1, _beg=1, _ruk=(-1, 1), _sv=dict(warm=warm, rim=rim, k=0.9), **(P or {}))
        # руки: левая от зрителя поднята и машет, правая работает на бегу
        tlr = 0.92 * U / 0.0092
        r = tuple(x * tlr for x in (0.060, 0.0525, 0.0425))
        ru = r[0] / U
        s.ruki, s.shov = [], []
        kh = 0.93 * U / 0.0092
        for sd in (1, -1):
            S2 = s.M.mapXY(sd * (20.3 * m["w"] + 0.9 - ru), 6.7 + ru)
            S3 = v.mir(S2.x(), S2.y(), -0.06 - 0.05 * sw * sd)
            if sd < 0:  # машет
                a = math.radians(14 + 17 * mah)
                u1, f1 = un([-0.80, -0.34, 0.50]), un([-math.sin(a), -0.20, math.cos(a)])
                u2, f2 = napr(-1, 3, 9), napr(-1, 14, 1)
                u, f = smes(u1, u2, op, (-1, -0.2, -0.1)), smes(f1, f2, op, (-1, -0.45, 0.0))
                a2 = math.radians(14 + 30 * mah)
                fi, ba = smes([-math.sin(a2), -0.05, math.cos(a2)], [0.05, -0.22, -1], op, (-1, -0.4, 0)), smes([0, 1.0, 0.0], [-0.80, -0.60, 0], op, (-0.3, 0.3, 1))
                ps = [("open1", 1 - op), ("relax", op)]
            else:
                th = 26 * sw - 12
                u1, f1 = napr(1, th, 15), napr(1, th + 96, -20)
                u2, f2 = napr(1, 2, 9), napr(1, 12, 1)
                u, f = un(u1 * (1 - b) + u2 * b), smes(f1, f2, b)
                fi, ba = smes(f1, [-0.05, -0.22, -1], b), smes([0.80, -0.1, 0.55], [0.80, -0.60, 0], b)
                ps = [("kulak", 1 - b), ("relax", b)]
            E3 = S3 + u * LU
            W3 = E3 + f * LF
            R = Ruka10(v, "vadim", S3, E3, W3, ps, fi, ba, left=sd > 0, k=1.0, kist_=kh, r=r, dark=0.40 if sd > 0 else 0.0, sc=sc, rim=rim, warm=warm)
            s.ruki.append(R)
            x, y = sd * (20.3 * m["w"] + 0.9 - ru), 6.7 + ru
            s.shov.append(proyma(s.M, sc, x, y, ru, sd, "vadim")[:2] if u[2] < -0.35 else podnyata(s.M, sc, x, y, ru, sd, u))

    def draw(s, c):
        q = TKAN["vadim"]
        p = Pero(c, s.sc)
        w, ty = MK["vadim"]["w"], s.P["ty"]
        c.saveLayer(None, None)  # брюки: таз, обе ноги и общая тень от пиджака
        c.save(), c.concat(s.M)
        z = path([(-12.6 * w, ty - 9), (12.6 * w, ty - 9), (12.8 * w, ty + 4), (6.0 * w, ty + 10.0), (0.3, ty + 13.4), (-6.0 * w, ty + 10.0), (-12.8 * w, ty + 4)])
        p.P([-13 * w, 0, 13 * w, 0, [q["mid"], q["shade"], mixc(q["shade"], q["deep"], 0.5), q["deep"]]], z)
        c.restore()
        for g in sorted(s.nogi, key=lambda g: -g.dep):
            g.draw(c)
        c.save(), c.concat(s.M)
        c.drawPath(path([(-24, ty - 10), (24, ty - 10), (24, ty + 3.6), (5, ty + 6.4), (-24, ty + 3.6)]), skia.Paint(AntiAlias=True, Color=argb(q["deep"], 0.62), BlendMode=skia.BlendMode.kSrcATop, MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 0.9)))
        c.restore(), c.restore()
        c.save()
        c.concat(s.M)
        pero.play(c, pero.ask("vadim", round(s.sc, 2), s.P))
        c.restore()
        for R, (rez, nit) in zip(s.ruki, s.shov):
            R.draw(c, rez, nit)

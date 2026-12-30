"""Тяжёлый стакан для виски (проба 1). Прежний (u01.Stakan) висел над столом: под ним стояла его копия вниз головой, а сбоку оторванный оранжевый круг.
Здесь: тёмный след вплотную к дну, толстое дно, грани по низу, стекло у краёв преломляет то, что за ним, лёд прозрачный и лежит вразнобой. Лампы клуба — tsvet(t) → (слева, справа, где бежит блик −1…1)."""
import math
import numpy as np, cv2, skia
import go, u01 as U1
from u01 import *
from u01 import krug, obol, krugP, put_

DN = 0.0215  # толщина дна
NG = 14  # граней
GZ0, GZ1 = 0.0050, 0.0500  # грани: от дна до этой высоты
LUCHI = [lambda t: ("ffd9a8", "b48cff", None)]


def _miks(a, b, k):
    A, B = [int(a[i : i + 2], 16) for i in (0, 2, 4)], [int(b[i : i + 2], 16) for i in (0, 2, 4)]
    return "%02x%02x%02x" % tuple(int(x + (y - x) * k + 0.5) for x, y in zip(A, B))


class Stakan14(U1.Stakan):
    led = 0  # разный лёд в разных стаканах

    def svoy(s, comp, mk, W_, H_, jit, sj, MT, FL_, k, full):
        w, M, t = cam(s.v), s.M, s.t
        Ce = M[:3, 3]
        stol = ZT + getattr(s, "pod", 0.0)  # на чём стоит: стол или подставка
        Mf = T_(Ce[0], Ce[1], stol)
        bylo = comp.copy()
        vz = w.E - Ce
        fr = math.atan2(vz[1], vz[0])
        T0, a, _ = krug(w, M, GR[0], GR[2])
        T1 = krug(w, M, GR[0] - 0.0024, GR[2])[0]
        D0 = krug(w, M, GR[1] - 0.0012, 0.0)[0]
        D00 = krug(w, M, GR[1], 0.0030)[0]
        D1 = krug(w, M, rad(DN) - 0.0026, DN)[0]
        au = np.linspace(0, 2 * pi, 72, endpoint=False)
        zu = s.ur(rad(UR) * np.cos(au), rad(UR) * np.sin(au))
        S1, S2 = krug(w, M, rad(zu) - 0.0026, zu)[0], krug(w, M, rad(zu) - 0.0026, zu - 0.0024)[0]
        body, voda, dno = obol(T0, D00, D0), obol(S1, D1), obol(D1, D00, D0)
        per = np.cos(a - fr) > 0
        X0, X1 = float(T0[:, 0].min()), float(T0[:, 0].max())
        Y0, Y1 = float(T0[:, 1].min()), float(D0[:, 1].max())
        U = (X1 - X0) / 100.0
        ys = float(S1[:, 1].mean())
        i0, i1, j0, j1 = [int(q * k) for q in (X0 - 60 * U, X1 + 60 * U, Y0 - 4 * U, Y1 + 3 * U)]
        i0, j0, i1, j1 = max(i0, 0), max(j0, 0), min(i1, W_), min(j1, H_)
        if i1 - i0 < 4 or j1 - j0 < 4:
            return
        cl, cp, blik = LUCHI[0](t)
        g_, comp[..., 3] = comp[..., 3].copy(), 255

        def holst():
            sf_ = skia.Surface(comp, colorType=skia.kBGRA_8888_ColorType)
            c_ = sf_.getCanvas()
            c_.scale(k, k)
            return sf_, c_

        def duga(P, m, col, al, w_, blur=None):
            i = np.flatnonzero(m)
            if not len(i):
                return
            r = np.flatnonzero(np.diff(i) > 1)
            if len(r):
                i = np.r_[i[r[0] + 1 :], i[: r[0] + 1]]
            c.drawPath(put_(P[i]), pt(col, al, w=w_, blur=blur))

        # ---- след на столе: вплотную к дну, чуть вправо от света; ниже стакана — короткий мягкий отсвет в лаке
        sf, c = holst()
        c.save()
        if s.stol:
            c.clipPath(krugP(krug(w, T_(s.stol[0], s.stol[1], ZT), s.stol[2], 0.0)[0]), True)
        c.drawPath(krugP(krug(w, Mf, 0.0480, 0.0, dx=0.013, dy=0.005)[0]), pt("050208", 0.46, blur=4.6 * U))
        c.drawPath(krugP(krug(w, Mf, 0.0425, 0.0, dx=0.002, dy=0.001)[0]), pt("030106", 0.72, blur=1.5 * U))
        N0 = krug(w, M, GR[1], 0.0, zerk=True)[0]
        N1 = krug(w, M, GR[1] + 0.001, 0.050, zerk=True)[0]
        yb, yn = float(D0[:, 1].max()), float(N1[:, 1].max())
        c.save(), c.clipPath(body, skia.ClipOp.kDifference, True)
        c.drawPath(obol(N0, N1), skia.Paint(AntiAlias=True, MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 2.6 * U), Shader=lin(0, yb, 0, yn, [go_c("c8742c", 0.26), go_c("8c4420", 0.10), go_c("8c4420", 0.0)], [0, 0.45, 1])))
        c.restore(), c.restore()
        sf.flushAndSubmit()

        # ---- фон сквозь стекло: в середине почти прямо, у краёв сжат; напиток переворачивает
        kus = np.ascontiguousarray(comp[j0:j1, i0:i1, :3])
        h_ = kus.shape[1]
        cx, hw = (X0 + X1) / 2 * k - i0, (X1 - X0) / 2 * k
        yy, xx = np.mgrid[0 : j1 - j0, 0 : i1 - i0].astype("f4")
        u = (xx - cx) / hw
        pr = cv2.remap(cv2.GaussianBlur(kus, (0, 0), max(0.5, 0.7 * U * k)), cx + hw * (u * 1.03 + 0.34 * np.sign(u) * np.abs(u) ** 6), yy, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE).astype("f4")
        kr_ = np.clip(np.abs(u), 0, 1)[..., None]
        pr = pr * (0.90 - 0.34 * kr_**5) + np.array([[[12, 7, 9]]], "f4")
        im1 = np.zeros((H_, W_, 4), "u1")
        im1[j0:j1, i0:i1, :3] = np.clip(pr, 0, 255)
        im1[..., 3] = 255
        fon = cv2.remap(cv2.GaussianBlur(kus[:, ::-1].copy(), (0, 0), max(0.6, 2.4 * U * k)), h_ - 1 - (cx + (xx - cx) * -1.5), yy, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE).astype("f4")
        L_ = (fon @ np.array([0.11, 0.55, 0.34], "f4"))[..., None] / 255.0
        uu = np.clip(u, -1, 1)[..., None]
        q = np.clip((yy / k + j0 / k - ys) / max(float(D1[:, 1].max()) - ys, 1), -0.2, 1.1)[..., None]
        tem, sre, sve = np.array([[[8, 26, 82]]], "f4"), np.array([[[18, 84, 196]]], "f4"), np.array([[[96, 188, 255]]], "f4")
        am = tem + (sre - tem) * np.clip(1.08 - np.abs(uu) ** 2.6 - 0.22 * np.clip(q, 0, 1), 0, 1)
        am = am * (0.72 + 1.0 * L_) + 30 * L_
        w1 = np.exp(-(((uu - 0.34) / 0.36) ** 2) - (((q - 0.74) / 0.30) ** 2))
        w2 = 0.34 * np.exp(-(((uu + 0.52) / 0.18) ** 2) - (((q - 0.40) / 0.50) ** 2))
        am = am + (sve - am) * np.clip(0.74 * w1 + w2, 0, 0.84)
        im2 = np.zeros((H_, W_, 4), "u1")
        im2[j0:j1, i0:i1, :3] = np.clip(am, 0, 255)
        im2[..., 3] = 255
        I1, I2 = [skia.Image.fromarray(q_, colorType=skia.kBGRA_8888_ColorType) for q_ in (im1, im2)]
        sf, c = holst()

        def kart(I, al=1.0):
            c.save(), c.scale(1 / k, 1 / k), c.drawImage(I, 0, 0, skia.SamplingOptions(), skia.Paint(Alphaf=al)), c.restore()

        c.save(), c.clipPath(body, True), kart(I1), c.restore()
        # дальний край и дальняя стенка
        c.drawPath(obol(T0), pt("ffffff", 0.05))
        duga(T1, ~per, "f4eeff", 0.40, 0.9 * U, 0.3 * U), duga(T0, ~per, _miks(cl, "ffffff", 0.3), 0.55, 0.8 * U)

        # ---- толстое дно: прозрачное, в нём собрался цвет напитка
        yd0, yd1 = float(D1[:, 1].min()), float(D0[:, 1].max())
        c.save(), c.clipPath(dno, True)
        c.drawPath(dno, pt(sh=lin(0, yd0, 0, yd1, ["7c3a10", "d48430", "4a1e0c", "a45a20", "1c0c0c"], [0, 0.34, 0.62, 0.86, 1])))
        c.drawPath(ell((X0 + X1) / 2 + 15 * U, yd0 + 0.60 * (yd1 - yd0), 20 * U, 3.4 * U), pt("ffd890", 0.85, blur=2.0 * U))
        c.drawPath(ell((X0 + X1) / 2 - 22 * U, yd0 + 0.72 * (yd1 - yd0), 10 * U, 2.2 * U), pt("ffb458", 0.60, blur=1.6 * U))
        for q_, r_, col, al, w_ in ((0.62, 0.90, "ffd08c", 0.55, 1.0), (0.34, 0.95, "2a0e0a", 0.60, 1.6), (0.16, 0.96, "ffcf98", 0.40, 0.9)):
            duga(krug(w, M, rad(DN * q_) * r_, DN * q_)[0], per, col, al, w_ * U, 0.35 * U)
        c.restore()

        # ---- напиток
        c.save(), c.clipPath(voda, True), kart(I2), c.restore()

        # ---- лёд: три куска разного размера, прозрачные, кромки светлые
        nab = [((-0.0135, -0.010, UR - 0.0035, 18, 21, -9, 0.0230), (0.0155, 0.009, UR - 0.0085, 67, -27, 12, 0.0205), (-0.004, 0.019, UR - 0.0045, 41, 38, 25, 0.0135)),
               ((0.0125, -0.011, UR - 0.0050, 52, -18, 16, 0.0225), (-0.0150, 0.006, UR - 0.0025, 8, 33, -14, 0.0215), (0.006, 0.020, UR - 0.0100, 77, 12, 30, 0.0140))][s.led]
        pv = 0.55 * U1.ogib(t) * (U1.FAZA(t) - U1.FAZA(0.05)) + 0.10 * math.sin(0.8 * t)
        cs_, sn_ = cos(pv), sin(pv)
        dal = lambda q: (q[0] * cs_ - q[1] * sn_) * vz[0] + (q[0] * sn_ + q[1] * cs_) * vz[1]
        kub = obol(T1, D1)
        for i, (x, y, z, az, na, na2, r) in enumerate(sorted(nab, key=dal)):
            x, y = x * cs_ - y * sn_ - 0.016 * s.uk[0], x * sn_ + y * cs_ - 0.016 * s.uk[1]
            Ml = M @ T_(x, y, z - UR + s.ur(x, y) + 0.0008 * sin(3 * t + 2 * i)) @ R_("z", az + math.degrees(pv)) @ R_("x", na + 60 * s.uk[1]) @ R_("y", na2)
            r = r / 2
            gr = []
            for ax in (0, 1, 2):
                for sg in (-1, 1):
                    n_ = np.zeros(3)
                    n_[ax] = sg
                    nw = Ml[:3, :3] @ n_
                    b1, b2 = [q_ for q_ in (0, 1, 2) if q_ != ax]
                    Q = []
                    for th in np.linspace(0, 2 * pi, 44, endpoint=False):
                        c1, s1 = cos(th), sin(th)
                        l_ = (abs(c1) ** 4.4 + abs(s1) ** 4.4) ** (-1 / 4.4)
                        p = n_ * r
                        p[b1], p[b2] = r * 0.96 * l_ * c1, r * 0.96 * l_ * s1 * (1 + 0.07 * sin(2.3 * i + ax))
                        Q.append((Ml @ np.r_[p, 1])[:3])
                    Q = np.array(Q)
                    cc = (Q - w.E) @ w.R.T
                    gr.append((bool(nw @ (w.E - (Ml @ np.r_[n_ * r, 1])[:3]) > 0), nw, np.stack([w.W / 2 + w.F * cc[:, 0] / cc[:, 2], w.H / 2 - w.F * cc[:, 1] / cc[:, 2]], 1)))
            c.save(), c.clipPath(kub, True)
            ves = obol(*[Q for _, _, Q in gr])
            c.drawPath(ves, pt("e4ecff", 0.16)), c.drawPath(ves, pt("ffffff", 0.30, w=0.7 * U, blur=0.25 * U))
            for vid, nw, Q in sorted(gr, key=lambda q_: q_[0]):
                if not vid:
                    c.drawPath(krugP(Q), pt("ffffff", 0.16, w=0.5 * U, blur=0.3 * U))
                    continue
                verh, lev = nw[2] > 0.55, nw[0] < 0
                x0_, y0_, x1_, y1_ = Q[:, 0].min(), Q[:, 1].min(), Q[:, 0].max(), Q[:, 1].max()
                a1_, a2_ = (0.72, 0.30) if verh else (0.42, 0.12) if lev else (0.22, 0.05)
                kr1 = _miks(cl, "ffffff", 0.62) if verh or lev else _miks(cp, "ffffff", 0.45)
                c.drawPath(krugP(Q), skia.Paint(AntiAlias=True, Shader=lin(x0_, y0_, x1_, y1_, [go_c(kr1, a1_), go_c(kr1, a2_), go_c("ffffff", a1_ * 0.6)], [0, 0.6, 1])))
                m_ = Q.mean(0)
                c.drawPath(krugP(m_ + (Q - m_) * 0.60 + [0.8 * U, 0.8 * U]), pt("3a2030", 0.10 if verh else 0.14, blur=1.6 * U))
                c.drawPath(krugP(Q), pt("ffffff", 0.66 if verh else 0.34, w=0.55 * U))
            p0, p1 = gr[0][2].mean(0), gr[5][2].mean(0)  # трещинка внутри
            c.drawPath(put_(np.array([p0 + (p1 - p0) * 0.15, p0 + (p1 - p0) * 0.5 + [1.6 * U, -1.2 * U], p0 + (p1 - p0) * 0.9])), pt("ffffff", 0.32, w=0.5 * U, blur=0.3 * U))
            c.restore()
        nizh = skia.Op(voda, krugP(S1), skia.PathOp.kDifference_PathOp)
        c.save(), c.clipPath(nizh, True), kart(I2, 0.62), c.restore()
        c.save(), c.clipPath(krugP(S1), True)  # поверхность: в ней огни зала
        c.drawPath(krugP(S1), pt("ffb04c", 0.20))
        c.drawPath(ell((X0 + X1) / 2 + 20 * U, float(S1[:, 1].min()) + 3.2 * U, 20 * U, 2.4 * U), pt(cp, 0.60, blur=1.8 * U))
        c.drawPath(ell((X0 + X1) / 2 - 26 * U, float(S1[:, 1].mean()), 9 * U, 2.0 * U), pt(cl, 0.45, blur=1.6 * U))
        c.restore()
        duga(S2, per, "2c0e06", 0.60, 1.3 * U, 0.5 * U), duga(S1, per, "ffd694", 0.85, 0.8 * U, 0.2 * U), duga(S1, ~per, "ffc070", 0.40, 0.6 * U)

        # ---- грани по низу: светлая и тёмная стороны, сверху закруглены
        def tk(an, z):
            R_v = rad(z)
            q_ = w.R @ (Ce + M[:3, :3] @ np.array([R_v * cos(an), R_v * sin(an), z]) - w.E)
            return w.W / 2 + w.F * q_[0] / q_[2], w.H / 2 - w.F * q_[1] / q_[2]

        ug = math.atan2(-w.R[0][1], -w.R[0][0])  # свет слева по экрану
        c.save(), c.clipPath(body, True)
        for j in range(NG):
            a0_, a1_ = 2 * pi * j / NG + 0.12, 2 * pi * (j + 1) / NG + 0.12
            am_ = (a0_ + a1_) / 2
            vid = cos(am_ - fr)
            if vid < 0.02:
                continue
            P = [tk(a0_, z) for z in np.linspace(GZ0, GZ1 - 0.006, 6)] + [tk(a0_ + (a1_ - a0_) * f_, GZ1 - 0.006 + 0.006 * math.sin(pi * f_)) for f_ in np.linspace(0, 1, 9)] + [tk(a1_, z) for z in np.linspace(GZ1 - 0.006, GZ0, 6)]
            P = np.array(P)
            sv = cos(am_ - ug)
            xl, xr = P[:, 0].min(), P[:, 0].max()
            pl_ = min(1.0, 2.2 * vid)
            c1, c2 = (cl, 0.30 * max(sv, 0) + 0.05), (cp, 0.24 * max(-sv, 0) + 0.05)
            c.drawPath(krugP(P), skia.Paint(AntiAlias=True, Shader=lin(xl, 0, xr, 0, [go_c(_miks(c1[0], "ffffff", 0.35), c1[1] * pl_), go_c("120610", 0.20 * pl_), go_c(_miks(c2[0], "ffffff", 0.25), c2[1] * pl_)], [0, 0.55, 1])))
            c.drawPath(put_(P[:15]), pt("fff0dc", 0.34 * pl_, w=0.55 * U)), c.drawPath(put_(P[:6] + [0.6 * U, 0]), pt("14060c", 0.30 * pl_, w=0.6 * U, blur=0.2 * U))
        # края стакана: тёмная толщина и цвет ламп
        for s_, col in ((-1, cl), (1, cp)):
            A = [krug(w, M, rad(z), z)[0] for z in (0.004, 0.030, 0.060, GR[2])]
            K_ = np.array([q_[(s_ * q_[:, 0]).argmax()] for q_ in A])
            c.drawPath(put_(K_ - [s_ * 2.0 * U, 0]), pt("0c0410", 0.50, w=2.6 * U, blur=1.1 * U)), c.drawPath(put_(K_ - [s_ * 0.55 * U, 0]), pt(col, 0.62, w=0.8 * U, blur=0.2 * U))

        def polosa(f0, f1, z0, z1, col, al):
            g = lambda f_, z: tk(fr + math.asin(np.clip(f_, -0.98, 0.98)) * (1 if (cos(fr) * w.R[0][1] - sin(fr) * w.R[0][0] > 0) else -1), z)
            Z_ = np.linspace(z0, z1, 12)
            P = np.array([g(f0, z) for z in Z_] + [g(f1, z) for z in Z_[::-1]])
            c.drawPath(krugP(P), skia.Paint(AntiAlias=True, MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 0.5 * U), Shader=lin(0, P[:, 1].min(), 0, P[:, 1].max(), [go_c(col, al), go_c(col, al * 0.75), go_c(col, 0.0)], [0, 0.55, 1])))

        polosa(-0.74, -0.56, 0.040, 0.0885, _miks(cl, "ffffff", 0.45), 0.52), polosa(-0.50, -0.455, 0.046, 0.0885, "ffffff", 0.34), polosa(0.76, 0.85, 0.034, 0.0885, _miks(cp, "ffffff", 0.25), 0.55)
        if blik is not None and abs(blik) < 0.95:
            polosa(blik - 0.05, blik + 0.05, 0.030, 0.0900, _miks(cp, "ffffff", 0.55), 0.55 * (1 - abs(blik)))
        c.restore()
        # ---- край: стекло толстое, свет только там, где на него попадает лампа
        kol = skia.Op(krugP(T0), krugP(T1), skia.PathOp.kDifference_PathOp)
        c.drawPath(kol, skia.Paint(AntiAlias=True, Shader=lin(X0, 0, X1, 0, [go_c(_miks(cl, "ffffff", 0.4), 0.85), go_c("cfc4dc", 0.30), go_c(_miks(cp, "ffffff", 0.3), 0.80)], [0, 0.5, 1])))
        duga(T0, per & (np.cos(a - ug) > 0.35), "ffffff", 0.95, 0.95 * U, 0.15 * U), duga(T0, per & (np.cos(a - ug) < -0.45), _miks(cp, "ffffff", 0.5), 0.80, 0.8 * U, 0.15 * U), duga(T0, per, "f4ecff", 0.34, 0.6 * U)
        duga(D00, per, _miks(cl, "ffffff", 0.2), 0.40, 0.7 * U, 0.3 * U), duga(D0, per, "120608", 0.75, 1.1 * U, 0.3 * U)
        sf.flushAndSubmit()
        comp[..., 3] = g_
        zak = np.zeros((H_, W_), bool)
        if s.pal is not None:
            cf = go.go4.clipmask([(0, 0), (w.W, 0), (w.W, w.H), (0, w.H)], 0, 0, W_, H_, k)
            _, mid = go.go4.one(s.pal, W_, H_, jit, sj, MT, FL_, "пал", s.S, full, 0, k, cm=cf, lut=np.zeros(len(go.MATS) + 1, "u1"))
            zak = mid > 0
        if mk is not None:
            zak = zak | (mk < 2)
        comp[zak] = bylo[zak]


def go_c(h, a):
    return C(h, float(np.clip(a, 0, 1)))

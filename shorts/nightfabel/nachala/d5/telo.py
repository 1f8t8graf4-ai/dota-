"""Тело к головам из lica.py: костюм по грудь и ладони, прижатые к стеклу. Как и лица, форма объёмная, а свет, тени и складки нарисованы.

Ноль — между глаз, метры, грудью в −y. Рисунок костюма — вид спереди в миллиметрах: x вправо, y вниз.
"""
import lica as L
from lica import *
import figura as F

NECKM = mat2("ffffff", "ffffff", "ffffff", "2a1024", "ffffff", "ffffff", emit=1, tex=1, line=0.45, hiw=0)
SUITM = mat2("ffffff", "ffffff", "ffffff", "070a1c", "ffffff", "ffffff", emit=1, tex=1, line=0.5, hiw=0, cut=1)
PALMM = mat2("ffffff", "ffffff", "ffffff", "4a1a30", "ffffff", "ffffff", emit=1, tex=1, line=0.72, hiw=0)

SW, ST, SB = 262.0, -64.0, 560.0  # лист костюма: полуширина, верх, низ (мм)
KS_ = 3.0

NAVY = dict(lt="4a628f", md="2b3d66", dk="17223f", deep="0b1126", edge="86a3da", rim="ff4a42", shirt=("d3dcee", "9fb0d2", "6b7ba6"), tie=("e2545c", "b22f3e", "6b1830"), neck=("cf8f70", "8b485a", "5e2c48"))


def suitart(p):
    """Воротник, галстук, лацканы, плечи. Прозрачно там, где шея и фон."""

    def f(c):
        c.translate(SW, -ST)
        A, B, D = p["lt"], p["md"], p["dk"]
        # плечи и корпус
        body = kit.curve([(-66, 116), (-92, 134), (-138, 154), (-186, 172), (-222, 196), (-243, 236), (-250, 300)])
        for z in ((-250, 600), (250, 600)):
            body.lineTo(*z)
        q = kit.curve([(250, 300), (243, 236), (222, 196), (186, 172), (138, 154), (92, 134), (66, 116)])
        body.addPath(q, 0, 0, skia.Path.AddPathMode.kExtend_AddPathMode)
        body.lineTo(0, 150)
        body.close()
        c.save()
        c.clipPath(body, doAntiAlias=True)
        c.drawRect(skia.Rect.MakeLTRB(-SW, ST, SW, SB), pt(sh=lin(-230, 0, 220, 0, [A, B, cmix(B, D, 0.6), D], [0, 0.30, 0.62, 1])))
        c.drawPath(kit.curve([(60, 100), (110, 150), (150, 200), (128, 300), (150, 420), (140, 600), (400, 600), (400, 60)], True), pt(p["deep"], 0.55))
        c.drawPath(kit.curve([(-262, 250), (-205, 262), (-176, 320), (-186, 430), (-170, 600), (-300, 600)], True), pt(p["dk"], 0.45))
        # свет по плечам
        c.drawPath(L.taper([(-240, 246), (-220, 199), (-184, 175), (-136, 157), (-94, 138)], [1, 5, 6, 5, 2]), pt(p["edge"], 0.85))
        c.drawPath(L.taper([(100, 140), (140, 158), (188, 176), (224, 201), (244, 250)], [1, 4, 6, 7, 3]), pt(p["rim"], 0.85))
        for a, w in (([(-196, 186), (-168, 206), (-158, 238)], 2.2), ([(-150, 168), (-142, 190), (-146, 214)], 1.8), ([(176, 186), (160, 206), (156, 236)], 2.0)):  # складки у плеча
            L.stroke(c, a, [0.3, w, 0.3], p["deep"], 0.7)
        # рубашка
        V = poly([(-76, 104), (76, 104), (62, 190), (26, 330), (0, 420), (-26, 330), (-62, 190)])
        a, b, d = p["shirt"]
        c.drawPath(V, pt(sh=lin(-60, 0, 60, 0, [a, a, b, d], [0, 0.3, 0.62, 1])))
        c.save()
        c.clipPath(V, doAntiAlias=True)
        c.drawPath(kit.curve([(14, 176), (24, 230), (20, 330), (10, 420), (90, 420), (90, 176)], True), pt(d, 0.75))
        c.drawPath(poly([(-60, 178), (-40, 192), (-14, 168), (14, 168), (40, 192), (60, 178), (60, 206), (36, 214), (12, 186), (-10, 186), (-38, 216), (-60, 204)]), pt(d, 0.62))  # тень воротника
        for q in ([(-34, 226), (-26, 262), (-22, 300)], [(-44, 214), (-38, 240), (-34, 262)]):
            L.stroke(c, q, [0.3, 1.8, 0.3], d, 0.8)
        c.restore()
        # галстук
        a, b, d = p["tie"]
        T = poly([(-10, 176), (10, 176), (25, 330), (0, 420), (-25, 330)])
        c.drawPath(T, pt(sh=lin(-22, 0, 22, 0, [a, b, d], [0, 0.45, 1])))
        c.save()
        c.clipPath(T, doAntiAlias=True)
        for i in range(8):
            y = 178 + i * 34
            c.drawPath(poly([(-40, y + 26), (40, y - 14), (40, y - 6), (-40, y + 34)]), pt(d, 0.45))
        c.drawPath(kit.curve([(-14, 170), (-6, 188), (12, 184), (14, 170)], True), pt("3a0c20", 0.8))
        c.drawPath(kit.curve([(3, 178), (10, 240), (12, 330), (4, 420), (60, 420), (60, 178)], True), pt(d, 0.55))
        c.restore()
        # лацканы
        for s in (-1, 1):
            e = lambda P: [(s * x, y) for x, y in P]
            P = e([(72, 112), (92, 138), (122, 208), (98, 226), (131, 242), (70, 380), (18, 520), (0, 560), (0, 430), (28, 330), (62, 196)])
            c.drawPath(poly([(x + s * 2.5, y + 5) for x, y in P]), pt(p["deep"], 0.75))
            q = poly(P)
            c.drawPath(q, pt(sh=lin(-120, 0, -20, 0, [cmix(A, p["edge"], 0.12), B]) if s < 0 else lin(20, 0, 120, 0, [cmix(B, D, 0.35), D])))
            c.save()
            c.clipPath(q, doAntiAlias=True)
            c.drawPath(kit.curve(e([(66, 108), (70, 160), (58, 220), (30, 330), (8, 450), (-20, 450), (-20, 100)]), True), pt(p["deep"], 0.42))
            c.restore()
            c.drawPath(kit.curve(e([(72, 112), (92, 138), (122, 208)])), pt(p["edge"], 0.85 if s < 0 else 0.42, 1.9))
            for a_, b_ in (((122, 208), (98, 226)), ((98, 226), (131, 242)), ((131, 242), (70, 380))):
                c.drawLine(s * a_[0], a_[1], s * b_[0], b_[1], pt(p["edge"], 0.85 if s < 0 else 0.42, 1.9))
        c.restore()
        for q in ([(-66, 116), (-92, 134), (-138, 154), (-186, 172), (-222, 196), (-243, 236), (-250, 300)], [(250, 300), (243, 236), (222, 196), (186, 172), (138, 154), (92, 134), (66, 116)]):
            c.drawPath(kit.curve(q), pt("070a1c", 0.9, 2.2))
        a, b, d = p["tie"]
        N = kit.curve([(-17, 146), (-8, 142), (8, 142), (17, 146), (15, 160), (10, 177), (0, 179.5), (-10, 177), (-15, 160)], True)
        c.drawPath(N, pt(sh=lin(-15, 0, 15, 0, [a, b, d], [0, 0.4, 1])))
        with L.Clip(c, N):
            c.drawPath(poly([(4, 138), (6, 158), (3, 182), (30, 182), (30, 138)]), pt(d, 0.60))
            c.drawPath(kit.curve([(-20, 140), (0, 147), (20, 140), (20, 130), (-20, 130)], True), pt("3a0c20", 0.6))
        L.stroke(c, [(-8, 149), (-7, 161), (-4, 174)], [0.3, 1.8, 0.3], "ffb8a8", 0.6)
        c.drawPath(N, pt("2a0a1c", 0.9, 1.6))
        # воротник: два крыла
        a, b, d = p["shirt"]
        for s in (-1, 1):
            e = lambda P: [(s * x, y) for x, y in P]
            P = e([(64, 100), (58, 116), (34, 134), (8, 146), (24, 160), (46, 194), (76, 146), (78, 118)])
            c.drawPath(poly([(x + 2, y + 5) for x, y in P]), pt("2a3458", 0.55))
            q = poly(P)
            c.drawPath(q, pt(sh=lin(-80, 0, 0, 0, ["f1f5fc", a]) if s < 0 else lin(0, 0, 80, 0, [b, d])))
            c.save()
            c.clipPath(q, doAntiAlias=True)
            c.drawPath(kit.curve(e([(66, 98), (58, 121), (34, 140), (4, 152), (4, 90), (60, 80)]), True), pt(d, 0.70))
            c.restore()
            c.drawPath(q, pt("26305a", 0.85, 1.5))
            if s < 0:
                c.drawPath(kit.curve(e([(74, 148), (46, 190)])), pt("ffffff", 0.9, 1.6))
            else:
                c.drawPath(kit.curve(e([(76, 120), (74, 146), (47, 190)])), pt(p["rim"], 0.8, 2.0))

    return f


def neckart(p):
    def f(c):
        c.translate(90, 0)
        a, b, d = p["neck"]
        c.drawRect(skia.Rect.MakeLTRB(-90, 0, 90, 150), pt(sh=lin(-60, 0, 60, 0, [a, cmix(a, b, 0.45), b, d], [0, 0.35, 0.7, 1])))
        # тень подбородка с чётким краем
        c.drawPath(kit.curve([(-90, -10), (-60, 34), (-42, 50), (-14, 62), (16, 64), (36, 74), (44, 110), (52, 150), (120, 150), (120, -10)], True), pt(d, 0.92))
        for q in ([(-20, 64), (-10, 92), (-3, 112)], [(26, 70), (15, 96), (6, 114)]):  # жилы на шее
            L.stroke(c, q, [0.3, 2.0, 0.3], "3f1a34", 0.6)
        c.drawPath(kit.curve([(44, -10), (47, 40), (52, 90), (56, 150), (90, 150), (90, -10)], True), pt(p["rim"], 0.75))

    return f


_B = {}


def bust(tx, who="vadim"):
    k = ("bust", who)
    if k in _B:
        return _B[k]
    n = 72
    g = Geo()
    A = np.linspace(-pi, pi, n)  # спереди — середина листа
    ring = lambda z, w, d, y0, p: np.stack([w * np.sign(np.sin(A)) * np.abs(np.sin(A)) ** (2 / p), y0 - d * np.sign(np.cos(A)) * np.abs(np.cos(A)) ** (2 / p), np.full(n, z)], 1)
    from scipy.interpolate import PchipInterpolator

    def skin_(R, m, name, x0, y0, z0, z1, k_=30):
        R = np.array(R, "f8")
        z = np.linspace(z0, z1, k_)
        f = PchipInterpolator(-R[:, 0], R[:, 1:])(-z)
        V = np.concatenate([ring(zz, *q) for zz, q in zip(z, f)])
        T = L.cells(n, k_)
        X0, Y0, K, w, h = tx.r[name]
        U = np.stack([X0 + np.clip((V[:, 0] * 1000 - x0) * K, 1, w * K - 1), Y0 + np.clip((-V[:, 2] * 1000 - y0) * K, 1, h * K - 1)], 1)
        fr_ = V[:, 1][T].mean(1) < 0.06
        g.add(V, T[fr_], m, nrm(V, T), U)

    g.o = 5
    skin_([(-0.050, 0.050, 0.050, 0.034, 2), (-0.110, 0.0535, 0.054, 0.028, 2), (-0.160, 0.060, 0.058, 0.026, 2), (-0.210, 0.070, 0.062, 0.024, 2)], NECKM, f"{who}:neck", -90, 50, -0.052, -0.200, 16)
    g.o = 6
    skin_([(-0.062, 0.076, 0.060, 0.030, 2), (-0.104, 0.084, 0.066, 0.028, 2), (-0.130, 0.110, 0.074, 0.028, 2.1), (-0.160, 0.185, 0.086, 0.030, 2.2), (-0.200, 0.246, 0.102, 0.032, 2.3), (-0.260, 0.262, 0.116, 0.032, 2.4), (-0.340, 0.262, 0.126, 0.028, 2.5), (-0.560, 0.258, 0.128, 0.022, 2.6)], SUITM, f"{who}:suit", -SW, ST, -0.066, -0.556, 44)
    _B[k] = g.done()
    return _B[k]


# ------------------------------------------------------------ ладони
KP = 6.0  # точек на миллиметр
FING = ["thumb", "index", "middle", "ring", "little"]


def _hand(pose, cell=1.3):
    """Сетка кисти, прорежённая: (точки мм, грани, суставы мм)."""
    k = ("hand", pose, cell)
    if k in _B:
        return _B[k]
    import hands as Hn

    v, t, G, j, _ = Hn.load(pose)
    v = v * 1000
    q = np.floor(v / cell).astype("i8")
    _, i, inv = np.unique(q @ [1, 100003, 100003 * 100003], return_index=True, return_inverse=True)
    inv = inv.ravel()
    m = np.bincount(inv)
    V = np.stack([np.bincount(inv, v[:, a]) / m for a in range(3)], 1)
    T = inv[t]
    T = T[(T[:, 0] != T[:, 1]) & (T[:, 1] != T[:, 2]) & (T[:, 0] != T[:, 2])]
    _B[k] = V, T, j * 1000
    return _B[k]


def _box(pose):
    V, _, _ = _hand(pose)
    return V[:, 0].min() - 7, V[:, 0].max() + 7, max(-34.0, V[:, 1].min()), V[:, 1].max() + 7


def palmart(p, s, pose):
    """Ладонь к зрителю. s = 1 — правая рука человека (на картинке слева, большой палец к середине)."""
    x0, x1, y0, y1 = _box(pose)
    w, h = x1 - x0, y1 - y0
    ux = (lambda x: x1 - np.asarray(x)) if s > 0 else (lambda x: np.asarray(x) - x0)  # на листе, мм
    uy = lambda y: y1 - np.asarray(y)

    def f(c):
        V, T, J = _hand(pose)
        W_, H_ = int(w * KP), int(h * KP)
        P = np.stack([ux(V[:, 0]), uy(V[:, 1])], 1) * KP
        big = np.zeros((H_, W_), "u1")
        for q in np.round(P[T] * 16).astype("i4"):
            cv2.fillConvexPoly(big, q, 255, cv2.LINE_8, 4)
        M = cv2.GaussianBlur(big, (0, 0), 1.6).astype("f4") / 255
        sh = lambda dx, dy: cv2.warpAffine(M, np.float32([[1, 0, dx * KP], [0, 1, dy * KP]]), (W_, H_))
        crisp = lambda m, b=0.5, z=1.2: np.clip((m - b) * 5 * z + 0.5, 0, 1)

        def img(col, a):
            q = np.dstack([np.full((H_, W_), int(col[i : i + 2], 16), "u1") for i in (0, 2, 4)] + [np.clip(a * 255, 0, 255).astype("u1")])
            c.drawImageRect(skia.Image.fromarray(np.ascontiguousarray(q), colorType=skia.kRGBA_8888_ColorType), skia.Rect.MakeWH(w, h), skia.SamplingOptions(skia.FilterMode.kLinear))

        b = p["base"]
        dark = s < 0
        c.drawRect(skia.Rect.MakeWH(w, h), pt(sh=lin(0, 0, w, 0, [b[0], b[1], b[2]] if not dark else [b[1], b[2], b[3]], [0, 0.45, 1])))
        c.drawRect(skia.Rect.MakeWH(w, h), pt(sh=lin(0, h * 0.45, 0, h, [C(p["low"], 0.0), C(p["low"], 0.42)])))
        m = lambda x, y: (float(ux(x)), float(uy(y)))
        JJ = {k: [m(*J[i, a, 0][:2]) for a in range(3)] + [m(*J[i, 2, 1][:2])] for i, k in enumerate(FING)}
        # впадина ладони не касается стекла: там темнее
        c.drawPath(kit.curve([m(*q) for q in ((-34, 62), (-14, 66), (10, 60), (27, 48), (20, 30), (8, 10), (-6, 2), (-14, 22), (-24, 40))], True), pt(p["half"], 0.62))
        c.drawPath(kit.curve([m(*q) for q in ((-24, 56), (-8, 57), (9, 50), (14, 36), (5, 18), (-4, 14), (-9, 32), (-16, 44))], True), pt(p["shade"], 0.42))
        # места, прижатые к стеклу: бледные, вокруг прилившая кровь
        def pad(x, y, a_, b_, ang, k):
            c.save()
            c.translate(*((x, y)))
            c.rotate(ang)
            c.drawPath(ell(0, 0, a_ * 1.22, b_ * 1.16), pt("c9605a", 0.30 * k))
            c.drawPath(ell(0, 0, a_, b_), pt("fff0d8", 0.78 * k))
            c.restore()

        for i, k in enumerate(FING):
            q = JJ[k]
            for a_, (u0, r1, r2, kk) in ((2, (0.56, 5.6, 9.0, 1.0)), (1, (0.52, 4.6, 7.4, 0.42)), (0, (0.60, 5.2, 9.5, 0.36))):
                if k == "thumb" and a_ == 0:
                    continue
                A_, B_ = np.array(q[a_]), np.array(q[a_ + 1])
                P_ = A_ + (B_ - A_) * u0
                d = B_ - A_
                pad(P_[0], P_[1], r1 * (1.15 if k == "thumb" else 0.9 if k == "little" else 1.0), r2 * (0.8 if k == "little" else 1.0), math.degrees(math.atan2(d[1], d[0])) + 90, kk)
        for x, y, a_, b_, g_, kk in ((-27, 71, 9.5, 5.6, 8, 0.52), (-10, 75, 9.5, 5.6, 0, 0.55), (6, 73, 9.5, 5.6, -6, 0.52), (21, 66, 8.5, 6, -16, 0.50), (-31, 30, 12, 20, 24 * s, 0.50), (22, 22, 9.5, 21, -8 * s, 0.60), (-6, -6, 16, 5, 0, 0.30)):
            X_, Y_ = m(x, y)
            pad(X_, Y_, a_, b_, g_, kk)
        # линии ладони и складки на сгибах
        ln = p["line"]
        for q, wd, a_ in (([(35, 61), (18, 56), (0, 60), (-16, 70), (-21, 78)], 1.7, 0.62), ([(-42, 57), (-22, 53), (2, 45), (26, 32)], 1.8, 0.62), ([(-42, 60), (-26, 51), (-14, 35), (-10, 16), (-14, 0)], 2.1, 0.70), ([(-21, -11), (-4, -13), (14, -10)], 1.4, 0.45)):
            L.stroke(c, [m(*z) for z in q], [0.3, wd, wd * 0.8, 0.3], ln, a_)
        for i, k in enumerate(FING):
            q = JJ[k]
            for a_ in (1, 2) if k != "thumb" else (1, 2):
                A_, B_, D_ = (np.array(q[z]) for z in (a_ - 1, a_, a_ + 1))
                d = un(D_ - A_)
                nn = np.array([-d[1], d[0]])
                r = 8.4 if k != "little" else 7.2
                for o, wd in ((-1.2, 1.3), (1.6, 0.9)):
                    c0 = B_ + d * o
                    L.stroke(c, [tuple(c0 - nn * r * 0.86), tuple(c0 - d * 0.9), tuple(c0 + nn * r * 0.86)], [0.2, wd, 0.2], ln, 0.55)
            if k != "thumb":
                A_, B_ = np.array(q[0]), np.array(q[1])
                d = un(B_ - A_)
                nn = np.array([-d[1], d[0]])
                c0 = A_ + (B_ - A_) * 0.36
                L.stroke(c, [tuple(c0 - nn * 8.6), tuple(c0 - d * 1.4), tuple(c0 + nn * 8.6)], [0.3, 1.5, 0.3], ln, 0.58)
        # тень справа и свет слева: край рисунка сдвинут
        band = crisp(M) * (1 - crisp(cv2.GaussianBlur(sh(-4.6, -1.6), (0, 0), 3.5)))
        img(p["shade"], band * (0.74 if not dark else 0.80))
        img(p["shade2"], crisp(M) * (1 - crisp(sh(-2.0, -0.6))) * 0.72)
        img("fff2d0" if not dark else p["hi"], crisp(M) * (1 - crisp(sh(1.5, 0.5))) * (0.85 if not dark else 0.55))
        if dark:
            img(p["rim"], crisp(M) * (1 - crisp(sh(-1.5, 0.0))) * 0.95)

    return f, w, h


def palm(tx, g, s, W, fing, back, yg, press=0.0022, hs=0.81, pose="open1", el=None, sh=(0.205, -0.06, -0.225), suit=None, cuff=None):
    """Ладонь на стекле, манжета, рукав. Человек смотрит в +y, s = 1 — его правая; yg — плоскость стекла."""
    S = np.array([s * sh[0], sh[1], sh[2]])
    E = np.array([s * 0.30, 0.02, -0.46]) if el is None else np.asarray(el, "f8")
    W = np.asarray(W, "f8")
    d1, d2 = un(E - S), un(W - E)
    g.o = 20 + (s > 0)
    F.limb(g, [S + [-s * 0.05, -0.02, 0.01], S + d1 * 0.03, S + d1 * 0.12, E - d1 * 0.05, E + d2 * 0.05, W - d2 * 0.10, W - d2 * 0.020], [0.052, 0.076, 0.069, 0.061, 0.057, 0.047, 0.0415], suit, 36, 40, side=np.cross(d1, d2), wr=0.022)
    g.o = 22 + (s > 0)
    F.limb(g, [W - d2 * 0.045, W - d2 * 0.025, W - d2 * 0.004, W - d2 * 0.002], [0.033, 0.0365, 0.0350, 0.030], cuff, 32, 8)
    V, T, J = _hand(pose)
    P = V * 0.001
    if s < 0:
        P = P * [-1, 1, 1]
        T = T[:, ::-1]
    R = F.frame_(fing, back)
    Q = P * hs @ R.T + W
    Q[:, 1] += yg + press - np.percentile(Q[:, 1], 98.5)
    Q[:, 1] = np.where(Q[:, 1] > yg, yg + 0.04 * (Q[:, 1] - yg), Q[:, 1])
    X0, Y0, K, w, h = tx.r[f"palm{'R' if s > 0 else 'L'}:{pose}"]
    x0, x1, y0, y1 = _box(pose)
    ux = x1 - V[:, 0] if s > 0 else V[:, 0] - x0
    U = np.stack([X0 + np.clip(ux * K, 1, w * K - 1), Y0 + np.clip((y1 - V[:, 1]) * K, 1, h * K - 1)], 1)
    keep = V[:, 1][T].mean(1) > y0 + 1
    g.o = 24 + (s > 0)
    g.add(Q, T[keep], PALMM, nrm(Q, T), U)


def drawings(tx, who="vadim", p=NAVY, skin=None, poses=("open1",)):
    tx.add(f"{who}:suit", 2 * SW, SB - ST, suitart(p), KS_)
    tx.add(f"{who}:neck", 180, 150, neckart(p), 3.0)
    for a in poses:
        for s in (1, -1):
            f, w, h = palmart(skin or L.NIGHT, s, a)
            tx.add(f"palm{'R' if s > 0 else 'L'}:{a}", w, h, f, 4.6)

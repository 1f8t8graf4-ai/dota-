"""Голова для Cycles: чистая кожа без нарисованного света, веки на глазном яблоке, волосы прядями.
Оси: X вправо, Y назад (лицо смотрит в −Y), Z вверх, метры; место и поворот задаёт матрица.
    python lico13.py vadim выход.npz [открыт] [взгляд x] [взгляд y] [рот]
"""
import sys, os, math
from pathlib import Path

H_ = Path(__file__).resolve().parent
sys.path[:0] = [str(H_.parent / "d11")]
from f01 import *  # noqa
import f01, cv2, skia
from risunok import path
from scipy.ndimage import zoom, map_coordinates
from scipy.spatial import cKDTree

HT, HB = 8.0, Ob.HB  # точек карты в единице головы
s_ = Ob._s
g_ = Ob._g
LL = dict(
    vadim=dict(
        ton="d59c78", guby="b5665c", brov="4a2c18", volos=("20130b", "47290f"), raduga=("2b4a5c", "6f97a2"), ex=30.0, ey=0.0, ew=14.2,
        verh=(7.6, -0.10), niz=(4.3, 0.05), brovy=((-14, -18.5, 2.9), (-27, -20.3, 3.2), (-40, -17.4, 2.6), (-50, -10.5, 1.0)), probor=(36, -92),
    ),
    # Макс: тёмные взъерошенные волосы, прямые густые брови, суше щека, нос длиннее
    maks=dict(
        forma="vadim", ton="d2a07e", guby="a85c52", brov="1a100b", volos=("0a0705", "20140d"), raduga=("2a1c12", "6b4a2c"), ex=29.5, ey=1.0, ew=14.0,
        verh=(7.0, -0.10), niz=(4.0, 0.05), brovy=((-12, -14.5, 3.4), (-26, -17.6, 3.9), (-41, -17.0, 3.2), (-52, -11.0, 1.2)), probor=(-20, -96), vihr=1.0, suho=1.0, shchetina=0.55,
    ),
)


def vek(q, s, o=1.0, prig=0.0):
    """Контур разреза глаза: верх и низ как функции доли ширины −1…1 (к носу минус)."""
    hv, nv = q["verh"]
    hn, nn = q["niz"]
    u = np.linspace(-1, 1, 81)
    v = np.power(np.clip(1 - np.abs(u + 0.12 * (1 - u * u)) ** 2.3, 0, 1), 0.80)
    n = np.power(np.clip(1 - np.abs(u - 0.18 * (1 - u * u)) ** 2.1, 0, 1), 0.85)
    x = q["ex"] + q["ew"] * u
    nak = -1.0 * u  # внешний угол чуть выше
    zak = hv + hn
    yv = q["ey"] + nak * 0.6 - hv * v + (1 - o) * zak * 0.86 * v + prig
    yn = q["ey"] + nak * 0.6 + hn * n
    yv = np.minimum(yv, yn - 0.02)
    return np.stack([s * x, yv], 1), np.stack([s * x, yn], 1)


def golova(who, o=0.85, gx=0.0, gy=0.0, rot=0.0, vz=0.0, ulyb=0.0):
    """o — открытость глаз, gx, gy — взгляд в градусах, rot — приоткрытость рта 0…1, vz — брови вверх."""
    q = LL[who]
    f01.init()
    im, who = who, q.get("forma", who)
    m0 = Obem(who, np.array([0, 0, 5.3]), dict(look=0, lookY=0, open=0.4, mouth="rovno"))
    pr = Ob.PROBOR.pop(who, None)
    Ob._KG.clear()
    Pf, Pb, vv, _, dv = Ob._forma_golovy(who, dict(look=0, lookY=0, open=0.4, mouth="rovno"))
    if pr:
        Ob.PROBOR[who] = pr
    Ob._KG.clear()
    K_ = 3
    G = np.stack([zoom(Pf[..., i], (K_, K_), order=3, mode="nearest", grid_mode=False) for i in range(3)], -1)
    vol = np.clip(zoom(vv, (K_, K_), order=1), 0, 1)
    x, y, z = G[..., 0].copy(), G[..., 1].copy(), G[..., 2].copy()
    ax = np.abs(x)
    per = s_(0.0, 30.0, z)
    # рот: губы, щель, уголки
    ym = 55.4
    wm = 22.5
    kr = np.clip(1 - (ax / wm) ** 2, 0, 1)
    dug = 1.6 * (ax / wm) ** 2 - 2.0 * ulyb * (ax / wm) ** 2 - 0.7 * np.exp(-((ax / 5) ** 2))
    yy = y - ym - dug
    z = z + per * (2.6 * np.exp(-(((yy + 4.6) / 3.0) ** 2)) * kr**0.6 + 3.6 * np.exp(-(((yy - 5.4) / 3.6) ** 2)) * kr**0.7 - 3.2 * np.exp(-((yy / 1.15) ** 2)) * s_(1.12, 0.92, ax / wm) - 1.6 * g_(ax, y, wm + 1.5, ym + 1.5, 3.2, 3.6))
    z = z - per * 1.3 * g_(x, y, 0, 43, 3.0, 5.0)  # желобок над губой
    # нос: крылья и ноздри
    z = z + per * (2.4 * g_(ax, y, 9.6, 27.5, 3.0, 4.2) - 1.9 * g_(ax, y, 14.0, 27.5, 2.0, 5.5) - 4.5 * g_(ax, y, 5.2, 33.2, 2.6, 1.5) + 5.0 * g_(x, y, 0, 27, 5.4, 6.0) + 4.2 * g_(x, y, 0, 8, 4.0, 14) - 3.0 * g_(x, y, 0, 38.5, 9, 3.4) - 2.2 * g_(ax, y, 13, 2, 5.0, 13))
    # скулы, впадина щеки, носогубная складка, подбородок: взрослое лицо
    z = z + per * (2.2 * g_(ax, y, 47, 15, 13, 7) - 1.6 * g_(ax, y, 48, 46, 11, 18) + 0.8 * g_(ax, y, 24, 37, 7, 8) - 0.7 * g_(ax, y, 30, 47, 3.4, 9) + 2.4 * g_(x, y, 0, 84, 13, 8) - 1.5 * g_(x, y, 0, 70, 15, 3.0))
    # надбровье, веко, мешок под глазом
    z = z + per * (1.6 * g_(ax, y, 30, -20, 20, 5) - 1.0 * g_(ax, y, 27, 11.5, 13, 2.2) + 0.9 * g_(ax, y, 28, 9.0, 12, 2.6))
    su = q.get("suho", 0.0)  # сухое лицо: впалая щека, резче скула и угол челюсти, нос с горбинкой
    z = z + per * su * (-3.2 * g_(ax, y, 45, 50, 12, 16) + 2.2 * g_(ax, y, 49, 17, 12, 7) + 3.0 * g_(x, y, 0, 14, 4.2, 9) + 2.2 * g_(x, y, 0, 27, 5.0, 5.0) + 2.0 * g_(x, y, 0, 88, 12, 7))
    # яблоко глаза и веки поверх него
    re = 17.5
    C = {}
    k_ = cKDTree(np.stack([x.ravel(), y.ravel()], 1))
    for s in (-1, 1):
        i = k_.query([s * q["ex"], q["ey"]])[1]
        z0 = z.ravel()[i]
        c = np.array([s * (q["ex"] + 0.6), q["ey"], z0 - re + 1.2])
        C[s] = c
        d2 = (x - c[0]) ** 2 + (y - c[1]) ** 2
        r_ = re + 1.5
        sf = c[2] + np.sqrt(np.clip(r_ * r_ - d2, 0, None))
        zv = np.where(d2 < r_ * r_, sf, -1e3)
        h = 3.0
        t = np.clip(0.5 + 0.5 * (zv - z) / h, 0, 1)
        z = np.where(z > 0, z * (1 - t) + zv * t + h * t * (1 - t), z)
        V_, N_ = vek(q, s, o)
        # складка верхнего века
        o_ = np.argsort(V_[:, 0])
        yv = np.interp(x, V_[o_, 0], V_[o_, 1])
        w_ = s_(q["ew"] * 1.12, q["ew"] * 0.75, np.abs(x - s * q["ex"]))
        z = z - per * w_ * 1.7 * np.exp(-(((y - (yv - 4.6)) / 1.2) ** 2))
    uv0 = np.stack([(x - HB[0]) / (HB[2] - HB[0]), 1 - (y - HB[1]) / (HB[3] - HB[1])], -1)
    if rot:  # рот открыт: нижняя губа и челюсть уходят вниз и чуть назад
        J = 24.0 * rot
        niz = s_(-0.2, 0.7, yy)
        guba = np.clip(1 - (ax / (wm * 0.92)) ** 2.2, 0, 1) ** 0.55 * np.exp(-np.clip(yy, 0, None) / 20)
        chel = s_(46, 78, y) * s_(98, 60, ax) * s_(3, 30, z)  # у края лицо стоит: стык с затылком не расходится
        d = J * per * (np.maximum(niz * guba, chel * niz))
        verh_ = 2.2 * rot * per * s_(0.2, -1.0, yy) * np.exp(-np.clip(-yy, 0, None) / 8) * np.clip(1 - (ax / wm) ** 2, 0, 1)
        ax2 = np.clip(1 - (ax / 44) ** 2, 0, 1) * np.exp(-(((y - ym) / 26) ** 2))
        y = y + d - verh_
        z = z - 0.16 * d * s_(ym, 90, y) - 2.0 * rot * ax2 * per * 0
        x = x * (1 - 0.05 * rot * np.exp(-(((y - ym) / 16) ** 2)))
    Z = np.stack([x, y, z], -1)
    uv = uv0
    # ---- карта кожи
    W, Hh = int((HB[2] - HB[0]) * HT), int((HB[3] - HB[1]) * HT)
    a = np.zeros((Hh, W, 4), "u1")
    sf = skia.Surface(a, colorType=skia.kRGBA_8888_ColorType)
    c = sf.getCanvas()
    c.scale(HT, HT), c.translate(-HB[0], -HB[1])
    P_ = lambda col, al=1.0, w=0, bl=0: skia.Paint(AntiAlias=True, Color=skia.ColorSetARGB(int(255 * al), int(col[:2], 16), int(col[2:4], 16), int(col[4:], 16)), Style=skia.Paint.kStroke_Style if w else skia.Paint.kFill_Style, StrokeWidth=w, StrokeCap=skia.Paint.kRound_Cap, MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, bl) if bl else None)
    c.drawPaint(P_(q["ton"]))
    pt_ = lambda p, zz=True: (lambda r: (r.moveTo(*map(float, p[0])), [r.lineTo(*map(float, k)) for k in p[1:]], r.close() if zz else None, r)[-1])(skia.Path())
    ov = lambda x, y, a, b: skia.Rect.MakeLTRB(x - a, y - b, x + a, y + b)
    for s in (-1, 1):
        c.drawOval(ov(s * 44, 27, 20, 14), P_("c96a55", 0.26, bl=9))
        c.drawOval(ov(s * 30, 0, 21, 13), P_("96545a", 0.22, bl=6))
        c.drawOval(ov(s * 28, 10, 13, 3.4), P_("8c4a58", 0.30, bl=2.4))
        c.drawOval(ov(s * 92, 6, 14, 26), P_("c8604c", 0.35, bl=6))
    c.drawOval(ov(0, 22, 13, 12), P_("c8604c", 0.26, bl=6))
    c.drawOval(ov(0, 86, 22, 9), P_("b86a5c", 0.14, bl=6))
    b_ = pt_([(-58, 34), (-62, 60), (-40, 92), (0, 104), (40, 92), (62, 60), (58, 34), (34, 45), (20, 42), (0, 38), (-20, 42), (-34, 45)])
    c.drawPath(b_, P_("5c4644", q.get("shchetina", 0.30), bl=7))  # тень бритой щетины
    for s in (-1, 1):  # крыло носа, ноздря, носогубная складка
        c.drawOval(ov(s * 5.4, 33.0, 2.3, 1.15), P_("3a1512", 0.80, bl=0.7))
        r = skia.Path()
        r.moveTo(s * 15.5, 31), r.cubicTo(s * 22, 36, s * 27, 44, s * 28.5, 51)
        c.drawPath(r, P_("8a4a42", 0.30, w=1.5, bl=1.2))
    # губы
    xs = np.linspace(-wm, wm, 61)
    du = lambda X: 1.6 * (np.abs(X) / wm) ** 2 - 2.0 * ulyb * (np.abs(X) / wm) ** 2 - 0.7 * np.exp(-((X / 5) ** 2))
    kv = np.clip(1 - (np.abs(xs) / wm) ** 2.2, 0, 1)
    ser = np.stack([xs, ym + du(xs)], 1)
    vg = np.stack([xs, ym + du(xs) - kv**0.7 * (6.6 - 1.5 * np.exp(-((xs / 3.6) ** 2)))], 1)
    ng = np.stack([xs, ym + du(xs) + kv**0.75 * 8.4], 1)
    c.drawPath(pt_(np.r_[vg, ng[::-1]]), P_(q["guby"], 0.42, bl=1.0))
    c.drawPath(pt_(np.r_[vg, ser[::-1]]), P_("7e3a38", 0.30, bl=0.8))
    c.drawPath(pt_(ser, False), P_("34100f", 0.92, w=1.5, bl=0.45))
    # подбровная тень
    for s in (-1, 1):
        B_ = q["brovy"]
        t = np.linspace(0, 1, 30)
        X_ = np.interp(t, np.linspace(0, 1, 4), [b[0] for b in B_])
        Y_ = Ob._interp(t, np.linspace(0, 1, 4), [b[1] for b in B_]) - vz * 4
        w_ = np.interp(t, np.linspace(0, 1, 4), [b[2] for b in B_])
        c.drawPath(pt_(np.r_[np.stack([s * -X_ * -1 * -1, Y_ - w_], 1), np.stack([s * -X_, Y_ + w_ * 0.8], 1)[::-1]]), P_(q["brov"], 0.40, bl=1.4))
    # разрез глаз: в прозрачность
    sf.flushAndSubmit()
    al = np.zeros((Hh, W, 4), "u1")
    sa = skia.Surface(al, colorType=skia.kRGBA_8888_ColorType)
    ca = sa.getCanvas()
    ca.scale(HT, HT), ca.translate(-HB[0], -HB[1])
    for s in (-1, 1):
        V_, N_ = vek(q, s, o)
        ca.drawPath(pt_(np.r_[V_, N_[::-1]]), P_("ffffff"))
        c.drawPath(pt_(V_, False), P_("5a3228", 0.6, w=1.3, bl=0.6)), c.drawPath(pt_(N_, False), P_("a86a5c", 0.5, w=1.1, bl=0.6))
    if rot:  # щель рта в прозрачность: за ней тёмная полость и зубы
        k = np.abs(xs) < wm * 0.90
        ca.drawPath(pt_(np.r_[ser[k] + [0, 0.10], (ser[k] + [0, 1.25])[::-1]]), P_("ffffff"))
    sa.flushAndSubmit(), sf.flushAndSubmit()
    r = np.random.default_rng(3)
    im = a[..., :3].astype("f4")
    n = cv2.GaussianBlur(r.normal(size=(Hh, W)).astype("f4"), (0, 0), 6 * 1.0) * 14 + cv2.GaussianBlur(r.normal(size=(Hh, W)).astype("f4"), (0, 0), 30) * 60
    im *= 1 + 0.030 * np.clip(n, -2, 2)[..., None] * [0.7, 1.0, 1.0]
    out = np.dstack([np.clip(im, 0, 255).astype("u1"), 255 - al[..., 0]])
    # ---- затылок, уши
    A = [("kozha", Z, uv)]
    A.append(("zatyl", Pb, np.stack([(Pb[..., 0] - HB[0]) / (HB[2] - HB[0]), 1 - (Pb[..., 1] - HB[1]) / (HB[3] - HB[1])], -1)))
    for s in (-1, 1):
        A.append(("uho", uho(s), None))
    return q, A, vol, out, C, re, (Pf, Pb, vv)


def uho(sd):
    """Ухо ближе к голове: завиток, противозавиток, раковина, мочка."""
    z = path([(-9, -17), (12, -34, 19, -16, 10, 5), (5, 23, -8, 22, -9, 16)])
    m = skia.PathMeasure(z, True)
    n = 90
    B = np.array([(lambda q: (q.x(), q.y()))(m.getPosTan(m.getLength() * i / n)[0]) for i in range(n)])
    c = np.array([1.0, -4.0])
    R = np.r_[np.linspace(0, 1, 34), 1.03, 1.02, 0.95, 0.80, 0.6]
    V = []
    for i, r in enumerate(R):
        p = c + (B - c) * r
        a = np.arctan2(p[:, 1] - c[1], p[:, 0] - c[0])
        if i < 34:
            niz = s_(8, 18, p[:, 1])
            h = (1 - 0.8 * niz) * (4.6 * np.exp(-(((r - 0.90) / 0.085) ** 2)) - 2.2 * np.exp(-(((r - 0.74) / 0.07) ** 2)) + 3.0 * np.exp(-(((r - 0.57) / 0.10) ** 2)) * (0.35 + 0.65 * np.clip(np.cos(a - 0.2), 0, 1)) - 5.5 * np.exp(-((r / 0.36) ** 2))) + 1.6 * niz
        else:
            h = np.full(n, (0.2, -2.0, -4.0, -5.0, -5.5)[i - 34])
        x, y = p[:, 0] * 0.94, p[:, 1] * 1.0 + 12
        V.append(np.stack([sd * (75.5 + 0.86 * x + 0.35 * h), y, -4 + 0.92 * h - 1.02 * (x + 9)], -1))
    return np.array(V)


def volosy(q, Pf, Pb, vv, seed=4, dl=1.0, mokr=1.0):
    """Пряди: растут от пробора, ложатся по голове, чёлка спадает на лоб. Возвращает точки (n, k, 3) и толщину."""
    r = np.random.default_rng(seed)
    P = np.concatenate([Pf.reshape(-1, 3), Pb.reshape(-1, 3)])
    N = np.concatenate([Ob._norm(Pf).reshape(-1, 3), Ob._norm(Pb).reshape(-1, 3)])
    N *= np.sign(np.einsum("ij,ij->i", N, P - [0, 0, -10]))[:, None]
    N /= np.maximum(np.linalg.norm(N, axis=1, keepdims=True), 1e-9)
    tr = cKDTree(P)
    x0, y0 = q["probor"]
    est = np.r_[vv.ravel() > 0.55, Pb.reshape(-1, 3)[:, 1] < 40]
    # площадь вокруг точки — чтобы корни шли ровно
    d = tr.query(P, k=6)[0][:, -1]
    w = np.where(est, d**2, 0)
    n = 900
    i = r.choice(len(P), n, p=w / w.sum())
    # корни вдоль пробора и линии роста: чёлка
    pol = lambda p: np.where(p[:, 0] < x0 - 2, -1.0, 1.0)
    K = 26
    G = np.zeros((n, K, 3))
    vh = q.get("vihr", 0.0)  # взъерошенные: каждая прядь смотрит немного в свою сторону и выше
    sluch = r.normal(size=(n, 3)) * vh
    p = P[i].copy()
    st = pol(p)
    L = np.where(p[:, 2] < -20, 34, np.where(p[:, 1] > -45, 22, np.where(st < 0, 66, 46))) * r.uniform(0.8, 1.2, n) * dl
    vys = r.uniform(0.3, 3.4, n) * (1 + 2.6 * q.get("vihr", 0.0))
    G[:, 0] = p
    v = np.zeros_like(p)
    for k in range(1, K):
        h = L / (K - 1)
        nn = N[tr.query(p, k=24)[1]].mean(1)
        # куда ложится: в стороны от пробора, вниз и вперёд
        t = np.stack([st * np.ones(n), 0.35 + 0.02 * np.abs(p[:, 0] - x0) + 0.012 * np.clip(p[:, 1] + 100, 0, 200), np.where(p[:, 2] > 0, 0.25, -0.55)], 1)
        szad = p[:, 2] < -25
        t[szad] = np.stack([0.25 * np.sign(p[szad, 0]), np.ones(szad.sum()), np.zeros(szad.sum())], 1)
        bok = np.abs(p[:, 0]) > 60
        t[bok] = [0, 1.0, -0.45]
        t = t + 0.62 * sluch * (0.5 + 0.8 * k / K)
        t -= nn * np.einsum("ij,ij->i", t, nn)[:, None]
        t /= np.maximum(np.linalg.norm(t, axis=1, keepdims=True), 1e-9)
        v = 0.78 * v + 0.22 * t if k > 1 else t
        v /= np.maximum(np.linalg.norm(v, axis=1, keepdims=True), 1e-9)
        p = p + v * h[:, None]
        dd, j = tr.query(p)
        u = k / (K - 1)
        q_ = P[j] + N[j] * (vys * math.sin(math.pi * min(1, u * 1.15 + 0.08)) ** 0.7 * np.where(est[j], 1, 0.55) + 0.8)[:, None]
        on = np.einsum("ij,ij->i", p - P[j], N[j])
        tr_ = vys * math.sin(math.pi * min(1, u * 1.1 + 0.08)) ** 0.7 + 0.9
        p = p + N[j] * (tr_ - on)[:, None] * 0.45
        G[:, k] = p
    # у лба пряди кончаются чуть ниже линии роста
    vol_ = np.r_[vv.ravel(), np.ones(Pb.size // 3)]
    g_v = vol_[tr.query(G.reshape(-1, 3))[1]].reshape(n, K)
    for a in range(n):
        b = np.nonzero((g_v[a] < 0.4) & (G[a, :, 2] > 6))[0]
        if len(b) and b[0] < K - 3:
            e = min(K - 1, max(4, b[0] + r.integers(0, 4)))
            u = np.linspace(0, e, K)
            G[a] = np.stack([np.interp(u, np.arange(K), G[a, :, c]) for c in range(3)], 1)
    return prya(G, r, 26, 3.4, 0.27, 0.75 * mokr)


def prya(G, r, m, w0, r0, mokr=1.0):
    """Из направляющих — пучки: у корня шире, к концу слиплись."""
    n, K, _ = G.shape
    T = np.gradient(G, axis=1)
    T /= np.maximum(np.linalg.norm(T, axis=-1, keepdims=True), 1e-9)
    A = np.cross(T, [0.13, 0.2, 1.0])
    A /= np.maximum(np.linalg.norm(A, axis=-1, keepdims=True), 1e-9)
    B = np.cross(T, A)
    u = np.linspace(0, 1, K)
    a, q = r.uniform(0, 2 * math.pi, (n, m)), np.sqrt(r.uniform(0, 1, (n, m)))
    sh = w0 * (1 - 0.80 * mokr * u**1.3)
    vol = 0.35 * np.sin(u[None, None] * r.uniform(4, 11, (n, m, 1)) + r.uniform(0, 6.3, (n, m, 1)))
    ca, sa = (np.cos(a) * q)[:, :, None] * sh + vol, (np.sin(a) * q)[:, :, None] * sh * 0.45
    V = G[:, None] + A[:, None] * ca[..., None] + B[:, None] * sa[..., None]
    dl = r.uniform(0.82, 1.0, (n, m))
    # разная длина: конец берётся раньше
    ui = u[None, None] * dl[..., None] * (K - 1)
    i0 = np.clip(ui.astype(int), 0, K - 2)
    f = ui - i0
    ii, jj = np.meshgrid(range(n), range(m), indexing="ij")
    V = V[ii[..., None], jj[..., None], i0] * (1 - f[..., None]) + V[ii[..., None], jj[..., None], i0 + 1] * f[..., None]
    R = r0 * np.sqrt(np.clip(1 - u**3, 0.03, 1)) * np.ones((n * m, 1))
    return V.reshape(-1, K, 3), R


def chelka(q, zf, r, mokr=1.0):
    """Мокрая чёлка: восемь прядей от пробора через лоб, концы острые."""
    G = []
    for x1, y1, bx, by in ((-59, -20, -40, -90), (-49, -10, -30, -88), (-38, -30, -22, -86), (-29, -17, -12, -84), (-13, -36, 4, -82), (-1, -26, 12, -76), (12, -50, 24, -80), (-66, 4, -56, -84)):
        for _ in range(2):
            a = np.array([33 + r.normal() * 4, -92 + r.normal() * 3])
            b = np.array([bx + r.normal() * 3, by + r.normal() * 3])
            c = np.array([x1 + r.normal() * 1.5, y1 + r.normal() * 3])
            t = np.linspace(0, 1, 26)[:, None]
            p = (1 - t) ** 2 * a + 2 * t * (1 - t) * b + t * t * c
            h = 7.0 * np.sin(np.pi * np.clip(t[:, 0] * 0.9 + 0.1, 0, 1)) + 1.4
            G.append(np.c_[p, zf(p) + h])
    return prya(np.array(G), r, 30, 2.7, 0.27, mokr)


def vse(who, out, o=0.85, gx=0.0, gy=0.0, rot=0.0):
    q, A, vol, karta, C, re, (Pf, Pb, vv) = golova(who, o, gx, gy, rot)
    r = np.random.default_rng(7)
    D = {}
    Z = A[0][1]
    ok = Z[..., 2] > 5
    tr = cKDTree(Z[ok][:, :2])
    zz = Z[ok][:, 2]
    zf = lambda p: (lambda d, i: (zz[i] / (d + 1e-3)).sum(1) / (1 / (d + 1e-3)).sum(1))(*tr.query(p, k=4))
    for i, (nm, P, uv) in enumerate(A):
        zam = nm == "uho"
        T = Ob._setka(P.shape[0], P.shape[1], zam)
        if nm == "zatyl":
            pass
        D[f"v{i}"], D[f"t{i}"], D[f"m{i}"] = P.reshape(-1, 3), T, nm
        if uv is not None:
            D[f"u{i}"] = uv.reshape(-1, 2)
    D["n"] = len(A)
    D["vol"] = vol.ravel()
    vh = q.get("vihr", 0.0)
    V, R = volosy(q, Pf, Pb, vv, dl=1.0, mokr=1 - 0.45 * vh)
    if vh:  # чёлка вверх и вбок, а не на лоб
        V2, R2 = V[:0], R[:0]
    else:
        V2, R2 = chelka(q, zf, r)
    D["hv"], D["hr"] = np.concatenate([V, V2]), np.concatenate([R, R2])
    # брови
    B, BR = [], []
    for s in (-1, 1):
        b = np.array(q["brovy"])
        for _ in range(300):
            t = r.uniform(0, 1) ** 0.9
            x = -np.interp(t, np.linspace(0, 1, 4), b[:, 0])
            y = float(Ob._interp(t, np.linspace(0, 1, 4), b[:, 1]))
            w = np.interp(t, np.linspace(0, 1, 4), b[:, 2])
            e = r.uniform(-1, 1)
            y += e * w * 0.72
            a = math.radians(np.interp(t, [0, 0.25, 0.7, 1], [62, 24, -6, -28]) - e * 14 + r.normal() * 7)
            l = np.interp(t, [0, 0.3, 1], [4.6, 6.6, 5.4]) * r.uniform(0.8, 1.15)
            k = np.linspace(0, 1, 6)
            p = np.stack([s * (x + l * k * math.cos(a)), y - l * k * math.sin(a) + 1.2 * k**2], 1)
            B.append(np.c_[p, zf(p) + 0.2 + 1.1 * np.sin(np.pi * k * 0.8)])
            BR.append(0.21 * np.sqrt(np.clip(1 - k**2.5, 0.04, 1)))
    D["bv"], D["br"] = np.array(B), np.array(BR)
    # ресницы
    E_, ER = [], []
    for s in (-1, 1):
        for K_, n, l, up in ((0, 62, 5.2, -1), (1, 34, 2.6, 1)):
            c = vek(q, s, o)[K_]
            for j in np.linspace(5, 76, n):
                p = np.array([np.interp(j, range(81), c[:, 0]), np.interp(j, range(81), c[:, 1])]) + r.normal(size=2) * 0.15
                u = (j - 40) / 40
                k = np.linspace(0, 1, 6)
                l_ = l * (0.75 + 0.35 * u) * r.uniform(0.85, 1.1)
                x = p[0] + s * l_ * 0.55 * u * k
                y = p[1] + up * l_ * (0.15 * k + 0.55 * k**2)
                z = float(zf(p[None])[0]) + 0.3 + l_ * 0.72 * k
                E_.append(np.stack([x, y, z], 1)), ER.append(0.20 * np.sqrt(np.clip(1 - k**2, 0.04, 1)))
    D["ev"], D["er"] = np.array(E_), np.array(ER)
    # края век
    for s in (-1, 1):
        for K_, nm in ((0, "v"), (1, "n")):
            c = vek(q, s, o)[K_]
            D[f"kr{nm}{s}"] = np.c_[c, zf(c) - 0.4]
        D[f"c{s}"] = C[s]
    D["re"] = re
    D["raduga"] = np.array(q["raduga"])
    D["volcv"] = np.array(q["volos"])
    D["brcv"] = q["brov"]
    D["ton"], D["rot"] = q["ton"], rot
    i_ = np.argmin(np.abs(Z[..., 0]) + np.abs(Z[..., 1] - 50) + np.where(Z[..., 2] > 5, 0, 1e3))
    D["rotc"] = Z.reshape(-1, 3)[i_]
    D["glaz"] = np.array([gx, gy])
    np.savez(out, **D)
    cv2.imwrite(str(out).replace(".npz", "-kozha.png"), cv2.cvtColor(karta, cv2.COLOR_RGBA2BGRA))
    print(out, {k: v.shape for k, v in D.items() if k in ("hv", "bv", "ev", "v0")})


if __name__ == "__main__":
    a = sys.argv
    vse(a[1], a[2], *[float(x) for x in a[3:]])

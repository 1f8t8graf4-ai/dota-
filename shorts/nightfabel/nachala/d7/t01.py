"""Подпись: мокрая линия бежит сама, сверху бьёт печать «УВОЛЕН», лист заворачивается — под ним план трёх участков."""
import os
from osnova import *
import kit
import desk, stol
import figura as F
import r01, t02

r01.SY = SY = 19.3  # строка подписи ниже: над ней чистое место под оттиск
r01.Z1 = Z1 = 0.205  # лист лежит на карточках
PW, PH, SW, SH = r01.PW, r01.PH, 14.4, 4.7
cm = r01.cm
HIT = at("подпись") + 0.06
CURL = (at("Смотри") + 0.10, at("под ней") + 0.26)
NX = t02.F0
DIVE = (NX - 0.44, NX)
PAPR = mat2("ece2cf", "d3c7b8", "5a5c92", "2c2c58", "f6ecd8", "8a80a8", tex=1, hiw=0, line=0.5)
PAPB = mat2("ded3c2", "c2b7b0", "54568c", "2c2c58", "f0e6d6", "8078a4", hiw=0, line=0.5)
EDGE = mat2("cfc6ba", "a8a0a8", "4a4c80", "24244c", "eee4d4", "7470a0", hiw=0)
WET = mat2("3a5be0", "2440b4", "14246c", "0c1648", "e8f2ff", "4a7cf4", hard=0, hiw=1.0, line=0)
REDW = mat2("e8323c", "c01e2e", "6a1230", "360a1c", "ffd0c8", "d84454", hard=0, hiw=1.0, line=0.3)
PRNT = lum("ffffff", tex=1, cut=1)
ROLB = mat2("5a82dc", "3a5cb8", "182a68", "0c1540", "e0ecff", "6a90e0", hiw=0.3)
PLAN = mat2("ffffff", "d8dcf0", "6a74b0", "141c44", "ffffff", "8894d0", tex=1, hiw=0, line=0.4)
PIC = lum("ffffff", tex=1)
REDF = mat2("ff4a48", "d42a38", "74183c", "320a1e", "ffd0c0", "e85a60", hiw=0, line=0.3)
# подпись одним проходом: буквы бегут вправо и кончаются хвостом, по написанному перо не возвращается
SIG = r01.SIG[:25] + [(3.00, 0.36), (3.10, 0.12), (3.28, 0.14), (3.46, 0.34), (3.58, 0.10), (3.80, 0.12), (4.20, 0.34), (4.70, 0.66), (4.86, 0.60), (4.72, 0.34), (4.66, 0.04), (4.92, 0.00), (5.40, 0.20)]
DRY = mat2("3450c4", "2a42a8", "1a2c74", "0c1648", "5a78e0", "3a5ad0", hard=0, hiw=0.15, line=0)
PENK = 0.80  # ручка чуть меньше настоящей: рядом с ней видна подпись
YELB = mat2("ffd84a", "eeb02a", "8a5a34", "2c1614", "fff6c0", "c89a50", tex=1, hiw=0.5)
RUBN = mat2("5a2434", "3c1626", "1c0a1c", "0c040c", "e08a90", "6a2c48", hiw=0.7)
PINR = mat2("ff5648", "d6262e", "701428", "2c0818", "fff0e4", "e85a50", hiw=1.0)
PBLU = mat2("3558c8", "1c3488", "0c1748", "060a24", "d8e6ff", "4a70d8", hiw=1.0)
PMET = mat2("eceaf6", "a8acd0", "4c5284", "181e44", "ffffff", "98a4da", hiw=1.0)
PGLD = mat2("ffdf8c", "d29a3c", "6e4028", "2a1418", "fff8d8", "e0a04c", hiw=1.0)
PGRP = mat2("2c335c", "191f42", "0a0d24", "04060f", "9fb0ec", "3c4a84", hiw=0.8)
CW, CG = 2.14, 2.31  # ширина карточки и шаг
CX, CY, CZ = (-CG, 0.0, CG), 0.45, 0.158
_D = {}


def fired(c):
    """Оттиск: рамка и слово одной краской, местами не пропечаталось."""
    r = "d01c2a"
    q = rnd(12)
    c.save()
    P = skia.Path()
    for _ in range(300):
        x, y, k = q.uniform(0.2, SW - 0.2), q.uniform(0.2, SH - 0.2), q.uniform(0.010, 0.05)
        P.addPath(ell(x, y, k * q.uniform(1, 2.6), k))
    c.clipPath(P, skia.ClipOp.kDifference, True)
    c.drawPath(rr(0.24, 0.24, SW - 0.48, SH - 0.48, 0.38), pt(r, 1, 0.36))
    c.drawPath(rr(0.64, 0.64, SW - 1.28, SH - 1.28, 0.20), pt(r, 1, 0.10))
    s = "УВОЛЕН"
    h = min(2.6, 2.6 * (SW - 1.9) / lwid(s, 2.6, BLACK()))
    lab(c, s, SW / 2, SH / 2, h, BLACK(), pt(r))
    c.restore()


def page(c):
    """Лист договора в вечернем свете: бумага не белая."""
    r01.page(c)
    sh = skia.GradientShader.MakeRadial(skia.Point(10.2, 17.2), 19.0, [C("f0dcb8"), C("e4cfae"), C("b0a2aa"), C("7c7ca6")], [0.0, 0.30, 0.66, 1.0])
    c.drawRect(skia.Rect.MakeWH(PW, PH), skia.Paint(Shader=sh, BlendMode=skia.BlendMode.kMultiply))


def villa(c, x, y, a, s, q):
    """Вилла сверху: крыша углом с коньками, терраса, бассейн, деревья, забор участка."""
    w = "e8f0ff"
    c.save()
    c.translate(x, y), c.rotate(a), c.scale(s, s)
    c.drawPath(rr(-1.02, -0.92, 2.04, 1.84, 0.06), pt("2d55ac", 0.85)), c.drawPath(rr(-1.02, -0.92, 2.04, 1.84, 0.06), pt(w, 0.75, 0.045))
    c.drawRect(skia.Rect.MakeXYWH(-0.20, 0.30, 0.36, 0.62), pt("7ea4ea", 0.55))
    m = 1 if q.random() < 0.5 else -1
    c.scale(m, 1)
    c.drawPath(poly([(-0.72, -0.62), (0.20, -0.62), (0.20, -0.14), (0.62, -0.14), (0.62, 0.36), (-0.72, 0.36)]), pt("0c1c50", 0.45, blur=0.05))
    c.drawPath(poly([(-0.76, -0.68), (0.16, -0.68), (0.16, -0.20), (0.58, -0.20), (0.58, 0.30), (-0.76, 0.30)]), pt("f2f5ff"))
    c.drawPath(poly([(-0.76, 0.30), (-0.51, 0.05), (0.33, 0.05), (0.58, 0.30)]), pt("b4c4ee"))
    c.drawPath(poly([(0.16, -0.68), (0.16, -0.20), (-0.08, 0.05), (-0.30, -0.44)]), pt("ccd8f6"))
    for P in ([(-0.76, -0.68), (-0.30, -0.22), (-0.30, 0.05)], [(0.16, -0.68), (-0.30, -0.22)], [(-0.51, 0.05), (0.33, 0.05)], [(0.33, 0.05), (0.58, 0.30)], [(0.33, 0.05), (0.58, -0.20)], [(-0.76, 0.30), (-0.51, 0.05)]):
        c.drawPath(poly(P, False), pt("3a54a0", 1, 0.028))
    c.drawPath(poly([(-0.76, -0.68), (0.16, -0.68), (0.16, -0.20), (0.58, -0.20), (0.58, 0.30), (-0.76, 0.30)]), pt("16286a", 1, 0.045))
    c.drawPath(rr(0.36, -0.74, 0.48, 0.32, 0.10), pt("58d8f4")), c.drawPath(rr(0.36, -0.74, 0.48, 0.32, 0.10), pt(w, 1, 0.035))
    for dx, dy, r in ((-0.84, 0.66, 0.15), (-0.52, 0.70, 0.12), (0.76, 0.62, 0.17), (0.44, 0.70, 0.11), (0.88, 0.08, 0.10)):
        c.drawCircle(dx, dy, r, pt("4aa890", 0.9)), c.drawCircle(dx, dy, r, pt(w, 0.7, 0.025))
        c.drawCircle(dx - r * 0.25, dy - r * 0.25, r * 0.45, pt("9ee8c4", 0.7))
    c.restore()


def road(c, P, w):
    """Улица: полотно, бордюры, пунктир."""
    p = kit.curve(P)
    c.drawPath(p, pt("e8f0ff", 0.9, w + 0.16)), c.drawPath(p, pt("1b3678", 1, w))
    d = pt("e8f0ff", 0.85, 0.05)
    d.setPathEffect(skia.DashPathEffect.Make([0.34, 0.26], 0))
    c.drawPath(p, d)


def fit(c, s, x, y, h, W, f, p):
    """Надпись, которая не шире W."""
    lab(c, s, x, y, min(h, h * W / lwid(s, h, f)), f, p)


def plan(c):
    """Чертёж посёлка: виллы вдоль улиц, пруд, компас, подписи участков, штамп и печать."""
    c.drawRect(skia.Rect.MakeWH(PW, PH), pt(sh=lin(0, 0, PW, PH, ["2549a0", "173074"])))
    l, w, q = "8db2f0", "e8f0ff", rnd(17)
    for i in range(1, 42):
        c.drawLine(i / 2, 0, i / 2, PH, pt(l, 0.10 if i % 2 else 0.20, 0.016))
    for j in range(1, 60):
        c.drawLine(0, j / 2, PW, j / 2, pt(l, 0.10 if j % 2 else 0.20, 0.016))
    x, y = np.meshgrid(np.linspace(0, PW, 211), np.linspace(0, PH, 298))
    z = 0
    for a, b, s, k in ((4, 5, 4.5, 1.0), (16, 3.5, 5, 0.8), (18, 26, 5, 1.1), (5, 26, 4.2, 0.8), (10, 15, 7, -0.5)):
        z = z + k * np.exp(-((x - a) ** 2 + (y - b) ** 2) / s ** 2)
    for i, v in enumerate(np.linspace(-0.3, 1.05, 16)):  # горизонтали высот
        for C_ in cv2.findContours((z > v).astype("u1"), cv2.RETR_LIST, cv2.CHAIN_APPROX_NONE)[0]:
            p = C_[:, 0].astype("f8") / 10
            if len(p) < 40 or np.min(np.r_[p[:, 0], PW - p[:, 0], p[:, 1], PH - p[:, 1]]) < 0.02 and len(p) > 900:
                continue
            k = np.ones(9) / 9
            p = np.stack([np.convolve(np.pad(p[:, i_], 4, "wrap"), k, "valid") for i_ in (0, 1)], 1)
            c.drawPath(poly([tuple(a) for a in p[::3]]), pt(l, 0.30 if i % 4 else 0.5, 0.035 if i % 4 else 0.06))
    # верх: улица с виллами, пруд, компас
    road(c, [(-0.5, 6.9), (4, 6.2), (9, 6.7), (14, 6.3), (21.5, 6.9)], 0.72)
    for i, (hx, hy, a) in enumerate(((2.3, 5.05, -5), (4.9, 4.95, 2), (7.5, 5.15, 4), (10.1, 5.25, 1), (12.7, 5.05, -3), (15.3, 5.0, 1))):
        villa(c, hx, hy, a, 1.12, q)
    P = kit.curve([(17.0, 4.6), (18.2, 3.9), (19.8, 4.2), (20.1, 5.2), (19.0, 6.0), (17.4, 5.8)], True)  # пруд
    c.drawPath(P, pt("3fc0e8")), c.drawPath(P, pt(w, 1, 0.08))
    for i, (a, b) in enumerate(((17.7, 4.8), (18.7, 5.4), (18.6, 4.5))):
        c.drawPath(kit.curve([(a, b), (a + 0.2, b - 0.10), (a + 0.4, b), (a + 0.6, b - 0.10), (a + 0.8, b)]), pt("ffffff", 0.85, 0.06))
    fit(c, "ПЛАН ПОСЁЛКА", 9.1, 1.75, 1.5, 15.6, kit.RUSSO(), pt("ffffff"))
    fit(c, "24 виллы · 3 участка · масштаб 1 : 2000", 9.1, 3.05, 0.52, 11.5, BLACK(), pt("cfe0ff"))
    c.save()  # компас
    c.translate(18.9, 2.05)
    c.drawCircle(0, 0, 1.02, pt(w, 0.95, 0.07)), c.drawCircle(0, 0, 0.80, pt(w, 0.6, 0.03))
    for i in range(4):
        c.save(), c.rotate(90 * i)
        c.drawPath(poly([(0, -1.0), (0.19, -0.19), (0, 0)]), pt("ff5a4c" if i == 0 else "ffffff")), c.drawPath(poly([(0, -1.0), (-0.19, -0.19), (0, 0)]), pt("b8303c" if i == 0 else "8aa4dc"))
        c.restore()
    c.restore()
    # под фотографиями: участок, его имя и сколько вилл там рисуют
    for i, (n, s) in enumerate((("ПОЛЕ", "12 га"), ("ФЕРМА", "9 га"), ("ВОИНСКАЯ ЧАСТЬ", "21 га"))):
        x0 = PW / 2 + (i - 1) * CG / CM - CW / CM / 2
        c.drawPath(rr(x0, 19.75, CW / CM, 3.62, 0.08), pt("ff5a4c", 0.16)), c.drawPath(rr(x0, 19.75, CW / CM, 3.62, 0.08), pt("ff6a58", 1, 0.10))
        c.save()
        c.clipRect(skia.Rect.MakeXYWH(x0, 19.75, CW / CM, 3.62))
        for j in range(-8, 14):
            c.drawLine(x0 + j * 0.62, 23.4, x0 + j * 0.62 + 3.7, 19.7, pt("ff8a74", 0.22, 0.05))
        c.restore()
        fit(c, n, x0 + CW / CM / 2, 20.36, 0.74, 5.7, kit.RUSSO(), pt("ffffff"))
        for j in range(3):
            villa(c, x0 + 1.16 + 2.05 * j, 22.15, 180 if j == 1 else 0, 0.92, q)
    road(c, [(-0.5, 24.05), (6, 23.95), (14, 24.1), (21.5, 23.9)], 0.62)
    road(c, [(10.4, 24.0), (10.1, 26.5), (10.6, 30.2)], 0.62)
    for hx, hy, a in ((1.9, 25.6, 180), (4.5, 25.6, 180), (7.1, 25.6, 180), (1.9, 28.0, 0), (4.5, 28.0, 0), (7.1, 28.0, 0), (13.0, 25.5, 180)):
        villa(c, hx, hy, a, 1.06, q)
    # угловой штамп
    c.drawRect(skia.Rect.MakeXYWH(14.6, 24.75, 5.9, 4.45), pt("12276a")), c.drawRect(skia.Rect.MakeXYWH(14.6, 24.75, 5.9, 4.45), pt(w, 1, 0.08))
    for j, s in enumerate(("БАНК «МЕГАПОЛИС»", "Посёлок для миллионеров", "Кредит 24 000 000 €", "Лист 1 из 3")):
        c.drawLine(14.6, 25.86 + 1.11 * j, 20.5, 25.86 + 1.11 * j, pt(w, 0.8, 0.04)) if j < 3 else None
        fit(c, s, 17.55, 25.32 + 1.11 * j, 0.46, 5.3, BLACK(), pt("ffffff"))
    c.drawPath(rr(0.35, 0.35, PW - 0.7, PH - 0.7, 0.1), pt(w, 0.95, 0.09)), c.drawPath(rr(0.55, 0.55, PW - 1.1, PH - 1.1, 0.1), pt(l, 0.7, 0.035))


def badge(n):
    def f(c):
        c.drawRect(skia.Rect.MakeWH(3, 3), pt("ffd23c"))
        lab(c, str(n), 1.5, 1.52, 1.75, kit.RUSSO(), pt("1a1426"))

    return f


def bead(P, W_, k, m, z):
    """Мокрая линия валиком: видна до доли k, на конце капля."""
    s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]
    n = max(3, int(np.searchsorted(s, k * s[-1])))
    p = P[:n]
    d = np.gradient(p, axis=0)
    d /= np.maximum(np.linalg.norm(d, axis=1, keepdims=True), 1e-9)
    e = np.stack([-d[:, 1], d[:, 0]], 1)
    w = W_[:n] * np.clip((np.arange(n) + 1) / 5, 0.2, 1)
    a = np.linspace(0, 2 * pi, 13)[:-1]
    R = np.zeros((n, 12, 3))
    R[:, :, :2] = p[:, None] + e[:, None] * (np.cos(a)[None, :, None] * w[:, None, None])
    R[:, :, 2] = z + np.sin(a)[None] * w[:, None] * 0.50
    return F.shell(R, m, Geo(), True, True).done()


def pero():
    """Ручка банка: шарик в нуле, корпус вдоль +z, сантиметры."""
    g = Geo()
    g.lathe([(0.030, 0.0), (0.050, 0.05), (0.066, 0.16), (0.155, 0.62)], PMET, n=28)
    g.lathe([(0.155, 0.62), (0.215, 0.70), (0.300, 1.62)], PGLD, n=36)
    g.lathe([(0.330, 1.64), (0.345, 1.72), (0.330, 1.80)], PMET, n=36)
    q = [(0.325, 1.82)]
    for i in range(9):  # кольца, за которые держат
        z = 1.98 + 0.27 * i
        q += [(0.368, z), (0.385, z + 0.05), (0.385, z + 0.14), (0.368, z + 0.19), (0.345, z + 0.205), (0.345, z + 0.255)]
    g.lathe(q + [(0.370, 4.50)], PGRP, n=36)
    g.lathe([(0.400, 4.52), (0.415, 4.58), (0.415, 4.70), (0.400, 4.76)], PGLD, n=36)
    g.lathe([(0.400, 4.78), (0.430, 5.4), (0.445, 6.6), (0.440, 7.5)], PBLU, n=36)
    g.lathe([(0.460, 7.52), (0.470, 7.58), (0.470, 7.90), (0.460, 7.96)], PGLD, n=36)
    g.lathe([(0.440, 7.98), (0.430, 10.5), (0.400, 12.6)], PBLU, n=36)
    g.lathe([(0.420, 12.62), (0.420, 12.90), (0.25, 13.0), (0.17, 13.02), (0.17, 13.7), (0.12, 13.8), (0, 13.8)], PGLD, n=36)
    g.box((0, 0.56, 10.7), (0.20, 0.07, 3.8), PGLD, ch=0.03)
    g.box((0, 0.50, 12.55), (0.20, 0.20, 0.22), PGLD, ch=0.03)
    g.lathe([(0, -0.12), (0.12, -0.06), (0.14, 0.03), (0.10, 0.12), (0, 0.15)], PGLD, T_(0, 0.53, 8.9), 14)
    return g.done()


def stand(d, spin=0.0):
    """Поворот: ось ручки вдоль d, зажим кверху."""
    d = unit(np.asarray(d, "f8"))
    y = unit(np.array([0, 0, 1.0]) - d * d[2])
    M = np.eye(4)
    M[:3, 0], M[:3, 1], M[:3, 2] = np.cross(y, d), y, d
    return M @ R_("z", spin)


def init():
    if _D:
        return _D
    D = _D
    tx = Tex(4096, 13800)
    tx.add("page", PW, PH, page, 150)
    x0, y0, w0, h0 = 6.6, SY - 2.9, 11.2, 4.2  # кусок у подписи подробнее: сюда камера смотрит в упор
    tx.add("near", w0, h0, lambda c: (c.translate(-x0, -y0), page(c)), 330)
    tx.add("fired", SW, SH, fired, 170)
    tx.add("plan", PW, PH, plan, 110)
    for i, im in enumerate(t02.cards()):
        h, w = im.shape[:2]
        tx.add(f"card{i}", w, h, lambda c, im=im: c.drawImage(pic(im), 0, 0), 1.0)
        tx.add(f"num{i}", 3, 3, badge(i + 1), 70)
    w, h = PW * CM, PH * CM
    x, y, k, _, _ = tx.r["page"]
    D["page"] = r01.sheetgrid(PAPR, w, h, Z1, (x, PW * k, y, PH * k), nx=8)
    D["back"] = r01.sheetgrid(PAPB, w, h, Z1 - 0.012, None, nx=8, up=-1)
    x, y, k, _, _ = tx.r["near"]
    D["near"] = r01.moved(r01.sheetgrid(PAPR, w0 * CM, h0 * CM, Z1 + 0.0015, (x, w0 * k, y, h0 * k), ny=24, nx=4), T_(*cm(x0 + w0 / 2, y0 + h0 / 2), 0))
    x, y = cm(8.2, SY - 0.12)
    P = desk.smooth([(a * CM + x, b * CM + y) for a, b in SIG], 14)
    d = np.gradient(P, axis=0)
    d /= np.maximum(np.linalg.norm(d, axis=1, keepdims=True), 1e-9)
    W_ = 0.0125 * (0.72 + 0.55 * np.clip(-d[:, 1], 0, 1))  # вниз линия жирнее
    D["ink"] = P, np.convolve(np.pad(W_, 6, "edge"), np.ones(13) / 13, "valid")
    s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]
    D["at"] = lambda k: np.array([np.interp(k * s[-1], s, P[:, 0]), np.interp(k * s[-1], s, P[:, 1])])
    x, y, k, _, _ = tx.r["fired"]
    D["print"] = r01.moved(r01.sheetgrid(PRNT, SW * CM, SH * CM, 0, (x, SW * k, y, SH * k), ny=24), T_(*PC, Z1 + 0.005) @ R_("z", 6))
    g = Geo()
    q = rnd(31)
    for i in range(38):  # капли, что остались на листе
        a, v = q.uniform(0, 2 * pi), q.uniform(1.02, 1.6)
        g.lathe([(0, 0.010), (0.7, 0.008), (1, 0)], REDW, T_(PC[0] + 2.4 * v * cos(a), PC[1] + 0.9 * v * sin(a), Z1 + 0.002) @ R_("z", math.degrees(a)) @ S_(*(np.array([1.5, 1.0, 1.0]) * q.uniform(0.008, 0.034)).tolist()), 12)
    D["spat"] = g.done()
    g = Geo()  # лист с планом под договором
    for i, (a, dx, dy) in enumerate(((1.4, 0.05, -0.05), (-0.7, -0.05, 0.03))):
        g.box((dx, dy, 0.03 + i * 0.035), (w, h, 0.03), EDGE, R_("z", a))
    g.box((0, 0, 0.10), (w, h, 0.03), EDGE)
    g.face([(-w / 2, -h / 2, 0.118), (w / 2, -h / 2, 0.118), (w / 2, h / 2, 0.118), (-w / 2, h / 2, 0.118)], PLAN, tx.full("plan"))
    for i, (rx, ry, a, r, L) in enumerate(((-0.9, 5.75, 4, 0.34, 6.4), (0.8, 6.55, -5, 0.30, 6.0))):  # рулоны чертежей за листом
        M = T_(rx, ry, r + 0.02) @ R_("z", a) @ R_("y", 90)
        g.lathe([(r * 0.60, -L / 2 + 0.02), (r * 0.92, -L / 2), (r, -L / 2 + 0.04), (r, L / 2 - 0.04), (r * 0.92, L / 2), (r * 0.60, L / 2 - 0.02)], ROLB if i == 0 else PAPB, M, 30)
        for e in (-1, 1):
            g.lathe([(0, 0), (r * 0.62, 0)], PGRP, M @ T_(0, 0, e * (L / 2 - 0.03)) @ (np.eye(4) if e > 0 else R_("x", 180)), 24)
            g.lathe([(r * 1.035, -0.05), (r * 1.035, 0.05)], REDF, M @ T_(0, 0, e * L * 0.27), 30)
    D["pile"] = g.done()
    ch = CW * 16 / 9
    for i in range(3):
        g = Geo()
        g.box((0, 0, 0.015), (CW + 0.10, ch + 0.10, 0.03), EDGE, ch=0.006)
        g.face([(-CW / 2, -ch / 2, 0.032), (CW / 2, -ch / 2, 0.032), (CW / 2, ch / 2, 0.032), (-CW / 2, ch / 2, 0.032)], PIC, tx.full(f"card{i}"))
        D["card", i] = g.done()
        g = Geo()  # красная рамка и номер
        b = 0.085
        for s_ in (-1, 1):
            g.box((s_ * (CW / 2 + b / 2), 0, 0.05), (b, ch + 2 * b, 0.10), REDF)
            g.box((0, s_ * (ch / 2 + b / 2), 0.05), (CW, b, 0.10), REDF)
        Q = T_(0, ch / 2 - 0.22, 0.03) @ R_("x", -16) @ R_("y", 9)  # канцелярская кнопка держит фотографию
        g.lathe([(0.012, 0.0), (0.014, 0.16)], PMET, Q, 10)
        g.lathe([(0, 0.14), (0.15, 0.15), (0.165, 0.19), (0.13, 0.22), (0.085, 0.25), (0.075, 0.38), (0.13, 0.44), (0.145, 0.48), (0.11, 0.52), (0, 0.53)], PINR, Q, 28)
        D["ring", i] = g.done()
        g = Geo()
        g.lathe([(0.40, 0), (0.40, 0.09), (0.36, 0.12)], YELB, None, 36)
        x, y, k, _, _ = tx.r[f"num{i}"]
        a = np.arange(36) / 36 * 2 * pi
        g.face([(0.36 * cos(b_), 0.36 * sin(b_), 0.12) for b_ in a], YELB, [(x + (1.5 + 1.3 * cos(b_)) * k, y + (1.5 - 1.3 * sin(b_)) * k) for b_ in a])
        D["num", i] = g.done()
    g = Geo()  # печать: подошва по размеру оттиска
    a, b = SW * CM, SH * CM
    g.box((0, 0, 0.09), (a * 0.99, b * 0.98, 0.18), RUBN, ch=0.04)
    for i in range(9):  # рифление по боку подошвы
        g.box((-a * 0.44 + a * 0.11 * i, -b * 0.49, 0.10), (0.05, 0.02, 0.10), stol.BRASS)
    g.box((0, 0, 0.27), (a * 1.035, b * 1.07, 0.09), stol.BRASS, ch=0.03)
    g.box((0, 0, 0.56), (a * 1.03, b * 1.06, 0.56), stol.WOODH, ch=0.13)
    for sx in (-1, 1):
        for sy in (-1, 1):
            g.lathe([(0.075, 0.84), (0.075, 0.87), (0, 0.885)], stol.BRASS, T_(sx * a * 0.45, sy * b * 0.40, 0), 14)
    g.lathe([(0.62, 0.82), (0.66, 0.94), (0.50, 1.04), (0.36, 1.12)], stol.BRASS, None, 40)
    g.lathe([(0.36, 1.10), (0.29, 1.5), (0.38, 2.1), (0.62, 2.7), (0.72, 3.15), (0.60, 3.6), (0.30, 3.84), (0, 3.90)], stol.WOODH, None, 40)
    g.lathe([(0.40, 2.12), (0.42, 2.16), (0.42, 2.24), (0.43, 2.28)], stol.BRASS, None, 40)
    D["stamp"] = g.done()
    D["pen"] = r01.moved(pero(), S_(CM * PENK))
    gt, gp = desktop()
    import gorod7

    sky, skp = gorod7.moskva()
    pl = Place(tx.done(), gt, gp, sky, skp, L=(-0.52, 0.40, 0.75), fog=(20, 34, 84, 60.0, 200.0, 1, 1), GW=np.full((256, 256), 255, "u1"), gw=(-100.0, 100.0, 256 / 200.0, 1.0), wet=0.10, hgt=8.0, dark=0.50)
    pl.tn = np.array([0.80, 0.82, 0.96])
    D["pl"] = pl
    return D


PC = cm(10.6, 15.6)  # середина оттиска


def desktop(papers=True):
    """Стол красного дерева с бумагами банка по краям; у каждой сцены свой расклад."""
    import sys
    import gorod7

    f = sys._getframe(1).f_code
    return gorod7.wood(3 + sum(map(ord, f.co_name + os.path.basename(f.co_filename))) % 11, papers)


def quake(g, t):
    """Лист вздрогнул: углы подпрыгнули и легли."""
    n = t - HIT
    if not 0 <= n < 0.6:
        return g
    v = g["V"].copy()
    d = np.hypot((v[:, 0] - PC[0]) / 3.5, (v[:, 1] - PC[1]) / 5.0)
    k = np.clip(d - 0.45, 0, 2) ** 1.5
    v[:, 2] += 0.55 * k * abs(sin(n * 13.0)) * exp(-n * 7.5)
    return dict(g, V=v)


END = HIT - 0.12  # дописано, ручка отрывается от листа


def wrote(t):
    """Доля подписи: в первом кадре строка пустая, перо только коснулось листа."""
    u = cl((t - 0.06) / (END - 0.06))
    return u + 0.022 * sin(2 * pi * 4 * u) * (1 - u)  # на поворотах рука тормозит


def pen(X, D, t, k):
    """Ручка пишет сама; от удара печати её отбрасывает со стола."""
    if t > HIT + 0.62:
        return
    a, b = D["at"](k), D["at"](cl(k + 0.05)) - D["at"](cl(k - 0.05))
    b = b / max(np.linalg.norm(b), 1e-6) * (t < END)
    d = np.array([0.62 - 0.05 * b[0], -0.16 - 0.05 * b[1], 0.84])  # наклон чуть гуляет за линией
    up = out(t, END, HIT - 0.02, 1.8)
    p = np.array([a[0], a[1], Z1 + 0.006]) + np.array([0.30, -0.12, 0.42]) * up
    M = T_(*p) @ stand(d, 25 + 10 * t)
    n = t - HIT
    if n > 0:  # толчок: подскочила, закувыркалась, улетела вправо
        c = 6.5 * CM * PENK
        q = np.array([5.2 * n + 9.0 * n * n, -1.6 * n, 4.6 * n - 5.0 * n * n])
        o = p + unit(d) * c
        M = T_(*(o + q)) @ R_("y", 330 * n) @ R_("z", 60 * n) @ T_(*-o) @ M
    X.add(D["pen"], M)


def s1(t):
    D = init()
    X = Heap()
    X.light((-3.4, 3.2, 6.8), "ffd49a", 21.0, 0.62, (0.44, -0.46, -0.77), 0.55)
    X.add(D["pile"])
    u = io_(t, *CURL)
    h = PH * CM
    r = 0.62 + 0.5 * u
    yc = -h / 2 - 0.02 + (h + 5.5) * u ** 1.35
    k = wrote(t)
    P_, W_ = D["ink"]
    d_ = min(wrote(t - 0.34), 0.999)  # высохшая часть лежит вровень с бумагой, у пера ещё блестит
    ink = [bead(P_, W_, k, WET, Z1 + 0.002)] if k > 0.004 else []
    if d_ > 0.02:
        ink = [bead(P_, W_ * [1.02], d_, DRY, Z1 + 0.0055)] + ink
    L = [D["page"], D["back"], D["near"], *ink] + ([D["print"], D["spat"]] if t >= HIT else [])
    if u < 0.999:
        for g in L:
            g = quake(g, t)
            if u > 0:
                v, n = r01.curl(g["V"], g["N"], yc, r)
                g = dict(g, V=v, N=n)
            X.add(g)
    tip = D["at"](k)
    pen(X, D, t, k)
    # карточки участков садятся на план, рамки щёлкают по одной
    for i in range(3):
        X.add(D["card", i], T_(CX[i], CY, 0.12))
        b = at("три участка") - 0.05 + 0.13 * i
        if t > b - 0.10:
            v = in_(t, b - 0.10, b, 2.0)
            z = 1.6 * (1 - v) + 0.10 * abs(sin(max(0, t - b) * 22)) * exp(-max(0, t - b) * 11)
            X.add(D["ring", i], T_(CX[i], CY, 0.12 + z) @ S_(1 + 0.25 * (1 - v)))
            X.add(D["num", i], T_(CX[i] - CW / 2 + 0.36, CY + CW * 8 / 9 - 0.36, 0.155 + z))
    # печать падает
    n = t - HIT
    z = 9.0 * (1 - in_(t, HIT - 0.24, HIT, 1.9)) if n < 0 else 13.0 * in_(t, HIT + 0.10, HIT + 0.38, 1.7)
    if t > HIT - 0.24 and z < 12.6:
        X.add(D["stamp"], T_(PC[0] + 0.10 * z, PC[1] + 0.12 * z, Z1 + 0.012 + z) @ R_("z", 6 + 1.4 * z) @ R_("x", 1.6 * z))
    if 0 <= n < 0.6:  # брызги краски
        q = rnd(8)
        for i in range(120):
            a, v, r_ = q.uniform(0, 2 * pi), q.uniform(2, 11), 0.012 + 0.040 * q.random() ** 2.4
            p = np.array([PC[0] + 2.35 * cos(a) + v * n * cos(a), PC[1] + 0.78 * sin(a) + v * n * sin(a), Z1 + 0.05 + q.uniform(2, 9) * n - 20 * n * n])
            if p[2] > Z1:
                X.ball(REDW, p, r_)
    # камера: в упор за линией → вверх к удару → лист целиком → в первый участок
    s = np.mean([D["at"](cl(k + e)) for e in np.linspace(-0.16, 0.16, 9)], 0)
    a1 = np.array([s[0] + 0.02, 0.6 * s[1] + 0.4 * (cm(0, SY - 0.5)[1]) + 0.02, Z1])
    m1 = np.array([0.3, (PC[1] + cm(0, SY)[1]) / 2 + 0.10, 0.0])
    up = io_(t, HIT - 0.46, HIT - 0.04)
    E = vlerp(tuple(a1 + [0.20 - 0.10 * t, -1.35, 0.74 + 0.10 * t]), tuple(m1 + [0.15, -3.0, 6.3]), up)
    A = vlerp(tuple(a1 + [0, 0.10, 0]), tuple(m1), up)
    w = io_(t, CURL[0] - 0.05, CURL[1])
    c1 = np.array([0.0, CY - 0.75, 0.12])
    E, A = vlerp(E, tuple(c1 + [0.10, -2.5, 9.5]), w), vlerp(A, tuple(c1), w)
    f, ro = mix(40, 44, up), mix(-7.0, -1.0, up) * (1 - w)
    v = io_(t, *DIVE)
    if v > 0:  # первая карточка ровно во весь кадр
        d = CW / 2 / math.tan(rad_(22))
        z = 0.152
        E, A = vlerp(E, (CX[0], CY - 0.001, z + d), v), vlerp(A, (CX[0], CY, z), v)
    sh = shake(t, [(HIT, 0.13, 4.0)])
    return D["pl"], X, (np.asarray(E) + sh * 0.5, np.asarray(A) + sh, f, ro * (1 - v)), ((0, 0, 0), 11.0), None


s1.build = init
SHOTS = [(s1, 0.0, None)]
DUR = NX

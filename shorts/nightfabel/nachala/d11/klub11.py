"""Большой клуб «Вуду»: танцпол на сотни человек, сцена с пультом, экран во всю стену, балконы, фермы с прожекторами, шар.
Единица — метр. Танцпол z = 0, балкон с нашим столиком у y = 0, сцена в сторону +y."""
from forma import *
from ploskiy import cam

BT = 0.46  # доля музыки
HX, HY, HZ = 13.0, 33.0, 11.5  # полуширина зала, где стена сцены, высота
STM = mat2("3a2c60", "221840", "0e0a22", "050410", "a88cff", "3c2c78", hard=0, hiw=0.5, line=0.35)
POLM = mat2("30244c", "1c1434", "0a0818", "04030c", "c0a0ff", "3c2c80", hard=0, hiw=0.8, line=0.2, ref=0.25)
FERM = mat2("8c90b8", "545884", "20223e", "0a0a18", "ffffff", "6c70b0", hard=0, hiw=0.9, line=0.35)
KORP = mat2("2c2c40", "181828", "0a0a12", "040408", "a8b0e0", "2c2c50", hard=0, hiw=0.7, line=0.35)
ROZ, GOL_, FIO, ZOL = lum("ff4fb4", 0.95), lum("4fdcff", 0.95), lum("a06cff", 0.95), lum("ffc45c", 0.95)
SVT = lum("ffffff", 1.0)
EKR = lum("ffffff", 0.50, tex=1)
TOL = lum("ffffff", 0.0, tex=1, cut=1)
STK = mat2("5c6cc0", "3c4898", "1c2050", "0c0c24", "ffffff", "7c8cff", hard=0, hiw=1.0, line=0.3, ref=0.35)
ZER = [mat2(a, b, c, "181438", "ffffff", b, hiw=1.0, line=0.25, hard=0, ref=0.2) for a, b, c in (("ffffff", "d0dcff", "6a7cc0"), ("e8c0ff", "a878e8", "4c3088"), ("a8e8ff", "60b0f0", "28509c"), ("ffc8ea", "f078bc", "84307c"))]
_K = {}
TW, TH = 1.3, 2.5  # лист одного человека, метры
RK = ("ff6cc4", "6ce4ff", "b48cff", "ffc870")
KRAY = 1.0  # сила света по краю силуэта
POZA = lambda i: i % 6  # кто как держит руки
TEL = ["7450ac", "4a2f80", "24174e", "140d30"]  # краска силуэтов сверху вниз


# ------------------------------------------------------------ люди со спины: тёмный силуэт, по краю свет сцены
def chelovek(c, i):
    """Один танцующий, 130 × 250 (сантиметры); ноги внизу листа."""
    q = rnd(300 + i)
    x0, y0 = 65, 246
    r1, r2 = RK[i % 4], RK[(i + 1) % 4]
    zh = i % 5 in (1, 3)
    b = q.uniform(17, 19) if zh else q.uniform(21, 24)  # плечи
    h = q.uniform(163, 172) if zh else q.uniform(172, 186)
    H_ = y0 - h  # макушка
    pl_ = H_ + 33  # линия плеч
    s_ = skia.Path()

    def sil(p):
        # туловище
        p.moveTo(x0 - 8, pl_ - 9)
        p.cubicTo(x0 - 10, pl_ - 2, x0 - b + 4, pl_ - 1, x0 - b, pl_ + 7)
        w = 13 if zh else 17
        p.cubicTo(x0 - b - 1, pl_ + 26, x0 - w, pl_ + 34, x0 - w, pl_ + 52)
        t = 20 if zh else 17
        p.cubicTo(x0 - w - 2, pl_ + 62, x0 - t, pl_ + 70, x0 - t, pl_ + 82)
        p.lineTo(x0 - t + 2, y0 - 44), p.lineTo(x0 - 15, y0), p.lineTo(x0 - 4, y0), p.lineTo(x0 - 1, y0 - 52)
        p.lineTo(x0 + 2, y0 - 52), p.lineTo(x0 + 5, y0), p.lineTo(x0 + 16, y0), p.lineTo(x0 + t - 2, y0 - 44)
        p.lineTo(x0 + t, pl_ + 82)
        p.cubicTo(x0 + t, pl_ + 70, x0 + w + 2, pl_ + 62, x0 + w, pl_ + 52)
        p.cubicTo(x0 + w, pl_ + 34, x0 + b + 1, pl_ + 26, x0 + b, pl_ + 7)
        p.cubicTo(x0 + b - 4, pl_ - 1, x0 + 10, pl_ - 2, x0 + 8, pl_ - 9)
        p.close()

    sil(s_)
    # руки: вверх, одна вверх, телефон, вниз
    poza = POZA(i)
    A = []
    U = lambda s, vy, k: [(x0 + s * (b - 3), pl_ + 7), (x0 + s * (b + 9 + 5 * k), pl_ - 14 - 6 * k), (x0 + s * (b + 1 - 8 * k), pl_ - 42 - vy)]
    D = lambda s: [(x0 + s * (b - 3), pl_ + 8), (x0 + s * (b + 5), pl_ + 36), (x0 + s * (b + 1), pl_ + 62)]
    B = lambda s: [(x0 + s * (b - 3), pl_ + 8), (x0 + s * (b + 11), pl_ + 32), (x0 + s * (b + 3), pl_ + 12)]
    if poza == 0:
        A = [U(-1, 16, q.random()), U(1, 12, q.random())]
    elif poza == 1:
        A = [U(1, 14, q.random()), B(-1)]
    elif poza == 2:
        A = [B(-1), B(1)]
    elif poza == 3:
        A = [U(-1, 8, 1.0), D(1)]
    elif poza == 4:
        A = [U(-1, 4, 0.2), U(1, 18, 0.9)]
    elif poza == 6:  # руки опущены
        A = [D(-1), D(1)]
    else:
        A = [D(-1), U(1, 2, 0.4)]
    ruki = skia.Path()
    for P in A:
        pa = skia.Paint(Style=skia.Paint.kStroke_Style, StrokeWidth=8.4 if zh else 10.2, StrokeCap=skia.Paint.kRound_Cap, StrokeJoin=skia.Paint.kRound_Join)
        k = skia.Path()
        k.moveTo(*P[0]), k.quadTo(*(np.array(P[1]) * 1.0), *P[2])
        o = skia.Path()
        pa.getFillPath(k, o)
        ruki = skia.Op(ruki, o, skia.PathOp.kUnion_PathOp)
        ruki = skia.Op(ruki, skia.Path().addCircle(P[2][0], P[2][1] - 3, 5.4), skia.PathOp.kUnion_PathOp)
    s_ = skia.Op(skia.Simplify(s_), ruki, skia.PathOp.kUnion_PathOp)
    # голова и волосы
    g = skia.Path()
    g.addOval(skia.Rect.MakeXYWH(x0 - 9.2, H_ + 2, 18.4, 25))
    v = i % 5
    if v == 1:
        g.addRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x0 - 12, H_, 24, 44), 10, 11))
    elif v == 3:
        g.addOval(skia.Rect.MakeXYWH(x0 - 10.6, H_ - 0.5, 21.2, 23)), g.addOval(skia.Rect.MakeXYWH(x0 - 6, H_ - 9, 12, 12))
    elif v == 0:
        g.addOval(skia.Rect.MakeXYWH(x0 - 10.2, H_, 20.4, 18))
    elif v == 4:
        g.addOval(skia.Rect.MakeXYWH(x0 - 12.6, H_ - 4, 25.2, 26))
    s_ = skia.Op(s_, skia.Simplify(g), skia.PathOp.kUnion_PathOp)
    s_ = skia.Op(s_, skia.Path().addRect(skia.Rect.MakeXYWH(x0 - 6, H_ + 20, 12, 12)), skia.PathOp.kUnion_PathOp)
    c.save()
    c.clipPath(s_, skia.ClipOp.kIntersect, True)
    c.drawRect(skia.Rect.MakeWH(130, 250), pt(sh=lin(0, H_ - 40, 0, y0 - 70, TEL)))
    # складки одежды
    for j in range(7):
        x = x0 + q.uniform(-14, 14)
        c.drawPath(kit.curve([(x, pl_ + q.uniform(12, 30)), (x + q.uniform(-6, 6), pl_ + 48), (x + q.uniform(-9, 9), pl_ + q.uniform(66, 90))]), pt("0c0820", 0.5, 1.3))
    # свет сцены по краю: слева один цвет, справа другой
    for dx, col in ((-1, r1), (1, r2)):
        o = skia.Path(s_)
        o.offset(-dx * 2.6, 2.6)
        k = skia.Op(s_, o, skia.PathOp.kDifference_PathOp)
        c.save()
        c.clipRect(skia.Rect.MakeXYWH(x0 - 200 if dx < 0 else x0, 0, 200, 250))
        c.drawPath(k, pt(col, 0.80 * KRAY, blur=0.7)), c.drawPath(k, pt("ffffff", 0.22 * KRAY, blur=0.2))
        c.restore()
    c.restore()


def didzhey(c):
    """Диджей за пультом, анфас против света, 130 × 250."""
    chelovek(c, 0)


# ------------------------------------------------------------ экран: четыре картинки, меняются под долю
def kadr_ekr(c, k, slovo=True):
    """Экран 32 × 15. slovo — с надписью «ВУДУ» или один узор."""
    R = skia.Rect.MakeWH(32, 15)
    B = (("2a0c5c", "0c0430"), ("5c0c50", "180430"), ("0c2c6c", "080830"), ("4c1070", "10042c"))[k]
    c.drawRect(R, pt(sh=skia.GradientShader.MakeRadial((16, 7.5), 18, [C(B[0]), C(B[1])])))
    a, b = (("ff5cc0", "62e8ff"), ("ffc45c", "ff4f8c"), ("62e8ff", "a06cff"), ("ff5cc0", "ffc45c"))[k]
    c.save()
    c.translate(16, 7.5)
    if k in (0, 2):  # лучи
        for i in range(24):
            c.save()
            c.rotate(15 * i + 4 * k)
            c.drawPath(poly([(0, 0), (22, -1.1), (22, 1.1)]), pt(a if i % 2 else b, 0.34))
            c.restore()
    else:  # кольца и ромбы
        for i in range(9, 0, -1):
            c.drawPath(ell(0, 0, 2.1 * i, 1.25 * i), pt(a if i % 2 else b, 0.55, 0.42))
        for i in range(14):
            q = rnd(40 + i + k)
            x, y, r = q.uniform(-15, 15), q.uniform(-7, 7), q.uniform(0.3, 0.8)
            c.drawPath(poly([(x - r, y), (x, y - 1.6 * r), (x + r, y), (x, y + 1.6 * r)]), pt(b, 0.75))
    c.restore()
    h = 6.4 if k != 1 else 7.4
    h *= min(1, 25 / lwid("ВУДУ", h, BLACK()))
    for o, col, al in ((0.34, "12062c", 1), (0, "ffffff" if k != 3 else "ffe08c", 1)) if slovo else ():
        lab(c, "ВУДУ", 16 + o, 7.6 + o, h, BLACK(), pt(col, al))
    if k == 2 and slovo:
        lab(c, "ВУДУ", 16, 7.6, h, BLACK(), skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=0.22, Color=C("ff5cc0", 1)))
    for i in range(33):  # швы панелей
        c.drawLine(i, 0, i, 15, pt("000000", 0.22, 0.05))
    for i in range(16):
        c.drawLine(0, i, 32, i, pt("000000", 0.22, 0.05))


def bok(c, k):
    """Боковая полоса экрана 4 × 15: столбик громкости."""
    c.drawRect(skia.Rect.MakeWH(4, 15), pt("0c0628"))
    n = (12, 8, 14, 6)[k]
    for i in range(16):
        on = i < n
        c.drawPath(rr(0.35, 15 - 0.92 * (i + 1), 3.3, 0.70, 0.12), pt(("62a0ff", "a06cff", "ff5cc0", "ffc45c")[min(3, i // 4)], 1 if on else 0.10))


# ------------------------------------------------------------ зал
def init(maks=3584):
    if "зал" in _K:
        return _K
    D = _K
    tx = D["tx"] = Tex(4096, maks)
    for i in range(10):
        tx.add(f"ч{i}", 130, 250, lambda c, i=i: chelovek(c, i), 1.55)
    for k in range(4):
        tx.add(f"э{k}", 32, 15, lambda c, k=k: kadr_ekr(c, k), 30), tx.add(f"б{k}", 4, 15, lambda c, k=k: bok(c, k), 24)
        tx.add(f"э{k + 4}", 32, 15, lambda c, k=k: kadr_ekr(c, k, False), 30)
    g = Geo()
    # пол, стены с рёбрами, потолок
    for i in range(-7, 7):
        for j in range(0, 19):
            quad(g, (2 * i, 2 * j - 2, 0.0), (1, 0, 0), (0, 1, 0), 1.98, 1.98, POLM)
    for s in (-1, 1):
        quad(g, (s * HX, HY if s < 0 else -3, 0), (0, -1 if s < 0 else 1, 0), (0, 0, 1), HY + 3, HZ, STM)
        for i in range(12):
            y = 0.4 + 2.8 * i
            rbox(g, (s * (HX - 0.14), y, HZ / 2), (0.34, 0.42, HZ), 0.05, STM, n=1)
            g.box((s * (HX - 0.33), y, HZ / 2), (0.05, 0.07, HZ - 0.6), ROZ if i % 2 else GOL_)
        # балконы: два яруса, борт со световой кромкой, стекло
        for n, z in enumerate((3.9, 7.3)):
            rbox(g, (s * (HX - 1.5), 13.5, z), (3.0, 25.0, 0.34), 0.05, STM, n=1)
            g.box((s * (HX - 3.02), 13.5, z), (0.05, 25.0, 0.12), GOL_ if n else ROZ)
            g.box((s * (HX - 3.0), 13.5, z + 0.62), (0.04, 25.0, 0.80), STK)
            g.box((s * (HX - 3.0), 13.5, z + 1.06), (0.09, 25.0, 0.06), FERM)
            for i in range(6):  # столики с лампами
                g.lathe([(0, 0.72), (0.34, 0.72), (0.34, 0.76), (0, 0.76)], KORP, T_(s * (HX - 1.9), 2.6 + 4.3 * i, z + 0.17), 14)
                g.lathe([(0.05, 0.76), (0.11, 0.98), (0.09, 1.10), (0, 1.12)], ZOL, T_(s * (HX - 1.9), 2.6 + 4.3 * i, z + 0.17), 10)
    quad(g, (-HX, HY, HZ), (1, 0, 0), (0, -1, 0), 2 * HX, HY + 3, STM)
    quad(g, (-HX, HY, 0), (1, 0, 0), (0, 0, 1), 2 * HX, HZ, STM)
    # сцена
    rbox(g, (0, HY - 3.0, 0.60), (18.0, 6.0, 1.2), 0.05, KORP, n=1)
    for i in range(36):
        g.box((-8.75 + 0.5 * i, HY - 6.03, 0.60), (0.30, 0.04, 0.80), (ROZ, FIO, GOL_, FIO)[i % 4])
    for s in (-1, 1):  # колонки
        for j in range(5):
            rbox(g, (s * 10.2, HY - 4.6, 0.62 + 1.10 * j), (1.9, 1.3, 1.04), 0.05, KORP, n=1)
            for e in (-1, 1):
                g.lathe([(0.40, 0), (0.42, 0.04), (0.36, 0.05), (0.16, -0.06), (0.10, 0.0), (0, 0.02)], FERM, T_(s * 10.2 + e * 0.46, HY - 5.26, 0.62 + 1.10 * j) @ R_("x", 90), 20)
    # пульт диджея
    rbox(g, (0, HY - 4.7, 1.75), (4.4, 1.1, 1.10), 0.06, KORP, n=2)
    for i in range(11):
        g.box((-2.0 + 0.4 * i, HY - 5.27, 1.75), (0.26, 0.03, 0.80), (GOL_, ROZ)[i % 2])
    for x in (-1.3, 1.3):
        g.lathe([(0.34, 0), (0.34, 0.05), (0, 0.05)], FERM, T_(x, HY - 4.7, 2.31), 24)
    # рама экрана
    for z, h in ((2.55, 0.16), (9.95, 0.16)):
        g.box((0, HY - 0.35, z), (16.4, 0.2, h), KORP), g.box((0, HY - 0.47, z), (16.4, 0.05, 0.05), ROZ)
    # фермы с прожекторами
    for y in (6.0, 13.0, 20.0, 26.0):
        for dy in (-0.22, 0.22):
            for dz in (0, 0.42):
                g.tube([(-HX + 0.4, y + dy, 10.0 + dz), (HX - 0.4, y + dy, 10.0 + dz)], 0.035, FERM, 6)
        for i in range(48):
            x = -HX + 0.6 + 0.515 * i
            g.tube([(x, y - 0.22, 10.0 + 0.42 * (i % 2)), (x + 0.515, y - 0.22, 10.42 - 0.42 * (i % 2))], 0.018, FERM, 4)
    D["зал"] = g.done()
    for k in range(8):
        g = Geo()
        y = HY - 0.45
        g.face([(-8.0, y, 2.6), (8.0, y, 2.6), (8.0, y, 9.9), (-8.0, y, 9.9)], EKR, tx.full(f"э{k}"))
        for j, x in enumerate((-10.9, 9.0)):
            g.face([(x, y, 6.2), (x + 1.9, y, 6.2), (x + 1.9, y, 10.4), (x, y, 10.4)], EKR, tx.full(f"б{(k + j) % 4}"))
        D["экран", k] = g.done()
    g = Geo()  # шар
    q = rnd(3)
    for i in range(18):
        a0, a1 = pi * i / 18, pi * (i + 1) / 18
        n = max(6, int(36 * sin((a0 + a1) / 2)))
        for j in range(n):
            b0, b1 = 2 * pi * (j + 0.05) / n, 2 * pi * (j + 0.95) / n
            f = lambda a, b: (sin(a) * cos(b), sin(a) * sin(b), cos(a))
            g.face([f(a1 - 0.01, b0), f(a1 - 0.01, b1), f(a0 + 0.01, b1), f(a0 + 0.01, b0)], ZER[int(q.integers(0, 4))])
    D["шар"] = g.done()
    # люди: (место, номер, рост, сдвиг доли)
    q, L_ = rnd(77), []
    for j in range(31):
        y = 1.9 + 0.80 * j
        for i in range(27):
            x = -9.6 + 0.74 * i + (0.37 if j % 2 else 0) + q.uniform(-0.12, 0.12)
            if q.random() < 0.07:
                continue
            L_.append((x, y + q.uniform(-0.16, 0.16), 0.0, int(q.integers(0, 10)), q.uniform(0.94, 1.06), q.uniform(0, 1), q.random() < 0.5))
    for s in (-1, 1):
        for z in (3.9 + 0.17, 7.3 + 0.17):
            for i in range(26):
                if q.random() < 0.25:
                    continue
                L_.append((s * (HX - 2.72 + q.uniform(0, 0.2)), 1.6 + 0.95 * i, z, int(q.integers(0, 10)), 0.96, q.uniform(0, 1), q.random() < 0.5))
    D["люди"] = np.array(L_, "f8")
    U = []
    for i in range(10):
        a = np.array(tx.full(f"ч{i}"), "f8")
        U.append(a)
    D["uv"] = np.array(U)
    sk = grad([(0, "0c0628"), (1, "1c0c40")])
    gt = np.full((64, 64, 3), 16, "u1")
    pl = Place(tx.done(), gt, (-32.0, 32.0, 1.0), sk, (180.0, 90.0, 0.02), L=(-0.30, -0.70, 0.65), fog=(74, 30, 128, 6.0, 74.0, 1, 1), GW=np.full((256, 256), 255, "u1"), gw=(-100.0, 100.0, 256 / 200.0, 1.0), wet=0.0, hgt=4.0, dark=0.46)
    pl.tn = np.array([0.72, 0.58, 1.0, 1.0, 0.5])
    D["pl"] = pl
    return D


def tolpa(X, t, E, t0=0.0, vol=1.0):
    """Танцпол и балконы: плоские силуэты, повёрнутые к камере, прыгают под долю."""
    D = _K
    A = D["люди"]
    d = E[:2] - A[:, :2]
    r = np.hypot(d[:, 0], d[:, 1])
    d = d / np.maximum(r[:, None], 1e-6)
    ux = np.stack([-d[:, 1], d[:, 0]], 1)  # вправо от зрителя
    b = (t - t0) / BT
    ph = b + A[:, 5] * 0.28
    fl = A[:, 2] > 1
    up = np.abs(np.sin(np.pi * ph)) ** 0.8 * np.where(fl, 0.05, 0.17) * vol
    sw = np.sin(np.pi * ph + A[:, 5] * 6) * np.where(fl, 0.05, 0.10) * vol
    s = A[:, 4]
    n = len(A)
    V = np.zeros((n, 4, 3))
    for k, (x, z) in enumerate(((-0.5, 0), (0.5, 0), (0.5, 1), (-0.5, 1))):
        w = x * TW * s + sw * z
        V[:, k, :2] = A[:, :2] + ux * w[:, None]
        V[:, k, 2] = A[:, 2] + z * TH * s + up - 0.03
    uv = D["uv"][A[:, 3].astype(int)].copy()
    m = A[:, 6] > 0.5
    uv[m] = uv[m][:, [1, 0, 3, 2]]
    N_ = np.repeat(np.concatenate([d, np.zeros((n, 1))], 1), 4, 0)
    T = (np.array([[0, 1, 2], [0, 2, 3]])[None] + 4 * np.arange(n)[:, None, None]).reshape(-1, 3)
    X.add(dict(V=V.reshape(-1, 3), N=N_, U=uv.reshape(-1, 2), T=T.astype("i4"), G=np.full(len(T), TOL, "i4"), O=np.repeat(np.arange(n), 2).astype("i4")))


FIX = [(x, y) for y in (6.0, 13.0, 20.0, 26.0) for x in (-9.0, -5.4, -1.8, 1.8, 5.4, 9.0)]


def zal(X, t, E, t0=0.0, ekr=None, shar=(0.0, 15.0, 8.6, 1.05)):
    """Собрать зал в кучу."""
    D = init()
    X.add(D["зал"])
    b = int((t - t0) / BT + 8)
    X.add(D["экран", b % 4 + 4 if ekr == "узор" else (b if ekr is None else ekr) % 4])
    X.add(D["шар"], T_(*shar[:3]) @ R_("z", 40 * t) @ S_(shar[3]))
    tolpa(X, t, np.asarray(E, "f8"), t0)
    # диджей: тот же лист, руки вверх
    u = D["uv"][0]
    k = 0.10 * abs(sin(pi * (t - t0) / BT))
    g = Geo()
    g.face([(-0.72, HY - 3.9, 1.15 + k), (0.72, HY - 3.9, 1.15 + k), (0.72, HY - 3.9, 3.85 + k), (-0.72, HY - 3.9, 3.85 + k)], TOL, [tuple(a) for a in u])
    X.add(g.done())
    # головы прожекторов
    for i, (x, y) in enumerate(FIX):
        X.ball((ROZ, GOL_, FIO, ZOL)[i % 4], (x, y - 0.1, 9.86), 0.13)
    p = ((t - t0) / BT) % 1.0
    X.light((0, HY - 6, 6), ("ff6cc4", "ffb060", "60c8ff", "ff80d0")[(b if ekr in (None, "узор") else ekr) % 4], 20, 1.0 - 0.3 * p), X.light((0, 15, 8), "a070ff", 14, 0.7), X.light((-9, 8, 7), "ff50b0", 9, 0.8), X.light((9, 8, 7), "50c8ff", 9, 0.8)


def luchi(v, t, t0=0.0, sila=1.0, zay=True):
    """Лучи с ферм: считаются от настоящих мест прожекторов."""
    w = cam(v)

    def pr(p):
        d = (np.asarray(p, "f8") - w.E) @ w.R.T
        return None if d[2] < 0.3 else (d[0] / d[2] * w.F + w.W / 2, w.H / 2 - d[1] / d[2] * w.F, d[2])

    def f(c, *_):
        b = (t - t0) / BT
        for i, (x, y) in enumerate(FIX):
            col = ("ff5cc0", "62e8ff", "a06cff", "ffc45c")[(i + int(b / 4)) % 4]
            if (i * 7 + int(b)) % 3 == 0:
                continue
            a, e = 0.75 * sin(t * (1.0 + 0.07 * i) + i * 1.7), 0.35 * cos(t * 0.9 + i)
            A, B = pr((x, y - 0.1, 9.86)), pr((x + 9.0 * a, y - 5.5 + 5 * e, 1.2))
            if A is None or B is None:
                continue
            d = np.array([B[0] - A[0], B[1] - A[1]])
            l = max(1.0, float(np.hypot(*d)))
            n = np.array([-d[1], d[0]]) / l
            r0, r1 = 0.10 / A[2] * w.F, 0.75 / B[2] * w.F
            P = [(A[0] - n[0] * r0, A[1] - n[1] * r0), (A[0] + n[0] * r0, A[1] + n[1] * r0), (B[0] + n[0] * r1, B[1] + n[1] * r1), (B[0] - n[0] * r1, B[1] - n[1] * r1)]
            sh = skia.GradientShader.MakeLinear([skia.Point(A[0], A[1]), skia.Point(B[0], B[1])], [C(col, 0.50 * sila), C(col, 0.16 * sila), C(col, 0.0)], [0, 0.5, 1])
            c.drawPath(poly(P), skia.Paint(AntiAlias=True, Shader=sh, BlendMode=skia.BlendMode.kPlus, MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 3.0)))
            c.drawPath(ell(A[0], A[1], 0.32 / A[2] * w.F, 0.32 / A[2] * w.F), skia.Paint(AntiAlias=True, BlendMode=skia.BlendMode.kPlus, Shader=skia.GradientShader.MakeRadial((A[0], A[1]), 0.32 / A[2] * w.F, [C("ffffff", 0.9 * sila), C(col, 0.0)])))
        if zay:
            r = rnd(8)
            for i in range(46):  # зайчики от шара
                x, y = (r.uniform(0, 1300) + t * 130 * (0.5 + r.random())) % 1300 - 110, r.uniform(80, 1500)
                c.drawPath(ell(x, y, r.uniform(6, 15), r.uniform(4, 10)), pt(("ffffff", "ffc0f0", "a0e4ff")[i % 3], r.uniform(0.08, 0.24)))

    return f


if __name__ == "__main__":
    pass

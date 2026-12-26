"""«Получишь завтра. Помучайся». Смотри внимательно: вон он, в зеркале. Живым ты его больше не увидишь."""
from forma import *
import kino, ulitsa11 as Ul, spina11 as Sp
import mixkit as MX, night, go
from beg10 import Zerk

T0 = at("«Получишь") - 0.05
POM = at("Помучайся")
T2 = at("Смотри внимательно: вон") - 0.05
STOP = at("зеркале. Живым") + 0.42  # встал
OBG = at("больше не") - 0.40  # чужая машина обходит его и встаёт за тобой
CX = -9.0
DUR = to("не увидишь") + 0.25


def kadr(t):
    return round(t * 60) / 60


def way(t):
    n = max(0.0, t - T0 + 0.16)
    return 1.6 * n + 4.4 * n * n


def bryzgi(c, v, t, put, x, z0=0.04, sila=1.0):
    """Вода из-под задних колёс: короткий веер капель и мелкая пелена за машиной. put(t) — где задняя ось."""
    kk = c.getTotalMatrix().getScaleX()
    w = go.View(*v[:3], int(round(W * kk)), int(round(H * kk)), v[3])
    F_, E_ = w.F / kk, w.E
    q = rnd(17)
    N_ = 420
    U_ = q.random((N_, 6))
    for i in range(N_):
        a = U_[i]
        life = 0.30 + 0.30 * a[0]
        ph = (t / life + a[1]) % 1.0
        b = t - ph * life
        if b < T0 - 0.15:
            continue
        s = -1 if i % 2 else 1
        n = ph * life
        sp = min(1.0, 0.35 + 0.5 * (b - T0 + 0.15))
        p = np.array([x + s * (0.80 + (0.25 + 1.0 * a[2]) * n), put(b) - 1.5 + (put(b + 0.02) - put(b)) / 0.02 * 0.35 * n - 2.0 * a[3] * n, z0 + (1.2 + 3.0 * a[4]) * sp * n - 4.9 * n * n])
        if p[2] < 0:
            continue
        d = w.R @ (p - E_)
        if d[2] < 0.6:
            continue
        X_, Y_ = W / 2 + F_ * d[0] / d[2], H / 2 - F_ * d[1] / d[2]
        r = (0.010 + 0.020 * a[5] ** 2) * F_ / d[2]
        c.drawCircle(float(X_), float(Y_), float(max(r, 0.7)), pt("e4eeff", 0.62 * sila * (1 - ph) ** 0.7))
    for i in range(16):  # пелена
        b = t - 0.035 * i
        if b < T0 - 0.1:
            break
        for s in (-1, 1):
            p = np.array([x + s * (0.80 + 0.02 * i), put(b) - 1.7, 0.10 + 0.020 * i])
            d = w.R @ (p - E_)
            if d[2] < 0.8:
                continue
            X_, Y_ = W / 2 + F_ * d[0] / d[2], H / 2 - F_ * d[1] / d[2]
            r = (0.16 + 0.030 * i) * F_ / d[2]
            c.drawPath(ell(float(X_), float(Y_), float(r * 1.3), float(r)), pt("b8ccf4", 0.10 * sila * (1 - i / 16), blur=float(r * 0.55)))


def s1(t):
    """Машина уходит в дождь, он остаётся: руки раскинуты, потом хватается за голову."""
    X = Heap()
    Ul.town(X)
    y = 3.0 + way(t)
    n = t - T0
    MX.drive(X, CX + 0.1, y, roll=-(y + 6 * exp(-2 * max(0, n))) / 0.35 * 57.3, brake=0.55, squat=1.8 * exp(-1.6 * max(0, n)), yaw=3.0 * sin(n * 7) * exp(-1.8 * max(0, n)))
    Ul.svet(X, 8, 1)
    Ul.potok(X, t, seed=9, n=22, hole=(CX, 8, 60), eye=(CX, 0), v0=9.0)
    k = cl(n / (T2 - T0))
    E = np.array([CX - 0.80 + 0.10 * k, -5.7 - 0.35 * k, 1.42]) + shake(t, [(T0, 0.03, 3.0)])
    A = E + np.array([0.05 + 0.015 * k, 1.0, -0.170])
    v = (E, A, 46, mix(-1.5, 0.5, k))
    kino.look(vin=0.36, con=0.16, sat=1.08, bloom=0.18)
    tq = kadr(t)
    op = io_(tq, POM - 0.12, POM + 0.34)
    P = (CX - 1.17, -2.72)

    def over(c, *a):
        if len(a) >= 2:
            c.save(), c.scale(1 / a[1], 1 / a[1]) if False else None
        kk = c.getTotalMatrix().getScaleX()
        bryzgi(c, v, t, lambda q: 3.0 + way(q), CX + 0.1)
        fig = lambda ppm, w, h: (lambda k_: Sp.Spina(Zerk(3.2, ppm, w, h), op=op, drozh=0.8 * sin(tq * 9) * (1 - op), naklon=1.5 * sin(tq * 3) + 2.0 * op, dysh=sin(tq * 9), kiv=4 * op + 2 * sin(tq * 5)).draw(k_))
        Sp.postavit(c, v, P, fig, ("ak", tq), temno=0.42)
        view = go.View(*v[:3], int(round(W * kk)), int(round(H * kk)), v[3])
        MX.rain(c, view, kk, t, n=420, seed=5, near=0.5, a=0.42)

    return [go.Layer((Ul.init()["pl"], X, v, ((CX, 5, 1), 15.0)), line=0.02, key=413), over]


s1.build = Ul.init


# ------------------------------------------------------------ он в зеркале
GW, GH, GR = 0.132, 0.092, 0.034  # стекло: половины ширины и высоты, скругление
CE = np.array([-1.052, 0.655, 1.040])  # середина стекла в осях машины
ZX = -7.52  # мир в зеркале перевёрнут: зеркало справа от машины
VX = -7.40  # где он бежит
SHAG = 1.55  # полных циклов бега в секунду
_Z = {}


def kray(w, h, r, n=10):
    P = []
    for cx, cz, a0 in ((w - r, h - r, 0), (-w + r, h - r, 90), (-w + r, -h + r, 180), (w - r, -h + r, 270)):
        for i in range(n):
            a = rad_(a0 + 90 * i / (n - 1))
            P.append((cx + r * cos(a), 0.0, cz + r * sin(a)))
    return np.array(P)


def korpus():
    """Корпус зеркала: чёрный глянцевый ободок, синяя капля сзади, полоска поворотника, ножка к двери."""
    if "к" in _Z:
        return _Z["к"]
    import wheels

    g = Geo()
    CH = Ul.CHER if hasattr(Ul, "CHER") else mat2("2c3048", "161a30", "080a18", "03040a", "9cb0e8", "20284c", hard=0, hiw=0.9, line=0.2)
    n = 96
    u = np.linspace(0, 2 * pi, n + 1)[:-1]

    def obod(w, h, e, y):
        c, s = np.cos(u), np.sin(u)
        return np.stack([w * np.sign(c) * np.abs(c) ** e, np.full(n, y), h * np.sign(s) * np.abs(s) ** e], -1)

    R = [obod(GW - 0.002, GH - 0.002, 0.46, 0.004), obod(GW + 0.001, GH + 0.001, 0.46, -0.006), obod(GW + 0.008, GH + 0.008, 0.47, -0.013), obod(GW + 0.015, GH + 0.015, 0.48, -0.008), obod(GW + 0.017, GH + 0.017, 0.48, 0.006)]
    for a, b in zip(R[:-1], R[1:]):
        g.loft(np.stack([np.r_[a, a[:1]], np.r_[b, b[:1]]]), CH) if False else None
        for i in range(n):
            j = (i + 1) % n
            g.face(np.array([a[i], a[j], b[j], b[i]]), CH)
    K = [(1.00, 0.006), (1.012, 0.022), (1.0, 0.050), (0.93, 0.085), (0.78, 0.115), (0.50, 0.135), (0.12, 0.142)]
    for (k0, y0), (k1, y1) in zip(K[:-1], K[1:]):
        a, b = obod((GW + 0.017) * k0, (GH + 0.017) * k0, 0.50, y0), obod((GW + 0.017) * k1, (GH + 0.017) * k1, 0.50, y1)
        for i in range(n):
            j = (i + 1) % n
            g.face(np.array([a[i], a[j], b[j], b[i]]), wheels.PAINT)
    _Z["к"] = g.done()
    return _Z["к"]


TEM = (mat2("30344c", "1a1e34", "0c0e20", "04050c", "8c9cd8", "242c50", hard=0, hiw=0.7, line=0.25),) * 2


def rel(t):
    """Сколько до него, м: бежит изо всех сил, но машина быстрее."""
    n = t - T2
    m = max(0.0, t - STOP)
    return 5.2 + 1.05 * n + 0.50 * n * n + 2.7 * min(m, 0.5) ** 2 * 2 + 5.4 * max(0.0, m - 0.5)


def chel(t):
    """Вадим на этот миг: бежит, задыхается, встаёт."""
    import beg11 as Be

    n = t - T2
    b = io_(t, STOP - 0.10, STOP + 0.40)
    ph = 0.62 + SHAG * (min(t, STOP) - T2) + 0.20 * b
    P = dict(mouth="sad", open=0.75 - 0.25 * b, bi=-0.55, bo=0.35, by=-0.2, furrow=0.5, nod=0.6 * sin(4 * pi * ph) * (1 - b) + 0.9 * b, tilt=0.035 * sin(2 * pi * ph) * (1 - b), look=0.03, talk=0.7 * abs(sin(t * 6.3)))
    return lambda ppm, w, h: (lambda c: Be.Beg(Be.Zerk(max(rel(t), 1.5), ppm, w, h), ph, b=b, P=P, naklon=2.0 * sin(2 * pi * ph) * (1 - b), vdoh=(0.5 + 0.5 * sin(t * 10)) * (0.4 + 0.6 * b), zadyh=0.5 + 0.5 * sin(t * 10), rim="ffd8a0").draw(c))


_KAP = rnd(41).random((150, 6))


def s2(t):
    import wheels

    D = Ul.init()
    n = t - T2
    k = cl(n / (DUR - T2))
    q = io_(k, 0, 1)
    y = 24.0 + 6.55 * n + 0.50 * n * n
    X = Heap()
    Ul.town(X)
    Y = Heap()
    M = MX.drive(Y, CX, y, roll=-y / 0.35 * 57.3, brake=0.0, squat=-0.4)
    Ul.svet(X, y + 12, 1), Ul.svet(Y, y + 6, 1, 0.16)
    Ul.potok(X, t, seed=9, n=24, hole=(CX, y, 40), eye=(CX, y), v0=8.0)
    c0 = (M @ np.array([*CE, 1.0]))[:3]
    Y.add(korpus(), T_(*c0))
    Y.light(c0 + [-1.4, -1.2, 0.9], "ffc27a", 4.0, 0.55)
    s = 0.0009 * np.array([sin(t * 47), 0, sin(t * 61 + 1)])
    E = c0 + vlerp((-0.055, -0.450, 0.070), (-0.012, -0.315, 0.022), q) + s
    A = c0 + vlerp((0.018, 0, -0.052), (0.0, 0.0, -0.030), q)
    ug = mix(45.0, 35.0, q)
    v = (E, A, ug, mix(2.5, -0.8, q))
    G_ = go.View(E, A, ug, W, H, v[3])
    gx, gy, _ = MX.p2(G_, 1.0, c0[None] + kray(GW, GH, GR))
    ce = MX.p2(G_, 1.0, c0)
    fm = mix(37.0, 25.0, io_(k, 0.0, 0.9))
    fw = 540 / math.tan(rad_(fm / 2))
    r_ = rel(t)
    Em = np.array([ZX, y, 1.15])
    aim = unit(np.array([VX - ZX, -r_, mix(1.06, 0.90, k) - 1.15]))
    ax, ay = math.atan2(float(ce[0]) - 540, fw), math.atan2(960 - float(ce[1]), fw)
    yaw, pit = math.atan2(aim[0], aim[1]) - ax, math.asin(aim[2]) - ay
    vm = (Em, Em + np.array([sin(yaw) * cos(pit), cos(yaw) * cos(pit), sin(pit)]), fm, v[3] + 0.4 * sin(t * 31) * (1 - k))
    # мир за спиной
    B_ = Heap()
    Ul.town(B_), Ul.svet(B_, y - 14, 1)
    MX.drive(B_, CX, y - 0.66, roll=y / 0.35 * 57.3, brake=0.7, squat=-0.6)
    w = cl((t - OBG) / 1.05)  # обходит его и встаёт за тобой
    zad = mix(46.0, 11.0, w**0.8) if w > 0 else 46.0 + 10.0 * (OBG - t)
    xo = mix(-3.9, VX - 0.05, io_(w, 0.52, 0.95))
    for x_, o, kk, p_, f_ in ((xo, zad, "van", 0, True), (-4.0, 74 + 2 * n, "sedan", 4, False), (-11.4, 58 + 3 * n, "sedan", 2, False), (-7.7, 92 + 2 * n, "wagon", 3, False)):
        wheels.car(D["tx"], B_, kk, T_(x_, y - o, 0) @ R_("z", -9 * sin(pi * io_(w, 0.45, 1.0)) if f_ else 0), roll=t * 900, paint=TEM if f_ else night.street()["pcar"][p_], far=o > 34 and not f_)
        B_.light((x_, y - o + 4.4, 0.7), "fff0c8", 9.0, 0.75)
    clip = list(zip(gx.tolist(), gy.tolist()))
    g_ = poly(clip)
    kino.look(vin=0.36, con=0.16, sat=1.08, bloom=0.20)
    tq = kadr(t)
    fary = [(xo, zad, 1.0)] + [(-4.0, 74 + 2 * n, 0.45), (-11.4, 58 + 3 * n, 0.5), (-7.7, 92 + 2 * n, 0.4)]

    def svet_far(c, vm_, kk, blizhe):
        """Фары в дожде: ореол и блик на мокрой дороге. blizhe — только те, что ближе него."""
        for x_, o, a_ in fary:
            if (o < r_) != blizhe:
                continue
            for sx in (-0.47, 0.47) if a_ == 1.0 else (-0.62, 0.62):
                hx, hy, hd = MX.p2(vm_, kk, np.array([x_ + sx, y - o + 2.62, 0.68]))
                if hd < 0.5:
                    continue
                R = min(760.0, 1500.0 / float(hd) ** 0.72) * a_ * (1 + 1.5 * io_(w, 0.72, 1.0) * (a_ == 1.0))
                c.drawCircle(float(hx), float(hy), R, skia.Paint(AntiAlias=True, Shader=skia.GradientShader.MakeRadial((float(hx), float(hy)), R, [C("fff4d8", 1.0), C("ffe2a4", 0.62), C("ffc87c", 0.24), C("ffb868", 0.0)], [0, 0.10, 0.36, 1]), BlendMode=skia.BlendMode.kScreen))
                if a_ == 1.0 and hd < 24:  # лучи от фар на мокром стекле
                    for j in range(7):
                        g_a, L_ = 0.35 + j * 0.449 + 0.12 * sx, R * (0.34 + 0.34 * ((j * 37) % 10) / 10)
                        for e in (-1, 1):
                            c.drawLine(float(hx), float(hy), float(hx) + e * L_ * cos(g_a), float(hy) + e * L_ * sin(g_a), skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=9.0, Shader=skia.GradientShader.MakeRadial((float(hx), float(hy)), L_, [C("fff4d8", 0.30), C("ffe2a4", 0.0)], [0, 1]), BlendMode=skia.BlendMode.kScreen))

    def bort(c, view, kk_, *_):
        """Вода на крыле и двери: бусины сидят, крупные сползают назад от ветра."""
        q_ = rnd(77).random((520, 5))
        c.save(), c.scale(1 / kk_, 1 / kk_)
        for i, (a_, b_, r0, e_, h_) in enumerate(q_):
            yy = 0.42 + 1.75 * a_
            if i % 9 == 0:
                yy = 0.42 + (1.75 * a_ - 0.55 * n * (0.4 + e_)) % 1.75
            zz = 0.40 + 0.50 * b_
            xx = -0.962 + 0.030 * (zz - 0.62) ** 2 * 10 * (1 if zz > 0.62 else 0.4) + 0.05 * max(0.0, yy - 1.3)
            P = np.array([CX + xx - 0.004, y + yy, zz])
            X_, Y_, d_ = MX.p2(view, 1.0, P)
            if d_ < 0.25:
                continue
            R = (0.0016 + 0.0042 * r0**3) * view.F / float(d_)
            if R < 0.5:
                continue
            x_, y_ = float(X_), float(Y_)
            c.drawPath(ell(x_, y_, R * 0.62, R), pt(sh=lin(x_, y_ - R, x_, y_ + R, [C("050a24", 0.55), C("2c4ca8", 0.30), C("dcebff", 0.75)], [0, 0.55, 1])))
            c.drawPath(ell(x_ - R * 0.16, y_ - R * 0.40, R * 0.16, R * 0.20), pt("ffffff", 0.90))
        c.restore()

    def glass(c):
        kk = c.getTotalMatrix().getScaleX()
        w_, h_ = int(round(W * kk)), int(round(H * kk))
        vm_, view = go.View(*vm[:3], w_, h_, vm[3]), go.View(*v[:3], w_, h_, v[3])
        c.save(), c.clipPath(g_, doAntiAlias=True)
        svet_far(c, vm_, kk, False)
        if not (w > 0.80):
            Sp.postavit(c, vm, (VX, y - r_), chel(tq), ("б", tq), rost=1.75, ten=0.55, otr=0.34, temno=0.40)
        for i in range(9):  # вода из-под ног: мелкая, на каждый шаг
            b_ = T2 - 0.30 + (i + 0.45) * 0.5 / SHAG
            u = t - b_
            if 0 < u < 0.28 and b_ < STOP - 0.1:
                MX.spray(c, vm_, kk, u, (VX + 0.09 * (-1) ** i, y - r_ + 0.10, 0.02), (0.1, -1, 0), n=int(34 * (1 - u / 0.28)), seed=8 + i, sp=1.5, life=0.26, a=0.55)
        svet_far(c, vm_, kk, True)
        MX.rain(c, vm_, kk, t, v=(0, 9, 0), n=320, seed=4, near=0.6, a=0.42)
        x0, x1, y0, y1 = min(gx), max(gx), min(gy), max(gy)
        c.drawPaint(pt(sh=lin(float(x0), float(y0), float(x1), float(y1), [C("7fa4ff", 0.13), C("7fa4ff", 0.02), C("0a1030", 0.16)], [0, 0.45, 1])))
        for i, (a_, b_, r0, vv, e_, h_) in enumerate(_KAP):  # капли на стекле, крупные ползут
            big = i % 7 == 0
            R0 = (0.0024 + 0.0014 * r0) if big else 0.0005 + 0.0016 * r0**2
            P = np.array([(a_ - 0.5) * 2 * GW, -0.001, (0.5 - (b_ + 0.035 * vv * n * big) % 1.0) * 2 * GH])
            X_, Y_, _ = MX.p2(view, kk, c0[None] + np.array([P, P + [0, 0, R0]]))
            q_, px, py = float(Y_[0] - Y_[1]), float(X_[0]), float(Y_[0])
            if abs(px - float(ce[0])) < 150 and abs(py - float(ce[1])) < 300:
                continue
            c.drawPath(ell(px, py, q_ * 0.92, q_), pt(sh=lin(px, py - q_, px, py + q_, [C("0a1230", 0.66), C("33508c", 0.24), C("e6f0ff", 0.66)], [0, 0.55, 1])))
            c.drawPath(ell(px - q_ * 0.28, py - q_ * 0.32, q_ * 0.20, q_ * 0.25), pt("ffffff", 0.95))
        P = [c0 + np.array([a_, -0.0012, b_]) for a_, b_ in ((-0.080, -0.083), (0.080, -0.083), (0.080, -0.0732), (-0.080, -0.0732))]
        MX.pic(c, view, kk, P, 196, 12, lambda c_: lab(c_, "ПРЕДМЕТЫ В ЗЕРКАЛЕ БЛИЖЕ, ЧЕМ КАЖУТСЯ", 98, 6, 4.6, BOLD(), pt("eef4ff", 0.55)))
        c.drawPath(g_, pt("050816", 0.75, 22, blur=9))
        c.restore()
        c.drawPath(g_, pt("0a0e20", 1, 7))
        c.drawPath(g_, pt(sh=lin(float(x0), float(y0), float(x1), float(y1), [C("cfe0ff", 0.95), C("5a74b0", 0.7), C("1a2448", 0.8), C("ff8a70", 0.8)], [0, 0.35, 0.7, 1]), w=2.6))
        MX.rain(c, view, kk, t, v=(0, 9, 0), n=200, seed=2, near=0.5, a=0.36)

    return [go.Far((D["pl"], X, v, ((CX, y + 14, 2), 26.0)), soft=1.8), go.Near((D["pl"], Y, v, ((c0[0], c0[1] + 0.3, 0.9), 2.6), None, bort), line=0.004, key=414), go.Layer((D["pl"], B_, vm, ((ZX, y - 9, 2), 16.0)), clip=clip, S=1024, line=0.02, key=415), glass]


s2.build = Ul.init
SHOTS = [(s1, T0, None), (s2, T2, ("рывок", 1.0, 0.2, 0.18))]
import baza

TITLES = [(q, min(e, DUR)) for q, e in baza.TITLES if T0 - 0.1 < q[0][1] < DUR - 0.1]
top = lambda c, t: None

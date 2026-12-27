"""«Получишь завтра. Помучайся». Смотри внимательно: вон он, в зеркале. Живым ты его больше не увидишь."""
from forma import *
import kino, ulitsa11 as Ul, spina11 as Sp, salon11 as Sa, gruz11 as Gr
import mixkit as MX, night, go
from beg10 import Zerk
from p17 import mashina, fonari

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


# ------------------------------------------------------------ он в луже: тень, отражение, круги
SHAGN = T0 + 0.42  # поставил ногу и встал
PV = np.array([CX - 0.62, -2.72])  # где стоит


def _vid(c, v):
    kk = c.getTotalMatrix().getScaleX()
    return kk, go.View(*v[:3], int(round(W * kk)), int(round(H * kk)), v[3])


def ovaly(c, view, kk, L, col, w=2.2):
    """Круги на воде: [(x, y, радиус, прозрачность)] в метрах."""
    for x, y, r, a in L:
        q = np.linspace(0, 2 * pi, 25)
        X_, Y_, Z_ = MX.p2(view, kk, np.stack([x + r * np.cos(q), y + r * np.sin(q), 0 * q], -1))
        if min(Z_) < 0.3 or a < 0.02:
            continue
        p = poly(list(zip(X_.tolist(), Y_.tolist())))
        c.drawPath(p, pt("0a1238", 0.55 * a, w * 1.6)), c.save(), c.translate(0, -1.4), c.drawPath(p, pt(col, a, w)), c.restore()


def luzha(c, v, t, C, rx, ry, fig=None, seed=3.0, tem=0.16):
    """Лужа: в ней перевёрнутая улица и он сам, по воде круги от дождя. C — середина на земле, fig — (рисунок, ox, oy, ppm, место)."""
    kk, view = _vid(c, v)
    a = np.linspace(0, 2 * pi, 73)[:-1]
    r = 1 + 0.10 * np.sin(3 * a + seed) + 0.07 * np.sin(5 * a + 2 * seed) + 0.045 * np.sin(9 * a + 3 * seed) + 0.03 * np.sin(14 * a + seed)
    X_, Y_, Z_ = MX.p2(view, kk, np.stack([C[0] + rx * r * np.cos(a), C[1] + ry * r * np.sin(a), 0 * a], -1))
    if min(Z_) < 0.12:
        return
    g = poly(list(zip(X_.tolist(), Y_.tolist())))
    yh = float(MX.p2(view, kk, np.array([v[0][0], v[0][1] + 4000.0, 0.0]))[1])
    im = c.getSurface().makeImageSnapshot()
    y0, y1 = max(0.0, float(min(Y_))), min(1920.0, float(max(Y_)))
    c.drawPath(g, pt("060a22", 0.55, 9, blur=7))
    n = 44
    for k in range(n):  # вода чуть качает картинку: полосы со сдвигом
        a_, b_ = y0 + (y1 - y0) * k / n, y0 + (y1 - y0) * (k + 1) / n
        dx = (1.2 + 5.0 * k / n) * sin(k * 0.9 + t * 7.0) * 0.8
        c.save(), c.clipPath(g, doAntiAlias=True), c.clipRect(skia.Rect.MakeLTRB(0, a_ - 0.4, 1080, b_ + 0.4))
        c.save(), c.translate(dx, 2 * yh), c.scale(1 / kk, -1 / kk), c.drawImage(im, 0, 0, skia.SamplingOptions(skia.FilterMode.kLinear), skia.Paint(Alphaf=0.92)), c.restore()
        if fig is not None:
            i_, ox, oy, ppm, A, m, ug = fig
            q = m / ppm
            c.save(), c.translate(float(A[0]) + dx, float(A[1])), c.rotate(-ug), c.scale(q, -q), c.drawImage(i_, -ox, -oy, skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear), skia.Paint(Alphaf=0.86)), c.restore()
        c.restore()
    c.save(), c.clipPath(g, doAntiAlias=True)
    c.drawPaint(pt(sh=lin(0, y0, 0, y1, [C_("0a1440", tem * 0.4), C_("050a28", tem * 2.6)])))
    c.drawPath(g, pt("dfeaff", 0.55, 3.0, blur=0.8))
    c.restore()


C_ = lambda col, a: C(col, a)


def krugi(t, C, rx, ry, n=60, seed=5, t0=None):
    """Капли бьют в лужу: расходящиеся круги."""
    L = []
    for i, (a, b, o, e) in enumerate(rnd(seed).random((n, 4))):
        T_k = 0.46 + 0.22 * e
        j = math.floor(t / T_k + o)
        ph = (t / T_k + o) % 1.0
        x, y = (a + 0.618 * j) % 1.0 * 2 - 1, (b + 0.414 * j) % 1.0 * 2 - 1
        if x * x + y * y > 0.92:
            continue
        L.append((C[0] + x * rx, C[1] + y * ry, 0.010 + 0.085 * ph**0.8, 0.70 * (1 - ph) ** 1.3))
    return L


def stoit(c, v, p, fig, key, rost=1.65, temno=0.0, h0=0.42):
    """Рисунок в мир без отражения: сам рисунок и всё, что нужно луже. → (картинка, ox, oy, ppm, место, точек в метре, наклон)"""
    kk, view = _vid(c, v)
    X_, Y_, Z_ = MX.p2(view, kk, np.array([[p[0], p[1], 0.0], [p[0], p[1], rost]]))
    A, B = np.array([X_[0], Y_[0]], "f8"), np.array([X_[1], Y_[1]], "f8")
    m = float(np.linalg.norm(B - A) / rost)
    F_ = Sp._F
    if key not in F_:
        while len(F_) > 6:
            F_.pop(next(iter(F_)))
        ppm = max(60.0, min(1400.0, m * kk))
        w, h = int(2.6 * ppm), int(3.5 * ppm)
        a = np.zeros((h, w, 4), "u1")
        sf = skia.Surface.MakeRasterDirect(skia.ImageInfo.Make(w, h, skia.kBGRA_8888_ColorType, skia.kPremul_AlphaType), a)
        k = sf.getCanvas()
        fig(ppm, w, h)(k)
        if temno:
            y0, y1 = h / 2 - (1.95 - h0) * ppm, h / 2 + h0 * ppm
            k.drawRect(skia.Rect.MakeWH(w, h), skia.Paint(BlendMode=skia.BlendMode.kSrcATop, Shader=skia.GradientShader.MakeLinear([(0, y0), (0, y1)], [Sp.argb("16245c", 0.25 * temno), Sp.argb("080c30", temno)])))
        sf.flushAndSubmit()
        F_[key] = skia.Image.fromarray(a, colorType=skia.kBGRA_8888_ColorType, alphaType=skia.kPremul_AlphaType, copy=True), w / 2, h / 2 + h0 * ppm, ppm
    im, ox, oy, ppm = F_[key]
    return im, ox, oy, ppm, A, m, math.degrees(math.atan2(B[0] - A[0], A[1] - B[1]))


def s1(t):
    """Машина рванула; он успел сделать шаг и встал в луже. Руки раскинуты, потом хватается за голову."""
    X = Heap()
    Ul.town(X)
    y = 3.0 + way(t)
    n = t - T0
    MX.drive(X, CX + 0.35, y, roll=-(y + 6 * exp(-2 * max(0, n))) / 0.35 * 57.3, brake=0.55, squat=1.8 * exp(-1.6 * max(0, n)), yaw=3.0 * sin(n * 7) * exp(-1.8 * max(0, n)))
    Ul.svet(X, 8, 1)
    Ul.potok(X, t, seed=9, n=22, hole=(CX, 8, 60), eye=(CX, 0), v0=9.0)
    k = cl(n / (T2 - T0))
    E = np.array([CX - 0.22 - 0.04 * k, PV[1] - 2.95 + 0.30 * io_(k, 0, 1), 0.46 - 0.06 * k]) + shake(t, [(T0, 0.022, 3.0), (SHAGN, 0.006, 6.0)])
    A = E + np.array([0.030 - 0.02 * k, 1.0, 0.128 + 0.012 * k])
    v = (E, A, 46, 0.0)
    kino.look(vin=0.36, con=0.16, sat=1.08, bloom=0.18)
    tq = kadr(t)
    be = 1 - io_(tq, T0 - 0.02, SHAGN + 0.06)  # последний шаг за машиной
    op = io_(tq, POM - 0.10, POM + 0.32)
    P = (float(PV[0]), float(PV[1] - 0.70 * (1 - out(tq, T0 - 0.10, SHAGN + 0.04, 2.0))))
    kr = max(0.0, 1 - max(0.0, n) / 1.1)  # красный свет фонарей на нём гаснет с расстоянием
    Lc, Lx, Ly = np.array([PV[0] + 0.22, PV[1] - 0.42]), 1.06, 0.92

    def over(c, *a):
        bryzgi(c, v, t, lambda q: 3.0 + way(q), CX + 0.35)
        ge = lambda ppm, w, h: (lambda k_: Sp.Spina(Zerk(max(2.2, P[1] - float(E[1])), ppm, w, h, 0.42), op=op, beg=be, shag=0.36 + 1.25 * (min(tq, SHAGN) - T0), dysh=0.5 * sin(tq * 6) * (1 - be), kiv=3.5 * op, rim=cmix("8fb4ff", "ff5a4c", 0.85 * kr), warm=cmix("ffcc8c", "ff8a5c", 0.6 * kr)).draw(k_))
        fi = stoit(c, v, P, ge, ("ak", tq), temno=0.38)
        im, ox, oy, ppm, A_, m, ug = fi
        kk, view = _vid(c, v)
        q = m / ppm
        # на асфальте вокруг лужи — мутное отражение и тень к нам: свет фонарей машины впереди
        c.save(), c.translate(*map(float, A_)), c.scale(q, -q), c.drawImage(im, -ox, -oy, skia.SamplingOptions(skia.FilterMode.kLinear), skia.Paint(Alphaf=0.30, ImageFilter=skia.ImageFilters.Blur(0.012 * ppm, 0.045 * ppm))), c.restore()
        luzha(c, v, t, Lc, Lx, Ly, fi)
        L = krugi(t, Lc, Lx * 0.95, Ly * 0.95)
        for sx, t_, s_ in ((-0.11, T0 + 0.10, 0.6), (0.11, SHAGN, 1.0), (-0.11, SHAGN + 0.10, 0.7)):  # волны от ботинок
            for j in range(3):
                u = t - t_ - 0.10 * j
                if 0 < u < 0.9:
                    L.append((P[0] + sx, P[1] - 0.02, 0.07 + 0.62 * u * s_, 0.85 * s_ * (1 - u / 0.9) ** 1.4 * (1 - 0.25 * j)))
        c.save()
        ovaly(c, view, kk, L, "e8f0ff")
        c.restore()
        for sx in (-0.125, 0.125):  # тёмное пятно там, где подошва касается воды
            for r, a_ in ((0.095, 0.80), (0.145, 0.38)):
                qq = np.linspace(0, 2 * pi, 21)
                X_, Y_, _ = MX.p2(view, kk, np.stack([P[0] + sx + r * np.cos(qq), P[1] - 0.03 + 1.25 * r * np.sin(qq), 0 * qq], -1))
                c.drawPath(poly(list(zip(X_.tolist(), Y_.tolist()))), pt("02040e", a_ * (1 - 0.6 * be), blur=3.0 if r < 0.12 else 8.0))
        c.save(), c.translate(*map(float, A_)), c.rotate(ug), c.scale(q, q), c.drawImage(im, -ox, -oy, skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear), None), c.restore()
        u = t - SHAGN
        for sx, u_, n_ in ((0.12, u, 90), (-0.12, u - 0.10, 50), (-0.12, t - T0 - 0.08, 60)):  # всплеск из-под ботинка
            if 0 < u_ < 0.34:
                MX.spray(c, view, kk, u_, (P[0] + sx, P[1] + 0.04, 0.02), (0.75 * np.sign(sx), 0.30, 0.55), n=int(n_ * (1 - u_ / 0.34)) + 6, seed=11 + int(sx > 0), sp=1.5, life=0.24, a=0.70, spread=0.9)
        MX.rain(c, view, kk, t, n=460, seed=5, near=0.5, a=0.46)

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


def dver():
    """Дверь глазами водителя: чёрная косынка с динамиком, хром у стекла, уплотнитель, кнопка замка, ножка зеркала."""
    if "д" not in _Z:
        g = Geo()
        x = -0.800
        P = [(x, 1.02, 0.955), (x, 0.60, 0.955), (x + 0.012, 0.615, 0.995), (x + 0.045, 0.70, 1.095), (x + 0.040, 0.84, 1.035)]  # косынка
        for m, d in ((Sa.PLAS, 0.0),):
            Q = [(a + 0.020, b_, c_) for a, b_, c_ in P]
            g.loft(P, Q, m, True, True) if False else g.face(Q, m), g.face(Q[::-1], m)
            for i in range(len(P)):
                j = (i + 1) % len(P)
                g.face([P[i], P[j], Q[j], Q[i]], m), g.face([P[i], P[j], Q[j], Q[i]][::-1], m)
        Md = T_(x + 0.030, 0.745, 1.003) @ R_("z", 90) @ R_("x", 90 - 8)
        g.lathe([(0.034, 0), (0.034, 0.004), (0.029, 0.006), (0.027, 0.002), (0, 0.004)], Sa.HROM, Md, 28)
        for i in range(3):
            for k in range(6 * i + (i == 0)):
                a = 2 * pi * k / max(6 * i, 1)
                g.lathe([(0.0022, 0.0055), (0, 0.0056)], Sa.PLAS, Md @ T_(0.0085 * i * cos(a), 0.0085 * i * sin(a), 0), 8)
        ys = np.linspace(0.98, -0.75, 40)
        g.tube([(-0.7745, y, 0.9765) for y in ys], 0.0045, Sa.HROM, 8)  # хром вдоль стекла
        g.tube([(-0.7860, y, 0.9790) for y in ys], 0.0075, Sa.PLAS, 8)
        g.tube([(-0.790, 1.00, 0.955), (-0.752, 0.70, 1.100), (-0.690, 0.36, 1.240), (-0.640, 0.05, 1.312), (-0.622, -0.30, 1.330), (-0.622, -0.75, 1.330)], 0.016, Sa.PLAS, 10)  # рамка двери
        g.lathe([(0.0060, 0), (0.0060, 0.022), (0.0085, 0.026), (0.0085, 0.034), (0, 0.037)], Sa.HROM, T_(-0.765, 0.05, 0.972), 16)
        for k in np.linspace(0, 1, 60):  # строчка по верху двери
            y = 0.90 - 1.55 * k
            g.box((-0.757, y, 0.9738), (0.0022, 0.0105, 0.0016), Sa.NIT)
        rbox(g, (-0.880, 0.705, 0.962), (0.175, 0.060, 0.030), 0.013, TEM[0], None)  # ножка зеркала
        _Z["д"] = g.done()
    return _Z["д"]


UZ = 27  # зеркало повёрнуто к водителю, градусов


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
    """С места водителя: за стеклом летит улица, в боковом зеркале остаётся Вадим, а сзади подходит мусоровоз и закрывает его."""
    D = Ul.init()
    n = t - T2
    k = cl(n / (DUR - T2))
    q = io_(k, 0, 1)
    y = 24.0 + 6.55 * n + 0.50 * n * n
    X = Heap()
    Ul.town(X)
    Ul.svet(X, y + 12, 1)
    Ul.potok(X, t, seed=9, n=24, hole=(CX, y, 40), eye=(CX, y), v0=8.0)
    M = mashina(y)
    c0 = (M @ np.array([*CE, 1.0]))[:3]
    Mz = T_(*c0) @ R_("z", UZ)
    s = 0.0010 * np.array([sin(t * 47), 0.6 * sin(t * 39), sin(t * 61 + 1)])
    gl = np.array([CX - 0.285, y + 0.015, 1.160])  # глаза водителя
    na = unit(c0 - gl)
    bros = 1 - out(t, T2 - 0.02, T2 + 0.30, 3.0)  # взгляд перекинулся на зеркало
    E = gl + na * mix(0.0, 0.330, q) + s
    A = c0 + vlerp((0.030, 0, -0.030), (0.0, 0.0, -0.048), q) + np.array([0.10, 0.28, 0.02]) * bros
    ug = mix(39.0, 31.0, q)
    v = (E, A, ug, mix(2.0, -0.6, q) + 3.0 * bros)
    Y = Heap()
    Y.add(Sa.init()["перёд"], M).add(dver(), M).add(korpus(), Mz)
    fonari(Y, y, k=0.40)
    Y.light(c0 + [0.7, -0.5, 0.35], "ffd0a0", 2.0, 0.55), Y.light(c0 + [0.1, -0.9, 0.5], "7ca4ff", 2.2, 0.40), Y.light((CX - 0.36, y + 0.30, 0.93), "a8c8ff", 0.75, 0.30)
    G_ = go.View(E, A, ug, W, H, v[3])
    kr = kray(GW, GH, GR)
    KR = np.array([(Mz @ np.array([*p, 1.0]))[:3] for p in kr])
    gx, gy, _ = MX.p2(G_, 1.0, KR)
    ce = MX.p2(G_, 1.0, c0)
    fm = mix(33.0, 27.0, io_(k, 0.0, 0.9))
    fw = 540 / math.tan(rad_(fm / 2))
    r_ = rel(t)
    Em = np.array([ZX, y, 1.15])
    aim = unit(np.array([VX - ZX, -r_, mix(1.02, 1.02, k) - 1.15]))
    ax, ay = math.atan2(float(ce[0]) - 540, fw), math.atan2(960 - float(ce[1]), fw)
    yaw, pit = math.atan2(aim[0], aim[1]) - ax, math.asin(aim[2]) - ay
    vm = (Em, Em + np.array([sin(yaw) * cos(pit), cos(yaw) * cos(pit), sin(pit)]), fm, v[3] * 0.4 + 0.4 * sin(t * 31) * (1 - k))
    # мир за спиной
    B_ = Heap()
    Ul.town(B_), Ul.svet(B_, y - 14, 1)
    MX.drive(B_, CX, y - 0.66, roll=y / 0.35 * 57.3, brake=0.7, squat=-0.6)
    w = cl((t - OBG) / 1.20)  # догоняет соседним рядом, проходит мимо него и встаёт за тобой
    zad = mix(34.0, 5.6, 1 - (1 - w) ** 1.5) if w > 0 else 34.0 + 9.0 * (OBG - t)
    xo = mix(-4.35, VX - 0.12, io_(w, 0.50, 0.98))
    may = Gr.gruz(B_, T_(xo, y - zad, 0) @ R_("z", -7 * sin(pi * io_(w, 0.45, 1.0))), t)
    B_.light((xo, y - zad + 3.4, 0.7), "fff0c8", 11.0, 0.9)
    for x_, o, kk, p_ in ((-11.4, 58 + 3 * n, "sedan", 2), (-7.7, 96 + 2 * n, "wagon", 3), (-4.0, 88 + 2 * n, "sedan", 4)):
        import wheels

        wheels.car(D["tx"], B_, kk, T_(x_, y - o, 0), roll=t * 900, paint=night.street()["pcar"][p_], far=o > 34)
    clip = list(zip(gx.tolist(), gy.tolist()))
    g_ = poly(clip)
    kino.look(vin=0.38, con=0.16, sat=1.08, bloom=0.20)
    tq = kadr(t)
    za = r_ > zad + 7.0  # мусоровоз уже между вами

    def svet_far(c, vm_, kk, blizhe):
        """Фары в дожде: ореол и блик на мокрой дороге. blizhe — только те, что ближе него."""
        L = [(xo - 0.90, y - zad + 0.20, 0.76, 1.0, zad), (xo + 0.90, y - zad + 0.20, 0.76, 1.0, zad)]
        for x_, o, a_ in ((-11.4, 58 + 3 * n, 0.42), (-7.7, 96 + 2 * n, 0.34), (-4.0, 88 + 2 * n, 0.36)):
            L += [(x_ + e, y - o + 2.3, 0.68, a_, o) for e in (-0.62, 0.62)]
        for hx_, hy_, hz_, a_, o in L:
            if (o < r_) != blizhe:
                continue
            hx, hy, hd = MX.p2(vm_, kk, np.array([hx_, hy_, hz_]))
            if hd < 0.5:
                continue
            R = min(420.0, 1150.0 / float(hd) ** 0.75) * a_
            c.drawCircle(float(hx), float(hy), R, skia.Paint(AntiAlias=True, Shader=skia.GradientShader.MakeRadial((float(hx), float(hy)), R, [C("fff4d8", 0.95), C("ffe2a4", 0.50), C("ffc87c", 0.17), C("ffb868", 0.0)], [0, 0.10, 0.36, 1]), BlendMode=skia.BlendMode.kScreen))
            if a_ == 1.0 and hd < 24:
                for j in range(5):
                    ga, L_ = 0.35 + j * 0.628, R * (0.40 + 0.30 * ((j * 37) % 10) / 10)
                    for e in (-1, 1):
                        c.drawLine(float(hx), float(hy), float(hx) + e * L_ * cos(ga), float(hy) + e * L_ * sin(ga), skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=5.0, Shader=skia.GradientShader.MakeRadial((float(hx), float(hy)), L_, [C("fff6dc", 0.55), C("ffd890", 0.0)]), BlendMode=skia.BlendMode.kScreen))
        if (zad < r_) == blizhe:
            for i, e in enumerate((-0.84, 0.84)):  # маячки
                hx, hy, hd = MX.p2(vm_, kk, np.array([xo + e, y - zad - 0.62, 3.18]))
                R = min(330.0, 1500.0 / float(hd) ** 0.8) * (0.25 + 0.95 * may[i])
                if hd > 0.5:
                    c.drawCircle(float(hx), float(hy), R, skia.Paint(AntiAlias=True, Shader=skia.GradientShader.MakeRadial((float(hx), float(hy)), R, [C("ffd890", 0.85 * may[i] + 0.1), C("ff9a28", 0.34 * may[i] + 0.04), C("ff8a18", 0.0)], [0, 0.22, 1]), BlendMode=skia.BlendMode.kScreen))

    def glass(c):
        kk = c.getTotalMatrix().getScaleX()
        w_, h_ = int(round(W * kk)), int(round(H * kk))
        vm_, view = go.View(*vm[:3], w_, h_, vm[3]), go.View(*v[:3], w_, h_, v[3])
        c.save(), c.clipPath(g_, doAntiAlias=True)
        svet_far(c, vm_, kk, False)
        if not za:
            Sp.postavit(c, vm, (VX, y - r_), chel(tq), ("б", tq), rost=1.75, ten=0.70, otr=0.42, temno=0.40)
        for i in range(9):  # вода из-под ног: мелкая, на каждый шаг
            b_ = T2 - 0.30 + (i + 0.45) * 0.5 / SHAG
            u = t - b_
            if 0 < u < 0.28 and b_ < STOP - 0.1:
                MX.spray(c, vm_, kk, u, (VX + 0.09 * (-1) ** i, y - r_ + 0.10, 0.02), (0.1, -1, 0), n=int(34 * (1 - u / 0.28)), seed=8 + i, sp=1.5, life=0.26, a=0.55)
        svet_far(c, vm_, kk, True)
        MX.rain(c, vm_, kk, t, v=(0, 9, 0), n=320, seed=4, near=0.6, a=0.42)
        x0, x1, y0, y1 = min(gx), max(gx), min(gy), max(gy)
        c.drawPaint(pt(sh=lin(float(x0), float(y0), float(x1), float(y1), [C("7fa4ff", 0.13), C("7fa4ff", 0.02), C("0a1030", 0.16)], [0, 0.45, 1])))
        zp = lambda a_, b_: (Mz @ np.array([a_, -0.001, b_, 1.0]))[:3]
        for i, (a_, b_, r0, vv, e_, h1) in enumerate(_KAP):  # капли на зеркале, крупные ползут
            big = i % 7 == 0
            R0 = (0.0020 + 0.0012 * r0) if big else 0.0004 + 0.0014 * r0**2
            a2, b2 = (a_ - 0.5) * 2 * GW, (0.5 - (b_ + 0.035 * vv * n * big) % 1.0) * 2 * GH
            X_, Y_, _ = MX.p2(view, kk, np.array([zp(a2, b2), zp(a2, b2 + R0)]))
            q_, px, py = float(Y_[0] - Y_[1]), float(X_[0]), float(Y_[0])
            if abs(px - float(ce[0])) < 120 and abs(py - float(ce[1])) < 200:
                continue
            c.drawPath(ell(px, py, q_ * 0.92, q_), pt(sh=lin(px, py - q_, px, py + q_, [C("0a1230", 0.66), C("33508c", 0.24), C("e6f0ff", 0.66)], [0, 0.55, 1])))
            c.drawPath(ell(px - q_ * 0.28, py - q_ * 0.32, q_ * 0.20, q_ * 0.25), pt("ffffff", 0.95))
        c.drawPath(g_, pt("050816", 0.75, 22, blur=9))
        c.restore()
        c.drawPath(g_, pt("0a0e20", 1, 7))
        c.drawPath(g_, pt(sh=lin(float(x0), float(y0), float(x1), float(y1), [C("cfe0ff", 0.95), C("5a74b0", 0.7), C("1a2448", 0.8), C("ff8a70", 0.8)], [0, 0.35, 0.7, 1]), w=2.6))
        steklo_dveri(c, view, kk, t, n)

    return [go.Far((D["pl"], X, v, ((CX, y + 14, 2), 26.0)), soft=3.2), go.Near((Sa.init()["pl"], Y, v, ((c0[0] + 0.3, c0[1] - 0.2, 0.95), 1.3)), line=0.0032, key=414), go.Layer((D["pl"], B_, vm, ((ZX, y - 9, 2), 16.0)), clip=clip, S=1024, line=0.02, key=415), glass]


_ST = rnd(63).random((190, 6))


def steklo_dveri(c, view, kk, t, n):
    """Боковое стекло перед глазами: капли, дорожки назад от ветра, косой отсвет. Стекло — между верхом двери и крышей."""
    tk = lambda y_, b: np.array([CX + mix(-0.786, -0.632, b), y0_ + y_, mix(0.985, 1.318, b)])
    y0_ = 24.0 + 6.55 * n + 0.50 * n * n
    c.save()
    P = [MX.p2(view, kk, tk(a, b)) for a, b in ((0.70, 0.02), (-0.35, 0.02), (-0.35, 0.98), (0.10, 0.98))]
    if min(float(p[2]) for p in P) > 0.05:
        c.clipPath(poly([(float(p[0]), float(p[1])) for p in P]), doAntiAlias=True)
    c.drawPaint(pt(sh=lin(0, 200, 1080, 1100, [C("8cb0ff", 0.00), C("8cb0ff", 0.10), C("8cb0ff", 0.02), C("ffd8a0", 0.07), C("ffd8a0", 0.0)], [0, 0.30, 0.42, 0.62, 0.85])))
    for i, (a, b, r, e, h1, g1) in enumerate(_ST):
        beg = i % 6 == 0
        a_ = a - (0.16 + 0.55 * e) * n * beg
        yy = 0.68 - 1.0 * (1 - (a_ % 1.0))
        z = (b - (0.02 + 0.05 * e) * n * beg) % 1.0
        X_, Y_, Z_ = MX.p2(view, kk, tk(yy, z))
        if Z_ < 0.08:
            continue
        R = (0.0007 + 0.0021 * r**3) * view.F / kk / float(Z_)
        x_, y_ = float(X_), float(Y_)
        if beg:
            Q = MX.p2(view, kk, tk(yy + 0.045 + 0.03 * e, z + 0.012))
            c.drawLine(x_, y_, float(Q[0]), float(Q[1]), pt("cfe0ff", 0.16, max(R * 0.8, 1.0)))
        c.drawPath(ell(x_, y_, R * (1.25 if beg else 0.95), R), pt(sh=lin(x_, y_ - R, x_, y_ + R, [C("060c26", 0.55), C("3c5ca4", 0.22), C("e6f0ff", 0.62)], [0, 0.55, 1])))
        c.drawPath(ell(x_ - R * 0.26, y_ - R * 0.34, R * 0.20, R * 0.24), pt("ffffff", 0.80))
    c.restore()


def init2():
    Ul.init(), Sa.init()


s2.build = init2
SHOTS = [(s1, T0, None), (s2, T2, ("рывок", 1.0, 0.2, 0.18))]
import baza

TITLES = [(q, min(e, DUR)) for q, e in baza.TITLES if T0 - 0.1 < q[0][1] < DUR - 0.1]
top = lambda c, t: None

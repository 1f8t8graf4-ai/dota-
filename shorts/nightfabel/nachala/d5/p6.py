"""«Подпись», пункт 6: презентация. На огромном экране вместо вилл бегемоты, зал ржёт, но печать «ОДОБРЕНО» падает; подпись не глядя, взгляд — на кресле."""
import veshi5 as V5
from veshi5 import *
from kab import _K, boss as bossroom
import figura as F
import gippo, rooms, stol, va
from gippo import SW_, SH_
from podpis import s_, e_, P_
import p5
from p5 import L7, O7, inplace, far

FLH = mat2("4a4a86", "2e3064", "141838", "080a1e", "a0a8f0", "4a4c94", hard=0, line=0.25, hiw=0.1, ref=0.42)
WLH = mat2("5a5494", "38366c", "181a40", "0a0b22", "b8b0f8", "544e98", hard=0, line=0.5, hiw=0.4)
TRUS = mat2("8a90c8", "565c98", "20254c", "0c0f28", "e8ecff", "6a70b8", line=0.6, hiw=0.8)
STG = mat2("6a4c7c", "44305c", "1e1838", "0c0a1e", "e0b8ff", "5c4488", hard=0, line=0.6, hiw=0.5, ref=0.25)
SCRB = mat2("20244a", "161a38", "0a0c20", "04050e", "8088d0", "2c3060", line=0.6, hiw=0.6)
LEDW = lum("cfe0ff", 0.7)
SEAT = mat2("c23a50", "842440", "38142e", "14081a", "ffa898", "7a2c54", hard=0, line=0.6, hiw=0.5)
CONF = [lum(a, 0.0) for a in ("ffd23c", "ff4f7c", "4fe0a0", "5ab8ff", "ffffff")]

TA = s_(16) - 0.10
GL = s_(16, 4) + 0.10  # картинку рвёт на «включают»
T2 = GL + 0.12
TB = s_(17) - 0.12
T3 = s_(17, 2) - 0.02  # третий — на слове «третьего»
TL = s_(18) - 0.10
OK_ = s_(18, 3) + 0.06  # «ОДОБРЕНО» — на слове «кредит»
TS = s_(19) - 0.12
TE = s_(20) - 0.12

SC = (-4.3, 1.75, 8.6, 9.72)  # экран: левый край, низ, ширина, высота; плоскость y = 0


def slide(c):
    """Первый слайд: настоящий посёлок из прошлой сцены."""
    im = _K["slide"]
    c.drawImageRect(im, skia.Rect.MakeXYWH(0, 0, im.width(), im.height()), skia.Rect.MakeWH(SW_, SH_), skia.SamplingOptions(skia.CubicResampler.Mitchell()))
    c.drawRect(skia.Rect.MakeXYWH(0, SH_ - 150, SW_, 150), pt("142a6c", 0.92))
    c.drawRect(skia.Rect.MakeXYWH(0, SH_ - 158, SW_, 8), pt("ffd23c"))
    lab(c, "24 000 000 €", SW_ / 2, SH_ - 76, 62, BLACK(), pt("ffffff"))


def approved(c, t):
    n = t - OK_
    c.drawRect(skia.Rect.MakeWH(SW_, SH_), pt("1c9c64", 0.62 * io_(n, 0, 0.12)))
    k = 1 + 1.6 * (1 - cl(n / 0.13)) ** 2
    c.save()
    c.translate(SW_ / 2, 470)
    c.rotate(-9), c.scale(k, k)
    c.drawPath(rr(-395, -170, 790, 340, 40), pt("0c4a34", 0.55, blur=18))
    c.drawPath(rr(-395, -178, 790, 340, 40), pt("f4fff6"))
    c.drawPath(rr(-373, -156, 746, 296, 28), pt("12a05c", 1, 18))
    lab(c, "КРЕДИТ", 0, -76, 78, BLACK(), pt("0f8a50"))
    lab(c, "ОДОБРЕН", 0, 48, 118 * min(1, 660 / lwid("ОДОБРЕН", 118, BLACK())), BLACK(), pt("0f8a50"))
    c.restore()


def screenart(c, t):
    fn = (lambda q: gippo.love(q, t, T2, T3)) if t >= GL + 0.11 else slide
    gippo.glitch(c, fn, t, GL)
    if t >= OK_ - 0.02:
        approved(c, t)
    c.drawRect(skia.Rect.MakeWH(SW_, SH_), pt(sh=lin(0, 0, SW_, SH_, [C_("ffffff", 0.10), C_("ffffff", 0.0), C_("ffffff", 0.0)], [0, 0.45, 1])))


def C_(h, a):
    return skia.ColorSetARGB(int(a * 255), int(h[:2], 16), int(h[2:4], 16), int(h[4:], 16))


def room6():
    if "room6" in _K:
        return _K["room6"]
    g = Geo()
    tiles(g, (-9, -20, 0), (1, 0, 0), (0, 1, 0), 18, 20.2, FLH, 18, 20)
    g.box((0, 0.35, 7), (18.4, 0.3, 14), WLH)
    for s in (-1, 1):
        g.box((s * 9.1, -10, 7), (0.3, 20.6, 14), WLH)
        for i in range(7):
            g.box((s * 8.9, -1.6 - i * 2.8, 6.2), (0.10, 0.30, 9.0), LEDW)
            g.box((s * 8.86, -3.0 - i * 2.8, 5.0), (0.16, 1.9, 7.6), VELK, ch=0.05)
        g.box((s * 5.7, -0.9, 2.5), (1.15, 0.9, 5.0), SCRB, ch=0.05)  # колонки
        for z in (1.2, 2.5, 3.8):
            g.lathe([(0.42, 0), (0.42, 0.05), (0.34, 0.03), (0.12, -0.02), (0, 0.03)], TRUS, T_(s * 5.7, -1.37, z) @ R_("x", 90), 28)
    g.box((0, -0.9, 0.45), (13.6, 2.6, 0.9), STG, ch=0.04)
    for i in range(24):
        g.box((-6.6 + i * 0.574, -2.22, 0.84), (0.40, 0.03, 0.05), LEDW)
    x, z, w, h = SC
    g.box((x + w / 2, 0.10, z + h / 2), (w + 0.5, 0.24, h + 0.5), SCRB, ch=0.05)
    for i in range(4):  # фермы с прожекторами
        y = -1.8 - i * 4.0
        for dz in (0, 0.5):
            g.tube([(-9, y, 12.2 + dz), (9, y, 12.2 + dz)], 0.05, TRUS, 6)
        for j in range(18):
            g.tube([(-9 + j, y, 12.2), (-8.5 + j, y, 12.7), (-8 + j, y, 12.2)], 0.028, TRUS, 5)
        for j in range(7):
            M = T_(-6.6 + j * 2.2, y, 11.95) @ R_("x", 28)
            g.lathe([(0, 0.2), (0.16, 0.2), (0.20, -0.22), (0.17, -0.24)], SCRB, M, 16)
            g.lathe([(0.17, -0.22), (0, -0.20)], LEDW, M, 16)
    _K["room6"] = g.done()
    return _K["room6"]


SUITS = ["navy", "grey", "black", "wine", "teal", "navy", "black", "grey"]
HR = ["dark", "fair", "grey", "black", "red", "dark", "fair", "black"]


def arms6(j, n):
    """Поднятые руки: n из 12 — насколько подняты. Строятся один раз на костюм и высоту."""
    k = ("arm6", j, n)
    if k not in _K:
        g, z = Geo(), n / 12
        q = io_(z, 0.1, 0.7)
        for s in (-1, 1):
            F.arm(g, s, tuple(vlerp((s * 0.30, 0.16, 1.05), (s * 0.34, 0.10, 2.02), z)), SUITS[j], vlerp((0, 1, 0.15), (0, 0.1, 1), q), vlerp((s, 0, 0.35), (0, -1, 0), q), "open1" if z > 0.5 else "relax", (1.0, -0.2, -0.2))
        _K[k] = g.done()
    return _K[k]


def crowd(X, t, laugh, y0=-4.6, rows=3, up=0.0):
    """Зал со спины: спинки кресел, плечи, головы; laugh — насколько всех трясёт, up — руки вверх."""
    if "seat6" not in _K:
        g = Geo()
        rooms.pillow(g, (0.62, 0.16, 0.86), SEAT, T_(0, 0, 0.62), 4.4)
        rooms.pillow(g, (0.60, 0.55, 0.16), SEAT, T_(0, 0.28, 0.40), 4.0)
        _K["seat6"] = g.done()
    q = rnd(23)
    for r in range(rows):
        n = 6 + r % 2
        for i in range(n):
            x = (i - (n - 1) / 2) * 1.02 + q.uniform(-0.05, 0.05)
            y = y0 - r * 1.35
            j, o, w = int(q.integers(0, 8)), q.uniform(0, 6.28), q.uniform(9.5, 13.5)
            a = laugh * q.uniform(0.7, 1.15)
            h = a * abs(sin(t * w + o))
            M = T_(x, y, -0.36 + 0.055 * h)
            tilt = -15 * a * (0.5 + 0.5 * sin(t * w * 0.5 + o)) + 3
            U = M @ T_(0, 0, 0.92) @ R_("z", 5 * sin(o + t * 0.8)) @ R_("x", -tilt) @ R_("y", 6 * a * sin(t * w * 0.5 + o * 2)) @ T_(0, 0, -0.92)
            X.add(F.torso(SUITS[j], False, 0.90), U)
            X.add(F.bhead(HR[(j * 3 + i) % 8]), U @ T_(*F.HC) @ R_("z", 14 * sin(o * 3) * (1 - a * 0.4)) @ R_("x", 16 * a * (0.4 + 0.6 * sin(t * w + o))))
            X.add(_K["seat6"], T_(x, y - 0.24, 0.0))
            z = up * io_(sin(o * 5), -0.2, 0.4)
            if z > 0.04:  # руки вверх у тех, кто радуется
                X.add(arms6(j, round(z * 12)), U @ T_(0, 0, 1.40) @ R_("y", 3.0 * sin(t * w)) @ T_(0, 0, -1.40))


HA = [(s_(18, 1) + 0.00, -2.6, 0, "ХА-ХА!", -10), (s_(18, 1) + 0.16, 1.9, 1, "АХ-ХА!", 9), (s_(18, 1) + 0.32, -0.5, 2, "ХА-ХА-ХА!", -4), (s_(18, 1) + 0.48, 3.0, 0, "ХИ-ХИ!", 12)]


def haha(c, v, t):
    """Смех буквами над головами."""
    k = c.getTotalMatrix().getScaleX()
    view = View(*v[:3], int(round(W * k)), int(round(H * k)), v[3])
    for a, x, r, s, d in HA:
        u = t - a
        if not (0 < u and t < s_(18, 2) + 0.14):  # к словам «но кредит» смех гаснет: иначе ложится на титр
            continue
        X_, Y_, D_ = p2(view, k, (x, -4.6 - r * 1.35, 1.75 + 0.55 * u))
        if D_ < 0.4:
            continue
        g = max(0.02, back(u, 0, 0.18, 2.2) * (1 - io_(t, s_(18, 2) - 0.02, s_(18, 2) + 0.14)))
        c.save()
        z = 74 if r < 2 else 84
        b = lwid(s, z, BLACK()) / 2 + 46
        c.translate(cl(float(X_), b, 1080 - b), float(Y_)), c.rotate(d + 5 * sin(t * 31 + d)), c.scale(g, g)
        for p in (pt("2a1238", 1, 22), pt("ffffff")):
            if p.getStrokeWidth() > 0:
                p.setStyle(skia.Paint.kStrokeAndFill_Style), p.setStrokeJoin(skia.Paint.kRound_Join)
            lab(c, s, 0, 0, z, BLACK(), p)
        c.restore()


def confetti(X, t):
    n = t - OK_
    if n < 0:
        return
    if "conf" not in _K:
        L = []
        for m in CONF:
            g = Geo()
            g.face([(-0.055, -0.03, 0), (0.055, -0.03, 0), (0.055, 0.03, 0), (-0.055, 0.03, 0)], m), g.face([(-0.055, 0.03, 0), (0.055, 0.03, 0), (0.055, -0.03, 0), (-0.055, -0.03, 0)], m)
            L.append(g.done())
        _K["conf"] = L
    q = rnd(61)
    for i in range(240):
        x, y, v, o = q.uniform(-4.6, 4.6), q.uniform(-9.5, -2.4), q.uniform(3.2, 6.6), q.uniform(0, 6.28)
        z = q.uniform(8.5, 12.5) - v * n
        if z > 0.1:
            X.add(_K["conf"][i % 5], T_(x + 0.25 * sin(o + 5 * n), y, z) @ R_("z", 57 * o) @ R_("x", 300 * n + 57 * o) @ R_("y", 170 * n))


def hall(t, E, a, fov, laugh, up=0.0, rows=3, sh=()):
    if "hall" not in _K:
        V5.atlas()
        _K["hall"] = kab.place((-0.15, -0.55, 0.82), fog=(70, 40, 60, 60.0, 260.0, 0.2, 40.0))
    s = shake(t, sh)
    v = (np.asarray(E, "f8") + s, np.asarray(a, "f8") + s * 0.7, fov, 0.0)
    X = Heap()
    X.add(room6())
    g = io_(t, GL, GL + 0.2)
    ok = io_(t, OK_, OK_ + 0.12)
    col = cmix(cmix("ffc890", "ff6ab0", g), "5affa4", ok)
    X.light((0, -2.2, 6.2), col, 15.0, 0.95)
    X.light((0, -6.0, 3.0), col, 8.0, 0.5)
    N_ = Heap()
    crowd(N_, t, laugh, rows=rows, up=up)
    confetti(N_, t)
    N_.light((0, -1.6, 4.6), col, 12.0, 1.35)
    N_.light((0, -13.0, 6.0), "8fa0ff", 13.0, 0.40)
    x, z, w, h = SC

    def scrn(c):
        k = c.getTotalMatrix().getScaleX()
        view = View(*v[:3], int(round(W * k)), int(round(H * k)), v[3])
        P = [(x, -0.035, z), (x + w, -0.035, z), (x + w, -0.035, z + h), (x, -0.035, z + h)]
        pic(c, view, k, P, SW_, SH_, lambda q: screenart(q, t), rr(0, 0, SW_, SH_, 4))
        y0 = -2.25  # отсвет на сцене
        c.saveLayer(None, skia.Paint(Alphaf=0.22, ImageFilter=skia.ImageFilters.Blur(10, 16)))
        pic(c, view, k, [(x, y0, 0.93), (x + w, y0, 0.93), (x + w, -0.05, 0.93), (x, -0.05, 0.93)], SW_, 200, lambda q: q.drawRect(skia.Rect.MakeWH(SW_, 200), pt(col)))
        c.restore()

    return [Far((_K["hall"], X, v, ((0, -6, 3), 14.0)), soft=0.0, over=scrn), Near((_K["hall"], N_, v, ((0, -6.5, 1.0), 6.5)), line=0.02, key=61)], v


def s6a(t):
    """Наезд на экран: слайд с виллами рвётся помехами, выходят бегемоты."""
    w = (t - TA) / (TB - TA)
    return hall(t, (mix(-1.1, -0.2, w), mix(-13.6, -10.9, io_(w, 0, 1)), mix(2.5, 2.35, w)), (0, 0, mix(5.4, 5.9, w)), 46, 0.12 + 0.5 * io_(t, T2 + 0.3, T2 + 0.8), sh=[(GL, 0.10, 4.0)])[0]


def s6b(t):
    """Ближе к экрану: облако сердец и третий."""
    w = (t - TB) / (TL - TB)
    k = io_(t, T3, T3 + 0.14)
    return hall(t, (0.2, mix(-9.7, -9.0, w) + 0.5 * k, 2.5), (0, 0, 6.35), 49 - 2.0 * k, 0.55 + 0.25 * k, rows=2, sh=[(T3, 0.12, 4.0)])[0]


def s6c(t):
    """Зал трясётся от смеха, печать «ОДОБРЕН» бьёт в экран, летит конфетти."""
    w = (t - TL) / (TS - TL)
    L, v = hall(t, (mix(0.9, 0.4, w), mix(-12.1, -11.5, w), mix(2.9, 2.6, w)), (0, 0, mix(4.3, 4.9, w)), 47, 1.0, up=io_(t, OK_ + 0.05, OK_ + 0.35), sh=[(OK_ + 0.10, 0.20, 5.0)])
    return L + [lambda c: haha(c, v, t)]


# ------------------------------------------------------------ подпись не глядя
SGN = (s_(19, 1) - 0.05, s_(19, 3) + 0.30)


def s6d(t):
    """Рука расписывается в договоре у нижнего края, а в фокусе — кресло шефа под лампой: туда и смотришь."""
    pl = inplace("p5c", (-0.30, -0.55, 0.78))
    tx = V5.atlas()
    u = t - TS
    if "sheet6" not in _K:
        g = Geo()
        for i, (r, dx) in enumerate(((2.4, 0.004), (-1.6, -0.003), (0.4, 0.002))):
            g.box((dx, 0, 0.0012 + i * 0.0014), (0.212, 0.299, 0.0012), FOLDK[2], R_("z", r))
        quad(g, (-0.105, -0.1485, 0.0050), (1, 0, 0), (0, 1, 0), 0.21, 0.297, PAGE, tx.full("contract"))
        _K["sheet6"] = g.done()
        S0 = np.array(stol.SCRAWL, "f8")
        S0 = (S0 - S0.mean(0)) / np.abs(S0 - S0.mean(0)).max() * 0.046
        _K["ink6"] = stol.Ink([tuple(p) for p in S0], 0.0021, INKB6, 0.0062)
    N_ = Heap()
    N_.add(bossroom(True), T_(*O7)).add(curtains(1.0, t), T_(*O7))
    for d in V5.throne():
        N_.add(d, T_(*L7(0.05, -2.10, 0.0)) @ R_("z", 188 - 14 * io_(t, TS, TE)))
    S = T_(*L7(0.0, -3.60, 0.793)) @ R_("z", -4)
    N_.add(_K["sheet6"], S)
    k = cl((t - SGN[0]) / (SGN[1] - SGN[0]))
    I = S @ T_(0.012, -0.092, 0)
    g = _K["ink6"].geo(k)
    if g:
        N_.add(g, I)
    a = _K["ink6"].at(k)
    o = io_(t, SGN[1] + 0.06, SGN[1] + 0.40) ** 1.4
    b = 1 - io_(t, TS - 0.05, SGN[0])
    p = (I @ np.array([a[0], a[1], 0.0062, 1.0]))[:3]
    N_.add(va.penhand(), T_(p[0] + 0.10 * b + 0.16 * o, p[1] - 0.05 * b - 0.09 * o, p[2] + 0.02 * b + 0.04 * o + 0.0008 * abs(sin(t * 30)) * (0 < k < 1)) @ R_("z", -8 + 2.5 * sin(t * 33) * (0 < k < 1) - 12 * o) @ S_(0.030))
    N_.light(L7(0.05, -2.75, 2.7), "ffe2a8", 2.6, 1.9, (0.0, 0.22, -0.97), 0.72)
    N_.light(L7(-0.51, -3.24, 1.03), "ffe6b0", 1.15, 1.1)
    N_.light(L7(0.2, -4.1, 1.7), "ffcf98", 1.7, 0.75)
    w = cl(u / (TE - TS))
    E = L7(mix(-0.05, 0.0, w), mix(-4.17, -4.10, w), mix(1.42, 1.38, w))
    at_ = L7(0.03, -3.16, mix(0.735, 0.76, w))
    v = (E, at_, 48, 0.0)
    return [far(v, 4.0), Near((pl, N_, v, (L7(0, -3.0, 0.95), 2.0)), line=0.012, key=63)]


INKB6 = lum("2438b4")


def build():
    p5.build(), room6()
    if "slide" not in _K:
        f = os.path.join(os.environ.get("CARDS", os.path.join(HERE_, "__pycache__")), "slide6.npy")
        if not os.path.exists(f):
            a = go4.paint(p5.TC - 0.12, p5.s5b, 0.75, 7)[330:1246, :]  # кадр посёлка без титров
            os.makedirs(os.path.dirname(f), exist_ok=True)
            np.save(f, np.clip(a + 0.5, 0, 255).astype("u1"))
        a = np.load(f)
        _K["slide"] = skia.Image.fromarray(np.dstack([a, np.full(a.shape[:2], 255, "u1")]).copy(), colorType=skia.kBGRA_8888_ColorType)


HERE_ = os.path.dirname(os.path.abspath(__file__))
from go import go4

s6a.build = s6b.build = s6c.build = s6d.build = build
SHOTS6 = [(s6a, TA, ("рывок", 26, 0, 0.12)), (s6b, TB, None), (s6c, TL, None), (s6d, TS, ("рывок", 0, -34, 0.12))]

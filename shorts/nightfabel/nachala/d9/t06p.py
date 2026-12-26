"""45,3–61,5 с плоским рисунком: Миша Вуду выскакивает из-за стойки, на «Миша Вуду» очки падают на нос, его тошнит, он ныряет, очки остаются; потом Вадим выглядывает из-за крышки кейса и докладывает свою половину.

Клуб, вывеска, стакан — ../d7/t06.py и t06n.py; кейс, деньги, пропуск — ../d7/t06.py.
"""
import t06 as q
from t06 import *
from t06n import KM, VYV, Sdvig, butylka, stoyka
from lyudi9 import *
from okno import Layer

KTO = __import__("ploskiy").KTO
KTO["mochki"] = KTO["misha"]
hx = lambda s, a: skia.Color4f(int(s[:2], 16) / 255, int(s[2:4], 16) / 255, int(s[4:], 16) / 255, a).toColor()


def svet(levo, pravo, niz="12062e", a=(0.24, 0.22, 0.45), ves=None):
    """Свет места на рисунке: слева и справа — огни, книзу темнее, ves — (цвет, сила) на всего человека."""
    def f(c, m, nm="telo"):
        if nm == "vesh":
            return
        P = m.M.mapPoints([skia.Point(-24, -10), skia.Point(24, 4), skia.Point(0, 8), skia.Point(0, 62)])
        r = skia.Rect.MakeWH(W, H)
        put = lambda p0, p1, cs, st: c.drawRect(r, skia.Paint(BlendMode=skia.BlendMode.kSrcATop, Shader=skia.GradientShader.MakeLinear([p0, p1], cs, st)))
        g = 0.30 if nm == "ruka" else 1.0  # кисти не сереют: свет огней на них слабее
        if ves and ves[1] > 0.004:
            c.drawRect(r, skia.Paint(BlendMode=skia.BlendMode.kSrcATop, Color4f=skia.Color4f(skia.Color(*[int(ves[0][i : i + 2], 16) for i in (0, 2, 4)], int(255 * ves[1])))))
        put(P[0], P[1], [hx(levo, a[0] * g), hx(levo, 0.0), hx(pravo, 0.0), hx(pravo, a[1] * g)], [0, 0.42, 0.55, 1])
        put(P[2], P[3], [hx(niz, 0.0), hx(niz, a[2] * (0.18 if nm == "ruka" else 1))], [0, 1])
    return f


# ------------------------------------------------------------ Миша
KM_ = KM * 0.94
UP, DN = T2 - 0.02, FALL - 0.24
GOV = [(UP + 0.46, 8, NEON - 0.10 - UP - 0.46)]


def misha(t, v):
    n = t - T3
    kach = min(1, max(0, n) * 2.2) * (1 - io_(t, FALL - 0.30, FALL - 0.10))
    up, dn = back(t, UP, UP + 0.42, 1.5), max(0.0, (t - DN) / 0.24) ** 2.2 if t > DN else 0.0
    sad = io_(t, T3 + 0.05, T3 + 0.70)
    gl = gorb(t, SLIP + 0.16, SLIP + 0.38) + gorb(t, FALL - 0.32, FALL - 0.10)  # подкатило
    talk = rech(t, slogi(*GOV)) if UP + 0.46 < t < NEON - 0.08 else 0.0
    d = min(1.0, max(0.0, (t - NEON - 0.17) / 0.12)) ** 1.6
    kiv = io_(t, NEON + 0.02, NEON + 0.15) * (1 - io_(t, NEON + 0.19, NEON + 0.30))  # вскинул голову — уронил очки на нос
    m_ = t - NEON - 0.29
    sh_ = d - (0.10 * abs(sin(m_ * 24)) * exp(-m_ * 10) if m_ > 0 else 0) + 0.10 * max(0.0, back(t, SLIP - 0.08, SLIP + 0.16, 1.3))
    x = 0.6 * sin(t * 1.35) + 1.0 * sin(n * 5.6 + 0.4) * kach
    z = 4.55 - 13.0 * (1 - up) - 15.0 * min(1.2, dn) - 0.45 * gl + 0.05 * sin(t * 2.3)
    P = dict(dx=1.1 * sin((t - UP) * 5.2) * (talk > 0.05) * (1 - sad), look=0.1 * sin(t * 1.7), nod=1.1 * talk - 2.4 * kiv + 1.2 * gorb(t, NEON + 0.24, NEON + 0.52) + 1.2 * sad + 2.2 * gl, tilt=0.05 * sin(t * 2.1) * (1 - sad) - 0.13 * sin(n * 5.6 - 0.5) * kach,
             talk=0.95 * talk + 0.25 * gl, teeth=1 if NEON + 0.30 < t < T3 + 0.05 else 0, mouth="sick" if sad > 0.3 else "smile", open=(0.42 - 0.20 * sad) * morg(t, UP + 0.62, NEON - 0.02, T3 + 0.30, SLIP + 0.30) + 0.35 * io_(t, SLIP + 0.36, SLIP + 0.44),
             by=-0.7 * kiv - 0.3 * talk, bi=-1.1 * sad, bo=0.7 * sad, shades=sh_, sw=0.7 * sin(t * 5.6) * (0.3 + kach))
    m = Chel(v, "misha", np.array([x, 4.4, z]), P, k=KM_, roll=5.5 * sin(n * 5.6 + 0.4) * kach, svet=svet("ff5cc0", "5cc8ff", ves=("5c9a4c", 0.34 * sad)), L=(-0.55, -0.40, 0.73), rim=("#8fe4ff", -2.6, 1.4, 0.55))
    # ладони на стойке; одной машет, пока говорит
    y0, z0 = 0.9, 0.95
    wv = io_(t, UP + 0.26, UP + 0.46) * (1 - io_(t, NEON - 0.10, NEON + 0.12))
    vid = 1 - min(1.0, dn * 1.6)
    a = 0.35 * sin((t - UP) * 11)
    L0, R0 = np.array([x * 0.4 - 4.3, y0, z0]), np.array([x * 0.4 + 4.3, y0, z0])
    L1 = np.array([x - 5.9, 1.6, z + 0.6])
    down = np.array([0, 2.0, -12.0]) * (1 - min(1, up)) + np.array([0, 2.0, -13.0]) * min(1.1, dn)
    fL, bL = un(vlerp((0.30, -0.90, -0.18), (0.10 + 0.5 * a, -0.10, 1.0), wv)), un(vlerp((0, -0.15, 1), (0.05, 1.0, 0.12), wv))
    m.ruki([
        dict(side=-1, W=vlerp(L0, L1, wv) + down, ps=[("press", 1 - wv), ("open2", wv)], fing=fL, back=bL, pole=(-1, 0.1, -0.8), left=False, z=2),
        dict(side=1, W=R0 + down, ps=[("press", 0.6), ("relax", 0.4)], fing=un((-0.34, -0.90, -0.18)), back=un((0, -0.15, 1)), pole=(1, 0.1, -0.8), left=True),
    ])
    return m


def ochki_na_stoyke(t, v):
    """Очки Миши подпрыгнули и лежат на стойке."""
    n = t - FALL + 0.04
    z = 0.95 + (3.2 * max(0.0, 1 - (n / 0.16) ** 2) if n < 0.16 else 0.55 * abs(sin((n - 0.16) * 16)) * exp(-(n - 0.16) * 9))
    return Chel(v, "mochki", np.array([-0.35, -1.2, z]), {}, k=KM_ * 0.95, roll=-7 + 26 * exp(-max(0, n) * 8) * sin(n * 20), noarm=0) if n > 0 else None


def s2(t):
    stoyka()
    X = Kucha()
    neon(X, t, lit_(t, NEON), None, VYV)
    butylka(X)
    X.light((-6, -10, 13), "ffe0c8", 26.0, 1.0, (0.40, 0.62, -0.68), 0.45), X.light((8, 2, 7), "5cc8ff", 16.0, 1.0), X.light((-8, 3, 6), "ff5cc0", 16.0, 0.8)

    def kam(t):
        u = io_(t, T2 + 0.10, NEON + 0.15)
        return vlerp((2.6, -15.4, 5.8), (-1.5, -16.4, 5.7), u), vlerp((0.3, 0, 4.7), (0.0, 0.5, 6.0), u), 28, mix(-4.0, 2.0, u)

    zal, vesh = club(t, X, kam(t), ((0, 1.0, 6.5), 11.0), 92, ball=(-24.0, 70.0, 40.0, 10.0))
    tq = kadr(t)
    m = odin(("m2", tq), lambda: misha(tq, kam(tq)))
    X.shade = m.ten()
    return [zal, vesh, m.sloy(92, kam(t))]


def s3(t):
    """Клуб качается вместе с Мишей, в конце взгляд вниз — на очки на стойке."""
    stoyka()
    X = Kucha()
    n, m_ = t - T3, t - FALL
    fl = int(t * 15) % 4 != 0 if t < FALL else 0.10 < m_ < 0.16
    neon(X, t, fl, "g", VYV)
    q.tumbler(Sdvig(X, (-1.75, -0.9, 0)), t)
    X.light((-6, -10, 13), "d8ffc0", 26.0, 0.95, (0.40, 0.62, -0.68), 0.45), X.light((8, 2, 7), "7cff9c", 16.0, 0.9), X.light((-8, 3, 6), "b05cff", 16.0, 0.8)

    def kam(t):
        n = t - T3
        f, u = io_(t, FALL - 0.20, FALL + 0.24), io_(t, T3, FALL)
        sh = shake(t, [(FALL - 0.02, 0.10, 5.0)])
        return np.array([-2.4 + 1.8 * u + 0.5 * f, -14.6 + 0.6 * u + 1.0 * f, 6.8 - 0.6 * u + 1.2 * f]) + sh, np.array([-0.05, 0.6, 5.5 - 3.7 * f]) + sh * 0.6, 28, 8.0 * sin(n * 3.4) * (1 - 0.9 * f)

    zal, vesh = club(t, X, kam(t), ((0, 0, 5.0), 11.0), 93, ball=(26.0, 66.0, 34.0, 12.0), soft=9.0)
    tq = kadr(t)
    m = odin(("m3", tq), lambda: misha(tq, kam(tq)))
    o = odin(("o3", tq), lambda: ochki_na_stoyke(tq, kam(tq)))
    X.shade = m.ten()
    return [zal, vesh, m.sloy(93, kam(t))] + ([o.sloy(93, kam(t), eps=2.0)] if o is not None else [])


# ------------------------------------------------------------ Вадим и кейс
def badge(fired):
    """Тот же пропуск, но на фото — сам Вадим."""
    import pero

    def f(c):
        c.drawPath(rr(0, 0, 17, 11, 0.7), pt(sh=lin(0, 0, 0, 11, ["ffffff", "e8ecfa"])))
        c.drawRect(skia.Rect.MakeXYWH(0, 0.0, 17, 2.9), pt("2450c0"))
        lab(c, "БАНК «МЕГАПОЛИС»", 8.5, 1.62, 1.0 * min(1, 14.5 / lwid("БАНК «МЕГАПОЛИС»", 1.0, BLACK())), BLACK(), pt("ffffff"))
        c.save()
        c.clipPath(rr(0.8, 3.6, 5.2, 6.5, 0.3), skia.ClipOp.kIntersect, True)
        c.drawRect(skia.Rect.MakeXYWH(0.8, 3.6, 5.2, 6.5), pt("a8bcec"))
        c.translate(3.4, 8.35)
        c.scale(0.150, 0.150)
        pero.play(c, pero.ask("vadim", 12, dict(tag=0, ty=62, mouth="line")))
        c.restore()
        lab(c, "ВАДИМ", 11.45, 4.85, 1.72, BLACK(), pt("18204c"))
        lab(c, "сотрудник банка", 11.5, 6.95, 0.62, kit.SANS(True), pt("4c5a90"))
        c.drawRect(skia.Rect.MakeXYWH(6.9, 8.0, 9.2, 1.75), pt("ffe0dc"))
        lab(c, "КРЕДИТ 300 000 $", 11.5, 8.88, 0.80 * min(1, 8.5 / lwid("КРЕДИТ 300 000 $", 0.80, BLACK())), BLACK(), pt("c0202c"))
        if fired:
            c.save()
            c.translate(9.6, 8.25)
            c.rotate(-9)
            c.translate(-t01.SW / 2, -t01.SH / 2)
            t01.fired(c)
            c.restore()

    return f


q.badge = badge
KV = 25.0
VX = HALF2[0] - 0.12  # выглянул из-за крышки


def vadim(t, v):
    """Стоит за крышкой кейса, держится за её край и тревожно смотрит то на тебя, то на деньги."""
    k = back(t, VX, VX + 0.45, 1.2)
    vn = io_(t, HALF2[0] + 0.35, HALF2[0] + 0.55) * (1 - io_(t, BDG - 0.35, BDG - 0.12))  # смотрит, как падают пачки
    gl = gorb(t, BDG + 0.10, BDG + 0.42)  # сглотнул
    zc = CZ_ + 0.34 + 2 * CY_ + 0.6
    x = 1.2
    P = dict(dx=0.6 * vn, look=0.25 * vn, lookY=0.36 * vn, nod=1.0 * vn + 0.8 * gl, tilt=0.045 * sin(t * 1.9), open=0.46 * morg(t, VX + 0.5, BDG + 0.05), mouth="sad", talk=0.35 * gl, by=-0.3, tag=0, loose=0.5)
    m = Chel(v, "vadim", np.array([x, CY_ + 7.4, zc + 1.7 - 11.0 * (1 - k) + 0.05 * sin(t * 2)]), P, k=KV, svet=svet("ffd8a0", "6f7cff", "140c28", (0.16, 0.14, 0.30)), L=(-0.55, -0.45, 0.70), rim=("#c9b8ff", -2.6, 1.6, 0.5))
    y = CY_ + 0.30 + 0.9 + math.tan(math.radians(14)) * (2 * CY_) * 0.98
    m.ruki([dict(side=s, W=np.array([x + s * 3.5, y + 2.0, zc + 0.25 - 9.0 * (1 - k)]), ps=[("house", 0.55), ("press", 0.45)], fing=un((-s * 0.10, -0.92, -0.30)), back=un((0, -0.30, 1)), pole=(s * 0.55, -0.25, -1.0), left=s > 0, z=2) for s in (-1, 1)])
    return m


_k5 = q.s5


def s5(t):
    """Кейс тот же; на «а вторую» камера отходит и поднимается — за крышкой Вадим."""
    pl, X, v0, mid, _ = _k5(t)
    X.__class__ = Kucha

    def kam(t):
        E0, A0, F0, r0 = _k5(t)[2]
        u = io_(t, HALF2[0] - 0.55, HALF2[0] + 0.30)
        z = cl((t - HALF2[0]) / (T6 - HALF2[0]))
        u3 = io_(t, BDG - 0.45, BDG + 0.40)
        a = 1.5 - 1.0 * z
        return vlerp(E0, (a, -23.5 + 2.0 * z, 17.0), u), vlerp(A0, (0.55, 2.0, 10.6 + 0.4 * z), u), mix(F0, 45, u), r0 * (1 - u)

    v, tq = kam(t), kadr(t)
    L = [Layer((pl, X, v, ((0, 2.0, 7.0), 17.0)), S=2048, key=96)]
    if t > VX - 0.05:
        m = odin(("v5", tq), lambda: vadim(tq, kam(tq)))
        X.shade = m.ten()
        L.append(m.sloy(96, v, S=2048))
    return L


s5.build = q.init5

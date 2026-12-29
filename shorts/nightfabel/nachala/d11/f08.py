"""Финал, кадры 8–10 одной сценой. «И кладёт руку тебе на колено.» «Так. Вадим бы так не сделал.» «Ты моргаешь. А это чужой мужик.»
Взгляд вниз на колени → крупно рука и мокрая манжета → рывок вверх: чужая улыбка → веки → в той же позе сидит незнакомец."""
from f01 import *
from f01 import _F, K, Heap
import skia
from p08 import _D
import f01, tip11
from risunok import mixc

T9, KRUP, LIC, ZAKR, OTKR, OTV, BROV = 2.4, 2.55, 3.72, 4.62, 4.86, 5.45, 6.35  # фраза 9, крупно рука, взгляд вверх, веки вниз, открылись, отвёл руку, поднял брови
DUR = 7.2
Ob.K10.MOUTH.setdefault("lyb", (0.62, 0.22))
BR = mat2("4a4658", "332f40", "1a1724", "0c0a14", "a8a0c8", "3e3850", hard=0, hiw=0.06, line=0.20, tex=1)  # твои брюки: тёмно-серые
A_, B_, RN = np.array([0.150, -0.86, 4.745]), np.array([0.200, -0.105, 4.795]), 0.079  # бедро: от сиденья до колена, радиус


def koleno(t):
    """Сдвиг твоего колена: сначала стоит, потом отодвигается от руки."""
    u = io_(t, 1.35, 2.2)
    return np.array([-0.016 * u, -0.004 * u, 0.0]) + np.array([0, 0, -0.004]) * gorb(t, 0.86, 1.10)


def nogi(X, t):
    if "твои" not in _F:
        for nm, sx in (("твои", 1), ("твои2", -1)):
            g = Geo()
            a, b = A_ * [sx, 1, 1], B_ * [sx, 1, 1]
            if sx < 0:
                a, b = a + [0.13, 0, 0], b + [0.10, -0.03, -0.008]
            P = np.array([a, mix(a, b, 0.5) + [0, 0, 0.004], mix(a, b, 0.90), b + [0, 0.030, -0.018], b + [0.004, 0.052, -0.075], b + [0.008, 0.030, -0.30], b + [0.010, 0.02, -0.52]])
            q = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]
            n_ = np.linspace(0, q[-1], 70)
            C = __import__("cv2").GaussianBlur(np.stack([np.interp(n_, q, P[:, i]) for i in range(3)], 1), (1, 9), 2.0, borderType=1)
            r_ = np.interp(n_, q, RN * np.array([1.10, 1.04, 1.0, 0.98, 0.92, 0.74, 0.66]))
            r_ = r_ + 0.0022 * np.exp(-(((n_ - q[3]) / 0.012) ** 2)) - 0.0020 * np.exp(-(((n_ - q[3] + 0.028) / 0.010) ** 2)) - 0.0016 * np.exp(-(((n_ - q[2] + 0.06) / 0.012) ** 2))  # складки у колена
            g.tube(C, r_[:, None, None], BR, 40)
            _F[nm] = g.done()
    X.add(_F["твои"], T_(*koleno(t))).add(_F["твои2"])


def opora(t):
    d = koleno(t)
    a, b = A_ + d, B_ + d

    def f(P):
        q = np.clip((P[:, 1] - a[1]) / (b[1] - a[1]), 0, 1.02)
        c = a + (b - a) * q[:, None]
        x = np.abs(P[:, 0] - c[:, 0]) / RN
        z = c[:, 2] + RN * np.sqrt(np.clip(1 - np.minimum(x, 0.92) ** 2, 0, 1))
        return np.where((x < 0.98) & (P[:, 1] < b[1] + 0.02), z, -9.0)

    return f


def telo(t, kto):
    """Та же поза у обоих: корпус, правая рука у стакана, левая на колене."""
    otk = t >= 0.5 * (ZAKR + OTKR)
    vz = io_(t, OTV, OTV + 0.75) if otk else 0.0
    br = io_(t, BROV, BROV + 0.25) if otk else 0.0
    nk = np.array([0.035, 0.370 + 0.06 * vz, 5.330 + 0.003 * sin(2.1 * t)])
    ul = "lyb" if vz < 0.35 else "line"
    P = dict(look=0.0, lookY=0.05, open=0.44 + 0.10 * br, mouth=ul, by=0.05 - 1.15 * br, bi=-0.05 - 0.35 * br, bo=0.05, browUp=br)
    if kto == "vadim":
        P["open"] = 0.40
    m = Obem(kto, nk, P, lean=21 - 7 * vz, roll=1.2, yaw=0, nod=-12 + 5 * vz, tilt=-3 + 6 * br, L=(-0.55, -0.40, 0.73))
    m.ruka(-1, np.array([SG[0] - 0.090, SG[1] + 0.080, ZT + 0.046]), [("стакан1", 1.0)], un(np.array([0.92, -0.26, -0.05])), un(np.array([0.10, 0.97, 0.20])), None, (-0.95, 0.35, -0.55))
    d = koleno(t)
    k = io_(t, 0.0, 0.88)
    L = np.array([0.222, -0.098, 4.915]) + d  # запястье, когда ладонь лежит
    W = vlerp((0.330, 0.250, 5.000), L, k) + np.array([0, 0, 0.055 * sin(pi * k)])
    fing, back = un(np.array([-0.16, -0.97, -0.10 - 0.22 * (1 - k)])), un(np.array([0.10, -0.12, 0.98]))
    poza = [("press", k), ("relax", 1 - k)] if k < 1 else [("press", 1.0)]
    if t > KRUP + 0.15 and t < LIC:  # большой палец поглаживает колено
        q = 0.5 - 0.5 * cos(2 * pi * (t - KRUP - 0.15) / 0.62)
        poza = [("press", 1 - 0.55 * q), ("open2", 0.55 * q)]
    if vz > 0:
        W = vlerp(L, (0.150, 0.212, 5.205), vz) + np.array([0.05, -0.05, 0.02]) * sin(pi * vz)  # ладонь себе на грудь: «я?»
        fing, back = un(vlerp(fing, (-0.95, 0.06, 0.24), vz)), un(vlerp(back, (0.02, -0.97, 0.22), vz))
        poza = [("press", 1 - vz), ("relax", 0.45 * vz), ("open2", 0.55 * vz)]
    m.ruka(1, W, poza, fing, back, None, (0.95, 0.10, -0.35), opora=opora(t) if k >= 1 and vz == 0 else None, lech=1.0)
    return m


def persten(X, m):
    """Перстень на безымянном: виден только у незнакомца."""
    a = m.arms[1]
    J = a["J"]
    p, q = J[9, :3], J[10, :3]
    y = un(q - p)
    z = un(a["R"][:, 2] - y * (a["R"][:, 2] @ y))  # камень смотрит от тыльной стороны
    M = np.eye(4)
    M[:3, 0], M[:3, 1], M[:3, 2], M[:3, 3] = np.cross(y, z), y, z, mix(p, q, 0.62)
    if "перстень" not in _F:
        g = Geo()
        r = 0.0098
        g.tube([(r * cos(u), 0, r * sin(u)) for u in np.linspace(0, 2 * pi, 40)], 0.0022, Ob.ZOLOT, 14)
        rbox(g, (0, 0, r + 0.0022), (0.0108, 0.0092, 0.0036), 0.0016, Ob.ZOLOT, n=3)
        rbox(g, (0, 0, r + 0.0046), (0.0080, 0.0066, 0.0022), 0.0012, mat2("5a6cff", "2430a0", "0c1040", "060820", "ffffff", "4a5cf0", hard=0, hiw=1.2, line=0.2), n=3)
        _F["перстень"] = g.done()
    X.add(_F["перстень"], M)


def kam8(t):
    k = io_(t, 0.0, T9)
    if t < KRUP:  # вниз, на свои колени
        return vlerp((0.085, -0.640, 5.400), (0.095, -0.610, 5.370), k), vlerp((0.150, -0.135, 4.790), (0.165, -0.150, 4.800), k), mix(39.0, 35.0, k), -4.0
    a = (np.array([0.110, -0.715, 5.440]), np.array([0.024, 0.44, 5.255]), 20.8, 0.0)  # как кадр 1 после наклона
    if t < LIC + 0.22:
        u = (t - KRUP) / (LIC - KRUP)
        b = vlerp((-0.075, -0.560, 5.050), (-0.060, -0.540, 5.045), min(u, 1)), np.array([0.205, -0.110, 4.845]), 27.0, -2.0
        d = io_(t, LIC, LIC + 0.20)
        if d <= 0:
            return b
        return vlerp(b[0], a[0], d), vlerp(b[1], a[1], d), mix(b[2], a[2], d), mix(b[3], a[3], d)
    n, o = io_(t, LIC + 0.2, DUR), io_(t, OTV, OTV + 0.8)
    return a[0] + np.array([0, 0.035, 0]) * n, a[1] + np.array([0, 0, -0.012]) * o, a[2] + 2.2 * o, a[3]


SVET = dict(  # три лампы: сбоку слева, сбоку справа, спереди
    klub=(("ff9ad8", 1.6), ("7cd0ff", 1.5), ("ffe6d8", 1.4)),
    sin=(("86a8ff", 1.75), ("62c8ff", 1.6), ("dbe6ff", 1.35)),
    kras=(("ff6248", 2.1), ("ff3658", 1.7), ("ffcdb8", 1.45)),
)


def svet(t):
    """Свет клуба: на взгляде вверх становится синим, после моргания — красным."""
    if t >= 0.5 * (ZAKR + OTKR):
        return SVET["kras"]
    k = io_(t, LIC - 0.05, LIC + 0.25)
    return [(mixc(a[0], b[0], k), mix(a[1], b[1], k)) for a, b in zip(SVET["klub"], SVET["sin"])]


def zal8(t, v, soft):
    """Тот же зал, но под свет сцены: сначала синий, после моргания красный."""
    H_ = Heap()
    K.zal(H_, t, v[0], 0.0, "узор")
    luchi = K.luchi(v, t, 0.0, 0.7, True)
    tip = t >= 0.5 * (ZAKR + OTKR)
    k = 1.0 if tip else io_(t, LIC - 0.05, LIC + 0.25)

    def over(c):
        luchi(c)
        if k > 0:
            c.drawPaint(skia.Paint(Color=skia.Color(*bytes.fromhex("ff5a40" if tip else "7aa0ff"), 255), BlendMode=skia.BlendMode.kMultiply, Alphaf=k))
            c.drawPaint(skia.Paint(Color=skia.Color(*bytes.fromhex("5a0612" if tip else "06144a"), 255), BlendMode=skia.BlendMode.kScreen, Alphaf=0.55 * k))

    return Far((K._K["pl"], H_, v, ((0, 14, 2), 16.0)), soft=soft, dim=0.92, over=over)


def s8(t):
    init()
    v = kam8(t)
    kto = "vadim" if t < 0.5 * (ZAKR + OTKR) else "tip"
    key = ("ф8", t)
    m = odin(key, lambda: telo(t, kto))
    if kto == "vadim":
        m = mokro(m, t)
    pl = Ob.holst(_D["пл"])
    pl.L = np.array([-0.55, -0.40, 0.73])
    Ob.holst_kadr(key, m)
    Zh.vkl((Ob.MAT[kto]["kozha"],), Zh.pyatna(m)[:6], (Ob.MAT[kto]["kist"],))
    sv = svet(t)

    def lampy(X):
        for p, (c, k), r in zip(((-0.62, -0.42, 5.95), (0.80, 0.05, 5.80), (0.15, -0.75, 5.60)), sv, (0.42, 0.70, 0.46)):
            X.light(p, c, k, r)
        return X

    def veshchi(Q):
        stakan(Q, (*SG, ZT), t, 10), stakan(Q, (0.045 - 0.10, -0.235, ZT), t, 70)

    X, A, Z = Kucha(), Kucha(), Kucha()
    X.add(_F["стол"]).add(_F["зал"]).add(_F["ноги"], T_(0.03, -0.10, 0))
    nogi(X, t), veshchi(X), veshchi(A), veshchi(Z), m.v_scenu(X), m.v_scenu(Z), Z.add(_F["зал"])
    if kto == "tip":
        persten(X, m)
    else:
        f01_kap(X, m, t)
    G_s = Kucha()
    G_s.add(_F["стенка"], T_(*SG, ZT) @ R_("z", 8)).add(_F["стенка"], T_(0.045 - 0.10, -0.235, ZT))
    for V_, N_, u_, T__, G_ in m.detali()[-3 * len(m.arms) :][:3]:
        A.add(dict(V=V_, N=N_, U=u_, T=T__, G=G_))
    lampy(X), lampy(A), lampy(G_s), lampy(Z)
    Z = zerkalo(Z)
    w = cam(v)
    ob = []
    for a_ in np.linspace(0, 2 * pi, 90, endpoint=False):
        d = w.R @ (np.array([ST[0] + (RT - 0.007) * cos(a_), ST[1] + (RT - 0.007) * sin(a_), ZT]) - w.E)
        z_ = max(d[2], 0.05)
        ob.append((w.W / 2 + w.F * d[0] / z_, w.H / 2 - w.F * d[1] / z_))
    kino.look(vin=0.32, con=0.18, sat=1.08, bloom=0.16)
    c_ = ((0, 0.1, 5.0), 1.15)
    fon = [zal8(t, v, 7.0)] if t >= KRUP else []
    return fon + [Near((pl, X, v, c_), line=0.006, key=231), Stol((pl, Z, v, ((0, 0.1, 4.8), 1.15)), ob, 0.55, line=0, key=232), Near((pl, A, v, c_), line=0.006, key=233), go.In((pl, G_s, v, c_), [(0, 0), (w.W, 0), (w.W, w.H), (0, w.H)], 0.26, line=0, key=234)]


def f01_kap(X, m, t):
    """Мокрая манжета над твоим коленом: одна капля на нижнем краю, не срывается."""
    P = m.arms[1]["man"][3]
    p = P[P[:, 2].argmin()] + np.array([0, -0.003, 0.002])
    r_ = 0.0050
    X.add(_F["капля"], T_(p[0], p[1], p[2] - r_ * 1.7) @ S_(r_))


def veki(c, t):
    """Веки: сверху и снизу смыкается темнота, край мягкий и выгнутый."""
    u = io_(t, ZAKR, ZAKR + 0.10) * (1 - io_(t, OTKR - 0.05, OTKR + 0.12))
    if u <= 0:
        return
    h = 1010 * u
    for s_, y0 in ((1, 0), (-1, 1920)):
        p = skia.Path()
        e = 230 * (1 - 0.7 * u)
        p.moveTo(-60, y0 - s_ * 60), p.lineTo(1140, y0 - s_ * 60), p.lineTo(1140, y0 + s_ * (h - e * 0.2)), p.quadTo(540, y0 + s_ * (h + e * 0.0 - e * 1.1 * (1 - u)), -60, y0 + s_ * (h - e * 0.2)), p.close()
        c.drawPath(p, pt("0a0512", 1.0, blur=26))


s8.build = init
SHOTS = [(s8, 0.0, None)]
TITLES = []
top = veki

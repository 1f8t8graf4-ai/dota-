"""Финал, кадры 2–4. «Вчера он бежал за твоей машиной: в ней лежали его триста тысяч долларов.»
«А ты орал: „Я твой единственный друг, а это просто бабки! Получишь завтра!“» «И вот завтра. Бабки есть. Друга нет.»
Капля бьёт в заднее стекло, за ним бежит Вадим → взгляд падает на сумку → рука не берёт → педаль → зеркало и фары → рассвет, сумка, пустая дорога."""
from forma import *
import copy
import kino, ulitsa11 as Ul, salon11 as Sa, begun11 as B3, mixkit as MX, night, go
import p17, p19, p20v as P20
from p17 import CX, zad_, mashina
from p19 import Ruka10, Ruki, svet_pov, cam
from go import Far, Near

VNIZ, T3, STOY, UBR = 1.62, 4.80, 6.02, 6.36  # взгляд на сумку; «А ты орал»; рука замерла; ушла
TP, GAZ, TZ, FARY = 6.92, 7.22, 8.00, 9.60  # педаль, газ, зеркало, фары залили
UTRO, T4B, VVERH, DUR = 9.60, 10.52, 11.34, 12.30  # рассвет; сумка; взгляд на пустую дорогу
_F = {}


def init():
    p17.init(), p19.init(), P20.init2()
    if "утро" in _F:
        return
    import nebo11
    import mir

    p = copy.copy(Ul.init()["pl"])
    p.SK, p.sk = nebo11.vse()[1], np.array(mir.SKP if hasattr(mir, "SKP") else _skp(), "f8")
    p.fog = np.array((232, 150, 150, 40.0, 300.0, 0.62, 60.0), "f8")
    p.tn = np.array([1.02, 0.80, 0.86, 1.0, 0.6])
    p.L = np.array([0.42, 0.80, 0.30])
    _F["утро"] = p


def potolok():
    """Потолок над задним стеклом: светлая ткань, шов и плафон, иначе вместо крыши видно небо."""
    if "пот" not in _F:
        tx, g = Sa._K["tx"], Geo()

        def f(u, v):
            x, y = (u - 0.5) * 1.30, -1.462 + 1.25 * v
            return x, y, 1.306 + 0.055 * np.sin(np.clip(v * 1.7, 0, 1) * pi / 2) - 0.055 * np.abs(2 * u - 1) ** 6

        from forma import grid as setka
        setka(g, f, 30, 40, Sa.POTOL, rect(tx, "пот"), flip=True), setka(g, f, 30, 40, Sa.POTOL, rect(tx, "пот"))
        g.tube([(x, -1.235, 1.3385 - 0.055 * abs(x / 0.65) ** 6) for x in np.linspace(-0.58, 0.58, 30)], 0.0045, Sa.PLAS, 8)
        _F["пот"] = Sa.gotovo(g, tx)
    return _F["пот"]


def krysha(v, y, svet, key):
    """Потолок своим слоем: на диван его тень не ложится."""
    X = Heap()
    X.add(potolok(), mashina(y))
    for a in svet:
        X.light(*a)
    return Near((Sa.init()["pl"], X, v, ((CX, y - 1.0, 1.2), 0.9), None), line=0.0028, key=key)


NOCH = lambda y: [((CX, y - 1.1, 1.02), "8c9cff", 1.2, 0.45), ((CX + 0.5, y - 1.5, 1.1), "ffcf9a", 1.0, 0.35)]
DEN = lambda y: [((CX, y - 1.6, 1.02), "ffc8a4", 1.4, 1.0), ((CX + 0.3, y - 0.9, 1.0), "ffd8c0", 1.3, 0.5)]


def _skp():
    import nebo11

    q = nebo11.Bs.SK_
    return q


# ------------------------------------------------------------ заднее стекло и сумка
def hod(t):
    """Где едет машина и сколько до него: он почти достаёт, потом она уходит вперёд."""
    return 6.0 + 4.6 * t + 0.10 * t * t


def dal(t):
    return 2.35 - 0.30 * io_(t, 0.1, 1.0) + 0.9 * max(0.0, t - 1.5) ** 1.2


def begun(c, v, t, y, mesto):
    kk = c.getTotalMatrix().getScaleX()
    vm = go.View(*v[:3], int(round(W * kk)), int(round(H * kk)), v[3])
    tq = round(t * 180) / 180
    P = (CX + 0.02 + 0.06 * sin(1.7 * t), y - 1.9 - dal(t))
    ph = 0.30 + 1.62 * tq
    L = dict(mouth="sad", open=0.62, bi=-0.55, bo=0.35, by=-0.2, furrow=0.5, look=0.0, talk=0.8 * abs(sin(tq * 6.3)))
    ch = lambda: B3.Begun3(P, ph, beg=1.0, mah=io_(tq, 0.15, 0.55), vz=1.45 * tq + 0.35, P=L, naklon=2.0 * sin(2 * pi * ph), vper=11.0, nod=1.5 * sin(4 * pi * ph), dysh=0.5 + 0.5 * sin(tq * 10))
    sv = [((CX, P[1] + 1.7, 0.85), "ff3a3c", 3.6, 0.62), ((CX - 2.6, P[1] + 1.2, 2.8), "ffd4a0", 6.0, 0.80), ((CX + 2.6, P[1] + 1.0, 2.4), "8fb8ff", 5.0, 0.62)]
    B3.postavit3(c, v, P, ("ф2", tq), mesto, ch, rost=1.75, ten=0.7, otr=0.4, temno=0.20, sv=sv)
    for i in range(20):  # вода из-под ног
        b = (i + 0.45) * 0.5 / 1.62 - 0.25
        u = t - b
        if 0 < u < 0.28:
            MX.spray(c, vm, kk, u, (P[0] + 0.09 * (-1) ** i, P[1] + 0.10, 0.02), (0.1, 1, 0), n=int(46 * (1 - u / 0.28)), seed=8 + i, sp=1.6, life=0.26, a=0.6)
    MX.rain(c, vm, kk, t, v=(0, -5, 0), n=420, seed=4, near=0.8, a=0.42)


def shlepok(c, v, y, t):
    """Та самая капля с манжеты: ударила в стекло, разлетелась и потекла."""
    if t > 1.2:
        return
    kk = c.getTotalMatrix().getScaleX()
    vm = go.View(*v[:3], int(round(W * kk)), int(round(H * kk)), v[3])
    pt3 = lambda a, b: np.array([CX + mix(0.625, 0.495, b) * a, y + mix(-1.985, -1.45, b), mix(1.0, 1.298, b)])
    u = out(t, -0.02, 0.16, 2.4)
    b0 = 0.70 - 0.50 * io_(t, 0.16, 1.3)
    x, yy, _ = map(float, MX.p2(vm, kk, pt3(-0.17, b0)))
    al = 1 - io_(t, 0.8, 1.2)
    K = lambda x_, y_, r, w=0.9: (c.drawPath(ell(x_, y_, r * w, r), pt(sh=lin(x_, y_ - r, x_, y_ + r, [C("0a1230", 0.62 * al), C("5474b8", 0.26 * al), C("f0f6ff", 0.85 * al)], [0, 0.55, 1]))), c.drawPath(ell(x_ - r * 0.28, y_ - r * 0.34, r * 0.17, r * 0.22), pt("ffffff", 0.95 * al)))
    q = rnd(6).random((15, 3))
    if t < 0.5:
        for i, (a, r, e) in enumerate(q):  # брызги венцом
            g = 2 * pi * (i + 0.6 * a) / 15
            R = (60 + 150 * r) * u
            K(x + R * cos(g), yy + R * sin(g) + 260 * t * t, (4 + 11 * e) * (1 - 0.5 * io_(t, 0.2, 0.5)))
    R = mix(30, 62, u) * (1 - 0.45 * io_(t, 0.16, 0.7))
    x1, y1, _ = map(float, MX.p2(vm, kk, pt3(-0.17, 0.70)))
    if t > 0.18:
        c.drawPath(poly([(x1 - 5, y1), (x1 + 5, y1), (x + R * 0.45, yy), (x - R * 0.45, yy)]), pt("dce8ff", 0.20 * al))
    K(x, yy, R)


def ruka_(t, v, y):
    """Рука тянется к ручке сумки, замирает в пальце от неё и отдёргивается."""
    f = io_(t, T3 + 0.10, STOY - 0.15)
    k = io_(t, UBR - 0.05, UBR + 0.14)
    u = io_(t, UBR + 0.06, TP + 0.05)
    dr = 0.0024 * sin(t * 41) * f * (1 - k) + 0.0016 * sin(t * 27)
    W3 = vlerp((-0.330, -0.560, 0.690), RUK, f) + np.array([dr - 0.10 * u, 0.34 * u, 0.4 * dr - 0.06 * u])
    El = W3 + np.array([-0.125, 0.185, -0.030])
    Sh = El + np.array([-0.12, 0.06, -0.10])
    fi, ba = un(np.array([0.30, -1.0, 0.10 - 0.22 * k])), un(np.array([0.10, 0.10 - 0.35 * k, 1.0]))
    o = np.array([CX, y, 0])
    r = Ruka10(cam(v), "maks", o + Sh, o + El, o + W3, [("open1", 0.80 * (1 - k)), ("relax", 0.20 * (1 - k)), ("kulak", k)], fi, ba, left=False, L=(-0.35, 0.30, 0.88), r=(0.060, 0.050, 0.0385), kist_=1.0, sc=16.0, rim="8cb8ff", warm="ffcf9a")
    return Ruki(v, o + W3, [r], svet=svet_pov("ffcf9a", "6f8cff"))


RUK = np.array([-0.190, -0.900, 0.885])


def kam(t, y):
    """Глаз: у заднего стекла → рывком вниз, на сумку → чуть ближе к бирке → шире, когда тянется рука."""
    a = io_(t, VNIZ, VNIZ + 0.46)
    b = io_(t, VNIZ + 0.4, T3)
    g = io_(t, T3 - 0.10, T3 + 0.70)
    n = max(0.0, 1 - a)
    br = np.array([0.004 * sin(9.1 * t), 0, 0.006 * abs(sin(4.6 * t))]) * n
    O = lambda x, dy, z: np.array([CX + x, y + dy, z])
    E = vlerp(O(-0.01, -1.120, 1.140), vlerp(O(0.050, -0.420, 1.080), O(0.020, -0.500, 1.060), b), a) + br
    A = vlerp(O(-0.02, -2.60, 1.190), vlerp(O(-0.050, -1.260, 0.560), O(-0.055, -1.260, 0.552), b), a)
    ug = mix(37.0 - 1.4 * t, mix(39.0, 36.5, b), a)
    E, A, ug = vlerp(E, O(0.020, -0.400, 1.130), g), vlerp(A, O(-0.050, -1.240, 0.560), g), mix(ug, 43.0, g)
    return E, A, ug, mix(1.5 * sin(4.6 * t) * n, 0.0, a) - 1.5 * a + 2.0 * g


def s2(t):
    """Одним ходом: заднее стекло с бегущим Вадимом, сумка с его деньгами, рука."""
    init()
    y = hod(t)
    v = kam(t, y)
    a = io_(t, VNIZ, VNIZ + 0.46)
    M0 = Sa.mesto(-0.034 * 1.06 + 0.006)

    def vesh(X, M):
        Sa.sumka(X, M @ M0)
        k = 0.5 + 0.5 * sin(y / night.LY * 2 * pi)
        X.light((CX + Sa.SX + 0.25, y - 0.85, 1.12), "ffdca4", 0.95, a * (0.45 + 0.55 * k)), X.light((CX + Sa.SX - 0.45, y - 0.95, 1.0), "7ca4ff", 0.9, 0.55 * a)

    pl = Ul.init()["pl"]
    X = Heap()
    Ul.town(X), Ul.svet(X, y - 14, 1), Ul.potok(X, t, seed=9, n=22, hole=(CX, y - 14, 26), eye=(CX, y), v0=6.0)

    def ov(c):
        begun(c, v, t, y, pl)

    kino.look(vin=0.34, con=0.15, sat=1.08, bloom=0.16)
    L = [Far((pl, X, v, ((CX, y - 10, 2), 22.0)), soft=1.2 + 4.0 * a, over=ov), lambda c: p17.steklo_szadi(c, v, y, t), lambda c: shlepok(c, v, y, t), zad_(t, v, vesh, 1.06, 291, y=y)]
    if t < VNIZ + 0.5:
        L.append(krysha(v, y, NOCH(y), 292))
    if T3 - 0.05 < t < TP + 0.05:
        try:
            L.append(ruka_(t, v, y).sloy(291, v))
        except ValueError:
            pass
    return L


def s3(t):
    init()
    return p19.s3(p19.GAZ + (t - GAZ))


def s4(t):
    init()
    return P20.s2(P20.UDR - 0.24 - (FARY - t))  # фары ещё далеко: дальше их закрывает белый свет


# ------------------------------------------------------------ утро
def ulica_u(t, y, v, nazad=False):
    X = Heap()
    Ul.town(X)
    s_ = -1 if nazad else 1
    X.light((CX + 5.0, y + s_ * 9.0, 7.0), "ffd0a0", 26.0, 0.40)
    pl = _F["утро"]

    def ov(c):
        """Солнце низко: тёплая дымка у земли и свет вдоль улицы."""
        kk = c.getTotalMatrix().getScaleX()
        vm = go.View(*v[:3], int(round(W * kk)), int(round(H * kk)), v[3])
        gx, gy, _ = map(float, MX.p2(vm, kk, np.array([v[0][0] + s_ * 60.0, v[0][1] + s_ * 300.0, 8.0])))
        c.drawRect(skia.Rect.MakeWH(W, H), skia.Paint(Shader=lin(0, gy - 500, 0, gy + 420, [C("ffb48c", 0.0), C("ffc08c", 0.34), C("ffdca8", 0.42), C("ff9c84", 0.0)], [0, 0.42, 0.56, 1]), BlendMode=skia.BlendMode.kScreen))
        c.drawCircle(gx, gy, 620, skia.Paint(AntiAlias=True, Shader=skia.GradientShader.MakeRadial((gx, gy), 620, [C("fff6dc", 0.95), C("ffdc9c", 0.45), C("ffb070", 0.0)], [0, 0.22, 1]), BlendMode=skia.BlendMode.kScreen))

    return X, pl, ov


def s5(t):
    """Утро в лобовом: машина стоит, щётки замерли на полпути."""
    init()
    k = cl((t - UTRO) / (T4B - UTRO))
    y = 40.0
    D, M = Sa.init(), mashina(y)
    E = np.array([CX - 0.200, y + 0.02 + 0.04 * k, 1.150])
    v = (E, E + np.array([0.12, 1.0, -0.080]), 58, 0.0)
    X, pl, ov = ulica_u(t, y, v)
    Y = Heap()
    Y.add(D["перёд"], M).add(D["капот"], M), Y.add(D["руль"], M @ Sa.RULM)
    if "засл" not in _F:
        g = Geo()
        g.box((0, 0.372, 1.395), (1.42, 0.012, 0.170), Sa.PLAS)
        _F["засл"] = g.done()
    Y.add(_F["засл"], M)
    S_b = Sa.Sbor()
    Sa.dvorniki(S_b, 47.0)
    for a, b in S_b:
        Y.add(a, M @ b)
    Y.light((CX + 0.50, y + 0.55, 1.35), "ffc890", 1.9, 1.25), Y.light((CX - 0.55, y + 0.40, 1.25), "ff9c84", 1.4, 0.65), Y.light((CX, y - 0.1, 1.2), "ffd8b8", 1.6, 0.45)

    def ekr(c, w, k_, *_):
        Sa.na_ekran(c, w, k_, M @ Sa.TELM, 0.0735, 0.1565, 390, 830, Sa.telefon(chasy_u))
        Sa.na_ekran(c, w, k_, M @ T_(0.0, 0.335, 1.222) @ R_("z", 13) @ R_("x", 6), 0.242, 0.058, 520, 125, zerk_u, y=-0.0092)

    kino.look(vin=0.30, con=0.12, sat=1.08, bloom=0.24)
    return [Far((pl, X, v, ((CX, y + 14, 2), 26.0)), soft=2.0, over=ov), lambda c: kapli_u(c, t), Near((D["pl"], Y, v, ((CX, y + 0.3, 1.0), 1.1), None, ekr), line=0.003, key=295)]


def chasy_u(c):
    c.drawRect(skia.Rect.MakeWH(390, 830), pt(sh=lin(0, 0, 0, 830, ["f0a080", "8c5a94"])))
    lab(c, "07:40", 195, 250, 80, BLACK(), pt("ffffff"))


def zerk_u(c):
    """Утро в салонном зеркале: небо, дома в дымке, верх дивана."""
    c.save(), c.clipPath(rr(0, 0, 520, 125, 10), doAntiAlias=True)
    c.drawRect(skia.Rect.MakeWH(520, 125), pt(sh=lin(0, 0, 0, 95, ["b06cb4", "f4a090", "ffdca4"])))
    for x, w_, h_ in ((-10, 90, 62), (70, 60, 46), (390, 70, 48), (450, 90, 66)):
        c.drawRect(skia.Rect.MakeXYWH(x, 92 - h_, w_, h_), pt("9c6474", 0.75, blur=5))
    c.drawCircle(262, 78, 40, pt("fff4d8", 0.9, blur=16))
    c.drawPath(rr(-20, 90, 560, 60, 16), pt("3c2c4c")), c.drawPath(rr(90, 66, 84, 50, 14), pt("33263f")), c.drawPath(rr(346, 66, 84, 50, 14), pt("33263f"))
    c.drawPath(poly([(60, 0), (130, 0), (70, 125), (0, 125)]), pt("ffffff", 0.14))
    c.restore()


def kapli_u(c, t):
    import p21

    p21.kapli(c, 3.0 + 0.10 * t, 170, 31, a=0.55, blik=("fff0d8", "ffd8b0"))


def s6(t):
    """Сумка полная, никто не тронул; взгляд поднимается к заднему стеклу — дорога пустая."""
    init()
    y = 40.0
    a = io_(t, VVERH - 0.16, VVERH + 0.34)
    q = cl((t - T4B) / (DUR - T4B))
    O = lambda x, dy, z: np.array([CX + x, y + dy, z])
    E = vlerp(O(0.030, -0.440, 1.075), O(-0.01, -1.06 - 0.08 * q, 1.140), a)
    A = vlerp(O(-0.050, -1.260, 0.556), O(-0.02, -2.60, 1.180), a)
    v = (E, A, mix(37.0, 46.0, a), 0.0)
    X, pl, ov = ulica_u(t, y, v, True)
    M0 = Sa.mesto(-0.034 * 1.06 + 0.006)

    def vesh(X_, M):
        Sa.sumka(X_, M @ M0)
        X_.light((CX + 0.30, y - 1.10, 1.24), "ffd0a8", 1.4, 0.75 * a), X_.light((CX + 0.62, y - 0.75, 1.28), "ffc890", 1.5, 1.35), X_.light((CX - 0.40, y - 0.60, 1.20), "ffb4a0", 1.3, 0.50)

    kino.look(vin=0.30, con=0.12, sat=1.08, bloom=0.18)
    return [Far((pl, X, v, ((CX, y - 10, 2), 22.0)), soft=5.0 - 3.6 * a, over=ov), lambda c: p17.steklo_szadi(c, v, y, 3.0 + 0.1 * t, 0.7), zad_(t, v, vesh, 1.06, 296, y=y)] + ([krysha(v, y, DEN(y), 297)] if t > VVERH - 0.2 else [])


for f_ in (s2, s3, s4, s5, s6):
    f_.build = init
SHOTS = [(s2, 0.0, None), (s3, TP, ("рывок", 0.0, 1.0, 0.14)), (s4, TZ, ("рывок", 1.0, 0.2, 0.14)), (s5, UTRO, None), (s6, T4B, None)]
TITLES = []


def top(c, t):
    b = io_(t, FARY - 0.13, FARY) * (1 - io_(t, UTRO + 0.02, UTRO + 0.40))
    if t < FARY and t > FARY - 0.42:  # свет разгорается из зеркала
        q = io_(t, FARY - 0.42, FARY - 0.04)
        c.drawCircle(560, 800, 1500, skia.Paint(AntiAlias=True, Shader=skia.GradientShader.MakeRadial((560, 800), 300 + 1200 * q, [C("fff8e8", q), C("ffeec8", 0.75 * q), C("ffdca0", 0.0)], [0, 0.35, 1]), BlendMode=skia.BlendMode.kScreen))
    if b > 0:
        c.drawPaint(pt("fff8ec", b))
    n = io_(t, DUR - 0.34, DUR)  # свет в стекле гаснет, в каплях загорается неон: это уже клуб
    if n > 0:
        c.drawPaint(pt("060418", 0.88 * n))
        for i, (x, y, r, e) in enumerate(rnd(14).random((26, 4))):
            R = 40 + 90 * r
            c.drawCircle(1080 * x, 1500 * y, R, skia.Paint(AntiAlias=True, Shader=skia.GradientShader.MakeRadial((1080 * x, 1500 * y), R, [C(("ff5cc0", "5cc8ff", "a070ff")[i % 3], 0.62 * n), C(("ff5cc0", "5cc8ff", "a070ff")[i % 3], 0.40 * n), C("000000", 0.0)], [0, 0.86, 1]), BlendMode=skia.BlendMode.kScreen))

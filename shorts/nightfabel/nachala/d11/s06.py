"""Сцена 8 в новом виде (30.12): замах виден, удар с лучами, голова отлетает; стакан к краю; на «газ» бордовая нога становится твоей; стакан об мокрый пол."""
from vid14 import *
import vid14, muzh14, u06 as _u, rty14 as RT_
from u06 import *
from u01 import _U, _D, _F
from vid14 import _S

f08.nogi = lambda X, k: X  # старая нога у нижнего края
Ob.MAT["ty"]["tkan"] = m2("272e48", "181e32", "090c18", "040509", "6c7cac", "161c34", hard=0, hiw=0.0, line=0.40, tex=1)  # твой рукав заметно темнее синего костюма Вадима
vid14.GR.TKANI[Ob.MAT["ty"]["tkan"]] = 1
vid14.DOP.append(Ob.MAT["ty"]["tkan"])
BRUKI_TY = m2("474e68", "31384f", "1a1f32", "0e111d", "7682ac", "2a304a", hard=0, hiw=0.0, line=0.35)  # те же серо-синие брюки, что на колене, под светом фонарей
SMENA = 2.80  # «газ»: нога уже твоя


def kulak8(t, E):
    """Твоя правая: сжалась внизу кадра, отошла к плечу и ушла вперёд."""
    pod, zam_ = io_(t, 0.02, 0.22), io_(t, 0.24, 0.42)
    k = cl((t - 0.43) / (UD - 0.43)) ** 1.9
    ot = io_(t, UD + 0.07, UD + 0.40)
    A = vlerp((0.250, -0.300, 5.080), (0.178, -0.180, 5.315), pod)
    B = vlerp(A, (0.212, -0.300, 5.330), zam_)
    W = vlerp(vlerp(B, (0.088, 0.172, 5.386), k), (0.235, -0.240, 5.180), ot)
    m = Obem("ty", np.array([E[0] + 0.02, E[1] - 0.05, E[2] - 0.13]), dict(open=0.5), fwd=(0, 1, 0), lean=10)
    m.tolko = True
    s_ = max(pod * 0.7, k)
    m.ruka(-1, W, [("kulak", 1.0)], un(vlerp((-0.10, 0.60, 0.78), (-0.20, 0.97, 0.06), s_)), un(vlerp((0.30, -0.30, 0.90), (0.16, -0.02, 0.98), s_)), None, (0.75, -0.25, -0.60))
    return m


_mz = _u.muzh8


def muzh8(t):
    """Увидел кулак: брови вверх, глаза на него; после удара голову уносит в сторону и назад."""
    m = _mz(t)
    if t < UD:
        q = io_(t, 0.12, 0.34)
        m.P.update(by=-0.75 * q, bi=-0.35 * q, look=0.10 + 0.30 * q, lookY=0.05 + 0.20 * q, open=0.52 + 0.30 * q, talk=0.28 * q)
    elif t < B1:
        m.P["talk"], m.P["wi"] = 0.9 * (1 - 0.6 * cl((t - UD) / 0.4)), -0.45
    return m


_u.kulak8, _u.muzh8 = kulak8, muzh8


def tikho(f):
    """Удар: цветной свет сзади слабее, иначе на повёрнутом лице стоят малиновые пятна."""
    def g(t):
        vid14.KRAI_SIL[0] = 0.22
        try:
            return f(t)
        finally:
            vid14.KRAI_SIL[0] = 1.0

    return g


def bez_nozhki(f):
    """Стол без латунной ноги: снизу она торчала жёлтым клином."""
    def g(t):
        if "стол14б" not in _S:
            q = Geo()
            q.lathe([(0, ZT - 0.040), (RT - 0.006, ZT - 0.040), (RT, ZT - 0.034), (RT, ZT - 0.006), (RT - 0.006, ZT), (0, ZT)], LAK, T_(ST[0], ST[1], 0), 160, 60)
            q.lathe([(RT + 0.0005, ZT - 0.031), (RT + 0.004, ZT - 0.027), (RT + 0.004, ZT - 0.012), (RT + 0.0005, ZT - 0.008)], K2.LAT, T_(ST[0], ST[1], 0), 160, 60)
            q.lathe([(0.20, FL), (0.20, FL + 0.012), (0.05, FL + 0.03), (0.040, ZT - 0.04)], LAK, T_(ST[0], ST[1], 0), 64, 60)
            _S["стол14б"] = q.done()
        s_ = _U["стол"]
        _U["стол"] = _S["стол14б"]
        try:
            return f(t)
        finally:
            _U["стол"] = s_

    g.build = init6
    return g


u1, u2 = bez_nozhki(tikho(_u.u1)), bez_nozhki(_u.u2)

# ------------------------------------------------------------ педаль
CHER = m2("4a4a5c", "2a2a3a", "12121e", "07070d", "d8dcf4", "34364c", hard=0, hiw=1.0, line=0.40, ref=0.14)
CHER2 = m2("16161e", "0c0c12", "050508", "020204", "707490", "14141c", hard=0, hiw=0.3, line=0.4)

Pd.REZ = m2("2c3150", "262b48", "1a1e36", "0c0e1c", "8c98cc", "2c3458", hard=0, hiw=0.0, line=0.45)  # тона коврика рядом: тень на рёбрах больше не рябит
KOV = m2("1e2138", "1b1e34", "15172a", "0a0c18", "3c4468", "20243c", hard=0, hiw=0.0, line=0.0)


def u3(t):
    """Жмёт бордовая штанина, а на «газ» та же нога уже твоя: серо-синяя брючина и чёрный ботинок."""
    init6()
    tvoya = t >= SMENA
    D = Pd.init()
    if "ботинок ты" not in D:
        g = Geo()
        N11.tufla(g, np.eye(4), CHER, CHER2)
        D["ботинок ты"], D["ботинок он"] = g.done(), D["ботинок"]
        g = Geo()  # ковёр вокруг коврика: раньше там была чёрная дыра
        for x0, x1, y0, y1 in ((-0.42, 0.52, -0.9, -0.392), (-0.42, -0.278, -0.392, 0.34), (0.218, 0.52, -0.392, 0.34), (-0.278, 0.218, 0.222, 0.34)):
            g.face([(x0, y0, -0.0105), (x1, y0, -0.0105), (x1, y1, -0.0105), (x0, y1, -0.0105)], KOV)
        D["ковёр14"] = g.done()
    n = t - NAZH
    nj = in_(t, NAZH, NAZH + 0.13, 1.7)
    ot = 0.05 * exp(-(n - 0.13) * 14) * sin((n - 0.13) * 50) if n > 0.13 else 0
    ug = mix(41 + 1.2 * sin(t * 13), 16.0, nj) + 25 * ot
    k = cl((t - B2) / (B3 - B2))
    dr = (0.0022 if n > 0.10 else 0.0007) * np.array([sin(t * 83), 0, sin(t * 97)])
    C0 = np.array([0.0, 0.135, 0.107])
    az, el, R_k = math.radians(-24 + 5 * k), math.radians(19), 0.560 - 0.05 * io_(k, 0, 1)
    sh = 0.006 * exp(-max(n - 0.12, 0) * 7) * np.array([sin(n * 55), 0, sin(n * 44)]) * (n > 0.12)
    E = C0 + R_k * np.array([cos(az) * cos(el), sin(az) * cos(el), sin(el)]) + sh + dr
    X = Heap()
    PL = T_(0, 0, 0.022)  # у места съёмки свой чёрный пол на нуле: всё стоит чуть выше, иначе коврик с ним мерцает
    X.add(D["ковёр14"], PL)
    b_, Pd.BRUM = Pd.BRUM, BRUKI_TY if tvoya else Ob.MAT["muzh"]["tkan"]
    D["ботинок"] = D["ботинок ты"] if tvoya else D["ботинок он"]
    try:
        Pd.polozhi(X, PL, ug)
    finally:
        Pd.BRUM = b_
    f = 0.5 + 0.5 * sin(t * 17)  # фонари сверху: чем сильнее газ, тем чаще
    X.light((0.42, -0.22, 0.60), "dfe4ff", 1.0, 0.85 + 0.55 * f * nj), X.light((-0.30, 0.34, 0.55), "6c8cff", 1.2, 0.75), X.light((0.14, 0.30, 0.42), "ff5a48", 0.7, 0.10 + 0.22 * nj), X.light((0.16, -0.16, 0.26), "8c9cff", 0.75, 0.95), X.light((0.02, -0.42, 0.30), "ffb478", 0.60, 0.55)
    kino.look(vin=0.40, con=0.18, sat=1.06, bloom=0.12)
    L = [Near((Sa.init()["pl"], X, (E, C0 + 0.6 * sh, 46 - 3 * k, 2.0 - 2.0 * k), ((0, 0.15, 0.15), 0.62), None), line=0.003, key=198)]
    e = t - SMENA
    if 0 <= e < 0.10:
        L.append(lambda c: c.drawRect(skia.Rect.MakeWH(1080, 1920), pt("dfe6ff", 0.34 * (1 - e / 0.10))))
    return L


# ------------------------------------------------------------ об пол
def _oskolki():
    r = np.random.default_rng(12)
    R = []
    for i in range(58):
        a, h = r.uniform(0, 2 * pi), r.uniform(0.004, 0.085)
        kr = i < 12  # дюжина крупных кусков, остальное крошка
        n_, L_ = r.integers(3, 6), r.uniform(0.018, 0.030) if kr else r.uniform(0.004, 0.013)
        P = np.array([[L_ * r.uniform(0.6, 1.2) * cos(q), L_ * r.uniform(0.6, 1.6) * sin(q), 0] for q in np.sort(r.uniform(0, 2 * pi, n_))])
        V = np.array([cos(a), sin(a), 0]) * r.uniform(0.25, 1.15) + [0, 0, r.uniform(0.45, 1.75)]
        R.append((np.array([0.036 * cos(a), 0.036 * sin(a), h]), P, V, un(r.normal(size=3)), r.uniform(200, 900), r.uniform(0, 360)))
    K = [(np.array([0.02 * cos(a), 0.02 * sin(a), 0.03]), np.array([cos(a), sin(a), 0]) * r.uniform(0.15, 1.05) + [0, 0, r.uniform(0.6, 2.0)], r.uniform(0.0012, 0.0058)) for a in r.uniform(0, 2 * pi, 120)]
    return R, K


_u.OSK = _oskolki()
_br = _u.bryzgi


def mokryy(v, t):
    """Мокрый тёмный пол: в нём стоят вытянутые отражения огней зала, на бит ярче."""
    w = cam(v)
    P = PAD * [1, 1, 0] + [0, 0, PAD[2]]
    d = (P - w.E) @ w.R.T
    y0 = float(w.H / 2 - w.F * d[1] / d[2])
    p, cv = bit(t)
    q = np.random.default_rng(8)
    S_ = [(q.uniform(-60, 1140), q.uniform(40, 130), q.uniform(330, 760), int(q.integers(0, 4)), q.uniform(0.10, 0.34)) for _ in range(15)]

    def f(c):
        yg = y0 - 150
        c.drawRect(skia.Rect.MakeLTRB(0, yg, 1080, 1920), pt(sh=lin(0, yg, 0, 1920, [C("06030a", 0.0), C("06030a", 0.55), C("040208", 0.80)], [0, 0.35, 1])))
        for x, sw, h, i, a in S_:
            col = (cv, "ff4a70", "7c9cff", "ffb070")[i]
            a *= 0.75 + 0.6 * math.exp(-4 * p)
            for j in range(9):  # отражение рвётся на ряби
                yy, hh = yg + 40 + h * j / 9, h / 9 * 1.5
                xx, w_ = x + 7 * sin(2.1 * j + 5 * t + x), sw * (0.42 + 0.16 * sin(1.7 * j + x))
                c.drawOval(skia.Rect.MakeLTRB(xx - w_, yy, xx + w_, yy + hh), pt(col, 0.62 * a * (1 - j / 10), blur=15, mode="Plus"))

    return f


def bryzgi(v, n):
    g = _br(v, n)
    m_ = mokryy(v, VREMYA[0])

    def f(c):
        m_(c)
        g(c)

    return f


_u.bryzgi = bryzgi


def u4(t):
    L = _u.u4(t)
    if t < OB:
        PADv = PAD
        k = cl((t - B3) / (DUR - B3))
        v = (PADv + np.array([0.200, -0.520 + 0.05 * k, 0.135]), PADv + np.array([0.0, 0.0, 0.030]), 40.0 - 2 * k, 5.0 - 3 * k)
        i = next(i for i, x in enumerate(L) if isinstance(x, Stakan))
        L.insert(i, mokryy(v, VREMYA[0]))
    return L


u4 = bez_nozhki(u4)
u3.build = init6


def top(c, t):
    """Удар: кадр света, за ним лучи от скулы."""
    n = t - UD
    if -0.004 <= n < 0.045:
        c.drawRect(skia.Rect.MakeWH(1080, 1920), pt("fff0dc", 0.22))
    if -0.004 <= n < 0.13:
        q = np.random.default_rng(6)
        k = cl(n / 0.13)
        x0, y0 = 590, 800
        for i in range(22):
            a = 2 * pi * (i + q.uniform(-0.3, 0.3)) / 22
            r0, r1 = 170 + 420 * k + q.uniform(0, 90), 420 + 760 * k + q.uniform(0, 260)
            w = q.uniform(0.010, 0.026) * (1 - 0.6 * k)
            P = [(x0 + r0 * cos(a), y0 + r0 * sin(a)), (x0 + r1 * cos(a - w), y0 + r1 * sin(a - w)), (x0 + r1 * cos(a + w), y0 + r1 * sin(a + w))]
            c.drawPath(poly(P), pt("fff2dc", 0.85 * (1 - k)))


import vremya14
from stol_kadry14 import karta, po

_top, DUR, TITLES = top, vremya14.DUR["s06"], []
K_ = karta([(0, 0), (0.42, 0.56), (0.98, 1.02), (1.86, 2.24), (2.20, 2.62), (2.62, 2.80), (2.74, 3.14), (2.86, 3.30), (3.2333, 3.80)])  # «бьёшь» — удар, «нажал» — педаль, «газ» — нога твоя, конец — стакан об пол
top = lambda c, t: _top(c, K_(t))
_u.SHOTS = [(po(u1, K_), 0.0, None), (po(u2, K_), 0.98, None), (po(u3, K_), 1.86, None), (po(u4, K_), 2.74, None)]
SHOTS = vid14.scena(_u, 0.167)
BYSTRO = [(0, 0.3, 5), (0.3, 0.7, 10), (0.7, 1.86, 5), (2.1, 2.4, 6), (2.74, 3.3, 8)]

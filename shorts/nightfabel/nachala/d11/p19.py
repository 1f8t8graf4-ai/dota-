""""«Его деньги лежат прямо за тобой, просто протяни руку. Но тебе обидно, и ты жмёшь на газ:»
Рука тянется к сумке и не берёт; кнопка замка падает перед лицом Вадима; ботинок вдавливает педаль, стрелка прыгает."""
from forma import *
import kino, ulitsa11 as Ul, salon11 as Sa, pedali11 as Pd, p17
import mixkit as MX, night, wheels, go
import ploskiy  # noqa
import beg10  # noqa: поза «кулак»
import t10p as P10
from go import Far, Near
from lyudi11 import *
from ruki10 import Ruka10
from p17 import CX, szadi, steklo_szadi, zad_, mashina, fonari

T0 = at("Его деньги") - 0.05
TYAN = at("просто протяни") + 0.02  # рука пошла к сумке
STOY = at("протяни руку") + 0.38  # замерла
NAZ = at("руку. Но") + 0.12  # сжалась и ушла
T1 = at("Но тебе обидно") - 0.05
KLAC = at("обидно, и") + 0.10  # замок щёлкнул
T2 = at("и ты жмёшь") - 0.05
GAZ = at("жмёшь на") + 0.10  # нога пошла вниз
DUR = at("«Получишь") - 0.05


_PR = [{}, {}]


def prezhnyaya(f, *a):
    """Сцена с ладонями стоит на прежней улице: её склад вещей держим отдельно от новой."""
    z = night._N, wheels._V
    night._N, wheels._V = _PR
    try:
        return f(*a)
    finally:
        night._N, wheels._V = z


def init():
    Ul.init(), Sa.init(), Pd.init()
    if hasattr(P10.s9, "build") and not _PR[0]:
        prezhnyaya(P10.s9.build)


def kv(t):
    return round(t * 60) / 60


# ------------------------------------------------------------ деньги за спиной
def ruka_(t, v, y):
    """Твоя рука из-за плеча: тянется к ручке сумки, замирает в ладони от неё, сжимается и уходит."""
    f = io_(t, TYAN - 0.10, STOY)
    n = t - NAZ
    u = io_(t, NAZ + 0.10, T1 + 0.10)
    k = io_(t, NAZ - 0.06, NAZ + 0.16)
    dr = 0.0028 * sin(t * 41) * f * (1 - k) + 0.0018 * sin(t * 27)
    W3 = vlerp((-0.300, -0.560, 0.600), (-0.075, -0.752, 0.690), f) + np.array([dr, 0.010 * k + 0.30 * u, 0.4 * dr - 0.10 * u])
    El = W3 + np.array([-0.105, 0.190, 0.012])
    Sh = El + np.array([-0.12, 0.06, -0.10])
    fi = un(np.array([0.060, -1.0, 0.20 - 0.22 * k]))
    ba = un(np.array([0.10, 0.20 - 0.35 * k, 1.0]))
    o = np.array([CX, y, 0])
    r = Ruka10(cam(v), "maks", o + Sh, o + El, o + W3, [("open1", 0.80 * (1 - k)), ("relax", 0.20 * (1 - k)), ("kulak", k)], fi, ba, left=False, L=(-0.35, 0.30, 0.88), r=(0.060, 0.050, 0.0385), kist_=1.0, sc=16.0, rim="8cb8ff", warm="ffcf9a")
    return Ruki(v, o + W3, [r], svet=svet_pov("ffcf9a", "6f8cff"))


def s1(t):
    """Диван за спиной: сумка пристёгнута, рука почти достаёт."""
    k = cl((t - T0) / (T1 - T0))
    bros = 1 - out(t, T0 - 0.02, T0 + 0.34, 3.0)  # взгляд рывком назад
    y = 3.0
    E = np.array([CX + 0.060 - 0.050 * io_(k, 0.1, 0.9), y - 0.300 - 0.190 * io_(k, 0.05, 0.85), 1.165 - 0.045 * io_(k, 0, 0.8)])
    nk = 0.55 + 0.45 * io_(t, TYAN - 0.30, STOY - 0.10)  # взгляд ниже: пачка и рука над титрами
    A = np.array([CX + Sa.SX + 0.030 - 0.9 * bros, y - 1.26 + 0.3 * bros, 0.655 + 0.03 * bros - 0.195 * nk])
    v = (E, A, 50, mix(-2.5, 1.0, k) + 5 * bros)
    M0 = Sa.mesto(-0.034 * 1.08 + 0.006)

    def vesh(X, M):
        Sa.sumka(X, M @ M0)
        X.add(Sa.remen(1.0, 1.0), M @ M0)
        X.light((CX + Sa.SX, y - 1.10, 1.02), "ffe2a0", 0.75, 0.55 * io_(t, T0 + 0.5, TYAN + 0.6) * (1 - io_(t, NAZ, T1)))

    kino.look(vin=0.36, con=0.15, sat=1.08, bloom=0.14)
    L_ = [Far((Ul.init()["pl"], szadi(t, y, v), v, ((CX, y - 14, 2), 26.0)), soft=5.0), lambda c: steklo_szadi(c, v, y, t), zad_(t, v, vesh, 1.08, 191, y=y)]
    if t > TYAN - 0.12:
        try:
            L_.append(ruka_(t, v, y).sloy(191, v))
        except ValueError:
            pass
    return L_


# ------------------------------------------------------------ замок
def knopka(X, M, h):
    """Кнопка замка на двери: шток с колечком, грибок. h — на сколько торчит, м."""
    if "к" not in _K:
        g = Geo()
        g.lathe([(0.0105, 0.0), (0.0110, 0.0016), (0.0080, 0.0030), (0.0058, 0.0032)], Sa.HROM, None, 40)
        _K["о"] = g.done()
        g = Geo()
        g.lathe([(0.0034, -0.040), (0.0034, 0.0), (0.0034, 0.0170)], Sa.HROM, None, 28)
        g.lathe([(0.0035, 0.0042), (0.0038, 0.0046), (0.0038, 0.0088), (0.0035, 0.0092)], KRAS, None, 28)
        P = [(0.0036, 0.0150), (0.0043, 0.0158), (0.0043, 0.0172), (0.0046, 0.0195), (0.0053, 0.0235), (0.0064, 0.0280), (0.0076, 0.0318), (0.0083, 0.0340), (0.0084, 0.0354), (0.0076, 0.0368), (0.0050, 0.0376), (0, 0.0378)]
        g.lathe(P, SLON, None, 56), g.lathe([(0.0079, 0.0325), (0.0085, 0.0338), (0.0086, 0.0354), (0.0078, 0.0370), (0.0050, 0.0378), (0, 0.0380)], Sa.HROM, None, 56)
        g.lathe([(0.0085, 0.0342), (0.0088, 0.0347), (0.0085, 0.0352)], Sa.HROM, None, 56)
        _K["к"] = g.done()
    X.add(_K["о"], M).add(_K["к"], M @ T_(0, 0, h - 0.0378))


_K = {}
SLON = mat2("5c6288", "2c3052", "0e1024", "05060e", "f4f8ff", "4c5688", hard=0, hiw=1.0, line=0.35, ref=0.16)
KRAS = mat2("ff4c50", "c02438", "50101c", "24080c", "ffd0c0", "a02838", hard=0, hiw=0.7, line=0.4)


def s2(t):
    """Кнопка замка сама падает вниз. За мокрым стеклом Вадим."""
    k = cl((t - T1) / (T2 - T1))
    y = 3.0
    n = t - KLAC
    h = mix(0.0365, 0.0105, in_(t, KLAC - 0.07, KLAC, 2.0)) + (0.0022 * exp(-n * 22) * sin(n * 70) if n > 0 else 0)
    sh = shake(t, [(KLAC, 0.0012, 5.0)])
    E = np.array([CX - 0.606 - 0.018 * io_(k, 0, 1), y + 0.030, 1.011]) + sh
    A = np.array([CX - 0.800, y - 0.006, 1.014 - 0.003 * k]) + 0.6 * sh
    v = (E, A, 35, mix(-1.5, 0.5, k))
    F = prezhnyaya(P10.s9, P10.q.DUR + t - T1)[0].r  # за стеклом та же улица, что была с ладонями
    dF = np.array([0.0, 0.0, 0.03 * k])
    D = Sa.init()
    M = mashina(y)
    Y_ = Heap()
    Y_.add(D["перёд"], M)
    knopka(Y_, M @ T_(-0.800, 0.0, 0.9732), h)
    Y_.light((CX - 0.58, y + 0.17, 1.10), "ffcf94", 0.80, 1.15), Y_.light((CX - 0.72, y - 0.20, 1.06), "7ca4ff", 0.60, 0.95), Y_.light((CX - 0.62, y + 0.02, 0.90), "ffb47c", 0.60, 0.55)

    def za(c):
        """Вадим за стеклом, не в резкости; капли на стекле."""
        c.saveLayer(None, skia.Paint(ImageFilter=skia.ImageFilters.Blur(6.0, 6.0)))
        tq = kv(t)
        HT = P10.q.HITS
        cx, cy, s_ = 560 - 26 * k, 760, 1.0
        PH = [(cx + 300, 800, 1, HT[0], 12, 1), (cx - 296, 830, -1, HT[1], -12, 1)]
        P10.za_steklom(c, P10.q.DUR - 0.05 + 0.02 * sin(tq * 9), cx, cy, 1.0, 0.0, PH, HT)
        c.restore()
        c.drawRect(skia.Rect.MakeWH(W, H), pt("16245c", 0.20))
        q_ = rnd(23).random((210, 5))
        for i, (a, b, r, e, w_) in enumerate(q_):
            x, yy = 1080 * a, 1500 * ((b + (0.16 * (t - T1) * (0.4 + e) if i % 6 == 0 else 0)) % 1.0)
            R = 3 + 17 * r**3.2
            if i % 6 == 0:
                c.drawPath(rr(x - R * 0.30, yy - 130 * w_, R * 0.6, 130 * w_, R * 0.3), pt("c8dcff", 0.16))
            c.drawPath(ell(x, yy, R * 0.88, R), pt(sh=lin(x, yy - R, x, yy + R, [C("0a1230", 0.60), C("4464a8", 0.26), C("eaf2ff", 0.72)], [0, 0.55, 1])))
            c.drawPath(ell(x - R * 0.28, yy - R * 0.34, R * 0.18, R * 0.24), pt("ffffff", 0.92))

    kino.look(vin=0.40, con=0.16, sat=1.08, bloom=0.14)
    return [Far((F[0], F[1], (F[2][0] + dF, F[2][1] + dF, 30.0 - 1.5 * k, v[3]), F[3]), soft=15.0, dim=0.92, over=za), Near((D["pl"], Y_, v, ((CX - 0.8, y, 0.95), 0.30), None), line=0.0016, key=192)]


# ------------------------------------------------------------ газ
PX = CX - 0.22


def s3(t):
    """Сверху приборы: стрелка прыгает; снизу ботинок вдавливает педаль."""
    k = cl((t - T2) / (DUR - T2))
    y = 3.0
    n = t - GAZ
    naj = in_(t, GAZ, GAZ + 0.13, 1.7)
    ot = 0.05 * exp(-(n - 0.13) * 14) * sin((n - 0.13) * 50) if n > 0.13 else 0
    ug = mix(41 + 1.2 * sin(t * 13), 16.0, naj) + 25 * ot
    dr = (0.0022 if n > 0.10 else 0.0007) * np.array([sin(t * 83), 0, sin(t * 97)])
    M = T_(PX, y + 0.30, 0.22)
    sh = shake(t, [(GAZ + 0.12, 0.0060, 7.0)])
    az, el, R_k = rad_(31 - 6 * k), rad_(20), 0.600 - 0.055 * io_(k, 0, 1)
    C0 = np.array([PX, y + 0.468, 0.318])
    E = C0 + R_k * np.array([cos(az) * cos(el), -sin(az) * cos(el), sin(el)]) + sh + dr
    A = C0 + 0.6 * sh
    v = (E, A, 52, mix(3.0, 1.0, k))
    X = Heap()
    Pd.polozhi(X, M, ug)
    X.light((PX + 0.42, y + 0.16, 0.78), "ffd09c", 1.7, 1.55), X.light((PX - 0.34, y + 0.60, 0.62), "7c9cff", 1.5, 1.35), X.light((PX + 0.10, y + 0.66, 0.50), "ff6450", 1.1, 0.45 + 0.55 * naj)
    ob = 0.85 + 0.05 * sin(t * 37) + 5.5 * back(t, GAZ + 0.06, GAZ + 0.36, 1.2) + (0.10 * sin(t * 71) if n > 0.3 else 0)
    per = "P" if t < T2 + 0.20 else "D"
    sk = 0.0 if n < 0.18 else min(40.0, 130 * (n - 0.18) ** 1.2)

    def verh(c):
        """Панель приборов поверх, край наискосок."""
        P = [(0, 0), (1080, 0), (1080, 560), (0, 668)]
        c.save(), c.clipPath(poly(P), doAntiAlias=True)
        c.drawRect(skia.Rect.MakeWH(1080, 700), pt(sh=lin(0, 0, 0, 660, ["10132c", "1c2146", "0a0c1e"], [0, 0.5, 1])))
        tr = (7 if n > 0.1 else 1.5)
        c.save(), c.translate(540 + tr * sin(t * 83), 322 + tr * sin(t * 97)), c.rotate(-3.0), c.scale(2.74, 2.74), c.translate(-190, -82.5)
        for bl, a in ((16, 0.45), (5, 0.35)):
            c.drawPath(rr(4, 4, 372, 157, 26), pt("5c74ff", a * 0.6, blur=bl))
        c.drawPath(rr(-9, -9, 398, 183, 34), pt(sh=lin(0, -9, 0, 174, ["3c4270", "12142c"])))
        Sa.pribor(c, sk, ob, per, "05:07")
        c.drawPath(poly([(20, 0), (150, 0), (60, 165), (-40, 165)]), pt("ffffff", 0.05))
        c.restore()
        c.drawRect(skia.Rect.MakeWH(1080, 120), pt(sh=lin(0, 0, 0, 120, [C("04050e", 0.85), C("04050e", 0.0)])))
        if n > 0.05:
            c.drawPath(ell(330, 330, 330, 260), skia.Paint(AntiAlias=True, Color4f=skia.Color4f(1.0, 0.30, 0.22, 0.16 * min(1, n * 5)), MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 60), BlendMode=skia.BlendMode.kScreen))
        c.restore()
        c.drawLine(-20, 670, 1100, 558, pt("04050e", 0.55, 26, blur=10)), c.drawLine(-20, 670, 1100, 558, pt("ffc45c", 1, 9))

    kino.look(vin=0.36, con=0.16, sat=1.08, bloom=0.12)
    return [Near((Sa.init()["pl"], X, v, ((PX, y + 0.36, 0.35), 0.62), None), line=0.003, key=193), verh]


for f_ in (s1, s2, s3):
    f_.build = init
SHOTS = [(s1, T0, ("рывок", 1.0, 0.0, 0.16)), (s2, T1, None), (s3, T2, None)]
import baza

TITLES = [(q, min(e, DUR)) for q, e in baza.TITLES if T0 - 0.1 < q[0][1] < DUR - 0.1]
top = lambda c, t: None

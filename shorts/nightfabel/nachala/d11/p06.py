"""«Ради него ты выходишь с презентацией, но диск подменили: вместо посёлка на экране два бегемота. Они делают третьего. Зал ржёт…»"""
from zal11 import *
import zal11 as Z, begemot as BG, t05, r01, kino, go, gorod7
from okno import Layer
from go import Near, Far
from ploskiy import cam, proj
from t05 import disk_good, disk_bad, ring_, plate, STI, STB, DSU

T0 = at("Ради него") - 0.05
IN_ = (at("него ты") + 0.02, at("ты выходишь") + 0.20)  # лоток с диском уехал
HOD = (at("ты выходишь") + 0.05, at("с презентацией") + 0.10)  # вышел к трибуне
LAMP = at("презентацией") + 0.14
T2 = at("но диск") - 0.05
PEEL = (at("диск подменили") + 0.06, at("подменили") + 0.42)
T3 = at("вместо посёлка") - 0.05
GL = at("экране два") - 0.16  # картинку порвало
UP = (at("два бегемота") - 0.06, at("бегемота. Они") - 0.06)  # всплыли
KISS = at("Они делают") + 0.10
DUCK = at("делают третьего") + 0.02
BABY = at("третьего") + 0.05
LAF = at("Зал ржёт") - 0.02
DUR = at("но ты уговариваешь") - 0.05
UN = 0.01 / CM  # единица старых вещей в метрах
_D = {}


def still(key, fn, t, z=0.6, n=8, src=()):
    """Кадр другой сцены картинкой RGB, хранится в кэше."""
    if key not in _D:
        m = max(int(os.path.getmtime(f)) for f in src) if src else 0
        p = os.path.join(os.environ.get("KESH", "/tmp"), f"k11-{key}-{m}-{int(z * 100)}.png")
        if not os.path.exists(p):
            a = go.go4.paint(t, fn, z, n)
            cv2.imwrite(p, np.clip(a[..., :3], 0, 255).astype("u1"))
        _D[key] = np.ascontiguousarray(cv2.imread(p)[..., ::-1])
    return _D[key]


HERE = os.path.dirname(os.path.abspath(__file__))
f_ = lambda *a: [os.path.join(HERE, q) for q in a]


def village():
    import p05

    return still("posyolok", lambda q: (p05.init2(), p05.s2(28.36))[1], 28.36, 0.75, 9, f_("p05.py", "kab11.py"))


def river():
    return still("reka", lambda q: dikie(at("бегемота. Они") + 0.62, True), 36.4, 0.6, 8, f_("p06.py"))


t05.village, t05.river = village, river  # рисунки на диске — с новых кадров


def zoo():
    if "zoo" not in _D:
        tx = Tex(4096, 1000)
        BG.fill(tx)
        _D["zoo"] = dict(b=BG.build(tx), pl=BG.place(tx))
    return _D["zoo"]


KAP = mat2("f4faff", "b8cce8", "5c7cb0", "24406c", "ffffff", "9cb8e0", hard=0, hiw=1.0, line=0.0)


def bryzgi(X, x, y, n, k=1.0, sd=0, num=70):
    """Мелкие капли короной."""
    if not 0 < n < 0.8:
        return
    q = rnd(90 + sd)
    for i in range(num):
        a, v, u, r = q.uniform(0, 2 * pi), q.uniform(0.5, 1.8) * k, q.uniform(1.1, 3.2) * k, q.uniform(0.004, 0.013) * k
        z = u * n - 5.0 * n * n
        if z > -0.02:
            X.ball(KAP, (x + (0.25 * k + v * n) * cos(a), y + (0.22 * k + v * n) * sin(a), z), r * (1 - 0.4 * n))


class Voda:
    """Приёмник вещей: всё, что под водой, прижимает к глади, иначе подводная часть зеркалится вверх тёмным пятном."""

    def __init__(s, X):
        s.X = X

    def add(s, g, M=None, mt=None, V=None, N=None):
        if g is None:
            return s
        v = np.asarray(g["V"] if V is None else V, "f8")
        n = np.asarray(g["N"] if N is None else N, "f8")
        if M is not None:
            v = v @ M[:3, :3].T + M[:3, 3]
            n = n @ np.linalg.inv(M[:3, :3])
            n = n / np.maximum(np.linalg.norm(n, axis=1, keepdims=True), 1e-9)
        v = v.copy()
        v[:, 2] = np.maximum(v[:, 2], -0.030)
        s.X.add(dict(g, V=v, N=n), None if mt is None else np.eye(4), mt) if mt is not None else s.X.add(dict(g, V=v, N=n))
        return s


ESHCHO = ((-0.62, 1.25, 0.50, -80, 0.10), (0.66, 1.45, 0.50, -98, 0.40), (0.02, 2.35, 0.50, -90, 0.70))  # где, размер, поворот, на какой секунде реплики
VST, DLV = 310.0, 1.30  # вставка «Очень старательно»: своё место на шкале сцен, сколько длится


def film(t):
    """Секунда передачи: на вставке она идёт дальше, поэтому после неё сдвинута."""
    return LAF + t - VST if t >= VST else t + DLV if t >= LAF else t


def dikie(t, one=False):
    """Передача о природе: двое всплыли, коснулись носами, нырнули; расступились, и между ними вынырнул третий."""
    D = zoo()
    X = Heap()
    B = D["b"]
    X.add(BG.reeds())
    g = Geo()
    rip = []
    dv = io_(t, DUCK, DUCK + 0.26)
    re = [io_(t, BABY + 0.10 + 0.08 * i, BABY + 0.46 + 0.08 * i) for i in (0, 1)]
    kiss = io_(t, KISS - 0.22, KISS + 0.10)
    for i, s in enumerate((-1, 1)):
        up = back(t, UP[i], UP[i] + 0.34, 1.5)
        z = 0.16 + 0.07 * re[i] - 0.95 * (1 - up) - 0.95 * dv * (1 - re[i]) - 0.02 * re[i] + 0.012 * sin(2.4 * t + 2 * i)
        x = s * (1.10 - 0.16 * kiss * (1 - dv) + 0.40 * re[i])
        yaw = (-30 if s < 0 else 212) + (12 if s < 0 else -12) * kiss * (1 - re[i]) + (6 if s < 0 else -6) * re[i]
        nod = -5 + 5 * kiss * (1 - dv) + 14 * dv * (1 - re[i]) + 3 * re[i]
        y = 0.10 + 0.05 * i
        if z > -0.60:
            BG.show(Voda(X), B, T_(x, y, z) @ R_("z", yaw) @ R_("y", nod), jaw=16 * (i == 1) * re[i] + 10 * (i == 0) * io_(t, UP[1], UP[1] + 0.2) * (1 - kiss))
        for t0, k in ((UP[i], 1.0), (DUCK + 0.12, 0.8), (BABY + 0.12 + 0.1 * i, 0.8)):
            rip.append((x, y - 0.1, t0, k))
        for t0, k in ((UP[i] + 0.04, 0.8), (DUCK + 0.14, 0.9), (BABY + 0.16 + 0.1 * i, 0.8)):
            bryzgi(X, x - s * 0.35, y - 0.10, t - t0, k, i + int(t0 * 10), 60)
    bo = io_(t, DUCK + 0.12, DUCK + 0.30) * (1 - io_(t, BABY + 0.02, BABY + 0.35))
    if bo > 0:  # пузыри
        q = rnd(3)
        for j in range(150):
            a, r = q.uniform(0, 2 * pi), 0.62 * math.sqrt(q.random())
            p = (t * q.uniform(2.6, 5.0) + q.random()) % 1.0
            X.ball(KAP, (r * 1.25 * cos(a), -0.10 + r * 0.8 * sin(a), -0.010 + 0.02 * sin(pi * p)), bo * (0.008 + 0.026 * q.random() ** 1.8) * sin(pi * p) ** 0.6)
    m = t - BABY
    if m > -0.02:  # третий: выскочил по плечи, смотрит на нас
        k = back(t, BABY - 0.02, BABY + 0.30, 2.4)
        z = -0.36 + 0.52 * k + 0.02 * sin(9 * m) * exp(-m)
        BG.show(Voda(X), B, T_(0.0, -0.42, z) @ R_("z", -84) @ R_("y", -20 + 6 * sin(7 * m) * exp(-1.5 * m)) @ S_(0.56), jaw=26 * abs(sin(m * 6)) * exp(-1.6 * m))
        bryzgi(X, 0.0, -0.60, m, 0.85, 7, 90)
        rip.append((0.0, -0.60, BABY, 1.2))
    for j, (dx, dy, k_, ya, e) in enumerate(ESHCHO):  # «Очень старательно»: следом выныривают ещё трое, один за другим
        m = t - LAF - e
        if m > -0.02:
            k = back(t, LAF + e - 0.02, LAF + e + 0.26, 2.4)
            z = -0.30 * k_ / 0.5 + 0.86 * k_ * k + 0.016 * sin(9 * m) * exp(-m)
            BG.show(Voda(X), B, T_(dx, dy, z) @ R_("z", ya) @ R_("y", -20 + 6 * sin(7 * m) * exp(-1.5 * m)) @ S_(k_), jaw=24 * abs(sin(m * 6 + j)) * exp(-1.6 * m))
            bryzgi(X, dx, dy - 0.16, m, 0.7, 11 + j, 70)
            rip.append((dx, dy - 0.16, LAF + e, 0.9))
    for x, y, t0, k in rip:  # круги по воде
        for j in range(3):
            s = t - t0 - 0.10 * j
            if 0 < s < 1.1:
                r = 0.35 + 1.5 * s
                BG.foam(g, x, y, r, r * 0.92, t, 0.030 * k * (1 - s / 1.1) ** 1.2, j)
    if g.V:
        X.add(g.done())
    if one:
        return D["pl"], X, ((0, -3.7, 0.95), (0, 0, 0.26), 36, 0), ((0, 0.6, 0), 4.5), None
    return D["pl"], X


# ------------------------------------------------------------ рисунки зала
def img(c, im, box, x, y, w, h):
    t05.img(c, im, box, x, y, w, h)


SLB = (0.0, 0.30, 1.0, 0.665)  # какой кусок кадра с посёлком идёт на экран


def slaid(c, w=10.0, h=10.0):
    """Первый кадр презентации на экране."""
    img(c, village(), (0.02, 0.255, 0.98, 0.795), 0, 0, w, h)


def snimok(c):
    """Экран телефона: снимают бегемотов."""
    img(c, river(), (0.14, 0.12, 0.86, 0.92), 0, 0, 7.6, 15.6)
    c.drawRect(skia.Rect.MakeXYWH(0, 12.6, 7.6, 3), pt("000000", 0.45)), c.drawCircle(3.8, 14.1, 0.95, pt("ffffff")), c.drawCircle(3.8, 14.1, 0.74, pt("ff3848"))
    c.drawCircle(0.9, 0.9, 0.26, pt("ff3848")), lab(c, "00:07", 1.5, 0.9, 0.75, BOLD(), pt("ffffff"), 0)


def kovr(c):
    """Ковролин с ромбами, 8 × 8."""
    c.drawRect(skia.Rect.MakeWH(8, 8), pt("4c2c54"))
    for i in range(-1, 9):
        for j in range(-1, 9):
            c.drawPath(poly([(i + 0.5, j + 0.08), (i + 0.92, j + 0.5), (i + 0.5, j + 0.92), (i + 0.08, j + 0.5)]), pt("6c3c68", 1, 0.05))
            c.drawCircle(i + 0.5, j + 0.5, 0.09, pt("c08a5c", 0.9))


KOVT = mat2("e8dce8", "a898b8", "4c4068", "1c1430", "ffffff", "786890", hard=0, tex=1, hiw=0.0, line=0.1)


def zal():
    if "зал" in _D:
        return _D
    D = _D
    tx = Tex(4096, 8192)
    tx.add("крышка", 44, 32, verhp, 44)
    tx.add("зад", 40, 8.6, zadp, 44)
    tx.add("диск", 12, 12, disk_good, 90)
    tx.add("подмена", 12, 12, disk_bad, 90)
    tx.add("слайд", 10, 10, slaid, 110)
    tx.add("снимок", 7.6, 15.6, snimok, 40)
    tx.add("знак", 10, 10, znak, 34)
    tx.add("ковёр", 8, 8, kovr, 60)
    tx.add("нет", 10, 10, net, 60)
    g = Geo()
    a, (b, c) = SCX, SCZ
    for x0, x1, z0, z1 in ((-12, -a, -1, 14), (a, 12, -1, 14), (-a, a, -1, b), (-a, a, c, 14)):  # стена с дырой под экран
        quad(g, (x0, 0.30, z0), (1, 0, 0), (0, 0, 1), x1 - x0, z1 - z0, PANT)
    w = 0.12
    for s in (-1, 1):
        rbox(g, (s * (a + w / 2 - 0.02), 0.05, (b + c) / 2), (w, 0.40, c - b + 2 * w), 0.03, RAM, n=2)
        g.box((s * (a + w + 0.02), -0.06, (b + c) / 2), (0.03, 0.03, c - b + 2 * w), LED)
    for z, s in ((b - w / 2 + 0.02, -1), (c + w / 2 - 0.02, 1)):
        rbox(g, (0, 0.05, z), (2 * a, 0.40, w), 0.03, RAM, n=2)
        g.box((0, -0.06, z + s * (w / 2 + 0.02)), (2 * a + 2 * w, 0.03, 0.03), LED)
    for s in (-1, 1):  # бархатные складки
        def shtora(u, v, s=s):
            x = a + 0.24 + 1.75 * u
            y = -0.30 - 0.15 * np.abs(np.sin(u * 17)) ** 0.7 - 0.03 * np.sin(u * 41)
            return s * x, y, 0.55 + 9.6 * v

        grid(g, shtora, 80, 6, SHT, None, None, flip=s < 0)
        for i in range(56):  # рейки на боковых стенах
            y = -0.55 - 0.235 * i
            rbox(g, (s * 5.20, y, 5.0), (0.10, 0.115, 10.0), 0.02, PAN, n=1)
        quad(g, (s * 5.28, 0.3 if s > 0 else -14.5, 0) if s > 0 else (-5.28, -14.5, 0), (0, -1 if s > 0 else 1, 0), (0, 0, 1), 14.8, 10.2, PANT)
        for y in (-2.6, -5.8, -9.0):  # бра
            rbox(g, (s * 5.08, y, 4.4), (0.14, 0.30, 0.70), 0.03, RAM, n=2)
            for e in (-1, 1):
                g.box((s * 5.05, y, 4.4 + e * 0.37), (0.10, 0.22, 0.03), LEDW)
    # потолок: балки и линии света
    quad(g, (-6, 0.4, 10.0), (1, 0, 0), (0, -1, 0), 12, 15, PANT)
    for i in range(7):
        rbox(g, (0, -0.9 - 2.0 * i, 9.75), (10.6, 0.34, 0.50), 0.04, PAN, n=1)
        for x in (-3.6, -1.2, 1.2, 3.6):
            g.lathe([(0.10, 0.0), (0.08, 0.02), (0, 0.02)], LEDW, T_(x, -1.9 - 2.0 * i, 9.96) @ R_("x", 180), 14)
    # сцена
    rbox(g, (0, -1.15, 0.275), (8.6, 2.9, 0.55), 0.03, ORE, n=2)
    g.box((0, -2.615, 0.46), (8.4, 0.02, 0.03), LEDW)
    for i in range(2):
        rbox(g, (-3.4, -2.75 - 0.30 * i, 0.19 - 0.09 * i + 0.09), (1.3, 0.32, 0.18), 0.02, ORE, n=1)
    # ступени зала с ковром и огоньками прохода
    U = tx.full("ковёр")
    g.face([(-6, -3.9, 0.004), (6, -3.9, 0.004), (6, -2.6, 0.004), (-6, -2.6, 0.004)], KOVT, U)
    for i, (y, n, dz, off) in enumerate(ROWS):
        for x0 in (-6, -2, 2):
            g.face([(x0, y - 0.62, dz + 0.004), (x0 + 4, y - 0.62, dz + 0.004), (x0 + 4, y + 0.62, dz + 0.004), (x0, y + 0.62, dz + 0.004)], KOVT, tx.uv("ковёр", (0, 2.5), (8, 2.5), (8, 0), (0, 0)))
        quad(g, (6, y - 0.62, dz - 0.4), (-1, 0, 0), (0, 0, 1), 12, 0.4, KOV)
        quad(g, (-6, y + 0.62, dz - 0.4), (1, 0, 0), (0, 0, 1), 12, 0.4, KOV)
    D["зал"] = g.done()
    # аппаратная: полка под проектором
    g = Geo()
    rbox(g, (0, PR[1] - 0.35, PR[2] - 0.045), (3.4, 1.35, 0.09), 0.02, ORE, n=2)
    g.box((0, PR[1] + 0.325, PR[2] - 0.045), (3.4, 0.012, 0.03), LAT)
    quad(g, (-3, PR[1] + 0.2, PR[2] - 0.09), (1, 0, 0), (0, 0, -1), 6, 3.7, PANT)
    D["полка"] = g.done()
    D["проектор"], D["лоток"] = proektor(tx), lotok(tx)
    for nm, q in (("д1", "диск"), ("д2", "подмена")):
        g = Geo()
        plate(g, 0.85 * CM, 5.95 * CM, 0.034, t05.DSC, tx, q, None, 90)
        g.lathe([(0.8 * CM, 0.0), (0.8 * CM, 0.033), (6.0 * CM, 0.033), (6.0 * CM, 0.0)], DSU, None, 90)
        D[nm] = g.done()
    D["накл"] = t05.sticker(tx, "диск", 5.9 * CM, 0.0)
    D["трибуна"] = tribuna(tx)
    ryady(), snimaet(tx)
    g = Geo()  # экран рисунком: для вида из аппаратной
    g.face([(-a, 0.06, b), (a, 0.06, b), (a, 0.06, c), (-a, 0.06, c)], EKR1, tx.full("слайд"))
    D["экран"] = g.done()
    g = Geo()
    g.face([(-a, 0.08, b), (a, 0.08, b), (a, 0.08, c), (-a, 0.08, c)], EKRS, tx.full("нет"))
    D["тёмный"] = g.done()
    D["мелочь"] = melochp(tx)
    sk = grad([(0, "0a0a24"), (1, "14123a")])
    gt = np.full((64, 64, 3), 20, "u1")
    pl = Place(tx.done(), gt, (-16.0, 16.0, 2.0), sk, (180.0, 90.0, 0.02), L=(0.12, 0.55, 0.85), fog=(20, 17, 52, 14.0, 70.0, 1, 1), GW=np.full((256, 256), 255, "u1"), gw=(-100.0, 100.0, 256 / 200.0, 1.0), wet=0.0, hgt=4.0, dark=0.4)
    pl.tn = np.array([0.62, 0.62, 0.84, 1.0, 0.5])
    D["плзал"] = pl
    q = Place.__new__(Place)  # у пульта теплее: горит лампа
    q.__dict__.update(pl.__dict__)
    q.tn = np.array([0.92, 0.84, 0.88, 1.0, 0.5])
    D["плпульт"] = q
    D["пульт"] = pult(tx)
    return D


EKR1 = lum("ffffff", 0.30, tex=1)
EKRS = lum("ffffff", 0.18, tex=1)


def net(c):
    """Синий экран: проектор читает диск, 10 × 10."""
    c.drawRect(skia.Rect.MakeWH(10, 10), pt(sh=lin(0, 0, 0, 10, ["2f49a8", "233a90"])))
    lab(c, "ПРЕЗЕНТАЦИЯ", 5, 4.35, 0.98 * 8.6 / lwid("ПРЕЗЕНТАЦИЯ", 0.98, BLACK()), BLACK(), pt("ffffff")), lab(c, "диск читается…", 5, 5.55, 0.56, BOLD(), pt("c8d8ff", 0.9))
    c.drawPath(rr(1.6, 6.3, 6.8, 0.34, 0.17), pt("16245c")), c.drawPath(rr(1.6, 6.3, 5.3, 0.34, 0.17), pt("8fb0ff"))
    for i in range(80):
        c.drawRect(skia.Rect.MakeXYWH(0, i * 0.125, 10, 0.04), pt("000000", 0.06))


def melochp(tx):
    """На полке: пульт, программа встречи, стакан, провод."""
    g = Geo()
    y, z = PR[1], PR[2]
    M = T_(-0.44, y - 0.30, z) @ R_("z", 24)
    rbox(g, (0, 0, 0.010), (0.045, 0.150, 0.018), 0.007, GRF, M, n=3)
    for i in range(4):
        for j in range(3):
            g.lathe([(0.0045, 0.019), (0.0040, 0.021), (0, 0.021)], (REDL if i == 3 and j == 0 else BEL), M @ T_(-0.013 + 0.013 * j, -0.045 + 0.022 * i, 0), 10)
    for i in range(5):
        g.box((0.42 + 0.002 * i, y - 0.34 - 0.003 * i, z + 0.002 + 0.003 * i), (0.148, 0.21, 0.002), VOR_, T_(0, 0, 0))
    g.lathe([(0.032, 0), (0.037, 0.105), (0.0355, 0.105), (0.030, 0.006), (0, 0.006)], BEL, T_(0.36, y + 0.05, z), 28)
    P = [(-0.17, y - 0.17, z + 0.05), (-0.20, y - 0.24, z + 0.012), (-0.32, y - 0.20, z + 0.008), (-0.50, y - 0.05, z + 0.008), (-0.80, y + 0.02, z + 0.008), (-1.4, y + 0.0, z + 0.008)]
    g.tube([tuple(p) for p in K_smooth(P)], 0.0055, CHER, 10)
    return g.done()


def K_smooth(P, n=8):
    import stol11

    return stol11.desk3(P, n)


def ryady():
    """Кто где сидит: (ряд, место, где, вид, кресло пустое). Дальние ряды — вещами попроще."""
    if "ряды" not in _D:
        R, K_, L_ = [], [], []
        for r, (y, n, dz, off) in enumerate(ROWS):
            for i in range(n):
                x = (i - (n - 1) / 2) * 0.70 + off
                L_.append((r, i, x, y, dz, (i * 7 + r * 5 + 1) % 12, (i * 5 + r * 2) % 8 == 3))
        for lod in (0, 1):  # кресла склеены по рядам
            for r in range(len(ROWS)):
                _D["кр", lod, r] = skleit([(kresloz(lod), T_(x, y, dz)) for r_, i, x, y, dz, kd, p in L_ if r_ == r])
                _D["пуб", lod, r] = skleit([(zritel(kd, lod), T_(x, y + 0.10, dz + 0.50) @ R_("x", 1.5 * sin(i * 1.9 + r * 2.3)) @ R_("y", 2 * sin(i * 2.7 + r))) for r_, i, x, y, dz, kd, p in L_ if r_ == r and not p])
        _D["ряды"] = L_
    return _D["ряды"]


def zriteli(X, t, ymin=-99, tel=True, dal=False):
    """Ряды: люди сидят, на «третьем» смеются, поднимают телефоны."""
    laugh = io_(t, BABY + 0.14, LAF + 0.02)
    lod = lambda r: int(dal or r < 2)
    R = [r for r in range(len(ROWS)) if ROWS[r][0] >= ymin]
    L_ = ryady()
    for r in R:
        X.add(_D["кр", lod(r), r])
        if laugh <= 0:
            X.add(_D["пуб", lod(r), r])
    if laugh <= 0:
        return
    for r, i, x, y, dz, kd, pusto in L_:
        if r not in R or pusto:
            continue
        ph, w = i * 1.9 + r * 2.3, 15 + (i * 3 + r) % 5
        a = laugh * (0.5 + 0.5 * abs(sin(t * w * 0.5 + ph)))
        M = T_(x, y + 0.10, dz + 0.50 + 0.030 * a) @ R_("x", (8 if (i + r) % 3 else -11) * a + 1.5 * sin(ph)) @ R_("y", 5 * laugh * sin(t * w * 0.45 + ph) + 2 * sin(i * 2.7 + r)) @ R_("z", 14 * sin(ph * 1.7) * laugh)
        X.add(zritel(kd, lod(r)), M)
        if tel and (i * 3 + r * 4) % 5 == 1:
            k = back(t, BABY + 0.14 + 0.05 * ((i + 2 * r) % 6), BABY + 0.46 + 0.05 * ((i + 2 * r) % 6), 1.3)
            if k > 0.05:
                X.add(Z._Z["тел"], T_(x, y + 0.10, dz + 0.50 - 0.45 * (1 - k)))


def ty(X, t, x=2.05):
    """Ты: выходишь к трибуне, показываешь на экран, потом хватаешься за голову."""
    if t < HOD[1]:
        u = cl((t - HOD[0]) / (HOD[1] - HOD[0]))
        M = T_(mix(4.4, x, u), -1.55, 0.55) @ R_("z", -90 + 90 * io_(t, HOD[1] - 0.16, HOD[1] + 0.02))
        o = orator(hod=u * 2 * pi * 1.6)
    else:
        M = T_(x, -1.55, 0.55)
        o = orator(None, io_(t, LAMP - 0.25, LAMP + 0.05) * (1 - io_(t, GL + 0.05, GL + 0.3)), io_(t, UP[1] + 0.05, UP[1] + 0.35), io_(t, GL + 0.02, GL + 0.28))
    for g, m in o:
        X.add(g, M @ m)


def stsena(X, t, bright=1.0, col="ffd8a0"):
    D = _D
    X.add(D["зал"]).add(D["трибуна"], T_(2.95, -1.75, 0.55))
    X.light((0, -0.8, 5.0), col, 12.0, 1.05 * bright), X.light((0, -3.0, 7.6), col, 9.0, 0.55 * bright)
    for s in (-1, 1):
        X.light((s * 4.6, -4.2, 5.2), "ffb478", 4.2, 0.65)
    X.light((0.0, -7.6, 5.6), col, 6.5, 0.75 * bright), X.light((0.0, -13.0, 6.0), "7c8cec", 12.0, 1.15)


# ------------------------------------------------------------ аппаратная: диск въезжает в проектор, луч бьёт в экран
def luch(v, t, k, col="cfe0ff"):
    """Луч от объектива к экрану, в нём пыль."""
    w = cam(v)
    s = proj(w, [PR + [0.115, 0.20, 0.085]])[0][0]
    Q = proj(w, [(-SCX, 0, SCZ[0]), (SCX, 0, SCZ[0]), (SCX, 0, SCZ[1]), (-SCX, 0, SCZ[1])])[0]

    def f(c, *_):
        if k <= 0.01:
            return
        m = np.mean(Q, 0)
        for P, a in (((s, Q[0], Q[3], Q[2], Q[1]), 0.16), ((s, Q[0], Q[1]), 0.10), ((s, Q[0] * 0.75 + Q[1] * 0.25, Q[1] * 0.70 + Q[0] * 0.30), 0.10)):
            sh = skia.GradientShader.MakeRadial(tuple(map(float, s)), float(np.hypot(*(m - s))) * 1.35, [C(col, min(1, a * 3.0) * k), C(col, a * 1.3 * k), C(col, a * 0.30 * k)], [0, 0.22, 1])
            c.drawPath(poly([tuple(p) for p in P]), skia.Paint(AntiAlias=True, Shader=sh, BlendMode=skia.BlendMode.kPlus, MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 11)))
        q = rnd(8)
        for i in range(60):
            u, a, b = 0.10 + 0.85 * ((q.random() + t * q.uniform(0.02, 0.07)) % 1.0), q.random(), q.random()
            p = s + ((Q[0] * (1 - a) + Q[1] * a) * (1 - b) + (Q[3] * (1 - a) + Q[2] * a) * b - s) * u
            c.drawCircle(float(p[0]), float(p[1]), q.uniform(1.0, 3.4), pt("ffffff", q.uniform(0.15, 0.6) * k))
        r = 150 * k
        c.drawCircle(float(s[0]), float(s[1]), r, skia.Paint(AntiAlias=True, Shader=skia.GradientShader.MakeRadial(tuple(map(float, s)), r, [C("ffffff", 0.95 * k), C(col, 0.35 * k), C(col, 0)], [0, 0.25, 1]), BlendMode=skia.BlendMode.kPlus))

    return f


def disk_(X, t, out_, nm, spin=0.0, dz=0.0):
    """Лоток выдвинут на out_ (0…1), на нём диск."""
    p = PR + TOC + np.array([0, 0.080 - 0.166 * out_, 0])
    X.add(_D["лоток"], T_(*p))
    X.add(_D[nm], T_(p[0], p[1], p[2] + dz) @ R_("z", spin) @ S_(UN))
    return p


def s1(t):
    """Лоток с диском уезжает в проектор, ты выходишь на сцену, загорается экран."""
    D = zal()
    X = Heap()
    k = io_(t, LAMP - 0.04, LAMP + 0.16) * (1 - 0.35 * gorb_(t, LAMP + 0.10, LAMP + 0.22))
    stsena(X, t, 0.22 + 0.85 * k, "a8c0ff" if k < 0.3 else "ffd8a0")
    X.add(D["полка"]).add(D["мелочь"]).add(D["проектор"], T_(*PR)).add(D["пульт"], T_(0.10, PR[1] - 0.62, PR[2]))
    X.add(D["экран"] if k > 0.4 else D["тёмный"])
    o = 1 - io_(t, *IN_)
    p = disk_(X, t, o, "д1", 0.0)
    zriteli(X, t, tel=False, dal=True)
    ty(X, t)
    X.light(tuple(PR + [-0.55, -0.55, 0.75]), "ffd2a0", 1.5, 1.35), X.light(tuple(PR + [0.8, -0.5, 0.45]), "8c9cff", 1.2, 0.6)
    X.light(tuple(PR + [0.115, 0.32, 0.10]), "dfe8ff", 0.5, 1.4 * k)
    c = PR + TOC + np.array([0, -0.086, 0])
    u = io_(t, IN_[0] + 0.12, HOD[1] - 0.10)
    e = cl((t - T0) / (IN_[1] - T0))
    E = vlerp(vlerp(c + [0.05, -0.150, 0.235], c + [0.03, -0.165, 0.215], e), (0.16, -13.84, 4.30), u)
    A = vlerp(c + [0.0, 0.012, 0.0], (0.0, 0.0, 2.95), u)
    E, A = vlerp(E, (0.10, -13.72, 4.32), io_(t, LAMP - 0.1, T2)), vlerp(A, (0.0, 0.0, 3.05), io_(t, LAMP - 0.1, T2))
    h = io_(t, HOD[1] - 0.45, HOD[1] + 0.10) * (t - HOD[1] + 0.20)  # над залом камера плывёт вперёд, не замирает
    E = np.asarray(E) + np.array([-0.10, 0.52, -0.16]) * h
    A = np.asarray(A) + np.array([-0.05, 0.0, -0.05]) * h
    sh = shake(t, [(IN_[1], 0.0016 if u < 0.6 else 0.004, 5.0)])
    if u < 0.55:
        kino.focus(E, c, near=0.10, far=0.16, rf=16 * (1 - u), rn=8, k=0.6)
    else:
        kino.dof(60, 90, 0.1, 0.55, 1.05, 7 * (u - 0.4))
    kino.look(vin=0.34, con=0.20, sat=1.10)
    r = mix(0.35, 7.0, io_(t, IN_[1] - 0.05, IN_[1] + 0.15))
    v = (np.asarray(E) + sh, np.asarray(A) + sh, mix(50, 45, u), mix(-6, 0, u))
    return D["плпульт"], X, v, (tuple(c) if r < 3 else (0, -5.5, 2.0), r), None, luch(v, t, k)


def gorb_(t, a, b):
    k = cl((t - a) / (b - a))
    return sin(pi * k) if 0 < k < 1 else 0.0


s1.build = zal


def s2(t):
    """Тот же лоток: наклейка «Презентация» отлетает, под ней диск с бегемотами."""
    D = zal()
    X = Heap()
    stsena(X, t, 0.6)
    X.add(D["полка"]).add(D["мелочь"]).add(D["проектор"], T_(*PR))
    o = out(t, T2 - 0.12, T2 + 0.14, 2.0)
    p = disk_(X, t, o, "д2", 0.0)
    k = cl((t - PEEL[0]) / (PEEL[1] - PEEL[0]))
    f = max(0.0, t - PEEL[1] + 0.10)
    if f < 0.5:
        yc = -5.9 * CM + 11.8 * CM * 1.15 * k ** 1.5
        P = T_(*(p + [0, 0, 0.0030])) @ T_(-0.35 * f, 0.05 * f, 0.9 * f * f + 0.25 * f) @ R_("x", -140 * f) @ R_("y", 60 * f) @ S_(UN)
        for g in D["накл"]:
            z0 = r01.Z1
            v, nn = r01.curl(g["V"] + [0, 0, z0], g["N"], yc, 0.42) if k > 0 else (g["V"] + [0, 0, z0], g["N"])
            X.add(dict(g, V=v - [0, 0, z0], N=nn), P)
    X.light(tuple(PR + [-0.45, -0.60, 0.65]), "ffd2a0", 1.4, 1.55), X.light(tuple(PR + [0.7, -0.5, 0.40]), "8c9cff", 1.2, 0.7)
    c = PR + TOC + np.array([0, -0.086, 0])
    u = io_(t, T2 - 0.1, PEEL[1] + 0.1)
    E = vlerp(c + [0.10, -0.175, 0.20], c + [-0.02, -0.105, 0.225], u)
    A = vlerp(c + [0.0, 0.02, 0.0], c + [0.0, 0.004, 0.0], u)
    sh = shake(t, [(PEEL[1] - 0.05, 0.003, 5.0)])
    kino.focus(E, c, near=0.10, far=0.12, rf=16, rn=8, k=0.6)
    kino.look(vin=0.36, con=0.20, sat=1.10)
    return D["плпульт"], X, (E + sh, A + sh * 0.5, 46, mix(9, -2, u)), (tuple(c), 0.35), None


s2.build = zal


# ------------------------------------------------------------ зал: экран, затылки, телефоны
def dist(t):
    d = mix(11.4, 11.0, io_(t, T3, KISS - 0.4))
    d = mix(d, 9.9, io_(t, KISS - 0.35, BABY - 0.05))
    return mix(d, 11.6, io_(t, BABY + 0.05, LAF + 0.2)) - 0.30 * (t - T3) + 0.55  # и ровный наезд поверх остановок


def ekran(d):
    """Экран в точках кадра 1080 × 1920."""
    k = 540 / (d * math.tan(rad_(F0 / 2)))
    return 540 - SCX * k, 960 - (SCZ[1] - CZ) * k, 2 * SCX * k, (SCZ[1] - SCZ[0]) * k


def art(c, t, d):
    """Поверх картинки: посёлок, помехи, подпись передачи."""
    x, y, w, h = ekran(d)
    c.save()
    c.clipRect(skia.Rect.MakeXYWH(x, y, w, h))
    k = w / 840
    u = (t - GL) / 0.26
    if u < 1:
        q, n = rnd(int(t * 30) + 5), 14
        a = 0.0 if u < 0 else 1 - abs(2 * u - 1)
        for i in range(n):
            if u > 0 and q.random() < u * 1.15:
                continue
            c.save()
            c.clipRect(skia.Rect.MakeXYWH(x, y + h * i / n, w, h / n + 1))
            c.translate(x + (q.uniform(-1, 1) * 210 * k * a if u > 0 else 0), y)
            slaid(c, w, h)
            c.restore()
        if u > 0:
            for i in range(9):
                c.drawRect(skia.Rect.MakeXYWH(x + q.uniform(-0.1, 0.7) * w, y + q.random() * h, q.uniform(0.2, 0.9) * w, q.uniform(6, 34) * k), pt(("4af0ff", "ff3f6c", "ffffff")[i % 3], 0.75 * a))
    if u > 0.8:  # подпись передачи о природе
        f = io_(t, GL + 0.24, GL + 0.42)
        c.save()
        c.translate(x + w * (0.045 - 0.6 * (1 - f)), y + h * 0.045)
        c.scale(k, k)
        c.drawRect(skia.Rect.MakeXYWH(0, 0, 400, 92), pt("0e1c1c", 0.78))
        c.drawRect(skia.Rect.MakeXYWH(0, 0, 10, 92), pt("ffc84c"))
        lab(c, "БЕГЕМОТЫ", 30, 31, 37, BLACK(), pt("ffffff"), al=0.0)
        lab(c, "брачный сезон", 30, 70, 24, kit.SANS(True), pt("ffdc90"), al=0.0)
        c.restore()
        c.save()
        c.translate(x + w * 0.70, y + h * 0.045)
        c.scale(k, k)
        c.drawPath(rr(0, 0, 208, 52, 10), pt("0e1c1c", 0.6))
        lab(c, "ДИКАЯ ПРИРОДА", 104, 26, 19 * 176 / lwid("ДИКАЯ ПРИРОДА", 19, BLACK()), BLACK(), pt("ffffff"))
        c.restore()
    for i in range(0, 200):  # строки экрана
        c.drawRect(skia.Rect.MakeXYWH(x, y + h * i / 200, w, h / 200 * 0.35), pt("000000", 0.05))
    c.restore()


def beam(c, t, d):
    """Луч над головами: из аппаратной к углам экрана, в нём пыль."""
    x, y, w, h = ekran(d)
    s = (600.0, -420.0)
    col = "ffe0a8" if t > GL + 0.13 else "b8d0ff"
    for P, a in (((x, y + h), 0.07), ((x + w * 0.5, y + h), 0.05), ((x + w, y + h), 0.07)):
        z = 0.24 * w
        sh = skia.GradientShader.MakeRadial(s, math.hypot(P[0] - s[0], P[1] - s[1]), [C(col, a), C(col, 0.0)])
        c.drawPath(poly([s, (P[0] - z, P[1]), (P[0] + z, P[1])]), skia.Paint(AntiAlias=True, Shader=sh, BlendMode=skia.BlendMode.kPlus))
    q = rnd(14)
    for i in range(46):
        u = (q.random() + t * q.uniform(0.01, 0.05)) % 1.0
        v = 0.25 + 0.65 * q.random()
        px, py = s[0] + (x + w * u - s[0]) * v, s[1] + (y + h - s[1]) * v
        c.drawCircle(px + 8 * sin(t + i), py, q.uniform(1.0, 3.0), pt("fff0d0", q.uniform(0.10, 0.38)))


def s3(t):
    D = zal()
    tf, t = film(t), min(t, LAF - 0.03) if t >= VST else t  # зал на вставке ещё молчит
    d = dist(tf)
    pw, Xw = dikie(tf)
    f = 2 * math.degrees(math.atan(math.tan(rad_(F0 / 2)) * d / 11.0 * 0.86))
    vw = ((0, -4.05, 1.10), (0, 0, 0.02), f, 0)
    X = Heap()
    warm = io_(t, GL, GL + 0.26)
    stsena(X, t, 1.0, cmix("a8c0ff", "ffb878", warm))
    zriteli(X, t, -d + 0.9)
    ty(X, t)
    v = ((0, -d, CZ), (0, 0, CZ), F0, 0)
    kino.look(vin=0.30, con=0.20, sat=1.10)
    return [Far((pw, Xw, vw, ((0, 0.6, 0), 4.5)), soft=0.0, over=lambda c: art(c, tf, d)), Near((D["плзал"], X, v, ((0, -5.5, 2.0), 7.5)), line=0.010, key=81), lambda c: beam(c, t, d)]


def init3():
    zal(), zoo()


s3.build = init3
SHOTS = [(s1, T0, None), (s2, T2, ("рывок", 0, -26, 0.10)), (s3, T3, ("рывок", 0, 26, 0.10)), (s3, VST, None)]
import baza

TITLES = [(q, min(e, DUR)) for q, e in baza.TITLES if T0 - 0.1 < q[0][1] < DUR - 0.1]
top = lambda c, t: None

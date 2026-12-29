"""Вещи кабинета шефа для p13 и p15: папка «Полигон», шредер с заявлением, дверь с табличкой, ключ от клуба. Метры."""
from forma import *
import kit, kab11 as K, bumagi11 as B
from kab11 import DZ, BORD, CHP, LISTV, PAGEM, WOODP, BRONZ
from stol11 import LAT, STAL, CHER
from wheels import grid as setka

PW, PH = 21.0, 29.7
KARM = mat2("e8d4bc", "c0a48c", "5c4854", "2a1c2c", "fff4e0", "a08c8c", hard=0, hiw=0.1, line=0.35)
PLAS = mat2("e84c44", "a8222c", "44101f", "1c0a14", "ffd0c0", "b04040", hard=0, hiw=1.0, line=0.5, ref=0.08)
PLAT = mat2("ffffff", "d8c8c4", "68505c", "1c0a14", "ffffff", "b8a0a4", tex=1, hard=0, hiw=0.5, line=0.0)
SHILD = mat2("ffffff", "c8cce0", "50587c", "0c1024", "ffffff", "98a4c8", tex=1, hard=0, hiw=0.4, line=0.0)
LATT = mat2("d8ccb8", "a89070", "503420", "2a160c", "ffe8b8", "b09868", tex=1, hard=0, hiw=0.25, line=0.0)
SINV = mat2("54647c", "303c58", "121830", "080a18", "c0d4f0", "485878", hard=0, hiw=0.5, line=0.4)
STEN = mat2("2c5058", "1c343e", "0c1824", "060c14", "8cc0c4", "284c58", hard=0, hiw=0.15, line=0.3)
DVER = mat2("a86040", "743c28", "30151a", "160a0e", "ffd4a0", "8c5040", hard=0, hiw=0.75, line=0.45, tex=1)
KOVR = mat2("b43c40", "7c2430", "2c1020", "140810", "ffb0a0", "883840", hard=0, hiw=0, line=0.3)
PLAF = lum("ffe2a8", 0.85)
PARK = mat2("b46a44", "7c402a", "301820", "160a0e", "ffd4a0", "8c5440", hard=0, hiw=0.4, line=0, tex=1, ref=0.10)
ZELD = lum("8cff6c", 0.9)
_K = {}


def HAND():
    """Рукописный шрифт."""
    if "h" not in _K:
        _K["h"] = skia.Typeface.MakeFromFile(os.path.join(os.environ["FONTS"], "MarckScript-Regular.ttf"))
    return _K["h"]


def fit(c, s, x, y, h, w, f, p, al=0.5):
    lab(c, s, x, y, h * min(1.0, w / lwid(s, h, f)), f, p, al)


def polig(c):
    """Секретный лист: полигон под участками 1, 2, 3 и рука шефа «Всё знаю»."""
    from poligon11 import treug

    q = rnd(4)
    c.drawRect(skia.Rect.MakeWH(PW, PH), pt("f4ecdc"))
    for _ in range(200):
        c.drawCircle(q.uniform(0, PW), q.uniform(0, PH), q.uniform(0.02, 0.09), pt("8c7460", 0.18))
    fit(c, "СОВЕРШЕННО СЕКРЕТНО", 10.5, 1.45, 0.62, 12, BOLD(), pt("b8283c"))
    fit(c, "ПОЛИГОН", 10.5, 4.0, 2.9, 17.0, BLACK(), pt("1c2040"))
    fit(c, "ХИМИЧЕСКОГО ОРУЖИЯ", 10.5, 6.75, 1.5, 17.0, BLACK(), pt("b8283c"))
    x0, y0, w, h = 1.8, 8.6, 17.4, 9.4
    for i, (a, b) in enumerate((("b88858", "8c6040"), ("7cb068", "588c50"), ("98a0b0", "6c7490"))):
        x = x0 + i * w / 3
        c.save(), c.clipRect(skia.Rect.MakeXYWH(x, y0, w / 3, h)), c.drawRect(skia.Rect.MakeXYWH(x, y0, w / 3, h), pt(a))
        for j in range(14):
            if i == 0:
                c.drawLine(x, y0 + j * 0.75, x + 6, y0 + j * 0.75 - 0.9, pt(b, 0.9, 0.16))
            elif i == 1:
                c.drawCircle(x + q.uniform(0.3, 5.5), y0 + q.uniform(0.3, 9), q.uniform(0.15, 0.55), pt(b, 0.9))
            else:
                c.drawLine(x + j * 0.95 - 0.4, y0, x + j * 0.95 - 0.4, y0 + h, pt(b, 0.5, 0.07)), c.drawLine(x, y0 + j * 0.95, x + 6, y0 + j * 0.95, pt(b, 0.5, 0.07))
        c.restore()
    zone = ell(10.5, y0 + 5.1, 8.0, 3.2)
    c.save(), c.clipPath(zone, True)
    c.drawPath(zone, pt("e03038", 0.30))
    for j in range(-10, 40):
        c.drawLine(j * 0.8, y0 + 10, j * 0.8 + 6, y0, pt("c01c30", 0.75, 0.16))
    c.restore()
    c.drawPath(zone, pt("c01c30", 1, 0.24))
    for i in range(3):
        x = x0 + (i + 0.5) * w / 3
        c.drawRect(skia.Rect.MakeXYWH(x0 + i * w / 3, y0, w / 3, h), pt("1c2040", 1, 0.12))
        c.drawCircle(x - 1.85, y0 + 1.15, 0.86, pt("fff6e4")), c.drawCircle(x - 1.85, y0 + 1.15, 0.86, pt("1c2040", 1, 0.12))
        lab(c, str(i + 1), x - 1.85, y0 + 1.15, 1.05, BLACK(), pt("1c2040"))
    treug(c, 10.5, y0 + 5.3, 2.1)
    lab(c, "С документом ознакомлен:", 1.9, 19.75, 0.72, kit.SERIF(True), pt("1c2040"), 0)
    fit(c, "Всё знаю.", 1.7, 22.6, 3.0, 12.4, HAND(), pt("2446b8"), 0)
    fit(c, "Шеф", 13.2, 25.4, 3.0, 6.6, HAND(), pt("2446b8"), 0)
    c.drawLine(1.9, 27.0, 11.4, 27.0, pt("1c2040", 0.8, 0.05)), lab(c, "за два года до твоей подписи", 1.9, 27.75, 0.5, kit.SERIF(), pt("1c2040", 0.9), 0)


def zayav(c):
    """Заявление на пенсию."""
    c.drawRect(skia.Rect.MakeWH(PW, PH), pt("fbf6ea"))
    fit(c, "ЗАЯВЛЕНИЕ", 10.5, 3.4, 2.7, 17.4, BLACK(), pt("1c2040"))
    fit(c, "НА ПЕНСИЮ", 10.5, 7.1, 2.7, 17.4, BLACK(), pt("c02c3c"))
    c.drawLine(1.8, 9.4, 19.2, 9.4, pt("1c2040", 0.8, 0.09))
    for i, s in enumerate(("Прошу отпустить меня", "на заслуженный отдых,", "к внукам и на рыбалку.")):
        fit(c, s, 1.9, 12.0 + 2.9 * i, 1.75, 17.2, HAND(), pt("2446b8"), 0)
    fit(c, "Шеф", 12.4, 23.0, 2.7, 6.4, HAND(), pt("2446b8"), 0)
    c.drawLine(11.6, 25.0, 19.2, 25.0, pt("1c2040", 0.8, 0.06)), lab(c, "подпись", 15.4, 25.8, 0.55, kit.SERIF(), pt("1c2040", 0.8))


def oblo(c):
    """Обложка дела, 23,5 × 32,5."""
    c.drawRect(skia.Rect.MakeWH(23.5, 32.5), pt("7c2234"))
    q = rnd(3)
    for _ in range(2600):
        c.drawPath(ell(q.uniform(0, 23.5), q.uniform(0, 32.5), q.uniform(0.03, 0.12), 0.03), pt("4c1020" if q.random() < 0.6 else "b05060", 0.35))
    c.drawPath(rr(0.7, 0.7, 22.1, 31.1, 0.3), pt("d8a860", 0.8, 0.10))
    c.drawPath(rr(3.2, 7.0, 17.1, 9.4, 0.25), pt("f4ecdc")), c.drawPath(rr(3.5, 7.3, 16.5, 8.8, 0.2), pt("1c2040", 1, 0.10))
    fit(c, "ПОЛИГОН", 11.75, 10.4, 2.6, 14.6, BLACK(), pt("1c2040")), fit(c, "участки 1, 2, 3", 11.75, 13.8, 1.3, 14, kit.SERIF(True), pt("b8283c"))


def shild(c):
    c.drawRect(skia.Rect.MakeWH(27, 3.2), pt("14172a"))
    fit(c, "УНИЧТОЖИТЕЛЬ БУМАГ", 13.5, 1.6, 1.25, 25, BOLD(), pt("e8ecff"))


def dverT(c):
    """Латунная табличка на двери, 34 × 12."""
    c.drawRect(skia.Rect.MakeWH(34, 12), pt(sh=lin(0, 0, 34, 12, ["ffe8b0", "e8b868", "ffe4a8", "d8a458"])))
    c.drawPath(rr(0.7, 0.7, 32.6, 10.6, 0.6), pt("5c3418", 0.9, 0.18))
    lab(c, "КАБИНЕТ", 17, 3.4, 1.55, BOLD(), pt("4a2814")), fit(c, "ШЕФА", 17, 7.6, 4.0, 24, BLACK(), pt("3a1e10"))
    for x in (1.9, 32.1):
        for y in (1.9, 10.1):
            c.drawCircle(x, y, 0.5, pt("8c5c28")), c.drawLine(x - 0.3, y - 0.2, x + 0.3, y + 0.2, pt("3a1e10", 1, 0.12))


def birkaT(s, n=None, col="c42c34"):
    """Пластиковая бирка 5,2 × 8,0: крупное слово, снизу строка помельче."""

    def fn(c):
        c.drawRect(skia.Rect.MakeWH(5.2, 8.0), pt(col))
        c.drawPath(rr(0.30, 0.30, 4.6, 7.4, 0.55), pt("fff4e4", 0.9, 0.07))
        if n is None:
            fit(c, s, 2.6, 4.1, 2.2, 4.35, BLACK(), pt("fff8ea"))
            fit(c, "ключ владельца", 2.6, 6.3, 0.5, 4.0, BOLD(), pt("ffe0c0"))
        else:
            fit(c, s, 2.6, 3.1, 1.0, 4.1, BLACK(), pt("fff8ea")), fit(c, "КЛУБА", 2.6, 4.25, 0.8, 4.1, BOLD(), pt("ffe0c0"))
            fit(c, n, 2.6, 6.15, 1.75, 4.1, BLACK(), pt("ffd84a"))

    return fn


class List(Tex):
    """Лист кабинета шефа и рисунки этого файла."""

    def __init__(s, w, h):
        super().__init__(w, h + 5200)

    def done(s):
        s.add("полиг", PW, PH, polig, 90), s.add("заявл", PW, PH, lambda c: (zayav(c), __import__("korobka11").ugol(c)), 86), s.add("облож", 23.5, 32.5, oblo, 46)
        s.add("шильд", 27, 3.2, shild, 48), s.add("дверь", 34, 12, dverT, 44), s.add("бирка", 5.2, 8.0, birkaT("КЛУБ"), 190)
        _K["tx"] = s
        return super().done()


# ------------------------------------------------------------ папка
def papka(tx):
    """Дело «Полигон» без верхней крышки; низ в нуле. Возвращает (папка, крышка, высота листа)."""
    g = Geo()
    rbox(g, (0, 0, 0.002), (0.235, 0.325, 0.004), 0.0018, BORD, n=2)
    z = stack(g, 0.21, 0.297, 0.0042, 30, LISTV, None, seed=8, t=0.0003, jit=0.0008, group=5)
    g.face([(-0.105, -0.1485, z + 0.0005), (0.105, -0.1485, z + 0.0005), (0.105, 0.1485, z + 0.0005), (-0.105, 0.1485, z + 0.0005)], PAGEM, tx.full("полиг"))
    g.tube([(-0.1175, -0.160, z / 2 + 0.002), (-0.1175, 0.160, z / 2 + 0.002)], z / 2 + 0.002, BORD, 14)
    for y in (-0.05, 0.05):  # дужки скоросшивателя
        g.tube([(-0.099, y, z), (-0.0975, y, z + 0.006), (-0.093, y, z + 0.006), (-0.0915, y, z)], 0.0016, STAL, 8)
    k = Geo()
    rbox(k, (0.1175, 0, 0), (0.235, 0.325, 0.003), 0.0013, BORD, n=2)
    k.face([(0.002, -0.160, 0.0017), (0.2335, -0.160, 0.0017), (0.2335, 0.160, 0.0017), (0.002, 0.160, 0.0017)], PAGEM, tx.full("облож"))
    k.face([(0.010, 0.152, -0.0017), (0.226, 0.152, -0.0017), (0.226, -0.152, -0.0017), (0.010, -0.152, -0.0017)], KARM)
    k.face([(0.226, 0.030, -0.0019), (0.226, -0.150, -0.0019), (0.012, -0.150, -0.0019), (0.012, -0.020, -0.0019)], LISTV)
    return g.done(), k.done(), z + 0.0035


# ------------------------------------------------------------ шредер
HB, HH = 0.215, 0.092  # высота бака и головы
ZS = HB + HH + 0.004  # верх щели
NL = 34


def shreder(tx):
    """Настольный шредер, лицом в −y: голова с щелью на открытом баке."""
    g = Geo()
    rbox(g, (0, 0, 0.008), (0.325, 0.180, 0.016), 0.005, CHP, n=3)
    g.box((0, 0.086, HB / 2 + 0.006), (0.310, 0.005, HB - 0.012), SINV)
    for s in (-1, 1):
        g.box((s * 0.158, 0.0, HB / 2 + 0.006), (0.005, 0.165, HB - 0.012), SINV)
        for y in (-0.083, 0.083):
            g.box((s * 0.157, y, HB / 2 + 0.006), (0.011, 0.011, HB), CHER, ch=0.003)
    g.box((0, -0.084, 0.026), (0.310, 0.006, 0.026), SINV, ch=0.002)
    rbox(g, (0, 0, HB + HH / 2), (0.350, 0.205, HH), 0.022, CHP, n=5)
    rbox(g, (0, 0.0, HB + HH), (0.290, 0.070, 0.008), 0.003, STAL, n=2)
    g.box((0, 0.0, HB + HH + 0.0038), (0.232, 0.013, 0.002), mat2("0a0c16", "06070e", "030408", "020204", "10142c", "0a0c18", hiw=0, line=0))
    for y in (-0.011, 0.011):
        g.tube([(-0.118, y, HB + HH + 0.0045), (0.118, y, HB + HH + 0.0045)], 0.0036, STAL, 10)
    quad(g, (-0.135, -0.1032, HB + 0.040), (1, 0, 0), (0, 0, 1), 0.27, 0.032, SHILD, tx.full("шильд"))
    for i, x in enumerate((0.128, 0.146)):
        g.lathe([(0.0065, 0), (0.0065, 0.004), (0, 0.0055)], (ZELD, STAL)[i], T_(x, 0.045, HB + HH), 16)
    q = rnd(5)
    for i in range(130):  # ворох старой лапши на дне
        x, y, z = q.uniform(-0.135, 0.135), q.uniform(-0.066, 0.066), 0.018 + 0.050 * q.random() * (1 - 0.35 * abs(0))
        r, a, n = q.uniform(0.010, 0.022), q.uniform(0, 6.3), 11
        th = np.linspace(0, q.uniform(3.0, 8.0), n)
        c_, s_ = cos(a), sin(a)
        L = np.linspace(-0.018, 0.018, n)
        P = np.stack([np.clip(x + c_ * L + 0.0 * th, -0.15, 0.15), np.clip(y + s_ * L + r * 0.5 * np.sin(th) * c_, -0.076, 0.078), z + r * (1 - np.cos(th)) * 0.7], 1)
        e = np.array([-s_, c_, 0.25]) * 0.0030
        V = np.stack([P - e, P + e], 1)
        N_ = np.repeat(np.cross(np.gradient(P, axis=0), e)[:, None], 2, 1)
        N_ /= np.maximum(np.linalg.norm(N_, axis=-1, keepdims=True), 1e-9)
        setka(g, V, N_, LISTV, None) if False else g.add(V.reshape(-1, 3), _tri(n), LISTV, N_.reshape(-1, 3))
    return g.done()


def _tri(n):
    i = np.arange(n - 1) * 2
    return np.concatenate([np.stack([i, i + 2, i + 3], 1), np.stack([i, i + 3, i + 1], 1)])


def lapsha(tx, L, t):
    """Заявление уходит в щель: L — сколько метров уже съедено. Над щелью лист, под ножами полоски."""
    g = Geo()
    x, y, w, h = rect(tx, "заявл")
    top = 0.297 - L
    sh = 0.0007 * sin(t * 160) if L > 0 else 0.0
    n = 16
    v = np.linspace(0, 1, n)
    z = ZS + top * v
    b = 0.030 * v**2 * (top / 0.297) + 0.004 * np.sin(v * 5 + t * 7) * (top / 0.297)
    P = np.stack([np.stack([np.full(n, sx * 0.105 + sh), b, z], 1) for sx in (-1, 1)], 0)
    N_ = np.zeros_like(P)
    d = np.gradient(b, z)
    N_[..., 1], N_[..., 2] = -1, d
    N_ /= np.linalg.norm(N_, axis=-1, keepdims=True)
    U = np.stack([np.stack([np.full(n, x + w * k), y + h * (top / 0.297) * (1 - v)], 1) for k in (0.0, 1.0)], 0)
    setka(g, P, N_, PAGEM, U)
    if L > 0.004:
        q = rnd(17)
        zt = HB + 0.004
        for i in range(NL):
            x0 = -0.105 + 0.21 * i / NL
            wd = 0.21 / NL * 0.88
            y0 = 0.0045 if i % 2 else -0.0045
            zf, r, sg, f = 0.050 + q.uniform(0, 0.030), q.uniform(0.010, 0.017), q.choice([-1, 1]), q.uniform(0, 6)
            s = np.linspace(0, L, 26)
            fr = zt - zf  # свободно висит до вороха, дальше сворачивается
            zz = np.where(s < fr, zt - s, zf - r * np.sin(np.maximum(0, s - fr) / r))
            yy = np.where(s < fr, y0 + 0.004 * np.sin(s * 26 + f + t * 9) * np.minimum(1, s / 0.05), y0 + sg * r * (1 - np.cos(np.maximum(0, s - fr) / r)))
            xs = x0 + 0.004 * np.sin(s * 19 + f) * np.minimum(1, s / 0.05)
            P = np.stack([np.stack([xs, yy, zz], 1), np.stack([xs + wd, yy + 0.0015 * sin(f), zz], 1)], 0)
            T_n = np.gradient(P[0], axis=0)
            N_ = np.cross(T_n, np.array([1.0, 0, 0]))
            N_ /= np.maximum(np.linalg.norm(N_, axis=1, keepdims=True), 1e-9)
            N_ = np.where(N_[:, 1:2] > 0, -N_, N_)
            vv = y + h * np.clip(1 - (L - s) / 0.297, 0, 1)
            U = np.stack([np.stack([np.full(26, x + w * i / NL), vv], 1), np.stack([np.full(26, x + w * (i + 0.88) / NL), vv], 1)], 0)
            setka(g, P, np.stack([N_, N_]), PAGEM, U)
    return g.done()


# ------------------------------------------------------------ ключ и бирка
def klyuch(m=LAT):
    """Ключ висит вниз (−z) от нуля: ушко, стержень, бородка."""
    g = Geo()
    a = np.linspace(0, 2 * pi, 29)
    g.tube([(0.0125 * cos(b), 0, -0.0155 + 0.0145 * sin(b)) for b in a], 0.0030, m, 12)
    g.lathe([(0.0030, 0), (0.0052, -0.001), (0.0052, -0.005), (0.0036, -0.006), (0.0050, -0.008), (0.0036, -0.010), (0.0034, -0.062), (0.0022, -0.065), (0, -0.0655)][::-1], m, T_(0, 0, -0.029), 18)
    g.prism([(0, -0.0905), (0.0150, -0.0905), (0.0150, -0.0855), (0.0105, -0.0855), (0.0105, -0.0815), (0.0165, -0.0815), (0.0165, -0.0730), (0.0125, -0.0730), (0.0125, -0.0700), (0, -0.0700)], -0.0021, 0.0021, m)
    return g.done()


def birka(uv, w=0.052, h=0.080, m=PLAS, mt=PLAT):
    """Бирка висит от нуля (серединка дырки), лицом в −y; ободок латунный."""
    g = Geo()
    r, z1 = 0.008, 0.008
    R_c = []
    for cx, cz, a0 in ((w / 2 - r, z1 - r, 0), (-w / 2 + r, z1 - r, 90), (-w / 2 + r, z1 - h + r, 180), (w / 2 - r, z1 - h + r, 270)):
        for i in range(7):
            b = rad_(a0 + 15 * i)
            R_c.append((cx + r * cos(b), cz + r * sin(b)))
    g.prism(R_c, -0.0022, 0.0022, m)
    x, y, w_, h_ = uv
    for s in (-1, 1):
        g.face([(s * -a, s * 0.0025, b) for a, b in (R_c if s > 0 else R_c)][:: 1], mt, [(x + w_ * (0.5 + (a if s < 0 else a) * (1 if s < 0 else 1) / w), y + h_ * (z1 - b) / h) for a, b in R_c])
    g.tube([(a, 0, b) for a, b in R_c + R_c[:1]], 0.0020, LAT, 10)
    for s in (-1, 1):
        g.lathe([(0.0022, 0.0), (0.0048, 0.0), (0.0048, 0.0010), (0.0022, 0.0012)], LAT, T_(0, s * 0.0024, 0) @ R_("x", 90 * -s * -1 if s < 0 else -90), 18)
    return g.done()


def kolco(r=0.0165, m=STAL):
    """Кольцо висит от нуля."""
    g = Geo()
    a = np.linspace(0, 2 * pi, 37)
    g.tube([(r * cos(b), 0.0012 * sin(3 * b), -r + r * sin(b)) for b in a], 0.0012, m, 8), g.tube([(r * cos(b), 0.0022 + 0.0012 * sin(3 * b), -r + r * sin(b)) for b in a], 0.0012, m, 8)
    return g.done()


def svyazka(X, D, M, kach=0.0, tw=0.0, biр="бирка_", nak=1.0):
    """Кольцо с ключом и биркой. M — точка подвеса; kach — качание (градусы), tw — поворот бирки вокруг себя."""
    A = M @ R_("y", kach)
    X.add(D["кольцо"], A)
    X.add(D["ключ"], A @ T_(0.013, 0.004, -0.026) @ R_("y", -kach * 0.5 - 15 * nak) @ R_("z", 22))
    X.add(D[biр], A @ T_(-0.007, -0.006, -0.0315) @ R_("y", -kach * 0.35 + 5 * nak) @ R_("z", tw))


# ------------------------------------------------------------ дверь
YD, DVW, DVH = -2.85, 1.02, 2.24
HX, HZ = 0.415, 1.03  # ручка


def dver(tx):
    """Створка: петля в нуле, полотно вдоль +x, лицом в −y."""
    g = Geo()
    g.box((DVW / 2, 0, DVH / 2), (DVW, 0.050, DVH), DVER, ch=0.004)
    for s in (-1, 1):
        for z0, h in ((0.18, 0.62), (0.92, 0.36), (1.40, 0.70)):
            c = (DVW / 2, s * 0.026, z0 + h / 2)
            rbox(g, c, (DVW - 0.26, 0.022, h), 0.010, DVER, n=3)
            rbox(g, (c[0], s * 0.036, c[2]), (DVW - 0.36, 0.020, h - 0.10), 0.009, DVER, n=3)
    for a in g.U:
        a[a[:, 0] < 0] = tx.uv("панель", (3, 3))[0]
    # табличка
    t = Geo()
    t.box((0, 0, 0), (0.352, 0.008, 0.128), LAT, ch=0.002)
    quad(t, (-0.17, -0.0046, -0.06), (1, 0, 0), (0, 0, 1), 0.34, 0.12, LATT, tx.full("дверь"))
    # ручка: пластина, шейка, рычаг, личинка замка
    r = Geo()
    x = DVW / 2 + HX
    rbox(r, (x, -0.030, HZ - 0.045), (0.050, 0.010, 0.230), 0.004, LAT, n=2)
    r.lathe([(0.020, 0), (0.020, 0.006), (0.012, 0.012), (0.011, 0.046), (0, 0.050)], LAT, T_(x, -0.034, HZ) @ R_("x", 90), 28)
    r.tube([(x, -0.076, HZ), (x - 0.03, -0.080, HZ + 0.001), (x - 0.08, -0.080, HZ - 0.001), (x - 0.125, -0.078, HZ + 0.004), (x - 0.140, -0.072, HZ + 0.007)], 0.0105, LAT, 16)
    r.lathe([(0.0, 0.004), (0.0045, 0.004), (0.011, 0.003), (0.013, 0)], CHER, T_(x, -0.036, HZ - 0.095) @ R_("x", 90), 24)
    r.box((x, -0.041, HZ - 0.106), (0.0045, 0.001, 0.016), CHER)
    for z in (HZ + 0.055, HZ - 0.147):
        r.lathe([(0.006, 0), (0.005, 0.003), (0, 0.004)], LAT, T_(x, -0.035, z) @ R_("x", 90), 12)
    return g.done(), t.done(), r.done()


def koridor(tx):
    """Стена с проёмом: деревянная панель, бирюзовая стена, наличник, бра, дорожка."""
    g = Geo()
    P = lambda c, d, m=DVER, ch=0.006: g.box(c, d, m, None, ch=ch)
    y = YD
    a, b = DVW / 2 + 0.01, DVH + 0.01
    for s in (-1, 1):
        g.box((s * (a + 1.6), y + 0.06, 1.8), (3.2, 0.12, 3.6), STEN)
        g.box((s * (a + 1.6 + 0.12), y - 0.02, 0.48), (3.2, 0.06, 0.96), DVER)
        rbox(g, (s * (a + 1.6 + 0.12), y - 0.04, 0.985), (3.2, 0.10, 0.045), 0.012, DVER, n=3)
        P((s * (a + 1.72), y - 0.055, 0.09), (3.2, 0.03, 0.18))
        for i in range(3):
            rbox(g, (s * (a + 0.62 + 0.80 * i), y - 0.055, 0.56), (0.62, 0.026, 0.60), 0.011, DVER, n=3)
        rbox(g, (s * (a + 0.055), y - 0.030, b / 2 + 0.03), (0.135, 0.110, b + 0.06), 0.022, DVER, n=4)
        rbox(g, (s * (a + 0.055), y - 0.075, b / 2 + 0.03), (0.050, 0.050, b), 0.014, DVER, n=4)
        g.box((s * (a + 0.004), y + 0.05, b / 2), (0.02, 0.20, b), DVER)
        # бра
        x = s * 0.93
        g.lathe([(0.045, 0), (0.050, 0.008), (0.030, 0.016), (0.012, 0.02), (0.010, 0.09), (0, 0.095)], LAT, T_(x, y, 1.72) @ R_("x", 90), 24)
        g.tube([(x, y - 0.09, 1.72), (x, y - 0.115, 1.735), (x, y - 0.12, 1.78)], 0.008, LAT, 10)
        g.lathe([(0.018, 0), (0.030, 0.004), (0.034, 0.02), (0.030, 0.024)], LAT, T_(x, y - 0.12, 1.775), 24)
        g.lathe([(0.050, 0.0), (0.082, -0.001), (0.052, 0.150), (0.050, 0.150)], PLAF, T_(x, y - 0.12, 1.80), 32)
    g.box((0, y + 0.06, (b + 3.6) / 2 + 0.03), (2 * a + 0.2, 0.12, 3.6 - b), STEN)
    rbox(g, (0, y - 0.030, b + 0.066), (2 * a + 0.24, 0.12, 0.168), 0.022, DVER, n=4)
    g.box((0, y + 0.075, b - 0.01), (2 * a, 0.03, 0.06), DVER)
    rbox(g, (0, y - 0.060, b + 0.165), (2 * a + 0.34, 0.17, 0.045), 0.014, DVER, n=4)
    g.box((0, y - 1.9, 0.006), (1.15, 3.6, 0.012), KOVR, ch=0.003)
    for s in (-1, 1):
        g.box((s * 0.52, y - 1.9, 0.0125), (0.03, 3.6, 0.002), LAT)
    for u in g.U:
        u[u[:, 0] < 0] = tx.uv("панель", (3, 3))[0]
    for i in range(6):  # паркет коридора
        for j in range(6):
            x0, y0 = -3 + i, -2.6 - 1.0 * (j + 1)
            u = 14 * ((i + j) % 2)
            g.face([(x0, y0, 0.003), (x0 + 1, y0, 0.003), (x0 + 1, y0 + 1, 0.003), (x0, y0 + 1, 0.003)], PARK, [tuple(map(float, tx.uv("панель", q)[0])) for q in ((2, u + 14), (2, u), (16, u), (16, u + 14))])
    return g.done()


def init():
    if "D" in _K:
        return _K["D"]
    K.Tex = List
    D = _K["D"] = K.init()
    tx = _K["tx"]
    D["дело"], D["крышка"], D["zд"] = papka(tx)
    D["шредер"] = shreder(tx)
    D["ключ"], D["кольцо"], D["бирка_"] = klyuch(), kolco(), birka(rect(tx, "бирка"))
    D["створка"], D["табл_"], D["ручка_"] = dver(tx)
    D["коридор"] = koridor(tx)
    D["stx"] = tx
    return D

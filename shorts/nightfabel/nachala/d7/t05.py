"""Диск с презентацией въезжает в проектор → наклейка слетает, под ней бегемоты → экран и тёмный зал → «ПАРИЖ»: NON → OUI → сейф под подпись."""
from osnova import *
import figura as F
import wheels
from wheels import grid
import begemot as BG
import r01, t01, t04
import veshi7 as W7
from veshi7 import *
import veshi5 as V5

T0 = at("Ради него") - 0.06
PUT = at("него ты") + 0.02  # диск лёг в лоток
IN_ = (at("выходишь") + 0.02, to("выходишь") + 0.10)  # лоток уехал
LAMP = at("презентацией") + 0.10  # загорелась лампа
T2 = at("но диск") - 0.05
PEEL = (at("диск подменили") + 0.04, at("подменили") + 0.42)
T3 = at("вместо посёлка") - 0.05
GL = at("экране два") - 0.16  # картинку порвало
UP = (at("два бегемота") - 0.06, at("бегемота. Они") - 0.02)  # всплыли
KISS = at("Они делают") + 0.10
DUCK = at("делают третьего") - 0.02  # ушли под воду
BABY = at("третьего") + 0.05
LAF = at("Зал ржёт") - 0.02
T4 = at("но ты уговариваешь") - 0.05
PUSH = [at("уговариваешь") - 0.02, at("уговариваешь") + 0.42, at("уговариваешь") + 0.80]
OUI = at("босса") + 0.20
T5 = at("и кредит дают") - 0.13
DOOR = (at("и кредит дают") + 0.12, at("дают под") + 0.24)
SIGN = (at("твою подпись") - 0.02, to("под твою подпись") + 0.02)
DUR = at("Вечером ты") - 0.05
_D = {}

TRY = mat2("3a4266", "20263e", "0b0e1c", "04050b", "9aa8dc", "2e3860", hard=0, hiw=0.6, line=0.7)
DSC = mat2("ffffff", "d6dcf2", "6070a8", "141c44", "ffffff", "98a8e0", hard=0, tex=1, hiw=0.9, line=0.6)
DSU = mat2("d8e2ff", "93a4d8", "34427c", "0c1438", "ffffff", "7a90d8", hard=0, hiw=1.0, line=0.6, ref=0.35)
STI = mat2("ffffff", "e4e4f0", "7480b0", "1a2048", "ffffff", "a0acd8", tex=1, hiw=0.1, line=0.7)
STB = mat2("f4f0e8", "ccc6d0", "6c6c9c", "24244c", "ffffff", "a8a0c0", hiw=0, line=0.6)
GLA = mat2("5a6cc8", "24307c", "0c1240", "04061a", "e8f4ff", "7048b8", hard=0, hiw=1.0, line=0.5, ref=0.30)
GLH = lum("fff4cc", 0.95)
GLO = lum("ffd890", 0.7)
BLKM = mat2("2a3154", "171c36", "080a18", "030409", "8a9ad4", "263058", hard=0, hiw=0.6, line=0.7)
ORG = mat2("ffb03c", "e07c1c", "743420", "2c120e", "ffe49c", "c0784c", hard=0, hiw=0.9, line=0.7)
LASR = lum("ff3a4c", 0.9)
WALH = mat2("2c2a66", "1a1a48", "0c0c28", "04040f", "6a68c0", "26265c", line=0.3, hiw=0.1)
FLRH = mat2("17123a", "110d2c", "08061a", "03020a", "30285c", "14103a", line=0.2, hiw=0)
FRM = mat2("1c1c30", "0e0e1c", "05050c", "020206", "8088c0", "202040", line=0.7, hiw=0.5)
VELR = mat2("a02c48", "661834", "260a24", "0c0412", "ff8c8c", "5c1c44", hard=0, line=0.5, hiw=0.4)
CHR = mat2("c43c4c", "7c2040", "30102c", "0c0412", "ffb884", "7c2c5c", hard=0, line=0.8, hiw=0.9)
MAN = [mat2(a, b, "0a0a20", "04040c", "ffc48c", "36366c", hard=0, line=0.6, hiw=0.9) for a, b in (("34345e", "1c1c3e"), ("2c3a60", "18203e"), ("40304e", "241a34"))]
SKN = mat2("7a4c54", "4a2c40", "1a1024", "08040e", "ffc890", "5c3c58", hard=0, line=0.6, hiw=0.9)
HAR = [mat2(a, b, "0a0814", "040308", "ffb878", "3a2c44", hard=0, line=0.6, hiw=0.7) for a, b in (("30243c", "1a1226"), ("503444", "2c1c2c"), ("7c7890", "4c4a66"))]
PCN = mat2("fff4d4", "f0cc84", "a06c50", "4a2c2c", "ffffff", "e0a868", hard=0, hiw=0.7, line=0.5)
PCR = mat2("f04c50", "b82c3c", "581430", "26081a", "ffc0b0", "c84c60", hiw=0.5, line=0.7)
PCW = mat2("fff4e4", "dccfd0", "746c98", "2a2448", "ffffff", "b0a0c0", hiw=0.4, line=0.7)
IRNB = mat2("d8944c", "9c5c30", "44243a", "1c0e1c", "ffe0a0", "7c4a48", hard=0, hiw=0.8, line=0.55)
IRNG = mat2("ffcf70", "e09838", "744030", "2c1418", "fff6c8", "c08040", hard=0, hiw=0.9, line=0.55)
BLBY = lum("fff0b0", 0.9)
BLBO = mat2("8a6a58", "5c4448", "2c2038", "140e1c", "e0c0a0", "5c4858", hard=0, hiw=0.6, line=0.3)
REDL, GRNL = lum("ff3848", 1.0), lum("52ff9a", 1.0)
BOXB = mat2("222a52", "121836", "060918", "02040a", "8294dc", "20295a", hiw=0.7, line=0.8)
SAFB = mat2("5c70a8", "34457c", "141d44", "060a1e", "c8d8ff", "4a62a8", hiw=0.7, line=0.9)
SAFD = mat2("6c80b8", "3e5088", "18224c", "060a1e", "d8e6ff", "546cb4", hiw=0.8, line=0.9)
SAFI = mat2("c8a070", "8c6448", "3c2838", "180e1c", "ffe8b0", "8c6450", hiw=0.4, line=0.6)


# ------------------------------------------------------------ картинки, снятые со своих же сцен
def still(key, fn, z=0.55):
    """Кадр сцены картинкой (RGB): посёлок и бегемоты для диска и экрана."""
    if key not in _D:
        a = go.go4.paint(0.0, lambda q: fn(), z, 5)
        _D[key] = np.ascontiguousarray(np.clip(a[..., ::-1] if a.shape[2] == 3 else a[..., 2::-1], 0, 255).astype("u1"))
    return _D[key]


def village():
    return still("im_v", lambda: t04.s4(28.22), 0.75)


def river(z=0.0, both=1.0):
    def f():
        D = zoo()
        X = Heap()
        BG.show(X, D["b"], T_(-1.02, 0.10, 0.16) @ R_("z", -30) @ R_("y", -5))
        BG.show(X, D["b"], T_(1.02, 0.16, 0.18) @ R_("z", 212) @ R_("y", -4), jaw=14)
        X.add(BG.reeds())
        return D["pl"], X, ((0, -3.7, 0.95), (0, 0, 0.26), 36, 0), ((0, 0.6, 0), 4.5), None

    return still("im_r", f, 0.75)


def zoo():
    if "zoo" not in _D:
        tx = Tex(4096, 1000)
        BG.fill(tx)
        _D["zoo"] = dict(b=BG.build(tx), pl=BG.place(tx))
    return _D["zoo"]


def img(c, im, box, x, y, w, h):
    """Кусок картинки im: box — доли кадра (x0, y0, x1, y1)."""
    H, W_ = im.shape[:2]
    s = skia.Rect.MakeLTRB(box[0] * W_, box[1] * H, box[2] * W_, box[3] * H)
    c.drawImageRect(pic(im), s, skia.Rect.MakeXYWH(x, y, w, h), skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear))


# ------------------------------------------------------------ диск и проектор
def ring_(c, r0, r1):
    p = skia.Path()
    p.addCircle(6, 6, r1)
    p.addCircle(6, 6, r0)
    p.setFillType(skia.PathFillType.kEvenOdd)
    c.clipPath(p, skia.ClipOp.kIntersect, True)


def disk_good(c):
    """Наклейка с посёлком, 12 на 12 см."""
    c.save()
    ring_(c, 0.9, 5.75)
    c.drawRect(skia.Rect.MakeWH(12, 12), pt("14205c"))
    img(c, village(), (0.0, 0.42, 1.0, 0.72), -0.4, 3.0, 12.8, 6.8)
    c.drawRect(skia.Rect.MakeXYWH(0, 0, 12, 3.7), pt("b81c34"))
    c.drawRect(skia.Rect.MakeXYWH(0, 3.6, 12, 0.16), pt("ffd884"))
    c.drawRect(skia.Rect.MakeXYWH(0, 8.6, 12, 4), pt("101a4c"))
    c.drawRect(skia.Rect.MakeXYWH(0, 8.5, 12, 0.16), pt("ffd884"))
    lab(c, "ПРЕЗЕНТАЦИЯ", 6, 2.75, 0.98 * 8.3 / lwid("ПРЕЗЕНТАЦИЯ", 0.98, BLACK()), BLACK(), pt("ffffff"))
    lab(c, "24 000 000 €", 6, 9.62, 0.92 * 7.2 / lwid("24 000 000 €", 0.92, BLACK()), BLACK(), pt("ffd884"))
    c.restore()
    for r in (0.95, 5.72):
        c.drawCircle(6, 6, r, pt("ffd884", 1, 0.10))


def disk_bad(c):
    """Под наклейкой — диск с передачей о природе."""
    c.save()
    ring_(c, 0.9, 5.75)
    img(c, river(), (0.0, 0.16, 1.0, 0.72), 0, 0, 12, 12)
    c.drawRect(skia.Rect.MakeXYWH(0, 0, 12, 3.4), pt("2a5c3c"))
    c.drawRect(skia.Rect.MakeXYWH(0, 8.9, 12, 4), pt("1c3c34"))
    c.drawRect(skia.Rect.MakeXYWH(0, 3.3, 12, 0.14), pt("ffd884"))
    c.drawRect(skia.Rect.MakeXYWH(0, 8.8, 12, 0.14), pt("ffd884"))
    lab(c, "БЕГЕМОТЫ", 6, 2.45, 1.15 * 7.9 / lwid("БЕГЕМОТЫ", 1.15, BLACK()), BLACK(), pt("ffe49c"))
    lab(c, "БРАЧНЫЙ СЕЗОН", 6, 9.72, 0.74 * 7.3 / lwid("БРАЧНЫЙ СЕЗОН", 0.74, BLACK()), BLACK(), pt("ffffff"))
    c.restore()
    for r in (0.95, 5.72):
        c.drawCircle(6, 6, r, pt("ffe49c", 1, 0.10))


def bodyart(c):
    """Надписи на проекторе: 20 на 2.4 см."""
    lab(c, "МЕГАПОЛИС", 4.6, 1.2, 0.95, BLACK(), pt("28356c"), gap=0.05)
    lab(c, "ПРОЕКТОР", 16.6, 1.25, 0.62, kit.SANS(True), pt("4c5a90"))


def rim(c):
    """Радуга по краю диска, 12 на 12."""
    c.save()
    ring_(c, 0.72, 6.0)
    g_ = skia.GradientShader.MakeSweep(6, 6, [C(q) for q in ("dfe8ff", "8ab4ff", "dfe8ff", "ffc4e4", "ffe8a8", "b0ffd8", "9cc0ff", "dfe8ff", "b8a0ff", "ffb0d0", "dfe8ff")])
    c.drawRect(skia.Rect.MakeWH(12, 12), skia.Paint(Shader=g_))
    c.restore()


def plate(g, r0, r1, z, m, tx, name, M=None, n=72, k=12.0):
    """Плоское кольцо с рисунком name (квадрат k на k см)."""
    a = np.linspace(0, 2 * pi, n + 1)
    u = lambda r, b: (k / 2 + r / CM * cos(b), k / 2 - r / CM * sin(b))
    for i in range(n):
        P = [(r1 * cos(a[i]), r1 * sin(a[i]), z), (r1 * cos(a[i + 1]), r1 * sin(a[i + 1]), z), (r0 * cos(a[i + 1]), r0 * sin(a[i + 1]), z), (r0 * cos(a[i]), r0 * sin(a[i]), z)]
        g.face(P, m, tx.uv(name, u(r1, a[i]), u(r1, a[i + 1]), u(r0, a[i + 1]), u(r0, a[i])), M)


def sticker(tx, name, r, z):
    """Гнущаяся наклейка: кольцо полосками."""
    n, k = 40, 25
    y = -r * np.cos(np.linspace(0, pi, n + 1))
    V, U, T = [], [], []
    x0, y0, kk, _, _ = tx.r[name]
    for b in y:
        w = math.sqrt(max(r * r - b * b, 0))
        for s in np.linspace(-1, 1, k):
            V.append((s * w, b, z))
            U.append((x0 + (6 + s * w / CM) * kk, y0 + (6 - b / CM) * kk))
    for i in range(n):
        for j in range(k - 1):
            a = i * k + j
            T += [(a, a + 1, a + k + 1), (a, a + k + 1, a + k)]
    V, U, T = np.array(V, "f8"), np.array(U, "f8"), np.array(T, "i4")
    q = np.hypot(V[T].mean(1)[:, 0], V[T].mean(1)[:, 1]) > 0.30
    T = T[q]
    up = dict(V=V, N=np.tile([0, 0, 1.0], (len(V), 1)), U=U, T=T, G=np.full(len(T), STI), O=np.ones(len(T)))
    dn = dict(V=V - [0, 0, 0.012], N=np.tile([0, 0, -1.0], (len(V), 1)), U=np.full_like(U, -1.0), T=T[:, ::-1].copy(), G=np.full(len(T), STB), O=np.ones(len(T)))
    return up, dn


def glass(g, r, M, m=GLA):
    """Выпуклая линза, смотрит в +z."""
    a = np.linspace(0, 1, 9)
    g.lathe([(r * math.cos(b * pi / 2), 0.32 * r * math.sin(b * pi / 2)) for b in a], m, M, 48, 80)


FW = R_("x", 90)  # ось +z → к зрителю (−y)
BW, BD, BH = 8.2, 8.6, 8.4


def init1():
    if "pl1" in _D:
        return _D
    D = _D
    tx = Tex(4096, 5600)
    tx.add("good", 12, 12, disk_good, 125)
    tx.add("bad", 12, 12, disk_bad, 165)
    tx.add("rim", 12, 12, rim, 60)
    tx.add("body", 20, 2.4, bodyart, 60)
    D["tx1"] = tx
    g = Geo()  # проектор: лицом к нам, передняя стенка на y = −4.3
    y0 = -BD / 2
    for z0, z1 in ((0.45, 1.25), (2.35, BH)):
        g.box((0, 0, (z0 + z1) / 2), (BW, BD, z1 - z0), CASE, ch=0.16)
    for s in (-1, 1):
        g.box((s * (BW / 2 - 0.70), 0, 1.8), (1.4, BD, 1.12), CASE)
        for sy in (-3.2, 3.2):
            g.lathe([(0.5, 0), (0.5, 0.42), (0.38, 0.5)], RBR, T_(s * 3.2, sy, 0), 20)
        for i in range(9):  # решётка на боку
            g.box((s * (BW / 2 + 0.02), -2.4 + 0.62 * i, 5.4), (0.07, 0.30, 3.0), BLKG)
    g.box((0, 0.35, 1.8), (BW - 2.7, BD - 0.8, 1.10), BLKG)
    g.box((0, y0 + 0.04, 2.34), (5.7, 0.14, 0.10), CASD)
    g.box((0, y0 + 0.04, 1.27), (5.7, 0.14, 0.10), CASD)
    quad(g, (-3.9, y0 - 0.012, 0.52), (1, 0, 0), (0, 0, 1), 5.0, 0.6, LBL, tx.full("body"))
    L = T_(0, y0, 5.75) @ FW
    g.lathe([(2.72, -0.1), (2.72, 0.18), (2.55, 0.30), (2.42, 0.30)], ORG, L, 64)
    g.lathe([(2.42, 0.0), (2.42, 1.05), (2.34, 1.15), (2.12, 1.15), (2.05, 1.0), (2.05, 0.1)], BLKM, L, 64)
    for i in range(48):  # насечка на кольце
        a = 2 * pi * i / 48
        g.box((2.46 * cos(a), 2.46 * sin(a), 0.62), (0.10, 0.10, 0.55), BLKM, L @ np.eye(4))
    g.lathe([(2.05, 0.55), (1.80, 0.42), (1.80, 0.25)], CHRM, L, 64)
    D["proj"] = g.done()
    g = Geo()
    glass(g, 1.80, L @ T_(0, 0, 0.40))
    D["glass"] = g.done()
    g = Geo()
    glass(g, 1.80, L @ T_(0, 0, 0.40), GLH)
    D["glassh"] = g.done()
    g = Geo()
    for i, (r, m) in enumerate(((1.42, GLO), (1.0, GLH))):
        g.lathe([(r, 0), (0, 0.02)], m, L @ T_(0, 0, 0.98 + 0.03 * i), 40)
    D["core"] = g.done()
    g = Geo()  # лоток: верх ровный, круглая выемка, спереди планка
    tw = 5.3
    g.box((0, 0, -0.22), (tw, 6.2, 0.30), TRY, ch=0.05)
    g.box((0, -3.16, -0.10), (5.62, 0.22, 0.98), CASE, ch=0.06)
    a = np.linspace(0, 2 * pi, 73)
    g.lathe([(2.22, -0.06), (2.22, 0.06), (2.12, 0.06), (2.08, -0.04), (0, -0.04)], TRY, None, 72)
    for s in (-1, 1):
        g.box((s * 2.45, 0, 0.0), (0.30, 6.0, 0.20), TRY, ch=0.04)
    g.lathe([(0.24, 0), (0.24, 0.16), (0.12, 0.24), (0, 0.24)], CHRM, None, 24)
    D["tray"] = g.done()
    g = Geo()  # диск
    g.lathe([(0.25, 0), (2.0, 0), (2.0, 0.045), (0.25, 0.045)], DSU, None, 72)
    plate(g, 0.25, 2.0, 0.05, DSC, tx, "rim")
    plate(g, 0.30, 1.92, 0.056, DSC, tx, "good")
    D["disk"] = g.done()
    # внутри: диск крупно, под наклейкой другой
    g = Geo()
    K = 2.15
    g.lathe([(0.25 * K, 0), (2.0 * K, 0), (2.0 * K, 0.07), (0.25 * K, 0.07)], DSU, None, 96)
    kk = CM
    a = np.linspace(0, 2 * pi, 97)
    for r0, r1, z, nm in ((0.25, 2.0, 0.075, "rim"), (0.30, 1.92, 0.082, "bad")):
        u = lambda r, b: (6 + r / kk * cos(b), 6 - r / kk * sin(b))
        for i in range(96):
            P = [(r * K * cos(b), r * K * sin(b), z) for r, b in ((r1, a[i]), (r1, a[i + 1]), (r0, a[i + 1]), (r0, a[i]))]
            g.face(P, DSC, tx.uv(nm, u(r1, a[i]), u(r1, a[i + 1]), u(r0, a[i + 1]), u(r0, a[i])))
    D["big"] = g.done()
    D["K"] = K
    D["stick"] = sticker(tx, "good", 1.92, 0.0)
    g = Geo()  # нутро привода
    g.box((0, 0, -0.75), (17, 22, 0.3), BLKG)
    for x in (-3.0, 3.0):  # рельсы каретки
        g.tube([(x, -10, -0.15), (x, 10, -0.15)], 0.16, CHRM, 16)
    g.box((0, -5.3, -0.25), (7.4, 1.8, 0.5), CASD, ch=0.10)
    g.lathe([(0.62, 0), (0.62, 0.26), (0.48, 0.34)], CHRM, T_(0, -5.3, 0.0), 30)
    g.lathe([(0.40, 0.30), (0, 0.36)], LASR, T_(0, -5.3, 0.0), 24)
    for i, (x, y, r) in enumerate(((-5.4, 5.6, 1.9), (5.6, 6.3, 1.5), (6.2, -4.6, 1.2), (-6.0, -6.2, 1.5))):  # шестерни
        g.lathe([(r, -0.2), (r, 0.05), (r * 0.8, 0.10), (r * 0.3, 0.10), (r * 0.26, 0.3), (0, 0.3)], (BRSG, CHRM, BRSG, CHRM)[i], T_(x, y, -0.3), 40)
        m = int(r * 16)
        for j in range(m):
            b = 2 * pi * j / m
            g.box((r * 1.04, 0, -0.08), (0.24, 0.20, 0.24), (BRSG, CHRM, BRSG, CHRM)[i], T_(x, y, -0.3) @ R_("z", math.degrees(b)))
    for i in range(7):  # плата со световодами
        g.box((-7.4 + 0.75 * i, 9.3, -0.4), (0.5, 0.9, 0.3), BLKM, ch=0.05)
    D["guts"] = g.done()
    g = Geo()  # втулка держит диск
    g.lathe([(0.52, 0), (0.52, 0.30), (0.40, 0.40), (0.20, 0.42), (0.12, 0.34), (0, 0.34)], CHRM, None, 40)
    for i in range(3):
        b = 2 * pi * i / 3
        g.box((0.44, 0, 0.36), (0.18, 0.14, 0.12), ORG, R_("z", math.degrees(b)))
    D["hub"] = g.done()
    gt, gp = t01.desktop()
    sk, skp = t04.night7()
    pl = Place(tx.done(), gt, gp, sk, skp, L=(-0.56, -0.52, 0.64), fog=(20, 34, 84, 60.0, 200.0, 1, 1), GW=np.full((256, 256), 255, "u1"), gw=(-100.0, 100.0, 256 / 200.0, 1.0), wet=0.20, hgt=12.0, dark=0.5)
    pl.tn = np.array([0.84, 0.86, 1.0])
    D["pl1"] = pl
    return D


BRSG = mat2("ffdc88", "d8a040", "6e4630", "2c1a20", "fffbe0", "e0a050", hard=0, hiw=0.9, line=0.6)
LENS = np.array([0.0, -BD / 2 - 0.8, 5.75])


def s1(t):
    """Диск падает в лоток, лоток уезжает, линза вспыхивает."""
    D = init1()
    X = Heap()
    n = t - PUT
    k = io_(t, *IN_)
    ex = 5.0 * (1 - k)  # насколько выдвинут лоток
    m = t - IN_[1]
    jog = 0.10 * abs(sin(m * 22)) * exp(-m * 14) if m > 0 else 0.0
    B = T_(0, jog, 0)
    X.add(D["proj"], B)
    Q = T_(0, -BD / 2 + 3.05 - ex, 1.92)
    X.add(D["tray"], Q)
    fall = in_(t, PUT - 0.36, PUT, 1.7)
    if n < 0:
        z = 6.4 * (1 - fall)
        M = Q @ T_(-1.4 * (1 - fall), -1.6 * (1 - fall), z + 0.02) @ R_("x", 48 * (1 - fall)) @ R_("y", -26 * (1 - fall)) @ R_("z", -60 * (1 - fall))
    else:
        M = Q @ T_(0, 0, 0.02 + 0.32 * abs(sin(n * 15)) * exp(-n * 10)) @ R_("x", 5 * sin(n * 23) * exp(-n * 8)) @ R_("z", 420 * max(0, t - IN_[0]) ** 2 * (t > IN_[0]))
    X.add(D["disk"], M)
    # линза загорается: мигнула два раза и вспыхнула
    f = t - LAMP
    on = 0 < f < 0.06 or 0.12 < f < 0.18 or f > 0.24
    X.add(D["glassh"] if f > 0.42 else D["glass"], B)
    if on and f <= 0.42:
        X.add(D["core"], B)
    if on:
        g_ = min(1.0, max(0.35, (f - 0.2) / 0.3))
        X.light((0, -7.0, 5.6), "ffe6b0", 11.0, 1.1 * g_)
    X.light((-8.0, -11.0, 11.0), "ffd49a", 26.0, 0.55, (0.52, 0.60, -0.60), 0.35)
    X.light((7.0, -8.0, 4.0), "6f9cff", 12.0, 0.45)
    u = io_(t, IN_[0] - 0.05, LAMP + 0.10)
    v = in_(t, LAMP + 0.10, T2, 1.8)
    E = vlerp(vlerp((3.6, -15.4, 11.4), (3.0, -17.6, 6.6), u), (0.3, -12.2, 5.8), v)
    A = vlerp(vlerp((0.0, -5.2, 2.5), (0.0, -4.3, 4.75), u), (0.0, -4.3, 5.7), v)
    E = np.asarray(E) + [-1.2 * io_(t, T0, IN_[0]), 0, -0.5 * io_(t, T0, IN_[0])]
    sh = shake(t, [(PUT, 0.06, 4.0), (IN_[1], 0.10, 4.0), (LAMP + 0.24, 0.05, 3.0)])
    return D["pl1"], X, (E + sh, A + sh * 0.6, 45, mix(5.0, -1.0, u)), ((0, -2.0, 4.0), 13.0), None


def s2(t):
    """Внутри проектора: диск крутится, наклейка с посёлком срывается, под ней бегемоты."""
    D = init1()
    K = D["K"]
    X = Heap()
    UPZ = T_(0, 0, 1.15)
    X.add(D["guts"], UPZ)
    # крутится всё медленнее и встаёт ровно, надписью к нам
    s = cl((T3 - 0.42 - t) / (T3 - 0.42 - T2))
    a = 560 * s ** 2.0
    w = T_(0, 0, 0.06 * sin(t * 40) * s)
    X.add(D["big"], UPZ @ w @ R_("z", a)).add(D["hub"], UPZ @ T_(0, 0, 0.05) @ R_("z", a))
    k = cl((t - PEEL[0]) / (PEEL[1] - PEEL[0]))
    f = max(0.0, t - PEEL[1] + 0.16)
    if f < 0.45:
        R = 1.92 * 1.0
        yc = -R - 0.02 + 2 * R * 1.15 * k ** 1.6
        P = T_(-9.0 * f * f - 3 * f, 6.0 * f, 34.0 * f * f + 5 * f) @ R_("x", -120 * f) @ R_("y", 90 * f) @ R_("z", a if k <= 0 else D.setdefault("apeel", 560 * cl((T3 - 0.42 - PEEL[0]) / (T3 - 0.42 - T2)) ** 2.0) + (a - D["apeel"]) * 0.0)
        for g in D["stick"]:
            v, nn = r01.curl(g["V"] + [0, 0, r01.Z1], g["N"], yc, 0.42) if k > 0 else (g["V"] + [0, 0, r01.Z1], g["N"])
            X.add(dict(g, V=(v - [0, 0, r01.Z1]) * K + [0, 0, 0.10], N=nn), UPZ @ P)
    X.light((0, -5.3, 2.4), "ff4050", 6.0, 1.0)
    X.light((-6.0, -7.0, 10.0), "ffe0b0", 24.0, 0.85, (0.50, 0.55, -0.66), 0.45)
    X.light((6.0, 6.0, 5.0), "5f8cff", 14.0, 0.7)
    u = io_(t, T2 - 0.1, PEEL[1] + 0.15)
    E = vlerp((4.2, -9.0, 7.6), (0.2, -7.0, 11.4), u)
    A = vlerp((0.2, -0.8, 1.2), (0.0, -0.95, 1.2), u)
    sh = shake(t, [(T2, 0.10, 4.0), (PEEL[1] - 0.1, 0.10, 4.0)])
    pl = D["pl1"]
    return pl, X, (E + sh, A + sh * 0.5, 45, mix(14.0, -1.0, u)), ((0, 0, 0), 11.0), None


# ------------------------------------------------------------ зал: экран, тёмные затылки, попкорн
SCX, SCZ = 4.2, (0.20, 9.70)  # полуширина и низ-верх экрана
CZ, F0 = 2.75, 40.0  # высота камеры и угол
ROWS = [(-6.2, 9, 0.66, 0.30), (-8.3, 7, 0.68, 0.0), (-10.5, 5, 0.70, 0.35)]


def pillow(g, c, r, m, p=3.2, M=None, n=26, k=14):
    """Мягкий кубик."""
    a, b = np.meshgrid(np.linspace(-pi, pi, n + 1), np.linspace(-pi / 2, pi / 2, k + 1), indexing="ij")
    e = lambda x: np.sign(x) * np.abs(x) ** (2 / p)
    P = np.stack([r[0] * e(np.cos(b)) * e(np.cos(a)), r[1] * e(np.cos(b)) * e(np.sin(a)), r[2] * e(np.sin(b))], -1)
    q = 2 - 2 / p
    N = np.stack([np.abs(np.cos(b)) ** q * e(np.cos(a)) * np.abs(np.cos(a)) ** (q - 1 + 0.001) / r[0], np.abs(np.cos(b)) ** q * e(np.sin(a)) * np.abs(np.sin(a)) ** (q - 1 + 0.001) / r[1], e(np.sin(b)) * np.abs(np.sin(b)) ** (q - 1 + 0.001) / r[2]], -1)
    N = np.stack([np.cos(b) * np.cos(a) / r[0], np.cos(b) * np.sin(a) / r[1], np.sin(b) / r[2]], -1) * 0.5 + N * 0.5
    N /= np.maximum(np.linalg.norm(N, axis=-1, keepdims=True), 1e-9)
    return grid(g, P + np.asarray(c), N, m, None, M)


def man(kind):
    """Зритель со спины: плечи и затылок. Ноль — поясница."""
    k_ = ("man", kind)
    if k_ not in _D:
        g = Geo()
        q = rnd(60 + kind)
        m = MAN[kind % 3]
        w = 0.205 + 0.03 * q.random()
        pillow(g, (0, 0, 0.34), (w, 0.115, 0.26), m, 2.6)
        F.limb(g, [(0, 0.005, 0.50), (0, 0.015, 0.68)], [(0.062, 0.062), (0.055, 0.058)], SKN, 18, 6)
        h = HAR[(0, 1, 2, 0, 1)[kind % 5]]
        pillow(g, (0, 0.02, 0.775), (0.078, 0.098, 0.118), SKN, 2.1)
        for s in (-1, 1):
            pillow(g, (s * 0.080, 0.020, 0.765), (0.014, 0.024, 0.034), SKN, 2.0, None, 12, 8)
        if kind % 5 == 0:  # короткая стрижка
            pillow(g, (0, 0.006, 0.815), (0.083, 0.100, 0.098), h, 2.2)
        elif kind % 5 == 1:  # пучок
            pillow(g, (0, 0.0, 0.800), (0.087, 0.106, 0.112), h, 2.1)
            pillow(g, (0, -0.075, 0.915), (0.050, 0.050, 0.048), h, 2.0, None, 16, 10)
        elif kind % 5 == 2:  # лысина с венчиком
            pillow(g, (0, -0.012, 0.755), (0.083, 0.096, 0.052), h, 2.2)
        elif kind % 5 == 3:  # длинные волосы
            pillow(g, (0, -0.012, 0.740), (0.098, 0.100, 0.170), h, 2.4)
        else:  # густая шапка
            pillow(g, (0, 0.0, 0.812), (0.096, 0.112, 0.108), h, 2.3)
        _D[k_] = g.done()
    return _D[k_]


def chair():
    if "chair" not in _D:
        g = Geo()
        pillow(g, (0, 0, 0.72), (0.285, 0.055, 0.35), CHR, 4.5)
        pillow(g, (0, -0.045, 0.74), (0.225, 0.028, 0.275), CHR, 4.0)
        for s in (-1, 1):
            g.box((s * 0.315, 0.16, 0.60), (0.06, 0.40, 0.07), IRNB, ch=0.015)
            g.box((s * 0.315, 0.10, 0.28), (0.05, 0.14, 0.56), FRM, ch=0.01)
        _D["chair"] = g.done()
    return _D["chair"]


def hall():
    if "hall" in _D:
        return _D["hall"]
    g = Geo()
    a, (b, c) = SCX, SCZ
    for x0, x1, z0, z1 in ((-14, -a, -1, 20), (a, 14, -1, 20), (-a, a, -1, b), (-a, a, c, 20)):  # стена с дырой под экран
        quad(g, (x0, 0.30, z0), (1, 0, 0), (0, 0, 1), x1 - x0, z1 - z0, WALH)
    w = 0.16
    for s in (-1, 1):
        g.box((s * (a + w / 2 - 0.02), 0.05, (b + c) / 2), (w, 0.5, c - b + 2 * w), FRM, ch=0.03)
    for z in (b - w / 2 + 0.02, c + w / 2 - 0.02):
        g.box((0, 0.05, z), (2 * a, 0.5, w), FRM, ch=0.03)
    g.box((0, -7, -0.02), (28, 15, 0.12), FLRH)
    g.box((0, -0.9, 0.02), (12, 2.0, 0.24), FLRH, ch=0.04)
    for s in (-1, 1):  # тяжёлые складки занавеса
        u, v = np.meshgrid(np.linspace(0, 1, 90), np.linspace(0, 1, 12), indexing="ij")
        x = s * (a + 0.26 + 4.2 * u)
        y = -0.35 - 0.20 * np.abs(np.sin(u * 30)) ** 0.7 - 0.06 * np.sin(u * 71)
        P = np.stack([x, y, 0.1 + 14 * v], -1)
        N = np.cross(np.gradient(P, axis=0), np.gradient(P, axis=1))
        N /= np.maximum(np.linalg.norm(N, axis=-1, keepdims=True), 1e-9)
        N = np.where(N[..., 1:2] > 0, -N, N)
        grid(g, P if s > 0 else P[::-1], N if s > 0 else N[::-1], VELR)
    _D["hall"] = g.done()
    sk = grad([(0, "0a0a24"), (1, "14123a")])
    gt = np.full((64, 64, 3), 20, "u1")
    tx = Tex(4096, 16)
    pl = Place(tx.done(), gt, (-16.0, 16.0, 2.0), sk, (180.0, 90.0, 0.02), L=(0.12, 0.55, 0.85), fog=(16, 14, 46, 14.0, 60.0, 1, 1), GW=np.full((256, 256), 255, "u1"), gw=(-100.0, 100.0, 256 / 200.0, 1.0), wet=0.0, hgt=4.0, dark=0.4)
    pl.tn = np.array([0.80, 0.78, 0.96])
    _D["plh"] = pl
    return _D["hall"]


def bucket(g=None):
    if "bkt" not in _D:
        g = Geo()
        n = 24
        for i in range(n):
            a, b = 2 * pi * i / n, 2 * pi * (i + 1) / n
            f = lambda r, q, z: (r * cos(q), r * sin(q), z)
            m = PCR if i // 2 % 2 else PCW
            P = [f(0.085, a, 0), f(0.085, b, 0), f(0.125, b, 0.26), f(0.125, a, 0.26)]
            g.face(P, m), g.face(P[::-1], PCW)
        g.lathe([(0.085, 0.0), (0, 0.002)], PCW, R_("x", 180), 24)
        g.lathe([(0.130, 0.262), (0.134, 0.270), (0.124, 0.274)], PCW, None, 24)
        _D["bkt"] = g.done()
    return _D["bkt"]


def dist(t):
    """До экрана: наезд на бегемотов, на смех назад."""
    d = mix(15.0, 14.2, io_(t, T3, KISS - 0.4))
    d = mix(d, 12.0, io_(t, KISS - 0.35, BABY - 0.05))
    return mix(d, 14.6, io_(t, LAF - 0.16, T4 + 0.12))


def screenrect(d):
    """Экран в точках кадра 1080 × 1920."""
    k = 540 / (d * math.tan(rad_(F0 / 2)))
    return 540 - SCX * k, 960 - (SCZ[1] - CZ) * k, 2 * SCX * k, (SCZ[1] - SCZ[0]) * k


def wild(t):
    """Что показывают: двое всплыли, коснулись носами, нырнули; вода кипит; третий."""
    D = zoo()
    X = Heap()
    B = D["b"]
    X.add(BG.reeds())
    g = Geo()
    rip = []
    dv = io_(t, DUCK, DUCK + 0.26)
    re = [io_(t, BABY + 0.16 + 0.10 * i, BABY + 0.50 + 0.10 * i) for i in (0, 1)]
    kiss = io_(t, KISS - 0.22, KISS + 0.10)
    for i, s in enumerate((-1, 1)):
        up = back(t, UP[i], UP[i] + 0.34, 1.5)
        z = 0.16 + 0.07 * re[i] - 0.95 * (1 - up) - 0.95 * dv * (1 - re[i]) - 0.02 * re[i] + 0.012 * sin(2.4 * t + 2 * i)
        x = s * (1.06 - 0.22 * kiss * (1 - dv) + 0.10 * re[i])
        yaw = (-30 if s < 0 else 212) + (12 if s < 0 else -12) * kiss
        nod = -5 + 5 * kiss * (1 - dv) + 14 * dv * (1 - re[i]) + 3 * re[i]
        y = 0.10 + 0.05 * i
        if z > -0.60:
            BG.show(X, B, T_(x, y, z) @ R_("z", yaw) @ R_("y", nod), jaw=16 * (i == 1) * re[i] + 10 * (i == 0) * io_(t, UP[1], UP[1] + 0.2) * (1 - kiss))
        for t0, k in ((UP[i], 1.0), (DUCK + 0.12, 0.8), (BABY + 0.18 + 0.1 * i, 0.8)):
            rip.append((x, y - 0.1, t0, k))
        for t0, k in ((UP[i] + 0.04, 0.8), (DUCK + 0.14, 0.9), (BABY + 0.22 + 0.1 * i, 0.8)):
            BG.splash(X, x - s * 0.35, y - 0.10, t - t0, k, i + int(t0 * 10), 44)
    bo = io_(t, DUCK + 0.12, DUCK + 0.30) * (1 - io_(t, BABY + 0.02, BABY + 0.35))
    if bo > 0:  # вода кипит
        q = rnd(3)
        for j in range(130):
            a, r = q.uniform(0, 2 * pi), 0.72 * math.sqrt(q.random())
            p = (t * q.uniform(2.6, 5.0) + q.random()) % 1.0
            X.ball(BG.SPL, (r * 1.25 * cos(a), -0.10 + r * 0.8 * sin(a), -0.02 + 0.05 * sin(pi * p) + 0.10 * p * (j % 5 == 0)), bo * (0.014 + 0.060 * q.random() ** 1.8) * sin(pi * p) ** 0.6)
    m = t - BABY
    if m > -0.02:  # третий: выскочил по плечи и покачивается
        k = back(t, BABY - 0.02, BABY + 0.30, 2.4)
        z = -0.30 + 0.41 * k + 0.02 * sin(9 * m) * exp(-m)
        BG.show(X, B, T_(-0.13, -0.42, z) @ R_("z", -50) @ R_("y", -16 + 6 * sin(7 * m) * exp(-1.5 * m)) @ S_(0.40), jaw=26 * abs(sin(m * 6)) * exp(-1.6 * m))
        BG.splash(X, 0.0, -0.45, m, 0.85, 7, 80)
        rip.append((0.0, -0.45, BABY, 1.2))
    for x, y, t0, k in rip:  # круги по воде
        for j in range(3):
            s = t - t0 - 0.10 * j
            if 0 < s < 1.1:
                r = 0.35 + 1.5 * s
                BG.foam(g, x, y, r, r * 0.92, t, 0.030 * k * (1 - s / 1.1) ** 1.2, j)
    if g.V:
        X.add(g.done())
    return D["pl"], X


def art(c, t, d):
    """Поверх картинки: посёлок, помехи, подпись передачи."""
    x, y, w, h = screenrect(d)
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
            img(c, village(), (0.0, 0.26, 1.0, 0.82), x + (q.uniform(-1, 1) * 210 * k * a if u > 0 else 0), y - 0.03 * h, w, h * 1.06)
            c.restore()
        if u > 0:
            for i in range(9):
                c.drawRect(skia.Rect.MakeXYWH(x + q.uniform(-0.1, 0.7) * w, y + q.random() * h, q.uniform(0.2, 0.9) * w, q.uniform(6, 34) * k), pt(("4af0ff", "ff3f6c", "ffffff")[i % 3], 0.75 * a))
    if u > 0.8:  # подпись передачи о природе
        f = io_(t, GL + 0.24, GL + 0.42) * (1 - io_(t, KISS - 0.10, KISS + 0.12))
        c.save()
        c.translate(x + w * (0.055 - 0.6 * (1 - f)), y + h * 0.785)
        c.scale(k, k)
        c.drawRect(skia.Rect.MakeXYWH(0, 0, 420, 104), pt("0e1c1c", 0.78))
        c.drawRect(skia.Rect.MakeXYWH(0, 0, 10, 104), pt("ffc84c"))
        lab(c, "БЕГЕМОТЫ", 30, 35, 40, BLACK(), pt("ffffff"), al=0.0)
        lab(c, "брачный сезон", 30, 78, 25, kit.SANS(True), pt("ffdc90"), al=0.0)
        c.restore()
        c.save()
        c.translate(x + w * 0.70, y + h * 0.05)
        c.scale(k, k)
        c.drawPath(rr(0, 0, 208, 52, 10), pt("0e1c1c", 0.6))
        lab(c, "ДИКАЯ ПРИРОДА", 104, 26, 19 * 176 / lwid("ДИКАЯ ПРИРОДА", 19, BLACK()), BLACK(), pt("ffffff"))
        c.restore()
    for i in range(0, 240):  # строки экрана
        c.drawRect(skia.Rect.MakeXYWH(x, y + h * i / 240, w, h / 240 * 0.35), pt("000000", 0.07))
    c.restore()


def beam(c, t, d):
    """Луч над головами: из будки к углам экрана, в нём пыль."""
    x, y, w, h = screenrect(d)
    s = (560.0, -260.0)
    col = "ffe0a8" if t > GL + 0.13 else "a8c8ff"
    for P, a in (((x, y + h), 0.10), ((x + w * 0.5, y + h), 0.06), ((x + w, y + h), 0.10)):
        z = 0.24 * w
        sh = skia.GradientShader.MakeRadial(s, math.hypot(P[0] - s[0], P[1] - s[1]), [C(col, a), C(col, 0.0)])
        c.drawPath(poly([s, (P[0] - z, P[1]), (P[0] + z, P[1])]), skia.Paint(AntiAlias=True, Shader=sh, BlendMode=skia.BlendMode.kPlus))
    q = rnd(14)
    for i in range(46):
        u = (q.random() + t * q.uniform(0.01, 0.05)) % 1.0
        v = 0.15 + 0.75 * q.random()
        px, py = s[0] + (x + w * u - s[0]) * v, s[1] + (y + h - s[1]) * v
        c.drawCircle(px + 8 * sin(t + i), py, q.uniform(1.2, 3.6), pt("fff0d0", q.uniform(0.10, 0.38)))


def s3(t):
    d = dist(t)
    hall()
    pw, Xw = wild(t)
    f = 2 * math.degrees(math.atan(math.tan(rad_(F0 / 2)) * d / 15.0 * 0.74))
    vw = ((0, -4.05, 1.10), (0, 0, 0.09), f, 0)
    X = Heap()
    X.add(hall())
    laugh = io_(t, BABY + 0.18, LAF + 0.05)
    for r, (y, n, p, off) in enumerate(ROWS):
        for i in range(n):
            x = (i - (n - 1) / 2) * p + (off - 0.3) * 0.3
            if y > -d + 0.7:
                X.add(chair(), T_(x, y, 0))
                kd = int((i * 7 + r * 3 + 2) % 15)
                if (i * 5 + r) % 9 == 4:
                    continue  # пустое кресло
                ph, w = i * 1.9 + r * 2.3, 15 + (i * 3 + r) % 5
                a = laugh * (0.5 + 0.5 * abs(sin(t * w * 0.5 + ph)))
                M = T_(x, y + 0.14, 0.50 + 0.035 * a) @ R_("x", (9 if (i + r) % 3 else -13) * a + 1.5 * sin(t + ph)) @ R_("y", 6 * laugh * sin(t * w * 0.45 + ph) + 2 * sin(0.7 * t + ph))
                X.add(man(kd), M)
    # ведро с попкорном взлетает от смеха
    m = t - LAF + 0.02
    b0 = np.array([0.55, -9.9, 1.05])
    if m > 0:
        q = rnd(31)
        p = b0 + np.array([-0.55 * m, 0.9 * m, 4.3 * m - 4.9 * m * m])
        X.add(bucket(), T_(*p) @ R_("y", -300 * m) @ R_("x", 160 * m))
        for i in range(120):
            s = m - 0.05 - 0.0018 * i
            if s > 0:
                v = np.array([q.uniform(-1.9, 1.5), q.uniform(-0.6, 1.9), q.uniform(2.4, 5.4)])
                c_ = b0 + [0, 0, 0.35] + v * s - [0, 0, 4.9 * s * s]
                r_ = q.uniform(0.016, 0.030)
                for j in range(3):
                    X.ball(PCN, tuple(c_ + r_ * 0.8 * q.uniform(-1, 1, 3)), r_)
    warm = io_(t, GL, GL + 0.26)
    col = cmix("8fb0ff", "ffb46c", warm)
    X.light((0, -0.6, 5.0), col, 13.0, 1.0)
    X.light((0, -3.5, 7.5), col, 9.0, 0.45)
    v = ((0, -d, CZ), (0, 0, CZ), F0, 0)
    return [Far((pw, Xw, vw, ((0, 0.6, 0), 4.5)), soft=0.0, over=lambda c: art(c, t, d)), Near((_D["plh"], X, v, ((0, -6.0, 1.5), 9.0)), line=0.012, key=81), lambda c: beam(c, t, d)]


# ------------------------------------------------------------ Париж: NON → OUI
def eiffel(h=9.0):
    """Настольная башня: четыре ноги, решётка, три площадки."""
    if "eif" in _D:
        return _D["eif"]
    U = [0, 0.09, 0.174, 0.26, 0.35, 0.47, 0.60, 0.72, 0.84, 1.0]
    Wd = [0.196, 0.145, 0.106, 0.077, 0.058, 0.040, 0.0285, 0.021, 0.016, 0.005]
    w = lambda u: h * float(np.interp(u, U, Wd))
    lw = lambda u: h * float(np.interp(u, (0, 0.174, 0.35), (0.082, 0.050, 0.030)))
    g, bulbs = Geo(), []
    r = 0.036
    zs = np.r_[np.linspace(0, 0.174, 7), np.linspace(0.174, 0.35, 7)[1:]]
    for sx in (-1, 1):
        for sy in (-1, 1):
            E = [[(sx * (w(u) - a * lw(u)), sy * (w(u) - b * lw(u)), h * u) for u in zs] for a, b in ((0, 0), (1, 0), (1, 1), (0, 1))]
            for P in E:
                g.tube(P, r * 1.5, IRNB, 6)
            for k in range(4):
                A, B = E[k], E[(k + 1) % 4]
                for i in range(len(zs) - 1):
                    g.tube([A[i], B[i + 1]], r * 0.75, IRNB, 4)
                    g.tube([B[i], A[i + 1]], r * 0.75, IRNB, 4)
                    g.tube([A[i], B[i]], r * 0.75, IRNB, 4)
            bulbs += [E[0][i] for i in range(len(zs))] + [tuple((np.array(E[0][i]) + E[0][i + 1]) / 2) for i in range(len(zs) - 1)]
            g.box((sx * (w(0) - lw(0) / 2), sy * (w(0) - lw(0) / 2), 0.10), (lw(0) * 1.25, lw(0) * 1.25, 0.24), IRNG, ch=0.05)
    zt = np.linspace(0.35, 0.93, 17)
    for sx, sy in ((-1, -1), (1, -1), (1, 1), (-1, 1)):
        P = [(sx * w(u), sy * w(u), h * u) for u in zt]
        g.tube(P, r * 1.3, IRNB, 6)
        nx, ny = (sy * -1, sx * 1) if False else ((1, -1), (1, 1), (-1, 1), (-1, -1))[[(-1, -1), (1, -1), (1, 1), (-1, 1)].index((sx, sy))]
        Q = [(nx * w(u), ny * w(u), h * u) for u in zt]
        for i in range(len(zt) - 1):
            g.tube([P[i], Q[i + 1]], r * 0.6, IRNB, 4), g.tube([Q[i], P[i + 1]], r * 0.6, IRNB, 4), g.tube([P[i], Q[i]], r * 0.6, IRNB, 4)
        bulbs += P[1::2]
    for a in range(4):  # арки под первой площадкой
        M = R_("z", 90 * a)
        x0, y0 = w(0.045) - lw(0.045), -w(0.11)
        P = [(x0 * cos(b), y0 + 0.0, h * 0.045 + h * 0.105 * sin(b)) for b in np.linspace(0, pi, 19)]
        for dz in (0, 0.13):
            g.tube([tuple((M @ np.array([x, y, z + dz, 1]))[:3]) for x, y, z in P], r * 1.2, IRNG, 6)
    for u, k, th in ((0.174, 1.12, 0.26), (0.35, 1.22, 0.20), (0.845, 1.9, 0.16)):  # площадки с перилами
        s = 2 * w(u) * k
        g.box((0, 0, h * u), (s, s, th), IRNG, ch=0.03)
        g.box((0, 0, h * u + th / 2 + 0.10), (s * 0.96, s * 0.96, 0.03), IRNG)
        for i in range(9):
            for a in range(4):
                p = R_("z", 90 * a) @ np.array([(-0.46 + 0.115 * i) * s, -0.47 * s, h * u + th / 2 + 0.05, 1])
                g.box(p[:3], (0.03, 0.03, 0.12), IRNG)
        for a in range(4):
            for i in range(5):
                bulbs.append(tuple((R_("z", 90 * a) @ np.array([(-0.42 + 0.21 * i) * s, -0.51 * s, h * u, 1]))[:3]))
    g.lathe([(0.19, 0), (0.19, 0.22), (0.10, 0.34), (0.05, 0.40), (0.045, 0.75), (0, 0.80)], IRNG, T_(0, 0, h * 0.88), 20)
    # подставка из камня с латунной полосой
    g.box((0, 0, -0.30), (h * 0.47, h * 0.47, 0.60), BOXB, ch=0.10)
    g.box((0, 0, -0.62), (h * 0.51, h * 0.51, 0.12), IRNG, ch=0.03)
    _D["eif"] = (g.done(), sorted(bulbs, key=lambda p: p[2]))
    return _D["eif"]


def name_(c):
    """Латунная табличка: 14 на 3.6 см."""
    c.drawPath(rr(0, 0, 14, 3.6, 0.3), pt(sh=lin(0, 0, 14, 3.6, ["ffe9a0", "e8b048", "ffe08a", "d89a38"], [0, 0.4, 0.6, 1])))
    c.drawPath(rr(0.22, 0.22, 13.56, 3.16, 0.2), pt("7a4a24", 0.9, 0.09))
    lab(c, "БОСС · ПАРИЖ", 7, 1.82, 1.42 * min(1, 12.2 / lwid("БОСС · ПАРИЖ", 1.42, BLACK())), BLACK(), pt("3c1e18"))


def init4():
    if "pl4" in _D:
        return _D
    D = _D
    tx = Tex(4096, 2300)
    tx.add("name", 14, 3.6, name_, 90)
    tx.add("cov", 24.6, 31, V5.lastcov, 66)
    g = Geo()
    g.box((0, 0, 0.95), (6.4, 1.5, 1.9), BOXB, ch=0.12)  # табло
    g.box((0, -0.76, 1.02), (5.7, 0.06, 1.36), BLKG)
    for s in (-1, 1):
        for z in (0.22, 1.72):
            g.lathe([(0.09, 0), (0.09, 0.05), (0, 0.07)], CHRM, T_(s * 3.02, -0.75, z) @ FW, 12)
    g.box((0, 0.1, 2.75), (5.3, 0.22, 1.40), IRNG, ch=0.06)
    quad(g, (-2.5, -0.015, 2.11), (1, 0, 0), (0, 0, 1), 5.0, 5.0 * 3.6 / 14, STI, tx.full("name"))
    for s in (-1, 1):
        g.box((s * 1.9, 0.12, 2.0), (0.22, 0.20, 0.36), CHRM)
    D["board"] = g.done()
    f = skia.Typeface("DejaVu Sans", skia.FontStyle.Bold()) if BLACK() is None else BLACK()
    for w, m in (("NON", REDL), ("OUI", GRNL)):
        D["w", w] = text3(w, f, 0.98, 0.04, m, m, 0.12, T_(0, -0.83, 0.53)).done()
    g = Geo()  # папка с кредитом лежит
    w, h = 24.6 * CM * 0.62, 31 * CM * 0.62
    g.box((0, 0, 0.05), (w, h, 0.08), t04.CVS, ch=0.03)
    q = rnd(4)
    for i in range(6):
        g.box((q.uniform(-0.04, 0.05), q.uniform(-0.04, 0.04), 0.12 + 0.045 * i), (w * 0.95, h * 0.96, 0.038), t04.PGE)
    g.box((0, 0, 0.42), (w, h, 0.08), t04.CVS, ch=0.03)
    g.face([(-w / 2 + 0.03, -h / 2 + 0.03, 0.464), (w / 2 - 0.03, -h / 2 + 0.03, 0.464), (w / 2 - 0.03, h / 2 - 0.03, 0.464), (-w / 2 + 0.03, h / 2 - 0.03, 0.464)], t04.CVR, tx.full("cov"))
    D["fold4"] = g.done()
    D["fh"] = h
    gt, gp = t01.desktop()
    sk, skp = t04.night7()
    pl = Place(tx.done(), gt, gp, sk, skp, L=(-0.60, -0.50, 0.62), fog=(20, 34, 84, 60.0, 200.0, 1, 1), GW=np.full((256, 256), 255, "u1"), gw=(-100.0, 100.0, 256 / 200.0, 1.0), wet=0.20, hgt=13.0, dark=0.5)
    pl.tn = np.array([0.80, 0.82, 0.98])
    D["pl4"] = pl
    return D


def s4(t):
    """Папку толкают к табличке «ПАРИЖ»: NON, NON… OUI, и башня загорается снизу доверху."""
    D = init4()
    X = Heap()
    e, B = eiffel()
    TW = T_(0, 5.2, 1.05) @ S_(1.55)  # башня
    yes = t - OUI
    rat = 0.0
    y = -8.8
    for i, p in enumerate(PUSH):  # три толчка, после удара откатывается
        n = t - p
        if n > -0.20:
            k = in_(t, p - 0.20, p, 1.6)
            y = mix(y, -0.86 - D["fh"] / 2, k)
            if n > 0:
                y -= (1.05 - 0.55 * (i == 2) - 0.5 * (i == 2)) * (1 - exp(-n * 9))
                rat += (0.7 + 0.3 * i) * sin(n * 42) * exp(-n * 9)
    X.add(D["fold4"], T_(0.0, y, 0.0) @ R_("z", 2.5 * sin(t * 5)))
    S = T_(0, 0, 0) @ R_("y", 1.1 * rat) @ R_("x", -1.4 * abs(rat))
    X.add(D["board"], S)
    X.add(e, TW @ R_("y", 0.8 * rat))
    hit = min([abs(t - p - 0.10) for p in PUSH])
    non = yes < 0 and (hit < 0.10 or hit > 0.16)
    if non:
        X.add(D["w", "NON"], S)
    if yes > 0 and not 0.07 < yes < 0.12:
        X.add(D["w", "OUI"], S)
    fr = cl((yes + 0.02) / 0.42)  # огни бегут вверх
    for i, p in enumerate(B):
        w = (TW @ np.array([*p, 1]))[:3]
        on = p[2] / 8.6 < fr and (yes > 0)
        tw = on and yes > 0.45 and (int(t * 18) + i * 7) % 11 == 0
        X.ball(BLBY if on else BLBO, tuple(w), (0.075 if on else 0.055) if not tw else 0.15)
    top_ = tuple((TW @ np.array([0, 0, 8.78, 1]))[:3])
    gr = fr >= 1
    X.ball(GRNL if gr else REDL, top_, 0.34 if gr or int(t * 5) % 2 else 0.27)
    X.light(top_, "60ffa0" if gr else "ff4050", 6.0, 0.9)
    X.light((0, -2.4, 1.2), "5cffa0" if yes > 0 else "ff4458", 6.0, 0.95 if non or yes > 0 else 0.25)
    if yes > 0:
        X.light((0, 1.4, 1.5 + 10 * fr), "ffc868", 13.0, 1.1 * fr)
    X.light((-7.0, -8.0, 11.0), "ffd49a", 26.0, 0.60, (0.52, 0.62, -0.58), 0.32)
    X.light((7.0, 4.0, 7.0), "6f9cff", 14.0, 0.50)
    if yes > 0.40:  # салют искрами с макушки
        r = rnd(9)
        s = yes - 0.40
        for i in range(70):
            a, b, v = r.uniform(0, 2 * pi), r.uniform(-0.4, 1.3), r.uniform(1.5, 5.5)
            d_ = (1 - exp(-3.2 * s)) / 3.2 * v
            p = np.array(top_) + 1.6 * np.array([d_ * cos(a) * cos(b), d_ * sin(a) * cos(b), d_ * sin(b) - 2.6 * s * s])
            X.ball(BLBY if i % 3 else GRNL, tuple(p), 0.09 * max(0.0, 1 - s / 0.65))
    u = io_(t, PUSH[2] + 0.08, OUI + 0.10)
    g_ = io_(t, T4, PUSH[2])
    E = vlerp((-3.4 + 1.6 * g_, -13.6 + 0.6 * g_, 6.6 - 0.5 * g_), (2.6, -16.6, 3.2), u)
    A = vlerp((0.0, -2.3, 1.7), (0.0, 1.6, 6.1), u)
    sh = shake(t, [(p, 0.10 + 0.03 * i, 4.0) for i, p in enumerate(PUSH)] + [(OUI, 0.08, 4.0)])
    return D["pl4"], X, (E + sh, A + sh * 0.6, 45, mix(-4.0, 1.5, u)), ((0, 1.0, 6.0), 14.0), None


# ------------------------------------------------------------ сейф: деньги под подпись
SW2 = 5.0  # половина ширины сейфа
SGY = -(r01.SY - r01.PH / 2) * CM  # строка подписи на листе


def dial_(c):
    """Лимб замка 6 на 6."""
    c.drawCircle(3, 3, 3, pt("0e1536"))
    for i in range(60):
        a = 2 * pi * i / 60
        r = 2.25 if i % 5 else 2.0
        c.drawLine(3 + r * cos(a), 3 + r * sin(a), 3 + 2.7 * cos(a), 3 + 2.7 * sin(a), pt("dfe8ff", 1, 0.07 if i % 5 else 0.14))


def tag_(c):
    """Бирка на деньгах: 14 на 4.4."""
    c.drawPath(rr(0, 0, 14, 4.4, 0.4), pt("fff2d8"))
    c.drawPath(rr(0.25, 0.25, 13.5, 3.9, 0.3), pt("b01c30", 1, 0.14))
    lab(c, "24 000 000 €", 7, 2.24, 1.55 * min(1, 12.0 / lwid("24 000 000 €", 1.55, BLACK())), BLACK(), pt("b01c30"))


def init5():
    if "pl5" in _D:
        return _D
    D = _D
    D01 = t01.init()
    tx = Tex(4096, 6400)
    keep = dict(W7._V)
    W7._V.clear()
    money(tx)
    tx.add("page5", r01.PW, r01.PH, t01.page, 130)
    tx.add("dial", 6, 6, dial_, 60)
    tx.add("tag", 14, 4.4, tag_, 60)
    tx.add("bank", 20, 2.4, lambda c: lab(c, "МЕГАПОЛИС", 10, 1.2, 1.5, BLACK(), pt("ffe49c"), gap=0.12), 60)
    a, dp, h, th = SW2, 8.0, 10.4, 0.75
    g = Geo()  # короб
    for s in (-1, 1):
        g.box((s * (a - th / 2), dp / 2, h / 2), (th, dp, h), SAFB, ch=0.10)
        g.box((s * (a - th - 0.02), dp / 2, h / 2), (0.05, dp - 0.4, h - 2 * th), SAFI)
        for sy in (0.9, dp - 0.9):
            g.box((s * (a - 1.1), sy, -0.18), (1.3, 1.0, 0.4), CASD, ch=0.06)
    for z in (th / 2, h - th / 2):
        g.box((0, dp / 2, z), (2 * a, dp, th), SAFB, ch=0.10)
    g.box((0, dp - 0.2, h / 2), (2 * a, 0.4, h), SAFI)
    g.box((0, dp / 2, th + 0.03), (2 * a - 2 * th, dp - 0.3, 0.06), SAFI)
    g.box((0, 3.4, 5.5), (2 * a - 2 * th, 5.4, 0.20), SAFI)
    for s in (-1, 1):  # тёплая полоса света внутри
        g.box((s * (a - th - 0.10), 0.7, h / 2), (0.10, 0.14, h - 2 * th - 0.5), LEDY7)
    D["safe"] = g.done()
    g = Geo()  # дверь: петля в нуле, полотно вправо
    dw, dh = 2 * a - 0.35, h - 0.35
    g.box((dw / 2, -0.55, 0), (dw, 1.0, dh), SAFD, ch=0.16)
    g.box((dw / 2, -1.10, 0), (dw - 1.5, 0.12, dh - 1.5), SAFB, ch=0.05)
    g.box((dw / 2, 0.16, 0), (dw - 1.8, 0.45, dh - 1.8), CASD, ch=0.08)
    for i in range(4):  # ригели
        for x, dx in ((dw - 0.35, 0.9),):
            g.lathe([(0.28, 0), (0.28, 0.62), (0.20, 0.70), (0, 0.70)], CHRM, T_(dw - 1.05, 0.16, -3.2 + 2.13 * i) @ R_("y", 90), 20)
    for sx in (0.95, dw - 0.95):
        for i in range(5):
            g.lathe([(0.17, 0), (0.17, 0.06), (0.10, 0.12), (0, 0.12)], IRNG, T_(sx, -1.05 - 0.02, -4.0 + 2.0 * i) @ FW, 14)
    g.lathe([(1.0, 0), (1.0, 0.10), (0.9, 0.2), (0.9, 0.22)], CHRM, T_(dw / 2, -1.14, 2.75) @ FW, 48)
    x, y, k, _, _ = tx.r["dial"]
    c_ = np.arange(48) / 48 * 2 * pi
    MD = T_(dw / 2, -1.14, 2.75) @ FW
    g.face([(0.9 * cos(b), 0.9 * sin(b), 0.22) for b in c_], STI, [(x + (3 + 3 * cos(b)) * k, y + (3 - 3 * sin(b)) * k) for b in c_], MD)
    g.lathe([(0.30, 0.22), (0.28, 0.55), (0, 0.58)], CHRM, MD, 24)
    quad(g, (dw / 2 - 3.0, -1.175, -4.05), (1, 0, 0), (0, 0, 1), 6.0, 0.72, LBL, tx.full("bank"))
    D["door"], D["dw"], D["dh"] = g.done(), dw, dh
    g = Geo()  # штурвал
    a_ = np.linspace(0, 2 * pi, 49)
    g.tube([(1.75 * cos(b), 1.75 * sin(b), 0.75) for b in a_], 0.17, IRNG, 14)
    for i in range(5):
        b = 2 * pi * i / 5
        g.tube([(0, 0, 0.62), (1.75 * cos(b), 1.75 * sin(b), 0.75)], 0.13, CHRM, 12)
        g.lathe([(0, -0.24), (0.20, -0.16), (0.24, 0), (0.20, 0.16), (0, 0.24)], RBRY, T_(2.02 * cos(b), 2.02 * sin(b), 0.75), 18)
    g.lathe([(0.55, 0), (0.55, 0.6), (0.45, 0.85), (0.25, 0.95), (0, 0.95)], IRNG, None, 32)
    D["wheel"] = g.done()
    g = []  # деньги на полках
    q = rnd(12)
    for z0, n, hh in ((0.80, 3, 1.44), (5.6, 2, 1.08)):
        for ix in range(2):
            for iz in range(n):
                g.append((round(hh, 2), 3 * iz + ix, T_((ix - 0.5) * 4.15 + q.uniform(-0.05, 0.05), 2.0 + q.uniform(-0.15, 0.15), z0 + iz * (hh + 0.02)) @ R_("z", q.uniform(-2, 2)) @ S_(0.84, 0.95, 1)))
    D["cash"] = [(wad(tx, hh, s_, True), M) for hh, s_, M in g]
    g = Geo()
    g.box((0, 0, 0), (4.4, 0.10, 1.42), SAFI, ch=0.03)
    quad(g, (-2.15, -0.055, -0.676), (1, 0, 0), (0, 0, 1), 4.3, 1.352, STI, tx.full("tag"))
    D["tag"] = g.done()
    W, H_ = r01.PW * CM, r01.PH * CM
    x, y, k, _, _ = tx.r["page5"]
    D["pg"] = [r01.sheetgrid(t01.PAPR, W, H_, r01.Z1, (x, r01.PW * k, y, r01.PH * k), nx=8), r01.sheetgrid(t01.PAPB, W, H_, r01.Z1 - 0.012, None, nx=8, up=-1)]
    g = Geo()  # планшет под листом
    g.box((0, 0, 0.06), (W + 0.7, H_ + 0.7, 0.12), t04.CVS, ch=0.05)
    D["clip"] = g.done()
    gt, gp = t01.desktop()
    sk, skp = t04.night7()
    pl = Place(tx.done(), gt, gp, sk, skp, L=(-0.52, -0.62, 0.58), fog=(20, 34, 84, 60.0, 200.0, 1, 1), GW=np.full((256, 256), 255, "u1"), gw=(-100.0, 100.0, 256 / 200.0, 1.0), wet=0.18, hgt=13.0, dark=0.5)
    pl.tn = np.array([0.82, 0.84, 0.98])
    D["pl5"] = pl
    W7._V.clear()
    W7._V.update(keep)
    return D


OUT5 = (DOOR[1] - 0.34, SIGN[0] - 0.02)  # лист выезжает


def s5(t):
    """Штурвал крутится, дверь настежь, деньги в свете; навстречу выезжает договор, ручка подписывает."""
    D = init5()
    X = Heap()
    X.add(D["safe"])
    for g, M in D["cash"]:
        X.add(g, M)
    X.add(D["tag"], T_(0, -0.15, 7.9) @ R_("x", -4))
    a = in_(t, T5 - 0.1, DOOR[0], 1.4)
    k = back(t, DOOR[0], DOOR[1], 0.9)
    P = T_(-SW2 + 0.17, 0.0, 5.2) @ R_("z", -118 * k)
    X.add(D["door"], P)
    X.add(D["wheel"], P @ T_(D["dw"] / 2, -1.14, -0.55) @ FW @ R_("z", -470 * a - 60 * k))
    u = out(t, *OUT5, 2.0)
    n = t - OUT5[1]
    y = mix(3.4, -7.0, u)
    PG = T_(0, y, 0.02) @ R_("z", 0.5)
    X.add(D["clip"], PG)
    for g in D["pg"]:
        X.add(g, PG)
    s = cl((t - SIGN[0]) / (SIGN[1] - SIGN[0]))
    D01 = t01._D
    if t > OUT5[0]:
        Q = PG
        if s > 0:
            ink = t01.bead(*D01["ink"], max(0.02, s), t01.WET, r01.Z1 + 0.002)
            X.add(ink, Q)
        at_ = D01["at"](s)
        b = D01["at"](cl(s + 0.05)) - D01["at"](cl(s - 0.05))
        b = b / max(np.linalg.norm(b), 1e-6) * (0 < s < 1)
        d = np.array([0.62 - 0.05 * b[0], -0.16 - 0.05 * b[1], 0.84])
        z = 7.0 * (1 - out(t, OUT5[0] + 0.05, SIGN[0], 2.0)) + 1.2 * in_(t, SIGN[1], DUR + 0.05, 1.5)
        p = (Q @ np.array([at_[0], at_[1], r01.Z1 + 0.006, 1]))[:3] + np.array([0.5, -0.1, 1.0]) * z
        X.add(D01["pen"], T_(*p) @ t01.stand(d, 25 + 10 * t) @ S_(1.35))
    X.light((0, -0.8, 7.2), "ffc868", 9.0, 1.15 * cl(2 * k))
    X.light((0, -4.5, 3.4), "ffd890", 9.0, 0.45 * cl(2 * k))
    X.light((-7.0, -11.0, 13.0), "ffe2b8", 30.0, 0.70, (0.45, 0.66, -0.60), 0.40)
    v = io_(t, DOOR[1] - 0.25, SIGN[0] + 0.05)
    E = vlerp((2.6, -16.8, 7.4), (0.6, -16.4, 10.2), v)
    A = vlerp((-0.3, 0.0, 4.3), (0.35, -5.9, 1.3), v)
    w = io_(t, SIGN[0], DUR)
    E = np.asarray(E) + np.array([0.2, 1.8, -1.6]) * w
    sh = shake(t, [(DOOR[0], 0.08, 4.0), (DOOR[1], 0.14, 4.0)])
    return D["pl5"], X, (E + sh, A + sh * 0.6, 45, mix(3.0, -1.5, v)), ((0, -2.0, 3.5), 14.0), None


SHOTS = [(s1, T0, None), (s2, T2, None), (s3, T3, ("рывок", 0, 26, 0.10)), (s4, T4, ("рывок", -34, 0, 0.11)), (s5, T5, ("рывок", 34, 0, 0.11))]
TITLES = []


def flash(c, t, t0, d, x, y, col="fff2cc"):
    """Вспышка линзы на весь кадр."""
    k = cl((t - t0) / d)
    if 0 < k < 1:
        r = 200 + 1500 * k
        c.drawCircle(x, y, r, skia.Paint(AntiAlias=True, Shader=skia.GradientShader.MakeRadial((x, y), r, [C(col, k), C(col, 0.75 * k * k), C(col, 0.0)], [0.0, 0.5, 1.0]), BlendMode=skia.BlendMode.kScreen))


def top(c, t):
    if t < T2:
        flash(c, t, T2 - 0.24, 0.26, 540, 900)
    elif t < T2 + 0.12:
        c.drawRect(skia.Rect.MakeWH(1080, 1920), pt("fff2cc", 0.9 * (1 - (t - T2) / 0.12)))

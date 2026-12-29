"""Вещи объёмной пробы: танк, домик, забор, вышка, ели, земля, небо, рука. Единица — примерно метр, перёд танка в −x."""
import os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "podpis15m"))
from kit import *
from r3 import *

rad_ = math.radians


# ------------------------------------------------------------ сборка сеток
def T_(x=0.0, y=0.0, z=0.0):
    M = np.eye(4)
    M[:3, 3] = x, y, z
    return M


def R_(ax, deg):
    a, b = cos(rad_(deg)), sin(rad_(deg))
    M = np.eye(4)
    i, j = {"x": (1, 2), "y": (2, 0), "z": (0, 1)}[ax]
    M[i, i], M[i, j], M[j, i], M[j, j] = a, -b, b, a
    return M


def S_(x, y=None, z=None):
    return np.diag([x, x if y is None else y, x if z is None else z, 1.0])


def fr(o, x, y, z):
    """Система по началу и трём осям."""
    M = np.eye(4)
    M[:3, 0], M[:3, 1], M[:3, 2], M[:3, 3] = x, y, z, o
    return M


un = lambda v: np.asarray(v, "f8") / np.linalg.norm(v)
MATS, FLG = [], []


def mat(lt, md, sh, ln, hi, bk, hard=1, emit=0, line=0.85, hiw=0.8, tex=0, soot=0):
    MATS.append([[int(h[i : i + 2], 16) for i in (0, 2, 4)] for h in (lt, md, sh, ln, hi, bk)])
    FLG.append([hard, emit, line, hiw, tex, soot, 0, 0])
    return len(MATS) - 1


GROUND = mat("2b3f70", "223262", "141f48", "0b1434", "cfdcf5", "3a5a98", line=0.75)
ARM = mat("adc685", "7d9a66", "33504a", "16302f", "eef8c2", "5f93a0", tex=1)
ARMS = mat("adc685", "7d9a66", "33504a", "16302f", "eef8c2", "5f93a0", hard=0)
ARMD = mat("8aa470", "5f7c57", "284440", "122a2c", "d8e8ae", "4f8090")
STEEL = mat("8fa3cf", "566a9e", "1d2850", "0a1130", "dfe8ff", "4a69b0")
TIRE = mat("44598f", "2b3b6c", "121b40", "080e26", "9fb4e4", "3a57a0", hard=0, hiw=0.35)
DISC = mat("a3bcdc", "7593ba", "2e4676", "0f1a3c", "f0f6ff", "5f8ad0", hard=0, hiw=0.7)
BORE = mat("0d1230", "0a0e26", "070a1c", "05071a", "0d1230", "0d1230", line=0, hiw=0)
STAR = mat("ff5a4e", "e23a3e", "8e1c38", "560f25", "ffc0a8", "ff6a5a")
LAMPM = mat("fffbe2", "fff3b8", "fff3b8", "a87a30", "ffffff", "ffffff", emit=1, line=0, hiw=0)
WIN = mat("ffe890", "ffd35e", "ffd35e", "a8662c", "ffffff", "ffffff", emit=1, line=0.5, hiw=0)
CON = mat("b8cbec", "8aa0cc", "3f5486", "1a2a55", "eef4ff", "5f7fc0", hiw=0.55)
WIRE = mat("dbe6ff", "b4c6ec", "8098cc", "5f78b0", "ffffff", "b4c6ec", hard=0, line=0, hiw=0)
TOWER = mat("33508c", "223a72", "101d45", "0a1230", "8fb0ea", "2c4a88", hiw=0.6)
ROOFB = mat("5478bc", "3a5a9c", "1b2c5c", "0c1638", "cfe0ff", "3f66ae")
FIR = mat("2f62a6", "234a88", "122a5c", "0c1c44", "4f86cc", "234a88", hiw=0.35, line=0.4)
WALLM = mat("fffaf0", "f8e8cc", "a88a9c", "5e3a50", "ffffff", "ff9a7a", tex=1, soot=1)
ROOFM = mat("ff6a4a", "e2403f", "8c1f3c", "560f25", "ffc09a", "ff7a5a", tex=1, soot=1)
TRIM = mat("ffffff", "f2e6dc", "a894b4", "5e3a50", "ffffff", "ffb09a", soot=1)
TEALM = mat("34b0a4", "23878a", "0f4c5c", "0b2f3c", "c4fff2", "3fb0c0", soot=1)
BRICK = mat("e8856a", "c25c4c", "743044", "451a2c", "ffc8a8", "e0705a", soot=1)
GRASS = mat("9aea74", "4cb861", "1f6a55", "0f3c38", "efffc8", "4fd0a0", soot=1)
LEAF = mat("6fd07a", "3fa25c", "1d5c4c", "0f3c38", "c8ffb0", "4fc090", hard=0, line=0.4, soot=1)
PINK = mat("ff8a9c", "ff5f7a", "a82c58", "6a1638", "ffd8d8", "ff8aa0", hard=0, line=0.3)
YEL = mat("ffd05a", "f2b53c", "94582c", "4a2a1c", "fff0b0", "ffb050")
RED = mat("ff5a4e", "e8323f", "8e1c38", "560f25", "ffc0a8", "ff6a5a")
WHITE = mat("fffaf4", "fff0e4", "a894b4", "5e3a50", "ffffff", "ffb09a")
SIGN = mat("fff6e6", "fff6e6", "9a88b0", "3a2448", "ffffff", "ffffff", tex=1, hiw=0.4)
SMOKE = mat("f4f7ff", "e9effc", "9db0dc", "5f74a8", "ffffff", "a8bfee", hard=0, line=0, hiw=0)
FIRE = mat("fff3b8", "ffe08a", "ff9a3c", "c84a2c", "ffffff", "ffb050", hard=0, line=0, hiw=0)
DUST = mat("cdd8f3", "bfcdee", "7388bf", "3a4a78", "ffffff", "7f96cc", hard=0, line=0, hiw=0)
SKINM = mat("f8cf9f", "eab083", "ae5c5c", "6d2c37", "fff0cf", "ff8d6a", hard=0, hiw=0.55)
NAILM = mat("ffdcc0", "f3b394", "c2746c", "9a4b4b", "fff8ea", "f3b394", hard=0)
CUFF = mat("ffffff", "eef0f6", "a3b1d0", "5d6b91", "ffffff", "cfe0ff", hard=0, hiw=0)
SUIT = mat("3f5ea2", "2b4684", "152352", "0a1128", "8fb0ea", "4a72c4", hard=0, hiw=0.35)
NSKY = len(MATS)


class Geo:
    def __init__(s):
        s.V, s.N, s.U, s.T, s.G, s.O, s.k = [], [], [], [], [], [], 0
        s.M, s.o = np.eye(4), 1

    def add(s, v, t, m, n, uv=None, M=None):
        M = s.M if M is None else s.M @ M
        v, t = np.asarray(v, "f8").reshape(-1, 3), np.asarray(t, "i4").reshape(-1, 3)
        n = np.broadcast_to(np.asarray(n, "f8"), v.shape) @ np.linalg.inv(M[:3, :3])
        s.V.append(v @ M[:3, :3].T + M[:3, 3])
        s.N.append(n / np.maximum(np.linalg.norm(n, axis=1, keepdims=True), 1e-9))
        s.U.append(np.full((len(v), 2), -1.0) if uv is None else np.asarray(uv, "f8"))
        s.T.append(t + s.k)
        s.G.append(np.full(len(t), m) if np.isscalar(m) else np.asarray(m))
        s.O.append(np.full(len(t), s.o))
        s.k += len(v)
        return s

    def face(s, P, m, uv=None, M=None):
        """Плоский выпуклый многоугольник."""
        P = np.asarray(P, "f8")
        n = np.zeros(3)
        for i in range(1, len(P) - 1):
            n += np.cross(P[i] - P[0], P[i + 1] - P[0])
        return s.add(P, [(0, i, i + 1) for i in range(1, len(P) - 1)], m, n, uv, M)

    def loft(s, A, B, m, a=False, b=False, M=None):
        """Грани между двумя кольцами точек; a, b — закрыть торцы."""
        k = len(A)
        for i in range(k):
            j = (i + 1) % k
            s.face([A[i], A[j], B[j], B[i]], m, M=M)
        if a:
            s.face(A, m, M=M)
        if b:
            s.face(B, m, M=M)
        return s

    def box(s, c, d, m, M=None, ch=0.0):
        """Ящик с фаской ch."""
        x, y, z = [q / 2 for q in d]
        ring = lambda h, e: [(-x + e, -y + ch, h), (-x + ch, -y + e, h), (x - ch, -y + e, h), (x - e, -y + ch, h), (x - e, y - ch, h), (x - ch, y - e, h), (-x + ch, y - e, h), (-x + e, y - ch, h)] if ch else [(-x, -y, h), (x, -y, h), (x, y, h), (-x, y, h)]
        M = T_(*c) if M is None else M @ T_(*c)
        if not ch:
            return s.loft(ring(-z, 0), ring(z, 0), m, True, True, M)
        cap = lambda h: [(-x + ch, -y + ch, h), (x - ch, -y + ch, h), (x - ch, y - ch, h), (-x + ch, y - ch, h)]
        A, B = ring(-z + ch, 0), ring(z - ch, 0)
        s.loft(A, B, m, M=M)
        for R, C in ((A, cap(-z)), (B, cap(z))):
            s.face(C, m, M=M)
            for i, (p, q, u, v) in enumerate(((1, 2, 0, 1), (3, 4, 1, 2), (5, 6, 2, 3), (7, 0, 3, 0))):
                s.face([R[p], R[q], C[v], C[u]], m, M=M)
                s.face([R[(p - 1) % 8], R[p], C[u]], m, M=M)
        return s

    def prism(s, P, y0, y1, m, M=None):
        """Контур (x, z), вытянутый вдоль y."""
        return s.loft([(x, y0, z) for x, z in P], [(x, y1, z) for x, z in P], m, True, True, M)

    def lathe(s, prof, m, M=None, n=28, crease=30):
        """Тело вращения вокруг z: [(радиус, высота)]."""
        P = np.asarray(prof, "f8")
        d = np.diff(P, axis=0)
        nn = np.stack([d[:, 1], -d[:, 0]], 1)
        nn /= np.maximum(np.linalg.norm(nn, axis=1, keepdims=True), 1e-9)
        a = np.arange(n + 1) / n * 2 * pi
        C, S = np.cos(a), np.sin(a)
        for i in range(len(d)):
            e = []
            for j, k in ((i - 1, i), (i, i + 1)):
                q = nn[i]
                o = j if k == i else k
                if 0 <= o < len(d) and nn[o] @ nn[i] > cos(rad_(crease)):
                    q = nn[i] + nn[o]
                e.append(q / np.linalg.norm(q))
            v, w = [], []
            for (r, h), q in ((P[i], e[0]), (P[i + 1], e[1])):
                v.append(np.stack([r * C, r * S, np.full(n + 1, h)], 1))
                w.append(np.stack([q[0] * C, q[0] * S, np.full(n + 1, q[1])], 1))
            j = np.arange(n)
            t = np.concatenate([np.stack([j, j + 1, j + n + 1], 1), np.stack([j + 1, j + n + 2, j + n + 1], 1)])
            s.add(np.concatenate(v), t, m, np.concatenate(w), None, M)
        return s

    def tube(s, P, r, m, n=6, M=None):
        P = np.asarray(P, "f8")
        d = np.gradient(P, axis=0)
        d /= np.linalg.norm(d, axis=1, keepdims=True)
        a = np.cross(d, [0.31, 0.17, 0.93])
        a /= np.linalg.norm(a, axis=1, keepdims=True)
        b = np.cross(d, a)
        k = np.arange(n) / n * 2 * pi
        N_ = a[:, None] * np.cos(k)[None, :, None] + b[:, None] * np.sin(k)[None, :, None]
        V = P[:, None] + N_ * r
        i, j = np.meshgrid(np.arange(len(P) - 1), np.arange(n), indexing="ij")
        q = (j + 1) % n
        A, B, C_, D = (i * n + j).ravel(), (i * n + q).ravel(), ((i + 1) * n + q).ravel(), ((i + 1) * n + j).ravel()
        return s.add(V.reshape(-1, 3), np.concatenate([np.stack([A, B, C_], 1), np.stack([A, C_, D], 1)]), m, N_.reshape(-1, 3), None, M)

    def star(s, r, m, M, q=0.42):
        a = np.arange(10) * pi / 5
        R = np.where(np.arange(10) % 2 == 0, r, r * q)
        P = np.stack([R * np.sin(a), R * np.cos(a), np.zeros(10)], 1)
        c = np.array([[0, 0, r * 0.12]])
        for i in range(10):
            s.face([c[0], P[i], P[(i + 1) % 10]], m, M=M)
        return s

    def done(s):
        return dict(V=np.concatenate(s.V), N=np.concatenate(s.N), U=np.concatenate(s.U), T=np.concatenate(s.T), G=np.concatenate(s.G), O=np.concatenate(s.O))


# --------------------------------------------------- рисунки на плоскостях (skia)
AW, AH = 2600, 2600
RECT = dict(gable=(0, 0, 900, 960), wall=(920, 0, 760, 560), roof=(0, 980, 1000, 620), sign=(1700, 0, 860, 420), side=(0, 1620, 2000, 330), num=(1700, 440, 400, 400))


def sheet(name, k, ox, oy, fn, c):
    x, y, w, h = RECT[name]
    c.save()
    c.clipRect(skia.Rect.MakeXYWH(x, y, w, h))
    c.translate(x, y)
    c.scale(k, k)
    c.translate(ox, oy)
    fn(c)
    c.restore()


def window(c, x, y=-136, s=31):
    c.drawPath(rr(x - s - 6, y - 6, 2 * s + 12, 78, 7), pt("ffffff"))
    c.drawPath(rr(x - s, y, 2 * s, 66, 4), pt(sh=lin(x - s, y, x + s, y + 66, ["fff0a0", "ffb648"])))
    c.drawPath(poly([(x - s + 6, y + 26), (x - 6, y + 6), (x - 4, y + 14), (x - s + 6, y + 40)]), pt("ffffff", 0.75))
    c.drawLine(x, y, x, y + 66, pt("ffffff", 1, 6))
    c.drawLine(x - s, y + 32, x + s, y + 32, pt("ffffff", 1, 6))


def siding(c, x0, x1, y0):
    for i in range(int(y0 / -24) + 1):
        c.drawLine(x0, -44 - i * 24, x1, -44 - i * 24, pt("c58f76", 0.55, 2.5))


def gable(c):
    c.drawRect(skia.Rect.MakeLTRB(-200, -400, 200, 40), pt(sh=lin(-150, -300, 150, 0, ["fffaf0", "f6e2c0"])))
    siding(c, -160, 160, -330)
    c.drawPath(rr(-41, -128, 82, 112, 9), pt("ffffff"))
    c.drawPath(rr(-31, -118, 62, 102, 6), pt(sh=lin(-31, 0, 31, 0, ["2fa49a", "1c6f74"])))
    for x in (-21, 3):
        c.drawPath(rr(x, -106, 18, 34, 4), pt("bff3e6"))
        c.drawPath(rr(x, -62, 18, 30, 3), pt("155a62"))
    c.drawCircle(21, -66, 5, pt("ffd23c"))
    window(c, -96)
    window(c, 96)
    c.drawPath(ell(0, -222, 35), pt("ffffff"))
    c.drawPath(ell(0, -222, 28), pt(sh=lin(-28, -250, 28, -194, ["fff0a0", "ffb648"])))
    c.drawLine(0, -250, 0, -194, pt("ffffff", 1, 5))
    c.drawLine(-28, -222, 28, -222, pt("ffffff", 1, 5))


def wall(c):
    c.drawRect(skia.Rect.MakeLTRB(-140, -210, 140, 0), pt(sh=lin(-125, -196, 125, 0, ["fffaf0", "f6e2c0"])))
    siding(c, -140, 140, -200)
    window(c, -58)
    window(c, 58)


def roof(c):
    """Скат: x вдоль конька 0..320, y от конька 0..274."""
    c.drawRect(skia.Rect.MakeWH(330, 290), pt(sh=lin(0, 0, 0, 274, ["ff7350", "dc3a40"])))
    for j in range(10):
        y = 10 + j * 28
        for i in range(13):
            x = i * 27 - (13 if j % 2 else 0)
            c.drawPath(ell(x + 13, y + 6, 13, 13), pt("7d1c36", 0.55, 3.2))
        c.drawLine(0, y - 7, 330, y - 7, pt("ffb090", 0.30, 2))


def sign(c):
    c.drawRect(skia.Rect.MakeLTRB(-150, -80, 150, 80), pt("fff6e6"))
    c.drawPath(rr(-134, -64, 268, 128, 6), pt("d8323c", 1, 7))
    a, b = dict(en=("STOP!", "RESTRICTED AREA"), de=("HALT!", "SPERRGEBIET")).get(os.environ.get("YAZ"), ("СТОЙ!", "ЗАПРЕТНАЯ ЗОНА"))
    text(c, a, 0, -14, 62, RUSSO(), pt("d8323c"))
    text(c, b, 0, 34, 28 * min(1, 14.5 / (len(b) + 0.5)), RUBIK(800), pt("1a2448"))


def side(c):
    """Борт корпуса: 600 на 99. Прозрачный слой поверх краски."""
    for x in (96, 236, 372, 508):
        c.drawLine(x, 4, x, 95, pt("16302f", 0.45, 2))
        c.drawLine(x + 2.4, 4, x + 2.4, 95, pt("eef8c2", 0.35, 1.4))
    for i in range(48):
        c.drawCircle(8 + i * 12.6, 9, 1.9, pt("16302f", 0.55))
        c.drawCircle(8 + i * 12.6, 90, 1.9, pt("16302f", 0.55))
    text(c, "24", 440, 48, 62, RUSSO(), pt("fbfde8"))
    q = rnd(4)
    for _ in range(26):
        x, y = q.uniform(0, 590), q.uniform(14, 84)
        c.drawLine(x, y, x + q.uniform(5, 18), y + q.uniform(-2, 3), pt("eef8c2", 0.35, 1.5))


def num(c):
    c.drawCircle(0, 0, 48, pt("0a1230"))
    c.drawCircle(0, 0, 42, pt(sh=lin(-42, -42, 42, 42, ["9fd8ff", "7a86d8"])))
    text(c, "2", 0, 0, 62, RUSSO(), pt("1a1230"))


def atlas():
    a = np.zeros((AH, AW, 4), "u1")
    s = skia.Surface(a, colorType=skia.kRGBA_8888_ColorType)
    c = s.getCanvas()
    sheet("gable", 2.7, 166, 345, gable, c)
    sheet("wall", 2.7, 140, 205, wall, c)
    sheet("roof", 3.0, 0, 0, roof, c)
    sheet("sign", 2.6, 160, 80, sign, c)
    sheet("side", 3.3, 0, 0, side, c)
    sheet("num", 4.0, 50, 50, num, c)
    s.flushAndSubmit()
    f = a[..., 3:].astype("f4") / 255
    a[..., :3] = np.clip(a[..., :3] / np.maximum(f, 1e-3), 0, 255)
    return a


GT_ = (-19.0, 11.0, 4400 / 27.0)  # левый край, верхний край, точек на единицу


def ground():
    """Земля сверху: две дороги, разметка, лужи, люки, следы гусениц, трава."""
    n = 4400
    a = np.zeros((n, n, 4), "u1")
    s = skia.Surface(a, colorType=skia.kRGBA_8888_ColorType)
    c = s.getCanvas()
    c.scale(GT_[2], -GT_[2])
    c.translate(-GT_[0], -GT_[1])
    c.clear(C("1f3566"))
    q = rnd(11)
    for _ in range(900):  # травинки пучками
        x, y = q.uniform(-19, 8), q.uniform(-16, 11)
        for i in range(4):
            c.drawLine(x + i * 0.05, y, x + i * 0.05 + q.uniform(-0.05, 0.05), y + q.uniform(0.10, 0.22), pt("35589c", 0.8, 0.028))
    for P in (skia.Rect.MakeLTRB(-40, -3.9, 40, 3.9), skia.Rect.MakeLTRB(-9.6, -40, -2.4, 40)):
        c.drawRect(P.makeOutset(0.20, 0.20), pt("6f89c4"))
    for P in (skia.Rect.MakeLTRB(-40, -3.9, 40, 3.9), skia.Rect.MakeLTRB(-9.6, -40, -2.4, 40)):
        c.drawRect(P.makeOutset(0.07, 0.07), pt("0f1a40"))
    for P in (skia.Rect.MakeLTRB(-40, -3.9, 40, 3.9), skia.Rect.MakeLTRB(-9.6, -40, -2.4, 40)):
        c.drawRect(P, pt("263868"))
    for _ in range(140):
        x, y, r = q.uniform(-19, 8), q.uniform(-16, 11), q.uniform(0.2, 0.9)
        if abs(y) < 3.4 or -9.2 < x < -2.8:
            c.drawPath(ell(x, y, r, r * 0.34), pt("35508c" if q.random() < 0.6 else "1b2a56", 0.55))
    for i in range(-12, 14):  # прерывистые полосы
        x = i * 1.9 + 0.3
        if not -10.6 < x < -1.6:
            c.drawPath(rr(x, -0.09, 1.05, 0.18, 0.02), pt("d6e2fa"))
        y = i * 1.9 + 0.3
        if not -5.4 < y < 4.2:
            c.drawPath(rr(-6.09, y, 0.18, 1.05, 0.02), pt("d6e2fa"))
    for x, y in ((-8.2, 1.9), (-11.9, 2.7)):  # люки
        c.drawCircle(x, y, 0.42, pt("0f1a40"))
        c.drawCircle(x, y, 0.36, pt("4a63a0"))
        for i in range(-3, 4):
            c.drawLine(x - 0.3, y + i * 0.09, x + 0.3, y + i * 0.09, pt("16244e", 1, 0.03))
    for yy in (-1.35, 1.35):  # следы гусениц позади танка
        for i in range(70):
            c.drawPath(rr(-2.2 + i * 0.16, yy - 0.3, 0.07, 0.6, 0.01), pt("121d46", 0.75))
    s.flushAndSubmit()
    return a[..., :3].copy()


SK_ = (138.0, 74.0, 30.0)  # левый край в градусах, верх, точек на градус


def sky():
    w, h = 5700, 2460
    a = np.zeros((h, w, 4), "u1")
    s = skia.Surface(a, colorType=skia.kRGBA_8888_ColorType)
    c = s.getCanvas()
    k = SK_[2]
    X, Y = (lambda az: (SK_[0] - az) * k), (lambda el: (SK_[1] - el) * k)
    c.drawRect(skia.Rect.MakeWH(w, h), pt(sh=lin(0, Y(66), 0, Y(0), ["070d2c", "101d50", "1d3a80", "3a66b0", "6fa6d6"], [0, 0.42, 0.72, 0.90, 1])))
    q = rnd(8)
    for _ in range(620):
        el = 3 + 70 * q.random() ** 1.15
        c.drawCircle(q.uniform(0, w), Y(el), q.uniform(1.4, 4.2), pt("dbe9ff", q.uniform(0.35, 1)))
    mx, my = X(103.5), Y(13.5)
    for r, al in ((330, 0.08), (225, 0.13)):
        c.drawCircle(mx, my, r, pt("cfe2ff", al))
    c.drawCircle(mx, my, 134, pt("f4f8ff"))
    with clip(c, ell(mx, my, 134)):
        c.drawCircle(mx + 58, my + 30, 134, pt("b9cdf0"))
        for x, y, r in ((-52, -34, 22), (-20, 38, 16), (-80, 20, 12)):
            c.drawCircle(mx + x, my + y, r, pt("d4e0f6"))
    for az, el, L in ((60, 10, 420), (20, 16, 560), (2, 9, 480), (30, 24, 380), (112, 25, 460), (80, 20, 380), (-14, 14, 420)):  # плоские облака
        x, y = X(az), Y(el)
        for dx, dy, l in ((0, 0, 1), (90, -26, 0.62), (-70, 22, 0.7)):
            c.drawPath(rr(x + dx - L * l / 2, y + dy - 12, L * l, 24, 12), pt("5b86c8", 0.34))
    for n_, hh, col, dy in ((230, (70, 150), "2f5c9c", 6), (190, (90, 190), "1f4480", 22)):  # дальний лес
        for i in range(n_):
            x, t = i * w / n_ + q.uniform(-9, 9), q.uniform(*hh)
            for j in range(4):
                y = Y(0) + dy - t * j * 0.22
                c.drawPath(poly([(x - t * (0.30 - j * 0.055), y), (x, y - t * 0.42), (x + t * (0.30 - j * 0.055), y)]), pt(col))
    c.drawRect(skia.Rect.MakeLTRB(0, Y(0) + 4, w, h), pt("1f4480"))
    s.flushAndSubmit()
    return a[..., :3].copy()


# ------------------------------------------------------------ танк
TZ = 2.27  # высота пушки


def tank_hull():
    g = Geo()
    g.o = 10
    for y0, y1 in ((-1.02, 1.02),):  # низ корпуса: дно мелкими плитками, чтобы камера могла проехать под ним
        P = [(-2.55, 0.42), (-2.95, 0.80), (-2.62, 1.06), (2.86, 1.06), (2.62, 0.42)]
        for i in (0, 1, 3):
            a, b = P[i], P[i + 1]
            g.face([(a[0], y0, a[1]), (b[0], y0, b[1]), (b[0], y1, b[1]), (a[0], y1, a[1])], ARMD)
        xs, ys = np.linspace(-2.55, 2.62, 100), np.linspace(y0, y1, 9)
        for i in range(99):
            for j in range(8):
                g.face([(xs[i], ys[j], 0.42), (xs[i + 1], ys[j], 0.42), (xs[i + 1], ys[j + 1], 0.42), (xs[i], ys[j + 1], 0.42)], ARMD)
        for x in (-1.6, 0.1, 1.7):
            g.box((x, 0, 0.40), (0.62, 0.9, 0.05), STEEL)
        for y in (y0, y1):
            g.face([(x, y, z) for x, z in P], ARMD)
    # верх корпуса: скошенная броня, на бортах рисунок
    A = [(-3.02, -1.62, 1.12), (2.95, -1.62, 1.12), (2.95, 1.62, 1.12), (-3.02, 1.62, 1.12)]
    B = [(-1.98, -1.18, 1.80), (2.42, -1.18, 1.80), (2.42, 1.18, 1.80), (-1.98, 1.18, 1.80)]
    x, y, w, h = RECT["side"]
    f = lambda px, pz: (x + (px + 3.02) / 6 * 1980, y + (1.80 - pz) / 0.68 * 326)
    g.face([A[0], A[1], B[1], B[0]], ARM, [f(p[0], p[2]) for p in (A[0], A[1], B[1], B[0])])
    g.face([A[2], A[3], B[3], B[2]], ARM, [f(-p[0], p[2]) for p in (A[2], A[3], B[3], B[2])])
    g.face([A[1], A[2], B[2], B[1]], ARM)
    g.face([A[3], A[0], B[0], B[3]], ARM)
    g.face(B, ARM)
    # полки над гусеницами и брызговики
    for sy in (-1, 1):
        g.box((0.05, sy * 1.36, 1.09), (6.2, 0.74, 0.06), ARM)
        g.face([(-3.05, sy * 0.99, 1.12), (-3.05, sy * 1.73, 1.12), (-3.34, sy * 1.73, 0.86), (-3.34, sy * 0.99, 0.86)], ARM)
        g.face([(3.15, sy * 0.99, 1.12), (3.15, sy * 1.73, 1.12), (3.36, sy * 1.73, 0.84), (3.36, sy * 0.99, 0.84)], ARM)
        # бочки с топливом, ящик, трос, поручни
        for x in (1.10, 2.28):
            g.lathe([(0, -0.52), (0.25, -0.52), (0.27, -0.50), (0.27, 0.50), (0.25, 0.52), (0, 0.52)], ARMS, T_(x, sy * 1.50, 1.42) @ R_("y", 90), 22)
            for d in (-0.26, 0.26):
                g.lathe([(0.27, -0.03), (0.295, -0.03), (0.295, 0.03), (0.27, 0.03)], STEEL, T_(x + d, sy * 1.50, 1.42) @ R_("y", 90), 22)
        g.box((-1.55, sy * 1.56, 1.27), (0.95, 0.28, 0.28), ARMD, ch=0.03)
        for x in (-1.85, -1.25):
            g.box((x, sy * 1.705, 1.27), (0.07, 0.02, 0.12), STEEL)
        t = np.linspace(0, 1, 26)
        g.tube(np.stack([-0.85 + 1.35 * t, np.full(26, sy * 1.60) - sy * 0.13 * np.sin(t * pi), 1.25 + 0.16 * np.sin(t * pi * 2.0)], 1), 0.034, STEEL)
    # лоб: люк водителя, пулемёт, фара, запасные траки, крюки
    n = un(np.cross(np.subtract(B[0], A[0]), np.subtract(A[3], A[0])))
    n = n if n[0] < 0 else -n
    up = un(np.subtract(B[0], A[0]) * [1, 0, 1])
    F_ = lambda y, k: fr(np.array([-3.02 + 1.04 * k, y, 1.12 + 0.68 * k]) , np.array([0, 1.0, 0]), up, n)
    g.box((0, 0, 0.03), (0.72, 0.62, 0.07), ARM, F_(-0.45, 0.55), 0.025)
    for y in (-0.62, -0.30):
        g.box((0, 0.24, 0.10), (0.17, 0.12, 0.10), ARMD, F_(y, 0.60), 0.02)
        g.box((0, 0.17, 0.10), (0.12, 0.03, 0.06), WIN, F_(y, 0.60))
    g.lathe([(0.24, 0.0), (0.22, 0.10), (0.13, 0.17), (0, 0.18)], ARMS, F_(0.52, 0.52), 22)
    g.lathe([(0.045, 0.1), (0.045, 0.52), (0.06, 0.52), (0.06, 0.60), (0.028, 0.60)], STEEL, F_(0.52, 0.52) @ R_("x", -28), 12)
    for i in range(3):
        g.box((0, 0, 0.05), (0.30, 0.20, 0.08), STEEL, F_(-0.10 + i * 0.36, 0.14), 0.02)
    for y in (-0.85, 0.85):
        g.box((0, 0, 0.05), (0.14, 0.22, 0.10), STEEL, F_(y, 0.12), 0.02)
    for y in (-1.18, 1.18):
        g.lathe([(0, 0), (0.12, 0.02), (0.15, 0.10), (0.15, 0.20), (0.125, 0.20)], STEEL, T_(-2.86, y, 1.36) @ R_("y", -90), 20)
        g.lathe([(0.128, 0.185), (0, 0.185)], LAMPM, T_(-2.86, y, 1.36) @ R_("y", -90), 20)
    # корма: решётки, выхлоп
    for i in range(6):
        g.box((1.35 + i * 0.17, 0, 1.82), (0.09, 1.5, 0.05), STEEL)
    for y in (-0.6, 0.6):
        g.lathe([(0.11, 0), (0.11, 0.42), (0.085, 0.42), (0.085, 0.05)], STEEL, T_(2.72, y, 1.42) @ R_("y", 62), 14)
    return g.done()


def turret():
    """Башня. Поворот вокруг (0.1, 0)."""
    g = Geo()
    g.o = 11
    half = [(-1.52, 0.42), (-1.12, 0.90), (-0.20, 1.12), (0.80, 1.08), (1.50, 0.74), (1.72, 0.30)]
    ring = [(x, y) for x, y in half] + [(x, -y) for x, y in half[::-1]]
    lv = lambda z, k, dx: [(0.1 + (x - 0.1) * k + dx, y * k, z) for x, y in ring]
    R = [lv(1.80, 0.93, 0), lv(2.02, 1.0, 0), lv(2.60, 0.80, 0.08), lv(2.75, 0.64, 0.12)]
    g.loft(R[0], R[1], ARM)
    g.loft(R[1], R[2], ARM)
    g.loft(R[2], R[3], ARM, b=True)
    g.lathe([(1.05, 1.74), (1.05, 1.84)], STEEL, T_(0.1, 0, 0), 40)
    for sy in (-1, 1):  # звезда и поручень на борту
        a, b, c, d = [np.array(p) for p in ((-0.20, sy * 1.12, 2.02), (0.80, sy * 1.08, 2.02), (0.1 + 0.70 * 0.8 + 0.08, sy * 1.08 * 0.8, 2.60), (0.1 - 0.30 * 0.8 + 0.08, sy * 1.12 * 0.8, 2.60))]
        x = un(b - a)
        n = un(np.cross(b - a, d - a))
        n = n if n[1] * sy > 0 else -n
        g.star(0.27, STAR, fr((a + b + c + d) / 4 + n * 0.012, x, np.cross(n, x), n))
        t = np.array([(-1.0, 0.86, 2.36), (-0.95, 1.02, 2.40), (-0.35, 1.15, 2.42), (-0.30, 0.98, 2.40)])
        g.tube(t * [1, sy, 1], 0.026, STEEL)
        t = np.array([(1.02, 0.86, 2.36), (1.06, 1.02, 2.38), (1.44, 0.80, 2.38), (1.42, 0.62, 2.36)])
        g.tube(t * [1, sy, 1], 0.026, STEEL)
    # командирская башенка с люком и смотровыми щелями
    M = T_(0.62, -0.30, 2.74)
    g.lathe([(0.42, 0), (0.42, 0.22), (0.38, 0.26), (0, 0.26)], ARMS, M, 32)
    for i in range(7):
        g.box((0.42, 0, 0.12), (0.06, 0.16, 0.08), WIN if i in (3, 4) else BORE, M @ R_("z", i * 51.4))
    g.lathe([(0.34, 0.26), (0.34, 0.31), (0.30, 0.33), (0, 0.33)], ARMD, M, 28)
    g.box((0, 0, 0.36), (0.26, 0.05, 0.05), STEEL, M)
    g.box((0.30, 0.46, 2.79), (0.62, 0.52, 0.07), ARMD, ch=0.02)
    g.lathe([(0.10, 0), (0.10, 0.10), (0.14, 0.12), (0.14, 0.17), (0, 0.19)], STEEL, T_(-0.35, 0.30, 2.74), 16)
    g.tube([(1.10, 0.42, 2.70), (1.14, 0.42, 3.30), (1.24, 0.42, 3.95), (1.40, 0.42, 4.55)], 0.018, STEEL, 5)
    g.lathe([(0.05, 0), (0.05, 0.16), (0.02, 0.18)], STEEL, T_(1.10, 0.42, 2.66), 10)
    return g.done()


def gun():
    """Пушка вдоль +z от цапф; ставится матрицей."""
    g = Geo()
    g.o = 12
    g.lathe([(0, -0.10), (0.36, -0.10), (0.40, 0.06), (0.38, 0.26), (0.26, 0.40), (0.23, 0.46)], ARMS, None, 32)
    g.o = 13
    g.lathe([(0.205, 0.40), (0.200, 1.22), (0.165, 1.26), (0.155, 2.10)], ARMS, None, 32)
    g.lathe([(0.155, 2.04), (0.215, 2.14), (0.215, 2.62), (0.155, 2.72)], ARMS, None, 32)
    g.lathe([(0.155, 2.70), (0.140, 3.52)], ARMS, None, 32)
    g.lathe([(0.225, 0.74), (0.225, 0.84)], STEEL, None, 32)
    g.o = 14
    g.lathe([(0.140, 3.48), (0.25, 3.53), (0.285, 3.60), (0.285, 3.76), (0.25, 3.79), (0.19, 3.80), (0.19, 3.92), (0.25, 3.93), (0.285, 3.96), (0.285, 4.12), (0.25, 4.18), (0.165, 4.19)], ARMS, None, 36, 24)
    g.o = 15
    g.lathe([(0.165, 4.19), (0.150, 4.10), (0.150, 3.6), (0, 3.6)], BORE, None, 32)
    for i in range(4):
        g.box((0.19, 0, 3.86), (0.12, 0.16, 0.13), BORE, R_("z", i * 90 + 45))
    return g.done()


def wheel():
    """Каток, ось вдоль y, лицо в −y."""
    g = Geo()
    g.o = 16
    M = R_("x", 90)
    g.lathe([(0.30, -0.17), (0.40, -0.17), (0.42, -0.15), (0.42, 0.15), (0.40, 0.17), (0.31, 0.17)], TIRE, M, 30)
    g.lathe([(0.31, 0.17), (0.31, 0.06), (0.17, 0.10), (0.14, 0.12)], DISC, M, 30)
    g.lathe([(0.14, 0.10), (0.14, 0.20), (0.11, 0.23), (0, 0.23)], DISC, M, 18)
    for i in range(5):
        a = i * 1.2566
        g.lathe([(0.036, 0.04), (0.036, 0.115), (0, 0.115)], BORE, M @ T_(0.225 * cos(a), 0.225 * sin(a), 0), 8)
        g.lathe([(0.016, 0.2), (0.016, 0.25), (0, 0.25)], STEEL, M @ T_(0.08 * cos(a), 0.08 * sin(a), 0), 6)
    return g.done()


def link():
    """Трак: x вдоль ленты, z наружу."""
    g = Geo()
    g.o = 17
    g.box((0, 0, 0), (0.232, 0.60, 0.07), STEEL)
    for y in (-0.19, 0.19):
        g.box((0, y, 0.05), (0.09, 0.17, 0.05), STEEL)
    g.box((0, 0, -0.08), (0.07, 0.07, 0.12), STEEL)
    g.lathe([(0.03, -0.31), (0.03, 0.31), (0, 0.31)], BORE, T_(0.128, 0, 0) @ R_("x", 90), 6)
    return g.done()


BA, BR, BZ, NL = 2.22, 0.50, 0.55, 46
BL = 4 * BA + 2 * pi * BR


def belt(roll):
    """Матрицы траков одной гусеницы: ленту сдвинули на roll."""
    out = []
    for i in range(NL):
        s = (i * BL / NL + roll) % BL
        if s < 2 * BA:
            p, o, d = (BA - s, BZ - BR), (0, -1), (-1, 0)
        elif s < 2 * BA + pi * BR:
            t = (s - 2 * BA) / BR
            p, o, d = (-BA - BR * sin(t), BZ - BR * cos(t)), (-sin(t), -cos(t)), (-cos(t), sin(t))
        elif s < 4 * BA + pi * BR:
            q = s - 2 * BA - pi * BR
            sag = 0.0
            p, o, d = (-BA + q, BZ + BR + sag), (0, 1), (1, 0)
        else:
            t = (s - 4 * BA - pi * BR) / BR
            p, o, d = (BA + BR * sin(t), BZ + BR * cos(t)), (sin(t), cos(t)), (cos(t), -sin(t))
        out.append(fr((p[0], 0, p[1]), (d[0], 0, d[1]), (0, 1.0, 0), (o[0], 0, o[1])))
    return np.array(out)


# ------------------------------------------------------------ домик
def house3():
    """Низ в нуле, конёк вдоль y, фасад в −y."""
    g = Geo()
    g.o = 20
    g.box((0, 0, 0.09), (4.24, 3.6, 0.20), GRASS, ch=0.05)
    X, Y, z0, z1, z2 = 1.5, 1.25, 0.19, 1.96, 3.22
    x, y, w, h = RECT["gable"]
    f = lambda a, b: (x + (a * 100 + 166) * 2.7, y + (345 - b * 100) * 2.7)
    P = [(-X, z0), (-X, z1), (0, z2), (X, z1), (X, z0)]
    for sy in (-1, 1):
        g.face([(a, sy * Y, b) for a, b in P], WALLM, [f(a, b) for a, b in P])
    x, y, w, h = RECT["wall"]
    for sx in (-1, 1):
        Q = [(-Y, z0), (Y, z0), (Y, z1), (-Y, z1)]
        g.face([(sx * X, a, b) for a, b in Q], WALLM, [(x + (a * 100 + 140) * 2.7, y + (205 - b * 100) * 2.7) for a, b in Q])
    # крыша: два ската с толщиной и черепицей
    x, y, w, h = RECT["roof"]
    for sx in (-1, 1):
        a, b, c, d = (0, 3.56), (sx * 2.10, 1.80), (sx * 1.90, 1.52), (0, 3.12)
        V = 1.62
        uv = lambda v, k: (x + (v + V) / (2 * V) * 318 * 3, y + k * 270 * 3)
        g.o = 21 if sx < 0 else 22
        g.face([(a[0], -V, a[1]), (b[0], -V, b[1]), (b[0], V, b[1]), (a[0], V, a[1])], ROOFM, [uv(-V, 0), uv(-V, 1), uv(V, 1), uv(V, 0)])
        g.face([(b[0], -V, b[1]), (c[0], -V, c[1]), (c[0], V, c[1]), (b[0], V, b[1])], ROOFM)
        g.face([(c[0], -V, c[1]), (d[0], -V, d[1]), (d[0], V, d[1]), (c[0], V, c[1])], ROOFM)
        for v in (-V, V):
            g.face([(p[0], v, p[1]) for p in (a, b, c, d)], ROOFM)
    g.box((0, 0, 3.58), (0.26, 3.30, 0.12), ROOFM, ch=0.03)
    g.o = 23
    g.box((0.95, 0.45, 3.25), (0.52, 0.52, 1.10), BRICK)
    g.box((0.95, 0.45, 3.84), (0.68, 0.68, 0.16), BRICK, ch=0.03)
    for i in range(4):
        g.box((0.95, 0.45, 2.96 + i * 0.22), (0.535, 0.535, 0.02), ROOFM)
    # крыльцо, козырёк, фонарь, ящики с цветами
    g.o = 24
    for sy in (-1, 1):
        g.box((0, sy * 1.42, 0.24), (0.98, 0.34, 0.10), TRIM)
        g.box((0, sy * 1.36, 1.55), (1.02, 0.40, 0.08), ROOFM)
        g.lathe([(0, 0), (0.07, 0.03), (0.07, 0.10), (0, 0.13)], RED, T_(0, sy * 1.40, 1.62), 12)
        for sx in (-1, 1):
            g.box((sx * 0.96, sy * 1.34, 0.66), (0.84, 0.20, 0.17), BRICK)
            for i in range(5):
                q = (sx * 0.96 - 0.32 + i * 0.16, sy * 1.35, 0.78)
                g.lathe([(0, -0.09), (0.065, -0.06), (0.09, 0), (0.065, 0.06), (0, 0.09)], LEAF, T_(*q), 9, 80)
                g.lathe([(0, -0.05), (0.05, 0), (0, 0.05)], PINK if i % 2 else TRIM, T_(q[0], q[1] + sy * 0.03, 0.86), 8, 80)
    for sx in (-1, 1):
        for v in (-0.58, 0.58):
            g.box((sx * 1.58, v, 0.66), (0.18, 0.80, 0.15), BRICK)
            for i in range(4):
                g.lathe([(0, -0.09), (0.065, -0.06), (0.09, 0), (0.065, 0.06), (0, 0.09)], LEAF, T_(sx * 1.59, v - 0.27 + i * 0.18, 0.78), 9, 80)
    return g.done()


# ------------------------------------------------------------ местность
def coil(P, Q, n, r=0.30):
    t = np.arange(n * 11 + 1) / 11
    k = (t / n)[:, None]
    P, Q = np.array(P, "f8"), np.array(Q, "f8")
    d = un(Q - P)
    a = np.cross(d, [0, 0, 1.0])
    p = 2 * pi * t
    return P + (Q - P) * k + a * (r * np.cos(p))[:, None] + np.array([0, 0, 1.0]) * (r * np.sin(p))[:, None]


def fence(g, P, Q, H_=2.35):
    P, Q = np.array(P, "f8"), np.array(Q, "f8")
    L = np.linalg.norm(Q - P)
    n = int(round(L / 2.5))
    x = (Q - P) / L
    w = L / n
    M0 = fr((*P, 0), (*x, 0), (-x[1], x[0], 0), (0, 0, 1))
    for i in range(n):
        M = M0 @ T_(i * w, 0, 0)
        g.o = 30 + i % 2
        g.box((w / 2, 0, H_ / 2), (w - 0.12, 0.16, H_), CON, M)
        nx, nz, b = 4, 3, 0.16
        cw, ch = (w - 0.12 - 2 * b) / nx, (H_ - 2 * b) / nz
        for sy in (-1, 1):
            for a in range(nx):
                for c in range(nz):
                    u, v = 0.06 + b + a * cw, b + c * ch
                    q = [(u, sy * 0.082, v + ch / 2), (u + cw / 2, sy * 0.082, v + ch), (u + cw, sy * 0.082, v + ch / 2), (u + cw / 2, sy * 0.082, v)]
                    o = (u + cw / 2, sy * 0.24, v + ch / 2)
                    for k in range(4):
                        g.face([q[k], q[(k + 1) % 4], o], CON, M=M)
        g.o = 32
        g.box((0, 0, H_ / 2 + 0.04), (0.20, 0.30, H_ + 0.08), CON, M)
        g.tube([(0, 0, H_), (0, 0, H_ + 0.36), (0, -0.22, H_ + 0.62)], 0.035, STEEL, 5, M)
    g.o = 33
    g.add(*wire(M0, L, H_))


def wire(M0, L, H_):
    h = Geo()
    h.tube(coil((0, 0, H_ + 0.34), (L, 0, H_ + 0.34), int(L / 0.36)), 0.016, WIRE, 3)
    for y, z in ((0, H_ + 0.2), (-0.12, H_ + 0.5)):
        h.tube([(0, y, z), (L / 2, y, z), (L, y, z)], 0.013, WIRE, 3)
    d = h.done()
    return d["V"] @ M0[:3, :3].T + M0[:3, 3], d["T"], d["G"], d["N"] @ M0[:3, :3].T


def world():
    g = Geo()
    fence(g, (-27, 9.0), (15, 9.0))
    fence(g, (15, 9.0), (15, -21))
    # ели за забором
    q = rnd(3)
    g.o = 34
    P = [(x + q.uniform(-0.8, 0.8), q.uniform(11.5, 15)) for x in np.arange(-26, 22, 2.0)] + [(q.uniform(17.5, 21), y + q.uniform(-0.8, 0.8)) for y in np.arange(-20, 11, 2.0)]
    for x, y in P:
        h, a = q.uniform(4.2, 7.0), q.uniform(0, 90)
        g.lathe([(0.16, 0), (0.12, h * 0.4)], TOWER, T_(x, y, 0), 6)
        for j in range(4):
            r, z = h * (0.27 - j * 0.052), h * (0.12 + j * 0.205)
            k = 9
            A = [(r * cos(i * 2 * pi / k), r * sin(i * 2 * pi / k), z + (0.06 * h if i % 2 else 0)) for i in range(k)]
            for i in range(k):
                g.face([A[i], A[(i + 1) % k], (0, 0, z + h * 0.34)], FIR, M=T_(x, y, 0) @ R_("z", a))
    # вышка
    g.o = 35
    M = T_(*TOW, 0)
    top = 5.0
    c = [(-1, -1), (1, -1), (1, 1), (-1, 1)]
    leg = lambda z: 1.35 - 0.10 * z
    for a, b in c:
        for i in range(1):
            p, r = (a * leg(0), b * leg(0), 0), (a * leg(top), b * leg(top), top)
            g.loft([(p[0] + u * 0.11, p[1] + v * 0.11, 0) for u, v in c], [(r[0] + u * 0.10, r[1] + v * 0.10, top) for u, v in c], TOWER, M=M)
    for i in range(3):
        z0, z1 = 0.2 + i * 1.6, 0.2 + (i + 1) * 1.6
        for k in range(4):
            (a, b), (d, e) = c[k], c[(k + 1) % 4]
            u, v = leg(z0), leg(z1)
            for p, r in (((a * u, b * u, z0), (d * v, e * v, z1)), ((d * u, e * u, z0), (a * v, b * v, z1)), ((a * v, b * v, z1), (d * v, e * v, z1))):
                g.tube([p, r], 0.055, TOWER, 5, M)
    g.box((0, 0, top + 0.08), (3.1, 3.1, 0.16), TOWER, M)
    for sx, sy, lx, ly in ((0, -1, 2.9, 0.10), (0, 1, 2.9, 0.10), (-1, 0, 0.10, 2.9), (1, 0, 0.10, 2.9)):
        g.box((sx * 1.45, sy * 1.45, top + 0.62), (lx, ly, 0.92), ROOFB, M)
        for i in range(-3, 4):
            g.box((sx * 1.47 + (i * 0.44 if sx == 0 else 0), sy * 1.47 + (i * 0.44 if sy == 0 else 0), top + 0.62), (0.05 if sx == 0 else 0.13, 0.05 if sy == 0 else 0.13, 0.90), TOWER, M)
        g.box((sx * 1.05, sy * 1.05, top + 1.55), (lx * 0.72, ly * 0.72, 0.95), WIN, M)
    for a, b in c:
        g.box((a * 1.32, b * 1.32, top + 1.5), (0.14, 0.14, 1.9), TOWER, M)
    e = 2.0
    g.loft([(a * e, b * e, top + 2.35) for a, b in c], [(a * 0.35, b * 0.35, top + 3.25) for a, b in c], ROOFB, True, True, M)
    g.box((0, 0, top + 3.45), (0.08, 0.08, 0.5), STEEL, M)
    # казарма за танком
    g.o = 36
    g.box((11.6, -4.6, 1.5), (2.8, 9.0, 3.0), TOWER)
    g.loft([(9.9, -9.4, 3.0), (13.3, -9.4, 3.0), (13.3, 0.2, 3.0), (9.9, 0.2, 3.0)], [(11.5, -9.2, 4.3), (11.7, -9.2, 4.3), (11.7, 0.0, 4.3), (11.5, 0.0, 4.3)], ROOFB, True, True)
    for i in range(6):
        y = -8.4 + i * 1.5
        g.box((10.19, y, 1.65), (0.06, 0.98, 1.16), ROOFB)
        g.box((10.16, y, 1.65), (0.06, 0.80, 0.98), WIN)
        g.box((10.13, y, 1.65), (0.05, 0.06, 0.98), ROOFB)
        g.box((10.13, y, 1.70), (0.05, 0.80, 0.06), ROOFB)
    g.star(0.62, STAR, fr((10.1, -4.6, 3.75), (0, -1, 0), (0.30, 0, 0.95), (-1, 0, 0.2)))
    # противотанковые ежи
    for x, y, a, k in ((-11.6, -8.6, 20, 1.0), (-13.0, 5.6, 70, 1.1), (3.6, -7.2, 40, 1.0), (-0.2, 6.2, 10, 1.0)):
        for i, (rx, rz) in enumerate(((52, 0), (52, 120), (52, 240))):
            M = T_(x, y, 0.78 * k) @ R_("z", a + rz) @ R_("x", rx) @ S_(k)
            g.o = 37 + i
            for d in (-0.13, 0.13):
                g.box((d, 0, 0), (0.05, 0.30, 2.3), STEEL, M)
            g.box((0, 0, 0), (0.26, 0.05, 2.3), STEEL, M)
    # знак на столбе
    g.o = 40
    x, y, w, h = RECT["sign"]
    uv = [(x + 8, y + h - 6), (x + w - 34, y + h - 6), (x + w - 34, y + 6), (x + 8, y + 6)]
    for (px, py), a in (((-10.6, 5.2), 0),):
        M = T_(px, py, 0) @ R_("z", a)
        for u in (-0.9, 0.9):
            g.box((u, 0.06, 1.2), (0.12, 0.10, 2.4), STEEL, M)
        g.box((0, 0, 1.95), (2.90, 0.07, 1.50), TRIM, M, 0.02)
        g.face([(-1.4, -0.045, 1.25), (1.4, -0.045, 1.25), (1.4, -0.045, 2.65), (-1.4, -0.045, 2.65)], SIGN, uv, M)
    # шлагбаум
    g.o = 41
    M = T_(-10.5, 4.4, 0)
    g.box((0, 0, 0.62), (0.42, 0.42, 1.24), YEL, M, 0.05)
    B_ = M @ T_(0, 0, 1.16) @ R_("x", 12)
    for i in range(11):
        g.box((-0.27, 0, 0.3 + i * 0.52), (0.14, 0.17, 0.52), RED if i % 2 else WHITE, B_)
    g.box((-0.27, 0, -0.45), (0.24, 0.42, 0.62), YEL, B_, 0.04)
    return g.done()


TOW = (5.6, 6.2)
LAMP0 = np.array([TOW[0] - 1.75, TOW[1] - 1.5, 6.35])


def lamp3():
    """Прожектор: светит вдоль +z."""
    g = Geo()
    g.o = 42
    g.lathe([(0, -0.55), (0.30, -0.50), (0.44, -0.25), (0.50, 0.12), (0.50, 0.30), (0.45, 0.30)], ROOFB, None, 28)
    g.lathe([(0.46, 0.24), (0, 0.24)], LAMPM, None, 28)
    g.lathe([(0.52, 0.16), (0.52, 0.24)], STEEL, None, 28)
    return g.done()


# ------------------------------------------------------------ рука
def hand3():
    """Сетка кисти с рукавом в осях домика; второй набор точек — пальцы разжаты."""
    import hands as Hn
    from toon import Mesh

    out = []
    for n in ("house", "house-relax-3"):
        m, _, _ = Hn.base(n)
        Hn.sleeve(m, 10, Hn.NAVY, Hn.WHITE, L=0.66)
        out.append(m.done())
    v, n, t, g = out[0]
    inv = np.linalg.inv(Hn.HOLD)
    ax = np.diag([-1.0, -1.0, 1.0])  # палец справа, как в рисованной версии
    f = lambda p: (p @ inv[:3, :3].T + inv[:3, 3]) @ ax
    G = np.select([g == 0, g < 6, g == 10], [SKINM, NAILM, CUFF], SUIT)
    O = np.select([g == 0, g < 6, g == 10], [50, 51, 52], 53)
    r = lambda q: q @ inv[:3, :3].T @ ax
    return dict(V=f(v), N=r(n), V2=f(out[1][0]), N2=r(out[1][1]), U=np.full((len(v), 2), -1.0), T=t, G=G, O=O)


def scene():
    """Всё неподвижное и заготовки подвижного."""
    s = dict(MT=np.array(MATS, "f4"), FL=np.array(FLG, "f4"), TX=atlas(), GT=ground(), gt=np.array(GT_), SK=sky(), sk=np.array(SK_), fog=np.array([74, 116, 184, 13.0, 62.0]))
    P = dict(world=world(), hull=tank_hull(), turret=turret(), gun=gun(), house=house3(), lamp=lamp3(), hand=hand3())
    w, l = wheel(), link()
    P["wheel"], P["link"] = w, l
    return s, P

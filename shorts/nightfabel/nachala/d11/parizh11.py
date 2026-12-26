"""Кабинет босса в Париже: белые панели с золотом, высокое окно с балконом, тонкий стол на гнутых ножках, под ним видны ноги.
Единица — метр. Босс сидит в нуле лицом в −y, окно за ним при y = 1,5."""
from forma import *
import stol11 as S11, gorod7
from stol11 import LAT, CHER, STAL, FARF, KOFE
import nogi11 as NG

DZ, DY0, DY1, DW = 0.76, -0.42, -1.06, 1.66
BELP = mat2("f0e6e4", "c4bcd0", "645f92", "26244c", "fff6ea", "a49cc8", hard=0, hiw=0.5, line=0.35)
STEN = mat2("a4b0d4", "7480b0", "343868", "16183c", "ffe8d8", "7c84bc", hard=0, hiw=0.25, line=0.25)
ZOLO = mat2("ffdc90", "dca04c", "74462a", "2c1810", "fff8d4", "c88454", hard=0, hiw=1.0, line=0.35, ref=0.20)
BARH = mat2("4c70bc", "2c4a8c", "101c48", "080c26", "c0d8ff", "34508c", hard=0, hiw=0.5, line=0.35)
SHTOR = mat2("3c5cac", "20387c", "0c143c", "060a22", "b0c8ff", "2c4080", hard=0, hiw=0.4, line=0.3)
TYUL = mat2("f4ecf4", "ccc4e0", "7c78b0", "34305c", "ffffff", "b4acdc", hard=0, hiw=0.3, line=0.15)
KOV = mat2("0c0e1c", "070812", "030308", "020204", "8088b0", "20243c", hard=0, hiw=0.6, line=0.3)
PARK = mat2("f4e8e0", "cbb8bc", "66507c", "281c40", "ffffff", "a08cb0", tex=1, hard=0, hiw=0.3, line=0.1, ref=0.10)
LISTZ = [mat2(a, b, d, "06161a", "d8ffd0", e, hard=0, hiw=0.4, line=0.3) for a, b, d, e in (("4c9460", "2c6448", "102c30", "3c7c70"), ("3c8054", "22543c", "0c2428", "306c60"))]
CVET = [mat2(a, b, d, "20060e", "ffd0c8", e, hard=0, hiw=0.4, line=0.3) for a, b, d, e in (("f0485c", "b8243c", "5c1028", "a83c5c"), ("ff7c8c", "d04860", "701c38", "c0587c"))]
BRYU = mat2("8c2c44", "5c1a30", "240a1a", "0e050c", "ffa89c", "64203c", hard=0, hiw=0.35, line=0.35)
LACKK = mat2("2c2430", "15101a", "070509", "030204", "ffd8b8", "342c48", hard=0, hiw=0.9, line=0.4, ref=0.10)
MRAM = mat2("ffffff", "d8d4e4", "7c78a8", "2c2a54", "ffffff", "b0a8d0", hard=0, tex=1, hiw=0.7, line=0.35, ref=0.06)
BUM = mat2("fffaf0", "e6dccc", "7c76a0", "383660", "ffffff", "aca0b8", tex=1, hiw=0, line=0.3, hard=0)
TABL = mat2("ffffff", "dcd4e0", "7a74a4", "20204c", "ffffff", "a8a0cc", tex=1, hiw=0.5, line=0.3, hard=0)
KRUA = mat2("e8a454", "b46c2c", "5c2c18", "28120c", "ffe4a8", "a8643c", hard=0, hiw=0.6, line=0.4)
SVEC = lum("ffe2a8", 1.0)
HRUS = mat2("e8f0ff", "a8b8e8", "4c5ca0", "202a5c", "ffffff", "90a0e0", hard=0, hiw=1.0, line=0.25, ref=0.25)
_K = {}


def volu(g, c, r, s=1, a0=0.0, n=1.6, m=KOV, w=0.007, M=None):
    """Завиток кованой решётки в плоскости xz."""
    a = np.linspace(0, 2 * pi * n, 26)
    g.tube([(c[0] + s * r * (1 - 0.80 * u / a[-1]) * cos(u + a0), c[1], c[2] + r * (1 - 0.80 * u / a[-1]) * sin(u + a0)) for u in a], w, m, 7, M)


def komnata(tx):
    g = Geo()
    # пол рисует площадка (паркет), сверху ковёр
    g.face([(-1.35, -1.75, 0.008), (1.35, -1.75, 0.008), (1.35, 0.75, 0.008), (-1.35, 0.75, 0.008)], mat2("ffffff", "d4c8d8", "6c6094", "2a2450", "ffffff", "a498c4", tex=1, hard=0, hiw=0, line=0.2), tx.full("ковёр"))
    for i in range(-2, 2):
        for j in range(-3, 2):
            x, y = i * PER, j * PER + 0.2
            g.face([(x, y, 0.002), (x + PER, y, 0.002), (x + PER, y + PER, 0.002), (x, y + PER, 0.002)], PARK, tx.full("паркет"))
    # стены по бокам окна
    for s in (-1, 1):
        g.box((s * 2.05, 1.62, 1.9), (1.9, 0.12, 3.8), STEN)
        for z0, z1 in ((0.16, 0.82), (1.00, 3.02)):  # филёнки с золотой рамкой
            for a, b, c, d in ((1.30, 1.94, z0, z0), (1.30, 1.94, z1, z1), (1.30, 1.30, z0, z1), (1.94, 1.94, z0, z1)):
                rbox(g, (s * (a + b) / 2, 1.545, (c + d) / 2), (abs(b - a) + 0.026, 0.030, abs(d - c) + 0.026), 0.009, ZOLO, n=2)
            rbox(g, (s * 1.62, 1.556, (z0 + z1) / 2), (0.52, 0.02, z1 - z0 - 0.12), 0.008, BELP, n=2)
        # канделябр на панели
        g.lathe([(0.0, 0), (0.05, 0.004), (0.055, 0.02), (0.02, 0.03), (0, 0.032)], ZOLO, T_(s * 1.62, 1.545, 1.86) @ R_("x", 90), 20)
        for e in (-1, 0, 1):
            P = S11.desk3([(s * 1.62, 1.51, 1.84), (s * 1.62 + e * 0.07, 1.44, 1.80), (s * 1.62 + e * 0.13, 1.42, 1.88 + 0.03 * (e == 0))], 6)
            g.tube([tuple(p) for p in P], 0.009, ZOLO, 8)
            x, y, z = P[-1]
            g.lathe([(0.012, 0), (0.026, 0.012), (0.024, 0.018), (0.010, 0.020), (0.010, 0.085), (0, 0.086)], BELP, T_(x, y, z), 14)
            g.lathe([(0, 0), (0.010, 0.012), (0.007, 0.030), (0, 0.044)], SVEC, T_(x, y, z + 0.085), 10)
    g.box((0, 1.62, 3.55), (2.4, 0.12, 0.62), STEN)
    for z, h, d in ((3.36, 0.05, 0.10), (3.44, 0.03, 0.14)):
        rbox(g, (0, 1.58, z), (6.0, d, h), 0.010, ZOLO if d > 0.12 else BELP, n=2)
    for i in range(-14, 15):  # зубчики карниза
        rbox(g, (i * 0.14, 1.50, 3.50), (0.07, 0.10, 0.06), 0.01, BELP, n=1)
    rbox(g, (0, 1.45, 3.60), (6.0, 0.30, 0.10), 0.02, BELP, n=2)
    quad(g, (-3, 1.6, 3.66), (1, 0, 0), (0, -1, 0), 6, 5, BELP)
    # окно-дверь: коробка, фрамуга, створки распахнуты внутрь
    for s in (-1, 1):
        rbox(g, (s * 1.08, 1.56, 1.62), (0.10, 0.18, 3.24), 0.02, BELP, n=2)
        g.box((s * 1.035, 1.46, 1.62), (0.012, 0.012, 3.16), ZOLO)
        M = T_(s * 1.02, 1.46, 0) @ R_("z", s * -74)
        for x, w in ((0.03, 0.06), (0.47, 0.06)):
            rbox(g, (-s * x, 0, 1.28), (w, 0.045, 2.50), 0.010, BELP, M, n=2)
        for z in (0.06, 0.62, 1.10, 1.58, 2.06, 2.52):
            rbox(g, (-s * 0.25, 0, z), (0.44, 0.040, 0.10 if z in (0.06, 2.52) else 0.030), 0.008, BELP, M, n=2)
        rbox(g, (-s * 0.25, 0, 0.34), (0.40, 0.022, 0.46), 0.008, BELP, M, n=2)
        g.lathe([(0.008, 0), (0.008, 0.04), (0.020, 0.05), (0.018, 0.066), (0, 0.07)], ZOLO, M @ T_(-s * 0.46, -0.02, 1.15) @ R_("x", 90), 14)
    rbox(g, (0, 1.56, 2.62), (2.16, 0.10, 0.09), 0.02, BELP, n=2)
    for x in (-0.54, 0, 0.54):
        rbox(g, (x, 1.56, 2.93), (0.040, 0.06, 0.56), 0.008, BELP, n=1)
    # балкон: кованая решётка с завитками, ящики с геранью
    y = 2.05
    g.box((0, 1.85, -0.03), (2.6, 0.5, 0.06), BELP)
    for z, r in ((0.96, 0.018), (0.86, 0.008), (0.12, 0.010)):
        g.tube([(-1.3, y, z), (1.3, y, z)], r, KOV, 10)
    for i in range(-7, 8):
        x = i * 0.18
        g.tube([(x, y, 0.12), (x, y, 0.86)], 0.007, KOV, 7)
        if i % 2 == 0:
            volu(g, (x + 0.045, y, 0.66), 0.045, 1, 0, 1.4), volu(g, (x - 0.045, y, 0.66), 0.045, -1, 0, 1.4)
            volu(g, (x + 0.045, y, 0.34), 0.045, 1, pi, -1.4), volu(g, (x - 0.045, y, 0.34), 0.045, -1, pi, -1.4)
            g.lathe([(0, -0.022), (0.016, 0), (0, 0.022)], ZOLO, T_(x, y, 0.50), 10)
    q = rnd(12)
    for s in (-1, 1):
        rbox(g, (s * 0.74, y - 0.09, 0.90), (0.56, 0.13, 0.12), 0.015, SHTOR, n=2)
        for i in range(70):
            x, yy, z = s * 0.74 + q.uniform(-0.27, 0.27), y - 0.09 + q.uniform(-0.07, 0.07), 0.98 + q.uniform(-0.05, 0.14)
            if i % 3:
                r = q.uniform(0.018, 0.034)
                g.lathe([(0, -0.10 * r), (r, 0), (0.7 * r, 0.22 * r), (0, 0.10 * r)], LISTZ[i % 2], T_(x, yy, z) @ R_("x", q.uniform(20, 90)) @ R_("y", q.uniform(-50, 50)), 7)
            else:
                for _ in range(6):
                    p = q.normal(0, 0.013, 3)
                    g.lathe([(0, -0.011), (0.010, -0.004), (0.010, 0.004), (0, 0.011)], CVET[int(q.integers(2))], T_(x + p[0], yy + p[1], z + 0.05 + p[2]), 6)
    # шторы: синий бархат с золотой каймой, подхвачены
    for s in (-1, 1):
        def sht(u, v, s=s):
            k = np.clip((v - 0.28) / 0.72, 0, 1)
            w = 0.18 + 0.46 * k ** 1.6 + 0.10 * np.clip((0.28 - v) / 0.28, 0, 1)
            x = 1.32 - w * u + 0.02 * np.sin(u * 9 + 5 * v)
            yy = 1.34 - 0.060 * np.abs(np.sin(u * 13 + 0.4)) ** 0.8 - 0.012 * np.sin(u * 37 + 6 * v)
            return s * x, yy, 0.03 + 3.28 * v

        grid(g, sht, 60, 40, SHTOR, None, None, flip=s > 0)
        grid(g, lambda u, v, s=s: (sht(0.972 + 0.028 * u, v, s)[0], sht(0.972 + 0.028 * u, v, s)[1] - 0.004, sht(u, v, s)[2]), 3, 40, ZOLO, None, None, flip=s > 0)
        g.tube([(s * 1.34, 1.36, 1.02), (s * 1.24, 1.20, 0.97), (s * 1.12, 1.24, 0.95), (s * 1.10, 1.36, 0.98)], 0.020, ZOLO, 10)
        for i in range(12):
            g.tube([(s * 1.13 + 0.006 * cos(i), 1.215 + 0.006 * sin(i), 0.95), (s * 1.13 + 0.016 * cos(i), 1.215 + 0.016 * sin(i), 0.80)], 0.004, ZOLO, 5)
        def tyul(u, v, s=s):
            x = 1.10 - (0.10 + 0.16 * v) * u
            return s * x, 1.42 - 0.02 * np.sin(u * 34 + 3 * v), 0.04 + 3.2 * v

        grid(g, tyul, 40, 8, TYUL, None, None, flip=s > 0)
    g.tube([(-1.42, 1.32, 3.30), (1.42, 1.32, 3.30)], 0.018, ZOLO, 12)
    for s in (-1, 1):
        g.lathe([(0, -0.05), (0.034, -0.02), (0.034, 0.02), (0, 0.06)], ZOLO, T_(s * 1.44, 1.32, 3.30) @ R_("y", s * 90), 14)
    for a in g.U:
        a[a[:, 0] < 0] = -1
    return g.done()


def lyustra():
    """Люстра: золотые рожки, свечи, хрустальные капли."""
    g = Geo()
    g.lathe([(0.012, 0.62), (0.012, 0.30), (0.05, 0.27), (0.03, 0.20), (0.075, 0.13), (0.04, 0.04), (0.06, 0.0), (0.02, -0.05), (0, -0.07)], ZOLO, None, 24)
    for i in range(10):
        a = 2 * pi * i / 10
        r = 0.36 if i % 2 else 0.27
        P = S11.desk3([(0.04, 0, 0.08), (0.16, 0, -0.04), (r * 0.86, 0, -0.02), (r, 0, 0.08)], 6)
        M = R_("z", math.degrees(a))
        g.tube([tuple(p) for p in P], 0.010, ZOLO, 8, M)
        g.lathe([(0.012, 0), (0.034, 0.012), (0.030, 0.018), (0.012, 0.020), (0.012, 0.11), (0, 0.112)], BELP, M @ T_(r, 0, 0.08), 14)
        g.lathe([(0, 0), (0.013, 0.014), (0.009, 0.036), (0, 0.054)], SVEC, M @ T_(r, 0, 0.190), 10)
        for j in range(3):
            g.lathe([(0, 0), (0.011, -0.020), (0.008, -0.034), (0, -0.040)], HRUS, M @ T_(r - 0.02 * j, 0, 0.055 - 0.035 * j), 6)
        b = a + pi / 10
        for j in range(8):  # нити
            u = j / 7
            p = (0.07 + 0.24 * u, 0.16 - 0.22 * sin(pi * u * 0.62))
            g.lathe([(0, -0.009), (0.008, 0), (0, 0.009)], HRUS, T_(p[0] * cos(b), p[0] * sin(b), p[1]), 6)
    return g.done()


def kreslo():
    """Кресло Людовика XVI: золочёная рама, синий бархат, спинка чуть выше головы."""
    g = Geo()
    B = T_(0, 0.10, 0.48) @ R_("x", -8)
    H, W_ = 0.86, 0.245
    dug = lambda k: [(-W_ * k, 0, 0.02), (-W_ * k * 1.03, 0, 0.34), (-W_ * k * 0.98, 0, H * 0.80), (-W_ * k * 0.62, 0, H * 0.965), (0, 0, H * 1.0), (W_ * k * 0.62, 0, H * 0.965), (W_ * k * 0.98, 0, H * 0.80), (W_ * k * 1.03, 0, 0.34), (W_ * k, 0, 0.02)]
    g.tube([tuple(p) for p in S11.desk3(dug(1.0), 8)] , 0.024, ZOLO, 12, B)
    g.tube([(-W_, 0, 0.02), (W_, 0, 0.02)], 0.022, ZOLO, 10, B)
    P = S11.desk3(dug(1.0), 8)
    # обивка: подушка внутри рамы
    zz = np.linspace(0.02, H, 30)
    hw = np.array([np.interp(z, P[:len(P) // 2 + 1, 2], -P[:len(P) // 2 + 1, 0]) for z in zz])

    def ob(u, v):
        i = np.clip((v * 29).round().astype(int), 0, 29)
        a = 2 * u - 1
        return a * hw[i], -0.012 - 0.050 * (1 - np.abs(a) ** 2.6) * np.sin(pi * np.clip(0.06 + 0.88 * v, 0, 1)) ** 0.6, zz[i]

    grid(g, ob, 24, 29, BARH, None, B)
    grid(g, lambda u, v: (ob(u, v)[0], 0.012 + 0 * u, ob(u, v)[2]), 4, 29, BARH, None, B, flip=True)
    for i in range(3, len(P) - 3, 2):  # гвоздики
        g.lathe([(0.0055, 0), (0.004, 0.003), (0, 0.0045)], ZOLO, B @ T_(P[i][0] * 0.90, -0.022, 0.02 + (P[i][2] - 0.02) * 0.955) @ R_("x", 90), 8)
    g.lathe([(0, 0), (0.030, 0.006), (0.036, 0.022), (0.018, 0.040), (0.024, 0.060), (0, 0.075)], ZOLO, B @ T_(0, 0, H * 0.995), 16)  # навершие
    rbox(g, (0, -0.17, 0.445), (0.54, 0.52, 0.10), 0.045, BARH, n=4)
    rbox(g, (0, -0.17, 0.385), (0.55, 0.53, 0.055), 0.015, ZOLO, n=2)
    for s in (-1, 1):
        A = S11.desk3([(s * 0.250, 0.075, 0.74), (s * 0.285, -0.12, 0.70), (s * 0.290, -0.33, 0.695), (s * 0.285, -0.37, 0.64), (s * 0.262, -0.33, 0.52), (s * 0.258, -0.34, 0.41)], 7)
        g.tube([tuple(p) for p in A], 0.017, ZOLO, 10)
        rbox(g, (s * 0.287, -0.17, 0.722), (0.060, 0.24, 0.032), 0.015, BARH, n=3)
        for y in (-0.40, 0.06):
            L = S11.desk3([(s * 0.235, y, 0.37), (s * 0.262, y - (0.025 if y < 0 else -0.02), 0.27), (s * 0.236, y, 0.10), (s * 0.246, y - (0.02 if y < 0 else -0.03), 0.012)], 7)
            g.tube([tuple(p) for p in L], 0.017, ZOLO, 10)
            g.lathe([(0, 0), (0.022, 0.004), (0.024, 0.016), (0.012, 0.028)], ZOLO, T_(*L[-1][:2], 0), 12)
    return g.done()


def stol(tx):
    """Письменный стол: белая мраморная крышка в золотом канте, тонкая царга, гнутые ножки."""
    g = Geo()
    y, d = (DY0 + DY1) / 2, DY0 - DY1
    rbox(g, (0, y, DZ - 0.014), (DW, d, 0.028), 0.008, MRAM, n=3, uv=rect(tx, "мрамор"))
    for a in g.U:
        a[a[:, 0] < 0] = tx.uv("мрамор", (1, 1))[0]
    n0 = len(g.U)
    rbox(g, (0, y, DZ - 0.034), (DW - 0.02, d - 0.02, 0.014), 0.005, ZOLO, n=2)
    g.box((0, y, DZ - 0.072), (DW - 0.10, d - 0.10, 0.062), BELP, ch=0.006)
    for sx in (-1, 0, 1):
        for a, b, c, e in ((-0.22, 0.22, -0.094, -0.094), (-0.22, 0.22, -0.050, -0.050), (-0.22, -0.22, -0.094, -0.050), (0.22, 0.22, -0.094, -0.050)):
            g.box((sx * 0.50 + (a + b) / 2, DY1 + 0.048, DZ + (c + e) / 2), (abs(b - a) + 0.006, 0.005, abs(e - c) + 0.006), ZOLO)
        if sx:
            g.lathe([(0.004, 0), (0.004, 0.012), (0.011, 0.018), (0, 0.026)], ZOLO, T_(sx * 0.50, DY1 + 0.050, DZ - 0.072) @ R_("x", 90), 12)
    for sx in (-1, 1):
        for yy, sy in ((DY0 - 0.06, 1), (DY1 + 0.06, -1)):
            x = sx * (DW / 2 - 0.07)
            L = S11.desk3([(x, yy, DZ - 0.09), (x + sx * 0.030, yy + sy * 0.022, DZ - 0.22), (x + sx * 0.002, yy, 0.34), (x - sx * 0.012, yy - sy * 0.008, 0.12), (x + sx * 0.022, yy + sy * 0.016, 0.012)], 8)
            for i in range(len(L) - 1):
                pass
            g.tube([tuple(p) for p in L], 0.020, BELP, 12)
            g.lathe([(0, 0), (0.028, 0.004), (0.030, 0.018), (0.016, 0.034), (0.021, 0.05)], ZOLO, T_(*L[-1][:2], 0), 14)
            g.lathe([(0.026, -0.05), (0.032, -0.02), (0.026, 0.0)], ZOLO, T_(x + sx * 0.006, yy, DZ - 0.10), 14)
    return g.done()


def tablo(tx):
    """Табличка на оси: спереди NON, сзади OUI. Возвращает подставку и плашку (ноль плашки — ось)."""
    g = Geo()
    rbox(g, (0, 0, 0.012), (0.46, 0.085, 0.024), 0.008, LACKK, n=3)
    for s in (-1, 1):
        g.lathe([(0.017, 0.022), (0.013, 0.034), (0.008, 0.045), (0.008, 0.100), (0.012, 0.104), (0.012, 0.128), (0.007, 0.136), (0.012, 0.146), (0, 0.158)], ZOLO, T_(s * 0.210, 0, 0), 20)
        g.lathe([(0.0055, 0), (0.0055, 0.03)], ZOLO, T_(s * 0.180, 0, 0.116) @ R_("y", s * 90), 12)
    p = Geo()
    w, h, d = 0.37, 0.158, 0.016
    rbox(p, (0, 0, 0), (w, d, h), 0.006, ZOLO, n=2)
    e = 0.009
    p.face([(-w / 2 + e, -d / 2 - 0.0008, -h / 2 + e), (w / 2 - e, -d / 2 - 0.0008, -h / 2 + e), (w / 2 - e, -d / 2 - 0.0008, h / 2 - e), (-w / 2 + e, -d / 2 - 0.0008, h / 2 - e)], TABL, tx.full("non"))
    p.face([(-w / 2 + e, d / 2 + 0.0008, h / 2 - e), (w / 2 - e, d / 2 + 0.0008, h / 2 - e), (w / 2 - e, d / 2 + 0.0008, -h / 2 + e), (-w / 2 + e, d / 2 + 0.0008, -h / 2 + e)], TABL, tx.full("oui"))
    return g.done(), p.done()


OSZ = 0.116


def plashka(c, s, sub, a, b):
    c.drawRect(skia.Rect.MakeWH(35.2, 14), pt(sh=lin(0, 0, 0, 14, [a, b])))
    c.drawPath(rr(0.55, 0.55, 34.1, 12.9, 0.7), pt("ffffff", 0.9, 0.22))
    lab(c, s, 17.6, 5.9, 9.4, BLACK(), pt("ffffff"), gap=0.02) if False else lab(c, s, 17.6, 5.75, 8.6 * min(1, 26 / lwid(s, 8.6, BLACK())), BLACK(), pt("ffffff"))
    lab(c, sub, 17.6, 11.6, 1.75, BOLD(), pt("ffffff", 0.95))


def bashenka():
    """Латунная башня-сувенир, высота 0,30."""
    g = Geo()
    prof = [(0.072, 0.0), (0.050, 0.055), (0.036, 0.095), (0.026, 0.140), (0.014, 0.205), (0.007, 0.265)]
    for i in range(4):
        a = pi / 4 + i * pi / 2
        P = S11.desk3([(r * cos(a), r * sin(a), z) for r, z in prof], 6)
        g.tube([tuple(p) for p in P], 0.0058, ZOLO, 8)
        b = a + pi / 2
        for j in range(len(prof) - 1):  # раскосы
            (r0, z0), (r1, z1) = prof[j], prof[j + 1]
            g.tube([(r0 * cos(a), r0 * sin(a), z0), (r1 * cos(b), r1 * sin(b), z1)], 0.0022, ZOLO, 5), g.tube([(r0 * cos(b), r0 * sin(b), z0), (r1 * cos(a), r1 * sin(a), z1)], 0.0022, ZOLO, 5)
    for z, w in ((0.0, 0.118), (0.070, 0.074), (0.142, 0.046), (0.262, 0.020)):
        rbox(g, (0, 0, z + 0.004), (w, w, 0.008), 0.003, ZOLO, n=1)
    g.lathe([(0.006, 0.265), (0.008, 0.275), (0.002, 0.284), (0.0015, 0.312), (0, 0.313)], ZOLO, None, 10)
    rbox(g, (0, 0, -0.008), (0.145, 0.145, 0.016), 0.005, LACKK, n=2)
    return g.done()


def kruassan():
    g = Geo()
    S = [tuple(q) for q in [(0, 0.004), (0.050, 0.004), (0.078, 0.012), (0.084, 0.015), (0.081, 0.017), (0.050, 0.009), (0, 0.009)]]
    g.lathe(S, FARF, None, 44)
    g.lathe([(0.084, 0.015), (0.0855, 0.0165), (0.084, 0.018)], ZOLO, None, 44)
    n = 9
    for i in range(n):  # дольки по дуге
        u = 2 * i / (n - 1) - 1
        a = u * 1.25
        r = 0.026 * (1 - 0.62 * abs(u) ** 1.7)
        M = T_(0.046 * sin(a), 0.030 - 0.046 * cos(a), 0.010 + r * 0.9) @ R_("z", math.degrees(a)) @ R_("y", 90)
        b = np.linspace(-pi / 2, pi / 2, 9)
        g.lathe([(r * cos(x) ** 0.8 if cos(x) > 0 else 0, 0.0115 * sin(x)) for x in b], KRUA, M @ S_(1, 1.05, 1), 18)
    return g.done()


def list_(c):
    """Заявка на кредит по-французски: сумма и растущий график. 21 × 29,7."""
    c.drawRect(skia.Rect.MakeWH(21, 29.7), pt("fffaf0"))
    c.drawRect(skia.Rect.MakeXYWH(1.4, 1.3, 18.2, 2.5), pt("24386c"))
    lab(c, "DEMANDE DE CRÉDIT", 10.5, 2.55, 1.18 * 15.6 / lwid("DEMANDE DE CRÉDIT", 1.18, BLACK()), BLACK(), pt("ffffff"))
    lab(c, "24 000 000 €", 10.5, 6.3, 2.6 * 17.0 / lwid("24 000 000 €", 2.6, BLACK()), BLACK(), pt("b8283c"))
    x0, y0, w, h = 1.9, 9.4, 17.2, 11.0
    c.drawRect(skia.Rect.MakeXYWH(x0, y0, w, h), pt("eef2ff"))
    for i in range(6):
        c.drawLine(x0, y0 + h * i / 5, x0 + w, y0 + h * i / 5, pt("9aa6cc", 0.6, 0.05))
    H = (0.20, 0.30, 0.27, 0.45, 0.62, 0.90)
    for i, k in enumerate(H):
        c.drawRect(skia.Rect.MakeXYWH(x0 + 0.8 + i * 2.75, y0 + h * (1 - k), 1.9, h * k), pt(sh=lin(0, y0, 0, y0 + h, ["3cb070", "2c7c60"])))
    P = [(x0 + 1.75 + i * 2.75, y0 + h * (1 - k) - 0.75) for i, k in enumerate(H)]
    c.drawPath(kit.curve(P), pt("e0a030", 1, 0.32))
    a, b = P[-1]
    c.drawPath(poly([(a + 0.9, b - 1.0), (a - 0.55, b - 0.55), (a + 0.35, b + 0.55)]), pt("e0a030"))
    q = rnd(5)
    for i in range(9):
        c.drawRect(skia.Rect.MakeXYWH(1.9, 21.8 + i * 0.62, 17.2 * q.uniform(0.7, 1.0) if i % 4 != 3 else 9.0, 0.17), pt("3a4266", 0.75))
    c.drawCircle(16.4, 26.6, 1.7, pt("24386c", 0.8, 0.16)), c.drawCircle(16.4, 26.6, 1.35, pt("24386c", 0.8, 0.08)), lab(c, "PARIS", 16.4, 26.6, 0.62, BLACK(), pt("24386c", 0.9))


PER = 4 * 0.54 * 0.70710678  # шаг рисунка паркета, м


def parket(c, m=15.0):
    """Паркет ёлочкой: лист 15 × 15 — это PER × PER метров, края сходятся."""
    c.scale(m / PER, m / PER)
    q = rnd(3)
    L = 0.54
    h, ny = L * 0.70710678, 12
    dy = PER / ny
    w = dy / 1.41421356
    T = ["b8845c", "c49064", "a8744e", "b07c54", "9c6a48", "bc8a60"]
    B = {}
    c.drawRect(skia.Rect.MakeWH(PER, PER), pt("8c5c40"))
    for i in range(-1, 3):
        for j in range(-6, ny + 7):
            for e in (0, 1):
                k = (i % 2, j % ny, e)
                if k not in B:
                    B[k] = T[int(q.integers(6))], [(q.uniform(0.008, w - 0.008), q.uniform(0, L * 0.6), q.uniform(0.1, 0.3)) for _ in range(6)]
                col, V = B[k]
                c.save()
                c.translate(i * 2 * h + h, j * dy)
                c.rotate(-45 if e else -135)
                r = skia.Rect.MakeXYWH(0, 0 if e else -w, L, w)
                c.drawRect(r, pt(col))
                for y, x, l in V:
                    y = y if e else y - w
                    c.drawLine(x, y, x + l, y, pt("6c4430", 0.35, 0.0016))
                c.drawRect(r, pt("4c2c22", 0.9, 0.0035))
                c.restore()


def kover(c):
    """Ковёр 27 × 25: тёмно-синее поле, кремовая кайма с меандром, тонкая розетка."""
    w, h = 27, 25
    c.drawRect(skia.Rect.MakeWH(w, h), pt("26386c"))
    for e, col, k in ((0.35, "c8a468", 0.18), (1.25, "d8cbb8", 1.5), (2.15, "c8a468", 0.16), (2.55, "6c3448", 0.45), (2.95, "c8a468", 0.10)):
        c.drawRect(skia.Rect.MakeLTRB(e, e, w - e, h - e), pt(col, 1, k))
    M_ = [(0, 0.9), (0, 0), (0.9, 0), (0.9, 0.62), (0.34, 0.62), (0.34, 0.34)]  # меандр по кайме
    for i in range(21):
        for y, s in ((0.80, 1), (h - 0.80, -1)):
            c.drawPath(kit.curve([(2.2 + i * 1.1 + a, y + s * b) for a, b in M_]) if False else _lom([(2.2 + i * 1.1 + a, y + s * b) for a, b in M_]), pt("4c3c60", 1, 0.13))
    for i in range(19):
        for x, s in ((0.80, 1), (w - 0.80, -1)):
            c.drawPath(_lom([(x + s * b, 2.2 + i * 1.1 + a) for a, b in M_]), pt("4c3c60", 1, 0.13))
    q = rnd(5)
    for i in range(9):  # мелкие лилии по полю
        for j in range(8):
            x, y = 3.9 + i * 2.4 + 1.2 * (j % 2), 4.0 + j * 2.43
            if x > w - 3.6 or abs(x - w / 2) < 5.2 and abs(y - h / 2) < 5.2:
                continue
            for a in (-40, 0, 40):
                c.save(), c.translate(x, y), c.rotate(a), c.drawPath(kit.curve([(0, 0.32), (0.13, -0.02), (0, -0.40), (-0.13, -0.02)], True), pt("a88c5c", 0.8)), c.restore()
    for r, col, n, am in ((5.0, "c8a468", 16, 0.05), (4.85, "1c2c58", 16, 0.05), (3.7, "8c4458", 12, 0.07), (3.5, "d8cbb8", 12, 0.07), (3.35, "33487c", 12, 0.07), (1.9, "c8a468", 8, 0.12), (1.7, "8c4458", 8, 0.12)):
        c.drawPath(poly([(w / 2 + r * (1 + am * cos(n * a)) * cos(a), h / 2 + r * (1 + am * cos(n * a)) * sin(a)) for a in np.linspace(0, 2 * pi, 161)[:-1]]), pt(col))
    for i in range(16):
        a = 2 * pi * i / 16
        c.drawLine(w / 2 + 2.1 * cos(a), h / 2 + 2.1 * sin(a), w / 2 + 3.2 * cos(a), h / 2 + 3.2 * sin(a), pt("c8a468", 0.9, 0.10))
    for _ in range(9000):
        x, y = q.uniform(0, w), q.uniform(0, h)
        c.drawLine(x, y, x + q.uniform(-0.05, 0.05), y + q.uniform(0.05, 0.15), pt("000000" if q.random() < 0.6 else "ffffff", 0.08, 0.04))


def _lom(P):
    p = skia.Path()
    p.moveTo(*P[0])
    for q in P[1:]:
        p.lineTo(*q)
    return p


def mramor(c, w=26, h=10):
    c.drawRect(skia.Rect.MakeWH(w, h), pt("f0ecf2"))
    q = rnd(9)
    for i in range(26):
        x, y = q.uniform(-2, w), q.uniform(-1, h + 1)
        P = [(x, y)]
        for _ in range(9):
            P.append((P[-1][0] + q.uniform(0.3, 1.5), P[-1][1] + q.normal(0.12, 0.5)))
        c.drawPath(kit.curve(P), pt(("a8a4c0", "c4b8c8", "d0b890")[i % 3], q.uniform(0.25, 0.7), q.uniform(0.03, 0.13)))


def init():
    if "pl" in _K:
        return _K
    D = _K
    tx = Tex(4096, 4096)
    tx.add("ковёр", 27, 25, kover, 40)
    tx.add("мрамор", 26, 10, mramor, 80)
    tx.add("паркет", 15, 15, parket, 60)
    tx.add("non", 35.2, 14, lambda c: plashka(c, "NON", "НЕТ", "e04858", "a81c34"), 40)
    tx.add("oui", 35.2, 14, lambda c: plashka(c, "OUI", "ДА", "3cc480", "16804c"), 40)
    tx.add("лист", 21, 29.7, list_, 46)
    D["комната"], D["люстра"], D["кресло"], D["стол"] = komnata(tx), lyustra(), kreslo(), stol(tx)
    D["подст"], D["плашка"] = tablo(tx)
    D["башня"], D["круассан"], D["чашка"] = bashenka(), kruassan(), S11.chashka()
    g = Geo()
    g.box((0, 0, 0.0006), (0.21, 0.297, 0.0010), BUM)
    for a in g.U:
        a[a[:, 0] < 0] = tx.uv("лист", (0.6, 5))[0]
    g.face([(-0.105, -0.1485, 0.0013), (0.105, -0.1485, 0.0013), (0.105, 0.1485, 0.0013), (-0.105, 0.1485, 0.0013)], BUM, tx.full("лист"))
    D["лист"] = g.done()
    D["tx"] = tx
    im, skp = gorod7.parizh(5.0)
    p = Place(tx.done(), np.full((64, 64, 3), 60, "u1"), (-16.0, 16.0, 2.0), im, np.array(skp, "f8"), L=(-0.60, -0.52, 0.61), fog=(60, 44, 96, 30.0, 90.0, 1, 1), GW=np.full((256, 256), 255, "u1"), gw=(-10.0, 10.0, 256 / 20.0, 1.0), wet=0.22, hgt=2.6, dark=0.30)
    p.tn = np.array([0.96, 0.88, 0.92, 1.0, 0.5])
    p.EV = S11.okruzhenie()
    D["pl"] = p
    return D


def set_(X, ugol=0.0, tap=0.0, bumaga=None):
    """Комната, стол и вещи. ugol — поворот таблички вокруг оси; tap — носок ботинка; bumaga — где лист."""
    D = init()
    X.add(D["комната"]).add(D["стол"]).add(D["кресло"], T_(0, 0.02, 0)).add(D["люстра"], T_(0, 0.55, 2.78))
    M = T_(0.10, -0.935, DZ) @ R_("z", 0)
    X.add(D["подст"], M).add(D["плашка"], M @ T_(0, 0, OSZ) @ R_("x", ugol))
    X.add(D["башня"], T_(0.62, -0.62, DZ + 0.016) @ R_("z", 18))
    X.add(D["чашка"], T_(-0.62, -0.66, DZ) @ R_("z", 150) @ S_(0.045)).add(D["круассан"], T_(-0.56, -0.88, DZ) @ R_("z", 25))
    g = Geo()
    NG.sidit(g, BRYU, tap=tap)
    X.add(g.done())
    if bumaga is not None:
        X.add(D["лист"], bumaga)
    X.light((0, 0.4, 2.5), "ffd090", 2.6, 0.75), X.light((-0.7, -1.7, 1.9), "ffc890", 2.4, 0.45)
    X.light((1.2, 1.1, 2.0), "9c90ff", 2.4, 0.40), X.light((0.0, -1.3, 0.45), "ffb890", 1.5, 0.45)
    return D

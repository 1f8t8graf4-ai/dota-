"""Новые вещи на столе: табло-таймер с мигалкой и толстые папки с делами. 1 = 3 см, как в stol.py."""
from lib import *
import stol, yaz
from stol import U3, SHEET, BRASS, STICK

BOD = mat2("56618f", "353f6c", "141a38", "070a1a", "bccaf6", "4e5e96", hiw=0.9)
STEEL5 = mat2("dfe7f6", "9aa8cc", "3a4468", "141a30", "ffffff", "9fb2e0", hiw=0.9)
GLASS5 = mat2("171d38", "0f1428", "070a16", "04050c", "4a5a92", "1c2648", hiw=0.2, line=0.4)
RUBB = mat2("2c3048", "1c2036", "0c0f1e", "05060e", "6a76a4", "303a5c", hiw=0.5)
BEAC = mat2("e0404a", "a82438", "54102a", "26081a", "ffc0b0", "d84850", hard=0, hiw=0.9)
BEACON = lum("ff5a44", 1.0)
SHINE = lum("8fa4e0", 0.0)
CAPS = lum("ffb09c", 0.8, tex=1, cut=1)
TABS = [mat2(a, b, c, "2a1024", "ffffff", b) for a, b, c in (("ffd04a", "e0a030", "8a5a24"), ("5ab4f4", "3080cc", "1c3a78"), ("6cd68c", "389c60", "1c5044"), ("ff8a6a", "e05440", "7a2438"))]
WF, HF = 8.2, 10.33

FOLDS = {
    "дело": ("f0523f", "c93340", "6a1838", "ffb8a0"),
    "корп": ("3f86ea", "2a5cb8", "1a2a6a", "b8dcff"),
    "отп": ("ffb63a", "e08824", "84401e", "fff0b0"),
    "прем": ("34b878", "1f8a58", "0e4640", "c0ffd8"),
    "срочно": ("9a6af0", "6c44c0", "34206c", "e0ccff"),
}
FCOV = {k: mat2(a, b, c, "28081a" if k == "дело" else "0c1028", h, b, tex=1, hiw=0.7) for k, (a, b, c, h) in FOLDS.items()}
FSID = {k: mat2(cmix(a, "000000", 0.10), cmix(b, "000000", 0.14), c, "28081a" if k == "дело" else "0c1028", h, b, hiw=0.7) for k, (a, b, c, h) in FOLDS.items()}
BAND = mat2("2a2f4c", "1a1e38", "0a0d1e", "05060e", "6a76a4", "303a5c", hiw=0.4)


def cover(k, title, sub):
    a, b, _, _ = FOLDS[k]

    def f(c):
        w, h = 24.6, 31
        c.drawRect(skia.Rect.MakeWH(w, h), pt(sh=lin(0, 0, w, h, [cmix(a, "ffffff", 0.05), b])))
        q = rnd(len(title))
        for _ in range(260):  # тиснение картона
            x, y = q.uniform(0, w), q.uniform(0, h)
            c.drawLine(x, y, x + q.uniform(0.2, 0.9), y + q.uniform(-0.1, 0.1), pt(cmix(b, "000000", 0.25), 0.35, 0.05))
        c.drawPath(rr(0.55, 0.55, w - 1.1, h - 1.1, 0.5), pt(cmix(b, "000000", 0.35), 0.8, 0.10))
        c.drawPath(rr(0.75, 0.75, w - 1.5, h - 1.5, 0.45), pt(cmix(a, "ffffff", 0.45), 0.6, 0.06))
        H_ = 8.8 if sub else 11.6
        c.drawPath(rr(1.7, 2.3, w - 3.4, H_, 0.5), pt("1a1030", 0.35, blur=0.25))
        c.drawPath(rr(1.7, 2.0, w - 3.4, H_, 0.5), pt("fff7e6"))
        c.drawPath(rr(2.15, 2.45, w - 4.3, H_ - 0.9, 0.35), pt(cmix(b, "101a40", 0.35), 1, 0.13))
        lab(c, title, w / 2, 5.5 if sub else 7.8, 3.3 * min(1, (w - 6.4) / lwid(title, 3.3, BLACK())), BLACK(), pt("1b2350"))
        if sub:
            lab(c, sub, w / 2, 8.7, 1.15 * min(1, (w - 6.4) / lwid(sub, 1.15, kit.SANS(True))), kit.SANS(True), pt(b))

    return f


def sticker5(c):
    c.drawRect(skia.Rect.MakeWH(12, 12), pt(sh=lin(0, 0, 12, 12, ["fff07a", "ffd334"])))
    c.drawRect(skia.Rect.MakeWH(12, 1.6), pt("f0be28", 0.55))
    for i, s in enumerate(("ПРОВЕРИТЬ", "УЧАСТКИ!")):
        lab(c, s, 6, 4.9 + i * 3.1, 2.1 * min(1, 10.8 / lwid(s, 2.1, BLACK())), BLACK(), pt("c81e34" if i else "3a2036"))
    c.drawPath(kit.curve([(1.2, 10.4), (4, 10.0), (7, 10.5), (10.8, 10.0)]), pt("c81e34", 1, 0.22))


def extra(tx):
    for k, a, b in (("дело", "КРЕДИТНОЕ ДЕЛО", "посёлок, три участка"), ("корп", "КОРПОРАТИВ", ""), ("отп", "ОТПУСК", ""), ("прем", "ПРЕМИИ", ""), ("срочно", "СРОЧНО!", "")):
        tx.add("cov_" + k, 24.6, 31, cover(k, a, b), 50)
    tx.add("stick5", 12, 12, sticker5, 60)
    for n in ("СЕКУНДЫ", "НЕДЕЛИ"):
        tx.add("cap_" + n, 8.0, 1.2, lambda c, n=n: lab(c, n, 4.0, 0.6, 0.92 * (0.80 if len(yaz.T(n)) > 7 else 1), BLACK(), pt("ffffff"), gap=0.10), 90)


def folder5(tx, k, T=0.62, sticker=False, seed=1):
    """Папка: корешок, листы с закладками, резинка, уголки. Низ в нуле."""
    q = rnd(seed)
    g = Geo()
    w, h, s = WF, HF, FSID[k]
    g.box((0, 0, 0.05), (w, h, 0.10), s, ch=0.03)
    n = 9
    for i in range(n):
        z = 0.12 + (T - 0.24) * (i + 0.5) / n
        g.box((q.uniform(-0.04, 0.10), q.uniform(-0.06, 0.06), z), (w * 0.94, h * 0.955, (T - 0.24) / n * 0.82), SHEET)
    for i in range(3):  # закладки справа
        y = 3.4 - i * 1.9 + q.uniform(-0.2, 0.2)
        g.box((w / 2 + 0.10, y, T * (0.35 + 0.15 * i)), (0.55, 1.1, 0.035), TABS[int(q.integers(0, 4))])
    g.box((0, 0, T - 0.05), (w, h, 0.10), s, ch=0.03)
    # корешок: полукруг слева
    a = np.linspace(pi / 2, 3 * pi / 2, 9)
    P = [(-w / 2 + 0.03 + 0.62 * T / 2 * cos(b), T / 2 + T / 2 * sin(b)) for b in a]
    for (x0, z0), (x1, z1) in zip(P, P[1:]):
        g.face([(x0, h / 2, z0), (x1, h / 2, z1), (x1, -h / 2, z1), (x0, -h / 2, z0)], s)
    z = T + 0.004
    g.face([(-w / 2 + 0.03, -h / 2 + 0.03, z), (w / 2 - 0.03, -h / 2 + 0.03, z), (w / 2 - 0.03, h / 2 - 0.03, z), (-w / 2 + 0.03, h / 2 - 0.03, z)], FCOV[k], tx.full("cov_" + k))
    x = w / 2 - 0.62  # резинка
    g.box((x, 0, T + 0.02), (0.20, h + 0.06, 0.035), BAND)
    for sg in (-1, 1):
        g.box((x, sg * (h / 2 + 0.02), T / 2), (0.20, 0.035, T + 0.06), BAND)
    for sx, sy in ((-1, -1), (-1, 1), (1, -1), (1, 1)):  # латунные уголки
        c = np.array([sx * (w / 2 + 0.01), sy * (h / 2 + 0.01)])
        F_ = [(c[0], c[1], T + 0.012), (c[0] - sx * 0.85, c[1], T + 0.012), (c[0], c[1] - sy * 0.85, T + 0.012)]
        g.face(F_ if sx * sy > 0 else F_[::-1], BRASS)
    if sticker:
        m, S = 10, 4.5
        M = T_(0.95, -0.95, T + 0.012) @ R_("z", -6)
        for i in range(m):  # листок с загнутым низом
            a, b = i / m, (i + 1) / m
            zf = lambda u: 0.02 + 0.55 * max(0, u - 0.45) ** 2
            g.face([(-S / 2, S / 2 - S * b, zf(b)), (S / 2, S / 2 - S * b, zf(b)), (S / 2, S / 2 - S * a, zf(a)), (-S / 2, S / 2 - S * a, zf(a))], STICK, tx.uv("stick5", (0, 12 * b), (12, 12 * b), (12, 12 * a), (0, 12 * a)), M)
    return g.done()


def tablo(tx):
    """Таймер: корпус с рамой и винтами, экран, ножки, ручка, мигалка. Середина в нуле, лицо в −y."""
    D = {}
    g = Geo()
    w, h, d = 8.4, 5.5, 2.3
    g.box((0, 0.10, 0), (w, d, h), BOD, ch=0.34)
    y = -d / 2 + 0.02
    fw, fh = w - 1.0, h - 1.0
    for c, s in (((0, y, fh / 2 + 0.10), (fw + 0.50, 0.26, 0.24)), ((0, y, -fh / 2 - 0.10), (fw + 0.50, 0.26, 0.24)), ((-fw / 2 - 0.13, y, 0), (0.24, 0.26, fh + 0.42)), ((fw / 2 + 0.13, y, 0), (0.24, 0.26, fh + 0.42))):
        g.box(c, s, STEEL5, ch=0.06)
    g.face([(-fw / 2, y - 0.02, -fh / 2), (fw / 2, y - 0.02, -fh / 2), (fw / 2, y - 0.02, fh / 2), (-fw / 2, y - 0.02, fh / 2)], GLASS5)
    for a, b in ((0.30, 0.95), (1.15, 1.35)):  # косой блик на стекле
        P = [(-fw / 2 + a + 0.0, -fh / 2), (-fw / 2 + b, -fh / 2), (-fw / 2 + b + 1.6, fh / 2), (-fw / 2 + a + 1.6, fh / 2)]
        g.face([(x_, y - 0.03, z_) for x_, z_ in P], mat2("222b50", "18203e", "0a0e20", "05070f", "5a6cae", "24305c", line=0, hiw=0))
    R = R_("x", 90)
    for sx in (-1, 1):
        for sz in (-1, 1):
            M = T_(sx * (w / 2 - 0.30), y - 0.06, sz * (h / 2 - 0.30)) @ R
            g.lathe([(0.15, -0.06), (0.15, 0.05), (0.11, 0.08), (0, 0.08)], STEEL5, M, 16)
            g.box((0, 0, 0.085), (0.22, 0.045, 0.012), RUBB, M @ R_("z", 35 * sx + 20 * sz))
        g.box((sx * (w / 2 - 1.3), 0.1, -h / 2 - 0.12), (1.3, 1.7, 0.28), RUBB, ch=0.07)
        for i in range(6):  # прорези по бокам
            g.box((sx * (w / 2 + 0.10), 0.25, -1.4 + i * 0.52), (0.05, 1.1, 0.20), RUBB)
    # ручка
    P = [(-2.7, 0.35, h / 2 - 0.1), (-2.7, 0.35, h / 2 + 0.62), (-2.45, 0.35, h / 2 + 0.92), (-2.1, 0.35, h / 2 + 1.0), (2.1, 0.35, h / 2 + 1.0), (2.45, 0.35, h / 2 + 0.92), (2.7, 0.35, h / 2 + 0.62), (2.7, 0.35, h / 2 - 0.1)]
    g.tube(P, 0.17, STEEL5, 12)
    g.lathe([(0.78, h / 2 + 0.05), (0.78, h / 2 + 0.32), (0.70, h / 2 + 0.36)], RUBB, T_(0, -0.45, 0), 28)
    D["box"] = g.done()
    for n, m in (("beac", BEAC), ("beacon", BEACON)):
        g = Geo()
        g.lathe([(0.62, h / 2 + 0.32), (0.62, h / 2 + 0.75), (0.54, h / 2 + 1.05), (0.34, h / 2 + 1.27), (0, h / 2 + 1.34)], m, T_(0, -0.45, 0), 28)
        D[n] = g.done()
    on, hot = stol.digit(stol.SEGON, stol.SEGOFF), stol.digit(stol.SEGHOT, stol.SEGOFF)
    D["dig"], D["hot"] = on, hot
    D["Y"] = y - 0.03
    for n in ("СЕКУНДЫ", "НЕДЕЛИ"):
        g = Geo()
        quad(g, (-2.9, y - 0.05, 1.18), (1, 0, 0), (0, 0, 1), 5.8, 0.87, CAPS, tx.full("cap_" + n))
        D[n] = g.done()
    return D


def show(X, d, M, s, cap, hot=False, beacon=False):
    """Табло на сцену: две цифры, подпись, мигалка."""
    X.add(d["box"], M).add(d["beacon" if beacon else "beac"], M)
    for i, ch in enumerate(s):
        X.add(d["hot" if hot else "dig"][ch], M @ T_(-1.12 + 2.24 * i, d["Y"], -0.50) @ S_(1.28))
    if cap:
        X.add(d[cap], M)


APPR = lum("ffffff", tex=1, cut=1)


def approved(c):
    """Зелёный оттиск «ОДОБРЕНО», 16 на 5 см."""
    r = "12a45a"
    c.drawPath(rr(0.1, 0.1, 15.8, 4.8, 0.6), pt("f2fff4", 0.96))
    c.drawPath(rr(0.35, 0.35, 15.3, 4.3, 0.45), pt(r, 1, 0.36))
    lab(c, "ОДОБРЕНО", 8, 2.5, 2.3 * min(1, 13.2 / lwid("ОДОБРЕНО", 2.3, BLACK())), BLACK(), pt(r))


_E = {}


def coarse(v, t, G, h=0.0065):
    """Та же кисть крупнее: точки одной клетки слиты. В зале кисти мелкие, а в сетке их по сто тысяч граней."""
    m = np.zeros(len(v), "i8")
    m[np.asarray(t).ravel()] = np.repeat(np.asarray(G), 3)
    _, q = np.unique(np.concatenate([np.round(np.asarray(v) / h).astype("i8"), m[:, None]], 1), axis=0, return_inverse=True)
    q = q.ravel()
    n = q.max() + 1
    c = np.bincount(q, minlength=n)
    w = np.stack([np.bincount(q, np.asarray(v)[:, i], n) / c for i in range(3)], 1)
    k = q[np.asarray(t)]
    ok = (k[:, 0] != k[:, 1]) & (k[:, 1] != k[:, 2]) & (k[:, 0] != k[:, 2])
    return w, k[ok], np.asarray(G)[ok]


def hallset():
    """Красная папка, оттиск и сотрудники с печатями для зала; рисунки подклеены под лист зала."""
    if _E:
        return _E
    import otdel, figura as F

    d = otdel.init()
    tx = Tex(4096, 1700)
    tx.add("cov_дело", 24.6, 31, cover("дело", "КРЕДИТНОЕ ДЕЛО", "посёлок, три участка"), 50)
    tx.add("stick5", 12, 12, sticker5, 70)
    tx.add("appr", 16, 5, approved, 90)
    off = d["pl"].TX.shape[0]

    def low(g):
        U = g["U"]
        m = U[:, 0] >= 0
        U[m, 1] += off
        return g

    _E["sign"] = d["sign"]  # вывеску вешаем ближе, дальнюю убираем
    g = Geo()
    g.face([(0, 0, 0), (0.001, 0, 0), (0, 0, 0.001)], stol.RUB)
    d["sign"] = (g.done(),) * 2
    _E["folder"] = low(folder5(tx, "дело", 0.62, True, 1))
    g = Geo()
    w, h = 16 * U3, 5 * U3
    g.face([(-w / 2, -h / 2, 0), (w / 2, -h / 2, 0), (w / 2, h / 2, 0), (-w / 2, h / 2, 0)], APPR, tx.full("appr"))
    _E["appr"] = low(g.done())
    d["pl"].TX = np.concatenate([d["pl"].TX, tx.done()])
    g = Geo()  # печать под оттиск
    g.box((0, 0, 0.10), (w * 0.98, h * 0.98, 0.20), mat2("2f9a62", "1c6c44", "0c3428", "061814", "a0f0c0", "2c8a58"), ch=0.04)
    g.box((0, 0, 0.52), (w * 1.03, h * 1.08, 0.66), stol.WOODH, ch=0.12)
    g.box((0, 0, 0.24), (w * 1.035, h * 1.09, 0.08), BRASS, ch=0.02)
    g.lathe([(0.55, 0.84), (0.60, 0.96), (0.44, 1.06), (0.32, 1.14)], BRASS, None, 32)
    g.lathe([(0.32, 1.12), (0.26, 1.55), (0.36, 2.15), (0.60, 2.75), (0.68, 3.15), (0.56, 3.55), (0.28, 3.77), (0, 3.83)], stol.WOODH, None, 32)
    _E["stamp"] = g.done()
    fine, _C = F.handmesh, {}
    F.handmesh = lambda p: _C.setdefault(p, None) or _C.__setitem__(p, coarse(*fine(p))) or _C[p]
    for v in range(6):
        su, ha = LOOK5[v]
        for k in range(9):
            g = Geo()
            u = k / 8
            W = np.array([0.235, 0.47, 1.30]) * (1 - u) + np.array([0.27, 0.24, 1.86]) * u + np.array([0.05, 0.03, 0]) * sin(pi * u)
            F.arm(g, 1, tuple(W), su, (0, 0.95 - 0.1 * u, -0.28 + 0.25 * u), (0, 0.25, 0.97), None if False else "relax", (0.8, -0.35, -0.55), 12)
            F.arm(g, -1, (-0.17, 0.44, 1.285), su, (0, 1, -0.05), (0, 0, 1), "relax", (0.7, -0.3, -0.8), 12)
            M = T_(*(W + np.array([0.0, 0.095, -0.055]))) @ R_("x", -4 + 16 * u) @ S_(0.036)
            g.box((0, 0, -1.9), (4.2, 2.6, 1.3), stol.WOODH, M, ch=0.2)
            g.box((0, 0, -2.75), (3.9, 2.4, 0.4), stol.RUB, M)
            g.lathe([(0.55, -1.3), (0.45, 0.2), (0.95, 1.4), (0.9, 2.1), (0, 2.5)], stol.WOODH, M, 14)
            _E["arm", v, k] = g.done()
    F.handmesh = fine
    return _E


LOOK5 = [("navy", "dark"), ("grey", "fair"), ("teal", "red"), ("wine", "dark"), ("white", "grey"), ("black", "fair")]

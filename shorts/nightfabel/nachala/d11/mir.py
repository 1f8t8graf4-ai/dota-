"""Один мир на три участка: поле, ферма и воинская часть стоят рядом. Одна рука несёт домик от участка к участку, и отовсюду его гонят.

Нуль мира — у танка (../../podpis3d). Поле стоит в OF, ферма в OG, забор части в x = -20. День → закат → ночь идут вместе с дорогой."""
from osnova import *
import base as Bs, tankr
import korova11 as korova, nebo11, traktor, t02, melochi as Me
from t02 import F0, G0, A0, OUT, QU, T1, T2, T3, BANG, FR, NAMES, dig, tagline

OF, OG = np.array([-55.0, 0, 0]), np.array([-31.0, 0, 0])
H1 = (G0 - 0.30, G0 + 0.24)  # рука несёт домик с поля на ферму
H2 = (A0 - 0.26, A0 + 0.40)  # и дальше в часть
FH = OF + [2.35, -1.55, 0.18]
GH = OG + [1.70, -1.55, 0.50]
AH = np.array([-5.7, -5.7, 1.55])
HIT = F0 + 0.36  # домик коснулся пашни
GO = F0 + 0.28  # газ
LK = [(G0 + 0.36, G0 + 0.74), (G0 + 0.82, G0 + 1.20)]  # два движения языком
LICK = ((-1.53, -0.50, 0.30), (-1.53, -0.50, 1.62))
LW = 0.40  # полуширина чистой полосы
SOILT = mat2("8a6a72", "644c5c", "332a44", "1c1630", "c8a4a0", "5c5484", hard=0, hiw=0, line=0, tex=1)
_D = {}
BARE = [False]


class Sh:
    """Та же куча, но всё сдвинуто на o."""

    def __init__(s, X, o):
        s.X, s.o, s.M = X, np.asarray(o, "f8"), T_(*o)

    def add(s, g, M=None, mt=None, V=None, N=None):
        s.X.add(g, s.M if M is None else s.M @ M, mt, V, N)
        return s

    def ball(s, m, p, r, c=None):
        s.X.ball(m, tuple(np.asarray(p) + s.o), r, None if c is None else tuple(np.asarray(c) + s.o))

    def light(s, p, *a, **k):
        s.X.light(tuple(np.asarray(p) + s.o), *a, **k)
        return s


def longhand():
    """Та же кисть, но рукав уходит далеко за кадр."""
    import hands as Hn

    out_ = []
    for n in ("house", "house-relax-3"):
        m, _, _ = Hn.base(n)
        Hn.sleeve(m, 10, Hn.NAVY, Hn.WHITE, L=1.7)
        out_.append(m.done())
    v, n, t, g = out_[0]
    inv = np.linalg.inv(Hn.HOLD)
    ax = np.diag([-1.0, -1.0, 1.0])
    f = lambda p: (p @ inv[:3, :3].T + inv[:3, 3]) @ ax
    r = lambda q: q @ inv[:3, :3].T @ ax
    G = np.select([g == 0, g < 6, g == 10], [Bs.SKINM, Bs.NAILM, Bs.CUFF], Bs.SUIT)
    O = np.select([g == 0, g < 6, g == 10], [50, 51, 52], 53)
    return dict(V=f(v), N=r(n), V2=f(out_[1][0]), N2=r(out_[1][1]), U=np.full((len(v), 2), -1.0), T=t, G=G, O=O)


Bs.hand3 = longhand


# ------------------------------------------------------------ земля
X0, X1, Y0, Y1, GK = -82.0, 28.0, -22.0, 64.0, 40.0


def noise2(shape, s, seed):
    q = np.random.default_rng(seed)
    h, w = shape
    return cv2.resize(q.random((max(2, int(h / s)), max(2, int(w / s)))).astype("f4"), (w, h), interpolation=cv2.INTER_CUBIC)


def zemlya():
    """Одна картинка земли: пашня, луг и бетон, между ними дорога и межа."""
    src = [os.path.join(os.path.dirname(os.path.abspath(__file__)), n) for n in ("mir.py",)]
    p = os.path.join(os.environ.get("KESH", "/tmp"), f"zemlya-{int(max(map(os.path.getmtime, src)))}.npy")
    if os.path.exists(p):
        return np.load(p)
    w, h = int((X1 - X0) * GK), int((Y1 - Y0) * GK)

    def lay(gt, gp, off):
        k = GK / gp[2]
        M = np.array([[k, 0, (gp[0] + off - X0) * GK], [0, k, (Y1 - gp[1]) * GK]], "f8")
        a = gt
        while k < 0.5:  # крупную картинку сначала ужать
            a = cv2.resize(a, (a.shape[1] // 2, a.shape[0] // 2), interpolation=cv2.INTER_AREA)
            k *= 2
        M[0, 0] = M[1, 1] = k
        return cv2.warpAffine(a, M, (w, h), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)

    f, g = t02.field()["pl"], t02.farm()["pl"]
    S_ = tankr.init()["S"]  # здесь плац уже с плитами
    A = lay(f.GT, f.gt[:3], OF[0])
    B = lay(g.GT, g.gt[:3], OG[0])
    C_ = lay(S_["GT"], S_["gt"], 0.0)
    x = X0 + (np.arange(w) + 0.5) / GK
    n = noise2((h, w), 60, 1) * 0.6 + noise2((h, w), 17, 2) * 0.3 + noise2((h, w), 6, 3) * 0.1 - 0.5
    ka = np.clip((x[None] + 41.8 + 1.6 * n) / 0.5, 0, 1)[..., None]
    kb = np.clip((x[None] + 20.3 + 1.0 * n) / 0.3, 0, 1)[..., None]
    im = A * (1 - ka) + B * ka
    im = im * (1 - kb) + C_ * kb
    im = np.dstack([np.clip(im, 0, 255).astype("u1"), np.full((h, w), 255, "u1")])
    im = np.ascontiguousarray(im)
    sf = skia.Surface(im, colorType=skia.kRGBA_8888_ColorType)
    c = sf.getCanvas()
    c.scale(GK, -GK)
    c.translate(-X0, -Y1)
    q = rnd(5)
    road = kit.curve([(-42.2, -22), (-41.6, -8), (-42.4, 6), (-41.2, 22), (-43.0, 64)])  # просёлок между полем и лугом
    c.drawPath(road, pt("6a5468", 0.9, 3.2)), c.drawPath(road, pt("7e6676", 0.8, 2.4))
    for d in (-0.75, 0.75):
        c.save(), c.translate(d, 0), c.drawPath(road, pt("4a3a52", 0.8, 0.42)), c.restore()
    c.drawPath(kit.curve([(-41.8, 5), (-36, 8.0), (-31, 10.8), (-27.4, 13.6)]), pt("6a5a78", 0.75, 2.0))  # тропа к амбару
    for _ in range(900):  # камешки и проплешины на лугу
        a, b = q.uniform(-41, -21), q.uniform(-12, 20)
        r = q.uniform(0.04, 0.22)
        c.drawPath(ell(a, b, r * 1.7, r), pt(("55688c", "2c3a62", "6f7fa4")[q.integers(3)], q.uniform(0.2, 0.6)))
    for _ in range(1500):  # соломинки на пашне
        a, b, l, d = q.uniform(-68, -42.5), q.uniform(-11, 14), q.uniform(0.1, 0.45), q.uniform(0, 3.1)
        c.drawLine(a, b, a + l * cos(d), b + l * sin(d), pt("d8b46a", q.uniform(0.3, 0.8), 0.035))
    sf.flushAndSubmit()
    im = im[..., :3].copy()
    np.save(p + f".{os.getpid()}.npy", im)
    os.replace(p + f".{os.getpid()}.npy", p)
    return im


SX0, SY1, SKK = -13.0, 13.0, 44.0


def pashnya_():
    """Пашня из t02, но доходит до самой камеры: ближняя кромка больше не видна."""
    h = 0.10
    x, y = np.arange(-13, 13.01, h), np.arange(-17.5, 13.01, h)
    Y, X = np.meshgrid(y, x, indexing="ij")
    a = rad_(-20)
    v = -X * sin(a) + Y * cos(a)
    u = X * cos(a) + Y * sin(a)
    q = np.random.default_rng(3)
    n = lambda s: cv2.resize(q.random((int(len(y) * h / s) + 3, int(len(x) * h / s) + 3)).astype("f4"), (X.shape[1], X.shape[0]), interpolation=cv2.INTER_CUBIC)
    r = 0.5 + 0.5 * np.cos((v + 0.10 * (n(1.3) - 0.5)) * 2 * pi / 0.92)
    z = 0.03 + 0.17 * r ** 1.4 * (0.75 + 0.5 * n(0.9)) + 0.085 * n(0.24) + 0.05 * n(0.12)
    vt = -(-1.95) * sin(a) + 1.2 * cos(a)
    for s in (-1, 1):  # колеи от колёс
        d = np.abs(v - vt - s * 1.38)
        k = np.clip(1 - (d - 0.40) / 0.16, 0, 1) * (u > -1.6)
        z = z * (1 - k) + k * (0.03 + 0.07 * (np.sin(u * 13 + np.abs(v - vt - s * 1.38) * 9) > 0.1))
    z *= np.clip((13 - np.abs(X)) / 2, 0, 1) * np.clip((Y + 17.5) / 1.0, 0.0, 1) * np.clip((13 - Y) / 3, 0, 1)
    V = np.stack([X.ravel(), Y.ravel(), z.ravel()], 1)
    gy, gx = np.gradient(z, h)
    N = np.stack([-gx.ravel(), -gy.ravel(), np.ones(z.size)], 1)
    N /= np.linalg.norm(N, axis=1, keepdims=True)
    m = X.shape[1]
    i = (np.arange(X.shape[0] - 1)[:, None] * m + np.arange(m - 1)).ravel()
    T = np.concatenate([np.stack([i, i + 1, i + m + 1], 1), np.stack([i, i + m + 1, i + m], 1)]).astype("i4")
    return dict(V=V, N=N, U=np.full((len(V), 2), -1.0), T=T, G=np.full(len(T), t02.SOIL), O=np.ones(len(T)))


def pashnya(c):
    """Рисунок пашни 26 × 22,6: борозды, комочки, солома, следы шин."""
    q = rnd(12)
    c.drawRect(skia.Rect.MakeWH(26, 22.6), pt("6e5460"))
    c.save()
    c.translate(-SX0, SY1), c.scale(1, -1)
    a = rad_(-20)
    c.rotate(-20)
    for i in range(-34, 34):  # гребень светлее, борозда темнее и сырее
        v = i * 0.92
        c.drawRect(skia.Rect.MakeXYWH(-40, v - 0.24, 80, 0.48), pt("80646c", 0.55, blur=0.08))
        c.drawRect(skia.Rect.MakeXYWH(-40, v + 0.46 - 0.13, 80, 0.26), pt("3c2c3e", 0.75, blur=0.06))
        for _ in range(130):
            x, z = q.uniform(-20, 20), q.uniform(0.012, 0.055)
            y = v + 0.46 + q.normal(0, 0.16)
            c.drawPath(ell(x, y, z * q.uniform(1, 1.7), z), pt("33263a", q.uniform(0.35, 0.8)))
            c.drawPath(ell(x - z * 0.3, y + z * 0.35, z * 0.8, z * 0.5), pt("9a7c80", q.uniform(0.3, 0.8)))
        for _ in range(46):
            x, l, d = q.uniform(-20, 20), q.uniform(0.06, 0.30), q.uniform(-0.6, 0.6)
            y = v + q.normal(0, 0.24)
            c.drawLine(x, y, x + l * cos(d), y + l * sin(d), pt(("e0bc74", "c49a58", "f0d494")[q.integers(3)], q.uniform(0.4, 0.95), 0.016))
    c.restore()


def beton(a, x0, y1, k):
    """Плац: плиты со швами, трещины, пятна масла, следы гусениц, трава в швах, лужи."""
    b = np.ascontiguousarray(np.dstack([a, np.full(a.shape[:2], 255, "u1")]))
    sf = skia.Surface(b, colorType=skia.kRGBA_8888_ColorType)
    c = sf.getCanvas()
    c.scale(k, -k)
    c.translate(-x0, -y1)
    q = rnd(31)
    X_, Y_ = x0, x0 + a.shape[1] / k
    lo, hi = y1 - a.shape[0] / k, y1
    for i, x in enumerate(np.arange(math.floor(X_ / 3) * 3, Y_, 3.0)):  # плиты 3 × 2 чуть разного тона
        for j, y in enumerate(np.arange(math.floor(lo / 2) * 2, hi, 2.0)):
            c.drawRect(skia.Rect.MakeXYWH(x, y, 3, 2), pt("9fb8ec" if q.random() < 0.5 else "0a1436", q.uniform(0.0, 0.10)))
    for x in np.arange(math.floor(X_ / 3) * 3, Y_, 3.0):
        c.drawLine(x, lo, x, hi, pt("0a1334", 0.75, 0.045)), c.drawLine(x + 0.035, lo, x + 0.035, hi, pt("6f8cc8", 0.35, 0.018))
    for y in np.arange(math.floor(lo / 2) * 2, hi, 2.0):
        c.drawLine(X_, y, Y_, y, pt("0a1334", 0.75, 0.045)), c.drawLine(X_, y - 0.035, Y_, y - 0.035, pt("6f8cc8", 0.35, 0.018))
    for _ in range(90):  # трещины
        x, y, d = q.uniform(X_, Y_), q.uniform(lo, hi), q.uniform(0, 6.3)
        P = [(x, y)]
        for _ in range(int(q.integers(4, 11))):
            d += q.normal(0, 0.5)
            P.append((P[-1][0] + 0.18 * cos(d), P[-1][1] + 0.18 * sin(d)))
        pa = skia.Path()
        pa.moveTo(*P[0])
        for p_ in P[1:]:
            pa.lineTo(*p_)
        c.drawPath(pa, pt("0a1334", 0.8, q.uniform(0.012, 0.03)))
    for _ in range(26):  # масло
        x, y, r = q.uniform(X_, Y_), q.uniform(lo, hi), q.uniform(0.15, 0.6)
        for _ in range(7):
            c.drawPath(ell(x + q.normal(0, r * 0.5), y + q.normal(0, r * 0.3), r * q.uniform(0.3, 0.8), r * q.uniform(0.2, 0.5)), pt("0c1533", 0.28, blur=0.03))
    for s_ in (-1, 1):  # следы гусениц там, где танк ездил
        for x in np.arange(X_, 7.5, 0.16):
            c.drawRect(skia.Rect.MakeXYWH(x, s_ * 1.36 - 0.24, 0.085, 0.48), pt("8fa6d8", q.uniform(0.06, 0.22)))
    for _ in range(2600):  # камешки и пыль
        x, y, r = q.uniform(X_, Y_), q.uniform(lo, hi), q.uniform(0.006, 0.024)
        c.drawPath(ell(x, y, r * 1.4, r), pt("9db4e4" if q.random() < 0.6 else "0c1638", q.uniform(0.3, 0.8)))
    for _ in range(420):  # трава в швах
        x, y = (round(q.uniform(X_, Y_) / 3) * 3, q.uniform(lo, hi)) if q.random() < 0.5 else (q.uniform(X_, Y_), round(q.uniform(lo, hi) / 2) * 2)
        for _ in range(5):
            a_, l = q.uniform(0, 6.3), q.uniform(0.03, 0.11)
            c.drawLine(x, y, x + l * cos(a_), y + l * sin(a_), pt("4f8a86" if q.random() < 0.6 else "2f5a72", 0.9, 0.012))
    sf.flushAndSubmit()
    return b[..., :3].copy()


def init():
    if _D:
        return _D
    D = _D

    def fill(tx):
        traktor.fill(tx)
        korova.fill(tx)
        tx.add("planks", 9, 7, t02.planks, 110)
        tx.add("tilesv", 8, 4, t02.tilesv, 90)
        Me.fill(tx)
        tx.add("pashnya", 26, 22.6, pashnya, SKK)

    P = tankr.init()
    if "pl11" not in P:
        S_ = P["S"]
        P["pl"].GT = S_["GT"] = beton(S_["GT"], *S_["gt"][:3])
        P["pl11"] = 1
    f, g = t02.field(), t02.farm()
    tx, a = atlas_plus(fill, 6000)
    gt = zemlya()
    D["sky"] = nebo11.vse()
    D["pls"] = []
    for q in (f["pl"], g["pl"], P["pl"]):
        p = Place.__new__(Place)
        p.__dict__.update(q.__dict__)
        p.TX, p.GT, p.gt = a, gt, np.array([X0, Y1, GK, q.gt[3]])
        D["pls"].append(p)
    so = pashnya_()
    x, y, k, _, _ = tx.r["pashnya"]
    so["U"] = np.stack([x + (so["V"][:, 0] - SX0) * k, y + (SY1 - np.where(so["V"][:, 1] < -9.4, -18.8 - so["V"][:, 1], so["V"][:, 1])) * k], 1)  # ближе рисунок отражён: без шва
    so["G"] = np.full(len(so["T"]), SOILT)
    D["f"] = dict(soil=so, far=f["far"], body=traktor.body(tx), wheel=f["wheel"], more=Me.pole(tx))
    q = rnd(9)
    G_ = Geo()
    for i in range(23000):  # луг: у камеры мельче и гуще
        near = i % 3 > 0
        x, y = (q.uniform(-6.4, 6.2), q.uniform(-13.0, 1.5)) if near else (q.uniform(-10.4, 10.6), q.uniform(-8.4, 11))
        h = q.uniform(0.10, 0.30) * (0.62 + 0.38 * cl((y + 13.0) / 8.0))
        m = (t02.GRS, t02.GRSD, Me.GRSL)[int(q.integers(0, 9)) // 4]
        b, w = q.uniform(-0.05, 0.05), 0.014 if near else 0.024
        for a_ in (-0.07, 0.0, 0.06):
            G_.face([(x + a_ - w, y, 0), (x + a_ + w, y, 0), (x + a_ * 2.6 + b, y + 0.04, h * q.uniform(0.7, 1.1))], m)
    D["g"] = dict(grass=G_.done(), barn=t02.barn(tx), cow=korova.build(tx), more=Me.ferma(tx))
    D["a"] = Me.chast(tx)
    return D


_SK = {}


def nebo(w):
    """Небо: 0 — день, 1 — закат, 2 — ночь."""
    w = round(cl(w, 0, 2) * 20) / 20
    a = _D["sky"]
    if w in (0.0, 1.0, 2.0):
        return a[int(w)]
    if w not in _SK:
        if len(_SK) > 5:
            _SK.pop(next(iter(_SK)))
        i = int(w)
        _SK[w] = cv2.addWeighted(a[i], 1 - (w - i), a[i + 1], w - i, 0)
    return _SK[w]


def mesto(w):
    """Свет, туман и небо между двумя участками."""
    P = _D["pls"]
    i = min(1, int(cl(w, 0, 2)))
    k = cl(w - i)
    a, b = P[i], P[i + 1]
    p = Place.__new__(Place)
    p.__dict__.update((b if k > 0.5 else a).__dict__)
    p.SK = nebo(w)
    p.L = unit(a.L * (1 - k) + b.L * k)
    p.fog = a.fog * (1 - k) + b.fog * k
    p.gt = a.gt * (1 - k) + b.gt * k
    p.tn = np.asarray(a.tn[:3]) * (1 - k) + np.asarray(b.tn[:3]) * k
    return p


def sst(t, a, b):
    k = cl((t - a) / (b - a))
    return k * k * k * (k * (6 * k - 15) + 10)


def put_field(X, t, H):
    """Поле: трактор буксует и забрасывает домик грязью."""
    d = _D["f"]
    S = Sh(X, OF)
    S.add(d["soil"]).add(d["far"]).add(d["more"])
    t02.clods(S, 260)
    q = rnd(21)
    for i in range(150):  # комья у камеры и вдоль колеи
        x, y, k = q.uniform(-4.5, 5.5), q.uniform(-11.5, -1.5), q.uniform(0.03, 0.15) * (1.0 if i % 7 else 1.5)
        S.ball(t02.SOIL if i % 2 else t02.SOILD, (x, y, 0.12 + 0.4 * k), k)
    Me.vorony(S, t, GO)
    go_ = io_(t, GO, GO + 0.16) * (1 - 0.7 * io_(t, H1[0] + 0.1, H1[1]))
    spin = 60 * (t - F0) + 980 * max(0.0, t - GO - 0.05) * go_
    M = t02.FM @ T_(-0.16 * in_(t, GO, G0, 1.5), 0, 0)
    traktor.put(S, d, M, spin, 0.5 + 0.9 * go_, t, go_)
    t02.puffs(S, (M @ np.array([-2.10, -0.36, 4.06, 1]))[:3], (0.55, -0.05, 0.5), t, F0 - 0.8, 46, SMK, (0.15, 0.30), 1.9, 0.045, 1.05, 5, (1.3, 0.2), lambda b: 0.25 + 0.75 * io_(b, GO - 0.05, GO + 0.1))
    if H is not None:
        t02.spray(S, M, t, GO + 0.06, G0 - 0.05, T_(*-OF) @ H)
    t02.dustring(S, FH - OF, t, HIT, DST, 1.25, 46, 3, 0.7)
    q = rnd(5)
    for i in range(22):
        a, v, w, r = q.uniform(0, 2 * pi), q.uniform(1.5, 4.5), q.uniform(1.5, 4.5), q.uniform(0.03, 0.09)
        u = t - HIT
        if 0 < u < 0.8:
            S.ball(MUDD, FH - OF + np.array([1.7 * cos(a) + v * u * cos(a), 1.2 * sin(a) + v * u * sin(a), 0.1 + w * u - 6 * u * u]), r)


def lick(t):
    """Насколько язык высунут и где он на стене."""
    a = k = 0.0
    for a0, a1 in LK:
        if a0 - 0.16 < t < a1 + 0.14:
            a = io_(t, a0 - 0.16, a0 - 0.02) * (1 - io_(t, a1 - 0.02, a1 + 0.14))
            k = io_(t, a0, a1)
    return (0.0, 0.0) if BARE[0] else (a, k)


CS = 3.1


def put_farm(X, t, H):
    """Ферма: корова тянется к стене и ведёт языком снизу вверх."""
    d = _D["g"]
    S = Sh(X, OG)
    S.add(d["grass"]).add(d["barn"], T_(3.6, 14.0, 0) @ R_("z", -9)).add(d["more"])
    Me.kury(S, t)
    a, k = lick(t)
    y = sst(t, *H2)
    dn = 1 - io_(t, H1[0] + 0.20, H1[1] + 0.06)
    lo, hi = np.array(LICK[0]), np.array(LICK[1])
    G = T_(*-OG) @ H if H is not None else None
    if G is None or y > 0.02 or dn > 0.02:  # домика рядом нет: корова смотрит туда, где он был
        G = T_(*(GH - OG)) @ R_("z", 21) @ S_(tankr.R.HS)
    at_ = lambda u: (G @ np.array([*(lo + (hi - lo) * u), 1]))[:3]
    n = unit(G[:3, :3] @ np.array([-1.0, 0, 0]))
    side = unit(G[:3, :3] @ np.array([0, 1.0, 0]))
    up = unit(G[:3, :3] @ np.array([0, 0, 1.0]))
    nod = 27 - 20 * k * a - 7 * (1 - a) + 1.0 * sin(t * 2.2)
    far = 0.80 + 0.32 * (1 - a) + 1.0 * dn
    tgt = at_(0.12 + 0.70 * k * a) + n * far + np.array([0, 0.10, 0.02])
    O = R_("z", -5 - 6 * y) @ S_(CS)
    Hr = O @ R_("y", nod)
    pol = tgt - Hr[:3, :3] @ korova.MOUTH
    Hd = T_(*pol) @ Hr
    if 'st' not in d:  # где стоят копыта: по спокойному положению у стены
        G0_ = T_(*(GH - OG)) @ R_('z', 21) @ S_(tankr.R.HS)
        p0 = (G0_ @ np.array([*(lo + (hi - lo) * 0.45), 1]))[:3] + unit(G0_[:3, :3] @ np.array([-1.0, 0, 0])) * 0.9
        d['st'] = p0 - (R_('z', -5) @ S_(CS) @ R_('y', 18))[:3, :3] @ korova.MOUTH
    B = korova.telo(d['st'], CS, -5 - 3 * y)
    korova.put(S, d["cow"], Hd, t, B, 2 + 7 * a + 1.5 * (1 - a) * max(0.0, sin(t * 9)))
    if a > 0.03:
        b0 = (Hd @ np.array([0.24, 0, -0.205, 1]))[:3]
        b1 = (Hd @ np.array([0.47, 0, -0.232, 1]))[:3]
        c0 = at_(0.02 + 0.80 * k) + n * 0.10
        c1 = c0 + up * 0.62
        m = (b1 + c0) / 2 - up * 0.10
        K_ = np.array([b0, b1, mix(tuple(b1), tuple(m), a), mix(tuple(b1), tuple(c0), a), mix(tuple(b1), tuple((c0 + c1) / 2 + n * 0.015), a), mix(tuple(b1), tuple(c1 + n * 0.03), a)])
        from scipy.interpolate import PchipInterpolator as Pi

        u = np.array([0, 0.24, 0.42, 0.60, 0.80, 1.0])
        s = np.linspace(0, 1, 34)
        P = Pi(u, K_)(s)
        lat = Hd[:3, :3] @ np.array([0, 1.0, 0]) / CS
        W_ = lat[None] * (1 - np.clip((s - 0.2) / 0.35, 0, 1))[:, None] + side[None] * np.clip((s - 0.2) / 0.35, 0, 1)[:, None]
        S.add(korova.tongue(P, W_, 0.34 * (0.6 + 0.4 * a), 0.085))
    # слюна: нити тянутся за языком и капли по чистой полосе
    if t > LK[0][0] + 0.1 and H is not None and y < 0.5:
        q = rnd(4)
        for i in range(16):
            b = LK[0][0] + 0.12 + 0.055 * i
            v = t - b
            if 0 < v < 0.9:
                p = at_(0.15 + 0.75 * q.random()) + n * 0.10 + side * q.uniform(-0.35, 0.35)
                S.ball(korova.GLN, p - up * (0.25 * v + 1.9 * v * v), 0.040 * (1 - 0.6 * v))
    S.light((3.4, 11.8, 4.6), "ffc878", 9.0, 0.9)


def domik(t):
    """Где домик: ставят на пашню → на луг к корове → в часть. Место, поворот, качание, приседание."""
    if t < H1[0]:
        z = 15.0 * (1 - out(t, F0 + 0.01, HIT, 1.35)) if t < HIT else 0.0
        hits = io_(t, HIT + 0.22, HIT + 0.42)
        return FH + [0.10 * hits, 0, z], 27, 2.2 * sin(t * 41) * hits + 5.0 * spring(t, HIT + 0.30, 20, 5), 0.8 * spring(t, HIT, 34, 9)
    a, k = lick(t)
    push = max(0.0, sin(pi * min(1, k * 1.1))) * a
    big = io_(t, LK[1][0], LK[1][1])
    if t < H2[0]:
        u = sst(t, *H1)
        p = FH * (1 - u) + GH * u + [0.10 + 0.10 * push * (1 + 2 * big), 0, 4 * 4.6 * u * (1 - u) + 0.14 * push * (1 + 1.5 * big)]
        if t < H1[1] + 0.05:
            return p, 27 - 6 * u, 17 * sin(2 * pi * u), 0.0
        return p, 21, 3.5 * push * (1 + 1.4 * big) + 9 * spring(t, H1[1], 18, 6), 0.0
    u = sst(t, *H2)
    p = GH * (1 - u) + AH * u + [0, 0, 4 * 5.2 * u * (1 - u)]
    return p, 21 - 11 * u, 17 * sin(2 * pi * u) + 9 * spring(t, H2[1], 18, 6) * (t > H2[1]), 0.0


def okeys():
    a, b = OF, OG
    # дом и тот, кто его портит, видны целиком: камера стоит чуть дальше, чем раньше
    K = [(F0 - 0.3, a + [1.0, -13.0, 2.1], a + [0.15, 0, 3.4], 52, -1.5), (F0 + 0.25, a + [0.95, -12.5, 1.7], a + [0.35, 0, 3.15], 51, -1.0), (H1[0], a + [0.80, -11.4, 1.3], a + [0.55, 0, 2.95], 51, 0.6)]
    m = (H1[0] + H1[1]) / 2
    K += [(m, (a + b) / 2 + [0.4, -14.2, 3.4], (a + b) / 2 + [1.4, 0, 4.0], 52, -2.0)]
    K += [(H1[1] + 0.06, b + [-0.35, -13.3, 2.05], b + [-0.70, 0, 3.35], 50, 0.6), (H2[0], b + [-0.60, -12.1, 1.70], b + [-0.60, 0, 3.15], 49, -0.6)]
    return K


KF = None


def kamera(t):
    global KF
    if VID[0]:
        return VID[0]
    KF = KF or okeys()
    m = (H2[0] + H2[1]) / 2
    f = FR(t)
    if t < H2[0]:
        return cam(t, KF)
    v = tankr.cam(max(f, FR(H2[1])) if t < H2[1] else f)
    if t >= H2[1] + 0.02:
        return v
    K = [KF[-2], KF[-1], (m, (OG + np.array([-5.0, 0, 0])) / 2 + [2.0, -15.4, 4.2], (OG + np.array([-5.0, 0, 0])) / 2 + [3.6, 0, 4.2], 50, 2.0), (H2[1] + 0.02, np.asarray(v[0]), np.asarray(v[1]), v[2], v[3])]
    return cam(t, K)


def gryaz(t):
    return 0.66 * io_(t, HIT + 0.14, H1[0] + 0.05) if t < A0 + 0.5 else 0.60


def merge(p, h):
    """Доложить кучу h в уже собранную сетку танка."""
    if h.V:
        q, (P, N, T, G, U) = h.done(), p.X
        p.X = np.concatenate([P, q[0]]), np.concatenate([N, q[1]]), np.concatenate([T, q[2] + len(P)]).astype("i4"), np.concatenate([G, q[3]]).astype("i4"), np.concatenate([U, q[4]])
    p.B, p.K, p.LT = list(p.B) + h.B, list(p.K) + h.K, list(p.LT) + h.LT


PYL_ = mat2("8c98c8", "66729f", "3c4674", "262e54", "b4c0ea", "5c689c", hard=0, hiw=0.0, line=0)


def melkaya_pyl(P):
    """Крупные «ватные» шары пыли и дыма → много мелких и тёмных, ниже к земле."""
    B, K = [], []
    q = rnd(5)
    for b, m in zip(P.B, P.K):
        x, y, z, r, *c = b
        u = q.random((9, 4))
        if r < 0.10:
            B.append(b), K.append(m)
            continue
        niz = z < 1.6  # у земли пыль стелется
        n = 9 if r > 0.30 else 5
        for a, e, g, w in u[:n]:
            al, k = 2 * pi * a, r * (0.35 + 0.75 * e)
            zz = z * (0.42 if niz else 1.0) + (0.30 * r * g if niz else r * 0.7 * (g - 0.5))
            B.append((x + k * cos(al), y + k * sin(al), max(0.02, zz), r * (0.15 + 0.17 * w), *c)), K.append(PYL_)
    P.B, P.K = B, K


def vystrel(c, f, view, mz, W_):
    """Выстрел: звезда у дула, кольцо дыма, тёплый отсвет. Кадр целиком не заливает: танк и двор видны всё время."""
    R = tankr.R
    n = f - R.BANG
    if f > 197:  # под танком темно
        c.drawRect(skia.Rect.MakeWH(4000, 4000), pt("070d26", io_(f, 197, 206) * 0.97))
    if not 0 <= n < 8:
        return
    q = W_ / W
    x, y, w = view.to2d(mz)
    if w <= 0:
        return
    late = f >= R.CUTF
    z = (1 - io_(n, 3.0, 6.4)) if late else (0.45 + 0.55 * out(n, 0, 1.6, 2))
    r1, r2 = (430, 290) if late else (640, 430)
    if z < 0.02:
        return
    e = rnd(5)
    for i in range(18):  # дым кольцом
        a = 2 * pi * i / 18 + e.uniform(-0.1, 0.1)
        d, r = r1 * q * z * e.uniform(0.62, 0.86), r1 * q * z * e.uniform(0.13, 0.24)
        X_, Y_ = x + d * cos(a), y + d * sin(a) * 0.9
        c.drawCircle(X_, Y_, r * 1.07, pt("262e54", 0.9)), c.drawCircle(X_, Y_, r, pt("66729f")), c.drawCircle(X_ - r * 0.2, Y_ - r * 0.25, r * 0.66, pt("8c98c8"))
    c.drawPath(R.star(x, y, r1 * z * q, 15, 5, 0.42, 0.2), pt("ff8a2c"))
    c.drawPath(R.star(x, y, r2 * z * q, 13, 6, 0.45), pt("ffd45c")), c.drawPath(R.star(x, y, r2 * 0.66 * z * q, 11, 7, 0.5), pt("fff6d2"))
    c.drawCircle(x, y, 1500 * q, skia.Paint(AntiAlias=True, Shader=skia.GradientShader.MakeRadial((float(x), float(y)), 1500 * q, [C("ffb45c", 0.42 * z), C("ff8a3c", 0.16 * z), C("ff8a3c", 0.0)], [0, 0.45, 1]), BlendMode=skia.BlendMode.kScreen))


tankr.R.over = vystrel


def mir(t):
    D = init()
    f = FR(t)
    sh = shake(t, [(HIT, 0.07, 3.0), (LK[1][0] + 0.2, 0.03, 4.0)])
    if GO < t < H1[1]:
        sh = sh + 0.018 * io_(t, GO, GO + 0.16) * np.array([sin(t * 83), 0, sin(t * 97)])
    done = cl((t - LK[0][0]) / (LK[0][1] - LK[0][0]))
    lk = (*LICK, LW, max(0.02, done)) if done > 0 else None
    late = f >= tankr.R.CUTF
    if t >= H2[1] + 0.35:  # дальше — сама сцена с танком, на своей подробной земле
        h = Heap()
        h.add(D["a"])
        if VID[0]:
            r = tankr.scene(f, house=(T_(0, 0, -900), T_(0, 0, -900), 0.0), view=VID[0])
        else:
            r = tankr.scene(f)
        melkaya_pyl(r[1])
        merge(r[1], h)
        H = tankr.R.house_m(f)[0]
        p = r[0]
        p.TX, p.SK = D["pls"][2].TX, D["sky"][2]
        sm = smear(H, 0.60, (-0.80, -0.60, 0.10), (*LICK, LW, 1.0), 1.0 if late else 0.0)
        sm[32] = 0.30
        return (dirty(p, sm), *r[1:])
    P, yaw, sw, sq = domik(t)
    E, at_, fv, ro = kamera(t)
    X = Heap()
    H = hold(Heap() if BARE[0] else X, P, yaw, sw, 1.0, sq)
    w = 0.0 if t < H1[0] else sst(t, *H1) if t < H2[0] else 1 + sst(t, *H2)
    if E[0] < -40.5:
        put_field(X, t, None if BARE[0] else H)
    if -50 < E[0] < -14.0:
        put_farm(X, t, None if BARE[0] else H)
    pl = mesto(w)
    sm = smear(H, gryaz(t), (-0.80, -0.60, 0.10), lk)
    sm[32] = 0.30
    foc = np.array([E[0] - 0.2, 0.0, 1.2])
    v = (np.asarray(E) + sh * 0.4, np.asarray(at_) + sh, fv, ro)
    if E[0] > -36 and t > A0 - 0.3:
        X.add(D["a"])
        r = tankr.scene(max(f, 87.0), house=(T_(0, 0, -900), T_(0, 0, -900), 0.0), view=v, smoke=False)
        merge(r[1], X)
        return dirty(pl, sm), r[1], v, (tuple(foc + [0, -2.0, 0]), 14.0), r[4], None
    return dirty(pl, sm), X, v, (tuple(foc), 10.5), None, None


mir.build = lambda: (init(), nebo(0))


# ------------------------------------------------------------ подписи поверх
def top(c, t):
    for i, (a, b) in enumerate(((F0 + 0.10, H1[0] + 0.12), (H1[1] - 0.10, H2[0] + 0.12), (H2[1] - 0.12, at("часть") - 0.05))):
        if a < t < b:
            tagline(c, i + 1, NAMES[i], 70, 236, out(t, a, a + 0.16, 2.5) * (1 - io_(t, b - 0.08, b)))
    vybor(c, t)
    for a, b, s in ((T3, T2, "3"), (T2, T1, "2"), (T1, OUT - 0.10, "1")):
        if a - 0.02 <= t < b - 0.02:
            u = t - a + 0.02
            z = 1 + 0.35 * exp(-u * 16)
            al = 1 - io_(t, b - 0.12, b - 0.03)
            c.save()
            c.translate(W / 2, 470)
            c.scale(z, z)
            c.drawCircle(0, 0, 150, pt("070d26", 0.35 * al, blur=30))
            c.drawArc(skia.Rect.MakeLTRB(-132, -132, 132, 132), -90, 360 * (1 - cl(u / (b - a))), False, pt("ffd23c", al, 12))
            dig(c, s, 130, pt("ffffff", al))
            c.restore()


_C = {}
CWp, CHp = 268, 176  # карточка выбора в точках


def vybor(c, t):
    """Три участка рядом: картинка, номер, имя. Щёлкают по очереди и держатся до ответа."""
    a0, e = at("часть") + 0.02, OUT - 0.42
    if not a0 < t < e:
        return
    if not _C:
        for i, im in enumerate(vidy()):
            _C[i] = pic(im)
    for i in range(3):
        a = a0 + 0.09 * i
        k = out(t, a, a + 0.22, 2.6) * (1 - io_(t, e - 0.14, e))
        if k <= 0:
            continue
        x, y = 540 + (i - 1) * 296, 236 - 70 * (1 - k)
        s = 1 + 0.06 * exp(-max(0, t - a) * 9) * sin(max(0, t - a) * 30)
        c.save()
        c.translate(x, y), c.scale(s, s)
        r = rr(-CWp / 2, -CHp / 2, CWp, CHp, 26)
        c.drawPath(rr(-CWp / 2, -CHp / 2 + 8, CWp, CHp, 26), pt("050a20", 0.55 * k, blur=16))
        c.save()
        c.clipPath(r, True)
        c.drawImageRect(_C[i], skia.Rect.MakeXYWH(-CWp / 2, -CHp / 2, CWp, CHp), skia.SamplingOptions(skia.FilterMode.kLinear), skia.Paint(Alphaf=k))
        c.drawRect(skia.Rect.MakeXYWH(-CWp / 2, CHp / 2 - 52, CWp, 52), pt("070d26", 0.78 * k))
        c.restore()
        c.drawPath(r, pt("ffffff", k, 6))
        n = ("ПОЛЕ", "ФЕРМА", "ЧАСТЬ")[i]
        lab(c, n, 0, CHp / 2 - 26, 24, kit.RUSSO(), pt("ffffff", k))
        c.drawCircle(-CWp / 2 + 26, -CHp / 2 + 26, 27, pt("ffd23c", k)), c.drawCircle(-CWp / 2 + 26, -CHp / 2 + 26, 27, pt("070d26", k, 4))
        lab(c, str(i + 1), -CWp / 2 + 26, -CHp / 2 + 27, 32, kit.RUSSO(), pt("0d1530", k))
        c.restore()


VID = [None]


def vidy():
    """Три маленькие картинки для выбора: трактор, корова, танк — крупно и без домика."""
    V = ((G0 - 0.4, OF + [-4.6, -13.0, 2.2], OF + [-3.0, 0, 2.55], 40, 0), (LK[0][1], OG + [0.4, -11.0, 1.9], OG + [-0.75, 0, 2.0], 36, 0), (QU + 0.42, np.array([-11.5, -5.2, 1.7]), np.array([0.0, 0.4, 2.35]), 50, 0))
    L = []
    for i, (t, E, a, fv, ro) in enumerate(V):
        src = [os.path.join(os.path.dirname(os.path.abspath(__file__)), n) for n in ("mir.py", "melochi.py", "korova11.py", "kraska.py", "nebo11.py")]
        p = os.path.join(os.environ.get("KESH", "/tmp"), f"vid11-{i}-{int(max(map(os.path.getmtime, src)))}.npy")
        if not os.path.exists(p):
            BARE[0], VID[0] = True, (E, a, fv, ro)
            im = go4.paint(t, mir, 0.75, 7).astype("u1")[..., ::-1]
            BARE[0], VID[0] = False, None
            h, w = im.shape[:2]
            d = int(w * CHp / CWp / 2)
            im = cv2.resize(im[h // 2 - d : h // 2 + d], (CWp * 2, CHp * 2), interpolation=cv2.INTER_AREA)
            np.save(p + f".{os.getpid()}.npy", np.ascontiguousarray(im))
            os.replace(p + f".{os.getpid()}.npy", p)
        L.append(np.load(p))
    return L


def cards():
    """Три участка без домика — для плана и для выбора. Первый — точный первый кадр поля."""
    L = []
    for i, (t, z) in enumerate(((F0, 1.0), (G0 + 0.55, 0.5), (QU + 0.42, 0.5))):
        src = [os.path.join(os.path.dirname(os.path.abspath(__file__)), n) for n in ("mir.py", "melochi.py", "korova11.py", "kraska.py")]
        p = os.path.join(os.environ.get("KESH", "/tmp"), f"karta11-{i}-{int(max(map(os.path.getmtime, src)))}.npy")
        if not os.path.exists(p):
            BARE[0] = True
            im = go4.paint(t, mir, z, 7).astype("u1")[..., ::-1]
            BARE[0] = False
            np.save(p + f".{os.getpid()}.npy", np.ascontiguousarray(im))
            os.replace(p + f".{os.getpid()}.npy", p)
        L.append(np.load(p))
    return L


SHOTS = [(mir, 0.0, None)]
DUR = OUT
TITLES = TITLES

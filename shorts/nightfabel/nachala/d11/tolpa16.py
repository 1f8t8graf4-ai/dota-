"""Живая толпа митинга (31.12, «находишь между манекенов»): семь разных людей, вылепленных целиком, — пуховик и вязаная шапка, пальто и каре, худи с кудрями,
парка с мехом, джинсовка с хвостом, дед в кепке, парень с рюкзаком. Лицом в +y, пол z = 0."""
from obsch14 import *
import risunok
from lepka16 import ell_, kap_, smin, smax, lomanaya, shum, setka
from forma import grid, rbox
from osnova import skydome

_T = {}
M_ = lambda a, b, d, e, h=0.05, l=0.35: mat2(a, b, d, e, "dce8ff", b, hard=0, hiw=h, line=l)
KOZ = M_("e0a884", "c48864", "6c4040", "2c181c", 0.05, 0.3)
CV = dict(
    zhel=M_("f0b43c", "c88824", "5c3420", "24140c", 0.12), vinn=M_("a84054", "842c44", "3c1428", "180810"), seryy=M_("8c94a8", "687088", "2c3044", "12141f"), temn=M_("44485c", "2c3044", "141624", "080810"),
    zelen=M_("6c8c5c", "4c6c44", "20301f", "0c140c"), dzhin=M_("6488b8", "44689c", "1c2c50", "0c1428"), korich=M_("94704c", "745238", "342018", "140c0a"), belyy=M_("f0ece4", "ccc4c4", "5c586c", "24222f"),
    krasn=M_("e8505c", "c43848", "5c1828", "240810"), goluboy=M_("6cc0d8", "4898b8", "1c4860", "0c1c28"), bezh=M_("e0c8a0", "bc9f78", "5c4838", "241c18"), chern=M_("302c38", "1c1a26", "0c0a14", "050408"),
    ryzh=M_("c86838", "9c4824", "441c14", "1c0c08", 0.2), rus=M_("a8845c", "806040", "382818", "160f0a", 0.2), kasht=M_("6c4430", "4c2e22", "201210", "0c0706", 0.2), sed=M_("6e6058", "4e423e", "221a1a", "0e0a0a", 0.1))
SVETEX = mat2("f4f8ff", "dce8ff", "a8b8e0", "7888b8", "ffffff", "ffffff", hard=0, hiw=0.0, line=0.0)
SVETR = mat2("ffffff", "e8f0ff", "98a8cc", "485878", "ffffff", "ffffff", hard=0, hiw=0.8, line=0.0)
BUM = mat2("fffaf4", "ece4e0", "9894ac", "484560", "ffffff", "d8d0d4", hard=0, hiw=0.03, line=0.30, tex=1)
RYEK = M_("d8a870", "b08450", "543824", "24170f", 0.1)

RUKI = dict(karman=((0.265, -0.040, 1.120), (0.195, 0.105, 0.930)), vverh=((0.335, 0.050, 1.500), (0.262, 0.085, 1.770)), tel=((0.290, 0.140, 1.250), (0.120, 0.275, 1.560)), plakat=((0.250, 0.060, 1.130), (0.045, 0.235, 1.300)), vniz=((0.250, -0.020, 1.100), (0.262, 0.030, 0.860)))
# куртка, ткань, штаны, голова, цвет головы, руки (левая, правая), прочее
LYUDI = (
    dict(k="puh", c="zhel", s="temn", g="shapka", cg="krasn", r=("karman", "vverh"), v="kasht"),
    dict(k="palto", c="vinn", s="chern", g="kare", cg="rus", r=("plakat", "plakat"), v="rus", sh="bezh"),
    dict(k="hudi", c="goluboy", s="dzhin", g="kudri", cg="ryzh", r=("tel", "tel"), v="ryzh"),
    dict(k="parka", c="zelen", s="chern", g="meh", cg="bezh", r=("vverh", "karman"), v="kasht"),
    dict(k="dzhins", c="dzhin", s="temn", g="hvost", cg="kasht", r=("vniz", "vverh"), v="kasht", sh="krasn"),
    dict(k="palto", c="seryy", s="korich", g="kepka", cg="korich", r=("plakat", "plakat"), v="sed"),
    dict(k="puh", c="krasn", s="dzhin", g="korotko", cg="chern", r=("tel", "vniz"), v="chern", rz="temn"),
)


def chasti(i):
    """Части тела: имя → (краска, функция расстояния)."""
    q = LYUDI[i]
    A = {}
    niz = dict(puh=0.800, palto=0.560, hudi=0.830, parka=0.700, dzhins=0.900)[q["k"]]
    dut = dict(puh=0.022, palto=0.004, hudi=0.010, parka=0.012, dzhins=0.0)[q["k"]]

    def tors(p):
        x, y, z = p[..., 0], p[..., 1], p[..., 2]
        d = smin(ell_(p, (0, 0.0, 1.235), (0.200 + dut, 0.128 + dut, 0.225)), ell_(p, (0, 0.004, 1.000), (0.176 + dut, 0.124 + dut, 0.230)), 0.06)
        d = smin(d, kap_(p, (-0.150, 0.0, 1.372), (0.150, 0.0, 1.372), 0.062 + 0.6 * dut, 0.062 + 0.6 * dut), 0.05)
        t_ = np.clip((1.02 - z) / (1.02 - niz + 1e-3), 0, 1)
        rx, ry = 0.182 + dut + (0.050 if niz < 0.75 else 0.012) * t_, 0.130 + dut + (0.040 if niz < 0.75 else 0.012) * t_
        kol = (np.sqrt((x / rx) ** 2 + (y / ry) ** 2) - 1) * 0.13
        ubr = 0.010 * t_ * np.sin(5 * np.arctan2(y, x) + i) * (niz < 0.75)
        d = smin(d, np.maximum(kol - ubr, np.maximum(z - 1.05, niz - z)), 0.03)
        if q["k"] == "puh":
            d = d - 0.0105 * np.abs(np.sin(pi * (z - 0.80) / 0.082)) ** 0.55 + 0.006
        if q["k"] in ("hudi", "dzhins", "puh"):  # резинка внизу
            d = np.where(z < niz + 0.045, d + 0.010, d)
        if q["k"] == "palto":  # разрез сзади и хлястик
            d = np.maximum(d, -np.maximum(np.abs(x) - 0.004, np.maximum(z - 0.86, y + 0.02)))
        return d + 0.0035 * shum(p, 14, i) + 0.002 * shum(p, 34, i + 5)

    def ruk(p):
        d = 9.0
        for s, nm in zip((-1, 1), q["r"]):
            L, K = (np.array(a) * [s, 1, 1] for a in RUKI[nm])
            S = np.array([s * 0.190, 0.0, 1.362])
            e = lomanaya(p, [tuple(S), tuple(L), tuple(K)], [0.066 + 0.7 * dut, 0.054 + 0.6 * dut, 0.047 + 0.5 * dut], 0.03)
            if q["k"] == "puh":
                e = e - 0.008 * np.abs(np.sin(pi * np.linalg.norm(p - S.astype("f4"), axis=-1) / 0.075)) ** 0.55 + 0.004
            for z0, a in ((0.0, 0.005), (0.035, 0.004), (-0.035, 0.004)):
                e = e - a * np.exp(-(((p[..., 2] - L[2] - z0) / 0.012) ** 2)) * (np.linalg.norm(p - L.astype("f4"), axis=-1) < 0.10)
            d = np.minimum(d, e)
        return d + 0.0025 * shum(p, 26, i + 9)

    A["куртка"] = (q["c"], lambda p: smin(tors(p), ruk(p), 0.022))

    def kisti(p):
        d = 9.0
        for s, nm in zip((-1, 1), q["r"]):
            if nm == "karman":
                continue
            L, K = (np.array(a) * [s, 1, 1] for a in RUKI[nm])
            f = un(K - L)
            if nm == "vverh":  # кулак: костяшки и большой палец
                C_ = K + f * 0.055
                e = ell_(p, tuple(C_), (0.041, 0.036, 0.044))
                for j in range(4):
                    e = smin(e, kap_(p, tuple(C_ + [(-0.026 + 0.0175 * j), -0.024, 0.026]), tuple(C_ + [(-0.026 + 0.0175 * j), -0.034, -0.004]), 0.0105, 0.0100), 0.004)
                e = smin(e, kap_(p, tuple(C_ + [-s * 0.034, -0.020, -0.016]), tuple(C_ + [s * 0.006, -0.040, -0.004]), 0.0120, 0.0100), 0.006)
            else:
                C_ = K + f * 0.050
                e = ell_(p, tuple(C_), (0.036, 0.030, 0.048))
                for j in range(4):
                    e = smin(e, kap_(p, tuple(C_ + f * 0.020 + [(-0.022 + 0.0150 * j), 0.0, 0.0]), tuple(C_ + f * 0.062 + [(-0.024 + 0.0155 * j), 0.012, 0.0]), 0.0098, 0.0085), 0.006)
            d = np.minimum(d, smin(e, kap_(p, tuple(K - f * 0.02), tuple(C_), 0.029, 0.027), 0.015))
        return d

    def golova(p):
        d = smin(ell_(p, (0, 0.022, 1.630), (0.076, 0.096, 0.112)), kap_(p, (0, 0.006, 1.40), (0, 0.012, 1.55), 0.054, 0.052), 0.03)
        for s in (-1, 1):
            d = smin(d, ell_(p, (s * 0.080, 0.012, 1.622), (0.013, 0.022, 0.031)), 0.008)
        return d

    A["кожа"] = (None, lambda p: np.minimum(kisti(p), golova(p)))
    st = lambda p: np.minimum(*[lomanaya(p, [(s * 0.082, 0.0, 0.90), (s * 0.090, 0.010, 0.50), (s * 0.098, -0.004, 0.075)], [0.086, 0.064, 0.056], 0.04) - 0.004 * np.sin(60 * p[..., 2] + 9 * p[..., 0]) * (p[..., 2] < 0.22) for s in (-1, 1)])
    A["штаны"] = (q["s"], st)
    A["ботинки"] = ("chern", lambda p: np.minimum(*[smax(smin(ell_(p, (s * 0.105, 0.070, 0.045), (0.050, 0.110, 0.050)), kap_(p, (s * 0.100, -0.010, 0.05), (s * 0.100, -0.010, 0.12), 0.055, 0.050), 0.03), -p[..., 2], 0.004) for s in (-1, 1)]))
    g = q["g"]
    vol = lambda p, k=1.0: ell_(p, (0, 0.004, 1.646), (0.086 * k, 0.104 * k, 0.108 * k)) + 0.0035 * np.sin(150 * np.arctan2(p[..., 0], -p[..., 1] + 1e-6)) * 0.4 + 0.003 * shum(p, 60, i)
    if g == "shapka":
        def sh(p):
            z, a = p[..., 2], np.arctan2(p[..., 0], p[..., 1])
            d = smax(ell_(p, (0, 0.012, 1.668), (0.092, 0.110, 0.108)), 1.640 - z, 0.006) - 0.0022 * np.cos(42 * a)
            ot = np.maximum(ell_(p, (0, 0.012, 1.655), (0.098, 0.116, 0.150)), np.abs(z - 1.652) - 0.027) - 0.0026 * np.cos(42 * a)
            return np.minimum(d, ot)
        A["шапка"] = (q["cg"], sh)
        A["помпон"] = ("belyy", lambda p: np.linalg.norm(p - np.array([0, 0.0, 1.800], "f4"), axis=-1) - 0.034 - 0.007 * shum(p, 110, 3) - 0.004 * shum(p, 220, 4))
        A["волосы"] = (q["v"], lambda p: smax(vol(p), p[..., 2] - 1.66, 0.004))
        A["шарф"] = ("belyy", lambda p: smin(smax(ell_(p, (0, 0.006, 1.470), (0.100, 0.105, 0.052)), -ell_(p, (0, 0.01, 1.47), (0.05, 0.05, 0.2)), 0.01), lomanaya(p, [(0.045, -0.085, 1.455), (0.060, -0.165, 1.360), (0.056, -0.172, 1.170)], [0.034, 0.030, 0.034], 0.02), 0.02) - 0.002 * np.sin(190 * p[..., 2]))
    elif g == "kare":
        A["волосы"] = (q["cg"], lambda p: smax(smin(vol(p, 1.05), ell_(p, (0, -0.002, 1.565), (0.100, 0.098, 0.105)), 0.03), 1.500 + 0.10 * np.maximum(p[..., 1], 0) - p[..., 2], 0.006) - 0.0035 * np.sin(95 * np.arctan2(p[..., 0], -p[..., 1] + 1e-6)))
        A["шарф"] = (q["sh"], lambda p: ell_(p, (0, 0.004, 1.462), (0.102, 0.104, 0.050)) - 0.004 * np.sin(120 * p[..., 2] + 30 * p[..., 0]))
    elif g == "kudri":
        A["волосы"] = (q["cg"], lambda p: ell_(p, (0, 0.000, 1.655), (0.118, 0.122, 0.126)) - 0.016 * shum(p, 34, 7) - 0.009 * shum(p, 80, 8))
        A["капюшон"] = (q["c"], lambda p: smax(ell_(p, (0, -0.095, 1.425), (0.130, 0.070, 0.085)), -ell_(p, (0, -0.020, 1.500), (0.080, 0.060, 0.080)), 0.02) + 0.003 * shum(p, 24, 2))
    elif g == "meh":
        A["капюшон"] = (q["c"], lambda p: smin(ell_(p, (0, -0.012, 1.632), (0.118, 0.122, 0.142)), ell_(p, (0, -0.045, 1.470), (0.120, 0.088, 0.080)), 0.04) + 0.003 * shum(p, 22, 6))
        A["мех"] = (q["cg"], lambda p: np.sqrt((np.sqrt((p[..., 0] / 0.108) ** 2 + ((p[..., 2] - 1.632) / 0.138) ** 2) - 1) ** 2 * 0.0144 + (p[..., 1] - 0.066) ** 2) - 0.024 - 0.010 * shum(p, 95, 3) - 0.006 * shum(p, 190, 4))
    elif g == "hvost":
        A["волосы"] = (q["cg"], lambda p: smin(vol(p), lomanaya(p, [(0, -0.085, 1.690), (0.0, -0.150, 1.640), (0.012, -0.158, 1.500), (0.020, -0.140, 1.360)], [0.026, 0.034, 0.030, 0.010], 0.02) - 0.004 * np.sin(260 * p[..., 0]), 0.012))
        A["резинка"] = ("krasn", lambda p: np.linalg.norm((p - np.array([0, -0.108, 1.682], "f4")) * np.array([1, 1.5, 1], "f4"), axis=-1) - 0.034)
        A["воротник"] = ("belyy", lambda p: smax(ell_(p, (0, -0.020, 1.430), (0.112, 0.098, 0.062)), -ell_(p, (0, 0.01, 1.50), (0.062, 0.062, 0.12)), 0.012) - 0.007 * shum(p, 70, 1))
        A["швы"] = ("bezh", lambda p: np.maximum(tors(p) - 0.0022, np.minimum(np.abs(p[..., 2] - 1.300) - 0.0016, np.minimum(np.abs(p[..., 2] - 0.952) - 0.0016, np.abs(np.abs(p[..., 0]) - 0.085 + 0.10 * (1.3 - p[..., 2])) - 0.0016) + 0.02 * (p[..., 2] > 1.302))))
    elif g == "kepka":
        A["волосы"] = (q["v"], lambda p: smax(vol(p), p[..., 2] - 1.665, 0.004))
        A["кепка"] = (q["cg"], lambda p: smin(smax(ell_(p, (0, 0.018, 1.690), (0.104, 0.124, 0.062)), 1.672 - p[..., 2], 0.010), smax(ell_(p, (0, 0.140, 1.678), (0.074, 0.070, 0.020)), 0.09 - p[..., 1], 0.01), 0.01) + 0.0012 * np.sin(420 * p[..., 0]) * np.sin(420 * p[..., 1]))
        A["шарф"] = ("vinn", lambda p: ell_(p, (0, 0.004, 1.455), (0.096, 0.098, 0.046)) - 0.004 * np.sin(110 * p[..., 2] - 40 * p[..., 0]))
    else:
        A["волосы"] = (q["cg"], lambda p: smax(vol(p, 0.985), 1.600 - p[..., 2] - 0.4 * p[..., 1], 0.012))
        A["ворот"] = (q["c"], lambda p: smax(ell_(p, (0, 0.002, 1.440), (0.098, 0.096, 0.070)), -ell_(p, (0, 0.012, 1.50), (0.064, 0.064, 0.11)), 0.010))
    if "rz" in q:  # рюкзак: корпус, карман, лямки, петля, светоотражатель
        def rz(p):
            a = np.abs(p - np.array([0, -0.205, 1.180], "f4")) - np.array([0.125, 0.045, 0.175], "f4")
            d = np.linalg.norm(np.maximum(a, 0), axis=-1) + np.minimum(a.max(-1), 0) - 0.035
            b = np.abs(p - np.array([0, -0.275, 1.105], "f4")) - np.array([0.090, 0.012, 0.070], "f4")
            d = smin(d, np.linalg.norm(np.maximum(b, 0), axis=-1) + np.minimum(b.max(-1), 0) - 0.022, 0.006)
            for s in (-1, 1):
                d = np.minimum(d, lomanaya(p, [(s * 0.085, -0.170, 1.345), (s * 0.098, -0.040, 1.452), (s * 0.105, 0.085, 1.400)], [0.018, 0.018, 0.016], 0.01))
            return np.minimum(d, lomanaya(p, [(-0.03, -0.205, 1.385), (0.0, -0.212, 1.425), (0.03, -0.205, 1.385)], [0.007, 0.007, 0.007], 0.004))
        A["рюкзак"] = (q["rz"], rz)
    return A


def chel(i):
    i = i % len(LYUDI)
    if ("ч", i) in _T:
        return _T["ч", i]
    A = chasti(i)
    N = list(A)
    cv = [CV[A[n][0]] if A[n][0] else KOZ for n in N]

    def fn(p):
        return np.minimum.reduce([A[n][1](p) for n in N])

    def kr(V, _):
        D = np.stack([A[n][1](V.astype("f4")) for n in N], 0)
        k = np.array(cv)[D.argmin(0)]
        if "рюкзак" in N:
            z, y = V[:, 2], V[:, 1]
            k = np.where((k == CV["temn"]) & (y < -0.24) & (np.abs(z - 1.245) < 0.011) & (np.abs(V[:, 0]) < 0.13), SVETR, k)
            k = np.where((k == CV["temn"]) & (y < -0.24) & (np.abs(z - 1.172) < 0.005) & (np.abs(V[:, 0]) < 0.098), CV["krasn"], k)
        return k

    _T["ч", i] = setka(fn, ((-0.42, -0.34, -0.002), (0.42, 0.38, 1.90)), 0.0078, kr, f"chel{i}-{repr(LYUDI[i])}-3"[:40].replace(" ", "").replace("'", "").replace(":", "").replace("{", "").replace("/", ""))
    return _T["ч", i]


PLK = ("ЛЕС —|ЛЮДЯМ", "НЕТ|ПОСЁЛКУ!", "НЕ|ПРОДАЁТСЯ", "ГОРОД —|НАШ!")


def plk(c, s):
    """Лист плаката 60×40: бумага на рейке, буквы маркером, рисунок, скотч."""
    c.drawRect(skia.Rect.MakeWH(60, 40), pt("f4ece0"))
    for q_ in range(5):
        c.drawLine(12 * q_ + 5, 0, 12 * q_ + 2, 40, pt("c8bcb4", 0.35, 0.5))
    L = PLK[s].split("|")
    for j, q in enumerate(L):
        z = min(15.5, 43 / max(0.1, lwid(q, 1.0, BLACK())))
        lab(c, q, 30, 12.5 + 16 * j, z, BLACK(), pt("c4242c" if (j + s) % 2 else "2c2440"))
    for x, k in ((4.6, 0.8), (55.6, 0.66)):
        for d in range(3):
            y = 33 - 3.0 * d * k
            c.drawPath(kit.poly([(x, y - 4.2 * k), (x - (3.4 - 0.8 * d) * k, y), (x + (3.4 - 0.8 * d) * k, y)]), pt("2c8448"))
        c.drawLine(x, 33, x, 35.6, pt("6c4428", 1, 1.0))
    c.drawRect(skia.Rect.MakeXYWH(25, 0, 10, 2.6), pt("e8d8a0", 0.9)), c.drawRect(skia.Rect.MakeXYWH(25, 37.4, 10, 2.6), pt("e8d8a0", 0.9))


def mesto18():
    if "pl" not in _T:
        tx = _T["tx"] = Tex(1024, 1024)
        for s in range(4):
            tx.add(f"плк{s}", 60, 40, lambda c, s=s: plk(c, s), 7.5)
        sk, sp = skydome([(0, "0a1024"), (1, "182044")], None, None, horizon="181c40")
        pl = Place(tx.done(), np.full((8, 8, 3), (40, 44, 84), "u1"), (-5, 5, 1.0), sk, sp, L=(-0.70, -0.55, 0.46), fog=(26, 26, 64, 5.0, 26.0, 1, 1), dark=0.55)
        pl.tn = np.array([0.70, 0.70, 0.98, 1.0, 0.5])
        _T["pl"] = pl
    return _T["pl"]


def plakat3(s):
    """Плакат на рейке: ноль — где его держат, рейка по z."""
    if ("пл", s) not in _T:
        mesto18()
        g = Geo()
        rbox(g, (0, 0, 0.42), (0.017, 0.017, 1.34), 0.004, RYEK, n=2)
        rbox(g, (0, -0.012, 1.02), (0.62, 0.006, 0.42), 0.002, CV["bezh"], n=1)
        g.face([(-0.305, -0.0156, 0.815), (0.305, -0.0156, 0.815), (0.305, -0.0156, 1.225), (-0.305, -0.0156, 1.225)], BUM, _T["tx"].full(f"плк{s}"))
        _T["пл", s] = g.done()
    return _T["пл", s]


def telefon3():
    if "тел" not in _T:
        g = Geo()
        rbox(g, (0, 0, 0), (0.080, 0.009, 0.165), 0.004, CV["chern"], n=3), rbox(g, (0, -0.0052, 0), (0.073, 0.001, 0.155), 0.0004, SVETEX, n=1)
        _T["тел"] = g.done()
    return _T["тел"]


# где кто стоит: номер, x, y, поворот, рост, плакат
RYAD = ((0, -0.78, 1.35, 6, 1.02, None), (1, 0.86, 1.55, -8, 0.97, 1), (2, 1.42, 0.95, 10, 0.94, None), (3, -1.42, 0.90, -12, 1.05, None), (4, 0.28, 2.30, 4, 0.98, None), (5, -0.36, 2.55, -3, 1.0, 2), (6, 1.35, 2.45, -6, 1.04, None), (3, 2.05, 1.75, 5, 1.0, None), (1, -1.95, 1.85, 9, 1.0, 3), (2, -1.15, 2.75, 2, 1.02, None), (4, 2.6, 2.9, 0, 1.0, None), (0, 0.85, 3.3, -4, 0.98, None), (6, -2.5, 2.9, 4, 1.0, None), (5, -0.05, 3.7, 6, 1.02, None))


def tolpa(X, t, O, bez=(), eshe=(), bliz=()):
    """Все стоят и дышат: покачиваются, подпрыгивают в такт, кулаки ходят."""
    mesto18()
    for j, (i, x, y, a, k, p) in enumerate(tuple(RYAD) + tuple(eshe)):
        if j in bez:
            continue
        w = 2 * pi * (0.85 + 0.05 * (j % 4)) * t + 1.9 * j
        pr = 0.016 * max(0.0, sin(w)) * (1 if i in (0, 3, 4) else 0.5)
        M = O @ T_(x, y, pr) @ R_("z", a + 3.0 * sin(0.5 * w + j)) @ R_("y", 1.6 * sin(w * 0.5)) @ S_(k)
        X.add(chel(i), M)
        if i == 2 or i == 6:
            K = RUKI["tel"][1]
            s = 1 if i == 2 else -1
            xs = 0.0 if i == 2 else -K[0]
            X.add(telefon3(), M @ T_(xs, K[1] + 0.045, K[2] + 0.095) @ R_("x", -10) @ R_("z", 3 * sin(w)))
            q = (M @ np.array([xs, K[1] - 0.04, K[2] + 0.09, 1]))[:3]
        if p is not None:
            X.add(plakat3(p), M @ T_(0.0, 0.262, 1.335) @ R_("y", 3.5 * sin(0.8 * w)))

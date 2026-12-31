"""Человек целиком из форм, а рисовка прежняя: лицо, костюм и руки — настоящие поверхности сцены, рисунок пера ложится на них сверху.

    m = Obem("shef", nk, yaw=…, P=dict(…), arms=[…])     # всё в осях мира, от камеры не зависит
    m.v_scenu(X)                                          # грани в кучу: глубина, тени и загораживание считает сцена
    pl = holst(D["pl"]); holst_kadr(pl, tq, m)            # рисунок лица и костюма этого кадра — на листе

Мерка — как у плоских людей: подбородок в нуле, единица U, вниз плюс; z — вперёд от оси шеи. Голова рисуется в мерке зеркала (K = 8,2 на единицу).
Черты лица, седина, лацканы и галстук — те же линии ../d10, но из рисунка почти убран нарисованный свет: свет теперь от лампы и окна.
"""
import copy, math
import cv2, numpy as np, skia
from forma import *
import golovy10 as G10, kostyum10 as K10, kist10, ruki10
from risunok import K as KG, Pero, SKIN, mixc, path
from ruki10 import TKAN
from kist import _topo, axes
from ruka import _normals, bend
from ves11 import lokot
from ploskiy import LU, LF, U
import r5 as _r5

HT, TT = 3.6, 21.0  # точек листа в единице головы и в единице костюма
HB, TB = (-112, -152, 112, 124), (-30.0, -3.0, 30.0, 71.0)  # какие части рисунка лежат на листе

_s = lambda a, b, x: (lambda t: t * t * (3 - 2 * t))(np.clip((np.asarray(x, "f8") - a) / (b - a), 0, 1))
_g = lambda x, y, cx, cy, sx, sy: np.exp(-(((x - cx) / sx) ** 2) - ((y - cy) / sy) ** 2)


def _kozha(who):
    q = SKIN[who]
    return mat2(mixc(q["glow"], q["base"], 0.22), mixc(q["base"], q["shade"], 0.10), mixc(q["shade"], q["base"], 0.42), q["line"], "ffe6c4", "d27a62", hard=0, hiw=0.16, line=0.12, tex=1)


MAT = dict(
    shef=dict(
        kozha=_kozha("shef"),
        kist=None,
        volos=mat2("dfe2ec", "b2b5c4", "5c5f76", "34364a", "ffffff", "8a90b0", hard=0, hiw=0.30, line=0.12, tex=1),
        nogot=mat2("ffe6d0", "f4c6ac", "b8786c", "8e4a45", "fff8ea", "f3b394", hard=0, hiw=0.4, line=0.35),
        tkan=mat2("38415f", "2b3350", "141a2c", "090c18", "8b9ac6", "3a4670", hard=0, hiw=0.06, line=0.16, tex=1),
        rub=mat2("ffffff", "e4e0dc", "8a8ea6", "343a56", "ffffff", "b4b6d0", hard=0, hiw=0.06, line=0.14, tex=1),
        gal=mat2("b8527e", "8a3c60", "3c1630", "1c0a18", "f0b8d0", "7a4468", hard=0, hiw=0.25, line=0.14, tex=1),
        pug=mat2("5a6488", "262d48", "0e1220", "080a14", "c0ccf0", "3a4468", hard=0, hiw=0.8, line=0.4),
    ),
)


SHEYA_SV, _SH = set(), {}  # чья шея в тон лицу: в тени подбородка общая кожа уходила в кирпичный


def _sheya(who):
    if who not in _SH:
        q = SKIN[who]
        _SH[who] = mat2(mixc(q["base"], q["mid"], 0.10), mixc(q["base"], q["mid"], 0.55), mixc(q["mid"], q["shade"], 0.38), q["line"], "ffe6c4", q["mid"], hard=0, hiw=0.05, line=0.12)
    return _SH[who]


def _kist(who):
    """Кисть в гамме прежнего рисунка: золотистый ровный тон, тёплая тень, тонкий тёмно-кожаный контур."""
    q = SKIN[who]
    z = 0.45 if who == "shef" else 1.0  # лампа кабинета и так желтит
    g = lambda c, k=0.22: mixc(c, "c8883c", k * z)  # чуть золотистее лица, как было
    return mat2(g(mixc(q["base"], q["hi"], 0.55)), g(q["base"]), g(mixc(q["mid"], q["shade"], 0.45), 0.12), mixc(q["line"], "3a1a14", 0.35), "ffe0b4", g(q["mid"]), hard=0, hiw=0.0, line=1.0)


def _odezh(who, tk, rub, gal, pug, volos):
    q = SKIN[who]
    return dict(
        kozha=_kozha(who),
        kist=_kist(who),
        volos=mat2(*volos, hard=0, hiw=0.30, line=0.12, tex=1),
        nogot=mat2(mixc(q["hi"], "ffffff", 0.10), mixc(q["base"], q["hi"], 0.35), mixc(q["shade"], q["base"], 0.45), q["line"], "fff0dc", "e8a890", hard=0, hiw=0.12, line=0.30),
        tkan=mat2(*tk, hard=0, hiw=0.06, line=0.16, tex=1),
        rub=mat2(*rub, hard=0, hiw=0.06, line=0.14, tex=1),
        gal=mat2(*gal, hard=0, hiw=0.22, line=0.14, tex=1),
        pug=mat2(*pug, hard=0, hiw=0.8, line=0.4),
    )


MAT["shef"]["kist"] = _kist("shef")
MAT["parizh"] = _odezh("parizh", ("a8465c", "84304a", "451628", "240a16", "f0a0a8", "7a3046"), ("ffffff", "e8e0d8", "9a90a0", "443a50", "ffffff", "c0b0c0"),
                       ("5f82c0", "3c5c9a", "1a2c58", "0c1630", "b8d0f4", "4a6cb0"), ("c89a54", "8a5a28", "3c2010", "1c0e08", "ffe8b0", "a87838"), ("eceef6", "c2c6d6", "6a6e86", "3a3d54", "ffffff", "9aa0c0"))
MAT["misha"] = _odezh("misha", ("e6e2ea", "c9cade", "7e86aa", "3c4264", "f6f2ff", "9aa2c8"), ("5b4486", "3a2a5e", "1a1230", "0c081a", "a08cd8", "5a4486"),
                      ("ffe08a", "d49a38", "7a4a14", "3a200a", "fff8d0", "d0983c"), ("f0ecf4", "b8b8cc", "5a5e80", "2c3050", "ffffff", "a0a4c8"), ("5a4038", "3d2a28", "20141c", "120a12", "8a6a58", "4a3430"))
MAT["vadim"] = _odezh("vadim", ("5c86b2", "3a608a", "182c48", "0a1628", "b4d4ec", "3c6490"), ("ffffff", "e2e6ea", "8494ac", "38445c", "ffffff", "b0bccc"),
                      ("d6514c", "a82834", "4a101a", "26080e", "ffb0a0", "9a3038"), ("6b93bd", "2c4c70", "101e34", "080f1c", "c8e0f4", "4a709a"), ("e8b468", "b98049", "643e26", "3a2214", "ffe2a0", "a8683c"))
MAT["maks"] = {**MAT["vadim"], "tkan": mat2("7282b0", "4a5a8a", "1e284e", "0d1330", "ccd8ff", "5c70a8", hard=0, hiw=0.08, line=0.18)}  # твой рукав
OPR = mat2("2c2a34", "15131a", "08070c", "040308", "ffe8d0", "2a2636", hard=0, hiw=0.7, line=0.08)
ZOLO = mat2("ffd890", "d09a44", "6a3f1c", "2a160c", "fff4d0", "a87838", hard=0, hiw=0.9, line=0.2)


# ------------------------------------------------------------ рисунок без нарисованного света
class _Rovno:
    """На время рисования краски света и тени подтянуты к основной: k — сколько прежней светотени осталось."""

    def __init__(s, who, kk=0.45, kt=0.40):
        s.who, s.kk, s.kt = who, kk, kt

    def __enter__(s):
        s.a, s.b = dict(SKIN[s.who]), dict(TKAN[s.who])
        for n in ("hi", "mid", "shade", "deep", "glow"):
            SKIN[s.who][n] = mixc(s.a["base"], s.a[n], s.kk)
        for n in ("hi", "mid", "shade", "deep"):
            TKAN[s.who][n] = mixc(s.b["base"], s.b[n], s.kt if n != "deep" else 0.75)

    def __exit__(s, *_):
        SKIN[s.who].update(s.a), TKAN[s.who].update(s.b)


def _list(w, h, f):
    a = np.zeros((h, w, 4), "u1")
    sf = skia.Surface.MakeRasterDirect(skia.ImageInfo.Make(w, h, skia.kRGBA_8888_ColorType, skia.kPremul_AlphaType), a)
    f(sf.getCanvas())
    sf.flushAndSubmit()
    return a


HW, HH = int((HB[2] - HB[0]) * HT), int((HB[3] - HB[1]) * HT)
TW, TH = int((TB[2] - TB[0]) * TT), int((TB[3] - TB[1]) * TT)


# чем одна сторона лица отличается от другой: (бровь выше, внутренний край, внешний край, глаз шире) слева и справа для зрителя
ZHIV = dict(
    shef=((-1.6, 0.5, 0.9, 1.05), (1.0, -0.4, -0.7, 0.92)), parizh=((1.1, -0.4, -0.8, 0.93), (-2.2, 0.8, 1.2, 1.06)),
    misha=((-2.4, 1.0, 0.7, 1.07), (1.0, -0.4, 0.6, 0.90)), vadim=((-1.3, -1.0, 1.1, 1.05), (0.9, 0.5, -0.4, 0.94)),
)


def _zhivoy_glaz(who, G0):
    def glaz(p, T, s, st, q, pal):
        a, b, c, o = ZHIV[who][s > 0]
        G0(p, T, s, {**st, "by": st.get("by", 0) + a, "bi": st.get("bi", 0) + b, "bo": st.get("bo", 0) + c, "o": st.get("o", 1.0) * o}, q, pal)

    return glaz


def _ris_golovy(who, P):
    """Лицо прямо, без наклона: поворот и кивок делает сама форма. Возвращает рисунок и силуэты (лицо, волосы…)."""
    F, so, g0, C = [], G10.soyuz, G10.glaz, []

    def lov(*q):
        F.append(q)
        return so(*q)

    def f(c):
        c.scale(HT, HT), c.translate(-HB[0], -HB[1])
        st = K10.mimika({**P, "dx": 0})
        b = SKIN[who]["base"]
        if who == "misha":  # очки у него отдельная вещь, на коже их нет
            st = {**st, "shades": None}
        C.append(G10.GOL[who](Pero(c, HT), st, dict(warm=b, rim=b, k=0.0)))

    G10.soyuz, G10.glaz = lov, _zhivoy_glaz(who, g0)
    try:
        with _Rovno(who):
            a = _list(HW, HH, f)
    finally:
        G10.soyuz, G10.glaz = so, g0
    return a, F[0] if F else (C[0],)


def _ris_kostyuma(who, P):
    q = {**P, "_ruk": (-1, 1)}

    def f(c):
        c.scale(TT, TT), c.translate(-TB[0], -TB[1] - K10.PLE)
        b = TKAN[who]["base"]
        K10.odezhda(Pero(c, TT), who, q, dict(warm=b, rim=b, k=0.0))
        if who in ("shef", "zz"):  # узел — отдельная вещь: на нём не должно быть рисунка воротничка
            K10.galstuk(Pero(c, TT), K10.MK[who]["v"], ("36122a", "7c3456", "a85a7e"), pol="b98aa4")

    with _Rovno(who):
        return _list(TW, TH, f)


def _maska(f, w, h, k, ox, oy):
    def g(c):
        c.scale(k, k), c.translate(-ox, -oy)
        f(Pero(c, k))

    return _list(w, h, g)[..., 3].astype("f4") / 255


def _zalit(m):
    """Для точек вне рисунка — ближайшая точка внутри: край формы не остаётся пустым."""
    _, L = cv2.distanceTransformWithLabels((m == 0).astype("u1"), cv2.DIST_L2, 5, labelType=cv2.DIST_LABEL_PIXEL)
    y, x = np.nonzero(m)
    i = np.zeros(L.max() + 1, "i8")
    i[L[y, x]] = y * m.shape[1] + x
    return i[L]


def _probe(A, x, y, ox, oy, k):
    return cv2.remap(A.astype("f4"), ((np.asarray(x) - ox) * k - 0.5).astype("f4"), ((np.asarray(y) - oy) * k - 0.5).astype("f4"), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE).astype("f8")


def _setka(nu, nv, zam=False):
    a = (np.arange(nu - 1)[:, None] * nv + np.arange(nv - (0 if zam else 1))).ravel()
    b = (np.arange(nu - 1)[:, None] * nv + (np.arange(nv - (0 if zam else 1)) + 1) % nv).ravel()
    return np.concatenate([np.stack([a, a + nv, b], 1), np.stack([b, a + nv, b + nv], 1)]).astype("i4")


def _norm(P, zam=False):
    """Нормали гладкой сетки; zam — вторая ось замкнута."""
    du = np.gradient(P, axis=0)
    dv = np.gradient(np.concatenate([P[:, -1:], P, P[:, :1]], 1), axis=1)[:, 1:-1] if zam else np.gradient(P, axis=1)
    n = np.cross(du, dv)
    return n / np.maximum(np.linalg.norm(n, axis=-1, keepdims=True), 1e-12)


def _interp(x, X_, Y_):
    from scipy.interpolate import PchipInterpolator

    return PchipInterpolator(X_, Y_)(np.clip(x, X_[0], X_[-1]))


# ------------------------------------------------------------ голова
PROF = dict(  # профиль: высота → сколько лица впереди оси ушей и сколько затылка позади, единицы головы
    shef=dict(
        y=[-128, -126, -122, -114, -100, -78, -52, -26, 0, 30, 57, 80, 92, 101, 106],
        f=[0, 20, 38, 56, 73, 85, 91, 94, 91, 92, 93, 92, 87, 74, 52],
        b=[0, 30, 52, 72, 90, 104, 111, 111, 106, 93, 78, 64, 56, 50, 44],
    )
)


PROF["vadim"] = dict(
    y=[-114, -112, -108, -100, -88, -70, -48, -24, 0, 28, 52, 74, 86, 94, 100],
    f=[0, 20, 38, 55, 70, 81, 86, 88, 85, 86, 87, 86, 82, 70, 48],
    b=[0, 30, 52, 70, 87, 100, 106, 105, 99, 86, 72, 58, 50, 45, 40],
)
PROF["parizh"] = dict(
    y=[-140, -138, -133, -124, -108, -84, -54, -26, 0, 30, 57, 80, 92, 101, 106],
    f=[0, 20, 39, 57, 73, 83, 87, 89, 86, 87, 88, 87, 83, 70, 48],
    b=[0, 30, 54, 74, 92, 104, 109, 107, 101, 88, 73, 59, 51, 46, 40],
)
PROF["misha"] = dict(
    y=[-110, -108, -103, -94, -80, -60, -40, -20, 0, 30, 56, 78, 90, 99, 104],
    f=[0, 22, 42, 60, 75, 86, 91, 92, 89, 90, 92, 92, 88, 76, 54],
    b=[0, 32, 56, 76, 93, 105, 110, 109, 104, 92, 78, 65, 57, 51, 45],
)
PROBOR = dict(vadim=(36, -92, 9.0, 1.7), shef=(38, -104, 9.0, 1.3), parizh=(-30, -112, 9.0, 1.5))  # пробор: где он, сколько прядей, глубина борозд
NOS = dict(shef=1.0, parizh=1.08, misha=1.12, vadim=0.94)  # насколько выступает нос


def _relef(x, y, J=0.0, who="shef"):
    """Мягкий рельеф лица: нос, глазницы, скулы, губы, подбородок. Без анатомии: гладко и немного."""
    ax = np.abs(x)
    h = 17 * NOS[who] * _s(-22, 27, y) * (1 - _s(29, 43, y))
    z = h * np.exp(-np.power(ax / (7.5 + 8.5 * _s(0, 30, y)), 2.3))
    z += 5.0 * _g(ax, y, 14, 28, 6.5, 6.5)
    z += 4.5 * np.exp(-(((y + 24) / 9.0) ** 2)) * (1 - _s(48, 66, ax))
    z -= 7.0 * _g(ax, y, 31, -1, 17, 11)
    z += 3.4 * _g(ax, y, 31, 0, 12, 7.5)
    z += 5.0 * _g(ax, y, 47, 30, 20, 17)
    z -= 2.4 * np.exp(-(((ax - (19 + 15 * _s(30, 66, y))) / 4.0) ** 2)) * _s(28, 38, y) * (1 - _s(62, 76, y))
    z += 4.5 * _g(x, y, 0, 58 + J * 0.3, 27, 15)
    z -= 2.0 * _g(x, y, 0, 74 + J, 18, 5)
    z += 7.0 * _g(x, y, 0, 89 + J, 21, 11)
    z += 3.0 * _g(ax, y, 52, 74, 17, 16)
    if who == "misha":  # борода гуще кожи
        z += 4.2 * _s(44, 60, y + 9 * np.exp(-((ax / 24.0) ** 2)) - 9 * _s(50, 74, ax)) * (1 - 0.75 * _g(x, y, 0, 59 + J * 0.4, 26, 9))
    return z


_KG = {}
KRUG = {}  # насколько лицо в плане угловатое: 2 — круг, 2.3 — как у Вадима
NIZ_SHEI = ()  # ниже шеи: ещё кольца (высота, ширина, сдвиг), чтобы она уходила в ворот, а не обрывалась краем
GUST, UHO_CHISTO = 1, False  # во сколько раз чаще сетка лица (линия волос без зубцов); ухо чистой кожей, без волос с рисунка
LYS = {"misha"}  # лысые: волос на макушке и затылке нет


def _forma_golovy(who, P):
    """Сетка головы в единицах головы: x вправо, y вниз, z вперёд; U — точки рисунка."""
    a, F = _ris_golovy(who, P)
    J = 6.5 * K10.mimika(P)["mo"]
    k = (who, round(J, 1))
    if k not in _KG:
        m = _maska(lambda p: [p.P("ffffff", q) for q in F], HW, HH, HT, HB[0], HB[1])
        vol = _maska(lambda p: [p.P("ffffff", q) for q in F[1:]], HW, HH, HT, HB[0], HB[1])
        vol = cv2.GaussianBlur(vol, (0, 0), 1.5 * HT)
        r = np.nonzero((m > 0.5).any(1))[0]
        ys = (r + 0.5) / HT + HB[1]
        xl = np.array([np.nonzero(m[i] > 0.5)[0][0] for i in r]) / HT + HB[0]
        xr = np.array([np.nonzero(m[i] > 0.5)[0][-1] + 1 for i in r]) / HT + HB[0]
        gl = lambda q: cv2.GaussianBlur(q.astype("f4").reshape(-1, 1), (0, 0), 1.6 * HT, borderType=cv2.BORDER_REPLICATE).ravel().astype("f8")
        xl, xr = gl(xl), gl(xr)
        A_, C_ = (xr - xl) / 2, (xr + xl) / 2
        # строки: равномерно по длине контура, у макушки чаще
        s = np.r_[0, np.cumsum(np.hypot(np.diff(A_), np.diff(ys)))]
        n = 190 * GUST
        y = np.interp(np.linspace(0, s[-1], n), s, ys)
        w, c = np.interp(y, ys, A_), np.interp(y, ys, C_)
        dv = float(ys[0]) + 126.0  # насколько макушка ниже, чем у шефа
        w[0] = 0.0  # макушка сходится в линию: с просветом там видно нутро головы
        q = PROF[who]
        f, b = _interp(y, q["y"], q["f"]), _interp(y, q["y"], q["b"])
        th = np.linspace(-math.pi / 2, math.pi / 2, 150 * GUST + 1)
        S, C = np.sin(th), np.cos(th)
        e = 2 / KRUG.get(who, 2.3)
        X_ = c[:, None] + w[:, None] * np.sign(S) * np.abs(S) ** e
        Zf = f[:, None] * np.abs(C) ** e
        Y_ = np.repeat(y[:, None], len(th), 1)
        kr = _s(0.02, 0.45, C)[None]
        Zf = Zf + _relef(X_, Y_, J, who) * kr * _s(-118, -100, Y_)
        v_ = np.maximum(_probe(vol, X_, Y_, HB[0], HB[1], HT), _s(-108 + dv, -114 + dv, Y_) if who not in LYS else 0.0)  # у самой макушки край рисунка размыт, но это волосы, а не кожа
        Pf = np.stack([X_, Y_, Zf], -1)
        N = _norm(Pf)
        if N[95 * GUST, 75 * GUST, 2] < 0:
            N = -N
        pr = 0.0
        if who in PROBOR:  # пряди: неглубокие борозды от пробора, форма ловит свет, и причёска не похожа на шлем
            x0, y0, kol, gl_ = PROBOR[who]
            fi = np.arctan2(Y_ - y0, (X_ - x0) * 0.9)
            r_ = np.hypot(X_ - x0, Y_ - y0)
            z_ = kol * fi + 0.9 * np.sin(r_ * 0.045 + 2.1 * fi)
            pr = gl_ * ((np.abs(np.cos(z_)) ** 0.7 - 0.72) + 0.35 * np.cos(2.7 * z_ + 1.3)) * _s(10, 46, r_)
        Pf = Pf + N * ((5.0 + pr) * v_ * _s(0.05, 0.75, C)[None] * _s(y[0], y[0] + 26, y)[:, None])[..., None]  # волосы толще кожи, силуэт прежний
        # низ челюсти уходит под подбородок к шее
        niz = []
        for u in np.linspace(0, 1, 9)[1:]:
            niz.append(np.stack([c[-1] + (X_[-1] - c[-1]) * (1 - 0.55 * u), np.full(len(th), y[-1] + 2.2 * math.sin(u * math.pi / 2)), Zf[-1] * (1 - u) + 6 * u], -1))
        Pf = np.concatenate([Pf, np.array(niz)])
        tb = np.linspace(math.pi / 2, 3 * math.pi / 2, 81)
        S, C = np.sin(tb), np.cos(tb)
        Xb = c[:, None] + w[:, None] * np.sign(S) * np.abs(S) ** (2 / 2.1)
        Pb = np.stack([Xb, np.repeat(y[:, None], len(tb), 1), -b[:, None] * np.abs(C) ** (2 / 2.1)], -1)
        niz = np.repeat(np.zeros_like(v_[-1:]), 8, 0)
        _KG[k] = Pf, Pb, np.concatenate([v_, niz]), _zalit(cv2.erode((m > 0.98).astype("u1"), np.ones((5, 5), "u1"))), dv
    Pf, Pb, vv, zi, dv = _KG[k]
    al = a[..., 3]
    b_ = a.reshape(-1, 4)[zi]
    b_ = np.where((al > 250)[..., None], a, b_)  # уши вне силуэта головы остаются своими
    b_[..., 3] = 255
    yy = np.arange(HH) / HT + HB[1]  # на макушке пряди сошлись бы в точку: там рисунок плавно расплывается в ровную седину
    j = int((-88 + dv - HB[1]) * HT)
    e = _s(-94 + dv, -110 + dv, yy[:j])[:, None, None]
    b_ = b_.copy()
    b_[:j, :, :3] = (b_[:j, :, :3] * (1 - e) + cv2.GaussianBlur(b_[: j + 60, :, :3], (0, 0), 11 * HT)[:j] * e).astype("u1")
    return Pf, Pb, vv, b_, dv


def _uho(sd):
    """Ухо: раковина с валиком по краю, чуть отведена назад."""
    z = path([(-9, -17), (12, -34, 19, -16, 10, 5), (5, 23, -8, 22, -9, 16)])
    m = skia.PathMeasure(z, True)
    n = 56
    B = np.array([(lambda q: (q.x(), q.y()))(m.getPosTan(m.getLength() * i / n)[0]) for i in range(n)])
    c = np.array([2.0, -4.0])
    R = np.r_[np.linspace(0, 1, 15), 1.03, 1.0, 0.92, 0.7]
    V = []
    for i, r in enumerate(R):
        p = c + (B - c) * r
        if i < 15:
            h = 5.2 * np.exp(-(((r - 0.86) / 0.13) ** 2)) - 3.0 * np.exp(-((r / 0.52) ** 2))
        else:
            h = (0.5, -3.0, -5.0, -6.0)[i - 15]
        x, y = p[:, 0] * 1.08, p[:, 1] * 1.08 + 14
        V.append(np.stack([sd * (80 + x), y, -2 + h - 0.62 * (x + 9)], -1))
    return np.array(V)


# ------------------------------------------------------------ костюм
def _krai(z, n):
    """Контур z по строкам: высота, левый и правый край. Строки у концов чаще."""
    p = path(z)
    m = skia.PathMeasure(p, True)
    L = m.getLength()
    q = np.array([(lambda a: (a.x(), a.y()))(m.getPosTan(L * i / 900)[0]) for i in range(900)])
    q = np.concatenate([q, q[:1]])
    a, b = q[:-1], q[1:]
    y0, y1 = q[:, 1].min(), q[:, 1].max()
    t = np.linspace(0, math.pi, n)
    y = y0 + (y1 - y0) * (0.35 * (1 - np.cos(t)) / 2 + 0.65 * np.linspace(0, 1, n))
    y = np.clip(y, y0 + 0.004, y1 - 0.004)
    l, r = [], []
    for v in y:
        k = np.nonzero((a[:, 1] - v) * (b[:, 1] - v) <= 0)[0]
        d = b[k, 1] - a[k, 1]
        x = a[k, 0] + (b[k, 0] - a[k, 0]) * np.where(np.abs(d) > 1e-9, (v - a[k, 1]) / np.where(np.abs(d) > 1e-9, d, 1), 0.5)
        l.append(x.min()), r.append(x.max())
    return y, np.array(l), np.array(r)


def _kusok(z, osn, h, niz=0.5, ro=0.26, gorb=0.0, n=90, m=34):
    """Кусок ткани с толщиной поверх груди: контур z, основа osn(x, y), высота h над ней, скруглённый край ro, низ края — на niz под основой."""
    y, l, r = _krai(z, n)
    w = np.maximum(r - l, 1e-4)
    t = np.linspace(-1, 1, m)
    e = np.sign(t) * (1 - (1 - np.abs(t)) ** 1.8)  # к краям чаще
    x = (l + r)[:, None] / 2 + w[:, None] / 2 * e[None]
    x = np.concatenate([x[:, :1], x, x[:, -1:]], 1)
    Y_ = np.repeat(y[:, None], m + 2, 1)
    dk = np.minimum(np.minimum(x - l[:, None], r[:, None] - x), np.minimum(y - y[0], y[-1] - y)[:, None] + 0.02)
    q = np.clip(dk / ro, 0, 1)
    H = h * np.sqrt(np.clip(1 - (1 - q) ** 2, 0, 1)) + gorb * np.clip(1 - (2 * (x - l[:, None]) / w[:, None] - 1) ** 2, 0, 1) * np.minimum(w / 3.0, 1)[:, None]
    H[:, 0] = H[:, -1] = -niz
    Y2 = Y_ - K10.PLE
    return np.stack([x, Y2, osn(x, Y2) + H], -1)


VOROT = dict(shef=(0.0, 0.0), parizh=(1.5, 0.0), misha=(2.1, 0.6), vadim=(0.85, 0.42))  # ворот: насколько расстёгнут и опущен — как в kostyum10
GALY = dict(vadim=1.12)  # галстук распущен вниз
SHEYA = dict(shef=0.0, parizh=2.3, misha=0.6, vadim=2.3)  # голова ниже, чем на рисунке: шея короче


def _odezhda_kuski(who, zb):
    """Лацканы, концы воротника, галстук с узлом, клапаны карманов: [(сетка, материал)]."""
    m = K10.MK[who]
    n, v, lt, w = m["n"], m["v"], m["lt"], m["w"]
    kon = lambda a, d0, d1: (lambda x, y: (d0 + d1 * np.maximum(y, 0)) * np.sqrt(np.clip(1 - (x / a) ** 2, 0.02, 1)))
    c1, c2 = kon(9.7, 7.0, 0.27), kon(13.4, 7.7, 0.24)
    pid = lambda x, y: np.maximum(zb(x, y), c2(x, y) * _s(13.5, 8.0, y))
    rub = lambda x, y: np.maximum(zb(x, y) - 0.95, c1(x, y) * _s(12.5, 8.5, y))
    nn, out = n + 1.3, []
    for s in (1, -1):
        z = [(s * (nn - 0.1), 3.0), (s * (nn + 2.4), 5.4, s * (nn + 3.9), 9.6), (s * (nn + 1.5), 12.0), (s * (nn + lt), 13.6), (s * (nn + lt - 1.6), 20.5, s * 4.2, v - 2.6), (s * 0.5, v + 2.2), (s * 2.6, v - 7.5, s * (nn - 1.0), 11.6), (s * (nn - 0.1), 3.0)]
        out.append((_kusok(z, pid, 0.62 + 0.10 * (s < 0), 1.1, n=190, m=44), "tkan"))
        o, dn = VOROT[who]
        z = [(s * n * 0.93, 1.4), (s * (n + 1.7), 4.4), (s * (n * 0.80 + 0.5 * o), 12.2 + 0.9 * o + dn), (s * (2.35 + 1.5 * o), 8.7 + 1.5 * o + dn), (s * n * 0.80, 5.2 + 0.5 * dn)]
        out.append((_kusok(z, rub, 0.50, 0.6, 0.20, n=90), "rub"))
        z = [(s * 6.4 * w, 46.0), (s * 15.4 * w, 44.6), (s * 15.7 * w, 47.8), (s * 6.7 * w, 49.2)]
        out.append((_kusok(z, zb, 0.42, 0.3, 0.22, n=50, m=60), "tkan"))
    sh = lambda x, y: zb(x, y) - 0.95
    if who == "misha":
        return out
    if who == "parizh":  # шейный платок под расстёгнутым воротом
        kv = [(-4.7, 5.6), (-5.6, 10, -3.9, 15.2), (-2.4, 18.8, 0, 20.0), (2.5, 18.6, 3.9, 15.0), (5.6, 10, 4.7, 5.6), (0, 7.6)]
        out.append((_kusok(kv, lambda x, y: np.maximum(sh(x, y), c1(x, y) * _s(13.5, 8.0, y) - 0.2), 0.45, 0.6, 0.45, 0.55, n=110), "gal"))
        return out
    dg = GALY.get(who, 0.0)
    if dg:
        q_, sh0, rub0 = lambda z: [tuple(v + dg if i % 2 else v for i, v in enumerate(t)) for t in z], sh, rub
        out.append((_kusok(q_([(-1.5, 10.2), (1.6, 10.3), (3.5, 18, 2.9, v - 3.4 - dg), (0.1, v + 0.9 - dg), (-2.8, v - 3.4 - dg), (-3.2, 18, -1.5, 10.2)]), sh, 0.35, 0.4, 0.25, 0.55, n=130), "gal"))
        out.append((_kusok(q_([(-2.7, 7.9), (0, 6.9), (2.6, 8.0), (1.55, 11.3), (-1.5, 11.2)]), rub, 0.75, 0.6, 0.40, 0.95, n=60), "gal"))
        return out
    out.append((_kusok([(-1.5, 10.2), (1.6, 10.3), (3.5, 18, 2.9, v - 3.4), (0.1, v + 0.9), (-2.8, v - 3.4), (-3.2, 18, -1.5, 10.2)], sh, 0.35, 0.4, 0.25, 0.55, n=130), "gal"))
    out.append((_kusok([(-2.7, 7.9), (0, 6.9), (2.6, 8.0), (1.55, 11.3), (-1.5, 11.2)], rub, 0.75, 0.6, 0.40, 0.95, n=60), "gal"))
    return out


def _maski(who):
    """Мелкий рельеф самого пиджака: вырез (его край спрятан под лацканами), борт внахлёст, платок."""
    m = K10.MK[who]
    n, v = m["n"], m["v"]

    def M(f):
        return _maska(lambda p: (p.tr(0, -K10.PLE), f(p), p.pop()), TW, TH, TT, TB[0], TB[1])

    V = M(lambda p: p.P("ffffff", (-n - 2.4, -9.0), (-n - 2.4, 3.0), (-n - 0.9, 12, -3.4, v - 6), (-0.4, v + 0.4), (3.4, v - 6, n + 0.9, 12, n + 2.4, 3.0), (n + 2.4, -9.0)))
    bort = M(lambda p: p.P("ffffff", (-0.7, v + 1.4), (-1.05, v + 10, -1.15, 56), (-1.3, 70), (40, 70), (40, v + 1.4)))
    if who not in ("shef", "parizh"):  # платка в кармане нет
        return 0.95 * (1 - cv2.GaussianBlur(V, (0, 0), 0.35 * TT)) - 0.26 * cv2.GaussianBlur(bort, (0, 0), 0.16 * TT) * (1 - cv2.GaussianBlur(V, (0, 0), 0.35 * TT))
    pl = M(lambda p: p.P("ffffff", (-n - 7.6, 22.6), (-n - 6.9, 19.8), (-n - 5.6, 21.4), (-n - 4.4, 19.3), (-n - 3.4, 21.4), (-n - 2.2, 20.3), (-n - 1.8, 22.2)))
    b = lambda a, s: cv2.GaussianBlur(a, (0, 0), s * TT)
    ki = 1 - b(V, 0.35)
    return 0.95 * ki - 0.26 * b(bort, 0.16) * ki + 0.40 * b(pl, 0.16)


def _skladki(x, y, v):
    """Мягкое натяжение ткани от пуговицы."""
    z = np.zeros_like(x)
    for x0, y0, a, l, w, k in ((-1.8, v + 7.2, 160, 14, 1.1, 0.26), (-1.8, v + 9.6, 126, 12, 1.0, 0.20), (2.8, v + 7.2, 20, 14, 1.1, 0.26), (2.8, v + 9.6, 54, 12, 1.0, 0.20)):
        c, s = math.cos(math.radians(a)), math.sin(math.radians(a))
        u, t = (x - x0) * c + (y - y0) * s, -(x - x0) * s + (y - y0) * c
        e = _s(0, 3.0, u) * (1 - _s(l * 0.35, l, u))
        z += k * e * (np.exp(-((t / w) ** 2)) - 0.8 * np.exp(-(((t - 1.6 * w) / w) ** 2)))
    return z


_KT = {}


def _forma_kostyuma(who, P):
    puzo, ty = P.get("puzo", 0) or 0, P.get("ty", 62)
    k = (who, puzo, ty)
    if k in _KT:
        return _KT[k]
    m = K10.MK[who]
    w_, v = m["w"], m["v"]
    B = K10.siluet(m, {**P, "_ruk": (-1, 1)})
    a = _maska(lambda p: (p.tr(0, -K10.PLE), p.P("ffffff", B), p.pop()), TW, TH, TT, TB[0], TB[1])
    r = np.nonzero((a > 0.5).any(1))[0]
    ys = (r + 0.5) / TT + TB[1]
    A_ = np.array([np.ptp(np.nonzero(a[i] > 0.5)[0]) + 1 for i in r]) / TT / 2
    ok = ys < ty + 1.0
    ys, A_ = ys[ok], cv2.GaussianBlur(A_[ok].astype("f4").reshape(-1, 1), (0, 0), 0.25 * TT, borderType=cv2.BORDER_REPLICATE).ravel().astype("f8")
    s = np.r_[0, np.cumsum(np.hypot(np.diff(A_), np.diff(ys)))]
    y = np.interp(np.linspace(0, s[-1], 270), s, ys)
    w = np.interp(y, ys, A_)
    f = _interp(y, [2, 4, 6, 9, 14, 21, 30, 40, 48, 56, 64], [5.4, 6.4, 7.4, 8.8, 10.2, 11.2, 11.6, 12.8 + puzo * 0.6, 13.4 + puzo * 0.7, 13.0 + puzo * 0.5, 12.0])
    b = _interp(y, [2, 4, 6, 9, 14, 21, 30, 40, 50, 64], [6.0, 6.6, 7.4, 8.6, 9.6, 9.8, 9.4, 9.2, 9.6, 10.0])
    th = np.linspace(-math.pi / 2, math.pi / 2, 221)
    p = (2.1 + 0.45 * _s(8, 20, y))[:, None]
    S, C = np.sin(th)[None], np.cos(th)[None]
    X_ = w[:, None] * np.sign(S) * np.abs(S) ** (2 / p)
    Z = f[:, None] * np.abs(C) ** (2 / p)
    Y_ = np.repeat(y[:, None], len(th), 1)
    H = _maski(who)
    kr = _s(0.0, 0.35, C)
    dz = (_probe(H, X_, Y_, TB[0], TB[1], TT) - 0.95 + _skladki(X_, Y_, v)) * kr
    Pf = np.stack([X_, Y_, Z], -1)
    N = _norm(cv2.GaussianBlur(Pf.astype("f4"), (0, 0), 3, borderType=cv2.BORDER_REPLICATE).astype("f8"))
    if N[150, 110, 2] < 0:
        N = -N
    Pf = Pf + N * dz[..., None]
    tb = np.linspace(math.pi / 2, 3 * math.pi / 2, 61)
    S, C = np.sin(tb)[None], np.cos(tb)[None]
    Pb = np.stack([w[:, None] * np.sign(S) * np.abs(S) ** (2 / 2.4), np.repeat(y[:, None], len(tb), 1), -b[:, None] * np.abs(C) ** (2 / 2.4)], -1)
    im = _ris_kostyuma(who, P)
    zi = _zalit(cv2.erode((im[..., 3] > 250).astype("u1"), np.ones((5, 5), "u1")))
    q = im.reshape(-1, 4)[zi]
    q = np.where((im[..., 3] > 250)[..., None], im, q)
    q[..., 3] = 255

    def zb(x, yy):  # гладкая грудь под накладными кусками
        a, d, e = np.interp(yy, y, w), np.interp(yy, y, f), 2.1 + 0.45 * _s(8, 20, yy)
        return d * np.power(np.clip(1 - np.power(np.clip(np.abs(x) / a, 0, 1), e), 0, 1), 1 / e)

    _KT[k] = Pf, Pb, q, _odezhda_kuski(who, zb), [(x_, yy - K10.PLE, float(zb(np.array(x_), np.array(yy - K10.PLE)))) for x_, yy in ((1.05, v + 6.6), (1.05, v + 15.0))]
    return _KT[k]


def _vorotnichok(who):
    """Стойка рубашки вокруг шеи: спереди опускается к узлу галстука."""
    n = K10.MK[who]["n"]
    t = np.linspace(0, 2 * math.pi, 96, endpoint=False)
    S, C = np.sin(t), np.cos(t)
    R = []
    for i, u in enumerate(np.r_[0.0, 0.0, np.linspace(0, 1, 10)]):
        a, d = n * 0.99 + 0.25 + 1.0 * u - (0.55 if i == 0 else 0), 6.75 + 1.4 * u - (0.55 if i == 0 else 0)
        x, z = a * np.sign(S) * np.abs(S) ** 0.95, d * np.sign(C) * np.abs(C) ** 0.95
        top = np.where(C > 0, np.interp(np.abs(x) / a * n, [0.0, 0.8, 5.8, n * 0.93, n + 0.6], [8.4, 8.0, 5.6, 2.9, 2.0] if who == "shef" else [9.6, 9.2, 6.0, 2.9, 2.0] if who == "vadim" else [15, 14.6, 9.6, 3.6, 2.0]), 1.4) - K10.PLE
        R.append(np.stack([x, top + (0.5 if i == 0 else 0) + 4.6 * u, z - 0.6], -1))
    return np.array(R)


# ------------------------------------------------------------ рука
def _rukav(S, E, W, r, k=1.0, vn=(0, 0, 1.0)):
    """Рукав одной трубкой: плечо, согнутый локоть, складки на сгибе и у манжеты, край с подгибом."""
    f = un(W - E)
    X_, ie = bend(S, E, W - f * 0.030 * k, 0.062 * k, 15)
    l_ = np.r_[0, np.cumsum(np.linalg.norm(np.diff(X_, axis=0), axis=1))]
    L, le = l_[-1], l_[ie]
    n, m = 150, 64
    s = np.linspace(0, L, n)
    C = np.stack([np.interp(s, l_, X_[:, i]) for i in range(3)], 1)
    C = cv2.GaussianBlur(C.astype("f8"), (1, 9), 2.2, borderType=cv2.BORDER_REPLICATE) if n > 9 else C
    C[0], C[-1] = X_[0], X_[-1]
    rad = np.where(s < le, r[0] + (r[1] - r[0]) * s / le, r[1] + (r[2] - r[1]) * np.clip((s - le) / (L - le), 0, 1) ** 1.1) * k
    D = np.gradient(C, axis=0)
    D /= np.maximum(np.linalg.norm(D, axis=1, keepdims=True), 1e-9)
    vs = un(S - E) + un(W - E)  # внутрь сгиба
    if np.linalg.norm(vs) < 1e-4:  # рука прямая как палка: сгиба нет, берём любой постоянный бок
        q_ = un(W - S)
        vs = np.array([0.0, 0.0, 1.0]) - q_ * q_[2] if abs(q_[2]) < 0.95 else np.array([1.0, 0.0, 0.0]) - q_ * q_[0]
    vs = un(vs)
    a = np.linspace(0, 2 * math.pi, m, endpoint=False)
    P = np.zeros((n, m, 3))
    sd = np.clip(1 - 0.5 * np.linalg.norm(un(S - E) + un(E - W)), 0, 1)
    ug = min(1.0, max(0.0, (1 + float(un(S - E) @ un(W - E))) / 1.2))  # насколько согнута
    u = vs
    for i in range(n):
        u = un(vs - D[i] * (vs @ D[i])) if i == 0 else un(u - D[i] * (u @ D[i]))
        w = np.cross(D[i], u)
        c, q = np.cos(a), (s[i] - le) / k
        d = np.zeros(m)
        for j, (s0, am, wd, na) in enumerate(((-0.052, 0.0042, 0.0085, 0.022), (-0.022, 0.0062, 0.0085, 0.010), (0.006, 0.0066, 0.0080, -0.006), (0.034, 0.0046, 0.0085, -0.020))):
            e = np.clip(0.5 + 0.62 * np.cos(a - 0.25 * (-1) ** j), 0, 1) ** 1.4
            d -= ug * am * e * np.exp(-(((q - s0 - na * (1 - c)) / wd) ** 2))
            d += ug * am * 0.75 * e * np.exp(-(((q - s0 - 0.014 - na * (1 - c)) / wd) ** 2))
        z = (L - s[i]) / k  # от края рукава
        for j, (z0, am, ph) in enumerate(((0.030, 0.0022, 0.6), (0.062, 0.0026, 2.6), (0.100, 0.0020, 4.4))):
            d -= am * np.clip(0.4 + 0.6 * np.cos(a - ph), 0, 1) * np.exp(-(((z - z0 - 0.012 * np.sin(a + ph)) / 0.007) ** 2))
        y = s[i] / k
        for j, (y0, am, ph) in enumerate(((0.055, 0.0030, 0.3), (0.095, 0.0026, 1.2), (0.140, 0.0022, -0.6))):
            d -= am * np.clip(0.3 + 0.7 * np.cos(a - ph), 0, 1) * np.exp(-(((y - y0 - 0.020 * np.sin(a - ph)) / 0.010) ** 2))
        R_ = rad[i] + d * k
        P[i] = C[i] + R_[:, None] * (np.outer(c, u) + np.outer(np.sin(a), w))
    # плечо закрыто куполом
    kap = []
    for q in np.linspace(math.radians(86), math.radians(8), 12):
        kap.append(C[0] - D[0] * math.sin(q) * rad[0] + (P[0] - C[0]) * math.cos(q))
    # край: толщина ткани и подгиб внутрь
    kr = [C[-1] + (P[-1] - C[-1]) * q + D[-1] * z * k for q, z in ((0.985, 0.0022), (0.93, 0.0026), (0.88, 0.0006), (0.86, -0.012))]
    return np.concatenate([np.array(kap), P, np.array(kr)]), C, rad


_PK = {}


def kist_prost(ps):
    """Та же поза, но кисть проще: косточки, сухожилия и складки сглажены, пальцы полнее к концам — под стать лицу."""
    k = ps if isinstance(ps, str) else tuple((a, round(float(b), 2)) for a, b in ps if b > 1e-2)
    if k not in _PK:
        if len(_PK) > 60:
            for q in [q for q in _PK if q != "A"]:
                _PK.pop(q)
        V, J, N = kist10.pose(ps)
        T, PA, NA = _topo()
        if "A" not in _PK:
            from scipy import sparse

            n = len(V)
            e = np.concatenate([T[:, [0, 1]], T[:, [1, 2]], T[:, [2, 0]]])
            A = sparse.csr_matrix((np.ones(len(e) * 2), (np.r_[e[:, 0], e[:, 1]], np.r_[e[:, 1], e[:, 0]])), shape=(n, n))
            A.data[:] = 1
            A = (sparse.diags(1 / np.maximum(np.asarray(A.sum(1)).ravel(), 1)) @ A).tocsr()
            _PK["A"] = A
        A, P = _PK["A"], V.copy()
        for _ in range(26):  # туда-обратно: мелкое уходит, объём остаётся
            P = P + 0.60 * (A @ P - P)
            P = P - 0.625 * (A @ P - P)
        _PK[k] = P, J, N
    return _PK[k]


class Obem:
    """Человек-форма. nk — подбородок в мире, fwd — куда развёрнут корпус (0, −1, 0), yaw и nod, tilt — поворот головы, градусы."""

    def __init__(s, who, nk, P, fwd=(0, -1, 0), lean=0.0, roll=0.0, yaw=0.0, nod=0.0, tilt=0.0, k=1.0, L=(-0.62, -0.46, 0.64)):
        s.who, s.P, s.k, s.nk, s.L = who, P, k, np.asarray(nk, "f8"), L
        s.arms, s.tolko = [], False  # tolko — одни руки, без головы и тела: вид от первого лица
        f = un(np.asarray(fwd, "f8") * [1, 1, 0])
        r = np.array([-f[1], f[0], 0.0])  # вправо на экране, если смотреть ему в лицо
        up = np.array([0, 0, 1.0])
        a, b = math.radians(lean), math.radians(roll)
        f, up = f * math.cos(a) - up * math.sin(a), up * math.cos(a) + f * math.sin(a)
        r, up = r * math.cos(b) - up * math.sin(b), up * math.cos(b) + r * math.sin(b)
        s.r, s.f, s.up = r, f, up
        s.u = U * k
        s.B = np.eye(4)  # костюм: единицы → мир
        s.B[:3, 0], s.B[:3, 1], s.B[:3, 2], s.B[:3, 3] = r * s.u, -up * s.u, f * s.u, s.nk
        # голова вокруг верха шеи
        c = np.array([0.0, 1.5, -1.0])
        y, n, t = math.radians(yaw), math.radians(nod), math.radians(tilt)
        Ry = np.array([[math.cos(y), 0, math.sin(y)], [0, 1, 0], [-math.sin(y), 0, math.cos(y)]])
        Rn = np.array([[1, 0, 0], [0, math.cos(n), math.sin(n)], [0, -math.sin(n), math.cos(n)]])
        Rt = np.array([[math.cos(t), -math.sin(t), 0], [math.sin(t), math.cos(t), 0], [0, 0, 1]])
        Q = np.eye(4)
        Q[:3, :3] = Rt @ Ry @ Rn
        Q[:3, 3] = c - Q[:3, :3] @ c
        G = np.eye(4)  # единицы головы → единицы костюма
        G[:3, :3] /= KG
        G[1, 3] = -98 / KG + SHEYA[who]
        s.H = s.B @ Q @ G

    def at(s, x, y, z=0.0):
        return s.B[:3, :3] @ np.array([x, y, z], "f8") + s.B[:3, 3]

    def lic(s, x, y, z):
        """Точка головы (единицы головы) в мире."""
        return s.H[:3, :3] @ np.array([x, y, z], "f8") + s.H[:3, 3]

    def osi_lica(s):
        q = s.H[:3, :3] / np.linalg.norm(s.H[:3, 0])
        A = np.eye(4)
        A[:3, 0], A[:3, 1], A[:3, 2] = q[:, 0], q[:, 2], -q[:, 1]
        return A

    def ruka(s, sd, W, ps, fing, back, stol=None, pole=None, h=0.95, r=(0.0595, 0.0530, 0.0430), opora=None, lech=0.0):
        """Как _ruka, но рука не проходит сквозь опору: opora(P) — высота поверхности под точками P; lech — насколько рука на неё опущена (0…1)."""
        W = np.array(W, "f8")
        for _ in range(4 if opora is not None else 1):
            a = s._ruka(sd, W, ps, fing, back, stol, pole, h, r)
            if opora is None:
                break
            P = np.concatenate([a["V"][np.unique(a["T"])], a["man"].reshape(-1, 3), a["ruk"][60:].reshape(-1, 3)])
            d = float((opora(P) + 0.0004 - P[:, 2]).max())  # больше нуля — провалилась, меньше — висит
            if d < 0:
                d *= lech
            if abs(d) < 2e-4:
                break
            W[2] += d
        s.arms.append(a)
        return a

    def _ruka(s, sd, W, ps, fing, back, stol, pole, h, r):
        """Рука: запястье W, поза кисти, куда пальцы и тыльная сторона — в мире. Локоть по костям, не ниже стола."""
        k = s.k
        w = K10.MK[s.who]["w"]
        S = s.at(sd * (20.3 * w + 0.9 - r[0] / U), 6.7 + r[0] / U, 0.6)
        W = np.asarray(W, "f8")
        a_, b_ = LU * U * k, LF * U * k
        d = np.linalg.norm(W - S)
        if d > (a_ + b_) * 0.97:
            S = S + (W - S) / d * min(0.05 * k, d - (a_ + b_) * 0.97)
        E, tyan = lokot(S, W, a_, b_, pole if pole is not None else s.r * sd - s.up * 0.9, None if stol is None else stol + r[1] * 0.98 * k)
        left = sd > 0
        V, J, N = kist_prost(ps)
        T, PA, NA = _topo()
        ok = np.all(V[T][:, :, 1] > -0.052, axis=1)  # запястье уходит вглубь манжеты
        T, NA = T[ok], NA[ok]
        if left:
            V, J, T = V * [-1, 1, 1], J * [-1, 1, 1, -1, 1, 1], T[:, ::-1]
        R = axes(un(fing), un(back))
        f0 = un(W - E)  # ниже запястья кожа идёт вдоль предплечья, а не вдоль ладони
        ax, az = (un(R[:, i] - f0 * (R[:, i] @ f0)) for i in (0, 2))
        q0 = np.clip(-V[:, 1] / 0.030, 0, 1)[:, None]
        q0 = q0 * q0 * (3 - 2 * q0)
        V = ((V @ R.T) * (1 - q0) + (V @ np.stack([ax * 0.92, f0, az * 0.92])) * q0) * h * k + W
        a = dict(sd=sd, S=S, E=E, W=W, R=R, h=h * k, tyan=tyan, V=V, T=T, NA=NA, N=_normals(V, T))
        a["J"] = np.concatenate([J[:, :3] @ R.T * h * k + W, J[:, 3:6] @ R.T * h * k + W], 1)
        a["ruk"], a["C"], a["rad"] = _rukav(S, E, W, (r[0], r[1], max(r[2], 0.0425)), k)
        f = un(W - E)
        m_ = 40
        t = np.linspace(0, 2 * math.pi, m_, endpoint=False)
        u_ = un(R[:, 2] - f * (R[:, 2] @ f))
        w_ = np.cross(f, u_)
        a["man"] = np.array([W + f * z * k + q * h * k * (np.outer(np.cos(t) * 0.92, u_) + np.outer(np.sin(t), w_)) for z, q in ((-0.070, 0.0365), (-0.030, 0.0385), (-0.004, 0.0392), (0.0015, 0.0386), (0.0022, 0.0368), (0.0005, 0.0352), (-0.016, 0.0345))])
        return a

    # ---------------------------------------------------------- в сцену
    def detali(s):
        """[(точки, нормали, рисунок, грани, материал)] в мире."""
        if hasattr(s, "_d"):
            return s._d
        M, out = MAT["maks" if s.tolko else s.who], []

        def put(P, B, m, uv=None, zam=False, nar=None, krai=False):
            n = _norm(P, zam)
            sh = P.shape
            Q = P.reshape(-1, 3)
            t = _setka(sh[0], sh[1], zam)
            q = n.reshape(-1, 3)
            if nar is not None and np.mean(np.einsum("ij,ij->i", q, nar(Q))) < 0:
                q = -q
            if krai:  # у сходящейся макушки нормаль — по соседям и вверх, иначе там тёмная чёрточка
                q = q.reshape(sh).copy()
                e = np.linspace(0, 1, 9)[:, None, None]
                q[:9] = np.array([0, -1.0, 0]) * (1 - e) + q[9:10] * e
                q = q.reshape(-1, 3)
            if B is not None:
                q = q @ np.linalg.inv(B[:3, :3])
                Q = Q @ B[:3, :3].T + B[:3, 3]
            q = q / np.maximum(np.linalg.norm(q, axis=1, keepdims=True), 1e-12)
            uv = np.full((len(Q), 2), -1.0) if uv is None else uv
            out.append((Q, q, uv, t, np.full(len(t), m)))

        if s.tolko:
            return s._ruki(put, out, M)

        def ug(P):  # макушка берёт рисунок чуть ниже края: у самого контура он уже тёмный
            y = P[..., 1].ravel()
            v = _s(-96 + dv, -128 + dv, y)
            return np.stack([(P[..., 0].ravel() * (1 + 0.25 * v) - HB[0]) * HT, (y + 17 * v - HB[1]) * HT + HOY], 1)

        uk = lambda P: np.stack([(P[..., 0].ravel() - TB[0]) * TT + TOX, (P[..., 1].ravel() - TB[1]) * TT + HOY], 1)
        Pf, Pb, vv, s.lico, dv = _forma_golovy(s.who, s.P)
        fwd = lambda c: (lambda Q: Q - c)
        for P in (Pf, Pb):
            put(P, s.H, M["kozha"], ug(P), nar=fwd(np.array([0, 0, 0.0])), krai=True)
            Q, q, uv, t, g = out[-1]
            vol = vv.ravel()[t].mean(1) > 0.5 if P is Pf else P[..., 1].ravel()[t].mean(1) < (34 if s.who not in LYS else -999)
            g[vol] = M["volos"]
        for sd in (-1, 1):
            P = _uho(sd)
            put(P, s.H, M["kist" if UHO_CHISTO else "kozha"], None if UHO_CHISTO else ug(P), True, nar=lambda Q: np.tile([0, 0, 1.0], (len(Q), 1)))
        n = K10.MK[s.who]["n"]
        t = np.linspace(0, 2 * math.pi, 64, endpoint=False)
        P = np.array([np.stack([n * q * np.sin(t), np.full(64, y), 6.5 * q * np.cos(t) + dz], -1) for y, q, dz in ((-10, 0.96, 0.4), (-6, 0.97, 0.3), (-2, 0.98, 0.0), (2, 0.99, -0.4), (5, 1.02, -0.6), (8, 1.05, -0.8), (11, 1.10, -0.9), *NIZ_SHEI)])
        put(P, s.B, _sheya(s.who) if s.who in SHEYA_SV else M["kozha"], None, True, nar=lambda Q: Q * [1, 0, 1])
        P = _vorotnichok(s.who)
        put(P, s.B, M["rub"], uk(P), True, nar=lambda Q: Q * [1, 0, 1])
        Pf, Pb, s.kost, kuski, pug = _forma_kostyuma(s.who, s.P)
        put(Pf, s.B, M["tkan"], uk(Pf), nar=lambda Q: np.tile([0, 0, 1.0], (len(Q), 1)))
        put(Pb, s.B, M["tkan"], uk(Pb), nar=lambda Q: np.tile([0, 0, -1.0], (len(Q), 1)))
        for P, nm in kuski:
            put(P, s.B, M[nm], uk(P), nar=lambda Q: np.tile([0, 0, 1.0], (len(Q), 1)))
        for x, y, z_ in pug:
            t = np.linspace(0, 2 * math.pi, 24, endpoint=False)
            P = np.array([np.stack([x + q * np.sin(t), y + q * np.cos(t), np.full(24, z_ + h)], -1) for q, h in ((0.95, -0.3), (0.95, 0.12), (0.86, 0.26), (0.70, 0.26), (0.58, 0.16), (0.02, 0.15))])
            put(P, s.B, M["pug"], None, True, nar=lambda Q: np.tile([0, 0, 1.0], (len(Q), 1)))
        return s._ruki(put, out, M)

    def _ruki(s, put, out, M):
        for a in s.arms:
            P = a["ruk"]
            c = np.concatenate([np.repeat(a["C"][:1], 12, 0), a["C"], np.repeat(a["C"][-1:], 4, 0)])
            put(P, None, M["tkan"], None, True, nar=lambda Q: Q - np.repeat(c, P.shape[1], 0))
            P2 = a["man"]
            put(P2, None, M["rub"], None, True, nar=lambda Q: Q - np.repeat(P2.mean(1), P2.shape[1], 0))
            out.append((a["V"], a["N"], np.full((len(a["V"]), 2), -1.0), a["T"], np.where(a["NA"] > 0, M["nogot"], M["kist"])))
        s._d = out
        return out

    def v_scenu(s, X):
        for V, N, u, T, G in s.detali():
            X.add(dict(V=V, N=N, U=u, T=T, G=G))
        return X


# ------------------------------------------------------------ лист: рисунок этого кадра рядом с рисунками комнаты
HOY, TOX = 0, -(-HW // 64) * 64
_L, _T = {}, [None]


def holst(pl):
    """Копия места, у которой к листу снизу приставлена полоса под лицо и костюм. У каждого места своя."""
    global HOY
    if id(pl) not in _L:
        a = pl.TX
        h, w = a.shape[:2]
        hoy = -(-h // 64) * 64
        n = -(-max(HH, TH) // 64) * 64
        w1 = max(w, -(-(TOX + TW) // 64) * 64)
        A = np.zeros((hoy + n, w1, 4), "u1")
        A[:h, :w] = a
        q = copy.copy(pl)
        q.TX = A
        q.L = np.array([-0.54, -0.585, 0.60])  # свет чуть ниже: край потолка больше не роняет тень на лицо
        _L[id(pl)] = dict(pl=q, ish=pl, n=n, kadr=None, hoy=hoy)
        _r5.mips(A)
        while len(_L) > 6:  # место, созданное заново на каждый проход, оставляло тут лист в 190 МБ: старые убираем
            x = _L.pop(next(iter(_L)))["pl"].TX
            _r5._M.pop(id(x), None)
    else:
        _L[id(pl)] = _L.pop(id(pl))  # недавние — в конце
    _T[0] = _L[id(pl)]
    HOY = _T[0]["hoy"]
    return _T[0]["pl"]


def holst_kadr(key, m):
    """Положить на лист рисунок человека m; уменьшенные копии обновляются только в его полосе."""
    L_ = _T[0]
    if L_["kadr"] == key:
        return
    m.detali()
    q = L_["pl"].TX
    q[HOY : HOY + HH, :HW] = m.lico
    k = m.kost.astype("f4")  # на форме сукно ловит больше света, чем на рисунке: краска под ним темнее, чтобы костюм остался своего цвета
    if m.who == "shef":
        e = _s(165, 125, k[..., :3].max(-1)) * _s(-4, 8, k[..., 2] - k[..., 0])
        k[..., :3] *= (1 - 0.30 * e)[..., None]
    q[HOY : HOY + TH, TOX : TOX + TW] = k.astype("u1")
    L = _r5.mips(q)
    y, n = HOY, L_["n"]
    for i in range(1, len(L)):
        a = L[i - 1][y : y + n]
        y, n = y // 2, n // 2
        L[i][y : y + n] = cv2.resize(a, (a.shape[1] // 2, a.shape[0] // 2), interpolation=cv2.INTER_AREA)
    L_["kadr"] = key


# ------------------------------------------------------------ золотые очки Миши
ZOLOT = mat2("ffd878", "dca03c", "7a4a14", "3a200a", "fff8d0", "c08430", hard=0, hiw=0.9, line=0.15)
LINZA = mat2("4a2f78", "2a1a48", "120c24", "08060f", "ff9ae0", "7a4ab0", hard=0, hiw=0.9, line=0.10)


def shades3():
    """Очки-капли в единицах костюма: переносица в нуле, y — к глазам и вниз лица минус… оси как у Ochki: x вправо, y вперёд, z вверх."""
    if "sh" not in _O:
        g = Geo()
        for q in (-1, 1):
            x = q * 4
            z = path([(x - 3.5, -0.4), (x - 3.4, -1.4, x + 3.4, -1.4, x + 3.5, -0.4), (x + 3.6, 2.4, x + 1.8, 4.1, x, 4.1), (x - 1.8, 4.1, x - 3.6, 2.4, x - 3.5, -0.4)])
            m = skia.PathMeasure(z, True)
            K_ = np.array([(lambda a: (a.x(), 0, -a.y()))(m.getPosTan(m.getLength() * i / 60)[0]) for i in range(60)])
            K_[:, 1] = -0.030 * (K_[:, 0]) ** 2  # чуть обнимают лицо
            g.tube(np.concatenate([K_, K_[:2]]), 0.26, ZOLOT, 10)
            c = K_.mean(0)
            for r0, r1 in ((1.0, 0.66), (0.66, 0.33), (0.33, 0.0)):  # линза чуть выпуклая
                f = lambda r, i: tuple(c + (K_[i % 60] - c) * r + np.array([0, 0.34 * (1 - r * r), 0]))
                for i in range(60):
                    a = [f(r0, i), f(r0, i + 1), f(r1, i + 1), f(r1, i)] if r1 else [f(r0, i), f(r0, i + 1), f(0.0, i)]
                    g.face(a, LINZA), g.face(a[::-1], LINZA)
            y0 = float(-0.030 * (x + q * 3.5) ** 2)
            g.tube([(x + q * 3.5, y0, 0.2), (q * 9.0, y0 - 2.0, 0.1), (q * 9.7, y0 - 6.0, 0.0), (q * 9.9, y0 - 9.4, -0.9)], 0.20, ZOLOT, 8)
        g.tube([(-0.6, -0.01, 0.1), (0, 0.10, 0.45), (0.6, -0.01, 0.1)], 0.24, ZOLOT, 8)
        _O["sh"] = g.done()
    return _O["sh"]


# ------------------------------------------------------------ очки
_O = {}


def ochki(O):
    """Оправа Ochki из ../d9 трубками: те же кривые, теперь с толщиной."""
    if "g" not in _O:
        g = Geo()
        for q in O.st:
            p = np.concatenate([q, q[:2]])
            g.tube(p, 0.33, OPR, 10)
        for q in O.du:
            q = q + np.sign(q[:, :1]) * [[1.0, 0, 0]] * _s(-0.6, -4.5, q[:, 1])[:, None] * 0.75  # дужки обходят виски, а не режут их
            g.tube(q, 0.29, OPR, 10)
        g.tube(O.mo, 0.33, OPR, 10)
        for q in (-1, 1):
            g.box((q * 7.15, 0.12, 0.94), (0.75, 0.62, 0.52), ZOLO, ch=0.12)
        _O["g"] = g.done()
    return _O["g"]


def stekla(O, A, u, v, key, S=1024):
    """Стёкла поверх сцены: прозрачные, с бликом; что ближе них — их закрывает."""
    from ploskiy import cam, proj
    from go import go4
    import ploskiy as P_

    w_ = cam(v)
    G = lambda P: proj(w_, (np.asarray(P, "f8") * u) @ A[:3, :3].T + A[:3, 3])

    def l(c):
        z_ = c.getBaseLayerSize()
        w, h = z_.width(), z_.height()
        k = w / P_.W
        sh = go4._S.get((key, w, h, S))
        a = np.zeros((h, w, 4), "u1")
        sf = skia.Surface.MakeRasterDirect(skia.ImageInfo.Make(w, h, skia.kBGRA_8888_ColorType, skia.kPremul_AlphaType), a)
        q = sf.getCanvas()
        q.scale(k, k)
        for x in O.st:
            sg = 1 if x[:, 0].mean() > 0 else -1
            for P, col in ((x, skia.Color4f(0.75, 0.84, 1.0, 0.13)), ([(sg * 3.95 + b, 0, z) for b, z in ((-1.9, -1.35), (-0.2, 1.35), (0.7, 1.35), (-1.0, -1.35))], skia.Color4f(1, 1, 1, 0.20))):
                e = skia.Path()
                e.addPoly([skia.Point(float(b), float(d)) for b, d in G(P)[0]], True)
                q.drawPath(e, skia.Paint(AntiAlias=True, Color4f=col))
        sf.flushAndSubmit()
        if sh is not None:
            z = G([(0, 0, 0)])[1][0]
            a[sh.a.dep < z - 0.012] = 0
        c.save(), c.resetMatrix()
        c.drawImage(skia.Image.fromarray(a, colorType=skia.kBGRA_8888_ColorType, alphaType=skia.kPremul_AlphaType, copy=True), 0, 0)
        c.restore()

    return l


import ruka17  # общие правила рук: пределы суставов и локоть, для всех сцен сразу

"""Шеф заново (24.12): голова шире и плотнее (высота к ширине около 1,39), короткая седая шапка волос, спокойные брови,
тяжёлые веки, тонкие редкие линии, толстая короткая шея, покатые плечи, корпус бочкой. Мягкие тени, контур почти без чёрного.
Вызов тот же, что у lepka.lep(...); lepka.py не тронут. Босс из Парижа здесь пока прежний.

Начальники, вылепленные с нуля: крупные мягкие формы вместо манекена. Метры, лицом в +y, +x — его правая рука.

Голова, пиджак, воротник, галстук — слитые объёмы; рукава — трубы по позе; кисти — от анатомической основы.
"""
from osnova import *
from korova import smin, ell3, cone, mesh
from lyudi7 import *
from lyudi7 import BONES, CAST, F_K, pinch_
import figura as F
import wheels
import veshi5 as V5

SK7 = mat2("f4c6a4", "d49a80", "9a6262", "6e4448", "ffe8d2", "c46e5c", hard=2, tex=1, hiw=0.18, line=0.10)
SK7H = mat2("f4c6a4", "d49a80", "9a6262", "6e4448", "ffe8d2", "c46e5c", hard=2, hiw=0.18, line=0.10)
HR7 = mat2("5c504a", "382e2e", "16111c", "07050c", "b8a898", "3a2e34", hard=2, hiw=0.45, line=0.35)
HR7G = mat2("9a9298", "5c545e", "221c2a", "0c0812", "f0e8e4", "5c5060", hard=2, hiw=0.75, line=0.5)
HR8 = mat2("6a605a", "4a423e", "2e2826", "201c1c", "a0968e", "5a5250", hard=2, hiw=0.45, line=0.12)  # шеф: тёмные с проседью
HR8L = mat2("bcb6b2", "9a9490", "6c6664", "4c4648", "dcd6d2", "8a8486", hard=2, hiw=0.0, line=0)
BRW8 = mat2("625854", "463e3c", "2c2626", "1e1a1c", "8a807c", "504846", hard=2, hiw=0.1, line=0)
HRL = mat2("a89c90", "7c7068", "3c3438", "1a141c", "d8ccc0", "6c6060", hard=2, hiw=0.0, line=0)
SU7 = mat2("566078", "343c58", "1c2238", "141a2c", "a8b4d8", "3a4464", hard=2, hiw=0.14, line=0.16)
SU7D = mat2("5e6880", "38405c", "1e243c", "141a2c", "b0bce0", "3e4868", hard=2, hiw=0.18, line=0.16)
SU7E = mat2("7c88a4", "505c7c", "1c2240", "0a0e20", "c0ccec", "505c7c", hard=2, hiw=0.2, line=0)
SH7 = mat2("f0eef2", "c4c4d6", "5a5c86", "24264c", "ffffff", "9c90b4", hard=2, hiw=0.15, line=0.45)
SHE = mat2("8c8ca8", "7c7c9c", "44466c", "24264c", "a8a8c0", "7c7c9c", hard=2, hiw=0, line=0)
TI7 = mat2("8a4a6c", "66304e", "3c1a30", "2a1022", "d8a0bc", "7c3c5c", hard=2, hiw=0.30, line=0.14)  # сливовый
TI7S = mat2("d8b4bc", "a88490", "54384c", "1c0c20", "ffe0e8", "a88490", hard=2, hiw=0.2, line=0)
EYW = mat2("ece0d8", "c8bcc0", "8a7c8c", "5a4652", "ffffff", "b89ca4", hard=2, tex=1, hiw=0.7, line=0)
LSH = mat2("2c1c1e", "201216", "12080e", "0a0508", "4a3434", "201216", hard=2, hiw=0.1, line=0)
BRW = mat2("4a3a34", "2e2222", "140c12", "0a0508", "7c685c", "342628", hard=2, hiw=0.15, line=0)
SK7E = mat2("dc9880", "a8604e", "4c2830", "341622", "f0c0a8", "a04c40", hard=2, hiw=0.1, line=0.1)
IRI = mat2("7c8890", "505c64", "2c323c", "10141c", "a0b0b8", "505c64", hard=2, hiw=0.1, line=0)
PUP = mat2("14141a", "0c0c12", "08080c", "040406", "202028", "0c0c12", hard=2, hiw=0, line=0)
GLN = lum("fffdf4", 0.2, 0)
FLD = mat2("a86050", "844438", "44202a", "2a1018", "c88070", "844438", hard=2, hiw=0, line=0)
LPU = mat2("c88470", "a0604e", "4c2832", "341622", "e0a890", "904c44", hard=2, hiw=0.1, line=0)
LPD = mat2("dc947c", "b4705c", "54303a", "341622", "f0b8a0", "a05448", hard=2, hiw=0.25, line=0)
MTH = mat2("5c2a2c", "3c181c", "240c14", "18080c", "5c2a2c", "3c181c", hard=2, hiw=0, line=0)
OPB = mat2("3c2a30", "1c1218", "0c070e", "060308", "e8c8a8", "3c2428", hard=2, hiw=0.9, line=0.3)
GLD7 = mat2("ffd890", "c08c48", "543820", "2a1810", "fff4d0", "a06c38", hard=2, hiw=0.9, line=0.2)
BTN = mat2("3c4468", "1c2240", "0a0c20", "040510", "a0b0e0", "2c3258", hard=2, hiw=0.8, line=0.4)
WI7 = mat2("8a3a50", "561c34", "1e0a1c", "0c040c", "e0a0a8", "682c40", hard=2, hiw=0.14, line=0.35)
WI7D = mat2("94425a", "5e223a", "220c20", "0c040c", "e8a8b0", "6e3048", hard=2, hiw=0.18, line=0.35)
WI7E = mat2("c07888", "8c4458", "34142c", "140814", "f0c0c8", "8c4458", hard=2, hiw=0.2, line=0)
TN7 = mat2("34406c", "1c2446", "0a0c20", "040510", "98a8dc", "2c3860", hard=2, hiw=0.30, line=0.4)
TN7S = mat2("e8c890", "b08c54", "54382c", "1c1018", "fff0d0", "b08c54", hard=2, hiw=0.2, line=0)
BRG = mat2("8c848c", "544c58", "221c2a", "0c0812", "d8d0d0", "544c58", hard=2, hiw=0.3, line=0.35)
WEAR = {"shef": (SU7, SU7D, SU7E, TI7, TI7S, HR8, BRW8), "boss": (WI7, WI7D, WI7E, TN7, TN7S, HR7G, BRG)}
_M = {}


def sst(a, b, x):
    x = np.clip((x - a) / (b - a), 0, 1)
    return x * x * (3 - 2 * x)


def sub(d, e, k):
    return -smin(-d, e, k)


def mir(p):
    return np.stack([np.abs(p[..., 0]), p[..., 1], p[..., 2]], -1)


# ------------------------------------------------------------ голова
# Форма головы, век, волос и очков — перенос шефа ChatGPT (вариант B из архива Андрея Boss-Scripts, face.py) в наш рендер:
# гладкая форма по сечениям, на ней мягкий рельеф, а морщины и брови — тонкие линии поверх. Свои здесь сетка, краски и свет.
UN, KX, KZ = 0.0104, 0.970, 1.048  # единица лепки в метрах, ширина, высота
PROF = np.array([(-12.2, .03, .03, -5), (-11.82, 3.8, 4.35, -4.58), (-11.25, 4.82, 5.92, -3.18), (-10, 6.38, 7.69, -1.47), (-9.57, 7.38, 8.52, -.65), (-7, 8.36, 8.96, -.24), (-4.3, 8.41, 9.34, .1), (-1.6, 8.47, 9.49, .18), (.4, 8.01, 9.83, .41), (3.75, 8.26, 10.06, .53), (7.13, 7.89, 9.48, .69), (9, 7.29, 8.16, .83), (10, 6.44, 7.27, .92), (11.3, 4.93, 5.59, .77), (12.2, 2.1, 2.6, .6), (12.45, .02, .02, .55)])
SQ = 2.61
Gs = lambda s: np.exp(-s * s)
FORMS = {
    "shef": dict(KIND="shef", PROF=np.array([(-12.2, .03, .03, -5), (-11.82, 4.6, 4.6, -4.58), (-11.25, 5.9, 6.2, -3.18), (-10, 7.45, 7.9, -1.47), (-9.0, 8.15, 8.6, -.65), (-7, 8.75, 9.0, -.24), (-4.3, 8.70, 9.34, .1), (-1.6, 8.62, 9.49, .18), (.4, 8.35, 9.83, .41), (3.75, 8.40, 10.06, .53), (7.13, 7.95, 9.48, .69), (9, 7.25, 8.16, .83), (10, 6.35, 7.27, .92), (11.3, 4.8, 5.59, .77), (12.2, 2.0, 2.6, .6), (12.45, .02, .02, .55)]), SQ=2.5, KX=1.045, KZ=1.025, HLN=0.0),
    # босс из Парижа — своя форма: лицо длиннее и суше, скулы, впалые щёки, залысины
    "boss": dict(KIND="boss", PROF=np.array([(-12.2, .03, .03, -5), (-11.82, 2.9, 4.1, -4.5), (-11.25, 4.0, 5.8, -3.2), (-10, 5.35, 7.55, -1.55), (-9.0, 6.25, 8.35, -.75), (-7, 7.25, 8.9, -.24), (-4.3, 7.95, 9.34, .1), (-1.6, 8.40, 9.49, .18), (.4, 8.05, 9.83, .41), (3.75, 8.30, 10.06, .53), (7.13, 7.85, 9.48, .69), (9, 7.15, 8.16, .83), (10, 6.25, 7.2, .92), (11.3, 4.7, 5.5, .77), (12.2, 2.0, 2.5, .6), (12.45, .02, .02, .55)]), SQ=2.35, KX=1.02, KZ=0.975, HLN=0.45),  # 24.12: голова 1,5 вместо 1,76
}
KIND, HLN = "shef", 0.0


def use(k):
    """Какую голову сейчас лепим."""
    globals().update(FORMS[k])


def wl(x, y, z):
    """Из осей лепки (лицо в −y) в наши: лицо в +y, метры."""
    return np.stack(np.broadcast_arrays(-x * KX * UN, -y * UN, z * KZ * UN), -1)


def prof7(z):
    """Полуоси и середина сечения на высоте z — гладкая кривая по точкам."""
    z = np.clip(np.asarray(z, "f8"), PROF[0, 0], PROF[-1, 0] - 1e-6)
    i = np.clip(np.searchsorted(PROF[:, 0], z, "right") - 1, 0, len(PROF) - 2)
    a, b, l, r = PROF[i], PROF[i + 1], PROF[np.maximum(i - 1, 0)], PROF[np.minimum(i + 2, len(PROF) - 1)]
    v = ((z - a[..., 0]) / (b[..., 0] - a[..., 0]))[..., None]
    t, h = 1 - v, (b[..., 0] - a[..., 0])[..., None]
    q = (1 + 2 * v) * t * t * a + (1 + 2 * t) * v * v * b + t * v * h * (t * (b - l) / (b[..., :1] - l[..., :1]) - v * (r - a) / (r[..., :1] - a[..., :1]))
    return q[..., 1], q[..., 2], q[..., 3]


def relief(x, z):
    u, G = np.abs(x), Gs
    own_ = 0.0
    if KIND == "boss":
        own_ = .62 * G((u - 5.3) / 1.7) * G((z + 5.6) / 1.9) - .30 * G((u - 5.4) / 1.5) * G((z + 2.1) / 1.0) - .55 * G(u / .95) * G((z + .6) / 1.7) - .35 * G(u / 1.1) * G((z + 3.2) / .9)
    return own_ + (1.13 * G((u - 3.42) / 2.0) * G((z - .2) / 1.32) - 1.1 * G((u - 3.4) / 2.6) * G((z - 2.03 + .09 * u) / .92) - .8 * G((u - 4.52) / 2.25) * G((z + 2.25) / 1.85)
            - 1.04 * G((u - 5.0) / 2.1) * G((z + 7.13) / 2.39) - .9 * G(u / 3.5) * G((z + 5) / 2.09) - 1.02 * G(u / 3.48) * G((z + 9.3) / 1.52) - .38 * G(u / 3.14) * G((z + 6.46) / 1.1)
            - 1.91 * G(u / 1.10) * G((z + 1) / 3.08) - 2.34 * G(u / 1.35) * G((z + 2.92) / .98) - .94 * G((u - 1.42) / .64) * G((z + 3.2) / .67)
            + .20 * G((u - 2.48 + (z + 4.0) * .46) / .37) * G((z + 4.85) / 2) + .34 * G((z + 7.86) / .44) * G(u / 2.63) - .45 * G((z + 1.24 + .05 * x) / .61) * G((u - 3.51) / 1.96) - .12 * G((u - .38) / .21) * G((z + 4.6) / .7))


def fy(x, z):
    """Передняя поверхность лица."""
    rx, ry, cy = prof7(z)
    return cy - ry * np.maximum(1e-4, 1 - np.minimum(np.abs(x) / rx, 1) ** SQ) ** (1 / SQ) + (RK if SIMPLE else 1) * relief(x, z)


def pp(a, z):
    rx, ry, cy = prof7(z)
    x = rx * np.sin(a)
    return x, np.where(np.cos(a) > 0, fy(x, z), cy - ry * np.cos(a)), z


def sheet(g, P, m, uv=None, out=None, two=False, wrap=False):
    """Лист точек (n, k, 3): нормали от формы, лицевой стороной наружу (out — точка внутри или направление-функция)."""
    if wrap:
        Q = np.concatenate([P[-3:-1], P, P[1:3]], 0)
        N = np.cross(np.gradient(Q, axis=0), np.gradient(Q, axis=1))[2:-2]
    else:
        N = np.cross(np.gradient(P, axis=0), np.gradient(P, axis=1))
    l = np.linalg.norm(N, axis=-1, keepdims=True)
    o = (P - np.asarray(out, "f8")) if out is not None else np.broadcast_to([0, 1.0, 0], P.shape)
    N = np.where(l > 1e-14, N / np.maximum(l, 1e-14), o / np.maximum(np.linalg.norm(o, axis=-1, keepdims=True), 1e-9))
    if (N * o).sum() < 0:
        N = -N
    f = np.cross(P[1, 1] - P[0, 1], P[0, 2] - P[0, 1]) if False else None
    k = 1 if grid_sign(P, N) > 0 else -1
    wheels.grid(g, P[::k], N[::k], m, None if uv is None else uv[::k])
    if two:
        wheels.grid(g, P[::-k], -N[::-k], m, None if uv is None else uv[::-k])


def grid_sign(P, N):
    """Куда смотрит обход клеток wheels.grid относительно нормалей."""
    a = np.cross(P[1:, :-1] - P[:-1, :-1], P[:-1, 1:] - P[:-1, :-1])
    return float((a * N[:-1, :-1]).sum()) * GS


GS = 1.0


def tube7(g, P, r, w, m, n=None, k=8, cyc=False):
    """Мазок по точкам лепки (x, y, z): толщина r единиц × w вдоль."""
    P = np.asarray(P, "f8")
    if cyc:
        P = np.concatenate([P, P[:1]], 0)
        w = np.r_[w, w[:1]]
    n = n or max(8, 3 * len(P))
    t = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]
    from scipy.interpolate import PchipInterpolator

    u = np.linspace(0, t[-1], n)
    Q, R = PchipInterpolator(t, P)(u), np.maximum(PchipInterpolator(t, np.asarray(w, "f8"))(u), 0.02) * r * UN
    F.limb(g, wl(*Q.T), [(v, v) for v in R], m, n=n, k=k)


def trace(g, pts, r, m, off=.012, **kw):
    x, z, w = np.asarray(pts, "f8").T
    tube7(g, np.stack([x, fy(x, z) - off, z], -1), r, w, m, **kw)


# ---- лицо как рисунок: румянец, тени под веками и тонкие линии (те же координаты, вид спереди)
LINES = [
    ([(.43, -3.68, .04), (.9, -3.51, 1.14), (1.35, -3.49, .95), (1.64, -3.56, .04)], .15, "3c1c20", 0.95),
    ([(1.75, -2.79, .05), (2.03, -3.21, .6), (1.92, -3.65, .3), (1.56, -3.83, .05)], .07, "743830", 0.8),
    ([(2.17, -3.52, .04), (2.82, -4.58, .72), (3.47, -5.75, .9), (3.61, -6.76, .14)], .050, "743830", 0.55),
    ([(6.86, -5.8, .01), (5.7, -8.25, .84), (3.45, -10.51, .06)], .050, "944a38", 0.45),
    ([(1.98, -.84, .01), (2.77, -1.41, .7), (4.68, -1.51, .9), (5.43, -1.12, .01)], .075, "743830", 0.8),
    ([(5.1, -.12, .01), (5.74, -.16, 1), (6.31, .13, .1)], .050, "743830", 0.7),
    ([(5.1, -.12, .01), (5.74, -.32, 1), (6.31, -.36, .1)], .050, "743830", 0.7),
    ([(.52, 1.52, .03), (.84, 2.56, .95), (.91, 3.25, .01)], .062, "944a38", 0.8),
]


def faceart(c, kind="shef"):
    KX, KZ = FORMS[kind]["KX"], FORMS[kind]["KZ"]
    c.save()
    c.translate(10, 15)
    c.scale(1, -1)
    k = UN * 100
    c.scale(k * KX, k * KZ)
    B = lambda x, z, rx, rz, col, al, b: c.drawPath(ell(x, z, rx, rz), pt(col, al, blur=b))
    for s in (-1, 1):
        B(5 * s, -2.6, 1.9, 1.8, "be5542", 0.34 if kind != "shef" else .22, 0.9)
        if not SIMPLE:  # тени у глаз и мешки
            B(3.5 * s, .15, 1.7, 1.0, "8c433b", 0.50, 0.55)
            B(3.5 * s, -1.39, 1.3, .55, "793d32", 0.24, 0.25)
        B(8.4 * s, -1.0, 1.0, 2.2, "be4c3c", 0.30, 0.5)
    B(0, -3, 1.6, 1.4, "be5542", 0.32, 0.6)
    B(0, -9.1, 5.0, 2.4, "7a6562", 0.07, 1.1)
    if not SIMPLE:
        B(0, -4.08, 1.7, .45, "793d32", 0.26, 0.25)

    def line(P, r, col, al):
        from scipy.interpolate import PchipInterpolator

        P = np.asarray(P, "f8")
        t = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P[:, :2], axis=0), axis=1))]
        Q = PchipInterpolator(t, P)(np.linspace(0, t[-1], 40))
        d = np.gradient(Q[:, :2], axis=0)
        d /= np.linalg.norm(d, axis=1, keepdims=True) + 1e-9
        n = np.stack([-d[:, 1], d[:, 0]], -1) * (np.clip(Q[:, 2], 0, 2) * r)[:, None]
        c.drawPath(poly([tuple(q) for q in np.r_[Q[:, :2] + n, (Q[:, :2] - n)[::-1]]]), pt(col, al, blur=0.012))

    th, fa = {"shef": (.55, .55), "boss": (.65, .70)}.get(kind, (1, 1))
    if SIMPLE:  # морщин нет совсем
        c.restore()
        return
    for s in (-1, 1):
        for P, r, col, al in LINES:
            if P[0][1] > 1:  # без складки между бровями
                continue
            line([(x * s, z, w) for x, z, w in P], r * th, col, al * fa)
    for i in range(0 if kind == "shef" else 1):
        line([(x, 3.56 + i * .69 + .027 * x * x + .08 * sin(1.28 * x + .44 * i), max(.01, 1 - abs(x / 4.2))) for x in range(-4, 5)], .062, "944a38", 0.75)
    line([(-1.57, -7.41, .02), (-.34, -7.55, .86), (.84, -7.51, .76), (1.67, -7.37, .03)], .062, "743830", 0.7)
    c.restore()


def poly(P):
    q = skia.Path()
    q.moveTo(*P[0])
    for a in P[1:]:
        q.lineTo(*a)
    q.close()
    return q


def art7(tx):
    tx.add("lic8", 20, 30, faceart, 46)
    tx.add("licb8", 20, 30, lambda c: faceart(c, "boss"), 46)


def frontuv(tx, name, w, h):
    x, y, k, _, _ = tx.r[name]
    return lambda v: np.stack([x + np.where(v[..., 1] > 0, np.clip((v[..., 0] * 100 + w / 2), 0.05, w - 0.05), 0.05) * k, y + np.where(v[..., 1] > 0, np.clip(h / 2 - v[..., 2] * 100, 0.05, h - 0.05), 0.05) * k], -1)


def kesh7(key, fn):
    """Сетку считаем один раз и кладём рядом с кешем поз."""
    import hashlib

    d = os.path.join(os.environ.get("KESH", "/tmp"), "lepka")
    os.makedirs(d, exist_ok=True)
    src = open(os.path.abspath(__file__)).read()
    f = os.path.join(d, hashlib.md5((key + src[src.index("# ----" + "-" * 56 + " туловище") : src.index("# ---- " + "сцена")]).encode()).hexdigest()[:16] + ".npz")
    if os.path.exists(f):
        z = np.load(f)
        return {k: z[k] for k in z.files}
    m = fn()
    np.savez(f + ".%d.tmp.npz" % os.getpid(), **m)
    os.replace(f + ".%d.tmp.npz" % os.getpid(), f)
    return m


def orb7(g, c, r, m, rot=(0, 0, 0), M=None, n=20):
    a, b = np.meshgrid(np.linspace(0, 2 * pi, n + 1), np.linspace(-pi / 2 + 1e-3, pi / 2 - 1e-3, n // 2 + 1), indexing="ij")
    P = np.stack([np.cos(b) * np.cos(a) * r[0], np.cos(b) * np.sin(a) * r[1], np.sin(b) * r[2]], -1)
    A = (R_("z", np.degrees(rot[2])) @ R_("y", np.degrees(rot[1])) @ R_("x", np.degrees(rot[0])))[:3, :3]
    P = P @ A.T + np.asarray(c, "f8")
    Q = wl(P[..., 0], P[..., 1], P[..., 2])
    sheet(g, Q, m, out=wl(*np.asarray(c, "f8")), wrap=True)


def head7(tx):
    """Череп, лицо, уши и шея."""
    k = ("h", id(tx), KIND)
    if k not in _M:
        g = Geo()
        a, z = np.meshgrid(np.linspace(-pi, pi, 181), np.linspace(-12.19, 12.44, 171), indexing="ij")
        P = wl(*pp(a, z))
        sheet(g, P, SK7, frontuv(tx, "lic8" if KIND == "shef" else "licb8", 20, 30)(P), out=(0, 0, 0), wrap=True)
        for s in (-1, 1):
            orb7(g, (s * 8.46, -.08, -1.3), (1.32, 1.27, 2.53), SK7H, (.08, s * .18, -s * .2))
            orb7(g, (s * 8.73, -1.064, -1.26), (.72, .22, 1.53), SK7E, (.07, s * .27, -s * .26))
            tube7(g, [(s * 8.16, -1.27, -1.9), (s * 8.32, -1.36, -.54), (s * 9.17, -1.1, .19), (s * 9.42, -.8, -.4), (s * 9.22, -1.16, -1.82)], .20, [.2, .9, 1, .55, .22], SK7H)
        _M[k] = g.done()
    return _M[k]


EW, EC, EH = 1.66, 3.49, .48


def eyept(s, t, v):
    x = EC + t * EW
    z = .035 - .07 * t - .105 * t * t + EH * v * (1 - t * t)
    return s * x, fy(s * x, z) - .153 - (1 - t * t) * (1 - v * v) * .36, z


def eyes_s(gz=(0, 0), lid=0.0):
    """Простые глаза: тёмный овал с бликом; lid сплющивает овал."""
    g = Geo()
    K = max(1 - 0.95 * lid, .07)
    for s in (-1, 1):
        x, z = s * 3.45 - gz[0] * .7, .18 + gz[1] * .7
        y = float(fy(np.array(x), np.array(z)))
        orb7(g, (x, y + .03, z), (.66, .32, .86 * K), EYD, n=18)
        if K > .45:
            orb7(g, (x + .20, y - .28, z + .34 * K), (.18, .05, .18 * K), GLN, n=10)
    return g.done()


def eyes7(gz=(0, 0), lid=0.0):
    """Глаза с веками: lid 0 — открыты, 1 — закрыты (сжимаются к линии, как в мультфильме)."""
    if SIMPLE:
        return eyes_s(gz, lid)
    g = Geo()
    K = 1 - 0.95 * lid
    W = lambda x, y, z: wl(x, y, z * K)
    for s in (-1, 1):
        t, v = np.meshgrid(np.linspace(-1, 1, 31), np.linspace(-1, 1, 13), indexing="ij")
        sheet(g, W(*eyept(s, t, v)), EYW)
        gx, gzz = -gz[0], gz[1]  # взгляд
        for m, r, ofs in ((LSH, .615, .023), (IRI, .53, .041), (PUP, .347 * .8, .068)):
            a, v = np.meshgrid(np.linspace(0, 2 * pi, 33), np.linspace(0.02, 1, 8), indexing="ij")
            x = EC - .064 + r * v * np.cos(a) + s * gx
            z = .116 + r * v * np.sin(a) + gzz
            t = np.clip((x - EC) / EW, -0.99, 0.99)
            q = eyept(s, t, np.clip((z - (.035 - .07 * t - .105 * t * t)) / (EH * (1 - t * t)), -1, 1))
            sheet(g, W(q[0], q[1] - ofs, q[2]), m, wrap=True)
        q = eyept(s, np.array(-.047 + .12 * s + s * gx / EW), np.array(.46))
        orb7(g, (q[0], q[1] - .071, q[2] * K), (.085, .06, .088 * max(K, .2)), GLN, n=10)
        for d in (1, -1):
            def edge(t, v):
                x, _, z = eyept(s, t, np.full_like(t, d))
                e = np.maximum(1 - t * t, 0) ** .54
                z = z + v * d * e * (.84 if d == 1 else .741)
                return x, fy(x, z) - (.079 + .17 * np.sin(pi * v)) * (1 - v ** 3) * e - .089, z

            t, v = np.meshgrid(np.linspace(-1, 1, 33), np.linspace(0, 1, 9), indexing="ij")
            sheet(g, W(*edge(t, v)), SK7H)
            t = np.linspace(-1, 1, 21)
            tube7(g, np.stack(edge(t, 0 * t), -1) * [1, 1, K], .150 if d == 1 else .062, .14 + np.sin(pi * (t + 1) / 2), LSH if d == 1 else FLD, n=30)
            tube7(g, np.stack(edge(t, 0 * t + .85), -1) * [1, 1, K if d == 1 else 1], .068 if d == 1 else .05, .05 + np.sin(pi * (t + 1) / 2), FLD, n=30, k=6)
    return g.done()


def brows7(up=0.0, dn=0.0, m=BRW):
    """Брови плотными мазками, по ним несколько тонких штрихов."""
    g = Geo()
    path = [(1.15, 1.92, .35), (1.6, 1.97, .80), (3.48, 2.06, .90), (4.75, 2.04, .80), (5.49, 1.86, .50), (6.29, 1.52, .035)] if KIND == "shef" else [(1.15, 1.82, .35), (1.6, 1.90, .80), (3.48, 2.12, .90), (4.75, 2.16, .80), (5.49, 1.94, .50), (6.29, 1.58, .035)] if KIND == "boss" else [(1.061, 1.52, .4), (1.48, 1.67, .88), (3.48, 1.94, .934), (4.75, 2.19, .84), (5.49, 1.84, .55), (6.29, 1.23, .035)]
    if KIND in ("shef", "boss"):  # хмурятся втрое слабее прежнего
        dn = dn * .35
    for s in (-1, 1):
        P = np.array([(s * x, z + (.16 * s if KIND not in ("shef", "boss") else 0) + .55 * up - .50 * dn * (1 - sst(1.0, 4.5, x)) + .10 * dn, w) for x, z, w in path])
        x, z, w = P.T
        n = 22
        tube7(g, np.stack([x, fy(x, z) + .10, z], -1), BRR if KIND not in ("shef", "boss") else .24, w, m, n=n, k=10)
        for i in range(0 if SIMPLE else 3):
            tube7(g, np.stack([x, fy(x, z) - .30 * BRR / .49, z + (i - 1) * .16], -1), .030, w, (HRL, m, LSH)[i], n=n, k=5)
    return g.done()


BRR = .34


def mouth7(smile=0.0, op=0.0):
    """Губы едва намечены, между ними тонкая линия."""
    g = Geo()

    def lips(t, v):
        x = (3.23 + .28 * smile) * t
        z = -6.37 - .064 * t * t + .13 * t + .065 * np.cos(t * 5) + smile * (.683 + .26 * t) * t * t
        z = z + v * (1 - t ** 2) * np.where(v >= 0, .29 - .086 * Gs(t / .14), .44 + .5 * op)
        return x, fy(x, z) - .092 - (.08 + .21 * np.cos(v * 2.1 - .24)) * (1 - t * t), z

    t, v = np.meshgrid(np.linspace(-1, 1, 41), np.linspace(0, 1, 9), indexing="ij")
    for d, m in ((1, LPU), (-1, LPD)) if not SIMPLE else ():  # простой рот — одна линия
        sheet(g, wl(*lips(t, v * d)), m)
    t = np.linspace(-1, 1, 25)
    x, y, z = lips(t, 0 * t)
    tube7(g, np.stack([x, y - .02, z], -1), .085 + .25 * op, .25 + np.sin(pi * (t + 1) / 2), MTH, n=40, k=8)
    return g.done()


def hairpt(a, v):
    if KIND == "shef":  # округлая линия лба, без мыска; шапка тонкая
        h = 8.25 + .30 * np.minimum(a * a, 1.3) + 1.05 * Gs((np.abs(a) - .66) / .20) + .06 * np.sin(a * 7 + .3) - 7.0 / (1 + np.exp(-19 * (np.abs(a) - 1.10))) - 4.3 / (1 + np.exp(-9 * (np.abs(a) - 1.84)))
        z = h + (12.44 - h) * np.sin(v * pi * .5)
        x, y, z = pp(a, z)
        f = np.sin(pi * v) * Gs(a / .92)
        return x * 1.018 - .10 * v + f * .10, y * 1.020 - .10 * f, z + .08 + v * .22 + f * .18
    h = 8.12 + HLN * (.35 + .65 * Gs((np.abs(a) - .62) / .30)) - .66 * Gs(a / .37) + .24 * np.sin(a * 5 + .16) - 7.17 / (1 + np.exp(-19 * (np.abs(a) - 1.088))) - 4.5 / (1 + np.exp(-9 * (np.abs(a) - 1.84)))
    z = h + (12.44 - h) * np.sin(v * pi * .5)
    x, y, z = pp(a, z)
    f = np.sin(pi * v) * Gs(a / .92)
    if KIND == "boss":  # гладко назад, без высокого шлема
        return x * 1.020 - .15 * v + f * .18, y * 1.024 - .16 * f, z + .10 + v * .38 + f * .36
    return x * 1.026 - .25 * v + f * .35, y * 1.034 - .30 * f, z + .125 + v * .95 + f * 1.0


def hair7(m=HR7, l=HRL):
    """Волосы: гладкая шапка с ровным краем, поверх мягкие пряди набок и несколько светлых волосков."""
    k = ("hr", m, KIND)
    if KIND == "shef":
        l = HR8L
    if k not in _M:
        g = Geo()
        u, v = np.meshgrid(np.linspace(-pi, pi, 161), np.linspace(0, 1, 37), indexing="ij")
        sheet(g, wl(*hairpt(u, v)), m, out=(0, 0, 0.03), wrap=True)
        c = np.array([0, 0, 2.0])

        def on(a, v, o):
            p = np.stack(np.broadcast_arrays(*hairpt(a, v)), -1)
            d = p - c
            return p + d / np.linalg.norm(d, axis=-1, keepdims=True) * o

        for s in (-1, 1) if not SIMPLE else ():
            for j in range(8):
                f = np.array([0, .16, .41, .69, .88, 1])
                tube7(g, on(s * (1.16 + j * .15 + .77 * f), np.minimum(.96, .002 + .374 * f), .02), .045 if j in (2, 5) else .10, .02 + np.sin(pi * f) ** .52, l if j in (2, 5) else m, n=20, k=6)
        t = np.arange(13) / 12
        w = .02 + np.sin(t * pi) ** .65
        for j in range(9 if not SIMPLE else 0):  # пряди зачёса: широкие, утоплены в шапку
            a = -1.00 + 2.0 * j / 8
            tube7(g, on(a - .62 * t, .016 + t * .954, -.62 if KIND not in ("shef", "boss") else -.40), .95 if KIND not in ("shef", "boss") else .48, w, m, n=34, k=16)
        for a, b, o in ((-.62, .9, 1.0), (-.30, .8, .8), (.02, .95, 1.0), (.10, .5, .7), (.40, .85, .9), (.74, .7, .7)) if not SIMPLE else ():  # светлые волоски
            tube7(g, on(a - .62 * t * b, .03 + t * b, (.36 if o > .85 else .30) - (.12 if KIND == "shef" else 0)), .070 if KIND != "shef" else .040, w * o, l, n=34, k=6)
        _M[k] = g.done()
    return _M[k]


def usy7(m=None):
    """Тонкие седые усы: два мазка от середины и несколько волосков поверх."""
    k = ("us", KIND)
    if k not in _M:
        g = Geo()
        for s in (-1, 1):
            Q = [(s * .10, -5.02, .55), (s * .85, -5.02, .95), (s * 2.0, -5.32, .85), (s * 3.05, -5.95, .50), (s * 3.65, -6.62, .05)]
            trace(g, Q, .56, m or HR7G, off=-.12, n=30, k=12)
            for d in (-.22, .02, .24) if not SIMPLE else ():
                trace(g, [(x, z + d * w, w) for x, z, w in Q], .055, HRL, off=.40, n=30, k=5)
        _M[k] = g.done()
    return _M[k]


SPO = np.array([0, -.95, .92])  # посадка очков: на глазах, не на кончике носа


def rr8(a, b, r, n):
    """Контур прямоугольника 2a×2b со скруглёнными углами радиуса r: n точек поровну по длине, от середины правого края против часовой."""
    sa, sb = a - r, b - r
    segs = [((a, 0), (a, sb)), (None, (sa, sb, 0)), ((sa, b), (-sa, b)), (None, (-sa, sb, pi / 2)), ((-a, sb), (-a, -sb)), (None, (-sa, -sb, pi)), ((-sa, -b), (sa, -b)), (None, (sa, -sb, 1.5 * pi)), ((a, -sb), (a, 0))]
    L = [np.hypot(q[1][0] - q[0][0], q[1][1] - q[0][1]) if q[0] is not None else r * pi / 2 for q in segs]
    u = np.linspace(0, sum(L), n, endpoint=False)
    X, Z = [], []
    for v in u:
        for q, l in zip(segs, L):
            if v <= l:
                k = v / l
                if q[0] is not None:
                    X.append(q[0][0] + (q[1][0] - q[0][0]) * k); Z.append(q[0][1] + (q[1][1] - q[0][1]) * k)
                else:
                    cx, cz, a0 = q[1]
                    X.append(cx + r * np.cos(a0 + k * pi / 2)); Z.append(cz + r * np.sin(a0 + k * pi / 2))
                break
            v -= l
    return np.array(X), np.array(Z)


def rim8(g, P, r, w, m, k=160, n=12, cyc=False):
    """Трубка по точкам лепки с k кольцами вдоль пути (у tube7 k — это кольца, и их мало для оправы)."""
    P, w = np.asarray(P, "f8"), np.asarray(w, "f8")
    if cyc:
        P, w = np.concatenate([P, P[:1]], 0), np.r_[w, w[:1]]
    F.limb(g, wl(*P.T), [(v, v) for v in np.maximum(w, .02) * r * UN], m, n=n, k=k)


def spec8():
    """Очки в осях головы: прямоугольная тёмная оправа, золотые петли и мостик."""
    if "sp8" not in _M:
        g = Geo()
        cp = lambda v, e: np.sign(v) * np.abs(v) ** e
        for s in (-1, 1):
            x, z = rr8(3.05, 1.40, .62, 200)  # прямоугольник со скруглёнными углами, без граней
            x, z = 3.96 + x, -1.05 + z + .06 * x / 3.05
            P = np.stack([s * x, -11.62 + .23 * (x - 3.98) - .19 * z, z], -1) + SPO
            rim8(g, P, .34, np.ones(200), OPB, cyc=True)
            x, z = rr8(3.05, 1.40, .62, 200)  # верхняя планка по той же форме: от правого края через верх к левому
            x, z = x[:101], z[:101]
            w = .55 + .45 * np.clip(z / 1.40, 0, 1)
            x, z = 3.96 + x, -1.05 + z + .06 * x / 3.05
            tube7(g, np.stack([s * x, -11.62 + .23 * (x - 3.98) - .19 * z, z], -1) + SPO, .40, w, OPB)
            tube7(g, np.array([(s * 6.86, -10.72, -.78), (s * 7.57, -10.28, -.64), (s * 8.15, -7, .14), (s * 8.75, -1.2, .96), (s * 8.80, .61, .43)]) + SPO, .24, np.ones(5), OPB, n=24, k=8)
            orb7(g, np.array([s * 7.24, -10.76, -.77]) + SPO, (.34, .26, .22), GLD7, n=12)
        tube7(g, np.array([(-1.32, -12.38, -.44), (-.83, -12.79, -.05), (0, -13.14, .12), (.83, -12.79, -.05), (1.32, -12.38, -.44)]) + SPO, .22, np.ones(5), OPB, n=24, k=8)
        _M["sp8"] = g.done()
    return _M["sp8"]


def hinge8(q):
    """Точка дужки у петли в осях головы: q = 'L' — его левая рука."""
    s = 1 if q == "L" else -1  # у лепки +x слева от шефа
    return wl(*(np.array([s * 7.45, -10.2, -.68]) + SPO))


# ------------------------------------------------------------ туловище: оси сидящего прямо, начало — середина плеч
def fbody7(p):
    q = mir(p)
    d = ell3(q, (0, 0.010, -0.160), (0.222, 0.150, 0.255))
    d = smin(d, ell3(q, (0, 0.075, -0.370), (0.238, 0.205, 0.235)), 0.12)
    d = smin(d, ell3(q, (0.070, 0.062, -0.135), (0.100, 0.082, 0.110)), 0.07)
    d = smin(d, cone(q, (0.02, -0.016, 0.006), (0.214, -0.012, -0.062), 0.075, 0.071), 0.085)
    d = smin(d, cone(q, (0.045, 0.030, -0.44), (0.050, 0.010, -0.70), 0.190, 0.195), 0.10)
    d = smin(d, cone(q, (0, -0.010, 0.02), (0, 0.000, 0.10), 0.080, 0.060), 0.04)
    return d


VT, VB = 0.080, -0.262  # раскрытие пиджака: верх и пуговица


def vx(z):
    """Полуширина выреза на высоте z."""
    u = np.clip((z - VB) / (VT - VB), 0, 1.2)
    return 0.004 + 0.058 * u ** 0.85


def fjack(p):
    """Пиджак: слой поверх тела, спереди вырез, вдоль него лацканы со ступенькой."""
    q = mir(p)
    x, z = q[..., 0], p[..., 2]
    fr = sst(0.0, 0.03, p[..., 1])
    e = x - vx(z)  # от края выреза наружу
    inn = 1 - sst(-0.001, 0.009, e)
    open_ = inn * fr * sst(VB - 0.004, VB + 0.004, z)
    lw = np.interp(z, [VB, VB + 0.06, -0.075, -0.0701, -0.070, -0.045, -0.0449, 0.02, 0.07], [0.012, 0.050, 0.082, 0.082, 0.050, 0.046, 0.066, 0.058, 0.050])  # ширина лацкана, ступенька
    lap = sst(-0.002, 0.002, e) * (1 - sst(lw - 0.0035, lw + 0.0005, e)) * fr * sst(VB, VB + 0.02, z)
    low = sst(-0.0025, 0.0025, x - 0.004 * 0) * 0
    seam = np.exp(-((x) / 0.0022) ** 2) * fr * (1 - sst(VB - 0.01, VB, z))  # полы
    pk = np.exp(-((z + 0.128 + 0.10 * (p[..., 0] + 0.115)) / 0.0085) ** 4) * np.exp(-((p[..., 0] + 0.115) / 0.043) ** 8) * fr  # карман слева на груди
    fold = 0.0022 * np.sin(z * 70 + x * 26 + 1.2 * np.sin(x * 40)) * sst(0.09, 0.17, x) * (1 - sst(-0.12, -0.02, z)) * fr
    th = 0.0115 - 0.030 * open_ - 0.006 * seam + 0.0035 * pk + fold + low
    neck = sst(0.058, 0.072, z + 0.35 * p[..., 1] * 0)  # выше воротника пиджака нет
    return fbody7(p) - th + 0.05 * neck


def fshirt(p):
    return np.maximum(fbody7(p) - 0.0035, -(p[..., 1] - 0.01))


def tiew(z):
    return np.interp(z, [-0.36, -0.30, -0.10, -0.012, -0.004, 0.008, 0.024, 0.040, 0.052, 0.058], [0.038, 0.040, 0.0255, 0.0135, 0.0140, 0.0185, 0.0235, 0.0220, 0.0130, 0.006])


def ftie(p):
    """Галстук: узел каплей, под ним перехват, дальше полотно расширяется книзу."""
    x, z = np.abs(p[..., 0]), p[..., 2]
    w = tiew(z)
    knot = sst(-0.010, 0.006, z)
    b = np.clip(1 - (x / np.maximum(w, 1e-4)) ** 2, 0, 1) ** 0.5
    ins = 1 - sst(-0.002, 0.002, x - w)
    th = -0.012 + ins * (0.0185 + 0.0035 * b + knot * (0.0045 + 0.0110 * b)) - 0.0030 * np.exp(-((z + 0.010) / 0.004) ** 2)
    th = th - 0.03 * sst(0.052, 0.060, z) - 0.03 * (1 - sst(-0.345, -0.335, z))
    return np.maximum(fbody7(p) - th, -(p[..., 1] - 0.01))


def front7(fn, x, z):
    """y передней поверхности объёма fn в точках (x, z)."""
    x, z = np.broadcast_arrays(np.asarray(x, "f8"), np.asarray(z, "f8"))
    y = np.linspace(0.30, 0.0, 601)
    d = fn(np.stack([np.repeat(x[..., None], 601, -1), np.broadcast_to(y, x.shape + (601,)), np.repeat(z[..., None], 601, -1)], -1))
    return y[np.argmax(d < 0, -1)]


def stripes7(m=TI7S):
    """Редкие тонкие полоски на галстуке."""
    g = Geo()
    for i in range(9):
        z0 = -0.034 - 0.034 * i
        u = np.linspace(-1, 1, 11)
        w = tiew(np.array(z0)) * 0.92
        x = u * w
        z = z0 + 0.45 * x
        x = np.clip(x, -tiew(z) * 0.95, tiew(z) * 0.95)
        F.limb(g, np.stack([x, front7(ftie, x, z) + 0.0002, z], -1), [(0.0011, 0.0011)] * 11, m, n=11, k=6)
    return g.done()


def collar7():
    """Воротник рубашки: стойка вокруг шеи и два широких крыла с острыми концами."""
    g = Geo()
    a = np.linspace(-pi, pi, 97)
    zt = 0.098 - 0.026 * np.cos(a / 2) ** 6
    P = np.stack([np.stack([0.0870 * np.sin(a) * k, 0.004 + 0.091 * np.cos(a) * k, zt - d], -1) for k, d in ((0.94, 0.03), (0.965, 0.002), (0.985, 0), (1.0, 0.003), (1.03, 0.03), (1.05, 0.06))], 1)
    sheet(g, P, SH7, out=(0, 0.004, -0.4), wrap=True, two=True)
    f = hmap()
    q = [np.array(v) for v in ((0.0095, 0.040), (0.066, 0.086), (0.092, 0.052), (0.045, -0.020))]  # у узла, у шеи, наружный угол, конец
    n = 21
    u, v = np.meshgrid(np.linspace(0, 1, n), np.linspace(0, 1, n), indexing="ij")
    B = ((1 - u) * (1 - v))[..., None] * q[0] + (u * (1 - v))[..., None] * q[1] + (u * v)[..., None] * q[2] + ((1 - u) * v)[..., None] * q[3]
    nk = np.sqrt(np.clip(0.0935 ** 2 - B[..., 0] ** 2, 0, None)) + 0.006  # не глубже стойки
    top = sst(0.030, 0.060, B[..., 1])
    y = np.maximum(f(B[..., 0], B[..., 1]) + 0.0200, nk * top) + 0.0045 * np.sin(pi * v) + 0.004 * v
    from scipy.ndimage import gaussian_filter

    y = gaussian_filter(y, 1.6, mode="nearest")
    for s in (-1, 1):
        P = np.stack([s * B[..., 0], y, B[..., 1]], -1)
        sheet(g, P, SH7, two=True)
        for E in (P[:, -1], P[0], P[-1]):  # толщина края
            sheet(g, np.stack([E, E - [0, 0.0055, 0]], 1), SH7, two=True)
        E = np.concatenate([P[0, 2:], P[1:, -1], P[-1, ::-1][1:-2]], 0)
        F.limb(g, E + [0, 0.0004, 0], [(0.0008, 0.0008)] * len(E), SHE, n=len(E), k=5)
    return g.done()


def hmap():
    """Высота передней поверхности тела по (x, z)."""
    if "hm" not in _M:
        xs, zs = np.arange(-0.26, 0.2601, 0.004), np.arange(-0.48, 0.1001, 0.004)
        X_, Z_ = np.meshgrid(xs, zs, indexing="ij")
        a, b = np.zeros_like(X_), np.full_like(X_, 0.35)
        for _ in range(16):
            c = (a + b) / 2
            i = fbody7(np.stack([X_, c, Z_], -1)) < 0
            a, b = np.where(i, c, a), np.where(i, b, c)
        from scipy.interpolate import RegularGridInterpolator

        _M["hm"] = RegularGridInterpolator((xs, zs), a, bounds_error=False, fill_value=None)
    return lambda x, z: _M["hm"](np.stack([x, z], -1))


def lapels(m, edge=SU7E):
    """Лацканы и ворот пиджака: выпуклые накладки с толстым краем и ступенькой."""
    g = Geo()
    f = hmap()
    n, k = 40, 14
    zi = -0.010
    xi = vx(np.array(zi)) - 0.004
    for s in (-1, 1):
        for part in (0, 1):
            u = np.linspace(0, 1, n)
            if part == 0:
                z0 = VB - 0.002 + (zi - VB) * u
                x0 = vx(z0) - 0.005
                x1 = np.interp(u, [0, 0.25, 0.6, 0.9, 1], [0.008, 0.052, 0.102, 0.134, 0.140])
                z1 = np.interp(u, [0, 0.25, 0.6, 0.9, 1], [VB + 0.004, VB + 0.052, VB + 0.130, VB + 0.206, VB + 0.236])
            else:
                z0 = zi - 0.004 + (0.088 - zi) * u
                x0 = vx(z0) - 0.005
                x1 = np.interp(u, [0, 0.12, 0.5, 1], [0.118, 0.128, 0.128, 0.100])
                z1 = np.interp(u, [0, 0.12, 0.5, 1], [0.010, 0.016, 0.040, 0.080])
            from scipy.ndimage import gaussian_filter1d

            x1, z1 = (gaussian_filter1d(q, 1.6, mode="nearest") for q in (x1, z1))
            v = np.linspace(0, 1, k)
            x = x0[:, None] + (x1 - x0)[:, None] * v
            z = z0[:, None] + (z1 - z0)[:, None] * v
            h = np.interp(v, [0, 0.10, 0.25, 0.8, 0.97, 1.0], [0.0060, 0.0175, 0.0215, 0.0195, 0.0180, 0.0150]) + 0.003 * part
            if part == 0:
                h = h[None] * (0.72 + 0.28 * sst(0, 0.2, u))[:, None]
            else:
                h = np.broadcast_to(h[None], x.shape)
            y = f(x, z) + h
            P = np.stack([s * x, y, z], -1)
            # край: снаружи и по ступеньке — вниз к пиджаку
            e1 = np.stack([P[:, -1], P[:, -1] - np.stack([0 * u, 0 * u + 0.012, 0 * u], -1)], 1)
            j = -1 if part == 0 else 0
            e2 = np.stack([P[j], P[j] - np.array([0, 0.012, 0])], 0)
            N = np.cross(np.gradient(P, axis=0), np.gradient(P, axis=1))
            N /= np.maximum(np.linalg.norm(N, axis=-1, keepdims=True), 1e-9)
            N = np.where(N[..., 1:2] < 0, -N, N)
            E = np.concatenate([P[0, 3:-1], P[1:, -1]], 0) if part else np.concatenate([P[2:, -1], P[-1, ::-1][1:-3]], 0)
            F.limb(g, E + [0, 0.0006, 0], [(0.0010, 0.0010)] * len(E), edge, n=len(E), k=5)
            wheels.grid(g, P, N, m), wheels.grid(g, P[::-1], N[::-1], m)
            for E, d in ((e1, (s, 0.1, 0.1)), (e2, (0, 0.1, 1.0 if part == 0 else -1.0))):
                Ne = np.zeros_like(E) + unit(np.array(d, "f8"))
                wheels.grid(g, E, Ne, m), wheels.grid(g, E[::-1], Ne[::-1], m)
    return g.done()


def torso7(suit=SU7, tie=TI7, trim=SU7D, edge=SU7E, stripe=TI7S):
    k = ("t", suit, tie)
    if k not in _M:
        a = kesh7("jack", lambda: mesh(fjack, (-0.30, -0.22, -0.62), (0.30, 0.26, 0.10), 0.0044, 0))
        b = kesh7("shirt", lambda: mesh(fshirt, (-0.09, 0.0, -0.32), (0.09, 0.26, 0.052), 0.005, 0))
        c = kesh7("tie", lambda: mesh(ftie, (-0.06, 0.0, -0.36), (0.06, 0.27, 0.07), 0.0026, 0))
        g = Geo()  # платок и пуговицы
        q = [(-0.156, -0.124), (-0.112, -0.122), (-0.076, -0.128), (-0.086, -0.108), (-0.118, -0.082), (-0.136, -0.100)]
        g.face([(x, surf(x, z) + 0.0155 - 0.10 * (z + 0.13), z) for x, z in q], SH7)
        for z in (VB - 0.012, VB - 0.105):
            y = surf(0.010, z) + 0.0125
            g.lathe([(0, 0.004), (0.0085, 0.004), (0.0100, 0.0025), (0.0100, 0)][::-1], BTN, T_(0.010, y, z) @ R_("x", -90), 20)
        _M[k] = [dict(a, G=np.full(len(a["T"]), suit)), dict(b, G=np.full(len(b["T"]), SH7)), dict(c, G=np.full(len(c["T"]), tie)), collar7(), stripes7(stripe), lapels(trim, edge), g.done()]
    return _M[k]


def surf(x, z):
    """y передней поверхности тела в точке (x, z)."""
    y = np.linspace(0, 0.3, 601)
    d = fbody7(np.stack([np.full(601, x), y, np.full(601, z)], -1))
    return float(y[np.argmax(d > 0)])


# ------------------------------------------------------------ рукава
def sleeve7(S, E, W, s, suit=SU7, trim=SU7D):
    """Рукав от плеча S через локоть E к запястью W; мягкий сгиб, складки, манжета, пуговицы."""
    g = Geo()
    S, E, W = (np.asarray(v, "f8") for v in (S, E, W))
    a, b = unit(E - S), unit(W - E)
    lf = np.linalg.norm(W - E)
    We = W - b * 0.022
    P = [S - a * 0.045 + np.array([-s * 0.02, 0, 0.0]), S + a * 0.02, S + (E - S) * 0.45, E - a * 0.055, E + (b - a) * 0.012, E + b * 0.055, E + (We - E) * 0.6, We]
    R = [(0.056, 0.056), (0.073, 0.078), (0.068, 0.074), (0.064, 0.068), (0.064, 0.066), (0.061, 0.063), (0.051, 0.055), (0.043, 0.046)]
    Q = np.asarray(P)
    from scipy.interpolate import PchipInterpolator

    d = np.r_[0, np.cumsum(np.linalg.norm(np.diff(Q, axis=0), axis=1))]
    K, n = 74, 44
    u = np.linspace(0, d[-1], K)
    C_, r = PchipInterpolator(d, Q)(u), PchipInterpolator(d, np.asarray(R))(u)
    t = np.gradient(C_, axis=0)
    t /= np.linalg.norm(t, axis=1, keepdims=True)
    bi = b - a
    bi = unit(bi - 0) if np.linalg.norm(bi) > 0.2 else np.array([0, 1.0, 0])  # внутрь сгиба
    A = np.linspace(0, 2 * pi, n, endpoint=False)
    rg = []
    ue = d[4]
    fl = min(1.0, np.linalg.norm(b - a) / 1.0)
    for i in range(K):
        y = unit(bi - t[i] * (bi @ t[i]))
        x = np.cross(t[i], y)
        v = (u[i] - ue)
        ca = np.cos(A)
        w = np.exp(-(v / 0.075) ** 2) * fl * (0.35 + 0.65 * np.clip(ca, 0, 1)) * 0.075 * np.sin(v * 175 + 1.3 * np.sin(A * 1.0) + 0.6)
        w = w + 0.022 * np.sin(u[i] * 70 + 2 * np.sin(A + 1)) * np.exp(-((u[i] - 0.10) / 0.07) ** 2)
        w = w + 0.030 * np.sin(u[i] * 150 + 1.5 * np.cos(A)) * np.exp(-((u[i] - d[-1] + 0.045) / 0.030) ** 2)
        rg.append(C_[i] + (ca * r[i, 0] * (1 + w))[:, None] * y + (np.sin(A) * r[i, 1] * (1 + 0.5 * w))[:, None] * x)
    e = np.asarray(rg[-1]) - C_[-1]
    rg.append(C_[-1] + e * 0.93 + t[-1] * 0.0015)
    rg.append(C_[-1] + e * 0.86 - t[-1] * 0.020)
    F.shell(rg, suit, g, cap0=True)
    ax = b
    y = unit(np.array([0, 0, 1.0]) - ax * ax[2]) if abs(ax[2]) < 0.9 else unit(np.array([1.0, 0, 0]) - ax * ax[0])
    x = np.cross(ax, y)
    rr_ = []
    for z, q in ((-0.030, 0.0375), (0.004, 0.0385), (0.013, 0.0385), (0.0155, 0.0370), (0.0135, 0.0345), (-0.02, 0.0335)):  # белая манжета
        rr_.append(W + ax * z + (np.cos(A) * q)[:, None] * y + (np.sin(A) * q * 0.94)[:, None] * x)
    F.shell(rr_, SH7, g)
    o = unit(-bi * 0.55 + np.cross(b, bi) * s * 0.85)
    for i in range(3):
        p = We - b * (0.014 + 0.017 * i)
        k = np.linalg.norm(np.array([o @ unit(bi - b * (bi @ b)), o @ np.cross(b, unit(bi - b * (bi @ b)))]) / np.array([0.0445, 0.0475]))
        c = p + o / k
        g.lathe([(0.0062, -0.002), (0.0062, 0.0018), (0.0045, 0.003), (0, 0.003)], BTN, frm(o, b, c), 14)
    return g.done()


def frm(d, up, o):
    d = unit(d)
    y = unit(np.asarray(up, "f8") - d * (np.asarray(up, "f8") @ d))
    A = np.eye(4)
    A[:3, 0], A[:3, 1], A[:3, 2], A[:3, 3] = np.cross(y, d), y, d, o
    return A


# ------------------------------------------------------------ кисти от анатомической основы
def hands7(m, tx, p):
    """Из полной фигуры оставить только кисти."""
    k = ("hm", id(m))
    if k not in _M:
        sk = m.sk
        a = m.mesh(tx, Poza(m), None)  # исходная поза
        n0 = len(m.tri[0][0])
        v = a["V"] + [0, 0, m.low]
        w = np.zeros(len(v), bool)
        for q in "LR":
            W0, E0 = sk.h[BONES["wrist." + q]], sk.h[BONES["lowerarm01." + q]]
            d = unit(W0 - E0)
            w |= ((v - W0) @ d > -0.035) & (np.linalg.norm(v - W0, axis=1) < 0.26)
        ok = w[a["T"]].all(1)
        ok[n0:] = False
        used = np.unique(a["T"][ok])
        mp = np.full(len(a["V"]), -1, "i4")
        mp[used] = np.arange(len(used))
        _M[k] = ok, used, mp[a["T"][ok]]
    a = m.mesh(tx, p, None)
    ok, used, T = _M[k]
    return dict(V=a["V"][used], N=a["N"][used], U=np.full((len(used), 2), -1.0), T=T, G=np.full(len(T), SK7H), O=a["O"][ok])


def headH(p, name="shef"):
    """Матрица головы в позе p: поворот от позы, а место держится ворота, чтобы при наклоне шея не вытягивалась."""
    A = pre(p, "head").copy()
    k = ("rest", id(p.sk))
    if k not in _M:
        q = Poza(p.m)
        _M[k] = (np.linalg.inv(pre(q, "spine01")) @ pre(q, "head"))[:3, 3]
    c = (pre(p, "spine01") @ np.r_[_M[k], 1])[:3]
    A[:3, 3] = vlerp(A[:3, 3], c, 0.95) - A[:3, 2] * 0.006
    return A @ T_(*(HO8 if name in ("shef", "boss") else HO)) @ S_(HS8 if name == "shef" else 1.03 if name == "boss" else HS)


def lep(X, tx, name, p, M, smile=0.0, op=0.0, lid=0.0, up=0.0, dn=0.3, gz=(0, 0), body=True, glasses=False, legs=False):
    """Вылепленный человек в позе p. Возвращает матрицу головы."""
    m = kto(name)
    use(name)
    if name == "shef":  # тяжёлые веки: глаз всегда чуть прикрыт
        lid = 0.13 + 0.87 * lid
        smile = 0.14 + smile  # уголки рта не вниз
    suit, trim, edge, tie, stripe, hair, brow = WEAR[name]
    X.add(hands7(m, tx, p), M)
    H = headH(p, name)
    X.add(head7(tx), M @ H).add(hair7(hair), M @ H).add(mouth7(smile, op), M @ H)
    X.add(eyes7(gz, lid), M @ H).add(brows7(up, dn, brow or BRW), M @ H)
    if name == "boss":
        X.add(usy7(), M @ H)
    if glasses:
        X.add(spec8(), M @ H)
    if body:
        B = pre(p, "spine01") @ T_(*BO)
        a, b = (B @ [0, -0.004, 0.02, 1])[:3], (H @ [0, -0.012, -0.050, 1])[:3]  # шея от ворота к голове
        c = (B @ [0, 0.000, 0.095, 1])[:3]
        g = Geo()
        F.limb(g, [a, vlerp(c, (a + b) / 2, 0.35), vlerp(b, c, 0.35), b], [(0.084, 0.088), (0.083, 0.088), (0.082, 0.086), (0.078, 0.082)] if name in ("shef", "boss") else [(0.071, 0.077), (0.070, 0.076), (0.070, 0.076), (0.068, 0.072)], SK7H, n=16, k=40, side=tuple(B[:3, 0]))
        X.add(g.done(), M)
        for g in torso7(suit, tie, trim, edge, stripe):
            X.add(g, M @ B)
        for q, s in (("L", -1), ("R", 1)):
            X.add(sleeve7(p.at("upperarm01." + q), p.at("lowerarm01." + q), p.at("wrist." + q), s, suit, trim), M)
    if legs:
        g = Geo()
        for q in "LR":
            a, b, c = (np.asarray(p.at(v + q)) for v in ("upperleg01.", "lowerleg01.", "foot."))
            F.limb(g, [a + [0, 0, 0.05], (a + b) / 2, b, (b + c) / 2, c], [(0.105, 0.115), (0.092, 0.100), (0.074, 0.082), (0.068, 0.076), (0.064, 0.072)], suit, n=30, k=24)
        X.add(g.done(), M)
    use("shef")
    return H


SIMPLE, RK = True, 0.65  # 24.12: люди нарочно простые; RK — насколько выражен рельеф лица
EYD = mat2("3a2e2c", "2a201e", "181012", "100a0c", "6a5a58", "3a2e2c", hard=2, hiw=0.5, line=0)
HO, HS = (0, 0.005, 0.044), 1.0  # где середина головы от сустава и крупность
HO8, HS8 = (0, 0.012, 0.030), 1.07  # шеф: голова ниже и крупнее, подбородок почти на воротнике
BO = (0, 0.084, 0.110)

if art7 not in V5.EXTRA5:
    V5.EXTRA5.append(art7)
# ---- сцена

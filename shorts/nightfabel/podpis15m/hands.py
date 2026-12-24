"""Кисти-рисунки: перо, печать, домик, счёт на пальцах. python hands.py [имя ...] -> POD/spr/*.png"""
import json, os, sys
from multiprocessing import Pool
import cv2
import numpy as np
from toon import *

D = json.load(open(POD + "/poses.json"))
OUT = POD + "/spr"
FING = ["thumb", "index", "middle", "ring", "little"]
RED = dict(lt="ff6a4d", md="e23b34", sh="9c1f33", ln="5c0f22", hi="ffc9a8", bk="ff7a4a")
WOOD = dict(lt="c9793f", md="96502a", sh="5a2820", ln="35141a", hi="ffd49a", bk="c8643c")
GOLD = dict(lt="ffe08a", md="e0a63c", sh="8f5a26", ln="54300f", hi="fffbe0", bk="ffbf5a")
INKY = dict(lt="4b526b", md="262a3d", sh="12131f", ln="080910", hi="cdd8f5", bk="5e6d9c", hiw=0.9)
RUB = dict(lt="7d2430", md="571622", sh="340c18", ln="1d060e", hi="e98a88", bk="8a2c36")
WALL = dict(lt="fff7e4", md="f3e2c4", sh="b7a3b0", ln="6b5570", hi="ffffff", bk="ffffff", hard=True)
ROOF = dict(lt="f2553f", md="d93a35", sh="96203a", ln="560f25", hi="ffc0a0", bk="ff7a4a", hard=True)
DOOR = dict(lt="3f7fb8", md="2d639a", sh="1d3f70", ln="14284a", hi="bfe0ff", bk="5a9ad0", hard=True)
GLASS = dict(lt="ffe9a0", md="ffd36a", sh="d99a4a", ln="7a4a2a", hi="ffffff", bk="ffe9a0", hard=True)
STEEL = dict(lt="e9eef8", md="b7c1d6", sh="6a7594", ln="333b55", hi="ffffff", bk="9fb4e0")


def load(n):
    z = np.load(f"{POD}/mesh/{n}.npz")
    return z["v"].astype("f8"), z["t"], z["g"], z["j"].reshape(5, 3, 2, 3).astype("f8"), z["n"].reshape(5, 3, 3).astype("f8")


def sleeve(m, k0, suit, cuff, cl=0.013, L=0.30, wide=0.022, watch=False, wr=0.0016, seed=3):
    """Манжета и рукав вдоль −Y. Номера деталей: k0 манжета, k0+1 рукав, k0+2 пуговицы, k0+3.. часы."""
    r = np.random.default_rng(seed)
    ph = r.uniform(0, 6.28, 6)

    def tube(pr, w=0.0):
        def f(a, b):
            j = b * (len(pr) - 1)
            i = min(int(j), len(pr) - 2)
            y, x, z, c = np.array(pr[i]) * (1 - j + i) + np.array(pr[i + 1]) * (j - i)
            t = -2 * np.pi * a
            e = 2 / 2.25
            q = w * min(1, b * 7) * (np.sin(3 * t + y * 90 + ph[0]) * 0.5 + np.sin(2 * t - y * 62 + ph[1]) * 0.8)
            return np.array([np.sign(np.cos(t)) * abs(np.cos(t)) ** e * (x + q), y, np.sign(np.sin(t)) * abs(np.sin(t)) ** e * (z + q) + c])

        return grid(f, 96, max(6, len(pr) * 3))

    y0 = -0.030
    v, t = tube([(y0 - 0.004, 0.0335, 0.0238, 0.0045), (y0 + 0.001, 0.0350, 0.0254, 0.0045), (y0, 0.0375, 0.0278, 0.0045), (y0 - 0.012, 0.0380, 0.0283, 0.0045), (y0 - 0.05, 0.0382, 0.0283, 0.0045)])
    m.add(v, t, k0)
    y1 = y0 - cl
    v, t = tube([(y1 - 0.004, 0.039, 0.030, 0.0045), (y1 + 0.001, 0.0415, 0.0325, 0.0045), (y1, 0.0440, 0.0350, 0.0045)] + [(y1 - L * k, 0.0445 + wide * k, 0.0355 + wide * k, 0.0045 + 0.006 * k) for k in np.linspace(0.02, 1, 14)], wr)
    m.add(v, t, k0 + 1)
    if watch:
        y = y0 + 0.011
        v, t = tube([(y + 0.009, 0.0335, 0.0232, 0.0045), (y + 0.0085, 0.0352, 0.0250, 0.0045), (y - 0.0085, 0.0352, 0.0250, 0.0045), (y - 0.009, 0.0335, 0.0232, 0.0045)])
        m.add(v, t, k0 + 3)


def base(n):
    v, t, g, j, nn = load(n)
    m = Mesh()
    m.add(v, t, g)
    return m, j, nn


def nailset(M, skin=SKIN):
    M[0] = skin
    for i in range(1, 6):
        M[i] = NAIL
    return M


def crease(cv, to2d, j, nn, Z, ss, sc, side=1, col="8a3f45", fingers=range(1, 5), seg=(1, 2), wid=1.0):
    """Складки на сгибах: две-три короткие дуги поперёк пальца."""
    import skia

    for k in fingers:
        for s in seg:
            p = j[k, s, 0]
            d = u(j[k, s, 1] - j[k, s, 0])
            n = nn[k, s] * side
            w = u(np.cross(d, n))
            r = (0.0098, 0.0104, 0.0106, 0.0098, 0.0088)[k] * (0.92 if s == 2 else 1)
            for q, (o, a) in enumerate(((-0.0022, 0.62), (0.0006, 0.80), (0.0034, 0.55))):
                pts = []
                for x in np.linspace(-a, a, 9):
                    h = np.sqrt(max(0, 1 - (x) ** 2))
                    pts.append(p + d * (o + 0.0016 * (1 - x * x) * (1 if q else -1)) + w * x * r + n * r * h * 1.03)
                X, Y, dep = to2d(np.array(pts))
                # видна ли складка
                xi, yi = np.clip((X * ss).astype(int), 0, Z.shape[1] - 1), np.clip((Y * ss).astype(int), 0, Z.shape[0] - 1)
                ok = (-dep * 1000 - Z[yi, xi]) < 3.5
                if ok.sum() < 6:
                    continue
                pa = skia.Path()
                X, Y = X[ok], Y[ok]
                pa.moveTo(float(X[0]), float(Y[0]))
                for x, y in zip(X[1:], Y[1:]):
                    pa.lineTo(float(x), float(y))
                P = skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=float(sc * 0.00042 * wid * (1.25 if q == 1 else 0.85)), StrokeCap=skia.Paint.kRound_Cap, Color=skia.Color(*[int(z) for z in hexc(col)[::-1]], 150 if q == 1 else 90))
                cv.drawPath(pa, P)


def over(im, fn):
    import skia

    a = im.copy()
    s = skia.Surface(a, colorType=skia.kBGRA_8888_ColorType)
    fn(s.getCanvas())
    s.flushAndSubmit()
    a[..., 3] = im[..., 3]
    a[..., :3] = np.minimum(a[..., :3], im[..., 3:])
    return a


def sprite(n, pose, view, up, size, scale, centre, mats, build=None, suit=NAVY, light=(-0.55, 0.62, 0.56), cre=None, sl=True, **k):
    m, j, nn = base(pose)
    M = nailset({}, k.pop("skin", SKIN))
    if sl:
        sleeve(m, 10, suit, WHITE, watch=k.pop("watch", False), L=k.pop("L", 0.30), wide=k.pop("wide", 0.022))
        M.update({10: WHITE, 11: suit, 12: GOLD, 13: COAL})
    if build:
        build(m, M)
    M.update(mats)
    im, to2d, (Z, I) = draw(m.done(), M, view, up, size, scale, light, centre, **k)
    if cre is not None:
        im = over(im, lambda c: crease(c, to2d, j, nn, Z, 2, scale, **cre))
    return im, to2d


def on(im, c=(120, 90, 60)):
    a = im[..., 3:].astype("f4") / 255
    return (im[..., :3] + np.array(c, "f4") * (1 - a)).clip(0, 255).astype("u1")




def pen_mesh(m, M, k0=20):
    q = D["poses"]["pen"]["pen"]
    p, d = np.array(q["p"]), u(q["d"])
    v, t = lathe([(0.0002, 0), (0.0011, 0.004), (0.0030, 0.013), (0.0036, 0.021), (0.0033, 0.024)], p, d, 40)
    m.add(v, t, k0)
    v, t = lathe([(0.0038, 0.0235), (0.0046, 0.0245), (0.0050, 0.046)], p, d, 40)
    m.add(v, t, k0 + 1)
    v, t = lathe([(0.0052, 0.0465), (0.0060, 0.0468), (0.0060, 0.0502), (0.0052, 0.0505)], p, d, 40)
    m.add(v, t, k0)
    v, t = lathe([(0.0057, 0.0508), (0.0062, 0.060), (0.0061, 0.098), (0.0056, 0.122), (0.0040, 0.1285), (0.0004, 0.1300)], p, d, 40)
    m.add(v, t, k0 + 2)
    v, t = lathe([(0.0062, 0.0935), (0.0067, 0.0938), (0.0067, 0.0966), (0.0062, 0.0968)], p, d, 40)
    m.add(v, t, k0)
    M.update({k0: GOLD, k0 + 1: INKY, k0 + 2: INKY})


def marker_mesh(m, M, k0=20):
    """Толстый жёлтый маркер в той же щепоти."""
    q = D["poses"]["pen"]["pen"]
    p, d = np.array(q["p"]), u(q["d"])
    v, t = lathe([(0.0003, 0), (0.0021, 0.001), (0.0026, 0.004), (0.0026, 0.011)], p, d, 40)
    m.add(v, t, k0)
    v, t = lathe([(0.0032, 0.0105), (0.0050, 0.012), (0.0062, 0.026), (0.0062, 0.031)], p, d, 40)
    m.add(v, t, k0 + 1)
    v, t = lathe([(0.0068, 0.0315), (0.0074, 0.033), (0.0074, 0.112), (0.0070, 0.114), (0.0070, 0.120), (0.0062, 0.1215), (0.0004, 0.1220)], p, d, 48)
    m.add(v, t, k0 + 2)
    v, t = lathe([(0.0076, 0.050), (0.0079, 0.051), (0.0079, 0.082), (0.0076, 0.083)], p, d, 48)
    m.add(v, t, k0 + 1)
    M.update({k0: GOLD, k0 + 1: RUB, k0 + 2: dict(GOLD, lt="ffd94a", md="f5b52a", sh="b96a24", hw=0.6)})


def stamp_mesh(m, M, k0=30, w=0.098, dp=0.040):
    q = D["poses"]["fist"]["rod"]
    d = u(q["d"])
    z = -d
    o = np.array(q["p"]) + d * 0.076  # подошва
    y = u(np.array([0, 1, 0]) - z * z[1])
    F = np.eye(4)
    F[:3, 0], F[:3, 1], F[:3, 2] = np.cross(y, z), y, z
    at = lambda h: (lambda G: (G.__setitem__((slice(0, 3), 3), o + z * h), G)[1])(F.copy())
    v, t, n = box(at(0.0035), (dp, w, 0.007))
    m.add(v, t, k0, n)
    v, t, n = box(at(0.0165), (dp * 1.06, w * 1.04, 0.019))
    m.add(v, t, k0 + 1, n)
    v, t = lathe([(0.0165, 0.026), (0.0165, 0.030), (0.0105, 0.036), (0.0118, 0.050), (0.0140, 0.075), (0.0138, 0.105), (0.0120, 0.120), (0.0150, 0.130), (0.0205, 0.142), (0.0215, 0.152), (0.0180, 0.163), (0.0085, 0.169), (0.0003, 0.170)], o, z, 72, 90)
    m.add(v, t, k0 + 2)
    M.update({k0: dict(RUB, hard=True), k0 + 1: dict(WOOD, hard=True), k0 + 2: WOOD})


def lens_mesh(m, M, k0=40, R=0.060):
    """Лупа: ручка в кулаке, кольцо лицом к зрителю."""
    q = D["poses"]["fist"]["rod"]
    z, p = -u(q["d"]), np.array(q["p"])
    v, t = lathe([(0.0003, -0.078), (0.0100, -0.076), (0.0135, -0.066), (0.0128, -0.03), (0.0118, 0.02), (0.0125, 0.055), (0.0100, 0.066)], p, z, 48, 60)
    m.add(v, t, k0)
    v, t = lathe([(0.0098, 0.064), (0.0118, 0.066), (0.0118, 0.077), (0.0075, 0.080), (0.0062, 0.094)], p, z, 40)
    m.add(v, t, k0 + 1)
    n = np.array([0, 0, 1.0])
    a1 = u(z - n * (z @ n))
    a2 = np.cross(n, a1)
    ce = p + a1 * (0.092 + R)
    a, b = np.linspace(0, 2 * np.pi, 121), np.linspace(0, 2 * np.pi, 21)
    A, B = np.meshgrid(a, b, indexing="ij")
    e = np.cos(A)[..., None] * a1 + np.sin(A)[..., None] * a2
    P = ce + e * (R + 0.0052 * np.cos(B))[..., None] + n * (0.0062 * np.sin(B))[..., None]
    I = np.arange(P.shape[0] * P.shape[1]).reshape(P.shape[:2])
    q0, q1, q2, q3 = I[:-1, :-1].ravel(), I[1:, :-1].ravel(), I[1:, 1:].ravel(), I[:-1, 1:].ravel()
    m.add(P.reshape(-1, 3), np.vstack([np.stack([q0, q1, q2], 1), np.stack([q0, q2, q3], 1)]), k0 + 1)
    M.update({k0: WOOD, k0 + 1: GOLD})


def lens_at(R=0.060):
    q = D["poses"]["fist"]["rod"]
    z, n = -u(q["d"]), np.array([0, 0, 1.0])
    return np.array(q["p"]) + u(z - n * (z @ n)) * (0.092 + R)


def writing():
    """Вид на лист сверху: как смотреть на кисть, которая пишет."""
    y, z = u([-0.60, 0.72, -0.34]), np.array([0.42, 0.02, 0.90])
    z = u(z - y * (z @ y))
    R = np.stack([np.cross(y, z), y, z], 1)
    return R.T @ np.array([0, 0.16, -1.0]), R.T @ np.array([0, 1.0, 0])


HOLD = np.array(D["poses"]["house"]["hold"])
PALM = (0.12, 0.0, 1)

def suit(lt, md, sh, ln, hi, bk):
    return dict(lt=lt, md=md, sh=sh, ln=ln, hi=hi, bk=bk, hiw=0, seam=(9, 5, 0.75))


WINE = suit("8a3550", "652541", "34132a", "1c0a1a", "f0a0ae", "a04560")
OLIVE = suit("6f7a4a", "505a38", "2a3126", "161b16", "d8e0a0", "7d8a55")
TEAL = suit("2f7f86", "1f5f69", "10343f", "081d26", "9fe6e4", "3a959a")
SAND = suit("c9a06a", "a97e4e", "6a4636", "3a2420", "ffe6b8", "d0a070")
TAN = dict(lt="d69a68", md="b9784c", sh="743b38", ln="451f26", hi="ffd9a8", bk="c56a50")
DARK = dict(lt="a9694a", md="874c36", sh="4a2430", ln="2a121c", hi="f0b488", bk="9a4a40")


def views():
    y, z = u([-0.60, 0.72, -0.34]), np.array([0.42, 0.02, 0.90])
    z = u(z - y * (z @ y))
    R = np.stack([np.cross(y, z), y, z], 1)
    return R.T @ u((0.6, 0.75, -0.3)), R.T @ np.array([0, 1.0, 0.35])


def spec():
    vp, up = views()
    pen = D["poses"]["pen"]["pen"]
    rod = D["poses"]["fist"]["rod"]
    hy, hz, hp = HOLD[:3, 1], HOLD[:3, 2], HOLD[:3, 3]
    side = ((0.0, 0.0, -1), (-1, 0, 0))
    base_ = np.array(rod["p"]) + u(rod["d"]) * 0.076
    S = {
        "pen": ("pen", vp, up, (1700, 1500), 6800, (0.055, 0.05, -0.055), pen_mesh, dict(suit=NAVY, L=0.36, cre=dict(side=1), at=pen["p"])),
        "mark": ("pen", vp, up, (1700, 1500), 6800, (0.055, 0.05, -0.055), marker_mesh, dict(suit=COAL, L=0.36, cre=dict(side=1), at=pen["p"])),
        "stamp": ("fist", *side, (1900, 1300), 5600, (0.0, 0.02, -0.02), stamp_mesh, dict(suit=COAL, L=0.40, at=base_)),
        "lens": ("fist", *side, (2300, 1750), 5600, (-0.085, -0.034, -0.02), lens_mesh, dict(suit=NAVY, L=0.55, at=lens_at())),
        "slam": ("zero", *side, (1700, 900), 5600, (0.0, 0.01, -0.02), None, dict(suit=COAL, L=0.40, at=(0.045, 0.06, -0.02))),
    }
    for n in ["house"] + [f"house-relax-{i}" for i in (1, 2, 3)]:
        S[n] = (n, -hy, hz, (2300, 2300), 5200, hp + hz * 0.150 - HOLD[:3, 0] * 0.085, None, dict(suit=NAVY, L=0.66, cre=dict(side=1), at=hp))
    for n in [k[:-4] for k in os.listdir(POD + "/mesh")]:
        if n.split("-")[0] in ("three", "two", "one", "zero"):
            S["c-" + n] = (n, PALM, (0, 1, 0), (1100, 1900), 5600, (0, 0.03, 0), None, dict(suit=COAL, L=0.34, cre=dict(side=-1), at=(0, 0, 0)))
    for i, (sk, su) in enumerate(((SKIN, TEAL), (TAN, SAND), (SKIN2, WINE), (DARK, OLIVE), (SKIN2, NAVY), (TAN, COAL))):
        S[f"clerk{i}"] = ("fist", *side, (1000, 640), 2700, (0.0, 0.0, -0.02), stamp_mesh, dict(suit=su, skin=sk, L=0.40, at=base_))
    return S


def make(n):
    pose, vw, up, sz, sc, c, b, k = spec()[n]
    k = dict(k)
    at = k.pop("at")
    im, to2d = sprite(n, pose, vw, up, sz, sc, c, {}, b, **k)
    cv2.imwrite(f"{OUT}/{n}.png", im)  # цвет уже умножен на прозрачность
    x, y, _ = to2d(np.array(at, "f8"))
    return n, [float(x), float(y)]


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    N = [n for n in spec() if not sys.argv[1:] or any(n.startswith(a) for a in sys.argv[1:])]
    p = OUT + "/at.json"
    A = json.load(open(p)) if os.path.exists(p) else {}
    from concurrent.futures import ProcessPoolExecutor
    from multiprocessing import get_context

    # spawn: упавший рисунок даёт ошибку, а не вечное ожидание
    with ProcessPoolExecutor(4, mp_context=get_context("spawn")) as pool:
        A.update(dict(pool.map(make, N)))
    json.dump(A, open(p, "w"))
    print(len(N), "рисунков")

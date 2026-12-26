"""Подмена старого стола: дорогой шпон под лаком и подробные бумаги банка с мягкими тенями вместо листов с чёрточками.

    import gorod11; gorod11.install()     # до первой сцены: gorod7.wood отдаёт новый стол
"""
from forma import *
import gorod7
import bumagi11 as B, stol11 as S11

_C = {}


def bumaga(c, name, x, y, u, rot, al=0.5):
    """Лист name серединой в (x, y), u точек на сантиметр: мягкая тень, лёгкий загиб угла."""
    c.save()
    c.translate(x, y), c.rotate(rot)
    w, h = B.PW * u, B.PH * u
    c.drawPath(rr(-w / 2 + 0.30 * u, -h / 2 + 0.45 * u, w, h, 0.1 * u), pt("12040a", al, blur=0.42 * u))
    c.drawPath(rr(-w / 2 + 0.05 * u, -h / 2 + 0.09 * u, w, h, 0.05 * u), pt("2a1420", 0.55, blur=0.07 * u))
    c.clipRect(skia.Rect.MakeXYWH(-w / 2, -h / 2, w, h), doAntiAlias=True)
    c.translate(-w / 2, -h / 2), c.scale(u, u)
    B.DOCS[name](c)
    c.drawRect(skia.Rect.MakeWH(B.PW, B.PH), pt(sh=lin(0, 0, B.PW, B.PH, ["ffffff", "8a80a4"]), a=0.16))
    c.restore()


def wood(seed=3, papers=True, n=4096, half=16.0):
    """Стол из красного дерева, по краям подробные бумаги; середина свободна."""
    key = (seed, papers, n, half)
    if key in _C:
        return _C[key]
    p = os.path.join(os.environ.get("KESH", "/tmp"), f"stol11-{seed}-{int(bool(papers))}-{half:g}-{n}.npy")
    if not os.path.exists(p):
        im = S11.verh(3 + seed % 3, 24.0, 4096)[0]
        m = int(4096 * half / 24.0)
        o = (4096 - m) // 2
        im = cv2.resize(im[o : o + m, o : o + m], (n, n), interpolation=cv2.INTER_CUBIC)
        a = np.dstack([im, np.full((n, n), 255, "u1")]).copy()
        s = skia.Surface(a, colorType=skia.kRGBA_8888_ColorType)
        c = s.getCanvas()
        k, q = n / (2 * half), rnd(seed)
        if papers:
            for j in range(34):
                an, r = q.uniform(0, 2 * pi), q.uniform(7.2, 15.5)
                if abs(math.degrees(an) % 360 - 270) < 40 and r < 10.5:
                    continue
                bumaga(c, B.NAMES[(j * 5 + seed) % len(B.NAMES)], n / 2 + r * cos(an) * k, n / 2 - r * sin(an) * k, 5.0 * k / B.PW, q.uniform(-48, 48))
        s.flushAndSubmit()
        np.save(p + f".{os.getpid()}.npy", a[..., :3])
        os.replace(p + f".{os.getpid()}.npy", p)
    _C[key] = np.load(p), (-half, half, n / (2 * half))
    return _C[key]


def install():
    if getattr(gorod7, "_d11", 0):
        return
    gorod7._d11 = 1
    gorod7.wood = lambda seed=3, papers=True, n=4096, half=16.0: wood(seed, papers, n if n > 2048 else 4096, half)


if __name__ == "__main__":
    import sys

    a = wood(5)[0]
    cv2.imwrite(sys.argv[1], cv2.resize(a[..., ::-1], (1400, 1400), interpolation=cv2.INTER_AREA), [1, 90])

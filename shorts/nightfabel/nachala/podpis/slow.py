"""«Подпись»: рисованная версия из ../../podpis15m, растянутая до 22,5 секунды.

Рисунок прежний, меняется только время: MAP говорит, какой кадр прежних 15 секунд показать
в новую секунду. Рывки идут почти с прежней скоростью, а место, предмет и попытка поставить дом
стоят в кадре в полтора-два раза дольше. Стаканчиков на столе больше нет.

python slow.py лист 14,44,130 лист.jpg [столбцов]     новые кадры, со смазом и титрами
python slow.py видео выход.mp4 [звук.wav] [доля]      доля 0.6667 — черновик 720x1280
POD — рисунки рук (../../podpis15m/hands.py), FONTS — шрифты
"""
import inspect, os, subprocess, sys, time
from multiprocessing import Pool

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "podpis15m"))
import numpy as np, skia, cv2
from scipy.interpolate import PchipInterpolator
import run as old, s2, s3, s4
from kit import W, H, FPS, C, _I

DUR = 22.5
N = round(DUR * FPS)
# (новая секунда, прежний кадр)
MAP = [
    (0.00, 0), (0.80, 12), (0.9667, 17), (1.1333, 21), (1.48, 28), (1.72, 34), (2.08, 42), (2.30, 47),  # роспись, печать, маркер
    (2.6000, 54), (2.70, 56), (2.82, 58.5), (2.96, 61), (3.26, 68), (3.86, 74), (4.04, 78), (4.60, 83), (4.76, 86.5), (5.2333, 90), (5.46, 94.5),  # три участка и лупа
    (5.94, 101), (6.26, 105), (6.46, 109.5), (6.94, 117.5), (7.14, 122),  # теплицы
    (7.62, 131), (7.92, 136), (8.4667, 142), (8.74, 147.5), (8.94, 152),  # часть
    (9.20, 157), (9.52, 162), (9.84, 167), (10.24, 174), (10.3667, 177),  # ферма
    (10.56, 181.5), (10.88, 188), (11.20, 194.5), (11.42, 200), (11.6000, 206),  # на каком?
    (11.95, 215), (12.15, 220), (12.46, 229), (12.75, 236), (13.42, 247), (14.06, 257), (14.6333, 266),  # три секунды
    (14.9667, 273), (15.4333, 283),  # кулак по домику
    (18.6000, 364), (20.6667, 407),  # недели, отдел
    (20.8333, 411.5), (21.2333, 422), (21.3667, 424.8), (21.7333, 433), (DUR, 450),  # папка и снова роспись
]
_m = PchipInterpolator([round(a * FPS, 3) for a, _ in MAP], [b for _, b in MAP])
_g = np.arange(0, N + 0.005, 0.01)
_mg = _m(_g)


def m(F):
    """Новый кадр -> прежний."""
    return float(_m(F)) + 1e-6


def back(f):
    """Прежний кадр -> новый."""
    return float(np.interp(f, _mg, _g))


# ------------------------------------------------------------ титры: те же слова на новых местах
SHIFT = [(0.0, 0.0), (1.8, 0.46), (3.04, 1.92), (7.1, 4.87), (9.24, 5.95), (12.2, 6.47)]  # с какой прежней секунды на сколько позже
HOLD = {1: 1.95, 3: 3.60, 7: 8.85, 9: 14.2, 12: 18.3, 14: 20.6}  # когда уходит последняя строка фразы


def late(t):
    return t + [d for a, d in SHIFT if t >= a - 1e-6][-1]


old.LINES = [([(w, late(s)) for w, s in ws], HOLD.get(i, late(ws[0][1]) + e - ws[0][1])) for i, (ws, e) in enumerate(old.LINES)]
old._L.clear()

# ------------------------------------------------------------ жизнь участков идёт со своей скоростью, а не растягивается
LIFE = [0.0]
_land, _small = s2.land, s2.small
F54 = back(54)
s2.land = lambda c, n, f, px=0.0, act=None: _land(c, n, LIFE[0], px, act)
s2.small = lambda n, f, hop=None: _small(n, 55 + (LIFE[0] - F54) * 0.9 if f < 110 else f)
s4.cup = lambda *a, **k: None


def redo(mod, name, *pairs):
    """Та же функция с парой заменённых строк: в медленном времени рука не должна пропадать на полпути."""
    src = inspect.getsource(getattr(mod, name))
    for a, b in pairs:
        assert src.count(a) == 1, a
        src = src.replace(a, b)
    exec(src, mod.__dict__)


redo(s2, "go3", ("if f < 157 or k < 12:", "if f < 157 or k < 13.6:"), ("g = in_(f, 159, 168, 2)", "g = (max(0, f - 159) / 9) ** 2"),
     ("if f > 172:", "if f > 170.6:"), ("g = 1 - out(f, 171, 175, 2)", "g = 1.9 * (1 - out(f, 170.6, 175, 2))"))

redo(s3, "shards", ("v = q.uniform(70, 130)", "v = q.uniform(100, 145)"), ("3.2 * t * t", "3.2 * t * t * (sin(d) > -0.2)"))
_shards = s3.shards


def shards(c, f, f0, key, fn, x0, y0, n=16):
    """Осколки летят с обычной скоростью и уходят за край, а не висят."""
    L, L0 = LIFE[0], back(f0)

    def shot(q):
        LIFE[0] = L0
        fn(q)
        LIFE[0] = L

    _shards(c, f0 + max(0.0, L - L0) * 1.25, f0, key, shot, x0, y0, n)


s3.shards = shards
# в эти мгновения у календаря меняется лист: смаз не должен складывать два листа в один кадр
JUMP = [back(s4.PG0 + i * s4.PGD) for i in range(25)]

_S = {}


def draw(F, q, k):
    c = q.getCanvas()
    c.save()
    c.clear(C("101018"))
    c.scale(k, k)
    LIFE[0] = F
    f = m(F)
    old.shot(f)(c, f)
    c.restore()


def frame(arg):
    """Кадр F в доле k, со смазом и титрами."""
    F, k = arg
    w, h = round(W * k), round(H * k)
    q = _S.setdefault(k, skia.Surface(w, h))
    f0, f1 = m(F), m(F + 1)
    o, n = next(((o, n) for x, y, o, n in old.BLUR if x <= f0 < y), (0.4, 6))
    n = max(5, int(np.ceil(n * min(1.25, f1 - f0))))
    s = np.zeros((h, w, 4), "u2")
    a, z = F, F + o
    for b in JUMP:
        if a < b < z:
            a, z = (b + 1e-3, z) if b - a < z - b else (a, b - 1e-3)
    for i in range(n):
        draw(a + (z - a) * i / n, q, k)
        s += q.makeImageSnapshot().toarray(colorType=skia.kBGRA_8888_ColorType)
    im = ((s + n // 2) // n).astype("u1")
    im[..., 3] = 255
    c = q.getCanvas()
    c.drawImage(skia.Image.fromarray(im, colorType=skia.kBGRA_8888_ColorType, copy=True), 0, 0)
    c.save()
    c.scale(k, k)
    old.titles(c, F)
    c.restore()
    return np.ascontiguousarray(q.makeImageSnapshot().toarray(colorType=skia.kBGRA_8888_ColorType)[..., :3])


def raw(a):
    return frame(a).tobytes()


def video(out, wav=None, k=1.0, a=0, b=N):
    t = time.time()
    w, h = round(W * k), round(H * k)
    cmd = ["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{w}x{h}", "-r", str(FPS), "-i", "-"]
    if wav:
        cmd += ["-ss", str(a / FPS), "-i", wav]
    cmd += ["-vf", "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p", "-c:v", "libx264", "-preset", "medium", "-crf", "15", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709"]
    if wav:
        cmd += ["-c:a", "aac", "-b:a", "256k"]
    p = subprocess.Popen(cmd + ["-t", str((b - a) / FPS), "-movflags", "+faststart", out], stdin=subprocess.PIPE)
    with Pool(4) as pool:
        for i, fr in enumerate(pool.imap(raw, [(F, k) for F in range(a, b)], 3)):
            p.stdin.write(fr)
            if i % 60 == 59:
                print(i + 1, "кадров,", round(time.time() - t), "с", flush=True)
    p.stdin.close()
    assert p.wait() == 0
    print("готово", out, round(time.time() - t), "с")


if __name__ == "__main__":
    if sys.argv[1] == "видео":
        w = next((x for x in sys.argv[3:] if x.endswith(".wav")), None)
        r = [float(x) for x in sys.argv[3:] if not x.endswith(".wav")]
        video(sys.argv[2], w, *(r[:1] or [1.0]), *(int(x) for x in r[1:3]))
    else:
        F = [int(x) for x in sys.argv[2].split(",")]
        with Pool(4) as p:
            R = p.map(frame, [(x, 1 / 3) for x in F], 1)
        n = int(sys.argv[4]) if len(sys.argv) > 4 else len(R)
        R += [np.zeros_like(R[0])] * (-len(R) % n)
        cv2.imwrite(sys.argv[3], np.vstack([np.hstack(R[i : i + n]) for i in range(0, len(R), n)]), [1, 90])

"""Просчёт. python go.py лист a 0.5,1.2 out.jpg [размер] [столбцов] | видео a out.mp4 [размер] [с] [по] | кадр a 1.2 out.png
Переменные: POD, FONTS, SND, VOICE, NUMBA_CACHE_DIR. NMIN/NMAX — проходов на кадр (сглаживание и смаз)."""
import importlib, os, subprocess, sys, time

if len(sys.argv) > 1 and sys.argv[1] in ("видео", "лист"):
    os.environ.setdefault("NUMBA_NUM_THREADS", "1")
from lib import *
import tl

NMIN, NMAX = int(os.environ.get("NMIN", 6)), int(os.environ.get("NMAX", 26))
OPEN = 0.46


def turn(E, a, ax, ay):
    """Повернуть взгляд на ax вправо и ay вверх (градусы)."""
    E, a = np.asarray(E, "f8"), np.asarray(a, "f8")
    d = a - E
    n = np.linalg.norm(d)
    f = d / n
    r = un(np.cross(f, [0, 0, 1.0]))
    u = np.cross(r, f)
    ca, sa = cos(rad_(ax)), sin(rad_(ax))
    f = f * ca + r * sa
    lim = 88 - math.degrees(math.asin(cl(f[2], -1, 1)))
    ay = min(ay, lim) if ay > 0 else max(ay, -lim)
    ca, sa = cos(rad_(ay)), sin(rad_(ay))
    return E, E + (f * ca + u * sa) * n


class Clip:
    def __init__(s, k):
        s.k, s.m = k, importlib.import_module(k)
        s.S = s.m.SHOTS
        L, _, s.dur = tl.load(getattr(s.m, "KEY", k[-1]))
        h = getattr(s.m, "HOLD", None)  # через сколько после последнего слова гаснет титр
        s.T = Titles(L if h is None else [(ws, min(e, ws[-1][1] + 0.12 + 0.058 * len(ws[-1][0]) + h)) for ws, e in L])
        s.dur = getattr(s.m, "DUR", s.dur)

    def view(s, i):
        """Сцена i с рывками камеры на входе и выходе."""
        fn, t0, how = s.S[i]
        if hasattr(fn, "frame"):  # сцена сама отдаёт готовый кадр
            return fn
        nxt = s.S[i + 1] if i + 1 < len(s.S) else None

        def f(t):
            r = fn(t)
            ax = ay = 0.0
            if how and how[0] == "рывок" and t < t0 + how[3] * 1.5:
                q = (1 - cl((t - t0) / (how[3] * 1.5))) ** 2.6
                ax, ay = ax - how[1] * q, ay - how[2] * q
            if nxt and nxt[2] and nxt[2][0] == "рывок" and t > nxt[1] - nxt[2][3]:
                q = cl((t - nxt[1] + nxt[2][3]) / nxt[2][3]) ** 2.4
                ax, ay = ax + nxt[2][1] * q, ay + nxt[2][2] * q
            if ax or ay:
                v = r[2]
                E, a = turn(v[0], v[1], ax, ay)
                r = (r[0], r[1], (E, a, *v[2:]), *r[3:])
            return r

        return f

    def at(s, t):
        """[(сцена, вес, конец)] в момент t."""
        i = max(j for j in range(len(s.S)) if s.S[j][1] <= t + 1e-6)
        end = s.S[i + 1][1] if i + 1 < len(s.S) else 1e9
        if i + 1 < len(s.S):
            h = s.S[i + 1][2]
            if h and h[0] == "нырок" and t > end - h[1]:
                k = io_(t, end - h[1], end)
                return [(s.view(i), 1 - k, 1e9), (s.view(i + 1), k, 1e9)]
        return [(s.view(i), 1.0, end - 1e-4)]


def speed(f, t, end, k):
    """На сколько точек экрана сдвигается картинка за время выдержки."""
    w, h = W * k, H * k
    R = []
    for q in (t, min(end, t + OPEN / FPS)):
        r = f(q)
        v = View(r[2][0], r[2][1], r[2][2], int(w), int(h), 0.0)
        P = r[1].done()[0]
        R.append((v, P))
    n = len(R[0][1])
    if n != len(R[1][1]):
        return 60.0
    i = np.arange(0, n, max(1, n // 6000))
    C_ = []
    for v, P in R:
        c = (P[i] - v.E) @ v.R.T
        C_.append(c)
    ok = (C_[0][:, 2] > 0.3) & (C_[1][:, 2] > 0.3)
    if ok.sum() < 10:
        return 40.0
    a, b = ([v.F * c[ok, 0] / c[ok, 2], v.F * c[ok, 1] / c[ok, 2]] for (v, _), c in zip(R, C_))
    m = (abs(a[0]) < w * 0.6) & (abs(a[1]) < h * 0.6) | (abs(b[0]) < w * 0.6) & (abs(b[1]) < h * 0.6)
    if m.sum() < 10:
        return 40.0
    return float(np.percentile(np.hypot(a[0] - b[0], a[1] - b[1])[m], 97))


_K = {}


def frame(k, t, z=1.0, cap=True, nmin=None, nmax=None):
    if k not in _K:
        _K[k] = Clip(k)
    c = _K[k]
    lo, hi = nmin or NMIN, nmax or NMAX
    im = None
    for f, w, end in c.at(t):
        if hasattr(f, "frame"):
            a = f.frame(min(t, end), z, int(cl(10, lo, hi)), OPEN)
            im = a * w if im is None else im + a * w
            continue
        d = speed(f, t, end, z)
        n = int(cl(math.ceil(d / (7.0 * z + 2.5)), lo, hi))
        g = lambda q, f=f, end=end: f(min(q, end))
        a = paint(t, g, z, n, OPEN).astype("f4")
        im = a * w if im is None else im + a * w
    im = np.dstack([np.clip(im + 0.5, 0, 255).astype("u1"), np.full(im.shape[:2], 255, "u1")])
    if cap:
        im = np.ascontiguousarray(im)
        sf = skia.Surface(im, colorType=skia.kBGRA_8888_ColorType)
        q = sf.getCanvas()
        q.scale(z, z)
        c.T.draw(q, t)
        sf.flushAndSubmit()
    return im[..., :3].copy()


def build(s):
    """Собрать вещи сцены до разветвления."""
    s[0].build() if hasattr(s[0], "build") else s[0](s[1])


def job(a):
    k, t, z, cap = a
    return frame(k, t, z, cap)


def main():
    from multiprocessing import Pool

    what, k = sys.argv[1:3]
    if what == "кадр":
        cv2.imwrite(sys.argv[4], frame(k, float(sys.argv[3])))
    if what == "лист":
        T = [float(x) for x in sys.argv[3].split(",")]
        z = float(sys.argv[5]) if len(sys.argv) > 5 else 0.4
        c = int(sys.argv[6]) if len(sys.argv) > 6 else len(T)
        for i, s in enumerate(Clip(k).S):  # собрать вещи до разветвления
            if any(s[1] - 0.5 <= t and (i + 1 == len(Clip(k).S) or t < Clip(k).S[i + 1][1] + 0.1) for t in T):
                build(s)
        with Pool(4) as p:
            R = p.map(job, [(k, t, z, True) for t in T], 1)
        while len(R) % c:
            R.append(np.zeros_like(R[0]))
        cv2.imwrite(sys.argv[4], np.vstack([np.hstack(R[i : i + c]) for i in range(0, len(R), c)]), [1, 92])
    if what == "видео":
        z = float(sys.argv[4]) if len(sys.argv) > 4 else 1.0
        C_ = Clip(k)
        a = float(sys.argv[5]) if len(sys.argv) > 5 else 0.0
        b = float(sys.argv[6]) if len(sys.argv) > 6 else C_.dur
        w, h = int(W * z), int(H * z)
        F_ = list(range(int(round(a * FPS)), int(round(b * FPS))))
        for i, s in enumerate(C_.S):
            e = C_.S[i + 1][1] if i + 1 < len(C_.S) else 1e9
            if s[1] < b and e > a:
                build(s)
        ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{w}x{h}", "-r", str(FPS), "-i", "-", "-vf", "scale=out_color_matrix=bt709:out_range=tv", "-c:v", "libx264", "-crf", "15" if z == 1 else "18", "-preset", "slow" if z == 1 else "veryfast", "-pix_fmt", "yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-movflags", "+faststart", sys.argv[3]], stdin=subprocess.PIPE)
        s0 = time.time()
        with Pool(4) as p:
            for i, im in enumerate(p.imap(job, [(k, f / FPS, z, True) for f in F_], 1)):
                ff.stdin.write(im.tobytes())
                if i % 60 == 59:
                    print(f"{k}: {i + 1}/{len(F_)}, {time.time() - s0:.0f} с", flush=True)
        ff.stdin.close()
        ff.wait()
        print(f"{k}: готово, {len(F_)} кадров за {time.time() - s0:.0f} с", flush=True)


if __name__ == "__main__":
    main()

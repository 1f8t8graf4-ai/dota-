"""Просчёт новых начал. python go.py лист <ролик> 0.5,1.2 out.jpg [размер] [столбцов] | видео <ролик> out.mp4 [размер] [с] [по] | кадр <ролик> 1.2 out.png [размер]

размер — доля от 1080×1920, в которой считается объём. Титры всегда рисуются в полном размере, поэтому не рябят.
Переменные: POD, FONTS, SND, VOICE, NUMBA_CACHE_DIR; NMIN/NMAX — проходов на кадр; STEP — шаг смаза, меньше — плавнее; OUT — ширина готового ролика.
"""
import importlib, os, subprocess, sys, time

if len(sys.argv) > 1 and sys.argv[1] in ("видео", "лист"):
    os.environ.setdefault("NUMBA_NUM_THREADS", "1")
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE, os.path.join(HERE, "..", "d3"), os.path.join(HERE, "..")]
import r5
from lib import *
from okno import Layer

cv2.setNumThreads(1)
NMIN, NMAX = int(os.environ.get("NMIN", 9)), int(os.environ.get("NMAX", 24))
STEP = float(os.environ.get("STEP", 5.5))  # шаг смаза между проходами, точек кадра
OPEN = 0.46
OUTW = int(os.environ.get("OUT", 1080))


@r5.NJ
def compose(dst, src, mid, x0, y0, cm, lut, mk, only):
    """Положить окно в кадр. cm — где окно видно целиком (0…255); дальше видны только вещи из lut."""
    H, W = dst.shape[0], dst.shape[1]
    for y in range(src.shape[0]):
        Y = y + y0
        if Y < 0 or Y >= H:
            continue
        for x in range(src.shape[1]):
            X = x + x0
            if X < 0 or X >= W or mk[Y, X] < 2:
                continue
            m = mid[y, x]
            a = 255 if m > 0 and lut[m] > 0 else 0 if only else cm[y, x]
            if a == 255:
                for c in range(4):
                    dst[Y, X, c] = src[y, x, c]
            elif a > 0:
                for c in range(4):
                    dst[Y, X, c] = (dst[Y, X, c] * (255 - a) + src[y, x, c] * a) // 255


_S, _C = {}, {}


def shot(key, w, h, S):
    k = (key, w, h, S)
    if k not in _S:
        _S[k] = r5.Shot(w, h, S)
    return _S[k]


def tent(u):
    return math.sqrt(2 * u) - 1 if u < 0.5 else 1 - math.sqrt(2 - 2 * u)


def clipmask(clip, x0, y0, w, h, k):
    key = (str(clip), x0, y0, w, h)
    if key not in _C:
        if len(_C) > 60:
            _C.clear()
        b = np.zeros((h, w, 4), "u1")
        sf = skia.Surface(b)
        c = sf.getCanvas()
        c.translate(-x0, -y0)
        c.scale(k, k)
        if clip is None:
            c.clear(skia.ColorWHITE)
        elif len(clip):
            c.drawPath(poly(clip), pt("ffffff"))
        sf.flushAndSubmit()
        _C[key] = b[..., 3].copy()
    return _C[key]


def one(r, w, h, jit, sj, MT, FL, key=0, S=2048, mk=None, line=0.05, k=1.0, over=True, cm=None, lut=None):
    """Один проход одной сцены."""
    pl, hp, v, sd = r[:4]
    lamp = r[4] if len(r) > 4 else None
    view = View(v[0], v[1], v[2], w, h, v[3] if len(v) > 3 else 0.0)
    sh = shot(key, w, h, S)
    im = sh.go(view, hp.done(), pl, MT, FL, np.array(sd[0], "f8"), sd[1], jit, sj, lamp, hp.B, hp.K, LT=hp.LT, mk=mk, line=line, cm=cm, lut=lut)
    if over and len(r) > 5 and r[5]:
        im = im.copy()
        g = im[..., 3].copy()
        im[..., 3] = 255
        sf = skia.Surface(im, colorType=skia.kBGRA_8888_ColorType)
        c = sf.getCanvas()
        c.scale(k, k)
        r[5](c, view, k)
        sf.flushAndSubmit()
        im[..., 3] = g
    return im, sh.mid


def paint(t, scene, k=1.0, n=9, open_=OPEN):
    """Кадр в момент t: сумма n проходов, после разведки — только там, где картинка меняется."""
    W_, H_ = int(round(W * k)), int(round(H * k))
    MT, FL = np.array(MATS, "f4"), np.array(FLG, "f4")
    A = r5.Sum(W_, H_)
    full = np.full((H_, W_), 2, "u1")
    comp = np.zeros((H_, W_, 4), "u1")
    for i in range(n):
        q = t + open_ / FPS * ((i * 0.6180339887 + 0.5) % 1.0)
        jit = (tent(halton(i + 1, 2)) * 0.85, tent(halton(i + 1, 3)) * 0.85)
        sj = (halton(i + 1, 5) - 0.5, halton(i + 1, 7) - 0.5)
        mk = A.mask()
        r = scene(q)
        if isinstance(r, list):
            put = []
            for j, l in enumerate(r):
                if l == "вылет":  # вещи, которые торчат из своих окон, — поверх границ
                    for q_ in put:
                        compose(comp, *q_, True)
                    continue
                if callable(l):  # плоское поверх уже сложенного
                    comp[..., 3], g = 255, comp[..., 3].copy()
                    sf = skia.Surface(comp, colorType=skia.kBGRA_8888_ColorType)
                    c = sf.getCanvas()
                    c.scale(k, k)
                    l(c)
                    sf.flushAndSubmit()
                    comp[..., 3] = g
                    continue
                x0, y0 = int(l.box[0] * W_), int(l.box[1] * H_)
                w, h = int(math.ceil((l.box[2] - l.box[0]) * W_)), int(math.ceil((l.box[3] - l.box[1]) * H_))
                x1, y1 = x0 + w, y0 + h
                a, b, c, d = max(0, -x0), max(0, -y0), min(w, W_ - x0), min(h, H_ - y0)
                if c <= a or d <= b:
                    continue
                m = np.zeros((h, w), "u1")
                m[b:d, a:c] = 2 if mk is None else mk[y0 + b : y0 + d, x0 + a : x0 + c]
                lut = np.zeros(len(MATS) + 1, "u1")
                lut[list(l.pop)] = 1
                cm = clipmask(l.clip, x0, y0, w, h, k)
                im, mid = one(l.r, w, h, jit, sj, MT, FL, (l.key or j + 1), l.S, np.ascontiguousarray(m), l.line, k, cm=cm, lut=lut)
                put.append((im, mid, x0, y0, cm, lut, full if mk is None else mk))
                compose(comp, *put[-1], False)
            im = comp
        else:
            im, _ = one(r, W_, H_, jit, sj, MT, FL, mk=mk, k=k)
        A.add(im)
        if A.i == A.K and A.mask() is not None and not (A.mk == 2).any():
            break
    S_ = A.done()
    im, g = S_[..., :3], S_[..., 3] / 255.0
    if g.max() > 0.01:  # свечение ламп и окон
        z = 4
        a = cv2.resize(im * g[..., None], (W_ // z, H_ // z), interpolation=cv2.INTER_AREA)
        b = cv2.GaussianBlur(a, (0, 0), 3.2 * k) * 0.42 + cv2.GaussianBlur(a, (0, 0), 14 * k) * 0.55
        b = cv2.resize(b, (W_, H_), interpolation=cv2.INTER_LINEAR)
        im = 255 - (255 - im) * (1 - np.clip(b, 0, 255) / 255)
    return np.clip(im, 0, 255)


def turn(E, a, ax, ay):
    """Повернуть взгляд на ax вправо и ay вверх (градусы)."""
    E, a = np.asarray(E, "f8"), np.asarray(a, "f8")
    d = a - E
    n = np.linalg.norm(d)
    f = d / n
    r = un(np.cross(f, [0, 0, 1.0]))
    u = np.cross(r, f)
    f = f * cos(rad_(ax)) + r * sin(rad_(ax))
    lim = 88 - math.degrees(math.asin(cl(f[2], -1, 1)))
    ay = min(ay, lim) if ay > 0 else max(ay, -lim)
    return E, E + (f * cos(rad_(ay)) + u * sin(rad_(ay))) * n


class Clip:
    """Модуль ролика: SHOTS = [(сцена(t), начало, как вошли)], TITLES, DUR. Вход: None, ("рывок", ax, ay, dt), ("нырок", dt), ("смаз", dx, dy, dt)."""

    def __init__(s, k):
        s.k, s.m = k, importlib.import_module(k)
        s.S = s.m.SHOTS
        s.T = Caps(s.m.TITLES)
        s.dur = s.m.DUR

    def view(s, i):
        fn, t0, how = s.S[i]
        nxt = s.S[i + 1] if i + 1 < len(s.S) else None

        def f(t):
            r = fn(t)
            if isinstance(r, list):
                return r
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
    a, b = f(t), f(min(end, t + OPEN / FPS))
    if isinstance(a, list):
        best = 0.0
        for p, q in zip(a, b):
            if isinstance(p, Layer) and isinstance(q, Layer):
                w, h = (p.box[2] - p.box[0]) * W * k, (p.box[3] - p.box[1]) * H * k
                best = max(best, _sp(p.r, q.r, w, h))
        return min(best, 45.0)
    return _sp(a, b, W * k, H * k)


def _sp(p, q, w, h):
    R = [(View(r[2][0], r[2][1], r[2][2], int(w), int(h), 0.0), r[1].done()[0]) for r in (p, q)]
    n = len(R[0][1])
    if n != len(R[1][1]):
        return 60.0
    i = np.arange(0, n, max(1, n // 6000))
    C_ = [(P[i] - v.E) @ v.R.T for v, P in R]
    ok = (C_[0][:, 2] > 0.3) & (C_[1][:, 2] > 0.3)
    if ok.sum() < 10:
        return 40.0
    a, b = ([v.F * c[ok, 0] / c[ok, 2], v.F * c[ok, 1] / c[ok, 2]] for (v, _), c in zip(R, C_))
    m = (abs(a[0]) < w * 0.6) & (abs(a[1]) < h * 0.6) | (abs(b[0]) < w * 0.6) & (abs(b[1]) < h * 0.6)
    if m.sum() < 10:
        return 40.0
    return float(np.percentile(np.hypot(a[0] - b[0], a[1] - b[1])[m], 97))


# ------------------------------------------------------------ титры
TY = 1441


class Caps:
    """Фраза видна целиком, звучащее слово жёлтое. Буквы не прыгают и не дрожат: меняется только цвет и мягкий толчок фразы на входе. Слово с «|» впереди начинает новую строку."""

    def __init__(s, L):
        s.L, s.c = L, {}

    def lay(s, k):
        if k not in s.c:
            R = [[]]
            for i, (w, _) in enumerate(s.L[k][0]):
                if w[0] == "|":
                    R.append([])
                R[-1].append((i, w.lstrip("|")))
            z = 98 if len(R) == 1 else 92
            while True:
                fn = kit.font(kit.RUBIK(860), z)
                fn.setHinting(skia.FontHinting.kNone)
                fn.setLinearMetrics(True)
                gap = z * 0.27
                tot = [sum(fn.measureText(w) for _, w in r) + gap * (len(r) - 1) for r in R]
                if max(tot) <= 940 or z < 40:
                    break
                z -= 2
            P = []
            for j, r in enumerate(R):
                x, y = W / 2 - tot[j] / 2, TY + (j - (len(R) - 1) / 2) * z * 1.14
                for i, w in r:
                    P.append((w, x, y))
                    x += fn.measureText(w) + gap
            s.c[k] = fn, P
        return s.c[k]

    def draw(s, c, t):
        t += 1e-6
        k = next((i for i, (ws, e) in enumerate(s.L) if ws[0][1] - 0.02 <= t < e), None)
        if k is None:
            return
        ws, end = s.L[k]
        fn, P = s.lay(k)
        now = max(i for i, (_, a) in enumerate(ws) if a - 0.02 <= t)
        q = cl((t - ws[0][1] + 0.02) / 0.13) if ws[0][1] > 0.05 else 1.0
        a = 0.86 + 0.14 * (1 - (1 - q) ** 3)
        base = abs(fn.getMetrics().fCapHeight) / 2
        c.save()
        c.translate(W / 2, TY)
        c.scale(a, a)
        c.translate(-W / 2, -TY)
        for st in ("sh", "ink", "fill"):
            for i, (w, x, y) in enumerate(P):
                g = cl((t - ws[i][1] + 0.02) / 0.07) if i == now else 0.0
                p = pt("0d1220", 0.75, 24, 11) if st == "sh" else pt("0d1220", 1, 18) if st == "ink" else pt(cmix("ffffff", "ffd23c", g))
                if st != "fill":
                    p.setStyle(skia.Paint.kStrokeAndFill_Style)
                    p.setStrokeJoin(skia.Paint.kRound_Join)
                c.drawString(w, x, y + base + (8 if st == "sh" else 0), fn, p)
        c.restore()


# ------------------------------------------------------------ кадр целиком
_K = {}


def clip(k):
    if k not in _K:
        _K[k] = Clip(k)
    return _K[k]


def frame(k, t, z=1.0, cap=True, out=None):
    c = clip(k)
    ow = out or OUTW
    oh = ow * 16 // 9
    im = None
    for f, w, end in c.at(t):
        g = lambda q, f=f, end=end: f(min(q, end))
        n = int(cl(math.ceil(speed(f, t, end, z) / (STEP * z + 1.5)), NMIN, NMAX))
        a = paint(t, g, z, n, OPEN)
        im = a * w if im is None else im + a * w
    if hasattr(c.m, "post"):
        im = c.m.post(im, t, z)
    if im.shape[1] != ow:
        im = cv2.resize(im, (ow, oh), interpolation=cv2.INTER_AREA if im.shape[1] > ow else cv2.INTER_CUBIC)
    im = np.dstack([np.clip(im + 0.5, 0, 255).astype("u1"), np.full((oh, ow), 255, "u1")])
    im = np.ascontiguousarray(im)
    sf = skia.Surface(im, colorType=skia.kBGRA_8888_ColorType)
    q = sf.getCanvas()
    q.scale(ow / W, ow / W)
    if hasattr(c.m, "top"):  # то, что лежит поверх объёма, но под титрами: сразу в полном размере
        c.m.top(q, t)
    if cap:
        c.T.draw(q, t)
    sf.flushAndSubmit()
    return im[..., :3].copy()


def build(s):
    if hasattr(s[0], "build"):
        s[0].build()
    else:
        s[0](s[1])


def job(a):
    return frame(*a)


def main():
    from multiprocessing import Pool

    what, k = sys.argv[1:3]
    if what == "кадр":
        z = float(sys.argv[5]) if len(sys.argv) > 5 else 1.0
        cv2.imwrite(sys.argv[4], frame(k, float(sys.argv[3]), z, "NOCAP" not in os.environ))
    if what == "лист":
        C_ = clip(k)
        T = [float(x) for x in sys.argv[3].split(",")]
        z = float(sys.argv[5]) if len(sys.argv) > 5 else 0.4
        c = int(sys.argv[6]) if len(sys.argv) > 6 else len(T)
        for i, s in enumerate(C_.S):
            if any(s[1] - 0.5 <= t and (i + 1 == len(C_.S) or t < C_.S[i + 1][1] + 0.1) for t in T):
                build(s)
        with Pool(4) as p:
            R = p.map(job, [(k, t, z, True, int(W * z)) for t in T], 1)
        while len(R) % c:
            R.append(np.zeros_like(R[0]))
        cv2.imwrite(sys.argv[4], np.vstack([np.hstack(R[i : i + c]) for i in range(0, len(R), c)]), [1, 92])
    if what == "видео":
        z = float(sys.argv[4]) if len(sys.argv) > 4 else 1.0
        C_ = clip(k)
        a = float(sys.argv[5]) if len(sys.argv) > 5 else 0.0
        b = float(sys.argv[6]) if len(sys.argv) > 6 else C_.dur
        F_ = list(range(int(round(a * FPS)), int(round(b * FPS))))
        for i, s in enumerate(C_.S):
            e = C_.S[i + 1][1] if i + 1 < len(C_.S) else 1e9
            if s[1] < b and e > a:
                build(s)
        ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{OUTW}x{OUTW * 16 // 9}", "-r", str(FPS), "-i", "-", "-vf", "scale=out_color_matrix=bt709:out_range=tv", "-c:v", "libx264", "-crf", os.environ.get("CRF", "17"), "-preset", "medium", "-pix_fmt", "yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-movflags", "+faststart", sys.argv[3]], stdin=subprocess.PIPE)
        s0 = time.time()
        with Pool(4) as p:
            for i, im in enumerate(p.imap(job, [(k, f / FPS, z) for f in F_], 1)):
                ff.stdin.write(im.tobytes())
                if i % 60 == 59:
                    print(f"{k}: {i + 1}/{len(F_)}, {time.time() - s0:.0f} с", flush=True)
        ff.stdin.close()
        ff.wait()
        print(f"{k}: готово, {len(F_)} кадров за {time.time() - s0:.0f} с", flush=True)


if __name__ == "__main__":
    main()

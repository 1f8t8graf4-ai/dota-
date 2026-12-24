"""Плоские начала по 20 секунд. a — «Подпись», b — «Завтра», c — «Шесть килограммов».

python run.py a лист 10,60,120 лист.jpg [столбцов]      кадры на проверку
python run.py a видео выход.mp4 [звук.wav] [доля]        ролик; доля 0.5 — черновик в половину размера
"""
import importlib, subprocess, sys, time
from multiprocessing import Pool
from base import *

TY = 1441
_S, _L = {}, {}
K = sys.argv[1] if len(sys.argv) > 1 else "a"
M = importlib.import_module(K)
LN, _, DUR = tl.load(K)
N = round(DUR * FPS)


def lay(i):
    if i not in _L:
        ws, size = [w.upper() for w, _ in LN[i][0]], 98.0
        while True:
            fn = font(RUBIK(860), size)
            w = [fn.measureText(x) for x in ws]
            gap = size * 0.34
            tot = sum(w) + gap * (len(w) - 1)
            if tot <= 940:
                break
            size -= 1
        x, cx = (W - tot) / 2, []
        for v in w:
            cx.append(x + v / 2)
            x += v + gap
        _L[i] = fn, ws, w, cx
    return _L[i]


def titles(c, f):
    """Фраза видна целиком, звучащее слово жёлтое."""
    t = f / FPS + 1e-6
    k = next((i for i, (ws, e) in enumerate(LN) if ws[0][1] - 0.02 <= t < e - 0.001), None)
    if k is None:
        return
    st = [s for _, s in LN[k][0]]
    fn, ws, wd, cx = lay(k)
    now = max(i for i, s in enumerate(st) if s - 0.02 <= t)
    a = (0.80, 0.97, 1.03, 1.0)[min(3, int((t - st[0]) * FPS + 0.02))] if st[0] > 0 else 1.0
    base = abs(fn.getMetrics().fCapHeight) / 2
    with at(c, W / 2, TY, a):
        for q in ("sh", "ink", "fill"):
            for i, w in enumerate(ws):
                p = pt("0d1220", 0.75, 24, 11) if q == "sh" else pt("0d1220", 1, 18) if q == "ink" else pt("ffd23c" if i == now else "ffffff")
                if q != "fill":
                    p.setStyle(skia.Paint.kStrokeAndFill_Style)
                c.drawString(w, cx[i] - W / 2 - wd[i] / 2, base + (8 if q == "sh" else 0), fn, p)


def draw(f, q, k):
    c = q.getCanvas()
    c.save()
    c.scale(k, k)
    c.clear(C("101018"))
    M.scene(c, float(f))
    c.restore()


def still(f, k=1.0, blur=True, cap=True):
    w, h = 2 * round(W * k / 2), 2 * round(H * k / 2)
    q = _S.setdefault(k, skia.Surface(w, h))
    o, n = next(((o, n) for a, b, o, n in M.BLUR if a <= f < b), (0.36, 4)) if blur else (0, 1)
    if n > 1:
        s = np.zeros((h, w, 4), "u2")
        for i in range(n):
            draw(f + o * i / n, q, k)
            s += q.makeImageSnapshot().toarray(colorType=skia.kBGRA_8888_ColorType)
        im = ((s + n // 2) // n).astype("u1")
        im[..., 3] = 255
        q.getCanvas().drawImage(skia.Image.fromarray(im, colorType=skia.kBGRA_8888_ColorType, copy=True), 0, 0)
    else:
        draw(f, q, k)
    if cap:
        c = q.getCanvas()
        c.save()
        c.scale(k, k)
        titles(c, f)
        c.restore()
    return q.makeImageSnapshot().toarray(colorType=skia.kBGRA_8888_ColorType)[..., :3]


def half(f):
    return still(f, 0.5, False).copy()


def raw(a):
    f, k = a
    return np.ascontiguousarray(still(f, k)).tobytes()


def video(out, wav, k):
    t = time.time()
    w, h = 2 * round(W * k / 2), 2 * round(H * k / 2)
    cmd = ["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{w}x{h}", "-r", str(FPS), "-i", "-"] + (["-i", wav] if wav else [])
    cmd += ["-vf", "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p", "-c:v", "libx264", "-preset", "medium", "-crf", "16", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709"]
    cmd += ["-c:a", "aac", "-b:a", "256k"] if wav else []
    p = subprocess.Popen(cmd + ["-t", str(DUR), "-movflags", "+faststart", out], stdin=subprocess.PIPE)
    with Pool(int(os.environ.get("NP", 4))) as pool:
        for i, b in enumerate(pool.imap(raw, [(f, k) for f in range(N)], 3)):
            p.stdin.write(b)
            if i % 100 == 99:
                print(f"{K}: {i + 1}/{N}, {time.time() - t:.0f} с", flush=True)
    p.stdin.close()
    assert p.wait() == 0
    print(f"{K}: готово {out}, {N} кадров за {time.time() - t:.0f} с", flush=True)


if __name__ == "__main__":
    if sys.argv[2] == "видео":
        r = sys.argv[4:]
        video(sys.argv[3], next((x for x in r if x.endswith(".wav")), None), next((float(x) for x in r if not x.endswith(".wav")), 1.0))
    else:
        F = [float(x) for x in sys.argv[3].split(",")]
        with Pool(4) as p:
            R = p.map(half, F, 1)
        n = int(sys.argv[5]) if len(sys.argv) > 5 else len(R)
        R += [np.zeros_like(R[0])] * (-len(R) % n)
        cv2.imwrite(sys.argv[4], np.vstack([np.hstack(R[i : i + n]) for i in range(0, len(R), n)]), [1, 88])

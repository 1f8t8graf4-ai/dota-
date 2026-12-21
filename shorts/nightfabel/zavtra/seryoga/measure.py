"""Сравнение роликов по числам: склейки, движение, свет, цвет, детали, глубина резкости.
python3 measure.py <имя> <видео> [crop=w:h:x:y] [fps] → строка JSON.
luma — средняя яркость 0–255, luma_p5 — тёмные (5-й процентиль), hi — % пикселей ярче 235,
warm/cool — % насыщенных тёплых/холодных пикселей, detail — средний лапласиан, soft_pct — % размытых блоков."""
import sys, subprocess, numpy as np, json
name, src = sys.argv[1], sys.argv[2]
crop = sys.argv[3] if len(sys.argv) > 3 and sys.argv[3] != '-' else None
fps = float(sys.argv[4]) if len(sys.argv) > 4 else 10
W, H = 216, 384
vf = (f"crop={crop}," if crop else "") + f"fps={fps},scale={W}:{H}:flags=area"
raw = subprocess.run(["ffmpeg", "-v", "error", "-i", src, "-vf", vf, "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
                     capture_output=True, check=True).stdout
fr = np.frombuffer(raw, np.uint8).reshape(-1, H, W, 3).astype(np.float32)
n = len(fr)
lum = fr @ np.array([0.2126, 0.7152, 0.0722], np.float32)
mx, mn = fr.max(-1), fr.min(-1)
sat = np.where(mx > 0, (mx - mn) / np.maximum(mx, 1), 0)
# оттенок
r, g, b = fr[..., 0], fr[..., 1], fr[..., 2]
d = np.maximum(mx - mn, 1e-3)
hue = np.where(mx == r, ((g - b) / d) % 6, np.where(mx == g, (b - r) / d + 2, (r - g) / d + 4)) * 60
colored = (sat > 0.25) & (mx > 60)
warm = colored & ((hue < 65) | (hue > 330))
cool = colored & (hue > 170) & (hue < 265)
# склейки по гистограммам
def hist(f):
    q = (f // 32).astype(np.int32)
    h = np.bincount((q[..., 0] * 64 + q[..., 1] * 8 + q[..., 2]).ravel(), minlength=512).astype(np.float64)
    return h / h.sum()
hs = [hist(f) for f in fr]
bd = np.array([1 - np.sum(np.sqrt(hs[i] * hs[i - 1])) for i in range(1, n)])
md = np.array([np.abs(lum[i] - lum[i - 1]).mean() for i in range(1, n)])
cut = (bd > 0.35) | ((md > 28) & (bd > 0.2))
cuts = np.where(cut)[0] + 1
bounds = [0] + list(cuts) + [n]
shots = np.diff(bounds) / fps
motion = md[~cut]
# детали и глубина резкости: лапласиан, по блокам 24x24
L = np.abs(4 * lum[:, 1:-1, 1:-1] - lum[:, :-2, 1:-1] - lum[:, 2:, 1:-1] - lum[:, 1:-1, :-2] - lum[:, 1:-1, 2:])
bh, bw = (H - 2) // 24, (W - 2) // 24
blk = L[:, :bh * 24, :bw * 24].reshape(n, bh, 24, bw, 24).mean((2, 4))
# в кадре: доля блоков, которые в 4+ раза мягче самого резкого квартиля
q75 = np.quantile(blk.reshape(n, -1), 0.9, axis=1)[:, None, None]
soft = (blk < q75 / 4).reshape(n, -1).mean(1)
res = dict(name=name, sec=round(n / fps, 1), shots=len(shots), shot_med=round(float(np.median(shots)), 2),
           shot_mean=round(float(np.mean(shots)), 2),
           motion=round(float(np.mean(motion)), 2), still_pct=round(float((motion < 0.6).mean() * 100), 1),
           luma=round(float(lum.mean()), 1), luma_p5=round(float(np.percentile(lum, 5)), 1),
           luma_p95=round(float(np.percentile(lum, 95)), 1), contrast=round(float(lum.std(axis=(1, 2)).mean()), 1),
           sat=round(float(sat.mean() * 100), 1), warm=round(float(warm.mean() * 100), 1),
           cool=round(float(cool.mean() * 100), 1), hi=round(float((lum > 235).mean() * 100), 2),
           detail=round(float(L.mean()), 2), soft_pct=round(float(soft.mean() * 100), 1))
print(json.dumps(res, ensure_ascii=False))

"""Сведение для заливки: сырой голос диктора, звуки и трек под ним. Голос не режется, не ускоряется и не обрабатывается.

  python svod12.py голос.mp3 звуки.wav трек.mp3 с_музыкой.wav без_музыки.wav

Трек идёт со второй секунды: тогда его тихая часть ложится на «Шеф находит на твоём столе снег», а удар — на «под ними полигон».
Под словами трек уступает, сильнее всего в полосе речи. Перед «под ними» короткая тишина, «Живым ты его больше не увидишь» звучит без музыки.
Голос и трек в репозиторий не кладём."""
import json, os, subprocess, sys
import numpy as np
from scipy.ndimage import maximum_filter1d, uniform_filter1d
from scipy.signal import butter, resample_poly, sosfiltfilt

R = 48000
db = lambda x: 10 ** (x / 20)
E = lambda k, d: float(os.environ.get(k, d))
TISHE, USTUP = E("TISHE", -7.5), E("USTUP", -5.0)  # звуки: общий уровень и сколько ещё уступают голосу
MUZ, MUST = E("MUZ", -8.5), E("MUST", -5.0)  # трек: уровень в паузах и сколько уступает под словами
S0 = E("S0", 1.92)  # с какой секунды трека начинается ролик
_K = json.load(open(os.environ["KARTA"]))
OTSTUP = _K["lead"]
# удары с весом: секунда сцены, сколько длится, уровень низа и остального относительно дорожки звуков, дБ (можно ещё спад и нарастание). В эти доли секунды звук словам не уступает
UD = [(1.581, 0.46, 2.0, -2.5), (28.80, 0.25, -1, -7), (45.49, 0.20, -2, -7), (57.05, 0.35, -1, -6), (98.53, 0.16, -2, -8), (98.71, 0.16, -2, -8), (98.89, 0.20, -2, -8), (99.892, 0.55, 0, -4.5),
      (103.17, 0.20, -2, -7), (107.622, 0.40, 0, -4.5), (109.96, 0.40, -1, -6), (113.806, 0.32, 1, -4.0), (116.963, 0.18, -1, -5), (119.69, 0.25, -1, -6), (120.55, 0.22, 0, -5), (120.94, 0.22, 0, -5),
      (121.53, 0.35, 1, -3.5), (125.875, 0.22, -1, -5), (126.76, 0.75, -1, -6), (127.716, 0.25, -1, -6), (132.95, 0.70, 0, -5, 0.02, 0.45)]
# громкость трека по ходу ролика, дБ: тихие части подняты, чтобы не пропадали на телефоне
HOD = [(0, 7), (18.7, 7), (19.1, 0), (54.9, 0), (55.3, 6.5), (63.66, 6.5), (63.76, -60), (64.02, -60), (64.05, 5), (64.35, 4), (65.0, 0), (71.0, 0), (71.3, 6), (73.9, 6), (74.2, 0),
       (91.9, 0), (92.3, 6), (94.9, 6), (95.6, -60), (97.35, -60), (97.65, 5), (99.8, 6), (101.0, -50), (103, -60)]


def chit(p, c=2, a=0.0):
    return np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-ss", str(a), "-i", p, "-ac", str(c), "-ar", str(R), "-f", "f32le", "-"], capture_output=True, check=True).stdout, "f4").reshape(-1, c).astype("f8")


def pishi(p, o):
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "f32le", "-ar", str(R), "-ac", "2", "-i", "-", "-c:a", "pcm_s24le", p], input=o.astype("f4").tobytes(), check=True)


def pik(o):
    return np.abs(resample_poly(o, 4, 1, axis=0)).reshape(-1, 4, 2).max((1, 2))


def main(g, z, mz, out, out2):
    v, x = chit(g), chit(z)
    n = len(x)
    y = np.zeros_like(x)
    i = int(OTSTUP * R)
    m = min(len(v), n - i)
    y[i : i + m] = v[:m]
    e = np.sqrt(uniform_filter1d((y * y).mean(1), int(0.05 * R)) + 1e-12)
    est = uniform_filter1d(maximum_filter1d((20 * np.log10(e) > -42).astype("f8"), int(0.30 * R)), int(0.22 * R))  # где говорят
    f = butter(3, (300, 4000), "band", fs=R, output="sos")  # полоса речи: где звук спорит со словом, он уступает сильнее
    u = lambda a: 10 * np.log10(uniform_filter1d(sosfiltfilt(f, a.mean(1)) ** 2, int(0.12 * R)) + 1e-12)
    gl = lambda a: uniform_filter1d(maximum_filter1d(a, int(0.10 * R)), int(0.10 * R))
    t = np.arange(n) / R
    sn = sosfiltfilt(butter(2, 170, "low", fs=R, output="sos"), x, axis=0)
    un, uv = TISHE + 2.5 + 0.3 * USTUP * est, TISHE + USTUP * est - gl(np.clip(u(x) + TISHE + USTUP - u(y) + 5, 0, 9) * est)
    for a, d, gn, gv, *h in UD:
        sp, nar = h if h else (0.45 * d, 0.015)  # спад и нарастание, с
        a = np.interp(a, _K["t"], np.arange(len(_K["t"])) / 30)
        w = np.clip((t - a + 0.030) / nar, 0, 1) * np.clip((a + d - t) / sp, 0, 1)
        un, uv = np.maximum(un, un + (gn - un) * w), np.maximum(uv, uv + (gv - uv) * w)
    s = sn * db(un)[:, None] + (x - sn) * db(uv)[:, None]
    # трек
    q = chit(mz, 2, S0)[:n]
    q = np.pad(q, ((0, n - len(q)), (0, 0)))
    q *= (np.clip(t / 0.05, 0, 1) * db(np.interp(t, *zip(*HOD))))[:, None]
    niz = sosfiltfilt(butter(2, 220, "low", fs=R, output="sos"), q, axis=0)
    verh = sosfiltfilt(butter(2, 5000, "high", fs=R, output="sos"), q, axis=0)
    rech = q - niz - verh  # середина, где живёт голос
    mu = (niz * db(MUZ + 0.5 * MUST * est)[:, None] + verh * db(MUZ + 0.8 * MUST * est)[:, None]
          + rech * db(MUZ + MUST * est - gl(np.clip(u(q) + MUZ + MUST - u(y) + 13, 0, 8) * est))[:, None])
    k = db(-1.0) / max(pik(y).max(), 1e-9)  # голос на полную; фон в пиках уступает ему, сам голос не трогаем
    for p, fon in ((out, s + mu), (out2, s)):
        for _ in range(6):
            a = pik((y + fon) * k)
            if a.max() <= db(-0.9):
                break
            b = np.minimum(1, (db(-1.0) - np.minimum(pik(y * k), db(-1.0))) / np.maximum(pik(fon * k), 1e-9))
            b = np.where(a > db(-1.0), np.maximum(b, 0.0), 1.0)
            w = int(0.004 * R)
            fon = fon * uniform_filter1d(-maximum_filter1d(-b, 2 * w + 1), 2 * w + 1)[:, None]
        o = (y + fon) * k
        pishi(p, o)
        r = lambda a: 20 * np.log10(np.sqrt((a * a).mean()) + 1e-12)
        l = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", p, "-af", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True).stderr
        l = l[l.rfind("Summary") :]
        print(os.path.basename(p), "громкость", l.split("I:")[1].split()[0], "пик", l.split("Peak:")[1].split()[0], "| под словами: голос %.1f, звуки %.1f, трек %.1f; в паузах: звуки %.1f, трек %.1f"
              % tuple(r(a * k) for a in (y[est > 0.9], s[est > 0.9], mu[est > 0.9], s[est < 0.1], mu[est < 0.1])))
    return mu, s, y


if __name__ == "__main__":
    main(*sys.argv[1:6])

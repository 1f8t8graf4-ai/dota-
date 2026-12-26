"""Сведение: сырой голос диктора + звуки тише под ним. Голос не режется, не ускоряется и не обрабатывается, меняется только общий уровень.

  python svod11.py голос.mp3 звуки.wav выход.wav        звуки.wav — от zvuk11.py с той же KARTA
Запись голоса в репозиторий не кладём.
"""
import json, os, subprocess, sys
import numpy as np
from scipy.ndimage import maximum_filter1d, uniform_filter1d
from scipy.signal import butter, resample_poly, sosfiltfilt

R = 48000
db = lambda x: 10 ** (x / 20)
TISHE, USTUP = float(os.environ.get("TISHE", -7.5)), float(os.environ.get("USTUP", -5.0))  # звуки: общий уровень и сколько ещё уступают голосу
OTSTUP = json.load(open(os.environ["KARTA"]))["lead"]


def chit(p, c=2):
    return np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", p, "-ac", str(c), "-ar", str(R), "-f", "f32le", "-"], capture_output=True, check=True).stdout, "f4").reshape(-1, c).astype("f8")


def main(g, z, out):
    v, x = chit(g), chit(z)
    y = np.zeros_like(x)
    i = int(OTSTUP * R)
    m = min(len(v), len(y) - i)
    y[i : i + m] = v[:m]
    e = np.sqrt(uniform_filter1d((y * y).mean(1), int(0.05 * R)) + 1e-12)
    est = uniform_filter1d(maximum_filter1d((20 * np.log10(e) > -42).astype("f8"), int(0.30 * R)), int(0.22 * R))  # где говорят
    f = butter(3, (300, 4000), "band", fs=R, output="sos")  # полоса речи: где звук спорит со словом, он уступает сильнее
    u = lambda a: 10 * np.log10(uniform_filter1d(sosfiltfilt(f, a.mean(1)) ** 2, int(0.12 * R)) + 1e-12)
    lish = np.clip(u(x) + TISHE + USTUP - u(y) + 5, 0, 9) * est
    lish = uniform_filter1d(maximum_filter1d(lish, int(0.10 * R)), int(0.10 * R))
    s = x * db(TISHE + USTUP * est - lish)[:, None]
    o = y + s
    p = np.abs(resample_poly(o, 4, 1, axis=0)).max()
    k = min(db(3.0), db(-1.0) / p)
    o *= k
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "f32le", "-ar", str(R), "-ac", "2", "-i", "-", "-c:a", "pcm_s24le", out], input=o.astype("f4").tobytes(), check=True)
    r = lambda a: 20 * np.log10(np.sqrt((a * a).mean()) + 1e-12)
    print("длина %.2f, общий сдвиг уровня %.1f дБ, голос %.1f, звуки под голосом %.1f, в паузах %.1f" % (len(o) / R, 20 * np.log10(k), r(y[est > 0.9]), r(s[est > 0.9]), r(s[est < 0.1]) if (est < 0.1).any() else -99))


if __name__ == "__main__":
    main(*sys.argv[1:4])

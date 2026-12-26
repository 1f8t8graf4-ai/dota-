"""Просчёт слоя d11: краска r11 (мягкий свет) для всех сцен.
  python schet.py кадры модуль ряд.jpg 0.5 3 1.2 2.4 …        масштаб, столбцов, времена
  python schet.py видео модуль out.mp4 0.5 с по [процессов]   30 к/с; NMIN/NMAX — проходов на кадр, CRF
Сцены написаны в секундах прежней записи. TEMPO — во сколько раз ролик идёт быстрее (1.18), SDVIG — на сколько секунд сцена сдвинута
от начала ролика: кадр n общей ленты берётся в момент n / 30 * TEMPO + SDVIG, поэтому куски стыкуются кадр в кадр.
"""
import math, os, subprocess, sys, time

os.environ.setdefault("NUMBA_NUM_THREADS", "1")
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import numpy as np


class Arhiv(dict):
    """Архив npz, прочитанный сразу целиком: у процессов просчёта нет общего открытого файла."""

    files = property(list)


def _load(f, *a, _l=np.load, **k):
    z = _l(f, *a, **k)
    return Arhiv((n, z[n]) for n in z.files) if hasattr(z, "files") else z


np.load = _load
import go
import osnova, kraska as r11

G = go.go4
TEMPO, SDVIG = float(os.environ.get("TEMPO", 1.0)), float(os.environ.get("SDVIG", 0.0))
G.OPEN *= TEMPO
if "STARO" not in os.environ:
    import kino

    r11.install(G.r5), kino.install()
from lib import *

FPS_ = 30


def job(a):
    k, t, z = a
    for i in range(6):  # изредка счёт спотыкается на ровном месте («деление на ноль» в старой краске): тот же кадр со второго раза проходит
        try:
            return G.frame(k, t + 1e-4 * i, z, "NOCAP" not in os.environ, int(round(1080 * z / 2) * 2))
        except ZeroDivisionError:
            if i == 5:
                raise


def build(C, T):
    for i, s in enumerate(C.S):
        e = C.S[i + 1][1] if i + 1 < len(C.S) else 1e9
        if any(s[1] - 0.5 <= t < e + 0.1 for t in T):
            G.build(s)


def main():
    from multiprocessing import Pool

    what, k, out = sys.argv[1:4]
    z = float(sys.argv[4])
    s0 = time.time()
    if what == "кадры":
        n, T = int(sys.argv[5]), [float(x) for x in sys.argv[6:]]
        build(G.clip(k), T)
        s1 = time.time()
        with Pool(4) as p:
            R = p.map(job, [(k, t, z) for t in T], 1)
        for r, t in zip(R, T):
            cv2.putText(r, "%.2f" % t, (6, 20), 0, 0.55, (0, 0, 0), 4, cv2.LINE_AA)
            cv2.putText(r, "%.2f" % t, (6, 20), 0, 0.55, (255, 255, 255), 1, cv2.LINE_AA)
        while len(R) % n:
            R.append(np.zeros_like(R[0]))
        cv2.imwrite(out, np.vstack([np.hstack(R[i : i + n]) for i in range(0, len(R), n)]), [1, 92])
        print("сборка %.0f с, счёт %.0f с" % (s1 - s0, time.time() - s1))
    if what == "видео":
        a, b = float(sys.argv[5]), float(sys.argv[6])
        n = int(sys.argv[7]) if len(sys.argv) > 7 else 4
        n0, n1 = (math.ceil((x - SDVIG) / TEMPO * FPS_ - 1e-6) for x in (a, b))
        F_ = range(n0, n1)
        T = [f / FPS_ * TEMPO + SDVIG for f in F_]
        w = int(round(1080 * z / 2) * 2)
        h = w * 16 // 9
        build(G.clip(k), T)
        ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{w}x{h}", "-r", str(FPS_), "-i", "-", "-vf", "scale=out_color_matrix=bt709:out_range=tv", "-c:v", "libx264", "-crf", os.environ.get("CRF", "14"), "-preset", "medium", "-pix_fmt", "yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-movflags", "+faststart", out], stdin=subprocess.PIPE)
        s1 = time.time()
        with Pool(n) as p:
            for i, im in enumerate(p.imap(job, [(k, t, z) for t in T], 1)):
                ff.stdin.write(im.tobytes())
                if i % 60 == 59:
                    print(f"{k}: {i + 1}/{len(T)}, {time.time() - s1:.0f} с", flush=True)
        ff.stdin.close()
        ff.wait()
        print(f"{k}: готово, {len(T)} кадров, сборка {s1 - s0:.0f} с, счёт {time.time() - s1:.0f} с", flush=True)


if __name__ == "__main__":
    main()

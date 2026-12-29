"""Просчёт слоя d11: краска r11 (мягкий свет) для всех сцен.
  python schet.py кадры модуль ряд.jpg 0.5 3 1.2 2.4 …        масштаб, столбцов, времена
  python schet.py видео модуль out.mp4 0.5 с по [процессов]   30 к/с; NMIN/NMAX — проходов на кадр, CRF
Сцены написаны в секундах прежней записи. TEMPO — во сколько раз ролик идёт быстрее (1.18), SDVIG — на сколько секунд сцена сдвинута
от начала ролика: кадр n общей ленты берётся в момент n / 30 * TEMPO + SDVIG, поэтому куски стыкуются кадр в кадр.
С голосом темп задаёт запись: KARTA=karta.json (см. karta.py) — для каждого кадра ролика секунда сцены и местная скорость,
GOLOS=слова.json — слова записи с временем, из них титры. Границы кусков по-прежнему в секундах сцен.
"""
import json, math, os, subprocess, sys, time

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
KARTA = json.load(open(os.environ["KARTA"])) if os.environ.get("KARTA") else None
G.OPEN *= 1.0 if KARTA else TEMPO
OPEN0 = G.OPEN * 0.72  # короче выдержка: на быстрых поворотах предмет читается, а не размазан
_cl0 = G.clip


def _myagche(k):
    """Рывок камеры между планами вдвое короче по размаху: направление читается, полос нет."""
    c = _cl0(k)
    if not getattr(c, "myagk", 0):
        c.S = [(f, t, (h[0], h[1] * 0.5, h[2] * 0.5, h[3]) if h and h[0] == "рывок" and max(abs(h[1]), abs(h[2])) > 5 else h) for f, t, h in c.S]
        c.myagk = 1
    return c


G.clip = _myagche
if "STARO" not in os.environ:
    import kino

    r11.install(G.r5), kino.install()
from lib import *

FPS_ = 30


_T = []


def frazy():
    """Титры из titry.txt (другой текст — TITRY=имя) («/» — перенос строки), время слов — из записи."""
    L, T, i = json.load(open(os.environ["GOLOS"])), [], 0
    for s in open(os.path.join(os.path.dirname(os.path.abspath(__file__)), os.environ.get("TITRY", "titry.txt")), encoding="utf8").read().split("\n"):
        q, br = [], False
        for w in s.split():
            if w == "/":
                br = True
            elif w == "—":
                q[-1] = (q[-1][0] + " —", q[-1][1])
            else:
                assert w == L[i][0].split()[0], (w, L[i])
                q.append((("|" if br else "") + w, L[i][1]))
                br, i = False, i + 1
        if q:
            b, n = L[i - 1][2], L[i][1] if i < len(L) else 1e9
            T.append((q, n - 0.02 if n - b < 0.35 else b + 0.30))
    assert i == len(L)
    T[0][0][0] = (T[0][0][0][0], 0.0)  # первый титр стоит с первого кадра: это обложка
    return T


def titry(im, u):
    """Слово в титре загорается, когда его говорит диктор."""
    import skia

    if not _T:
        _T.append(G.Caps(frazy()))
    h, w = im.shape[:2]
    a = np.ascontiguousarray(np.dstack([im, np.full((h, w), 255, "u1")]))
    sf = skia.Surface(a, colorType=skia.kBGRA_8888_ColorType)
    q = sf.getCanvas()
    q.scale(w / 1080, w / 1080)
    _T[0].draw(q, u)
    sf.flushAndSubmit()
    return a[..., :3].copy()


RUKA = []


def ruka_kadra(im, k, t):
    """Тревожные места снимает рука, остальное стоит ровно: кадр чуть плывёт и дышит. Титры поверх, их не качает."""
    if not RUKA:
        a = osnova.at
        # (с какой секунды, до какой, размах в точках при ширине 1080, наклон в градусах)
        RUKA.extend([(a("Не вернёт") - 0.05, a("Шефу от") - 0.05, 4.0, 0.18), (a("под ними") - 0.05, a("Шеф всё") - 0.05, 5.0, 0.28), (a("А он уже") - 0.05, a("Его деньги") - 0.05, 5.0, 0.30), (a("«Получишь") - 0.05, a("«Получишь") + 6.5, 4.0, 0.22)])
    for t0, t1, r, g in RUKA:
        if t0 <= t < t1:
            h, w = im.shape[:2]
            q = r * w / 1080
            n = lambda f, p: 0.6 * math.sin(2 * math.pi * f * t + p) + 0.4 * math.sin(2 * math.pi * f * 1.83 * t + 2.1 * p)
            M = cv2.getRotationMatrix2D((w / 2, h / 2), g * n(0.55, 1.3), 1 + 2.4 * r / 1080 + 0.0175 * g * h / w)
            M[:, 2] += q * n(0.83, 0.4), q * n(0.71, 2.2)
            return cv2.warpAffine(im, M, (w, h), flags=cv2.INTER_LANCZOS4, borderMode=cv2.BORDER_REPLICATE)
    return im


def job_k(a):
    """Кадр по карте времени: n — номер кадра в ролике."""
    k, n, z = a
    G.OPEN = OPEN0 * KARTA["sp"][n]
    t, c = KARTA["t"][n], G.clip(k)
    q = c.at(t)
    if len(q) == 1:  # выдержка последнего кадра перед склейкой целиком до неё: иначе рывок на миг застывает
        t = max(min(t, q[0][2] - G.OPEN / FPS_), max(s[1] for s in c.S if s[1] <= t + 1e-6))
    im = ruka_kadra(job((k, t, z, False)), k, t)
    return im if "NOCAP" in os.environ else titry(im, n / FPS_)


def job(a):
    k, t, z = a[:3]
    cap = "NOCAP" not in os.environ and len(a) < 4
    for i in range(6):  # изредка счёт спотыкается на ровном месте («деление на ноль» в старой краске): тот же кадр со второго раза проходит
        try:
            return G.frame(k, t + 1e-4 * i, z, cap, int(round(1080 * z / 2) * 2))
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
        if KARTA:
            F_ = [i for i, t in enumerate(KARTA["t"]) if a - 1e-6 <= t < b - 1e-6]
            T = [KARTA["t"][i] for i in F_]
            A_, fn = [(k, i, z) for i in F_], job_k
        else:
            n0, n1 = (math.ceil((x - SDVIG) / TEMPO * FPS_ - 1e-6) for x in (a, b))
            T = [f / FPS_ * TEMPO + SDVIG for f in range(n0, n1)]
            A_, fn = [(k, t, z) for t in T], job
        w = int(round(1080 * z / 2) * 2)
        h = w * 16 // 9
        build(G.clip(k), T)
        ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{w}x{h}", "-r", str(FPS_), "-i", "-", "-vf", "scale=out_color_matrix=bt709:out_range=tv", "-c:v", "libx264", "-crf", os.environ.get("CRF", "14"), "-preset", "medium", "-pix_fmt", "yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-movflags", "+faststart", out], stdin=subprocess.PIPE)
        s1 = time.time()
        with Pool(n) as p:
            for i, im in enumerate(p.imap(fn, A_, 1)):
                ff.stdin.write(im.tobytes())
                if i % 60 == 59:
                    print(f"{k}: {i + 1}/{len(T)}, {time.time() - s1:.0f} с", flush=True)
        ff.stdin.close()
        ff.wait()
        print(f"{k}: готово, {len(T)} кадров, сборка {s1 - s0:.0f} с, счёт {time.time() - s1:.0f} с", flush=True)


if __name__ == "__main__":
    main()

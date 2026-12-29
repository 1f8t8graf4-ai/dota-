"""Сведение третьей версии: голос не режется, не ускоряется и не обрабатывается.

  python svod15.py голос.mp3 звуки.wav трек.mp3 с_музыкой.wav без_музыки.wav

Трек звучит с первой своей ноты. Лишние пять тактов взяты повтором внутри громкой части, на границе такта, чтобы тихое
место легло на «Ну, ты понял», а второй удар — ровно на слово «полигон»; перед ним музыка смолкает.
В зеркале трек глохнет, как из закрытой машины, перед «Живым» смолкает совсем, на имени идёт глухо, на названии открывается спокойным хвостом.
Голос и трек в репозиторий не кладём."""
import json, os, subprocess, sys
import numpy as np
from scipy.ndimage import maximum_filter1d, uniform_filter1d
from scipy.signal import butter, resample_poly, sosfiltfilt

R = 48000
db = lambda x: 10 ** (x / 20)
E = lambda k, d: float(os.environ.get(k, d))
TISHE, USTUP = E("TISHE", -7.5), E("USTUP", -5.0)  # звуки: общий уровень и сколько ещё уступают голосу
MUZ, MUST = E("MUZ", -8.5), E("MUST", -6.5)  # трек: уровень в паузах и сколько уступает под словами
TAKT = 60 / 104 * 4  # такт трека, с
PER = 9.2192  # фраза в четыре такта, измерена по самому треку: повтор совпадает волной
UDAR = E("UDAR", 75.69)  # «полигон», секунда ролика
_K = json.load(open(os.environ["KARTA"]))
OTSTUP = _K["lead"]
_I = _K.get("iz_ru")  # языковая версия: секунда русского ролика → секунда этого
R_ = (lambda u: float(np.interp(u, _I[0], _I[1]))) if _I else (lambda u: u)
# удары с весом: секунда сцены, сколько длится, уровень низа и остального относительно дорожки звуков, дБ (можно ещё спад и нарастание). В эти доли секунды звук словам не уступает
UD = [(1.581, 0.46, 2.0, -2.5), (300.26, 0.30, -2, -6.5), (340.86, 0.25, -2, -6.5), (28.80, 0.25, -1, -7), (45.49, 0.20, -2, -7), (53.42, 0.22, -2, -6), (58.277, 0.28, -1, -6), (98.53, 0.16, -2, -8), (98.71, 0.16, -2, -8), (98.89, 0.20, -2, -8), (99.892, 0.55, -3, -7),
      (103.17, 0.20, -2, -7), (107.622, 0.40, -2, -6.5), (109.96, 0.40, -1, -6), (113.806, 0.32, 1, -4.0), (116.963, 0.18, -1, -5), (119.69, 0.25, -1, -6), (120.55, 0.22, 0, -5), (120.94, 0.22, 0, -5),
      (121.53, 0.35, 1, -3.5), (125.875, 0.22, -1, -5), (126.76, 0.75, -1, -6), (131.61, 0.78, 0, -5, 0.25, 0.45)]
# громкость трека по ходу ролика, дБ: перед «полигоном» и у зеркала трек смолкает; тихие части подняты, чтобы не пропадали на телефоне; секунды — новой записи
HOD0 = HOD = [(0, 9), (1.9, 8), (18.2, 7.5), (18.44, 0), (66.6, -0.5), (66.98, 6), (74.30, 6.5), (74.80, 4), (74.95, -60), (UDAR - 0.03, -60), (UDAR - 0.01, 1), (77.0, 0), (82.75, 0), (83.05, 6), (85.35, 6), (85.65, 0),
       (106.45, -0.5), (106.70, 1.5), (107.75, 1.0), (108.10, -60), (109.40, -60), (110.2, 1), (112.45, 2), (112.72, 7), (113.1, 6), (113.75, -20), (113.92, -60)]
GLUH = [(0, 0), (106.40, 0), (106.70, 1), (112.45, 1), (112.72, 0)]  # 1 — музыка как сквозь стекло: после зеркала она глухая, открывается только на названии фильма
DOB = 0
if _I:
    UDAR = E("UDAR", R_(75.69))
    DOB = int(E("DOB", 1))  # лишние такты перед тихой частью: диктор на этом языке говорит дольше
    TIH = 66.93 + DOB * TAKT  # здесь трек стихает
    HOD = [(UDAR + (a - 75.69) if 74.9 < a < 75.7 else TIH + (a - 66.93) if 66.5 < a < 67 else R_(a), b) for a, b in HOD0]
    GLUH = [(R_(a), b) for a, b in GLUH]


def sshit(q, a, b, d=0.030):
    """Склейка внутри трека: играть до a, продолжить с b. Точку b подвинуть на доли секунды туда, где волна совпадает."""
    n, m = int(d * R), int(0.003 * R)
    i, j = int(a * R), int(b * R)
    x = q[i - n : i + n].mean(1)
    best = max(range(-m, m), key=lambda s: float(x @ q[j + s - n : j + s + n].mean(1)) / (1e-9 + np.linalg.norm(q[j + s - n : j + s + n].mean(1))))
    j += best
    w = np.linspace(0, 1, 2 * n)[:, None]
    return np.concatenate([q[: i - n], q[i - n : i + n] * np.cos(w * np.pi / 2) + q[j - n : j + n] * np.sin(w * np.pi / 2), q[j + n :]]), best / R


def muzyka(p, n):
    """Дорожка трека под этот ролик."""
    q = chit(p)
    e = np.abs(q.mean(1))
    i0 = max(0, int(np.argmax(e > 0.01)) - int(0.004 * R))  # первая нота
    def ataka(t):  # точное начало сильной доли рядом с t
        x = np.convolve(np.abs(q[int((t - 0.12) * R) : int((t + 0.12) * R)].mean(1)), np.ones(96) / 96, "same")
        return t - 0.12 + int(np.argmax(x > 0.45 * x.max())) / R

    d2 = ataka(66.0)
    A = q[: int((d2 + 40) * R)]
    a = E("SKL1", 1.92 + 16 * TAKT)
    A, s1 = sshit(A, a, a - PER)  # громкая часть длиннее на фразу
    c = E("SKL3", 54.90) + PER
    A, s3 = sshit(A, c, c - PER / 4)  # и ещё на такт, перед самой тихой частью: там два такта подряд одинаковые
    for _ in range(DOB):
        A, _s = sshit(A, c, c - PER / 4)
    B = q[int(d2 * R) - 48 :]
    b = E("SKL2", 1.92 + 37 * TAKT) - d2
    B, s2 = sshit(B, b, b - PER)
    o = np.zeros((n, 2), "f4")
    k = int(UDAR * R) - 48
    A = A[i0 : i0 + k]
    o[: len(A)] = A
    o[k : k + len(B)] = B[: n - k]
    h = int(R_(109.45) * R)  # спокойный хвост трека под последние слова
    H = q[int(94.23 * R) :][: n - h]
    o[h:] = 0
    o[h : h + len(H)] = H
    print("первая нота %.3f, удар в треке %.3f, склейки %.3f и %.3f (сдвиг %.1f и %.1f мс); тихая часть с %.2f, громкое кончается %.2f" % (i0 / R, d2, a, b + d2, s1 * 1e3, s2 * 1e3, 56.9 - i0 / R + 1.25 * PER, UDAR + 93.9 - d2 + PER))
    return o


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
        j = int(np.argmin(np.abs(np.asarray(_K["t"]) - a)))
        if abs(_K["t"][j] - a) > 0.15:  # эту секунду сцены из ролика вырезали
            continue
        a = (j + (a - _K["t"][j]) / 30 / max(0.02, abs(_K["t"][min(j + 1, len(_K["t"]) - 1)] - _K["t"][j]) if j + 1 < len(_K["t"]) and _K["b"][j + 1] == _K["b"][j] else 1 / 30)) / 30
        w = np.clip((t - a + 0.030) / nar, 0, 1) * np.clip((a + d - t) / sp, 0, 1)
        un, uv = np.maximum(un, un + (gn - un) * w), np.maximum(uv, uv + (gv - uv) * w)
    s = sn * db(un)[:, None] + (x - sn) * db(uv)[:, None]
    # трек
    q = muzyka(mz, n)
    gluh = np.interp(t, *zip(*GLUH))[:, None]
    q = q * (1 - gluh) + 1.25 * sosfiltfilt(butter(2, 650, "low", fs=R, output="sos"), q, axis=0) * gluh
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

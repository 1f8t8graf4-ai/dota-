"""Голос диктора под готовую картинку.

python golos.py модуль запись.mp3 папка [--mesta]

Модуль — minuta, zavtra или n2t. Запись режется по фразам, каждая ставится на своё место из mesta.json,
чуть сжимается или растягивается (высота голоса не меняется) и обрабатывается: срез гула, тепло, ясность, ровная громкость, немного комнаты.
Выход: папка/<модуль>.wav — голос на всю длину ролика; папка/<модуль>.json — титры с новыми началами слов (WORDS для titry.py).
Картинка не пересчитывается: время событий в ней остаётся прежним, под него подгоняется голос.
"""
import json, os, re, subprocess, sys, wave
import difflib
import numpy as np

MY = os.path.dirname(os.path.abspath(__file__))
R = 48000
LO, HI, MAX = [float(q) for q in os.environ.get("TEMPO", "1.0,1.1,1.24").split(",")]  # медленнее, быстрее, крайний случай
EQ = "highpass=f=72,equalizer=f=150:t=q:w=1:g=2.2,equalizer=f=380:t=q:w=1.2:g=-1.8,equalizer=f=3400:t=q:w=1.1:g=2.4,treble=g=1.8:f=9000,deesser=i=0.25,acompressor=threshold=-21dB:ratio=3:attack=6:release=130:makeup=3,alimiter=limit=0.92"
TEL = "highpass=f=380,lowpass=f=3000,equalizer=f=1500:t=q:w=1:g=5,acompressor=threshold=-24dB:ratio=5:attack=3:release=80:makeup=4,alimiter=limit=0.85"
PHONE = {"n2t": {6}}  # фразы из телефонной трубки
NUM = {"29": "двадцать девять", "300": "триста", "300000": "триста тысяч", "600": "шестьсот", "600000": "шестьсот тысяч", "2012": "две тысячи двенадцатый", "19": "девятнадцать", "3": "три", "000": "тысяч", "500000": "полмиллиона", "2": "два"}
norm = lambda w: re.sub("[^а-я0-9]", "", w.lower().replace("ё", "е"))
syl = lambda w: 0.055 + 0.118 * max(1, len(re.findall("[аеёиоуыэюя]", w.lower()))) + 0.012 * len(w)


def load(f, flt="anull"):
    b = subprocess.run(["ffmpeg", "-v", "error", "-i", f, "-af", flt, "-ac", "1", "-ar", str(R), "-f", "f32le", "-"], capture_output=True, check=True).stdout
    return np.frombuffer(b, "f4").copy()


def filt(x, flt):
    b = subprocess.run(["ffmpeg", "-v", "error", "-f", "f32le", "-ar", str(R), "-ac", "1", "-i", "-", "-af", flt, "-f", "f32le", "-"], input=x.astype("f4").tobytes(), capture_output=True, check=True).stdout
    return np.frombuffer(b, "f4").copy()


def save(f, x):
    with wave.open(f, "wb") as h:
        h.setnchannels(1), h.setsampwidth(2), h.setframerate(R)
        h.writeframes((np.clip(x, -0.99, 0.99) * 32767).astype("<i2").tobytes())


def hear(f):
    """Слова записи: (слово, начало, конец)."""
    q_ = f + ".slova.json"  # один раз услышали — запомнили
    if os.path.exists(q_) and os.path.getmtime(q_) > os.path.getmtime(f):
        return json.load(open(q_, encoding="utf8"))
    from faster_whisper import WhisperModel

    m = WhisperModel(os.environ.get("MODEL", "small"), device="cpu", compute_type="int8", cpu_threads=3)
    a = subprocess.run(["ffmpeg", "-v", "error", "-i", f, "-ac", "1", "-ar", "16000", "-f", "f32le", "-"], capture_output=True, check=True).stdout
    a = np.frombuffer(a, "f4").copy()
    # куски по паузам, 5–14 секунд: длинную запись целиком распознаватель иногда пропускает
    n = len(a) // 160
    e = np.sqrt((a[: n * 160].reshape(n, 160).astype("f8") ** 2).mean(1) + 1e-14)
    q = e < np.percentile(e, 95) * 10 ** (-34 / 20)
    C, last, j = [0], 0, 0
    while j < n:
        k = j
        while k < n and q[k]:
            k += 1
        if k - j >= 14 and (j + k) / 2 - last >= 500:
            last = (j + k) // 2
            C.append(last)
        j = max(k, j + 1)
    C.append(n)
    if len(C) > 2 and C[-1] - C[-2] < 200:
        del C[-2]
    out = []
    for u, v in zip(C, C[1:]):
        z = np.concatenate([np.zeros(1600, "f4"), a[u * 160 : v * 160], np.zeros(6400, "f4")])
        seg, _ = m.transcribe(z, language="ru", word_timestamps=True, vad_filter=False, beam_size=4, temperature=0.0, condition_on_previous_text=False, initial_prompt="Миша Вуду, Вадим, Юля, пол-Москвы.")
        for s in seg:
            for w in s.words:
                Q = NUM.get(norm(w.word), norm(w.word)).split()
                L = [syl(i) for i in Q]
                t = w.start + u / 100 - 0.1
                for i, l in zip(Q, L):
                    e_ = t + (w.end - w.start) * l / sum(L)
                    out.append((i, t, e_))
                    t = e_
    json.dump(out, open(q_, "w", encoding="utf8"), ensure_ascii=False)
    return out


def match(A, B):
    """Наши слова A против услышанных B: список номеров в B или None."""
    n, m, G = len(A), len(B), 0.62
    D = np.zeros((n + 1, m + 1))
    D[:, 0], D[0] = np.arange(n + 1) * G, np.arange(m + 1) * G
    C = np.array([[1 - difflib.SequenceMatcher(None, a, b).ratio() for b in B] for a in A])
    for i in range(1, n + 1):
        for j in range(1, m + 1):
            D[i, j] = min(D[i - 1, j - 1] + C[i - 1, j - 1] * 1.25, D[i - 1, j] + G, D[i, j - 1] + G)
    r, i, j = [None] * n, n, m
    while i and j:
        if abs(D[i, j] - D[i - 1, j - 1] - C[i - 1, j - 1] * 1.25) < 1e-9:
            if C[i - 1, j - 1] < 0.55:
                r[i - 1] = j - 1
            i, j = i - 1, j - 1
        elif abs(D[i, j] - D[i - 1, j] - G) < 1e-9:
            i -= 1
        else:
            j -= 1
    return r


def room(x):
    """Немного комнаты: голос не «в вакууме», но и не гулкий."""
    from scipy.signal import butter, fftconvolve, sosfilt

    t = np.arange(int(0.26 * R)) / R
    h = np.random.default_rng(3).normal(size=len(t)) * np.exp(-t / 0.050) * np.clip((t - 0.007) / 0.004, 0, 1)
    h = sosfilt(butter(2, [320, 5200], "band", fs=R, output="sos"), h)
    h /= np.sqrt((h**2).sum())
    return x + 0.11 * fftconvolve(x, h)[: len(x)]


def razbor(k, src):
    """Запись по фразам: звук, места, слова, их начала и концы, границы фраз."""
    M = json.load(open(os.path.join(MY, "mesta.json"), encoding="utf8"))[k]
    P, END = M["P"], M["dur"]  # P: текст, начало, конец
    x = load(src)
    W = [(i, w) for i, (s, _, _) in enumerate(P) for w in s.replace("—", " ").split()]
    H = hear(src)
    r = match([norm(w) for _, w in W], [h[0] for h in H])
    print("узнано слов", sum(a is not None for a in r), "из", len(W))
    st, en = [None if a is None else H[a][1] for a in r], [None if a is None else H[a][2] for a in r]
    known = [i for i, a in enumerate(st) if a is not None]
    for i in range(len(W)):  # неузнанные слова — по слогам между соседями
        if st[i] is None:
            a, b = max([q for q in known if q < i], default=None), min([q for q in known if q > i], default=None)
            t0, t1 = 0.0 if a is None else en[a], len(x) / R if b is None else st[b]
            q = range(0 if a is None else a + 1, len(W) if b is None else b)
            L = [syl(W[j][1]) for j in q]
            z = min(1.0, (t1 - t0) / sum(L))
            s = t0 if a is not None else t1 - sum(L) * z
            for j, l in zip(q, L):
                if j == i:
                    st[i], en[i] = s, s + l * z
                s += l * z
    # тишина: 10 мс, порог от громких мест
    h = R // 100
    E = np.sqrt(np.convolve(np.add.reduceat(x[: len(x) // h * h].astype("f8") ** 2, np.arange(0, len(x) // h * h, h)) / h, np.ones(3) / 3, "same") + 1e-14)
    dB = 20 * np.log10(E / np.percentile(E, 95))
    I = [[j for j, (p, _) in enumerate(W) if p == i] for i in range(len(P))]
    cut = [[0.0, 0.0] for _ in P]  # где начинается и кончается фраза в записи
    f0 = lambda t: int(np.clip(t * 100, 0, len(dB) - 1))
    loud = np.flatnonzero(dB > -34)
    cut[0][0], cut[-1][1] = max(0, loud[0] / 100 - 0.03), min(len(x) / R, loud[-1] / 100 + 0.09)
    glue = set()  # фразы, сказанные слитно со следующей: режутся и двигаются вместе
    for i in range(len(P) - 1):
        a, b = I[i][-1], I[i + 1][0]
        u, v = f0(0.5 * (st[a] + en[a])), f0(0.5 * (st[b] + en[b])) + 1
        q = dB[u:v] < -34
        best, j = (0, 0), 0
        while j < len(q):
            e = j
            while e < len(q) and q[e]:
                e += 1
            if e - j > best[1] - best[0]:
                best = j, e
            j = max(e, j + 1)
        tel = (i + 1 in PHONE.get(k, ())) != (i in PHONE.get(k, ()))  # на стыке «голос — трубка» режем всегда
        if best[1] - best[0] >= 4 or tel and best[1] > best[0]:
            cut[i][1], cut[i + 1][0] = (u + best[0]) / 100 + 0.05, (u + best[1]) / 100 - 0.03
            if cut[i][1] > cut[i + 1][0]:
                cut[i][1] = cut[i + 1][0] = 0.5 * (cut[i][1] + cut[i + 1][0])
        elif P[i + 1][1] - P[i][2] < 0.25 and not tel:
            glue.add(i)
        else:
            cut[i][1] = cut[i + 1][0] = (u + int(np.argmin(dB[u:v]))) / 100
    return x, M, P, END, W, st, en, I, cut, glue


def main():
    k, src, out = sys.argv[1:4]
    x, M, P, END, W, st, en, I, cut, glue = razbor(k, src)
    y, T, fin = np.zeros(int(END * R) + R), {}, {}
    print(" №   запись   место   темп  слова уходят на")
    busy = 0.0  # докуда говорит прошлая фраза
    for i, (s, a, b) in enumerate(P):
        if i - 1 in glue:
            continue
        z = i
        while z in glue:
            z += 1
        c0, c1 = cut[i][0], cut[z][1]
        a = min(max(a, busy + 0.03), a + 0.2)  # прошлая не успела — ждём, но не дольше 0,2 с
        s, b, I_ = " ".join(P[j][0] for j in range(i, z + 1)), P[z][2], [w for j in range(i, z + 1) for w in I[j]]
        L, Lt = c1 - c0, b - a
        slot = (P[z + 1][1] if z + 1 < len(P) else END - 0.08) - a - 0.05
        q = float(np.clip(L / Lt, LO, HI))
        if L / q > slot:
            q = min(L / slot, MAX)
        v = x[int(c0 * R) : int(c1 * R)].astype("f8")
        v = v / (np.abs(v).max() + 1e-9) * 0.9
        if abs(q - 1) > 0.012:
            v = filt(v, f"rubberband=tempo={q:.4f}:formant=preserved:pitchq=quality:transients=mixed")
        v = filt(v, TEL if i in PHONE.get(k, ()) else EQ).astype("f8")
        v *= 0.16 / np.sqrt(np.mean(v[np.abs(v) > 0.02] ** 2))
        n = int(0.010 * R)
        v[:n] *= np.linspace(0, 1, n)
        v[-2 * n :] *= np.linspace(1, 0, 2 * n)
        j = int(a * R)
        y[j : j + len(v)] += v[: len(y) - j]
        T[i] = [max(a, a + (st[w] - c0) / q) if w != I_[0] else a for w in I_]
        fin[z] = busy = a + L / q
        old = np.concatenate([M["W"][j] for j in range(i, z + 1)])
        dev = f"{np.abs(old - T[i]).max():.2f} с"
        print(f"{i:2d}  {c0:6.2f}–{c1:6.2f}  {a:6.2f}–{a + L / q:6.2f}  {q:.2f}  {dev}  {s[:44]}{'   <<< длинно' if L / q > slot + 0.02 else ''}")
    y = room(y)[: int(END * R)]
    save(os.path.join(out, k + ".wav"), y * min(1.0, 0.97 / np.abs(y).max()))
    N = [t for i in sorted(T) for t in T[i]]
    json.dump(titry(k, W, N, fin, END), open(os.path.join(out, k + ".json"), "w", encoding="utf8"), ensure_ascii=False)
    print("готово:", os.path.join(out, k + ".wav"))


def titry(k, W, N, fin, END, vr=lambda t: t):
    """Титры: те же строки, новые начала слов N; vr — время картинки во время ролика."""
    sys.path[:0] = [MY, os.path.join(MY, "..", "d4"), os.path.join(MY, "..", "d3"), os.path.join(MY, "..")]
    import importlib

    import go

    flat, L_, j = [norm(w) for _, w in W], [], 0
    for ws, end in importlib.import_module(k).TITLES:
        if j < len(flat) and norm(ws[0][0]) == flat[j]:
            q = []
            for w, _ in ws:
                if norm(w):
                    assert norm(w) == flat[j], (w, flat[j])
                    q.append([w, round(N[j], 3)])
                    j += 1
                else:
                    q.append([w, q[-1][1] if q else round(N[j], 3)])
            i = W[j - 1][0]
            L_.append([q, None if j < len(W) and W[j][0] == i or i not in fin else round(fin[i] + 0.1, 3), i])
        else:
            L_.append([[[w, vr(t)] for w, t in ws], vr(end), -1])  # титр без голоса
    assert j == len(flat), ("не все слова попали в титры", flat[j:])
    res = []
    for a, b in zip(L_, L_[1:] + [None]):
        nx = b[0][0][1] - 0.02 if b else END
        e = nx if a[1] is None else min(a[1], nx)
        res.append([a[0], round(max(e, a[0][-1][1] + 0.12), 3)])
    return res


if __name__ == "__main__":
    main()

"""Живой голос: запись диктора не режется и не ускоряется, под неё подстраиваются картинка, шумы и титры.

python zhivoy.py модуль запись.mp3 папка            — карта времени, голос, титры
python zhivoy.py zvuk модуль папка выход.wav        — шумы и ритм по новому времени + голос
python zhivoy.py kadry модуль папка выход.mp4 звук.wav кусок1.mp4 [кусок2.mp4@N …]

Меняется только длина тишины между фразами, и только там, где картинке иначе пришлось бы бежать (например, отсчёт секунд)."""
import json, os, sys

import numpy as np

MY = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [MY, os.path.join(MY, "..", "d4"), os.path.join(MY, "..", "d3"), os.path.join(MY, "..")]
BEG = float(os.environ.get("BEG", 1.15))  # во сколько раз картинке можно ускориться, прежде чем голос подождёт


def karta(k, src, out):
    import golos as g
    from scipy.optimize import lsq_linear

    x, M, P, END, W, st, en, I, cut, slit = g.razbor(k, src)
    for i in slit:  # сказаны слитно: граница по словам
        L = [sum(g.syl(W[j][1]) for j in I[q]) for q in (i, i + 1)]
        u, v = st[I[i][0]], en[I[i + 1][-1]]
        c = u + (v - u) * L[0] / sum(L)
        if abs(st[I[i + 1][0]] - c) > 0.12:  # распознаватель ошибся со стыком: делим по слогам
            st[I[i + 1][0]] = c
            en[I[i][-1]] = c
        cut[i][1], cut[i + 1][0] = en[I[i][-1]], st[I[i + 1][0]] - 0.03
    R, n = g.R, len(P)
    a = np.array([c[0] + 0.03 for c in cut])  # начала фраз в записи
    A = np.array([p[1] for p in P])  # они же в картинке
    dob = np.zeros(n)  # добавка тишины перед фразой
    for i in range(1, n):
        q = (A[i] - A[i - 1]) / BEG - (a[i] - a[i - 1])
        dob[i] = q if q > 0.15 and i - 1 not in slit else 0
    S = np.cumsum(dob)
    V = a + S
    dur = round((cut[-1][1] + S[-1] + END - P[-1][2]) * 30) / 30
    # время картинки в начале каждой фразы: близко к своему месту и без рывков скорости
    X, Y = np.r_[0, V[1:], dur], np.r_[0, A[1:], END]
    m, rows, rhs = len(X), [], []
    for i in range(m):
        w = 1e3 if i in (0, m - 1) else 1 / 0.10
        e = np.zeros(m); e[i] = w; rows.append(e); rhs.append(Y[i] * w)
    for i in range(m - 1):
        d = X[i + 1] - X[i]; w = np.sqrt(d) / 0.10
        e = np.zeros(m); e[i], e[i + 1] = -w / d, w / d; rows.append(e); rhs.append(w)
    Z = lsq_linear(np.array(rows), np.array(rhs)).x
    Z[0], Z[-1] = 0, END
    assert (np.diff(Z) > 0).all()
    # голос: запись как есть, между фразами вставлена тишина
    y, t = [], 0.0
    for i in range(1, n):
        if dob[i]:
            c = 0.5 * (cut[i - 1][1] + cut[i][0])
            y += [x[int(t * R) : int(c * R)], np.zeros(int(dob[i] * R), "f4")]
            t = c
    y = np.concatenate(y + [x[int(t * R) :], np.zeros(R * 2, "f4")])[: int(dur * R)]
    for i in g.PHONE.get(k, ()):  # ответ из трубки
        u, v = int((cut[i][0] + S[i]) * R), int((cut[i][1] + S[i]) * R)
        z = g.filt(y[u:v], g.TEL)[: v - u]
        y[u : u + len(z)] = z * np.sqrt((y[u:v] ** 2).mean() / (z**2).mean())
    g.save(os.path.join(out, k + ".wav"), y * 0.9 / np.abs(y).max())
    f = {i: cut[i][1] + S[i] for i in range(n)}
    N = [st[j] + S[i] if j != I[i][0] else V[i] for i in range(n) for j in I[i]]
    N = list(np.maximum.accumulate(np.maximum(N, 0)))
    N[0] = 0.0
    T = g.titry(k, W, N, f, dur, lambda t: float(np.interp(t, Z, X)))
    json.dump(T, open(os.path.join(out, k + ".json"), "w", encoding="utf8"), ensure_ascii=False)
    json.dump({"dur": dur, "rolik": list(X), "kartinka": list(Z)}, open(os.path.join(out, k + ".karta.json"), "w"))
    print(k, "было %.2f, стало %.2f с; тишины добавлено %.2f с" % (END, dur, S[-1]))
    for i in range(n):
        print(f"{V[i]:6.2f} тишина+{dob[i]:.2f} скорость картинки {(Z[i+1]-Z[i])/(X[i+1]-X[i]):.2f} сдвиг {Z[i]-Y[i]:+.2f}  {P[i][0][:40]}")


def zvuk(k, out, wav):
    K = json.load(open(os.path.join(out, k + ".karta.json")))
    w = lambda t: float(np.interp(t, K["kartinka"], K["rolik"])) if t > 0 else t
    import go  # раньше сцен
    import snd as Z

    put, groove = Z.put, Z.groove
    on = [True]

    def put_(x, t, *a, **q):
        return put(x, w(t) if on[0] else t, *a, **q)

    def groove_(a, b, *q):  # ритм остаётся ровным, сдвигаются только начало и конец
        G = lambda v: 0.25 * round(v / 0.25)
        on[0] = False
        groove(G(w(a)), G(w(b)), *q)
        on[0] = True

    Z.put, Z.groove = put_, groove_
    if k == "zavtra3":
        os.environ["KONEC"] = "konec2.json"
        import zvuk_zavtra2 as m

        fn = lambda: (m.zavtra(m.T0), m.konec(m.T0))
    elif k == "minuta":
        from zvuk_minuta import minuta as fn
    else:
        from zvuk import n2 as fn
    import zvuk as V4

    x = V4.mix(fn, K["dur"], os.path.join(out, k + ".wav"), [(0.0, K["dur"], 0.0)])
    V4.B.write(wav, x)
    print(k, "громкость %.1f LUFS, пик %.1f dBTP" % V4.B.loud(x))


def kadry(k, out, mp4, wav, parts):
    K = json.load(open(os.path.join(out, k + ".karta.json")))
    os.environ["WORDS"] = os.path.join(out, k + ".json")
    import subprocess
    from multiprocessing import Pool
    import titry as T

    n = round(K["dur"] * 30)
    src = np.floor(np.interp(np.arange(n) / 30, K["rolik"], K["kartinka"]) * 30 + 0.5).astype(int)
    N = T.W * T.H * 3

    def raw():
        i = 0
        for p in parts:
            p, _, m = p.partition("@")
            d = subprocess.Popen(["ffmpeg", "-v", "error", "-i", p, "-vf", "scale=in_color_matrix=bt709:in_range=tv", "-f", "rawvideo", "-pix_fmt", "bgr24", "-"], stdout=subprocess.PIPE)
            j = 0
            while not m or j < int(m):
                q = d.stdout.read(N)
                if len(q) < N:
                    break
                yield i, q
                i, j = i + 1, j + 1
            d.stdout.close(); d.wait()

    def frames():
        j, q = 0, None
        for i, q in raw():
            while j < n and src[j] == i:
                yield k, i / 30, j / 30, q
                j += 1
        while j < n:
            yield k, i / 30, j / 30, q
            j += 1

    # своё имя у каждой сборки: 23.12 два запуска писали в один файл, и ролик вышел битым
    tmp = "%s.%d.mp4" % (mp4[:-4], os.getpid())
    ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{T.W}x{T.H}", "-r", "30", "-i", "-", "-i", wav, "-vf", "scale=1080:1920:flags=lanczos:out_color_matrix=bt709:out_range=tv", "-c:v", "libx264", "-crf", os.environ.get("CRF", "17"), "-maxrate", "6000k", "-bufsize", "14000k", "-preset", "medium", "-pix_fmt", "yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-c:a", "aac", "-b:a", "256k", "-ar", "48000", "-shortest", "-movflags", "+faststart", tmp], stdin=subprocess.PIPE)
    with Pool(3) as p:
        for q in p.imap(odin, frames(), 2):
            ff.stdin.write(q)
    ff.stdin.close()
    r = ff.wait()
    e = subprocess.run(["ffmpeg", "-v", "error", "-i", tmp, "-f", "null", "-"], stderr=subprocess.PIPE).stderr
    m = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v", "-count_packets", "-show_entries", "stream=nb_read_packets", "-of", "csv=p=0", tmp], stdout=subprocess.PIPE).stdout
    if r or e or abs(int(m or 0) - n) > 2:
        sys.exit("ролик собрался битым, прежний не тронут: %s, код %s, кадров %s из %d, %s" % (tmp, r, m, n, e[:200]))
    os.replace(tmp, mp4)
    print("готово и проверено", mp4, n, "кадров")


def odin(a):
    """Свет — по времени картинки, титры — по времени ролика."""
    import titry as T

    k, tk, t, b = a
    m = T._M.get(k) or T._M.setdefault(k, T.importlib.import_module(k))
    if hasattr(m, "svet"):
        im = T.np.frombuffer(b, "u1").reshape(T.H, T.W, 3)
        b = T.np.clip(m.svet(im.astype("f4") / 255, tk) * 255 + 0.5, 0, 255).astype("u1").tobytes()
    s = getattr(m, "svet", None)
    if s:
        del m.svet
    try:
        return T.one((k, t, b))
    finally:
        if s:
            m.svet = s


if __name__ == "__main__":
    if sys.argv[1] == "zvuk":
        zvuk(*sys.argv[2:5])
    elif sys.argv[1] == "kadry":
        kadry(*sys.argv[2:6], sys.argv[6:])
    else:
        karta(*sys.argv[1:4])

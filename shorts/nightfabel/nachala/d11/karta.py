"""Картинка идёт за голосом: по времени слов записи строит карту «кадр ролика → секунда сцены».

  python karta.py ответ.json golos-slova.json karta.json

ответ.json — поле alignment из ответа ElevenLabs /with-timestamps (время каждого знака; метки в скобках пропускаются).
Сцены написаны в секундах прежней расчётной записи (slova.json). Слова новой и старой записи те же, поэтому каждое слово —
опорная точка. Кривая между ними гладкая, скорость сцен держится в пределах VMIN…VMAX: движение не дёргается, а слово
расходится со своим действием на 0,03 с в среднем. Запись при этом не режется и не ускоряется.
"""
import json, os, re, sys
import numpy as np
from scipy.optimize import lsq_linear
from scipy.sparse import csr_matrix, diags, hstack, lil_matrix, vstack

HERE = os.path.dirname(os.path.abspath(__file__))
OTSTUP, METKA = 0.10, -0.11  # голос начинается через OTSTUP; метки слов в ответе запаздывают против звука на 0,11 с
GLAD, VMIN, VMAX = 0.02, 0.66, 1.60
KUSKI = [(0.0, 61.581), (87.628, 133.78), (159.537, 162.927)]  # какие отрезки прежней шкалы идут в ролик
# три участка: слова теперь идут быстрее, чем рука успевает, поэтому здесь держим не слова, а сами действия (ролик, сцена, вес)
OPORY = [(3.74, 4.15, 3), (4.50, 5.18, 1), (4.86, 5.72, 1), (5.52, 6.656, 1), (5.98, 7.316, 1), (7.15, 8.86, 1), (7.95, 9.835, 1), (101.75, 162.927, 1)]
BEZ = set(range(10, 24))  # номера слов, которые из-за этого место не держат
H = 1 / 30
nn = lambda s: re.sub("[^а-яa-z0-9]", "", s.lower().replace("ё", "е")).replace("духлесс", "духless")


def slova(p):
    """Слова записи с временем из посимвольной разметки."""
    d = json.load(open(p))
    d = d.get("alignment", d)
    L, w, a, b, metka = [], "", None, None, False
    for c, s, e in zip(d["characters"] + [" "], d["character_start_times_seconds"] + [0], d["character_end_times_seconds"] + [0]):
        if c == "[" or metka:
            metka = c != "]"
            continue
        if c.isspace():
            if re.search(r"\w", w):
                L.append([w.replace("Духлесс", "Духless"), round(a + OTSTUP + METKA, 3), round(b + OTSTUP + METKA, 3)])
            elif w:
                L[-1][0] += " " + w
            w, a = "", None
            continue
        a = s if a is None else a
        w, b = w + c, e
    return L


def krivaya(x, y, w, X0, X1):
    """Наименьшие квадраты: значение в начале и скорость на каждом шаге, скорость ограничена, её скачки штрафуются."""
    n = int(np.ceil((X1 - X0) / H))
    R = lil_matrix((len(x), n + 1))
    for r, u in enumerate(x):
        i = int((u - X0) / H)
        R[r, 0], R[r, 1 : i + 1], R[r, i + 1] = w[r], H * w[r], ((u - X0) / H - i) * H * w[r]
    S = hstack([csr_matrix((n - 1, 1)), diags([-1.0, 1.0], [0, 1], shape=(n - 1, n))]) * (GLAD / H)
    C = hstack([csr_matrix((n, 1)), diags([1.0], [0], shape=(n, n))]) * 0.004
    A, b = vstack([R.tocsr(), S.tocsr(), C.tocsr()]).tocsr(), np.r_[y * w, np.zeros(n - 1), np.full(n, 0.004 * 1.08)]
    v = lsq_linear(A, b, (np.r_[-1e4, np.full(n, VMIN)], np.r_[1e4, np.full(n, VMAX)]), tol=1e-9, lsmr_tol="auto", max_iter=200).x
    return X0 + np.arange(n + 1) * H, v[0] + H * np.r_[0, np.cumsum(v[1:])]


def main(otvet, slo, out):
    O, L = json.load(open(os.environ.get("SLOVA", HERE + "/slova.json"))), slova(otvet)
    json.dump(L, open(slo, "w"), ensure_ascii=False)
    j, G = 0, []
    for a, e in KUSKI:
        q = []
        for w, s, f in O:
            if a - 0.02 <= s < e - 0.02:
                assert nn(w) == nn(L[j][0]), (w, L[j])
                q.append((L[j][1], s, 0.0 if j in BEZ else 1.0))
                x1, y1, j = L[j][2], f, j + 1
        q += [(x1, y1, 1.0)] + [o for o in OPORY if a - 0.02 <= o[1] <= e + 0.02]
        x, y, w = np.array(q).T
        g, s = krivaya(x, y, w, x[0] - 0.5, x.max() + 1.5)
        r = np.abs(np.interp(x, g, s) - y)[w > 0]
        print("отрезок %.1f–%.1f: слово расходится с действием в среднем на %.3f с, самое большее %.3f" % (a, e, r.mean(), r.max()))
        G.append((g, s))
    assert j == len(L)
    T0 = [0.0] + [float(np.interp(KUSKI[b][0], G[b][1], G[b][0])) for b in (1, 2)]
    N = int(round(float(np.interp(KUSKI[2][1], G[2][1], G[2][0])) * 30))
    K = dict(lead=OTSTUP, t=[], sp=[], b=[])
    for n in range(N):
        b = max(i for i in range(3) if n / 30 >= T0[i] - 1e-6)
        s = lambda u: float(np.interp(u, *G[b]))
        K["t"].append(round(min(max(s(n / 30), KUSKI[b][0]), KUSKI[b][1] - 1e-3), 5))
        K["sp"].append(round((s(n / 30 + 0.008) - s(n / 30)) / 0.008, 4))
        K["b"].append(b)
    json.dump(K, open(out, "w"))
    print("кадров %d = %.2f с, скорость сцен %.2f…%.2f" % (N, N / 30, min(K["sp"]), max(K["sp"])))


if __name__ == "__main__":
    main(*sys.argv[1:4])

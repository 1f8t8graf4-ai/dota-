"""Общее для сцен ролика «Подпись»: время слов, герои, слои, титры из слов диктора."""
import go
from go import Far, In, Layer, Near, NOSH
from lib import *
from tolpa import *
from ruki import *
from vremya import END, SL, at, find, to
import vremya

CM = 1 / 3.0  # сцены на столе: 1 = 3 см
MT_ = 100 / 3.0  # метр в таких сценах


class Map:
    """Перевод времени: новое → своё время сцены, по опорным точкам."""

    def __init__(s, *K):
        s.a, s.b = [k[0] for k in K], [k[1] for k in K]

    def __call__(s, t):
        if t <= s.a[0]:
            return s.b[0] + t - s.a[0]
        if t >= s.a[-1]:
            return s.b[-1] + t - s.a[-1]
        return float(np.interp(t, s.a, s.b))


def vlerp(a, b, k):
    return np.asarray(a, "f8") * (1 - k) + np.asarray(b, "f8") * k


def spring(t, t0, w=30, d=9):
    """Затухающее качание после t0."""
    return exp(-(t - t0) * d) * cos((t - t0) * w * 0.55) if t >= t0 else 0.0


def pop(t, t0, d=0.22, k=1.9):
    return back(t, t0, t0 + d, k)


def cam(t, K):
    """Камера по ключам [(время, глаз, цель, угол[, крен])] → (E, at, fov, roll)."""
    e, a = key(t, [(k[0], k[1]) for k in K]), key(t, [(k[0], k[2]) for k in K])
    f = key1(t, [(k[0], k[3]) for k in K])
    r = key1(t, [(k[0], k[4] if len(k) > 4 else 0.0) for k in K])
    return e, a, f, r


def solid(col, w=8):
    a = np.zeros((w, w, 4), "u1")
    a[...] = [int(col[i : i + 2], 16) for i in (0, 2, 4)] + [255]
    return a


def grad(stops, h=360, w=8):
    """Небо или задник: цвета сверху вниз [(доля, цвет)]."""
    x = np.array([q[0] for q in stops])
    c = np.array([[int(q[1][i : i + 2], 16) for i in (0, 2, 4)] for q in stops], "f8")
    y = np.linspace(0, 1, h)
    a = np.stack([np.interp(y, x, c[:, i]) for i in range(3)] + [np.full(h, 255.0)], 1)
    return np.repeat(a[:, None], w, 1).astype("u1")


def pic(im):
    """Картинка BGR/RGBA → skia."""
    if im.shape[2] == 3:
        im = np.dstack([im, np.full(im.shape[:2], 255, "u1")])
    return skia.Image.fromarray(np.ascontiguousarray(im).copy(), colorType=skia.kRGBA_8888_ColorType)


# ------------------------------------------------------------ титры из слов
_e = lambda q: set(q.replace("ё", "е").split())
_BAD = _e("и а но в во на не ни у к ко с со из от до за по под над для при о об это этот эту эти эта чтобы как где когда пока же ли бы без или был было была были самого самом такой такую таких тот та ту те какой какая мой моё моего твой твоя твоё твою твоём свою своё этого уже может")
_SOFT = _e("ты он она они его её ее их им ей ему вы тебе тебя меня мне я")
_NUM = _e("два две три четыре пять шесть двадцать тридцать несколько шестьсот тысяч сто")
_GO = _e("и а но что чтобы как когда пока где которая который из на в за под для с со к от до по хотя чем если")
_ADJ = ("ый", "ий", "ой", "ую", "юю", "ая", "яя", "ое", "ее", "ые", "ие", "ого", "его", "ых", "их", "ым", "им")
_NOTADJ = _e("покой домой ой той ей ней ими всегда")


def _cut(a, b):
    """Насколько плохо резать титр между словами a и b."""
    n, m = vremya.nrm_(a), vremya.nrm_(b)
    if a[-1:] in ",;:—" or a.rstrip("»\"")[-1:] in ",;:":
        return -3.0
    p = 9.0 * (n in _BAD) + 3.0 * (n in _SOFT) + 14.0 * (n in _NUM)
    if not p and n.endswith(_ADJ) and n not in _NOTADJ and len(n) > 3:
        p = 7.0
    if m in _GO:
        p -= 2.0
    return p + 1.0


def captions(L=None, mx=19, two=34):
    """Фразы по 1–2 строки. Режутся там, где в речи и так есть стык: после знака, перед «и», «на», «под»…, не отрывая предлог и число от слова."""
    L = L or SL
    S_, cur = [], []
    for i, (w, a, b) in enumerate(L):
        cur.append(i)
        stop = w.rstrip("»\"")[-1:] in ".!?:" or w[-1:] in ".!?:"
        if stop or i + 1 == len(L) or L[i + 1][1] - b > 0.45:
            S_.append(cur)
            cur = []
    ln = lambda g: len(" ".join(L[j][0] for j in g))
    out = []
    for g in S_:  # внутри предложения — наилучшая нарезка перебором
        n = len(g)
        best = [(0.0, [])] + [(1e9, None)] * n
        for e in range(1, n + 1):
            for s in range(max(0, e - 9), e):
                k = ln(g[s:e])
                if k > two and e - s > 1:
                    continue
                c = best[s][0] + (abs(k - 23) / 7.0) ** 1.6 + 1.2
                if e < n:
                    c += _cut(L[g[e - 1]][0], L[g[e]][0])
                d = L[g[e - 1]][2] - L[g[s]][1]
                if d < 0.55 and n > e - s:
                    c += (0.55 - d) * 14
                if c < best[e][0]:
                    best[e] = (c, best[s][1] + [g[s:e]])
        out += best[n][1]
    T = []
    for n, g in enumerate(out):
        W_ = [L[j][0] for j in g]
        s = " ".join(W_)
        br = None
        if len(s) > mx and len(g) > 1:
            br = min(range(1, len(g)), key=lambda k: abs(len(" ".join(W_[:k])) - len(" ".join(W_[k:]))) + 1.4 * max(0.0, _cut(W_[k - 1], W_[k])))
        q = [(("|" if k == br else "") + w, L[j][1]) for k, (w, j) in enumerate(zip(W_, g))]
        e = L[g[-1]][2] + 0.14
        if n + 1 < len(out):
            e = min(e, L[out[n + 1][0]][1] - 0.02) if L[out[n + 1][0]][1] - L[g[-1]][2] < 0.35 else L[g[-1]][2] + 0.30
        else:
            e += 0.5
        T.append((q, e))
    return T


TITLES = captions()


def under(pl, tx):
    """Свой лист рисунков tx подклеить под лист места pl: адреса уезжают вниз. Звать до сборки сеток."""
    off = pl.TX.shape[0]
    for k, (x, y, z, w, h) in list(tx.r.items()):
        tx.r[k] = (x, y + off, z, w, h)
    q = Place.__new__(Place)
    q.__dict__.update(pl.__dict__)
    q.TX = np.concatenate([pl.TX, tx.done()])
    return q


def Q_(v, n):
    """Округлить: одинаковые позы считаются один раз."""
    return round(v * n) / n


def part(mt, k):
    """Доля пути по дуге: быстро туда, мягко назад — для удара рукой. k 0…1…0."""
    return k

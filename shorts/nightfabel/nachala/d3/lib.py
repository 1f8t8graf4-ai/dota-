"""Общие вещи трёх начал: рисунки на плоскостях, объёмные буквы, руки, деньги, бумага, время слов, кадр."""
import os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import r4
from r4 import *
from base import *  # сетки, краски и мелочи из ../podpis3d
from base import MATS, FLG

for _q in FLG:  # в прежней пробе здесь была копоть, у нас — блеск
    _q[5] = 0
import kit
import yaz

View = r4.View
BLACK = lambda: kit.face("new/Montserrat[wght].ttf", 900)
BOLD = lambda: kit.face("new/Montserrat[wght].ttf", 800)
TALL = lambda: kit.face("Oswald[wght].ttf", 700)
WIDE = lambda: kit.face("new/Unbounded[wght].ttf", 900)
MANR = lambda w=800: kit.face("new/Manrope[wght].ttf", w)


def mat2(lt, md, sh, ln, hi, bk, hard=1, emit=0, line=0.85, hiw=0.8, tex=0, cut=0, glow=0.0, ref=0.0):
    """ref — блеск 0…1; 2…3 — стекло с комнатой за ним."""
    i = mat(lt, md, sh, ln, hi, bk, hard, emit, line, hiw, tex)
    FLG[i][5], FLG[i][6], FLG[i][7] = ref, cut, glow
    return i


def lum(c, glow=0.0, line=0, tex=0, cut=0):
    """Светится само."""
    return mat2(c, c, c, cmix(c, "000000", 0.6), "ffffff", "ffffff", emit=1, line=line, hiw=0, tex=tex, cut=cut, glow=glow)


def one(c, k=1.0, hard=1, line=0.85, hiw=0.8, tex=0, cut=0, ink="0a1030"):
    """Шесть тонов из одного цвета: свет теплее, тень холоднее."""
    return mat2(cmix(c, "fff2d8", 0.34 * k), c, cmix(c, "1c2460", 0.62), cmix(cmix(c, "000000", 0.72), ink, 0.5), cmix(c, "ffffff", 0.78), cmix(c, "7fa0ff", 0.35), hard, 0, line, hiw, tex, cut)


def lab(c, s, x, y, h, f=None, p=None, al=0.5, gap=0.0):
    """Надпись: h — высота прописной буквы, y — её середина."""
    f = f or BOLD()
    k = abs(kit.font(f, 100).getMetrics().fCapHeight) / 100
    h, s = h * yaz.W(s, f), yaz.T(s)
    c.save()
    c.translate(x, y + h / 2)
    c.scale(0.01, 0.01)
    text(c, s, 0, 0, h / k * 100, f, _scaled(p), al, gap)
    c.restore()


def _scaled(p):
    p = p or pt("ffffff")
    if p.getStyle() != skia.Paint.kFill_Style:
        p = skia.Paint(p)
        p.setStrokeWidth(p.getStrokeWidth() * 100)
    return p


def lwid(s, h, f=None):
    """Ширина надписи с высотой прописной h."""
    q = kit.font(f or BOLD(), 100)
    h, s = h * yaz.W(s, f or BOLD()), yaz.T(s)
    return q.measureText(s) * h / abs(q.getMetrics().fCapHeight)


# ------------------------------------------------------------ рисунки
class Tex:
    """Лист, на который складываются рисунки вещей."""

    def __init__(s, W_=4096, H_=4096):
        s.a = np.zeros((H_, W_, 4), "u1")
        s.sf = skia.Surface(s.a, colorType=skia.kRGBA_8888_ColorType)
        s.x = s.y = s.h = 0
        s.r = {}

    def add(s, name, w, h, fn, k=1.0, bg=None):
        """fn(c) рисует в своих единицах 0..w, 0..h; k — точек на единицу."""
        pw, ph = int(math.ceil(w * k)) + 8, int(math.ceil(h * k)) + 8
        if s.x + pw > s.a.shape[1]:
            s.x, s.y, s.h = 0, s.y + s.h, 0
        assert s.y + ph <= s.a.shape[0] and pw <= s.a.shape[1], ("лист полон", name, s.y + ph, pw)
        c = s.sf.getCanvas()
        c.save()
        c.clipRect(skia.Rect.MakeXYWH(s.x, s.y, pw, ph))
        c.translate(s.x + 4, s.y + 4)
        c.scale(k, k)
        if bg:
            c.drawRect(skia.Rect.MakeLTRB(-9 / k, -9 / k, w + 9 / k, h + 9 / k), pt(bg))
        fn(c)
        c.restore()
        s.r[name] = (s.x + 4, s.y + 4, k, w, h)
        s.x += pw
        s.h = max(s.h, ph)
        return s

    def uv(s, name, *P):
        x, y, k, _, _ = s.r[name]
        return [(x + u * k, y + v * k) for u, v in P]

    def full(s, name):
        _, _, _, w, h = s.r[name]
        return s.uv(name, (0, h), (w, h), (w, 0), (0, 0))

    def done(s):
        s.sf.flushAndSubmit()
        a = s.a
        a[a[..., 3] < 6] = 0
        return a


def quad(g, o, x, y, w, h, m, uv=None, M=None):
    """Прямоугольник: левый нижний угол o, вправо x, вверх y."""
    o, x, y = (np.asarray(q, "f8") for q in (o, x, y))
    return g.face([o, o + x * w, o + x * w + y * h, o + y * h], m, uv, M)


def tiles(g, o, x, y, w, h, m, nx, ny, M=None):
    """Большая плоскость мелкими плитками."""
    o, x, y = (np.asarray(q, "f8") for q in (o, x, y))
    i, j = np.meshgrid(np.arange(nx + 1), np.arange(ny + 1))
    V = o + x * (i.ravel() * w / nx)[:, None] + y * (j.ravel() * h / ny)[:, None]
    a = (np.arange(ny)[:, None] * (nx + 1) + np.arange(nx)).ravel()
    T = np.concatenate([np.stack([a, a + 1, a + nx + 2], 1), np.stack([a, a + nx + 2, a + nx + 1], 1)])
    return g.add(V, T, m, np.cross(x, y), None, M)


# ------------------------------------------------------------ объёмные буквы
def flat(path, n=7):
    """Контуры пути ломаными."""
    C_, cur = [], []
    for v, p in path:
        q = [np.array([a.x(), a.y()]) for a in p]
        if v == skia.Path.kMove_Verb:
            if len(cur) > 2:
                C_.append(np.array(cur))
            cur = [q[0]]
        elif v == skia.Path.kLine_Verb:
            cur.append(q[1])
        elif v == skia.Path.kQuad_Verb:
            for t in np.linspace(0, 1, n + 1)[1:]:
                cur.append(q[0] * (1 - t) ** 2 + q[1] * 2 * t * (1 - t) + q[2] * t * t)
        elif v == skia.Path.kCubic_Verb:
            for t in np.linspace(0, 1, n + 2)[1:]:
                cur.append(q[0] * (1 - t) ** 3 + q[1] * 3 * t * (1 - t) ** 2 + q[2] * 3 * t * t * (1 - t) + q[3] * t**3)
    if len(cur) > 2:
        C_.append(np.array(cur))
    out_ = []
    for c in C_:
        d = np.linalg.norm(c - np.roll(c, 1, 0), axis=1)
        c = c[d > 1e-4]
        if len(c) > 2:
            out_.append(c)
    return out_


def traps(C_):
    """Заливка контуров с дырками: полосы трапеций между соседними высотами."""
    E = []
    for c in C_:
        for a, b in zip(c, np.roll(c, -1, 0)):
            if abs(a[1] - b[1]) > 1e-7:
                E.append((*a, *b) if a[1] < b[1] else (*b, *a))
    E = np.array(E)
    ys = np.unique(np.round(np.concatenate([c[:, 1] for c in C_]), 5))
    Q = []
    for y0, y1 in zip(ys, ys[1:]):
        if y1 - y0 < 1e-5:
            continue
        m = (y0 + y1) / 2
        e = E[(E[:, 1] < m) & (E[:, 3] > m)]
        f = lambda y: e[:, 0] + (e[:, 2] - e[:, 0]) * (y - e[:, 1]) / (e[:, 3] - e[:, 1])
        o = np.argsort(f(m))
        a, b = f(y0)[o], f(y1)[o]
        for i in range(0, len(o) - 1, 2):
            Q.append([(a[i], y0), (a[i + 1], y0), (b[i + 1], y1), (b[i], y1)])
    return np.array(Q)


def text3(s, face, size, depth, m, side=None, track=0.0, M=None, g=None, mid=True):
    """Буквы стоят в плоскости xz, лицом в −y, глубина уходит в +y. size — высота прописной буквы."""
    g = g or Geo()
    dz = 0.0
    if yaz.T(s) != s:  # с разрядкой: у перевода букв бывает больше
        a, t = yaz.T(s), skia.Font(face, 100)
        w = lambda q: t.measureText(q) + track * 100 * max(0, len(q) - 1)
        h = size * min(1.0, w(s) * (1.0 if len(s) > 3 else 1.25) * yaz.TESNO.get(s, 1.0) / w(a))
        dz, size, s = (size - h) / 2, h, a  # ужатая надпись остаётся посередине строки
    fn = skia.Font(face, 100)
    cap = abs(fn.getMetrics().fCapHeight)
    k = size / cap
    G_ = fn.textToGlyphs(s)
    W_ = fn.getWidths(G_)
    x, L = 0.0, []
    for gl, w in zip(G_, W_):
        p = fn.getPath(gl)
        if p and not p.isEmpty():
            q = skia.Simplify(p) or p
            c = flat(q)
            if c:
                L.append((x, c))
        x += w + track * 100
    tot = x - track * 100
    x0 = -tot / 2 if mid else 0
    side = m if side is None else side
    for x, C_ in L:
        C_ = [np.stack([(c[:, 0] + x + x0) * k, -c[:, 1] * k + dz], 1) for c in C_]
        Q = traps(C_)
        n = len(Q)
        for y, sg in ((0.0, -1.0), (depth, 1.0)):
            V = np.stack([Q[..., 0].ravel(), np.full(4 * n, y), Q[..., 1].ravel()], 1)
            i = np.arange(n) * 4
            g.add(V, np.concatenate([np.stack([i, i + 1, i + 2], 1), np.stack([i, i + 2, i + 3], 1)]), m if sg < 0 else side, (0, sg, 0), None, M)
        for c in C_:
            d = np.roll(c, -1, 0) - c
            nn = np.stack([d[:, 1], -d[:, 0]], 1)
            nn /= np.maximum(np.linalg.norm(nn, axis=1, keepdims=True), 1e-9)
            pn, nx = np.roll(nn, 1, 0), np.roll(nn, -1, 0)  # на дугах нормаль плавная
            a = np.where((np.sum(pn * nn, 1) > 0.8)[:, None], pn + nn, nn)
            b = np.where((np.sum(nx * nn, 1) > 0.8)[:, None], nx + nn, nn)
            e = np.roll(c, -1, 0)
            z, o = np.zeros(len(c)), np.full(len(c), depth)
            V = np.stack([np.stack([c[:, 0], z, c[:, 1]], 1), np.stack([e[:, 0], z, e[:, 1]], 1), np.stack([e[:, 0], o, e[:, 1]], 1), np.stack([c[:, 0], o, c[:, 1]], 1)], 1).reshape(-1, 3)
            N = np.stack([np.stack([q[:, 0], z, q[:, 1]], 1) for q in (a, b, b, a)], 1).reshape(-1, 3)
            i = np.arange(len(c)) * 4
            g.add(V, np.concatenate([np.stack([i, i + 1, i + 2], 1), np.stack([i, i + 2, i + 3], 1)]), side, N, None, M)
    g.w = tot * k
    return g


# ------------------------------------------------------------ руки
SLEEVE = SUIT
_H = {}


def handgeo(pose, tool=None, L=0.66, wide=0.022, watch=False):
    """Кисть из ../podpis15m в метрах. tool — pen или stamp."""
    k = (pose, tool, L)
    if k in _H:
        return _H[k]
    import hands as Hn

    m, j, _ = Hn.base(pose)
    Hn.sleeve(m, 10, Hn.NAVY, Hn.WHITE, L=L, wide=wide)
    if tool == "pen":
        Hn.pen_mesh(m, {})
    if tool == "marker":
        Hn.marker_mesh(m, {})
    if tool == "stamp":
        Hn.stamp_mesh(m, {})
    v, n, t, g = m.done()
    G = np.select([g == 0, g < 6, g == 10, g < 20, g == 20, g < 30, g == 30, g == 31], [SKINM, NAILM, CUFF, SUIT, GOLDM, INKM, RUBM, WOODH], WOODM)
    _H[k] = dict(V=v, N=n, U=np.full((len(v), 2), -1.0), T=t.astype("i4"), G=G, O=np.ones(len(t)), j=j)
    return _H[k]


GOLDM = mat2("ffe08a", "e0a63c", "8f5a26", "54300f", "fffbe0", "ffbf5a", hard=0)
INKM = mat2("4b526b", "262a3d", "12131f", "080910", "cdd8f5", "5e6d9c", hard=0, hiw=0.9)
RUBM = mat2("7d2430", "571622", "340c18", "1d060e", "e98a88", "8a2c36")
WOODM = mat2("c9793f", "96502a", "5a2820", "35141a", "ffd49a", "c8643c", hard=0)
WOODH = mat2("c9793f", "96502a", "5a2820", "35141a", "ffd49a", "c8643c")


def pen_frame():
    """Матрица: перо в нуле, лист в плоскости xy, строка идёт вдоль +x."""
    import hands as Hn

    y, z = un([-0.60, 0.72, -0.34]), np.array([0.42, 0.02, 0.90])
    z = un(z - y * (z @ y))
    R = np.stack([np.cross(y, z), y, z])
    p = np.array(Hn.D["poses"]["pen"]["pen"]["p"])
    M = np.eye(4)
    M[:3, :3], M[:3, 3] = R, -R @ p
    return M


def stamp_frame():
    """Матрица: подошва печати в нуле, ручка вверх по z, длинная сторона вдоль x."""
    import hands as Hn

    q = Hn.D["poses"]["fist"]["rod"]
    d = un(q["d"])
    z = -d
    o = np.array(q["p"]) + d * 0.076
    y = un(np.array([0, 1, 0]) - z * z[1])
    x = np.cross(y, z)
    R = np.stack([y, -x, z])
    M = np.eye(4)
    M[:3, :3], M[:3, 3] = R, -R @ o
    return M


UPR = np.array([[-1.0, 0, 0, 0], [0, 0, 1, 0], [0, 1, 0, 0], [0, 0, 0, 1]])  # кисть стоит пальцами вверх, спереди вид вдоль +y


# ------------------------------------------------------------ время
def key(t, K):
    """Плавный ход по ключам [(время, значение)]."""
    x = [k[0] for k in K]
    v = np.array([np.atleast_1d(np.asarray(k[1], "f8")) for k in K])
    if t <= x[0]:
        return v[0]
    if t >= x[-1]:
        return v[-1]
    i = max(j for j in range(len(x)) if x[j] <= t)
    h = x[i + 1] - x[i]

    def d(j):
        if j in (0, len(x) - 1):
            return np.zeros(v.shape[1])
        a, b = (v[j] - v[j - 1]) / (x[j] - x[j - 1]), (v[j + 1] - v[j]) / (x[j + 1] - x[j])
        return np.where(a * b > 0, 2 * a * b / np.where(np.abs(a + b) > 1e-12, a + b, 1), 0)  # без перелётов

    q = (t - x[i]) / h
    return (2 * q**3 - 3 * q**2 + 1) * v[i] + (q**3 - 2 * q**2 + q) * h * d(i) + (3 * q**2 - 2 * q**3) * v[i + 1] + (q**3 - q**2) * h * d(i + 1)


key1 = lambda t, K: float(key(t, K)[0])


def shake(t, H_, k=1.0):
    """Толчок камеры: H_ = [(время, сила, длина)]."""
    s = np.zeros(3)
    for h, a, d in H_:
        if t >= h:
            n = (t - h) * 30
            s += a * exp(-n / d) * np.array([sin(n * 2.7 + h), sin(n * 3.3 + 1), cos(n * 2.9 + h)])
    return s * k


def halton(i, b):
    f, r = 1.0, 0.0
    while i:
        f /= b
        r += f * (i % b)
        i //= b
    return r


# ------------------------------------------------------------ титры
TY = 1441


class Titles:
    """[( [(слово, начало), ...], конец )]: фраза видна целиком, звучащее слово жёлтое."""

    def __init__(s, L):
        s.L, s.c = L, {}

    def lay(s, k):
        if k not in s.c:
            ws = [w for w, _ in s.L[k][0]]
            z = 98
            while True:
                fn = kit.font(kit.RUBIK(860), z)
                wd = [fn.measureText(w) for w in ws]
                gap = z * 0.27
                tot = sum(wd) + gap * (len(ws) - 1)
                if tot <= 940 or z < 40:
                    break
                z -= 2
            x, cx = W / 2 - tot / 2, []
            for w in wd:
                cx.append(x + w / 2)
                x += w + gap
            s.c[k] = fn, wd, cx
        return s.c[k]

    def draw(s, c, t):
        t += 1e-6
        k = next((i for i, (ws, e) in enumerate(s.L) if ws[0][1] - 0.02 <= t < e), None)
        if k is None:
            return
        ws = s.L[k][0]
        fn, wd, cx = s.lay(k)
        now = max(i for i, (_, a) in enumerate(ws) if a - 0.02 <= t)
        a = (0.72, 0.96, 1.05, 1.0)[min(3, int((t - ws[0][1]) * FPS + 0.02))] if ws[0][1] > 0 else 1.0
        base = abs(fn.getMetrics().fCapHeight) / 2
        c.save()
        c.translate(W / 2, TY)
        c.scale(a, a)
        c.translate(-W / 2, -TY)
        for st in ("sh", "ink", "fill"):
            for i, (w, b) in enumerate(ws):
                n = (t - b) * FPS
                z = 0 if n < 0 or i != now else (0.05, 0.10, 0.09, 0.06, 0.04)[min(4, int(n + 0.02))]
                z = 1 + (min(z, 16 / wd[i]) if len(ws) > 1 else z)
                with at(c, cx[i], TY - 10 * (z > 1.045), z):
                    p = pt("0d1220", 0.75, 24, 11) if st == "sh" else pt("0d1220", 1, 18) if st == "ink" else pt("ffd23c" if i == now else "ffffff")
                    if st != "fill":
                        p.setStyle(skia.Paint.kStrokeAndFill_Style)
                    c.drawString(w, -wd[i] / 2, base + (8 if st == "sh" else 0), fn, p)
        c.restore()


# ------------------------------------------------------------ кадр
_S = {}


def paint(t, scene, k=1.0, n=8, open_=0.42, cap=None):
    """Кадр в момент t (секунды). scene(t) -> (Place, Heap, View-аргументы, (середина, размах) тени, прожектор, over|None)."""
    W_, H_ = int(W * k), int(H * k)
    if W_ not in _S:
        _S[W_] = r4.Shot(W_, H_)
    sh = _S[W_]
    MT, FL = np.array(MATS, "f4"), np.array(FLG, "f4")
    acc, gl = np.zeros((H_, W_, 3), "u4"), np.zeros((H_, W_), "u4")
    for i in range(n):
        q = t + open_ / FPS * (i + 0.5) / n if n > 1 else t
        r = scene(q)
        pl, hp, v, sd = r[:4]
        lamp = r[4] if len(r) > 4 else None
        view = View(v[0], v[1], v[2], W_, H_, v[3] if len(v) > 3 else 0.0)
        X = hp.done()
        im = sh.go(view, X, pl, MT, FL, np.array(sd[0], "f8"), sd[1], (halton(i + 1, 2) - 0.5, halton(i + 1, 3) - 0.5), (halton(i + 1, 5) - 0.5, halton(i + 1, 7) - 0.5), lamp, hp.B, hp.K, LT=hp.LT)
        g = im[..., 3].astype("u4")
        if len(r) > 5 and r[5]:
            im = im.copy()
            im[..., 3] = 255
            sf = skia.Surface(im, colorType=skia.kBGRA_8888_ColorType)
            c = sf.getCanvas()
            c.scale(k, k)
            r[5](c, view, k)
            sf.flushAndSubmit()
        acc += im[..., :3]
        gl += g
    im = (acc + n // 2) // n
    g = gl / n / 255.0
    if g.max() > 0.01:  # свечение ламп и окон
        z = 4
        a = cv2.resize((im * g[..., None]).astype("f4"), (W_ // z, H_ // z), interpolation=cv2.INTER_AREA)
        b = cv2.GaussianBlur(a, (0, 0), 3.2 * k) * 0.42 + cv2.GaussianBlur(a, (0, 0), 14 * k) * 0.55
        b = cv2.resize(b, (W_, H_), interpolation=cv2.INTER_LINEAR)
        im = 255 - (255 - im.astype("f4")) * (1 - np.clip(b, 0, 255) / 255)
    im = np.dstack([np.clip(im, 0, 255).astype("u1"), np.full((H_, W_), 255, "u1")])
    im = np.ascontiguousarray(im)
    if cap:
        sf = skia.Surface(im, colorType=skia.kBGRA_8888_ColorType)
        c = sf.getCanvas()
        c.scale(k, k)
        cap(c, t)
        sf.flushAndSubmit()
    return im[..., :3].copy()


def inst(L):
    """Собрать одну сетку из многих: [(сетка, матрица[, краски])]."""
    h = r4.Heap()
    for q in L:
        h.add(*q)
    P, N, T, G, U = h.done()
    return dict(V=P, N=N, T=T, G=G, U=U, O=np.ones(len(T)))


def lerp(a, b, k):
    """Промежуточная сетка между двумя позами одной кисти."""
    k = cl(k)
    return dict(a, V=a["V"] * (1 - k) + b["V"] * k, N=a["N"] * (1 - k) + b["N"] * k)


def chain(names, tool=None, L=0.66):
    G = [handgeo(n, tool, L) for n in names]

    def f(x):
        x = cl(x, 0, len(G) - 1 - 1e-6)
        i = int(x)
        return lerp(G[i], G[i + 1], x - i)

    return f


def thin(g, cell):
    """Та же сетка грубее: точки в одной клетке сливаются. Для дальних повторов."""
    q = np.floor(g["V"] / cell).astype("i8")
    side = (g["N"] @ [0.62, 0.55, 0.56] > 0).astype("i8")  # тонкие вещи не склеивать насквозь
    k = np.stack([q[:, 0], q[:, 1], q[:, 2], side], 1)
    _, inv, cnt = np.unique(k, axis=0, return_inverse=True, return_counts=True)
    inv = inv.ravel()
    n = len(cnt)
    V, N = np.zeros((n, 3)), np.zeros((n, 3))
    np.add.at(V, inv, g["V"])
    np.add.at(N, inv, g["N"])
    V /= cnt[:, None]
    N /= np.maximum(np.linalg.norm(N, axis=1, keepdims=True), 1e-9)
    T = inv[g["T"]]
    ok = (T[:, 0] != T[:, 1]) & (T[:, 1] != T[:, 2]) & (T[:, 0] != T[:, 2])
    T, G = T[ok], g["G"][ok]
    _, i = np.unique(np.sort(T, 1), axis=0, return_index=True)
    return dict(V=V, N=N, U=np.full((n, 2), -1.0), T=T[i].astype("i4"), G=G[i], O=np.ones(len(i)))


def incam(E, at_, fov, x, y, d):
    """Место перед камерой: x, y в долях полукадра (−1..1), d — расстояние. Возвращает точку и оси камеры."""
    E, at_ = np.asarray(E, "f8"), np.asarray(at_, "f8")
    f = un(at_ - E)
    r = un(np.cross(f, [0, 0, 1.0]))
    u = np.cross(r, f)
    h = math.tan(math.radians(fov) / 2) * d  # угол камеры — по ширине кадра
    return E + f * d + r * x * h + u * y * h * H / W, r, u, f


def snap(t, a, b):
    """Рывок: медленно тронулся, быстро прошёл, мягко встал."""
    k = cl((t - a) / (b - a))
    return k * k * k * (k * (6 * k - 15) + 10)

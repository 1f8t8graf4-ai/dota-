"""Финал, сцена за столом: другой клуб, большой стол, Вадим через плечо Макса, от пояса. Вадим наклоняется и говорит, рот идёт по словам."""
from u01 import *
import u01, klub12 as K2
from u01 import _U, _D, _F

DUR = 5.30
ST = np.array([-0.120, -0.300])  # большой стол: ближний к Вадиму край там же, где был
RT = 0.640
LAKV = mat2("6a3830", "40201e", "180a0c", "050305", "ffc8a0", "4c2620", hard=0, hiw=0.9, line=0.22, ref=0.34)
DIV = mat2("8c2436", "5c1424", "240812", "0e0408", "ff9890", "6c1c2c", hard=0, hiw=0.30, line=0.25)
Ob.ZHIV["vadim"] = ((-0.5, -0.1, 0.3, 1.02), (0.4, 0.1, 0.0, 0.98))  # лицо ровное: брови почти на одной высоте
Ob.K10.MOUTH.setdefault("spok", (0.42, 0.10))
Ob.MAT["ty"]["volos"] = mat2("6a4c40", "3e2a26", "1a1012", "0c0709", "d8a888", "4a322c", hard=0, hiw=0.30, line=0.10)
Ob.MAT["ty"]["tkan"] = mat2("4a4c58", "2c2e38", "12131a", "08080c", "ffc8a8", "3c3e4c", hard=0, hiw=0.10, line=0.12)
BRON = mat2("a87040", "6c4024", "2c1812", "140a08", "ffe0b0", "74482c", hard=0, hiw=0.7, line=0.2)
# слова: (слово, начало, конец)
SLOVA = [("А", 0.10, 0.20), ("он", 0.24, 0.40), ("наклоняется", 0.44, 0.98), ("к", 1.00, 1.04), ("тебе", 1.06, 1.34),
         ("Я", 1.62, 1.76), ("потерял", 1.80, 2.18), ("единственного", 2.22, 2.76), ("друга", 2.80, 3.10), ("Работу", 3.32, 3.70), ("Девушку", 3.92, 4.32), ("Я", 4.50, 4.60), ("всё", 4.64, 4.82), ("потерял", 4.86, 5.20)]
RECH = 1.60  # отсюда говорит он сам
GL = dict(а=(1.00, 0.0, 0), я=(0.95, 0.1, 0), о=(0.80, -0.55, 0), ё=(0.80, -0.50, 0), у=(0.42, -0.80, 0), ю=(0.42, -0.75, 0), е=(0.62, 0.35, 0), э=(0.66, 0.25, 0), и=(0.34, 0.60, 0), ы=(0.38, 0.40, 0))
GUB = "бпм"  # на них губы сходятся


def rot_(t):
    """Рот в момент t: (насколько открыт, шире или уже, говорит ли)."""
    if t < RECH - 0.1:
        return 0.0, 0.0
    o = f = 0.0
    for w, a, b in SLOVA:
        if b < RECH or not a - 0.08 < t < b + 0.10:
            continue
        w = w.lower()
        n = len(w)
        for i, ch in enumerate(w):
            c = a + (b - a) * (i + 0.5) / n
            if ch in GL:
                k = exp(-(((t - c) / 0.062) ** 2))
                if GL[ch][0] * k > o:
                    o = GL[ch][0] * k
                f += GL[ch][1] * k
        for i, ch in enumerate(w):
            if ch in GUB:
                c = a + (b - a) * (i + 0.5) / n
                o *= 1 - 0.92 * exp(-(((t - c) / 0.030) ** 2))
    return o, cl(f, -1, 1)


_d0 = Obem.detali


def _detali(s_):
    """Макушка Вадима круглая: всё, что выше лба, опущено и скруглено, рисунок волос едет вместе с формой."""
    if s_.who != "vadim" or hasattr(s_, "_mak"):
        return _d0(s_)
    D = [list(q) for q in _d0(s_)]
    Hi = np.linalg.inv(s_.H)
    for q in D[:2]:
        P = q[0] @ Hi[:3, :3].T + Hi[:3, 3]
        h = np.maximum(0.0, -58 - P[:, 1])  # высота над лбом
        P[:, 1] = np.where(h > 0, -58 - 46 * np.tanh(h / 52), P[:, 1])
        q[0] = P @ s_.H[:3, :3].T + s_.H[:3, 3]
    s_._d, s_._mak = [tuple(q) for q in D], 1
    return s_._d


Obem.detali = _detali


def init():
    if "готово2" in _U:
        return
    u01.init()
    K2.init()
    g = Geo()
    g.lathe([(0, ZT - 0.040), (RT - 0.006, ZT - 0.040), (RT, ZT - 0.034), (RT, ZT - 0.006), (RT - 0.006, ZT), (0, ZT)], LAKV, T_(ST[0], ST[1], 0), 128, 50)
    g.lathe([(RT + 0.0005, ZT - 0.031), (RT + 0.004, ZT - 0.027), (RT + 0.004, ZT - 0.012), (RT + 0.0005, ZT - 0.008)], K2.LAT, T_(ST[0], ST[1], 0), 128, 60)
    g.lathe([(0.34, FL), (0.34, FL + 0.02), (0.06, FL + 0.05), (0.045, ZT - 0.04)], K2.LAT, T_(ST[0], ST[1], 0), 48, 60)
    _U["стол"] = g.done()
    g = Geo()  # угловой диван со стёжкой, перила с латунью
    g.box((0, -0.5, FL - 0.05), (9, 5.0, 0.10), K2.POLV)
    rbox(g, (0.0, 0.76, FL + 0.21), (3.4, 0.70, 0.42), 0.06, DIV, n=4)
    for i in range(-9, 10):
        rbox(g, (0.185 * i + 0.05, 1.10, FL + 0.62), (0.183, 0.18, 0.66), 0.070, DIV, n=5)
    Y = 1.62
    g.box((0, Y, 5.24), (9, 0.060, 0.030), BRON, ch=0.01)
    for x in np.arange(-4.4, 4.5, 0.22):
        g.tube([(x, Y, FL), (x, Y, 5.22)], 0.009, BRON, 8)
    _F["зал"] = g.done()
    g = Geo()  # лампа на столе: латунная ножка, красный абажур
    g.lathe([(0, 0), (0.052, 0), (0.054, 0.006), (0.016, 0.014), (0.007, 0.030), (0.007, 0.150), (0, 0.150)], K2.LAT, None, 40, 60)
    g.lathe([(0.070, 0.112), (0.046, 0.196), (0.044, 0.196), (0.068, 0.112)], lum("ff7a4a", 0.80), None, 48, 60)
    g.lathe([(0.0705, 0.110), (0.0720, 0.113), (0.0705, 0.116)], K2.LAT, None, 48, 60), g.lathe([(0.0455, 0.194), (0.0470, 0.197), (0.0455, 0.200)], K2.LAT, None, 48, 60)
    _U["лампа"] = g.done()
    _U["готово2"] = 1


LP = np.array([-0.430, 0.060])
MX2 = np.array([0.318, -0.830])
MF2 = un(np.array([0.030 - MX2[0], 0.535 - MX2[1], 0.0]))


def maks(t):
    na = io_(t, 0.45, 1.35)
    nk = np.array([MX2[0] + 0.010 * na, MX2[1] - 0.018 * na, 5.372 + 0.0035 * sin(2.1 * t + 1.2)])  # он наклоняется, ты чуть отодвигаешься
    m = Obem("ty", nk, dict(look=0, lookY=0, open=0.4, mouth="line", tag=0), fwd=MF2, lean=8 - 4 * na, roll=-1.0, yaw=2 + 2 * na, nod=5 - 2 * na, tilt=-1.5 - 2 * na)
    W1, lk = np.array([-0.030, -0.490, ZT + 0.040]), (0.10, -0.90, -0.70)
    ku = un(np.array([-0.88, 0.45, -0.05]))
    for i in range(2):
        a = m._ruka(1, W1, [("lezh", 1.0)], ku, un(np.array([0.0, 0.05, 1.0])), None, lk, 0.95, (0.0595, 0.0530, 0.0430))
        ku = un(un((a["W"] - a["E"]) * [1, 1, 0.0]) + [0, 0, -0.06])
    m.ruka(1, W1, [("lezh", 1.0)], ku, un(np.array([0.0, 0.05, 1.0])), None, lk)
    m.ruka(-1, (0.420, -0.500, ZT + 0.040), [("lezh", 1.0)], un(np.array([-0.60, 0.78, -0.06])), un(np.array([0.0, 0.05, 1.0])), ZT, (0.80, -0.45, -0.55))
    return m


def vadim(t):
    na = io_(t, 0.40, 1.40)  # наклон к тебе
    o, f = rot_(t)
    mrg = gorb(t, 0.30, 0.46) + gorb(t, 3.14, 3.30) + gorb(t, 4.36, 4.50)
    vzd = 0.0035 * sin(2.3 * t)
    ak = lambda a, b, c: io_(t, a, b) * (1 - io_(t, b, c))  # упор на слове
    kiv = ak(2.20, 2.36, 2.75) + 0.8 * ak(3.30, 3.42, 3.70) + 0.8 * ak(3.90, 4.02, 4.32) + ak(4.62, 4.74, 5.10)
    nk = np.array([0.060 + 0.022 * na, 0.535 - 0.075 * na, 5.366 - 0.014 * na + vzd])
    P = dict(look=0.20 + 0.05 * na, lookY=0.06, open=0.45 * (1 - 0.94 * min(1, mrg)), mouth="spok", talk=1.35 * o, bi=0.02 - 0.10 * kiv, bo=0.02, by=-0.03 - 0.14 * kiv, tag=0)
    m = Obem("vadim", nk, P, lean=7 + 7 * na, roll=0.4, yaw=5 + 3 * na, nod=1.0 - 3.5 * na + 3.2 * kiv + 1.4 * o, tilt=0.8 * sin(1.1 * t) + 1.2 * ak(3.30, 3.60, 4.40), L=(-0.45, -0.62, 0.64))
    fk, b, W = hvat()
    D = kacha(t) @ T_(-SG[0], -SG[1], -ZT)
    fk, b, W = D[:3, :3] @ fk, D[:3, :3] @ b, (D @ np.r_[W, 1])[:3]
    m.ruka(-1, W, [("стакан2", 1.0)], fk, b, None, (-0.42, 0.95, -0.55))
    W1 = (0.150 + 0.01 * na, 0.105 - 0.02 * na, ZT + 0.037)  # предплечье лежит вдоль края стола
    ku, lk = un(np.array([-0.90, -0.42, -0.05])), (0.95, -0.05, -0.60)
    for i in range(2):
        a = m._ruka(1, W1, [("lezh", 1.0)], ku, un(np.array([0.0, -0.05, 1.0])), ZT, lk, 0.95, (0.0595, 0.0530, 0.0430))
        pr = un((a["W"] - a["E"]) * [1, 1, 0.0])
        ku = un(0.90 * pr + 0.10 * np.array([-0.90, -0.42, 0.0]) + [0, 0, -0.06])
    m.ruka(1, W1, [("lezh", 1.0)], ku, un(np.array([0.0, -0.05, 1.0])), ZT, lk)
    return m


def kam(t):
    k = io_(t, 0.2, DUR + 0.4)
    return np.array([0.130 - 0.020 * k, -1.900 + 0.10 * k, 5.800 - 0.02 * k]), np.array([0.110, 0.450, 5.018 + 0.010 * k]), 18.8 - 0.5 * k, 0.0


def s(t):
    init()
    v = kam(t)
    tq = math.floor(t * 30 + 1e-6) / 30
    m = odin(("у2", tq), lambda: vadim(tq))
    pl = Ob.holst(_D["пл"])
    pl.L = np.array([-0.45, -0.62, 0.64])
    Ob.holst_kadr(("у2", tq), m)
    Zh.vkl((Ob.MAT["vadim"]["kozha"],), [(*q[:4], 0.45 * q[4]) for q in Zh.pyatna(m)[:6]], (Ob.MAT["vadim"]["kist"],))
    Mvod = np.array([LP[0], LP[1], ZT + 0.16])

    def lampy(X):
        X.light(tuple(Mvod), "ffb070", 0.95, 0.60), X.light((0.95, 0.30, 5.75), "ff6a58", 1.5, 0.26), X.light((-0.80, 0.70, 5.80), "5c9cff", 1.3, 0.60), X.light((0.05, -0.95, 5.60), "ffe8d8", 1.7, 0.80)
        return X

    m2 = odin(("у2м", tq), lambda: maks(tq))
    sp = odin(("у2сп", tq), lambda: spina(m2))

    def maks_v(X):
        for V_, N_, u_, T__, G_ in sp:
            X.add(dict(V=V_, N=N_, U=u_, T=T__, G=G_))
        return X

    lam = T_(LP[0], LP[1], ZT)
    X = Kucha()
    X.add(_U["стол"]).add(_F["зал"]).add(_U["лампа"], lam)
    m.v_scenu(X)
    lampy(X)
    Z = Kucha()
    m.v_scenu(Z)
    lampy(Z)
    Z.add(_F["зал"]).add(_U["лампа"], lam)
    Z = zerkalo(Z)
    w = cam(v)
    ob = [tuple(q) for q in krug(w, T_(ST[0], ST[1], ZT), RT - 0.008, 0.0, 120)[0]]
    kino.look(vin=0.30, con=0.16, sat=1.06, bloom=0.14)
    c_ = ((0, 0.2, 5.1), 1.15)
    A = Kucha()
    for V_, N_, u_, T__, G_ in m.detali()[-3 * len(m.arms) :]:
        A.add(dict(V=V_, N=N_, U=u_, T=T__, G=G_))
    A.add(_U["лампа"], lam)
    lampy(A)
    M = kacha(tq)
    H_ = Heap()
    K2.zal(H_, t, v[0])
    dal = Far((K2._R["pl"], H_, v, ((0, 14, 2), 16.0)), soft=9.0, dim=0.82, over=(lambda f: lambda c: f(c))(K2.luchi(v, t)))
    Y = lampy(maks_v(Kucha()))
    return [dal, Near((pl, X, v, c_), line=0.006, key=131), StolR((pl, Z, v, ((0, 0.2, 4.8), 1.15)), ob, 0.34, (pl, A, v, c_), line=0, key=132),
            Stakan(v, M, tq, (pl, pered(m, M[:3, 3], w.E), v, c_), naklon(tq), line=0, key=133), Bliz((pl, Y, v, c_), 3.2, line=0.006, key=134)]


s.build = init
SHOTS = [(s, 0.0, None)]
TITLES = []
top = lambda c, t: None

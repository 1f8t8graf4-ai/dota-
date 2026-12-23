"""К4–К7: три секунды → недели и паутина → отдел штампует не глядя → ноги на папке → башня «29»."""
from baza import *
import n1, otdel, stol, veschi
import kab, river, towers
import mixkit as K_
import night
import r02

T4 = r02.OUT
SLAM = at("три секунды") - 0.03
_s = at("секунды. А")
TIC = [(T4, "03"), (_s + 0.10, "02"), (_s + 0.27, "01"), (_s + 0.44, "00")]
ON = at("А в банке") - 0.02
WEEK = [(a, f"0{i + 1}") for i, a in enumerate(np.linspace(at("несколько") - 0.18, at("недель") + 0.20, 4))]
T5 = at("и целый") - 0.02
CM5 = T_(0.15, 6.2, 3.62) @ R_("z", -3) @ S_(1.28)
FM5 = T_(0.0, -3.0, 0) @ R_("z", -4)
LMP = T_(-6.7, 10.2, 0) @ R_("z", -24)
WEBM = lum("e8f0ff", 0.10)
SPID = mat2("4a4468", "2a2642", "100e20", "05050c", "b0a8e0", "6a62a0", hard=0, hiw=0.9, line=0.5)
EYEW = lum("ffffff", 0.2)
_D = {}

# ------------------------------------------------------------ паутина
WEBS = [  # середина, куда тянутся нити, сколько колец
    ((2.9, 1.7, 2.35), [(5.25, 5.0, 6.1), (0.6, 4.7, 6.55), (-2.4, 4.7, 0.8), (-2.2, 2.05, 0.64), (4.05, 1.75, 0.64), (7.3, 0.4, 0.03), (8.2, 4.2, 0.03), (5.35, 4.9, 2.4)], 9),
    ((-3.3, -0.6, 1.25), [(-4.95, 5.1, 2.6), (-3.6, 2.2, 0.64), (-0.6, 0.3, 0.68), (-1.4, -3.6, 0.68), (-4.4, -4.9, 0.64), (-7.6, -3.2, 0.03), (-8.2, 1.8, 0.03)], 7),
    ((3.4, -4.4, 1.15), [(3.7, 0.2, 0.68), (0.6, -2.7, 0.70), (0.4, -6.0, 0.68), (3.2, -8.1, 0.64), (6.8, -7.4, 0.03), (7.4, -3.0, 0.03)], 7),
]


def web(i, u):
    """Паутина, выросшая на долю u: сначала спицы, потом кольца от середины."""
    n = int(round(cl(u) * 40))
    if n == 0:
        return None
    if ("w", i, n) not in _D:
        u = n / 40
        c, A, R_n = WEBS[i]
        c, A = np.array(c), [np.array(a) for a in A]
        g = Geo()
        q = rnd(i + 4)

        def on(j, f):  # точка на спице: спица чуть провисает
            p = c + (A[j] - c) * f
            return p - np.array([0, 0, 0.25 * sin(pi * f)])

        for j in range(len(A)):
            k = cl(u / 0.34 * 1.3 - 0.3 * (j % 3) / 2)
            if k > 0.02:
                g.tube([on(j, f * k) for f in np.linspace(0, 1, 7)], 0.021, WEBM, 5)
        m = len(A)
        tot = R_n * m
        done = cl((u - 0.24) / 0.76) * tot
        for r in range(R_n):
            f = ((r + 1) / (R_n + 0.8)) ** 0.92
            for j in range(m):
                k = cl(done - (r * m + j))
                if k <= 0.02:
                    continue
                a, b = on(j, f * (1 + 0.03 * sin(r * 7 + j * 3))), on((j + 1) % m, f * (1 + 0.03 * sin(r * 7 + (j + 1) % m * 3)))
                P = []
                for s in np.linspace(0, k, 5):  # провис к середине
                    p = a + (b - a) * s
                    P.append(p + (c - p) * 0.15 * sin(pi * s))
                g.tube(P, 0.014, WEBM, 4)
        _D["w", i, n] = g.done()
    return _D["w", i, n]


def spider(t):
    """Паук: брюшко, голова, восемь лап; висит на нити головой вниз."""
    g = Geo()
    g.lathe([(0.0, 0.62), (0.20, 0.58), (0.36, 0.40), (0.42, 0.14), (0.34, -0.12), (0.16, -0.26), (0, -0.28)], SPID, None, 18, 60)
    g.lathe([(0.0, -0.20), (0.17, -0.27), (0.24, -0.44), (0.17, -0.62), (0, -0.68)], SPID, None, 16, 60)
    for s in (-1, 1):
        g.lathe([(0.052, 0), (0.04, 0.035), (0, 0.05)], EYEW, T_(s * 0.10, -0.19, -0.54) @ R_("x", 78), 10)
        for i in range(4):
            a = rad_(-52 + 36 * i) + 0.10 * sin(t * 9 + i * 1.7 + s)
            x, z = cos(a), sin(a)
            g.tube([(s * 0.14, -0.05, -0.42), (s * (0.14 + 0.58 * x), -0.34, -0.42 + 0.46 * z + 0.20), (s * (0.14 + 0.92 * x), -0.10, -0.42 + 1.0 * z - 0.05)], 0.040, SPID, 6)
    return g.done()


def sun5(t):
    """Дни за окном: сколько света, сколько заката, угол солнца. Четыре дня — четыре недели."""
    a0, a1 = WEEK[0][0] - 0.24, WEEK[-1][0] + 0.10
    if not a0 < t < a1:
        return 0.0, 0.0, 0.0
    f = (t - a0) / (a1 - a0) * 4 % 1.0
    a = f * pi
    return 0.66 * sin(a) ** 0.6, 0.7 * max(0.0, 1 - min(f, 1 - f) / 0.22), a


def clock_():
    if "clk" not in _D:
        d = stol.init(None, veschi.extra)
        _D["clk"] = d, {"tablo": veschi.tablo(d["tx"]), "п_дело": veschi.folder5(d["tx"], "дело", 0.62, True, 1)}
    return _D["clk"]


def s4(t):
    d, q = clock_()
    X = Heap()
    lit = t >= ON and not ON + 0.06 < t < ON + 0.10
    u, dusk, a_ = sun5(t)
    X.add(d["window"]).add(d["city1" if u > 0.42 else "city0"])
    if u > 0.05:
        X.add(d["disc"], T_(-15 * cos(a_), 28.5, 3.0 + 15 * sin(a_)) @ S_(2.1), None if dusk < 0.3 else {stol.SUN: stol.SUNR})
    X.add(d["lamp"], LMP)
    if lit:
        X.add(d["bulb"], LMP).add(d["glow"], LMP)
        k = 1 - 0.7 * u
        X.light((-6.2, 8.8, 4.6), "ffd68c", 46.0, 1.25 * k, (0.40, -0.74, -0.56), 0.0)
        X.light((-6.2, 9.0, 4.6), "ffdca8", 9.0, 0.6 * k)
        X.light((0.5, -5.0, 11.0), "ffe6bc", 21.0, 0.62 * k)
    s = next((v for a, v in reversed(TIC) if t >= a), "03")
    wk = next((v for a, v in reversed(WEEK) if t >= a), "00")
    hot = any(0 <= t - a < 0.10 for a, _ in TIC[1:] + WEEK)
    M = CM5
    if t < SLAM:  # летит из темноты на зрителя и бьёт об стол
        w = cl((t - T4) / (SLAM - T4))
        M = T_(0.15 - 1.4 * (1 - w), 6.2 + 4.0 * (1 - w), 3.62 + 11.5 * (1 - w ** 2.0)) @ R_("z", -3 + 20 * (1 - w)) @ R_("x", -34 * (1 - w)) @ R_("y", 22 * (1 - w)) @ S_(1.28)
    else:
        v = t - SLAM
        M = T_(0, 0, 0.75 * abs(sin(v * 13.0)) * exp(-v * 8.5)) @ CM5 @ R_("y", 3.2 * sin(v * 26) * exp(-v * 8))
    veschi.show(X, q["tablo"], M, s if t < ON else wk, "СЕКУНДЫ" if t < ON else "НЕДЕЛИ", hot, any(0 <= t - a < 0.16 for a, _ in TIC + [(SLAM, "")] + WEEK))
    p = (M @ np.array([0, -1.6, 0.0, 1]))[:3]
    X.light((p[0], p[1] - 1.0, p[2] + 0.3), "ff4a34", 13.0, (2.1 if hot else 1.35) if not lit else 0.22 * (1 - 0.7 * u))
    if SLAM <= t < SLAM + 0.75:
        n1.sparks(X, (0.15, 4.6, 0.1), t - SLAM, 5.4, 170, 3)
    if t > ON - 0.4:
        X.add(q["п_дело"], FM5)
        a0, a1 = WEEK[0][0] - 0.30, T5 - 0.02
        for i in range(3):
            g = web(i, (t - a0 - 0.10 * i) / (a1 - a0 - 0.22))
            if g is not None:
                X.add(g)
        if t > a0:  # паук спускается на нити и повисает над папкой
            k = 1 - (1 - cl((t - a0) / (a1 - a0) * 1.15)) ** 2.0
            x, y, z = -1.2 + 0.10 * sin(t * 3.1), -2.6, mix(11.0, 3.2, k) + 0.10 * sin(t * 6)
            g = Geo()
            g.tube([(x, y, z + 0.6), (x * 0.9, y, z + 9)], 0.018, WEBM, 5)
            X.add(g.done()).add(spider(t), T_(x, y, z) @ R_("z", 14 * sin(t * 2.6)))
    k = snap(t, ON - 0.16, ON + 0.36)
    j = io_(t, WEEK[0][0] - 0.3, WEEK[-1][0] + 0.2)
    e0 = np.array([0.25, -5.9, 2.5]) + np.array([0.0, 1.35, 0.30]) * io_(t, SLAM, ON)
    E = vlerp(tuple(e0), (0.05, -13.6, 9.2), k) + np.array([0.5 * j, -0.2 * j, 0.9 * j])
    a = vlerp((0.15, 6.2, 2.95), (0.05, -1.7, 1.1), k) + np.array([0, 0.1 * j, 0.1 * j])
    sh = shake(t, [(SLAM, 0.30, 4.6)] + [(a_1, 0.05, 6.0) for a_1, _ in TIC[1:]]) * (1 - k) + shake(t, [(a_1, 0.06, 4.0) for a_1, _ in WEEK]) * k
    dark = 0.16 if t < ON else (0.35 if not lit else 1.16 - 0.10 * u)
    L = (-0.5, 0.62, 0.62) if u <= 0.02 else (-0.75 * cos(a_), 0.62, 0.34 + 0.40 * sin(a_))
    return stol.mood(u, dark, dusk, L), X, (E + sh, a + sh * 0.7, mix(48, 50, k), 0.0), ((0, 1.5, 0), 17.0), None


# ------------------------------------------------------------ кредитный отдел: один длинный стол
T6 = at("Но тебе не до") - 0.03
YS = (7.3, 5.5, 3.7, 1.9)  # кто бьёт печатью: слева, справа, слева, справа
HITS = [at("целый") + 0.06, at("кредитный отдел") + 0.02, at("кредитный отдел") + 0.30, at("отдел. Но") + 0.06]
TOPM = mat2("e8b07c", "c08050", "5a3040", "26121e", "ffe0b0", "d8925c", hard=0, hiw=0.5, line=0.7)
LEGM = mat2("7a88b8", "4c5a90", "1c264e", "0a1030", "c8d6ff", "5a6cac", hard=0, hiw=0.6)
LAPM = mat2("aab6d8", "7484b0", "303c68", "10183a", "eef4ff", "8a9ccc", hard=0, hiw=0.8)
LAPG = lum("bfe0ff", 0.5)
MUG = mat2("ffb84a", "ee8a2e", "8c3c34", "3a1420", "ffe8a8", "e08040", hard=0, hiw=0.7)
PHONEM = mat2("3a4468", "20284a", "0c1022", "05060e", "a8b8f0", "4a5a90", hard=0, hiw=0.9)
FS = 0.062
SEAT = [  # кто где сидит: имя, сторона, место вдоль стола, чем занят
    ("n1", -1, 7.3, "телефон", 0), ("n4", 1, 7.4, "ноут", None), ("n2", 1, 5.5, "зевает", 1), ("n6", -1, 5.6, "ноут", None),
    ("n5", -1, 3.7, "смартфон", 2), ("n9", 1, 3.8, "ноут", None), ("n3", 1, 1.9, "кофе", 3), ("n8", -1, 2.0, "ноут", None),
    ("n9", -1, 9.1, "ноут", None), ("n8", 1, 9.2, "ноут", None), ("n4", -1, 10.9, "ноут", None), ("n1", 1, 11.0, "ноут", None),
]


def hall_():
    if "hall" in _D:
        return _D
    d = otdel.init()
    tx = Tex(4096, 3400)
    tx.add("cov_дело", 24.6, 31, veschi.cover("дело", "КРЕДИТНОЕ ДЕЛО", "посёлок, три участка"), 50)
    tx.add("stick5", 12, 12, veschi.sticker5, 70)
    tx.add("appr", 16, 5, veschi.approved, 90)
    M = {k: kto(k, 0) for k in {q[0] for q in SEAT}}
    for m in M.values():
        m.look["tk"] = 3.0
        m.tex(tx)
    _D["pl5"] = under(d["pl"], tx)
    _D["pl5"].tn = np.array([1.06, 1.02, 1.0])
    _D["tx5"], _D["folk"] = tx, M
    s = _D["sign5"] = d["sign"]
    g = Geo()
    g.face([(0, 0, -50), (0.001, 0, -50), (0, 0, -50.001)], stol.RUB)
    _D["none"] = g.done()
    _D["folder"] = veschi.folder5(tx, "дело", 0.62, True, 1)
    g = Geo()
    w, h = 16 * CM, 5 * CM
    g.face([(-w / 2, -h / 2, 0), (w / 2, -h / 2, 0), (w / 2, h / 2, 0), (-w / 2, h / 2, 0)], veschi.APPR, tx.full("appr"))
    _D["appr"] = g.done()
    g = Geo()  # стол
    g.box((0, 6.6, 0.735), (1.26, 12.6, 0.05), TOPM, ch=0.012)
    for y in (0.6, 4.4, 8.4, 12.4):
        for s_ in (-1, 1):
            g.box((s_ * 0.52, y, 0.36), (0.06, 0.06, 0.71), LEGM)
        g.box((0, y, 0.68), (1.06, 0.05, 0.06), LEGM)
    _D["table"] = g.done()
    g = Geo()  # ноутбук: экран к сидящему (+y от него)
    g.box((0, 0, 0.010), (0.34, 0.23, 0.018), LAPM, ch=0.005)
    T = T_(0, 0.115, 0.018) @ R_("x", -18)
    g.box((0, 0.004, 0.115), (0.34, 0.010, 0.23), LAPM, T, ch=0.004)
    quad(g, (-0.158, -0.0025, 0.014), (1, 0, 0), (0, 0, 1), 0.316, 0.205, LAPG, None, T)
    _D["lap"] = g.done()
    g = Geo()
    g.lathe([(0, 0), (0.036, 0), (0.041, 0.10), (0.037, 0.10), (0.034, 0.02)], MUG, None, 20)
    g.tube([(0.040, 0, 0.078), (0.066, 0, 0.070), (0.066, 0, 0.034), (0.038, 0, 0.024)], 0.0065, MUG, 8)
    _D["mug"] = g.done()
    g = Geo()
    g.box((0, 0, 0), (0.074, 0.009, 0.152), PHONEM, ch=0.004)
    g.face([(-0.033, -0.0052, -0.069), (0.033, -0.0052, -0.069), (0.033, -0.0052, 0.069), (-0.033, -0.0052, 0.069)], LAPG)
    _D["phone"] = g.done()
    g = Geo()  # печать в руке: подошва внизу, ручка вверх
    w, h = 0.23, 0.085
    g.box((0, 0, 0.008), (w, h, 0.016), mat2("2f9a62", "1c6c44", "0c3428", "061814", "a0f0c0", "2c8a58"), ch=0.004)
    g.box((0, 0, 0.034), (w * 1.03, h * 1.06, 0.040), stol.WOODH, ch=0.010)
    g.lathe([(0.026, 0.052), (0.016, 0.066), (0.014, 0.10), (0.018, 0.150), (0.024, 0.185), (0.018, 0.205), (0, 0.212)], stol.WOODH, None, 20)
    _D["st"] = g.done()
    _D["hall"] = d
    return _D


def folder_y(t):
    """Где папка вдоль стола: доехала — удар — поехала дальше."""
    K = [(T5 - 0.05, 9.6)]
    for h, y in zip(HITS, YS):
        K += [(h - 0.07, y - 0.06), (h + 0.05, y - 0.10)]
    K += [(T6 - 0.10, 0.62), (T6 + 0.05, 0.05)]
    return key1(t, K)


APP5 = [(-0.55, 2.9, 6), (0.75, -0.2, -9), (-0.75, -2.7, 5), (0.35, 1.2, -14)]  # куда на обложке ложатся оттиски


def s5(t):
    D = hall_()
    d, tx = D["hall"], D["tx5"]
    X = Heap()
    X.add(d["hall"]).add(D["table"])
    a, b = D["sign5"]
    k = 0.60
    w = (a["w"] + b["w"] + 0.5) * k
    X.add(a, T_(-w / 2 + a["w"] * k / 2, 11.6, 2.62) @ S_(k)).add(b, T_(w / 2 - b["w"] * k / 2, 11.6, 2.62) @ S_(k))
    fy = folder_y(t)
    n = [h for h in HITS if t >= h]
    # папка
    j = sum(exp(-(t - h) * 14) * cos((t - h) * 40) for h in n)
    fly = in_(t, T6 - 0.12, T6 + 0.05, 1.5)
    F_ = T_(0.0, fy, 0.762 + 0.012 * max(0, j) + 0.42 * fly) @ R_("x", 34 * fly) @ R_("z", 3.5 * sin(fy * 1.9) + 1.5 * j) @ S_(FS)
    X.add(D["folder"], F_)
    for h, (x, y, z) in zip(n, APP5):
        q = 1 + 0.35 * (1 - cl((t - h) / 0.09)) ** 2
        X.add(D["appr"], F_ @ T_(x, y, 0.70 + 0.012 * h % 0.01) @ R_("z", z) @ S_(1.16 * q))
    # люди
    for nm, s, y, do, i in SEAT:
        m = D["folk"][nm]
        M = T_(s * 0.99, y, 0) @ R_("z", 90 if s > 0 else -90)
        X.add(d["chair"], M @ T_(0, 0.74, 0))
        u = Q_(t * 1.1 + y, 6)
        away, near = ("L", "R") if s < 0 else ("R", "L")  # дальняя от зрителя рука и ближняя
        if i is None:  # печатает, не поднимая глаз
            f = Q_(sin(t * 23 + y * 3), 2) * 0.008
            p = seated(m, lean=10, head=(3 * sin(u), 16, 0), L=dict(w=(-0.09, 0.40, 0.80 + f), el=(-1, -0.6, -0.3), hand="relax", dir_=(0.2, 1, -0.12), palm=(0, 0, -1)), R=dict(w=(0.09, 0.40, 0.80 - f), el=(1, -0.6, -0.3), hand="relax", dir_=(-0.2, 1, -0.12), palm=(0, 0, -1)))
            X.add(m.mesh(tx, p, None, (0, -14), key=("ноут", y, u, f)), M)
            X.add(D["lap"], M @ T_(0, 0.52, 0.762))
            continue
        h = HITS[i]
        up = io_(t, h - 0.42, h - 0.14) * (1 - in_(t, h - 0.075, h, 1.7)) if t < h else 0.0
        if t >= h:  # отдёргивает печать, папка едет дальше
            up = 0.55 * io_(t, h + 0.05, h + 0.22)
        up = Q_(up, 24)
        gone = Q_(io_(t, h + 0.10, h + 0.34), 12)
        sg = SIDE[near]
        # точка удара в осях человека
        px, py = sg * (0.03 + 0.10 * gone), 0.80 - 0.20 * gone
        z = 0.905 + 0.40 * up
        A = {near: dict(w=(px, py - 0.085, z + 0.035), el=(sg * 1.0, -0.4, 0.25 + 0.5 * up), hand="fist", dir_=(-sg * 0.25, 0.95, -0.15 + 0.35 * up), palm=(-sg, -0.15, 0.0))}
        e, gz, hd = None, (0, 0), (0, 0, 0)
        if do == "телефон":
            A[away] = dict(w=(-sg * 0.125, 0.10, 1.215), el=(-sg, 0.0, -0.8), hand="hold", dir_=(-sg * -0.1, -0.15, 1), palm=(sg, 0.1, 0))
            hd, e, gz = (sg * -30, 2, -sg * 8), dict(open=0.25 + 0.25 * Q_(sin(t * 15), 3), smile=0.4), (0, 6)
        elif do == "зевает":
            A[away] = dict(w=(-sg * 0.03, 0.26, 1.20), el=(-sg, -0.2, -0.6), hand="flat", dir_=(sg * 0.55, 0.1, 0.8), palm=(0.0, -1, 0.1))
            hd, e = (sg * 6, -14, sg * 6), dict(open=0.95, lid=0.85, browup=0.6)
        elif do == "смартфон":
            A[away] = dict(w=(-sg * 0.16, 0.36, 1.02), el=(-sg, -0.3, -0.8), hand="hold", dir_=(sg * 0.35, 0.35, 0.85), palm=(0.15 * sg, -1, 0.35))
            hd, e, gz = (sg * -12, 24, 0), dict(smile=0.75), (0, -12)
        else:  # кофе
            A[away] = dict(w=(-sg * 0.10, 0.30, 1.06), el=(-sg, -0.2, -0.6), hand="hold", dir_=(sg * 0.80, 0.45, 0.20), palm=(sg * 0.35, -0.8, 0.0))
            hd, e = (sg * 10, -9, 0), dict(lid=0.75, purse=0.5)
        p = seated(m, lean=17 - 9 * gone, head=hd, tw=sg * -6, **A)
        X.add(m.mesh(tx, p, e, gz, key=(nm, y, up, gone, e.get("open") if e else 0)), M)
        c = (tip(m, near, 2) + tip(m, near, 3) + joint(m, near, 2, 1) + joint(m, near, 3, 1)) / 4
        T = T_(c[0], c[1], c[2] - 0.125) @ R_("z", sg * 8)
        X.add(D["st"], M @ T)
        c = (tip(m, away, 2) + joint(m, away, 2, 1) + tip(m, away, 1) + joint(m, away, 3, 1)) / 4
        if do == "смартфон":
            X.add(D["phone"], M @ T_(*c) @ R_("z", sg * 14) @ R_("x", -22))
        elif do == "телефон":
            X.add(D["phone"], M @ T_(c[0] + sg * 0.012, c[1] - 0.01, c[2] + 0.02) @ R_("z", sg * 74) @ R_("x", 8))
        elif do == "кофе":
            X.add(D["mug"], M @ T_(c[0], c[1], c[2] - 0.05) @ R_("x", 14))
    u = cl((t - T5) / (T6 - T5))
    E = np.array([0.16 - 0.16 * u, -0.62 - 0.05 * u, 1.66 - 0.12 * u])
    at_ = np.array([0.0, 3.2 - 0.8 * u, 0.80 - 0.02 * u])
    X.light((0, 2.4, 2.6), "fff0d0", 5.5, 0.55)
    sh = shake(t, [(h, 0.018, 3.5) for h in HITS])
    return D["pl5"], X, (E + sh * 0.4, at_ + sh, 51, 0.0), ((0, 5.2, 0.6), 7.0), None


# ------------------------------------------------------------ ноги на папке: вид твоими глазами
LAND6 = at("тебе не до") + 0.05  # папка шлёпнулась
FEET = at("не до участков") + 0.22  # пятки легли сверху
T7 = at("Тебе двадцать девять") - 0.10
CIT = np.array([0.0, -95.0, 58.0])


def desk_():
    """Твой стол со своим листом рисунков; общий лист кабинетов после этого возвращается на место."""
    if "tx6" in _D:
        return _D
    tx = Tex(4096, 6200)
    kab.fill(tx)
    tx.add("cov_дело", 24.6, 31, veschi.cover("дело", "КРЕДИТНОЕ ДЕЛО", "посёлок, три участка"), 60)
    tx.add("stick5", 12, 12, veschi.sticker5, 80)
    tx.add("appr", 16, 5, veschi.approved, 90)
    m = kto("max", 1)
    old, tk = dict(kab._K), m.look.get("tk")
    m.look["tk"] = 1.0
    m.tex(tx)
    if tk is None:
        m.look.pop("tk")
    else:
        m.look["tk"] = tk
    sh = kto("shef")  # тот же стол позже: шеф находит на нём снег
    old_, sh.look["tk"] = sh.look.get("tk"), 4.0
    sh.tex(tx)
    if old_ is None:
        sh.look.pop("tk")
    else:
        sh.look["tk"] = old_
    _D["tx6"] = tx
    kab._K.clear()
    kab._K["tx"], kab._K["a"] = tx, tx.done()
    sk, skp = kab.desk.plainsky("18264e", "31508c")
    _D["pl6"] = Place(kab._K["a"], np.full((8, 8, 3), 40, "u1"), (-5, 5, 1.0), sk, skp, L=tuple(unit((-0.42, -0.42, 0.80))), fog=(58, 88, 168, 80.0, 390.0, 0.38, 60.0))
    _D["mine"] = kab.mine()
    _D["bl"] = kab.blinds((1.0, 1.0, 1.0))
    kab._K.clear()
    kab._K.update(old)
    _D["folder6"] = veschi.folder5(tx, "дело", 0.62, True, 1)
    g = Geo()
    w, h = 16 * CM, 5 * CM
    g.face([(-w / 2, -h / 2, 0), (w / 2, -h / 2, 0), (w / 2, h / 2, 0), (-w / 2, h / 2, 0)], veschi.APPR, tx.full("appr"))
    _D["appr6"] = g.done()
    return _D


def cityfar(v, soft=2.5, lit=True):
    k = river.place()
    X = Heap()
    X.add(k["low"]).add(river.kreml(True)).add(river.bridge(True)).add(river.boat(), T_(-46, 74, 0))
    return Far((k["pl"], X, v, ((0, 110, 20), 210.0)), soft=soft, grade=kab.wave(2701 if lit else 0))


def s6(t):
    D = desk_()
    X = Heap()
    O = T_(*CIT)
    X.add(D["mine"], O).add(D["bl"], O)
    n = t - LAND6
    q = cl((t - T6 + 0.06) / (LAND6 - T6 + 0.06))
    f = 1 - q ** 1.7
    b = 0.018 * abs(sin(n * 19)) * exp(-n * 9) if n > 0 else 0.0
    nf = t - FEET
    b2 = 0.010 * exp(-nf * 12) * cos(nf * 40) if nf > 0 else 0.0
    F_ = O @ T_(0.02 + 0.10 * f, -1.63 - 0.30 * f, 0.764 + 0.62 * f + b + b2) @ R_("z", 2 + 30 * f) @ R_("x", 40 * f) @ S_(0.046)
    X.add(D["folder6"], F_)
    for i, (x, y, z) in enumerate(APP5):
        X.add(D["appr6"], F_ @ T_(x, y, 0.70 + 0.004 * i) @ R_("z", z) @ S_(1.16))
    # ноги: сидишь откинувшись, пятки на папке, одна на другой
    k = back(t, FEET - 0.40, FEET, 0.9) if t < FEET else 1.0
    k2 = back(t, FEET - 0.30, FEET + 0.12, 0.9) if t < FEET + 0.12 else 1.0
    if t > FEET - 0.40:
        m = kto("max", 1)
        hip = m.sk.h[BONES["upperleg01.L"]][2] - m.low
        p = Poza(m, (0.02, -2.50, 0.60 - hip), 0.0, -30)
        w = 4 * sin(max(0, nf - 0.12) * 11) * exp(-max(0, nf - 0.12) * 1.5) if nf > 0 else 0.0
        lo = np.array([0.0, -2.05, 0.10])
        for s, a, z, tw in (("L", k, 0.960, 6), ("R", k2, 1.050, 14)):
            sg = SIDE[s]
            tg = np.array([0.03 + sg * 0.015, -1.62 - (0.02 if s == "R" else 0), z + b2])
            c = lo + [sg * 0.12, 0, 0]
            h = c * (1 - a) + tg * a + np.array([0, -0.10, 0.34]) * sin(pi * cl(a)) * (a < 1)
            p.leg(s, h, knee=(sg * 0.18, 0.15, 1.0), turn=tw + (w if s == "R" else 0), pitch=-62 + (6 * sin(t * 7) if nf > 0.25 and s == "R" else 0))
        g = m.mesh(D["tx6"], p)
        g = m.only(g, lambda P, n_: (P[:, 2] < 0.835) & (np.abs(P[:, 0]) < 0.30), "ноги")
        X.add(g, O)
    X.light(CIT + [0.72, -1.60, 1.12], "ffe0a0", 1.7, 1.1)
    X.light(CIT + [0.0, -2.2, 2.6], "ffd8a8", 3.4, 0.55)
    X.light(CIT + [-1.0, -1.3, 1.1], "8fc0ff", 1.6, 0.45)
    z = cl((t - T7 + 0.42) / 0.42) ** 2.2  # взгляд уходит в окно
    u = cl((t - T6) / (T7 - T6))
    d = io_(t, FEET - 0.52, FEET - 0.10)
    E = CIT + np.array([0.0, -2.56, 1.42]) * (1 - z) + np.array([0.0, -0.30, 1.60]) * z
    a = CIT + (np.array([0.02, -1.62, 0.80]) * (1 - d) + np.array([0.02, -1.30, 1.10]) * d) * (1 - z) + np.array([0.0, 2.0, 1.75]) * z
    sh = shake(t, [(LAND6, 0.012, 4.0), (FEET, 0.010, 4.0)])
    v = (E + sh, a + sh, 58, 0.0)
    return [cityfar(v, 3.0), Near((D["pl6"], X, v, (tuple(CIT + [0, -1.6, 0.9]), 2.0)), line=0.012, key=61)]


# ------------------------------------------------------------ башня: 29 и полмиллиона
T8 = at("а шеф уходит") - 0.04
P29, P500, PGOD = at("двадцать девять") + 0.02, at("полмиллиона") + 0.05, at("евро в год") + 0.30
Calm = n1.Calm


def s7(t):
    B = towers
    B.Geo = Calm
    X = Heap()
    d = K_.town(X)
    B.tower(X, d["tx"], K_.pop(t, P29, 0.32), K_.pop(t, P29 + 0.16, 0.32), K_.pop(t, P500, 0.36), K_.pop(t, PGOD, 0.3))
    night.flow(X, t, seed=9, n=24, eye=(0, -400))
    KE = [(T7 - 0.05, (B.BX + 1.2, B.BY - 3.2, 92.0)), (T7 + 0.20, (B.BX + 0.4, B.BY - 13, 88.0)), (P29 + 0.30, (B.BX - 3, B.BY - 34, 76.0)), (P500 - 0.10, (B.BX - 6, B.BY - 43, 69.0)), (P500 + 0.45, (B.BX - 9, B.BY - 56, 64.0)), (T8, (B.BX - 13, B.BY - 66, 57.0))]
    KA = [(T7 - 0.05, (B.BX + 1.2, B.BY, 91.6)), (T7 + 0.20, (B.BX + 0.4, B.BY, 87.0)), (P29 + 0.30, (B.BX, B.BY, 72.0)), (P500 - 0.10, (B.BX, B.BY, 73.5)), (P500 + 0.45, (B.BX, B.BY, 81.0)), (T8, (B.BX, B.BY, 86.0))]
    E, a = key(t, KE), key(t, KA)
    v = (E - key(t - 0.04, KE)) / 0.04

    def over(c, view, z):
        K_.rain(c, view, z, t, v=tuple(v), n=420, seed=1, near=1.2)

    return d["pl"], X, (E, a, 60, key1(t, [(T7, 0), (P500, 3), (T8, 2)])), ((B.BX, B.BY, 80), 120.0), None, over


s4.build = clock_
s5.build = hall_
s6.build = lambda: (desk_(), river.place())
SHOTS = [(s4, T4, None), (s5, T5, ("рывок", 0, -40, 0.10)), (s6, T6, None), (s7, T7, ("нырок", 0.12))]
DUR = T8

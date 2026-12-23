"""К27–К31: снег на твоём столе → окно без ручки → та самая подпись → три креста → полигон → кресло и шеф."""
from listy import *
from listy import _K
import r01, r02, r03, r04, r08, rooms
import n1, zem, land, river, kab

T27 = r08.T27
T27b = at("шеф находит") - 0.06
SNOW = at("столе снег") + 0.36  # слово «снег»
T27c = at("Хотя окна") - 0.03
T28 = at("Но уволит") - 0.10
SLAP = at("уволит") + 0.16
TAP = (at("ту самую подпись") + 0.10, at("ту самую подпись") + 0.62)
T28b = at("Помнишь, какой") - 0.05
QM = (at("какой участок") + 0.02, at("участок ты") + 0.06, at("вычеркнул") + 0.02)
CRS = (at("Вычёркивай") + 0.14, at("Вычёркивай") + 0.52, at("три: под") + 0.10)
T29 = at("под ними") - 0.05
LITE = (at("полигон") - 0.18, at("полигон") + 0.06, at("полигон") + 0.30)
T30 = at("Шеф всё знал") - 0.06
CIT = r03.CIT


# ------------------------------------------------------------ пока ты смешишь детей
JBAL = [mat2("ff6a58", "ea2c3a", "8c1436", "4a0a20", "ffe0d4", "ff7a60", hard=0, hiw=1.0, line=0.8), mat2("ffe27a", "f6b52c", "9c5a2c", "3a1c18", "fffbe0", "ffc860", hard=0, hiw=1.0, line=0.8), mat2("7ab4ff", "3a7cf0", "1c3c90", "0a1438", "e8f4ff", "5a9cf0", hard=0, hiw=1.0, line=0.8)]


def jball(i):
    if ("jb", i) not in _K:
        g = Geo()
        a = np.linspace(-pi / 2, pi / 2, 19)
        g.lathe([(0.036 * max(0.0, cos(q)), 0.036 * sin(q)) for q in a], JBAL[i], None, 36, 80)
        g.lathe([(0.0365 * cos(q), 0.0365 * sin(q)) for q in np.linspace(-0.16, 0.16, 5)], r08.SHW, None, 36, 80)
        _K["jb", i] = g.done()
    return _K["jb", i]


def s27a(t):
    """Жонглируешь тремя мячами: Лёша и двое ребят заливаются."""
    tx = atlas()
    X = Heap()
    u = cl((t - T27) / (T27b - T27))
    E = np.array([0.02 + 0.01 * sin(t * 2.3), mix(-1.50, -1.36, u), 1.40])
    v = (E, np.array([0.0, 0.30, 1.12]), 53, 1.5 * sin(t * 1.7))
    j = (t - T27) * 3.1
    s, c = sin(2 * pi * j), abs(sin(pi * j))
    m = kto("lesha")
    M = T_(0, r08.HIPY + r08.BEDY, 0) @ R_("z", 180)
    p = r08.bedpose(m, -10 + 6 * s, sp=(3 * s, 0))
    p.look(own(M, E), 0.8, roll=5 * s)
    cp = 0.5 + 0.5 * cos(2 * pi * j)
    for q in "LR":
        sg = SIDE[q]
        p.arm(q, (sg * (0.035 + 0.11 * cp), 0.30, p.at("spine01")[2] - 0.04), el=(sg, -0.5, -0.5), hand="flat", dir_=(-sg * 0.25, 0.75, 0.65), palm=(-sg, 0, 0))
    e = dict(open=Q_(0.22 + 0.16 * c, 8), smile=0.85, squint=0.12, browup=0.45)
    g = m.only(m.mesh(tx, p, e), lambda P, n_: P[:, 2] > m.sk.h[BONES["upperleg01.L"]][2] - 0.13, "верх")
    X.add(g, M)
    X.add(r08.bed8(), T_(0, r08.BEDY, 0)).add(r08.bear8(), T_(0.33, 0.30, 0.60) @ R_("z", 158) @ R_("x", 8)).add(r08.drip8(), T_(-0.80, 0.70, 0))
    for k, (w, sx) in enumerate((("kid2", -1), ("kid3", 1))):
        q = kto(w, 0)
        a, b = sin(2 * pi * (j + 0.37 + 0.3 * k)), 0.5 + 0.5 * cos(2 * pi * (j + 0.21 * k))
        Mk = T_(sx * 0.66, 0.02 - 0.05 * k, 0.03 * max(0.0, a) * (k == 0)) @ R_("z", 180 + sx * 14)
        H = q.sk.h[BONES["head"]][2] - q.low
        if k == 0:  # хлопает и подпрыгивает
            A = {z: dict(w=(SIDE[z] * (0.03 + 0.12 * b), 0.27, H - 0.10), el=(SIDE[z], -0.4, -0.5), hand="flat", dir_=(-SIDE[z] * 0.2, 0.6, 0.8), palm=(-SIDE[z], 0, 0)) for z in "LR"}
            pk = stand(q, L=A["L"], R=A["R"], spine=(2 + 4 * a, 3 * a, 0), head=(0, -8 + 5 * a, 5 * a), gap=0.03)
        else:  # держится за живот
            A = {z: dict(w=(SIDE[z] * 0.05, 0.150, H - 0.34 + 0.03 * (z == "L")), el=(SIDE[z], -0.4, 0), hand="flat", dir_=(-SIDE[z], 0.15, 0.05), palm=(0, -1, 0)) for z in "LR"}
            pk = stand(q, L=A["L"], R=A["R"], spine=(13 + 7 * a, 4, 0), head=(0, -14 + 8 * a, -6), gap=0.03)
        X.add(q.mesh(tx, pk, dict(open=Q_(0.22 + 0.16 * abs(a), 8), smile=0.85, squint=0.15, browup=0.4)), Mk)
    r08.flags8(X, t)
    A = r08.eyeM(v)
    for i in range(3):  # мячи по дуге перед самым лицом
        w = (t * 1.05 + i / 3) % 1.0
        sg = 1 if int(t * 1.05 + i / 3) % 2 else -1
        x, z = sg * mix(-0.165, 0.165, w), -0.34 + 0.50 * 4 * w * (1 - w)
        X.add(jball(i), A @ T_(x, 0.62 + 0.02 * i, z) @ R_("y", 300 * t + 90 * i) @ R_("x", 40 * i))
    X.light((0.75, -0.35, 1.75), "ffd08a", 1.8, 0.40), X.light((-1.0, -0.3, 1.9), "8fbcff", 1.7, 0.55), X.light((0.1, 0.95, 1.9), "ffe8c0", 1.0, 0.40)
    return [r08.wardfar(v), Near((r08.plW(), X, v, ((0, 0.0, 1.0), 1.7)), line=0.009, key=101), r08.mynose(v, r08.plW())]


# ------------------------------------------------------------ снег на столе
SNOWM = mat2("ffffff", "eaf2ff", "93acec", "3a4c94", "ffffff", "c4d8ff", hard=1, line=0.6, hiw=0.25)
GLINT = lum("ffffff", 1.0, 0)
PILE = (0.10, -1.24)


def pile(R=0.150, H=0.105, seed=4):
    """Горка снега: холмик с неровным краем и крошками вокруг."""
    k = ("pile", R, H, seed)
    if k not in _K:
        q = rnd(seed)
        g = Geo()
        nr, na = 22, 64
        a = np.linspace(0, 2 * pi, na + 1)
        ed = sum(q.uniform(0.02, 0.07) / (1 + 0.3 * i) * np.sin(a * i + q.uniform(0, 6)) for i in range(2, 8))
        ed[-1] = ed[0]
        A, S = np.meshgrid(a, np.linspace(1, 0, nr), indexing="ij")
        r = R * S * (1 + ed[:, None])
        X_, Y_ = r * np.cos(A), r * np.sin(A)
        h = H * np.clip(1 - S**1.7, 0, 1) ** 1.25
        for _ in range(9):  # бугры
            cx, cy, s = q.uniform(-0.6, 0.6) * R, q.uniform(-0.6, 0.6) * R, q.uniform(0.16, 0.30) * R
            h = h + q.uniform(0.05, 0.13) * H * np.exp(-((X_ - cx) ** 2 + (Y_ - cy) ** 2) / s**2) * np.clip(1.15 - S, 0, 1)
        P = np.stack([X_, Y_, h], -1)
        N = np.cross(np.gradient(P, axis=0), np.gradient(P, axis=1))
        N /= np.maximum(np.linalg.norm(N, axis=-1, keepdims=True), 1e-9)
        N = np.where(N[..., 2:] < 0, -N, N)
        N[:, -1] = [0, 0, 1]
        wheels.grid(g, P, N, SNOWM)
        for _ in range(34):
            t_, d = q.uniform(0, 2 * pi), R * q.uniform(1.02, 1.45)
            s = q.uniform(0.0025, 0.0075)
            g.lathe([(s, 0), (s * 0.75, s * 0.7), (0, s)], SNOWM, T_(d * cos(t_), d * sin(t_), 0), 8)
        _K[k] = g.done()
    return _K[k]


import wheels


def glints(X, t, O, n=9, R=0.13, H=0.10, s=0.013, A=None, seed=2):
    """Искры на снегу: четырёхлучевые звёздочки вспыхивают по очереди."""
    if "gli" not in _K:
        g = Geo()
        g.face([((1 if k % 2 == 0 else 0.16) * sin(k * pi / 4), 0, (1 if k % 2 == 0 else 0.16) * cos(k * pi / 4)) for k in range(8)], GLINT)
        _K["gli"] = g.done()
    q = rnd(seed)
    for i in range(n):
        a, d, ph = q.uniform(0, 2 * pi), q.uniform(0.1, 0.95), q.uniform(0, 1)
        k = max(0.0, sin(2 * pi * (t * 0.9 + ph))) ** 3
        if k > 0.05:
            P = np.asarray(O) + [R * d * cos(a), R * d * sin(a) - 0.01, H * (1 - d**1.7) + 0.012]
            X.add(_K["gli"], T_(*P) @ (R_("x", -14) if A is None else A) @ R_("y", 25 * sin(t + i)) @ S_(s * k * (1.4 if i % 3 == 0 else 0.9)))


def pl27(L, k):
    """Тот же лист стола, другой свет."""
    if ("pl27", k) not in _K:
        p = Place.__new__(Place)
        p.__dict__.update(r03.desk_()["pl6"].__dict__)
        p.L = unit(np.array(L, "f8"))
        _K["pl27", k] = p
    return _K["pl27", k]


def s27b(t):
    """Шеф поднимает с твоего стола папку, под ней горка снега; снежинки сыплются с папки."""
    D = r03.desk_()
    tx = D["tx6"]
    X = Heap()
    O = T_(*CIT)
    X.add(D["mine"], O).add(D["bl"], O)
    n = t - T27b
    k = Q_(back(t, T27b + 0.12, T27b + 0.62, 0.7), 30)
    P0 = CIT + [PILE[0], PILE[1], 0.764]
    X.add(pile(), T_(*P0) @ R_("z", 40))
    if k > 0.3:
        pass
    # папка: лежала шалашом на горке, уходит вправо вверх
    F0, F1 = np.array([PILE[0] + 0.01, PILE[1], 0.880]), np.array([0.43, -1.06, 1.12])
    f = vlerp(F0, F1, k) + np.array([0, 0, 0.05]) * sin(pi * cl(k))
    Fm = T_(*(CIT + f)) @ R_("z", mix(4, -14, k)) @ R_("y", mix(5, 52, k)) @ R_("x", mix(7, 16, k)) @ S_(0.046)
    X.add(D["folder6"], Fm)
    m = kto("shef")
    M = O @ T_(0.03, -0.62, 0) @ R_("z", 180)
    p = Poza(m)
    lk = io_(t, T27b + 0.30, T27b + 0.62) * (1 - io_(t, SNOW - 0.30, SNOW - 0.02))
    p.spine(mix(20, 17, k), 0, -5 * k)
    p.look(own(M, vlerp(P0 + [0, 0, 0.05], CIT + [0.02, -2.2, 1.36], 1 - max(lk, 1 - k))), mix(0.92, 0.66, lk), roll=3 + 3 * sin(t * 1.6))
    g_ = (Fm @ np.array([2.45, 1.2, 0.35, 1.0]))[:3]  # край папки
    grab(p, "L", own(M, g_), pt=hub_, el=(-1, -0.4, -0.2), hand="hold", dir_=own(M, g_ + np.array([-0.25, -0.12, 0.05])) - own(M, g_), palm=(0.25, 0.2, -1), reach=0.10)
    p.arm("R", own(M, CIT + [-0.24, -1.03, 0.815]), el=(1, -0.3, 0.1), hand="relax", dir_=(-0.15, 1, -0.14), palm=(0, 0, -1))
    r_ = io_(t, T27b + 0.42, T27b + 0.70)
    e = dict(browup=0.75 * r_, wide=0.30 * r_, open=0.16 * r_, purse=0.3 * (1 - r_), browL=0.5 * io_(t, SNOW, SNOW + 0.25))
    X.add(m.mesh(tx, p, {a: Q_(b, 12) for a, b in e.items()}, (0, -12 * lk)), M)
    q = rnd(9)  # снежинки с папки
    for i in range(44):
        t0 = T27b + 0.16 + 0.5 * q.random()
        w = t - t0
        a = (Fm @ np.array([q.uniform(-2.3, 2.3), q.uniform(-2.8, 2.8), -0.1, 1.0]))[:3] if w > 0 else None
        if w <= 0:
            continue
        s0 = vlerp(CIT + F0, CIT + F1, cl((t0 - T27b - 0.12) / 0.5)) + np.array([q.uniform(-0.12, 0.12), q.uniform(-0.12, 0.12), 0.0])
        z = s0[2] - 0.55 * w * (1 + 0.4 * w)
        if z > CIT[2] + 0.768:
            X.ball(SNOWM, (s0[0] + 0.02 * sin(w * 9 + i), s0[1], z), q.uniform(0.0022, 0.0048))
    X.light(CIT + [0.72, -1.55, 1.12], "ffe0a0", 1.5, 0.75)
    X.light(CIT + [0.0, -2.0, 2.6], "ffd8a8", 2.6, 0.30)
    X.light(CIT + [-1.0, -1.0, 1.4], "8fc0ff", 1.5, 0.40)
    X.light(P0 + [0.0, -0.10, 0.16], "e4eeff", 0.55, 0.55 * cl(k))
    u = cl((t - T27b) / (T27c - T27b))
    E = CIT + np.array([mix(0.00, 0.05, u), mix(-2.26, -2.08, u), mix(1.32, 1.27, u)])
    a = CIT + np.array([0.05, -1.0, mix(0.985, 0.965, u)])
    v = (E, a, 48, 0.0)
    return [r03.cityfar(v, 3.0), Near((pl27((-0.60, -0.46, 0.66), "b"), X, v, (tuple(CIT + [0, -1.1, 1.1]), 1.7)), line=0.010, key=102)]


# ------------------------------------------------------------ окна не открываются
LEDB = mat2("2a3052", "161a34", "080a18", "030408", "8c9cd8", "3a4470", hard=0, line=0.8, hiw=0.8)
LEDO = lum("ffb02a", 0.75)
LEDD = lum("4a2a10", 0.0)
CUPS = mat2("e8f0ff", "aab8e4", "5a68a4", "1c2450", "ffffff", "b0c4f8", hard=0, hiw=1.0)
BKW = mat2("38508c", "283a6c", "141d40", "080c20", "8ca8e8", "3c5494", line=0.4, hiw=0.1)
BOOKS = [F_K(q, 0.7) for q in (("ff7a6a", "d8443e", "7a1c34", "2c0a18", "ffd8c8", "c84a48"), ("ffd070", "e0a034", "80502c", "2c1a18", "fff0c0", "e0a040"), ("7ab0ff", "3c70d8", "1c3480", "0a1434", "d8e8ff", "4a80e0"), ("8ce0c0", "3ca488", "1c5054", "0a2028", "d8fff0", "4ab098"))]
DOORL = lum("ffd890", 0.30)
PUSH = (at("окна в") + 0.12, at("башне") + 0.10, at("не открываются") + 0.16)
SHRUG = at("не открываются") + 0.72

SEG = {"2": "abged", "4": "fgbc", "+": "+", "°": "°"}


def led27():
    """Уличный термометр на присосках: +24°. Лицом к +y (наружу)."""
    if "led27" in _K:
        return _K["led27"]
    g = Geo()
    g.box((0, 0, 0), (0.40, 0.030, 0.185), LEDB, ch=0.012)
    g.box((0, 0.0156, 0), (0.365, 0.001, 0.150), mat2("0c1024", "070a18", "03040c", "020208", "2c3868", "141c3c", hard=0, line=0.3))
    for s in (-1, 1):
        g.lathe([(0.020, 0), (0.024, -0.004), (0.010, -0.016), (0, -0.016)], CUPS, T_(s * 0.165, 0, 0.118) @ R_("x", 90), 18)
        g.box((s * 0.165, 0, 0.100), (0.014, 0.012, 0.036), LEDB)

    def bar(x, z, w, h):
        g.box((-x, 0.0168, z), (w, 0.0016, h), LEDO)

    bar(-0.135, 0.0, 0.050, 0.013), bar(-0.135, 0.0, 0.013, 0.050)
    for cx, ch in ((-0.052, "2"), (0.050, "4")):
        W2, H2, b = 0.030, 0.056, 0.0135
        for s_, (x, z, w, h) in dict(a=(0, H2, 2 * W2 - 0.008, b), g=(0, 0, 2 * W2 - 0.008, b), d=(0, -H2, 2 * W2 - 0.008, b), f=(-W2, H2 / 2, b, H2 - 0.010), b=(W2, H2 / 2, b, H2 - 0.010), e=(-W2, -H2 / 2, b, H2 - 0.010), c=(W2, -H2 / 2, b, H2 - 0.010)).items():
            if s_ in SEG[ch]:
                bar(cx + x, z, w, h)
    a = np.linspace(0, 2 * pi, 17)
    g.tube([(-(0.125 + 0.017 * cos(q)), 0.0172, 0.042 + 0.017 * sin(q)) for q in a], 0.0048, LEDO, 6)
    _K["led27"] = g.done()
    return _K["led27"]


def back27():
    """Дальняя стена твоего кабинета: дверь со светом, полка с папками, рама."""
    if "bk27" in _K:
        return _K["bk27"]
    g = Geo()
    Y = -3.7
    g.box((0, Y - 0.1, 2.2), (7, 0.2, 4.6), BKW)
    g.box((0, Y + 0.02, 0.10), (7, 0.05, 0.20), LEDB)
    g.box((1.75, Y + 0.02, 1.10), (1.10, 0.08, 2.24), kab.OAKS, ch=0.02), g.box((1.75, Y + 0.07, 1.08), (0.92, 0.03, 2.04), DOORL)
    for z in (0.62, 1.10, 1.58, 2.06, 2.54):  # полки
        g.box((-1.25, Y + 0.18, z), (2.6, 0.34, 0.05), kab.OAKS)
    q = rnd(3)
    for z in (0.62, 1.10, 1.58, 2.06):
        x = -2.45
        while x < -0.10:
            w, h = q.uniform(0.05, 0.10), q.uniform(0.26, 0.38)
            if q.random() < 0.86:
                g.box((x + w / 2, Y + 0.20, z + 0.03 + h / 2), (w * 0.94, 0.24, h), BOOKS[int(q.integers(4))], ch=0.004)
            x += w
    g.box((0.55, Y + 0.03, 1.75), (0.62, 0.04, 0.80), kab.BRS, ch=0.01), g.box((0.55, Y + 0.055, 1.75), (0.52, 0.02, 0.70), r08.SHW)
    for i in range(4):
        g.box((0.55, Y + 0.068, 1.95 - i * 0.11), (0.36 - 0.05 * (i % 2), 0.004, 0.030), BKW)
    _K["bk27"] = g.done()
    return _K["bk27"]


def s27c(t):
    """Снаружи: шеф давит ладонями на глухое стекло, оно не поддаётся; на градуснике +24°."""
    D = r03.desk_()
    tx = D["tx6"]
    O = T_(*CIT)
    X, B = Heap(), Heap()
    B.add(back27(), O)
    B.light(CIT + [1.7, -2.6, 1.6], "ffd890", 3.0, 0.9), B.light(CIT + [-1.2, -2.6, 2.6], "ffe0b0", 3.2, 0.8)
    X.add(D["mine"], O).add(D["bl"], O).add(pile(), O @ T_(PILE[0] - 0.28, PILE[1], 0.764))
    pu = sum(io_(t, a - 0.16, a) * (1 - io_(t, a + 0.10, a + 0.26)) for a in PUSH)
    sh_ = io_(t, SHRUG, SHRUG + 0.30)
    m = kto("shef")
    M = O @ T_(0.30, -0.50, 0)
    p = Poza(m)
    p.spine(Q_(7 + 9 * pu - 4 * sh_, 24), 0, 0)
    look_ = vlerp(CIT + [0.30, 3.0, 1.62], CIT + [-0.36, 0.06, 1.66], sh_)
    p.look(own(M, look_), 0.9, roll=mix(3 * sin(t * 13) * pu, 9, sh_))
    for q in "LR":
        sg = SIDE[q]
        w = own(M, CIT + [0.30 + sg * 0.235, -0.030, 1.40 + 0.03 * sg])
        if q == "L" and False:
            continue
        p.arm(q, w - np.array([0, 0.0, 0.085]), el=(sg * 1.0, -0.5, -0.55), hand="wide", dir_=(sg * 0.10, 0.04, 1), palm=(0, 1, 0.02))
    e = dict(teeth=0.75 * pu, squint=0.55 * pu, browdn=0.8 * pu, open=0.10 * pu, browup=0.8 * sh_, browL=0.6 * sh_, purse=0.45 * sh_, down=0.4 * sh_)
    X.add(m.mesh(tx, p, {a: Q_(b, 10) for a, b in e.items()}, (0, 0)), M)
    X.add(led27(), O @ T_(-0.17, 0.030, 1.86) @ R_("y", 1.2 * sum(spring(t, a, 40, 7) for a in PUSH if t > a)))
    X.light(CIT + [0.9, 0.9, 1.9], "a8c8ff", 1.9, 0.42), X.light(CIT + [-0.17, 0.40, 1.86], "ffb84a", 0.7, 0.45)
    X.light(CIT + [0.2, -1.3, 2.7], "ffdca8", 2.4, 0.70)
    u = cl((t - T27c) / (T28 - T27c))
    sh = shake(t, [(a, 0.010, 5.0) for a in PUSH])
    E = CIT + np.array([mix(0.06, 0.09, u), mix(1.16, 1.00, u), mix(1.44, 1.48, u)])
    v = (E + sh * 0.4, CIT + np.array([0.09, 0.0, 1.40]) + sh, 50, 0.0)

    def glass(c):  # блики на стекле
        c.save()
        d = 60 * u
        for x, w, a in ((130 - d, 120, 0.10), (300 - d, 36, 0.13), (800 - d, 190, 0.07)):
            c.drawPath(poly([(x, -40), (x + w, -40), (x + w - 560, 1960), (x - 560, 1960)]), pt("d8e8ff", a))
        c.restore()

    return [Far((pl27((0.40, 0.52, 0.75), "c"), B, v, (tuple(CIT + [0, -3, 1.5]), 4.5)), soft=5.0), Near((pl27((0.40, 0.52, 0.75), "c"), X, v, (tuple(CIT + [0, -0.8, 1.2]), 2.0)), line=0.010, key=103), glass]


# ------------------------------------------------------------ та самая подпись
SNOWP = mat2("ffffff", "eef4ff", "a4b8f0", "5a6cb0", "ffffff", "d0e0ff", hard=0, line=0.0, hiw=0.2)


def finger():
    """Рука шефа с вытянутым пальцем: кончик пальца в нуле, меры стола."""
    if "fng" not in _K:
        tx = r01.init()["tx"]
        m = kto("shef")
        p = Poza(m)
        p.spine(14, 0, 0)
        p.arm("R", w=(0.16, 0.40, 0.80), el=(0.9, -0.5, -0.4), hand="point", dir_=(-0.42, 0.72, -0.55), palm=(-0.35, -0.20, -0.85))
        g = m.only(m.mesh(tx, p), ONLY("R"), "R")
        _K["fng"] = r01.moved(g, S_(MT_) @ T_(*-tip(m, "R", 2)))
    return _K["fng"]


def s28a(t):
    """Договор шлёпается на снег, порошок разлетается; палец шефа дважды стучит по твоей подписи."""
    D = r01.init()
    X = Heap()
    X.light((-3.6, 4.6, 6.5), "ffdca8", 24.0, 0.30, (0.42, -0.50, -0.76), 0.0)
    X.light((1.0, -1.0, 10.0), "fff0d8", 22.0, 0.10)
    n = t - SLAP
    k = in_(t, SLAP - 0.24, SLAP, 2.0)
    z = 9.5 * (1 - k)
    tap = [spring(t, a, 60, 14) for a in TAP]
    j = 0.05 * sum(tap)
    M = T_(0.8 * (1 - k), -1.5 * (1 - k), z + 0.05 + max(0.0, 0.10 * spring(t, SLAP, 34, 9)) + abs(j) * 0.4) @ R_("z", mix(20, -2.5, k)) @ R_("x", 16 * (1 - k))
    for g in (D["page"], D["back"], D["ink"].geo(1.0), D["clip"]):
        X.add(g, M)
    # горка под листом расползается
    q = io_(t, SLAP - 0.02, SLAP + 0.10)
    X.add(pile(0.150, 0.105, 4), T_(0.1, -0.2, 0.0) @ R_("z", 30) @ S_(MT_) @ S_(mix(0.86, 1.22, q), mix(0.86, 1.36, q), mix(1.0, 0.030, q)))
    if n >= 0:  # облачко порошка по краям листа
        r = rnd(21)
        for i in range(150):
            a, v_, s = r.uniform(0, 2 * pi), r.uniform(2.0, 9.0), r.uniform(0.03, 0.13)
            u = 1 - exp(-n * 5.0)
            x, y = 3.4 * cos(a) + v_ * u * cos(a) * 0.55, 4.9 * sin(a) + v_ * u * sin(a) * 0.50
            h = 0.06 + r.uniform(0.3, 2.6) * 4 * cl(n / 0.75) * (1 - cl(n / 0.75))
            X.ball(SNOWP, (x, y, h), s * (1 - 0.35 * cl(n / 0.6)))
    # палец
    f0 = TAP[0]
    if t > f0 - 0.70:
        h = key1(t, [(f0 - 0.70, 7.0), (f0 - 0.20, 0.95), (f0 - 0.10, 0.95), (f0, 0.0), (f0 + 0.08, 0.0), (f0 + 0.24, 0.75), (TAP[1] - 0.12, 0.75), (TAP[1], 0.0), (TAP[1] + 9, 0.0)])
        a = np.array([*r01.cm(13.35, r01.SY + 0.10), r01.Z1 + 0.055])
        X.add(finger(), T_(a[0] + 0.55 * h, a[1] - 0.50 * h, a[2] + h * 0.62))
    a1 = np.array([*r01.LOOK, 0.0])
    S0, S1 = SLAP + 0.22, at("за ту самую") + 0.36
    K = [
        (T28, a1 + [0.25, -3.5, 7.4], a1 + [0.0, 0.0, 0.0], 44, -2.0),
        (S0, a1 + [0.18, -3.3, 7.0], a1 + [0.0, 0.0, 0.0], 44, -1.4),
        (S1, np.array([r01.SIGN[0] + 0.10, r01.SIGN[1] - 1.95, 3.9]), np.array([r01.SIGN[0] + 0.05, r01.SIGN[1] - 0.10, 0.0]), 44, 0.0),
        (T28b, np.array([r01.SIGN[0] + 0.10, r01.SIGN[1] - 1.75, 3.55]), np.array([r01.SIGN[0] + 0.05, r01.SIGN[1] - 0.10, 0.0]), 44, 0.0),
    ]
    E, a, f, ro = cam(t, K)
    sh = shake(t, [(SLAP, 0.12, 4.0), (TAP[0], 0.030, 5.0), (TAP[1], 0.040, 5.0)])
    return D["pl"], X, (np.asarray(E) + sh * 0.5, np.asarray(a) + sh, f, ro), ((0, 0, 0), 11.0), None


# ------------------------------------------------------------ какой участок ты вычеркнул
CROSSC = ((640, 330), (640, 880), (640, 1500))
STR1 = r02.UP[0] - 0.03  # дальше полосы уезжают вверх
STR0 = STR1 - 1.3


def brush(c, x, y, s, k, a=1.0, col="ff2438", seed=0):
    """Крест двумя мазками кистью; k 0…1 — сколько уже проведено."""
    q = rnd(seed)
    L_ = [((-s, -s * 0.72), (s, s * 0.72)), ((s, -s * 0.78), (-s, s * 0.70))]
    for i, (p0, p1) in enumerate(L_):
        u = cl(k * 2 - i)
        if u <= 0:
            continue
        P, Q = [], []
        d = np.subtract(p1, p0)
        nr = np.array([-d[1], d[0]]) / np.hypot(*d)
        m = 16
        for j in range(m + 1):
            v = u * j / m
            w = s * 0.155 * (0.55 + 0.45 * sin(pi * min(1, 0.12 + v)) ** 0.5) * (1 + 0.10 * q.uniform(-1, 1))
            o = np.array([x, y]) + np.array(p0) + d * v + nr * s * 0.05 * sin(v * 5 + i)
            P.append(tuple(o + nr * w)), Q.append(tuple(o - nr * w))
        path = kit.curve(P + Q[::-1], True)
        c.drawPath(path, pt("0d1220", 0.55 * a, blur=10))
        c.drawPath(path, pt("5a0a1c", a, 14))
        c.drawPath(path, pt(col, a))
        c.save()
        c.clipPath(path, doAntiAlias=True)
        o = np.array([x, y]) + np.array(p0)
        c.drawLine(*(o - nr * s * 0.07), *(o + d - nr * s * 0.07), pt("ff8a7c", 0.75 * a, s * 0.045, cap=1))
        c.restore()


def s28b(t):
    """Те же три участка, всё живое; примерочный крест прыгает: какой из трёх был твой? Потом перечёркнуты все."""
    n = t - T28b
    L_ = r02.strips(STR0 + (STR1 - STR0) * (1 - exp(-n / 1.1)))
    sh = sum(max(0.0, 1 - abs(t - a - 0.05) / 0.11) for a in CRS)

    def over(c):
        for i, y in enumerate((150, 648, 1282)):
            k = pop(t, T28b + 0.02 + 0.05 * i, 0.2, 1.8)
            n1.badge(c, i + 1, 94, y, k)
        if t < T29a:
            for i, a in enumerate(QM):
                e = QM[i + 1] if i < 2 else T29a
                if a <= t < e + 0.10:
                    o = cl((t - a) / 0.05) * (1 - cl((t - e + 0.02) / 0.10))
                    brush(c, *CROSSC[i], 165 * (1 + 0.10 * sin((t - a) * 14)), 1.0, 0.62 * o, seed=5)
                    lab(c, "?", CROSSC[i][0] + 300, CROSSC[i][1], 210 * back(t, a, a + 0.18, 1.8), BLACK(), pt("ffffff", o))
        for i, a in enumerate(CRS):
            if t > a - 0.10:
                brush(c, *CROSSC[i], 235 * (1 + 0.16 * max(0.0, 1 - (t - a) / 0.16) * (t > a)), cl((t - a + 0.10) / 0.16), seed=11 + i)
        if sh > 0:
            c.drawRect(skia.Rect.MakeWH(1080, 1920), pt("ffffff", 0.16 * sh))

    return L_ + [over]


T29a = at("Вычёркивай") - 0.05


# ------------------------------------------------------------ полигон под землёй
UP29 = 40.0  # на какой высоте стоят участки
SOILS = [mat2(*q, hiw=0.2, line=0.5) for q in (("9a6a44", "7c5238", "46303c", "22162a", "e8b888", "a86c50"), ("7a5240", "5e3e38", "36243a", "1a1024", "c89878", "885848"), ("5c4a5c", "46384e", "28203a", "120c20", "9c88a8", "685070"), ("463e5a", "342e48", "1e1a34", "0c0a1a", "8078a8", "504870"))]
STONES = [mat2(*q, hiw=0.4, line=0.6) for q in (("a89cb0", "80748e", "4a4060", "1c1630", "e0d8f0", "9084a8"), ("8a7a80", "685a66", "3a3048", "181022", "c0b0b8", "786a78"))]
CONCD = mat2("8a98b4", "66748f", "344058", "121a2c", "c8d8f0", "7a90b8", hiw=0.3, line=0.6)
CONCF = mat2("74829e", "566480", "2c374e", "101626", "b0c0dc", "6a80a4", hiw=0.3, line=0.4)
PIPEG = mat2("6ab08a", "3c7c66", "1c4046", "0a1c24", "c8ffe0", "58b088", hard=0, hiw=0.7, line=0.7)
LAMPG = [lum("20382c", 0.0), lum("c8ffb0", 0.95)]
HAZ = lum("ffffff", 0.10, tex=1)
GOOG = lum("9cff4a", 0.55)
XRED = mat2("ff5a5a", "f0253a", "8c1034", "40061c", "ffc8b8", "ff6a5a", hard=0, hiw=0.7, line=0.9)


def hazard(c):
    """Щит: жёлтый с чёрными полосами по краю."""
    w, h = 132, 40
    c.drawRect(skia.Rect.MakeWH(w, h), pt("ffce1f"))
    c.save()
    p = skia.Path()
    p.addRect(skia.Rect.MakeWH(w, h))
    p.addRect(skia.Rect.MakeXYWH(5, 5, w - 10, h - 10))
    p.setFillType(skia.PathFillType.kEvenOdd)
    c.clipPath(p)
    for i in range(-6, 26):
        c.drawPath(poly([(i * 9, 0), (i * 9 + 4.5, 0), (i * 9 + 4.5 - h, h), (i * 9 - h, h)]), pt("17131c"))
    c.restore()
    c.drawRect(skia.Rect.MakeXYWH(5, 5, w - 10, h - 10), pt("ffce1f")), c.drawRect(skia.Rect.MakeXYWH(5.6, 5.6, w - 11.2, h - 11.2), pt("17131c", 1, 0.7))
    lab(c, "ПОЛИГОН", w / 2, 13.6, 10.2, BLACK(), pt("17131c"))
    s = "ХИМИЧЕСКОГО ОРУЖИЯ"
    lab(c, s, w / 2, 27.0, 8.0 * min(1, 114 / lwid(s, 8.0, BLACK())), BLACK(), pt("17131c"))


def pol_():
    """Разрез: участки наверху, под ними слои земли и зал с бочками."""
    if "pol" in _K:
        return _K["pol"]
    d = land.init()
    tx = Tex(4096, 700)
    tx.add("haz", 132, 40, hazard, 15)
    q0 = under(d["pl"], tx)
    sun, dim = Place.__new__(Place), Place.__new__(Place)
    sun.__dict__.update(q0.__dict__), dim.__dict__.update(q0.__dict__)
    sun.fog = np.array([126, 176, 240, 90.0, 400.0, 0.4, 1.0], "f8")
    dim.fog = np.array([40, 110, 90, 60.0, 190.0, 0.55, 1.0], "f8")
    dim.L = unit(np.array((0.25, 0.55, 0.80)))
    Z, W2 = UP29, 24.0
    fr = -6.62  # лицо среза
    q = rnd(17)
    g = Geo()
    HT, HB = Z - 8.6, Z - 21.0  # потолок и пол зала
    b = [Z, Z - 2.6, Z - 5.2, Z - 7.6, HT]
    xs = np.linspace(-W2, W2, 61)
    ed = [np.zeros_like(xs)] + [0.26 * np.sin(xs * 0.7 + i) + 0.16 * np.sin(xs * 1.9 + i * 2) for i in (1, 2, 3)] + [np.zeros_like(xs)]
    for i in range(4):
        for a in range(60):
            g.face([(xs[a], fr, b[i + 1] + ed[i + 1][a]), (xs[a + 1], fr, b[i + 1] + ed[i + 1][a + 1]), (xs[a + 1], fr, b[i] + ed[i][a + 1]), (xs[a], fr, b[i] + ed[i][a])], SOILS[i])
    for _ in range(70):  # камни в срезе
        x, z, r = q.uniform(-22, 22), q.uniform(HT + 0.6, Z - 1.0), q.uniform(0.16, 0.52)
        n_ = int(q.integers(6, 9))
        a0 = q.uniform(0, 6)
        g.prism([(x + r * q.uniform(0.75, 1.15) * cos(a0 + 2 * pi * k / n_), z + r * 0.7 * q.uniform(0.75, 1.15) * sin(a0 + 2 * pi * k / n_)) for k in range(n_)][::-1], fr - 0.16, fr + 0.1, STONES[int(q.integers(2))])
    for i in range(9):  # корни
        x = q.uniform(-14, 14)
        P = [(x, fr - 0.05, Z)]
        for k in range(5):
            P.append((P[-1][0] + q.uniform(-0.5, 0.5), fr - 0.07, P[-1][2] - q.uniform(0.25, 0.55)))
        g.tube(P, 0.05, SOILS[1], 6)
    g.box((0, fr + 0.4, HT - 0.35), (2 * W2, 0.9, 0.7), CONCD, ch=0.06)  # край плиты над залом
    g.box((0, fr + 0.4, HB + 0.0), (2 * W2, 0.9, 0.8), CONCD, ch=0.06)
    g.box((0, fr + 0.2, (HB - 0.4) / 2 - 6), (2 * W2, 0.6, HB - 0.4 + 12), SOILS[3])
    for _ in range(46):
        x, z, r = q.uniform(-22, 22), q.uniform(HB - 15, HB - 1.2), q.uniform(0.2, 0.6)
        n_ = int(q.integers(6, 9))
        a0 = q.uniform(0, 6)
        g.prism([(x + r * q.uniform(0.75, 1.15) * cos(a0 + 2 * pi * k / n_), z + r * 0.7 * q.uniform(0.75, 1.15) * sin(a0 + 2 * pi * k / n_)) for k in range(n_)][::-1], fr - 0.26, fr, STONES[int(q.integers(2))])
    for i in range(7):  # яд просачивается вниз
        x = -13 + 4.4 * i + q.uniform(-1, 1)
        P = [(x, fr - 0.14, HB - 0.36)]
        for k in range(int(q.integers(4, 8))):
            P.append((P[-1][0] + q.uniform(-0.7, 0.7), fr - 0.14, P[-1][2] - q.uniform(0.6, 1.3)))
        g.tube(P, 0.10, GOOG, 8)
        g.lathe([(0, -0.30), (0.20, -0.22), (0.24, -0.05), (0.12, 0.16), (0, 0.28)], GOOG, T_(*P[-1]), 14)
    front = g.done()
    # верх: сами участки держат плиты; трава между ними
    g = Geo()
    g.box((0, 0, Z - 0.25), (2 * W2, 13.2, 0.5), SOILS[0])
    top_ = g.done()
    # зал
    g = Geo()
    Y1 = 11.0
    for i in range(8):
        for k in range(3):
            x, z = -W2 + 6 * i + 3, HB + (HT - HB) * (k + 0.5) / 3
            g.box((x, Y1 + 0.3, z), (5.94, 0.6, (HT - HB) / 3 - 0.06), CONCD if (i + k) % 2 else CONCF)
    g.box((0, 2.0, HT + 0.4), (2 * W2, 19.0, 0.8), CONCD)
    for i in range(12):
        for k in range(5):
            g.box((-W2 + 4 * i + 2, fr + 1.8 + 3.6 * k, HB - 0.2), (3.94, 3.54, 0.4), CONCF if (i + k) % 2 else CONCD)
    for x in (-13.5, 13.5):  # колонны
        for y in (-3.2, 5.0):
            g.box((x, y, (HT + HB) / 2), (1.5, 1.5, HT - HB), CONCD, ch=0.1)
    for y, z in ((-3.8, HT - 1.1), (-2.9, HT - 1.6)):  # трубы под потолком
        g.tube([(-W2, y, z), (W2, y, z)], 0.30, PIPEG, 14)
        for x in range(-20, 21, 5):
            g.lathe([(0.30, -0.14), (0.42, -0.14), (0.42, 0.14), (0.30, 0.14)], PIPEG, T_(x, y, z) @ R_("y", 90), 16)
    quad(g, (-7.4, Y1 - 0.12, HB + 6.35), (1, 0, 0), (0, 0, 1), 14.8, 14.8 * 40 / 132, HAZ, tx.full("haz"))
    g.box((0, Y1 - 0.02, HB + 6.35 + 7.4 * 40 / 132), (15.2, 0.12, 4.9), STEELD)
    hall = g.done()
    lamps = []
    for m in LAMPG:
        g = Geo()
        for x in (-9.0, 0.0, 9.0):
            for y in (-1.0, 5.5):
                g.box((x, y, HT - 0.42), (4.6, 0.7, 0.16), m)
                g.box((x, y, HT - 0.30), (4.9, 1.0, 0.16), STEELD, ch=0.05)
        lamps.append(g.done())
    ba = zem.farm()["barrel"]
    big = dict(ba, V=ba["V"] * 3.0 + [0, 0, 1.32])
    pos = []
    for r, (y, z0) in enumerate(((-4.2, 0), (-1.6, 0), (1.0, 0), (1.0, 2.62), (3.6, 0), (3.6, 2.62), (6.2, 0), (6.2, 2.62))):
        for i in range(17):
            x = -16.8 + 2.1 * i + (0.5 if r % 2 else 0.0)
            if r == 0 and i in (5, 8, 11):
                continue
            pos.append((x + q.uniform(-0.10, 0.10), y + q.uniform(-0.12, 0.12), HB + z0, q.uniform(-13, 13)))
    g = Geo()  # лужа
    for x, y, r in ((0.6, -4.9, 1.9), (-6.6, -5.0, 1.3), (7.2, -4.7, 1.5)):
        g.face([(x + r * (1 + 0.13 * sin(5 * a)) * cos(a), y + 0.40 * r * (1 + 0.10 * cos(3 * a)) * sin(a), HB + 0.03) for a in np.linspace(0, 2 * pi, 40, endpoint=False)], GOOG)
    goo = g.done()
    g = Geo()  # крест в объёме
    for s in (-1, 1):
        g.box((0, 0, 0), (8.6, 0.95, 1.35), XRED, R_("y", 38 * s) @ T_(0, 0.10 * s, 0), ch=0.12)
    X_ = g.done()
    _K["pol"] = dict(sun=sun, dim=dim, front=front, top=top_, hall=hall, lamps=lamps, big=big, pos=pos, goo=goo, x=X_, HT=HT, HB=HB)
    return _K["pol"]


STEELD = mat2("56628a", "38426a", "181e3c", "080b1a", "a8b8e8", "4c5c98", hard=0, line=0.6, hiw=0.8)


def s29(t):
    """Участки с крестами, камера уходит вниз сквозь землю: под всеми тремя один зал с бочками; лампы щёлкают, щит «полигон»."""
    d = pol_()
    HT, HB = d["HT"], d["HB"]
    X, B = Heap(), Heap()
    land.land(X, t)
    X.V = [v_ + [0, 0, UP29] for v_ in X.V]
    X.add(d["top"]).add(d["front"])
    for i in range(3):
        k = 0.10 * spring(t, T29 - 0.25 + 0.08 * i, 26, 6) if t > T29 - 0.25 else 0
        X.add(d["x"], T_(land.PX[i], -6.9, UP29 + 5.0) @ R_("y", 4 * (i - 1)) @ S_(1 + k))
    on = [io_(t, a, a + 0.05) * (1 - 0.65 * max(0.0, 1 - abs(t - a - 0.10) / 0.045)) for a in LITE]
    B.add(d["hall"]).add(d["goo"])
    for x, y, z, a in d["pos"]:
        B.add(d["big"], T_(x, y, z) @ R_("z", a))
    B.add(d["lamps"][1 if on[0] > 0.5 else 0])
    f = 0.25 + 0.75 * max(on)
    for i, x in enumerate((0.0, -10.0, 10.0)):
        B.light((x, -1.5, HT - 2.5), "d8ffc0", 13.0, 0.95 * on[i])
        B.light((x + 1.0, -4.6, HB + 0.8), "8cff4a", 7.0, 0.85 * (0.45 + 0.55 * on[i]) * (1 + 0.10 * sin(t * 7 + i)))
    B.light((0, 7.5, HT - 4.0), "ffe89a", 9.0, 0.95 * on[0])
    # камера
    D0, D1 = T29 + 0.16, at("полигон") + 0.10
    Z1_, Z2 = at("химического") + 0.05, at("оружия") + 0.10
    u = io_(t, D0, D1)
    z = io_(t, Z1_, Z2)
    E = np.array([mix(1.5, 0.0, u), mix(-44.0, -34.0, u) + 16.5 * z, mix(UP29 + 9.0, HB + 6.6, u) + 0.4 * z])
    a = np.array([0.0, 2.0, mix(UP29 + 2.6, HB + 4.9, u) + 0.4 * z])
    sh = shake(t, [(D1 - 0.02, 0.35, 5.0)] + [(q_, 0.10, 6.0) for q_ in LITE])
    v = (E + sh * 0.3, a + sh, 46, 0.0)
    c_ = (0, 0, mix(UP29 + 2, HB + 6, u))
    return [Far((d["dim"], B, v, ((0, 2, HB + 6), 26.0)), soft=0.0), Near((d["sun"], X, v, (c_, 24.0)), line=0.05, key=104)]


# ------------------------------------------------------------ шеф в кресле
TURN30 = (T30 + 0.02, at("всё знал") + 0.28)
PUSH30 = (at("не собирался") + 0.10, at("не собирался") + 0.52)
T30b = at("Что ж ты") - 0.16
T31 = at("Неправда, ты") - 0.05
ZOOM = (at("На его") + 0.02, at("его кресло") + 0.14)
TH0 = (0.10, -2.12)
T32 = at("Кресла не будет") - 0.05


def signed(c):
    """Тот же договор с твоей подписью, лист 21 × 29,7."""
    r01.page(c)
    P = [(8.6 + a, r01.SY - 0.10 - b) for a, b in r01.SIG]
    c.drawPath(kit.curve(P), pt("26399c", 1, 0.105, cap=1))


V5.EXTRA5.append(lambda tx: tx.add("signed", 21, 29.7, signed, 24))


def plate30(c):
    c.drawRect(skia.Rect.MakeWH(46, 11), pt(sh=lin(0, 0, 0, 11, [C("ffe6a0"), C("e0a848"), C("b87830")], [0, 0.5, 1])))
    c.drawRect(skia.Rect.MakeXYWH(0.9, 0.9, 44.2, 9.2), pt("6a3c1c", 0.8, 0.28))
    s_ = "ПРЕДСЕДАТЕЛЬ"
    lab(c, s_, 23, 5.7, 6.2 * min(1, 40 / lwid(s_, 6.2, BLACK())), BLACK(), pt("4a2614"))


V5.EXTRA5.append(lambda tx: tx.add("plate30", 46, 11, plate30, 16))
PLT30 = mat2("ffffff", "f2e2d0", "a07860", "3a1c18", "ffffff", "ffd0a0", tex=1, hiw=0.2, line=0.7)


def nameplate():
    """Табличка на столе шефа: призма, лицом к −y."""
    if "npl" not in _K:
        g = Geo()
        w, h = 0.46, 0.11
        quad(g, (-w / 2, -0.030, 0.004), (1, 0, 0), unit((0, 0.24, 0.97)), w, h, PLT30, atlas().full("plate30"))
        g.prism([(-0.028, 0.0), (0.045, 0.0), (0.004, 0.112)], -w / 2 - 0.004, w / 2 + 0.004, V5.BRS, R_("z", 90))
        _K["npl"] = g.done()
    return _K["npl"]
PAPS = mat2("ffffff", "f4f0ea", "a49cc0", "4a4468", "ffffff", "f6e6d8", tex=1, hiw=0, line=0.6)


def doc30():
    """Лист договора: середина в нуле, лицом к −y."""
    if "doc30" not in _K:
        g = Geo()
        w, h = 0.21, 0.297
        quad(g, (-w / 2, -0.0008, -h / 2), (1, 0, 0), (0, 0, 1), w, h, PAPS, atlas().full("signed"))
        g.face([(-w / 2, 0.0008, -h / 2), (-w / 2, 0.0008, h / 2), (w / 2, 0.0008, h / 2), (w / 2, 0.0008, -h / 2)], SHW9)
        _K["doc30"] = g.done()
    return _K["doc30"]


SHW9 = mat2("f8f4ee", "e6e0da", "9890b4", "4a4468", "ffffff", "f0e0d0", hiw=0, line=0.6)


def lit30(N_, k=1.0):
    N_.light(L7(-0.51, -3.24, 1.03), "ffe6b0", 0.95, 0.55 * k), N_.light(L7(0.1, -3.4, 2.6), "ffd6a4", 2.3, 0.42 * k, (0, 0.1, -1), 0.60)
    N_.light(L7(1.5, -1.3, 2.2), "7fa4ff", 2.4, 0.60 * k), N_.light(L7(-1.5, -1.6, 2.0), "ffb080", 1.9, 0.35 * k)


def sitboss(m, C, L=None, R=None, lean=-4, head=None, look=None, roll=0, side=0, z=0.53):
    p = seated(m, z=z, foot=0.44, lean=lean, spread=0.07, y=0.02, L=L, R=R, side=side)
    if look is not None:
        p.look(own(C, look), 0.92, roll=roll)
    return p


ARMR = lambda q, dy=0.0, up=0.0: dict(w=(SIDE[q] * 0.355, 0.10 + dy, 0.735 + up), el=(SIDE[q], -0.8, 0.0), hand="relax", dir_=(-SIDE[q] * 0.06, 1, -0.12), palm=(0, -0.05, -1))


def s30a(t):
    """Кресло поворачивается: в нём довольный шеф. Рукой он сметает со стола торт «на пенсию», торт летит на нас."""
    tx = atlas()
    pl = p5.inplace("p30a", (-0.50, -0.50, 0.70))
    N_ = Heap()
    N_.add(kab.boss(True), T_(*O7)).add(kab.curtains(1.0, t), T_(*O7))
    r = -186 * io_(t, *TURN30)
    if t > TURN30[1]:
        r -= 5 * sin((t - TURN30[1]) * 9) * exp(-(t - TURN30[1]) * 4)
    C = T_(*L7(*TH0, 0)) @ R_("z", r)
    for d in V5.throne():
        N_.add(d, C)
    m = kto("shef")
    u = in_(t, *PUSH30, 1.7)  # торт поехал
    rc = io_(t, PUSH30[0] - 0.36, PUSH30[0] - 0.02)  # рука тянется к торту
    bk = io_(t, PUSH30[1] - 0.02, PUSH30[1] + 0.34)
    CK0 = np.array([-0.06, -3.36, 0.791])
    CK1 = CK0 + [0.0, -0.66, 0.0]
    ck = vlerp(CK0, CK1, u)
    fall = max(0.0, t - (PUSH30[1] - 0.10))
    ck = ck + np.array([0, -1.5 * fall, -3.6 * fall * fall])
    CM_ = T_(*L7(*ck)) @ R_("x", 95 * cl(fall / 0.40)) @ R_("z", 8)
    N_.add(V5.cake(tx), CM_)
    y_ = lambda q_: own(C, L7(*q_))
    hR = vlerp(CK0, CK1, min(u, 0.80)) + [0.03, 0.215, 0.13]
    a = ARMR("R")
    if rc > 0:
        w = vlerp(a["w"], y_(hR), rc * (1 - bk))
        a = dict(w=w, el=(1, -0.6, 0.1), hand="flat" if 0.3 < rc and bk < 0.6 else "relax", dir_=vlerp((-0.06, 1, -0.12), (-0.55, 0.35, 0.75), rc * (1 - bk)), palm=vlerp((0, -0.05, -1), (0.1, 1, 0.1), rc * (1 - bk)))
    ln = Q_(rc * (1 - bk), 16)
    p = sitboss(m, C, L=ARMR("L"), R=a, lean=-4 + 30 * ln, look=vlerp(L7(0.0, -4.6, 1.36), L7(*ck) + [0, 0, 0.1], 0.45 * ln), roll=5 * sin(t * 1.5))
    e = dict(smile=0.55 + 0.25 * bk, browL=0.55, squint=0.25, lid=0.12)
    if t < PUSH30[1]:
        e["open"] = 0.0
    N_.add(m.mesh(tx, p, {k_: Q_(v_, 12) for k_, v_ in e.items()}, (0, 0)), C)
    lit30(N_)
    w = cl((t - T30) / (T30b - T30))
    sh = shake(t, [(PUSH30[1] + 0.06, 0.02, 4.0)])
    v = (L7(mix(-0.10, 0.02, w), mix(-4.62, -4.40, w), mix(1.42, 1.36, w)) + sh, L7(mix(-0.02, 0.03, w), -2.6, mix(1.02, 1.05, w)) + sh, 43, 0.0)
    return [p5.far(v, 5.0), Near((pl, N_, v, (L7(0, -2.9, 1.0), 2.1)), line=0.012, key=105)]


def s30b(t, X=None):
    """Крупно: шеф держит рядом с лицом договор с твоей подписью и качает головой. Потом взгляд уходит с листа на кресло."""
    tx = atlas()
    pl = p5.inplace("p30b", (-0.52, -0.52, 0.68))
    N_ = Heap()
    N_.add(kab.boss(True), T_(*O7)).add(kab.curtains(1.0, t), T_(*O7))
    C = T_(*L7(*TH0, 0)) @ R_("z", 178)
    for d in V5.throne():
        N_.add(d, C)
    m = kto("shef")
    q = io_(t, *ZOOM)
    sk = sin((t - T30b) * 9.5) * (1 - io_(t, T31 - 0.3, T31)) * io_(t, T30b, T30b + 0.2)
    # лист справа от лица (для нас), его левая рука
    dn = 0.62 * q
    D0 = np.array([0.355, -2.56, 1.285 - 0.30 * dn]) + np.array([0.004 * sin(t * 3), 0, 0.004 * sin(t * 4.1)])
    DM = T_(*L7(*D0)) @ R_("z", -9 + 2 * sin(t * 1.9)) @ R_("y", 5 + 20 * dn) @ R_("x", -6)
    N_.add(doc30(), DM)
    g_ = (DM @ np.array([0.040, 0.0, -0.140, 1.0]))[:3]
    st = 0.5 - 0.5 * cos((t - ZOOM[0]) * 5.2) if t > ZOOM[0] else 0.0  # гладит подлокотник
    p = sitboss(m, C, L=None, R=ARMR("R", 0.06 + 0.10 * st, 0.004), lean=3 - 3 * q, look=vlerp(L7(0.05, -4.2, 1.34), L7(0.02, -4.2, 1.30), q), roll=4 + 1.5 * sk)
    p.look(own(C, L7(0.05 + 0.16 * sk, -4.2, 1.33)), 0.92, roll=4)
    grab(p, "L", own(C, g_), el=(-1, -0.7, -0.4), hand="pinch", dir_=(-0.10, 0.30, 1.0), palm=(0.15, -1.0, 0.1), reach=0.13)
    say = t > at("Что ж ты") - 0.02 and t < to("не глядя") + 0.05
    e = dict(talk(t, 0.42, 0.18) if say else dict(open=0, smile=0.5 + 0.3 * q), browL=0.75, browup=0.30, squint=0.15, lid=0.10)
    N_.add(m.mesh(tx, p, {k_: Q_(v_, 12) for k_, v_ in e.items()}, (0, 0)), C)
    lit30(N_)
    N_.add(nameplate(), T_(*L7(0.13, -3.06, 0.792)) @ R_("z", -3))
    # блик бежит по гвоздикам
    b = cl((t - ZOOM[0] - 0.10) / 0.85)
    if 0 < b < 1:
        a_ = pi * b
        N_.light(L7(TH0[0] - 0.36 * cos(a_), -2.42, 0.80 + 0.62 * sin(a_)), "fff2c0", 0.34, 2.4)
    u = cl((t - T30b) / (T31 - T30b))
    e1 = io_(t, T31 - 0.05, T31 + 0.35)
    E0, A0 = L7(mix(0.11, 0.12, u), mix(-3.98, -3.86, u), 1.12), L7(mix(0.165, 0.175, u), -2.4, 1.285)
    E1, A1 = L7(0.24, -3.50, 1.17), L7(0.275, -2.5, 1.268)  # к листу
    E2, A2 = L7(0.02, -3.98, 1.16), L7(0.08, -2.2, 1.02)  # всё кресло
    E, A = vlerp(vlerp(E0, E1, e1), E2, q), vlerp(vlerp(A0, A1, e1), A2, q)
    v = (E, A, mix(33, 42, q), 0.0)
    return [p5.far(v, 5.0), Near((pl, N_, v, (L7(0.1, -2.6, 1.1), 1.7)), line=0.010, key=106)]


SHOTS = [(s27a, T27, None), (s27b, T27b, ("рывок", 24, 0, 0.12)), (s27c, T27c, None), (s28a, T28, None), (s28b, T28b, ("рывок", 0, 40, 0.12)), (s29, T29, None), (s30a, T30, None), (s30b, T30b, ("рывок", 22, 0, 0.10))]
DUR = T32


def build():
    r08.build()


def buildd():
    r03.desk_(), river.place()


def build8():
    r01.init(), finger(), pile()


def buildk():
    p5.build(), kto("shef"), atlas(), doc30(), nameplate(), V5.throne()


s27a.build = build
s27b.build = s27c.build = buildd
s28a.build, s28b.build, s29.build = build8, r02.init, pol_
s30a.build = s30b.build = buildk

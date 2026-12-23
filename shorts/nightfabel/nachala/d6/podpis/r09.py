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
    E = np.array([0.02 + 0.01 * sin(t * 2.3), mix(-1.95, -1.80, u), 1.36])
    v = (E, np.array([0.0, 0.30, 1.07]), 53, 1.5 * sin(t * 1.7))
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
    e = dict(open=Q_(0.55 + 0.35 * c, 8), smile=0.95, squint=0.6, browup=0.4)
    g = m.only(m.mesh(tx, p, e), lambda P, n_: P[:, 2] > m.sk.h[BONES["upperleg01.L"]][2] - 0.13, "верх")
    X.add(g, M)
    X.add(r08.bed8(), T_(0, r08.BEDY, 0)).add(r08.bear8(), T_(0.33, 0.30, 0.60) @ R_("z", 158) @ R_("x", 8)).add(r08.drip8(), T_(-0.80, 0.70, 0))
    for k, (w, sx) in enumerate((("kid2", -1), ("kid3", 1))):
        q = kto(w, 0)
        a, b = sin(2 * pi * (j + 0.37 + 0.3 * k)), 0.5 + 0.5 * cos(2 * pi * (j + 0.21 * k))
        Mk = T_(sx * 0.80, -0.30 - 0.06 * k, 0.03 * max(0.0, a) * (k == 0)) @ R_("z", 180 + sx * 26)
        H = q.sk.h[BONES["head"]][2] - q.low
        if k == 0:  # хлопает и подпрыгивает
            A = {z: dict(w=(SIDE[z] * (0.03 + 0.12 * b), 0.27, H - 0.10), el=(SIDE[z], -0.4, -0.5), hand="flat", dir_=(-SIDE[z] * 0.2, 0.6, 0.8), palm=(-SIDE[z], 0, 0)) for z in "LR"}
            pk = stand(q, L=A["L"], R=A["R"], spine=(2 + 4 * a, 3 * a, 0), head=(0, -8 + 5 * a, 5 * a), gap=0.03)
        else:  # держится за живот
            A = {z: dict(w=(SIDE[z] * 0.05, 0.150, H - 0.34 + 0.03 * (z == "L")), el=(SIDE[z], -0.4, 0), hand="flat", dir_=(-SIDE[z], 0.15, 0.05), palm=(0, -1, 0)) for z in "LR"}
            pk = stand(q, L=A["L"], R=A["R"], spine=(13 + 7 * a, 4, 0), head=(0, -14 + 8 * a, -6), gap=0.03)
        X.add(q.mesh(tx, pk, dict(open=Q_(0.5 + 0.35 * abs(a), 8), smile=0.95, squint=0.55, browup=0.3)), Mk)
    r08.flags8(X, t)
    A = r08.eyeM(v)
    for i in range(3):  # мячи по дуге перед самым лицом
        w = (t * 1.05 + i / 3) % 1.0
        sg = 1 if int(t * 1.05 + i / 3) % 2 else -1
        x, z = sg * mix(-0.135, 0.135, w), -0.30 + 0.485 * 4 * w * (1 - w)
        X.add(jball(i), A @ T_(x, 0.62 + 0.02 * i, z) @ R_("y", 300 * t + 90 * i) @ R_("x", 40 * i))
    X.light((0.75, -0.35, 1.75), "ffd08a", 1.8, 0.40), X.light((-1.0, -0.3, 1.9), "8fbcff", 1.7, 0.55), X.light((0.1, 0.95, 1.9), "ffe8c0", 1.0, 0.40)
    return [r08.wardfar(v), Near((r08.plW(), X, v, ((0, 0.0, 1.0), 1.7)), line=0.009, key=101), r08.mynose(v, r08.plW())]


# ------------------------------------------------------------ снег на столе
SNOWM = mat2("ffffff", "eaf2ff", "93acec", "3a4c94", "ffffff", "c4d8ff", hard=1, line=0.6, hiw=0.25)
GLINT = lum("ffffff", 1.0)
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
        glints(X, t, P0, 11, s=0.016)
    # папка: лежала шалашом на горке, уходит вправо вверх
    F0, F1 = np.array([PILE[0] + 0.01, PILE[1], 0.880]), np.array([0.43, -1.06, 1.12])
    f = vlerp(F0, F1, k) + np.array([0, 0, 0.05]) * sin(pi * cl(k))
    Fm = T_(*(CIT + f)) @ R_("z", mix(4, -14, k)) @ R_("y", mix(5, 52, k)) @ R_("x", mix(7, 16, k)) @ S_(0.046)
    X.add(D["folder6"], Fm)
    m = kto("shef")
    M = O @ T_(0.03, -0.62, 0) @ R_("z", 180)
    p = Poza(m)
    lk = io_(t, T27b + 0.30, T27b + 0.62) * (1 - io_(t, SNOW + 0.06, SNOW + 0.34))
    p.spine(mix(20, 17, k), 0, -5 * k)
    p.look(own(M, vlerp(P0 + [0, 0, 0.05], CIT + [0.02, -2.2, 1.30], 1 - max(lk, 1 - k))), 0.92, roll=3 + 3 * sin(t * 1.6))
    g_ = (Fm @ np.array([2.45, 1.2, 0.35, 1.0]))[:3]  # край папки
    grab(p, "L", own(M, g_), pt=hub_, el=(-1, -0.4, -0.2), hand="hold", dir_=own(M, g_ + np.array([-0.25, -0.12, 0.05])) - own(M, g_), palm=(0.25, 0.2, -1), reach=0.10)
    p.arm("R", own(M, CIT + [-0.24, -1.03, 0.815]), el=(1, -0.3, 0.1), hand="relax", dir_=(-0.15, 1, -0.14), palm=(0, 0, -1))
    r_ = io_(t, T27b + 0.42, T27b + 0.70)
    e = dict(browup=0.75 * r_, wide=0.30 * r_, open=0.16 * r_, purse=0.3 * (1 - r_), browL=0.5 * io_(t, SNOW, SNOW + 0.25))
    X.add(m.mesh(tx, p, {a: Q_(b, 12) for a, b in e.items()}, (0, -8 * lk)), M)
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
    X.add(led27(), O @ T_(-0.40, 0.030, 1.72) @ R_("y", 1.2 * sum(spring(t, a, 40, 7) for a in PUSH if t > a)))
    X.light(CIT + [0.9, 0.9, 1.9], "a8c8ff", 1.9, 0.42), X.light(CIT + [-0.40, 0.40, 1.72], "ffb84a", 0.7, 0.45)
    X.light(CIT + [0.2, -1.3, 2.7], "ffdca8", 2.4, 0.70)
    u = cl((t - T27c) / (T28 - T27c))
    sh = shake(t, [(a, 0.010, 5.0) for a in PUSH])
    E = CIT + np.array([mix(0.02, 0.06, u), mix(1.62, 1.42, u), mix(1.42, 1.50, u)])
    v = (E + sh * 0.4, CIT + np.array([0.06, 0.0, 1.47]) + sh, 48, 0.0)

    def glass(c):  # блики на стекле
        c.save()
        d = 60 * u
        for x, w, a in ((130 - d, 120, 0.10), (300 - d, 36, 0.13), (800 - d, 190, 0.07)):
            c.drawPath(poly([(x, -40), (x + w, -40), (x + w - 560, 1960), (x - 560, 1960)]), pt("d8e8ff", a))
        c.restore()

    return [Far((pl27((0.40, 0.52, 0.75), "c"), B, v, (tuple(CIT + [0, -3, 1.5]), 4.5)), soft=5.0), Near((pl27((0.40, 0.52, 0.75), "c"), X, v, (tuple(CIT + [0, -0.8, 1.2]), 2.0)), line=0.010, key=103), glass]


SHOTS = [(s27a, T27, None), (s27b, T27b, ("рывок", 24, 0, 0.12)), (s27c, T27c, None)]
DUR = T28


def build():
    r08.build()


def buildd():
    r03.desk_(), river.place()


s27a.build = build
s27b.build = s27c.build = buildd

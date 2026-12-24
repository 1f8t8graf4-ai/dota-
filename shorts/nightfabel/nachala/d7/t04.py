"""Торт «29» падает на «кредитное дело» → машинка считает полмиллиона → в кресле шефа коробка «на пенсию» → посёлок встаёт из папки → кресло подъезжает к тебе."""
from osnova import *
import stol, veschi, n1
import r03
import veshi7 as W7
from veshi7 import *
import p5, kab
import veshi5 as V5
from p5 import O7, L7

T0 = at("Но тебе") - 0.10  # начало: та же папка на столе
LAND = at("не до участков") + 0.02  # торт упал
SPLAT = LAND + 0.52  # ком крема шлёпнулся на записку
LIT = (at("двадцать девять") + 0.02, at("девять, ты") + 0.02)  # загорелись «2» и «9»
T2 = at("ты зарабатываешь") - 0.05
CNT = (T2 + 0.10, to("полмиллиона") - 0.02)  # счёт идёт
T3 = at("а шеф") - 0.05
FM = T_(0.0, -3.0, 0) @ R_("z", -4)  # папка
CK = np.array([0.15, 1.55, 0.64])  # торт стоит на верхней половине папки
STK = FM @ T_(0.15, -2.75, 0.63) @ R_("z", -5)  # записка
_D = {}


# ------------------------------------------------------------ торт на папке
def stick7(c):
    """Записка, 14 на 9."""
    c.drawRect(skia.Rect.MakeWH(14, 9), pt(sh=lin(0, 0, 14, 9, ["ffe25a", "f4c02c"])))
    c.drawRect(skia.Rect.MakeWH(14, 1.2), pt("d89c20", 0.45))
    for i, s in enumerate(("ПРОВЕРИТЬ", "УЧАСТКИ!")):
        lab(c, s, 7, 3.3 + i * 2.75, 1.95 * min(1, 12.4 / lwid(s, 1.95, BLACK())), BLACK(), pt("3a1a34" if i == 0 else "b01c30"))
    c.drawPath(kit.curve([(2.2, 7.9), (6, 7.6), (11.8, 7.85)]), pt("b01c30", 1, 0.24))


def init1():
    if "pl1" in _D:
        return _D
    d, q = r03.clock_()
    tx = Tex(4096, 1000)
    tx.add("stick7", 14, 9, stick7, 95)
    p = under(d["pl"], tx)
    _D["TX1"], _D["fold1"] = p.TX, veschi.folder5(d["tx"], "дело", 0.62, False, 1)
    g = Geo()
    n = 12
    w, h = 5.9, 3.8
    zf = lambda u: 0.015 + 0.55 * max(0, u - 0.55) ** 2
    for i in range(n):  # низ загнут
        a, b = i / n, (i + 1) / n
        g.face([(-w / 2, h / 2 - h * b, zf(b)), (w / 2, h / 2 - h * b, zf(b)), (w / 2, h / 2 - h * a, zf(a)), (-w / 2, h / 2 - h * a, zf(a))], stol.STICK, tx.uv("stick7", (0, 9 * b), (14, 9 * b), (14, 9 * a), (0, 9 * a)))
    _D["stick"] = g.done()
    _D["pl1"] = True
    return _D


def dollop(g, r, seed, m=CRM):
    """Ком крема: неровная лепёшка."""
    q = rnd(seed)
    a, v = np.meshgrid(np.linspace(0, 2 * pi, 49), np.linspace(0, 1, 12), indexing="ij")
    w = sum(q.uniform(0.10, 0.34) / k * np.cos(k * a + q.uniform(0, 6)) for k in range(2, 11))
    R = r * (1 + w) * np.sin(v * pi / 2) ** 0.8
    Z = r * 0.34 * np.cos(v * pi / 2) ** 0.6 * (1 + 0.10 * np.sin(2 * a + 6 * v))
    P = np.stack([R * np.cos(a), R * np.sin(a), Z], -1)
    N = np.cross(np.gradient(P, axis=1), np.gradient(P, axis=0))
    N /= np.maximum(np.linalg.norm(N, axis=-1, keepdims=True), 1e-9)
    N = np.where((N[..., 2] < 0)[..., None], -N, N)
    grid(g, P[:, ::-1], N[:, ::-1], m)
    swirl(g, T_(0.05, 0.05, r * 0.26) @ R_("x", 9), r * 0.66, r * 0.62, m, 4.0)
    return g


def s1(t):
    D, d = init1(), stol._D
    q = r03.clock_()[1]
    C_ = cake()
    X = Heap()
    X.add(d["window"]).add(d["city0"])
    veschi.show(X, q["tablo"], T_(0, 4.6, 0) @ T_(0.15, 6.2, 3.62) @ R_("z", -3) @ S_(1.28), "04", "НЕДЕЛИ")
    n = t - LAND
    hop = 0.10 * abs(sin(n * 15)) * exp(-n * 9) if n > 0 else 0.0
    X.add(D["fold1"], T_(0, 0, 0.6 * hop) @ FM).add(D["stick"], T_(0, 0, 0.6 * hop) @ STK)
    for i in range(3):  # паутина рвётся от удара
        g = r03.web(i, 1.0 if n < 0 else 1.0 - n / 0.16)
        if g is not None:
            X.add(g)
    fall = in_(t, LAND - 0.30, LAND, 1.8)
    if n < 0:
        z, sq, tl = 15.0 * (1 - fall), -0.10 * fall, 9 * (1 - fall)
    else:  # осел, подпрыгнул, качнулся
        z, tl = 0.55 * abs(sin(n * 12.5)) * exp(-n * 8.5), 3.0 * sin(n * 21) * exp(-n * 6.5)
        sq = 0.24 * exp(-n * 7.5) * cos(n * 23)
    M = T_(*(CK + [0, 0, z])) @ R_("x", -tl) @ R_("y", 0.7 * tl) @ R_("z", 5)
    K = S_(1 + 0.45 * sq, 1 + 0.45 * sq, 1 - sq)
    X.add(C_["body"], M @ K)
    for i, p in enumerate(C_["at"]):  # цифры качаются чуть дольше торта
        a = (7 if i else -6) * sin(max(n, 0) * 19 + i) * exp(-max(n, 0) * 4.2) * (n > 0)
        B = M @ T_(p[0] * (1 + 0.45 * sq), p[1], p[2] * (1 - sq)) @ R_("y", a + (3 if i else -3)) @ R_("x", 2)
        X.add(C_["num", i], B)
        k = t - LIT[i]
        w = (B @ np.array([0.03, 0, 3.26, 1]))[:3]
        if k > 0:
            out_ = 1 - 0.0 * k
            ln = -46 * in_(t, T2 - 0.24, T2, 1.6)  # поддуло ветром от машинки
            flame(X, w, t + i, min(1.0, back(t, LIT[i], LIT[i] + 0.20, 2.4)) * out_, ln, i * 2)
            X.light((w[0], w[1] - 0.5, w[2] + 0.35), "ffb050", 9.0, 0.85 * min(1, k / 0.1) * (1 + 0.07 * sin(t * 17 + i)))
            if k < 0.34:  # вспыхнуло
                r_ = rnd(20 + i)
                for j in range(26):
                    b, v = r_.uniform(0, 2 * pi), r_.uniform(1.5, 6.0)
                    s = np.array([v * cos(b), -0.4, v * sin(b)]) * (1 - exp(-6 * k)) / 6 + [0, 0, 0.3 - 3 * k * k]
                    X.ball(FL1 if j % 2 else FL2, tuple(w + s), 0.045 * (1 - k / 0.34))
    if n > 0:
        r_ = rnd(7)
        for i in range(44):  # крошки и крем веером
            b = r_.uniform(0, 2 * pi)
            v, u, k = r_.uniform(4, 11), r_.uniform(4, 11), 0.05 + 0.13 * r_.random() ** 2
            o = np.array([CK[0] + 3.7 * cos(b), CK[1] + 3.7 * sin(b), 1.0])
            tl_ = (u + math.sqrt(u * u + 2 * 30 * 0.9)) / 30
            s = min(n, tl_)
            p = o + [v * s * cos(b), v * s * sin(b), u * s - 15 * s * s]
            zt = 0.64 if abs(p[0]) < 4 and abs(p[1] + 3) < 5.1 else 0.02
            X.ball(CRM if i % 3 else CHO, (p[0], p[1], max(p[2], zt + 0.4 * k)), k)
        for i in range(52):  # пыль от удара
            b, k, f = 2 * pi * i / 52 + r_.uniform(-0.1, 0.1), r_.uniform(0.6, 1.3), r_.uniform(0.6, 1.3)
            w = n / 0.70
            if w < 1:
                e = 1 - (1 - w) ** 2.6
                X.ball(SMK if i % 3 else SMKL, (CK[0] + (4.3 + 3.2 * e * k) * cos(b), CK[1] + (4.2 + 2.6 * e * k) * sin(b), 0.35 + 0.6 * w * f), 0.50 * f * (0.35 + e) * (1 - w) ** 0.6, (CK[0] + 4 * cos(b), CK[1] + 4 * sin(b), -0.4))
        # ком крема летит дугой и закрывает записку
        T_s = (STK @ np.array([0.1, 0.35, 0.03, 1]))[:3]
        f = cl(n / (SPLAT - LAND))
        if "dol" not in D:
            D["dol"] = dollop(Geo(), 1.0, 3).done()
            D["dol2"] = dollop(Geo(), 1.0, 8).done()
        if f < 1:
            o = np.array([CK[0] + 1.2, CK[1] - 3.3, 2.6])
            p = o * (1 - f) + T_s * f + [0, 0, 4 * 3.4 * f * (1 - f)]
            X.add(D["dol"], T_(*p) @ R_("x", 260 * f) @ S_(0.85, 0.85, 1.0))
        else:
            m = t - SPLAT
            k = 1 + 0.35 * exp(-m * 9) * cos(m * 26)
            X.add(D["dol"], T_(*T_s) @ R_("z", 30) @ S_(1.95 * k, 1.42 * k, 0.72 / k))
            for j in range(16):
                b, v = 2 * pi * j / 16 + 0.2 * sin(j * 5), 1.9 + 1.2 * abs(sin(j * 7.0))
                e = 1 - exp(-10 * m)
                X.ball(CRM, (T_s[0] + (1.4 + v * e) * cos(b), T_s[1] + (1.0 + 0.8 * v * e) * sin(b), T_s[2] + max(0.03, 2.6 * m - 9 * m * m)), 0.08 + 0.07 * abs(sin(j * 3.0)))
    X.light((-5.5, -2.0, 11.0), "ffd8a0", 19.0, 0.42, (0.40, 0.18, -0.90), 0.45)
    k = io_(t, LIT[0] - 0.34, LIT[0] + 0.30)
    u = io_(t, T0, LIT[0])
    v = io_(t, LIT[0], T2)
    E = vlerp((1.1 - 0.9 * u, -15.6 + 0.8 * u, 11.0 - 0.8 * u), (-1.5 + 1.0 * v, -10.9 + 0.7 * v, 7.0 - 0.3 * v), k)
    A = vlerp((0.1, -0.5, 1.95), (0.12, 1.2, 5.75), k)
    sh = shake(t, [(LAND, 0.34, 4.6), (SPLAT, 0.07, 3.0)])
    pl = stol.mood(0.0, 1.16, 0.0, (-0.50, -0.62, 0.60))
    pl.TX = D["TX1"]
    return pl, X, (E + sh, A + sh * 0.7, mix(45, 42, k), mix(-2.0, 2.0, u)), ((0, 0.5, 2.0), 13.0), None


# ------------------------------------------------------------ полмиллиона
def night7():
    """Ночные огни за столом, не в резкости."""
    def far_(c, X, Y, k):
        q = rnd(12)
        for i in range(260):
            az, el = q.uniform(20, 160), q.uniform(-3, 26) ** 1.0
            col = ("ffc870", "ff9e58", "7fb0ff", "a8c8ff")[int(q.integers(0, 4))]
            r = q.uniform(14, 40)
            c.drawCircle(X(az), Y(el), r, pt(col, q.uniform(0.10, 0.30) * (1 - max(el, 0) / 40)))
            c.drawCircle(X(az), Y(el), r, pt(col, 0.18, 3))

    return skydome([(0, "050a24"), (0.45, "0b1744"), (1, "1c3478")], None, far_, horizon="0c1640")


def init2():
    if "pl2" in _D:
        return _D
    tx = Tex(4096, 1500)
    money(tx)
    tx.add("mc", 26, 3, panel, 50)
    tx.add("mcp", 10, 2, plateart7, 40)

    sk, skp = night7()
    import t01
    gt, gp = t01.desktop()
    pl = Place(tx.done(), gt, gp, sk, skp, L=(-0.60, -0.50, 0.62), fog=(20, 34, 84, 60.0, 200.0, 1, 1), GW=np.full((256, 256), 255, "u1"), gw=(-100.0, 100.0, 256 / 200.0, 1.0), wet=0.22, hgt=14.0, dark=0.5)
    pl.tn = np.array([0.86, 0.88, 1.0])
    _D["pl2"], _D["tx2"] = pl, tx
    return _D


def amount(t):
    k = cl((t - CNT[0]) / (CNT[1] - CNT[0]))
    return 0 if k <= 0 else 500000 if k >= 1 else int(500000 * k ** 1.25 / 100) * 100


def s2(t):
    D = init2()
    tx, d = D["tx2"], counter(D["tx2"])
    X = Heap()
    k = cl((t - CNT[0]) / (CNT[1] - CNT[0]))
    run = (t > CNT[0]) and k < 1
    m = max(0.0, t - CNT[1])
    j = 0.035 * run * np.array([sin(t * 97), 0, sin(t * 131)])
    M = T_(*j) @ (T_(0, 0, 0.30 * abs(sin(m * 15)) * exp(-m * 9)) if m > 0 else np.eye(4))
    X.add(d["body"], M)
    a = 900 * (t - CNT[0]) if run else 900 * (CNT[1] - CNT[0]) + 160 * (1 - exp(-m * 6)) if m > 0 else 0
    for x in (-1.75, 1.75):
        X.add(d["fan"], M @ T_(x, 0.35, 3.72) @ R_("x", -a))
    hot = run and int(t * 14) % 5 == 0 or 0 < m < 0.10 or 0.22 < m < 0.34 or 0.46 < m < 0.58
    readout(X, d, M, amount(t), hot)
    # верхняя стопка тает, нижняя растёт
    if k < 1:
        h = round(0.36 * max(1, math.ceil((1 - k) * 5)), 2)
        X.add(wad(tx, h, 1), M @ T_(0, 2.15, 8.55) @ R_("x", 3))
    hs = 0.36 * int(1 + k * 5.5)
    if k > 0:
        X.add(wad(tx, round(hs, 2), 2), M @ T_(0, -0.75, 1.28))
    if run:  # купюры сыплются с колеса на стопку
        for i in range(5):
            f = (t * 5.2 + i / 5) % 1.0
            z = mix(3.9, 1.35 + hs, f ** 1.5)
            X.add(note(tx, i % 3), M @ T_(0, mix(0.25, -0.75, f), z) @ R_("x", mix(74, 0, f ** 0.7)) @ S_(1, 1, 0.5))
    if m > 0:  # полмиллиона: купюры фонтаном через верх, прямо на зрителя
        q = rnd(17)
        for i in range(46):
            t0 = 0.012 * i
            s = m - t0
            if s <= 0:
                continue
            v = np.array([q.uniform(-7.5, 7.5), q.uniform(-15, -3), q.uniform(9, 21)])
            w = q.uniform(-1, 1, 3)
            dr = 1 - exp(-1.5 * s)
            p = np.array([q.uniform(-1.6, 1.6), 1.2, 9.2]) + np.array([v[0] * dr / 1.5, v[1] * dr / 1.5, v[2] * dr / 1.5 - 8.5 * s * s])
            if p[2] < 0.15:
                continue
            X.add(note(tx, i % 3), T_(*p) @ R_("z", 360 * w[0] * (1 + 1.3 * s)) @ R_("x", 420 * w[1] * (0.4 + s)) @ R_("y", 260 * w[2] * (0.3 + s)))
    X.light((0, -4.2, 6.6), "7dffc0", 7.0, 0.34 + 0.4 * (0 < m < 0.12))
    X.light((-7.0, -7.0, 10.0), "ffd49a", 24.0, 0.55, (0.55, 0.62, -0.55), 0.30)
    u = io_(t, T2 - 0.2, CNT[1])
    v = io_(t, CNT[1] - 0.05, CNT[1] + 0.55)
    E = np.array([-6.4 + 4.6 * u + 0.6 * v, -14.6 + 1.6 * u - 1.8 * v, 5.4 + 1.0 * u - 0.9 * v])
    A = np.array([-0.3 + 0.3 * u, 0.3, 5.0 + 0.4 * u + 1.2 * v])
    sh = shake(t, [(CNT[1], 0.30, 5.0)])
    return D["pl2"], X, (E + sh, A + sh * 0.6, 45, mix(-5.0, 1.0, u)), ((0, 0, 5.0), 13.0), None


# ------------------------------------------------------------ кабинет шефа: пол продлён к нам
V5.EXTRA5.append(boxdraw)
TURN = (T3 + 0.30, at("на пенсию") + 0.12)
POP = at("и просит") - 0.02
T4 = at("последний кредит") - 0.16
CST = mat2("d8dcf0", "8c98c0", "343f6c", "0c1230", "ffffff", "7f94d4", hard=0, hiw=1.0, line=0.6)


FLR7 = mat2("4c5f9c", "2e3f78", "111a44", "060a20", "b0c4f8", "3c5298", hard=0, line=0.35, hiw=0.2, ref=0.26)
FLR7B = mat2("425490", "28376c", "0e163c", "060a20", "a4b8f0", "364a8c", hard=0, line=0.35, hiw=0.2, ref=0.26)
WAL7 = mat2("3a4a88", "243268", "0e1640", "060a1e", "98b0f0", "304488", line=0.4, hiw=0.2)
VEL7 = mat2("5068c0", "2e4290", "10194a", "060a20", "b8ccff", "3c54a4", hard=0, line=0.35, hiw=0.5)
BLUE7 = {kab.MAHS: WAL7, kab.FLOORK: FLR7, kab.VELK: VEL7, kab.WALLK: WAL7}


def room():
    if "room" not in _D:
        g = Geo()
        q = rnd(8)
        g.box((0, -9.5, -0.10), (11, 10.0, 0.13), WAL7)
        for i in range(30):  # доски от стола к зрителю
            for j in range(8):
                c_ = -3.9 - (j + 0.5) * 1.4 + (i % 3) * 0.47
                g.box((-5.2 + (i + 0.5) * 0.36, c_, -0.014 if c_ > -5.9 else -0.02), (0.355, 1.393, 0.04), (FLR7, FLR7B, FLR7)[int(q.integers(0, 3))], ch=0.004)
        _D["room"] = g.done()
        g = Geo()  # ролики под крестовиной
        for i in range(5):
            a = i * 2 * pi / 5 + 0.3
            g.lathe([(0, -0.022), (0.034, -0.022), (0.040, -0.012), (0.040, 0.012), (0.034, 0.022), (0, 0.022)], CST, T_(0.36 * cos(a), 0.36 * sin(a), 0.041) @ R_("z", 40 * i) @ R_("x", 90), 20)
        g.lathe([(0.075, 0.40), (0.085, 0.42), (0.085, 0.44), (0, 0.44)], CST, None, 24)
        _D["cast"] = g.done()
    return _D["room"]


def office(X, t):
    X.add(kab.boss(True), T_(*O7), BLUE7).add(room(), T_(*O7)).add(kab.curtains(1.0, t), T_(*O7), BLUE7)


def seat(X, M):
    for d in V5.throne():
        X.add(d, M)
    X.add(_D["cast"], M)


C3 = np.array([0.0, -5.75])  # где стоит кресло


def s3(t):
    pl = p5.inplace("t4a", (-0.62, -0.58, 0.60))
    X = Heap()
    office(X, t)
    tx = V5.atlas()
    k = io_(t, *TURN)
    r = 180 * k ** 0.85 - 6 * (1 - k)
    n = t - TURN[1]
    if n > 0:
        r += 7 * sin(n * 8) * exp(-n * 3.4)
    M = T_(*L7(C3[0], C3[1], 0)) @ R_("z", r)
    seat(X, M)
    w = 3.0 * sin(t * 13) * (io_(t, TURN[0], TURN[0] + 0.3) * (1 - io_(t, TURN[1], TURN[1] + 0.5)))
    P = pension(tx)
    B = M @ T_(0, 0.10, 0.60) @ R_("y", w)
    X.add(P["box"], B)
    X.add(P["hat"], M @ T_(-0.27, -0.30, 1.385) @ R_("y", -17) @ R_("x", -14 + 2 * w))
    # папка стоит в коробке и вылетает на зрителя
    f = in_(t, POP, T4, 1.5)
    up = out(t, POP - 0.10, POP + 0.12, 2)
    F0 = (B @ np.array([0.02, 0.155, 0.36 + 0.10 * up, 1]))[:3]
    E1 = L7(0.03, -7.62, 1.06)
    p = F0 * (1 - f) + E1 * f + np.array([0, 0, 0.16 * sin(pi * f)])
    X.add(V5.folderm(tx), T_(*p) @ R_("z", (r - 180) * (1 - f) + 10 * (1 - f)) @ R_("y", -8 * (1 - f) + 5 * f) @ R_("x", 78 + 6 * f) @ T_(0, 0, -0.02))
    X.light(L7(0.0, -7.2, 3.0), "ffe2b0", 3.4, 0.75, (0.0, 0.46, -0.88), 0.70)
    X.light(L7(1.7, -6.2, 1.9), "8fb0ff", 2.4, 0.55)
    X.light(L7(-0.51, -3.24, 1.03), "ffe6b0", 1.2, 0.8)
    u = io_(t, T3 - 0.2, POP + 0.2)
    E = L7(mix(0.75, -0.16, u), mix(-7.72, -7.66, u), mix(1.12, 1.36, u))
    A = L7(mix(0.02, 0.0, u), C3[1], mix(0.88, 0.86, u))
    v = (E, A, 46, mix(3.0, -1.0, u))
    return [p5.far(v, 6.0), Near((pl, X, v, (L7(0, C3[1], 0.8), 2.4)), line=0.014, key=71)]


# ------------------------------------------------------------ последний кредит: папка раскрывается, встаёт посёлок
OPEN = (at("на посёлок") - 0.06, at("на посёлок") + 0.34)
RISE = [at("на посёлок") + 0.36 + 0.13 * i for i in range(6)]
GATE = at("миллионеров") + 0.26
T5 = at("«Одобришь") - 0.06
FW, FH = 24.6 * CM, 31 * CM
PLOT = [(-2.42, -2.9, 0), (2.42, -2.9, 1), (-2.42, 1.7, 2), (2.42, 1.7, 5), (-2.42, 7.3, 4), (2.42, 7.3, 3)]
KV = 0.235
CVR = mat2("f0584c", "c42c3c", "6a1838", "300a1e", "ffc8b0", "f0604c", tex=1, hiw=0.5)
CVS = mat2("c83440", "94202f", "4a1230", "24081a", "ffa890", "c04448", hiw=0.6)
GRS = mat2("ffffff", "d4dcec", "7488b0", "10203c", "ffffff", "a0b8d8", tex=1, hiw=0, line=0.4)
PGE = mat2("f4ead6", "d8ccc4", "7d739c", "2c2448", "ffffff", "c0a8c0", hiw=0.1, line=0.5)
BRSC = mat2("ffdc88", "d8a040", "6e4630", "2c1a20", "fffbe0", "e0a050", hiw=0.9)


def lawn(top_):
    """Газон и дорога на развороте; top_ — дальняя страница."""

    def f(c):
        w, h = 24.6, 31.0
        c.drawRect(skia.Rect.MakeWH(w, h), pt("3c9c6c"))
        q = rnd(6 + top_)
        for i in range(8):
            c.drawRect(skia.Rect.MakeXYWH(0, i * h / 4, w, h / 8), pt("48ac78", 0.6))
        for _ in range(1500):
            x, y = q.uniform(0, w), q.uniform(0, h)
            c.drawLine(x, y, x + 0.06, y - 0.26, pt("2c7c58" if q.random() < 0.5 else "68c890", 0.8, 0.06))
        c.drawRect(skia.Rect.MakeXYWH(w / 2 - 2.55, 0, 5.1, h), pt("dfe4f4"))
        c.drawRect(skia.Rect.MakeXYWH(w / 2 - 2.05, 0, 4.1, h), pt("38427a"))
        for i in range(12):
            c.drawRect(skia.Rect.MakeXYWH(w / 2 - 0.12, i * h / 12 + 0.5, 0.24, 1.4), pt("ffffff", 0.95))
        c.drawPath(rr(0.35, 0.35, w - 0.7, h - 0.7, 0.3), pt("e8f8e0", 0.8, 0.16))

    return f


def init4():
    if "bk" in _D:
        return _D
    D = _D
    tx = Tex(4096, 6200)
    tx.add("cov", 24.6, 31, V5.lastcov, 62)
    tx.add("lawn0", 24.6, 31, lawn(0), 40)
    tx.add("lawn1", 24.6, 31, lawn(1), 40)
    for i in range(3):
        tx.add(f"win{i}", 60, 28, V5.winart(i, i % 2), 9)
    w, h = FW / 2, FH / 2
    g = Geo()
    g.box((0, 0, 0.05), (FW, FH, 0.10), CVS, ch=0.03)
    q = rnd(4)
    for i in range(8):
        g.box((q.uniform(-0.05, 0.06), q.uniform(-0.05, 0.05), 0.125 + 0.05 * i), (FW * 0.95, FH * 0.96, 0.042), PGE)
    z = 0.53
    g.face([(-w * 0.955, -h * 0.965, z), (w * 0.955, -h * 0.965, z), (w * 0.955, h * 0.99, z), (-w * 0.955, h * 0.99, z)], GRS, tx.full("lawn0"))
    D["bk"] = g.done()
    g = Geo()  # крышка: шов вдоль x в нуле, лежит к нам, верх в +z
    g.box((0, -h, 0.05), (FW, FH, 0.10), CVS, ch=0.03)
    g.face([(-w + 0.03, -FH + 0.03, 0.104), (w - 0.03, -FH + 0.03, 0.104), (w - 0.03, -0.03, 0.104), (-w + 0.03, -0.03, 0.104)], CVR, tx.full("cov"))
    U = tx.full("lawn1")
    g.face([(w - 0.16, -FH + 0.16, -0.004), (-w + 0.16, -FH + 0.16, -0.004), (-w + 0.16, -0.05, -0.004), (w - 0.16, -0.05, -0.004)], GRS, [U[2], U[3], U[0], U[1]])
    for sx in (-1, 1):
        for y0, sy in ((-FH, 1), (0, -1)):
            f = [(sx * w, y0, 0.112), (sx * (w - 0.85), y0, 0.112), (sx * w, y0 + sy * 0.85, 0.112)]
            g.face(f if sx * sy < 0 else f[::-1], BRSC)
    D["cvr"] = g.done()
    V5._K.pop("gate", None)
    keep = {k: V5._K.pop(k) for k in [k for k in V5._K if isinstance(k, tuple) and k[0] == "villa"]}
    D["vil"] = [V5.villa(tx, v) for _, _, v in PLOT]
    for k in [k for k in V5._K if isinstance(k, tuple) and k[0] == "villa"]:
        V5._K.pop(k)
    V5._K.update(keep)
    D["gate"] = V5.gate(tx)
    g = Geo()  # ёлки по краям листа
    q = rnd(12)
    for i in range(34):
        s = -1 if i % 2 else 1
        y = -4.7 + 14.4 * (i // 2) / 16
        V5.fir(g, s * q.uniform(3.72, 3.92), y + q.uniform(-0.15, 0.15), q.uniform(0.9, 1.5), q.uniform(0.24, 0.34), V5.FIRS[i // 2 % 2])
    D["firs"] = g.done()
    import t01

    gt, gp = t01.desktop()
    sk, skp = night7()
    pl = Place(tx.done(), gt, gp, sk, skp, L=(-0.58, -0.44, 0.68), fog=(20, 34, 84, 60.0, 200.0, 1, 1), GW=np.full((256, 256), 255, "u1"), gw=(-100.0, 100.0, 256 / 200.0, 1.0), wet=0.12, hgt=8.0, dark=0.5)
    pl.tn = np.array([0.82, 0.84, 0.98])
    D["pl4"] = pl
    return D


SLM = at("последний кредит") + 0.06  # папка упала на стол


def s4(t):
    D = init4()
    X = Heap()
    n = t - SLM
    w = in_(t, T4 - 0.06, SLM, 1.6)
    z = 11.0 * (1 - w) if n < 0 else 0.30 * abs(sin(n * 14)) * exp(-n * 9)
    M = T_(0, 0, z) @ R_("z", -4 * (1 - w)) @ R_("x", 24 * (1 - w)) @ R_("y", -9 * (1 - w))
    X.add(D["bk"], M)
    k = io_(t, *OPEN)
    b = t - OPEN[1]
    a = 180 * k ** 1.15 + (4 * abs(sin(b * 12)) * exp(-b * 8) * -1 if b > 0 else 0)
    X.add(D["cvr"], M @ T_(0, FH / 2, 0.53 - 0.43 * k) @ R_("x", -a))
    if 0 < n < 0.7:
        q = rnd(5)
        for i in range(110):
            b_, k_, f = 2 * pi * i / 110 + q.uniform(-0.1, 0.1), q.uniform(0.6, 1.3), q.uniform(0.6, 1.3)
            u = n / 0.7
            e = 1 - (1 - u) ** 2.6
            x, y = max(-1, min(1, 1.35 * cos(b_))) * FW / 2, max(-1, min(1, 1.35 * sin(b_))) * FH / 2
            X.ball(SMK if i % 3 else SMKL, (x + 3.0 * e * k_ * cos(b_), y + 2.6 * e * k_ * sin(b_), 0.15 + 0.6 * u * f), 0.62 * f * (0.35 + e) * (1 - u) ** 0.6, (x, y, -0.5))
    ev = [(SLM, 0.30, 4.6)]
    fk = io_(t, OPEN[1] - 0.06, OPEN[1] + 0.35)
    if fk > 0:
        X.add(D["firs"], T_(0, 0, 0.45 - 0.35 * 0) @ S_(1, 1, max(fk, 0.01)))
    for i, ((x, y, v), a0) in enumerate(zip(PLOT, RISE)):
        kk = pop(t, a0, 0.32, 1.7)
        if kk > 0.01:
            z0 = 0.53 if y < 5 else 0.10
            sc = KV * (0.7 + 0.3 * min(kk, 1))
            X.add(D["vil"][i], T_(x, y, z0) @ S_(sc, sc, KV * kk))
            if i < 4:
                X.light((x, y - 1.6, z0 + 0.6), "ffb85c", 2.8, 0.75 * min(kk, 1))
        m = (t - a0) / 0.6
        if 0 < m < 1:
            q = rnd(40 + i)
            for j in range(22):
                f, r_ = 2 * pi * j / 22, 1.6 + 1.0 * (1 - (1 - m) ** 2.4) * q.uniform(0.7, 1.2)
                X.ball(SMKL if j % 3 else SMK, (x + r_ * cos(f), y + 0.8 * r_ * sin(f), 0.65 + 0.5 * m * q.uniform(0.5, 1.3)), 0.30 * q.uniform(0.6, 1.2) * (1 - m) ** 0.8)
        ev.append((a0 + 0.12, 0.03, 2.5))
    m = t - GATE
    if m > -0.26:
        z = 7.0 * (1 - in_(t, GATE - 0.26, GATE, 1.8)) if m < 0 else 0.16 * abs(sin(m * 15)) * exp(-m * 9)
        X.add(D["gate"], T_(0, -4.55, 0.53 + z) @ S_(0.232))
        X.light((0, -6.4, 3.0), "ffcf70", 4.5, 0.8)
        if 0 < m < 0.55:
            q = rnd(77)
            for s in (-1, 1):
                for j in range(16):
                    f = 2 * pi * j / 16
                    r_ = 0.3 + 0.9 * (1 - (1 - m / 0.55) ** 2.4)
                    X.ball(SMKL if j % 3 else SMK, (s * 2.0 + r_ * cos(f), -4.55 + r_ * sin(f), 0.62 + 0.5 * m), 0.24 * q.uniform(0.6, 1.2) * (1 - m / 0.55) ** 0.8)
        ev.append((GATE, 0.16, 4.0))
    X.light((-5.0, -6.0, 9.0), "ffd49a", 20.0, 0.50, (0.45, 0.50, -0.74), 0.40)
    u = io_(t, T4, OPEN[0] + 0.1)
    v = io_(t, OPEN[0] + 0.05, GATE - 0.05)
    y = io_(t, GATE - 0.1, T5 + 0.3)
    E = vlerp(vlerp((0.8, -8.6, 10.6), (0.0, -7.2, 9.9), u), (-1.3 + 1.3 * y, -12.0 + 1.5 * y, 5.6 - 2.2 * y), v)
    A = vlerp(vlerp((0, -0.4, 0.3), (0, -0.75, 0.2), u), (0, 0.2 - 1.2 * y, 0.75 + 1.05 * y), v)
    sh = shake(t, ev)
    return D["pl4"], X, (E + sh, A + sh * 0.6, mix(45, 46, v), mix(2.0 - 2.0 * u, -1.5 + 1.5 * y, v)), ((0, 2.0 * v, 0.8), 9.0 + 3 * v), None


# ------------------------------------------------------------ моё кресло — твоё
ARR = at("и моё кресло") + 0.40  # подъехало
FLP = at("твоё». Ради") + 0.04


def plate7():
    if "plq" not in _D:
        tx = V5.atlas()
        g = Geo()
        g.box((0, 0, 0), (0.44, 0.030, 0.155), V5.MAHS, ch=0.010)
        for s, n in ((1, "chief"), (-1, "you")):
            quad(g, (-0.208, -0.0165, -0.0725), (1, 0, 0), (0, 0, 1), 0.416, 0.145, V5.PLATE, tx.full(n), np.eye(4) if s > 0 else R_("x", 180))
        h = Geo()
        for s in (-1, 1):
            h.tube([(s * 0.245, 0, -0.10), (s * 0.245, 0, 0.0)], 0.009, V5.BRS, 10)
            h.lathe([(0.018, -0.014), (0.018, 0.014), (0, 0.014)], V5.BRS, T_(s * 0.236, 0, 0) @ R_("y", 90), 16)
        h.box((0, 0, -0.105), (0.52, 0.05, 0.018), V5.BRS, ch=0.005)
        _D["plq"], _D["plh"] = g.done(), h.done()
    return _D["plq"], _D["plh"]


def s5(t):
    pl = p5.inplace("t4b", (-0.38, -0.62, 0.74))
    X = Heap()
    office(X, t)
    k = cl((t - T5 + 0.10) / (ARR - T5 + 0.10))
    k = 1 - (1 - k) ** 1.7
    n = t - ARR
    y = mix(-5.15, -6.55, k)
    x = mix(0.85, 0.0, k) + 0.10 * sin(k * 5) * (1 - k)
    r = 180 + mix(-150, 0, k ** 0.8)
    rock = 0.0
    if n > 0:  # встало и качнулось
        y += -0.035 * sin(n * 15) * exp(-n * 6)
        rock = 5.0 * sin(n * 13) * exp(-n * 4.5)
        r += 3.0 * sin(n * 9) * exp(-n * 4)
    else:
        rock = -3.5 * (1 - k)
    M = T_(*L7(x, y, 0)) @ R_("z", r) @ R_("x", rock)
    seat(X, M)
    q, h = plate7()
    P = M @ T_(0, -0.36, 1.50) @ R_("z", 180) @ R_("x", -6)
    f = 180 * back(t, FLP - 0.06, FLP + 0.22, 1.7)
    X.add(h, P).add(q, P @ R_("x", f))
    if 0 < n < 0.6:  # пыль из-под роликов
        q_ = rnd(3)
        for i in range(80):
            a, g_ = 2 * pi * i / 80 + q_.uniform(-0.1, 0.1), q_.uniform(0.5, 1.5)
            u = n / 0.6
            e = 1 - (1 - u) ** 2.6
            X.ball(kab.SMK[i % 2], tuple(L7(x + (0.36 + 0.30 * e * g_) * cos(a), y + (0.36 + 0.26 * e * g_) * sin(a), 0.03 + 0.10 * u * g_)), 0.050 * g_ * (0.35 + e) * (1 - u) ** 0.8, tuple(L7(x + 0.4 * cos(a), y + 0.4 * sin(a), -0.1)))
    s = io_(t, ARR - 0.25, ARR + 0.15)
    X.light(L7(0.0, -7.5, 3.1), "ffe2b0", 3.6, 0.45 + 0.75 * s, (0.0, 0.30, -0.95), 0.74)
    X.light(L7(1.7, -7.0, 1.9), "8fb0ff", 2.4, 0.55)
    X.light(L7(-0.51, -3.24, 1.03), "ffe6b0", 1.2, 0.8)
    u = io_(t, ARR - 0.1, FLP + 0.35)
    E = L7(mix(-0.30, 0.0, u), mix(-8.60, -8.24, u), mix(0.98, 1.22, u))
    A = L7(mix(0.12, 0.0, u), mix(-6.2, -6.55, u), mix(0.98, 1.02, u))
    sh = shake(t, [(ARR, 0.012, 4.0), (FLP + 0.14, 0.008, 3.0)])
    v = (E + sh, A + sh, 46, mix(-2.5, 0.0, u))
    return [p5.far(v, 6.0), Near((pl, X, v, (L7(0, -6.2, 0.8), 2.6)), line=0.014, key=72)]


SHOTS = [(s1, T0, None), (s2, T2, ("рывок", 34, -6, 0.11)), (s3, T3, ("рывок", -34, 4, 0.11)), (s4, T4, None), (s5, T5, ("рывок", 0, -30, 0.11))]
TITLES = []
DUR = at("Ради него") - 0.06


def top(c, t):
    pass

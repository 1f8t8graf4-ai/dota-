"""Чистое 3D «Завтра»: улица та же, что в миксе mb.py, а Вадим, ты и шеф объёмные."""
import mb
from mb import *
import figura as F, stol
from vesy import STUD

_V = {}


# ------------------------------------------------------------ 1. удар ладонями в стекло
HIT1 = 0.10


def vad(X, t, lean, slam, M):
    """Вадим у водительской двери: ладони на стекле."""
    U0 = T_(0, 0, 0.92) @ R_("x", -lean) @ T_(0, 0, -0.92)
    inv = np.linalg.inv(U0)
    A = []
    for s in (-1, 1):
        w = np.array([s * 0.21, mix(0.18, 0.545, slam), mix(1.62, 1.24, slam) + 0.015 * s, 1.0])
        w = (inv @ w)[:3]
        A.append((s, w, inv[:3, :3] @ np.array([s * 0.12, 0.10, 1.0]), inv[:3, :3] @ np.array([0, -1.0, 0.1]), "four", (0.95, -0.2, -0.55)))
    return F.person(X, M, "grey", "fair", A, tilt=lean, spread=0.10, nod=6 + 5 * sin(t * 5.2) * math.exp(-abs(t - 0.4)), turn=-6 + 5 * sin(t * 1.9))


def s1(t):
    X = Heap()
    d = town(X)
    slam = 1.0 if t > HIT1 else in_(t, HIT1 - 0.16, HIT1, 2.0)
    n = t - HIT1
    rock = 1.1 * math.exp(-max(0, n) / 0.22) * sin(max(0, n) * 17) if n > 0 else 0
    M = drive(X, X0, 0.0, brake=0.35)
    lamplight(X, 0, 1)
    X.light((X0 - 3.0, -2.4, 2.9), "ffcf90", 7.5, 0.80)
    night.flow(X, t, seed=9, n=24, hole=(X0, 0, 14), eye=(X0, 0))
    sag = io_(t, Q["твой"], Q["друг"] + 0.2)
    vad(X, t, 17 + 5 * sag + rock, slam, T_(X0 - 1.44, 0.02, 0) @ R_("z", -90))
    E = key(t, [(0, (X0 - 1.95, -2.75, 0.40)), (0.7, (X0 - 2.35, -2.45, 0.70)), (1.6, (X0 - 2.85, -1.70, 1.30)), (2.7, (X0 - 2.62, -1.10, 1.72))])
    a = key(t, [(0, (X0 - 1.12, 0.0, 1.02)), (0.7, (X0 - 1.12, 0.05, 1.06)), (1.6, (X0 - 1.08, 0.10, 1.12)), (2.7, (X0 - 1.0, 0.16, 1.16))])
    s = shake(t, [(HIT1, 0.035, 6)])

    def over(c, view, z):
        if 0 < n < 0.5:  # вода с крыши и стекла
            for i, y in enumerate((-0.2, 0.25)):
                spray(c, view, z, n, (X0 - 0.86, y, 1.22), (-1, 0.2 * (1 - 2 * i), 0), n=int(120 * (1 - n / 0.5)), seed=5 + i, sp=3.0, life=0.30, a=0.8)
        rain(c, view, z, t, n=480, seed=1)

    return d["pl"], X, (E + s, a + s * 0.6, key1(t, [(0, 62), (1.6, 56), (2.7, 54)]), key1(t, [(0, -6), (1.6, 0), (2.7, 0)])), ((X0 - 0.5, 1, 1), 15.0), None, over


# ------------------------------------------------------------ 2. ты за рулём
def driver(X, t):
    M = T_(X0 - 0.43, 0.235, -0.515) @ R_("x", 7)
    A = [(s, (s * 0.165, 0.455, 1.32 + 0.004 * sin(t * 3 + s)), (0.0, 1, 0.35), (s * 0.5, -0.1, 1), "fist", (0.9, -0.2, -0.7)) for s in (-1, 1)]
    F.person(X, M, "navy", "dark", A, leg=False, bottom=0.90, nod=1.5 * sin(t * 1.6), turn=4 + 7 * sin(t * 0.9))


def s2(t):
    pl, X, cam, sd, lamp, _ = mb.s2(t)
    driver(X, t)

    def over(c, view, z):  # капли на лобовом стекле
        for i, (a_, b_, r, v, _) in enumerate(mb._D):
            u_ = (b_ + (0.10 * v * t if i % 4 == 0 else 0)) % 1.0
            x, y, dd = p2(view, z, (X0 + mix(-0.70, 0.70, a_) * mix(1, 0.8, u_), 0.44 + 0.68 * (1 - u_), 0.98 + 0.38 * u_))
            if dd > 0.3 and x > 600:
                R_d = (0.0022 + 0.0040 * r * r) * view.F / z / dd
                c.drawPath(ell(float(x), float(y), R_d, R_d * 1.15), pt("cfe0ff", 0.38))
                c.drawPath(ell(float(x - R_d * 0.3), float(y - R_d * 0.35), R_d * 0.35), pt("ffffff", 0.85))

    return pl, X, cam, sd, lamp, over


# ------------------------------------------------------------ 3. газ: Вадим остаётся
def s3(t):
    keep, mb.puffs = mb.puffs, lambda *a, **k: None  # дым свой: мельче, машину не закрывает
    r = mb.s3(t)
    mb.puffs = keep
    for sx in (-1, 1):
        puffs(r[1], t, lambda b, sx=sx: (X0 + sx * 0.80, run3(b) - 1.9, 0.14), (0.35 * sx, -1, 0), T3 + 0.1, 8.0, n=16, seed=5 + sx, r=0.13 if sx < 0 else 0.21, life=0.6)
    r[1].light((X0 - 4.2, -5.4, 3.0), "ffcf90", 8.0, 0.75)
    pl, X, cam, sd, lamp, _ = r
    if t > TG:
        E = key(t, [(TG, (X0 - 2.30, -3.10, 0.40)), (TG + 0.20, (X0 - 1.45, -5.0, 0.80)), (TG + 0.55, (X0 - 1.25, -8.9, 1.45)), (8.1, (X0 - 1.15, -8.5, 1.55))])
        a = key(t, [(TG, (X0 - 0.80, -1.10, 0.52)), (TG + 0.20, (X0 - 0.75, 1.5, 0.75)), (TG + 0.55, (X0 - 0.55, 7.0, 1.30)), (8.1, (X0 - 0.45, 12.0, 1.35))])
        s = shake(t, [(TG, 0.03, 7)])
        cam = (E + s, a + s * 0.5, cam[2], cam[3])
    y = run3(t)
    k = io_(t, TG, TG + 0.5)
    PS = ps = []
    if t > TG - 0.15:  # бежит следом и не догоняет
        v = max(0.0, t - TG - 0.08)
        st = 1 - math.exp(-v / 0.16)
        yv = -5.3 + 3.9 * (v - 0.16 * st)
        if st < 0.02:
            F.person(X, T_(X0 - 2.45, yv, 0), "grey", "fair", F.HANG, tilt=5, spread=0.06, nod=2)
        else:
            F.run(X, T_(X0 - 2.45 + 0.25 * v, yv, 0) @ R_("z", -5), 0.05 + 2.05 * (v - 0.16 * st), tilt=6 + 9 * st, reach=io_(t, TG + 0.10, TG + 0.40), A=0.42 * (0.3 + 0.7 * st))
            for i in range(4):  # брызги из-под ног
                b_ = TG + 0.30 + 0.245 * i
                if 0 < t - b_ < 0.30:
                    PS.append((t - b_, X0 - 2.45 + 0.09 * (-1) ** i, -5.3 + 3.9 * (b_ - TG - 0.24)))

    def over(c, view, z):
        g = cl((t - T3 - 0.16) / 0.12)
        if g > 0:
            for sx, sd_ in ((-1, 2), (1, 3)):
                spray(c, view, z, t, (X0 + sx * 0.82, y - 1.62, 0.03), (0.12 * sx, -1, 0), n=int(230 * g), seed=sd_, sp=5.2, life=0.42, a=0.75 * (1 - 0.7 * k))
        for i, (u, x_, y_) in enumerate(ps):
            spray(c, view, z, u, (x_, y_, 0.03), (0.1, -1, 0), n=int(70 * (1 - u / 0.3)), seed=8 + i, sp=2.6, life=0.30, a=0.75)
        rain(c, view, z, t, n=420, seed=1)

    return pl, X, cam, sd, lamp, over


# ------------------------------------------------------------ 6. ты у окна
def s6(t):
    pl, X, cam, sd, lamp, _ = mb.s6(t)
    F.person(X, T_(*(O6 + np.array([0.78, -0.50, 0.0]))) @ R_("z", 8) @ S_(1.02), "navy", "dark", F.POCKET, spread=0.05, nod=-3 - 5 * io_(t, Q["видно"], Q["видно"] + 0.8), turn=8 - 14 * io_(t, Q["видно"], Q["видно"] + 0.6))
    X.light(O6 + np.array([1.9, -2.2, 2.6]), "ffd8a0", 4.5, 0.65)
    return pl, X, cam, sd, lamp, None


# ------------------------------------------------------------ 7. кресло шефа
CIG = mat2("a8623c", "7a4428", "3c2018", "1a0c0c", "ffc890", "b0683c", hard=0, hiw=0.6)
FIRE = lum("ff7a3a", 1.0)
LTH = mat2("5a4058", "342036", "160c1c", "07040a", "ffc8a0", "6a4a66", hard=0, hiw=0.95)


def chair():
    """Кресло шефа в полный рост: стёганая спинка к нам, латунь, колёсики. Смотрит в +y."""
    if "chair" in _V:
        return _V["chair"]
    g = Geo()
    P = rooms.pillow
    P(g, (0.78, 0.74, 0.20), LTH, T_(0, 0.02, 0.53), 4.0)
    P(g, (0.80, 0.24, 0.92), LTH, T_(0, -0.36, 1.03) @ R_("x", 7), 4.6)
    back = lambda U, V_: (np.stack([-U, -0.36 - 0.123 - 0.018 * np.cos(np.clip(U / 0.40, -1, 1) * pi / 2) + (V_ - 0.5) * 0.10, 0.65 + 0.74 * V_], -1), np.broadcast_to(un([0, -1.0, -0.12]), (*U.shape, 3)))
    rooms.quilt(g, back, 0.66, 0.86, LTH, s=0.165, amp=0.030)
    for s in (-1, 1):
        P(g, (0.17, 0.66, 0.15), LTH, T_(s * 0.44, 0.02, 0.83), 4.0)
        g.box((s * 0.44, 0.05, 0.66), (0.05, 0.40, 0.22), STUD, ch=0.01)
        P(g, (0.17, 0.30, 0.52), LTH, T_(s * 0.40, -0.24, 1.20) @ R_("z", s * 12), 4.0)
    g.lathe([(0.055, 0.12), (0.055, 0.44)], STUD, None, 14)
    for i in range(5):
        a = i * 2 * pi / 5 + 0.3
        g.tube([(0, 0, 0.16), (0.36 * cos(a), 0.36 * sin(a), 0.09)], 0.030, STUD, 8)
        g.lathe([(0.045, -0.02), (0.045, 0.02)], LTH, T_(0.38 * cos(a), 0.38 * sin(a), 0.045) @ R_("y", 90), 12)
    _V["chair"] = g.done()
    return _V["chair"]


def s7(t):
    pl, X, cam, sd, lamp, _ = mb.s7(t)
    sw = 40 - 14 * io_(t, Q["вторую"], Q["половину"] + 0.6)
    u = io_(t, T7 - 0.4, 20.2)
    E = O7 + vlerp((-0.85, -6.7, 1.70), (-0.12, -4.75, 1.62), u)
    cam = (E, E + np.array([2.0, 60.0, -5.5]), 50, 0)
    M = T_(*(O7 + np.array([0.74, -1.75, 0.03]))) @ R_("z", sw)
    X.add(chair(), M)
    lift = io_(t, Q["вторую"] + 0.15, Q["половину"] + 0.25)  # подносит сигару
    A = [(-1, vlerp((-0.44, 0.24, 1.150), (-0.40, 0.36, 1.32), lift), (-0.1, 1, 0.15 + 0.5 * lift), (-0.3, 0, 1), "two", (1.0, -0.4, -0.3)), (1, (0.43, 0.24, 1.15), (0.1, 1, 0.1), (0.3, 0, 1), "relax", (1.0, -0.4, -0.3))]
    U, H_ = F.person(X, M @ T_(0, -0.13, -0.19), "black", "grey", A, leg=False, bottom=0.90, tilt=-6, turn=6 * sin(t * 1.1) + 8)
    c0 = vlerp((-0.452, 0.335, 1.175), (-0.415, 0.445, 1.385), lift)
    g = Geo()
    g.tube([c0, c0 + np.array([-0.075, 0.055, 0.055])], 0.0125, CIG, 10)
    g.tube([c0 + np.array([-0.075, 0.055, 0.055]), c0 + np.array([-0.086, 0.063, 0.063])], 0.0130, FIRE, 10)
    X.add(g.done(), U)
    tip = (U @ np.array([*(c0 + np.array([-0.088, 0.065, 0.075])), 1.0]))[:3]
    q = rnd(12).random((9, 4))
    for i in range(9):  # дым сигары
        u = (t * 0.55 + i / 9) % 1.0
        X.ball(PUFF[i % 2], tip + np.array([0.05 * sin(u * 7 + i) + 0.05 * u, 0.03 * cos(u * 5 + i), 0.62 * u]), 0.012 + 0.040 * sin(pi * min(1, u * 1.15)) ** 0.8)
    return pl, X, cam, sd, lamp, None


SHOTS = [(s1, *mb.SHOTS[0][1:]), (s2, *mb.SHOTS[1][1:]), (s3, *mb.SHOTS[2][1:]), *mb.SHOTS[3:5], (s6, *mb.SHOTS[5][1:]), (s7, *mb.SHOTS[6][1:])]

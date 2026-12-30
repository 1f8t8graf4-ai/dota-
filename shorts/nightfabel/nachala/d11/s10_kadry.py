"""Сцена 10, предметы между лицами (30.12): Юля вошла в кадр → отодвинула пачку денег → бейдж → переписка → вывеска → смыл грим → дверь → ладошка с сотней → браслет.
Человек показан раз коротко и живо, дальше говорят вещи."""
from obsch14 import *
import bolnitsa14, bolnitsa11 as BO, lesha11 as LE, lesha13, yulya11 as YU, yulya14 as YU14, kozha11 as Zh, dengi as DG, iphone14 as IP
import bolnitsa11
from forma import grid, rbox
from hvat14 import Hvat, korob

EK = dict(ch2=IP.chat(2), pe1=IP.chat(2, 1), pe2=IP.chat(2, 2), ch3=IP.chat(3, 3), ch4=IP.chat(4))
kist10.POZY.setdefault("gorst14", dict(index=(1, 20, 24, 14), middle=(0, 22, 26, 14), ring=(-1, 24, 28, 16), little=(-3, 28, 30, 16), thumb=(-14, 14, 4, 14, 12)))
kist10.POZY.setdefault("stop14", dict(index=(4, 6, 8, 4), middle=(0, 4, 6, 4), ring=(-3, 6, 8, 5), little=(-8, 10, 10, 6), thumb=(-22, 12, 2, 10, 8)))
kist10.POZY.setdefault("ladon_l14", dict(index=(5, 4, 12, 8), middle=(0, 6, 14, 9), ring=(-5, 9, 16, 10), little=(-11, 13, 18, 12), thumb=(14, 4, 4, 14, 16)))
kist10.POZY.setdefault("ladoshka14", dict(index=(5, -6, 3, 2), middle=(0, -6, 3, 2), ring=(-5, -5, 4, 2), little=(-11, -2, 5, 3), thumb=(26, -20, -6, 2, 2)))
_N = {}


def kupyura(f, nu=26, nv=6):
    """Сотня по любой поверхности f(u, v) → x, y, z: лицо и изнанка."""
    tx, g = BO._Q["tx"], Geo()
    for nm, d, fl in (("bill", 0.0002, False), ("billb", -0.0002, True)):
        x, y, k, w, h = tx.r[nm]
        uv = (x, y + h * k, w * k, -h * k) if not fl else (x + w * k, y + h * k, -w * k, -h * k)

        def F(u, v, d=d):
            x_, y_, z_ = f(u, v)
            return x_, y_, z_ + d

        grid(g, F, nu, nv, DG.BILLM, uv=uv, flip=fl)
    return g.done()


def yul(t, yaw, nod, tilt, look, lookY=0.0, ulyb=1.0, x=0.02, y=0.60, z=1.40, lean=1.0, mg=(), ruki=True, wi=0.0, brow=0.0):
    op = 0.47 * (1 - 0.95 * min(1, max([gorb(t, a, a + 0.17) for a in mg] or [0])))
    P = dict(look=look, lookY=lookY, open=op, mouth="ulyb", wi=wi, by=-0.18 - 0.12 * brow, bi=-0.18, bo=0.06, browUp=0.0)
    m = Obem("yulya", np.array([x, y, z + 0.0014 * sin(2.3 * t)]), P, lean=lean, roll=-1.5, yaw=yaw, nod=nod, tilt=tilt, k=0.94, L=(-0.70, -0.55, 0.46))
    if ruki:
        for s in (1, -1):
            m.ruka(s, np.array([x + s * 0.176, y - 0.02, z - 0.56]), [("relax", 1.0)], un(np.array([0.0, -0.10, -1.0])), un(np.array([s * 1.0, -0.2, 0.0])), None, (s * 0.6, 0.7, -0.2))
    return m


def svet_u(*Q):
    for q in Q:
        q.light((0.75, 1.55, 2.0), "ffe6c0", 2.2, 1.2), q.light((-0.85, 1.35, 1.9), "bfe4ff", 1.9, 0.6)


def fon_u(v, soft, dim=0.80):
    BO._Q["день"].bias = max(BO._Q["день"].bias, 0.05)  # иначе по полу ползёт сетка собственной тени
    H_ = Kucha()
    H_.add(BO._Q["вход"])
    return Far((BO._Q["день"], H_, v, ((0, 2.6, 1.6), 5.0)), soft=soft, dim=dim)


# ------------------------------------------------------------ А: обернулась на тебя
def ka(t):
    a = io_(t, 0.08, 0.72)
    b = io_(t, 0.62, 1.10)
    m = yul(t, mix(-58, 7, a), mix(6, -2, a) + 3.5 * gorb(t, 0.75, 1.35), mix(3, -6, a) - 2.5 * b, mix(-0.5, 0.0, io_(t, 0.0, 0.42)), 0.02, mg=(0.30,), wi=0.35 * b, brow=b, lean=mix(-3, 3, a))
    X = Kucha()
    m.v_scenu(X), YU.pryadi(X, m, t), YU14.nadet(m, BO._Q["tx"], X)
    svet_u(X)
    d = 0.05 * io_(t, 0, 1.5)
    v = (np.array([0.10 - 0.05 * a, -0.62 + d, 1.45]), np.array([0.030, 0.60, 1.405]), 23.0, 1.2 * (1 - a))
    kino.look(vin=0.28, con=0.16, sat=1.06, bloom=0.07)
    return [fon_u(v, 2.6), BO.sl(BO._Q["лицо день"], X, v, m, ("юля10а", t), ((0, 0.6, 1.3), 0.6), key=861)]


# ------------------------------------------------------------ Б: пачка денег ей не нужна
def _pachka():
    if "п" not in _N:
        g = DG.bundle.__wrapped__ if hasattr(DG.bundle, "__wrapped__") else None
        _N["п"] = Sa.init()["пачка"]
    return _N["п"]


def hv_pachka():
    """Твоя правая держит пачку за ближний край: четыре пальца снизу, большой сверху. Пачка вдоль y."""
    if "хп" not in _N:
        _N["хп"] = Hvat("пачка10", -1, np.array([0.012, -0.150, -0.030]), np.array([-0.10, 0.99, 0.10]), np.array([0.10, 0.10, -1.0]), korob(2 * DG.BB, 2 * DG.BA, DG.BH * 1.05, T_(0, 0, DG.BH * 0.55), 0.002), razv=(4, 1, -2, -6))
    return _N["хп"]


def kb(t, T0):
    n = t - T0
    a = 1 - (1 - cl(n / 0.34)) ** 3  # сунул
    b = io_(n, 0.36, 0.66)  # её ладонь легла
    c_ = in_(n, 0.72, 1.62, 1.5)  # отодвинула
    tr = 0.0016 * sin(21 * n) * b * (1 - c_)
    E = np.array([0.03, -0.72, 1.44])
    v = (E, np.array([0.018, -0.02, 1.086 - 0.02 * c_]), 24.5, -1.0)
    MP = T_(0.030 + 0.05 * c_ + tr, mix(-0.42, -0.110, a) - 0.105 * c_, mix(1.02, 1.150, a) - 0.085 * c_) @ R_("z", 6 + 16 * c_) @ R_("x", 13 - 16 * c_) @ R_("y", -4 + 10 * c_)
    m = yul(t, 4, 6, -4, 0.0, 0.2, mg=(T0 + 0.9,), lean=1 + 3 * b, ruki=False)
    m.ruka(1, np.array([0.225, 0.58, 0.82]), [("relax", 1.0)], un(np.array([0.0, -0.10, -1.0])), un(np.array([1.0, -0.2, 0.0])), None, (0.6, 0.7, -0.2))
    kr = (MP @ np.array([0, DG.BA, DG.BH * 0.5, 1]))[:3]  # дальний торец пачки: в него упирается ладонь
    f, bk = un(np.array([0.34, -0.10, 0.93])), un(np.array([0.05, 1.0, 0.10]))
    W1 = kr - f * 0.078 + bk * 0.0135
    m.ruka(-1, vlerp(np.array([-0.18, 0.20, 0.98]), W1, b), [("relax", 1 - b), ("stop14", b)] if b < 1 else [("stop14", 1.0)], f, bk, None, (-0.7, 0.5, -0.6))
    X, R = Kucha(), Kucha()
    m.v_scenu(X), YU.pryadi(X, m, t), YU14.nadet(m, BO._Q["tx"], X)
    R.add(_pachka()[0], MP @ R_("z", 90))
    # одна сотня съехала с пачки и падает
    q = n - 0.98
    if q > 0:
        S = MP @ T_(0.012 + 0.10 * q, -0.01, DG.BH * 1.2) if q < 0.12 else T_(0.075 + 0.16 * q, -0.20 - 0.06 * q, 1.150 - 0.9 * q * q - 0.10 * q) @ R_("z", 14 + 60 * q) @ R_("y", 20 + 150 * q) @ R_("x", 40 * sin(7 * q))
        X.add(kupyura(lambda u, w: ((w - 0.5) * 0.066, (u - 0.5) * 0.156, 0.010 * np.sin(2.6 * u + 5 * q) + 0.0 * w)), S)
    h = hv_pachka()
    mm = pov(E, dz=-0.26, dy=-0.02, lean=6)
    h.ruka(mm, MP, (0.8, -0.3, -0.5))
    mm.v_scenu(R)
    svet_u(X)
    R.light((-0.5, -0.8, 1.9), "fff0dc", 1.6, 0.55), R.light((0.7, 0.4, 1.6), "ffce94", 1.2, 0.5)
    kino.look(vin=0.32, con=0.16, sat=1.06, bloom=0.05)
    return [fon_u(v, 5.0, 0.7), BO.sl(BO._Q["лицо день"], X, v, m, ("юля10б", t), ((0, 0.4, 1.1), 0.7), key=862), v_sloy(Sa.init()["pl"], R, v, (tuple(MP[:3, 3]), 0.4), 863, L=(-0.55, -0.55, 0.63))]


# ------------------------------------------------------------ В: бейдж
VYAZ = mat2("a98ad4", "8c70ba", "594490", "2c2050", "e4d4ff", "6c54a0", hard=0, hiw=0.0, line=0.0)


def vyazka(m, x0=-7.5, x1=13.2, y0=4.5, y1=43.0, n=9, px=0.80, py=0.56):
    """Полотно петля за петлей: столбики «ёлочкой», поверх формы груди с косами. Только для крупного плана."""
    if "в" not in _N:
        import cv2
        Pf = Ob._forma_kostyuma("yulya", m.P)[0].astype("f4")
        r = np.nonzero((Pf[:, 110, 1] > y0) & (Pf[:, 110, 1] < y1))[0]
        X_ = Pf[r[len(r) // 2], :, 0]
        q = np.nonzero((X_ > x0) & (X_ < x1))[0]
        I, J = np.meshgrid(np.linspace(r[0], r[-1], int((y1 - y0) / py * n)), np.linspace(q[0], q[-1], int((x1 - x0) / px * n)), indexing="ij")
        P = cv2.remap(Pf, J.astype("f4"), I.astype("f4"), cv2.INTER_CUBIC).astype("f8")
        N = Ob._norm(cv2.GaussianBlur(P.astype("f4"), (0, 0), 4).astype("f8"))
        if N[N.shape[0] // 2, N.shape[1] // 2, 2] < 0:
            N = -N
        sx = (P[..., 0] / px) % 1.0 * 2 - 1
        w = np.clip(1 - ((np.abs(sx) - 0.5) / 0.52) ** 2, 0, 1) ** 0.5
        ph = P[..., 1] / py + 0.95 * np.abs(sx)
        h = w * (0.45 + 0.55 * np.abs(np.sin(np.pi * ph)) ** 0.7)
        kr_ = np.clip((P[..., 0] - (x0 - 0.2)) / 1.5, 0, 1) * np.clip((12.6 - P[..., 0]) / 1.5, 0, 1)  # к бокам полотно уходит под свитер: рваного края нет
        P = P + N * (-0.35 + (0.38 + 0.17 * h) * np.clip(kr_ * 2.5, 0, 1))[..., None]
        N = Ob._norm(np.cross(np.gradient(P, axis=0), np.gradient(P, axis=1)))
        if N[..., 2].mean() < 0:
            N = -N
        a, b = P.shape[:2]
        k = (np.arange(a - 1)[:, None] * b + np.arange(b - 1)).ravel()
        g = Geo()
        T = np.concatenate([np.stack([k, k + b, k + b + 1], 1), np.stack([k, k + b + 1, k + 1], 1)])
        t0 = T[len(T) // 4]
        Q = P.reshape(-1, 3)
        if np.cross(Q[t0[1]] - Q[t0[0]], Q[t0[2]] - Q[t0[0]]) @ N.reshape(-1, 3)[t0[0]] < 0:
            T = T[:, ::-1]
        g.add(Q, T, VYAZ, N.reshape(-1, 3), None, None)
        _N["в"] = g.done()
    return _N["в"]


def kv(t, T0, T1):
    n = t - T0
    u = io_(t, T0, T1)
    m = yul(t, 10, -2, -5, 0.0, ruki=False, lean=1 + 1.4 * sin(2.1 * n))
    m.ruka(1, np.array([0.225, 0.58, 0.82]), [("relax", 1.0)], un(np.array([0.0, -0.10, -1.0])), un(np.array([1.0, -0.2, 0.0])), None, (0.6, 0.7, -0.2))
    X = Kucha()
    m.v_scenu(X), YU.pryadi(X, m, t), YU14.nadet(m, BO._Q["tx"], X)
    X.add(vyazka(m), m.B)
    B = m.beydzh
    p, nn, up = B[:3, 3], B[:3, 2], B[:3, 1]
    sx = B[:3, 0]
    # пальцы поправили бейдж за угол и отпустили
    h = 1 - io_(n, 0.40, 0.80)
    if h > 0.01:
        f, bk = un(sx * 0.80 + up * 0.55 - nn * 0.24), un(-sx * 0.30 + up * 0.30 + nn * 0.90)
        tip = p - sx * 0.036 + up * 0.004 * sin(14 * n) * h + nn * 0.004
        m2_ = yul(t, 10, -2, -5, 0.0, ruki=False)
        m2_.tolko = True
        m2_.ruka(-1, tip - f * 0.150 + bk * 0.030 + (-sx * 0.10 - up * 0.12 + nn * 0.06) * (1 - h), [("shchepot14", 1.0)], f, bk, None, (-0.7, 0.2, -0.6))
        m2_.v_scenu(X)
    X.light(tuple(p + nn * 0.5 + np.array([-0.4, 0, 0.35])), "fff0dc", 0.9, 0.55), X.light(tuple(p + np.array([0.5, -0.1, 0.2])), "ff9c6c", 0.7, 0.45)
    nn = un(nn * 0.35 + m.f * 0.65 + np.array([0, 0, 0.10]))  # смотрим на бейдж прямо, а не вдоль тела
    E = p + nn * mix(0.36, 0.29, u) + sx * mix(0.075, -0.02, u) + up * 0.018
    v = (E, p + up * 0.002 - sx * 0.004, 17.5, mix(-7, -2, u))
    kino.look(vin=0.34, con=0.14, sat=1.06, bloom=0.06)
    return [fon_u(v, 6.0, 0.6), BO.sl(BO._Q["лицо день"], X, v, m, ("юля10в", t), (tuple(p), 0.35), key=864)]


# ------------------------------------------------------------ Г: переписка
def stol_noch(c):
    """За телефоном ночь: размытые огни города за окном."""
    c.drawPaint(pt(sh=lin(0, 0, 0, 1920, ["141830", "2c2444", "181424"])))
    q = np.random.default_rng(12)
    for i in range(46):
        x, y, r = q.uniform(0, 1080), 1150 - abs(q.normal(0, 330)), q.uniform(18, 62)
        k = ("ffb464", "ff7c54", "6ca4ff", "ffe0a0", "c86cff")[int(q.integers(5))]
        c.drawCircle(x, y, r, pt(k, q.uniform(0.10, 0.34), blur=7)), c.drawCircle(x, y, r, pt(k, 0.16, 2.5, blur=3))
    c.drawRect(skia.Rect.MakeXYWH(0, 1240, 1080, 680), pt("0c0a14", 0.75, blur=60))


def kg(t, T0):
    IP.mesto("чат", EK)
    n = t - T0
    e = "ch2" if n < 0.22 else "pe1" if n < 0.42 else "pe2" if n < 0.60 else "ch3" if n < 0.92 else "ch4"
    z = io_(n, 0.0, 1.35)
    M = T_(0.0, 0.0, 1.0) @ R_("z", -5 + 3 * z) @ R_("x", -9 + 0.6 * sin(3 * n)) @ R_("y", 2.5)
    R = Kucha()
    R.add(IP.telefon("чат", e), M)
    h = IP.v_ruke(-1)
    E = np.array([0.005, -0.300 + 0.025 * z, 1.045])
    mm = pov(E + np.array([0.10, -0.10, 0.20]), dz=-0.20, dy=-0.10, lean=6)
    h.ruka(mm, M, (0.7, -0.4, -0.7))
    mm.v_scenu(R)
    R.light(tuple((M @ np.array([0, -0.13, 0.03, 1]))[:3]), "a8c4ff", 0.35, 0.55), R.light((0.35, 0.10, 1.30), "ffa860", 0.7, 0.9)
    v = (E, np.array([0.004, 0.0, 0.990]), 22.5, 1.0)
    kino.look(vin=0.36, con=0.14, sat=1.06, bloom=0.12)
    pl = IP.mesto("чат", EK)
    return [stol_noch, v_sloy(pl, R, v, ((0, 0, 1.0), 0.22), 865, L=(-0.5, -0.5, 0.75), line=0.0025)]


# ------------------------------------------------------------ И: смываешь грим
def kapli(seed, n, t, x0, y0, z0, sx, sy, vz, dl=0.5, mats=None):
    """Капли: падают из места (x0, y0, z0), у каждой свой миг."""
    g, q = Geo(), np.random.default_rng(seed)
    g.box((0, 0, -9.0), (0.001, 0.001, 0.001), mats[0])  # пока капель нет, сетка не пустая
    for i in range(n):
        a, b, c_, d, r, k = q.uniform(-1, 1), q.uniform(-1, 1), q.uniform(-1, 1), q.uniform(0, dl), q.uniform(0.0016, 0.0042), int(q.integers(len(mats)))
        u = t - d
        if u < 0 or u > 0.6:
            continue
        p = (x0 + sx * (a + 1.6 * a * u), y0 + sy * (b + 1.2 * b * u), z0 + 0.02 * c_ + vz * (0.5 + 0.5 * abs(c_)) * u - 4.9 * u * u)
        if p[2] < 0.735:
            continue
        g.lathe([(r * sin(x), -r * (1.5 if x > pi / 2 else 1.0) * cos(x)) for x in np.linspace(0, pi, 8)], mats[k], T_(*p), 10, 60)
    return g.done()


def ki(t, T0, s10):
    """Ладони набрали воды, умылся, с лица течёт красное и синее."""
    n = t - T0
    a = io_(n, 0.40, 0.72)  # к лицу
    b = io_(n, 0.86, 1.20)  # от лица
    q = a * (1 - b)
    E = np.array([0.0, -0.16 + 0.03 * q, 1.42 - 0.05 * q])
    v = (E, np.array([0.0, mix(0.27, 0.24, q), 0.90]), 47.0, 1.5 * sin(2.4 * n))
    pl = BO._Q["каф"]
    X, Y, R = Kucha(), Kucha(), Kucha()
    X.add(BO._Q["дверь"], T_(0.2, -0.12, 0)).add(s10._V["пол туалета"])
    Y.add(s10._V["раковина"]), Y.add(s10.zavitki(2.6 * t)), Y.add(BO._Q["нос"], T_(-0.235, 0.105, 0.885))
    c0 = vlerp(np.array([0.0, 0.262, 0.955 + 0.004 * sin(18 * n)]), np.array([0.0, 0.045, 1.285]), q)
    m = pov(E, dz=-0.26, dy=-0.10, lean=12)
    for sd in (1, -1):
        s = -1 if sd == 1 else 1
        f = un(vlerp(np.array([-s * 0.52, 0.84, -0.10]), np.array([-s * 0.50, 0.42, 0.70]), q))
        bk = un(vlerp(np.array([s * 0.42, 0.05, -0.90]), np.array([s * 0.35, 0.88, -0.30]), q))
        W = c0 - f * 0.098 + np.array([s * 0.022, 0, 0]) + bk * 0.030 + np.array([0.004 * sin(19 * n + s), 0.003 * sin(23 * n), 0]) * (1 - q)
        m.ruka(sd, W, [("gorst14", 1.0)], f, bk, None, (s * 0.8, -0.2, -0.6))
    m.v_scenu(R)
    R.add(s10._V["струя"])
    if q < 0.25:  # вода в ладонях
        g = Geo()
        g.lathe([(0, 0.0), (0.022, 0.0004), (0.034, 0.0012)], s10.VODA, T_(c0[0], c0[1] + 0.012, c0[2] + 0.006) @ np.diag([1.0, 1.25, 1, 1]), 30, 60)
        R.add(g.done())
    ms = (s10.KRV, s10.KBV, s10.VODA, s10.KZV)
    R.add(kapli(3, 26, n, 0.0, 0.28, 0.96, 0.05, 0.05, 0.7, 0.45, (s10.VODA,)))
    if n > 0.62:
        R.add(kapli(7, 46, n - 0.62, 0.0, 0.10, 1.22, 0.07, 0.05, -0.2, 0.75, ms))
    for Q in (X, Y, R):
        Q.light((-0.6, -0.2, 1.9), "fff0dc", 2.0, 0.28), Q.light((0.7, 0.2, 1.6), "9cc8ff", 1.5, 0.45)
    kino.look(vin=0.34, con=0.16, sat=1.06, bloom=0.08)
    k_ = ((0, 0.2, 1.0), 0.8)
    L = [Far((pl, X, v, ((0, 0.6, 1.2), 1.6)), soft=2.0, dim=0.85), Near((pl, Y, v, k_), line=0.004, key=866), v_sloy(pl, R, v, k_, 867, L=(-0.5, -0.5, 0.75))]
    if n > 0.60:
        L.append(lambda c: potoki(c, n - 0.60))
    return L


def potoki(c, n):
    """Вода с краской течёт по глазам: полосы сверху вниз, с каплей на конце."""
    q = np.random.default_rng(5)
    k = (1 - io_(n, 0.62, 1.02))
    c.drawPaint(pt("c8dcec", 0.20 * io_(n, 0, 0.10) * (1 - io_(n, 0.25, 0.7))))
    for i in range(17):
        x, w, d, vv = q.uniform(0, 1080), q.uniform(16, 60), q.uniform(0, 0.24), q.uniform(2300, 4600)
        col = ("e04450", "5c84e0", "f4f0ec", "e04450", "ecc060")[i % 5]
        u = n - d
        if u <= 0:
            continue
        y1 = min(2300.0, vv * u)
        y0 = max(-60.0, vv * (u - 0.34))
        xs = lambda y: x + 14 * sin(y / 170 + i) + 6 * sin(y / 61 + 2 * i)
        Y_ = np.linspace(y0, y1, 26)
        r = lambda y: w * (0.30 + 0.70 * ((y - y0) / max(1.0, y1 - y0)) ** 1.6)
        P = [(xs(y) - r(y) / 2, y) for y in Y_] + [(xs(y1) + w / 2 * sin(a), y1 + w * 0.62 * cos(a)) for a in np.linspace(-pi / 2, pi / 2, 9)] + [(xs(y) + r(y) / 2, y) for y in Y_[::-1]]
        c.drawPath(kit.poly(P), pt(col, 0.42 * k, blur=1.6)), c.drawPath(kit.poly(P), pt("ffffff", 0.20 * k, 2.0, blur=1.2))
        c.drawPath(ell(xs(y1) - w * 0.14, y1 - w * 0.05, w * 0.10, w * 0.22), pt("ffffff", 0.65 * k))


# ------------------------------------------------------------ Л: его ладошка
def kl(t, T0, T1):
    """Свет сверху: на детской ладони твой красный нос и сотня, за которой ты нагнулся. Отдаёт как зарплату."""
    n = t - T0
    a = io_(n, 0.55, 1.35)  # протянул ближе
    P = dict(look=0.02, lookY=-0.1, open=0.46, mouth="ulyb", by=-0.2, bi=-0.05, bo=0.05, browUp=0.0)
    m = Obem("lesha", np.array([0.115, 0.40, 1.080]), P, lean=3, roll=5, yaw=-5, nod=-3, tilt=5, k=0.90, L=(-0.70, -0.55, 0.46))
    m.ruka(-1, np.array([-0.055, 0.405, 0.700]), [("relax", 1.0)], un(np.array([0.0, -0.10, -1.0])), un(np.array([-1.0, -0.2, 0.0])), None, (-0.4, 0.8, -0.2), r=(0.049, 0.043, 0.036))
    f, b = un(np.array([-0.42, -0.90, 0.06])), un(np.array([0.04, 0.05, -1.0]))
    W = np.array([0.165, 0.170 - 0.060 * a, 0.955 + 0.030 * a + 0.0016 * sin(5 * n)])
    m.ruka(1, W, [("ladon_l14", 1.0)], f, b, None, (0.6, 0.4, -0.7), r=(0.049, 0.043, 0.036))
    X = Kucha()
    m.v_scenu(X), LE.maska(X, m)
    X.add(_pol()).add(BO._Q["дверь"]).add(lesha13.shtany(), T_(0.078, 0.425, 0))
    for g_, M_ in _tapki():
        X.add(g_, T_(0.078, 0, 0) @ M_)
    J = m.arms[1]["J"]
    c = J[[0, 3, 9, 6], :3].mean(0)
    e = un(np.cross(f, -b))  # поперёк ладони
    o = c - b * 0.0135 + f * 0.004
    # сотня сложена пополам и лежит в ладони, большой палец прижал край; сверху нос
    up = -b
    o2 = c + up * 0.0105 - f * 0.002

    def ku(u, w):
        s_ = np.asarray(u) * 0.156
        d_ = 0.0050 + 0.0035 * np.clip((s_ - 0.078) / 0.078, 0, 1) + 0.0010 * np.sin(5 * np.asarray(w))  # верхняя половина чуть приоткрыта
        x_ = np.where(s_ < 0.075, s_ - 0.036, np.where(s_ > 0.081, 0.120 - s_, 0.039 + 0.003 * np.sin((s_ - 0.075) / 0.006 * pi)))
        z_ = np.where(s_ < 0.075, 0.0, np.where(s_ > 0.081, d_, d_ * (s_ - 0.075) / 0.006))
        y_ = (np.asarray(w) - 0.5) * 0.066
        lod = 6.0 * (x_ ** 2 * 0.35 + y_ ** 2 * 0.9)  # лежит по ладони лодочкой
        return tuple(o2[k] + e[k] * x_ + f[k] * (y_ + 0.004) + up[k] * (z_ + lod) for k in range(3))

    X.add(kupyura(ku, 60, 8))
    X.add(BO._Q["нос"], T_(*(o2 + up * 0.0335 + e * 0.004 + f * 0.004 * sin(4 * n))))
    X.light((0.62, 1.15, 1.75), "ffd09a", 1.0, 1.0), X.light((-0.45, -0.45, 1.55), "fff0dc", 1.0, 0.45)
    E = np.array([0.03, -0.46, 1.52])
    v = (E + np.array([0, 0.03, -0.02]) * io_(n, 0, 2.4), o + np.array([0.0, 0.012, 0.0]), mix(17.5, 14.5, a), 1.5)
    kino.look(vin=0.32, con=0.16, sat=1.06, bloom=0.06)
    return [BO.sl(BO._Q["лицо каф"], X, v, m, ("лёша10л", t), (tuple(o), 0.7), key=868)]


def _pol():
    import f15
    return f15._V["пол туалета"]


def _tapki():
    if "т" not in _N:
        import tapki14
        g = [(tapki14.tapok(s), T_(s * 0.060, 0.405, 0.0) @ R_("z", s * 8) @ S_(1.12)) for s in (-1, 1)]
        _N["т"] = g
    return _N["т"]


# ------------------------------------------------------------ Н: браслет
def braslet(X, a, k=1.0):
    """Бумажно-виниловый браслет на запястье: лента по кругу, надпись сверху, кнопка."""
    f = un(a["W"] - a["E"])
    u = un(a["R"][:, 2] - f * (a["R"][:, 2] @ f))
    w = np.cross(f, u)
    tx, g = BO._Q["tx"], Geo()
    x, y, kk, w_, h_ = tx.r["браслет"]
    rx, ru = 0.0232 * k, 0.0178 * k
    O = a["W"] - f * 0.020

    def F(p, q, d=0.0):
        A = 2 * pi * p
        r = lambda c_, s_: ((c_ * (ru + d))[..., None] * u + (s_ * (rx + d))[..., None] * w)
        P = O + f * ((q - 0.5) * 0.0135)[..., None] + r(np.cos(A), np.sin(A))
        return P[..., 0], P[..., 1], P[..., 2]

    grid(g, F, 60, 2, BRB, cu=True), grid(g, F, 60, 2, BRB, cu=True, flip=True)
    for fl in (False, True):  # верх с надписью
        grid(g, lambda p, q: F(ZN * (p - 0.5) * 0.44, 1 - q if ZN2 else q, 0.0003), 30, 2, BRT, uv=(x, y, w_ * kk, h_ * kk), flip=fl)
    M = np.eye(4)
    aa = 0.30 * 2 * pi
    nn = un(np.cos(aa) * u * rx + np.sin(aa) * w * ru)
    M[:3, 2], M[:3, 0] = nn, f
    M[:3, 1], M[:3, 3] = np.cross(nn, f), O + np.cos(aa) * u * ru + np.sin(aa) * w * rx
    g.lathe([(0, 0.0022), (0.0030, 0.0020), (0.0040, 0.0)], KNOP, M, 20, 40)
    X.add(g.done())


ZN, ZN2 = -1, 0
BRB = mat2("ffffff", "e8eef2", "9cb0c0", "4c5c70", "ffffff", "c4d4e0", hard=0, hiw=0.5, line=0.25)
BRT = mat2("ffffff", "f0f4f6", "a4b4c4", "54647c", "ffffff", "c8d8e4", hard=0, hiw=0.5, line=0.0, tex=1)
KNOP = mat2("c0dcf4", "7cacd4", "3c6088", "1c3048", "ffffff", "8cbce0", hard=0, hiw=0.8, line=0.3)


def kn(t, T0, T1):
    """«…отвечает»: рука опустилась, рукав сполз — на запястье больничный браслет."""
    n = t - T0
    u = io_(n, 0.0, T1 - T0)
    P = dict(look=0.02, lookY=-0.1, open=0.46, mouth="spok", by=0, bi=0, bo=0, browUp=0.0)
    m = Obem("lesha", np.array([0.115, 0.40, 1.080]), P, lean=2, roll=5, yaw=-5, nod=0, tilt=5, k=0.90, L=(-0.70, -0.55, 0.46))
    b = un(np.array([-0.18 + 0.30 * (1 - u), -1.0, 0.0]))
    W = np.array([-0.052, 0.318, 0.722 - 0.006 * u + 0.0012 * sin(4 * n)])
    f = np.array([0.0, -0.1, -1.0])
    for _ in range(3):  # кисть продолжает предплечье: запястье не заломлено
        m.arms.clear()
        a = m.ruka(-1, W, [("relax", 0.8), ("open2", 0.2)], un(f), b, None, (-0.3, 1.0, 0.0), r=(0.049, 0.043, 0.036))
        f = un(a["W"] - a["E"])
    fo = f
    a["man"] = a["man"] - fo * 0.040
    a["ruk"] = a["ruk"] - np.clip((np.arange(len(a["ruk"])) / len(a["ruk"]) - 0.6) / 0.4, 0, 1)[:, None, None] * fo * 0.040
    X = Kucha()
    m.v_scenu(X)
    u_ = un(a["R"][:, 2] - fo * (a["R"][:, 2] @ fo))
    w_ = np.cross(fo, u_)
    g = Geo()  # само запястье: под рукавом настоящая рука, а не обрезок
    def F(p, q):
        A, z = 2 * pi * p, 0.010 - 0.110 * q
        r1, r2 = 0.0172 + 0.010 * q ** 1.2, 0.0222 + 0.008 * q ** 1.2
        k = 0.90 * (0.93 + 0.07 * np.clip(q * 9, 0, 1))
        Q = a["W"] + fo * z[..., None] + (k * r1 * np.cos(A))[..., None] * u_ + (k * r2 * np.sin(A))[..., None] * w_
        return Q[..., 0], Q[..., 1], Q[..., 2]
    grid(g, F, 48, 16, Ob.MAT["lesha"]["kist"], cu=True), grid(g, F, 48, 16, Ob.MAT["lesha"]["kist"], cu=True, flip=True)
    X.add(g.done())
    braslet(X, a, 0.98)
    X.add(_pol()).add(BO._Q["дверь"]).add(lesha13.shtany(), T_(0.078, 0.425, 0))
    X.light((0.55, 0.1, 1.45), "ffd09a", 0.9, 0.8), X.light((-0.45, -0.45, 1.35), "eaf2ff", 1.0, 0.5)
    p = a["W"] - fo * 0.018
    v = (p + np.array([-0.06 + 0.04 * u, -0.42, 0.10]) * mix(1.0, 0.86, u), p + np.array([0.004, 0, -0.008]), 18.5, mix(5, 0, u))
    kino.look(vin=0.36, con=0.16, sat=1.04, bloom=0.05)
    return [BO.sl(BO._Q["лицо каф"], X, v, m, ("лёша10н", t), (tuple(p), 0.3), key=869)]

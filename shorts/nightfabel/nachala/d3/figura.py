"""Объёмные люди для чистых 3D-версий. Метры, стоят в (0, 0, 0), смотрят в +y, спиной к камере. Голова и кисти — сетки CC0 (Blender Human Base Meshes)."""
from lib import *
import man
from man import HV, HT, SKINN, nrm

SUIT = {
    "navy": mat2("4a5ea6", "2b3a78", "141b46", "070a20", "aebffa", "566cc4", hard=0, hiw=0.55),
    "grey": mat2("8c96b8", "5c6690", "2a3058", "10142c", "dfe6ff", "7c8cc4", hard=0, hiw=0.55),
    "wine": mat2("a04a6a", "6c2c4c", "30122e", "140616", "ffb8cc", "9c4c74", hard=0, hiw=0.55),
    "teal": mat2("4a9a9c", "2a6a74", "123344", "061620", "b0f0ec", "4a94a4", hard=0, hiw=0.55),
    "white": mat2("f4f6ff", "c4cdec", "6a78b4", "20284e", "ffffff", "a4b8f0", hard=0, hiw=0.4),
    "black": mat2("4c4a6a", "2a2844", "121126", "05050e", "a8a4d8", "50507c", hard=0, hiw=0.7),
}
HAIRS = {
    "fair": man.HAIR,
    "dark": mat2("7a5450", "472c34", "1e1222", "0a0610", "dba892", "765470", hard=0, hiw=0.9),
    "grey": mat2("f0f2fa", "b4bad2", "626a94", "282c4a", "ffffff", "b8c4ec", hard=0, hiw=0.8),
    "red": mat2("e8824a", "ae4c34", "54203a", "240c1c", "ffd0a8", "d8784c", hard=0, hiw=0.9),
    "black": mat2("4a4664", "26243c", "100f20", "05050c", "a09cd0", "4a4a74", hard=0, hiw=0.9),
}
SHIRT = mat2("ffffff", "d8e0f6", "7c8ac0", "262e5c", "ffffff", "a8bcf0", hard=0, hiw=0.4)
SHOE = mat2("5a4450", "2e2030", "140c1a", "060408", "ffd8b8", "6a5068", hard=0, hiw=1.0)
NAILM = mat2("ffd8c0", "f0b098", "b06a68", "5a2733", "ffffff", "ff9a6e", hard=0, line=0.4, hiw=0)
SOLE = mat2("2a2436", "181422", "0c0a14", "040308", "8a7a9a", "383050")
_F = {}


def shell(R, m, g, cap0=False, cap1=False):
    """Гладкая кожа по кольцам точек одинаковой длины."""
    V = np.array(R, "f8")
    k, n = V.shape[:2]
    V = V.reshape(-1, 3)
    i, j = np.meshgrid(np.arange(k - 1), np.arange(n), indexing="ij")
    a, b = (i * n + j).ravel(), (i * n + (j + 1) % n).ravel()
    T = np.concatenate([np.stack([a, b, b + n], 1), np.stack([a, b + n, a + n], 1)])
    if cap0:
        T = np.concatenate([T, [(0, q + 1, q) for q in range(1, n - 1)]])
    if cap1:
        o = (k - 1) * n
        T = np.concatenate([T, [(o, o + q, o + q + 1) for q in range(1, n - 1)]])
    g.add(V, T, m, nrm(V, T))
    return g


def kit_curve(P, n):
    from scipy.interpolate import PchipInterpolator, CubicSpline

    P = np.asarray(P, "f8")
    s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]
    u = np.linspace(0, s[-1], n)
    return (CubicSpline if len(P) > 2 else PchipInterpolator)(s, P)(u)


INKS = mat2("141a40", "0e1230", "080a1e", "05060f", "2a3668", "1a2350", line=0, hiw=0)


def ring(z, w, d, y=0.0, p=2.3, n=40):
    A = np.linspace(0, 2 * pi, n, endpoint=False)
    c, s = np.cos(A), np.sin(A)
    return np.stack([w * np.sign(c) * abs(c) ** (2 / p), y + d * np.sign(s) * abs(s) ** (2 / p), np.full(n, z)], 1)


def limb(g, P, R, m, n=22, k=18, side=(1, 0, 0), cap0=True, cap1=True, wr=0.0):
    """Рукав или штанина: точки P, радиусы R [(вбок, вперёд)], wr — складки."""
    from scipy.interpolate import PchipInterpolator

    P, R = np.asarray(P, "f8"), np.asarray([(r, r) if np.isscalar(r) else r for r in R], "f8")
    s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]
    u = np.linspace(0, s[-1], k)
    Q, q = PchipInterpolator(s, P)(u), PchipInterpolator(s, R)(u)
    d = np.gradient(Q, axis=0)
    d /= np.linalg.norm(d, axis=1, keepdims=True)
    A = np.linspace(0, 2 * pi, n, endpoint=False)
    out_ = []
    for i in range(k):
        x = np.asarray(side, "f8") - d[i] * (d[i] @ np.asarray(side, "f8"))
        x = un(x)
        y = np.cross(d[i], x)
        w = 1 + wr * sin(i * 2.1 + 1) * min(1, i / 3, (k - 1 - i) / 2)
        out_.append(Q[i] + np.cos(A)[:, None] * x * q[i, 0] * w + np.sin(A)[:, None] * y * q[i, 1] * w)
    return shell(out_, m, g, cap0, cap1)


def ik(S, W, l1, l2, pole):
    """Локоть между плечом S и запястьем W, сгибается в сторону pole."""
    S, W = np.asarray(S, "f8"), np.asarray(W, "f8")
    d = W - S
    L = min(np.linalg.norm(d), (l1 + l2) * 0.999)
    f = un(d)
    a = (l1 * l1 - l2 * l2 + L * L) / (2 * L)
    h = math.sqrt(max(0.0, l1 * l1 - a * a))
    p = np.asarray(pole, "f8")
    p = un(p - f * (p @ f))
    return S + f * a + p * h, S + f * L


# ------------------------------------------------------------ голова
def bhead(hair="dark", low=False):
    """Голова без лица: для вида со спины. Ноль — середина головы, смотрит в +y."""
    k = ("head", hair, low)
    if k in _F:
        return _F[k]
    g = Geo()
    A = np.diag([-1.0, -1.0, 1.0])
    if low:
        nu, nv = 18, 12
        O = np.array([0, 0.004, 0.0])
        th, ph = np.linspace(0.10, pi - 0.25, nv), np.linspace(0, 2 * pi, nu, endpoint=False)
        D = np.stack([np.outer(np.sin(th), np.cos(ph)), np.outer(np.sin(th), np.sin(ph)), np.outer(np.cos(th), np.ones(nu))], 2)
        r = man.rays(D.reshape(-1, 3), O).reshape(nv, nu)
        shell(((O + D * r[..., None]) @ A)[::-1], SKINN, g, True, True)
        if hair:
            al = (th[:, None] < 1.95 - 0.95 * np.clip(-D[..., 1] / np.maximum(np.sin(th)[:, None], 1e-6), 0, 1)) * 1.0
            q = r + 0.004 + 0.016 * al
            q = np.where(al > 0, q, r - 0.006)
            shell(((O + D * q[..., None]) @ A)[::-1], HAIRS[hair], g, False, True)
    else:
        V = HV.copy() * [1.05, 1, 1]
        g.add(V @ A, HT, SKINN, nrm(V, HT) @ A)
        if hair:
            h = man.hair()
            g.add(h["V"] @ A, h["T"], HAIRS[hair], h["N"] @ A)
    _F[k] = g.done()
    return _F[k]


# ------------------------------------------------------------ костюм
TORSO = [(0.785, 0.212, 0.146, 0.006, 2.7), (0.90, 0.203, 0.136, 0.002, 2.6), (1.05, 0.180, 0.120, 0.002, 2.4), (1.20, 0.206, 0.130, -0.002, 2.5), (1.32, 0.229, 0.136, -0.008, 2.6), (1.40, 0.236, 0.128, -0.012, 2.5), (1.446, 0.224, 0.112, -0.013, 2.4), (1.482, 0.182, 0.094, -0.013, 2.2), (1.515, 0.118, 0.080, -0.010, 2.0), (1.545, 0.080, 0.070, -0.006, 2.0)]
HC = (0.0, 0.016, 1.672)  # середина головы
SHO = (0.206, -0.010, 1.418)  # плечо


def torso(suit="navy", low=False, bottom=0.785):
    k = ("torso", suit, low, bottom)
    if k in _F:
        return _F[k]
    m = SUIT[suit]
    g = Geo()
    n = 18 if low else 44
    B = [b for b in TORSO if b[0] >= bottom - 1e-6]
    g.o = 1
    shell([ring(*b, n=n) for b in B], m, g, True, False)
    g.o = 2
    shell([ring(1.505, 0.086, 0.078, -0.010, 2, n), ring(1.553, 0.080, 0.074, -0.012, 2, n), ring(1.549, 0.070, 0.064, -0.008, 2, n)], m, g)  # воротник пиджака
    g.o = 3
    shell([ring(1.51, 0.069, 0.066, -0.006, 2, n), ring(1.578, 0.062, 0.061, -0.002, 2, n), ring(1.574, 0.056, 0.055, -0.002, 2, n)], SHIRT, g)
    g.o = 4
    shell([ring(1.50, 0.056, 0.058, 0.0, 2, n), ring(1.56, 0.054, 0.056, 0.004, 2, n), ring(1.63, 0.055, 0.058, 0.010, 2, n)], SKINN, g)
    if not low:  # шов, разрез, складки на спине
        B_ = np.array(TORSO)
        at = lambda z, i: np.interp(z, B_[:, 0], B_[:, i])
        yb = lambda x, z: at(z, 3) - at(z, 2) * max(0.0, 1 - min(1, abs(x) / at(z, 1)) ** at(z, 4)) ** (1 / at(z, 4)) - 0.0016

        def stroke(P, w):
            C_ = kit_curve(P, 14)
            for i in range(len(C_) - 1):
                (x0, z0), (x1, z1) = C_[i], C_[i + 1]
                e = un(np.array([-(z1 - z0), 0, x1 - x0]))
                w0, w1 = (w * (0.15 + 0.85 * sin(pi * q / (len(C_) - 1))) if w > 0 else -w for q in (i, i + 1))
                P_ = [(x + k_ * e[0], z + k_ * e[2]) for x, z, k_ in ((x0, z0, w0), (x0, z0, -w0), (x1, z1, -w1), (x1, z1, w1))]
                q = np.array([(x, yb(x, z), z) for x, z in P_])
                if np.cross(q[1] - q[0], q[2] - q[0])[1] > 0:
                    q = q[::-1]
                g.face(q, INKS)

        stroke([(0, max(bottom, 0.965)), (0, 1.20), (0, 1.50)], -0.0011)
        if bottom < 0.8:
            stroke([(0, 0.79), (0.001, 0.88), (0, 0.97)], -0.0030)
        for q in (-1, 1):
            stroke([(q * 0.205, 1.335), (q * 0.150, 1.300), (q * 0.105, 1.290)], 0.0030)
            stroke([(q * 0.196, 1.255), (q * 0.150, 1.235)], 0.0024)
            stroke([(q * 0.172, 1.075), (q * 0.105, 1.055), (q * 0.050, 1.066)], 0.0030)
            stroke([(q * 0.170, 1.020), (q * 0.120, 1.028)], 0.0022)
    _F[k] = g.done()
    return _F[k]


def legs(suit="navy", spread=0.0):
    k = ("legs", suit, round(spread, 3))
    if k in _F:
        return _F[k]
    g = Geo()
    for s in (-1, 1):
        x = lambda a, b: s * (a + spread * b)
        g.o = 5 + (s > 0)
        limb(g, [(x(0.088, 0.0), 0.0, 0.93), (x(0.094, 0.35), 0.010, 0.70), (x(0.098, 0.6), 0.014, 0.49), (x(0.102, 0.85), -0.004, 0.25), (x(0.104, 1.0), -0.006, 0.115), (x(0.105, 1.0), -0.012, 0.045)], [(0.106, 0.118), (0.086, 0.098), (0.069, 0.077), (0.061, 0.072), (0.063, 0.078), (0.060, 0.082)], SUIT[suit], 24, 22, wr=0.012)
        g.o = 7 + (s > 0)
        M = T_(x(0.106, 1.0), 0, 0) @ R_("z", -s * 9)
        R = []
        for y, w, h in ((-0.098, 0.020, 0.046), (-0.088, 0.036, 0.070), (-0.040, 0.044, 0.088), (0.040, 0.046, 0.074), (0.110, 0.049, 0.054), (0.160, 0.044, 0.044), (0.192, 0.030, 0.034), (0.202, 0.012, 0.024)):
            A = np.linspace(0, 2 * pi, 20, endpoint=False)
            R.append(np.stack([w * np.cos(A), np.full(20, y), 0.018 + (h - 0.018) * np.clip(np.sin(A), -0.05, 1) ** 1.0], 1))
        R = [(q @ M[:3, :3].T) + M[:3, 3] for q in R]
        shell([q[::-1] for q in R], SHOE, g, True, True)
        P = [(w * c_, y_, 0.0) for w, c_, y_ in ((0.030, -1, -0.095), (0.048, -1, 0.0), (0.050, -1, 0.11), (0.028, -1, 0.200), (0.028, 1, 0.200), (0.050, 1, 0.11), (0.048, 1, 0.0), (0.030, 1, -0.095))]
        g.loft(P[::-1], [(a, b, 0.022) for a, b, _ in P[::-1]], SOLE, True, True, M)
    _F[k] = g.done()
    return _F[k]


def shoe(g, M, o):
    """Ботинок: щиколотка у нуля, носок в +y."""
    g.o = o
    R = []
    for y, w, h in ((-0.098, 0.020, 0.046), (-0.088, 0.036, 0.070), (-0.040, 0.044, 0.088), (0.040, 0.046, 0.074), (0.110, 0.049, 0.054), (0.160, 0.044, 0.044), (0.192, 0.030, 0.034), (0.202, 0.012, 0.024)):
        A = np.linspace(0, 2 * pi, 20, endpoint=False)
        q = np.stack([w * np.cos(A), np.full(20, y), 0.018 + (h - 0.018) * np.clip(np.sin(A), -0.05, 1) - 0.085], 1)
        R.append((q @ M[:3, :3].T + M[:3, 3])[::-1])
    shell(R, SHOE, g, True, True)
    P = [(w * c_, y_, -0.085) for w, c_, y_ in ((0.030, -1, -0.095), (0.048, -1, 0.0), (0.050, -1, 0.11), (0.028, -1, 0.200), (0.028, 1, 0.200), (0.050, 1, 0.11), (0.048, 1, 0.0), (0.030, 1, -0.095))]
    g.loft(P[::-1], [(a, b, -0.063) for a, b, _ in P[::-1]], SOLE, True, True, M)


def bentlegs(feet, suit="navy", hip=0.905):
    """Ноги на сгибах: feet — [(сторона, щиколотка (x, y, z), наклон ступни)]."""
    g = Geo()
    for s, a, pitch in feet:
        H_ = np.array([s * 0.088, 0.0, hip])
        K, A = ik(H_, a, 0.435, 0.415, (s * 0.10, 1.0, 0.15))
        d1, d2 = un(K - H_), un(A - K)
        g.o = 5 + (s > 0)
        limb(g, [H_ - d1 * 0.03, H_ + d1 * 0.16, K - d1 * 0.05, K + d2 * 0.06, A - d2 * 0.16, A - d2 * 0.02], [(0.106, 0.118), (0.090, 0.102), (0.070, 0.080), (0.066, 0.078), (0.060, 0.072), (0.063, 0.080)], SUIT[suit], 24, 22, wr=0.02)
        shoe(g, T_(*A) @ R_("x", pitch) @ R_("z", -s * 6), 7 + (s > 0))
    return g.done()


def run(X, M, ph, suit="grey", hair="fair", tilt=13.0, reach=0.0, A=0.40, turn=0.0):
    """Бежит в +y. ph — шаги (1 = полный круг двух ног); reach — правая рука тянется вперёд."""
    F_ = []
    for s in (-1, 1):
        a = 2 * pi * (ph + (0.5 if s > 0 else 0.0))
        c, q = cos(a), sin(a)  # q > 0 — нога в воздухе, летит вперёд
        up = max(0.0, q)
        y = -A * c + 0.05
        z = 0.095 + 0.40 * up**1.2 * (1.0 if c > 0 else 0.62)
        pitch = -62 * up * max(0.0, 0.35 + c) + 16 * max(0.0, -c) * up - 24 * max(0.0, c) * (q <= 0)
        F_.append((s, (s * 0.075, y, z), pitch))
    b = 0.035 * abs(sin(2 * pi * ph))
    B_ = M @ T_(0, 0, b)
    X.add(bentlegs([(s, (p[0], p[1], p[2] - b), w) for s, p, w in F_], suit), B_)
    arms = []
    for s in (-1, 1):
        w = s * cos(2 * pi * ph)  # руки против ног
        W = np.array([s * 0.215, 0.10 + 0.30 * w, 1.10 + 0.20 * abs(w) * (1 if w > 0 else 0.4)])
        f, k = np.array([0, 0.75, 0.65]), np.array([s, 0, 0.1])
        if s > 0 and reach > 0:
            W = W * (1 - reach) + np.array([0.20, 0.54, 1.42]) * reach
            f, k = f * (1 - reach) + np.array([-0.05, 1, 0.12]) * reach, k * (1 - reach) + np.array([0.3, 0, 1.0]) * reach
        arms.append((s, tuple(W), f, k, "four" if s > 0 and reach > 0.4 else "relax", (0.55, -1.0, -0.4)))
    return person(X, B_, suit, hair, arms, tilt=tilt, leg=False, nod=8, turn=turn, twist=7 * cos(2 * pi * ph))


# ------------------------------------------------------------ руки
def handmesh(pose):
    """Кисть: пальцы вдоль +y, запястье у нуля, тыльная сторона в +z; правая."""
    k = ("hand", pose)
    if k not in _F:
        import hands as Hn

        v, t, G, _, _ = Hn.load(pose)
        _F[k] = np.asarray(v, "f8"), np.asarray(t), np.where(np.asarray(G) == 0, SKINN, NAILM)
    return _F[k]


def frame_(y, z):
    y = un(np.asarray(y, "f8"))
    z = np.asarray(z, "f8")
    z = un(z - y * (z @ y))
    return np.stack([np.cross(y, z), y, z], 1)


def arm(g, s, W, suit="navy", fing=None, back=None, pose="relax", pole=(0.6, -0.5, -0.6), n=22, sh=SHO, hs=1.06):
    """Рука: s — −1 левая, 1 правая; W — где запястье; fing — куда пальцы, back — куда тыльная сторона; pose=None — кисть в кармане."""
    S = np.array([s * sh[0], sh[1], sh[2]])
    E, W = ik(S, W, 0.292, 0.262, np.array([s * pole[0], pole[1], pole[2]]))
    d1, d2 = un(E - S), un(W - E)
    top = S + np.array([-s * 0.052, 0, 0.030])
    g.o = 10 + (s > 0)
    limb(g, [top, S + d1 * 0.030, S + d1 * 0.12, E - d1 * 0.045 + d2 * 0.004, E + d2 * 0.05, W - d2 * 0.09, W], [0.046, 0.070, 0.062, 0.054, 0.052, 0.045, 0.043], SUIT[suit], n, 20, side=np.cross(d1, d2) if np.linalg.norm(np.cross(d1, d2)) > 0.05 else (1, 0, 0), wr=0.020)
    if pose is None:
        return E, W
    g.o = 12 + (s > 0)
    limb(g, [W - d2 * 0.01, W + d2 * 0.014], [0.036, 0.0355], SHIRT, n, 4)
    v, t, G = handmesh(pose)
    R = frame_(d2 if fing is None else fing, back if back is not None else (s, 0, 0.2))
    if s < 0:  # левая — зеркало правой
        v = v * [-1, 1, 1]
        t = t[:, ::-1]
    V = v * hs @ R.T + W + d2 * 0.022
    g.o = 14 + (s > 0)
    g.add(V, t, G, nrm(V, t))
    return E, W


def person(X, M, suit="navy", hair="dark", arms=(), tilt=0.0, leg=True, spread=0.0, nod=0.0, turn=0.0, head=None, low=False, bottom=0.785, twist=0.0):
    """Поставить человека. arms — [(сторона, запястье, пальцы, тыл, поза, локоть)] в осях туловища; tilt — наклон вперёд, градусы."""
    if leg:
        X.add(legs(suit, spread), M)
    U = M @ T_(0, 0, 0.92) @ R_("z", twist) @ R_("x", -tilt) @ T_(0, 0, -0.92)
    X.add(torso(suit, low, bottom), U)
    H = U @ T_(*HC) @ R_("z", turn) @ R_("x", -nod)
    X.add(bhead(hair, low) if head is None else head, H)
    if arms:
        g = Geo()
        for a in arms:
            arm(g, a[0], a[1], suit, *a[2:])
        X.add(g.done(), U)
    return U, H


POCKET = [(-1, (-0.205, 0.075, 0.925), None, None, None, (1.0, -0.75, 0.1)), (1, (0.205, 0.075, 0.925), None, None, None, (1.0, -0.75, 0.1))]
HANG = [(-1, (-0.262, 0.045, 0.905), (0, 0.14, -1), (-1, 0.1, 0), "relax", (0.4, -1.0, 0.0)), (1, (0.262, 0.045, 0.905), (0, 0.14, -1), (1, 0.1, 0), "relax", (0.4, -1.0, 0.0))]

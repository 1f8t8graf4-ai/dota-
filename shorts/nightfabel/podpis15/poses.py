"""Позы кисти. Скелет и хваты считаются здесь, до Blender: numpy + scipy.

Система кисти (правая): начало в запястье, Y к пальцам, Z к тылу ладони, большой палец в -X. Метры.
Сустав задан осью в покое и углом. Хват находится подбором углов: подушечка должна лечь
на поверхность предмета и смотреть на него. Поэтому пальцы не висят рядом с пером и не входят в него.
"""
import os, json
import numpy as np
from scipy.optimize import least_squares

A = os.environ["POD"]  # рабочая папка: rig.npz на входе, poses.json на выходе
Z = np.load(A + "/rig.npz")
V = Z["v"]
FING = ["thumb", "index", "middle", "ring", "little"]
J = {k: Z[k] for k in FING}
u = lambda a: np.asarray(a, "f8") / np.linalg.norm(a)


def rot(ax, t):
    ax = u(ax)
    K = np.array([[0, -ax[2], ax[1]], [ax[2], 0, -ax[0]], [-ax[1], ax[0], 0]])
    return np.eye(3) + np.sin(t) * K + (1 - np.cos(t)) * K @ K


def about(R, h):
    M = np.eye(4)
    M[:3, :3] = R
    M[:3, 3] = h - R @ h
    return M


def section(k, seg, f, h=0.004):
    """Сечение фаланги: центр, ширина (ось сгиба) и нормаль к тылу."""
    a, b = J[k][seg], J[k][seg + 1]
    d = u(b - a)
    c = a + (b - a) * f
    q = V[(abs((V - c) @ d) < h) & (np.linalg.norm(V - c, axis=1) < 0.017)]
    c = q.mean(0)
    p = q - c
    p -= np.outer(p @ d, d)
    w, e = np.linalg.eigh(p.T @ p)
    wide = e[:, 2]
    n = u(np.cross(wide, d))
    return c, d, wide, n


# ось сгиба: поперёк пальца. Для длинных пальцев тыл почти вверх, для большого берём из сечения ногтевой фаланги
TILT = dict(index=-6, middle=0, ring=7, little=16)
AX = {}
for k in FING:
    if k == "thumb":
        c, d, wide, n = section(k, 2, 0.45)
        n = n if n @ np.array([-0.35, 0.25, 0.9]) > 0 else -n
        AX[k] = [(n, u(np.cross(n, u(J[k][i + 1] - J[k][i])))) for i in range(3)]
    else:
        t = np.radians(TILT[k])
        AX[k] = []
        for i in range(3):
            d = u(J[k][i + 1] - J[k][i])
            n = np.array([np.sin(t), 0, np.cos(t)])
            n = u(n - d * (n @ d))
            AX[k].append((n, u(np.cross(n, d))))

# углы: длинный палец — отведение, сгиб 1, 2, 3; большой — сгиб, отведение, поворот у основания, сгиб 2, 3
NQ = dict(thumb=5, index=4, middle=4, ring=4, little=4)
OFF = {}
n0 = 0
for k in FING:
    OFF[k] = n0
    n0 += NQ[k]
LO, HI = np.zeros(n0), np.zeros(n0)
for k in FING:
    o = OFF[k]
    if k == "thumb":
        LO[o : o + 5] = np.radians([-25, -45, -55, -8, -12])
        HI[o : o + 5] = np.radians([62, 38, 48, 62, 72])
    else:
        LO[o : o + 4] = np.radians([-16, -14, -2, -4])
        HI[o : o + 4] = np.radians([16, 88, 104, 74])


def quats(k, q):
    """Повороты трёх костей пальца вокруг осей покоя."""
    o = q[OFF[k] : OFF[k] + NQ[k]]
    a = AX[k]
    if k == "thumb":
        ln = u(J[k][1] - J[k][0])
        return [rot(a[0][0], o[1]) @ rot(ln, o[2]) @ rot(a[0][1], o[0]), rot(a[1][1], o[3]), rot(a[2][1], o[4])]
    return [rot(a[0][0], o[0]) @ rot(a[0][1], o[1]), rot(a[1][1], o[2]), rot(a[2][1], o[3])]


def fk(k, q):
    M = np.eye(4)
    out = []
    for i, R in enumerate(quats(k, q)):
        M = M @ about(R, J[k][i])
        out.append(M)
    return out


def _tris():
    F = np.split(Z["I"], np.cumsum(Z["L"])[:-1])
    return np.array([(f[0], f[i], f[i + 1]) for f in F for i in range(1, len(f) - 1)])


TRI = V[_tris()]


def ray(p, d):
    """Точка поверхности от оси пальца в сторону d."""
    a, e1, e2 = TRI[:, 0], TRI[:, 1] - TRI[:, 0], TRI[:, 2] - TRI[:, 0]
    h = np.cross(d, e2)
    k = (e1 * h).sum(1)
    k = np.where(abs(k) < 1e-12, 1e-12, k)
    s = p - a
    x = (s * h).sum(1) / k
    q = np.cross(s, e1)
    y = (q @ d) / k
    t = (e2 * q).sum(1) / k
    m = (x >= -1e-6) & (y >= -1e-6) & (x + y <= 1 + 1e-6) & (t > 1e-5) & (t < 0.03)
    assert m.any(), "луч не попал в кисть"
    return p + d * t[m].min()


PAD = {}
for k in FING:
    c, d, wide, n = section(k, 2, 0.45)
    n = AX[k][2][0]
    n = u(n - d * (n @ d))
    side = np.cross(d, n)  # вправо, если смотреть с тыла к кончику
    p = J[k][2] + (J[k][3] - J[k][2]) * (0.62 if k == "thumb" else 0.60)
    PAD[k] = dict(pad=(ray(p, -n), -n), tip=(J[k][3], d))
    for s, w in (("in", -side), ("out", side)):  # in — к большому пальцу
        v = u(w * 0.80 - n * 0.60)
        PAD[k][s] = (ray(p, v), v)
    p2 = (J[k][1] + J[k][2]) / 2
    n2 = AX[k][1][0]
    PAD[k]["mid"] = (ray(p2, -n2), -n2)
    p1 = J[k][0] * 0.45 + J[k][1] * 0.55
    PAD[k]["base"] = (ray(p1, -AX[k][0][0]), -AX[k][0][0])


def pt(k, q, what="pad", frames=None):
    F = frames or fk(k, q)
    p, n = PAD[k][what]
    M = F[{"mid": 1, "base": 0}.get(what, 2)]
    return M[:3, :3] @ p + M[:3, 3], M[:3, :3] @ n


def ang(**k):
    """Поза словами, градусы: index=(отведение, сгиб1, сгиб2, сгиб3), thumb=(сгиб, отведение, поворот, сгиб2, сгиб3)."""
    q = np.zeros(n0)
    for f, a in k.items():
        q[OFF[f] : OFF[f] + NQ[f]] = np.radians(a)
    return q


def solve(res, q0, extra=(), stay=0.10, lo=None, hi=None, elo=None, ehi=None, lab="", starts=10, jit=()):
    """res(q, e) возвращает невязки: миллиметры и доли. q0 — естественная поза, extra — положение предмета."""
    e0 = np.asarray(extra, "f8")
    x0 = np.r_[q0, e0]
    L = np.r_[LO if lo is None else lo, -np.inf * np.ones(len(e0)) if elo is None else elo]
    H = np.r_[HI if hi is None else hi, np.inf * np.ones(len(e0)) if ehi is None else ehi]
    x0 = np.clip(x0, L + 1e-6, H - 1e-6)

    def f(x):
        q, e = x[:n0], x[n0:]
        # у пальца 3-й сустав идёт за 2-м
        t = [0.6 * (q[OFF[k] + 3] - 0.62 * q[OFF[k] + 2]) for k in FING[1:]]
        return np.r_[res(q, e), stay * 4 * (q - q0), t]

    rng = np.random.default_rng(4)
    best = None
    for i in range(starts):
        x = x0.copy()
        if i:
            x[:n0] += rng.normal(0, np.radians(9), n0)
            x[n0:] += rng.normal(0, 1, len(e0)) * (np.asarray(jit) if len(jit) else 0.0)
        r = least_squares(f, np.clip(x, L + 1e-6, H - 1e-6), bounds=(L, H), max_nfev=45)
        if best is None or r.cost < best.cost:
            best = r
    r = best
    q, e = r.x[:n0], r.x[n0:]
    m = res(q, e)
    print(f"{lab}: цена {r.cost:.1f}, крупные {[(int(i), round(float(m[i]), 1)) for i in np.argsort(-abs(m))[:5]]}, невязка наибольшая {abs(m).max():.2f} [{abs(m).argmax()}], предмет {np.round(e, 2).tolist()}, углы", {k: np.degrees(q[OFF[k]:OFF[k]+NQ[k]]).round().astype(int).tolist() for k in FING})
    return q, e


mm = 1000.0
RF = dict(thumb=(0.0150, 0.0118, 0.0100), index=(0.0104, 0.0098, 0.0084), middle=(0.0106, 0.0098, 0.0084), ring=(0.0098, 0.0092, 0.0080), little=(0.0090, 0.0082, 0.0072))
SMP = (0.05, 0.35, 0.65, 0.95)


def bones(q):
    """Точки вдоль осей пальцев и толщина в них."""
    out = {}
    for k in FING:
        F = fk(k, q)
        P, W = [], []
        for i in range(3):
            for f in SMP:
                x = J[k][i] * (1 - f) + J[k][i + 1] * f
                P.append(F[i][:3, :3] @ x + F[i][:3, 3])
                W.append(RF[k][i] * (0.86 if i == 2 and f > 0.9 else 1))
        out[k] = (np.array(P), np.array(W))
    return out


def rods(B, p, d, r, ends=(-9, 9), who=FING):
    """Палец не проходит сквозь цилиндр."""
    o = []
    for k in who:
        P, W = B[k]
        t = np.clip((P - p) @ d, *ends)
        e = np.linalg.norm(P - p - np.outer(t, d), axis=1)
        o += list(np.minimum(0, e - (r + W * 0.93)) * mm)
    return o


def apart(B, pairs=(("thumb", "index"), ("thumb", "middle"), ("index", "middle"), ("middle", "ring"), ("ring", "little"))):
    """Пальцы не входят друг в друга."""
    o = []
    for a, b in pairs:
        P, W = B[a]
        Q, X = B[b]
        s = 4 if a != "thumb" else 5
        e = np.linalg.norm(P[s:, None] - Q[None, 3:], axis=2) - (W[s:, None] + X[None, 3:]) * 0.90
        o += list(np.minimum(0, e.min(1)) * mm)
    return o





def pen():
    """Перо в трёх пальцах. e: точка кончика пера (см) и наклон хвоста."""
    r = 0.0056

    def axis(e):
        p = e[:3] / 100
        d = u([e[3], e[4], 1])
        return p, d

    q0 = ang(thumb=(22, 6, 14, 24, 18), index=(-4, 44, 48, 20), middle=(0, 52, 60, 30), ring=(0, 60, 70, 40), little=(0, 62, 70, 40))

    def res(q, e):
        p, d = axis(e)
        out = []
        for k, w, s, g in (("thumb", "pad", 0.036, 1.0), ("index", "pad", 0.033, 1.0), ("middle", "in", 0.029, 1.0)):
            x, n = pt(k, q, w)
            t = (x - p) @ d
            c = p + d * t
            v = c - x
            out += [(np.linalg.norm(v) - r + 0.0006) * mm * 1.0, (t - s) * mm * 0.25, 1.2 * (1 - (u(v) @ n))]
        # ствол лежит на указательном сбоку, со стороны большого пальца
        F = fk("index", q)
        c0 = J["index"][0] * 0.72 + J["index"][1] * 0.28
        side = -AX["index"][0][1]
        side = side if side[0] < 0 else -side
        w = u(side * 0.86 + AX["index"][0][0] * 0.50)
        b = F[0][:3, :3] @ (c0 + w * (0.0108 + r)) + F[0][:3, 3]
        v = b - (p + d * ((b - p) @ d))
        out += list(v * mm * 0.55)
        B = bones(q)
        out += rods(B, p, d, r - 0.0006, (0.004, 0.15))
        out += apart(B)
        # средний, безымянный, мизинец стопкой
        for k, m in (("middle", "ring"), ("ring", "little")):
            x, _ = pt(k, q)
            y, _ = pt(m, q)
            out += [0.12 * (np.linalg.norm(x - y) - 0.0165) * mm]
        return np.array(out)

    q, e = solve(res, q0, [-5.3, 12.2, -10.0, 0.11, -0.34], lab="перо", stay=0.06, jit=(0.6, 0.6, 0.6, 0.12, 0.12), elo=[-9, 8, -13, -0.5, -0.9], ehi=[0, 17, -6, 0.6, 0.1])
    p, d = axis(e)
    return dict(q=q.tolist(), pen=dict(p=p.tolist(), d=d.tolist()))


def fist():
    """Кулак на ручке печати: цилиндр поперёк ладони, большой палец поверх указательного и среднего."""
    r = 0.0135
    q0 = ang(thumb=(48, 10, 30, 30, 30), index=(0, 66, 88, 46), middle=(0, 70, 88, 46), ring=(0, 72, 86, 46), little=(0, 74, 82, 44))

    def axis(e):
        return np.array([0, e[0], e[1]]) / 100, u([1, e[2], e[3]])

    def res(q, e):
        p, d = axis(e)
        out = []
        for k in FING[1:]:
            for w, g in (("pad", 0.7), ("mid", 0.5)):
                x, n = pt(k, q, w)
                v = p + d * ((x - p) @ d) - x
                out += [(np.linalg.norm(v) - r) * mm * g]
        B = bones(q)
        out += [0.6 * x for x in rods(B, p, d, r - 0.0012, (-0.07, 0.07), FING[1:])]
        out += [0.5 * x for x in rods(B, p, d, r - 0.0030, (-0.07, 0.07), ["thumb"])]
        out += [0.6 * x for x in apart(B)]
        # подушечка большого — на средних фалангах указательного и среднего
        x, n = pt("thumb", q)
        c, nn = [], []
        for k in ("index", "middle"):
            F = fk(k, q)
            c.append(F[1][:3, :3] @ (J[k][1] * 0.35 + J[k][2] * 0.65) + F[1][:3, 3])
            nn.append(F[1][:3, :3] @ AX[k][1][0])
        c, nn = c[0] * 0.5 + c[1] * 0.5, u(nn[0] + nn[1])
        out += list((x - (c + nn * 0.0100)) * mm * 0.5) + [1.5 * (1 - n @ -nn)]
        # ладонь: ручка под подушечками ладони, не в кости
        out += [min(0, -e[1] / 100 - 0.0085 - r + 0.004) * mm]
        return np.array(out)

    q, e = solve(res, q0, [7.1, -2.8, -0.12, -0.05], lab="кулак", stay=0.10, starts=8, jit=(0.2, 0.2, 0.05, 0.05), elo=[6.4, -3.4, -0.25, -0.2], ehi=[7.7, -2.3, 0.02, 0.1])
    p, d = axis(e)
    return dict(q=q.tolist(), rod=dict(p=p.tolist(), d=d.tolist(), r=r))


def pinch(gap, lab, mid=True, q0=None, pairs=(("thumb", "index"), ("index", "middle"), ("middle", "ring"), ("ring", "little"))):
    """Щепоть: большой против указательного (и среднего), между ними предмет толщиной gap."""
    if q0 is None:
        q0 = ang(thumb=(16, -22, 26, 16, 16), index=(0, 46, 34, 16), middle=(0, 52, 36, 18), ring=(0, 34, 40, 22), little=(0, 26, 34, 20))

    def res(q, e):
        a, na = pt("thumb", q)
        b, nb = pt("index", q)
        out = [(np.linalg.norm(b - a) - gap) * mm]
        v = u(b - a)
        out += [2.5 * (1 - v @ na), 2.5 * (1 + v @ nb)]
        if mid:
            c, nc = pt("middle", q)
            w = c - a
            out += [(w @ v - gap) * mm * 0.8, 2.0 * (1 + v @ nc), 0.35 * (np.linalg.norm(c - b) - 0.0175) * mm]
        out += apart(bones(q), pairs)
        return np.array(out)

    q, _ = solve(res, q0, lab=lab, stay=0.12)
    a, na = pt("thumb", q)
    b, nb = pt("index", q)
    if mid:
        c, _ = pt("middle", q)
        b = (b + c) / 2
    # система предмета: X от большого к указательному, Z к запястью
    x = u(b - a)
    z = u(-(a + b) / 2)
    z = u(z - x * (z @ x))
    M = np.eye(4)
    M[:3, 0], M[:3, 2] = x, z
    M[:3, 1] = np.cross(z, x)
    M[:3, 3] = (a + b) / 2
    return dict(q=q.tolist(), hold=M.tolist())


def table(h, lab, q0):
    """Ладонь над столом, подушечки касаются плоскости. e — наклон и высота."""

    def res(q, e):
        n = u([e[1], e[2], 1])
        out = []
        for k in FING:
            x, m = pt(k, q)
            out += [(x @ n + e[0] / 100) * mm * (1.0 if k != "thumb" else 0.8)]
        return np.array(out)

    q, e = solve(res, q0, [h * 100, 0, 0], stay=0.2, elo=[h * 100 - 0.4, -0.25, -0.5], ehi=[h * 100 + 0.4, 0.25, 0.5], lab=lab)
    return dict(q=q.tolist(), plane=dict(n=u([e[1], e[2], 1]).tolist(), h=float(e[0] / 100)))


# ноготь: середина фаланги по сечению, а не по кости
NAILS = {}
for k in FING:
    c, d, wide, n = section(k, 2, 0.42, 0.006)
    n = n if n @ AX[k][2][0] > 0 else -n
    m = n if k == "thumb" else u(n * 0.5 + AX[k][2][0] * 0.5)
    m = u(m - d * (m @ d))
    NAILS[k] = dict(c=c.tolist(), n=m.tolist(), d=d.tolist())

JOBS = dict(
    pen=lambda: pen(),
    fist=lambda: fist(),
    house=lambda: pinch(0.034, "щепоть с домиком"),
    page=lambda: pinch(0.0012, "щепоть с листом", mid=False, pairs=(("index", "middle"), ("middle", "ring"), ("ring", "little"))),
    press=lambda: table(0.034, "ладонь на листе", ang(thumb=(6, -4, 4, 8, 6), index=(-2, 26, 16, 8), middle=(0, 28, 18, 8), ring=(2, 26, 18, 8), little=(4, 22, 16, 8))),
)


def job(n):
    return n, JOBS[n]()


if __name__ == "__main__":
    from multiprocessing import Pool

    P = dict(
        rest=dict(q=np.zeros(n0).tolist()),
        relax=dict(q=ang(thumb=(8, -6, 10, 12, 14), index=(0, 16, 24, 12), middle=(0, 22, 28, 15), ring=(0, 26, 32, 18), little=(0, 28, 34, 18)).tolist()),
    )
    with Pool(4) as pool:
        P.update(pool.map(job, list(JOBS), 1))
    B = {}
    for n, p in P.items():
        q = np.array(p["q"])
        B[n] = {k: [R.tolist() for R in quats(k, q)] for k in FING}
    json.dump(dict(poses=P, rot=B, joints={k: J[k].tolist() for k in FING}, nails=NAILS), open(A + "/poses.json", "w"))

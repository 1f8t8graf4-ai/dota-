"""Тела для разговора в клубе → сетки. python klubb_t.py папка
nak00…11 — Вадим наклоняется; maks_o — ты склонился над столом; шаг — левая рука Вадима идёт пальцами к краю и ложится на колено."""
import sys
from pathlib import Path

H = Path(__file__).resolve().parent
sys.path[:0] = [str(H), str(H.parent / "d11")]
from vygr import *  # noqa
import kist10

kist10.POZY.setdefault("шаг1", dict(index=(3, -10, 10, 8), middle=(-2, 22, 16, 10), ring=(-2, 62, 70, 40), little=(-4, 66, 72, 40), thumb=(-14, 40, 20, 24, 24)))
kist10.POZY.setdefault("шаг2", dict(index=(3, 24, 14, 8), middle=(-2, -8, 12, 10), ring=(-2, 62, 70, 40), little=(-4, 66, 72, 40), thumb=(-14, 40, 20, 24, 24)))
kist10.POZY["shchepot0"] = dict(index=(3, 6, 14, 8), middle=(-2, 6, 16, 10), ring=(-2, 60, 68, 40), little=(-4, 64, 70, 40), thumb=(-14, 38, 18, 22, 22))
kist10.POZY["koleno"] = dict(index=(6, 16, 20, 10), middle=(1, 17, 22, 11), ring=(-4, 19, 23, 12), little=(-10, 21, 24, 13), thumb=(-6, 14, 2, 10, 12))
NN = 12
ST, RT, ZT = (-0.02, -0.06), 0.42, 0.68  # стол, как в klub13
S_ = lambda k: k * k * (3 - 2 * k)


def stakan_ruka(m):
    f = un(np.array([FI[0], FI[1], -0.04]))
    b = un(np.array([f[1], -f[0], 0.10]))
    b = un(b - f * (b @ f))
    W = np.array([f01.SG[0], f01.SG[1], f01.ZT + HW]) - f * DF + b * DB
    m.ruka(-1, W, [("стакан1", 1.0)], f, b, None, (-0.95, 0.35, -0.55))


def naklon(k):
    f01.init()
    nk = np.array([0.035 + 0.010 * k, 0.520 - 0.170 * k, 5.360 - 0.045 * k])
    m = Obem("vadim", nk, dict(look=0, lookY=0, open=0.4, mouth="rovno"), lean=9 + 13 * k, roll=0, yaw=0, nod=-1 - 9 * k, tilt=1.5 * k)
    stakan_ruka(m)
    m.ruka(1, (0.330, 0.330 - 0.06 * k, f01.FL + 0.60), [("relax", 1.0)], un(np.array([-0.45, -0.80, -0.40])), un(np.array([0.30, -0.30, 0.90])), None, (0.85, 0.50, -0.40))
    return m


def maks_nad():
    f01.init()
    m = Obem("vadim", np.array([0.05, -0.40, 1.045]), dict(look=0, lookY=0, open=0.5, mouth="rovno"), fwd=(0, 1, 0), lean=44, nod=34, yaw=0)
    for sd in (-1, 1):
        m.ruka(sd, (0.05 - sd * 0.26, -0.64, 0.60), [("relax", 1.0)], un(np.array([sd * 0.2, 0.9, -0.3])), un(np.array([-sd * 0.4, 0.2, 0.9])), None, (-sd * 0.9, -0.4, -0.4))
    return m


KOL = np.array([0.165, -0.625, 0.606])  # верх колена


def put(t):
    """Левая рука Вадима: (запястье, позы, куда пальцы, тыльная). t — секунды от начала плана."""
    KR = ST[1] - RT  # ближний край стола
    # два крошечных шага пальцами: 0,9…1,5 и 1,7…2,3
    a = np.array([0.215, -0.10, ZT + 0.088])
    b = np.array([0.195, KR + 0.155, ZT + 0.088])
    fr = 0.0
    poza = [("shchepot0", 1.0)]
    for i, (u, v) in enumerate(((0.85, 1.35), (1.65, 2.15))):
        k = np.clip((t - u) / (v - u), 0, 1)
        fr += 0.5 * S_(k)
        if 0 < k < 1:
            q = math.sin(math.pi * k)
            poza = [("shchepot0", 1 - q), ("шаг1" if i == 0 else "шаг2", q)]
    P = a + (b - a) * fr
    if t < 2.35:
        P[2] += 0.0025 * math.sin(2 * t)
        return P, poza, un(np.array([-0.10, -0.62, -0.78])), un(np.array([0.05, -0.80, 0.60]))
    # одним движением: вокруг края стола на колено, 2,45…3,75
    k = np.clip((t - 2.40) / 1.30, 0, 1)
    k = S_(k) * 0.75 + 0.25 * k
    sz = math.sin(math.pi * np.clip((t - 4.05) / 0.5, 0, 1))  # легонько сжимает колено
    G = [b, b + [0.03, -0.05, 0.045], np.array([0.225, KR - 0.02, ZT + 0.090]), np.array([0.215, KOL[1] + 0.115, KOL[2] + 0.080]), np.array([0.190, KOL[1] + 0.092, KOL[2] + 0.026])]
    n = len(G) - 1
    x = min(k * n, n - 1e-6)
    i = int(x)
    u = x - i
    p = lambda j: G[min(max(j, 0), n)]
    P = 0.5 * (2 * p(i) + (p(i + 1) - p(i - 1)) * u + (2 * p(i - 1) - 5 * p(i) + 4 * p(i + 1) - p(i + 2)) * u * u + (3 * p(i) - p(i - 1) - 3 * p(i + 1) + p(i + 2)) * u**3)
    r = S_(np.clip((k - 0.05) / 0.45, 0, 1))
    e = S_(np.clip((k - 0.55) / 0.45, 0, 1))
    f = un(np.array([-0.10, -0.62, -0.78]) * (1 - r) + np.array([-0.16, -0.97, -0.08]) * r + np.array([0, 0, -0.10]) * e)
    bk = un(np.array([0.05, -0.80, 0.60]) * (1 - r) + np.array([0.12, 0.05, 1.0]) * r)
    poza = [("shchepot0", 1 - r), ("open2", r * (1 - e)), ("koleno", r * e * (1 - 0.35 * sz)), ("house", r * e * 0.35 * sz)]
    return P, poza, f, bk


SDV = 0.65  # рука опускается на стол, пока звучит «Попробуй что-нибудь новое»


def shag_(t):
    f01.init()
    t = t - SDV
    k = S_(np.clip((t - 2.2) / 1.4, 0, 1))
    nk = np.array([0.045 - 0.02 * k, 0.17 - 0.16 * k, 1.115 - 0.03 * k])
    m = Obem("vadim", nk, dict(look=0, lookY=0, open=0.4, mouth="rovno"), lean=24 + 10 * k, nod=-8)
    W, ps, f, b = put(max(t, 0))
    q = np.clip(-t / 0.45, 0, 1)
    W = W + np.array([0.02, 0.05, 0.085]) * q * q
    b = un(b - f * (b @ f))
    s0 = f01.FL
    f_ = un(np.array([FI[0], FI[1], -0.04]))
    b_ = un(np.array([f_[1], -f_[0], 0.10]))
    b_ = un(b_ - f_ * (b_ @ f_))
    m.ruka(-1, np.array([f01.SG[0], f01.SG[1], f01.ZT + HW - s0]) - f_ * DF + b_ * DB, [("стакан1", 1.0)], f_, b_, None, (-0.95, 0.35, -0.45))
    m.ruka(1, W, [q for q in ps if q[1] > 1e-3], f, b, None, (0.95, 0.40, 0.10))
    return m


if __name__ == "__main__":
    p = Path(sys.argv[1])
    p.mkdir(parents=True, exist_ok=True)
    q = sys.argv[2] if len(sys.argv) > 2 else "vse"
    if q == "maks":
        vykl(maks_nad(), p / "maks_o.npz", lico=False, FL=0.0)
    if q in ("vse", "nak"):
        for i in range(NN):
            vykl(naklon(S_(i / (NN - 1))), p / f"nak{i:02d}.npz", lico=False)
        vykl(maks_nad(), p / "maks_o.npz", lico=False, FL=0.0)
    if q in ("vse", "shag"):
        a, b, sh = [int(x) for x in (sys.argv[3:6] if len(sys.argv) > 5 else (0, 129, 1))]
        for i in range(a, b, sh):
            vykl(shag_(i / 30), p / f"shag{i:03d}.npz", lico=False, FL=0.0)

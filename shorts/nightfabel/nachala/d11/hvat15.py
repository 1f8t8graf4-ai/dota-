"""Хваты 31.12: рука и предмет подбираются вместе. Прежний hvat14 ставил запястье на глаз и только догибал пальцы, поэтому
шарик «лежал» у большого, а бирку держал кулак. Здесь сразу ищутся место предмета в кисти и углы всех пальцев:
подушечки лежат на поверхности и смотрят в неё, ни одна фаланга и ладонь не проходят внутрь, пальцы не режут друг друга,
поза не уходит далеко от привычной. Найденное лежит в hvaty15.json: рабочие ничего не считают.

  python hvat15.py [имя …]   — пересчитать;   H("нос", sd, k) — готовый хват, как Hvat: .mir_(M), .ruka(m, M, pole), .imya"""
import json, os, sys
import numpy as np
sys.path.insert(0, os.environ.get("D9", "") + "/pero")
import kist10
from kist10 import _baza, _rot, _un
from hvat14 import Hvat, shar, palka, korob, stolb, kolco, vmeste

TUT = os.path.dirname(os.path.abspath(__file__))
FN = f"{TUT}/hvaty15.json"
FI = ("thumb", "index", "middle", "ring", "little")
_C = {}


def _tochki(n=260):
    """Точки кожи: по пальцам (фаланга, подушечка ли) и ладонь."""
    if "т" not in _C:
        v, j, nn, W = _baza()
        S = W.argmax(1)
        g = np.random.default_rng(3)
        L = []
        for f in range(5):
            i, ph, pad = [], [], []
            for b in range(3):
                k = f * 3 + b
                q = np.where(S == k + 1)[0]
                a, e = j[k, :3], j[k, 3:]
                u = _un(e - a)
                s = ((v[q] - a) @ u) / np.linalg.norm(e - a)
                r = v[q] - a - ((v[q] - a) @ u)[:, None] * u
                c = -(r @ _un(nn[k] - u * (nn[k] @ u))) / np.maximum(np.linalg.norm(r, axis=1), 1e-9)
                p = (c > 0.80) & (s > (0.30 if b == 2 else 0.25)) & (s < (0.88 if b == 2 else 0.85))
                o = g.permutation(np.where(~p)[0])[: 70 + 30 * b]
                w = g.permutation(np.where(p)[0])[:60]
                z = np.r_[o, w]
                i.append(q[z]), ph.append(np.full(len(z), b)), pad.append(np.r_[np.zeros(len(o), bool), np.ones(len(w), bool)])
            L.append((np.concatenate(i), np.concatenate(ph), np.concatenate(pad)))
        p = np.where((W[:, 0] > 0.40) & (v[:, 1] > -0.02))[0]
        L.append(p[:: max(1, len(p) // 420)])
        _C["т"] = L
    return _C["т"]


def palec(f, q):
    """Точки пальца, оси костей (начало, конец) и куда смотрит подушечка каждой фаланги."""
    v, j, n, W = _baza()
    i, ph, pad = _tochki()[f]
    kor, tol = kist10.sobrat.__defaults__
    P = np.concatenate([j[f * 3 : f * 3 + 3, :3], j[f * 3 + 2 : f * 3 + 3, 3:]])
    R, pos = np.eye(3), P[0].copy()
    V = (1 - W[i][:, f * 3 + 1 : f * 3 + 4].sum(1))[:, None] * v[i]
    J, D = [], []
    for b in range(3):
        k = f * 3 + b
        L = P[b + 1] - P[b]
        u, no = _un(L), _un(n[k])
        if f == 0:
            R = _rot((0, 1, 0), -q[1]) @ _rot((0, 0, 1), q[0]) @ _rot(np.cross(no, u), q[2]) if b == 0 else R @ _rot(np.cross(no, u), q[2 + b])
        else:
            no = _un(no * [0.25, 1, 1])
            R = _rot((0, 0, 1), q[0]) @ _rot(np.cross(no, u), q[1]) if b == 0 else R @ _rot(np.cross(no, u), q[1 + b])
        kl = 1.0 if k == 0 else 0.92 if f == 0 else kor
        to = 1.03 if k == 0 else kist10.TOLB if f == 0 else tol * (1.0 if b else 0.98)
        M = R @ (to * np.eye(3) + (kl - to) * np.outer(u, u))
        V = V + W[i, k + 1 : k + 2] * ((v[i] - P[b]) @ M.T + pos)
        a = pos
        pos = pos + R @ L * kl
        J.append((a, pos)), D.append(-(R @ _un(n[k] - u * (n[k] @ u))))
    return V, ph, pad, J, np.array(D)


def _otr(a, b, c, d):
    """Расстояние между отрезками: по точкам, этого хватает."""
    t = np.linspace(0, 1, 7)[:, None]
    A, B = a + (b - a) * t, c + (d - c) * t
    return np.linalg.norm(A[:, None] - B[None], axis=2).min()


def reshit(sdf, kas, A0, c0, r0, h, sig_c=0.012, sig_r=20.0, sig=None, tochki=None, dav=0.0010, opl=None, ruk=1.0, shagi=70, ryad=None, lad_kas=0.0, list_t=None):
    """sdf(P) — расстояние до вещи в её осях (метры). kas = {палец: (фаланги, вес)}. A0 — привычные углы. c0, r0 — где вещь в кисти (метры кисти × h) и
    как повёрнута (матрица: столбцы — оси вещи в осях кисти). tochki = {палец: точка вещи, где лежит подушечка}. → углы, место, поворот, отчёт"""
    from scipy.optimize import least_squares

    v = _baza()[0]
    lad = v[_tochki()[5]]
    N0 = [len(A0[f]) for f in FI]
    q0 = np.concatenate([np.asarray(A0[f], "f8") for f in FI])
    s0 = np.concatenate([np.array((7, 14, 10, 16, 14), "f8") if f == "thumb" else np.array((4, 14, 14, 9), "f8") for f in FI]) * (1 if sig is None else sig)
    lo = np.concatenate([np.array((-34, -10, -8, -10, -14), "f8") if f == "thumb" else np.array((-14, -14, -2, -4), "f8") for f in FI])
    hi = np.concatenate([np.array((22, 78, 40, 62, 72), "f8") if f == "thumb" else np.array((14, 92, 108, 72), "f8") for f in FI])
    q0 = np.clip(q0, lo + 0.01, hi - 0.01)
    from scipy.spatial.transform import Rotation as Ro

    def razb(x):
        q = x[:21] * 10
        o, A = 0, {}
        for f, n in zip(FI, N0):
            A[f] = q[o : o + n]
            o += n
        # x0..: углы /10, место /0.01, поворот в десятках градусов
        return A, c0 + x[21:24] * 0.01, r0 @ Ro.from_rotvec(np.radians(x[24:27] * 10)).as_matrix()

    def ost(x, otch=False):
        A, c, R = razb(x)
        q = x[:21] * 10
        e = [(q - q0) / s0 * 0.16, x[21:24] * 0.01 / sig_c * 0.12, x[24:27] * 10 / sig_r * 0.12]
        d_ = lambda P: sdf((P * h - c) @ R)
        J_, O = {}, {}
        for i, f in enumerate(FI):
            V, ph, pad, J, D = palec(i, A[f])
            J_[f] = J
            if list_t:  # тонкое: большой только спереди, остальные только сзади — насквозь нельзя
                Q = (V * h - c) @ R
                z_ = (-Q[:, 2] if f == "thumb" else Q[:, 2]) + list_t / 2
                e.append([max(0.0, np.minimum(z_, Q[:, 1] + 0.016).max() - 0.0008) / 0.0012])
            d = d_(V)
            for b in range(3):
                e.append([max(0.0, -(d[ph == b].min() + dav)) / 0.0005])
            O[f] = [round(1000 * float(d[ph == b].min()), 1) for b in range(3)]
            if f in kas:
                fl, w = kas[f]
                for b in fl:
                    m = (ph == b) & pad
                    g = np.sort(d[m])[:14].mean()
                    e.append([w * (g + 0.4 * dav) / 0.0008])
                    p = V[m][np.argsort(d[m])[:14]].mean(0)
                    k = np.array([float(d_((p + t)[None])[0]) for t in np.eye(3) * 0.0006])
                    k = _un(k - float(d_(p[None])[0]))
                    e.append([w * 1.1 * max(0.0, 1.0 + float(D[b] @ k) - 0.06)])
                    if tochki and f in tochki and b == fl[-1]:
                        e.append(w * 0.5 * (((p * h - c) @ R) - np.asarray(tochki[f])) / 0.004)
        e.append([max(0.0, -(d_(lad).min() + 0.0005)) / 0.0005])
        O["ладонь"] = round(1000 * float(d_(lad).min()), 1)
        T = J_["thumb"]
        for f in FI[1:]:
            for a in (1, 2):
                for b in (0, 1, 2):
                    e.append([max(0.0, 0.0165 - _otr(*T[a], *J_[f][b])) / 0.0012])
        for a, b in zip(FI[1:-1], FI[2:]):
            for k in (1, 2):
                e.append([max(0.0, 0.0150 - _otr(*J_[a][k], *J_[b][k])) / 0.0015])
        if ryad:  # кулак: соседние пальцы согнуты почти одинаково и не растопырены
            for a, b in zip(FI[1:-1], FI[2:]):
                e.append((np.asarray(A[a][1:]) - np.asarray(A[b][1:])) / ryad)
            e.append((np.array([A[f][0] for f in FI[1:]]) - np.array([A0[f][0] for f in FI[1:]])) / 1.5)
        if lad_kas:
            e.append([lad_kas * d_(lad).min() / 0.0015])
        if opl is not None:
            e.append(opl(J_, c, R, h))
        r = np.concatenate([np.atleast_1d(np.asarray(z, "f8")) for z in e])
        return (r, O) if otch else r

    x0 = np.zeros(27)
    x0[:21] = q0 / 10
    L_, H_ = np.r_[lo / 10, np.full(6, -9.0)], np.r_[hi / 10, np.full(6, 9.0)]
    l = None
    g = np.random.default_rng(1)
    for i in range(ruk if isinstance(ruk, int) else 3):
        x = x0.copy()
        if i:
            x[21:24] += g.normal(0, 0.7, 3)
            x[:21] = np.clip(x[:21] + g.normal(0, 0.5, 21), L_[:21] + 0.01, H_[:21] - 0.01)
        z = least_squares(ost, x, bounds=(L_, H_), diff_step=2e-3, max_nfev=shagi, x_scale=1.0)
        if l is None or z.cost < l.cost:
            l = z
        if l.cost < 2.0:
            break
    A, c, R = razb(l.x)
    return {f: [round(float(a), 2) for a in A[f]] for f in FI}, c, R, dict(cena=round(float(l.cost), 2), **ost(l.x, True)[1])


# ------------------------------------------------------------ что держим
E3 = np.eye(3)


def os_(x=None, y=None, z=None):
    """Поворот вещи: две её оси в осях кисти (большой −x, пальцы +y, тыл +z)."""
    if x is not None and z is not None:
        z = _un(np.asarray(z, "f8")); x = np.asarray(x, "f8"); x = _un(x - z * (x @ z)); y = np.cross(z, x)
    elif y is not None and z is not None:
        z = _un(np.asarray(z, "f8")); y = np.asarray(y, "f8"); y = _un(y - z * (y @ z)); x = np.cross(y, z)
    return np.stack([x, y, z], 1)


ZAK = {}


def zak(imya, **k):
    ZAK[imya] = k


SHCH = dict(thumb=(-4, 44, 6, 14, 12), index=(-3, 40, 38, 18), middle=(0, 46, 42, 20), ring=(-1, 58, 58, 30), little=(-4, 64, 62, 32))
TRI = dict(thumb=((2,), 1.0), index=((2,), 1.0), middle=((2,), 0.9))
# нос: щепоть из трёх пальцев, шарик на подушечках
zak("нос", sdf=lambda: shar((0, 0, 0), 0.0250), kas=TRI, A0=SHCH, c0=(-0.034, 0.118, -0.052), r0=E3)
# нос лежит в сложенной ладони: пальцы поднялись вокруг, большой придерживает сбоку
zak("нос в ладони", sdf=lambda: shar((0, 0, 0), 0.0250), kas=dict(thumb=((2,), 1.0), index=((1, 2), 0.7), middle=((1, 2), 0.8), ring=((2,), 0.6)),
    A0=dict(thumb=(-12, 40, 4, 18, 16), index=(1, 40, 46, 26), middle=(0, 42, 48, 28), ring=(-1, 44, 50, 28), little=(-5, 42, 50, 28)), c0=(-0.018, 0.092, -0.042), r0=E3)
# тонкое держат двумя подушечками. Оси: касание большого в начале, z к большому, y — вглубь листа, край листа при y = −0.016
def list_(t):
    return lambda: korob(0.20, 0.20, t, np.array([[1, 0, 0, 0], [0, 1, 0, 0.100 - 0.016], [0, 0, 1, 0], [0, 0, 0, 1.0]]), min(0.0004, t * 0.2))


LI = os_(y=(0.10, 0.55, -0.80), z=(-0.25, -0.75, -0.60))
PL = dict(thumb=(-2, 46, 6, 20, 14), index=(-3, 42, 44, 14), middle=(0, 46, 46, 16), ring=(-1, 40, 48, 20), little=(-4, 40, 46, 20))
for n_, t_ in (("лист", 0.0030), ("ткань", 0.0060), ("пачка", 0.0130)):
    zak(n_, sdf=list_(t_), kas=TRI, A0=PL, c0=(-0.040, 0.095, -0.060), r0=LI, sig_c=0.03, sig_r=60.0,
        tochki=dict(thumb=(0.0, 0.0, t_ / 2), index=(-0.009, 0.004, -t_ / 2), middle=(0.010, 0.002, -t_ / 2)), list_t=t_, vid=("короб", 0.10, 0.10, t_, 0.034))
# прут и ручка: кулак вокруг, прут лежит в сгибах пальцев, большой накрывает сверху. Ось вещи — z, к большому
KUL = dict(thumb=(-20, 46, 2, 12, 10), index=(2, 62, 82, 44), middle=(0, 64, 84, 46), ring=(-1, 66, 84, 46), little=(-3, 68, 80, 44))
OB = dict(index=((2,), 0.6), middle=((2,), 0.6), ring=((2,), 0.6), little=((2,), 0.5), thumb=((2,), 0.5))
for n_, r_ in (("прут", 0.0105), ("ручка", 0.0085)):
    zak(n_, sdf=(lambda r=r_: palka([(0, 0, -0.4), (0, 0, 0.4)], r)), kas=OB, A0=KUL, c0=(0.0, 0.082, -0.030), r0=os_(y=(0.0, 1.0, 0.0), z=(-1.0, 0.12, 0.0)), sig_c=0.010, sig_r=8.0, ryad=9.0, lad_kas=0.25, zakryt=True, vid=("труба", r_, [(0, 0, -0.12), (0, 0, 0.12)]))
# прутья решётки от первого лица: большой обошёл прут с ближней стороны и виден
for n_, z_ in (("прут а", 0.020), ("прут б", 0.034), ("прут в", 0.046)):
    zak(n_, sdf=(lambda: palka([(0, 0, -0.4), (0, 0, 0.4)], 0.0105)), kas=dict(index=((1, 2), 0.6), middle=((1, 2), 0.6), ring=((1, 2), 0.6), little=((2,), 0.5), thumb=((2,), 0.9)), A0={**KUL, "thumb": (18, 60, 0, 10, 14)},
        c0=(0.0, 0.080, -0.030), r0=os_(y=(0.0, 1.0, 0.0), z=(-1.0, 0.12, 0.0)), sig_c=0.012, sig_r=10.0, ryad=9.0, lad_kas=0.4, tochki=dict(thumb=(-0.0085, -0.0062, z_)), zakryt=True)
# обод руля (кольцо 0.186, толщина из salon14): ладонь снаружи, пальцы за обод, большой на ближней стороне. Оси: x — от середины руля, z — вверх по ободу к большому
def _obod(P, RO=0.186, RT=0.0165):
    return np.hypot(np.hypot(P[:, 0] + RO, P[:, 2]) - RO, P[:, 1]) - RT


zak("руль", sdf=lambda: _obod, kas=dict(index=((1, 2), 0.6), middle=((1, 2), 0.6), ring=((1, 2), 0.6), little=((2,), 0.5), thumb=((2,), 0.9)),
    A0=dict(thumb=(18, 60, 0, 10, 14), index=(2, 50, 52, 34), middle=(0, 54, 54, 36), ring=(-1, 56, 54, 36), little=(-3, 56, 52, 36)),
    c0=(0.0, 0.080, -0.036), r0=os_(y=(0.0, 0.97, -0.26), z=(-1.0, 0.10, 0.0)), sig_c=0.012, sig_r=10.0, ryad=9.0, lad_kas=0.4, tochki=dict(thumb=(-0.0130, -0.0100, 0.034)))
# стакан: сбоку, пальцы обошли стенку, большой с другой стороны. Ось z вверх, дно в нуле
ST = dict(thumb=(2, 40, 4, 12, 10), index=(3, 28, 30, 16), middle=(1, 30, 34, 18), ring=(-1, 30, 36, 18), little=(-3, 28, 36, 16))
def _kruzhka():
    k = stolb(0.0415 / 0.94, -0.05, 0.150)
    return lambda P: np.minimum(k(P), P[:, 2] + 0.001)  # и опора под дном


# кружка в натуральную величину (радиус 41,5 мм, высота 92,5) для кисти 0,94: четыре пальца спереди, большой с другой стороны стенки, ниже края.
# столб нарочно выше кружки, чтобы палец не перевалил через край внутрь
zak("стакан кружка", sdf=_kruzhka, kas=dict(thumb=((2,), 1.0), index=((1, 2), 0.8), middle=((1, 2), 0.9), ring=((1, 2), 0.8), little=((2,), 0.6)), A0=dict(ST, thumb=(8, 45, 4, 12, 10)),
    c0=(0.0, 0.080, -0.058), r0=os_(y=(0.0, 1.0, 0.0), z=(-1.0, 0.0, 0.0)), sig_c=0.015, sig_r=25.0, os_z=0.052, tochki=dict(thumb=(0.0, -0.044, 0.078)))
zak("стакан", sdf=lambda: stolb(0.0415, 0.0, 0.092), kas=dict(thumb=((2,), 1.0), index=((1, 2), 0.8), middle=((1, 2), 0.9), ring=((2,), 0.8), little=((2,), 0.6)), A0=ST,
    c0=(0.0, 0.085, -0.055), r0=os_(y=(0.0, 1.0, 0.0), z=(-1.0, 0.0, 0.0)), sig_c=0.03, sig_r=25.0, vid=("столб", 0.0415, 0.0, 0.092), os_z=0.029)


def _sbor(imya):
    return _C.setdefault("json", json.load(open(FN)) if os.path.exists(FN) else {})[imya]


class Zahvat(Hvat):
    """Готовый хват: запястье и оси кисти в осях вещи."""

    def __init__(s, imya, sd, k=1.0):
        D = _sbor(imya)
        s.sd, s.imya, s.hk, s.sdf = sd, f"х15-{imya}", D["h"] * k, None
        s.mir = np.array([-1.0 if sd > 0 else 1.0, 1, 1])
        c, R = np.array(D["c"]) * k, np.array(D["R"])
        if sd > 0:  # левая — зеркало правой: вещь отражается по своей x
            m = np.diag([-1.0, 1, 1])
            c, R = m @ c, m @ R @ m
        s.W, s.R = -R.T @ c, R.T
        s.f, s.b = s.R[:, 1], s.R[:, 2]
        s.c = c  # середина вещи в осях кисти, метры
        s.A = {f: tuple(a) for f, a in D["A"].items()}
        kist10.POZY[s.imya] = s.A


    def na(s, K):
        """Тот же хват в осях другой вещи: K — где в ней стоят оси хвата (для листа: касание, z к большому, y вглубь)."""
        import copy
        q = copy.copy(s)
        q.W, q.R = K[:3, :3] @ s.W + K[:3, 3], K[:3, :3] @ s.R
        q.f, q.b = q.R[:, 1], q.R[:, 2]
        return q

    def osi(s, c, f, b):
        """Шар: где он в мире, куда пальцы и тыл → запястье и оси."""
        from obem11 import axes
        R = axes(_un(np.asarray(f, "f8")), _un(np.asarray(b, "f8")))
        return np.asarray(c, "f8") - R @ s.c, R[:, 1], R[:, 2]

    def derzhit(s, m, c, f, b, pole=None, doli=None, dW=0.0, **k):
        W, f, b = s.osi(c, f, b)
        return m.ruka(s.sd, W + dW, [(s.imya, 1.0)] if doli is None else doli, f, b, None, pole, **k)


def K_(p, y, z):
    """Оси листа в осях вещи: точка касания, куда вглубь, куда смотрит большой."""
    z = _un(np.asarray(z, "f8"))
    y = np.asarray(y, "f8")
    y = _un(y - z * (y @ z))
    M = np.eye(4)
    M[:3, 0], M[:3, 1], M[:3, 2], M[:3, 3] = np.cross(y, z), y, z, p
    return M


def Kp(h, p, z, f):
    """Оси прута в осях вещи: p — точка на пруте под ладонью, z — вдоль него к большому, пальцы смотрят по возможности вдоль f."""
    z = _un(np.asarray(z, "f8"))
    f = np.asarray(f, "f8")
    f = _un(f - z * (f @ z))
    a = _un(h.f * [1, 1, 0])
    A = np.stack([a, np.cross([0, 0, 1.0], a), [0, 0, 1.0]], 1)
    B = np.stack([f, np.cross(z, f), z], 1)
    M = np.eye(4)
    M[:3, :3], M[:3, 3] = B @ A.T, p
    return M


def ot_glaza(d, f):
    """Кисть большим к камере: d — куда смотрит камера, f — куда пальцы. → пальцы, тыл правой руки (у левой тыл наоборот)."""
    d = _un(np.asarray(d, "f8"))
    f = np.asarray(f, "f8")
    f = _un(f - d * (f @ d))
    return f, _un(np.cross(d, f))


def H(imya, sd=-1, k=1.0):
    q = ("х", imya, sd, round(k, 4))
    if q not in _C:
        _C[q] = Zahvat(imya, sd, k)
    return _C[q]


def schitat(imya):
    Z = dict(ZAK[imya])
    Z.pop("vid", None)
    oz = Z.pop("os_z", None)
    if oz is not None:  # рука на этой высоте вещи
        Z["c0"] = np.asarray(Z["c0"]) - np.asarray(Z["r0"])[:, 2] * oz
    if Z.pop("zakryt", False):  # начало — пальцы, догнутые до вещи по одному
        r0 = np.asarray(Z["r0"], "f8")
        q = Hvat("нач", -1, -r0.T @ np.asarray(Z["c0"], "f8"), r0[1], r0[2], Z["sdf"](), h=Z.get("h", 0.95), prizhat=True, razv=(2, 0, -2, -4))
        Z["A0"] = {**{f: q.A[f] for f in FI[1:]}, "thumb": Z["A0"]["thumb"]}
        Z["c0"] = -r0 @ q.W
    h = Z.pop("h", 0.95)
    A, c, R, o = reshit(Z.pop("sdf")(), Z.pop("kas"), Z.pop("A0"), np.asarray(Z.pop("c0"), "f8"), np.asarray(Z.pop("r0"), "f8"), h, **Z)
    return imya, dict(A=A, c=[round(float(x), 5) for x in c], R=[[round(float(x), 6) for x in r] for r in R], h=h, otchet=o)


if __name__ == "__main__":
    from multiprocessing import Pool
    import time

    n = sys.argv[1:] or list(ZAK)
    t = time.time()
    with Pool(min(4, len(n))) as p:
        for i, d in p.imap_unordered(schitat, n):
            B = json.load(open(FN)) if os.path.exists(FN) else {}
            B[i] = d
            json.dump(B, open(FN, "w"), ensure_ascii=False, indent=1)
            print(f"{time.time() - t:.0f} с", i, d["otchet"], {f: [round(x) for x in a] for f, a in d["A"].items()}, "место", d["c"], flush=True)

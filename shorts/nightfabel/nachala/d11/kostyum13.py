"""Костюм финала вблизи: детали, которые читаются с телефона. Андрей 30.12: «нет чёткости, проработки деталей».
Добавлено: карман с листочкой, петли у пуговиц и на лацкане, роговые пуговицы, три пуговицы на рукаве, глубокие заломы на локте, расстёгнутый ворот углом.
Подключать после lyudi13. Новые куски вставляются перед руками: чужой код берёт руки с конца списка."""
import numpy as np, cv2
import kostyum10 as K10, obem11 as Ob
import lyudi13

KTO = ("vadim", "ty", "muzh")
Ob.MAT["vadim"]["pug"] = Ob.mat2("5c4a40", "33262a", "140c14", "08050a", "fff0d8", "4a3a3c", hard=0, hiw=1.0, line=0.30)  # рог
PETL = {w: Ob.mat2(c, d, "0a1020", "060a14", c, d, hard=0, hiw=0.0, line=0.0) for w, c, d in (("vadim", "1c3050", "14233e"), ("ty", "181e38", "10152a"), ("muzh", "3c0e1a", "280812"))}
_ku, _ru, _sk, _fo, _de, _vo = Ob._odezhda_kuski, Ob._rukav, Ob._skladki, Ob._forma_kostyuma, Ob.Obem.detali, Ob._vorotnichok
_A = dict(who=None)


def _kuski(who, zb):
    r = _ku(who, zb)
    if who not in ("vadim", "ty"):
        return r
    w, q = K10.MK[who]["w"], K10.MK[who]["n"] / 5.9
    dy = 0.0 if Ob.GALY.get(who) else -1.0  # у тебя галстук затянут, узел выше
    r.append((Ob._kusok([(7.6 * w, 24.0), (13.0 * w, 22.4), (13.3 * w, 24.9), (7.9 * w, 26.5)], zb, 0.40, 0.3, 0.20, n=40, m=50), "tkan"))
    # стойка ворота двумя половинами: ровный край по шее вместо волны, где шея проходила сквозь грудь
    con = lambda x, y: (7.0 + 0.27 * np.maximum(y, 0)) * np.sqrt(np.clip(1 - (x / 9.7) ** 2, 0.02, 1))
    f = lambda x, y: np.maximum(zb(x, y) - 0.95, con(x, y) * Ob._s(12.5, 8.5, y))
    for s in (1, -1):
        r.append((Ob._kusok([(s * 5.9 * q, 1.2), (s * 4.6 * q, 4.1 + dy, s * 2.4 * q, 5.35 + dy), (s * 1.2 * q, 5.75 + dy, -0.25 if s > 0 else 0.0, 5.90 + dy), (-0.25 if s > 0 else 0.0, 10.6), (s * 6.0 * q, 10.6)], f, 0.13 + 0.10 * (s > 0), 0.6, 0.12, n=120, m=44), "rub"))
    return r


def _forma(who, P):
    o = Ob._skladki
    if who in KTO:
        Ob._skladki = lambda x, y, v: 1.7 * _sk(x, y, v)
    try:
        return _fo(who, P)
    finally:
        Ob._skladki = o


def _rukav(S, E, W, r, k=1.0, vn=(0, 0, 1.0)):
    P, C, rad = _ru(S, E, W, r, k, vn)
    if _A["who"] in KTO:  # заломы те же, но глубже
        c = P.mean(1, keepdims=True)
        d = np.linalg.norm(P - c, axis=2)
        g = cv2.GaussianBlur(d.astype("f4"), (0, 0), 7, borderType=cv2.BORDER_REPLICATE)
        i = np.arange(len(P)) / (len(P) - 1)
        q = (np.clip((i - 0.30) / 0.12, 0, 1) * np.clip((1 - i) / 0.10, 0, 1))[:, None]  # у плеча не трогать: рукав раздувался фонариком
        P = c + (P - c) * ((d + 0.95 * q * (d - g)) / np.maximum(d, 1e-6))[..., None]
    return P, C, rad


_r0 = Ob.Obem._ruka


def _ruka(s, *a, **k):
    _A["who"] = s.who
    try:
        return _r0(s, *a, **k)
    finally:
        _A["who"] = None


def _disk(p, n, r, mat, dyry):
    """Пуговица: диск с бортиком и четырьмя дырками, лицом по n."""
    from lib import Geo

    g = Geo()
    u = Ob.un(np.cross(n, [0.3, 0.2, 1.0]))
    M = np.eye(4)
    M[:3, 0], M[:3, 1], M[:3, 2], M[:3, 3] = u, np.cross(n, u), n, p
    g.lathe([(0, 0.16 * r), (0.62 * r, 0.16 * r), (0.70 * r, 0.30 * r), (0.90 * r, 0.32 * r), (r, 0.18 * r), (r, -0.1 * r)], mat, M, 28, 50)
    for a in range(4):
        b = np.pi / 4 + a * np.pi / 2
        g.lathe([(0, 0.02 * r), (0.11 * r, 0.02 * r), (0.11 * r, 0)], dyry, M @ np.array([[1, 0, 0, 0.26 * r * np.cos(b)], [0, 1, 0, 0.26 * r * np.sin(b)], [0, 0, 1, 0.165 * r], [0, 0, 0, 1]]), 10, 50)
    return g.done()


PUG_ZNAK = [1.0]


def _detali(s):
    if hasattr(s, "_k13") or s.who not in KTO or s.tolko:
        return _de(s)
    D = list(_de(s))
    n = len(D) - 3 * len(s.arms)
    A, mt = s.B, PETL[s.who]
    dob = []

    def put(P):  # сетка в единицах костюма → мир
        V = P.reshape(-1, 3) @ A[:3, :3].T + A[:3, 3]
        T = Ob._setka(P.shape[0], P.shape[1])
        N = np.cross(V[T[:, 1]] - V[T[:, 0]], V[T[:, 2]] - V[T[:, 0]])
        Q = np.zeros_like(V)
        for i in range(3):
            np.add.at(Q, T[:, i], N)
        Q /= np.maximum(np.linalg.norm(Q, axis=1, keepdims=True), 1e-12)
        if (Q @ (A[:3, 2] / np.linalg.norm(A[:3, 2]))).mean() < 0:
            Q = -Q
        dob.append((V, Q, np.full((len(V), 2), -1.0), T, np.full(len(T), mt)))

    Pf, _, _, _, pug = Ob._forma_kostyuma(s.who, s.P)
    from scipy.interpolate import griddata

    pts, zz = Pf[::3, ::3, :2].reshape(-1, 2), Pf[::3, ::3, 2].ravel()
    ok = np.isfinite(pts).all(1) & np.isfinite(zz)
    zb = lambda x, y: griddata(pts[ok], zz[ok], (x, y), method="linear", fill_value=float(np.nanmax(zz)) - 3)
    for x, y, _z in pug:  # петля от пуговицы к краю борта
        X_, Y_ = np.meshgrid(np.linspace(x - 2.35, x - 0.75, 8), np.linspace(y - 0.13, y + 0.13, 4))
        put(np.stack([X_, Y_, zb(X_, Y_) + 0.10], -1))
    for a in s.arms:  # пуговицы на рукаве: у ребра ладони, пришиты к манжете. Раньше место искалось заново в каждом кадре, и они ездили
        R, f = a["ruk"], Ob.un(a["W"] - a["E"])
        J = a["J"][:, :3]
        reb = J[6] - J[0]  # от указательного к мизинцу
        tyl = np.cross(J[6] - J[0], J[3] - a["W"])
        tyl = tyl * np.sign(tyl @ a["R"][:, 2])
        nk = Ob.un(0.62 * Ob.un(reb - f * (reb @ f)) + 0.78 * Ob.un(tyl - f * (tyl @ f)) * PUG_ZNAK[0])
        c = R.mean(1)
        L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(c, axis=0), axis=1))]
        for z in (0.020, 0.037, 0.054):
            s_ = L[-1] - z
            i = min(int(np.searchsorted(L, s_)) - 1, len(L) - 2)
            q = (s_ - L[i]) / max(L[i + 1] - L[i], 1e-9)
            K_, c_ = R[i] * (1 - q) + R[i + 1] * q, c[i] * (1 - q) + c[i + 1] * q
            e2 = np.cross(f, nk)
            D_ = K_ - c_
            u_, r_ = np.arctan2(D_ @ e2, D_ @ nk), np.hypot(D_ @ e2, D_ @ nk)
            o_ = np.argsort(u_)
            r0 = np.interp(0.0, u_[o_], r_[o_], period=2 * np.pi)
            g = _disk(c_ + nk * (r0 + 0.0004), nk, 0.0062, Ob.MAT[s.who]["pug"], mt)
            dob.append((g["V"], g["N"], np.full((len(g["V"]), 2), -1.0), g["T"], g["G"]))
    s._d = D[:n] + dob + D[n:]
    s._k13 = 1
    return s._d


def _vorot(who):
    """Ворот расстёгнут: спереди край рубашки идёт углом к узлу, а не волной по шее."""
    P = _vo(who)
    if who != "vadim" or not Ob.GALY.get(who):
        return P
    x, z, nn = P[..., 0], P[..., 2], K10.MK[who]["n"] + 0.6
    k = np.clip(1 - np.abs(x) / nn, 0, 1)
    P = P.copy()
    P[..., 1] += np.where(z > -0.6, 3.4 * k**1.05 - 0.9 * np.clip(4 * k * (1 - k), 0, 1), 0)
    return P


Ob._odezhda_kuski, Ob._rukav, Ob._forma_kostyuma, Ob._vorotnichok = _kuski, _rukav, _forma, _vorot
Ob.Obem._ruka, Ob.Obem.detali = _ruka, _detali

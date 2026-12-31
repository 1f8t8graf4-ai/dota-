"""Рука 31.12, общие правила для всех сцен. Раньше позу запястья и локтя каждая сцена ставила числами, пределов не было,
и любая новая сцена могла вывернуть кисть. Теперь каждая рука проходит здесь:
 1) локоть сам поворачивается вокруг оси плечо–запястье туда, где запястью удобно (в пределах 75° от того, что просит сцена);
 2) у рук от первого лица плеча в кадре нет, поэтому оно сдвигается, пока запястье не станет прямым;
 3) суставы пальцев не гнутся дальше живых: пределы в kist10.pose;
 4) всё, что осталось за пределом, записывается в ZHUR — proby/proverka_ruk.py проходит по фильму и не пускает такой кадр в просчёт.

Углы запястья: сгиб (к ладони), разгиб (к тылу), к мизинцу, к большому."""
import numpy as np
import obem11 as Ob
import kist10

UDOB = dict(sgib=38.0, razg=42.0, mizin=20.0, bolsh=12.0)  # до сих пор даром
PRED = dict(sgib=68.0, razg=66.0, mizin=36.0, bolsh=24.0)  # дальше живая кисть не идёт
ZHUR = None  # сюда пишет проверка: список словарей
_BOL = {}


def ugly(f0, R, sd):
    """f0 — предплечье к запястью, R — оси кисти (поперёк, к пальцам, тыл). → сгиб(+)/разгиб(−), к мизинцу(+)/к большому(−)."""
    if "x" not in _BOL:
        j = kist10._baza()[1]
        _BOL["x"] = np.sign(j[1, 0] - j[13, 0])  # с какой стороны большой у правой кисти
    x, y, z = f0 @ R[:, 0], f0 @ R[:, 1], f0 @ R[:, 2]
    bol = x * _BOL["x"] * (-1 if sd > 0 else 1)
    return np.degrees(np.arctan2(z, y)), np.degrees(np.arcsin(np.clip(bol, -1, 1)))


def lishnee(a, b, L=UDOB):
    """Сколько градусов сверх L."""
    e = np.maximum(0, a - L["sgib"]) + np.maximum(0, -a - L["razg"])
    g = np.maximum(0, b - L["mizin"]) + np.maximum(0, -b - L["bolsh"])
    return np.hypot(e, g)


def bolshoj(R, sd):
    """В какую сторону от кисти большой палец (в мире)."""
    ugly(np.array([0, 1.0, 0]), np.eye(3), sd)
    return R[:, 0] * _BOL["x"] * (-1 if sd > 0 else 1)


def skrut(S, E, W, R, sd):
    """Поворот предплечья вокруг себя: + ладонью вниз, − ладонью вверх; 0 — большой палец смотрит к плечу. → (градусы, предел).
    У почти прямой руки доворачивает ещё и плечо, поэтому предел шире."""
    f = Ob.un(W - E)
    u = Ob.un(S - E)
    n = u - f * (u @ f)
    if np.linalg.norm(n) < 0.05:
        return 0.0, 180.0
    n = Ob.un(n)
    th = bolshoj(R, sd)
    th = Ob.un(th - f * (th @ f))
    a = np.degrees(np.arctan2(np.cross(n, th) @ f, n @ th))
    fi = np.degrees(np.arccos(np.clip(u @ f, -1, 1)))  # угол в локте: 180 — прямая
    return float(a * (1 if sd > 0 else -1)), 92.0 + 68.0 * float(np.clip((fi - 115.0) / 50.0, 0, 1))


def _krug(S, W, a, b, pole):
    d = np.linalg.norm(W - S)
    u = (W - S) / max(d, 1e-9)
    d = min(d, (a + b) * 0.999)
    x = (a * a - b * b + d * d) / (2 * d)
    r = np.sqrt(max(a * a - x * x, 0.0))
    p = pole - u * (pole @ u)
    p = Ob.un(p)
    return S + u * x, r, p, np.cross(u, p)


_lok = Ob.lokot
_teper = {}


def lokot(S, W, a, b, pole, pol=None):
    """Как в obem11, но вокруг оси плечо–запястье ищется место, где запястье не заломлено."""
    if not _teper:
        return _lok(S, W, a, b, pole, pol)
    R, sd = _teper["R"], _teper["sd"]
    C, r, p, q = _krug(S, W, a, b, np.asarray(pole, "f8"))
    t = np.radians(np.arange(-75, 76, 3.0))
    E = C + r * (np.cos(t)[:, None] * p + np.sin(t)[:, None] * q)
    f = Ob.un(W - E)
    c = np.zeros(len(t))
    for i in range(len(t)):
        c[i] = (lishnee(*ugly(f[i], R, sd)) / 9.0) ** 2 + (np.degrees(t[i]) / 48.0) ** 2
    if pol is not None:
        c = c + (np.maximum(0, pol - E[:, 2]) / 0.02) ** 2
    i = int(np.argmin(c))
    if 0 < i < len(t) - 1:  # между отсчётами: локоть не скачет ступенями
        l, m, n = c[i - 1], c[i], c[i + 1]
        k = np.clip((l - n) / (2 * (l - 2 * m + n) + 1e-9), -0.5, 0.5)
        ug = t[i] + k * (t[1] - t[0])
    else:
        ug = t[i]
    return _lok(S, W, a, b, np.cos(ug) * p + np.sin(ug) * q, pol)


Ob.lokot = lokot
_r0 = Ob.Obem._ruka
SVOB = {"relax", "open1", "open2", "kulak", "press", "lezh", "nad"}  # в руке ничего нет: кисть можно довернуть


def _zhat(a, b, L):
    return float(np.clip(a, -L["razg"], L["sgib"])), float(np.clip(b, -L["bolsh"], L["mizin"]))


def _vek(a, b, sd):
    """Куда смотрит предплечье в осях кисти при таких углах."""
    bol = _BOL["x"] * (-1 if sd > 0 else 1)
    a, b = np.radians(a), np.radians(b)
    return np.array([np.sin(b) * bol, np.cos(b) * np.cos(a), np.cos(b) * np.sin(a)])


def _pov(u, v):
    """Кратчайший поворот u → v."""
    w, c = np.cross(u, v), float(u @ v)
    K = np.array([[0, -w[2], w[1]], [w[2], 0, -w[0]], [-w[1], w[0], 0]])
    return np.eye(3) + K + K @ K / max(1 + c, 1e-6)


def _ruka(s, sd, W, ps, fing, back, stol, pole, h, r):
    W = np.asarray(W, "f8")
    R = Ob.axes(Ob.un(np.asarray(fing, "f8")), Ob.un(np.asarray(back, "f8")))
    k = s.k
    a_, b_ = Ob.LU * Ob.U * k, Ob.LF * Ob.U * k
    S = s.at(sd * (20.3 * Ob.K10.MK[s.who]["w"] + 0.9 - r[0] / Ob.U), 6.7 + r[0] / Ob.U, 0.6)
    d = np.linalg.norm(W - S)
    if d > (a_ + b_) * 0.97:
        S = S + (W - S) / d * min(0.05 * k, d - (a_ + b_) * 0.97)
    po = np.asarray(pole if pole is not None else s.r * sd - s.up * 0.9, "f8")
    pol = None if stol is None else stol + r[1] * 0.98 * k
    _teper.update(R=R, sd=sd)
    try:
        E, _ = lokot(S, W, a_, b_, po, pol)
        f0 = Ob.un(W - E)
        x, y = ugly(f0, R, sd)
        if s.tolko and lishnee(x, y) > 0.5:
            # плеча в кадре нет: предплечье само встаёт вдоль кисти, плечо едет следом
            f1 = Ob.un(R @ _vek(*_zhat(x, y, UDOB), sd))
            E1 = W - f1 * b_
            if pol is not None and E1[2] < pol:
                E1[2] = pol
                f1 = Ob.un(W - E1)
                E1 = W - f1 * b_
            s._uvod = float(np.degrees(np.arccos(np.clip(f0 @ f1, -1, 1))))
            q = Ob.un(S - E1)
            q = Ob.un(q + 0.25 * -f1)  # рука почти прямая: в кадре один рукав без лишнего локтя
            S1 = E1 + q * a_
            p1 = E1 - (S1 + W) / 2
            at = s.at
            s.at = lambda *a, **kk: S1
            _teper.clear()  # локоть уже найден
            try:
                return _r0(s, sd, W, ps, fing, back, None, p1, h, r)
            finally:
                del s.at
        n = [ps] if isinstance(ps, str) else [a for a, b in ps if b > 0.02]
        if not s.tolko and lishnee(x, y, PRED) > 0.5 and all(a in SVOB for a in n):
            x1, y1 = _zhat(x, y, {a: 0.9 * b for a, b in PRED.items()})
            if stol is not None:  # лежит на столе: довернуть можно только в плоскости стола
                v = R.T @ f0
                g = np.hypot(v[0], v[1])
                v1 = np.array([_vek(0, y1, sd)[0] * 1.0, 0, v[2]])
                v1[0] = np.clip(v1[0], -g, g)
                v1[1] = np.sqrt(max(g * g - v1[0] ** 2, 0))
            else:
                v, v1 = R.T @ f0, _vek(x1, y1, sd)
            R1 = R @ _pov(Ob.un(v), Ob.un(v1)).T
            fing, back = R1[:, 1], R1[:, 2]
            _teper.update(R=R1)
        return _r0(s, sd, W, ps, fing, back, stol, pole, h, r)
    finally:
        _teper.clear()


Ob.Obem._ruka = _ruka
_ruka0 = Ob.Obem.ruka


def ruka(s, sd, W, ps, fing, back, *a, **k):
    s._uvod = 0.0
    q = _ruka0(s, sd, W, ps, fing, back, *a, **k)
    if ZHUR is not None:
        x, y = ugly(Ob.un(q["W"] - q["E"]), q["R"], sd)
        S_ = s.at(sd * (20.3 * Ob.K10.MK[s.who]["w"] + 0.9 - 0.0595 / Ob.U), 6.7 + 0.0595 / Ob.U, 0.6)
        kr, pr = skrut(np.asarray(S_), np.asarray(q["E"]), np.asarray(q["W"]), q["R"], sd)
        ZHUR.append(dict(krut=kr, krutpred=pr, bolv=float(bolshoj(q["R"], sd)[2]), kto=s.who, sd=sd, W=q["W"].tolist(), sgib=float(x), bok=float(y), sverh=float(lishnee(x, y, PRED)), uvod=s._uvod, ps=ps if isinstance(ps, str) else "+".join(n for n, b in ps if b > 0.05), tolko=bool(s.tolko)))
    return q


Ob.Obem.ruka = ruka


# ------------------------------------------------------------ хват сам доворачивается вокруг предмета
def _plecho(m, sd):
    return m.at(sd * (20.3 * Ob.K10.MK[m.who]["w"] + 0.9 - 0.0595 / Ob.U), 6.7 + 0.0595 / Ob.U, 0.6)


_DOV = {}


def dovernut(m, sd, H, M, c, glaz, os=None, pol=None, kluch=None, pole=None, tyl=0.35, r=0.021, smes=None, stoit=None, uz=1.0):
    """Хват H стоит на вещи M; c — её середина в мире. Шар (os=None) можно взять с любой стороны, прут (os — его ось) — кругом оси.
    Ищется поворот вокруг c: рука идёт от своего плеча, запястье прямое, вещь не закрыта ладонью, кисть не под опорой pol.
    → запястье, пальцы, тыл в мире. kluch — имя места: найденное один раз держится весь план."""
    W0, f0, b0 = H.mir_(M)
    stoit = ("стакан" in H.imya) if stoit is None else stoit  # посуда на столе: большой палец сверху, кисть не вниз мизинцем
    c, glaz = np.asarray(c, "f8"), np.asarray(glaz, "f8")
    if kluch is None or kluch not in _DOV:
        g = np.random.default_rng(17)
        S, k = _plecho(m, sd), m.k
        a_, b_ = Ob.LU * Ob.U * k, Ob.LF * Ob.U * k
        V = kist10.pose([(H.imya, 1.0)])[0]
        V = V[(V[:, 1] > -0.03)][::40] * ([-1, 1, 1] if sd > 0 else [1, 1, 1]) * 0.95 * k
        R0 = np.stack([np.cross(f0, b0), f0, b0], 1)
        po = np.asarray(pole if pole is not None else [0.75 * -np.sign(sd) if False else 0.0, -0.3, -1.0], "f8")
        w0 = Ob.un(c - glaz)
        ex = Ob.un(np.cross(w0, [0, 0, 1.0]))
        ey = np.cross(ex, w0)
        dc = np.linalg.norm(c - glaz)
        PIX = (9, 9)
        q_ = (np.arange(9) + 0.5) / 4.5 - 1
        KRUG = np.hypot(*np.meshgrid(q_, q_)) < 1

        def cena(Q, chast=False):
            R, W = Q @ R0, c + Q @ (W0 - c)
            d = np.linalg.norm(W - S)
            e = (max(0.0, d - 0.95 * (a_ + b_) - 0.05) / 0.05) ** 2 + (max(0.0, 0.40 * (a_ + b_) - d) / 0.05) ** 2
            K = [e]
            C, r_, p, q = _krug(S, W, a_, b_, po)
            t = np.radians(np.arange(-60, 61, 12.0))
            f = Ob.un(W - (C + r_ * (np.cos(t)[:, None] * p + np.sin(t)[:, None] * q)))
            def odin(i):
                k_, pr = skrut(S, W - f[i] * b_, W, R, sd)
                return (lishnee(*ugly(f[i], R, sd), dict(sgib=22 * uz, razg=26 * uz, mizin=12 * uz, bolsh=6 * uz)) / 9.0) ** 2 + (np.degrees(t[i]) / 60) ** 2 + (max(0.0, abs(k_) - pr + 12) / 14) ** 2
            e += min(odin(i) for i in range(len(t)))
            if stoit:
                e += (max(0.0, 0.55 - float(bolshoj(R, sd)[2])) / 0.15) ** 2
            K.append(e)
            P = V @ R.T + W
            if pol is not None:
                e += (max(0.0, pol - P[:, 2].min()) / 0.004) ** 2
            K.append(e)
            D = P - glaz
            z = D @ w0
            u = np.stack([D @ ex, D @ ey], 1) / z[:, None] * dc
            pered = (z < dc - 0.2 * r) & (np.hypot(u[:, 0], u[:, 1]) < r)
            G = np.zeros(PIX, bool)  # какую долю кружка вещи закрывает рука
            if pered.any():
                j = np.clip(((u[pered] / r + 1) * 0.5 * PIX[0]).astype(int), 0, PIX[0] - 1)
                G[j[:, 0], j[:, 1]] = True
                G = G | np.roll(G, 1, 0) | np.roll(G, 1, 1)
            zak = (G & KRUG).sum() / KRUG.sum()
            e += (max(0.0, zak - 0.30) / 0.14) ** 2  # ладонь не закрывает вещь
            K.append(e)
            if chast:
                return [round(float(b - a), 2) for a, b in zip([0] + K[:-1], K)] + [round(float(zak), 2), round(float(tyl * (1 - R[2, 2])), 2)]
            return e + tyl * (1 - R[2, 2])  # тыл скорее вверх

        from scipy.spatial.transform import Rotation as Ro
        if os is None:
            KN = [np.eye(3)] + [Ro.random(random_state=int(i)).as_matrix() for i in g.integers(0, 2**31, 1100)]
        else:
            o_ = Ob.un(np.asarray(os, "f8"))
            p_ = Ob.un(np.cross(o_, [0.3, 0.2, 0.9]))
            KN = [Ro.from_rotvec(o_ * a).as_matrix() @ F for a in np.radians(np.arange(0, 360, 4.0)) for F in (np.eye(3), Ro.from_rotvec(p_ * np.pi).as_matrix())]
        E_ = np.array([cena(Q) for Q in KN])
        luch = sorted(((float(E_[i]), KN[i]) for i in np.argsort(E_)[:6]), key=lambda q: q[0])
        for sh in (18, 9, 4, 2):
            nov = []
            for e, Q in luch[:4]:
                for _ in range(26):
                    w = g.normal(size=3) * np.radians(sh) if os is None else Ob.un(np.asarray(os, "f8")) * g.normal() * np.radians(sh)
                    Q1 = Ro.from_rotvec(w).as_matrix() @ Q
                    nov.append((cena(Q1), Q1))
            luch = sorted(luch + nov, key=lambda q: q[0])[:6]
        Q = luch[0][1]
        if kluch is not None:
            _DOV[kluch] = Q
            if ZHUR is not None or __import__("os").environ.get("G17"):
                print("хват", kluch, "цена", round(luch[0][0], 2), "даль/запястье/опора/закрыто/доля/тыл", cena(Q, True), flush=True)
    else:
        Q = _DOV[kluch]
    return c + Q @ (W0 - c), Q @ f0, Q @ b0

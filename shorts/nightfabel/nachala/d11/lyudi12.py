"""Люди финала вблизи: чистая ткань и живые губы.
Рисунок остаётся только на лице. Лацканы, воротник, галстук и рукава — вылепленные вещи одного цвета: старый рисунок костюма на них больше не ложится.
Кожа без просвечивания: оно давало жёлтые и красные кромки у носа, рта и подбородка. Губы — настоящий рельеф, он открывается вместе с нарисованным ртом."""
import cv2, numpy as np
import obem11 as Ob, kozha11 as Zh
import golovy10 as G10, kostyum10 as K10

Zh.SILA = (Zh.SILA[0], 0.0, Zh.SILA[2])
Zh.SIG[:] = (0.0056, 0.0053, 0.0050)  # граница света и тени почти одинакова в трёх цветах: раньше красный уходил дальше и рисовал кайму
_R0 = Ob._Rovno.__init__


def _rovno(s, who, kk=0.45, kt=0.40):
    _R0(s, who, 0.24 if who in ("vadim", "ty") else kk, kt)


Ob._Rovno.__init__ = _rovno
_f0 = Ob._forma_golovy


def guby(P, J, st):
    """Губы на лице: верхняя с ложбинкой, нижняя полнее, между ними щель, углы утоплены. y рта — как в рисунке."""
    x, y = P[..., 0], P[..., 1]
    o = st.get("mo", 0)
    y0 = 57 + J * 0.2
    h = o * 19 + st.get("z", 0) * 7.5
    u = np.clip(np.abs(x) / 24.0, 0, 1)
    sr = 4 * u**2  # линия рта: к углам ниже
    ver = y0 - 1.0 - 0.27 * h * (1 - u**2) + sr  # нижний край верхней губы
    niz = y0 + 1.0 + 0.72 * h * (1 - u**2) + sr  # верхний край нижней
    e = np.clip(1 - u**2.4, 0, 1)
    g = lambda c, s: np.exp(-(((y - c) / s) ** 2))
    z = 2.3 * e * g(ver - 2.6, 2.6) + 2.4 * e * g(niz + 3.4, 3.4)
    z -= 0.4 * e * g(niz + 8.8, 2.6)  # ямка под нижней губой
    z -= 0.9 * np.exp(-((x / 3.2) ** 2)) * g(ver - 9.5, 5.0)  # ложбинка под носом
    z -= (2.6 + 0.9 * np.minimum(h, 8)) * e * np.clip((y - ver) / 1.2, 0, 1) * np.clip((niz - y) / 1.2, 0, 1)  # щель
    z -= 1.5 * np.exp(-(((np.abs(x) - 25.5) / 3.2) ** 2)) * g(y0 + 4, 3.6)  # углы
    ax = np.abs(x)  # складка от носа к углу рта мягче, чем в obem11: вблизи она ловила белую черту
    z += 1.7 * np.exp(-(((ax - (19 + 15 * Ob._s(30, 66, y))) / 4.0) ** 2)) * Ob._s(28, 38, y) * (1 - Ob._s(62, 76, y))
    return z


def _forma(who, P):
    r = _f0(who, P)
    if who not in ("vadim", "ty"):
        return r
    st = K10.mimika({**P, "dx": 0})
    Pf = r[0].copy()
    Pf[..., 2] += guby(Pf, 6.5 * st["mo"], st)
    return (Pf, *r[1:])


Ob._forma_golovy = _forma
_d0 = Ob.Obem.detali
CHISTO = ("vadim", "ty")
_v0 = Ob._vorotnichok


def _vorot(who):
    """Рубашка застёгнута под узел: стойка спереди выше, шея в неё уходит."""
    if who not in CHISTO:
        return _v0(who)
    n = K10.MK[who]["n"]
    t = np.linspace(0, 2 * np.pi, 96, endpoint=False)
    S, C = np.sin(t), np.cos(t)
    R = []
    for i, u in enumerate(np.r_[0.0, 0.0, np.linspace(0, 1, 10)]):
        d0 = 0.55 if i == 0 else 0
        a, d = n * 0.99 + 0.25 + 1.0 * u - d0, 6.95 + 1.4 * u - d0
        x, z = a * np.sign(S) * np.abs(S) ** 0.95, d * np.sign(C) * np.abs(C) ** 0.95
        top = np.where(C > 0, 2.0 + 5.4 * np.clip(1 - np.abs(x / (n + 0.6)) ** 2.2, 0, 1), 1.4) - K10.PLE
        R.append(np.stack([x, top + (0.5 if i == 0 else 0) + 4.6 * u, z - 0.6], -1))
    return np.array(R)


Ob._vorotnichok = _vorot


def rubashka(who, u, T, G):
    """Грань груди в вырезе пиджака — рубашка; край выреза спрятан под лацканами."""
    m = K10.MK[who]
    nn, v = m["n"] + 1.3, m["v"]
    c = u[T].mean(1)
    x, y = np.abs((c[:, 0] - Ob.TOX) / Ob.TT + Ob.TB[0]), (c[:, 1] - Ob.HOY) / Ob.TT + Ob.TB[1] + K10.PLE
    G = G.copy()
    G[x < np.interp(y, [1.6, 3.0, 11.6, v - 7.5, v - 1.6, v - 0.4], [nn - 2.2, nn - 0.2, nn - 0.7, 3.0, 0.9, 0.0])] = Ob.MAT[who]["rub"]
    return G


def _detali(s):
    if hasattr(s, "_l12"):
        return s._d
    D = list(_d0(s))
    if s.who in CHISTO and not s.tolko:
        D[6] = (*D[6][:4], rubashka(s.who, D[6][2], D[6][3], D[6][4]))
        D = [(V, N, np.full_like(u, -1.0), T, G) if i >= 5 else (V, N, u, T, G) for i, (V, N, u, T, G) in enumerate(D)]
        s._d = D
    s._l12 = 1
    return s._d


Ob.Obem.detali = _detali

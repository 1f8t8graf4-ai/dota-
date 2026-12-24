"""Руки, кисти и плоские предметы для той же растеризации, что и голова.

Рука — трубка по трём точкам (плечо → локоть → запястье), локоть ищется по длинам
плеча и предплечья (двухзвенная обратная кинематика). Кисть — сплюснутая трубка
от запястья к кончикам пальцев; у указывающей кисти — кулак и отдельный палец.
Всё строится сразу в мировых координатах.
"""

import numpy as np
from rig import Mesh, unit, smooth


def _frames(P, up):
    """Ось трубки T, ось толщины N (к up) и ось ширины B в каждой точке."""
    T = np.gradient(P, axis=0)
    T = T / np.maximum(np.linalg.norm(T, axis=-1, keepdims=True), 1e-9)
    up = np.broadcast_to(np.asarray(up, float), P.shape)
    N = up - T * np.sum(up * T, -1, keepdims=True)
    bad = np.linalg.norm(N, axis=-1) < 1e-4
    if bad.any():
        alt = np.cross(T[bad], [1.0, 0, 0])
        N[bad] = alt
    N = N / np.maximum(np.linalg.norm(N, axis=-1, keepdims=True), 1e-9)
    B = np.cross(T, N)
    return T, N, B


def tube(P, rw, rt, up=(0, -1, 0), n=28, caps=(True, True), name="tube"):
    """Трубка по точкам P (k×3), полуширина rw и полутолщина rt в каждой точке."""
    P = np.asarray(P, float)
    rw = np.broadcast_to(np.asarray(rw, float), (len(P),)).copy()
    rt = np.broadcast_to(np.asarray(rt, float), (len(P),)).copy()
    T, N, B = _frames(P, up)
    rows_P, rows_w, rows_t, rows_T, rows_N, rows_B = [P], [rw], [rt], [T], [N], [B]
    # закругления на концах: кольца сжимаются к полюсу
    ph = np.array([0.12, 0.38, 0.62, 0.84]) * np.pi / 2
    if caps[0]:
        r0 = min(rw[0], rt[0]) * 0.9
        cp = P[0] - T[0] * (r0 * np.cos(ph))[:, None]
        rows_P.insert(0, cp)
        rows_w.insert(0, rw[0] * np.sin(ph))
        rows_t.insert(0, rt[0] * np.sin(ph))
        for lst, v in ((rows_T, T), (rows_N, N), (rows_B, B)):
            lst.insert(0, np.repeat(v[:1], len(ph), 0))
    if caps[1]:
        r1 = min(rw[-1], rt[-1]) * 0.9
        cp = P[-1] + T[-1] * (r1 * np.cos(ph[::-1]))[:, None]
        rows_P.append(cp)
        rows_w.append(rw[-1] * np.sin(ph[::-1]))
        rows_t.append(rt[-1] * np.sin(ph[::-1]))
        for lst, v in ((rows_T, T), (rows_N, N), (rows_B, B)):
            lst.append(np.repeat(v[-1:], len(ph), 0))
    P2 = np.concatenate(rows_P)
    w2, t2 = np.concatenate(rows_w), np.concatenate(rows_t)
    N2, B2 = np.concatenate(rows_N), np.concatenate(rows_B)
    a = np.linspace(0, 2 * np.pi, n, endpoint=False)
    V = (P2[:, None, :] + (w2[:, None] * np.cos(a))[..., None] * B2[:, None, :]
         + (t2[:, None] * np.sin(a))[..., None] * N2[:, None, :])
    m = Mesh(V, name)
    # нормали наружу
    cen = P2[:, None, :]
    if np.mean(np.sum(m.N * (V - cen), -1) > 0) < 0.5:
        m.N = -m.N
    return m


def ik(S, W, L1, L2, pole):
    """Локоть по плечу S, запястью W и направлению сгиба pole. Запястье подтягивается, если рука коротка."""
    S, W, pole = (np.asarray(v, float) for v in (S, W, pole))
    d = W - S
    D = np.linalg.norm(d)
    u = d / max(D, 1e-6)
    D = np.clip(D, abs(L1 - L2) + 1, L1 + L2 - 1)
    a = (L1 ** 2 - L2 ** 2 + D ** 2) / (2 * D)
    h = np.sqrt(max(L1 ** 2 - a ** 2, 0))
    pv = pole - u * (pole @ u)
    pv = pv / max(np.linalg.norm(pv), 1e-6)
    E = S + u * a + pv * h
    return E, S + u * D


def bez3(a, b, c, k):
    t = np.linspace(0, 1, k)[:, None]
    return (1 - t) ** 2 * a + 2 * (1 - t) * t * b + t ** 2 * c


def arm(S, W, pole, L1=290, L2=265, r=(50, 42, 33), up=(0, -1, 0)):
    """Рукав: плечо → локоть → запястье. Возвращает (меш, локоть, запястье)."""
    E, W2 = ik(S, W, L1, L2, pole)
    P = np.concatenate([bez3(S, (S + E) / 2, E, 8)[:-1], bez3(E, (E + W2) / 2, W2, 8)])
    k = len(P)
    rr = np.interp(np.arange(k), [0, 7, k - 1], r)
    return tube(P, rr, rr * 0.92, up=up, caps=(True, False), name="sleeve"), E, W2


def hand_flat(W, fwd, palm=(0, 1, 0), length=185, width=44, side=1):
    """Кисть ладонью вниз: запястье W, направление пальцев fwd. width — полуширина у костяшек."""
    W, fwd, palm = np.asarray(W, float), unit(np.asarray(fwd, float)), unit(np.asarray(palm, float))
    lat = unit(np.cross(fwd, palm))
    K = W + fwd * length * 0.55 + palm * 3
    Tp = W + fwd * length + palm * 9  # кончики чуть вниз, к столу
    P = bez3(W, (W + K) / 2 - palm * 2, K, 6)[:-1]
    P = np.concatenate([P, bez3(K, (K + Tp) / 2 - palm * 1, Tp, 6)])
    k = len(P)
    rw = np.interp(np.arange(k), [0, 5, k - 1], [width * 0.72, width, width * 0.86])
    rt = np.interp(np.arange(k), [0, 5, k - 1], [17, 14, 8])
    up = -palm
    hand = tube(P, rw, rt, up=up, name="hand")
    # большой палец: от основания ладони к центру
    b0 = W + fwd * length * 0.22 - lat * side * width * 0.7 + palm * 2
    b1 = b0 + fwd * 55 - lat * side * 18 + palm * 6
    thumb = tube(bez3(b0, (b0 + b1) / 2 - lat * side * 8, b1, 6), np.linspace(13, 9, 6), np.linspace(11, 8, 6), up=up, name="thumb")
    # линии между пальцами: от костяшек к кончикам по верху кисти
    lines = []
    for f in (-0.5, 0.0, 0.5):
        q = []
        for t in np.linspace(0.08, 0.95, 7):
            c = K + (Tp - K) * t
            wid = width * (1 - 0.14 * t)
            q.append(c + lat * f * wid - palm * (14 - 6 * t))
        lines.append(np.array(q))
    return [hand, thumb], lines, (K, Tp, lat)


def hand_point(W, fwd, tip, palm=(0, 1, 0), width=40, side=1):
    """Указывающая кисть: кулак и вытянутый указательный палец к точке tip."""
    W, fwd, palm, tip = (np.asarray(v, float) for v in (W, fwd, palm, tip))
    fwd, palm = unit(fwd), unit(palm)
    lat = unit(np.cross(fwd, palm))
    K = W + fwd * 92 + palm * 4
    fist = tube(bez3(W, (W + K) / 2, K, 7), np.interp(np.arange(7), [0, 6], [width * 0.75, width]),
                np.interp(np.arange(7), [0, 6], [20, 25]), up=-palm, name="hand")
    # согнутые пальцы под кулаком
    curl0 = K + palm * 10 - fwd * 4
    curl = tube(np.array([curl0 - lat * width * 0.55, curl0 + lat * width * 0.35]), 16, 15, up=fwd, name="hand")
    # указательный палец со стороны большого
    f0 = K + lat * side * width * 0.55 - palm * 4
    f1 = f0 + (tip - f0) * 0.55 + palm * -6
    finger = tube(bez3(f0, f1, tip, 8), np.linspace(11, 8.5, 8), np.linspace(10, 7.5, 8), up=-palm, name="finger")
    t0 = W + fwd * 40 + lat * side * width * 0.8 + palm * 6
    t1 = t0 + fwd * 45 + palm * 8 - lat * side * 6
    thumb = tube(bez3(t0, (t0 + t1) / 2 + lat * side * 4, t1, 6), np.linspace(14, 10, 6), np.linspace(12, 9, 6), up=-palm, name="thumb")
    lines = []
    for f in (-0.45, 0.0, 0.42):
        a = K + lat * f * width - palm * 22 + fwd * 2
        lines.append(np.array([a - fwd * 10, a, a + palm * 14 + fwd * 4]))
    return [fist, curl, finger, thumb], lines, (K, tip, lat)


def plane(c, ex, ez, nx=24, nz=18, name="plane", y=0.0, rot_y=0.0):
    """Горизонтальный прямоугольник с центром c, полуразмерами ex, ez, повёрнутый вокруг вертикали."""
    xs = np.linspace(-ex, ex, nx)
    zs = np.linspace(-ez, ez, nz)
    X, Z = np.meshgrid(xs, zs)
    ca, sa = np.cos(rot_y), np.sin(rot_y)
    V = np.stack([c[0] + X * ca + Z * sa, np.full_like(X, c[1] + y), c[2] - X * sa + Z * ca], -1)
    m = Mesh(V, name, closed=False)
    if m.N[..., 1].mean() > 0:
        m.N = -m.N
    return m


def wall(x0, x1, y0, y1, z, nx=24, ny=6, name="edge"):
    """Вертикальная полоса к зрителю (кромка стола)."""
    xs = np.linspace(x0, x1, nx)
    ys = np.linspace(y0, y1, ny)
    X, Y = np.meshgrid(xs, ys)
    V = np.stack([X, Y, np.full_like(X, z)], -1)
    m = Mesh(V, name, closed=False)
    if m.N[..., 2].mean() < 0:
        m.N = -m.N
    return m

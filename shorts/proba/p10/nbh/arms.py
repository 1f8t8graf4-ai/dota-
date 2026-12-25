"""Руки nightB целиком: плечо → рукав со сгибом в локте → манжета → кисть одним 3D-куском.
Кисть — готовая CC0-рука (nachala/nabor/pod), рукав — трубка по суставам. Рисуем плоско в красках героя
(свет, тень, контровой с теневой стороны, линия), кладём поверх торса — как одну форму, кисть поворачивается
вместе с предплечьем.

Суставы считаются в 3D от того, куда старая c2arm клала запястье: локоть лежит на столе, длины плеча и предплечья
постоянные. Поднятая рука (жест) — предплечье встаёт от локтя, ладонь к камере.

python nbh/arms.py <папка записи shots_a.mjs> <выход-папка>
"""
import os, sys, json, glob
from math import sin, cos, radians, sqrt, pi, atan2
NBH = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(NBH, '..', '..', '..', 'nightfabel', 'podpis3d'))
import numpy as np, cv2
from base import *
import importlib.util
_sp = importlib.util.spec_from_file_location('nbh_hands', os.path.join(NBH, 'hands.py'))
_hm = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(_hm)
kit, hexc, mixc, despeck = _hm.mesh, _hm.hexc, _hm.mixc, _hm.despeck

OL = (12, 15, 23)          # линия nightB
RIM = '#dcecff'            # контровой nightB
EL = radians(25.0)         # камера над столом (как в випе: 14° на плечи … 29° на кисти)
CE, SE = cos(EL), sin(EL)
M = 0.0092                 # метров в единице рисунка nightB (голова ≈ 25 единиц)
ZO = 12.0                  # всё поднято над землёй рендера: ровный свет, без горизонта
WS = 10.0                  # мир рендера крупнее в 10 раз: r3 рисует линию, где глубина скачет больше 5 см —
                           # в настоящем размере пальцы лежат ближе и сливались в «культяпку»
LU, LF = 31.0, 27.5        # плечо и предплечье, единицы рисунка
HL = 19.0                  # кисть от запястья до кончика среднего пальца


# ------------------------------------------------------------------ поверхности (как в m3d/misha_t.py)
def nrm(a):
    return a / np.maximum(np.linalg.norm(a, axis=-1, keepdims=True), 1e-12)


def tri_add(g, V, T, Mt, N):
    V, T, N = np.asarray(V, 'f8'), np.asarray(T, 'i4').copy(), np.asarray(N, 'f8')
    fn = np.cross(V[T[:, 1]] - V[T[:, 0]], V[T[:, 2]] - V[T[:, 0]])
    fl = (fn * N[T].sum(1)).sum(1) < 0
    T[fl] = T[fl][:, ::-1]
    g.add(V, T, np.asarray(Mt), N)


def grid(g, V, m, N=None, poles=(None, None)):
    V = np.asarray(V, 'f8')
    Ni, Nj, _ = V.shape
    if N is None:
        du = np.roll(V, -1, 1) - np.roll(V, 1, 1)
        dv = np.gradient(V, axis=0)
        N = np.cross(du, dv)
        if (N * (V - V.mean(1, keepdims=True))).sum() < 0:
            N = -N
    N = nrm(N)
    idx = lambda i, j: i * Nj + j % Nj
    T = []
    for i in range(Ni - 1):
        for j in range(Nj):
            a, b, c, d = idx(i, j), idx(i, j + 1), idx(i + 1, j + 1), idx(i + 1, j)
            T += [(a, b, c), (a, c, d)]
    VV, NN = list(V.reshape(-1, 3)), list(N.reshape(-1, 3))
    for k, pole in enumerate(poles):
        if pole is None:
            continue
        p, pn = pole
        i = 0 if k == 0 else Ni - 1
        q = len(VV)
        VV.append(np.asarray(p, 'f8')); NN.append(nrm(np.asarray(pn, 'f8')))
        for j in range(Nj):
            T.append((q, idx(i, j), idx(i, j + 1)))
    tri_add(g, np.array(VV), np.array(T), np.full(len(T), m), np.array(NN))


def tube(g, P, rad, m, n=28, up=(0, 0, 1.0), caps=(True, True), squash=None):
    """трубка по точкам без перекрута рамок; rad[i] — радиус; squash[i] — сплющить по «верху» (складки, локоть)"""
    P = np.asarray(P, 'f8')
    D = nrm(np.gradient(P, axis=0))
    u = np.asarray(up, 'f8') - D[0] * (D[0] @ np.asarray(up, 'f8'))
    if np.linalg.norm(u) < 1e-6:
        u = np.cross(D[0], [1.0, 0, 0])
    u = nrm(u)
    ph = 2 * pi * (np.arange(n) + 0.5) / n
    R = []
    for i, p in enumerate(P):
        d = D[i]
        u = nrm(u - d * (d @ u))
        w = np.cross(d, u)
        r = rad[i]
        su = 1.0 if squash is None else squash[i]
        R.append(p + np.outer(np.cos(ph) * r * su, u) + np.outer(np.sin(ph) * r, w))
    R = np.array(R)
    poles = ((P[0], -D[0]) if caps[0] else None, (P[-1], D[-1]) if caps[1] else None)
    grid(g, R, m, None, poles)


def ellipsoid(g, c, r, m, R=np.eye(3), n=28, rings=14):
    rx, ry, rz = r
    A = np.linspace(0, pi, rings + 1)[1:-1]
    ph = 2 * pi * (np.arange(n) + 0.5) / n
    P = np.stack([np.outer(np.sin(A), np.cos(ph)) * rx, np.outer(np.sin(A), np.sin(ph)) * ry, np.outer(-np.cos(A), np.ones(n)) * rz], -1)
    Nl = P / np.array([rx * rx, ry * ry, rz * rz])
    V, N = P @ R.T + c, Nl @ R.T
    grid(g, V, m, N, ((np.array([0, 0, -rz]) @ R.T + c, np.array([0, 0, -1.0]) @ R.T), (np.array([0, 0, rz]) @ R.T + c, np.array([0, 0, 1.0]) @ R.T)))


def fillet(S, E, W, r, k=7):
    """ломаная плечо–локоть–запястье со скруглённым локтем радиусом r: прямые плечо и предплечье"""
    a, b = nrm(S - E), nrm(W - E)
    ang = np.arccos(np.clip(a @ b, -1, 1))
    t = min(r / max(np.tan(ang / 2), 1e-3), 0.45 * min(np.linalg.norm(S - E), np.linalg.norm(W - E)))
    p0, p2 = E + a * t, E + b * t
    out = []
    for s_ in np.linspace(0, 1, k):
        out.append((1 - s_) ** 2 * p0 + 2 * (1 - s_) * s_ * E + s_ * s_ * p2)
    return np.array(out)


# ------------------------------------------------------------------ рисунок nightB ↔ 3D
def scr(P):
    """точка 3D (единицы рисунка: x вправо, y — в глубину от камеры, z вверх; подбородок в 0) → (x, y) рисунка"""
    P = np.asarray(P, 'f8')
    return np.stack([P[..., 0], -(P[..., 1] * SE + P[..., 2] * CE)], -1)


def on_plane_z(x, ys, yd):
    """z точки с глубиной yd, которая на рисунке на высоте ys"""
    return -(ys + yd * SE) / CE


def elbow_on(S, W, z0, side, Lu=LU, Lf=LF):
    """локоть: |SE| = Lu, |EW| = Lf и по возможности на высоте z0 (лежит на столе), снаружи от тела"""
    d = W - S
    D = np.linalg.norm(d)
    if D >= (Lu + Lf) * 0.999:
        W = S + d / D * (Lu + Lf) * 0.999
        d = W - S
        D = np.linalg.norm(d)
    u = d / D
    a = (Lu * Lu - Lf * Lf + D * D) / (2 * D)
    h = sqrt(max(Lu * Lu - a * a, 1e-6))
    C = S + u * a
    e1 = np.array([0, 0, 1.0]) - u * u[2]
    if np.linalg.norm(e1) < 1e-6:
        e1 = np.array([1.0, 0, 0]) - u * u[0]
    e1 = nrm(e1)
    e2 = np.cross(u, e1)
    th = np.linspace(-pi, pi, 721)
    Ez = C[2] + h * (np.cos(th) * e1[2] + np.sin(th) * e2[2])
    Ex = C[0] + h * (np.cos(th) * e1[0] + np.sin(th) * e2[0])
    # ниже стола нельзя; на столе — лучше всего; снаружи от тела — лучше
    cost = np.where(Ez < z0, (z0 - Ez) * 40, (Ez - z0) * 1.0) - side * Ex * 0.08
    i = int(np.argmin(cost))
    return C + h * (np.cos(th[i]) * e1 + np.sin(th[i]) * e2), W


# ------------------------------------------------------------------ материалы
def mats(cl, F):
    del MATS[1:], FLG[1:]
    g = 1 / 1.05      # r3 светлит освещённое на 5 % (высота над землёй)
    dk = lambda h: mixc(h, '#000000', 1 - g)
    sl = mat(dk(cl['c']), dk(cl['c']), cl['s'].lstrip('#'), '%02x%02x%02x' % OL, cl['c'].lstrip('#'), mixc(cl['s'], RIM, 0.7), hard=0, line=0.9, hiw=0.0)
    cf = mat(dk(cl.get('f', cl['c'])), dk(cl.get('f', cl['c'])), cl.get('fs', cl['s']).lstrip('#'), '%02x%02x%02x' % OL, cl['c'].lstrip('#'), mixc(cl.get('fs', cl['s']), RIM, 0.7), hard=0, line=0.9, hiw=0.0)
    # кожа кисти: лицо в кадре видно в холодном сиреневом свете ламп, а кисти ниже — без него и выходили персиковыми.
    # Сдвигаем кожу кисти к тому, как лицо выглядит в кадре (замер по випу: лицо 209·172·166, кисть была 194·160·150)
    hs, hh = '#' + mixc(F['sk'], '#c9a9b4', 0.45), '#' + mixc(F['ss'], '#7a6478', 0.4)
    sk = mat(dk(hs), dk(hs), hh.lstrip('#'), '%02x%02x%02x' % OL, hs.lstrip('#'), mixc(hh, RIM, 0.5), hard=0, line=0.55, hiw=0.0)
    nl = mat(dk(mixc(hs, '#ffffff', 0.2)), dk(mixc(hs, '#ffffff', 0.2)), mixc(hh, '#ffffff', 0.12), '%02x%02x%02x' % OL, mixc(hs, '#ffffff', 0.2), mixc(hh, RIM, 0.5), hard=0, line=0.6, hiw=0.0)
    return sl, cf, sk, nl


# ------------------------------------------------------------------ кисть
HS = {}


def smooth_kit(name, it=2):
    """кисть без складок на костяшках: несколько шагов сглаживания Таубина по той же сетке у всех поз"""
    if name in HS:
        return HS[name]
    v, t, gg = kit(name)
    keep = np.all(v[t][:, :, 1] > -0.035, axis=1)
    t, gg = t[keep], gg[keep]
    n = len(v)
    # соседи
    e = np.concatenate([t[:, [0, 1]], t[:, [1, 2]], t[:, [2, 0]]])
    e = np.concatenate([e, e[:, ::-1]])
    deg = np.bincount(e[:, 0], minlength=n).astype('f8')
    vv = v.copy()
    for _ in range(it):
        for lam in (0.5, -0.53):
            avg = np.zeros_like(vv)
            np.add.at(avg, e[:, 0], vv[e[:, 1]])
            avg /= np.maximum(deg, 1)[:, None]
            vv = vv + lam * (avg - vv)
    HS[name] = (vv, t, gg)
    return HS[name]


def kit_pose(pose):
    """поза: имя, (А, Б, доля Б) или {имя: вес} — позы одной сетки смешиваются по точкам"""
    if isinstance(pose, str):
        return smooth_kit(pose)
    if isinstance(pose, tuple):
        pose = {pose[0]: 1 - pose[2], pose[1]: pose[2]}
    tot = sum(pose.values())
    v = None
    for k, w in pose.items():
        vk, t, gg = smooth_kit(k)
        v = vk * (w / tot) if v is None else v + vk * (w / tot)
    return v, t, gg


REF = float(kit('open1')[0][:, 1].max())


def add_hand(g, W, fwd, dorsal, pose, left, mskin, k=1.0, mnail=None):
    v, t, gg = kit_pose(pose)
    s = HL * M / REF * k
    if left:
        v = v * [-1, 1, 1]
        t = t[:, ::-1]
    y = nrm(np.asarray(fwd, 'f8'))
    dz = np.asarray(dorsal, 'f8')
    z = nrm(dz - y * (y @ dz))
    x = np.cross(y, z)
    R = np.stack([x, y, z], 1)
    P = (v * s) @ R.T + W * M
    n = np.zeros_like(P)
    fn = np.cross(P[t[:, 1]] - P[t[:, 0]], P[t[:, 2]] - P[t[:, 0]])
    for i in range(3):
        np.add.at(n, t[:, i], fn)
    g.add(P, t, np.where(gg == 0, mskin, mnail if mnail is not None else mskin), n)


# ------------------------------------------------------------------ рука
def arm_geo(g, side, S, E, W, hand_fwd, hand_dorsal, pose, ms, wr=3.5):
    """side: −1 — левая на экране (правая рука человека), +1 — правая на экране"""
    sl, cf, sk, nl = ms
    d = nrm(W - E)
    cuff_len = 4.6
    Wc = W - d * cuff_len           # где рукав входит в манжету
    path = np.vstack([S + nrm(S - E) * 3.0, S, fillet(S, E, Wc, 5.5, 9), Wc + d * 0.6])
    # плотнее точки вдоль пути
    L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(path, axis=0), axis=1))]
    s_ = np.linspace(0, L[-1], 60)
    P = np.stack([np.interp(s_, L, path[:, i]) for i in range(3)], 1)
    q = s_ / L[-1]
    le = (LU + 3.0) / L[-1]          # где локоть по длине
    rad = np.interp(q, [0, 0.12, 0.6 * le, le, le + 0.3 * (1 - le), 1.0], [5.0, 5.3, 4.8, 4.4, 4.0, 3.3])
    g.o = 10 + (side > 0)
    tube(g, P * M, rad * M, sl, 30, up=(side, 0, 1.0))
    # складки на сгибе локтя: тонкие валики по внутренней стороне — r3 рисует по ним тонкую линию
    D_ = nrm(np.gradient(P, axis=0))
    inner = nrm(nrm(S - E) + nrm(Wc - E))
    for dq, span, rr in ((-0.025, 1.0, 0.3), (0.035, 0.85, 0.26)):
        i = int(np.clip(np.searchsorted(q, le + dq), 1, len(q) - 2))
        dd = D_[i]
        bb = inner - dd * (inner @ dd)
        if np.linalg.norm(bb) < 1e-6:
            continue
        bb = nrm(bb)
        ww = np.cross(dd, bb)
        th = np.linspace(-span, span, 11)
        arc = P[i] + (rad[i] - 0.05) * (np.cos(th)[:, None] * bb + np.sin(th)[:, None] * ww) + dd * (0.35 * (1 - np.cos(th)))[:, None]
        tube(g, arc * M, np.full(len(arc), rr) * M, sl, 8, up=bb)
    # плечо: дельта сверху
    ellipsoid(g, (S + np.array([side * 0.3, 0.8, -0.6])) * M, (5.4 * M, 5.4 * M, 5.2 * M), sl)
    # манжета
    g.o = 20 + (side > 0)
    cp = np.array([Wc - d * 0.4, Wc + d * (cuff_len * 0.5), W + d * 0.2])
    tube(g, cp * M, np.array([wr + 0.3, wr + 0.32, wr + 0.32]) * M, cf, 30, up=(side, 0, 1.0))
    g.o = 30 + (side > 0)
    add_hand(g, W + d * 0.2, hand_fwd, hand_dorsal, pose, side > 0, sk, mnail=nl)


def pose_arm(side, rec, ty):
    """суставы руки по записи c2arm (k, H, R). Возвращает S, E, W, направление кисти, тыл, позу."""
    R = rec['R']
    H = rec.get('H')
    S = np.array([side * 19.6, 2.0, 0.0])
    S[2] = on_plane_z(S[0], 16.0, S[1])
    zt = (10 * SE - ty) / CE                 # стол: точка в 10 единицах перед телом лежит на рисунке на ty
    wr = 3.4
    rest = np.array(R['w'], 'f8')
    up_w, dx, dy = 0.0, 0.0, 0.0
    ang = R['ang']
    if H:
        dx, dy = H['x'] - rest[0], H['y'] - rest[1]
        ang = H.get('ang', ang)
        a = -sin(ang) if side > 0 else -sin(ang)
        x_ = min(max((a - 0.35) / 0.5, 0.0), 1.0)
        up_w = x_ * x_ * (3 - 2 * x_)
    # запястье на столе там, где стояла старая кисть (по рисунку), чуть ближе к телу: рука длиннее, чем «сосиска»
    wx = rest[0] + (dx if up_w < 0.5 else 0.0)
    zw = zt + wr - 0.6
    ys = rest[1] - 2.5
    W0 = np.array([wx, 0.0, zw])
    W0[1] = -(ys + zw * CE) / SE
    lift = 0.0
    if up_w < 0.05 and dy < 0:
        lift = -dy / CE * 1.15             # постучать по столу: кисть приподнимается
    W0[2] += lift * 0.55
    E0, W0 = elbow_on(S, W0, zt + 4.4, side)
    # поднятая: предплечье встаёт от того же локтя к камере и внутрь, ладонь к камере
    if up_w > 0:
        osc = np.array([dx * 0.55, 0.0, -dy * 0.45]) if up_w >= 0.5 else np.zeros(3)
        Wu = E0 + LF * nrm(np.array([-side * 0.46, -0.50, 0.72])) + osc
        W = W0 * (1 - up_w) + Wu * up_w
        E, W = elbow_on(S, W, zt + 4.4, side)
    else:
        E, W = E0, W0
    fa = nrm(W - E)
    # кисть: на столе — тыл вверх, кисть чуть внутрь; поднятая — ладонь к камере, пальцы вверх
    t_fwd = nrm(fa * 0.45 + np.array([-side, 0.15, -0.06]) * 0.55)
    t_dor = np.array([0, 0, 1.0])
    if lift > 0:
        t_fwd = nrm(fa + np.array([0, 0, 0.55 * min(lift / 3.5, 1)]))
    u_fwd = nrm(fa * 0.55 + np.array([0, 0.25, 1.0]) * 0.45)
    u_dor = np.array([side * 0.25, 1.0, -0.15])
    fwd = nrm(t_fwd * (1 - up_w) + u_fwd * up_w)
    dor = nrm(t_dor * (1 - up_w) + u_dor * up_w)
    u_ = min(up_w, 1.0)
    pose = {'relax': 0.3 * (1 - u_), 'open2': 0.7 * (1 - u_) + 0.45 * u_, 'open1': 0.55 * u_}
    return S, E, W, fwd, dor, pose, zt


def render_arms(recs, ppu, ss=2, pad=6):
    """обе руки одного человека одним кадром. ppu — пикселей на единицу рисунка.
    Возвращает RGBA и где в единицах рисунка левый верхний угол картинки."""
    g = Geo()
    ms = None
    ty = recs[0]['ty']
    keyp = []
    for rec in recs:
        side = 1 if rec['k'] > 0 else -1
        if ms is None:
            cl = dict(rec['cl'])
            ms = mats(cl, rec['F'])
        S, E, W, fwd, dor, pose, zt = pose_arm(side, rec, ty)
        arm_geo(g, side, S, E, W, fwd, dor, pose, ms)
        keyp.append((S, E, W))
    sc = g.done()
    P = sc['V'] * WS + np.array([0, 0, ZO])
    # вид: почти ортографический, вдоль f
    f = np.array([0, CE, -SE])
    r = np.array([1.0, 0, 0])
    u = np.cross(r, f)
    xy = np.stack([P @ r, P @ u], 1)
    lo, hi = xy.min(0), xy.max(0)
    ppm = ppu / (M * WS)
    W_ = int((hi[0] - lo[0]) * ppm * ss + 2 * pad * ss) // 2 * 2 + 2
    H_ = int((hi[1] - lo[1]) * ppm * ss + 2 * pad * ss) // 2 * 2 + 2
    cx, cy = (lo + hi) / 2
    at = r * cx + u * cy + f * (np.mean(P @ f))
    D = 2000.0
    fov = 2 * np.degrees(np.arctan((W_ / (ppm * ss) / 2) / D))
    Ecam = at - f * D
    L = np.array([-0.72, -0.48, 0.52])     # ключ спереди слева, как у голов nightB
    out = []
    for bg in ((0, 0, 0), (255, 255, 255)):
        s = dict(MT=np.array(MATS, 'f4'), FL=np.array(FLG, 'f4'), TX=np.zeros((8, 8, 4), 'u1'), GT=np.full((4, 4, 3), bg, 'u1'), gt=np.array([0, 0, 1.0]),
                 SK=np.full((8, 8, 3), bg, 'u1'), sk=np.array([180.0, 90.0, 8 / 360.0]), fog=np.array([0, 0, 0, 1e5, 1.0]),
                 T=sc['T'], G=sc['G'].astype('i4'), O=sc['O'].astype('i4'), U=sc['U'])
        shot = Shot(W_, H_, 1024)
        im = shot.go(View(tuple(Ecam), tuple(at), fov, W_, H_), P, sc['N'], s, L, at + np.array([800.0, 0, 0]), 3.0, None, None, (0, 0), (0, 0),
                     np.array([0, 0, -100, 0, 0, 1, 0.999, 1, 0.0]), (0, 0, 0, 0))
        out.append(im[..., :3].astype('f4'))
    a = 1 - np.clip((out[1] - out[0]).mean(2) / 255.0, 0, 1)
    rgb = np.where(a[..., None] > 1e-3, out[0] / np.maximum(a[..., None], 1e-3), 0)
    rgba = np.dstack([np.clip(rgb, 0, 255), a * 255]).astype('f4')
    rgba = cv2.resize(rgba, (W_ // ss, H_ // ss), interpolation=cv2.INTER_AREA)
    # левый верхний угол картинки в координатах рисунка
    x0 = (cx - W_ / (ppm * ss) / 2) / (M * WS)
    # экранное «вверх» u: y рисунка = −(точка·u)/M + сдвиг по ZO
    y0 = -(cy + H_ / (ppm * ss) / 2 - ZO * CE) / (M * WS)
    return rgba, x0, y0, keyp


def ink(rgba, w, keep=None):
    """линия по краю силуэта снаружи; keep — где линию оставить (маска 0..1 той же картинки)"""
    a = rgba[..., 3] / 255.0
    k = int(np.ceil(w)) * 2 + 1
    ker = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (k, k))
    d = cv2.dilate((a * 255).astype('u1'), ker).astype('f4') / 255.0
    d = cv2.GaussianBlur(d, (0, 0), 0.6)
    ring = np.clip(d - a, 0, 1)
    if keep is not None:
        ring = ring * keep
    out = rgba.copy()
    for i, c in enumerate(OL[::-1]):
        out[..., i] = (rgba[..., i] * a + c * ring) / np.maximum(a + ring, 1e-3)
    out[..., 3] = np.clip(a + ring, 0, 1) * 255
    return out


def cast(rgba, S, dy=1.0, blur=1.1, op=0.5, col=(34, 20, 6)):
    """мягкая тень под рукой (на стол и на торс), как o.cast у старых трубок"""
    pad = int(3 * S)
    big = np.zeros((rgba.shape[0] + 2 * pad, rgba.shape[1] + 2 * pad, 4), 'f4')
    big[pad:-pad, pad:-pad] = rgba
    sa = cv2.GaussianBlur(np.roll(big[..., 3], int(dy * S), 0), (0, 0), blur * S) / 255.0 * op
    a = big[..., 3] / 255.0
    out = np.zeros_like(big)
    tot = a + sa * (1 - a)
    for i, cc in enumerate(col):
        out[..., i] = (big[..., i] * a + cc * sa * (1 - a)) / np.maximum(tot, 1e-4)
    out[..., 3] = tot * 255
    return out, pad


def torso_mask(shape, x0, y0, ppu, ty, lean=0.0):
    """силуэт торса gTorsoN в пикселях картинки: там у руки нет линии (рука отходит от тела тенью)"""
    h, w = shape
    pts = []
    # gTorsoN: плечи и бока (кубики Безье как в gv11.js)
    segs = [((-6.4 + lean, 4.6), (-11.4, 6), (-17.4, 7), (-21, 9.6)), ((-21, 9.6), (-23.8, 11.6), (-24.8, 15.6), (-25, 21)),
            ((-25, 21), (-25.2, ty - 8), (-25.4, ty - 2), (-24.8, ty + 3))]
    def bez(p0, p1, p2, p3, n=24):
        t = np.linspace(0, 1, n)[:, None]
        return (1 - t) ** 3 * np.array(p0) + 3 * (1 - t) ** 2 * t * np.array(p1) + 3 * (1 - t) * t * t * np.array(p2) + t ** 3 * np.array(p3)
    left = np.vstack([bez(*s_) for s_ in segs])
    right = left[::-1] * [-1, 1]
    right[:, 0] += 0
    poly = np.vstack([left, right])
    px = np.stack([(poly[:, 0] - x0) * ppu, (poly[:, 1] - y0) * ppu], 1)
    m = np.zeros((h, w), 'u1')
    cv2.fillPoly(m, [np.round(px).astype('i4')], 255)
    return m.astype('f4') / 255.0


def sprites(js, outdir, ss=2):
    R = json.load(open(js))
    tag = os.path.basename(js)[:-5]
    arms = [r for r in R if r['kind'] == 'arm']
    res = []
    # по людям: одна картинка на человека (рука за руку заходит правильно)
    who = {}
    for r in arms:
        who.setdefault(r['who'], []).append(r)
    for wname, recs in who.items():
        a_, b_, c_, d_, e_, f_ = recs[0]['m']
        S = sqrt(a_ * a_ + b_ * b_)
        rgba, x0, y0, keyp = render_arms(recs, S, ss)
        rgba = despeck(rgba, S)
        tm = torso_mask(rgba.shape[:2], x0, y0, S, recs[0]['ty'])
        # линию оставляем снаружи силуэта человека, на столе и у кисти; над торсом — нет (там тень)
        keep = 1 - cv2.GaussianBlur(tm * (np.arange(rgba.shape[0])[:, None] / S + y0 < recs[0]['ty'] - 1).astype('f4'), (0, 0), 0.6)
        rgba = ink(rgba, 1.6, np.clip(keep, 0.25, 1))
        rgba, pad = cast(rgba, S)
        f = f'{tag}_{wname}.png'
        cv2.imwrite(os.path.join(outdir, f), np.clip(rgba, 0, 255).astype('u1'))
        res.append(dict(file=f, who=wname, x=x0 - pad / S, y=y0 - pad / S, w=rgba.shape[1] / S, h=rgba.shape[0] / S))
    json.dump(res, open(os.path.join(outdir, tag + '.json'), 'w'))


if __name__ == '__main__':
    src, dst = sys.argv[1], sys.argv[2]
    os.makedirs(dst, exist_ok=True)
    only = sys.argv[3].split(',') if len(sys.argv) > 3 else None
    for js in sorted(glob.glob(os.path.join(src, '*.json'))):
        if only and os.path.basename(js)[:-5] not in only:
            continue
        sprites(js, dst)
        print(os.path.basename(js))

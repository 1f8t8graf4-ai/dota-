"""Сумка с деньгами на заднем сиденье, реалистичный кадр. blender -b --python sumka.py -- кадр 1.2 файл.png"""
import os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from obsh import *
import obsh

DUR = 3.32


# ------------------------------------------------------------ сиденье: ромбы, строчка, гладкие края
def quilt(nx, ny, X, Y, w=0.098, h=0.138, H=0.0185, seed=1, off=(0.0, 0.0)):
    """Высота стёжки ромбами в точках X, Y и близость к шву 0…1 (1 — далеко)."""
    p, q = (X + off[0]) / w + (Y + off[1]) / h, (X + off[0]) / w - (Y + off[1]) / h
    dp, dq = np.abs(p - np.round(p)), np.abs(q - np.round(q))
    f = lambda d: np.sin(np.pi * d) ** 0.62
    z = H * f(dp) * f(dq)
    L = 1 / math.hypot(1 / w, 1 / h)
    for d, along_, sd in ((dp, q, 11), (dq, p, 23)):  # кожу стягивает у строчки
        s = along_ / (1 / w**2 + 1 / h**2) ** 0.5 * (1 / w**2 + 1 / h**2) * L * 1.0
        pk = noise2(s * 34 + 7, np.round(d * 0) + sd, seed + sd)
        z += 0.0011 * pk * np.exp(-((d - 0.055) / 0.075) ** 2) * np.sin(np.pi * np.minimum(np.maximum(dp, dq) * 2, 1))
    z += 0.0010 * fbm(X * 22, Y * 22, seed + 5, 3)
    return z, np.minimum(dp, dq) * L


def seat(mats):
    """Спинка и подушка: ромбы в середине, валики по бокам, канты."""
    lea, smo, thr, pip = mats
    out = []
    # спинка: x −0.62…0.62, v 0…0.74 вверх вдоль наклона
    nx, nv = 820, 540
    x, v = np.linspace(-0.66, 0.66, nx), np.linspace(-0.06, 0.78, nv)
    X, V = np.meshgrid(x, v, indexing="ij")
    qx = 0.405  # где кончаются ромбы
    z, d = quilt(nx, nv, X, V)
    in_ = np.clip((qx - np.abs(X)) / 0.012, 0, 1)
    in_ = in_ * in_ * (3 - 2 * in_)
    side = np.clip((np.abs(X) - qx) / 0.10, 0, 1)
    z = z * in_ + (1 - in_) * (0.052 * np.sin(np.pi * np.clip((np.abs(X) - qx) / 0.27, 0, 1) ** 0.75) + 0.0016 * fbm(X * 9, V * 5, 4, 4))
    z -= 0.010 * np.exp(-(((np.abs(X) - qx) / 0.006) ** 2))  # утопленный шов
    z += 0.030 * np.cos(np.pi * X / 1.5) - 0.05 * np.clip((V - 0.66) / 0.12, 0, 1) ** 2 - 0.05 * np.clip((0.0 - V) / 0.06, 0, 1) ** 2
    dirt = np.clip(np.minimum(d / 0.010, np.abs(np.abs(X) - qx) / 0.010), 0.0, 1) ** 0.6
    a = math.radians(17)
    up, nn = np.array([0, math.sin(a), math.cos(a)]), np.array([0, -math.cos(a), math.sin(a)])
    B0 = np.array([0, 0.292, 0.0])
    P = B0 + X[..., None] * [1, 0, 0] + V[..., None] * up + z[..., None] * nn
    F = grid_f(nx, nv)
    out.append(mesh("back", P.reshape(-1, 3), F, np.stack([X, V], -1).reshape(-1, 2), lea, col=(0.12 + 0.88 * dirt).ravel()))
    put = lambda XX, VV, zz: B0 + np.asarray(XX)[..., None] * [1, 0, 0] + np.asarray(VV)[..., None] * up + np.asarray(zz)[..., None] * nn
    base = lambda XX, VV: 0.030 * np.cos(np.pi * XX / 1.5) - 0.05 * np.clip((VV - 0.66) / 0.12, 0, 1) ** 2
    w, h = 0.098, 0.138
    st = []
    for s in (-1, 1):  # строчка по ромбам
        for k in range(-14, 15):
            t = np.linspace(-0.45, 0.80, 260)
            # линия p = k: x/w + v/h = k → v = h (k − x/w); q: v = h (x/w − k)
            xx = np.linspace(-qx + 0.004, qx - 0.004, 420)
            vv = h * (k - xx / w) if s > 0 else h * (xx / w - k)
            ok = (vv > -0.03) & (vv < 0.72)
            if ok.sum() < 12:
                continue
            xx, vv = xx[ok], vv[ok]
            st.append(stitch(put(xx, vv, base(xx, vv) + 0.0007), np.tile(nn, (len(xx), 1)), 0.0058, 0.0044, 0.00062))
    for sx in (-1, 1):
        vv = np.linspace(-0.03, 0.70, 200)
        for e, zz in ((0.0165, 0.006),):
            xx = np.full(200, sx * (qx + e))
            zb = 0.052 * math.sin(math.pi * (e / 0.27) ** 0.75)
            st.append(stitch(put(xx, vv, base(xx, vv) + zb - 0.0006), np.tile(nn, (200, 1)), 0.0058, 0.0044, 0.00062))
        g = tube(put(np.full(200, sx * qx), vv, base(np.full(200, sx * qx), vv) + 0.0005), 0.0034, 12)
        out.append(mesh("kant", *g, pip, col=np.ones(len(g[0]))))
    out.append(mesh("nitki", *join(st), thr))
    # подушка: продольные валики, спереди скругление
    nx, ny = 800, 520
    x, y = np.linspace(-0.70, 0.70, nx), np.linspace(-0.62, 0.36, ny)
    X, Y = np.meshgrid(x, y, indexing="ij")
    cw = 0.0675
    c = X / cw
    dc = np.abs(c - np.round(c))
    inn = np.clip((qx - np.abs(X)) / 0.012, 0, 1)
    z = 0.0125 * np.sin(np.pi * dc) ** 0.55 * inn
    pk = noise2(Y * 62, np.round(c) * 3.7 + 0.5, 77)
    z += 0.0012 * pk * np.exp(-(((dc - 0.09) / 0.10) ** 2)) * inn
    z += (1 - inn) * (0.040 * np.sin(np.pi * np.clip((np.abs(X) - qx) / 0.30, 0, 1) ** 0.8))
    z += 0.0014 * fbm(X * 8, Y * 8, 8, 4) + 0.016 * np.cos(np.pi * X / 1.5)
    z -= 0.026 * np.exp(-(((X / 0.31) ** 2 + ((Y - 0.0) / 0.19) ** 2) ** 2))  # продавлено сумкой
    fr = np.clip((-0.40 - Y) / 0.22, 0, 1)
    z -= 0.15 * fr**2.4
    z -= 0.05 * np.clip((Y - 0.27) / 0.09, 0, 1) ** 2
    dirt = np.clip(np.where(np.abs(X) < qx, dc * cw / 0.009, 1), 0, 1) ** 0.6
    ztop = lambda XX, YY: np.interp(0, [0, 1], [0, 0]) + 0.016 * np.cos(np.pi * XX / 1.5) - 0.026 * np.exp(-(((XX / 0.31) ** 2 + (YY / 0.19) ** 2) ** 2)) - 0.15 * np.clip((-0.40 - YY) / 0.22, 0, 1) ** 2.4
    out.append(mesh("cush", np.stack([X, Y, z - 0.012], -1).reshape(-1, 3), grid_f(nx, ny), np.stack([X, Y], -1).reshape(-1, 2), lea, col=(0.12 + 0.88 * dirt).ravel()))
    st = []
    for k in range(-6, 7):
        if abs(k * cw) > qx - 0.01:
            continue
        yy = np.linspace(-0.60, 0.30, 220)
        xx = np.full(220, k * cw)
        st.append(stitch(np.stack([xx, yy, ztop(xx, yy) - 0.012 + 0.0006], 1), np.tile([0, 0, 1.0], (220, 1)), 0.0058, 0.0044, 0.00062))
    for sx in (-1, 1):
        yy = np.linspace(-0.60, 0.30, 220)
        xx = np.full(220, sx * qx)
        g = tube(np.stack([xx, yy, ztop(xx, yy) - 0.0105], 1), 0.0034, 12)
        out.append(mesh("kant2", *g, pip, col=np.ones(len(g[0]))))
    out.append(mesh("nitki2", *join(st), thr))
    return out


# ------------------------------------------------------------ сумка
def up_(Q, ku=6, kv=6):
    """Гладкое сгущение сетки: по кругу и по высоте, кубика Кэтмулла — Рома."""

    def cr(P, k, closed):
        n = len(P)
        if closed:
            G = np.concatenate([P[-1:], P, P[:2]])
            m = n
        else:
            G = np.concatenate([2 * P[:1] - P[1:2], P, 2 * P[-1:] - P[-2:-1]])
            m = n - 1
        o = []
        for a in range(k):
            t = a / k
            b = [-0.5 * t**3 + t**2 - 0.5 * t, 1.5 * t**3 - 2.5 * t**2 + 1, -1.5 * t**3 + 2 * t**2 + 0.5 * t, 0.5 * t**3 - 0.5 * t**2]
            o.append(sum(b[i] * G[i : i + m] for i in range(4)))
        R = np.stack(o, 1).reshape(-1, *P.shape[1:])
        return R if closed else np.concatenate([R, P[-1:]])

    return np.swapaxes(cr(np.swapaxes(cr(Q, ku, True), 0, 1), kv, False), 0, 1)


def normals(Q):
    du = np.roll(Q, -1, 0) - np.roll(Q, 1, 0)
    dv = np.gradient(Q, axis=1)
    n = np.cross(du, dv)
    return n / np.maximum(np.linalg.norm(n, axis=-1, keepdims=True), 1e-12)


def bag(Q0, mats, M):
    """Сумка из осевшей сетки: наружная кожа, подкладка, молния, швы, ручки."""
    lea, dark, lin_, thr, brass, pip = mats
    Q = up_(Q0, 7, 8)
    n, m = Q.shape[:2]
    N = normals(Q)
    if np.mean(np.sum(N[:, m // 2] * (Q[:, m // 2] - Q[:, m // 2].mean(0)), -1)) < 0:
        N = -N
    ds = np.linalg.norm(np.roll(Q, -1, 0) - Q, axis=-1)
    su = np.concatenate([[0], np.cumsum(ds[:, m // 2])[:-1]])
    sv = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(Q, axis=1), axis=-1).mean(0))])
    U, V = np.meshgrid(su, sv, indexing="ij")
    # мелкие заломы: сильнее там, где кожа согнута
    H_ = np.linalg.norm(np.roll(N, -3, 0) - np.roll(N, 3, 0), axis=-1) + np.linalg.norm(np.gradient(N, axis=1), axis=-1) * 3
    H_ = np.clip(H_ / np.percentile(H_, 92), 0, 1.3)
    r1 = 1 - np.abs(fbm(U * 26 + 3 * noise2(U * 9, V * 9, 5), V * 60, 41, 4)) * 2.2
    r2 = 1 - np.abs(fbm(U * 60, V * 30 + 2 * noise2(U * 14, V * 14, 6), 47, 3)) * 2.4
    d = -0.0011 * np.clip(r1, 0, 1) ** 6 * H_ - 0.0007 * np.clip(r2, 0, 1) ** 6 * (0.3 + H_) + 0.0006 * fbm(U * 11, V * 11, 51, 3)
    rows = lambda h: int(np.clip(np.searchsorted(sv, h), 0, m - 1))
    cols = lambda x, sy: int(np.argmin(np.where(Q[:, m // 2, 1] * sy > 0, np.abs(Q[:, m // 2, 0] - x), 9)))
    seam = []  # утопленные линии швов: (маска расстояния)
    hb = rows(0.052)
    sh = np.abs(V - sv[hb])
    cs = [cols(x, sy) for x in (-0.188, 0.188) for sy in (-1, 1)]
    dc = np.full_like(U, 9.0)
    per = su[-1] + ds[-1, m // 2]
    for c_ in cs:
        q = np.abs(U - su[c_])
        dc = np.minimum(dc, np.minimum(q, per - q))
    ds_ = np.minimum(sh, dc)
    d -= 0.0024 * np.exp(-((ds_ / 0.0022) ** 2))
    d += 0.0014 * np.exp(-(((ds_ - 0.0045) / 0.0030) ** 2))
    d *= np.clip((sv[-1] - V) / 0.006, 0, 1)
    P = Q + N * d[..., None]
    wear = np.clip(1 - 0.75 * np.exp(-((ds_ / 0.0028) ** 2)), 0, 1) + 0.55 * np.clip(H_ - 0.65, 0, 1) * np.clip(fbm(U * 30, V * 30, 61, 3) + 0.6, 0, 1)
    wear = wear * (0.62 + 0.38 * np.clip(V / 0.05, 0, 1))
    F = grid_f(n, m, cu=True)
    uv = np.stack([U, V], -1).reshape(-1, 2)
    out = [mesh("bag", P.reshape(-1, 3), F, uv, lea, col=wear.ravel(), M=M)]
    # край: подогнутая кожа, лента молнии, зубцы
    R, Rn = Q[:, -1], N[:, -1]
    ctr = R.mean(0)
    tn = np.roll(R, -1, 0) - np.roll(R, 1, 0)
    tn /= np.linalg.norm(tn, axis=1, keepdims=True)
    sl = Q[:, -1] - Q[:, -5]
    sl /= np.linalg.norm(sl, axis=1, keepdims=True)  # куда кожа шла у края
    inw = sl
    e = [R + Rn * 0.0, R + inw * 0.0014 - Rn * 0.0006, R + inw * 0.0012 - Rn * 0.0024, R - inw * 0.004 - Rn * 0.0032]
    G = np.stack(e, 1)
    out.append(mesh("edge", G.reshape(-1, 3), grid_f(n, 4, cu=True), np.stack([np.repeat(su, 4), np.tile([0, 0.002, 0.004, 0.009], n)], 1), lea, col=np.full(n * 4, 1.25), M=M))
    k_ = 7
    t = np.linspace(0, 1, k_)
    tape = R[:, None] - Rn[:, None] * 0.0020 + inw[:, None] * (t[None, :, None] * 0.0125 - 0.006) + Rn[:, None] * (0.0018 * np.sin(np.pi * t))[None, :, None]
    out.append(mesh("tape", tape.reshape(-1, 3), grid_f(n, k_, cu=True), np.stack([np.repeat(su, k_), np.tile(t * 0.012, n)], 1), lin_, M=M))
    ed = tape[:, -1]
    X, D, i = along(ed, 0.00335, closed=True)
    f_ = lambda A_: np.stack([np.interp(i, np.arange(n + 1), np.concatenate([A_, A_[:1]])[:, a]) for a in range(3)], 1)
    ni, ii = f_(Rn), f_(inw)
    ii -= D * np.sum(ii * D, 1, keepdims=True)
    ii /= np.linalg.norm(ii, axis=1, keepdims=True)
    nb = np.cross(D, ii)
    v, f, u = box((0.0019, 0.0054, 0.0030), 0.0005, 2)
    v2, f2, u2 = box((0.0012, 0.0022, 0.0022), 0.0004, 1)
    tooth = join([(v, f, u), (v2 + [0, 0.0034, 0.0002], f2, u2)])
    Ms = np.zeros((len(X), 4, 4))
    Ms[:, :3, 0], Ms[:, :3, 1], Ms[:, :3, 2], Ms[:, :3, 3], Ms[:, 3, 3] = D, ii, nb, X + ii * 0.0010, 1
    out.append(mesh("teeth", *many(tooth, Ms), brass, M=M))
    st = [stitch(P[:, m - 1 - 7], N[:, m - 8], 0.0050, 0.0038, 0.00050, closed=True)]
    for dv_ in (0.0062,):  # вдоль нижнего шва и по торцам, двойная
        for s_ in (-1, 1):
            j = rows(sv[hb] + s_ * dv_)
            st.append(stitch(P[:, j], N[:, j], 0.0050, 0.0038, 0.00050, closed=True))
    for c_ in cs:
        for s_ in (-1, 1):
            j = int(np.argmin(np.abs(su - (su[c_] + s_ * 0.0062)) + 0))
            a = rows(0.062)
            st.append(stitch(P[j, a : m - 8], N[j, a : m - 8], 0.0050, 0.0038, 0.00050))
    # подкладка
    I = Q - N * 0.0045
    out.append(mesh("lining", I[:, :: 2].reshape(-1, 3), grid_f(n, I[:, ::2].shape[1], cu=True)[:, ::-1], np.stack([U, V], -1)[:, ::2].reshape(-1, 2), lin_, M=M))
    # ручки: хлястик, кольцо, жгут
    for sy in (-1, 1):
        ends = []
        for x in (-0.106, 0.106):
            c_ = cols(x, sy)
            j0, j1 = rows(0.118), rows(0.196)
            pth, nn = Q[c_, j0 : j1 + 1] + N[c_, j0 : j1 + 1] * 0.0016, N[c_, j0 : j1 + 1]
            e0 = np.linspace(0, 1, len(pth))[:, None]
            for A_ in (0,):
                cf = [np.polyfit(e0[:, 0], pth[:, a], 3) for a in range(3)]
                pth = np.stack([np.polyval(z_, e0[:, 0]) for z_ in cf], 1)
                cf = [np.polyfit(e0[:, 0], nn[:, a], 1) for a in range(3)]
                nn = np.stack([np.polyval(z_, e0[:, 0]) for z_ in cf], 1)
                nn /= np.linalg.norm(nn, axis=1, keepdims=True)
            tt = np.array([1.0, 0, 0]) - nn * nn[:, :1]
            tt /= np.linalg.norm(tt, axis=1, keepdims=True)
            w_ = 0.0165
            pr = [(-1, 0.0), (-1, 0.0026), (-0.93, 0.0036), (-0.5, 0.0040), (0, 0.0042), (0.5, 0.0040), (0.93, 0.0036), (1, 0.0026), (1, 0.0)]
            L_ = np.linspace(0, 1, len(pth))
            rn = np.sqrt(np.clip(1 - np.clip((0.16 - L_) / 0.16, 0, 1) ** 2, 0.04, 1))  # низ скруглён
            G = np.stack([pth + tt * (a * w_ * rn)[:, None] + nn * b for a, b in pr], 1)
            Lv = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(pth, axis=0), axis=1))])
            out.append(mesh("tab", G.reshape(-1, 3), grid_f(len(pth), 9), np.stack([np.tile([a * w_ for a, _ in pr], len(pth)), np.repeat(Lv, 9)], 1), lea, col=np.tile([0.5, 1.2, 1.5, 1.05, 1.0, 1.05, 1.5, 1.2, 0.5], len(pth)), M=M))
            for a in (-0.78, 0.78):
                st.append(stitch(pth + tt * (a * w_ * rn)[:, None] + nn * 0.0040, nn, 0.0050, 0.0038, 0.0005))
            v, f, u = lathe([(0, 0.0022), (0.0022, 0.0021), (0.0038, 0.0014), (0.0044, 0.0)], 20)
            for l in (0.18, 0.62):
                q = int(l * (len(pth) - 1))
                out.append(mesh("rivet", v, f, u, brass, M=M @ basis(tt[q], np.cross(nn[q], tt[q]), nn[q], pth[q] + nn[q] * 0.0040)))
            top = pth[-1] + nn[-1] * 0.0065
            upv = pth[-1] - pth[-4]
            upv /= np.linalg.norm(upv)
            a = np.linspace(0, 2 * np.pi, 41)
            rr = lambda a: np.sign(np.cos(a)) * np.abs(np.cos(a)) ** 0.62, 
            cx, sx = np.sign(np.cos(a)) * np.abs(np.cos(a)) ** 0.6, np.sign(np.sin(a)) * np.abs(np.sin(a)) ** 0.6
            ring = top + tt[-1] * (cx * 0.0170)[:, None] + (upv * 0.94 + nn[-1] * 0.34) * (sx * 0.0125 + 0.0105)[:, None]
            out.append(mesh("ring", *tube(ring[:-1], 0.0023, 12, closed=True), brass, M=M))
            ends.append((top + (upv * 0.94 + nn[-1] * 0.34) * 0.0215, nn[-1], upv))
        (a, na, ua), (b, nb_, ub) = ends
        if sy < 0:  # передняя упала вперёд, лежит на сиденье
            K = [a, a + na * 0.018 + [0, 0, 0.004], a + [0.004, -0.050, -0.040], [-0.086, -0.212, 0.046], [-0.046, -0.248, 0.026], [0.034, -0.252, 0.025], [0.080, -0.216, 0.044], b + [-0.004, -0.050, -0.040], b + nb_ * 0.018 + [0, 0, 0.004], b]
        else:  # задняя стоит, прислонилась к спинке
            K = [a, a + ua * 0.03, a + ua * 0.075 + [0.006, 0.022, 0.010], [-0.078, 0.188, 0.330], [-0.030, 0.206, 0.362], [0.030, 0.207, 0.364], [0.078, 0.190, 0.332], b + ub * 0.075 + [-0.006, 0.022, 0.010], b + ub * 0.03, b]
        K = np.array(K)
        tt_ = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(K, axis=0), axis=1) ** 0.6)])
        c = np.stack([key(x, list(zip(tt_, K))) for x in np.linspace(0, tt_[-1], 150)])
        for _ in range(14):
            c[1:-1] = c[1:-1] * 0.5 + 0.25 * (c[:-2] + c[2:])
        e_ = np.linspace(0, 1, 150)
        rad = 0.0072 + 0.0030 * np.sin(np.pi * e_) ** 0.5
        T, N1, B1 = frames(c)
        v, f, u = tube(c, rad, 26, uvk=(1.0, 0.06))
        out.append(mesh("handle", v, f, u, lea, col=np.concatenate([np.tile(1.0 + 0.5 * np.clip(np.cos(np.arange(27) * 2 * np.pi / 26 - 2.2), 0, 1) ** 6, 150), [1, 1]]), M=M))
        g = tube(c - N1 * (rad + 0.0012)[:, None] * 0.98, 0.0021, 10)
        out.append(mesh("hseam", *g, lea, col=np.full(len(g[0]), 1.2), M=M))
        st.append(stitch(c - N1 * (rad * 0.86)[:, None] + B1 * (rad * 0.52)[:, None], B1 * 0.6 - N1 * 0.8, 0.0050, 0.0038, 0.0005))
    out.append(mesh("bstitch", *join(st), thr, M=M))
    # бегунок у правого края
    c_ = int(np.argmax(R[:, 0]))
    fr = basis(tn[c_], np.cross(Rn[c_], tn[c_]), Rn[c_], R[c_] + sl[c_] * 0.004 + Rn[c_] * 0.004)
    v, f, u = box((0.017, 0.011, 0.0075), 0.003, 4)
    out.append(mesh("slider", v, f, u, brass, M=M @ fr))
    return out, (R, Rn, sl)


# ------------------------------------------------------------ деньги
def bundle(seed, mats):
    """Пачка: сто листов по-настоящему, лента на 10 000 $ перетянула середину. Возвращает детали в своих осях."""
    face, side, strap = mats
    q = np.random.default_rng(seed)
    W, D, H = 0.1560, 0.0663, 0.0112
    nx, ny, ns = 27, 7, 50
    x, y = np.linspace(-W / 2, W / 2, nx), np.linspace(-D / 2, D / 2, ny)
    X, Y = np.meshgrid(x, y, indexing="ij")
    bow = 1 - 0.17 * np.exp(-((X / 0.024) ** 2)) + 0.05 * np.cos(np.pi * X / W * 2)
    parts, uvf = [], np.stack([X / W + 0.5, Y / D + 0.5], -1).reshape(-1, 2)
    bend = 0.0010 * q.normal() * (X / W) + 0.0008 * q.normal() * (X / W * 2) ** 2
    dx, dy = np.cumsum(q.normal(0, 0.00012, ns)), np.cumsum(q.normal(0, 0.00009, ns))
    dx, dy = dx - dx.mean() + q.normal(0, 0.00028, ns), dy - dy.mean() + q.normal(0, 0.00022, ns)
    top = None
    for i in range(ns):
        z0 = (i / ns - 0.5) * H
        th = H / ns * q.uniform(0.80, 0.97)
        wav = 0.00012 * np.sin(X * 60 + q.uniform(0, 6)) * q.normal()
        curl = 0.0
        if i == ns - 1:
            curl = 0.0022 * np.clip((np.abs(X) - 0.055) / 0.023, 0, 1) ** 2 * (0.5 + q.random()) * (X * q.choice([-1, 1]) > 0)
        zb = z0 * bow + bend + wav
        zt = (z0 + th) * bow + bend + wav + curl
        Px, Py = X + dx[i], Y + dy[i]
        A_, B_ = np.stack([Px, Py, zt], -1).reshape(-1, 3), np.stack([Px, Py, zb + curl], -1).reshape(-1, 3)
        F = grid_f(nx, ny)
        rim = np.concatenate([np.arange(nx) * ny, (nx - 1) * ny + np.arange(1, ny), (nx - 1 - np.arange(1, nx)) * ny + ny - 1, np.arange(1, ny - 1)[::-1]])
        r2 = np.roll(rim, -1)
        k = nx * ny
        if i in (0, ns - 1):
            top = top or []
            top.append((np.vstack([A_, B_]), [F if i else F[:, ::-1] + k], np.vstack([uvf, uvf if i else np.stack([1 - uvf[:, 0], uvf[:, 1]], 1)])))
        parts.append((np.vstack([A_, B_]), [np.stack([rim, r2, r2 + k, rim + k], 1)[:, ::-1]], None))
    out = [("sheets", join(top), face), ("edges", join(parts), side)]
    # лента
    w2, g = 0.0165, 0.00025
    zt = H / 2 * 0.885 + 0.00045
    hy = D / 2 + g + 0.0004
    c = [(-hy, -zt), (-hy, zt), (hy, zt), (hy, -zt)]
    pts = []
    for i in range(4):
        a, b = np.array(c[i]), np.array(c[(i + 1) % 4])
        for s in np.linspace(0, 1, 9)[:-1]:
            pts.append(a + (b - a) * s)
    pts = np.array(pts)
    r = 0.0010
    lim = np.array([hy - r, zt - r])
    q_ = np.clip(pts, -lim, lim)
    e = pts - q_
    L = np.linalg.norm(e, axis=1, keepdims=True)
    pts = np.where(L > 1e-9, q_ + e / np.maximum(L, 1e-9) * r, pts)
    xs = np.linspace(-w2, w2, 9)
    per = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(np.vstack([pts, pts[:1]]), axis=0), axis=1))])
    V = np.zeros((9, len(pts) + 1, 3))
    pp = np.vstack([pts, pts[:1]])
    for i, x_ in enumerate(xs):
        k = 1 + 0.045 * abs(x_ / w2) ** 2
        V[i, :, 0], V[i, :, 1], V[i, :, 2] = x_, pp[:, 0], pp[:, 1] * k + (0.0010 * 0)
    uv = np.stack(np.broadcast_arrays((xs[:, None] + w2) / (2 * w2), per[None] / 0.165 + 0.02), -1).reshape(-1, 2)
    out.append(("strap", (V.reshape(-1, 3), grid_f(9, len(pts) + 1), uv), strap))
    return out


def money(Ms, mats, M, seed=2):
    q = np.random.default_rng(seed)
    kinds = [bundle(10 + i, mats) for i in range(5)]
    me = {}
    out = []
    for i, B in enumerate(Ms):
        k = i % 5
        fl_ = np.eye(4) if q.random() < 0.72 else R_("x", 180)
        fl_ = fl_ @ (np.eye(4) if q.random() < 0.5 else R_("z", 180))
        for nm, (v, f, u), mt in kinds[k]:
            if (k, nm) not in me:
                o = mesh(nm, v, f, u, mt)
                me[k, nm] = o.data
            else:
                o = bpy.data.objects.new(nm, me[k, nm])
                sc_().collection.objects.link(o)
            o.matrix_world = Matrix((M @ B @ fl_).tolist())
            out.append((i, o))
    return out


sc_ = lambda: obsh.sc


def paper_mats():
    F = Mat("note", rough=0.62, spec=0.35)
    v = F.uv(1.0)
    g = F.add("NewGeometry")
    a = F.img(TEX + "/note_f.png", v, ext="EXTEND", interp="Cubic")
    b = F.img(TEX + "/note_b.png", v, ext="EXTEND", interp="Cubic")
    up = F.add("SeparateXYZ")
    tc = F.add("TexCoord")
    F.ln(tc.outputs["Normal"], up.inputs[0])
    c = F.mixc(F.math("GREATER_THAN", up.outputs[2], 0.0), b, a)
    n = F.noise(140, F.uv(1.0, src="Object"), 5, 0.65)
    c = F.mixc(1.0, c, F.mixc(F.remap(n, 0.3, 0.75), "fbf7ea", "e2dcc8"), "MULTIPLY")
    F.to(c, "Base Color")
    F.bump(n, 0.10, 0.0003, link=True)
    E = Mat("edges", rough=0.8, spec=0.2)
    ob = E.uv(1.0, src="Object")
    n = E.noise(1.0, E.uv(26, 26, src="Object"), 3)
    m_ = E.add("Mapping")
    m_.inputs["Scale"].default_value = (30, 30, 5200)
    tc = E.add("TexCoord")
    E.ln(tc.outputs["Object"], m_.inputs[0])
    s = E.noise(1.0, m_.outputs[0], 2)
    c = E.mixc(E.remap(s, 0.32, 0.66), "b9b59c", "f0ecd9")
    E.to(c, "Base Color")
    K = Mat("strap", rough=0.55, spec=0.3)
    c = K.img(TEX + "/strap.png", K.uv(1.0), interp="Cubic")
    K.to(c, "Base Color")
    K.bump(K.noise(300, K.uv(1.0, src="Object"), 4), 0.12, 0.0002, link=True)
    return F.m, E.m, K.m


# ------------------------------------------------------------ сцена
def scene(f="bag5.npz", spp=48, pct=50):
    start(pct=pct, spp=spp, exposure=0.12, world=("0a1226", 0.25))
    obsh.sc = obsh.sc
    d = np.load(f if os.path.exists(f) else S + "/v28/" + f)
    cog = leather("cognac", "8a4a28", "6a351b", "leather_red_02", 3.4, (0.32, 0.56), 1.0, 0.16, 0.26, wear="b27044")
    pip = leather("kant", "5a2410", "4a1c0c", "leather_red_02", 8, (0.30, 0.5), 0.5, 0.3)
    choc = leather("choco", "4c2c22", "38201a", "leather_red_03", 5.0, (0.40, 0.62), 1.4, 0.08, 0.26, wear="80563a")
    thr = plain("thread", "e6b56a", 0.75, sheen=0.3)
    thr2 = plain("thread2", "d9a765", 0.75, sheen=0.3)
    lining = Mat("lining", col="17100f", rough=0.9, sheen=0.4).m
    brass = metal("brass", "d8a24a", 0.24, 0.09)
    seat((cog, cog, thr, pip))
    M = T_(0.012, -0.028, 0.004) @ R_("z", -11) @ R_("x", 3)
    was = set(bpy.data.objects.keys())
    bag(d["bag"], (choc, choc, lining, thr2, brass, choc), M)
    P = money(d["pile"], paper_mats(), M)
    return [o for o in bpy.data.objects if o.name not in was], M, P


def lights():
    """Ночная улица: фонарь светит в левое окно (рама режет свет наискось), холодный свет спереди, контур сзади."""
    k = area("lamp", (-1.55, -0.55, 1.42), (0.03, 0.0, 0.20), (0.16, 0.16), 60, "ffa562", spread=100)
    black = plain("black", "050505", 0.9)
    for (p, d, ry) in (((-0.95, -0.26, 1.16), (0.02, 0.9, 0.42), 0), ((-0.95, -0.60, 0.66), (0.02, 1.0, 0.10), 8), ((-0.92, -0.80, 0.95), (0.02, 0.32, 0.8), 0)):
        v, f, u = box(d, 0.0, 1)
        mesh("frame", v, f, u, black, M=T_(*p) @ R_("x", ry)).visible_camera = False
    f = area("fill", (0.85, -1.15, 0.80), (0, 0, 0.14), (0.9, 0.6), 17, "7698ff")
    r = area("rim", (0.95, 0.40, 1.00), (0.0, 0.05, 0.22), (0.6, 0.16), 24, "86a8ff", spread=110)
    w = area("soft", (-0.9, -0.4, 1.3), (0, 0, 0.2), (0.8, 0.8), 5, "ff8a4a")
    return k, f, r, w


# ------------------------------------------------------------ в движении: машина едет, фонари проезжают мимо окна
LAMPS = [(-0.10, 1.75), (1.42, 3.30)]  # когда фонарь появляется спереди и уходит назад
BUMP = [(1.62, 1.0), (2.62, 0.55)]  # кочки: когда и насколько сильно


def lampa(t, i):
    """Место фонаря i и доля света в момент t."""
    a, b = LAMPS[i]
    u = cl((t - a) / (b - a))
    return (-1.55, -1.75 + 2.35 * u, 1.42), io_(u, 0.02, 0.34) * (1 - io_(u, 0.78, 1.0))  # едет спереди назад


def kochka(t, k=1.0):
    """Подскок сумки на кочке: метры вверх и крен в градусах."""
    z = r = 0.0
    for t0, f in BUMP:
        n = t - t0
        if n > 0:
            e = math.exp(-7.5 * n)
            z += 0.016 * f * k * abs(math.sin(n * 13.0)) * e
            r += 1.5 * f * k * math.sin(n * 17.0) * e
    return z, r


def edem(L, bagobs, P):
    """Что движется: свет фонаря, сумка на кочках, верхние пачки подскакивают сильнее."""
    e = bpy.data.objects.new("vsya", None)
    obsh.sc.collection.objects.link(e)
    up = bpy.data.objects.new("verh", None)
    obsh.sc.collection.objects.link(up)
    tops = sorted({i for i, _ in P}, key=lambda i: -max(o.matrix_world.translation.z for j, o in P if j == i))[:7]
    pile = {o.name: i for i, o in P}
    for o in bagobs:
        o.parent = up if pile.get(o.name) in tops else e

    def me(k):
        def f(t):
            z, r = kochka(t, k)
            return T_(0, 0, z) @ R_("y", r)
        return f

    out = [(e, me(1.0)), (up, me(1.75))]
    for i in range(len(LAMPS)):
        o = L[0] if i == 0 else area("lamp%d" % i, (-1.55, -0.55, 1.42), (0.03, 0.0, 0.20), (0.16, 0.16), 60, "ffa562", spread=100)
        out += [(o, lambda t, i=i: aim_m(lampa(t, i)[0], (0.03, 0.0, 0.20))), (o.data, lambda t, i=i: dict(energy=62 * lampa(t, i)[1] + 0.01))]
    return out


def cam(t):
    k = io_(t, 0.0, 3.3)
    E = mix((0.12, -0.86, 0.86), (0.05, -0.66, 0.88), k) + shake(t, 3, 0.0016)
    a = mix((0.0, 0.035, 0.190), (0.0, 0.030, 0.215), k)
    return E, a, 31, float(np.linalg.norm(E - np.array([0.0, -0.05, 0.27]))), 5.6, -2.0 + 1.5 * k


if __name__ == "__main__":
    a = args()
    B_, _, P = scene(os.environ.get("BAG", "bag5.npz"), int(os.environ.get("SPP", "48")), int(os.environ.get("PCT", "50")))
    L = lights()
    c = camera(31)
    shot(c, cam, 0, DUR, others=edem(L, B_, P) if os.environ.get("EDEM") else ())  # EDEM=1 — в движении, иначе неподвижный кадр
    obsh.sc.cycles.use_animated_seed = bool(os.environ.get("EDEM"))  # в движении зерно должно меняться, иначе прилипает к экрану
    run(a)

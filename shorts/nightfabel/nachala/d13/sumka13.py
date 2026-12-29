"""Новая сумка на сиденье в движении: газ в пол, сумку швыряет в спинку, верхняя пачка съезжает.
blender -b --python sumka13.py -- лист 0.2,0.8,1.6 имя | видео папка [шаг остаток]
PCT — процент от 1080×1920, SPP — лучи."""
import os, sys

D6 = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "d6")
sys.path.insert(0, D6)
from sumka import *
import obsh

DUR = 2.2
GAZ = 0.42  # когда вдавили педаль
RX = 0.152  # ручки по краям, между ними вышивка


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
        for x in (-RX, RX):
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
        s_ = -1 if sy < 0 else 1
        w1, w2 = (0.114, 0.045) if sy < 0 else (0.112, 0.043)
        y1, z1 = (-0.158, 0.372) if sy < 0 else (0.196, 0.388)  # передняя стоит и клонится к камере, задняя прислонена к спинке
        K = [a, a + ua * 0.03, a + ua * 0.075 + [0.008, 0.010 * s_, 0.006], [-w1, y1, z1 - 0.034], [-w2, y1 + 0.004 * s_, z1], [w2, y1 + 0.004 * s_, z1 + 0.002], [w1, y1, z1 - 0.030], b + ub * 0.075 + [-0.008, 0.010 * s_, 0.006], b + ub * 0.03, b]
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



# ------------------------------------------------------------ вышивка «ВУДУ» гладью
def bukvy():
    """Буквы штрихами: ломаные в клетке высотой 1 → [(линия, …)], ширины."""
    d = lambda x0, y0, x1, y1, n=30: np.stack([np.linspace(x0, x1, n), np.linspace(y0, y1, n)], 1)

    def duga(y0, y1, x0, x1):
        a = np.linspace(-np.pi / 2, np.pi / 2, 44)
        r = (y1 - y0) / 2
        k = np.stack([x1 - r * 0.92 + np.cos(a) * r * 0.92, (y0 + y1) / 2 + np.sin(a) * r], 1)
        return np.vstack([d(x0, y0, k[0, 0], y0, 14)[:-1], k, d(k[-1, 0], y1, x0, y1, 14)[1:]])

    V = [d(0.07, 0.0, 0.07, 1.0, 50), duga(0.53, 0.94, 0.10, 0.52), duga(0.06, 0.53, 0.10, 0.60)]
    U = [d(0.05, 1.0, 0.335, 0.40, 40), np.vstack([d(0.60, 1.0, 0.27, 0.17, 44)[:-1], np.stack([0.27 - 0.17 * np.sin(np.linspace(0.2, 1.5, 14)), 0.17 - 0.11 * (1 - np.cos(np.linspace(0.2, 1.5, 14)))], 1)])]
    D = [d(0.02, 0.20, 0.80, 0.20, 40), d(0.06, 0.24, 0.06, 0.0, 14), d(0.76, 0.24, 0.76, 0.0, 14), d(0.64, 0.24, 0.64, 0.94, 40), np.vstack([d(0.16, 0.24, 0.27, 0.94, 40)[:-1], d(0.27, 0.94, 0.66, 0.94, 20)])]
    return [(V, 0.60), (U, 0.62), (D, 0.82), (U, 0.62)]


def vyshivka(Q, N_, thr, thr2, M, h=0.098, x0=-0.122, x1=0.122, z0=0.140, w=0.0136):
    """Нитки поперёк штриха ложатся на кожу; под ними подъём, по краю строчка-контур."""
    m = Q.shape[1]
    sv = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(Q, axis=1), axis=-1).mean(0))])
    fr = np.nonzero(Q[:, m // 2, 1] < -0.02)[0]
    fr = fr[np.argsort(Q[fr, m // 2, 0])]
    X = Q[fr, m // 2, 0]

    def na(p, up):  # (x, высота по коже) → точка на сумке и нормаль
        i = np.interp(p[..., 0], X, np.arange(len(fr)))
        j = np.interp(p[..., 1], sv, np.arange(m))
        i0, j0 = np.clip(np.floor(i).astype(int), 0, len(fr) - 2), np.clip(np.floor(j).astype(int), 0, m - 2)
        u, v = (i - i0)[..., None], (j - j0)[..., None]
        g = lambda A: (A[fr[i0], j0] * (1 - u) + A[fr[i0 + 1], j0] * u) * (1 - v) + (A[fr[i0], j0 + 1] * (1 - u) + A[fr[i0 + 1], j0 + 1] * u) * v
        n = g(N_)
        n /= np.linalg.norm(n, axis=-1, keepdims=True)
        return g(Q) + n * np.asarray(up)[..., None], n

    B = bukvy()
    q = np.random.default_rng(4)
    tot = sum(b[1] for b in B) + 0.16 * 3
    kx = (x1 - x0) / tot
    a = np.linspace(-1, 1, 9)
    k_ = 6
    th = np.arange(k_ + 1) * 2 * np.pi / k_
    VV, FF, n0 = [], [], 0
    o = x0
    lay = 0
    for S_ts, wd in B:
        for L in S_ts:
            lay += 1
            P = np.stack([o + L[:, 0] * kx, z0 + L[:, 1] * h], 1)
            c, D, _ = along(np.c_[P, np.zeros(len(P))], 0.00072)
            c, D = c[:, :2], D[:, :2]
            nn = np.stack([-D[:, 1], D[:, 0]], 1)
            ww = w / 2 * (1 + q.normal(0, 0.018, len(c)))
            sk = 0.30  # нитка идёт чуть наискось
            p = c[:, None] + nn[:, None] * (a[None, :, None] * ww[:, None, None]) + D[:, None] * (a[None, :, None] * ww[:, None, None] * sk)
            hgt = 0.0004 + 0.0019 * (1 - np.abs(a) ** 2.6) + 0.00012 * (lay % 4) + 0
            hh = hgt[None] + q.normal(0, 0.00006, (len(c), 1))
            C, nr = na(p, hh)
            tg = np.gradient(C, axis=1)
            tg /= np.linalg.norm(tg, axis=-1, keepdims=True)
            bb = np.cross(nr, tg)
            r = 0.00050
            V = C[:, :, None] + r * (np.cos(th)[None, None, :, None] * bb[:, :, None] + np.sin(th)[None, None, :, None] * nr[:, :, None])
            for s_ in range(len(c)):
                FF.append(grid_f(9, k_ + 1) + n0)
                n0 += 9 * (k_ + 1)
            VV.append(V.reshape(-1, 3))
        o += (wd + 0.16) * kx
    return [mesh("vyshivka", np.concatenate(VV), np.concatenate(FF), None, thr, M=M)]


# ------------------------------------------------------------ заднее стекло и улица за ним
def ulica():
    """Что видно позади: полка, стекло с каплями, ночной проспект уезжает назад."""
    q = np.random.default_rng(8)
    vel = plain("vel", "14161f", 0.85, sheen=0.4)
    v, f, u = box((1.7, 0.52, 0.03), 0.01, 3)
    mesh("polka", v, f, u, vel, M=T_(0, 0.80, 0.735))
    for sx in (-1, 1):  # стойки
        g = tube(np.array([[sx * 0.70, 1.10, 0.72], [sx * 0.60, 0.80, 0.98], [sx * 0.52, 0.45, 1.16], [sx * 0.50, 0.1, 1.2]]), 0.075, 20, sq=0.5)
        mesh("stoyka", *g, vel)
    v, f, u = box((1.5, 1.1, 0.03), 0.01, 3)
    mesh("potolok", v, f, u, vel, M=T_(0, -0.08, 1.185))
    pod = bpy.data.objects.new("doroga", None)
    obsh.sc.collection.objects.link(pod)
    A = Mat("asfalt", col="0d1018", rough=0.22, spec=0.6)
    n = A.noise(3.0, A.uv(1.0, src="Object"), 5, 0.6)
    A.to(A.remap(n, 0.35, 0.7, 0.10, 0.42), "Roughness")
    v, f = np.array([[-40, 0, -0.55], [40, 0, -0.55], [40, 260, -0.55], [-40, 260, -0.55]], "f8"), np.array([[0, 1, 2, 3]])
    mesh("asfalt", v, f, None, A.m)
    sky = glow("nebo", "0b1430", 0.55, cam_only=True).m
    v = np.array([[-160, 255, -5], [160, 255, -5], [160, 255, 120], [-160, 255, 120]], "f8")
    mesh("nebo", v, f, None, sky)
    lam = glow("fonar", "ffb060", 70, cam_only=True).m
    red = glow("stop", "ff2a1a", 26, cam_only=True).m
    whi = glow("fary", "e6efff", 60, cam_only=True).m
    ok = [glow("okno%d" % i, c, k, cam_only=True).m for i, (c, k) in enumerate((("ffcf8a", 5), ("ffe2b0", 3.4), ("9cc4ff", 3.0)))]
    dom = plain("dom", "10131d", 0.8)
    sph = lathe([(0, -0.22), (0.15, -0.16), (0.22, 0), (0.15, 0.16), (0, 0.22)], 12)
    P = []

    def kl(part, m, M):
        o = mesh("ul", *part, m, M=M)
        o.parent = pod
        P.append(o)

    for i in range(16):
        for sx in (-1, 1):
            kl(sph, lam, T_(sx * 7.6, -30 + i * 17.0 + (5 if sx > 0 else 0), 6.6))
    for sx in (-1, 1):
        y = -40
        while y < 230:
            L_, H_ = q.uniform(16, 30), q.uniform(14, 34)
            kl(box((10, L_ - 1.5, H_), 0, 1), dom, T_(sx * 18, y + L_ / 2, H_ / 2 - 0.6))
            wins = {0: [], 1: [], 2: []}
            for yy in np.arange(y + 2, y + L_ - 2, 2.9):
                for zz in np.arange(2.6, H_ - 1.5, 3.2):
                    if q.random() < 0.36:
                        wins[int(q.choice(3, p=(0.5, 0.33, 0.17)))].append(T_(sx * 12.96, yy, zz))
            for k, W in wins.items():
                if W:
                    kl(many(box((0.04, 1.3, 1.7), 0, 1), np.array(W)), ok[k], np.eye(4))
            y += L_
    for y, x, m in ((34, 3.1, whi), (62, 3.2, whi), (96, 3.0, whi), (150, 3.1, whi)):  # машины едут следом
        for dx in (-0.7, 0.7):
            kl((sph[0] * 0.75, sph[1], sph[2]), m, T_(x + dx, y, 0.15))
    # капли на стекле
    V_ = Mat("kaplya", col="ffffff", rough=0.02, trans=1.0, ior=1.33).m
    g0, g1 = np.array([0, 1.06, 0.76]), np.array([0, 0.50, 1.15])
    ax = g1 - g0
    L_ = np.linalg.norm(ax)
    ax /= L_
    nn = np.cross([1, 0, 0], ax)
    hs = lathe([(0, 0.5), (0.45, 0.42), (0.8, 0.22), (1.0, 0.0)], 14)
    Ms = []
    for _ in range(420):
        r = float(q.choice([0.0016, 0.0022, 0.003, 0.0042, 0.006], p=(0.3, 0.3, 0.2, 0.13, 0.07)))
        Ms.append(basis(np.array([1.0, 0, 0]) * r, ax * r * q.uniform(1, 1.5), nn * r, g0 + ax * q.uniform(0.02, L_) + np.array([q.uniform(-0.6, 0.6), 0, 0])))
    k = mesh("kapli", *many(hs, np.array(Ms)), V_)
    k.visible_shadow = False
    return pod


# ------------------------------------------------------------ движение
VY0, UPOR = -0.045, 0.118  # где сумка стоит и насколько уезжает до спинки


def ryvok(t):
    """Сдвиг назад, сжатие о спинку, наклон."""
    a = cl((t - GAZ) / 0.34)
    s = a * a * (3 - 2 * a) if a < 1 else 1.0
    s = a**1.7
    n = t - GAZ - 0.34
    szh = 0.0
    if n > 0:
        szh = math.exp(-5.0 * n) * math.cos(17 * n) * 0.35 + 0.65 * (1 - math.exp(-14 * n)) + (0.35 * 0 if n else 0)
        szh = 0.62 + 0.38 * math.exp(-4.5 * n) * math.cos(16 * n) if n > 0.05 else n / 0.05 * 0.93
    return s, szh


def tryaska(t):
    """Дорога под колёсами: мелкая дрожь и две кочки."""
    z = 0.0010 * math.sin(2 * math.pi * 7.3 * t + 1) + 0.0007 * math.sin(2 * math.pi * 11.1 * t)
    r = 0.0
    for t0, k in ((0.12, 0.35), (1.32, 0.8)):
        n = t - t0
        if n > 0:
            z += 0.013 * k * abs(math.sin(n * 13)) * math.exp(-7.0 * n)
            r += 1.3 * k * math.sin(n * 17) * math.exp(-7 * n)
    return z, r


SPIN = lambda z: 0.268 + z * math.tan(math.radians(17))  # где спинка на высоте z


def myagko(V, t, k=1.0):
    """Точки сумки в мире: едет назад, верх отстаёт и догоняет, у спинки сжимается."""
    s, sz = ryvok(t)
    z, r = tryaska(t)
    V = V.copy()
    h = np.clip(V[:, 2] / 0.27, 0, 1.6)
    lag = 0.030 * math.sin(math.pi * cl((t - GAZ) / 0.42)) if t > GAZ else 0.0
    V[:, 1] += UPOR * s - lag * h * 0.0 + 0.020 * sz * h**1.3 + 0.010 * s * h
    V[:, 0] += math.radians(r) * V[:, 2] * k
    V[:, 2] += z * (0.3 + 0.7 * np.clip(h, 0, 1)) * k + 0.006 * s
    d = V[:, 1] - (SPIN(V[:, 2]) - 0.012)
    m = d > -0.03
    V[m, 1] -= np.where(d[m] > 0, d[m] * 0.90, 0) + 0.0
    V[:, 2] += 0.010 * sz * np.clip(h, 0, 1) * np.exp(-(((V[:, 1] - 0.10) / 0.12) ** 2))
    return V


class Edet:
    def __init__(s, bagobs, P, verh):
        s.b = []
        for o in bagobs:
            n = len(o.data.vertices)
            v = np.empty(n * 3, "f")
            o.data.vertices.foreach_get("co", v)
            W = np.array(o.matrix_world)
            v = v.reshape(-1, 3).astype("f8") @ W[:3, :3].T + W[:3, 3]
            if o.data.users > 1:
                o.data = o.data.copy()
            o.matrix_world = Matrix.Identity(4)
            s.b.append((o, v))
        s.p = [(o, np.array(o.matrix_world), i) for i, o in P]
        s.v = verh
        s.c = {i: np.array(o.matrix_world)[:3, 3] for i, o in P}

    def __call__(s, t):
        for o, v in s.b:
            o.data.vertices.foreach_set("co", myagko(v, t).astype("f").ravel())
            o.data.update()
        q = {}
        for i, c in s.c.items():
            e = np.array([c, c + [0.02, 0, 0], c + [0, 0.02, 0], c + [0, 0, 0.02]])
            d = myagko(e, t, 1.35)
            q[i] = (c, d[0] - c)
        for o, M, i in s.p:
            c, d = q[i]
            R = np.eye(4)
            R[:3, 3] = d
            if i == s.v:
                R = pachka(t, c) @ R if t > SPOLZ[0] else R
            o.matrix_world = Matrix((R @ M).tolist())


SPOLZ = (0.60, 1.30)


def pachka(t, c):
    """Верхняя пачка скользит по куче к правому краю, переваливается через борт и ложится на сиденье."""
    u = cl((t - SPOLZ[0]) / (SPOLZ[1] - SPOLZ[0]))
    c = c + np.array([0, UPOR + 0.03, 0.006])
    a = np.zeros(3)
    k1 = cl(u / 0.45)
    a += np.array([0.105, -0.030, -0.012]) * (k1**1.8)
    k2 = cl((u - 0.45) / 0.55)
    z_ = c[2] + a[2]
    if k2 > 0:
        a += np.array([0.088 * k2, -0.095 * k2, -(z_ - 0.018) * k2**1.9])
    if u >= 1:
        n = t - SPOLZ[1]
        a[2] += 0.018 * abs(math.sin(n * 15)) * math.exp(-9 * n)
        a[0] += 0.016 * (1 - math.exp(-8 * n))
    ry = -8 * k1**2 + (8 + 0) * 0 + 58 * math.sin(math.pi * min(1, k2 * 1.0)) * (k2 < 1) + 0
    rz = -24 * k1 - 34 * k2
    C = T_(*c)
    return T_(*a) @ C @ R_("z", rz) @ R_("y", ry) @ np.linalg.inv(C)


def cam(t):
    s, sz = ryvok(t)
    k = io_(t, 0.0, DUR)
    dv = 0.030 * (cl((t - GAZ) / 0.22) - io_(t, GAZ + 0.3, GAZ + 1.2))  # камеру тоже вдавило
    E = mix((0.10, -0.97, 0.76), (0.03, -0.80, 0.735), k) + shake(t, 3, 0.0022) + np.array([0, dv, 0])
    a = mix((0.005, 0.02, 0.200), (0.030, 0.07, 0.200), k)
    n = t - GAZ - 0.34
    if n > 0:
        a = a + np.array([0, 0, 0.006 * math.exp(-8 * n) * math.sin(30 * n)])
    return E, a, 34 + 3 * k, float(np.linalg.norm(E - np.array([0.0, -0.13 + 0.10 * s, 0.17]))), 3.4, -2.0 + 2.0 * k


FON = [(-0.5, 0.75), (0.62, 1.62), (1.45, 2.6)]  # фонари проезжают мимо бокового окна


def sveta():
    k = area("fill", (0.75, -1.25, 1.00), (0, 0, 0.16), (0.9, 0.6), 13, "7f9dff")
    r = area("rim", (0.92, 0.42, 1.02), (0.0, 0.05, 0.22), (0.7, 0.18), 26, "86a8ff", spread=120)
    w = area("okno", (-0.98, -0.35, 0.95), (0.02, 0, 0.18), (1.2, 0.9), 7, "ffb27a")
    out = []
    for i, (a, b) in enumerate(FON):
        o = area("fon%d" % i, (-1.5, -0.5, 1.4), (0, 0, 0.2), (0.15, 1.0), 60, "ffa562", spread=110)

        def me(t, a=a, b=b):
            u = cl((t - a) / (b - a))
            return aim_m((-1.35, -1.6 + 2.6 * u, 1.35), (0.02, 0.0 + 0.1 * u, 0.2))

        def en(t, a=a, b=b):
            u = cl((t - a) / (b - a))
            return dict(energy=88 * io_(u, 0.0, 0.35) * (1 - io_(u, 0.7, 1.0)) + 0.01)

        out += [(o, me), (o.data, en)]
    return out


def scena13(spp, pct):
    start(pct=pct, spp=spp, exposure=0.10, world=("0a1226", 0.22))
    d = np.load(S + "/v28/bag7.npz")
    graf = leather("grafit", "262a35", "161922", "leather_red_02", 3.4, (0.30, 0.52), 1.0, 0.18, 0.24, wear="5a6072")
    kont = leather("kontr", "3a1016", "240a0e", "leather_red_02", 8, (0.30, 0.5), 0.5, 0.3)
    ryz = leather("ryzhaya", "a4562a", "7c3a18", "leather_red_03", 5.0, (0.36, 0.58), 1.3, 0.14, 0.24, wear="d08a54")
    thr = plain("nit", "a3322a", 0.7, sheen=0.3)
    thr2 = plain("nit2", "f0d9a8", 0.7, sheen=0.3)
    shelk = Mat("shelk", col="f6e6c2", rough=0.38, spec=0.5, sheen=0.35, aniso=0.6).m
    lining = Mat("lining", col="17100f", rough=0.9, sheen=0.4).m
    brass = metal("brass", "d8a24a", 0.24, 0.09)
    seat((graf, graf, thr, kont))
    M = T_(0.0, VY0, 0.004) @ R_("z", -6)
    out, _ = bag(d["bag"], (ryz, ryz, lining, thr2, brass, ryz), M)
    Q = up_(d["bag"], 7, 8)
    N_ = normals(Q)
    if np.mean(np.sum(N_[:, 100] * (Q[:, 100] - Q[:, 100].mean(0)), -1)) < 0:
        N_ = -N_
    out += vyshivka(Q, N_, shelk, shelk, M)
    P = money(d["pile"], paper_mats(), M, seed=5)
    ver = max({i for i, _ in P}, key=lambda i: d["pile"][i][2, 3] + 0.35 * d["pile"][i][0, 3])
    pod = ulica()
    e = Edet(out, P, ver)
    L = sveta()
    L.append((pod, lambda t: T_(0, 14.0 * t + (3.2 * max(0, t - GAZ) ** 2), 0)))
    return e, L


if __name__ == "__main__":
    a = args()
    e, L = scena13(int(os.environ.get("SPP", "24")), int(os.environ.get("PCT", "50")))
    c = camera(34)
    shot(c, cam, 0, DUR, blur=0.4, others=L)
    obsh.sc.cycles.use_animated_seed = True

    def kadr(f, p):
        obsh.sc.frame_set(f)
        e(f / FPS)
        obsh.sc.render.filepath = p
        bpy.ops.render.render(write_still=True)
        print("ГОТОВО", p, flush=True)

    if a[0] == "лист":
        for t in a[1].split(","):
            kadr(int(round(float(t) * FPS)), "%s_%s.png" % (a[2], t))
    else:
        n, r = (int(a[2]), int(a[3])) if len(a) > 3 else (1, 0)
        os.makedirs(a[1], exist_ok=True)
        for f in range(int(round(DUR * FPS))):
            p = os.path.join(a[1], "%04d.png" % f)
            if f % n == r and not (os.path.exists(p) and os.path.getsize(p) > 1000):
                kadr(f, p)

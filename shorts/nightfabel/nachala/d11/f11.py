"""Финал, кадр 11. «И ты бьёшь его так, будто это он вчера нажал на газ.»
Кулак сжимается, зал заливают фары, удар, диван принимает его вес, столик подскакивает: стакан падает, и виски со льдом ломает твоё отражение."""
from f08 import *
from f01 import _F, K, Heap
from p08 import _D
import copy, cv2, f05, f08, f01
from risunok import mixc
import skia

UDAR, DIV, STOL_, DUR = 0.86, 0.93, 1.74, 4.50  # удар; падение на диван; взгляд на стол
FAR0, FAR1 = 0.16, 0.74  # свет фар
KRU = 9  # номер красного кольца
VODA = np.array([0x14, 0x4a, 0xa8], "f4")  # кадр хранится как BGR: янтарь
G11 = np.array([-0.105, -0.135, 5.360])
kist10.POZY.setdefault("kulak", dict(index=(1, 58, 78, 40), middle=(0, 62, 80, 42), ring=(-1, 66, 82, 42), little=(-3, 68, 82, 42), thumb=(-6, 46, 6, 34, 30)))


def init():
    f05.init(), f08.init()
    if "пустой" in _F:
        return
    g = Geo()
    g.lathe([(0.0408, 0.0900), (0.0422, 0.0915), (0.0432, 0.0920), (0.0440, 0.0908), (0.0430, 0.0893), (0.0408, 0.0900)], STK2, None, 72, 60)
    g.lathe([(0, 0), (0.0392, 0), (0.0408, 0.003), (0.0410, 0.011), (0.0398, 0.014), (0, 0.014)], STK2, None, 72, 60)
    _F["пустой"] = g.done()


def fary(t):
    """Свет фар: врывается, держится миг и уходит вместе с ударом."""
    return io_(t, FAR0, FAR0 + 0.18) * (1 - io_(t, FAR1, UDAR + 0.10))


def svet11(t):
    k = fary(t)
    return [(mixc(a[0], b[0], k), mix(a[1], b[1], k)) for a, b in zip(SVET["kras"], (("fff0d0", 2.6), ("ff7a58", 1.2), ("ffd8c0", 0.9)))]


def lampy11(X, t):
    for p, (c, k), r in zip(((-0.62, -0.42, 5.95), (0.80, 0.05, 5.80), (0.15, -0.75, 5.60)), svet11(t), (0.42, 0.70, 0.46)):
        X.light(p, c, k, r)
    return X


def zal11(t, v, soft):
    H_ = Heap()
    T = f08.DUR + t
    K.zal(H_, T, v[0], 0.0, "узор")
    luchi = K.luchi(v, T, 0.0, 0.7, True)
    k = fary(t)

    def over(c):
        luchi(c)
        c.drawPaint(skia.Paint(Color=skia.Color(*bytes.fromhex(mixc("ff5a40", "ffd0a0", k)), 255), BlendMode=skia.BlendMode.kMultiply))
        c.drawPaint(skia.Paint(Color=skia.Color(*bytes.fromhex(mixc("5a0612", "7a4838", k)), 255), BlendMode=skia.BlendMode.kScreen, Alphaf=0.55))

    return Far((K._K["pl"], H_, v, ((0, 14, 2), 16.0)), soft=soft, dim=0.92, over=over)


# ------------------------------------------------------------ незнакомец
def tip(t):
    if t < UDAR:  # улыбка сползает, он подаётся назад
        u = io_(t, 0.22, 0.60)
        nk = np.array([0.035, 0.430 + 0.05 * u, 5.330 - 0.004 * u])
        P = dict(look=0.0, lookY=0.05, open=0.54 + 0.12 * u, mouth="line", by=-1.10, bi=-0.40 - 0.3 * u, bo=0.05, browUp=1.0)
        m = Obem("tip", nk, P, lean=14 - 9 * u, roll=1.2, yaw=0, nod=-7 + 2 * u, tilt=3, L=(-0.55, -0.40, 0.73))
        m.ruka(-1, np.array([SG[0] - 0.090, SG[1] + 0.080, ZT + 0.046]), [("стакан1", 1.0)], un(np.array([0.92, -0.26, -0.05])), un(np.array([0.10, 0.97, 0.20])), None, (-0.95, 0.35, -0.55))
        W = np.array([0.150, 0.212, 5.205]) + np.array([0.03, -0.05, 0.03]) * u
        m.ruka(1, W, [("relax", 0.45 * (1 - u)), ("open2", 0.55 + 0.45 * u)], un(vlerp((-0.95, 0.06, 0.24), (-0.45, -0.10, 0.88), u)), un(vlerp((0.02, -0.97, 0.22), (0.10, 0.95, 0.20), u)), None, (0.95, 0.10, -0.35))
        return m
    n = t - DIV
    a = 1 - exp(-max(n, 0) * 11)  # летит в спинку
    o = exp(-max(n - 0.20, 0) * 7) * sin(max(n - 0.20, 0) * 19) if n > 0.2 else 0.0  # спинка пружинит
    nk = vlerp((0.050, 0.560, 5.300), (0.065, 0.850, 5.165), a) + np.array([0, -0.035, 0.010]) * o
    P = dict(look=0.0, lookY=0.0, open=0.03, mouth="line", by=0.3, bi=0.5, bo=0.2)
    m = Obem("tip", nk, P, lean=mix(-6, -24, a), roll=mix(2, 7, a), yaw=mix(8, 26, a), nod=mix(-14, -26, a) + 5 * o, tilt=mix(4, 13, a), L=(-0.55, -0.40, 0.73))
    q = 0.55 + 0.45 * io_(n, 0.0, 0.14)
    F = m.lic(0, 14, 96)
    W = vlerp((0.330, 0.300, 5.120), F + np.array([0.075, -0.050, -0.105]), q)
    m.ruka(1, W, [("open2", 1 - 0.7 * q), ("press", 0.7 * q)], un(vlerp((-0.2, -0.5, 0.8), (-0.52, 0.10, 0.84), q)), un(vlerp((0.3, 0.8, 0.3), (0.16, -0.97, 0.16), q)), None, (0.80, -0.15, -0.60))
    m.ruka(-1, vlerp((-0.24, 0.36, 5.05), (-0.345, 0.690, 4.985), a), [("open2", 1.0)], un(vlerp((-0.4, -0.8, 0.3), (-0.55, -0.80, 0.12), a)), un(np.array([-0.05, 0.10, 0.99])), None, (-0.80, 0.30, -0.50))
    return m


# ------------------------------------------------------------ твой кулак
def kulak(t, E):
    zam = io_(t, 0.40, 0.70)
    k = cl((t - 0.72) / (UDAR - 0.72)) ** 1.6
    a = vlerp((0.215, -0.300, 5.215), (0.172, -0.262, 5.312), io_(t, 0.0, 0.30))  # поднялся в кадр
    b = np.array([0.245, -0.420, 5.265])  # замах
    c = np.array([0.055, 0.185, 5.405])  # в лицо
    W = vlerp(vlerp(a, b, zam), c, k)
    szh = io_(t, 0.10, 0.34)
    m = Obem("vadim", np.array([E[0] + 0.02, E[1] - 0.05, E[2] - 0.13]), dict(open=0.5), fwd=(0, 1, 0), lean=10)
    m.tolko = True
    fi = un(vlerp((-0.10, 0.80, 0.58), (-0.10, 0.98, 0.10), max(zam, k)))
    m.ruka(-1, W, [("relax", 1 - szh), ("kulak", szh)] if szh < 1 else [("kulak", 1.0)], fi, un(vlerp((0.35, -0.50, 0.80), (0.30, -0.06, 0.95), max(zam, k))), None, (0.75, -0.25, -0.60))
    return m


def kam11(t):
    if t < DIV:
        E0, A0, u0, r0 = f08.kam8(f08.DUR)
        s_ = io_(t, 0.0, 0.62)
        k = cl((t - 0.72) / (UDAR - 0.72)) ** 1.4
        E = np.asarray(E0) + np.array([0.004, 0.02, 0.0]) * s_ + np.array([0.0, 0.26, -0.01]) * k
        A = vlerp(A0, (0.045, 0.44, 5.345), s_)
        return E, A, mix(u0, 33.0, s_), 3.0 * s_ - 6.0 * k
    if t < STOL_:
        n = t - DIV
        d = exp(-n * 7)
        sh = np.array([0.020 * sin(n * 47), 0, 0.026 * sin(n * 39 + 1)]) * d
        q = io_(t, STOL_ - 0.16, STOL_)
        return np.array([0.110, -0.470 + 0.03 * n, 5.420]) + 0.4 * sh, vlerp((0.030, 0.70, 5.120), (-0.10, 0.10, 4.95), q) + sh, 41.0 - 2 * n, -7.0 * d + 2.0
    n = t - STOL_
    d = exp(-n * 8)
    sh = np.array([0.006 * sin(n * 52), 0.008 * sin(n * 41), 0]) * d
    return G11 + 0.3 * sh, G11 + np.array([0.0, 0.035, -0.46]) + sh, 32.0 - 1.4 * io_(n, 0.2, DUR - STOL_), 2.0 * d * sin(n * 30)


# ------------------------------------------------------------ виски на чёрном стекле
#      куда течёт                толщина  задержка
KAPLI = [((-0.093, -0.012), 0.026, 0.00), ((-0.104, -0.052), 0.030, 0.10), ((-0.086, -0.096), 0.032, 0.26), ((-0.128, -0.092), 0.027, 0.36), ((-0.150, -0.045), 0.022, 0.30), ((-0.108, -0.146), 0.030, 0.55), ((-0.060, -0.062), 0.020, 0.34), ((-0.070, -0.150), 0.021, 0.85), ((-0.146, -0.138), 0.022, 0.95), ((-0.116, -0.196), 0.022, 1.20), ((-0.050, -0.112), 0.016, 1.05), ((-0.168, -0.092), 0.014, 1.15)]
ROT = np.array([-0.090, 0.012])  # откуда льётся: край упавшего стакана


def ball(i, t):
    (x, y), r, z = KAPLI[i]
    n = t - (STOL_ + 0.20) - z
    a = 1 - exp(-max(n, 0) * 2.6)
    return vlerp(ROT, (x, y), a), r * (0.30 + 0.70 * a) * io_(n, -0.05, 0.25)


class Voda(f05.Zer):
    """Отражение и пролитый виски поверх него: жидкость гнёт и рвёт отражение, по краю блик."""

    def __init__(s, r, clip, a, t, **k):
        super().__init__(r, clip, a, **k)
        s.t = t

    def svoy(s, comp, mk, W_, H_, jit, sj, MT, FL_, k, full):
        g4 = go.go4
        cf = g4.clipmask(s.clip, 0, 0, W_, H_, k)
        im, mid = g4.one(s.r, W_, H_, jit, sj, MT, FL_, s.key, s.S, full, s.line, k, cm=cf, lut=np.zeros(len(go.MATS) + 1, "u1"))
        q = im[..., :3].astype("f4") * (mid > 0)[..., None]
        q = cv2.blur(q, (max(1, int(6 * k)), max(1, int(9 * k))))
        x, y = np.arange(W_) / W_ - 0.5, np.arange(H_)[:, None] / H_ - f05.LITSO
        q *= (1 - 0.72 * np.exp(-(((x + 0.005) / 0.185) ** 2 + ((y - 0.03) / 0.20) ** 2) ** 2))[..., None].astype("f4")
        q *= np.array([0.66, 0.74, 1.16], "f4")  # после моргания всё красное
        # точка стола под каждой точкой кадра
        w = cam(s.r[2])
        u_, v_ = np.meshgrid((np.arange(W_) + 0.5) / W_ * w.W - w.W / 2, w.H / 2 - (np.arange(H_) + 0.5) / H_ * w.H)
        d = np.stack([u_ / w.F, v_ / w.F, np.ones_like(u_)], -1) @ w.R
        l = (ZT - w.E[2]) / d[..., 2]
        px, py = w.E[0] + d[..., 0] * l, w.E[1] + d[..., 1] * l
        f = np.zeros_like(px)
        for i in range(len(KAPLI)):
            c, r = ball(i, s.t)
            if r > 1e-4:
                f += r * r / ((px - c[0]) ** 2 + (py - c[1]) ** 2 + 1e-7)
        f *= 1 + 0.05 * np.sin(px * 210 + 1) * np.sin(py * 170)
        m = np.clip((f - 1.0) / 0.10 + 0.5, 0, 1).astype("f4")
        h = np.clip((f - 1.0) / 1.3, 0, 1).astype("f4") ** 0.5  # толщина: у края круто, внутри ровно
        n = s.t - STOL_ - 0.2
        rb = np.hypot(px - ROT[0], py - ROT[1])
        vo = (0.30 * np.exp(-n * 0.9) + 0.10) * (np.sin(rb * 190 - s.t * 20) + 0.6 * np.sin(px * 230 + py * 90 + s.t * 11) + 0.5 * np.sin(py * 260 - px * 120 - s.t * 9)) if n > 0 else 0 * rb
        H3 = cv2.GaussianBlur((h + 0.10 * vo * m).astype("f4"), (0, 0), 3.2 * k)
        gx, gy = cv2.Sobel(H3, cv2.CV_32F, 1, 0, ksize=3) / (8 * k), cv2.Sobel(H3, cv2.CV_32F, 0, 1, ksize=3) / (8 * k)
        X_, Y_ = np.meshgrid(np.arange(W_, dtype="f4"), np.arange(H_, dtype="f4"))
        q2 = cv2.remap(q, (X_ + gx * 2300 * k * m).astype("f4"), (Y_ + gy * 2300 * k * m).astype("f4"), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
        al = (cf / 255.0 * s.a)[..., None].astype("f4")
        b = comp[..., :3].astype("f4")
        suho = 255 - (255 - b) * (1 - q * al / 255)
        m3 = m[..., None]
        dno = b * 0.55 + VODA * (0.42 + 0.40 * h[..., None])
        mokro_ = 255 - (255 - dno) * (1 - q2 * al * np.array([0.50, 0.74, 1.0], "f4") / 255)
        st = np.clip(-(gx * 0.55 + gy * 0.83) * 17, 0, 1) ** 2.2  # свет сверху слева
        t2 = np.clip((gx * 0.55 + gy * 0.83) * 20, 0, 1)
        mokro_ = mokro_ * (1 - 0.45 * t2[..., None]) + np.array([150, 210, 255], "f4") * (0.72 * st)[..., None]
        ten = cv2.GaussianBlur(m, (0, 0), 7 * k)
        suho = suho * (1 - 0.35 * np.roll(ten, int(5 * k), 0) * (1 - m))[..., None]
        r_ = suho * (1 - m3) + mokro_ * m3
        w_ = cf > 0 if mk is None else (cf > 0) & (mk >= 2)
        comp[w_, :3] = np.clip(r_[w_], 0, 255).astype("u1")


def stakan_pad(t):
    """Стакан: подскочил, съехал к тебе, упал и чуть качнулся."""
    n = t - STOL_
    f = in_(n, 0.02, 0.24, 1.8)
    if n > 0.24:
        f = 1 - 0.10 * abs(sin((n - 0.24) * 16)) * exp(-(n - 0.24) * 7)
    k = 6.0 * exp(-max(n - 0.3, 0) * 2.2) * sin(max(n - 0.3, 0) * 6.5)
    s_ = io_(n, 0.0, 0.26)
    return T_(SG[0] - 0.016 * s_, SG[1] - 0.034 * s_, ZT + 0.0005 + 0.012 * sin(pi * cl(n / 0.2))) @ R_("z", -16 + k) @ T_(0, -0.0408, 0) @ R_("x", 87.5 * f) @ T_(0, 0.0408, 0)


LED11 = ((1, 0.55, 30, 0.10), (3, 0.90, 75, -0.4), (5, 1.0, 10, 0.5))  # какой каплей несёт кубик


def led11(X, t):
    for i, a, z0, w in LED11:
        c, r = ball(i, t)
        n = t - STOL_ - 0.2 - KAPLI[i][2]
        if n < -0.12:
            continue
        p = vlerp(ROT + [0.004, 0.03], c, a * (1 - exp(-max(n + 0.12, 0) * 2.4)) / max(a, 1e-3))
        X.add(_F["лёд"], T_(p[0], p[1], ZT + 0.0145) @ R_("z", z0 + 160 * w * (1 - exp(-max(n, 0) * 1.6))))


# ------------------------------------------------------------ кадры
def kray_(v):
    w = cam(v)
    ob = []
    for a_ in np.linspace(0, 2 * pi, 90, endpoint=False):
        d = w.R @ (np.array([ST[0] + (RT - 0.007) * cos(a_), ST[1] + (RT - 0.007) * sin(a_), ZT]) - w.E)
        z_ = max(d[2], 0.05)
        ob.append((w.W / 2 + w.F * d[0] / z_, w.H / 2 - w.F * d[1] / z_))
    return w, ob


def s11(t):
    """Кулак, фары, удар, диван."""
    init()
    v = kam11(t)
    key = ("ф11", t)
    m = odin(key, lambda: tip(t))
    pl = Ob.holst(_D["пл"])
    pl.L = np.array([-0.55, -0.40, 0.73])
    Ob.holst_kadr(key, m)
    Zh.vkl((Ob.MAT["tip"]["kozha"],), Zh.pyatna(m)[:6], (Ob.MAT["tip"]["kist"], Ob.MAT["maks"]["kist"]))
    X, A, Z = Kucha(), Kucha(), Kucha()
    X.add(_F["стол"]).add(_F["зал"]).add(_F["ноги"], T_(0.03, -0.05, 0))
    dr = 0.016 * abs(sin(max(t - DIV - 0.12, 0) * 14)) * exp(-max(t - DIV - 0.12, 0) * 5) if t > DIV + 0.12 else 0.0  # колено поддало столик
    for Q in (X, A, Z):
        stakan(Q, (*SG, ZT + dr), t, 10, dr=400 * dr), stakan(Q, (-0.055, -0.235, ZT + 0.6 * dr), t, 70, dr=300 * dr)
    m.v_scenu(X), m.v_scenu(Z), Z.add(_F["зал"])
    persten(X, m)
    G_s = Kucha()
    G_s.add(_F["стенка"], T_(*SG, ZT + dr) @ R_("z", 8)).add(_F["стенка"], T_(-0.055, -0.235, ZT + 0.6 * dr))
    if t < UDAR:
        for V_, N_, u_, T__, G_ in m.detali()[-3 * len(m.arms) :][:3]:
            A.add(dict(V=V_, N=N_, U=u_, T=T__, G=G_))
    for Q in (X, A, G_s, Z):
        lampy11(Q, t)
    Z = zerkalo(Z)
    w, ob = kray_(v)
    kino.look(vin=0.32 - 0.2 * fary(t), con=0.18, sat=1.08, bloom=0.16 + 0.12 * fary(t))
    c_ = ((0, 0.2, 5.0), 1.25)
    L = [zal11(t, v, 7.0), Near((pl, X, v, c_), line=0.006, key=431), Stol((pl, Z, v, ((0, 0.1, 4.8), 1.25)), ob, 0.55, line=0, key=432), Near((pl, A, v, c_), line=0.006, key=433), go.In((pl, G_s, v, c_), [(0, 0), (w.W, 0), (w.W, w.H), (0, w.H)], 0.26, line=0, key=434)]
    if t < DIV:
        B_ = Kucha()
        odin(("кул", t), lambda: kulak(t, v[0])).v_scenu(B_)
        B_.light(np.asarray(v[0]) + [-0.35, 0.25, 0.10], mixc("ff6a50", "ffe8c8", fary(t)), 0.55, 0.9 + 0.5 * fary(t)), B_.light(np.asarray(v[0]) + [0.45, 0.2, 0.25], "ff5a48", 0.55, 0.6)
        L.append(Near((pl, B_, v, c_), line=0.006, key=436))
    return L


def s11b(t):
    """Стол сверху: стакан упал, виски идёт по твоему отражению."""
    init()
    v = kam11(t)
    pl = _D["пл"]
    hol = Ob.holst(_D["пл2"] if "пл2" in _D else _D.setdefault("пл2", copy.copy(_D["пл"])))
    X, G_s, Y = Kucha(), Kucha(), Kucha()
    X.add(_F["стол"])
    M = stakan_pad(t)
    mt = f05.ty(Y, t, G11, 0.0, dict(open=0.50, lookY=-0.05, bi=0.1, bo=0.0))
    f05.potolok_neon(Y, t, G11, (1, 8))
    C0 = np.array([G11[0], G11[1] + f05.DY, 2 * ZT - G11[2]])
    Y.light(C0 + [-0.42, 0.10, 0.02], "ff5040", 0.70, 1.15), Y.light(C0 + [0.42, 0.04, 0.04], "ff8a5c", 0.72, 0.85), Y.light(C0 + [0.04, -0.30, 0.34], "ffb8b0", 0.46, 0.45)
    hol.L = np.array([-0.45, 0.30, 0.55])
    Ob.holst_kadr(("ты11", t), mt)
    A = Kucha()
    A.add(_F["пустой"], M), led11(A, t)
    G_s.add(_F["стенка"], M)
    for Q in (X, A, G_s):
        lampy11(Q, t)
        Q.light((-0.30, 0.10, 5.30), "ffd0b0", 0.6, 1.2)
    w, ob = kray_(v)
    kino.look(vin=0.32, con=0.18, sat=1.08, bloom=0.16)
    c_ = ((0, 0.1, 5.0), 1.15)
    return [Near((pl, X, v, c_), line=0.006, key=441), Voda((hol, Y, v, (tuple(C0), 0.9)), ob, 0.80, t, line=0, key=445), Near((pl, A, v, c_), line=0.006, key=443), go.In((pl, G_s, v, c_), [(0, 0), (w.W, 0), (w.W, w.H), (0, w.H)], 0.30, line=0, key=444)]


s11.build = s11b.build = init
SHOTS = [(s11, 0.0, None), (s11b, STOL_, None)]
TITLES = []


def top(c, t):
    k = fary(t)
    if k > 0:  # фары слева
        for x, y in ((-60, 760), (150, 800)):
            c.drawCircle(x, y, 1000, skia.Paint(AntiAlias=True, Shader=skia.GradientShader.MakeRadial((x, y), 1000, [C("fffaf0", 0.95 * k), C("ffecc4", 0.34 * k), C("ffc890", 0.10 * k), C("ffb880", 0.0)], [0, 0.17, 0.5, 1]), BlendMode=skia.BlendMode.kScreen))
    b = gorb(t, UDAR - 0.05, UDAR + 0.10)
    if b > 0:
        c.drawPaint(pt("fff4e4", 0.92 * b))

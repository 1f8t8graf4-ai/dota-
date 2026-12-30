"""Финал, сцены 4–5 на вещах: лиц целиком нет, говорят губы, руки и пропуск.
стакан и синий рукав едут к тебе, «Я потерял» → снимок, кончик маркера вычёркивает друга → «УВОЛЕН» → снимок с Юлей рвётся пополам →
«Я всё потерял»: твоя рука с часами поднимает пропуск → «Я что, это вслух сказал?» твои губы и пропуск «ТЫ» → «Это я сказал» губы Вадима."""
from u03 import *
import u03, u02, u01, lyudi12, lyudi13, p05, zhizn12 as ZH, chasy12 as CH12
from u01 import _U, _D, _F
from u03 import _W

T5, T6, DUR = 6.42, 8.06, 9.50
SLOVA[:] = [*SLOVA, ("Это", 8.24, 8.42), ("я", 8.46, 8.62), ("сказал", 8.68, 9.06)]
TVOI = [("Я", 6.60, 6.70), ("что", 6.74, 6.94), ("это", 7.02, 7.18), ("вслух", 7.22, 7.52), ("сказал", 7.56, 7.94)]
kist10.POZY["карточка"] = dict(index=(2, 10, 8, 4), middle=(0, 11, 9, 5), ring=(-2, 9, 8, 4), little=(-5, 8, 7, 4), thumb=(-6, 46, 8, 8, 6))
Ob.MAT["maks"] = Ob.MAT["ty"]
_K = _U


def rot_slov(t, slova):
    """Рот по словам: как u02.rot_, но слова любые."""
    o = f = 0.0
    for w, a, b in slova:
        if not a - 0.08 < t < b + 0.10:
            continue
        w = w.lower()
        n = len(w)
        for i, ch in enumerate(w):
            c = a + (b - a) * (i + 0.5) / n
            if ch in GL:
                k = exp(-(((t - c) / 0.062) ** 2))
                o = max(o, GL[ch][0] * k)
                f += GL[ch][1] * k
        for i, ch in enumerate(w):
            if ch in GUB:
                o *= 1 - 0.92 * exp(-(((t - a - (b - a) * (i + 0.5) / n) / 0.030) ** 2))
    return o, cl(f, -1, 1)


# ------------------------------------------------------------ стакан едет по столу
ED0, ED1, DY0, DY1 = 0.42, 1.18, 0.105, -0.165  # когда едет и откуда куда


def _put():
    """Путь стакана и качка напитка: поверхность — маятник, который толкает разгон и торможение."""
    if "путь" not in _K:
        n = 240
        t = np.arange(int(DUR * n) + 2) / n
        y = DY0 + (DY1 - DY0) * np.array([io_(q, ED0, ED1) for q in t])
        a = np.gradient(np.gradient(y, 1 / n), 1 / n)
        th, w = np.zeros(len(t)), 0.0
        for i in range(1, len(t)):
            w += (-(13.5**2) * (th[i - 1] + a[i - 1] / 9.8) - 2 * 0.13 * 13.5 * w) / n
            th[i] = th[i - 1] + w / n
        _K["путь"] = t, y, np.clip(th, -0.34, 0.34)
    return _K["путь"]


def kacha4(t):
    T_t, y, _ = _put()
    return T_(SG[0], SG[1] + float(np.interp(t, T_t, y)), ZT + 0.0006)


def naklon4(t):
    T_t, _, th = _put()
    return np.array([0.02 * sin(2.1 * t), float(np.interp(t, T_t, th))])


u01.ogib = lambda t: 0.0  # по кругу он больше не катает


def vadim4(t, na=1.0, nod=0.0, dz=0.0):
    """Вадим в наклоне: правая ведёт стакан, левая скользит рядом по столу."""
    o, f = rot_slov(t, SLOVA)
    if t < RECH - 0.1:
        o = 0.0
    nk = np.array([0.050 + 0.030 * na, 0.600 - 0.235 * na, 5.352 - 0.032 * na + 0.0030 * sin(2.3 * t) + dz])
    mrg = gorb(t, 8.70, 8.84)
    P = dict(look=0.20, lookY=0.06, open=0.45 * (1 - 0.94 * min(1, mrg)), mouth="spok", talk=1.20 * o, bi=0.02, bo=0.02, by=-0.03, tag=0)
    m = Obem("vadim", nk, P, lean=-4 + 28 * na, roll=0.4, yaw=5 + 3 * na, nod=3.0 - 19.0 * na + 1.6 * o + nod, tilt=0.8 * sin(1.1 * t), L=(-0.45, -0.62, 0.64))
    fk, b, W = hvat()
    D = kacha4(t) @ T_(-SG[0], -SG[1], -ZT)
    fk, b, W = D[:3, :3] @ fk, D[:3, :3] @ b, (D @ np.r_[W, 1])[:3]
    m.ruka(-1, W, [("стакан2", 1.0)], fk, b, None, (-0.42, 0.95 - 0.35 * na, -0.55))
    W1 = (0.165 + 0.02 * na, 0.225 - 0.190 * io_(t, 0.36, 1.24), ZT + 0.037)
    ku, lk = un(np.array([-0.90, -0.42, -0.05])), (0.95, -0.05, -0.60)
    for i in range(2):
        a = m._ruka(1, W1, [("lezh", 1.0)], ku, un(np.array([0.0, -0.05, 1.0])), ZT, lk, 0.95, (0.0595, 0.0530, 0.0430))
        ku = un(0.90 * un((a["W"] - a["E"]) * [1, 1, 0.0]) + 0.10 * np.array([-0.90, -0.42, 0.0]) + [0, 0, -0.06])
    m.ruka(1, W1, [("lezh", 1.0)], ku, un(np.array([0.0, -0.05, 1.0])), ZT, lk)
    return m


def chasy_na(m, i, ug=60):
    """Часы на запястье руки i: ось браслета вдоль предплечья."""
    a = m.arms[i]
    d = un(a["W"] - a["E"])
    z = un(a["R"][:, 2] - d * (a["R"][:, 2] @ d))
    M = np.eye(4)
    M[:3, 1], M[:3, 2], M[:3, 0] = d, z, np.cross(d, z)
    M[:3, 3] = a["W"] - d * 0.012
    return M @ R_("y", ug) @ S_(1.12)


# ------------------------------------------------------------ клуб и стол вокруг
def mesto(t, v, m, zad=None, vesh=(), stak=True, soft=9.0, ray=1.0, na=1.0, zerk=True, L_=(-0.45, -0.62, 0.64)):
    """Клуб, стол и один человек с рисунком лица (m). vesh — [(вещь, матрица)] тем же светом."""
    pl = Ob.holst(_D["пл"])
    pl.L = np.array(L_)
    Ob.holst_kadr(("у4", m.who, math.floor(t * 30 + 1e-6)), m)
    ko = Ob.MAT[m.who]
    Zh.vkl((ko["kozha"],), [(*q[:4], 0.10 * q[4]) for q in Zh.pyatna(m)[:6]], (Ob.MAT["vadim"]["kist"], Ob.MAT["ty"]["kist"], Ob.MAT["yulya"]["kist"]))
    lam = T_(LP[0], LP[1], ZT)
    X = Kucha()
    X.add(_U["стол"]).add(_U["лампа"], lam)
    if zad is None:
        X.add(_F["зал"])
    m.v_scenu(X), lampy4(X, m.who)
    for V_, M_ in vesh:
        X.add(V_, M_)
    w = cam(v)
    ob = [tuple(q) for q in krug(w, T_(ST[0], ST[1], ZT), RT - 0.008, 0.0, 120)[0]]
    kino.look(vin=0.30, con=0.16, sat=1.06, bloom=0.14)
    c_ = ((0.1, 0.0, 5.1), 1.25)
    H_ = Heap()
    vz = v if zad is None else zad
    K2.zal(H_, t, vz[0])
    L = [Far((K2._R["pl"], H_, vz, ((0, 14, 2), 16.0)), soft=soft, dim=0.82, over=(lambda f: lambda c: f(c))(K2.luchi(vz, t))), Near((pl, X, v, c_), line=0.006, key=151)]
    if zerk:
        Z = Kucha()
        m.v_scenu(Z), lampy4(Z, m.who)
        Z.add(_U["лампа"], lam)
        if zad is None:
            Z.add(_F["зал"])
        A = Kucha()
        for V_, N_, u_, T__, G_ in m.detali()[-3 * len(m.arms) :]:
            A.add(dict(V=V_, N=N_, U=u_, T=T__, G=G_))
        A.add(_U["лампа"], lam)
        for V_, M_ in vesh:
            A.add(V_, M_)
        lampy4(A, m.who)
        L.append(StolR((pl, zerkalo(Z), v, ((0, 0.2, 4.8), 1.15)), ob, 0.34, (pl, A, v, c_), line=0, key=152))
        L.append(lambda c: c.drawRect(skia.Rect.MakeXYWH(0, 1180, 1080, 740), pt(sh=lin(0, 1180, 0, 1700, [C("35141a", 0.0), C("35141a", 0.92)]))))  # к низу кадра отражение тает
    if zad is None:  # соседи за спиной Вадима не в фокусе, вещи на столе и стакан Макса
        S_l = ZH.sosedi(Kucha(), t)
        L.insert(1, Bliz((ZH.init()["пл"], S_l, v, ((0, 2.8, 5.1), 2.0)), 5.0, line=0.004, key=155))
        W_ = ZH.veshi_stola(Kucha(), t)
        lampy4(W_, m.who)
        L.append(Near((ZH.init()["пл"], W_, v, c_), line=0.004, key=156))
        L.append(Stakan(v, T_(*ZH.STAKAN2, ZT + 0.0030), t, (pl, Kucha().add(ZH.init()["огонь"], T_(0, 0, -50)), v, c_), np.zeros(2), line=0, key=157))
    if stak:
        M = kacha4(t)
        L.append(Stakan(v, M, t, (pl, pered(m, M[:3, 3], w.E), v, c_), naklon4(t), line=0, key=153))
    return L, pl, c_


def lampy4(X, who):
    """Свет стола: спереди мягкий тёплый, красный сзади; синего на коже почти нет."""
    X.light((LP[0], LP[1], ZT + 0.16), "ffb070", 0.95, 0.55)
    if who == "vadim":
        X.light((0.95, 0.30, 5.75), "ff6a58", 1.5, 0.24), X.light((-0.80, 0.70, 5.80), "8ca4ff", 1.3, 0.40), X.light((0.05, -0.95, 5.60), "ffe2c8", 1.7, 0.62)
    else:
        X.light((-0.35, -1.20, 5.75), "ff6a58", 1.4, 0.40), X.light((1.05, -0.95, 5.75), "8ca4ff", 1.3, 0.45), X.light((0.05, 0.40, 5.55), "ffe2c8", 1.8, 0.62)
    return X


tq_ = lambda t: math.floor(t * 30 + 1e-6) / 30


def plecho(m, pl, v, c_, soft, key, who):
    """Плечо второго у самой камеры, не в фокусе."""
    Y = lampy4(Kucha(), who)
    for V_, N_, u_, T__, G_ in m:
        Y.add(dict(V=V_, N=N_, U=u_, T=T__, G=G_))
    return Bliz((pl, Y, v, c_), soft, line=0.006, key=key)


def init4():
    if "готово4" in _U:
        return
    init3()
    CH12.chasy()
    tx = Tex(2048, 2048)
    tx.add("пара", 20, 24, foto_para, 80)
    p = copy.copy(_W["вещи"])
    p.TX = tx.done()
    go.r5.mips(p.TX)
    _W["пара"], _U["пара"] = p, tx
    _U["готово4"] = 1


# ------------------------------------------------------------ «Девушку»: снимок рвётся между вами
PP, UP = np.array([0.236, -0.288]), 8.0  # куда лёг второй снимок
LEG, RV0, RV1 = T3 + 0.07, 4.42, 4.66  # лёг; надрыв пошёл; половины разошлись


def foto_para(c):
    """Снимок 20 × 24: ты под наклейкой и Юля, головами друг к другу."""
    r = D11.polya(c, 20, 24)
    im = skia.Image.open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "foto_para.jpg"))
    c.save(), c.clipRect(r)
    c.drawImageRect(im, r, skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear), skia.Paint(AntiAlias=True))
    c.restore()
    c.save(), c.translate(5.30, 5.15), c.rotate(-5)
    c.drawRect(skia.Rect.MakeXYWH(-2.75, -2.6, 5.7, 5.6), pt("000820", 0.35, blur=0.30))
    c.drawRect(skia.Rect.MakeXYWH(-2.85, -2.75, 5.7, 5.5), pt(sh=lin(0, -2.75, 0, 2.75, ["ffe45c", "ffd02c"])))
    c.drawRect(skia.Rect.MakeXYWH(-2.85, -2.75, 5.7, 0.8), pt("e8b824", 0.55))
    lab(c, "ТЫ", 0, 0.45, 2.75, BLACK(), pt("1c2040"))
    c.restore()
    c.save(), c.clipRect(r), c.drawRect(r, pt(sh=lin(0, 0, 20, 20, [C("ffffff", 0.18), C("ffffff", 0.0), C("ffffff", 0.0)], [0, 0.30, 1]))), c.restore()
    s_ = 2.6 * min(1, 11.5 / lwid("люблю тебя", 2.6, D11.HAND()))
    lab(c, "люблю тебя", 8.6, 21.95, s_, D11.HAND(), pt("2c3c78"))
    b = skia.PathBuilder()
    b.moveTo(16.4, 23.0), b.cubicTo(14.2, 21.4, 14.9, 20.1, 15.7, 20.2), b.cubicTo(16.2, 20.25, 16.4, 20.7, 16.4, 20.95)
    b.cubicTo(16.4, 20.7, 16.6, 20.25, 17.1, 20.2), b.cubicTo(17.9, 20.1, 18.6, 21.4, 16.4, 23.0)
    c.drawPath(b.detach(), pt("e0243c"))


def nadryv(u):
    """Где рвётся: x в сантиметрах снимка по высоте u (0 — верх, 1 — низ)."""
    return 8.95 + 0.9 * u + 0.34 * np.sin(5.1 * u + 0.6) + 0.20 * np.sin(17 * u + 1.1) + 0.10 * np.sin(41 * u) + 0.05 * np.sin(97 * u + 2.0)


def polovina(sd, zagib=0.0):
    """Половина снимка: sd=-1 — ты, +1 — Юля; по краю белая волокнистая кромка. zagib — насколько отогнут край у разрыва."""
    n, m_ = 110, 9
    u = np.linspace(0, 1, n)
    g = Geo()

    def list_(x0, x1, z, mat, uv):
        f = np.linspace(0, 1, m_)
        x = x0[:, None] * (1 - f) + x1[:, None] * f
        y = np.repeat(24 * u[:, None], m_, 1)
        d = np.clip(1 - np.abs(x - nadryv(u)[:, None]) / 7.0, 0, 1)  # 1 у разрыва
        up = zagib * d**2
        V = np.stack([(x / 20 - 0.5) * FW, (0.5 - y / 24) * FH, z + up], -1).reshape(-1, 3)
        nx = -(2 * zagib * d / (7.0 / 20 * FW)) * (np.sign(nadryv(u)[:, None] - x))
        N_ = np.stack([nx, 0 * nx, 0 * nx + 1], -1).reshape(-1, 3)
        N_ /= np.linalg.norm(N_, axis=1, keepdims=True)
        i, j = np.meshgrid(np.arange(n - 1), np.arange(m_ - 1), indexing="ij")
        a = (i * m_ + j).ravel()
        T = np.concatenate([np.stack([a, a + m_, a + m_ + 1], 1), np.stack([a, a + m_ + 1, a + 1], 1)])
        U = np.asarray(_U["пара"].uv("пара", *zip(x.ravel().tolist(), y.ravel().tolist()))) if uv else None
        g.add(V, T, mat, N_, U)

    e = nadryv(u)
    kr = 0.30 + 0.14 * np.sin(23 * u + sd) + 0.09 * np.sin(61 * u + 2 * sd)  # белая кромка, сантиметры
    kray = np.full(n, 0.0 if sd < 0 else 20.0)
    list_(*((kray, e + kr) if sd < 0 else (e - kr, kray)), 0.0006, BUMK, False)
    list_(*((kray, e) if sd < 0 else (e, kray)), 0.0016, BUM, True)
    return g.done()


def para_M(t):
    """Матрицы двух половин: снимок лёг, надорвался сверху вниз, Юля уехала, ты остался."""
    M = polozhit(t, T3 - 0.09, LEG, PP, UP, h0=0.16, kr=50)
    r = cl((t - RV0) / (RV1 - RV0))
    r = 0.55 * io_(r, 0, 0.45) + 0.45 * io_(r, 0.45, 1)  # рвётся в два рывка
    q = cl((t - RV1) / 0.40) ** 2.1
    b = np.array([(nadryv(np.array([1.0]))[0] / 20 - 0.5) * FW, -FH / 2, 0])  # низ разрыва — вокруг него раскрываются
    o = lambda ug: T_(*b) @ R_("z", ug) @ T_(*-b)
    s_ = io_(t, RV1 - 0.02, RV1 + 0.16)
    A = M @ T_(-0.010 * s_, 0, 0) @ o(7.0 * r - 1.5 * s_)
    B = M @ T_(0.012 * s_ + 0.30 * q, 0.035 * q, 0.010 * r * (1 - q) + 0.035 * sin(pi * q)) @ o(-9.0 * r - 34 * q)
    return A, B, r


def s4r(t):
    """«Девушку»: второй снимок шлёпается рядом с пропуском, рвётся между вами, её половина уезжает."""
    init4()
    k = cl((t - T3) / (T4 - T3))
    sh = shake(t, [(LEG, 0.0035, 8.0), (RV0 + 0.02, 0.0030, 9.0), (RV0 + 0.11, 0.0040, 8.0)])
    E = np.array([PP[0] - 0.030 + 0.020 * k, -0.735 + 0.030 * k, ZT + 0.470 - 0.045 * k]) + 0.5 * sh
    v = (E, np.array([PP[0] - 0.004, PP[1] - 0.034, ZT]) + sh, 22.6 - 1.0 * k, 2.5 - 2.0 * k)
    X = Kucha()
    X.add(_U["фото"], polozhit(9.0, 0.0, 1.0, PF, UF))
    Mc = polozhit(9.0, 0.0, 1.0, PC, UC) @ T_(0, 0, 0.0030)
    Y = Kucha()
    Y.add(_U["карта", 1], Mc)
    A, B, r = para_M(t)
    Q = Kucha()
    Q.add(polovina(-1, 0.010 * r), A).add(polovina(1, 0.014 * r), B)
    lampy(Q), Q.light((PP[0] - 0.15, PP[1] - 0.18, ZT + 0.35), "fff0e0", 0.55, 0.55)
    MF_ = polozhit(9.0, 0.0, 1.0, PF, UF)
    L = zastolie(t, v, spinu=False)
    c1, c2 = T_(-0.0375, 0, 0), T_(0.0375, 0, 0)
    L += [Myagko(L[1], -100, 900, 9.0), ten(v, MF_, FW, FH), veshi(v, X, 171), cherta(v, shtrihi(MF_), 9.0), ten(v, Mc, CW, CH, 0.62), veshi(v, Y, 172)]
    L += [ten(v, A @ c1, FW / 2, FH, 0.55), ten(v, B @ c2, FW / 2, FH, 0.55), Near((_W["пара"], Q, v, ((PP[0], PP[1], ZT + 0.05), 0.40)), line=0.0022, key=173)]
    return L


def k1(t):
    """«А он наклоняется к тебе: Я потерял»: стакан и рукава едут на нас, сверху в кадр входят подбородок и губы."""
    init4()
    tq = tq_(t)
    na = -0.34 + 1.34 * io_(tq, 0.30, 1.22)  # сначала откинулся на диван, потом подаётся к тебе через стол
    m = odin(("у4в", tq), lambda: vadim4(tq, na))
    k, q = io_(t, 0.20, 1.50), io_(t, 1.3, T1 + 0.3)
    v = (np.array([0.070, -1.420 + 0.110 * io_(t, 0.30, 1.40) + 0.030 * q, 5.300]), np.array([0.030, 0.200, 5.027]), 24.6 - 0.5 * q, 0.6 - 0.6 * k)  # камера почти стоит: наклон видно по нему
    s_, ZH.STAKAN2 = ZH.STAKAN2, (-0.040, -0.765)  # твой стакан у самого края кадра, ниже титра
    try:
        return mesto(tq, v, m)[0]
    finally:
        ZH.STAKAN2 = s_


# ------------------------------------------------------------ маркер только кончиком
def marker4(t, S):
    """Корпус уходит за левый край: в кадре кончик, наклейка справа всё время открыта."""
    a0, a1, b0, b1 = *KRS[0], *KRS[1]
    up = np.array([0, 0, 1.0])
    vb = np.array([-0.17, 0.03, 0.06])
    if t < a0:
        p = S[0][0] + (1 - io_(t, a0 - 0.20, a0)) * vb
    elif t < a1:
        p = S[0][int(39 * (t - a0) / (a1 - a0))]
    elif t < b0:
        f = (t - a1) / (b0 - a1)
        p = S[0][-1] * (1 - f) + S[1][0] * f + up * 0.030 * sin(pi * f)
    elif t < b1:
        p = S[1][int(39 * (t - b0) / (b1 - b0))]
    else:
        p = S[1][-1] + io_(t, b1, b1 + 0.20) * vb
    d = un(np.array([-0.86, 0.10, 0.50]))
    M = np.eye(4)
    x = un(np.cross([0, 1.0, 0], d))
    M[:3, 0], M[:3, 1], M[:3, 2], M[:3, 3] = x, np.cross(d, x), d, p
    return M @ np.diag([0.0245, 0.0245, 0.034, 1.0])


u03.marker = marker4
u03.vadim, u03.kacha, u03.naklon = (lambda t: vadim4(t)), kacha4, naklon4  # за снимком и пропуском тот же стакан на том же месте


# ------------------------------------------------------------ твоя рука и пропуск
NAK, ZAZ = 0.30, 0.0105
PX, PY, WX, WY, WZ = -2.5, 17.0, 0.012, 0.006, 0.030  # где пропуск на груди и запястье у его угла
kist10.POZY["прижал"] = dict(index=(3, 5, 9, 5), middle=(0, 6, 10, 6), ring=(-2, 8, 12, 7), little=(-6, 11, 15, 8), thumb=(-6, 6, 2, 6, 6))


def protknul(a, K_):
    """Сколько точек кисти прошло сквозь пропуск: пальцы должны быть за ним, большой перед ним. → (точек, глубина мм)"""
    P = (np.c_[a["V"], np.ones(len(a["V"]))] @ np.linalg.inv(K_).T)[:, :3]
    vn = (np.abs(P[:, 0]) < CW / 2) & (np.abs(P[:, 1]) < CH / 2)
    J = a["J"][:, :3]
    d = lambda i: np.min([np.linalg.norm(a["V"] - (J[3 * i + j] * (1 - u) + (J[3 * i + j + 1] if j < 2 else J[3 * i + 2] + (J[3 * i + 2] - J[3 * i + 1])) * u), axis=1) for j in range(3) for u in (0, 0.5, 1)], 0)
    bol = d(0) < np.min([d(i) for i in range(1, 5)], 0)
    pl, bz = vn & ~bol & (P[:, 2] > -0.0026), vn & bol & (P[:, 2] < 0.0)
    return int(pl.sum()), float(1000 * max([0, *(P[pl, 2] + 0.0026)])), int(bz.sum()), float(1000 * max([0, *(-P[bz, 2])]))


def karta_v_ruke(m, C_, nz, vv, sd, dv, pole, ug=0.0, poza="карточка"):
    """Ставит кисть sd так, чтобы пропуск был зажат между большим и пальцами. C_ — середина пропуска, nz — куда он лицом, vv — его верх. dv — где держит, в осях пропуска."""
    nz = un(np.asarray(nz, "f8"))
    vv = un(np.asarray(vv, "f8") - nz * (np.asarray(vv) @ nz))
    xx = np.cross(vv, nz)
    K_ = np.eye(4)
    K_[:3, 0], K_[:3, 1], K_[:3, 2], K_[:3, 3] = xx, vv, nz, C_
    c, s = math.cos(math.radians(ug)), math.sin(math.radians(ug))
    f = un(xx * c + vv * s - nz * NAK)  # пальцы за пропуском
    b = un(-nz - f * (-nz @ f))
    W = np.array(C_, "f8")
    for _ in range(3):
        a = m._ruka(sd, W, [(poza, 1.0)], f, b, None, pole, 0.95, (0.0595, 0.0530, 0.0430))
        J = a["J"][:, :3]
        kon = lambda i: J[3 * i + 2] + un(J[3 * i + 2] - J[3 * i + 1]) * 0.010
        se = kon(0) - nz * ZAZ  # подушечка большого лежит на пропуске
        W = W + (K_ @ np.r_[dv, 0, 1])[:3] - se
    a = m.ruka(sd, W, [(poza, 1.0)], f, b, None, pole)
    m.prot = protknul(a, K_)
    return K_


def pr_kart(t):
    """Пропуск поднимается со стола к глазам: где он, куда лицом, где его верх."""
    k = io_(t, T4 + 0.10, T4 + 0.72)
    dr = 0.0009 * io_(t, T4 + 0.7, T4 + 0.9)
    a = math.radians(9.0 * (1 - k) - 3.0 * k)
    C_ = np.array([PC[0] - 0.012 * k, PC[1] - 0.080 * k, ZT + 0.006 + 0.180 * k]) + dr * np.array([sin(31 * t), 0, sin(27 * t + 1)])
    nz = np.array([0.10 * k, -0.94 * k, 1.0 - 0.70 * k])
    return C_, nz, np.array([-sin(a), cos(a) * (1 - 0.7 * k), 0.95 * k])


def k5(t):
    """«Я всё потерял»: ты поднимаешь свой пропуск над снимком, а говорит он, в глубине."""
    init4()
    tq = tq_(t)
    m = odin(("у4в", tq), lambda: vadim4(tq))
    k = io_(t, T4 - 0.1, T5)
    v = (np.array([0.150 - 0.010 * k, -0.920 + 0.020 * k, 5.262]), np.array([0.050, 0.050, 4.858]), 32.0 - 1.0 * k, -1.0 + 1.0 * k)  # пропуск и снимок выше полосы титров
    L, pl, c_ = mesto(tq, v, m)
    L.append(Myagko(L[1], 0, 1150, 7.0))
    MF_ = polozhit(9.0, 0.0, 1.0, PF, UF)
    m2 = Obem("ty", np.array([0.080, -1.020, 5.130]), dict(open=0.4), fwd=np.array([0.05, 1.0, 0]), lean=6)
    m2.tolko = True
    C_, nz, vv = pr_kart(tq)
    K_ = karta_v_ruke(m2, C_, nz, vv, 1, (-CW / 2 + 0.012, -0.020), (-0.80, -0.25, -0.60), ug=24)
    X_ = Kucha()
    X_.add(_U["фото"], MF_)
    A_ = para_M(9.0)[0]  # твоя половина второго снимка лежит, где порвали
    Z_ = Kucha()
    Z_.add(polovina(-1, 0.010), A_)
    lampy(Z_), Z_.light((PP[0] - 0.15, PP[1] - 0.18, ZT + 0.35), "fff0e0", 0.55, 0.55)
    Q = Kucha()  # рука и пропуск в одной глубине: большой палец спереди, остальные за ним
    ch_ = CH12.nadet(m2, 0)  # до v_scenu: отодвигает рукав и манжету
    m2.v_scenu(Q)
    Q.add(*ch_).add(_U["карта", 1], K_ @ T_(0, 0, -0.0012))
    L += [ten(v, MF_, FW, FH), veshi(v, X_, 161), cherta(v, shtrihi(MF_), 9.0)]
    L += [ten(v, A_ @ T_(-0.0375, 0, 0), FW / 2, FH, 0.55), Near((_W["пара"], Z_, v, ((PP[0], PP[1], ZT + 0.05), 0.40)), line=0.0022, key=174), ten(v, K_, CW, CH, 0.50)]
    lampy4(Q, "vadim"), Q.light((C_[0] - 0.15, C_[1] - 0.30, C_[2] + 0.25), "fff0e0", 0.75, 0.55)
    L.append(Near((_W["вещи"], Q, v, (tuple(C_), 0.55)), line=0.003, key=162))
    return L


def maks4(t):
    """Ты лицом к Вадиму; рот по твоим словам, пропуск прижат к груди."""
    o, f = rot_slov(t, TVOI)
    na = io_(t, T5 - 0.1, T5 + 0.35)
    # спина отодвинута от стола: ближе он входил грудью в столешницу
    nk = np.array([MX2[0] - 0.02, MX2[1] - 0.075, 5.366 + 0.003 * sin(2.1 * t)])
    return Obem("ty", nk, dict(look=0.0, lookY=0.1, open=0.45, mouth="spok", talk=1.15 * o, tag=0), fwd=un(np.array([-0.10, 1.0, 0])), lean=4, roll=-0.6, yaw=-3, nod=9 - 9 * na + 1.5 * o, tilt=-2.0 + 1.0 * na)


KX, KY, KZ, KUG = 0.136, -0.725, 5.338, 88.0  # середина пропуска и наклон пальцев к его нижнему краю
kist10.POZY["снизу"] = dict(index=(3, 8, 10, 6), middle=(0, 8, 10, 6), ring=(-3, 10, 12, 7), little=(-6, 14, 14, 8), thumb=(-4, 40, 6, 10, 8))


def k6(t):
    """«Я что, это вслух сказал?»: локоть на столе, пропуск стоит в пальцах у подбородка: большой спереди, четыре сзади."""
    init4()
    tq = tq_(t)
    k = io_(t, T5 - 0.2, T6 + 0.2)
    n0, n1 = 1 - io_(t, T5 - 0.02, T5 + 0.34), cl((t - T6 + 0.20) / 0.20) ** 2  # отъезд от пропуска; в конце кадр закрывает синее плечо
    v = (np.array([-0.330 + 0.015 * k + 0.34 * n1, 0.720, 5.300 - 0.150 * n1]), np.array([0.232 - 0.045 * n0 + 0.75 * n1, -0.800, 5.096 + 0.082 * n0 - 0.10 * n1]), 14.6 - 0.6 * k - 4.4 * n0, 0.8 - 0.8 * k - 2.0 * n0)
    m = odin(("у4т", tq), lambda: maks4(tq))
    if not m.arms:
        p = io_(tq, T5 - 0.15, T5 + 0.45)
        C_ = np.array([KX, KY, KZ - 0.030 * (1 - p)])
        nz, vv = un(np.array([-0.16, 1.0, -0.16])), np.array([0.05 + 0.05 * (1 - p), 0.0, 1.0])
        m.K_ = karta_v_ruke(m, C_, nz, vv, 1, (0.0, -CH / 2 + 0.013), (-0.30, 0.30, -1.0), ug=KUG, poza="снизу")
        m.ruka(-1, (0.420, -0.500, ZT + 0.040), [("lezh", 1.0)], un(np.array([-0.60, 0.78, -0.06])), un(np.array([0.0, 0.05, 1.0])), ZT, (0.80, -0.45, -0.55))
    r = R_("z", 180)[:3, :3]
    za = (r @ (v[0] + [0, 0, 0]), r @ np.array([v[1][0] - 0.75, v[1][1], v[1][2]]), v[2] * 1.5, v[3])
    L, pl, c_ = mesto(tq, v, m, zad=za, vesh=[CH12.nadet(m, 0)], stak=False, zerk=False, L_=(-0.42, 0.62, 0.66))
    Q = lampy4(Kucha(), "ty").add(_U["карта", 1], m.K_ @ T_(0, 0, -0.0012))
    for V_, N_, u_, T__, G_ in m.detali()[-3 * len(m.arms) :][:3]:  # рукав, манжета, кисть: тем же светом, что пропуск
        Q.add(dict(V=V_, N=N_, U=u_, T=T__, G=G_))
    Q.add(*CH12.nadet(m, 0))
    if "вещи2" not in _W:
        _W["вещи2"] = copy.copy(_W["вещи"])
        _W["вещи2"].L = np.array([-0.42, 0.62, 0.66])
    MF_, A_, X_, Z_ = polozhit(9.0, 0.0, 1.0, PF, UF), para_M(9.0)[0], Kucha(), Kucha()
    X_.add(_U["фото"], MF_), Z_.add(polovina(-1, 0.010), A_)
    lampy(Z_)
    L += [ten(v, MF_, FW, FH), veshi(v, X_, 167), cherta(v, shtrihi(MF_), 9.0), ten(v, A_ @ T_(-0.0375, 0, 0), FW / 2, FH, 0.55), Near((_W["пара"], Z_, v, ((PP[0], PP[1], ZT + 0.05), 0.40)), line=0.0022, key=168)]
    L.append(Near((_W["вещи2"], Q, v, (tuple(m.K_[:3, 3]), 0.45)), line=0.003, key=164))
    m2 = odin(("у4в", tq), lambda: vadim4(tq))
    L.append(plecho(spinaV(m2, t > 7.99), pl, v, c_, 9.0, 165, "ty"))
    return L


def spinaV(m, pidzhak=False):
    """Вадим у камеры: рисунок лица не нужен. pidzhak — камера проходит вплотную, шея и воротник изнутри мелькали пятном."""
    D = m.detali()
    n = len(D)  # в конце по три куска на руку: рукав, манжета, кисть; кисть у нижнего края читалась пятном
    return [(V, N, np.full_like(u, -1.0), T, G) for i, (V, N, u, T, G) in enumerate(D) if i not in (n - 1, n - 2, n - 4, n - 5) and not (pidzhak and i < 6)]


def k7(t):
    """«Это я сказал»: через тёмное плечо его подбородок, губы и красный галстук."""
    init4()
    tq = tq_(t)
    kv = io_(tq, 8.42, 8.56) * (1 - io_(tq, 8.60, 8.95))
    m = odin(("у4ф", tq), lambda: vadim4(tq, nod=2.6 * kv))
    k = io_(t, T6 - 0.1, DUR)
    n0 = (1 - cl((t - T6) / 0.24)) ** 2  # тёмное плечо уходит из кадра
    v = (np.array([0.075 - 0.008 * k + 0.26 * n0, -1.330 + 0.040 * k, 5.420 - 0.04 * n0]), np.array([0.128 + 0.52 * n0, 0.300, 5.048]), 14.4 - 0.7 * k, -0.6 + 0.6 * k)
    L, pl, c_ = mesto(tq, v, m)
    m2 = odin(("у3м", 5.5), lambda: maks3(5.5))
    sp = odin(("у3сп", 5.5), lambda: spina(m2))
    L.append(plecho(sp, pl, v, c_, 9.0, 166, "vadim"))
    return L


for f_ in (k1, k5, k6, k7):
    f_.build = init4
SHOTS = [(k1, 0.0, None), (s2, T1, None), (s3, T2, None), (s4r, T3, None), (k5, T4, None), (k6, T5, None), (k7, T6, None)]
TITLES = []
top = lambda c, t: None

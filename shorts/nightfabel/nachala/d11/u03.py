"""Финал, речь за столом нарезкой по словам: что говорится, то и видно.
наклон и «Я потерял» → снимок, маркер вычёркивает друга → пропуск, печать «УВОЛЕН» → она уходит, дверь хлопает → «Я всё потерял» вплотную.
На снимке и на пропуске наклейка «ТЫ»: говорит он, а потери твои."""
from u02 import *
import u02, u01, copy, p01, p21, doska11 as D11, bolnitsa11 as BO, yulya11 as YU, nogi11 as N11
from u01 import _U, _D, _F
import t01

T1, T2, T3, T4, DUR = 2.20, 3.36, 4.16, 5.02, 6.40
SLOVA[:] = [("А", 0.10, 0.20), ("он", 0.24, 0.40), ("наклоняется", 0.44, 0.98), ("к", 1.00, 1.04), ("тебе", 1.06, 1.34),
            ("Я", 1.62, 1.74), ("потерял", 1.78, 2.18), ("единственного", 2.26, 2.84), ("друга", 2.90, 3.22), ("Работу", 3.46, 3.86), ("Девушку", 4.26, 4.70), ("Я", 5.10, 5.20), ("всё", 5.26, 5.48), ("потерял", 5.54, 5.94)]
KRS = [(2.62, 2.80), (2.90, 3.06)]  # два росчерка маркера
UDAR = 3.60  # печать легла на пропуск
HLOP = T3 + 0.60  # дверь захлопнулась
_W = {}

BUM = mat2("ffffff", "ece4dc", "8c7c84", "2c2430", "ffffff", "c8b8b0", hard=0, tex=1, hiw=0.18, line=0.35)
BUMK = mat2("fbf8f2", "dcd4cc", "7c6c74", "2c2430", "ffffff", "b8a8a4", hard=0, hiw=0.18, line=0.35)
MRK = mat2("ff4450", "d81c30", "68101c", "28060c", "ffe0d8", "e84c58", hard=0, hiw=0.9, line=0.30)
MRKB = mat2("3c3c4c", "20202c", "0c0c14", "050508", "f0f0ff", "3c3c50", hard=0, hiw=0.8, line=0.30)
MRKW = mat2("ffffff", "f0ecf4", "a09cb4", "302c40", "ffffff", "d8d0e0", hard=0, hiw=0.6, line=0.30)
FW, FH = 0.150, 0.180  # снимок
CW, CH = 0.128, 0.177  # пропуск
PF = np.array([0.045, -0.250])  # где лежит снимок
UF = -14.0
PC = np.array([0.075, -0.262])  # пропуск бросили поверх
UC = 9.0


# ------------------------------------------------------------ рисунки
def foto(c):
    """Снимок 20 × 24: Вадим обнимает взглядом камеру, рядом ты под жёлтой наклейкой."""
    r = D11.polya(c, 20, 24)
    im = skia.Image.open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "foto_druzya.jpg"))
    c.save(), c.clipRect(r)
    c.drawImageRect(im, r, skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear), skia.Paint(AntiAlias=True))
    c.restore()
    c.save(), c.translate(13.45, 5.30), c.rotate(6)  # наклейка вместо твоего лица
    c.drawRect(skia.Rect.MakeXYWH(-3.0, -2.75, 6.2, 5.9), pt("000820", 0.35, blur=0.30))
    c.drawRect(skia.Rect.MakeXYWH(-3.1, -2.9, 6.2, 5.8), pt(sh=lin(0, -2.9, 0, 2.9, ["ffe45c", "ffd02c"])))
    c.drawRect(skia.Rect.MakeXYWH(-3.1, -2.9, 6.2, 0.9), pt("e8b824", 0.55))
    lab(c, "ТЫ", 0, 0.45, 3.3, BLACK(), pt("1c2040"))
    c.restore()
    c.save(), c.clipRect(r), c.drawRect(r, pt(sh=lin(0, 0, 20, 20, [C("ffffff", 0.20), C("ffffff", 0.0), C("ffffff", 0.0)], [0, 0.30, 1]))), c.restore()
    lab(c, "лучшие друзья", 10, 21.95, 2.5 * min(1, 15.5 / lwid("лучшие друзья", 2.5, D11.HAND())), D11.HAND(), pt("2c3c78"))


def propusk(on):
    """Твой пропуск из банка 13 × 18: вместо имени та же наклейка, снизу место под печать."""
    def f(c):
        w, h = 13, 18
        c.drawPath(rr(0, 0, w, h, 0.9), pt(sh=lin(0, 0, 3, h, ["ffffff", "f2f2fb", "dfe3f4"], [0, 0.5, 1])))
        c.save(), c.clipPath(rr(0, 0, w, h, 0.9), doAntiAlias=True)
        for i in range(12):
            y0 = 3.8 + 1.2 * i
            c.drawPath(kit.curve([(x, y0 + 0.34 * sin(x * 0.9 + i * 0.8)) for x in np.linspace(-0.2, w + 0.2, 14)]), pt("8ca4e4", 0.20, 0.05))
        c.drawRect(skia.Rect.MakeXYWH(0, 0, w, 3.4), pt(sh=lin(0, 0, w, 3.4, ["2c58d0", "1c3a9c"])))
        c.drawRect(skia.Rect.MakeXYWH(0, 3.4, w, 0.16), pt("ffc83c"))
        c.restore()
        c.drawPath(rr(w / 2 - 1.3, 0.42, 2.6, 0.52, 0.26), pt("0c1230"))
        lab(c, "БАНК", w / 2, 2.12, 1.7, BLACK(), pt("ffffff"))
        c.save(), c.translate(w / 2, 7.55), c.rotate(-3)
        c.drawRect(skia.Rect.MakeXYWH(-4.3, -2.9, 8.8, 6.1), pt("000820", 0.30, blur=0.30))
        c.drawRect(skia.Rect.MakeXYWH(-4.4, -3.1, 8.8, 6.1), pt(sh=lin(0, -3.1, 0, 3.0, ["ffe45c", "ffd02c"])))
        c.drawRect(skia.Rect.MakeXYWH(-4.4, -3.1, 8.8, 0.9), pt("e8b824", 0.55))
        lab(c, "ТЫ", 0, 0.35, 3.9, BLACK(), pt("1c2040"))
        c.restore()
        if on:
            c.save(), c.translate(w / 2, 14.1), c.rotate(-7)
            c.drawPath(rr(-6.05, -1.95, 12.1, 3.9, 0.45), pt("d81c30", 0.94, 0.42))
            lab(c, "УВОЛЕН", 0, 0.03, 3.1 * min(1, 10.9 / lwid("УВОЛЕН", 3.1, BLACK())), BLACK(), pt("d81c30", 0.96))
            q = rnd(8)
            for _ in range(130):  # местами не пропечаталось
                c.drawPath(ell(q.uniform(-6, 6), q.uniform(-1.9, 1.9), q.uniform(0.02, 0.07), 0.03), pt("f2f2fb", 0.9))
            c.restore()
    return f


def init3():
    if "готово3" in _U:
        return
    init()
    tx = Tex(4096, 4096)
    tx.add("фото", 20, 24, foto, 70), tx.add("карта0", 13, 18, propusk(0), 84), tx.add("карта1", 13, 18, propusk(1), 84), tx.add("дерево", 16, 8, p01.grain, 60)
    g = Geo()
    rbox(g, (0, 0, 0.0008), (FW, FH, 0.0016), 0.0006, BUMK, n=1)
    quad(g, (-FW / 2, -FH / 2, 0.0018), (1, 0, 0), (0, 1, 0), FW, FH, BUM, tx.full("фото"))
    _U["фото"] = g.done()
    for i in (0, 1):
        g = Geo()
        rbox(g, (0, 0, 0.0012), (CW + 0.004, CH + 0.004, 0.0024), 0.0010, BUMK, n=3)
        quad(g, (-CW / 2, -CH / 2, 0.0026), (1, 0, 0), (0, 1, 0), CW, CH, BUM, tx.full(f"карта{i}"))
        _U["карта", i] = g.done()
    _U["печать"] = p01.shtamp(tx)
    g = Geo()  # маркер: кончик в нуле, корпус вдоль +z
    g.lathe([(0.0, 0.0), (0.030, 0.006), (0.055, 0.05), (0.075, 0.18), (0.078, 0.30)], MRK, None, 24)
    g.lathe([(0.115, 0.29), (0.15, 0.36), (0.165, 0.42), (0.20, 0.72), (0.27, 0.92)], MRKB, None, 40)
    g.lathe([(0.29, 0.92), (0.33, 0.96), (0.335, 1.05), (0.335, 1.46), (0.32, 1.50)], MRK, None, 44)
    g.lathe([(0.325, 1.50), (0.325, 4.0)], MRKW, None, 44)
    g.lathe([(0.325, 4.0), (0.340, 4.02), (0.340, 4.14), (0.30, 4.20), (0.28, 4.62), (0.24, 4.72), (0, 4.74)], MRK, None, 40)
    _U["маркер"] = g.done()
    p = copy.copy(_D["пл"])
    a = tx.done()
    p.TX = a
    go.r5.mips(a)
    p.L = np.array([-0.45, -0.52, 0.72])
    _W["вещи"] = p
    _U["готово3"] = 1


# ------------------------------------------------------------ он и ты
def vadim(t):
    """Сидит, откинувшись, и ложится грудью на стол: наклон виден целиком."""
    na = io_(t, 0.36, 1.36)
    o, f = rot_(t)
    mrg = gorb(t, 0.24, 0.40) + gorb(t, 1.46, 1.60) + gorb(t, 5.02, 5.12) + gorb(t, 6.06, 6.24)
    vzd = 0.0035 * sin(2.3 * t)
    ak = lambda a, b, c: io_(t, a, b) * (1 - io_(t, b, c))
    kiv = 0.8 * ak(1.60, 1.72, 2.10) + ak(5.22, 5.36, 5.80)
    ka = io_(t, 5.95, 6.35)  # договорил и чуть отвёл взгляд
    nk = np.array([0.050 + 0.030 * na, 0.600 - 0.235 * na, 5.352 - 0.032 * na + vzd])
    P = dict(look=0.16 + 0.08 * na - 0.25 * ka, lookY=0.06 + 0.25 * ka, open=0.45 * (1 - 0.94 * min(1, mrg)), mouth="spok", talk=1.35 * o, bi=0.02 - 0.10 * kiv, bo=0.02, by=-0.03 - 0.14 * kiv, tag=0)
    m = Obem("vadim", nk, P, lean=-4 + 28 * na, roll=0.4, yaw=5 + 3 * na, nod=3.0 - 19.0 * na + 3.2 * kiv + 1.4 * o, tilt=0.8 * sin(1.1 * t) + 1.2 * ak(5.10, 5.50, 6.10), L=(-0.45, -0.62, 0.64))
    fk, b, W = hvat()
    D = kacha3(t) @ T_(-SG[0], -SG[1], -ZT)
    fk, b, W = D[:3, :3] @ fk, D[:3, :3] @ b, (D @ np.r_[W, 1])[:3]
    m.ruka(-1, W, [("стакан2", 1.0)], fk, b, None, (-0.42, 0.95 - 0.35 * na, -0.55))
    W1 = (0.150 + 0.03 * na, 0.165 - 0.075 * na, ZT + 0.037)
    ku, lk = un(np.array([-0.90, -0.42, -0.05])), (0.95, -0.05, -0.60)
    for i in range(2):
        a = m._ruka(1, W1, [("lezh", 1.0)], ku, un(np.array([0.0, -0.05, 1.0])), ZT, lk, 0.95, (0.0595, 0.0530, 0.0430))
        pr = un((a["W"] - a["E"]) * [1, 1, 0.0])
        ku = un(0.90 * pr + 0.10 * np.array([-0.90, -0.42, 0.0]) + [0, 0, -0.06])
    m.ruka(1, W1, [("lezh", 1.0)], ku, un(np.array([0.0, -0.05, 1.0])), ZT, lk)
    return m


def udary(t):
    """Толчки стола: снимок лёг, пропуск лёг, печать ударила."""
    return [(T1 + 0.12, 0.35), (T2 + 0.09, 0.45), (UDAR, 1.0)]


def kacha3(t):
    M = kacha(t)
    for a, s_ in udary(t):
        n = t - a
        if 0 < n < 0.5:
            M = M @ T_(0, 0, 0.0035 * s_ * abs(sin(n * 30)) * exp(-n * 9))
    return M


def naklon3(t):
    q = np.array(naklon(t), "f8")
    for a, s_ in udary(t):
        n = t - a
        if n > 0:
            q = q + 0.10 * s_ * exp(-4.0 * n) * sin(22 * n) * np.array([0.4, 0.9])
    return q


class Myagko(go.Layer):
    """Дальняя часть кадра мягче: сила растёт от y1 (внизу, резко) к y0 (вверху)."""

    def __init__(s, sosed, y0, y1, r, **k):
        super().__init__(sosed.r, clip=(), **k)
        s.y0, s.y1, s.rz = y0, y1, r

    def svoy(s, comp, mk, W_, H_, jit, sj, MT, FL_, k, full):
        b = cv2.GaussianBlur(comp[..., :3], (0, 0), max(0.3, s.rz * k)).astype("f4")
        b2 = cv2.GaussianBlur(comp[..., :3], (0, 0), max(0.3, 0.45 * s.rz * k)).astype("f4")
        y = np.arange(H_) / k
        a = np.clip((s.y1 - y) / (s.y1 - s.y0), 0, 1)[:, None, None].astype("f4")
        c = comp[..., :3].astype("f4")
        q = np.where(a < 0.5, c * (1 - 2 * a) + b2 * 2 * a, b2 * (2 - 2 * a) + b * (2 * a - 1))
        comp[..., :3] = np.clip(q, 0, 255).astype("u1")


def lampy(X):
    X.light((LP[0], LP[1], ZT + 0.16), "ffb070", 0.95, 0.60), X.light((0.95, 0.30, 5.75), "ff6a58", 1.5, 0.26), X.light((-0.80, 0.70, 5.80), "5c9cff", 1.3, 0.60), X.light((0.05, -0.95, 5.60), "ffe8d8", 1.7, 0.80)
    return X


def zastolie(t, v, spinu=True, soft=3.2):
    """Клуб, стол, Вадим со стаканом; spinu — твоё плечо у камеры."""
    tq = math.floor(t * 30 + 1e-6) / 30
    m = odin(("у3", tq), lambda: vadim(tq))
    pl = Ob.holst(_D["пл"])
    pl.L = np.array([-0.45, -0.62, 0.64])
    Ob.holst_kadr(("у3", tq), m)
    Zh.vkl((Ob.MAT["vadim"]["kozha"],), [(*q[:4], 0.16 * q[4]) for q in Zh.pyatna(m)[:6]], (Ob.MAT["vadim"]["kist"], Ob.MAT["yulya"]["kist"]))
    lam = T_(LP[0], LP[1], ZT)
    X = Kucha()
    X.add(_U["стол"]).add(_F["зал"]).add(_U["лампа"], lam)
    m.v_scenu(X), lampy(X)
    Z = Kucha()
    m.v_scenu(Z), lampy(Z)
    Z.add(_F["зал"]).add(_U["лампа"], lam)
    Z = zerkalo(Z)
    w = cam(v)
    ob = [tuple(q) for q in krug(w, T_(ST[0], ST[1], ZT), RT - 0.008, 0.0, 120)[0]]
    kino.look(vin=0.30, con=0.16, sat=1.06, bloom=0.14)
    c_ = ((0, 0.2, 5.1), 1.15)
    A = Kucha()
    for V_, N_, u_, T__, G_ in m.detali()[-3 * len(m.arms) :]:
        A.add(dict(V=V_, N=N_, U=u_, T=T__, G=G_))
    A.add(_U["лампа"], lam), lampy(A)
    M = kacha3(tq)
    H_ = Heap()
    K2.zal(H_, t, v[0])
    L = [Far((K2._R["pl"], H_, v, ((0, 14, 2), 16.0)), soft=9.0, dim=0.82, over=(lambda f: lambda c: f(c))(K2.luchi(v, t))), Near((pl, X, v, c_), line=0.006, key=131),
         StolR((pl, Z, v, ((0, 0.2, 4.8), 1.15)), ob, 0.34, (pl, A, v, c_), line=0, key=132), Stakan(v, M, tq, (pl, pered(m, M[:3, 3], w.E), v, c_), naklon3(tq), line=0, key=133)]
    if spinu:
        m2 = odin(("у3м", tq), lambda: maks3(tq))
        sp = odin(("у3сп", tq), lambda: spina(m2))
        Y = lampy(Kucha())
        for V_, N_, u_, T__, G_ in sp:
            Y.add(dict(V=V_, N=N_, U=u_, T=T__, G=G_))
        L.append(Bliz((pl, Y, v, c_), soft, line=0.006, key=134))
    return L


def maks3(t):
    """Ты: чуть отодвигаешься, а на последнем слове опускаешь голову."""
    na, op = io_(t, 0.45, 1.35), io_(t, 5.70, 6.20)
    nk = np.array([MX2[0] + 0.012 * na, MX2[1] - 0.030 * na, 5.372 + 0.0035 * sin(2.1 * t + 1.2) - 0.012 * op])
    m = Obem("ty", nk, dict(look=0, lookY=0, open=0.4, mouth="line", tag=0), fwd=MF2, lean=8 - 6 * na + 5 * op, roll=-1.0, yaw=2 + 2 * na, nod=5 - 2 * na + 13 * op, tilt=-1.5 - 2 * na)
    W1, lk = np.array([-0.030, -0.490, ZT + 0.040]), (0.10, -0.90, -0.70)
    ku = un(np.array([-0.88, 0.45, -0.05]))
    for i in range(2):
        a = m._ruka(1, W1, [("lezh", 1.0)], ku, un(np.array([0.0, 0.05, 1.0])), None, lk, 0.95, (0.0595, 0.0530, 0.0430))
        ku = un(un((a["W"] - a["E"]) * [1, 1, 0.0]) + [0, 0, -0.06])
    m.ruka(1, W1, [("lezh", 1.0)], ku, un(np.array([0.0, 0.05, 1.0])), None, lk)
    m.ruka(-1, (0.420, -0.500, ZT + 0.040), [("lezh", 1.0)], un(np.array([-0.60, 0.78, -0.06])), un(np.array([0.0, 0.05, 1.0])), ZT, (0.80, -0.45, -0.55))
    return m


def s1(t):
    """«А он наклоняется к тебе: Я потерял…»: камера идёт навстречу."""
    init3()
    k, q = io_(t, 0.25, 1.45), io_(t, 1.30, T1 + 0.2)
    v = (np.array([0.150 - 0.030 * k, -1.960 + 0.200 * k + 0.05 * q, 5.830 - 0.110 * k]), np.array([0.105 + 0.010 * k, 0.450, 5.035 - 0.042 * k]), 20.6 - 1.4 * k - 0.4 * q, 1.0 - 1.0 * k)
    return zastolie(t, v)


# ------------------------------------------------------------ вещи на столе
def polozhit(t, a, b, C_, ug, h0=0.20, kr=70):
    """Вещь падает на стол к моменту b: сверху, с поворотом, ложится плашмя и чуть подпрыгивает."""
    n = t - b
    f = cl((t - a) / (b - a)) ** 1.6
    if n < 0:
        z, u, na = h0 * (1 - f), ug + kr * (1 - f), 26 * (1 - f)
    else:
        z, u, na = 0.006 * abs(sin(n * 26)) * exp(-n * 13), ug, 0.0
    return T_(C_[0] + 0.05 * (1 - f), C_[1] - 0.10 * (1 - f), ZT + 0.0012 + z) @ R_("z", u) @ R_("x", na)


def ekran(w, P):
    c = (np.asarray(P, "f8") - w.E) @ w.R.T
    return np.stack([w.W / 2 + w.F * c[:, 0] / c[:, 2], w.H / 2 - w.F * c[:, 1] / c[:, 2]], 1)


def ten(v, M, a, b, sila=0.55):
    """Тень вещи на столе: чем выше вещь, тем она дальше и мягче."""
    w = cam(v)
    U = np.array([(-a / 2, -b / 2, 0, 1), (a / 2, -b / 2, 0, 1), (a / 2, b / 2, 0, 1), (-a / 2, b / 2, 0, 1)]) @ M.T
    h = U[:, 2:3] - ZT
    S = U[:, :3] + h * np.array([0.55, -0.50, 0]) + np.array([0.004, -0.005, 0])
    S[:, 2] = ZT
    hh = float(h.mean())
    P = ekran(w, S)
    return lambda c: c.drawPath(poly([tuple(map(float, q)) for q in P]), pt("050206", sila / (1 + 5 * hh), blur=5 + 160 * hh))


def shtrihi(M):
    """Крест на Вадиме, сантиметры снимка: середина от его лица до груди."""
    A = [((3.0, 3.3), (9.9, 15.6)), ((10.2, 4.0), (2.6, 15.0))]
    R = []
    for i, (a, b) in enumerate(A):
        u = np.linspace(0, 1, 40)
        d = np.array(b) - np.array(a)
        n = np.array([-d[1], d[0]]) / np.hypot(*d)
        P = np.array(a) + u[:, None] * d + (0.35 * np.sin(pi * u) * (1 if i else -1))[:, None] * n
        P3 = np.stack([(P[:, 0] / 20 - 0.5) * FW, (0.5 - P[:, 1] / 24) * FH, 0 * u + 0.0021, 0 * u + 1], 1) @ M.T
        R.append(P3[:, :3])
    return R


def cherta(v, S, t):
    """Тонкая красная линия идёт из-под кончика маркера."""
    w = cam(v)

    def f(c):
        for (a, b), P in zip(KRS, S):
            u = cl((t - a) / (b - a))
            if u <= 0:
                continue
            n = max(2, int(2 + 38 * u))
            Q = ekran(w, P[:n])
            e = np.linspace(0, 1, 40)[:n]
            r = 0.0022 * w.F / np.linalg.norm(P[20] - w.E)
            W_ = r * (0.70 + 0.45 * np.sin(pi * np.clip(0.12 + 0.86 * e, 0, 1)))
            d = np.gradient(Q, axis=0)
            d /= np.maximum(np.linalg.norm(d, axis=1, keepdims=True), 1e-6)
            N_ = np.stack([-d[:, 1], d[:, 0]], 1) * W_[:, None]
            c.drawPath(poly([tuple(map(float, q)) for q in np.r_[Q + N_, (Q - N_)[::-1]]]), pt("e0142c", 0.96))
            c.drawCircle(float(Q[0, 0]), float(Q[0, 1]), float(W_[0]), pt("e0142c", 0.96)), c.drawCircle(float(Q[-1, 0]), float(Q[-1, 1]), float(W_[-1]), pt("e0142c", 0.96))
    return f


def marker(t, S):
    """Маркер сам чертит: опускается, два росчерка, уходит вверх. → матрица."""
    a0, a1, b0, b1 = *KRS[0], *KRS[1]
    up = np.array([0, 0, 1.0])
    if t < a0:
        f = io_(t, a0 - 0.26, a0)
        p = S[0][0] + (1 - f) * np.array([0.10, -0.02, 0.17])
    elif t < a1:
        p = S[0][int(39 * (t - a0) / (a1 - a0))]
    elif t < b0:
        f = (t - a1) / (b0 - a1)
        p = S[0][-1] * (1 - f) + S[1][0] * f + up * 0.035 * sin(pi * f)
    elif t < b1:
        p = S[1][int(39 * (t - b0) / (b1 - b0))]
    else:
        f = io_(t, b1, b1 + 0.26)
        p = S[1][-1] + f * np.array([0.16, -0.05, 0.16])
    return T_(*p) @ R_("y", 30 + 3 * sin(t * 30)) @ R_("x", 24) @ S_(0.0245)


def veshi(v, X, key):
    lampy(X), X.light((PF[0] - 0.15, PF[1] - 0.18, ZT + 0.35), "fff0e0", 0.55, 0.55)
    return Near((_W["вещи"], X, v, ((PF[0], PF[1], ZT + 0.05), 0.30)), line=0.0022, key=key)


def s2(t):
    """«единственного друга»: снимок шлёпается на стол, маркер вычёркивает Вадима."""
    init3()
    n = t - T1
    k = cl(n / (T2 - T1))
    sh = shake(t, [(T1 + 0.12, 0.004, 7.0), (KRS[0][1], 0.0022, 8.0), (KRS[1][1], 0.0030, 8.0)])
    E = np.array([0.120 - 0.030 * k, -0.735 + 0.060 * io_(k, 0, 1), ZT + 0.500 - 0.060 * io_(k, 0, 1)]) + 0.5 * sh
    v = (E, np.array([PF[0] - 0.002, PF[1] - 0.020, ZT]) + sh, 24.5 - 1.5 * k, 2.5 - 3.0 * k)
    M = polozhit(t, T1 - 0.04, T1 + 0.12, PF, UF)
    S = shtrihi(M)
    X = Kucha()
    X.add(_U["фото"], M)
    L = zastolie(t, v, spinu=False)
    L += [Myagko(L[1], -100, 900, 9.0), ten(v, M, FW, FH), veshi(v, X, 141)]
    if t > KRS[0][0] - 0.30:
        Q = marker(t, S)
        Y = Kucha()
        Y.add(_U["маркер"], Q)
        a, b = Q[:3, 3], (Q @ np.r_[0, 0, 4.7, 1])[:3]
        w = cam(v)
        s_ = lambda p: (p + (p[2] - ZT) * np.array([0.55, -0.50, 0])) * [1, 1, 0] + [0, 0, ZT + 0.002]
        P = ekran(w, [s_(a), s_(b)])
        r_ = 0.0085 * w.F / 0.6
        L += [cherta(v, S, t), lambda c: c.drawLine(*map(float, (*P[0], *P[1])), pt("050206", 0.34, w=1.7 * r_, blur=9)), veshi(v, Y, 142)]
    return L


def s3(t):
    """«Работу»: поверх снимка ложится твой пропуск, печать бьёт «УВОЛЕН»."""
    init3()
    n = t - T2
    k = cl(n / (T3 - T2))
    sh = shake(t, [(T2 + 0.09, 0.0035, 8.0), (UDAR, 0.0110, 7.0)])
    E = np.array([-0.030 + 0.030 * k, -0.690 + 0.030 * k, ZT + 0.450 - 0.045 * k]) + 0.5 * sh
    v = (E, np.array([PC[0] - 0.012, PC[1] - 0.030, ZT]) + sh, 25.5 - 1.5 * k, -3.0 + 2.5 * k)
    MF_ = polozhit(9.0, 0.0, 1.0, PF, UF)
    M = polozhit(t, T2 - 0.05, T2 + 0.09, PC, UC, kr=-60) @ T_(0, 0, 0.0030)
    X = Kucha()
    X.add(_U["фото"], MF_)
    Y = Kucha()
    Y.add(_U["карта", int(t >= UDAR)], M)
    L = zastolie(t, v, spinu=False)
    L += [Myagko(L[1], -100, 900, 9.0), ten(v, MF_, FW, FH), veshi(v, X, 143), cherta(v, shtrihi(MF_), 9.0), ten(v, M, CW, CH, 0.62), veshi(v, Y, 144)]
    # печать: сверху вниз, удар, вверх и в сторону
    vn, vv = cl((t - (UDAR - 0.15)) / 0.15) ** 2.2, io_(t, UDAR + 0.07, UDAR + 0.30)
    if t > UDAR - 0.15 and vv < 0.999:
        ks = 0.118 / (t01.SW * CM)
        S = M @ T_(0, (0.5 - 14.1 / 18) * CH, 0.0030 + 0.26 * (1 - vn) + 0.24 * vv) @ T_(0.17 * vv, 0.03 * vv, 0) @ R_("z", 7) @ R_("x", -14 * (1 - vn) - 16 * vv) @ R_("y", 14 * vv) @ S_(ks)
        Z = Kucha()
        Z.add(_U["печать"], S)
        L += [ten(v, S @ S_(1 / ks), 0.120, 0.042, 0.50), veshi(v, Z, 145)]
    return L


# ------------------------------------------------------------ последние слова
def s5(t):
    """«Я всё потерял»: он совсем близко, ты опускаешь голову."""
    init3()
    k = io_(t, T4 - 0.2, DUR)
    v = (np.array([0.262 - 0.012 * k, -1.420 + 0.060 * k, 5.540]), np.array([0.106, 0.300, 5.278 + 0.004 * k]), 15.8 - 0.8 * k, 1.2 - 1.0 * k)
    return zastolie(t, v, soft=5.0)


for f_ in (s1, s2, s3, s5):
    f_.build = init3
import dver12
from dver12 import s4

dver12.T3, dver12.HLOP, dver12.T4 = T3, HLOP, T4
SHOTS = [(s1, 0.0, None), (s2, T1, None), (s3, T2, None), (s4, T3, None), (s5, T4, None)]
TITLES = []
top = lambda c, t: None

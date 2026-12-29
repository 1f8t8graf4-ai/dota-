"""Финал, кадры 5–7. «А он наклоняется к тебе: „Я потерял единственного друга. Работу. Девушку. Я всё потерял“.»
«Я что, это вслух сказал?» — «Это я сказал». «Попробуй что-нибудь новое. Всего один шаг. Крошечный».
Наклон → стакан: на каждое слово тает кубик льда → взгляд падает в чёрный столик, там ты сам, губы говорят → Вадим над кромкой → два мокрых пальца делают шаг к тебе."""
from f01 import *
from f01 import _F, K, Heap
import skia
from p08 import _D
import f01, f08, ty11
from risunok import mixc
from f08 import SVET

STK, L1, L2, L3, VNIZ, T6, OTVET, T7, DUR = 1.30, 2.42, 3.02, 3.58, 3.92, 5.20, 6.90, 8.30, 11.00  # стакан; тают три кубика; взгляд вниз; вопрос; ответ; пальцы
SHAG, SHAG2 = 9.55, 10.30  # «один шаг», «крошечный»
Ob.K10.MOUTH.setdefault("lyb", (0.62, 0.22))
kist10.POZY.setdefault("шаг1", dict(index=(3, -10, 10, 8), middle=(-2, 22, 16, 10), ring=(-2, 62, 70, 40), little=(-4, 66, 72, 40), thumb=(-14, 40, 20, 24, 24)))
kist10.POZY.setdefault("шаг2", dict(index=(3, 24, 14, 8), middle=(-2, -8, 12, 10), ring=(-2, 62, 70, 40), little=(-4, 66, 72, 40), thumb=(-14, 40, 20, 24, 24)))
NEON = [lum(mixc("1c0a26", "ff5cc0", i / 6), 1.0) for i in range(7)], lum("5cc8ff", 1.0), lum("ff5038", 1.0)  # розовое кольцо умеет гаснуть


def init():
    f01.init()


def sin_(t):
    """Сколько синего в свете: на «я всё потерял» розовый гаснет."""
    if t < VNIZ + 0.5:
        return 0.0
    return cl(io_(t, 4.50, 4.92) + 0.45 * gorb(t, 4.46, 4.56))


def lampy(X, t):
    k = sin_(t)
    for p, a, b, r in zip(((-0.62, -0.42, 5.95), (0.80, 0.05, 5.80), (0.15, -0.75, 5.60)), SVET["klub"], SVET["sin"], (0.42, 0.70, 0.46)):
        X.light(p, mixc(a[0], b[0], k), mix(a[1], b[1], k), r)
    return X


def zal5(t, v, soft):
    H_ = Heap()
    K.zal(H_, t + 3.4, v[0], 0.0, "узор")
    luchi = K.luchi(v, t + 3.4, 0.0, 0.7, True)
    k = sin_(t)

    def over(c):
        luchi(c)
        if k > 0:
            c.drawPaint(skia.Paint(Color=skia.Color(0x7A, 0xA0, 0xFF, 255), BlendMode=skia.BlendMode.kMultiply, Alphaf=k))
            c.drawPaint(skia.Paint(Color=skia.Color(0x06, 0x14, 0x4A, 255), BlendMode=skia.BlendMode.kScreen, Alphaf=0.55 * k))

    return Far((K._K["pl"], H_, v, ((0, 14, 2), 16.0)), soft=soft, dim=0.92, over=over)


LED = ((-0.013, -0.008, 0.050, 20, 14), (0.016, 0.006, 0.046, 62, -20), (-0.004, 0.018, 0.060, 40, 28))


def stakan5(X, t, pov):
    """Его стакан: на каждое слово кубик звякает, оседает и тает."""
    M = T_(*SG, ZT)
    X.add(_F["стакан"], M)
    for (x, y, z, a, b), tl in zip((LED[2], LED[1], LED[0]), (L1, L2, L3)):
        n = t - tl
        u = io_(n, 0.0, 0.42)
        if u >= 0.98:
            continue
        s = (1 - u) ** 0.8
        d = 0.004 * exp(-n * 9) * sin(n * 40) if n > 0 else 0.0
        X.add(_F["лёд"], M @ R_("z", 10 + pov) @ T_(x, y, z - 0.012 * u + d) @ R_("z", a + 60 * u) @ R_("x", b) @ S_(s))


# ------------------------------------------------------------ Вадим
def vadim5(t):
    """Тот же наклон, что в кадре 1; потом ближе и ниже, над кромкой стола."""
    otv = t >= OTVET
    na = 1.0 if otv else 0.35 + 0.65 * io_(t, 0.0, 1.0)
    q = io_(t, OTVET, T7)
    nk = np.array([0.036, 0.425 - 0.055 * na - (0.05 + 0.05 * q) * otv, 5.348 - 0.018 * na + 0.003 * sin(2.1 * t)])
    rech = 0.0
    if otv:
        rech = max(0.0, sin(pi * cl((t - OTVET - 0.28) / 0.62))) * (0.55 + 0.45 * sin(19 * t))
    elif t > 1.16:
        rech = 0.6 * abs(sin(15 * t))
    P = dict(look=0.0, lookY=0.05, open=0.44 * (1 - 0.92 * gorb(t, 0.62, 0.80)), mouth="lyb" if otv and t > OTVET + 0.95 else "rovno", talk=0.75 * rech, bi=-0.10, bo=0.05, by=0.10)
    m = Obem("vadim", nk, P, lean=14 + 6 * na, roll=1.2, yaw=0, nod=-6 - 5 * na, tilt=-1.0 - 2.5 * na * otv, L=(-0.55, -0.40, 0.73))
    if otv and t < T7 - 0.02:  # отвечает: обе руки внизу, в кадре только лицо
        m.ruka(-1, (-0.330, 0.330, FL + 0.60), [("relax", 1.0)], un(np.array([0.45, -0.80, -0.40])), un(np.array([-0.30, -0.30, 0.90])), None, (-0.85, 0.50, -0.40))
    else:
        m.ruka(-1, np.array([SG[0] - 0.090, SG[1] + 0.080, ZT + 0.046]), [("стакан1", 1.0)], un(np.array([0.92, -0.26, -0.05])), un(np.array([0.10, 0.97, 0.20])), None, (-0.95, 0.35, -0.55))
    if t < T7 - 0.02:
        m.ruka(1, (0.330, 0.330, FL + 0.60), [("relax", 1.0)], un(np.array([-0.45, -0.80, -0.40])), un(np.array([0.30, -0.30, 0.90])), None, (0.85, 0.50, -0.40))
        return m
    # два пальца шагают по столу: стоят → шаг → крошечный шаг за край
    a, b = io_(t, SHAG, SHAG + 0.34), io_(t, SHAG2, SHAG2 + 0.30)
    W = vlerp(vlerp((0.075, 0.095, ZT + 0.139), (0.090, -0.005, ZT + 0.139), a), (0.112, -0.024, ZT + 0.139), b)
    W = W + np.array([0, 0, 0.010 * sin(pi * a) + 0.008 * sin(pi * b)])
    pad = io_(t, SHAG2 + 0.36, DUR)  # соскользнули с края вниз
    W = W + np.array([0.075 * pad, -0.03 * pad, -0.22 * pad * pad])
    vh = 1 - io_(t, T7, T7 + 0.30)  # встали на стол
    W = W + np.array([0.03, 0.05, 0.09]) * vh
    k = 0.5 + 0.5 * cos(2 * pi * 0.5 * (a + b))  # какая «нога» впереди
    m.ruka(1, W, [("шаг1", k), ("шаг2", 1 - k)], un(np.array([-0.12, -0.55, -0.80])), un(np.array([0.10, -0.82, 0.55])), None, (0.80, 0.35, 0.45))
    return m


class Zer(Stol):
    """Отражение вблизи: почти резкое, стол чуть смазывает его."""

    def svoy(s, comp, mk, W_, H_, jit, sj, MT, FL_, k, full):
        g4 = go.go4
        cf = g4.clipmask(s.clip, 0, 0, W_, H_, k)
        im, mid = g4.one(s.r, W_, H_, jit, sj, MT, FL_, s.key, s.S, full, s.line, k, cm=cf, lut=np.zeros(len(go.MATS) + 1, "u1"))
        q = im[..., :3].astype("f4") * (mid > 0)[..., None]
        q = cv2.blur(q, (max(1, int(6 * k)), max(1, int(9 * k))))
        x, y = np.arange(W_) / W_ - 0.5, np.arange(H_)[:, None] / H_ - LITSO
        q *= (1 - 0.76 * np.exp(-(((x + 0.005) / 0.185) ** 2 + ((y - 0.03) / 0.20) ** 2) ** 2))[..., None]
        w_ = cf > 0 if mk is None else (cf > 0) & (mk >= 2)
        a = (cf[w_] / 255.0 * s.a)[:, None]
        b = comp[w_][:, :3].astype("f4")
        comp[w_, :3] = np.clip(255 - (255 - b) * (1 - q[w_] * a / 255), 0, 255).astype("u1")


LITSO = 0.46  # высота твоего лица в кадре, доля
GLAZ = np.array([-0.150, -0.185, 5.330])  # твои глаза, когда смотришь вниз


DY = 0.088


def ty(X, t, G=None, rech=None, P_=None):
    """Ты сам в чёрном стекле: голова под столом лицом вверх, вокруг неё неон потолка."""
    G = GLAZ if G is None else G
    rech, svoy = (0.0, True) if rech is None else (rech, False)
    if svoy and T6 < t < OTVET:
        n = t - T6
        for a, b in ((0.12, 0.26), (0.40, 0.66), (0.78, 0.94), (0.96, 1.22), (1.28, 1.56)):  # слоги «Я что, это вслух сказал?»
            rech = max(rech, sin(pi * cl((n - a) / (b - a))))
    P = dict(look=0.0, lookY=-0.05 + 0.03 * sin(1.3 * t), open=0.42 * (1 - 0.92 * gorb(t, 4.72, 4.90)), mouth="rovno", talk=1.0 * rech, bi=-0.30, bo=0.10, by=-0.15 * io_(t, T6, T6 + 0.3))
    P.update(P_ or {})
    m = odin(("ты", t), lambda: Obem("ty", (0, 0, 0), P, lean=2, roll=0, yaw=0, nod=0, tilt=2.0 + 1.0 * sin(0.9 * t), L=(-0.45, -0.60, 0.40)))
    Q = Kucha()
    m.v_scenu(Q)
    C0 = np.array([G[0], G[1], 2 * ZT - G[2]])
    M = T_(C0[0], C0[1] + DY, C0[2]) @ R_("x", -90) @ T_(0, 0.02, -0.145)
    X.add_kucha(Q, M) if hasattr(X, "add_kucha") else perenos(X, Q, M)
    return m


def perenos(X, Q, M):
    for V_, N_, U_, T__, G_ in zip(Q.V, Q.N, Q.U, Q.T, Q.G):
        X.add(dict(V=V_, N=N_, U=U_, T=T__ - T__.min(), G=G_), M)
    s = float(np.linalg.norm(M[:3, 0]))
    for a, b in zip(Q.B, Q.K):
        p, q = (M @ np.array([*a[:3], 1.0]))[:3], (M @ np.array([*a[4:7], 1.0]))[:3]
        X.ball(b, tuple(p), a[3] * s, tuple(q))


def potolok_neon(X, t, G=None, krug=None):
    """Кольца света над балконом: в столике они за твоей головой."""
    if "кольца" not in _F:
        for i, (r, mt) in enumerate([(0.62, q) for q in NEON[0]] + [(0.80, NEON[1]), (0.80, NEON[2])]):
            g = Geo()
            g.tube([(r * cos(a), r * sin(a), 0) for a in np.linspace(0, 2 * pi, 90)], 0.018, mt, 10)
            _F["кольцо", i] = g.done()
        _F["кольца"] = 1
    G = GLAZ if G is None else G
    for i in krug or (6 - int(round(6 * sin_(t))), 7):
        X.add(_F["кольцо", i], T_(G[0] + 0.05, G[1] + 0.08, 2 * ZT - 7.1))


# ------------------------------------------------------------ глаз
def kam5(t):
    k = io_(t, 0.0, 1.3)
    p = np.array([SG[0], SG[1], ZT + 0.048])
    if t < STK:
        return vlerp((0.110, -0.745, 5.435), (0.105, -0.715, 5.425), k), vlerp((0.024, 0.45, 5.262), (0.026, 0.42, 5.255), k), mix(20.8, 19.8, k), 0.0
    kr = lambda u: (p + np.array([0.055 - 0.02 * u, -0.330 + 0.015 * u, 0.215]), p + np.array([0.004, 0.0, -0.004]), 23.5 - 1.5 * u, -2.0)
    vn = (GLAZ, GLAZ + np.array([0.0, 0.035, -0.43]), 27.0 - 1.6 * io_(t, 4.3, OTVET), 0.0)
    if t < OTVET:
        a = kr(cl((t - STK) / (VNIZ - STK)))
        d = io_(t, VNIZ, VNIZ + 0.50)
        return tuple(vlerp(np.asarray(x, "f8"), np.asarray(y, "f8"), d) if np.ndim(x) else mix(x, y, d) for x, y in zip(a, vn))
    if t < T7:  # над кромкой стола
        q = io_(t, OTVET, T7)
        return vlerp((-0.020, -0.560, 5.060), (-0.015, -0.525, 5.075), q), vlerp((0.022, 0.36, 5.300), (0.022, 0.36, 5.312), q), mix(25.0, 23.0, q), 1.0 - q
    q = cl((t - T7) / (DUR - T7))
    d = io_(t, SHAG2 + 0.36, DUR) ** 1.4
    return np.array([0.010 + 0.05 * q, -0.480 + 0.02 * q, 5.130 + 0.02 * q]), vlerp((0.036, 0.02, 4.968), (0.062, -0.05, 4.955), io_(q, 0.2, 0.9)) + np.array([0.05, -0.04, -0.16]) * d, 27.0, mix(-2.0, 0.5, q)


def s5(t):
    init()
    v = kam5(t)
    vniz = STK <= t < OTVET  # крупно стакан и стол: зала за ними не видно
    pov = 26 * io_(t, STK, L3)  # пальцы поворачивают стакан
    key = ("ф5", t)
    m = mokro(odin(key, lambda: vadim5(t)), t)
    pl = Ob.holst(_D["пл"])
    pl.L = np.array([-0.55, -0.40, 0.73])
    Ob.holst_kadr(key, m)
    Zh.vkl((Ob.MAT["vadim"]["kozha"],), Zh.pyatna(m)[:6], (Ob.MAT["vadim"]["kist"],))
    TV = (0.045, -0.235) if t < T7 else (-0.155, -0.190)
    X, A, Z = Kucha(), Kucha(), Kucha()
    X.add(_F["стол"]).add(_F["зал"]).add(_F["ноги"], T_(0.03, -0.05, 0))
    for Q in (X, A, Z):
        stakan5(Q, t, pov), stakan(Q, (*TV, ZT), t, 70)
    m.v_scenu(X), m.v_scenu(Z), Z.add(_F["зал"])
    if t < OTVET:
        kaplya(X, m, 0.0), kaplya(A, m, 0.0)
    G_s = Kucha()
    G_s.add(_F["стенка"], T_(*SG, ZT) @ R_("z", 8 + pov)).add(_F["стенка"], T_(*TV, ZT))
    for V_, N_, u_, T__, G_ in m.detali()[-3 * len(m.arms) :][:3]:
        A.add(dict(V=V_, N=N_, U=u_, T=T__, G=G_))
    B_ = Kucha()
    if t >= T7:
        for V_, N_, u_, T__, G_ in m.detali()[-3:]:
            B_.add(dict(V=V_, N=N_, U=u_, T=T__, G=G_))
    for Q in (X, A, G_s, Z, B_):
        lampy(Q, t)
    Z = zerkalo(Z)
    w = cam(v)
    ob = []
    for a_ in np.linspace(0, 2 * pi, 90, endpoint=False):
        d = w.R @ (np.array([ST[0] + (RT - 0.007) * cos(a_), ST[1] + (RT - 0.007) * sin(a_), ZT]) - w.E)
        z_ = max(d[2], 0.05)
        ob.append((w.W / 2 + w.F * d[0] / z_, w.H / 2 - w.F * d[1] / z_))
    kino.look(vin=0.32, con=0.18, sat=1.08, bloom=0.16)
    c_ = ((0, 0.1, 5.0), 1.15)
    L = [] if vniz else [zal5(t, v, 7.0)]
    L += [Near((pl, X, v, c_), line=0.006, key=331)]
    if not (VNIZ + 0.1 < t < OTVET):
        L += [Stol((pl, Z, v, ((0, 0.1, 4.8), 1.15)), ob, 0.55, line=0, key=332)]
    else:
        Y = Kucha()
        mt = ty(Y, t)
        potolok_neon(Y, t)
        C0 = np.array([GLAZ[0], GLAZ[1] + DY, 2 * ZT - GLAZ[2]])
        Y.light(C0 + [-0.42, 0.10, 0.02], "ff6cc4", 0.70, 1.0 - 0.75 * sin_(t)), Y.light(C0 + [-0.40, 0.06, 0.05], "6c94ff", 0.70, 0.9 * sin_(t)), Y.light(C0 + [0.42, 0.04, 0.04], "5cc8ff", 0.72, 1.15), Y.light(C0 + [0.04, -0.30, 0.34], "b8c8ff", 0.46, 0.55)
        hol = Ob.holst(_D["пл2"] if "пл2" in _D else _D.setdefault("пл2", __import__("copy").copy(_D["пл"])))
        hol.L = np.array([-0.45, 0.30, 0.55])
        Ob.holst_kadr(("ты", t), mt)
        L += [Zer((hol, Y, v, (tuple(C0), 0.9)), ob, 0.80 * io_(t, VNIZ + 0.12, VNIZ + 0.6), line=0, key=335)]
    L += [Near((pl, A, v, c_), line=0.006, key=333), go.In((pl, G_s, v, c_), [(0, 0), (w.W, 0), (w.W, w.H), (0, w.H)], 0.26, line=0, key=334)]
    if t >= T7:
        L += [Near((pl, B_, v, c_), line=0.006, key=336)]
    return L


s5.build = init
SHOTS = [(s5, 0.0, None)]
TITLES = []


def top(c, t):
    n = 1 - io_(t, 0.0, 0.30)  # из утра в клуб: гаснущий неон
    if n > 0:
        c.drawPaint(pt("060418", 0.88 * n))
        for i, (x, y, r, e) in enumerate(rnd(14).random((26, 4))):
            R, cc = 40 + 90 * r, ("ff5cc0", "5cc8ff", "a070ff")[i % 3]
            c.drawCircle(1080 * x, 1500 * y, R, skia.Paint(AntiAlias=True, Shader=skia.GradientShader.MakeRadial((1080 * x, 1500 * y), R, [C(cc, 0.62 * n), C(cc, 0.40 * n), C("000000", 0.0)], [0, 0.86, 1]), BlendMode=skia.BlendMode.kScreen))

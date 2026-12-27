"""«…а шеф уходит на пенсию и просит последний кредит, на посёлок для миллионеров: «Одобришь, и моё кресло твоё»."""
from forma import *
import kino, gorod7, kab11 as K
from okno import Layer
from go import Near
from lyudi11 import *
from ves11 import Tyazh, kadr, lezhit, svet_komnaty
from t04p import OCH, ochki_na_lice, PETLYA
from ploskiy import proj
from kab11 import DZ, DOMA, PX, PY, PWD, PHT

T3 = at("а шеф") - 0.05
OFF = (at("уходит") - 0.02, at("на пенсию") + 0.20)  # очки с носа
DN = (OFF[1] - 0.06, at("и просит") + 0.12)  # легли на стол
SL = (at("просит последний") + 0.02, at("последний кредит") + 0.16)  # шеф толкает договор к тебе
T4 = at("на посёлок") - 0.06
T5 = at("Одобришь") - 0.05
DUR = at("Ради него") - 0.05
F0, F1 = np.array([-0.17, -0.70]), np.array([-0.02, -0.97])
G3 = np.array([0.150, -0.615, DZ + 0.014 + 0.036])  # где ложится петля очков
YK = -0.10  # кресло придвинуто к столу


def lezhat():
    a, b = math.radians(-24), math.radians(-16)
    r, f0 = np.array([cos(a), sin(a), 0]), np.array([sin(a), -cos(a), 0.0])
    f = f0 * cos(b) - np.array([0, 0, 1.0]) * sin(b)
    A = np.eye(4)
    A[:3, 0], A[:3, 1], A[:3, 2] = r, f, np.cross(r, f)
    if A[2, 2] < 0:
        A[:3, 2] *= -1
    return A


LEZH = lezhat()


def papka_m(t):
    g = io_(t, *SL)
    p = vlerp(F0, F1, g)
    return T_(p[0], p[1], DZ + 0.003) @ R_("z", mix(9, 0, g)), p, g


KON = ((-0.02, F1[1] - 0.24, 1.17), (-0.02, F1[1] - 0.012, DZ))  # отсюда начинается «посёлок»


def kam1(t):
    n = io_(t, T3 - 0.10, OFF[0] + 0.35)
    m = io_(t, DN[1] - 0.40, SL[0] + 0.35)
    z = io_(t, SL[1] - 0.12, T4 + 0.02)
    E = vlerp((-0.42, -2.75, 1.50), (-0.07, -1.72, 1.24), n)
    A = vlerp((0.06, 0.0, 1.06), (0.03, 0.0, 1.13), n)
    d = max(0.0, t - OFF[0] - 0.35)
    E = np.asarray(E) + np.array([0.05, 0.06, 0.0]) * min(d, 1.4)  # камера не стоит: тихо едет к нему и вбок
    E, A = vlerp(E, (0.10, -1.80, 1.44), m), vlerp(A, (0.0, -0.62, 0.90), m)
    E, A = vlerp(E, KON[0], z), vlerp(A, KON[1], z)
    f = mix(mix(mix(54, 43, n), 50, m), 48, z)
    ru = np.array([sin(t * 2.3) + 0.5 * sin(t * 5.1 + 1), 0, 0.8 * sin(t * 2.9 + 2)]) * 0.0022 * (1 - z)  # камера в руках
    return np.asarray(E) + ru, np.asarray(A) + ru * 0.4, f, mix(mix(2.2, -0.6, n), 0, max(m, z)) + 0.25 * sin(t * 1.7) * (1 - z)


def shef1(t, v):
    M_, fp, g = papka_m(t)
    a, d = io_(t, *OFF), io_(t, *DN)
    w = io_(t, T3 + 0.05, T3 + 0.55)
    on = at("на пенсию")
    uh = io_(t, SL[1] + 0.02, T4)  # договор отдан: рука возвращается к себе
    ups = 0.004 * sin(t * 1.9)  # дышит
    sadit = 0.010 * gorb(t, DN[1] - 0.08, DN[1] + 0.22) + 0.008 * gorb(t, SL[0] - 0.12, SL[0] + 0.14)  # вес: чуть просел, когда лёг на локти и перед толчком
    nk = np.array([0.004 + 0.012 * d - 0.030 * g * (1 - uh), YK - 0.075 - 0.055 * d - 0.110 * g * (1 - 0.6 * uh), 1.140 - 0.020 * d - 0.040 * g * (1 - 0.6 * uh) + ups - sadit])
    P = dict(
        bare=1, puzo=1.8, sheya1=1, dx=mix(-0.9, 0.0, w) + 0.5 * a - 0.5 * d, look=mix(-0.55, 0.0, w) + 0.30 * gorb(t, on - 0.05, on + 0.45), lookY=-0.18 * gorb(t, on - 0.05, on + 0.45) - 0.25 * gorb(t, DN[0], DN[1] + 0.1),
        tilt=-0.030 + 0.050 * a - 0.035 * g, nod=0.35 * a + 0.9 * gorb(t, on, on + 0.5) + 0.5 * g,
        open=(0.42 + 0.10 * a) * morg(t, 23.78, on + 0.42, at("последний кредит") + 0.05), mouth="smile" if on - 0.05 < t < at("и просит") - 0.05 else "line", furrow=g, browUp=0,
    )
    m = Tyazh(v, "shef", nk, P, svet=svet_komnaty(kt=0.46, fon=0.82), L=(-0.62, -0.42, 0.66), rim=KANT, roll=-1.2 * a + 2.6 * g * (1 - uh))
    # правая рука лежит на договоре и сама толкает его
    kp = np.array([fp[0] - 0.015, fp[1] + 0.150, DZ + 0.052])
    kp = vlerp(kp, (-0.115, -0.50, DZ + 0.045), uh)
    kp = np.asarray(kp) + np.array([0, 0, 0.030]) * sin(pi * uh)
    m.ruki([lezhit(-1, kp, [("press", 0.72), ("relax", 0.28)], (mix(0.34, 0.12, g), -1.0, -0.13), (-0.10, -0.10, 1.0), DZ, pole3=(-1.0, 0.30, -0.35))])
    A = ochki_na_lice(m, P)
    if t >= OFF[0]:
        if "och" not in K._K:
            K._K["och"] = shef1(OFF[0] - 1e-6, kam1(OFF[0]))[1]
        A0 = K._K["och"]
        A = mezhdu(A0, LEZH, io_(t, OFF[0] + 0.1, DN[1] - 0.02))
        c0 = A0[:3, 3] + A0[:3, :3] @ PETLYA * U
        c = vlerp(c0, c0 + np.array([0.045, -0.115, -0.075]), a)
        c = vlerp(c, G3, d) + np.array([0.02, -0.04, 0.0]) * sin(pi * d)
        A[:3, 3] = c - A[:3, :3] @ PETLYA * U
    c = A[:3, 3] + A[:3, :3] @ PETLYA * U
    ps = [("pen", 0.55), ("relax", 0.45)]
    otp = io_(t, DN[1] + 0.02, DN[1] + 0.34)  # отпустил дужку, кисть легла рядом
    fing, back = vlerp((-0.42, 0.15, 0.90), (-0.62, -0.74, -0.16), d), vlerp((0.85, -0.30, 0.42), (0.36, -0.10, 0.93), d)
    r = lezhit(1, (0, 0, 0), ps, fing, back, DZ, pole3=vlerp((0.42, -0.10, -1.0), (1.0, 0.10, -0.62), d), z=2)
    r["W"] = c - shchepot(ps, r["fing"], r["back"], True) + np.array([0, 0, 0.006]) * d
    if otp > 0:
        r["W"] = np.asarray(vlerp(r["W"], (0.215, -0.525, DZ + 0.046), otp)) + np.array([0, 0, 0.016]) * sin(pi * otp)
        r["fing"], r["back"] = un(np.asarray(vlerp(fing, (-0.80, -0.60, -0.10), otp))), un(np.asarray(vlerp(back, (0.16, -0.12, 0.98), otp)))
        r["ps"] = [("pen", 0.55), ("relax", 0.45)] if otp < 0.12 else [("relax", 1.0)]
    m.ruki([r])
    drzh = t >= OFF[0] and otp < 0.12
    m.veshi = OCH.sloi(m.v, A, U, m.z if t < OFF[1] - 0.1 else None, ten=(DZ + 0.006, (-0.62, -0.68, 0.38)) if d > 0.9 else None)
    if t >= OFF[0]:  # снятые очки — перед рукавом, а пальцы поверх дужки; стол закрывает их по их собственной глубине
        gl = proj(m.v, (np.concatenate(OCH.st + OCH.du) * U) @ A[:3, :3].T + A[:3, 3])[1].min() - 0.02
        m.veshi = [(2.4 if drzh else 0.7, f, gl) if z > 0 else (z, f, Z) for z, f, Z in m.veshi]
        if drzh:
            m.veshi.append((2.6, kist_poverh(m, m.arms[-1][0]), gl))
    return m, A


def kist_poverh(m, R):
    """Кисть с манжетой ещё раз, уже поверх вещи, которую она держит."""

    def f(c):
        k = c.getTotalMatrix().getScaleX()
        w, h = int(round(1080 * k)), int(round(1920 * k))
        a = np.zeros((h, w, 4), "u1")
        sf = skia.Surface.MakeRasterDirect(skia.ImageInfo.Make(w, h, skia.kBGRA_8888_ColorType, skia.kPremul_AlphaType), a)
        q = sf.getCanvas()
        q.scale(k, k)
        R.draw(q)
        q.saveLayer(None, skia.Paint(BlendMode=skia.BlendMode.kDstIn))
        for nm in ("hand", "cuff"):
            if nm in R.fill:
                q.drawPath(R.fill[nm], skia.Paint(AntiAlias=True, Style=skia.Paint.kStrokeAndFill_Style, StrokeWidth=float(0.5 * R.sc), StrokeJoin=skia.Paint.kRound_Join))
        q.restore()
        if m.svet and not getattr(m.svet, "umnozh", False):
            m.svet(q, m, "ruka")
        sf.flushAndSubmit()
        if getattr(m.svet, "umnozh", False):
            a = m.svet(a, m, "ruka", k)
        c.save(), c.scale(1 / k, 1 / k)
        c.drawImage(skia.Image.fromarray(a, colorType=skia.kBGRA_8888_ColorType, alphaType=skia.kPremul_AlphaType, copy=True), 0, 0)
        c.restore()

    return f


def gorod(v, soft=2.6):
    return gorod7.okno(v, gorod7.moskva(2.0, False), 5.0, turn=8, zoom=0.80, soft=soft)


def s1(t):
    """Снял очки, положил, сам толкнул договор к тебе."""
    X = Kucha()
    D = K.set_(X, krs=False)
    X.add(K.kreslo(), T_(0, YK, 0))
    M, fp, g = papka_m(t)
    X.add(D["папка"], M)
    X.add(D["ручка"], T_(0.17, F1[1] - 0.02, DZ + 0.003) @ R_("z", 62))
    v = kam1(t)
    tq = kadr(t)
    m = odin(("ш1", tq), lambda: shef1(tq, kam1(tq))[0])
    X.shade = m.ten()
    kino.look(vin=0.36, con=0.20, sat=1.08)
    return [gorod(v), Near((D["pl"], X, v, ((0, -0.6, 1.0), 1.25)), line=0.006, key=111), m.kontakt(111, v, DZ), sloy11(m, 111, v)]


s1.build = K.init

# ------------------------------------------------------------ «на посёлок для миллионеров»: дома встают прямо на плане
RISE = [at("на посёлок") + 0.10 + 0.115 * i for i in range(6)]
VOR = at("миллионеров") + 0.12
C0 = np.array([F1[0], F1[1], DZ + 0.003])


def plan_p(x, y, z=0.0):
    """Точка плана (см, y вниз) в комнате."""
    D = K.init()
    return np.array([C0[0] + (PX + x - 10.5) / 100, C0[1] + (14.85 - PY - y) / 100, C0[2] + D["zl"] + z])


def derevya():
    if "der" in K._K:
        return K._K["der"]
    L_ = [mat2(a, b, d, "0a1c20", "e0ffb8", e, hard=0, hiw=0.5, line=0.35) for a, b, d, e in (("74b45c", "437c44", "1c4038", "5a9c6c"), ("8cc060", "588c44", "284838", "74a86c"), ("569c60", "2f6a4c", "143638", "4a9078"))]
    ST = mat2("9a6c50", "6a4434", "30202a", "180e18", "e0b890", "7a5850", hard=0, line=0.3)
    q = rnd(17)
    T = []
    R = K.doroga()
    for i in range(3, 38, 3):
        for s in (-1, 1):
            T.append((R[i][0] + s * 1.35, R[i][1] + q.uniform(-0.2, 0.2)))
    for i in range(26):
        T.append((q.uniform(0.2, 0.6) if i % 2 else PWD - q.uniform(0.2, 0.6), 0.5 + 14.2 * (i // 2) / 13))
    for i in range(12):
        T.append((1.0 + 1.38 * i, 0.35 + q.uniform(-0.1, 0.1)))
    out = []
    for i, (x, y) in enumerate(T):
        if any(abs(x - a) < 2.8 and abs(y - b) < 2.2 for a, b, _ in DOMA) or abs(y - PHT) < 1.2 and abs(x - PWD / 2) < 3.4:
            continue
        g = Geo()
        h, r = q.uniform(0.011, 0.017), q.uniform(0.0032, 0.0048)
        g.lathe([(0.0009, 0), (0.0007, h * 0.4)], ST, None, 8)
        a = np.linspace(0, pi, 9)
        kr = i % 3 == 0  # каждое третье — круглая крона
        P_ = [(r * (1.25 if kr else 0.80) * sin(b) ** (0.9 if kr else 0.75) * (1 if kr else (1.05 - 0.55 * (1 - cos(b)) / 2)), h * 0.24 + h * (0.52 if kr else 0.86) * (1 - cos(b)) / 2) for b in a]
        g.lathe([(max(0, p), z) for p, z in P_], L_[i % 3], None, 14)
        out.append((g.done(), x, y))
    K._K["der"] = out
    return out


def init2():
    K.init(), derevya()


def s2(t):
    D = K.init()
    X = Heap()
    K.set_(X, krs=False)
    X.add(D["папка"], T_(*C0))
    X.add(D["ручка"], T_(0.17, F1[1] - 0.02, DZ + 0.003) @ R_("z", 62))
    ev = []
    KV = 0.00335
    for (x, y, v), a in zip(DOMA, RISE):
        k = pop(t, a, 0.30, 1.6)
        ev.append((a + 0.12, 0.0012, 3.0))
        if k > 0.01:
            p = plan_p(x, y)
            X.add(D["vil"][DOMA.index((x, y, v))], T_(*p) @ S_(KV * (0.75 + 0.25 * min(k, 1)), KV * (0.75 + 0.25 * min(k, 1)), KV * k))
            X.light((p[0], p[1] - 0.022, p[2] + 0.010), "ffb85c", 0.050, 1.1 * min(k, 1))
    for i, (g, x, y) in enumerate(derevya()):
        a = RISE[0] + 0.55 * (1 - y / PHT) + 0.25 * ((i * 7) % 5) / 5
        k = pop(t, a, 0.26, 2.0)
        if k > 0.01:
            X.add(g, T_(*plan_p(x, y)) @ S_(max(k, 0.01)))
    m = t - VOR
    if m > -0.22:
        z = 0.10 * (1 - in_(t, VOR - 0.22, VOR, 1.8)) if m < 0 else 0.0022 * abs(sin(m * 15)) * exp(-m * 9)
        p = plan_p(PWD / 2 - 0.02, PHT - 0.55)
        X.add(D["vorota"], T_(p[0], p[1], p[2] + z) @ S_(0.0047))
        X.light((p[0], p[1] - 0.04, p[2] + 0.05), "ffd070", 0.09, 0.9)
        ev.append((VOR, 0.004, 4.0))
    u = io_(t, T4, RISE[2])
    w = io_(t, VOR - 0.30, T5 + 0.2)
    q = np.array([0, F1[1] + 1.20, 0])
    E = vlerp(KON[0], tuple(q + [0.018, -1.475, DZ + 0.165]), u)
    A = vlerp(KON[1], tuple(q + [-0.018, -1.232, DZ + 0.034]), u)
    E, A = vlerp(E, tuple(q + [-0.030, -1.478, DZ + 0.082]), w), vlerp(A, tuple(q + [-0.020, -1.235, DZ + 0.053]), w)
    sh = shake(t, ev)
    kino.focus(E, plan_p(PWD / 2, 9.0), near=0.12, far=0.16, rf=15, rn=9, k=0.5)
    kino.look(vin=0.36, con=0.20, sat=1.10)
    return D["pl"], X, (E + sh, A + sh, mix(48, 46, u), mix(0, 1.0, u) * (1 - w)), ((-0.02, F1[1], DZ + 0.03), 0.30), None


s2.build = init2


# ------------------------------------------------------------ «Одобришь, и моё кресло твоё»: вид из этого кресла
TURN = (at("Одобришь") + 0.10, at("моё") + 0.38)
HND = at("Одобришь") + 0.18
SEL = T5 + 0.42  # сел в кресло
TKB = mat2("7282b0", "4a5a8a", "1e284e", "0d1330", "ccd8ff", "5c70a8", hard=0, hiw=0.35, line=0.45)
TKJ = mat2("7a8ab8", "506092", "222c54", "0d1330", "d0dcff", "6074ac", hard=0, hiw=0.3, line=0.45)
RUB = mat2("ffffff", "e2e6f2", "8c94b8", "3a4068", "ffffff", "b0b8dc", hard=0, hiw=0.3, line=0.4)
GAL2 = mat2("e0a878", "b87c5c", "583040", "281420", "ffe0c0", "a86c5c", hard=0, hiw=0.5, line=0.0)
GAL = mat2("9c3a50", "6c2236", "2e1020", "180810", "f0a0a8", "803048", hard=0, hiw=0.5, line=0.4)


def nogi():
    """Колени в синих брюках, низ пиджака, галстук: то, что видишь, опустив глаза. Смотришь в +y."""
    if "ng" in K._K:
        return K._K["ng"]
    g = Geo()
    for s in (-1, 1):
        C0_ = S11d([(0.085 * s, -0.05, 0.585), (0.105 * s, 0.18, 0.600), (0.130 * s, 0.38, 0.612), (0.140 * s, 0.48, 0.600), (0.143 * s, 0.545, 0.530), (0.145 * s, 0.555, 0.40), (0.150 * s, 0.545, 0.10)])

        def f(u, v, s=s, C=C0_):
            k = u * (len(C) - 1)
            i = np.clip(k.astype(int), 0, len(C) - 2)
            c = C[i] + (C[i + 1] - C[i]) * (k - i)[..., None]
            d = np.gradient(C, axis=0)
            d /= np.linalg.norm(d, axis=1, keepdims=True)
            q = d[i]
            a = 2 * pi * v
            up = np.cross(q, np.array([1.0, 0, 0]))
            up = -up / np.linalg.norm(up, axis=-1, keepdims=True)
            sd = np.cross(q, up)
            r = 0.098 - 0.028 * np.clip(u / 0.45, 0, 1) + 0.004 * np.exp(-(((u - 0.52) / 0.05) ** 2))
            str_ = 0.0055 * np.exp(-((np.minimum(a, 2 * pi - a) / 0.10) ** 2)) * np.clip(1.4 - 2 * np.abs(u - 0.35), 0, 1)  # стрелка
            fold = 0.0030 * np.sin(u * 46 + 2.5 * np.cos(a)) * np.clip(np.abs(np.sin(a)), 0, 1) * np.exp(-(((u - 0.10) / 0.16) ** 2)) + 0.0028 * np.sin(u * 60 + 3 * np.cos(a)) * np.exp(-(((u - 0.55) / 0.10) ** 2))
            r = r + str_ + fold
            p = c + up * (np.cos(a) * r)[..., None] + sd * (np.sin(a) * r * 1.05)[..., None]
            return p[..., 0], p[..., 1], p[..., 2]

        grid(g, f, 90, 40, TKB, None, None, cv=True, flip=True)
    for sg in (-1, 1):  # полы пиджака: лежат на бёдрах по бокам, к камере не поднимаются
        def pola(u, v, sg=sg):
            x = sg * (0.060 + 0.150 * u + 0.020 * v)
            y = -0.060 + (0.215 - 0.060 * u) * v
            z = 0.690 - 0.075 * u ** 2.0 + 0.008 * np.sin(7 * u + 5 * v) - 0.010 * v ** 3
            return x, y, z

        grid(g, pola, 20, 24, TKJ, None, None, flip=sg < 0)
        g.tube([(sg * (0.060 + 0.020 * v), -0.060 + 0.215 * v, 0.693 - 0.010 * v ** 3) for v in np.linspace(0, 1, 12)], 0.0035, TKJ, 8)
    K._K["ng"] = g.done()
    return K._K["ng"]


def S11d(P, n=6):
    return K.S11.desk3(P, n)


LAT_ = K.LAT


def chasy_():
    """Стальные часы на запястье, ось — вдоль руки (y)."""
    if "ch" in K._K:
        return K._K["ch"]
    g = Geo()
    a = np.linspace(0, 2 * pi, 40)
    for y in (-0.007, 0.0, 0.007):
        g.tube([(0.0345 * sin(b), y, 0.0285 * cos(b)) for b in a], 0.0036, K.STAL, 10)
    g.lathe([(0, -0.002), (0.018, -0.002), (0.0195, 0.002), (0.0190, 0.007), (0.0165, 0.0085), (0.0160, 0.0070), (0, 0.0070)], K.STAL, T_(0, 0, 0.0300), 30)
    g.lathe([(0.0158, 0.0072), (0, 0.0073)], mat2("2c3c70", "18244c", "0a1028", "060a1c", "ffffff", "304478", hard=0, hiw=1.0, line=0.2), T_(0, 0, 0.0300), 30)
    for an, l in ((30, 0.009), (150, 0.013)):
        g.box((0, l / 2, 0.0378), (0.0014, l, 0.0006), RUB, T_(0, 0, 0) @ R_("z", an))
    K._K["ch"] = g.done()
    return K._K["ch"]


def init3():
    K.init(), nogi(), chasy_()


def s3(t):
    """Ты садишься в кресло шефа: оно поворачивается к окну, внизу вся Москва."""
    D = K.init()
    X = Kucha()
    az = mix(-64, 0, io_(t, *TURN)) + (3.0 * sin((t - TURN[1]) * 7) * exp(-(t - TURN[1]) * 5) if t > TURN[1] else 0)
    lean = io_(t, at("твоё") - 0.10, at("твоё") + 0.35)  # откинулся
    Z = T_(0, -0.05, 0) @ R_("z", az)
    X.add(D["комната"]).add(D["горшок"], T_(-1.25, 0.85, 0.0) @ S_(1.3)).add(D["фикус"], T_(-1.25, 0.85, 0.36) @ S_(0.12))
    X.add(K.kreslo(), Z @ T_(0, -0.26, 0) @ R_("z", 180)).add(nogi(), Z @ T_(0, 0, -0.005 * lean))
    X.light((0.3, 0.9, 1.5), "8f9cff", 2.0, 0.55), X.light((-0.9, -0.5, 1.3), "ffb468", 1.9, 0.75), X.light((1.4, 0.4, 1.6), "ffc890", 1.2, 0.5)
    X.light(tuple((Z @ np.r_[-0.25, 0.10, 1.45, 1])[:3]), "ffd2a0", 1.1, 0.85), X.light((0.0, 0.7, 0.8), "ffb070", 1.3, 0.55)

    def kam(t):
        q = lambda p: (Z @ np.r_[p, 1])[:3]
        sel = out(t, T5 - 0.05, SEL, 1.7)  # опускаешься в кресло: глаза сверху вниз и назад
        n = t - SEL
        pr = 0.018 * sin(n * 17) * exp(-n * 7) if n > 0 else 0  # кресло спружинило
        ru = np.array([sin(t * 2.0), 0, 0.7 * sin(t * 2.7 + 1)]) * 0.0016
        E = q(np.array([0.0, mix(0.10, -0.17, sel) - 0.04 * lean, mix(1.47, 1.235, sel) - 0.02 * lean - pr]) + ru)
        A = q((0.0, mix(1.10, 0.90, sel), mix(1.16, 1.00, sel) + 0.09 * max(lean, 0.5 * io_(t, TURN[0] + 0.2, TURN[1])) - pr * 0.6))
        return E, A, 78, mix(-3.0, 0, io_(t, *TURN)) + 0.3 * sin(t * 1.5)

    v = kam(t)
    d = 1 - out(t, HND - 0.20, HND, 2.0)
    R = []
    for s in (-1, 1):
        q = lambda p: (Z @ np.r_[p, 1])[:3]
        W_ = np.array([s * 0.300, 0.125, 0.750 + 0.16 * d])
        F_ = np.array([-s * 0.05, 1.0, -0.26 + 0.35 * d])
        b = np.array([s * 0.16, 0.22, 1.0])
        rz = Z[:3, :3]
        R.append(Ruka10(cam(v), "maks", q((s * 0.205, -0.20, 1.02)), q((s * 0.330, -0.11, 0.79 + 0.10 * d)), q(W_), [("relax", 0.55), ("press", 0.45)] if d < 0.02 else [("relax", 1.0)], un(rz @ F_), un(rz @ b), left=s < 0, L=(-0.45, 0.35, 0.82), r=(0.060, 0.054, 0.047), kist_=0.92, sc=13.0, rim="8c9cff", warm="ffc987"))
        if s < 0:
            Q = np.eye(4)
            Q[:3, 1] = un(F_)
            Q[:3, 0] = un(np.cross(un(F_), b))
            Q[:3, 2] = np.cross(Q[:3, 0], Q[:3, 1])
            Q[:3, 3] = W_ + un(F_) * 0.004
            X.add(chasy_(), Z @ Q)
    m = Ruki(v, (Z @ np.r_[0, 0.6, 0.9, 1])[:3], R, svet=svet_pov())
    kino.look(vin=0.36, con=0.20, sat=1.10)
    c = (Z @ np.r_[0, 0.35, 0.7, 1])[:3]
    return [gorod7.okno(v, gorod7.moskva(1.0, False), 1.0, turn=12, zoom=0.62, soft=1.2), Near((D["pl"], X, v, (c, 1.0)), line=0.006, key=113), m.sloy(113, v)]


s3.build = init3
SHOTS = [(s1, T3, None), (s2, T4, None), (s3, T5, ("рывок", 0, -30, 0.11))]
TITLES, top = [], (lambda c, t: None)
import baza

TITLES = [(q, min(e, DUR)) for q, e in baza.TITLES if T3 - 0.1 < q[0][1] < DUR - 0.1]

"""23,5–30,3 с: шеф плоским рисунком nightB в объёмном кабинете. Сцены, камера, папка и время — из ../d7/t04m.py; кукла там заменена рисунком (ploskiy.py)."""
import t04m as q
from t04m import *
from lyudi7 import pre
from okno import Layer
from ploskiy import Chel, Kucha, Ochki, U, cam, shchepot, un

FPS_ = FPS
kadr = lambda t: math.floor(t * FPS_ + 1e-4) / FPS_  # человек рисуется один раз на кадр
gorb = lambda t, a, b: sin(pi * cl((t - a) / (b - a))) if a < t < b else 0.0
morg = lambda t, *T: min([1.0] + [min(1.0, abs(t - x) / 0.085) for x in T])  # 1 — глаза открыты
_O = {}


def _once(k, f):
    if k not in _O:
        if len(_O) > 8:
            _O.clear()
        _O[k] = f()
    return _O[k]


def ruka(p, M, q_, sd, ps, dir_, palm, **k):
    """Рука рисунка по суставам позы: запястье, куда пальцы, куда тыльная сторона."""
    R = M[:3, :3] / np.linalg.norm(M[:3, 0])
    return dict(side=sd, W=(M @ np.r_[p.at("wrist." + q_), 1])[:3], ps=ps, fing=un(R @ np.asarray(dir_, "f8")), back=-un(R @ np.asarray(palm, "f8")), left=q_ == "L", **k)


def podborodok(p, M, dz=0.0):
    """Где у позы подбородок: сюда встаёт рисунок."""
    return (M @ headH(p) @ np.array([0, 0.055, -0.118 + dz, 1]))[:3]


def okna(teplo="ffcf9a", holod="6f7cff", niz="1a1030"):
    """Свет кабинета на рисунке: слева тёплая лампа, справа холодное окно, книзу темнее."""
    h = lambda s, a: skia.Color4f(int(s[:2], 16) / 255, int(s[2:4], 16) / 255, int(s[4:], 16) / 255, a).toColor()

    def f(c, m, nm="telo"):
        if nm == "vesh":
            return
        a = m.M.mapPoints([skia.Point(-24, -26), skia.Point(24, 10), skia.Point(0, 12), skia.Point(0, 70)])
        r = skia.Rect.MakeWH(W, H)
        c.drawRect(r, skia.Paint(BlendMode=skia.BlendMode.kSrcATop, Shader=skia.GradientShader.MakeLinear([a[0], a[1]], [h(teplo, 0.14), h(teplo, 0.0), h(holod, 0.07 if nm == "ruka" else 0.10)], [0, 0.5, 1])))
        c.drawRect(r, skia.Paint(BlendMode=skia.BlendMode.kSrcATop, Shader=skia.GradientShader.MakeLinear([a[2], a[3]], [h(niz, 0.0), h(niz, 0.12 if nm == "ruka" else 0.40)], [0, 1])))

    return f


OCH = Ochki()
KANT = ("#c9b8ff", -2.4, 1.6, 0.45)  # холодный край рукава от окна


def ochki_na_lice(m, P):
    """Матрица очков, пока они на носу: те же сдвиги, что у головы в golovy.js."""
    a, dx = P.get("tilt", 0.0), P.get("dx", 0.0)
    x, y = dx, -13.6 + 2.05 - 2
    x, y = x * cos(a) - y * sin(a), x * sin(a) + y * cos(a)
    x, y = x + P.get("hx", 0.0), y + 2 + P.get("nod", 0.0) * 0.9 + P.get("hy", 0.0)
    A = np.eye(4)
    r = m.r * cos(a) - m.up * sin(a)
    A[:3, 0], A[:3, 1], A[:3, 2] = r, m.f, np.cross(r, m.f) if np.cross(r, m.f) @ m.up > 0 else -np.cross(r, m.f)
    A[:3, 3] = m.at(x, y, 0.012)
    return A


PETLYA = np.array([7.3, 0.0, 0.94])  # за что пальцы держат очки: дужка у петли, справа на экране
G3p = np.array(L7(0.245, -3.09, 0.826))  # куда эта петля ложится на столе


def shef3(t, v, M):
    """Шеф за столом. Возвращает его и место очков: пока их держат, они едут ровно за пальцами."""
    g = io_(t, *SLID)
    fp = vlerp((-0.155, -3.12), (-0.015, -3.56), g)
    p = q.pose3(t, M, fp)
    a, d = io_(t, *OFF3), io_(t, *DN3)
    w = io_(t, T3 - 0.1, T3 + 0.4)
    on = at("на пенсию")
    P = dict(
        bare=1, puzo=1.8, sheya1=1, dx=mix(-0.5, 0.0, w) + 0.5 * a - 0.5 * d, look=mix(-0.45, 0.0, w) + 0.30 * gorb(t, on - 0.05, on + 0.45), lookY=-0.18 * gorb(t, on - 0.05, on + 0.45),
        tilt=-0.030 + 0.050 * a - 0.035 * g, nod=0.35 * a + 0.9 * gorb(t, on, on + 0.5) + 0.5 * g,
        open=(0.42 + 0.10 * a) * morg(t, 23.78, on + 0.42, at("последний кредит") + 0.05), mouth="smile" if on - 0.05 < t < at("и просит") - 0.05 else "line",
        furrow=g, browUp=0,
    )
    m = Chel(v, "shef", podborodok(p, M), P, [ruka(p, M, "R", -1, [("press", 1.0)], (-0.20, 1, -0.16), (0, 0.05, -1), pole=(-1, 0.25, -0.55))], svet=okna(), L=(-0.62, -0.42, 0.66), rim=KANT)
    # левая рука: щепоть держит дужку, запястье ставится от неё
    A = ochki_na_lice(m, P)
    if t >= OFF3[0]:
        A0 = t04._D.setdefault("och0", None)
        if A0 is None:
            A0 = t04._D["och0"] = shef3(OFF3[0] - 1e-6, q_kam(OFF3[0]), M)[1]
        A = mezhdu(A0, LEZHAT, io_(t, OFF3[0] + 0.1, DN3[1] - 0.04))
        c0 = A0[:3, 3] + A0[:3, :3] @ PETLYA * U
        c = vlerp(c0, c0 + M[:3, :3] @ np.array([-0.03, 0.135, -0.090]), a)
        c = vlerp(c, G3p, d) + np.array([0.01, -0.05, 0.0]) * sin(pi * d)
        A[:3, 3] = c - A[:3, :3] @ PETLYA * U
    c = A[:3, 3] + A[:3, :3] @ PETLYA * U
    ps = [("pen", 0.55), ("relax", 0.45)]
    r = ruka(p, M, "L", 1, ps, vlerp((0.42, -0.15, 0.90), (0.55, 0.82, -0.10), d), vlerp((0.85, -0.30, -0.42), (0.35, 0.10, -0.93), d), pole=(1, 0.2, -0.8), z=2)
    r["W"] = c - shchepot(ps, r["fing"], r["back"], True) + np.array([0, 0, 0.012]) * d
    m.ruki([r])
    m.veshi = OCH.sloi(m.v, A, U, m.z if t < OFF3[1] - 0.1 else None, ten=(0.800, (-0.62, -0.68, 0.38)) if d > 0.9 else None)
    return m, A


def q_kam(t):
    """Камера сцены за столом — как в черновике."""
    u = io_(t, OFF3[1] - 0.35, SLID[0] + 0.1)
    n = io_(t, T3, OFF3[1])
    z = io_(t, SLID[0] + 0.42, T4 + 0.06)
    E = vlerp(L7(mix(0.16, 0.12, n), mix(-3.66, -3.62, n), 1.33), L7(0.03, -4.02, 1.25), u)
    A = vlerp(L7(0.02, -2.6, mix(1.20, 1.21, n)), L7(0.0, -2.75, 1.08), u)
    E, A = vlerp(E, L7(-0.015, -3.74, 1.30), z), vlerp(A, L7(-0.015, -3.54, 0.80), z)
    return np.asarray(E), np.asarray(A), 38, mix(1.5, 0.0, u)


def s3(t):
    pl = p5.inplace("t4m", (-0.62, -0.68, 0.38))
    X = Kucha()
    cab(X, t)
    tx = V5.atlas()
    seat(X, T_(*L7(SH[0], -2.34, 0)) @ R_("z", 176))
    M = T_(*L7(SH[0], SH[1], 0)) @ R_("z", 180)
    f, h = plate7()
    P = T_(*L7(0.20, -3.40, 0.846)) @ R_("z", 8) @ S_(0.48)
    X.add(h, P).add(f, P)
    g = io_(t, *SLID)
    fp = vlerp((-0.155, -3.12), (-0.015, -3.56), g)
    X.add(V5.folderm(tx), T_(*L7(fp[0], fp[1], 0.794)) @ R_("z", mix(9, -1, g)))
    X.light(L7(-0.50, -3.60, 1.55), "ffd8a8", 1.9, 0.18)
    X.light(L7(1.2, -2.1, 1.7), "8f9cff", 1.6, 0.50)

    v = q_kam(t)
    tq = kadr(t)
    m = _once(("3", tq), lambda: shef3(tq, q_kam(tq), M)[0])
    X.shade = m.ten()
    return [gorod7.okno(v, gorod7.moskva(2.0, False), 6.0, turn=12, zoom=0.72), Near((pl, X, v, (L7(0, -2.9, 1.0), 1.7)), line=0.010, key=91), m.sloy(91, v)]


def mezhdu(A, B, k):
    """Между двумя положениями вещи: место по прямой, поворот по кратчайшей дуге."""
    from scipy.spatial.transform import Rotation, Slerp

    if k <= 0 or k >= 1:
        return A if k <= 0 else B
    R = np.eye(4)
    Z = np.diag([1.0, -1.0, 1.0])  # оси очков — левая тройка: для поворота переворачиваем среднюю
    n = lambda M_: M_[:3, :3] / np.linalg.norm(M_[:3, :3], axis=0) @ Z
    R[:3, :3] = Slerp([0, 1], Rotation.from_matrix([n(A), n(B)]))(k).as_matrix() @ Z
    R[:3, 3] = A[:3, 3] * (1 - k) + B[:3, 3] * k
    return R


def _lezhat():
    """Очки на столе: стоят на нижнем крае оправы и на дужках, лицом к тебе."""
    a, b = math.radians(-24), math.radians(-16)  # развёрнуты к краю стола, запрокинуты
    r = np.array([cos(a), sin(a), 0])
    f0 = np.array([sin(a), -cos(a), 0.0])
    f = f0 * cos(b) - np.array([0, 0, 1.0]) * sin(b)
    A = np.eye(4)
    A[:3, 0], A[:3, 1], A[:3, 2] = r, f, np.cross(r, f)
    if A[2, 2] < 0:
        A[:3, 2] *= -1
    return A


LEZHAT = _lezhat()


# ------------------------------------------------------------ посёлок: шеф склонился над ним и доволен
def s4(t):
    pl, X, v, mid, _ = t04.s4(t)
    X.__class__ = Kucha
    u = io_(t, t04.OPEN[0], q.GATE)
    k = 33.3
    M = T_(0.6, 39.0, -0.793 * k) @ R_("z", 180) @ S_(k)
    tq = kadr(t)

    def sdelay():
        _, _, v0, _, _ = t04.s4(tq)
        e = io_(tq, at("миллионеров"), at("миллионеров") + 0.35)
        u_ = io_(tq, t04.OPEN[0], q.GATE)
        ar = lambda s: dict(w=(s * 0.27, 0.50, 0.845), el=(s, -0.4, -0.2), hand="relax", dir_=(-s * 0.7, 1, -0.08), palm=(0, 0, -1))
        p = seated(kto("shef"), z=0.52, foot=0.35, lean=15 - 2 * e, L=ar(-1), R=ar(1))
        p.look((0.0, 0.95, mix(0.80, 1.02, u_)), 0.8, roll=0)
        P = dict(dx=0.0, look=0.12 * sin(tq * 2.2) * (1 - e), lookY=0.30 * (1 - e), tilt=0.025 * sin(tq * 1.6), nod=1.2 * (1 - e) + 0.5 * gorb(tq, at("миллионеров"), at("миллионеров") + 0.4), open=0.44 * morg(tq, at("для миллионеров") + 0.1),
                 mouth="smile", teeth=1 if tq > at("миллионеров") + 0.08 else 0, by=-0.5 * e, puzo=1.8, sheya1=1)
        arms = [ruka(p, M, n, s_, [("relax", 0.6), ("press", 0.4)], (-s_ * 0.7 * -1 if n == "L" else -0.7, 1, -0.08), (0, 0, -1), pole=(s_, 0.3, -0.5)) for n, s_ in (("R", -1), ("L", 1))]
        return Chel(v0, "shef", podborodok(p, M, -0.050), P, arms, k=k, svet=okna(niz="140c28"), L=(-0.62, -0.42, 0.66), rim=KANT)

    m = _once(("4", tq), sdelay)
    X.light((-10.0, 14.0, 20.0), "ffdcb4", 46.0, 1.15)
    return [Layer((pl, X, v, ((0, 10.0, 4.0), 24.0)), S=2048, key=95), m.sloy(95, v, S=2048)]


s4.build = t04.init4


# ------------------------------------------------------------ «Одобришь, и моё кресло твоё»
SLOGI = [(28.45, 0.55), (28.60, 0.85), (28.76, 0.35), (28.97, 0.35), (29.16, 0.55), (29.31, 0.45), (29.51, 0.55), (29.68, 0.45), (29.87, 0.70), (30.04, 0.60)]


def rech(t, S=SLOGI, w=0.075):
    """Рот на слогах: (середина слога, насколько открыт)."""
    return max([0.0] + [a * max(0.0, 1 - ((t - c - 0.05) / (w * 1.35)) ** 2) for c, a in S])


def kreslo(t):
    r = -180 * io_(t, *TURN9)
    if t > TURN9[1]:
        r -= 5 * sin((t - TURN9[1]) * 9) * exp(-(t - TURN9[1]) * 4)
    return r


def shef5(t, v):
    M = T_(*L7(B9[0], B9[1], 0)) @ R_("z", 172)
    a = rad_(kreslo(t))
    b = np.array(L7(CSET[0] - 0.13 + 0.10 * sin(a), CSET[1] + 0.02 - 0.13 * cos(a), 1.30))
    p = Poza(kto("shef"))
    j = io_(t, TURN9[0] - 0.1, TURN9[1])
    p.spine(3 + 3 * gorb(t, *TURN9), 3 - 3 * j, -6 + 10 * j)
    p.arm("L", own(M, b), el=(-1, -0.5, -0.1), hand="relax", dir_=(-0.75, 0.62, -0.15), palm=(0, -0.05, -1))
    o = io_(t, TURN9[1] - 0.45, TURN9[1] - 0.05)
    dR, pR = vlerp((0, 0.3, -1), (-0.62, 0.78, 0.05), o), vlerp((-1, 0, 0), (-0.25, 0.1, 1), o)
    p.arm("R", vlerp((0.27, 0.10, 0.88), own(M, L7(-0.36, -2.50, 1.10)), o), el=(1, -0.6, -0.5), hand="flat", dir_=dR, palm=pR)
    k = io_(t, TURN9[1] - 0.3, TURN9[1])
    P = dict(ty=78, nogi=126, puzo=1.8, sheya1=1, dx=1.0 * gorb(t, TURN9[0], TURN9[1]), look=0.30 * gorb(t, TURN9[0], TURN9[1]), tilt=0.02 + 0.03 * sin(t * 3.0) - 0.05 * k, nod=0.6 * rech(t) + 0.4 * k,
             talk=rech(t), open=0.44 * morg(t, 28.95, 29.98), browUp=1 if t > at("твоё». Ради") - 0.1 else 0, by=-0.3 * k, mouth="smirk")
    arms = [
        ruka(p, M, "R", -1, [("relax", 1 - o), ("open2", o)], dR, pR, pole=(-1, 0.15, -0.7)),
        ruka(p, M, "L", 1, [("relax", 0.7), ("press", 0.3)], (-0.75, 0.62, -0.15), (0, -0.05, -1), pole=(1, -0.2, -0.5)),
    ]
    return Chel(v, "shef", podborodok(p, M), P, arms, ty=78, svet=okna(), L=(-0.62, -0.42, 0.66), rim=KANT)


def s5(t):
    """Шеф стоит у кресла: поворачивает его к тебе за спинку и показывает — садись."""
    pl = p5.inplace("t4n", (-0.42, -0.82, 0.38))
    X = Kucha()
    cab(X, t)
    seat(X, T_(*L7(CSET[0], CSET[1], 0.0)) @ R_("z", kreslo(t) - 6))
    f = 180 * back(t, FLIP - 0.08, FLIP + 0.18, 1.6)
    a_, h = plate7()
    P = T_(*L7(0.05, -3.50, 0.868)) @ R_("z", -3) @ S_(0.68)
    X.add(h, P).add(a_, P @ R_("x", f))
    k = io_(t, TURN9[1] - 0.45, TURN9[1])
    X.light(L7(0.10, -2.75, 2.7), "ffe2a8", 2.6, 0.15 + 0.7 * k, (0.0, 0.22, -0.97), 0.72)
    X.light(L7(1.7, -1.6, 2.0), "7f8cff", 2.4, 0.55)

    def kam(t):
        u = cl((t - T5) / (DUR - T5))
        z = io_(t, FLIP - 0.35, FLIP + 0.10)
        E = vlerp(L7(mix(0.10, 0.02, u), -4.16, 1.36), L7(0.04, -4.12, 1.30), z)
        A = vlerp(L7(-0.04, -2.4, 1.16), L7(0.02, -2.5, 1.09), z)
        return np.asarray(E), np.asarray(A), 40, mix(1.5, 0.0, u)

    v = kam(t)
    tq = kadr(t)
    m = _once(("5", tq), lambda: shef5(tq, kam(tq)))
    X.shade = m.ten()
    return [gorod7.okno(v, gorod7.moskva(2.0, False), 6.0, turn=12, zoom=0.72), Near((pl, X, v, (L7(0, -2.7, 1.0), 2.2)), line=0.011, key=93), m.sloy(93, v)]


SHOTS, DUR, top, TITLES = [(s3, T3, None), (s4, T4, None), (s5, T5, ("рывок", 0, -30, 0.11))], q.DUR, (lambda c, t: None), []

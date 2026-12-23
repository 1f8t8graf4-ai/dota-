"""К35–К38: Вадим у бокового стекла → его деньги за спиной → педаль и спидометр → машина уходит → зеркало."""
from listy import *
from listy import _K
import mixkit as MX
import night, rooms, wheels
import z1, z2, z3, z4
import sumka as SU
import dengi as DE
import r05, r09, r10
from r10 import CARX, SEATL, SEATS_, bag34, bagpl, cardart, vin

T35 = r10.T35
HITS = (at("А он уже") + 0.34, at("заодно") + 0.02, at("в это втянул") + 0.24)  # ладони в стекло
SAY = (at("Ты меня в") - 0.02, to("это втянул") + 0.06)
T36 = at("Его деньги") - 0.08
REACH = (at("просто протяни") + 0.05, at("протяни руку") + 0.42)
T37 = at("Но тебе обидно") - 0.08
GAS = at("жмёшь на") + 0.02
T37b = at("Получишь завтра") - 0.05
T38 = at("Смотри внимательно: вон") - 0.06
THERE = at("вон он") - 0.05
GONE = at("не увидишь") + 0.10
T39 = at("Завтра отдавать") - 0.06


# ------------------------------------------------------------ окно водителя
HZ = 0.045  # лицо чуть выше середины стекла


def palmP(p, q):
    """Середина ладони: между запястьем и основанием среднего пальца."""
    p.go()
    a, b = BONES[f"finger3-1.{q}"], BONES[f"wrist.{q}"]
    at_ = lambda i: p.g[i] @ p.sk.h[i] + p.o[i]
    return 0.7 * at_(a) + 0.3 * at_(b) - p.low


def vad35(t):
    """Вадим за стеклом: бьёт ладонями, говорит, потом кричит."""
    tx = atlas()
    m = kto("vadim")
    fz = lico(m)[2]
    hit = sum(spring(t, h, 34, 9) * a for h, a in zip(HITS, (1.0, 0.7, 1.0)))
    b = [io_(t, h - 0.24, h - 0.10) * (1 - in_(t, h - 0.09, h, 2.0)) for h in HITS]  # замах
    B_ = max(b)
    hx, hy = 0.006 + 0.006 * sin(t * 1.9), 0.150 - 0.018 * io_(t, SAY[0] - 0.1, SAY[0] + 0.15) + 0.006 * hit
    M = T_(*z1.W0) @ R_("z", -z1.AZ) @ T_(hx, hy, HZ - fz + 0.004 * sin(t * 4.0)) @ R_("z", 180)
    base = T_(*z1.W0) @ R_("z", -z1.AZ)
    p = Poza(m)
    p.spine(5, 3 * sin(t * 1.3), 0)
    sh_ = sin((t - at("вы с Мишей")) * 9.0) * (1 - io_(t, SAY[0] - 0.2, SAY[0])) * io_(t, at("вы с Мишей") - 0.1, at("вы с Мишей") + 0.1)
    p.head(7 * sh_, 2 - 3 * hit, 5 + 2 * sin(t * 1.7))
    pt3 = lambda *q: (base @ np.array([*q, 1.0]))[:3]
    for q, x, z, only in (("L", 0.112, -0.062, (0, 1, 2)), ("R", -0.108, -0.040, (0, 2))):  # его левая — справа для нас
        sg = SIDE[q]
        o = max(b[i] for i in only)
        to_ = own(M, pt3(x, 0.014 + 0.085 * o, z + 0.035 * o))
        grab(p, q, to_, pt=palmP, el=(sg, -0.5, -0.9), hand="wide" if o < 0.4 else "flat", dir_=(sg * 0.16, 0.10 + 0.25 * o, 1), palm=(0, 1, 0.05 - 0.4 * o), reach=0.10)
    say = SAY[0] < t < SAY[1]
    mut = T35 + 0.35 < t < SAY[0] - 0.25
    e = dict(browin=0.75, browdn=0.55 * (not mut), sad=0.35, wide=0.12)
    if say:
        e.update(open=0.26 + 0.22 * abs(sin((t - SAY[0]) * 10.5)), teeth=0.35, squint=0.10)
    elif mut:
        e.update(open=0.05 + 0.13 * abs(sin(t * 8.5)), browup=0.35)
    else:
        e.update(press=0.4)
    return m.mesh(tx, p, {k: Q_(v_, 12) for k, v_ in e.items()}, (0, 0)), M, (hx, hy)


def plV():
    if "p35" not in _K:
        atlas()
        _K["p35"] = kab.place((-0.62, -0.50, 0.60), fog=(58, 88, 168, 80.0, 390.0, 0.38, 60.0))
    return _K["p35"]


def plVw():
    """Тот же свет, но приглушённый ночью: лицо за мокрым стеклом."""
    if "p35w" not in _K:
        import copy

        p = _K["p35w"] = copy.copy(plV())
        p.tn = np.array([0.80, 0.80, 0.94])
    return _K["p35w"]


def s35(t):
    """Дождь, боковое окно, Вадим бьёт в него ладонями; камера ближе на «втянул»."""
    d, who = night.street(), z1.people()
    base = T_(*z1.W0) @ R_("z", -z1.AZ)
    pt3 = lambda *q: (base @ np.array([*q, 1.0]))[:3]
    X = Heap()
    MX.town(X)
    MX.lamplight(X, z1.W0[1], 1)
    night.flow(X, t, seed=9, n=24, hole=(z1.W0[0], 0, 16), eye=(z1.W0[0], 0))
    g, M, (hx, hy) = vad35(t)
    N_ = Heap()
    N_.add(g, M)
    N_.light(pt3(0.42, 0.20, -0.10), "ff3a30", 0.9, 0.60), N_.light(pt3(-0.50, -0.05, 0.36), "ffd08a", 1.1, 0.35), N_.light(pt3(0.05, -0.42, -0.25), "ffb070", 0.60, 0.16)
    FR_ = Heap()
    FR_.add(z1.window(), base)
    FR_.light(pt3(0.05, -0.42, -0.30), "ffb070", 0.60, 0.25)
    j = shake(t, [(h, a, 4.0) for h, a in zip(HITS, (0.0075, 0.005, 0.009))])
    u = cl((t - T35) / (T36 - T35))
    z_ = 0.05 * u + 0.05 * io_(t, SAY[0] - 0.1, SAY[0] + 0.25)
    v = (pt3(j[0], -z1.GY - 0.05 + z_, j[2] + 0.004), pt3(j[0] * 0.4, 0.0, j[2] * 0.4 + 0.006), 27.0, j[1] * 260)
    sd = (pt3(0, 0.2, 0), 1.3)

    def over(c):
        k = c.getTotalMatrix().getScaleX()
        view = go.View(*v[:3], int(round(W * k)), int(round(H * k)), v[3])
        q = [pt3(-0.8, 0, 0.214 + 0.8 * math.tan(rad_(4.5))), pt3(0.8, 0, 0.214 - 0.8 * math.tan(rad_(4.5))), pt3(0.8, 0, -0.186 + 0.8 * math.tan(rad_(2))), pt3(-0.8, 0, -0.186 - 0.8 * math.tan(rad_(2)))]
        x, y, _ = MX.p2(view, k, np.array(q))
        c.save()
        c.clipPath(poly(list(zip(x.tolist(), y.tolist()))), doAntiAlias=True)
        MX.rain(c, view, k, t, n=200, seed=3, near=0.75, a=0.34)
        m = MX.p2(view, k, pt3(hx, 0, HZ - 0.060))  # дыхание на стекле
        f_ = 0.35 + 0.75 * io_(t, SAY[0], SAY[0] + 0.3) * (1 - 0.6 * io_(t, SAY[1], T36 + 0.4)) + 0.25 * abs(sin(t * 2.0))
        c.save()
        c.translate(float(m[0]), float(m[1]) + 70)
        c.scale(0.62 + 0.36 * f_, (0.62 + 0.36 * f_) * 0.66)
        c.drawCircle(0, 0, 270, pt(sh=rad(0, 0, 270, [p6.C_("e6efff", 0.24 * f_), p6.C_("dbe8ff", 0.15 * f_), p6.C_("cfe0ff", 0.0)], [0, 0.55, 1])))
        c.restore()
        for i, h in enumerate(HITS):
            for s_, (x_, z__) in enumerate(((0.112, -0.062), (-0.108, -0.040))):
                if i == 1 and s_:
                    continue
                q_ = MX.p2(view, k, pt3(x_, 0, z__ + 0.03))
                z1.burst(c, float(q_[0]), float(q_[1]), t - h, 5 + 2 * i + s_)
        c.drawPath(poly([(-60, 1250), (300, -80), (440, -80), (60, 1400)]), pt("bcd4ff", 0.045)), c.drawPath(poly([(110, 1500), (520, -80), (560, -80), (150, 1540)]), pt("bcd4ff", 0.040))
        e = [MX.p2(view, k, pt3(hx + a_, 0, HZ + b_)) for a_, b_ in ((-0.031, 0.004), (0.031, 0.004), (0, -0.060), (0, 0.026), (0, -0.025))]
        z1.glassdrops(c, view, k, t, base, keep=[(float(q_[0]), float(q_[1]), w_, h_) for q_, w_, h_ in zip(e, (110, 110, 135, 80, 70), (85, 85, 95, 80, 90))])
        c.restore()

    top = lambda c: c.drawRect(skia.Rect.MakeWH(W, H), pt(sh=rad(540, 820, 1240, [p6.C_("050818", 0.0), p6.C_("050818", 0.0), p6.C_("050818", 0.62)], [0, 0.50, 1])))
    return [Far((d["pl"], X, v, sd), soft=8.0, dim=0.84), Near((plVw(), N_, v, sd), S=2048, line=0.006, key=120), over, Near((who["pl"], FR_, v, sd), line=0.006, key=121), top]


# ------------------------------------------------------------ его деньги за спиной
def back36():
    """Задний диван: гладкая кожа с двумя швами, без стёжки."""
    if "back36" not in _K:
        old = z2.cloth

        def plain(g, f, nu, nv, m, tx=None, name=None, k=836.0, o=None, M=None):
            def f_(U, V):
                P = f(U, V)
                x = (U - 0.5) * 2
                d = sum(np.exp(-(((x - a) / 0.022) ** 2)) for a in (-0.68, -0.30, 0.30, 0.68))
                e = sum(np.exp(-(((x - a) / 0.15) ** 2)) for a in (-0.49, 0.0, 0.49))
                nrm = np.cross(np.gradient(P, axis=0), np.gradient(P, axis=1))
                nrm = nrm / np.maximum(np.linalg.norm(nrm, axis=-1, keepdims=True), 1e-9)
                s = 1.0 if nrm[nu // 2, nv // 2, 2] > 0 or nrm[nu // 2, nv // 2, 1] < 0 else -1.0
                return P + s * nrm * (0.010 * e - 0.012 * d)[..., None]

            return old(g, f_, 120, nv, SEATL, None, None)

        z2.cloth = plain
        z2._Z.pop("b", None)
        try:
            _K["back36"] = z2.back(z1.people()["tx"]), z2._Z["f"]
        finally:
            z2.cloth = old
            z2._Z.pop("b", None)
    return _K["back36"]


def s36(t):
    """Назад через плечо: сумка с карточкой «Вадиму» под плафоном, за ней дождь; твоя рука тянется и не достаёт."""
    d, who = night.street(), z1.people()
    z2.places(who)
    bk, _ = back36()
    B0 = z2.BASE
    pt3 = lambda *q: (B0 @ np.array([*q, 1.0]))[:3]
    X = Heap()
    MX.town(X)
    MX.lamplight(X, -14, 1)
    night.flow(X, t, seed=9, n=24, hole=(-9.0, -4, 14), eye=(-9.0, 0))
    u = cl((t - T36) / (T37 - T36))
    w = io_(t, T36 - 0.05, T36 + 0.55)
    E = vlerp((0.34, -0.92, 0.62), (0.05, -0.80, 0.60 - 0.02 * u), w)
    a = vlerp((0.62, -0.10, 0.34), (0.03, 0.06, 0.225), w)
    v = (pt3(*E), pt3(*a), mix(48, 46, u), mix(-6, 0, w))
    BM = B0 @ T_(-0.02, -0.01, 0.0) @ R_("z", 4)
    N_, TM = bag34(t, BM)
    N_.add(bk, B0)
    N_.light(pt3(0.0, -0.10, 0.80), "ffd9a0", 1.15, 0.62), N_.light(pt3(0.10, 0.55, 0.62), "ff3a34", 0.75, 0.40), N_.light(pt3(-0.7, 0.0, 0.55), "6a9aff", 0.9, 0.35)
    # рука
    k = io_(t, *REACH)
    H_ = Heap()
    m = kto("max")
    p = Poza(m)
    if k > 0.01:
        A = go.View(*v[:3], W, H, v[3])
        p.arm("R", w=(0.10, 0.46, 1.10), el=(1, -0.6, -0.5), hand="wide" if t > REACH[1] - 0.12 else "relax", dir_=(-0.10, 1, 0.12), palm=(-0.30, -0.10, -1))
        g = m.only(m.mesh(atlas(), p), ONLY("R", 0.17), "R17")
        o = tip(m, "R", 3)
        tr = 0.004 * np.array([sin(t * 31), 0, sin(t * 37)]) * io_(t, REACH[1] - 0.1, REACH[1])
        tgt = np.array([0.150, -0.185, 0.300]) + np.array([0.16, -0.50, -0.22]) * (1 - k) + tr
        HM = B0 @ T_(*tgt) @ R_("z", 14) @ R_("x", -6) @ T_(*-o)
        H_.add(g, HM)
        H_.light(pt3(0.0, -0.10, 0.80), "ffd9a0", 1.15, 0.55), H_.light(pt3(-0.6, -0.5, 0.55), "6a9aff", 0.9, 0.35)
    (y0, z0, w0), (y1, z1_, w1) = z2.RW

    def glass(c):
        kk = c.getTotalMatrix().getScaleX()
        view = go.View(*v[:3], int(round(W * kk)), int(round(H * kk)), v[3])
        q = np.array([pt3(-w0, y0, z0), pt3(w0, y0, z0), pt3(w1, y1, z1_), pt3(-w1, y1, z1_)])
        x, y, dd = MX.p2(view, kk, q)
        if (dd < 0.05).any():
            return
        c.save()
        c.clipPath(poly(list(zip(x.tolist(), y.tolist()))), doAntiAlias=True)
        c.drawPaint(pt("0a1434", 0.16))
        MX.rain(c, view, kk, t, n=200, seed=3, near=1.4, a=0.40)
        ax, xx = unit(q[3] + q[2] - q[0] - q[1]), unit(q[1] - q[0])
        F_ = z2.fr(q.mean(0), xx, np.cross(ax, xx), ax)
        for i, (a_, b_, r_, vv, e_) in enumerate(z1._D1[:150]):
            big = i % 7 == 0
            rq = 0.0052 + 0.002 * r_ if big else 0.0014 + 0.0034 * r_**2.2
            Z_ = 0.23 - ((b_ + (0.05 + 0.12 * vv) * t * big) % 1.0) * 0.46
            P = (F_ @ np.array([[(a_ - 0.5) * 1.15, 0, Z_, 1.0], [(a_ - 0.5) * 1.15, 0, Z_ + rq, 1.0]]).T).T[:, :3]
            px, py, _ = MX.p2(view, kk, P)
            q_ = float(py[0] - py[1])
            if q_ < 0.6:
                continue
            c.drawPath(ell(float(px[0]), float(py[0]), q_ * 0.85, q_), pt("d8c8f0", 0.30)), c.drawPath(ell(float(px[0]) - q_ * 0.26, float(py[0]) - q_ * 0.3, q_ * 0.2, q_ * 0.24), pt("ffffff", 0.9))
        c.drawPaint(pt("ff2a34", 0.10, mode="Screen"))
        c.restore()

    def top(c):
        kk = c.getTotalMatrix().getScaleX()
        cardart(c, go.View(*v[:3], int(round(W * kk)), int(round(H * kk)), v[3]), kk, TM)

    sd = (pt3(0, 0, 0.18), 0.75)
    L_ = [Far((d["pl"], X, v, ((-9, -8, 2), 26.0)), soft=6.0, dim=0.80), glass, Near((z2._Z["pl"], N_, v, sd), S=2048, line=0.006, key=122), top]
    if H_.V:
        L_.append(Near((plV(), H_, v, sd), line=0.006, key=123))
    return L_ + [lambda c: vin(c, 0.60, 540, 860, 0.42, 1260, "050818")]


# ------------------------------------------------------------ газ
MP37 = Map((T37, 0.05), (GAS - 0.30, 0.36), (GAS, 0.73), (T37b, 1.65))


def s37a(t):
    """Сверху спидометр, снизу ботинок на педали: прежний кадр, время слов новое."""
    return z3.s3(MP37(t))


def way37(t):
    n = max(0.0, t - T37b + 0.10)
    return 3.2 * n + 7.5 * n * n


def s37b(t):
    """Машина рвёт с места и уходит в дождь; Вадим остаётся на мокрой дороге, руки опускаются."""
    d = night.street()
    X = Heap()
    MX.town(X)
    y = 3.0 + way37(t)
    MX.drive(X, CARX + 0.2, y, roll=-y / 0.35 * 57.3, brake=0.55, squat=1.6 * exp(-2.0 * max(0, t - T37b)))
    MX.lamplight(X, 8, 1)
    night.flow(X, t, seed=9, n=22, hole=(CARX, 8, 44), eye=(CARX, 0), v0=9.0)
    n = t - T37b
    m = kto("vadim")
    VP = np.array([CARX + 0.55, 1.35])
    dn = io_(t, at("завтра. Помучайся") - 0.02, at("завтра. Помучайся") + 0.55)
    A = lambda sg: dict(w=vlerp((sg * 0.44, 0.18, 1.52 + 0.03 * sin(t * 5 + sg)), (sg * 0.245, 0.05, 0.84), dn), el=vlerp((sg, -0.5, -0.9), (sg * 0.35, -1, 0), dn), hand="wide" if dn < 0.4 else "relax", dir_=vlerp((sg * 0.35, 0.2, 1), (0, 0.12, -1), dn), palm=vlerp((-sg * 0.3, 1, 0.1), (-sg, 0.1, 0), dn))
    p = stand(m, L=A(-1), R=A(1), spine=(mix(9, 7, dn), 0, 0), head=(0, mix(-4, 10, dn), 0), gap=0.05)
    M = T_(*VP, 0) @ R_("z", 4)
    X_ = Heap()
    X_.add(m.mesh(atlas(), p, None), M)
    X_.light((CARX + 0.2, y - 3.2, 0.9), "ff3a34", 5.0, 0.8 * exp(-max(0.0, y - 6) * 0.05)), X_.light((CARX + 2.4, 2.0, 3.4), "ffd08a", 5.0, 0.6), X_.light((CARX - 1.8, 0.2, 2.6), "86b0ff", 4.0, 0.45)
    s = shake(t, [(T37b, 0.03, 4.0)])
    k = cl(n / (T38 - T37b))
    E = np.array([CARX + 1.15 - 0.12 * k, -2.55 - 0.45 * k, 1.05 + 0.18 * k]) + s
    a = np.array([CARX + 0.34, 3.0, 1.28]) + s
    v = (E, a, 56, 0.0)

    def over(c):
        kk = c.getTotalMatrix().getScaleX()
        view = go.View(*v[:3], int(round(W * kk)), int(round(H * kk)), v[3])
        for i in range(9):
            b = T37b + 0.02 + 0.13 * i
            q = t - b
            if 0 < q < 0.42 and b < T37b + 1.3:
                yb = 3.0 + way37(b)
                for s_ in (-1, 1):
                    MX.spray(c, view, kk, q, (CARX + 0.2 + 0.78 * s_, yb - 1.6, 0.05), (0.18 * s_, -1, 0.55), n=130, seed=4 + 2 * i + s_, sp=6.5, life=0.42, a=0.75)

    def front(c):
        kk = c.getTotalMatrix().getScaleX()
        view = go.View(*v[:3], int(round(W * kk)), int(round(H * kk)), v[3])
        MX.rain(c, view, kk, t, n=360, seed=5, near=0.6, a=0.45)

    return [Layer((d["pl"], X, v, ((CARX, 5, 1), 15.0)), line=0.02, key=124), over, Near((plV(), X_, v, ((*VP, 0.9), 1.5)), line=0.010, key=125), front]


# ------------------------------------------------------------ зеркало
def rel38(t):
    """На сколько Вадим отстал от зеркала."""
    n = t - T38
    return 3.15 + 0.80 * n + 0.52 * n * n


def s38(t):
    """Боковое зеркало: Вадим бежит за машиной, ноги видны; отстаёт, останавливается; зеркало темнеет — его больше нет."""
    d, who = night.street(), z1.people()
    n = t - T38
    y = 7.0 * n + 1.2 * n * n
    X0, XM = z4.X0, z4.XM
    X = Heap()
    MX.town(X)
    M = MX.drive(X, X0, y, roll=-y / 0.35 * 57.3, brake=0.0, squat=-0.5)
    MX.lamplight(X, y + 8, 1)
    night.flow(X, t, seed=9, n=24, hole=(X0, y, 40), eye=(X0, y), v0=8.0)
    c0 = (M @ np.array([*z4.CE, 1.0]))[:3]
    X.light(c0 + [-1.6, -1.3, 1.0], "ffc27a", 4.0, 0.55)
    k = io_(t, T38, T39)
    s = 0.0009 * np.array([sin(t * 47), 0, sin(t * 61 + 1)])
    E = c0 + vlerp((-0.050, -0.330, 0.045), (-0.018, -0.225, 0.022), k) + s
    a = c0 + vlerp((0.006, 0, -0.034), (0.0, 0.0, -0.026), k)
    v = (E, a, 46.0, mix(2.0, -1.0, k))
    G_ = go.View(E, a, 46.0, W, H, v[3])
    gx, gy, _ = MX.p2(G_, 1.0, c0[None] + z4.EDGE)
    fm = 40.0 - 8.0 * k
    fw = 540 / math.tan(rad_(fm / 2))
    ce = MX.p2(G_, 1.0, c0)
    r_ = rel38(t)
    Em = np.array([XM, 0.0, 1.15])
    aim = unit(np.array([z4.VX * (1 - 0.5 * k), -r_ - 0.6, 0.94 - 1.15]))
    ax, ay = math.atan2(float(ce[0]) - 540, fw), math.atan2(960 - float(ce[1]), fw)
    yaw, pit = math.atan2(aim[0], aim[1]) - ax, math.asin(aim[2]) - ay
    vm = (Em, Em + np.array([sin(yaw) * cos(pit), cos(yaw) * cos(pit), sin(pit)]), fm, v[3] + 0.5 * sin(t * 31) * (1 - k))
    B_ = Heap()
    B_.add(d["low"]).add(d["front"]).add(d["high"]).add(d["street"], T_(0, -(y % night.LY), 0))
    MX.drive(B_, XM - 1.10, -0.70, roll=y / 0.35 * 57.3, brake=0.8, squat=-1.0)
    MX.lamplight(B_, -8, 1)
    for i, (x_, o, kk, p_) in enumerate(((XM + 1.9, 19.0, "sedan", 0), (XM - 3.6, 30.0, "van", 3), (XM + 4.9, 38.0, "sedan", 4))):
        yy = -(o + 0.80 * (r_ - 2.0))
        wheels.car(d["tx"], B_, kk, T_(x_, yy, 0), roll=t * 900, paint=d["pcar"][p_], far=o > 20)
        B_.light((x_, yy + 3.4, 0.7), "fff0c8", 6.0, 0.55)
    # Вадим: бежит, выдыхается, стоит
    m = kto("vadim")
    gone = io_(t, at("Живым ты") - 0.35, at("Живым ты") + 0.25)
    j = int(Q_((n * 1.65) % 1.0, 20) * 20) % 20
    P_ = Heap()
    Mv = T_(XM + z4.VX, -r_, 0.0) @ R_("z", 2.0)
    if gone < 0.5:
        R = dict(w=(0.33 + 0.07 * sin(t * 8.5), 0.10, 1.80), el=(1, -0.3, -0.4), hand="wide", dir_=(0.12 * sin(t * 8.5), 0.10, 1), palm=(0, 1, 0))
        p = shag(m, j / 20, run=True, lean=11, R=R)
        e = dict(open=0.32, sad=0.45, browin=0.7, squint=0.1)
    else:
        q = io_(t, at("Живым ты") + 0.0, at("Живым ты") + 0.6)
        br = 0.5 + 0.5 * sin(t * 7.0)
        a_ = lambda sg: dict(w=(sg * 0.17, 0.27, mix(0.80, 0.68, q)), el=(sg, -0.5, 0.2), hand="flat", dir_=(-sg * 0.1, 0.6, -0.8), palm=(0, -0.7, -0.6))
        p = stand(m, L=a_(-1), R=a_(1), spine=(mix(12, 30, q) + 2 * br, 0, 0), head=(0, -24 * q, 0), gap=0.07)
        e = dict(open=0.12 + 0.10 * br, sad=0.6, browin=0.8)
    P_.add(m.mesh(atlas(), p, e), Mv)
    P_.light((XM - 1.2, -r_ + 1.4, 0.9), "ff3a34", 2.6, 0.55 * (1 - 0.6 * k)), P_.light((XM + 1.5, -r_ - 1.6, 1.9), "ffe0a0", 3.4, 0.75), P_.light((XM - 1.6, -r_ + 0.8, 3.2), "ffd08a", 3.4, 0.40)
    clip = list(zip(gx.tolist(), gy.tolist()))
    g_ = poly(clip)
    dark = io_(t, GONE - 0.16, GONE + 0.16)

    def wet(c):
        kk = c.getTotalMatrix().getScaleX()
        view = go.View(*vm[:3], int(round(W * kk)), int(round(H * kk)), vm[3])
        c.save()
        c.clipPath(g_, doAntiAlias=True)
        x, y_, d_ = MX.p2(view, kk, np.array([XM + z4.VX, -r_, 0.02]))
        if d_ > 0.3:
            w_ = 0.42 * fw / float(d_)
            c.drawPath(ell(float(x), float(y_), w_, w_ * 0.26), pt("060a1c", 0.55, blur=w_ * 0.12))
        c.restore()

    def glass(c):
        kk = c.getTotalMatrix().getScaleX()
        vm_ = go.View(*vm[:3], int(round(W * kk)), int(round(H * kk)), vm[3])
        view = go.View(*v[:3], int(round(W * kk)), int(round(H * kk)), v[3])
        c.save()
        c.clipPath(g_, doAntiAlias=True)
        MX.rain(c, vm_, kk, t, v=(0, 9, 0), n=300, seed=4, near=0.6, a=0.45)
        x0, x1, y0, y1 = min(gx), max(gx), min(gy), max(gy)
        c.drawPaint(pt(sh=lin(float(x0), float(y0), float(x1), float(y1), [p6.C_("7fa4ff", 0.14), p6.C_("7fa4ff", 0.02), p6.C_("0a1030", 0.18)], [0, 0.45, 1])))
        for i, (a_, b_, r0, vv, e_, h_) in enumerate(z4._D4[:110]):
            big = i % 6 == 0
            R0 = (0.0026 + 0.0014 * r0) if big else 0.0006 + 0.0017 * r0**2
            P = np.array([(a_ - 0.5) * 2 * z4.GW, -0.001, (0.5 - (b_ + 0.03 * vv * n * big) % 1.0) * 2 * z4.GH])
            X_, Y_, _ = MX.p2(view, kk, c0[None] + np.array([P, P + [0, 0, R0]]))
            q_, px, py = float(Y_[0] - Y_[1]), float(X_[0]), float(Y_[0])
            if abs(px - float(ce[0])) < 150 and abs(py - float(ce[1])) < 330:
                continue
            c.drawPath(ell(px, py, q_ * 0.92, q_), pt(sh=lin(px, py - q_, px, py + q_, [p6.C_("0a1230", 0.66), p6.C_("33508c", 0.24), p6.C_("e6f0ff", 0.66)], [0, 0.55, 1]))), c.drawPath(ell(px - q_ * 0.28, py - q_ * 0.32, q_ * 0.20, q_ * 0.25), pt("ffffff", 0.95))
        c.drawPaint(pt("03040c", 0.97 * dark))
        c.drawPath(g_, pt("050816", 0.75, 26, blur=9))
        c.restore()
        c.drawPath(g_, pt("0a0e20", 1, 9))
        c.drawPath(g_, pt(sh=lin(float(x0), float(y0), float(x1), float(y1), [p6.C_("cfe0ff", 0.95), p6.C_("5a74b0", 0.7), p6.C_("1a2448", 0.8), p6.C_("ff8a70", 0.8)], [0, 0.35, 0.7, 1]), w=3.2))
        MX.rain(c, view, kk, t, v=(0, 9, 0), n=220, seed=2, near=0.5, a=0.40)
        c.drawRect(skia.Rect.MakeWH(W, H), pt(sh=rad(540, 860, 1260, [p6.C_("050818", 0.0), p6.C_("050818", 0.30 * dark), p6.C_("050818", 0.60 + 0.38 * dark)], [0, 0.48, 1])))

    L_ = [Layer((d["pl"], X, v, (tuple(c0), 3.2)), S=1024, key=126), Layer((d["pl"], B_, vm, ((XM, -6, 2), 14.0)), clip=clip, S=1024, key=127), wet]
    if dark < 0.98:
        L_.append(In((plV(), P_, vm, ((XM + z4.VX, -r_, 1.0), 1.7)), clip, S=1024, line=0.012, key=128))
    return L_ + [glass]


SHOTS = [(s35, T35, None), (s36, T36, ("рывок", 40, 0, 0.12)), (s37a, T37, None), (s37b, T37b, ("рывок", 0, 40, 0.12)), (s38, T38, ("рывок", 30, 0, 0.12))]
DUR = T39


def build():
    night.street(), z1.people(), atlas(), plV(), kto("vadim"), kto("max"), bagpl(), z2.places(z1.people()), back36()


for f_ in (s35, s36, s37a, s37b, s38):
    f_.build = build

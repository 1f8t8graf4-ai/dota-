"""«Завтра», объём, заново. Вадим у окна, сумка, газ, проспект, башня."""
import mixkit
from mixkit import *
import figura as F
import lica as L
import telo as B
import sumka
from go import Far, Near

RUBBER = mat2("232a44", "12162a", "080a16", "030409", "7f92c8", "2a3660", hard=0, hiw=0.7)
LINING = mat2("26283e", "161829", "0a0b16", "040508", "5a6088", "2a3458", hard=0, hiw=0.2)
TRIMC = mat2("8fa4d4", "4a5a88", "1c2444", "0a0e1e", "dfe9ff", "6a86cc", hard=0, hiw=1.0)
DOORM = mat2("2a2438", "171424", "0b0a14", "040408", "a88a90", "3a3050", hard=0, hiw=0.5)
SLEEVE = mat2("4a628f", "2a3b63", "141d3a", "070a1c", "a8c2f2", "4a62a0", hiw=0.9, line=0.7)
CUFF = mat2("f1f5fc", "b9c6e2", "5f6e9c", "26305a", "ffffff", "8fb0f0", hiw=0.4, line=0.7)


_P = {}


def people():
    """Свой лист рисунков для людей: город за ними живёт отдельно."""
    if "pl" not in _P:
        import desk
        from r5 import Place

        tx = Tex(4096, 8200)
        L.drawings(tx, "vadim", L.NIGHT)
        B.drawings(tx, "vadim")
        sumka.drawings(tx)
        sk, skp = desk.plainsky("18264e", "31508c")
        _P["tx"] = tx
        a = _P["a"] = tx.done()
        _P["pl"] = Place(a, np.full((8, 8, 3), 40, "u1"), (-5, 5, 1.0), sk, skp, L=(-0.62, -0.50, 0.60), fog=(58, 88, 168, 80.0, 390.0, 0.38, 60.0))
    return _P

# ------------------------------------------------------------ 1. лицо за стеклом
AZ = 13.0  # куда смотрим, градусы от проспекта
W0 = np.array([-9.0, 0.0, 1.24])  # середина стекла
GY = 0.60  # стекло от камеры
_FR = {}


def window():
    """Проём двери изнутри: потолок, уплотнитель, верх двери. Ноль — середина стекла, камера в −y."""
    if "w" in _FR:
        return _FR["w"]
    g = Geo()
    g.o = 40
    M = T_(0, 0, 0.214) @ R_("y", 4.5)  # крыша идёт наискось
    g.box((0, -0.055, 0.070), (1.6, 0.15, 0.10), LINING, M, ch=0.02)
    g.box((0, -0.012, 0.010), (1.6, 0.045, 0.030), RUBBER, M, ch=0.010)
    g.box((0, 0.012, -0.008), (1.6, 0.012, 0.008), TRIMC, M, ch=0.002)
    g.o = 41
    M = T_(0, 0, -0.196) @ R_("y", -2.0)
    g.box((0, -0.012, 0.0), (1.6, 0.040, 0.030), RUBBER, M, ch=0.010)
    g.box((0, 0.000, 0.016), (1.6, 0.012, 0.007), TRIMC, M, ch=0.002)
    g.o = 42
    g.box((0, -0.090, -0.225), (1.6, 0.13, 0.45), DOORM, M, ch=0.035)
    _FR["w"] = g.done()
    return _FR["w"]


_D1 = rnd(77).random((260, 5))


def glassdrops(c, view, k, t, M, n=120, keep=()):
    """Капли на стекле: лежат в плоскости окна, часть стекает. M — матрица окна, keep — глаза и рот."""
    for i, (a, b, r, v, e) in enumerate(_D1[:n]):
        big = i % 6 == 0
        R_d = (0.0024 + 0.0012 * r) if big else 0.0007 + 0.0017 * r**2.2
        x = (a - 0.5) * 0.34
        z = 0.225 - ((b + (0.05 + 0.10 * v) * t * big) % 1.0) * 0.44
        P = (M @ np.array([[x, 0, z, 1.0], [x, 0, z + R_d, 1.0], [x, 0, z + 0.03 + 0.05 * e, 1.0]]).T).T[:, :3]
        X, Y, d = p2(view, k, P)
        if d[0] < 0.05:
            continue
        q = float(Y[0] - Y[1])
        px, py = float(X[0]), float(Y[0])
        if any(((px - a_) / b_) ** 2 + ((py - c_) / d_) ** 2 < 1 for a_, c_, b_, d_ in keep):
            continue
        if big:  # след
            c.drawPath(L.taper([(px, py), (px + q * 0.6 * sin(i), (py + float(Y[2])) / 2), (float(X[2]), float(Y[2]))], [q * 1.3, q * 0.8, 0.3], 10), pt("c4d6ff", 0.15))
        w = 0.80 + 0.35 * e
        D = kit.curve([(px, py - q * 1.15), (px + q * w * 0.72, py - q * 0.2), (px + q * w * 0.80, py + q * 0.55), (px, py + q), (px - q * w * 0.80, py + q * 0.55), (px - q * w * 0.72, py - q * 0.2)], True)
        c.drawPath(D, pt(sh=lin(px, py - q, px, py + q, [C("0a1230", 0.70), C("33508c", 0.28), C("dfe9ff", 0.62)], [0, 0.55, 1])))
        c.drawPath(ell(px - q * 0.26, py - q * 0.30, q * 0.17, q * 0.21), pt("ffffff", 0.95))


HIT = (0.07, 1.42)  # оба раза ладонью в стекло


def step(t, *q):
    """Рисунок меняется по времени: (с, имя)."""
    return [n for a, n in q if t >= a - 1e-9][-1]


def act1(t):
    """Вадим бьёт в стекло, кричит, просит, потом косится на заднее сиденье."""
    br = sin(2 * pi * t * 0.62)
    hit = sum(spring((t - h) * 30, 0, 1.0, 0.24) * a for h, a in zip(HIT, (1.0, 0.6)) if t >= h)
    d0 = 0.060 * (1 - in_(t, 0.0, HIT[0], 1.6))
    b = io_(t, 1.12, 1.28) * (1 - in_(t, 1.30, HIT[1], 1.8))  # замах второй раз, одной рукой
    look = io_(t, 2.30, 2.52)
    p = dict(
        head=(0.004 + 0.003 * sin(t * 1.7) + 0.006 * look, 0.120 + 0.030 * (1 - io_(t, 0, 0.12)) + 0.010 * io_(t, 0.62, 1.0) - 0.012 * io_(t, 1.28, 1.44) * (1 - io_(t, 1.7, 2.1)) - 0.004 * hit, 0.066 + 0.0035 * br - 0.005 * hit - 0.004 * look),
        yaw=-7.0 + 5.0 * io_(t, 0.55, 0.95) - 4.0 * io_(t, 1.25, 1.45) + 13.0 * look,
        nod=3.0 - 4.0 * io_(t, 0.0, 0.10) * (1 - io_(t, 0.45, 0.75)) + 3.0 * io_(t, 0.8, 1.2) * (1 - io_(t, 1.3, 1.45)) + 2.0 * look,
        tilt=5.0 - 3.0 * io_(t, 0.55, 1.0) + 4.0 * io_(t, 1.6, 2.1),
        eyes=step(t, (0, "yell"), (0.52, "plea"), (0.98, "half"), (1.02, "shut"), (1.09, "half"), (1.13, "plea"), (1.36, "yell"), (1.64, "plea"), (2.28, "half"), (2.32, "side")),
        mouth=step(t, (0, "callM"), (0.05, "yellM"), (0.44, "callM"), (0.56, "talkM"), (0.64, "shutM"), (1.34, "callM"), (1.42, "yellM"), (1.58, "talkM"), (1.68, "shutM"), (1.92, "talkM"), (2.04, "shutM")),
        jaw=3.5 + 5.0 * io_(t, 0.02, 0.10) - 7.5 * io_(t, 0.42, 0.62) + 5.5 * io_(t, 1.32, 1.44) - 5.5 * io_(t, 1.56, 1.70) + 1.5 * io_(t, 1.88, 1.94) * (1 - io_(t, 1.98, 2.06)),
        L=(-0.104, -0.036 + 0.010 * d0 / 0.06 - 0.010 * io_(t, 2.35, 2.9), 6.0),
        R=(0.106, -0.084 + 0.012 * d0 / 0.06 + 0.034 * b - 0.006 * io_(t, 1.6, 2.6), -9.0 - 6 * b),
        dL=d0, dR=d0 + 0.075 * b, fog=0.55 + 0.75 * io_(t, 0.10, 0.40) * (1 - io_(t, 0.7, 1.5)) + 0.5 * io_(t, 1.42, 1.7) * (1 - io_(t, 2.0, 2.8)))
    return p


def burst(c, x, y, u, seed, n=22, r=150):
    """Вода слетает со стекла от удара ладонью."""
    if not 0 <= u < 0.34:
        return
    q = rnd(seed)
    k = out(u, 0, 0.34, 2)
    for i in range(n):
        a, v, w = 2 * pi * (i + q.random()) / n, q.uniform(0.6, 1.5), q.uniform(3, 8)
        d0, d1 = r * (0.55 + 0.75 * v * max(0.0, k - 0.16)), r * (0.62 + 0.85 * v * k)
        ca, sa = cos(a), sin(a)
        c.drawPath(L.taper([(x + ca * d0, y + sa * d0 * 1.1), (x + ca * d1, y + sa * d1 * 1.1 + 60 * u * u)], [0.5, w], 6), pt("dcebff", 0.75 * (1 - k) ** 0.7))


def s1(t, pose=None, cam=None, hits=None, pod=None):
    """cam — (сдвиг глаза x, y, z, угол); hits — [(когда, сила, длина, руки «LR»)]; pod(c, view, k, pt3) — что прижато к стеклу поверх капель."""
    d, who = night.street(), people()
    tx = who["tx"]
    base = T_(*W0) @ R_("z", -AZ)  # всё у окна повёрнуто вместе с камерой
    pt3 = lambda *v: (base @ np.array([*v, 1.0]))[:3]
    X = Heap()
    town(X)
    lamplight(X, W0[1], 1)
    night.flow(X, t, seed=9, n=24, hole=(W0[0], 0, 16), eye=(W0[0], 0))
    p = dict(head=(0.004, 0.120, 0.066), yaw=-7.0, nod=3.0, tilt=5.0, eyes="plea", mouth="callM", jaw=3.5, L=(-0.104, -0.036, 6.0), R=(0.106, -0.084, -9.0), dL=0.0, dR=0.0, fog=0.6)
    p.update(act1(t) if pose is None else pose)
    hx, hy, hz = p["head"]
    N_ = Heap()
    H_ = base @ T_(hx, hy, hz) @ R_("z", p["yaw"]) @ R_("x", p["nod"]) @ R_("y", p["tilt"])
    N_.add(L.head(tx, "vadim", p["eyes"], p["mouth"], p["jaw"]), H_)
    N_.add(B.bust(tx, "vadim"), base @ T_(hx * 0.6, hy + 0.034, hz + 0.002) @ R_("x", 9) @ R_("y", p["tilt"] * 0.35))
    P_ = base @ T_(hx * 0.6, hy, hz) @ R_("z", 180)
    g = Geo()
    for s, (px, pz, a), dd in ((1, p["L"], p["dL"]), (-1, p["R"], p["dR"])):
        w = np.array([-(px - hx * 0.6), hy - 0.044 - dd, pz - hz - 0.080])
        B.palm(tx, g, s, w, (sin(rad_(-a)), 0.16, cos(rad_(a))), (0, -1, 0), yg=hy - 0.004 - dd, suit=SLEEVE, cuff=CUFF)
    N_.add(g.done(), P_)
    N_.add(window(), base)
    N_.light(pt3(0.42, 0.20, -0.10), "ff3a30", 0.9, 0.7)  # стоп-сигнал справа
    N_.light(pt3(-0.50, -0.10, 0.36), "ffd08a", 1.1, 0.15)  # фонарь слева
    N_.light(pt3(0.05, -0.42, -0.30), "ffb070", 0.60, 0.12)  # приборы
    j = shake(t, [(HIT[0], 0.0065, 4.0), (HIT[1], 0.0045, 3.6)] if hits is None else [h[:3] for h in hits])
    z_ = 0.035 * (1 - io_(t, 0.0, 2.6))  # камера понемногу подъезжает
    v = (pt3(j[0], -GY - z_ + 0.012, j[2]), pt3(j[0] * 0.4, 0.0, j[2] * 0.4), 24.0, j[1] * 260)
    if cam is not None:
        x_, y_, zz, f0 = cam
        v = (pt3(j[0] + x_, -GY + y_, j[2] + zz), pt3(j[0] * 0.4 + x_, 0.0, j[2] * 0.4 + zz), f0, j[1] * 260)
    sd = (pt3(0, 0.2, 0), 1.3)

    def over(c):
        k = c.getTotalMatrix().getScaleX()
        view = View(*v[:3], int(round(W * k)), int(round(H * k)), v[3])
        q = [pt3(-0.8, 0, 0.214 + 0.8 * math.tan(rad_(4.5))), pt3(0.8, 0, 0.214 - 0.8 * math.tan(rad_(4.5))), pt3(0.8, 0, -0.186 + 0.8 * math.tan(rad_(2))), pt3(-0.8, 0, -0.186 - 0.8 * math.tan(rad_(2)))]
        x, y, _ = p2(view, k, np.array(q))
        c.save()
        c.clipPath(poly(list(zip(x.tolist(), y.tolist()))), doAntiAlias=True)
        rain(c, view, k, t, n=200, seed=3, near=0.75, a=0.34)
        m = p2(view, k, pt3(hx + 0.004, 0, hz - 0.060))  # дыхание на стекле
        c.save()
        c.translate(float(m[0]), float(m[1]) + 40)
        f_ = p["fog"]
        c.scale(0.72 + 0.40 * f_, (0.72 + 0.40 * f_) * 0.72)
        c.drawCircle(0, 0, 270, pt(sh=rad(0, 0, 270, [C("e6efff", 0.22 * f_), C("dbe8ff", 0.15 * f_), C("cfe0ff", 0.0)], [0, 0.55, 1])))
        c.restore()
        for i, (h, w_) in enumerate(zip(HIT, ("LR", "R")) if hits is None else [(h[0], h[3]) for h in hits]):
            for s_, (px, pz, _), on in ((0, p["L"], "L" in w_), (1, p["R"], "R" in w_)):
                if on:
                    q_ = p2(view, k, pt3(px, 0, pz + 0.01))
                    burst(c, float(q_[0]), float(q_[1]), t - h, 5 + 2 * i + s_)
        # отблеск салона на стекле
        c.drawPath(poly([(-60, 1250), (300, -80), (440, -80), (60, 1400)]), pt("bcd4ff", 0.045))
        c.drawPath(poly([(110, 1500), (520, -80), (560, -80), (150, 1540)]), pt("bcd4ff", 0.040))
        f3 = lambda x_, y_, z_: (H_ @ np.array([x_, y_, z_, 1.0]))[:3]
        e = [p2(view, k, f3(*q_)) for q_ in ((-0.031, -0.08, 0.004), (0.031, -0.08, 0.004), (0, -0.085, -0.056), (0, -0.08, 0.022), (0, -0.10, -0.02))]
        glassdrops(c, view, k, t, base, keep=[(float(q_[0]), float(q_[1]), w_, h_) for q_, w_, h_ in zip(e, (105, 105, 130, 70, 60), (75, 75, 95, 80, 90))])
        if pod is not None:
            pod(c, view, k, pt3)
        c.restore()
        c.drawRect(skia.Rect.MakeWH(W, H), pt(sh=rad(540, 820, 1240, [C("050818", 0.0), C("050818", 0.0), C("050818", 0.62)], [0, 0.50, 1])))

    return [Far((d["pl"], X, v, sd, None), soft=8.0, dim=0.84), Near((who["pl"], N_, v, sd, None), S=2048), over]


SHOTS = [(s1, 0.0, None)]
TITLES = [([("«Макс!»", 0.0)], 0.68), ([("Это", 0.72), ("Вадим,", 1.14)], 1.70), ([("твой", 1.73), ("лучший", 2.01), ("|друг", 2.47)], 3.05)]
DUR = 3.05

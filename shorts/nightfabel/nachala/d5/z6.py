"""Кадры 7 и 8 «Завтра»: из твоего кабинета видно пол-Москвы, из кабинета шефа — вторую половину. Время — как в записи «b»."""
import mb
from kab import *
from kab import _K, boss as bossroom
import figura as F

Q = mb.Q
T6, T7 = Q["из"], Q["из2"] - 0.02
O6, O7 = mb.O6, mb.O7
END = 20.0


def rot(E, yaw, pitch, d=10.0):
    return E + d * np.array([sin(rad_(yaw)) * cos(rad_(pitch)), cos(rad_(yaw)) * cos(rad_(pitch)), sin(rad_(pitch))])


def mine6(t):
    """Жалюзи вверх, город темнеет внизу, на «видно» загорается весь."""
    if "p6" not in _K:
        _K["p6"] = place((-0.42, 0.62, 0.55))
        _K["p6d"] = place((-0.42, 0.62, 0.55))
    d = night.street()
    X = Heap()
    X.add(d["low"]).add(d["street"]).add(d["high"])
    night.flow(X, t, seed=9, n=42, y0=190, ahead=430, eye=(64, -900))
    u = t - T6
    p = 1 - (1 - cl(u / 0.62)) ** 3
    w = io_(t, T6 + 0.45, T7)
    up = cl((t - T7 + 0.20) / 0.20) ** 2.4  # вверх, сквозь потолок
    E = O6 + np.array([mix(0.35, 0.02, p) - 0.05 * w, mix(-7.6, -3.10, p) + 0.42 * w, mix(2.05, 1.62, p) + 0.03 * w + 2.35 * up])
    a = rot(E, mix(2.0, -5.0, p) + 1.5 * w, mix(-2.0, -9.5, p) - 0.8 * w + 46 * up)
    s = 0.0022 * np.array([sin(t * 31), 0, sin(t * 43 + 1)]) * (1 - w)
    v = (E + s, a, 58, 1.2 * (1 - p))
    on = t - Q["видно"]
    ra = 0.0 if on < 0 else 2700 * (1 - (1 - cl(on / 0.62)) ** 1.7) + 1
    lit = cl(on / 0.5)
    N_ = Heap()
    N_.add(mine(), T_(*O6))
    N_.add(blinds([cl(out(t, T6 + 0.20 + 0.07 * q, T6 + 0.86 + 0.07 * q, 2.4) - 0.03 * max(0, sin((t - T6 - 0.80 - 0.07 * q) * 16)) * exp(-max(0, t - T6 - 0.80) * 7)) for q in (1, 0, 2)]), T_(*O6))
    L6 = lambda *q: O6 + np.array(q)
    N_.light(L6(0.55, -1.45, 1.12), "ffcf8c", 1.45, 0.85)  # лампа
    N_.light(L6(-0.30, -1.75, 1.05), "8fd8ff", 0.95, 0.42)  # экран
    N_.light(L6(-0.6, 0.6, 2.4), "8fb4ff", 6.5, 0.34)
    if lit > 0:
        N_.light(L6(0.0, 0.5, 0.9), "ffb457", 5.2, (0.62 + 0.35 * exp(-max(0, on - 0.25) * 4)) * lit)

    def glass(c):  # отражение лампы и полоски света в стекле
        k = c.getTotalMatrix().getScaleX()
        view = View(*v[:3], int(round(W * k)), int(round(H * k)), v[3])
        x, y, dd = p2(view, k, np.array([L6(0.78, 0.02, 1.36), L6(-0.52, 0.02, 1.02)]))
        if dd.min() > 0.3:
            r = 0.05 * 1080 / dd[0]
            c.drawCircle(x[0], y[0], 5.2 * r, pt("ffcf8c", 0.10 * (1 - 0.6 * lit), blur=2.4 * r))
            c.drawCircle(x[0], y[0], 1.3 * r, pt("ffe6b0", 0.30 * (1 - 0.6 * lit), blur=0.5 * r))

    return [Far((d["pl"], X, v, (tuple(O6 + np.array([0, 60, -40])), 150.0)), soft=0.0, over=glass, grade=wave(ra)), Near((_K["p6"], N_, v, (L6(0, -1.4, 1.2), 2.6)), line=0.016, key=62)]


def boss7(t):
    """Сквозь перекрытие вверх: шторы расходятся, шеф в кресле поднимает сигару, загорается вторая половина."""
    if "p7" not in _K:
        _K["p7"] = place((-0.46, 0.60, 0.56))
    K = river.place()
    X = Heap()
    X.add(K["low"]).add(river.kreml(True)).add(river.bridge(True)).add(river.boat(), T_(-46 + 5.0 * (t - T7), 74, 0))
    u = t - T7
    p = 1 - (1 - cl(u / 0.34)) ** 2.6
    w = io_(t, T7 + 0.2, END + 0.5)
    E = O7 + np.array([-0.30 + 0.16 * w, -5.05 + 0.62 * w, mix(-0.34, 1.60, p) - 0.02 * w])
    a = rot(E, 1.0 + 1.2 * w, mix(38, -6.4, p) + 0.6 * w)
    v = (E, a, 46, 0)
    on = t - Q["вторую"] - 0.02
    ra = 0.0 if on < 0 else 2700 * (1 - (1 - cl(on / 0.75)) ** 1.6) + 1
    lit = cl(on / 0.6)
    N_ = Heap()
    L7 = lambda *q: O7 + np.array(q)
    N_.add(bossroom(), T_(*O7))
    N_.add(curtains(io_(t, Q["кабинета2"] + 0.12, Q["шефа"] + 0.40) ** 0.85, t), T_(*O7))
    sw = 20 - 10 * io_(t, Q["шефа"], Q["половину"] + 0.7) + 1.2 * sin(t * 1.4)
    M = T_(*L7(0.36, -2.02, 0.0)) @ R_("z", sw)
    N_.add(chair(), M)
    lift = io_(t, Q["вторую"] - 0.10, Q["половину"] + 0.20)
    A_ = [(-1, vlerp((-0.46, 0.20, 1.130), (-0.375, 0.30, 1.40), lift), (-0.1, 1 - 0.3 * lift, 0.15 + 0.8 * lift), (-0.3, 0, 1), "two", (1.0, -0.4, -0.3)), (1, (0.43, 0.24, 1.13), (0.1, 1, 0.1), (0.3, 0, 1), "relax", (1.0, -0.4, -0.3))]
    U, H_ = F.person(N_, M @ T_(0, -0.10, -0.17), "black", "grey", A_, leg=False, bottom=0.90, tilt=-5, turn=7 * sin(t * 1.0) + 9)
    c0 = vlerp((-0.472, 0.297, 1.155), (-0.385, 0.375, 1.470), lift)
    dr = un(vlerp((-0.75, 0.55, 0.50), (-0.55, 0.42, 0.72), lift))
    g = Geo()
    g.tube([c0, c0 + dr * 0.105], 0.0115, CIGK, 10)
    g.tube([c0 + dr * 0.105, c0 + dr * 0.120], 0.0122, FIREK, 10)
    N_.add(g.done(), U)
    tip = (U @ np.array([*(c0 + dr * 0.128), 1.0]))[:3]
    N_.light(tip, "ff8a3c", 0.5, 0.8)
    N_.light(L7(-0.51, -3.24, 1.03), "ffe6b0", 1.15, 1.35)
    N_.light(L7(-0.45, -3.55, 1.30), "ffd9a0", 1.7, 0.55)
    N_.light(L7(-1.6, -2.6, 3.1), "ffc487", 4.2, 0.62)
    if lit > 0:
        N_.light(L7(0.1, 0.4, 1.5), "ffb04e", 4.6, (0.80 + 0.5 * exp(-max(0, on - 0.3) * 4)) * lit)

    def smoke(c):  # дым сигары: тонкая лента, а не шарики
        k = c.getTotalMatrix().getScaleX()
        view = View(*v[:3], int(round(W * k)), int(round(H * k)), v[3])
        n = 34
        h = np.linspace(0, 1, n)
        P = np.stack([tip[0] + 0.012 * np.sin(h * 9 - t * 3.2) * h + 0.035 * np.sin(h * 4.2 - t * 1.7) * h * h + 0.05 * h * h, tip[1] + 0 * h, tip[2] + 0.62 * h], 1)
        x, y, dd = p2(view, k, P)
        if dd.min() < 0.3:
            return
        s = 1080 / (2 * math.tan(rad_(23)) * dd[0])
        for al, wd, bl in ((0.20, 0.034, 5.0), (0.42, 0.011, 1.4)):  # лента одним мазком: без узелков на стыках
            f = skia.Paint(ImageFilter=skia.ImageFilters.Blur(bl, bl))
            c.saveLayer(None, f)
            for i in range(n - 1):
                q = [wd * s * (0.30 + 1.6 * h[j]) for j in (i, i + 1)]
                p_ = pt("d5e2ff", al * (1 - h[i]) ** 1.1 * cl(i / 2 + 0.3))
                p_.setAntiAlias(False)
                c.drawPath(poly([(x[i] - q[0], y[i]), (x[i] + q[0], y[i]), (x[i + 1] + q[1], y[i + 1]), (x[i + 1] - q[1], y[i + 1])]), p_)
            c.restore()

    return [Far((K["pl"], X, v, ((0, 110, 20), 210.0)), soft=0.0, grade=wave(ra, (430, 1050))), Near((_K["p7"], N_, v, (L7(0, -2.4, 1.0), 2.8)), line=0.016, key=72), smoke]


SHOTS = [(mine6, T6, None), (boss7, T7, None)]
TITLES = [
    ([("Из", Q["из"]), ("твоего", Q["твоего"]), ("|кабинета", Q["кабинета"])], Q["видно"] - 0.03),
    ([("видно", Q["видно"]), ("|пол-Москвы.", Q["пол-москвы"])], Q["из2"] - 0.10),
    ([("Из", Q["из2"]), ("кабинета", Q["кабинета2"]), ("|шефа —", Q["шефа"])], Q["вторую"] - 0.03),
    ([("вторую", Q["вторую"]), ("|половину.", Q["половину"])], END),
]
DUR = END

"""«Шесть килограммов»: сумка на весах — пачки улетают — коридор — лист бумаги — чаши — узнай себе цену."""
from base import *
import car, scales as K, ward

Q = frames("c")
O = (W / 2, K.TABLE)  # начало координат весов на экране

# ------------------------------------------------------------ деньги на весах
OUT = [Q["ты"] - 6 + 6.2 * i for i in range(7)]  # пачки вылетают по одной


def swing(f, t0, a, b, tau=7.0, w=0.62):
    """Стрелка перелетает и успокаивается."""
    if f < t0:
        return a
    t = f - t0
    return b + (a - b) * math.exp(-t / tau) * cos(t * w)


def kilos(f):
    v = swing(f, Q["весят"] - 3, 0.0, 6.0, 7.5, 0.55)
    for i, t in enumerate(OUT):
        v -= 6.0 / len(OUT) * (1 - math.exp(-max(0, f - t) / 3.0) * cos(max(0, f - t) * 0.8)) if f > t else 0
    return max(-0.15, v)


def fly(c, f):
    """Пачки поднимаются из сумки и уходят вправо вверх."""
    for i, t in enumerate(OUT):
        u = (f - t) / 17
        if not 0 < u < 1.35:
            continue
        x0 = (-150, 60, -40, 120, -110, 20, -60)[i]
        x = x0 + 260 * u**1.5 + 900 * max(0, u - 0.35) ** 1.6
        y = 40 - 760 * out(u, 0, 1, 2) - 700 * u**2
        with at(c, x, y, 0.95 + 0.7 * u, -10 + (70 if i % 2 else -80) * u):
            c.translate(-150, -80)
            car.bundle(c, 46, ink=("b5302f", "2b4fb8")[i % 2])


def bill(c, f, x, y, s, r, sy):
    """Одна купюра в воздухе."""
    with at(c, x, y, s, r, s * sy):
        c.drawPath(rr(-143, -58, 296, 130, 6), pt("140a3a", 0.26, blur=7))
        put(c, "bill", 300, 132, car.note, -150, -66, 3.0)
        c.drawPath(poly([(40, -66), (150, -66), (150, 66), (-20, 66)]), pt("1d4a6a", 0.18))


def loaded(c, f):
    """Сумка на чаше."""
    a = Q["весят"]
    p1, p2 = Q["скоро"], Q["последней"]
    x, y, z = path([(0, 838, 846, 2.02), (a - 7, 838, 836, 2.10), (a + 9, 566, 760, 1.03), (p1 - 6, 560, 740, 1.06), (p1 + 12, 640, 800, 1.24), (p2 - 4, 660, 790, 1.30), (p2 + 12, 790, 640, 1.72), (Q["и"], 800, 620, 1.78)], f)
    fall = 260 * max(0, 1 - f / 3.0) ** 1.4 if f < 3 else 0
    hit = max(0, f - 3)
    d = 46 * (1 - math.exp(-hit / 3) * cos(hit * 0.7)) if f > 3 else 0
    gone = sum(f > t for t in OUT)
    d = mix(d, 4, cl(gone / len(OUT)))
    sq = 0.10 * math.exp(-hit / 3.2) * cos(hit * 0.9) if f > 3 else 0
    with at(c, W / 2, H / 2, z):
        c.translate(-x, -y)
        put(c, "day", W + 1800, 3300, lambda q: (q.translate(900, 900), K.day(q)), -900, -900, 0.5)
        with at(c, *O):
            K.body(c)
            K.needle(c, kilos(f))
            K.pan(c, -1, -d * 0.8)
            K.pan(c, 1, d)
            yy = K.pan_y(d) - 4
            k6 = back(f, Q["шесть"], Q["шесть"] + 11, 1.6) * (1 - k01(f, p1 + 4, p1 + 10))
            if k6 > 0:
                tx, ty = K.ray(6, K.R1 + 6)
                with at(c, tx + 74, ty - 92, k6, 6):
                    obj(c, rr(-172, -70, 344, 138, 26), lin(0, -70, 0, 68, ["fff09a", "ffc23c"]), line="4a1f4a", lw=8)
                    c.drawPath(poly([(-90, 60), (-40, 60), (-86, 112)]), pt("ffc23c"))
                    text(c, "6 КГ", 0, 38, 116, RUBIK(900), pt("4a1f4a"))
            with at(c, K.PX, yy - fall, 0.445, 0):
                with at(c, 0, 0, 1 + sq, 0, (1 - sq) / (1 + sq)):
                    c.translate(0, -572)
                    car.bag(c, f, -40, -30, 3 if f > 3 else -30, 13, ("", "600 000 $"), gone=gone, mid=lambda q: fly(q, f))
            if f > 3:
                for g in (-1, 1):  # пыль от удара
                    u = cl(hit / 12)
                    if u < 1:
                        for i in range(3):
                            c.drawPath(ell(K.PX + g * (190 + 70 * u + 26 * i), yy - 12 - 26 * i * u, 26 * (1 - 0.3 * i) * (0.6 + u), 18 * (0.6 + u)), pt("fff6e0", 0.55 * (1 - u)))
        # последняя бумажка
        b0 = OUT[-1] + 6
        if f > b0:
            u = f - b0
            k = out(f, b0, b0 + 16, 3)
            e = io_(f, Q["и"] - 13, Q["и"] + 3)
            bx = 838 + 34 * sin(u * 0.13) + 900 * e**2
            by = mix(840, 612, k) + 10 * sin(u * 0.21) - 340 * e**2
            bill(c, f, bx, by, 0.86, -9 + 12 * sin(u * 0.13 + 0.6), 0.80 + 0.20 * cos(u * 0.17))


# ------------------------------------------------------------ больница
def hospital(c, f):
    """Последняя бумажка ложится к закрытой двери, лампы гаснут."""
    a = Q["и"]
    z = 1.0 + 0.10 * io_(f, a, Q["а"] + 6)
    T_ = [Q["никого"] - 1, Q["не"] - 2, Q["спасёт"], Q["спасёт"] + 8]
    L = [1 - k01(f, t, t + 2.5) * (0.7 if t + 3 < f < t + 5 else 1) for t in T_]
    with at(c, 540, 820, z):
        c.translate(-540, -820)
        ward.corridor(c, f, L, 1.0)
        dark = 1 - L[3]
        with at(c, 540, 1252, 0.40):
            c.translate(0, -572)
            car.bag(c, f, -40, -30, -90, -90, ("", "600 000 $"))
        if dark > 0:
            c.drawPath(ell(540, 1140, 330, 190), pt("0a1240", 0.42 * dark, blur=40))
        t0, t1 = a - 4, Q["никого"] - 2
        k = cl((f - t0) / (t1 - t0))
        s = sin(k * 2.6 * pi)
        x = mix(760, 700, k) + 150 * s * (1 - 0.55 * k)
        y = mix(-60, 1330, k**1.15)
        g = k01(f, t1 - 3, t1 + 2)
        bill(c, f, x, y, mix(1.0, 0.92, k), mix(26 * cos(k * 2.6 * pi), -7, g), mix(0.92 - 0.25 * abs(s), 0.42, g))
        if dark > 0:
            c.drawPath(ell(700, 1330, 190, 60), pt("0a1240", 0.35 * dark, blur=18))


# ------------------------------------------------------------ лист бумаги
LAND = Q["бумаги"] + 5


def paper(c, f):
    """Лист ложится на чашу, стрелка стоит; сумма; на другой чаше — вся жизнь."""
    a, m = Q["а"], Q["а3"]
    lx = O[0] - K.PX
    s = 0.40
    sx, sy = lx, O[1] + K.pan_y(0) - 8  # низ листа на чаше
    drop = Q["чаше"] - 1
    tip = Q["твоя"] - 1
    # чаши
    g = f - LAND
    d1 = 3 * math.exp(-max(0, g) / 4) * sin(max(0, g) * 0.9)
    h = max(0, f - drop - 5)
    w2 = 40 * (1 - math.exp(-h / 3) * cos(h * 0.7)) if h > 0 else 0
    e = back(f, tip, tip + 12, 1.1)
    left, right = mix(d1 - w2 * 0.6, 96, e), mix(w2, -118, e)
    # стрелка
    v = 0.0 + 0.05 * math.exp(-max(0, g) / 6) * sin(max(0, g) * 1.3)
    if h > 0:
        v = mix(swing(f, drop + 5, 0, 7.4, 5, 0.6), -0.4 + 0.25 * math.exp(-max(0, f - tip - 12) / 5) * cos((f - tip) * 0.9), io_(f, tip, tip + 9))
    cy = O[1] + K.pan_y(0) - 8 - K.SH * s + K.SUM[1] * s
    x, y, z = path([
        (a - 6, 420, 700, 1.22), (LAND - 8, 400, 800, 1.30), (Q["почти"] - 2, 420, 780, 1.32), (Q["не2"] - 4, 392, 690, 1.36), (Q["весит"] + 4, 380, 694, 1.40),
        (Q["двадцать"] - 1, lx, cy - 26, 3.18), (Q["евро"] + 8, lx, cy - 30, 3.30), (Q["другой"], 556, 800, 1.0), (tip, 552, 800, 1.02), (Q["тебе"] + 6, 552, 800, 1.05),
    ], f)
    with at(c, W / 2, H / 2, z):
        c.translate(-x, -y)
        put(c, "dusk", W + 1800, 3300, lambda q: (q.translate(900, 900), K.dusk(q)), -900, -900, 0.5)
        with at(c, *O):
            K.body(c)
            K.needle(c, v)
            K.pan(c, -1, left)
            K.pan(c, 1, right)
            k5 = back(f, Q["не2"] - 1, Q["не2"] + 9, 1.6) * (1 - k01(f, Q["стоит"] - 2, Q["стоит"] + 5))
            if k5 > 0:
                tx, ty = K.ray(0, K.R1 + 10)
                with at(c, tx + 40, ty - 96, k5, -5):
                    obj(c, rr(-128, -56, 256, 110, 22), lin(0, -56, 0, 54, ["fff09a", "ffc23c"]), line="4a1f4a", lw=7)
                    c.drawPath(poly([(-20, 48), (26, 48), (-6, 96)]), pt("ffc23c"))
                    text(c, "5 Г", 0, 33, 94, RUBIK(900), pt("4a1f4a"))
            # жизнь падает на вторую чашу
            if f > drop - 1:
                u = cl((f - drop) / 5)
                j = math.exp(-h / 3.5) * abs(sin(h * 0.55)) * 0.5 if h > 0 else 0
                j += 1.0 * max(0, sin(cl((f - tip - 3) / 13) * pi))
                with at(c, K.PX, K.pan_y(right) - 2 - 900 * (1 - u) ** 1.6, 1.0, 0):
                    K.life(c, f, j)
        # лист: падает, качаясь
        t0 = a + 1
        k = cl((f - t0) / (LAND - t0))
        A = (1 - k) ** 0.7
        px = sx + 170 * A * sin(k * 3.1 * pi)
        py = mix(sy - 1500, sy, 1 - (1 - k) ** 1.25) + (left if k >= 1 else 0)
        rot = 24 * A * cos(k * 3.1 * pi) - 2
        fl = 1 - 0.42 * A * abs(sin(k * 3.1 * pi))
        with at(c, px, py, s, rot, s * fl):
            c.translate(-K.SW / 2, -K.SH)
            K.sheet(c, k01(f, Q["двадцать"] - 2, Q["миллиона"] + 8), io_(f, Q["евро"] - 2, Q["евро"] + 10))


# ------------------------------------------------------------ узнай себе цену
def price(c, f):
    """Ты стоишь на уличных весах спиной к нам: 29 лет, 500 000 € в год."""
    a = Q["тебе"]
    v = swing(f, Q["двадцать2"] - 5, 0.0, 29.0, 5.5, 0.42)
    x, y, z = path([(a - 6, 540, 900, 1.12), (Q["девять"], 540, 880, 1.10), (Q["зарабатываешь"], 540, 800, 1.10), (Q["полмиллиона"] + 2, 540, 760, 1.0), (Q["конец"], 540, 800, 1.045)], f)
    t = f - a + 2
    sink = 34 * (1 - math.exp(-t / 4) * cos(t * 0.6)) if t > 0 else 0
    with at(c, W / 2, H / 2, z):
        c.translate(-x, -y - 160 * (z - 1) * 0)
        c.translate(0, -160)
        K.weigher(c, f, v, k01(f, Q["девять"] - 3, Q["девять"] + 9), k01(f, Q["полмиллиона"] - 2, Q["полмиллиона"] + 22), back(f, Q["в"], Q["в"] + 10, 1.6), sink)


CUT = ((Q["и"], loaded, hospital, 1, 0), (Q["а"], hospital, paper, 0, -1), (Q["тебе"], paper, price, 0, 1))


def scene(c, f):
    for t, A, B, dx, dy in CUT:
        if f < t - 5:
            return A(c, f)
        if f < t + 4:
            return whip(c, f, t - 5, t + 4, A, B, dx, dy)
    price(c, f)


BLUR = [(0, 6, 0.45, 10)] + [(t - 5, t + 4, 0.45, 16) for t, *_ in CUT] + [(Q["весят"] - 7, Q["весят"] + 9, 0.42, 8), (Q["стоит"] - 4, Q["двадцать"], 0.42, 10), (Q["евро"] + 8, Q["другой"], 0.42, 10)]

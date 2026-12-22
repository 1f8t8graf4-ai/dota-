"""«Смотри внимательно: на каком из этих участков ты бы не стал строить дом?»"""
from kit import *
from lands import *

G_, D_ = 130, 5.8  # запас по краям полосы и его наклон
LIM = [((-G_, -60), (W + G_, -60), (W + G_, 616 - D_), (-G_, 664 + D_)), ((-G_, 664 + D_), (W + G_, 616 - D_), (W + G_, 1304 + D_), (-G_, 1256 - D_)), ((-G_, 1256 - D_), (W + G_, 1304 + D_), (W + G_, H + 60), (-G_, H + 60))]
GY = (452, 1096, 1742)  # где земля в полосах
GS = 0.90


def small(n, f, hop=None):
    """Что делает участок n в полосе."""
    if n == 1:
        x = 330 - (f - 55) * 4.2
        return dict(near=lambda c: tractor(c, x, 96, 0.86, f))
    if n == 2:
        a = 2.75 + 0.42 * sin(f * 0.085)
        return dict(mid=lambda c: beam(c, 392, -420, a, 1500), near=lambda c: tank(c, 90 + 40 * sin(f * 0.05), 104, 0.82, f, 6 * sin(f * 0.09), roll=f * 5))
    return dict(near=lambda c: (cow(c, -300, 60, 0.62, f, 2, 1.0), cow(c, 190, 104, 0.92, f, 0, 0.5 + 0.5 * sin(f * 0.08))))


def strips(c, f, off=((0, 0),) * 3, pulse=(1, 1, 1), extra=None, px=0.0):
    for n in (1, 2, 3):
        dx, dy = off[n - 1]
        if abs(dx) > 1300 or abs(dy) > 1300:
            continue
        with at(c, dx, dy):
            with clip(c, poly(LIM[n - 1])):
                with at(c, W / 2, GY[n - 1], GS):
                    land(c, n, f, px, small(n, f))
                    if extra:
                        extra(c, n)
            q = LIM[n - 1]
            if n > 1:
                c.drawLine(q[0][0] - 20, q[0][1], q[1][0] + 20, q[1][1], pt("fff6e4", 1, 20, cap=False))
            badge(c, n, 118, (150, 806, 1580)[n - 1], 0.86 * pulse[n - 1], -7 + 3 * n, ("ffd23c", "7fd0ff", "ff9ac0")[n - 1])


def inn(f, a, d=5.5):
    """Влёт с перелётом: 1 -> 0 к кадру a."""
    return 0.0 if f >= a + 6 else 1 - back(f, a - d, a + 3.0, 1.1)


def look_off(f):
    return ((-1240 * inn(f, 53.5), 0), (1240 * inn(f, 56), 0), (0, 780 * inn(f, 58.5)))


def lens(c, f, x, y, s, r, draw, z=1.55):
    R = 309 * s
    with clip(c, ell(x, y, R)):
        c.save()
        c.translate(x, y)
        c.scale(z, z)
        c.translate(-x, -y)
        draw()
        c.restore()
        c.drawCircle(x, y, R, pt(sh=rad(x, y, R, [C("ffffff", 0), C("ffffff", 0), C("0a1a3a", 0.42)], [0, 0.72, 1])))
        c.drawPath(curve([(x - R * 0.80, y - R * 0.12), (x - R * 0.62, y - R * 0.56), (x - R * 0.18, y - R * 0.80)]), pt("ffffff", 0.75, 20 * s))
        c.drawPath(curve([(x + R * 0.60, y + R * 0.58), (x + R * 0.74, y + R * 0.36)]), pt("ffffff", 0.5, 13 * s))
    hand(c, "lens", x, y, s, r, flip=True, shadow=(24, 40, 18, 0.35))


# лупа: корова, танк, трактор, нырок
LP = [(61, 1000, 2500), (68, 700, 1640), (74, 640, 1650), (78, 610, 985), (83, 600, 975), (86.5, 500, 372), (90, 470, 372), (96, 540, 960)]


def path(q, f):
    for (a, x0, y0), (b, x1, y1) in zip(q, q[1:]):
        if f <= b:
            k = io_(f, a, b)
            return mix(x0, x1, k), mix(y0, y1, k)
    return q[-1][1:]


def look(c, f):
    c.drawRect(skia.Rect.MakeWH(W, H), pt(sh=lin(0, 0, 0, H, ["2a1646", "120a24"])))
    off = look_off(f)
    p = [1 + 0.22 * max(0, spring(f, a, 0.9, 0.22)) for a in (53.5, 56, 58.5)]
    strips(c, f, off, p)
    if f > 60:
        x, y = path(LP, f)
        dive = in_(f, 89.5, 94.5, 2.2)
        s, r = 0.92 * (1 + 4.6 * dive), 24 - 8 * io_(f, 74, 90) + 2 * sin(f * 0.3)
        lens(c, f, x, y, s, r, lambda: strips(c, f, off, p), 1.45)
        if f > 88.5:  # в стекле уже следующий мир
            k = io_(f, 88.5, 94)
            with clip(c, ell(x, y, 309 * s)):
                c.saveLayerAlpha(None, int(255 * k01(f, 88.5, 91)))
                with at(c, x, y, mix(0.80, 1, k)):
                    c.translate(-540, -mix(1010, 960, k))
                    go1(c, f)
                c.restore()
            hand(c, "lens", x, y, s, r, flip=True)


# ------------------------------------------------------------ участки во весь экран
FY, FS = 1190, 1.22


class full:
    """Мир во весь кадр; sh — тряска, z — наезд."""

    def __init__(self, c, y=0.0, z=1.0, sh=0.0, f=0.0, r=0.0):
        self.c, self.a = c, (y, z, sh, f, r)

    def __enter__(self):
        c = self.c
        y, z, sh, f, r = self.a
        c.save()
        c.translate(W / 2 + sh * sin(f * 11), 960 + y + sh * cos(f * 13))
        c.rotate(r)
        c.scale(z, z)
        c.translate(0, FY - 960)
        c.scale(FS, FS)

    def __exit__(self, *_):
        self.c.restore()


def dust(c, x, y, f, f0, n=10, seed=1, col="e0a870", s=1.0, life=16, vx=0.0):
    q = rnd(seed)
    for i in range(n):
        t = (f - f0 - q.uniform(0, 5)) / life
        if 0 < t < 1:
            a = q.uniform(-pi, 0)
            r = (30 + 130 * out(t)) * s
            c.drawPath(ell(x + r * cos(a) * 1.5 + vx * t, y + r * sin(a) * 0.5, (26 + 40 * t) * s * q.uniform(0.7, 1.2)), pt(col, 0.85 * (1 - t) ** 0.8))


def go1(c, f, y=0.0):
    """Теплицы: домик почти на грядке, но несётся трактор."""
    jerk = back(f, 105, 109.5, 2.2)
    dn = out(f, 91, 101, 3)
    hx = -40 + 26 * sin(f * 0.18)
    hy = mix(-900, -238, dn) - 330 * jerk
    sw = -16 * (1 - dn) + 26 * max(-1, min(1, spring(f, 105, 0.42, 0.10))) * (f >= 105)
    tx = mix(1120, -1180, k01(f, 97, 118))
    sh = 7 * max(0, 1 - abs(f - 108) / 9)
    with full(c, y, 1.0 + 0.05 * io_(f, 92, 118), sh, f):
        def near(c):
            g = mix(0.25, 0.75, dn) * (1 - 0.55 * jerk)
            c.drawPath(ell(hx, 92, 190, 20), pt("2a1026", 0.5 * g))
            dust(c, tx + 210, 120, f, 100, 8, 4, vx=60)
            for k in range(6):
                dust(c, mix(900, -700, k / 5), 126, f, 100 + 2.6 * k, 7, 30 + k, s=1.1)
            tractor(c, tx, 132, 1.12, f * 2.2, 1.4, 2 + 1.6 * sin(f * 1.3))
        land(c, 1, f, 60 * sin(f * 0.05), dict(near=near))
        carry(c, hx, hy, 0.86, sw, 4 * jerk)
        if 98 <= f < 108:  # «би-ип»
            for i in range(3):
                a = ((f - 98) / 5 + i / 3) % 1
                x0, y0 = tx - 250, -70
                c.drawPath(curve([(x0 - 40 - 110 * a, y0 - 60 - 60 * a), (x0 - 62 - 130 * a, y0), (x0 - 40 - 110 * a, y0 + 60 + 60 * a)]), pt("fff3b0", 1 - a, 11))


def aim(c, x, y, f, a, b):
    """Прицел: слетается на домик, щёлкает и мигает перед выстрелом."""
    k = back(f, a, a + 5, 1.6)
    if f < a or f >= b:
        return
    on = 1 if f < b - 3 or int((f - b) * 2) % 2 else 0.25
    R = mix(620, 176, k)
    with at(c, x, y, 1, 70 * (1 - k)):
        for col, w, al in (("120a24", 27, 0.45), ("ff4a3c", 15, 1.0)):
            q = pt(col, al * on * min(1, k + 0.2), w)
            c.drawPath(ell(0, 0, R), q)
            for i in range(4):
                t = i * pi / 2
                c.drawLine(R * 0.70 * cos(t), R * 0.70 * sin(t), R * 1.34 * cos(t), R * 1.34 * sin(t), q)
        c.drawCircle(0, 0, 12, pt("ff4a3c", on))


def go2(c, f, y=0.0):
    """Воинская часть: прожектор, шлагбаум, выстрел."""
    bang = 142
    n = f - bang
    a = mix(2.30, 2.88, io_(f, 121, 128)) + 0.10 * sin((f - 128) * 0.4) * (f > 128) - 0.06 * k01(f, 128, 136)
    dn = out(f, 119, 130, 3)
    blow = out(f, bang, bang + 7, 3) if n >= 0 else 0
    hx = -120 + 14 * sin(f * 0.2) - 90 * blow
    hy = mix(-800, -330, dn) - 240 * blow
    sw = 12 * (1 - dn) + 5 * sin(f * 0.33) * dn - 40 * (blow * spring(f, bang, 0.42, 0.09) if n >= 0 else 0)
    bar = 74 * (1 - in_(f, 125.5, 131, 2.4)) + (9 * abs(spring(f, 131, 0.9, 0.25)) if f >= 131 else 0)
    tx = mix(980, 330, out(f, 122, 138, 2))
    rec = max(0, 1 - n / 7) if n >= 0 else 0
    sh = 26 * exp(-n / 4) if n >= 0 else (9 * exp(-(f - 131) / 2.5) if f >= 131 else 0)
    with full(c, y, 1.0 + 0.04 * io_(f, 121, 150) + 0.06 * rec, sh, f):
        def mid(c):
            beam(c, 392, -420, a + pi * 0.02, 1900, 0.13)
        def near(c):
            tank(c, tx - 40 * rec * -1, 120, 0.98, f, 10 * io_(f, 130, 139), rec, -4 * rec, roll=-mix(980, 330, out(f, 122, 138, 2)))
        land(c, 2, f, 40 * sin(f * 0.05), dict(mid=mid, near=near))
        carry(c, hx, hy, 0.80, sw, 6 * blow, soot=k01(f, bang, bang + 2))
        aim(c, hx, hy + 150, f, 132, bang)
        if n >= 0:
            mx, my = tx - 92 * 0.98 - 400, 120 - 262
            k = out(n, 0, 6)
            z = out(n, 0, 1.6, 2) * (1 - in_(n, 1.6, 4.6, 1.6))
            if z > 0.02:
                c.drawPath(star(mx - 60, my, 520 * z, 13, 5, 0.42, 0.2), pt("ff8a2c"))
                c.drawPath(star(mx - 60, my, 350 * z, 11, 6, 0.45), pt("fff3b8"))
            for i in range(9):
                t = k01(n, i * 0.35, 14 + i)
                if t > 0:
                    c.drawCircle(mx - 90 - 260 * out(t) + 50 * sin(i * 2.4), my - 20 - 150 * t + 60 * cos(i * 1.7), 34 + 80 * t, pt("c9d6ef" if i % 2 else "8fa3cc", 0.85 * (1 - t)))
        barrier(c, 330, 330, bar, 1.05)
        if f >= 131:
            dust(c, -420, 230, f, 131, 9, 8, "a9c0ea", 0.8, 12)
    if 0 <= n < 1.2:
        c.drawRect(skia.Rect.MakeWH(W, H), pt("fff3c8", 0.75))


def cowhead(c, x, y, s, f, op=0.0, lick=None, r=0.0, lid=0.45):
    """Морда крупно, в профиль влево. op — рот в градусах, lick — кончик языка в своих координатах."""
    W1, W2, SH, BR, DK = "fff8ef", "f8cdb8", "9a3f6c", "6a2b3c", "2c102c"
    with at(c, x, y, s, r):
        N = curve([(30, -150), (260, -230), (700, -300), (1100, -330), (1100, 620), (620, 470), (300, 330), (90, 180)], True)
        obj(c, N, lin(0, -300, 200, 500, [W1, W2]), curve([(60, 150), (330, 190), (700, 250), (1200, 300), (1200, 700), (100, 700)], True), SH, 0.6, rim=[[(150, -190), (400, -250), (800, -300)]], rc="ffffff", rw=9)
        with clip(c, N):
            c.drawPath(curve([(330, -300), (620, -340), (720, -120), (560, 60), (380, -20)], True), pt(BR))
            c.drawPath(curve([(760, 200), (980, 120), (1150, 300), (950, 480), (780, 380)], True), pt(BR))
        # дальние рог и ухо
        c.drawPath(curve([(-10, -190), (-52, -262), (-30, -330)]), pt("d9a78c", 1, 34))
        c.drawPath(curve([(150, -150), (250, -230), (330, -210), (290, -130), (180, -100)], True), pt("c98a96"))
        # нижняя челюсть
        with at(c, 40, 120, 1, -op):
            c.translate(-40, -120)
            J = curve([(-318, 150), (-200, 168), (-40, 150), (70, 120), (60, 215), (-90, 262), (-250, 250), (-318, 205)], True)
            obj(c, J, lin(0, 140, 0, 262, ["f6b9b4", "d9809a"]), None)
            c.drawPath(curve([(-300, 168), (-180, 184), (-20, 166)]), pt(DK, 1, 26))
        if op > 2:
            c.drawPath(curve([(-316, 140), (-150, 120), (30, 110), (10, 170), (-150, 200 + op * 3), (-300, 186 + op * 4)], True), pt(DK))
        if lick:
            lx, ly = lick
            q = [(-40, 160), (-250, 208), (mix(-250, lx, 0.80), mix(208, ly, 0.36) + 34), (lx, ly)]
            c.drawPath(curve(q), pt("b8325e", 1, 92))
            c.drawPath(curve(q), pt("ff7f9c", 1, 78))
            c.drawPath(curve([(a, b - 12) for a, b in q]), pt("ffb3bf", 0.9, 14))
        Hd = curve([(70, -196), (-20, -206), (-96, -150), (-190, -46), (-290, 24), (-352, 78), (-360, 138), (-318, 172), (-200, 170), (-60, 158), (70, 168), (158, 90), (172, -60), (140, -160)], True)
        obj(c, Hd, lin(-200, -200, 100, 170, [W1, "ffefe2", W2]), curve([(-220, 130), (-60, 96), (60, 60), (120, -60), (240, -100), (240, 240), (-240, 240)], True), SH, 0.55)
        with clip(c, Hd):
            c.drawPath(curve([(-30, -230), (120, -230), (200, -100), (120, 20), (0, 10), (-88, -40), (-90, -140)], True), pt(BR))
            c.drawPath(curve([(60, -230), (240, -160), (200, 60), (110, 30), (140, -100)], True), pt(DK, 0.35))
            M = curve([(-380, 20), (-300, -10), (-222, 40), (-206, 120), (-240, 200), (-400, 200)], True)
            c.drawPath(M, pt(sh=lin(-340, 0, -220, 170, ["ffb7b3", "ee8398"])))
            c.drawPath(curve([(-360, 142), (-280, 132), (-200, 150), (-200, 210), (-380, 210)], True), pt("b8406e", 0.55))
        c.drawPath(curve([(-338, 62), (-300, 26), (-246, 30)]), pt("ffe3d8", 0.95, 9))
        with at(c, -306, 78, 1, -24):
            c.drawPath(ell(0, 0, 25, 16), pt("5e1c3e"))
        c.drawPath(curve([(-340, 152), (-250, 146), (-150, 152), (-84, 128)]), pt("7a2450", 1, 8))
        # глаз с тяжёлым веком
        E = ell(-34, -70, 42, 36)
        c.drawPath(E, pt("ffffff"))
        with clip(c, E):
            c.drawPath(ell(-50, -64, 26, 29), pt("3a1430"))
            c.drawPath(ell(-58, -74, 8, 9), pt("ffffff"))
            c.drawRect(skia.Rect.MakeLTRB(-90, -112, 20, -106 + 72 * lid), pt("8a3f4a"))
        c.drawPath(curve([(-78, -106 + 72 * lid), (-34, -112 + 72 * lid), (12, -100 + 72 * lid)]), pt(DK, 1, 10))
        for i in range(4):
            c.drawLine(-76 + i * 9, -106 + 72 * lid, -98 + i * 9, -122 + 72 * lid + i * 2, pt(DK, 1, 6))
        # рог, чёлка, ухо с биркой
        c.drawPath(curve([(66, -196), (52, -282), (92, -352)]), pt("fff0d4", 1, 42))
        c.drawPath(curve([(78, -200), (68, -280), (100, -346)]), pt("d99a80", 0.8, 13))
        c.drawPath(curve([(-30, -214), (30, -246), (84, -214), (60, -140), (16, -120), (-6, -160)], True), pt("8a3f4a"))
        w = 7 * sin(f * 0.5)
        with at(c, 130, -132, 1, w):
            A = curve([(0, -20), (90, -72), (196, -56), (236, 6), (160, 44), (50, 36)], True)
            obj(c, A, lin(0, -60, 0, 50, [W1, W2]), None)
            c.drawPath(curve([(40, 0), (110, -32), (190, -20), (150, 20), (70, 20)], True), pt("f08a98"))
            c.drawPath(rr(128, -4, 74, 84, 10), pt("ffd23c"))
            c.drawPath(rr(128, 52, 74, 28, 10), pt("e8902c", 0.8))
            text(c, "3", 165, 58, 66, RUSSO(), pt("3a1430"))


def go3(c, f, y=0.0):
    """Ферма: корова мычит и облизывает домик."""
    dn = out(f, 150, 157, 3)
    up = in_(f, 174, 180, 2)
    lk = k01(f, 166, 174)
    hx, base = -236, 170
    sq = max(0, spring(f, 157, 1.0, 0.3)) if f >= 157 else 0
    sw = 9 * sin((f - 166) * 1.1) * (1 - lk) if f > 166 else (3.5 * sin(f * 1.5) if 162 < f < 168 else 0)
    hy = mix(-620, base, dn) - 900 * up
    sh = 5 if 162.5 < f < 169 else 0
    with full(c, y, 1.0 + 0.05 * io_(f, 151, 176), sh, f):
        def near(c):
            cow(c, 330, 26, 0.50, f, 2, 0.9)
            c.drawPath(ell(hx, base + 8, 250, 24), pt("1a0f30", 0.5 * dn * (1 - up)))
            with at(c, hx, hy, 0.98 * (1 + 0.05 * sq), sw, 0.98 * (1 - 0.09 * sq)):
                house(c, soot=1 - lk)
            if f >= 157:
                dust(c, hx, base, f, 157, 9, 3, "e8d890", 0.9, 12)
        land(c, 3, f, 30 * sin(f * 0.05), dict(near=near))
        # рука отпускает и уходит
        k = f - 157
        if f < 157 or k < 12:
            n = "house" if k < 1 else f"house-relax-{min(3, 1 + int(k / 1.5))}"
            g = in_(f, 159, 168, 2)
            hand(c, n, hx + 330 * g, hy - 306 - 760 * g, 0.63, 6 * g)
        if f > 172:
            g = 1 - out(f, 171, 175, 2)
            hand(c, "house", hx + 300 * g, hy - 306 - 500 * g, 0.63, 0)
        # корова
        e = out(f, 155.5, 163, 3) - 0.9 * in_(f, 174, 180, 2)
        op = 24 * io_(f, 160, 163) * (1 - io_(f, 166.5, 168.5)) + 9 * io_(f, 166, 168) * (1 - io_(f, 173, 175))
        L = None
        if 166 < f < 175:
            z = sin(pi * k01(f, 166, 175)) ** 0.7
            a = k01(f, 167, 174)
            L = (mix(-260, -560, z), mix(260, -150, a))
        cowhead(c, 1010 - 720 * e, 40 + 10 * sin(f * 0.25), 0.96, f, op, L, 5 * op / 24 - 4 * (L is not None), 0.5 if f < 165 else 0.25)
        if 162 < f < 176:  # «МУ-У-У»
            for i, (ch, z) in enumerate((("М", 1.0), ("У", 0.94), ("У", 1.08), ("У", 1.22))):
                a = out(f, 162.5 + i * 1.3, 166 + i * 1.3, 3)
                if a > 0:
                    b = 1 - io_(f, 171, 176)
                    with at(c, -318 + 190 * i, -640 + 26 * abs(i - 1.5) + 12 * sin(f * 0.9 + i), (0.4 + 0.6 * a) * z, -9 + 6 * i + 5 * sin(f * 0.8 + i)):
                        text(c, ch, 0, 60, 190, RUSSO(), pt("5a1448", b, 34))
                        text(c, ch, 0, 60, 190, RUSSO(), pt("fff3d0", b))


def whip(c, f, a, b, A, B, up=True):
    """Рывок камеры вниз: A уезжает, B приезжает."""
    k = io_(f, a, b)
    if k < 1:
        with clip(c, skia.Rect.MakeWH(W, H)):
            A(c, f, -H * k * 1.0)
    if k > 0:
        with clip(c, skia.Rect.MakeLTRB(0, H * (1 - k), W, H)):
            B(c, f, H * (1 - k))


def plots(c, f):
    if f < 95:
        return look(c, f)
    if f < 122:
        whip(c, f, 117.5, 122, go1, go2)
    elif f < 153:
        whip(c, f, 147.5, 152, go2, go3)
    else:
        go3(c, f)


def ask(c, f):
    """177–206: снова три полосы, домик скачет, вопрос растёт."""
    t0 = (181.5, 188, 194.5)
    i = 0 if f < t0[1] - 3 else 1 if f < t0[2] - 3 else 2
    off = ((-W * 1.1 * inn(f, 179, 4), 0), (W * 1.1 * inn(f, 180.5, 4), 0), (0, 760 * inn(f, 182, 4)))
    pls = [1 + 0.35 * max(0, spring(f, t, 0.9, 0.2)) for t in t0]
    P = [(150, 60), (-170, 44), (-60, 40)]
    if f < 184:
        go3(c, f)

    def spot(k):
        return W / 2 + GS * P[k][0], GY[k] + GS * P[k][1]
    strips(c, f, off, pls)
    x, y = spot(i)
    sq = max(0, spring(f, t0[i], 1.0, 0.3)) if f >= t0[i] else 0
    if i < 2 and f > t0[i + 1] - 5 or f < t0[0]:
        j = i if f < t0[0] else i + 1
        a = t0[j] - 5.5
        k = k01(f, a, t0[j])
        x0, y0 = (spot(j - 1) if j else (420, -500))
        x1, y1 = spot(j)
        x, y = mix(x0, x1, k), mix(y0, y1, k) - 330 * sin(pi * k) * (1 if j else 0.2)
        sq = -0.5 * sin(pi * k)
    c.drawPath(ell(x, y + 6, 190, 18), pt("120a24", 0.45))
    with at(c, x, y, 0.80 * (1 + 0.10 * sq), 0, 0.80 * (1 - 0.14 * sq)):
        house(c)
    for j, t in enumerate(t0):
        if f >= t:
            dust(c, *spot(j), f, t, 9, 40 + j, ("e8b070", "a9c0ea", "f0d080")[j], 0.8, 11)
    # вопрос
    z = back(f, 183, 190, 2.6)
    if z > 0:
        with at(c, 836, 950, 0.88 * z * (1 + 0.03 * sin(f * 0.5)), 9 + 5 * sin(f * 0.33)):
            text(c, "?", 14, 246, 720, RUSSO(), pt("120a24", 0.4))
            text(c, "?", 0, 230, 720, RUSSO(), pt("1a1036", 1, 74))
            text(c, "?", 0, 230, 720, RUSSO(), pt("ffd23c"))
            text(c, "?", -7, 222, 720, RUSSO(), pt("fff3b0", 0.9, 7))

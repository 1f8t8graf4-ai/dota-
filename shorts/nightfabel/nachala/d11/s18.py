"""Сцены 18–19 в новом виде: ночной митинг против посёлка, толпа спиной, одна Юля лицом к тебе. Твоя ладонь протягивает красный нос →
она берёт его, говорит и бросает → нос летит в бак."""
from obsch14 import *
import bolnitsa14, bolnitsa11 as BO, ulitsa11 as Ul, u00, rty14 as RT_, yulya11 as YU, yulya14 as YU14, s20
from forma import Heap
from risunok import mixc
from bolnitsa11 import _Q as BQ
import hvat15 as H15, s18n as N18

DUR = VR.DUR["s18"]
TA, VZ, BR, TK = 1.55, 4.20, 7.06, 7.40  # ближе; взяла нос; бросила; бак
SL_Y = VR.rot("s18", 5.5, 8.6)
kist10.POZY.setdefault("shchepot14", dict(index=(-2, 44, 40, 14), middle=(0, 48, 44, 18), ring=(-1, 56, 50, 22), little=(-3, 62, 52, 24), thumb=(-2, 40, 4, 12, 10)))


def init():
    bolnitsa14.init(), Ul.init(), u00.rezhim(0), s20.init()


def mig(t):
    """Синяя мигалка: мягкие вспышки, 0…1."""
    return max(0.0, sin(2 * pi * 1.15 * t)) ** 2, max(0.0, sin(2 * pi * 1.15 * t + pi)) ** 2


PLAK = ("НЕТ|ПОСЁЛКУ!", "ЛЕС —|ЛЮДЯМ", "НЕ|ПРОДАЁТСЯ", "ГОРОД —|НАШ")


KURTKI = ("2c2a5c", "4c2440", "24404c", "3c3050", "50382c", "243a5c")


def chelovechek(c, x, y, h, i, t, col, kr, dt=0.0):
    """Человек со спины: куртка со швами, капюшон или шапка, рюкзак с полоской, телефон над головой. y — низ, h — рост головы над ним, dt — сколько мелочей видно."""
    q = rnd(100 + i)
    w = h * q.uniform(0.30, 0.38)
    dy = 0.012 * h * sin(2 * pi * (0.9 + 0.3 * q.random()) * t + 6 * q.random())
    yt = y - h + dy
    r = 0.095 * h
    kc = mixc(col, KURTKI[i % 6], 0.25 + 0.60 * dt)
    tm = mixc(kc, "080614", 0.55)
    p = skia.Path()
    p.moveTo(x - w * 0.62, y + 40), p.cubicTo(x - w * 0.60, yt + h * 0.40, x - w * 0.52, yt + h * 0.25, x - r * 0.7, yt + h * 0.215)
    p.lineTo(x + r * 0.7, yt + h * 0.215), p.cubicTo(x + w * 0.52, yt + h * 0.25, x + w * 0.60, yt + h * 0.40, x + w * 0.62, y + 40), p.close()
    c.drawPath(p, pt(sh=lin(0, yt + 0.2 * h, 0, y, [C(kc), C(tm)]))), c.drawPath(p, pt(kr, 0.55, 0.010 * h))
    k = i % 4
    if dt > 0.2:  # швы, складки, рюкзак
        c.save(), c.clipPath(p, doAntiAlias=True)
        for s in (-1, 1):
            c.drawPath(put_([(x + s * w * 0.40, yt + h * 0.27), (x + s * w * 0.34, yt + h * 0.42), (x + s * w * 0.38, y)]), pt(tm, 0.9, 0.007 * h))
            for j in range(3):
                c.drawPath(put_([(x + s * w * 0.60, yt + h * (0.44 + 0.09 * j)), (x + s * w * 0.50, yt + h * (0.455 + 0.09 * j)), (x + s * w * 0.42, yt + h * (0.44 + 0.09 * j))]), pt(tm, 0.7, 0.006 * h))
        if k in (0, 2):
            c.drawPath(rr(x - w * 0.27, yt + h * 0.29, w * 0.54, h * 0.42, 0.05 * h), pt(sh=lin(0, yt + 0.29 * h, 0, yt + 0.7 * h, [C(mixc(KURTKI[(i + 2) % 6], "ffffff", 0.10)), C("100c20")])))
            c.drawPath(rr(x - w * 0.20, yt + h * 0.47, w * 0.40, h * 0.19, 0.03 * h), pt("0c0a1c", 0.55)), c.drawPath(rr(x - w * 0.20, yt + h * 0.47, w * 0.40, h * 0.012, 1), pt("c8ccdc", 0.6))
            c.drawPath(rr(x - w * 0.24, yt + h * 0.405, w * 0.48, h * 0.024, 2), pt("e8f0ff", 0.30 + 0.5 * mig(t)[0])), c.drawPath(put_([(x - w * 0.05, yt + h * 0.29), (x, yt + h * 0.262), (x + w * 0.05, yt + h * 0.29)]), pt("0c0a1c", 1, 0.012 * h))
        elif k == 3:
            c.drawPath(put_([(x, yt + h * 0.26), (x + 0.01 * h, yt + h * 0.5), (x, y)]), pt(tm, 0.9, 0.008 * h))
        c.restore()
    vol = ("5c3424", "2c1c24", "8c6438", "241820")[i % 4]
    vl = mixc(col, vol, 0.2 + 0.6 * dt)
    c.drawPath(ell(x, yt + r, r * 0.95, r * 1.12), pt(vl)), c.drawPath(ell(x, yt + r, r * 0.95, r * 1.12), pt(kr, 0.55, 0.010 * h))
    c.drawRect(skia.Rect.MakeLTRB(x - r * 0.45, yt + r * 1.6, x + r * 0.45, yt + h * 0.24), pt(vl))
    if k == 0:  # вязаная шапка с помпоном
        sh = mixc(col, ("a83440", "2c78a0", "c89030")[i % 3], 0.2 + 0.6 * dt)
        c.drawPath(rr(x - r, yt - r * 0.25, 2 * r, r * 1.2, r * 0.5), pt(sh)), c.drawCircle(x, yt - r * 0.35, r * 0.30, pt(mixc(sh, "ffffff", 0.25 * dt)))
        c.drawPath(rr(x - r * 1.03, yt + r * 0.62, 2.06 * r, r * 0.40, r * 0.14), pt(mixc(sh, "000010", 0.25)))
        if dt > 0.2:
            for j in range(-4, 5):
                c.drawLine(x + j * r * 0.21, yt + r * 0.66, x + j * r * 0.21, yt + r * 0.98, pt("080614", 0.45, 0.004 * h))
        c.drawPath(rr(x - r * 0.95, yt + r * 1.75, 1.9 * r, r * 0.62, r * 0.28), pt(mixc(sh, "000010", 0.35)))  # шарф
    elif k == 1:  # капюшон с мехом
        c.drawPath(ell(x, yt + r * 1.15, r * 1.25, r * 1.5), pt(kc)), c.drawPath(ell(x, yt + r * 1.15, r * 1.25, r * 1.5), pt(kr, 0.45, 0.009 * h))
        if dt > 0.2:
            c.drawPath(put_([(x, yt - r * 0.3), (x + r * 0.06, yt + r), (x, yt + r * 2.5)]), pt(tm, 0.9, 0.007 * h))
    elif k == 2:  # хвост с резинкой
        c.drawPath(ell(x + r * 0.2, yt + r * 2.1, r * 0.42, r * 1.2), pt(mixc(vl, "000010", 0.2))), c.drawPath(rr(x - r * 0.16, yt + r * 1.0, r * 0.66, r * 0.22, r * 0.1), pt(mixc(col, "e05070", 0.7 * dt)))
    z = q.random()
    if z < 0.42:  # кулак вверх
        s = 1 if q.random() < 0.5 else -1
        u = 0.5 + 0.5 * sin(2 * pi * 0.95 * t + i)
        x1, y1 = x + s * w * 0.62, yt - h * (0.10 + 0.05 * u)
        kz = mixc(col, "c88860", 0.15 + 0.45 * dt)
        c.drawLine(x + s * w * 0.42, yt + h * 0.32, x1, yt + h * 0.10, pt(kc, 1, 0.085 * h)), c.drawLine(x1, yt + h * 0.10, x1 - s * 0.03 * h, y1 + 0.03 * h, pt(kc, 1, 0.075 * h)), c.drawCircle(x1 - s * 0.03 * h, y1, 0.050 * h, pt(kz))
        if dt > 0.2:
            for j in range(3):
                c.drawLine(x1 - s * 0.03 * h + (j - 1) * 0.022 * h, y1 - 0.040 * h, x1 - s * 0.03 * h + (j - 1) * 0.022 * h, y1 - 0.010 * h, pt("3c2028", 0.7, 0.005 * h))
    elif z < 0.72:  # снимает на телефон
        s = 1 if q.random() < 0.5 else -1
        x1, y1 = x + s * w * 0.50, yt - h * 0.075 + 0.006 * h * sin(2.2 * t + i)
        c.drawLine(x + s * w * 0.44, yt + h * 0.32, x1, yt + h * 0.02, pt(kc, 1, 0.075 * h))
        c.drawPath(rr(x1 - 0.042 * h, y1 - 0.080 * h, 0.084 * h, 0.155 * h, 0.012 * h), pt("0c0c14")), c.drawPath(rr(x1 - 0.036 * h, y1 - 0.073 * h, 0.072 * h, 0.138 * h, 0.008 * h), pt(sh=lin(0, y1 - 0.07 * h, 0, y1 + 0.07 * h, ["3c4c94", "e8c8a0", "4c3460"])))
        c.drawCircle(x1, y1 - 0.0 * h, 0.13 * h, pt("a8c4ff", 0.16, blur=0.05 * h)), c.drawCircle(x1 + 0.024 * h, y1 - 0.060 * h, 0.006 * h, pt("ff3c3c"))


def plakat(c, x, y, w, i, t, s, svet):
    a = 3.0 * sin(2 * pi * 0.45 * t + 1.7 * i) + (-5, 4, -3, 6)[i % 4]
    c.save(), c.translate(x, y + 8 * sin(2 * pi * 0.9 * t + i)), c.rotate(a)
    h = w * 0.62
    c.drawLine(0, 0, 0, h * 2.4, pt("1c1420", 1, w * 0.035))
    c.drawPath(rr(-w / 2, -h / 2, w, h, w * 0.02), pt(sh=lin(0, -h / 2, 0, h / 2, [C("e8dcd0", 1), C("a898a8", 1)])))
    L = PLAK[s].split("|")
    for j, q in enumerate(L):
        z = min(h * 0.40, 0.86 * w / max(0.1, lwid(q, 1.0, BLACK())))
        lab(c, q, 0, (-0.21 + 0.42 * j) * h, z, BLACK(), pt("b8202c" if (j + s) % 2 == 0 else "241c34"))
    for j, (a0, b0) in enumerate(((-0.42, -0.36), (0.40, 0.30))):  # ёлочка и сердце фломастером
        x0, y0, k0 = a0 * w, b0 * h, 0.075 * w
        if (j + s) % 2:
            for d in range(3):
                c.drawPath(kit.poly([(x0, y0 - k0 * (1.0 - 0.45 * d)), (x0 - k0 * (0.42 + 0.16 * d), y0 - k0 * (0.25 - 0.45 * d)), (x0 + k0 * (0.42 + 0.16 * d), y0 - k0 * (0.25 - 0.45 * d))]), pt("2c8c4c"))
            c.drawLine(x0, y0 + 0.62 * k0, x0, y0 + 0.95 * k0, pt("7c4c2c", 1, 0.2 * k0))
        else:
            c.drawPath(ell(x0 - 0.26 * k0, y0, 0.32 * k0, 0.32 * k0), pt("e0384c")), c.drawPath(ell(x0 + 0.26 * k0, y0, 0.32 * k0, 0.32 * k0), pt("e0384c")), c.drawPath(kit.poly([(x0 - 0.55 * k0, y0 + 0.12 * k0), (x0 + 0.55 * k0, y0 + 0.12 * k0), (x0, y0 + 0.78 * k0)]), pt("e0384c"))
    for (x0, y0, x1, y1) in ((-0.5, -0.1, -0.12, 0.5), (0.5, 0.0, 0.2, -0.5), (0.05, 0.5, 0.28, 0.02)):
        c.drawLine(x0 * w, y0 * h, x1 * w, y1 * h, pt("4c4060", 0.22, 0.012 * w)), c.drawLine(x0 * w + 0.008 * w, y0 * h, x1 * w + 0.008 * w, y1 * h, pt("ffffff", 0.35, 0.006 * w))
    for sx in (-1, 1):
        c.save(), c.translate(sx * 0.03 * w, h * 0.46 * sx), c.rotate(8 * sx), c.drawPath(rr(-0.09 * w, -0.03 * w, 0.18 * w, 0.06 * w, 1), pt("fff8d8", 0.6)), c.restore()
    c.drawPath(rr(-w / 2, -h / 2, w, h, w * 0.02), pt("10081c", 1 - svet))
    c.restore()


def tolpa18(c, t, dx, z, blizko=1.0, prohod=None):
    """Ряды спин и плакаты; z — приближение камеры; prohod 0…1 — ты протискиваешься сквозь ближний ряд."""
    c.save(), c.translate(540, 900), c.scale(z, z), c.translate(-540 + dx, -900)
    c.saveLayer(None, skia.Paint(ImageFilter=skia.ImageFilters.Blur(2.6 * blizko, 2.6 * blizko)))
    for i in range(13):
        chelovechek(c, -60 + 100 * i + 0.3 * dx, 1040, 330 + 30 * ((i * 7) % 3), 40 + i, t, "2a2350", "6c74c8", 0.35)
    for i, (x, y, w, s) in enumerate(((120, 560, 190, 3), (905, 575, 185, 1))):
        plakat(c, x + 0.3 * dx, y, w, i + 7, t, s, 0.62)
    c.restore()
    c.saveLayer(None, skia.Paint(ImageFilter=skia.ImageFilters.Blur(3.6 * blizko + 0.01, 3.6 * blizko + 0.01)))
    for i in range(8):
        if i in (3, 4) and prohod is None:
            continue
        chelovechek(c, -40 + 166 * i + 0.8 * dx, 1300, 560 + 40 * ((i * 5) % 3), 70 + i, t, "17132f", "5c6cd8" if i < 4 else "d86c74", 0.75)
    for i, (x, y, w, s) in enumerate(((235, 400, 330, 0), (850, 430, 310, 2))):
        plakat(c, x + 0.8 * dx, y, w, i, t, s, 0.86)
    c.restore()
    c.restore()
    if prohod is not None:
        for i, (x, w, y, h) in enumerate(((330, -1, 1980, 1180), (820, 1, 2060, 1300))):
            k = prohod ** 1.3
            c.save(), c.translate(540, 1000), c.scale(1 + 0.75 * k, 1 + 0.75 * k), c.translate(-540, -1000)
            c.saveLayer(None, skia.Paint(ImageFilter=skia.ImageFilters.Blur(1.5 + 9 * k, 1.5 + 9 * k)))
            chelovechek(c, x + w * 430 * k, y, h, (92, 101)[i], t, "141028", ("7c94ff", "ff7c84")[i], 1.0)
            c.restore(), c.restore()


def ulica18(t, v):
    X = Heap()
    Ul.town(X), Ul.svet(X, 26, 1)
    return go.Far((Ul.init()["pl"], X, v, ((-9.0, 24, 2), 22.0)), soft=7.0)


def svet18(Q, t, sil=1.0):
    a, b = mig(t)
    Q.light((-0.80, 0.05, 1.70), "ffd8b0", 1.5, 0.42 * sil), Q.light((-0.75, 1.15, 1.75), "4c7cff", 1.5, (0.35 + 1.5 * a) * sil), Q.light((0.85, 1.05, 1.70), "ff4c58", 1.4, (0.30 + 1.0 * b) * sil)


TM, TO = 3.05, 4.66  # макро ладони; нос в её пальцах
TL = 5.70  # лицо


def rama(t):
    """Юля обернулась; макро ладони; нос в пальцах на фоне свитера; лицо."""
    if t < TM:
        k = io_(t, TA, TM)
        return (np.array([mix(-0.05, 0.03, k), mix(-0.36, -0.28, k), 1.49]), np.array([0.02, 1.0, 1.36]), 26.0, 1.5 - 1.5 * k)
    if t < TO:
        k = io_(t, TM, TO)
        N = np.array([0.030, -0.075, 1.352])
        return (N + np.array([mix(0.10, 0.03, k), mix(-0.36, -0.31, k), 0.17]), N + np.array([0.004, 0.0, -0.022]), 22.5, mix(4.0, 0.0, k))
    if t < TL:
        k = io_(t, TO, TL)
        N = np.array([-0.045, 0.300, 1.262])
        return (N + np.array([mix(-0.09, -0.02, k), -0.40, 0.055]), N + np.array([0.022, 0.0, -0.022]), 17.0, mix(-3.0, 0.0, k))
    k = io_(t, TL, BR)
    return (np.array([0.035, mix(-0.40, -0.30, k), 1.485]), np.array([0.022, 1.0, 1.405]), 21.0, 0.4 * sin(0.8 * t))


def yu18(t):
    """Юля и твоя ладонь; возвращает слои без фона."""
    v = rama(t)
    E = v[0]
    o, f, zh = RT_.rech(t, SL_Y)
    mg = max(gorb(t, 1.70, 1.92), gorb(t, 2.70, 2.86), gorb(t, 6.42, 6.58))
    vn = 0.0  # смотрит вниз на нос
    zl = io_(t, 4.2, 4.6)
    P = dict(look=-0.06 + 0.04 * vn, lookY=0.02 + 0.42 * vn, open=(0.46 - 0.06 * vn) * (1 - 0.95 * min(1, mg)), mouth="spok", talk=0.95 * o, wi=f - 0.10, szh=zh, by=0.02 + 0.06 * zl, bi=-0.30 + 0.24 * zl, bo=0.06 - 0.06 * zl, browUp=0.0)
    pov_ = io_(t, TA + 0.12, TA + 0.72)  # обернулась
    P["look"] += 0.30 * (1 - pov_)
    m = Obem("yulya", np.array([0.02, 0.60, 1.40]), P, lean=1 + 2 * io_(t, VZ, 4.4), roll=-1.0, yaw=6 - 2 * vn - 42 * (1 - pov_), nod=1 + 5 * vn + 1.5 * o, tilt=-3 + 2 * zl, k=0.94, L=(-0.70, -0.55, 0.46))
    m.ruka(1, np.array([0.225, 0.58, 0.82]), [("relax", 1.0)], un(np.array([0.0, -0.10, -1.0])), un(np.array([1.0, -0.2, 0.0])), None, (0.6, 0.7, -0.2))
    X = Kucha()
    R = X  # обе руки и нос в одной глубине: иначе нос в миг передачи прыгал за пальцы
    # твоя ладонь с носом
    up = io_(t, TM - 0.02, TM + 0.02)
    dn = io_(t, VZ + 0.30, VZ + 0.90)
    N = None
    if 0 < up and dn < 1:
        mm = pov(TV18, dz=-0.26, dy=-0.10, lean=8)
        Wt = np.array([0.070, -0.205, 1.318])
        W = Wt + np.array([0.02, -0.12, -0.20]) * (1 - up) + np.array([0.02, -0.10, -0.22]) * dn + np.array([0, 0, 0.0022 * sin(9 * t)])
        # щепоть: большой с ближней стороны, указательный и средний с дальней; отпустил — пальцы раскрылись
        N = Np0() + (W - Wt)
        HN = H15.H("нос")
        ot = io_(t, VZ, VZ + 0.16)
        HN.derzhit(mm, N, *RUK18, (0.7, -0.3, -0.7), doli=None if ot == 0 else [(HN.imya, 1 - ot), ("relax", 0.4 * ot), ("open2", 0.6 * ot)])
        mm.v_scenu(R)
        if t < VZ:
            R.add(BQ["нос"], T_(*N))
    # её рука берёт нос и держит у груди
    h = io_(t, VZ - 0.42, VZ)
    pod = io_(t, VZ + 0.04, VZ + 0.52)
    br = in_(t, BR - 0.16, TK, 1.6)
    f0, b0 = H15.ot_glaza((0.25, 0.75, -0.60), (0.55, -0.35, -0.75))  # берёт сверху, большой к нам
    f1, b1 = H15.ot_glaza((0.0, 1.0, -0.12), (0.80, 0.0, 0.60))
    N1 = np.array([-0.045, 0.300, 1.262 + 0.003 * sin(2.2 * t)])
    if t >= VZ - 0.42:
        Ns = vlerp(Np0(), N1, pod)
        Ns = Ns + np.array([-0.24, -0.16, 0.12]) * br
        Ns = Ns + np.array([0.0, -0.035, 0.105]) * sin(pi * min(1.0, pod * 1.15)) ** 0.8 * (pod < 0.87)  # сперва вверх из ладони, потом к себе: не сквозь пальцы
        ff_, bb_ = un(vlerp(f0, f1, pod)), un(vlerp(b0, b1, pod))
        HY = H15.H("нос", -1, m.k)
        W, ff_, bb_ = HY.osi(Ns, ff_, bb_)
        W = vlerp(np.array([-0.24, 0.50, 0.90]), W, h)
        W = W + np.array([0.0, 0.05, 0.13]) * sin(pi * h)  # и берёт сверху
        m.ruka(-1, W, [(HY.imya, h), ("relax", 1 - h)] if h < 1 else [(HY.imya, 1.0)], ff_, bb_, None, (-0.75, 0.3, -0.6))
        if t >= VZ and t < TK:
            fl = max(0.0, t - (BR + 0.12))
            X.add(BQ["нос"], T_(*(Ns + np.array([-1.6 * fl, -0.6 * fl, 1.2 * fl]))))
    else:
        m.ruka(-1, np.array([-0.225, 0.58, 0.82]), [("relax", 1.0)], un(np.array([0.0, -0.10, -1.0])), un(np.array([-1.0, -0.2, 0.0])), None, (-0.6, 0.7, -0.2))
    m.v_scenu(X), YU.pryadi(X, m, t)
    svet18(X, t)
    q = Ob.holst(BQ["лицо день"])
    q.L, q.tn = np.array([-0.70, -0.55, 0.46]), np.array([0.78, 0.76, 0.92, 1.0, 0.5])
    Ob.holst_kadr(("юля18", t), m)
    Zh.vkl((), (), (Ob.MAT["yulya"]["kist"],))
    L = [Near((q, X, v, ((0, 0.6, 1.3), 0.6)), line=0.006, key=901)]
    return L


TV18 = np.array([0.03, -0.60, 1.47])
RUK18 = H15.ot_glaza((-0.10, 0.86, -0.50), (-0.25, 0.45, 0.87))


def Np0():
    """Где твоя рука держит нос, когда его берут."""
    return np.array([0.030, -0.075, 1.352])


def ruk_(t):
    """Чуть живая камера идущего человека."""
    return np.array([0.012 * sin(5.2 * t), 0.0, 0.010 * abs(sin(5.2 * t))])


def cvet(c, t):
    a, b = mig(t)
    for x, y, r, kr, s in ((60, 900, 620, "3c68ff", 0.05 + 0.26 * a), (1040, 880, 600, "ff3c4c", 0.05 + 0.18 * b)):
        c.drawCircle(x, y, r, pt(sh=skia.GradientShader.MakeRadial(skia.Point(x, y), r, [C(kr, s), C(kr, 0.0)]), mode="Plus"))


def telo_yuli(t, v, T0, T1):
    m, X, MP = N18.yulya_rost(t, v, T0, T1)
    svet18(X, t)
    X.light((-0.9, -0.9, 2.0), "ffe4c8", 2.2, 0.45), X.light((0.9, -0.6, 0.9), "8c9cff", 2.0, 0.35)
    q = Ob.holst(BQ["лицо день"])
    q.L, q.tn = np.array([-0.70, -0.55, 0.46]), np.array([0.78, 0.76, 0.92, 1.0, 0.5])
    Ob.holst_kadr(("юля18р", t), m)
    Zh.vkl((), (), (Ob.MAT["yulya"]["kist"],))
    teni = lambda c: (N18.s10n.pyatno(c, v, (0.02, 0.62, 0.0), 0.27, 0.17, 0.6), N18.s10n.pyatno(c, v, (0.03, 0.60, 0.0), 0.16, 0.12, 0.6, 9))
    return [teni, N18.plakat_yuli(t, v, MP), Near((q, X, v, ((0, 0.6, 1.0), 1.15)), line=0.006, key=902)]


def m0(t):
    """Протискиваешься сквозь ряды: чужие спины по бокам, впереди её плакат."""
    init()
    k = io_(t, 0.0, TA + 0.15)
    d = ruk_(t)
    v = (np.array([0.06 - 0.05 * k, mix(-3.55, -2.45, k), 1.50]) + d, np.array([0.04, 1.6, 1.52]) + 0.5 * d, 40.0, 1.2 * sin(2.6 * t))
    kino.look(vin=0.36, con=0.16, sat=1.08, bloom=0.12)
    return N18.fon(t, v, 1.2) + telo_yuli(t, v, TA, TM) + [lambda c: cvet(c, t), N18.blizkie(t, v, 9.0)]


def mr(t):
    """Она оборачивается: вся, с плакатом в руке."""
    init()
    k = io_(t, TA, TM)
    v = (np.array([-0.16 + 0.10 * k, -2.32 + 0.62 * k, 1.30 + 0.06 * k]) + 0.3 * ruk_(t), np.array([0.05, 0.60, 1.16 + 0.05 * k]), 37.0 - 3.0 * k, 1.0 - 1.0 * k)
    kino.look(vin=0.34, con=0.16, sat=1.08, bloom=0.10)
    return N18.fon(t, v, 1.6, 1.3) + telo_yuli(t, v, TA, TM) + [lambda c: cvet(c, t)]


def m1(t):
    init()
    v = rama(t)
    kino.look(vin=0.36, con=0.16, sat=1.08, bloom=0.12)
    makro = t < TL
    return N18.fon(t, v, 3.0, 7.0 if makro else 4.0, bez=(4, 5) if makro else ()) + [lambda c: cvet(c, t)] + yu18(t)


def m2(t):
    """Нос влетает в бак: дальше та же камера в сцене 20."""
    init()
    n = t - TK
    P1 = s20.NOS20
    u = cl(n / 0.30)
    if n < 0.30:
        N = vlerp(np.array([0.62, -0.72, 1.62]), P1 + [0.03, 0, 0], u) + np.array([0, 0, 0.42 * 4 * u * (1 - u) * 0.5])
    else:
        q = cl((n - 0.30) / 0.24)
        N = P1 + np.array([0.03 * (1 - q), 0, 0.10 * 4 * q * (1 - q)])
    return s20.e1(t - DUR, nos=N)


for f_ in (m0, mr, m1, m2):
    f_.build = init
SHOTS = [(m0, 0.0, None), (mr, TA, None), (m1, TM, None), (m1, TO, None), (m1, TL, None), (m2, TK, None)]
BYSTRO = [(0, 1.6, 4), (3.85, 4.75, 5), (6.9, 7.7, 5)]
TITLES = []


def top(c, t):
    if t < 0.10:
        c.drawPaint(pt("04040c", 1 - t / 0.10))

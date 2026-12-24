"""Кадр 4: боковое зеркало. Вадим бежит за машиной, тянет руку и отстаёт."""
import z1
from z1 import *
import lyudi as Y
import wheels
from go import In, Layer

X0 = -9.0
CE = np.array([-1.045, 0.720 - 0.0590, 0.93 + 0.104])  # середина стекла в осях машины
GW, GH, GR = 0.126, 0.086, 0.030
D4 = 1.65
XM, VX = -7.6, 0.10  # откуда смотрим назад и где бежит Вадим


def way(t):
    return 5.0 * t + 3.6 * t * t


def rel(t):
    """На сколько Вадим отстал от зеркала."""
    return 1.62 + 1.25 * t + 3.9 * t * t


def edge(n=9):
    """Край стекла: прямоугольник с круглыми углами, точки в осях стекла."""
    P = []
    for cx, cz, a0 in ((GW - GR, GH - GR, 0), (-GW + GR, GH - GR, 90), (-GW + GR, -GH + GR, 180), (GW - GR, -GH + GR, 270)):
        for i in range(n):
            a = rad_(a0 + 90 * i / (n - 1))
            P.append((cx + GR * cos(a), 0.0, cz + GR * sin(a)))
    return np.array(P)


EDGE = edge()
_D4 = rnd(41).random((150, 6))


def s4(t):
    d, who = night.street(), people()
    tx = who["tx"]
    y = way(t)
    # улица впереди и корпус зеркала
    X = Heap()
    town(X)
    M = drive(X, X0, y, roll=-y / 0.35 * 57.3, brake=0.0, squat=-0.7)
    lamplight(X, y + 8, 1)
    night.flow(X, t, seed=9, n=24, hole=(X0, y, 40), eye=(X0, y), v0=8.0)
    c0 = (M @ np.array([*CE, 1.0]))[:3]
    X.light(c0 + [-1.6, -1.3, 1.0], "ffc27a", 4.0, 0.55)
    k = io_(t, 0.0, D4)
    s = shake(t, [(0.0, 0.0050, 7)]) + 0.0011 * np.array([sin(t * 47), 0, sin(t * 61 + 1)])
    E = c0 + vlerp((-0.022, -0.262, 0.026), (-0.105, -0.40, 0.072), k) + s
    a = c0 + vlerp((0.0, 0, -0.030), (0.016, 0.0, -0.032), k)
    v = (E, a, 46.0, mix(-1.5, 2.5, k))
    # что видно в стекле
    f_ = 540 / math.tan(rad_(23.0))
    G_ = View(E, a, 46.0, W, H, v[3])
    gx, gy, _ = p2(G_, 1.0, c0[None] + EDGE)
    q = 1.0  # смотрим назад так, чтобы Вадим попал в стекло
    fm = 47.0 - 6.0 * k
    fw = 540 / math.tan(rad_(fm / 2))
    ce = p2(G_, 1.0, c0)
    r_ = rel(t)
    Em = np.array([XM, 0.0, 1.05])
    tz = mix(1.36, 0.98, io_(r_, 1.6, 9.0))
    aim = un(np.array([VX * (1 - 0.5 * k), -max(r_, 1.6), tz - 1.05]))
    ax, ay = math.atan2(float(ce[0]) - 540, fw), math.atan2(960 - float(ce[1]), fw)
    yaw = math.atan2(aim[0], aim[1]) - ax
    pit = math.asin(aim[2]) - ay
    dm = np.array([sin(yaw) * cos(pit), cos(yaw) * cos(pit), sin(pit)])
    vm = (Em, Em + dm, fm, v[3] + 0.8 * sin(t * 31) * (1 - k))
    B_ = Heap()
    B_.add(d["low"]).add(d["front"]).add(d["high"]).add(d["street"], T_(0, -(y % night.LY), 0))
    drive(B_, XM - 1.10, -0.70, roll=y / 0.35 * 57.3, brake=1.0, squat=-1.2)
    lamplight(B_, -8, 1)
    for i, (x_, o, kk, p_) in enumerate(((XM + 1.5, 15.0, "sedan", 0), (XM - 3.6, 27.0, "van", 3), (XM + 4.9, 34.0, "sedan", 4), (XM + 1.2, 46.0, "wagon", 2))):
        yy = -(o + 0.62 * (r_ - 1.6))
        wheels.car(d["tx"], B_, kk, T_(x_, yy, 0), roll=t * 900, paint=d["pcar"][p_], far=o > 20)
        B_.light((x_, yy + 3.4, 0.7), "fff0c8", 6.0, 0.55)
    P_ = Heap()
    gone = io_(t, 1.18, 1.55)
    ph = 0.10 + 2.05 * t - 0.45 * gone
    Mv = T_(XM + VX + 0.05 * sin(2 * pi * ph), -r_, 0.0) @ R_("z", 3.0)
    Y.bezhit(P_, tx, Mv, ph, tilt=15.0 - 8 * gone, reach=0.55 + 0.45 * out(t, 0, 0.18) - 1.0 * gone, A=0.42 * (1 - 0.75 * gone), eyes="plea" if t > 0.55 else "yell", mouth=step(t, (0, "yellM"), (0.42, "callM"), (0.58, "gritM"), (0.95, "yellM"), (1.32, "shutM")), jaw=6.0 * (t < 0.5) + 2.0 + 4 * (0.95 < t < 1.3))
    P_.light((XM - 1.2, -r_ + 1.4, 0.9), "ff3a34", 2.6, 0.55)  # стоп-сигналы машины
    P_.light((XM + 1.5, -r_ - 1.6, 1.9), "ffe0a0", 3.4, 0.75)  # фары сзади
    P_.light((XM - 1.6, -r_ + 0.8, 3.2), "ffd08a", 3.4, 0.35)
    clip = list(zip(gx.tolist(), gy.tolist()))
    sd = ((XM, -6, 2), 14.0)
    sp = ((XM + VX, -r_, 1.0), 1.7)

    def wet(c):
        """Тень и отблеск под ногами, брызги, дождь — между улицей и Вадимом."""
        kk = c.getTotalMatrix().getScaleX()
        view = View(*vm[:3], int(round(W * kk)), int(round(H * kk)), vm[3])
        c.save()
        c.clipPath(poly(clip), doAntiAlias=True)
        x, y_, d_ = p2(view, kk, np.array([XM + VX, -r_, 0.02]))
        if d_ > 0.3:
            w_ = 0.42 * fw / float(d_)
            c.drawPath(ell(float(x), float(y_), w_, w_ * 0.26), pt("060a1c", 0.55, blur=w_ * 0.12))
        for i in range(8):  # брызги из-под ног
            b_ = 0.06 + 0.243 * i
            u = t - b_
            if 0 < u < 0.30 and b_ < 1.45:
                spray(c, view, kk, u, (XM + VX + 0.09 * (-1) ** i, -rel(b_) + 0.5 - (rel(t) - rel(b_)) * 0.9, 0.03), (0.1, -1, 0), n=int(80 * (1 - u / 0.3)), seed=8 + i, sp=2.6, life=0.30, a=0.8)
        c.restore()

    def glass(c):
        kk = c.getTotalMatrix().getScaleX()
        vm_ = View(*vm[:3], int(round(W * kk)), int(round(H * kk)), vm[3])
        view = View(*v[:3], int(round(W * kk)), int(round(H * kk)), v[3])
        g_ = poly(clip)
        c.save()
        c.clipPath(g_, doAntiAlias=True)
        rain(c, vm_, kk, t, v=(0, 9, 0), n=420, seed=4, near=0.6, a=0.55)
        x0, x1, y0, y1 = min(gx), max(gx), min(gy), max(gy)
        c.drawPaint(pt(sh=lin(float(x0), float(y0), float(x1), float(y1), [C("7fa4ff", 0.16), C("7fa4ff", 0.02), C("0a1030", 0.18)], [0, 0.45, 1])))
        for i, (a_, b_, r0, vv, e_, h_) in enumerate(_D4):  # капли сдувает разгоном
            big = i % 5 == 0
            R0 = (0.0030 + 0.0016 * r0) if big else 0.0007 + 0.0020 * r0**2
            go = (0.05 + 0.16 * vv) * t * t * 1.6 * (1.0 if big else 0.12)
            P = np.array([((a_ + go) % 1.06 - 0.53) * 2 * GW, -0.001, (0.5 - (b_ + go * 0.55) % 1.0) * 2 * GH])
            Q_ = P - np.array([0.10, 0, -0.055]) * min(0.55, (0.05 + 0.16 * vv) * t * 3.2) * (1.0 if big else 0.10)
            X_, Y_, _ = p2(view, kk, c0[None] + np.array([P, P + [0, 0, R0], Q_]))
            q_ = float(Y_[0] - Y_[1])
            px, py = float(X_[0]), float(Y_[0])
            if big:
                c.drawPath(L.taper([(px, py), ((px + float(X_[2])) / 2, (py + float(Y_[2])) / 2), (float(X_[2]), float(Y_[2]))], [q_ * 1.5, q_ * 0.9, 0.4], 8), pt("cfe0ff", 0.20))
            c.drawPath(ell(px, py, q_ * 0.92, q_), pt(sh=lin(px, py - q_, px, py + q_, [C("0a1230", 0.66), C("33508c", 0.24), C("e6f0ff", 0.66)], [0, 0.55, 1])))
            c.drawPath(ell(px - q_ * 0.28, py - q_ * 0.32, q_ * 0.20, q_ * 0.25), pt("ffffff", 0.95))
        c.drawPath(poly([(x0 + 60, y0 - 20), (x0 + 250, y0 - 20), (x0 + 40, y1 + 20), (x0 - 150, y1 + 20)]), pt("d5e6ff", 0.07))
        c.drawPath(g_, pt("050816", 0.75, 26, blur=9))
        c.restore()
        c.drawPath(g_, pt("0a0e20", 1, 9))
        c.drawPath(g_, pt(sh=lin(float(x0), float(y0), float(x1), float(y1), [C("cfe0ff", 0.95), C("5a74b0", 0.7), C("1a2448", 0.8), C("ff8a70", 0.8)], [0, 0.35, 0.7, 1]), w=3.2))
        rain(c, view, kk, t, v=(0, 9, 0), n=260, seed=2, near=0.5, a=0.42)
        c.drawRect(skia.Rect.MakeWH(W, H), pt(sh=rad(540, 860, 1260, [C("050818", 0.0), C("050818", 0.0), C("050818", 0.60)], [0, 0.48, 1])))

    return [Layer((d["pl"], X, v, (tuple(c0), 3.2), None), S=1024, key=10), Layer((d["pl"], B_, vm, sd, None), clip=clip, S=1024, key=11), wet, In((who["pl"], P_, vm, sp, None), clip, S=1024, key=12), glass]


SHOTS = [(s4, 0.0, None)]
TITLES = [([("«Ма-а-акс!»", 0.0)], 1.1)]
DUR = D4

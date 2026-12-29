"""Финал, кадры 12–13. Без слов: дверь клуба захлопнулась, ботинок встал в лужу.
«А сумка до сих пор у тебя. Вот он, твой шаг: отдать всё. Только кому?»
Рука заканчивает движение, которое вчера не закончила: берётся за ручку. Дальше верхняя пачка, жёлтая лента."""
from p08 import *
import kino, go, p17, p19, f01, f05, ulitsa11 as Ul, salon11 as Sa, nogi11 as N11, night
from p17 import CX, zad_
from p19 import Ruka10, Ruki, svet_pov, cam
from f01 import put_
from f02 import krysha, NOCH, RUK
from osnova import skydome
from risunok import mixc
import f02

T13, DUR = 0.80, 6.30
NASTUP = 0.36  # ботинок встал
VZYAL, PODN, PACH = 3.62, 4.02, 4.86  # пальцы на ручке; приподнял; взгляд на пачку
Y0 = 40.0
_Q = {}
ASF = mat2("aab4dc", "7c86b0", "3c4468", "161a30", "e8f0ff", "6c78a8", hard=0, hiw=0.7, line=0.0, tex=1)
KIRP = mat2("f0d8d0", "b8a4b0", "544a6c", "221e38", "ffe8d8", "8c7c98", hard=0, hiw=0.1, line=0.0, tex=1)
ZHEL = mat2("6c8ca0", "446074", "1c2c40", "0a1220", "e0f0ff", "3c5870", hard=0, hiw=0.7, line=0.45)
ZHELT = mat2("4c5c74", "2c384e", "121a2a", "080c16", "c0d0e8", "2c3c54", hard=0, hiw=0.6, line=0.45)
LAMPA, NEON12 = lum("fff0c0", 1.0), lum("ff4c8c", 1.0)
BRUK = mat2("343a58", "1e2238", "0c0e1a", "05060c", "8c9cd0", "242a44", hard=0, hiw=0.08, line=0.22)
BRYZ = mat2("e8f0ff", "a8c0f0", "5c78b8", "2c3c70", "ffffff", "c8dcff", hard=0, hiw=1.0, line=0.12)
LAMP = np.array([0.80, 1.84, 1.50])  # фонарь на стене справа от двери
Z0 = 6.0  # весь двор поднят: иначе земля движка закрывает отражение


def asfalt(c):
    """Мокрый асфальт 4 × 4 м: зерно, трещины, тёмные пятна воды."""
    c.drawRect(skia.Rect.MakeWH(4, 4), pt("8c90a8"))
    q = rnd(12)
    for _ in range(26):
        x, y, r = q.uniform(0, 4), q.uniform(0, 4), q.uniform(0.15, 0.55)
        c.drawPath(ell(x, y, r, r * q.uniform(0.4, 0.8)), pt("5c607c", 0.45, blur=0.06))
    a = q.random((5200, 4))
    for x, y, r, e in a:
        c.drawCircle(4 * x, 4 * y, 0.005 + 0.009 * r, pt("b4b8d0" if e > 0.6 else "5c6080", 0.40))
    for i in range(7):
        x, y = q.uniform(0, 4), q.uniform(0, 4)
        P = [(x, y)]
        for _ in range(14):
            x, y = x + q.uniform(-0.05, 0.13), y + q.uniform(-0.09, 0.09)
            P.append((x, y))
        c.drawPath(put_(P), pt("2c3048", 0.8, w=0.008))


def kirpich(c):
    """Стена 4 × 3 м: старый кирпич, мокрые потёки."""
    c.drawRect(skia.Rect.MakeWH(4, 3), pt("5c5068"))
    q = rnd(4)
    H_ = 0.0833
    for j in range(36):
        for i in range(-1, 17):
            x = i * 0.25 + (0.125 if j % 2 else 0)
            c.drawPath(rr(x + 0.006, j * H_ + 0.006, 0.238, H_ - 0.012, 0.006), pt(("a05c54", "8c4c4c", "b0685a", "7c4448")[int(q.uniform(0, 4))]))
            c.drawLine(x + 0.014, j * H_ + 0.011, x + 0.230, j * H_ + 0.011, pt("d8948a", 0.45, w=0.005))
    for _ in range(9):
        x, w = q.uniform(0, 4), q.uniform(0.05, 0.22)
        c.drawRect(skia.Rect.MakeXYWH(x, q.uniform(0, 1), w, 3), pt("241c34", 0.28, blur=0.03))


def init():
    if "готово" in _Q:
        return
    p17.init(), p19.init(), f01.init(), f05.init()
    tx = Tex(2048, 2048)
    tx.add("асфальт", 4, 4, asfalt, 330), tx.add("кирпич", 4, 3, kirpich, 170)
    sk, sp = skydome([(0, "080a20"), (0.6, "141838"), (1, "2c2450")], None, None, horizon="1c1838")
    pl = Place(tx.done(), np.full((8, 8, 3), (34, 38, 62), "u1"), (-5, 5, 1.0), sk, sp, L=(0.06, -0.52, 0.85), fog=(24, 24, 56, 8.0, 60.0, 1, 1), dark=0.40)
    pl.tn = np.array([0.70, 0.72, 0.92, 1.0, 0.5])
    _Q["двор"] = pl
    g = Geo()
    uv = lambda: tx.full("асфальт")
    for i in (-1, 0):
        for j in (-1, 0):
            g.face([(4 * i, 4 * j + 2, 0), (4 * i + 4, 4 * j + 2, 0), (4 * i + 4, 4 * j + 6, 0), (4 * i, 4 * j + 6, 0)], ASF, uv())
    _Q["земля"] = g.done()
    g = Geo()
    YD = 2.0
    quad(g, (-0.52 - 4.0, YD, 0.0), (1, 0, 0), (0, 0, 1), 4.0, 3.0, KIRP, tx.full("кирпич"))
    quad(g, (0.52, YD, 0.0), (1, 0, 0), (0, 0, 1), 4.0, 3.0, KIRP, tx.full("кирпич"))
    quad(g, (-0.52, YD, 2.12), (1, 0, 0), (0, 0, 1), 1.04, 0.88, KIRP, tx.uv("кирпич", (0.0, 0.88), (1.04, 0.88), (1.04, 0), (0.0, 0)))
    for x in (-0.50, 0.50):
        rbox(g, (x, YD - 0.03, 1.06), (0.08, 0.16, 2.12), 0.010, ZHELT, n=1)
    rbox(g, (0, YD - 0.03, 2.10), (1.08, 0.16, 0.08), 0.010, ZHELT, n=1)
    rbox(g, (0, YD - 0.16, 0.05), (1.3, 0.42, 0.10), 0.012, ZHELT, n=1)  # порог
    g.tube([(-0.92, YD - 0.09, 0.0), (-0.92, YD - 0.09, 3.2)], 0.055, ZHELT, 18)  # водосток
    for z in (0.7, 1.7):
        g.lathe([(0.064, -0.03), (0.066, 0), (0.064, 0.03)], ZHEL, T_(-0.92, YD - 0.09, z), 24)
    # фонарь: коробка на стене, колпак, лампа
    rbox(g, (LAMP[0], YD - 0.03, LAMP[2] + 0.06), (0.13, 0.06, 0.20), 0.012, ZHELT, n=2)
    g.tube([(LAMP[0], YD - 0.05, LAMP[2] + 0.13), (LAMP[0], LAMP[1] + 0.03, LAMP[2] + 0.17), (LAMP[0], LAMP[1], LAMP[2] + 0.12)], 0.013, ZHELT, 12)
    g.lathe([(0.02, 0.13), (0.05, 0.115), (0.115, 0.025), (0.125, 0.0), (0.117, 0.0), (0.045, 0.10)], ZHEL, T_(*LAMP), 40, 60)
    g.lathe([(0.055 * sin(a), 0.018 - 0.055 * cos(a)) for a in np.linspace(0, pi, 14)], LAMPA, T_(*LAMP), 24, 60)
    _Q["стена"] = g.done()
    g = Geo()  # дверь: ноль — петли слева
    rbox(g, (0.46, 0, 1.04), (0.92, 0.055, 2.04), 0.008, ZHEL, n=1)
    for z in (0.40, 1.04, 1.68):
        rbox(g, (0.46, -0.034, z), (0.88, 0.020, 0.07), 0.005, ZHELT, n=1)
        for i in range(8):
            g.lathe([(0.0, 0.012), (0.009, 0.008), (0.012, 0.0)], ZHEL, T_(0.07 + 0.111 * i, -0.044, z) @ R_("x", 90), 14)
    g.tube([(0.80, -0.03, 0.90), (0.80, -0.085, 0.90), (0.80, -0.085, 1.16), (0.80, -0.03, 1.16)], 0.013, ZHELT, 12)
    _Q["дверь"] = g.done()
    g = Geo()
    quad(g, (-0.5, YD + 0.25, 0.08), (1, 0, 0), (0, 0, 1), 1.0, 2.0, NEON12, None)
    _Q["зал"] = g.done()
    g = Geo()
    N11.tufla(g, np.eye(4), krug=True)
    _Q["ботинок"] = g.done()
    _Q["готово"] = 1


# ------------------------------------------------------------ двор
LC, LR = np.array([0.02, -0.20]), (0.46, 0.27)  # лужа


class Luzha(go.Layer):
    """Лужа: двор вверх ногами, круги от ботинка гнут отражение."""

    def __init__(s, r, clip, t, a=0.85, **k):
        super().__init__(r, clip=clip, **k)
        s.t, s.a = t, a

    def svoy(s, comp, mk, W_, H_, jit, sj, MT, FL_, k, full):
        g4 = go.go4
        cf = g4.clipmask(s.clip, 0, 0, W_, H_, k)
        im, mid = g4.one(s.r, W_, H_, jit, sj, MT, FL_, s.key, s.S, full, s.line, k, cm=cf, lut=np.zeros(len(go.MATS) + 1, "u1"))
        q = im[..., :3].astype("f4") * (mid > 0)[..., None]
        q = cv2.blur(q, (max(1, int(3 * k)), max(1, int(9 * k))))
        w = cam(s.r[2])
        u_, v_ = np.meshgrid((np.arange(W_) + 0.5) / W_ * w.W - w.W / 2, w.H / 2 - (np.arange(H_) + 0.5) / H_ * w.H)
        d = np.stack([u_ / w.F, v_ / w.F, np.ones_like(u_)], -1) @ w.R
        l = np.where(d[..., 2] < -1e-3, (Z0 - w.E[2]) / np.minimum(d[..., 2], -1e-3), 1e3)
        px, py = w.E[0] + d[..., 0] * l, w.E[1] + d[..., 1] * l
        a = np.arctan2((py - LC[1]) / LR[1], (px - LC[0]) / LR[0])
        r = np.hypot((px - LC[0]) / LR[0], (py - LC[1]) / LR[1])
        kr = 1 + 0.10 * np.sin(3 * a + 1) + 0.07 * np.sin(5 * a + 2.2) + 0.035 * np.sin(11 * a + 0.7)
        m = np.clip((kr - r) / 0.035 + 0.5, 0, 1).astype("f4")
        # круги
        rb = np.hypot(px - NOGA[0], py - (NOGA[1] - 0.10))
        n = s.t - NASTUP
        vo = 0.012 * np.sin(px * 60 + s.t * 5) * np.sin(py * 90 - s.t * 4)
        if n > 0:
            fr = 0.10 + 0.75 * n
            vo = vo + np.sin((rb - 0.75 * n) * 105) * np.exp(-(((rb - fr * 0.8) / (0.05 + 0.30 * n)) ** 2)) * exp(-n * 1.6)
        gy = np.gradient(vo, axis=0) / k
        gx = np.gradient(vo, axis=1) / k
        X_, Y_ = np.meshgrid(np.arange(W_, dtype="f4"), np.arange(H_, dtype="f4"))
        q = cv2.remap(q, (X_ + gx * 160 * k).astype("f4"), (Y_ + gy * 420 * k).astype("f4"), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
        b = comp[..., :3].astype("f4")
        voda = b * 0.26
        voda = 255 - (255 - voda) * (1 - q * s.a / 255)
        voda = voda + np.array([255, 226, 200], "f4") * np.clip(-gy * 1.5, 0, 0.34)[..., None]
        kr_ = np.exp(-(((kr - r) / 0.022) ** 2))[..., None] * 0.30
        voda = voda * (1 - kr_) + np.array([255, 220, 196], "f4") * kr_
        mm = (m * cf / 255.0)[..., None]
        w_ = cf > 0 if mk is None else (cf > 0) & (mk >= 2)
        comp[w_, :3] = np.clip(b * (1 - mm) + voda * mm, 0, 255)[w_].astype("u1")


NOGA = np.array([0.045, -0.150])


def shag12(X, t):
    """Ноги выше кадра: правая входит в лужу, левая отстаёт."""
    k = io_(t, 0.02, NASTUP)
    n = t - NASTUP
    F = vlerp((0.13, 0.62, 0.0), (*NOGA, 0.0), k) + np.array([0, 0, 0.17 * sin(pi * k) ** 1.2])
    nos = 20 * io_(k, 0.35, 0.8) * (1 - io_(n, -0.03, 0.07)) - 26 * (1 - io_(k, 0.0, 0.4))
    hp = vlerp((0.13, 0.52, 1.03), (0.11, 0.08, 1.00), io_(t, 0.0, 0.62))
    sg = -0.012 * gorb(t, NASTUP, NASTUP + 0.22)
    Mf = T_(*F) @ R_("z", 5) @ T_(0, 0.07, 0) @ R_("x", -nos) @ T_(0, -0.07, 0)
    X.add(_Q["ботинок"], Mf)
    F2 = np.array([0.235, 0.40, 0.0])
    p2 = -34 * io_(t, 0.40, 0.80)
    M2 = T_(*F2) @ R_("z", -6) @ T_(0, -0.13, 0) @ R_("x", -p2) @ T_(0, 0.13, 0)
    X.add(_Q["ботинок"], M2)
    g = Geo()
    for M, h, b in ((Mf, hp + [0, 0, sg], 0.13), (M2, hp + [0.13, 0.02, sg], 0.09)):
        A = (M @ np.array([0, 0.036, 0.074, 1.0]))[:3]
        Kn = (h + A) / 2 + np.array([0, -b * (1.25 - 0.6 * k if b > 0.1 else 1), 0.03])
        N11.shtanina(g, [tuple(h), tuple(mix(h, Kn, 0.5)), tuple(Kn + [0, 0.012, 0.03]), tuple(Kn + [0, 0.008, -0.06]), tuple((Kn + A) / 2 + [0, 0.014, 0]), tuple(A)], BRUK, seed=int(b * 100))
    X.add(g.done())


def bryzgi12(X, t):
    n = t - NASTUP
    if n <= 0:
        return
    q = rnd(6)
    for i in range(22):
        a, sk, h, r = q.uniform(0, 2 * pi), q.uniform(0.35, 1.0), q.uniform(0.9, 2.1), q.uniform(0.0035, 0.0085)
        z = h * n - 4.9 * n * n
        if z < 0:
            continue
        s_ = 1 - 0.4 * n
        X.add(f01._F["капля"], T_(NOGA[0] + (0.05 + sk * n) * cos(a), NOGA[1] - 0.08 + (0.10 + sk * n) * sin(a), z) @ S_(r * s_))


def s12(t):
    init()
    v = (np.array([0.0, -0.66, Z0 + 0.088 + 0.004 * gorb(t, 0.13, 0.24) - 0.004 * gorb(t, NASTUP, NASTUP + 0.12)]), np.array([0.05, 1.0, Z0 + 0.088 + 0.205]), 37.0, 0.0)
    pl = _Q["двор"]
    a = 30.0 * (1 - in_(t, -0.06, 0.15, 2.0))
    U = np.array([0, 0, Z0])

    def dvor(Q, zemlya):
        if zemlya:
            Q.add(_Q["земля"])
        return Q.add(_Q["стена"]).add(_Q["зал"]).add(_Q["дверь"], T_(-0.46, 1.95, 0.02) @ R_("z", -a))

    def sv(H_, zn=1):
        F = lambda x, y, z: (x, y, Z0 + zn * z)
        H_.light(F(LAMP[0] - 0.02, LAMP[1] - 0.16, LAMP[2] - 0.10), "ffa850", 1.05, 2.3), H_.light(F(0.35, 0.55, 0.85), "ffb464", 0.75, 0.85), H_.light(F(-0.5, 0.4, 0.8), "6c8cff", 0.9, 0.45)
        if a > 0.5:
            H_.light(F(0.42, 1.7, 0.9), "ff4c8c", 0.9, a / 14)
        return H_

    D_, S_h, O_ = Kucha(), Kucha(), Kucha()
    dvor(D_, True), shag12(S_h, t), bryzgi12(S_h, t), dvor(O_, False), shag12(O_, t)
    X, Y, Z = Kucha(), Kucha(), Kucha()
    f05.perenos(X, D_, T_(*U)), f05.perenos(Y, S_h, T_(*U)), f05.perenos(Z, O_, T_(*U) @ np.diag([1.0, 1.0, -1.0, 1.0]))
    sv(X), sv(Y), sv(Z, -1)
    w = cam(v)
    ob = []
    for u in np.linspace(0, 2 * pi, 60, endpoint=False):
        d = w.R @ (np.array([LC[0] + LR[0] * 1.3 * cos(u), max(LC[1] + LR[1] * 1.3 * sin(u), -0.52), Z0]) - w.E)
        ob.append((w.W / 2 + w.F * d[0] / max(d[2], 0.05), w.H / 2 - w.F * d[1] / max(d[2], 0.05)))
    kino.look(vin=0.42, con=0.18, sat=1.10, bloom=0.24)
    return [Far((pl, X, v, ((0, 0.6, Z0 + 0.8), 2.3)), soft=0.0, dim=1.0), Luzha((pl, Z, v, ((0, 0.6, Z0 - 0.8), 2.3)), ob, t, line=0, key=451), Near((pl, Y, v, ((0, 0.2, Z0 + 0.4), 1.2)), line=0.005, key=452)]


# ------------------------------------------------------------ сумка
def ruka13(t, v, y, dz):
    n = t - T13
    f = io_(n, 1.55, 2.45)
    h = io_(n, 2.42, VZYAL - T13)
    k = io_(n, 2.55, VZYAL - T13 + 0.06)
    W3 = vlerp(vlerp((-0.330, -0.560, 0.690), RUK, f), (-0.185, -0.928, 0.884), h) + np.array([0.0012 * sin(t * 27), 0, dz])
    El = W3 + np.array([-0.125, 0.185, -0.030 + 0.02 * h])
    Sh = El + np.array([-0.12, 0.06, -0.10])
    fi, ba = un(np.array([0.30 - 0.12 * h, -1.0, 0.10 - 0.18 * h])), un(np.array([0.10, 0.10 - 0.20 * h, 1.0]))
    o = np.array([CX, y, 0])
    r = Ruka10(cam(v), "maks", o + Sh, o + El, o + W3, [("open1", 0.80 * (1 - k)), ("relax", 0.20 * (1 - k)), ("kulak", 0.86 * k), ("house", 0.14 * k)], fi, ba, left=False, L=(-0.35, 0.30, 0.88), r=(0.060, 0.050, 0.0385), kist_=1.0, sc=16.0, rim="8cb8ff", warm="ffcf9a")
    return Ruki(v, o + W3, [r], svet=svet_pov("ffcf9a", "6f8cff"))


def s13(t):
    """Сумка на том же месте, что вчера; рука берётся за ручку; верхняя пачка."""
    init()
    y, n = Y0, t - T13
    O = lambda x, dy, z: np.array([CX + x, y + dy, z])
    dz = 0.026 * io_(t, PODN, PODN + 0.40)
    M0 = T_(0, 0, dz) @ Sa.mesto(-0.034 * 1.06 + 0.006)
    b, g = io_(n, 0.0, 1.7), io_(n, 1.45, 2.3)
    E = vlerp(vlerp(O(0.050, -0.420, 1.080), O(0.020, -0.500, 1.060), b), O(0.020, -0.400, 1.130), g)
    A = vlerp(vlerp(O(-0.050, -1.260, 0.560), O(-0.055, -1.260, 0.552), b), O(-0.050, -1.240, 0.560), g)
    ug = mix(mix(39.0, 36.5, b), 43.0, g)
    P = p17.mashina(y) @ M0 @ Sa.init()["верх"]
    p, nr = P[:3, 3] + P[:3, 2] * 0.012, un(P[:3, 2])
    d = io_(t, PACH, PACH + 0.52)
    dal = mix(0.46, 0.27, cl((t - PACH - 0.4) / (DUR - PACH - 0.4)))
    dal = mix(dal, 0.115, in_(t, DUR - 0.24, DUR, 1.6))
    Ep = p + un(nr + np.array([0.02, 0.34, 0.10])) * dal
    E, A, ug = vlerp(E, Ep, d), vlerp(A, p, d), mix(ug, 30.0, d)
    v = (E, A, ug, 1.2 * sin(0.8 * t) * (1 - d) - 4.0 * d)
    kach = 0.5 + 0.5 * sin(1.1 * n - 0.6)  # фонарь проходит по пачке

    def vesh(X, M):
        Sa.sumka(X, M @ M0)
        X.light(O(Sa.SX + 0.50, -0.85, 1.20), "ffd090", 1.15, 1.20), X.light(O(Sa.SX - 0.45, -0.95, 1.0), "7ca4ff", 0.9, 0.60), X.light(tuple(p + np.array([0.26 - 0.42 * kach, 0.10, 0.20])), "ffe0a8", 0.30, 0.9 * d)

    pl = Ul.init()["pl"]
    X = Heap()
    Ul.town(X), Ul.svet(X, y - 14, 1), Ul.potok(X, t, seed=4, n=14, hole=(CX, y - 14, 26), eye=(CX, y), v0=5.0)
    kino.look(vin=0.34, con=0.15, sat=1.08, bloom=0.16)
    L = [] if d > 0.9 else [Far((pl, X, v, ((CX, y - 10, 2), 22.0)), soft=5.0), lambda c: p17.steklo_szadi(c, v, y, t, 0.4)]
    L.append(zad_(t, v, vesh, 1.06, 461, y=y))
    if n > 1.5 and d < 0.75:
        try:
            L.append(ruka13(t, v, y, dz).sloy(461, v))
        except ValueError:
            pass
    return L


s12.build = s13.build = init
SHOTS = [(s12, 0.0, None), (s13, T13, None)]
TITLES = []


def top(c, t):
    if t < 0.10:  # из клуба: чернота гаснет вместе с хлопком двери
        c.drawPaint(pt("050308", 1 - t / 0.10))
    b = in_(t, DUR - 0.16, DUR, 1.5)
    if b > 0:
        c.drawPaint(pt("ffd23c", 0.92 * b))

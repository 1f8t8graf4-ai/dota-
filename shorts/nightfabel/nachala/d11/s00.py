"""Сцены 1–3 в новом виде (30.12), 15,77 с.
Свет замирает на «мёртв» → от тебя только край плеча → со спины меньше секунды → он бежит за задним стеклом лицом к нам, камера без склейки падает на сумку →
твои глаза в салонном зеркале, «Я твой единственный друг, а это бабки!» → руки на ободе и один удар на последнем «бабки» → зеркало → утро → бирка → пустая дорога."""
from vid14 import *
import vid14, maks14, mashina14 as M14, u00 as _u, rty14 as RT_, volosy14
from u00 import *
from u01 import _U, _D, _F
from mashina14 import Sa

un = Ob.un
B1, B2, BM, B3_, B3B, SDV_ = 3.28, 4.10, 5.26, 7.14, 9.10, 2.17
UD, B4 = 10.55, 8.80 + SDV_
C1, C2, C3, DUR = 9.98 + SDV_, 11.05 + SDV_, 12.05 + SDV_, 13.60 + SDV_
GLAZ = [np.zeros(3)]


def zam(t):
    """Свет зала замирает на «мёртв» и отпускает на отлёте камеры."""
    a, b = 0.98, 1.50
    return t if t < a else a + 0.02 * (t - a) if t < b else t - 0.98 * (b - a)


# ------------------------------------------------------------ 1. он напротив
_vad0 = _u.vadim0


def vadim0(t):
    m = _vad0(t)
    vz = io_(t, VZG - 0.10, VZG + 0.10)
    vb = io_(t, VZG + 0.04, VZG + 0.34)  # сначала глаза, подбородок за ними
    m = Obem("vadim", m.nk, dict(m.P), lean=-4 + 3 * vb, roll=0.4, yaw=mix(-7, 5, vb), nod=mix(25.0, 1.5, vb), tilt=0.5 + 0.8 * sin(1.1 * t), L=(-0.45, -0.62, 0.64))
    m0 = _vad0(t)
    m.arms = m0.arms
    lx, ly = m.P["look"], m.P["lookY"]
    RT_.vzglyad(m, GLAZ[0])
    m.P["look"], m.P["lookY"] = mix(-0.22, m.P["look"], vz), mix(0.84, m.P["lookY"], vz)
    return m


def a1(t):
    rezhim(0, True)
    init0()
    tq = tq_(t)
    k, q = io_(t, -0.3, O2), 1 - (1 - cl((t - O2) / 0.70)) ** 3.0
    d = io_(t, O2 + 0.3, B1 + 0.6)
    E = vlerp((0.000, -0.960 + 0.050 * k, 5.385), (-0.115 + 0.010 * d, -1.640 + 0.060 * d, 5.600 - 0.010 * d), q)
    A = vlerp((0.052, 0.500, 5.262 + 0.012 * k), (0.085, 0.450, 5.100), q)
    v = (E, A, mix(20.5 - 1.8 * k, 21.0 - 0.6 * d, q), mix(-0.8, 0.0, q) + 2.0 * sin(pi * q))
    GLAZ[0] = E
    m = odin(("у0в", tq), lambda: vadim0(tq))
    Ob.holst(_D["пл"])
    Ob._T[0]["kadr"] = None  # свет стоит, а лицо живёт: рисунок кладётся каждый кадр
    tz = zam(tq)
    VREMYA[0] = tz
    L, pl, c_ = _u.mesto(tz, v, m, stak=False)
    M = kach0(tq)
    L.append(Stakan(v, M, t, (pl, pered(m, M[:3, 3], cam(v).E), v, c_), napitok(tq), line=0, key=153))
    if t > O2 + 0.10:
        m2 = odin(("у3м", 0.4), lambda: maks3(0.4))
        L.append(_u.plecho(odin(("у3сп", 0.4), lambda: [*spina(m2), *volosy14.dobav(m2)]), pl, v, c_, 9.0, 167, "vadim"))
    tm = 0.34 * (1 - io_(t, 1.42, 1.60)) * io_(t, 0.94, 1.02)  # зал притух, пока он смотрит
    if tm > 0.01:
        x, y = 560, 640
        L.append(lambda c: c.drawRect(skia.Rect.MakeWH(1080, 1920), pt(sh=skia.GradientShader.MakeRadial(skia.Point(x, y), 1150, [C("04020a", 0.0), C("04020a", 0.25 * tm), C("04020a", min(1.0, 2.2 * tm))], [0, 0.42, 1]))))
    return L


# ------------------------------------------------------------ 2. вчера
def b1(t):
    """Со спины меньше секунды: он уже бежит и машет."""
    rezhim(0)
    return p20v.s1(p20v.T0 + 0.62 + (t - B1))


def beg(t, y):
    """Вадим за машиной, лицом к нам: бежит, машет, кричит; за край стекла видно по пояс."""
    n = t - B2
    d = 2.50 + 0.30 * n + 0.62 * n * n  # отстаёт
    ph = 2 * pi * 2.35 * n
    bob = 0.045 * abs(sin(ph / 2 + 0.3)) - 0.02
    nk = np.array([CX - 0.045 + 0.030 * sin(ph / 2), y - d, 1.385 + bob])
    kr = 0.55 + 0.45 * sin(9.0 * n + 0.6)
    P = dict(open=0.62, mouth="spok", talk=2.1 * max(0.12, kr), wi=0.0, bi=-0.50, bo=0.25, by=-0.30, tag=0)
    m = Obem("vadim", nk, P, fwd=(0.02, 1, 0), lean=13, roll=2.5 * sin(ph / 2), yaw=3 * sin(ph / 2 + 1), nod=-8 + 2.5 * kr, tilt=3 * sin(ph / 2 + 0.7), L=(0.35, 0.72, 0.60))
    RT_.vzglyad(m, (CX, y - 0.4, 1.10))
    mh = sin(2 * pi * 2.0 * n)
    m.ruka(1, nk + np.array([-0.300 + 0.070 * mh, 0.200, 0.105 + 0.02 * mh]), [("open2", 1.0)], un(np.array([0.25 * mh, 0.10, 1.0])), un(np.array([0.05, -1.0, 0.05])), None, (-0.9, 0.0, -0.35))
    q = sin(ph / 2)
    m.ruka(-1, nk + np.array([0.190, 0.150 + 0.170 * q, -0.300 + 0.100 * q]), [("relax", 1.0)], un(np.array([-0.30, 0.80, 0.50])), un(np.array([0.90, 0.05, 0.10])), None, (0.8, -0.8, -0.3))
    return m


POV = 5.98


def b2(t):
    """Одним движением: он за задним стеклом → сумка на диване. Поворот бросает её на ремень уже после того, как камера пришла."""
    rezhim(0)
    init0()
    tq = tq_(t)
    n, m_ = t - B2, t - POV
    k = cl((t - BM) / (B3_ - BM))
    y = 40.0 + 15.0 * n
    yq = 40.0 + 15.0 * (tq - B2)
    q = io_(t, BM, BM + 0.52)
    nk = io_(t, POV - 0.22, POV + 0.10) * (1 - io_(t, POV + 0.45, POV + 0.95))
    ud = exp(-m_ * 6) * sin(m_ * 26) if m_ > 0 else 0.0
    dx = 0.115 * io_(t, POV - 0.12, POV + 0.08) + 0.030 * ud - 0.045 * io_(t, POV + 0.50, POV + 0.90)
    sh = shake(t, [(POV + 0.06, 0.007, 5.5)]) + 0.0016 * np.array([sin(t * 19), 0, sin(t * 26)]) * (1 - q)
    E = vlerp((CX + 0.012, y - 0.42 + 0.03 * n, 1.035), (CX + 0.050 - 0.040 * k, y - 0.300 - 0.250 * io_(k, 0.0, 1.0), 1.150 - 0.060 * io_(k, 0, 1)), q) + sh
    A = vlerp((CX - 0.018, y - 2.6, 1.150), (CX + Sa.SX + 0.030 + 0.5 * dx, y - 1.26, 0.560 - 0.015 * k), q) + 0.6 * sh
    v = (E, A, mix(25.0, 50 - 5 * k, q), mix(1.5, mix(-2.0, 1.0, k), q) + 3.0 * nk)
    M0 = Sa.mesto(-0.034 * 1.08 + 0.006 + 0.004 * abs(ud), 183 - 9 * nk, dx) @ R_("y", 6.5 * nk + 3.0 * ud)
    kch = 24 * exp(-max(m_, 0) * 3.2) * sin(max(m_, 0) * 15) if m_ > 0 else 3 * sin(t * 9)
    Mb = T_(0, 0.060, 0) @ R_("x", 0.4 * kch) @ R_("z", kch) @ T_(0, -0.060, 0)

    def vesh(X, M):
        sk = 0.028 * abs(sin(m_ * 15)) * exp(-m_ * 5) if m_ > 0 else 0.0
        Sa.sumka(X, M @ M0, birka=Mb, skok=sk)
        X.add(Sa.remen(1.0, 1.0), M @ M0)
        if t < BM + 0.45:
            X.add(Sa.pered(), M).add(M14.zaplata(), M)  # потолок над задним стеклом
        f = 0.5 + 0.5 * sin(y / 2.6)
        X.light((CX + Sa.SX + 0.3 * cos(y / 2.6), y - 1.05, 1.05), "ffe2a0", 0.85, 0.16 + 0.42 * f)

    kino.look(vin=0.36, con=0.16, sat=1.06, bloom=0.10)
    a = rad_(-16 * nk)
    d = A - E
    vf = (E, E + np.array([d[0] * cos(a) - d[1] * sin(a), d[0] * sin(a) + d[1] * cos(a), d[2]]), v[2], v[3])
    L = [go.Far((Ul.init()["pl"], p17.szadi(t, y, vf), vf, ((CX, y - 14, 2), 26.0)), soft=5.0)]
    if t < BM + 0.40:
        m = odin(("с0б", tq), lambda: beg(tq, yq))
        pl = Ob.holst(_D["пл"])
        pl.L, pl.tn = np.array((0.35, 0.72, 0.60)), np.array([0.78, 0.86, 1.06, 1.0, 0.5])
        Ob.holst_kadr(("с0б", tq), m)
        Zh.vkl((), (), (Ob.MAT["vadim"]["kist"],))
        X = Kucha()
        m.v_scenu(X)
        P0 = np.array([m.nk[0], m.nk[1], 1.3])
        X.light(tuple(P0 + [0.25, 1.05, -0.45]), "ff4a3c", 2.2, 0.80), X.light(tuple(P0 + [-1.0, 0.7, 1.4]), "ffd8a0", 2.8, 0.75), X.light(tuple(P0 + [0.9, -0.5, 0.9]), "6c9cff", 2.0, 0.9)
        s_ = np.array([0, yq - y, 0])  # фигура стоит на миг съёмки, камера едет: сдвигаем вид, чтобы не двоилась
        L.append(Near((pl, X, (E + s_, A + s_, v[2], v[3]), (tuple(P0), 1.0)), line=0.008, key=501))

        def dozhd(c):
            kk = c.getTotalMatrix().getScaleX()
            MX.rain(c, go.View(*v[:3], int(round(W * kk)), int(round(H * kk)), v[3]), kk, t, v=(0, -11, 0), n=260, seed=7, near=1.9, a=0.55)

        L.append(dozhd)
    return [*L, lambda c: p17.steklo_szadi(c, v, y, t), p17.zad_(t, v, vesh, 1.08 + 0.25 * abs(ud), 191, y=y)]


# ------------------------------------------------------------ крик
KRIK = [("Я", 7.72, 7.82), ("твой", 7.86, 8.06), ("единственный", 8.10, 8.62), ("друг", 8.66, 8.90), ("а", 9.12, 9.18), ("это", 9.20, 9.36), ("бабки", 9.38, 9.70), ("Бабки", 9.84, 10.10), ("сука", 10.14, 10.40), ("бабки", 10.50, 10.86)]
y0_ = lambda t: 60 + 17 * (t - B3_)


def salon(X, y, t, rul=0.0, sk=118.0):
    D, M = Sa.init(), mashina(y)
    for a_ in ("перёд", "капот"):
        X.add(D[a_], M)
    M14.shitok(X, M, sk)
    X.add(D["руль"], M @ Sa.RULM @ R_("z", rul))
    Dv = Sa.Sbor()
    Sa.dvorniki(Dv, 50 - 46 * cos(2 * pi * t / 1.15))
    for a_, b_ in Dv:
        X.add(a_, M @ b_)
    return D, M


def b3(t):
    """Твои глаза в салонном зеркале: «Я твой единственный друг»."""
    rezhim(0)
    init0()
    k = cl((t - B3_) / (B3B - B3_))
    y = y0_(t)
    o, f, zh = RT_.rech(t, KRIK)
    u = max(0.0, o - 0.2)
    dr = np.array([0.0016 * sin(t * 21), 0, 0.0020 * sin(t * 29)])
    v = (np.array([CX - 0.265 + 0.030 * k, y - 0.245 + 0.075 * k, 1.205]) + dr, np.array([CX - 0.004, y + 0.335, 1.176]) + 0.5 * dr, 27.0 - 3.5 * k, -1.2 + 1.6 * k)
    X, ov = p17.ulica(t, y, v, dozhd=1.0, skor=17, n=26)
    Y = Kucha()
    D, M = salon(Y, y, t, 2.0 * sin(t * 4))
    Y.light((CX - 0.05, y - 0.10, 1.32), "ffd8a0", 1.6, 0.50), Y.light((CX - 0.40, y + 0.10, 1.05), "7ca4ff", 1.2, 0.45)
    _u._fon(Y, y)
    Zh.vkl((), (), ())
    kino.look(vin=0.36, con=0.16, sat=1.06, bloom=0.16)

    def ekr(c, w, k_, *_):
        Sa.na_ekran(c, w, k_, M @ M14.ZM, 0.242, 0.0582, 1040, 250, M14.glaza(t, k_, mig=gorb(t, 7.44, 7.58), krik=min(1.0, 1.2 * u)), y=-0.0088)

    return [go.Far((Ul.init()["pl"], X, v, ((CX, y + 14, 2), 26.0)), soft=3.4, over=ov), go.Near((D["pl"], Y, v, ((CX, y + 0.2, 1.1), 0.90), None, ekr), line=0.004, key=172)]


kist10.POZY.setdefault("ладонь14", dict(index=(4, 4, 6, 4), middle=(0, 4, 6, 4), ring=(-4, 6, 8, 4), little=(-8, 8, 8, 4), thumb=(-20, 10, 6, 4, 4)))


def ruki(t, y):
    """Обе кисти на ободе. На последнем «бабки» правая взлетает и один раз бьёт кулаком по середине руля."""
    o = np.array([CX, y, 0.0])
    m = Obem("ty", o + np.array([-0.350, -0.330, 1.120]), dict(open=0.5), fwd=(0, 1, 0), lean=10)
    m.tolko = True
    dr = 0.0016 * np.array([sin(t * 37), sin(t * 31), sin(t * 43)])  # руки трясёт
    zam_, ud = io_(t, 10.12, 10.40), in_(t, UD - 0.115, UD, 2.0)
    ot = io_(t, UD + 0.16, UD + 0.42)
    a0 = M14.hvat(m, 1, o + dr, 152)
    if zam_ <= 0:
        M14.hvat(m, -1, o - dr, -28, pole=(0.55, -0.35, -0.90))
        return m
    m1 = Obem("ty", o + np.array([-0.350, -0.330, 1.120]), dict(open=0.5), fwd=(0, 1, 0), lean=10)
    a = M14.hvat(m1, -1, o, -28, pole=(0.55, -0.35, -0.90))
    N = M14.RN
    W0, R0 = a["W"], a["R"]
    f1, b1_ = un(np.array([-0.16, 0.42, 0.90])), un(np.array([0.93, -0.20, 0.20]))
    f2 = un(np.array([-0.46, 0.80, 0.10]) - N * (np.array([-0.46, 0.80, 0.10]) @ N))
    b2_ = un(np.cross(f2, N))
    b2_ = b2_ if b2_[0] > 0 else -b2_
    hub = o + (Sa.RULM @ np.array([0.0, -0.006, 0.027, 1.0]))[:3]
    W1 = o + np.array([-0.262, 0.085, 1.120])
    otd = 0.012 * exp(-max(t - UD, 0) * 14) * abs(sin(max(t - UD, 0) * 40))
    W2 = hub + N * (0.043 + otd) - f2 * 0.082
    W3 = W2 + N * 0.020 + np.array([0.02, -0.01, 0.01])
    f0, b0 = un(R0[:, 1]), un(R0[:, 2])
    if t < UD - 0.115:
        W, f, b = vlerp(W0, W1, zam_) + np.array([0, 0, 0.03 * sin(pi * zam_)]), un(vlerp(f0, f1, zam_)), un(vlerp(b0, b1_, zam_))
        ps = [("обод14", 1 - zam_), ("кулак14", zam_)] if zam_ < 1 else [("кулак14", 1.0)]
    else:
        W, f, b = vlerp(vlerp(W1, W2, ud), W3, ot), un(vlerp(f1, f2, ud)), un(vlerp(b1_, b2_, ud))
        ps = [("кулак14", 1.0)]
    m.ruka(-1, W, [p for p in ps if p[1] > 1e-3], f, b, None, tuple(vlerp((0.55, -0.35, -0.90), (0.40, -0.45, -0.85), zam_)))
    return m


def b3b(t):
    """Снизу сбоку, со стороны пассажира: побелевшие пальцы на ободе, стрелки, дождь; камера ровная."""
    rezhim(0)
    init0()
    tq = tq_(t)
    k = cl((t - B3B) / (B4 - B3B))
    y = y0_(tq)
    e = max(0.0, t - UD)
    sh = shake(t, [(UD, 0.012, 7.0)])
    dr = 0.0010 * np.array([sin(t * 21), 0, sin(t * 29)])
    v = (np.array([CX + 0.030 - 0.030 * k, y - 0.300 + 0.020 * k, 1.045]) + sh + dr, np.array([CX - 0.310, y + 0.275, 0.925]) + 0.7 * sh, 50 - 4 * k, 0.0)
    yu = y0_(t)
    vu = (v[0] + [0, yu - y, 0], v[1] + [0, yu - y, 0], v[2], v[3])
    X, ov = p17.ulica(t, yu, vu, dozhd=1.0, skor=17, n=26)
    m = odin(("с0р", tq), lambda: ruki(tq, y))
    Y = Kucha()
    D, M = salon(Y, y, t, 3 * sin(t * 5) + (6 * exp(-e * 7) * sin(e * 30) if e > 0 else 0), 118 + 6 * sin(t * 2))
    ch = CH12.nadet(m, 0)
    m.v_scenu(Y), Y.add(*ch)
    Y.light((CX - 0.36, y + 0.22, 1.02), "8cb4ff", 0.60, 0.45), Y.light((CX + 0.10, y - 0.30, 1.30), "ffd0a0", 1.5, 0.75), Y.light((CX - 0.75, y + 0.05, 1.20), "7ca4ff", 1.2, 0.75)
    Y.light((CX + 0.05, y - 0.02, 1.28), "9cb8ff", 1.05, 1.35)
    f = 0.5 + 0.5 * sin(yu / 2.6)
    Y.light((CX - 0.30 + 0.4 * cos(yu / 2.6), y + 0.45, 1.25), "ffc880", 0.9, 0.20 + 0.55 * f)
    _u._fon(Y, y)
    Zh.vkl((), (), (Ob.MAT["ty"]["kist"],))
    kino.look(vin=0.36, con=0.17, sat=1.06, bloom=0.16)

    def ekr(c, w, k_, *_):
        Sa.na_ekran(c, w, k_, M @ Sa.TELM, 0.0735, 0.1565, 390, 830, Sa.telefon(lambda q: q.drawRect(skia.Rect.MakeWH(390, 830), pt(sh=lin(0, 0, 0, 830, ["10183c", "070a1c"])))))

    return [go.Far((Ul.init()["pl"], X, vu, ((CX, yu + 14, 2), 26.0)), soft=3.4, over=ov), go.Near((D["pl"], Y, v, ((CX - 0.2, y + 0.1, 1.05), 0.95), None, ekr), line=0.003, key=171)]


def sdvinut(f):
    g = lambda t: f(t - SDV_)
    g.build = init0
    return g


for f_ in (a1, b1, b2, b3, b3b):
    f_.build = init0
TITLES = []


def top(c, t):
    if 0 <= t - UD < 0.05:  # удар: один короткий отсвет
        c.drawRect(skia.Rect.MakeWH(1080, 1920), pt("ffd8b0", 0.16 * (1 - (t - UD) / 0.05)))


_u.SHOTS = [(a1, 0.0, None), (b1, B1, None), (b2, B2, None), (b3, B3_, None), (b3b, B3B, None), (sdvinut(_u.b4), B4, None), (sdvinut(_u.c1), C1, None), (sdvinut(_u.c2), C2, None), (sdvinut(_u.c3), C3, None)]
SHOTS = vid14.scena(_u, 0.06)

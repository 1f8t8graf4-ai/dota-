"""Сцены 1–3 в новом виде (30.12), 15,77 с.
Свет замирает на «мёртв» → от тебя только край плеча → со спины меньше секунды → он бежит за задним стеклом лицом к нам, камера без склейки падает на сумку →
твои глаза в салонном зеркале, «Я твой единственный друг, а это бабки!» → руки на ободе и один удар на последнем «бабки» → зеркало → утро → бирка → пустая дорога."""
from vid14 import *
import vid14, maks14, vremya14, mashina14 as M14, u00 as _u, rty14 as RT_, volosy14
from u00 import *
from u01 import _U, _D, _F
from mashina14 import Sa
import salon14 as S14, dengi14 as DE, kozha14
from hvat14 import Hvat
import portret00 as P00

un = Ob.un
B1, B2, BM, B3_, B3B = 3.92, 4.50, 5.26, 8.10, 9.46  # под запись 30.12
UD, B4 = 11.53, 11.90
C1, C2, C3, DUR = 13.13, 14.27, 15.38, 16.40
VZG, O2 = 1.00, 1.98  # поднял глаза на «друг»; камера полетела назад
POR = 1.16  # «мёртв»: портрет с лентой до «И он сидит»
GLAZ = [np.zeros(3)]


def zam(t):
    """Свет зала замирает на «мёртв» и отпускает на отлёте камеры."""
    a, b = 1.18, 1.98
    return t if t < a else a + 0.02 * (t - a) if t < b else t - 0.98 * (b - a)


# ------------------------------------------------------------ эффекты первых секунд
Ob.SHEYA_SV.add("vadim")
Ob.SHEYA["vadim"] = 0.5  # голова стоит на шее, а не в вороте


def konfetti(t, v, blizko, n=70, sid=2):
    """Золотая фольга в воздухе: крутится, ловит свет; на «мёртв» замирает вместе с залом. blizko — перед ним или за ним."""
    w = cam(v)
    q = np.random.default_rng(sid + 10 * blizko)
    A = [(q.uniform(-1.0, 1.0), q.uniform(-0.55, 0.05) if blizko else q.uniform(1.0, 5.0), q.uniform(4.2, 7.2), q.uniform(0.35, 0.65), q.uniform(0, 6.3), q.uniform(3, 9), int(q.integers(4))) for _ in range(n)]

    def f(c, *_):
        for x, y, z, vz, ph, vr, k in A:
            x = x * (1 if blizko else 2.6)
            z = 4.55 + ((z - vz * t - 4.55) % 2.6)
            d = (np.array([x + 0.07 * sin(2.1 * t + ph), y, z]) - w.E) @ w.R.T
            if d[2] < 0.18:
                continue
            X, Y, s_ = d[0] / d[2] * w.F + w.W / 2, w.H / 2 - d[1] / d[2] * w.F, w.F / d[2]
            if not (-60 < X < w.W + 60 and -60 < Y < w.H + 60):
                continue
            if blizko and abs(X - 0.5 * w.W) < 0.33 * w.W and 0.16 * w.H < Y < 0.90 * w.H:
                continue  # лицо, стакан и стол не закрываем: кусок фольги висел над стаканом как лёд
            a = vr * t + ph
            hw, hh = 0.0105 * s_, 0.0060 * s_ * (0.15 + 0.85 * abs(cos(a)))
            bl = max(0.0, cos(a)) ** 6
            col = ("ffc04c", "ffdc8c", "ff5c8c", "7cb0ff")[k]
            c.save(), c.translate(X, Y), c.rotate(math.degrees(ph + 0.6 * a))
            lep = skia.Path()  # лепесток тонкой фольги: края закручены, а не квадратик
            iz = 0.45 * hw * sin(a + ph)
            lep.moveTo(-hw, -0.5 * hh), lep.quadTo(-0.3 * hw, -hh - iz, 0.8 * hw, -0.9 * hh), lep.quadTo(1.15 * hw, 0, 0.75 * hw, hh), lep.quadTo(-0.2 * hw, 0.8 * hh - iz, -0.95 * hw, 0.7 * hh), lep.close()
            c.drawPath(lep, pt(col, 0.55 + 0.45 * bl, blur=(7.0 if d[2] < 0.55 else 1.2) if blizko else 2.4))
            if bl > 0.3:
                c.drawPath(lep, pt("fff6dc", bl, blur=3.0, mode="Plus"))
            c.restore()

    return f


def luchi_start(t, k):
    """Веер прожекторов из-за спины и вспышка строба: первые секунды клуб орёт."""
    def f(c, *_):
        p, cv = vid14.bit(t)
        c.save()
        for i in range(7):
            a = rad_(-62 + 20.5 * i + 13 * sin(1.7 * t + 1.3 * i))
            x0, y0 = 540 + 90 * (i - 3), -60
            L_, w0, w1 = 1500, 14, 150
            d, n = np.array([sin(a), cos(a)]), np.array([cos(a), -sin(a)])
            A, B = np.array([x0, y0]), np.array([x0, y0]) + d * L_
            col = (cv, "ff4c8c", "ffc070")[i % 3]
            sil = k * (0.20 + 0.30 * exp(-4 * p) * (0.35 + 0.65 * io_(t, 0.2, 0.8))) * (1.0 if (i + int(t / vid14.BT)) % 2 else 0.45)
            sh = skia.GradientShader.MakeLinear([skia.Point(*map(float, A)), skia.Point(*map(float, B))], [C(col, cl(sil)), C(col, cl(0.45 * sil)), C(col, 0.0)], [0, 0.55, 1])
            c.drawPath(poly([tuple(A - n * w0), tuple(A + n * w0), tuple(B + n * w1), tuple(B - n * w1)]), skia.Paint(AntiAlias=True, Shader=sh, BlendMode=skia.BlendMode.kPlus, MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 10.0)))
        c.restore()
        vs = 0.17 * k * exp(-13 * (p * vid14.BT)) * io_(t, 0.35, 0.8)
        if vs > 0.01:
            c.drawRect(skia.Rect.MakeWH(1080, 1920), pt(vid14._miks(cv, "ffffff", 0.5), vs, mode="Plus"))

    return f


def blednost(a):
    """Зал за ним теряет цвет."""
    def f(c, *_):
        if a > 0.01:
            c.drawRect(skia.Rect.MakeWH(1080, 1920), skia.Paint(Color=skia.ColorSetARGB(int(255 * a), 110, 116, 140), BlendMode=skia.BlendMode.kSaturation))
            c.drawRect(skia.Rect.MakeWH(1080, 1920), pt("1c3c7c", 0.26 * a))

    return f


# ------------------------------------------------------------ 1. он напротив
_vad0 = _u.vadim0


def vadim0(t):
    m = _vad0(t)
    vz = io_(t, VZG - 0.10, VZG + 0.10)
    vb = io_(t, VZG + 0.04, VZG + 0.34)  # сначала глаза, подбородок за ними
    m = Obem("vadim", m.nk, dict(m.P), lean=-4 + 3 * vb, roll=0.4, yaw=mix(-7, 5, vb), nod=mix(15.0, 1.5, vb), tilt=0.5 + 0.8 * sin(1.1 * t), L=(-0.45, -0.62, 0.64))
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
    zm = (1 - io_(t, 1.92, 2.14)) * io_(t, 1.15, 1.24)  # миг, когда всё встало
    L[1:1] = [luchi_start(tz, 1 - 0.75 * zm), konfetti(tz, v, 0), blednost(0.92 * zm)]
    L.append(konfetti(tz, v, 1, n=46))
    tm = 0.34 * (1 - io_(t, 1.90, 2.08)) * io_(t, 1.14, 1.22)  # зал притух, пока он смотрит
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


POV, YAMA = 6.28, 7.40  # поворот; яма на дороге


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
    sh = shake(t, [(POV + 0.06, 0.007, 5.5), (YAMA, 0.010, 7.0)]) + 0.0016 * np.array([sin(t * 19), 0, sin(t * 26)]) * (1 - q)
    E = vlerp((CX + 0.012, y - 0.42 + 0.03 * n, 1.035), (CX + 0.050 - 0.040 * k, y - 0.300 - 0.250 * io_(k, 0.0, 1.0), 1.150 - 0.060 * io_(k, 0, 1)), q) + sh
    A = vlerp((CX - 0.018, y - 2.6, 1.150), (CX + Sa.SX + 0.030 + 0.5 * dx, y - 1.26, 0.560 - 0.015 * k), q) + 0.6 * sh
    v = (E, A, mix(25.0, 50 - 5 * k, q), mix(1.5, mix(-2.0, 1.0, k), q) + 3.0 * nk)
    M0 = Sa.mesto(-0.034 * 1.08 + 0.006 + 0.004 * abs(ud), 183 - 9 * nk, dx) @ R_("y", 6.5 * nk + 3.0 * ud)
    kch = 24 * exp(-max(m_, 0) * 3.2) * sin(max(m_, 0) * 15) if m_ > 0 else 3 * sin(t * 9)
    Mb = T_(0, 0.060, 0) @ R_("x", 0.4 * kch) @ R_("z", kch) @ T_(0, -0.060, 0)

    zz = 0.020 * abs(sin(9 * (t - YAMA))) * exp(-6 * (t - YAMA)) if t > YAMA else 0.0
    M0 = T_(0, 0, zz) @ M0
    DE.DV.update(t=t, ud=[(BM + 0.10, 0.35), (POV + 0.02, 0.50), (YAMA, 0.62)], bok=-1.0 * io_(t, POV - 0.06, POV + 0.14) + 0.55 * io_(t, POV + 0.45, POV + 0.85), drozh=1.0)

    def vesh(X, M):
        Sa.sumka(X, M @ M0, birka=Mb)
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
KRIK = vremya14.rot("s00", 8.2, 13.0)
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
        Sa.na_ekran(c, w, k_, M @ M14.ZM, 0.242, 0.0582, 1040, 250, M14.glaza(t, k_, mig=gorb(t, 8.34, 8.48), krik=min(1.0, 1.2 * u)), y=-0.0088)

    return [go.Far((Ul.init()["pl"], X, v, ((CX, y + 14, 2), 26.0)), soft=3.4, over=ov), go.Near((D["pl"], Y, v, ((CX, y + 0.2, 1.1), 0.90), None, ekr), line=0.004, key=172)]


kist10.POZY.setdefault("ладонь14", dict(index=(4, 4, 6, 4), middle=(0, 4, 6, 4), ring=(-4, 6, 8, 4), little=(-8, 8, 8, 4), thumb=(-20, 10, 6, 4, 4)))
kist10.POZY.setdefault("замах14", dict(index=(7, 6, 24, 14), middle=(1, 8, 26, 16), ring=(-5, 12, 30, 18), little=(-13, 14, 32, 18), thumb=(-2, 6, 4, 14, 16)))
UDARY = [(9.98, 0.62), (10.62, 0.80), (UD, 1.0)]  # обе ладони по ободу: миг и сила
_HV = {}


def obod_ruki():
    if not _HV:
        import hvat15 as H15
        for sd, ug in ((1, 152), (-1, 30)):  # без четверти три: ладонь снаружи обода, пальцы за ним, большой на ближней стороне
            a = rad_(ug)
            ra = np.array([cos(a), sin(a), 0.0])
            K = np.eye(4)
            K[:3, 0], K[:3, 2] = -ra * sd, np.array([sin(a), -cos(a), 0.0]) * sd
            K[:3, 1], K[:3, 3] = np.cross(K[:3, 2], K[:3, 0]), ra * S14.RO
            _HV[sd] = H15.H("руль", sd).na(K)
    return _HV


def podyom(t):
    """Кулак над ступицей: 0 — лежит на ней, 1 — поднят. До первого замаха рука держит обод (второе число — насколько она ещё на ободе)."""
    u0 = UDARY[0][0]
    na = 1 - io_(t, u0 - 0.40, u0 - 0.24)
    h = 0.0
    for i, (u, s) in enumerate(UDARY):
        p = UDARY[i - 1][0] + 0.10 if i else u - 0.40
        if p <= t < u:
            v = max(p + 0.12, u - 0.115)
            a = io_(t, p, v) if t < v else 1 - ((t - v) / (u - v)) ** 2.0
            h = a * (0.70 + 0.30 * s)
        elif u <= t < u + 0.10:  # отскок
            h = 0.09 * s * sin(pi * (t - u) / 0.10)
    return h, na


def ruki(t, y, MR):
    """Левая держит руль, правая сжата в кулак и с размаху бьёт сверху по ступице на каждое «бабки»."""
    o = np.array([CX, y, 0.0])
    H_ = obod_ruki()
    h, na = podyom(t)
    m = Obem("ty", o + np.array([-0.360, -0.440 + 0.05 * (1 - h), 1.150 + 0.025 * h]), dict(open=0.5), fwd=(0, 1, 0), lean=12 - 8 * h)
    m.tolko = True
    dr = 0.0014 * np.array([sin(t * 37), sin(t * 31), sin(t * 43)])
    W, f, b = H_[1].mir_(MR)
    m.ruka(1, W + dr, [(H_[1].imya, 1.0)], f, b, None, (-0.80, -0.25, -0.62))
    n = un(MR[:3, 2])
    n = n * np.sign(n @ np.array([0, -1.0, 0.6]))
    vp = un(np.array([0, 1.0, 0]) - n * n[1])  # вверх-вперёд по плоскости руля
    C_ = MR[:3, 3] + n * (0.030 + 0.040) - vp * 0.075 + np.array([0.012, 0, 0])
    Wk = C_ + un(n * 0.55 + np.array([0.10, -0.10, 0.85])) * 0.235 * h
    fk, bk = un(vp + 0.55 * h * np.array([0, -0.25, 0.9]) + np.array([-0.22, 0, 0])), un(np.array([0.42, 0, 0]) + n * 0.9)
    W, f, b = H_[-1].mir_(MR)
    if na > 0.98:
        ps = [(H_[-1].imya, 1.0)]
    elif na > 0.02:
        ps = [(H_[-1].imya, na), ("kulak", 1 - na)]
    else:
        ps = [("kulak", 1.0)]
    m.ruka(-1, vlerp(Wk, W, na) + dr * na, ps, un(vlerp(fk, f, na)), un(vlerp(bk, b, na)), None, (0.80, -0.25, -0.62))
    return m


def b3b(t):
    """Твоими глазами: перед тобой руль, приборы и ночной город. Обе ладони бьют по рулю на каждое «бабки»; от последнего удара прыгает вся машина."""
    rezhim(0)
    init0()
    tq = tq_(t)
    k = cl((t - B3B) / (B4 - B3B))
    y, yu = y0_(tq), y0_(t)
    tr = sum(s * exp(-7 * (t - u)) for u, s in UDARY if t > u)
    dk = S14.tryaska(t, [(u, 0.0080 * s) for u, s in UDARY])
    M0 = mashina(y)
    ug = 2.2 * sin(t * 23) * (0.4 + 0.6 * io_(t, B3B, UDARY[0][0])) + sum(7 * s * exp(-8 * (t - u)) * sin(34 * (t - u)) for u, s in UDARY if t > u)
    MR = M0 @ T_(*dk) @ Sa.RULM @ R_("z", ug)
    z, _ = podyom(t)
    sh = shake(t, [(u, 0.027 * s, 8.0) for u, s in UDARY])
    E = np.array([CX - 0.330, y - 0.590 + 0.070 * k + 0.02 * z, 1.285 - 0.015 * k]) + sh + 0.6 * dk
    A = np.array([CX - 0.318, y + 0.40, 0.880]) + 0.5 * sh
    v = (E, A, 45 - 3 * k, 0.9 * sin(t * 1.3) + 26 * sh[0])
    vu = (E + [0, yu - y, 0], A + [0, yu - y, 0], v[2], v[3])
    X, ov = p17.ulica(t, yu, vu, dozhd=1.0, skor=17, n=26)
    m = odin(("с0р", tq), lambda: ruki(tq, y, M0 @ T_(*S14.tryaska(tq, [(u, 0.0080 * s) for u, s in UDARY])) @ Sa.RULM @ R_("z", ug)))
    Y = Kucha()
    D = Sa.init()
    Mk = M0 @ T_(*dk)
    for a_ in ("перёд", "капот"):
        Y.add(D[a_], Mk)
    S14.shitok(Y, Mk, 84 + 5 * sin(t * 2) + 4 * tr, 3.4 + 0.5 * tr), Y.add(D["руль"], MR), S14.nogi_vod(Y, Mk), S14.melochi(Y, Mk, t, min(1.0, 1.3 * tr), 0.0)
    Dv = Sa.Sbor()
    Sa.dvorniki(Dv, 50 - 46 * cos(2 * pi * t / 1.15))
    for a_, b_ in Dv:
        Y.add(a_, Mk @ b_)
    ch = CH12.nadet(m, 0)
    m.v_scenu(Y), Y.add(*ch)
    f = 0.5 + 0.5 * sin(yu / 2.6)
    Y.light((CX - 0.36, y + 0.20, 1.00), "9cbcff", 0.70, 1.0), Y.light((CX - 0.10, y - 0.25, 1.30), "ffd8b0", 1.4, 0.95), Y.light((CX - 0.95, y + 0.10, 1.15), "7ca4ff", 1.3, 1.2), Y.light((CX + 0.20, y + 0.25, 0.80), "ffb070", 0.8, 0.75), Y.light((CX - 0.36, y - 0.05, 0.55), "6c8cff", 0.7, 0.6)
    Y.light((CX - 0.30 + 0.4 * cos(yu / 2.6), y + 0.45, 1.25), "ffc880", 1.0, 0.25 + 0.65 * f)
    _u._fon(Y, y)
    Zh.vkl((), (), (Ob.MAT["ty"]["kist"],))
    kino.look(vin=0.34, con=0.17, sat=1.08, bloom=0.16)

    def ekr(c, w, k_, *_):
        Sa.na_ekran(c, w, k_, Mk @ Sa.TELM, 0.0735, 0.1565, 390, 830, Sa.telefon(lambda q: q.drawRect(skia.Rect.MakeWH(390, 830), pt(sh=lin(0, 0, 0, 830, ["10183c", "070a1c"])))))
        Sa.na_ekran(c, w, k_, Mk @ M14.ZM, 0.242, 0.0582, 1040, 250, M14.glaza(t, k_, mig=0.0, krik=min(1.0, 1.2 * tr + 0.4)), y=-0.0088)

    return [go.Far((Ul.init()["pl"], X, vu, ((CX, yu + 14, 2), 26.0)), soft=3.0, over=ov), go.Near((D["pl"], Y, v, ((CX - 0.2, y + 0.1, 1.05), 0.95), None, ekr), line=0.003, key=171)]


def sdvinut(f, d):
    g = lambda t: f(t - d)
    g.build = init0
    return g


def c2(t):
    """«Бабки есть»: раскрытая сумка в утреннем солнце, пачки оседают, бирка качается."""
    rezhim(1)
    init0()
    n = t - C2
    k = cl(n / (C3 - C2))
    y = 3.0
    bros = 1 - out(t, C2 - 0.02, C2 + 0.24, 3.0)
    P = np.array([CX + Sa.SX + 0.005, y - 1.20, 0.745])
    E = P + np.array([0.120 - 0.10 * k, 0.440 - 0.060 * k, 0.400 - 0.040 * k])
    A = P + np.array([-0.012, 0.0, -0.030]) + np.array([-0.25, 0.1, 0.15]) * bros
    v = (E, A, 42 - 3 * k, mix(4.0, 0.5, k) - 5 * bros)
    M0 = Sa.mesto(-0.034 * 1.08 + 0.006)
    DE.DV.update(t=n, ud=[(-0.05, 0.75)], bok=0.0, drozh=0.0)

    def f():
        def vesh(X, M):
            Sa.sumka(X, M @ M0, birka=T_(0, 0.060, 0) @ R_("z", 11 * exp(-n * 2.0) * sin(n * 8 + 0.8)) @ T_(0, -0.060, 0))
            X.add(Sa.remen(1.0, 1.0), M @ M0)
            X.light((CX - 0.75, y - 0.75, 1.10), "ffd090", 1.3, 1.15), X.light((CX + 0.35, y - 0.80, 1.00), "ffb0a0", 0.9, 0.35)

        kino.look(vin=0.26, con=0.12, sat=1.08, bloom=0.22)
        return [go.Far((Ul.init()["pl"], p17.szadi(t, y, v), v, ((CX, y - 14, 2), 26.0)), soft=7.0), p17.zad_(t, v, vesh, 1.08, 191, y=y)]

    L = utrom(f)
    L.append(lambda c: _u.zar(c, 120, 260, 900, 0.34))
    return L


for f_ in (a1, b1, b2, b3, b3b, c2):
    f_.build = init0
TITLES = []


def top(c, t):
    # 31.12: белой вспышки на первом кадре больше нет — это обложка, она должна быть чистой
    for q, k in ((POR, 0.12), (O2, 0.10)):  # короткая вспышка на смене картинки
        if 0 <= t - q < 0.10:
            c.drawRect(skia.Rect.MakeWH(1080, 1920), pt("ffe4f0", k * (1 - (t - q) / 0.10) ** 1.6, mode="Plus"))
    if 0 <= t - UD < 0.05:  # удар: один короткий отсвет
        c.drawRect(skia.Rect.MakeWH(1080, 1920), pt("ffd8b0", 0.16 * (1 - (t - UD) / 0.05)))


_u.SHOTS = [(a1, 0.0, None), (b1, B1, None), (b2, B2, None), (b3, B3_, None), (b3b, B3B, None), (sdvinut(_u.b4, B4 - _u.B4), B4, None), (sdvinut(_u.c1, C1 - _u.C1), C1, None), (c2, C2, None), (sdvinut(_u.c3, C3 - _u.C3), C3, None)]
SHOTS = vid14.scena(_u, 0.06)
SHOTS = [SHOTS[0], (P00.portret(POR), POR, None), (SHOTS[0][0], O2, None), *SHOTS[1:]]  # живой → портрет на «мёртв» → снова живой, напротив

BYSTRO = [(1.16, 1.40, 5), (1.88, 2.7, 8), (3.92, 4.5, 4), (4.5, 5.26, 5), (6.2, 6.6, 7), (7.36, 7.6, 7), (5.26, 8.1, 4), (8.1, 8.4, 7), (8.4, 9.46, 4), (9.9, 10.08, 7), (10.55, 10.72, 7), (11.46, 11.66, 7), (9.46, 11.9, 5), (13.10, 13.35, 5)]

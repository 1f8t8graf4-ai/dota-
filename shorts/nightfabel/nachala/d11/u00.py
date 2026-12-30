"""Финал, сцены 1–3: начало. 13,6 с, восемь кадров.
«Твой лучший друг мёртв» Вадим греет стакан, на «мёртв» поднимает глаза → «И он сидит напротив тебя» камера отлетает за твоё плечо, без склейки →
«Вчера он бежал за твоей машиной» → «а ты увозил его триста тысяч» сумку бросает на повороте, бирка «ВАДИМУ» → «Это просто бабки!» два удара по рулю, гудок →
«Получишь завтра!» он отстаёт в зеркале → «И вот завтра» то же зеркало, вспыхнуло утро → «Бабки есть» → «Друга нет» пустая дорога."""
from u04 import *
from u04 import _U, _D, _F
import u04, u03, copy
import nogi11 as N11, p20v, p19, p17, salon11 as Sa, ulitsa11 as Ul, mixkit as MX, nebo11, begun11 as B3, chasy12 as CH12
from p17 import CX, mashina

O2, B1, B2, B3_, B4, C1, C2, C3, DUR = 1.50, 3.28, 5.28, 7.14, 8.80, 9.98, 11.05, 12.05, 13.60
VZG = 0.92  # поднял глаза
UD1, UD2 = 7.72, 8.36  # кулак по рулю
kist10.POZY.setdefault("kulak", dict(index=(1, 58, 78, 40), middle=(0, 62, 80, 42), ring=(-1, 66, 82, 42), little=(-3, 68, 82, 42), thumb=(-6, 46, 6, 34, 30)))
kist10.POZY.setdefault("obod", dict(index=(2, 46, 62, 34), middle=(0, 48, 64, 36), ring=(-2, 50, 64, 36), little=(-4, 50, 62, 34), thumb=(20, 40, 4, 20, 16)))
_Y = dict(utro=0.0)

# ------------------------------------------------------------ ночь и утро одного зеркала
# p20v рисует зеркало первой части. Здесь за ним не едет мусоровоз, а утром нет ни дождя, ни бегущего
p20v.OBG = p20v.UDR = 1e6
_rain, _spray, _post, _svet, _potok, _fon, _zad = MX.rain, MX.spray, B3.postavit3, Ul.svet, Ul.potok, p20v.fonari, p20v.zadnie
MX.rain = lambda *a, **k: None if _Y["utro"] else _rain(*a, **k)
MX.spray = lambda *a, **k: None if _Y["utro"] else _spray(*a, **k)
B3.postavit3 = lambda *a, **k: None if _Y["utro"] else _post(*a, **k)
Ul.svet = lambda *a, **k: None if _Y["utro"] else _svet(*a, **k)
Ul.potok = lambda *a, **k: None if _Y["utro"] else _potok(*a, **k)
p20v.fonari = lambda X, y, dy=0.0, k=0.55: _fon(X, y, dy, 0.08 if _Y["utro"] else k)


def zadnie(t):
    w, zad, xo, pov, L = _zad(t)
    return w, 900.0, xo, pov, () if _Y["utro"] else L


p20v.zadnie = zadnie


SHEYA_ = Ob.NIZ_SHEI


def rezhim(utro, klub=False):
    _Y["utro"], Ob.NIZ_SHEI = utro, SHEYA_ if klub else ()  # у бегущего кольца шеи под воротом протыкали пиджак на спине


def init0():
    init4()
    Ul.init(), Sa.init(), p19.init()
    if "утро" not in _Y:
        p = copy.copy(Ul.init()["pl"])
        p.SK, p.sk = nebo11.vse()[1], np.array(nebo11.Bs.SK_, "f8")
        p.fog, p.tn, p.L = np.array((248, 184, 150, 40.0, 260.0, 0.70, 60.0), "f8"), np.array([1.10, 0.90, 0.86, 1.0, 0.6]), np.array([-0.45, -0.80, 0.34])
        s = copy.copy(Sa.init()["pl"])
        s.tn, s.L, s.fog = np.array([1.06, 0.90, 0.84, 1.0, 0.5]), np.array([-0.62, -0.50, 0.60]), np.array((240, 180, 150, 30.0, 110.0, 0.5, 1), "f8")
        _Y["утро"], _Y["салон"] = p, s


def utrom(f, *a):
    """Та же сцена утром: подменены небо, туман и свет улицы и салона."""
    u, s = Ul._K["pl"], Sa._K["pl"]
    Ul._K["pl"], Sa._K["pl"] = _Y["утро"], _Y["салон"]
    try:
        return f(*a)
    finally:
        Ul._K["pl"], Sa._K["pl"] = u, s


# ------------------------------------------------------------ 1. он напротив
def kach0(t):
    """Стакан в руке ходит по донышку и замирает, когда он поднял глаза."""
    a = 1 - io_(t, VZG - 0.26, VZG + 0.04)
    return kacha4(0.0) @ T_(0.0030 * a * sin(4.6 * t), 0, 0.0030 * a) @ R_("x", 3.6 * a * sin(4.6 * t + 1.5)) @ R_("y", 4.4 * a * sin(4.6 * t))


def napitok(t):
    """Виски и лёд ещё качаются, когда рука уже стоит."""
    n = max(t - VZG, 0.0)
    a = 0.20 * io_(t, -0.4, 0.2) * exp(-1.15 * n)
    return a * np.array([sin(6.4 * t - 0.6), 0.6 * cos(6.4 * t - 0.6)])


def vadim0(t):
    vz = io_(t, VZG - 0.10, VZG + 0.16)
    mrg = gorb(t, VZG - 0.16, VZG + 0.10) + gorb(t, 2.50, 2.66)
    nk = np.array([0.050, 0.600 - 0.030 * vz, 5.352 - 0.010 * (1 - vz) + 0.0030 * sin(2.3 * t)])
    P = dict(look=mix(-0.22, 0.10, vz), lookY=mix(0.84, 0.04, vz), open=mix(0.27, 0.47, vz) * (1 - 0.94 * min(1, mrg)), mouth="spok", talk=0, bi=0.02, bo=0.02, by=-0.03 - 0.10 * vz, tag=0)
    m = Obem("vadim", nk, P, lean=-4 + 3 * vz, roll=0.4, yaw=mix(-7, 5, vz), nod=mix(25.0, 1.5, vz), tilt=mix(0.5, 0.5, vz) + 0.8 * sin(1.1 * t), L=(-0.45, -0.62, 0.64))
    fk, b, W = hvat()
    D = kach0(t) @ T_(-SG[0], -SG[1], -ZT)
    fk, b, W = D[:3, :3] @ fk, D[:3, :3] @ b, (D @ np.r_[W, 1])[:3]
    m.ruka(-1, W, [("стакан2", 1.0)], fk, b, None, (-0.42, 0.95, -0.55))
    W1, ku, lk = (0.165, 0.225, ZT + 0.037), un(np.array([-0.90, -0.42, -0.05])), (0.95, -0.05, -0.60)
    for i in range(2):
        a = m._ruka(1, W1, [("lezh", 1.0)], ku, un(np.array([0.0, -0.05, 1.0])), ZT, lk, 0.95, (0.0595, 0.0530, 0.0430))
        ku = un(0.90 * un((a["W"] - a["E"]) * [1, 1, 0.0]) + 0.10 * np.array([-0.90, -0.42, 0.0]) + [0, 0, -0.06])
    m.ruka(1, W1, [("lezh", 1.0)], ku, un(np.array([0.0, -0.05, 1.0])), ZT, lk)
    return m


def a1(t):
    rezhim(0, True)
    init0()
    tq = tq_(t)
    m = odin(("у0в", tq), lambda: vadim0(tq))
    k, q = io_(t, -0.3, O2), 1 - (1 - cl((t - O2) / 0.62)) ** 3.0  # отлёт сразу быстрый и мягко садится
    d = io_(t, O2 + 0.3, B1 + 0.6)
    E = vlerp((0.000, -0.960 + 0.050 * k, 5.385), (0.130 - 0.010 * d, -1.900 + 0.060 * d, 5.800 - 0.010 * d), q)
    A = vlerp((0.052, 0.500, 5.262 + 0.012 * k), (0.110, 0.450, 5.018), q)
    v = (E, A, mix(20.5 - 1.8 * k, 18.8 - 0.4 * d, q), mix(-0.8, 0.0, q) + 2.2 * sin(pi * q))
    L, pl, c_ = mesto(tq, v, m, stak=False)
    L = [x if isinstance(x, go.Layer) else (lambda c: c.drawRect(skia.Rect.MakeXYWH(0, 1180, 1080, 740), pt(sh=lin(0, 1180, 0, 1700, [C("35141a", 0.0), C("35141a", 0.92 * q)])))) for x in L]  # вблизи рука и стакан остаются на свету
    M = kach0(tq)
    L.append(Stakan(v, M, t, (pl, pered(m, M[:3, 3], cam(v).E), v, c_), napitok(tq), line=0, key=153))
    if t > O2:
        m2 = odin(("у3м", 0.4), lambda: maks3(0.4))
        L.append(plecho(odin(("у3сп", 0.4), lambda: spina(m2)), pl, v, c_, 3.2, 167, "vadim"))
    return L


# ------------------------------------------------------------ 2. вчера
def b1(t):
    """Он бежит за твоей машиной и машет."""
    rezhim(0)
    return p20v.s1(p20v.T0 + 0.10 + (t - B1))


POV = B2 + 0.42  # поворот


def b2(t):
    """Сумку бросает на повороте, ремень её ловит, пачки подпрыгивают, бирка мотается."""
    rezhim(0)
    init0()
    n, m_ = t - B2, t - POV
    k = cl(n / (B3_ - B2))
    y = 3.0 + 15.0 * n
    nk = io_(t, POV - 0.22, POV + 0.10) * (1 - io_(t, POV + 0.55, POV + 1.05))  # машина в повороте
    ud = exp(-m_ * 6) * sin(m_ * 26) if m_ > 0 else 0.0
    dx = 0.115 * io_(t, POV - 0.12, POV + 0.08) + 0.030 * ud - 0.045 * io_(t, POV + 0.55, POV + 0.95)
    bros = 1 - out(t, B2 - 0.02, B2 + 0.30, 3.0)
    sh = shake(t, [(POV + 0.06, 0.007, 5.5)])
    E = np.array([CX + 0.050 - 0.040 * k, y - 0.300 - 0.250 * io_(k, 0.0, 1.0), 1.150 - 0.060 * io_(k, 0, 1)]) + sh
    A = np.array([CX + Sa.SX + 0.030 - 0.8 * bros + 0.5 * dx, y - 1.26 + 0.3 * bros, 0.560 - 0.015 * k]) + 0.6 * sh
    v = (E, A, 50 - 5 * k, mix(-2.0, 1.0, k) + 6 * bros + 5.5 * nk)
    M0 = Sa.mesto(-0.034 * 1.08 + 0.006 + 0.004 * abs(ud), 183 - 9 * nk, dx) @ R_("y", 6.5 * nk + 3.0 * ud)
    kch = 24 * exp(-max(m_, 0) * 3.2) * sin(max(m_, 0) * 15) if m_ > 0 else 3 * sin(t * 9)
    Mb = T_(0, 0.060, 0) @ R_("x", 0.4 * kch) @ R_("z", kch) @ T_(0, -0.060, 0)

    def vesh(X, M):
        sk = 0.028 * abs(sin(m_ * 15)) * exp(-m_ * 5) if m_ > 0 else 0.0
        Sa.sumka(X, M @ M0, birka=Mb, skok=sk)
        X.add(Sa.remen(1.0, 1.0), M @ M0)
        f = 0.5 + 0.5 * sin(y / 2.6)  # фонари пробегают по деньгам
        X.light((CX + Sa.SX + 0.3 * cos(y / 2.6), y - 1.05, 1.05), "ffe2a0", 0.85, 0.25 + 0.65 * f)

    kino.look(vin=0.36, con=0.15, sat=1.08, bloom=0.14)
    a = rad_(-16 * nk)
    d = A - E
    vf = (E, E + np.array([d[0] * cos(a) - d[1] * sin(a), d[0] * sin(a) + d[1] * cos(a), d[2]]), v[2], v[3])  # улица за стеклом уходит вбок
    return [go.Far((Ul.init()["pl"], p17.szadi(t, y, vf), vf, ((CX, y - 14, 2), 26.0)), soft=5.0), lambda c: p17.steklo_szadi(c, v, y, t), p17.zad_(t, v, vesh, 1.08 + 0.25 * abs(ud), 191, y=y)]


STUP = Sa.RULM @ np.array([0, -0.006, 0.027, 1.0])  # середина руля
NORM = Sa.RULM[:3, 2]


def ruki_rul(t, y):
    """Левая держит обод, правая бьёт по середине руля."""
    o = np.array([CX, y, 0.0])
    m = Obem("vadim", o + np.array([-0.350, -0.330, 1.120]), dict(open=0.5), fwd=(0, 1, 0), lean=10)
    m.tolko = True
    vv = lambda u, a, h: 1 - in_(t, u - 0.13, u, 1.8) * (1 - io_(t, u + 0.10, u + 0.34) * h) if t < u + 0.5 else 1 - (1 - h)
    z = mix(vv(UD1, 0, 1.0), vv(UD2, 0, 0.85), 1.0 if t > (UD1 + UD2) / 2 else 0.0)
    otd = max(exp(-(t - u) * 16) * 0.010 for u in (UD1, UD2) if t >= u) if t >= UD1 else 0
    Wn = o + STUP[:3] + NORM * (0.098 + otd)
    W = vlerp(Wn, o + np.array([-0.235, 0.030, 1.150]), z)
    f = un(vlerp(-NORM + np.array([-0.05, 0, 0]), np.array([-0.35, 0.70, 0.62]), z))
    b = un(vlerp(np.array([0.10, 0.45, 0.88]), np.array([0.20, -0.62, 0.76]), z))
    m.ruka(-1, W, [("kulak", 1.0)], f, b, None, (0.85, -0.25, -0.50))
    a = rad_(150)
    P = (Sa.RULM @ np.array([0.186 * cos(a), 0.186 * sin(a), 0.0, 1.0]))[:3]
    m.ruka(1, o + P + NORM * 0.040 + np.array([-0.012, -0.062, -0.022]), [("obod", 1.0)], un(np.array([0.45, 0.80, 0.30])), un(np.array([-0.55, -0.10, 0.83])), None, (-0.80, -0.30, -0.50))
    return m


def b3(t):
    """«Это просто бабки!»: два удара по рулю, от второго машину дёргает."""
    rezhim(0)
    init0()
    tq = tq_(t)
    k = cl((t - B3_) / (B4 - B3_))
    y = y0_(tq)
    bros = 1 - out(t, B3_ - 0.02, B3_ + 0.26, 3.0)
    sh = shake(t, [(UD1, 0.007, 7.0), (UD2, 0.013, 6.0)])
    gl = np.array([CX - 0.300, y - 0.270, 1.270])
    v = (gl + np.array([0.020 * k, 0.040 * k, -0.015 * k]) + sh, np.array([CX - 0.325 + 0.5 * bros, y + 0.290, 0.870 + 0.25 * bros]) + 0.8 * sh, 53 - 5 * k, mix(-3.0, 1.5, k) - 7 * bros + 2.5 * exp(-max(t - UD2, 0) * 6) * sin(max(t - UD2, 0) * 24))
    yu = y0_(t)
    vu = (v[0] + [0, yu - y, 0], v[1] + [0, yu - y, 0], v[2], v[3])
    X, ov = p17.ulica(t, yu, vu, dozhd=1.0, skor=17, n=26)
    D, M = Sa.init(), mashina(y)
    m = odin(("у0р", tq), lambda: ruki_rul(tq, y))
    ch = CH12.nadet(m, 0)
    Y = Kucha()
    m.v_scenu(Y), Y.add(*ch)
    for a_, b_ in (("перёд", M), ("капот", M)):
        Y.add(D[a_], b_)
    if "ноги" not in _Y:
        g = Geo()
        N11.sidit(g, Ob.MAT["ty"]["tkan"], z=0.500, kn=(0.150, -0.430, 0.560), st=(0.150, -0.640), y0=0.02, sm=0.05)
        _Y["ноги"] = g.done()
    Y.add(_Y["ноги"], M @ T_(-0.350, -0.330, 0.0) @ R_("z", 180))
    rul = 4 * sin(t * 5) + 7 * sum(exp(-(t - u) * 7) * sin((t - u) * 26) for u in (UD1, UD2) if t > u)
    Y.add(D["руль"], M @ Sa.RULM @ T_(0, 0, -0.006 * sum(exp(-(t - u) * 12) for u in (UD1, UD2) if t > u)) @ R_("z", rul))
    Dv = Sa.Sbor()
    Sa.dvorniki(Dv, 50 - 46 * cos(2 * pi * t / 1.15))
    for a_, b_ in Dv:
        Y.add(a_, M @ b_)
    Y.light((CX - 0.36, y + 0.30, 0.93), "a8c8ff", 0.75, 0.35), Y.light((CX - 0.05, y - 0.10, 1.32), "ffd8a0", 1.6, 0.85), Y.light((CX - 0.70, y - 0.05, 1.25), "7ca4ff", 1.2, 0.55)
    _fon(Y, y)
    Zh.vkl((), (), (Ob.MAT["maks"]["kist"],))
    kino.look(vin=0.36, con=0.16, sat=1.08, bloom=0.18)

    def ekr(c, w, k_, *_):
        Sa.na_ekran(c, w, k_, M @ Sa.TELM, 0.0735, 0.1565, 390, 830, Sa.telefon(lambda q: q.drawRect(skia.Rect.MakeWH(390, 830), pt(sh=lin(0, 0, 0, 830, ["10183c", "070a1c"])))))

    return [go.Far((Ul.init()["pl"], X, vu, ((CX, yu + 14, 2), 26.0)), soft=3.4, over=ov), go.Near((D["pl"], Y, v, ((CX - 0.2, y + 0.1, 1.05), 0.95), None, ekr), line=0.004, key=171)]


y0_ = lambda t: 60 + 17 * (t - B3_)
ZK = p20v.T2 + 0.22  # миг первой части, с которого берём зеркало


def b4(t):
    """«Получишь завтра!»: он машет в боковом зеркале и отстаёт."""
    rezhim(0)
    init0()
    return p20v.s2(ZK + (t - B4))


# ------------------------------------------------------------ 3. завтра
def zerkalo_utro(tz, zum=1.0):
    rezhim(1)
    init0()
    p20v.ZUM = zum
    try:
        return utrom(p20v.s2, tz)
    finally:
        p20v.ZUM = 1.0


def zar(c, x, y, R, a):
    """Солнце в зеркале: тёплый ореол."""
    c.drawCircle(x, y, R, skia.Paint(AntiAlias=True, Shader=skia.GradientShader.MakeRadial((x, y), R, [C("fff6e0", min(1.0, a)), C("ffdca0", 0.62 * a), C("ff9c70", 0.20 * a), C("ff9c70", 0.0)], [0, 0.16, 0.45, 1]), BlendMode=skia.BlendMode.kScreen))


def c1(t):
    """То же зеркало, тот же взгляд: ночь сменилась утром одной вспышкой."""
    n = t - C1
    L = zerkalo_utro(ZK + (C1 - B4) + 0.35 * n)
    a = 0.55 + 0.45 * exp(-n * 5)
    L.append(lambda c: zar(c, 640, 730, 620 + 500 * exp(-n * 4), a))
    L.append(lambda c: c.drawRect(skia.Rect.MakeWH(1080, 1920), pt("fff2dc", 0.92 * exp(-n * 11))))
    return L


def c2(t):
    """«Бабки есть»: край пачек и бирка в утреннем свете."""
    rezhim(1)
    init0()
    n = t - C2
    k = cl(n / (C3 - C2))
    y = 3.0
    bros = 1 - out(t, C2 - 0.02, C2 + 0.24, 3.0)
    P = np.array([CX + Sa.SX + 0.005, y - 1.20, 0.780])
    E = P + np.array([0.090 - 0.07 * k, 0.375 - 0.040 * k, 0.340 - 0.030 * k])
    A = P + np.array([-0.018, 0.0, -0.112]) + np.array([-0.25, 0.1, 0.15]) * bros
    v = (E, A, 41 - 3 * k, mix(4.0, 0.5, k) - 5 * bros)
    M0 = Sa.mesto(-0.034 * 1.08 + 0.006)

    def f():
        def vesh(X, M):
            D, Q = Sa._K, M @ M0  # Sa.sumka без нашивки: она ложилась бы ровно под титр
            for a_, b_ in ((D["сумка"], Q), (D["деньги"], Q), (D["бирка"], Q @ D["бирка_м"] @ T_(0, 0.060, 0) @ R_("z", 9 * exp(-n * 2.4) * sin(n * 9 + 0.8)) @ T_(0, -0.060, 0)), (D["пачка"][1], Q @ D["верх"])):
                X.add(a_, b_)
            X.add(Sa.remen(1.0, 1.0), M @ M0)
            X.light((CX - 0.75, y - 0.75, 1.10), "ffd090", 1.3, 1.15), X.light((CX + 0.35, y - 0.80, 1.00), "ffb0a0", 0.9, 0.35)

        kino.look(vin=0.26, con=0.12, sat=1.08, bloom=0.22)
        return [go.Far((Ul.init()["pl"], p17.szadi(t, y, v), v, ((CX, y - 14, 2), 26.0)), soft=7.0), p17.zad_(t, v, vesh, 1.08, 191, y=y)]

    L = utrom(f)
    L.append(lambda c: zar(c, 120, 260, 900, 0.34))  # косой луч из окна
    return L


def c3(t):
    """«Друга нет»: то же зеркало, дорога пустая. Машина стоит."""
    n = t - C3
    k = io_(t, C3 - 0.1, DUR + 0.3)
    L = zerkalo_utro(ZK + 2.05 + 0.10 * n, 0.88 - 0.10 * k)
    L[0].grade = None
    L[0].soft = 9.0
    a = 0.30 - 0.08 * k
    L.append(lambda c: zar(c, 640, 730, 560, a))
    return L


a1.build = b1.build = b2.build = b3.build = b4.build = c1.build = c2.build = c3.build = init0
SHOTS = [(a1, 0.0, None), (b1, B1, None), (b2, B2, None), (b3, B3_, None), (b4, B4, None), (c1, C1, None), (c2, C2, None), (c3, C3, None)]
TITLES = []
top = lambda c, t: None

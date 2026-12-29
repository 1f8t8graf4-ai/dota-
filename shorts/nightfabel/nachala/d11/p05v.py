"""Шеф уходит на пенсию: целиком из форм (obem11.py). На столе собранная коробка с заявлением; снял очки, опустил их в коробку,
другой рукой двигает договор. Камера без склейки идёт мимо него вниз, и на договоре остаётся его рука. Потом вид из его кресла на реку."""
from p05 import *
import p05, go, obem11 as Ob, kozha11 as Zh, korobka11 as Ko, naber11 as Na
from obem11 import Obem
from kist10 import POZY

POZY.setdefault("lezh", dict(index=(-1, 7, 9, 5), middle=(0, 2, 11, 6), ring=(1, -2, 13, 7), little=(3, -5, 14, 8), thumb=(-24, 8, 2, 8, 8)))
OFF = (at("уходит") - 0.10, at("уходит") + 0.20)  # очки с носа
DN = (OFF[1] - 0.05, at("на пенсию") + 0.10)  # опустил их в коробку
VZ = at("и просит") - 0.02  # глянул на договор, потом кивнул, потом подался вперёд
KOR = T_(0.200, -0.665, DZ) @ R_("z", -7)  # где стоит коробка
VNUT = np.array([0.150, -0.470, DZ + 0.040])  # куда ложатся очки: за коробку, шляпу рука обходит

DVIG = np.array([0.0, 0.035, 0.0])  # ось тела чуть дальше прежней плоскости рисунка: грудь и лицо теперь впереди неё
KIST = np.array([0.270, -0.420, DZ + 0.046])  # куда ложится кисть, отпустив очки: на стол за коробкой
SVET = (-0.54, -0.585, 0.60)  # почти как в p05, но прямее в лицо: край потолка больше не роняет на него тень
KR = 0.100  # на столько отодвинута спинка кресла: у спины теперь есть толщина


KRESLO = mat2("602c22", "3e1b16", "1a090b", "0c0405", "c88c70", "542824", hard=0, hiw=0.6, line=0.3)  # кожа темнее: лицо и волосы от неё отделяются
KRESLOS = mat2("48231a", "2e130f", "120607", "080304", "a87860", "3c1e1a", hard=0, hiw=0.5, line=0.3)


def lezhat3():
    """Снятые очки стоят на нижнем крае оправы и концах дужек: так они и лежат на столе."""
    a, b = math.radians(-24), math.radians(1.0)
    r, f = np.array([cos(a), sin(a), 0]), np.array([sin(a), -cos(a), 0.0])
    f = f * cos(b) - np.array([0, 0, 1.0]) * sin(b)
    A = np.eye(4)
    A[:3, 0], A[:3, 1], A[:3, 2] = r, f, -np.cross(r, f)
    return A


LEZH3 = lezhat3()
_D = K.init()
_l = [set(np.unique(_D[k]["G"])) for k in ("лампа", "свет")]
go.NOSH |= (_l[0] | _l[1]) - set(np.unique(_D["комната"]["G"]))  # плафон светит, а не роняет чёрное пятно на костюм; тень остаётся от ножки
_g = _D["папка"]["V"]
_t = _g[_g[:, 2] > _g[:, 2].max() - 0.0006]
LIST = (_t[:, 0].min(), _t[:, 0].max(), _t[:, 1].min(), _t[:, 1].max(), _g[:, 2].max())  # верхний лист папки


def opora(M):
    """Высота под точкой: стол, а над папкой — её верхний лист."""
    q = np.linalg.inv(M)

    def f(P):
        z = np.where((np.abs(P[:, 0]) < K.DW / 2) & (P[:, 1] < K.DY0) & (P[:, 1] > K.DY1), DZ, -9.0)
        L = P @ q[:3, :3].T + q[:3, 3]
        return np.where((L[:, 0] > LIST[0]) & (L[:, 0] < LIST[1]) & (L[:, 1] > LIST[2]) & (L[:, 1] < LIST[3]), DZ + 0.003 + LIST[4], z)

    return f


def kam1(t):
    """Подъехали к столу, постояли, пока он собирает вещи, и мимо него вниз к договору: всё одним движением."""
    n = io_(t, T3 - 0.10, OFF[0] + 0.30)
    m = io_(t, DN[1] + 0.15, SL[0] + 0.45)
    z = io_(t, SL[1] - 0.45, T4 + 0.02)
    E = vlerp((-0.40, -2.80, 1.56), (0.03, -1.93, 1.36), n)
    A = vlerp((0.06, 0.0, 1.06), (0.045, -0.5, 0.935), n)
    d = min(max(0.0, t - OFF[0] - 0.30), 1.4)
    E = np.asarray(E) + np.array([0.02, 0.05, 0.0]) * d  # камера не стоит: тихо едет к нему
    E, A = vlerp(E, (0.03, -1.80, 1.44), m), vlerp(A, (0.0, -0.66, 0.89), m)
    E, A = vlerp(E, KON[0], z), vlerp(A, KON[1], z)
    f = mix(mix(54, 50, n), 48, max(m, z))
    ru = np.array([sin(t * 2.3) + 0.5 * sin(t * 5.1 + 1), 0, 0.8 * sin(t * 2.9 + 2)]) * 0.0022 * (1 - z)  # камера в руках
    return np.asarray(E) + ru, np.asarray(A) + ru * 0.4, f, mix(2.2, 0, n) + 0.25 * sin(t * 1.7) * (1 - z)


def shef(t):
    """Возвращает человека и место очков; всё в осях мира, от камеры не зависит."""
    M_, fp, g = papka_m(t)
    a, d = io_(t, *OFF), io_(t, *DN)
    w = io_(t, T3 + 0.05, T3 + 0.55)
    on = at("на пенсию")
    vz, kv, gp = io_(t, VZ, VZ + 0.16), io_(t, VZ + 0.10, VZ + 0.34), io_(t, VZ + 0.20, SL[1])  # взгляд, подбородок, плечи
    ups = 0.004 * sin(t * 1.9)
    sadit = 0.010 * gorb(t, DN[1] - 0.08, DN[1] + 0.22) + 0.008 * gorb(t, SL[0] - 0.12, SL[0] + 0.14)
    kor = d * (1 - vz)  # следит за коробкой, пока кладёт очки
    nk = np.array([0.004 + 0.014 * d - 0.034 * gp, YK - 0.075 - 0.050 * d - 0.085 * gp, 1.140 - 0.016 * d - 0.030 * gp + ups - sadit]) + DVIG
    P = dict(
        bare=1, puzo=1.8, sheya1=1, look=mix(-0.55, 0.0, w) + 0.42 * kor - 0.25 * vz, lookY=-0.42 * kor - 0.60 * vz,
        open=(0.50 + 0.08 * a) * morg(t, OFF[0] + 0.16, on + 0.30, at("последний кредит") + 0.05), mouth="smile" if on - 0.02 < t < VZ + 0.1 else "line", furrow=0.25 * vz, browUp=0.30,
    )
    m = Obem(
        "shef", nk, P, fwd=(0.10 * (1 - w), -1, 0), lean=2 + 3 * d + 6 * gp, roll=-1.2 * a + 2.2 * gp,
        yaw=15 * (mix(-0.9, 0.0, w)) + 9.0 * kor - 4.0 * kv, nod=1.5 + 2.0 * a + 7.0 * kor + 9.0 * kv - 5 * gp, tilt=math.degrees(-0.030 + 0.045 * a - 0.035 * gp),
    )
    # правая рука: пальцы на верхнем крае договора, сама двигает его и остаётся на нём
    kp = np.array([fp[0] - 0.066, fp[1] + mix(0.215, 0.250, g), DZ + 0.052])
    m.ruka(-1, kp, [("press", 0.82), ("relax", 0.18)], (mix(0.30, 0.10, g), -1.0, -0.07), (-0.08, -0.05, 1.0), DZ, (-1.0, 0.30, -0.35), opora=opora(M_), lech=1.0)
    A = m.osi_lica()
    A[:3, 3] = m.lic(0, 3.3, 106)
    if t >= OFF[0]:
        if "ochv" not in K._K:
            K._K["ochv"] = shef(OFF[0] - 1e-6)[1]
        A0 = K._K["ochv"]
        t0, dt = OFF[0], OFF[1] - OFF[0]
        vp, vn = io_(t, t0, t0 + 0.62 * dt), io_(t, t0 + 0.34 * dt, OFF[1])  # сначала прямо вперёд, пока дужки не сошли с ушей, потом вниз
        A = mezhdu(A0, LEZH3, io_(t, t0 + 0.55 * dt, DN[1] - 0.02))
        c0 = A0[:3, 3] + A0[:3, :3] @ PETLYA * U
        c = c0 + A0[:3, 1] * 0.150 * vp + np.array([0.030, 0.0, -0.060]) * vn
        c = vlerp(c, VNUT + np.array([0.055, 0, 0.045]), io_(t, DN[0], DN[1] - 0.06)) + np.array([0.02, -0.02, 0.050]) * sin(pi * d)
        c = vlerp(c, VNUT + np.array([0.055, 0, 0]), io_(t, DN[1] - 0.10, DN[1]))
        A[:3, 3] = c - A[:3, :3] @ PETLYA * U
    c = A[:3, 3] + A[:3, :3] @ PETLYA * U + A[:3, 0] * 0.0045 - A[:3, 1] * 0.010  # держит за дужку снаружи, у самой петли: в оправу пальцы не заходят
    ps = [("pen", 0.55), ("relax", 0.45)]
    otp = io_(t, DN[1] + 0.02, DN[1] + 0.50)
    fing, back = vlerp((-0.42, 0.15, 0.90), (-0.34, -0.42, -0.84), d), vlerp((0.85, -0.30, 0.42), (0.36, -0.86, 0.32), d)
    W = c - shchepot(ps, un(np.asarray(fing)), un(np.asarray(back)), True) * 0.95
    if otp > 0:
        vv, vb, vr = io_(otp, 0.0, 0.42), io_(otp, 0.30, 1.0), io_(otp, 0.05, 0.40)  # разжал пальцы, поднял кисть над краем и убрал за коробку
        W = np.asarray(vlerp(W, KIST, vb)) + np.array([0.010, 0.030, 0.035]) * vv * (1 - io_(otp, 0.55, 1.0))
        fing, back = vlerp(fing, (-0.86, -0.50, -0.11), vb), vlerp(back, (0.03, -0.04, 1.0), vb)
        ps = [("pen", 0.55 * (1 - vr)), ("relax", 0.45 * (1 - vr)), ("open2", vr * (1 - vb)), ("lezh", vr * vb)]
    m.ruka(1, W, ps, un(np.asarray(fing)), un(np.asarray(back)), DZ, vlerp((0.42, -0.10, -1.0), (1.0, 0.25, -0.40), d), opora=opora(M_), lech=max(0.0, otp * 2.5 - 1.5))
    return m, A


def stol_(X, t):
    """Кабинет, шеф, коробка, договор: общее для «шеф уходит» и «на посёлок». → место, слой стёкол очков."""
    D = K.set_(X, krs=False, bez=("стакан",))
    X.add(D["стакан"], T_(0.47, -0.92, DZ) @ S_(0.05 * 0.92))
    X.add(K.kreslo(), T_(0, YK + KR, 0), {K.KOZHT: KRESLO, K.KOZHS: KRESLOS})
    M, fp, g = papka_m(t)
    X.add(D["папка"], M)
    X.add(D["ручка"], T_(0.17, F1[1] - 0.02, DZ + 0.003) @ R_("z", 62))
    Ko.postavit(X, D, KOR)
    tq = kadr(t)
    X.LT[0][7] *= 0.55  # лампа не выжигает кисть, лежащую рядом
    X.LT[1][7] *= 0.6
    X.light((0.10, -1.45, 1.35), "ffe0b4", 0.95, 0.42)  # коробка и лист спереди не в тени
    m, A = odin(("шо", tq), lambda: shef(tq))
    pl = Ob.holst(D["pl"])
    pl.L = np.asarray(SVET)  # всю сцену один и тот же: тени не ползут
    Ob.holst_kadr(("шо", tq), m)
    m.v_scenu(X)
    Zh.vkl((Ob.MAT["shef"]["kozha"],), Zh.pyatna(m), (Ob.MAT["shef"]["kist"],))
    Mo = np.eye(4)
    Mo[:3, :3], Mo[:3, 3] = A[:3, :3] * U, A[:3, 3]
    X.add(Ob.ochki(OCH), Mo)
    return D, pl, A


def gorod(v, t=0.0, soft=2.4):
    return Na.okno(v, t, 1.0, turn=8, zoom=0.80, soft=soft, kater=(101.0, -4.6, -0.5))


def s1(t):
    """Снял очки, опустил в коробку, сам толкнул договор к тебе."""
    X = Kucha()
    v = kam1(t)
    D, pl, A = stol_(X, t)
    kino.look(vin=0.36, con=0.20, sat=1.08)
    return [gorod(v, t), Near((pl, X, v, ((0, -0.6, 1.0), 1.25)), line=0.006, key=111), *([Ob.stekla(OCH, A, U, v, 111)] if t < DN[1] - 0.05 else [])]


def s2(t):
    """«На посёлок для миллионеров»: дома встают прямо на плане, его пальцы так и лежат на краю договора."""
    X = Kucha()
    D, pl, A_ = stol_(X, t)
    ev = []
    KV = 0.00335
    for i, ((x, y, vi), a) in enumerate(zip(DOMA, RISE)):
        k = pop(t, a, 0.30, 1.6)
        ev.append((a + 0.12, 0.0012, 3.0))
        if k > 0.01:
            p = plan_p(x, y)
            X.add(D["vil"][i], T_(*p) @ S_(KV * (0.75 + 0.25 * min(k, 1)), KV * (0.75 + 0.25 * min(k, 1)), KV * k))
            X.light((p[0], p[1] - 0.022, p[2] + 0.010), "ffb85c", 0.050, 1.1 * min(k, 1))
    for i, (g, x, y) in enumerate(derevya()):
        a = RISE[0] + 0.55 * (1 - y / PHT) + 0.25 * ((i * 7) % 5) / 5
        k = pop(t, a, 0.26, 2.0)
        if k > 0.01:
            X.add(g, T_(*plan_p(x, y)) @ S_(max(k, 0.01)))
    m = t - VOR
    if m > -0.22:
        z = 0.10 * (1 - in_(t, VOR - 0.22, VOR, 1.8)) if m < 0 else 0.0022 * abs(sin(m * 15)) * exp(-m * 9)
        p = plan_p(PWD / 2 - 0.02, PHT - 0.55)
        X.add(D["vorota"], T_(p[0], p[1], p[2] + z) @ S_(0.0047))
        X.light((p[0], p[1] - 0.04, p[2] + 0.05), "ffd070", 0.09, 0.9)
        ev.append((VOR, 0.004, 4.0))
    u = io_(t, T4, RISE[2] + 0.12)
    w = io_(t, VOR - 0.30, T5 + 0.2)
    q = np.array([0, F1[1] + 1.20, 0])
    E = vlerp(KON[0], tuple(q + [0.018, -1.500, DZ + 0.180]), u)
    A = vlerp(KON[1], tuple(q + [-0.018, -1.232, DZ + 0.036]), u)
    E, A = vlerp(E, tuple(q + [-0.022, -1.490, DZ + 0.140]), w), vlerp(A, tuple(q + [-0.018, -1.235, DZ + 0.026]), w)
    sh = shake(t, ev)
    kino.focus(E, plan_p(PWD / 2, 9.0), near=0.12, far=0.22, rf=11, rn=9, k=0.5)
    kino.look(vin=0.36, con=0.20, sat=1.10)
    v = (np.asarray(E) + sh, np.asarray(A) + sh, mix(48, 46, u), mix(0, 1.0, u) * (1 - w))
    return [gorod(v, t, 5.0), Near((pl, X, v, ((-0.02, F1[1] + 0.12, DZ + 0.06), 0.46)), line=0.006, key=112)]


# ------------------------------------------------------------ «Одобришь, и моё кресло твоё»: вид из этого кресла
UZK = 0.90  # подлокотники чуть ближе друг к другу: в узкий кадр входят оба
PODL = 0.302 * UZK
KOZH3 = mat2("9c4a36", "6c2c24", "2c1214", "14090c", "ffc4a0", "8c4432", hard=0, hiw=0.75, line=0.35)
NIT3 = mat2("ffdca4", "d8a068", "6c4430", "301c18", "fff4d8", "b88858", hard=0, hiw=0.2, line=0.0)


def strochka():
    """Прострочка по верху подлокотников и складки кожи у переднего края. Оси — как у кресла."""
    if "stro" in K._K:
        return K._K["stro"]
    g = Geo()
    for s in (-1, 1):
        for sd in (-1, 1):
            for i in range(24):
                y = -0.050 - 0.0182 * i
                g.box((s * 0.302 + sd * 0.0235, y, 0.7012), (0.0030, 0.0112, 0.0022), NIT3, R_("y", 0), ch=0.0008)
    K._K["stro"] = g.done()
    return K._K["stro"]


def s3(t):
    """Ты садишься в кресло шефа: руки легли на подлокотники, оно поворачивается к окну, внизу река и мост."""
    D = K.init()
    X = Kucha()
    az = mix(-64, 0, io_(t, *TURN)) + (3.0 * sin((t - TURN[1]) * 7) * exp(-(t - TURN[1]) * 5) if t > TURN[1] else 0)
    lean = io_(t, at("твоё") - 0.10, at("твоё") + 0.35)  # откинулся
    Z = T_(0, -0.05, 0) @ R_("z", az)
    Zi = np.linalg.inv(Z)
    KR_ = Z @ T_(0, -0.26, 0) @ R_("z", 180) @ S_(UZK, 1, 1)
    X.add(D["комната"]).add(D["горшок"], T_(-1.25, 0.85, 0.0) @ S_(1.3)).add(D["фикус"], T_(-1.25, 0.85, 0.36) @ S_(0.12))
    X.add(K.kreslo(), KR_, {K.KOZHT: KOZH3}).add(strochka(), KR_).add(nogi(), Z @ T_(0, 0, -0.005 * lean))
    X.light((0.3, 0.9, 1.5), "8f9cff", 2.0, 0.55), X.light((-0.9, -0.5, 1.3), "ffb468", 1.9, 0.75), X.light((1.4, 0.4, 1.6), "ffc890", 1.2, 0.5)
    X.light(tuple((Z @ np.r_[-0.25, 0.10, 1.45, 1])[:3]), "ffd2a0", 1.1, 0.95), X.light((0.0, 0.7, 0.8), "ffb070", 1.3, 0.55)
    q = lambda p: (Z @ np.r_[p, 1])[:3]
    X.light(q((0.0, 0.42, 1.25)), "ffdcb0", 1.0, 0.75)  # подлокотники и ладони на свету
    sel = out(t, T5 - 0.05, SEL, 1.7)  # опускаешься в кресло: глаза сверху вниз и назад
    n = t - SEL
    pr = 0.018 * sin(n * 17) * exp(-n * 7) if n > 0 else 0  # кресло спружинило
    ru = np.array([sin(t * 2.0), 0, 0.7 * sin(t * 2.7 + 1)]) * 0.0016
    E = q(np.array([0.0, mix(0.10, -0.17, sel) - 0.04 * lean, mix(1.47, 1.260, sel) - 0.02 * lean - pr]) + ru)
    A = q((0.0, mix(1.10, 0.90, sel), mix(1.12, 0.985, sel) + 0.030 * lean - pr * 0.6))
    v = (E, A, 82, mix(-3.0, 0, io_(t, *TURN)) + 0.3 * sin(t * 1.5))
    # руки: ладони опускаются на подлокотники и лежат свободно
    d = 1 - out(t, HND - 0.20, HND, 2.0)

    def op(P):
        L = P @ Zi[:3, :3].T + Zi[:3, 3]
        e = np.abs(np.abs(L[:, 0]) - PODL)
        return np.where((e < 0.036) & (L[:, 1] < 0.243), 0.705 - np.maximum(0, e - 0.010) ** 2 * 12, -9.0)

    def ruki():
        m = Obem("vadim", q((0, -0.150 - 0.02 * lean, 1.120)), dict(open=0.5), fwd=tuple(Z[:3, :3] @ np.array([0, 1.0, 0])), lean=0)
        m.tolko = True
        for s in (-1, 1):  # s 1 — левая рука, она слева
            W_ = np.array([-s * PODL, 0.070, 0.752 + 0.16 * d])
            fi, ba = np.array([s * 0.03, 1.0, -0.10 + 0.35 * d]), np.array([-s * 0.02, 0.0, 1.0])
            m.ruka(s, q(W_), [("lezh", 0.8), ("relax", 0.2)], un(Z[:3, :3] @ fi), un(Z[:3, :3] @ ba), None, Z[:3, :3] @ np.array([-s * 1.0, -0.35, -0.45]), opora=op, lech=1.0 if d < 0.02 else 0.0)
            if s > 0:
                a = m.arms[-1]
                Q = np.eye(4)
                Q[:3, :3], Q[:3, 3] = a["R"], a["W"] - a["R"][:, 1] * 0.040 + a["R"][:, 2] * 0.004
                m.chasy = Q
        return m

    m = odin(("ру", kadr(t)), ruki)
    m.v_scenu(X)
    X.add(chasy_(), m.chasy)
    Zh.vkl((), np.zeros((0, 5)), (Ob.MAT["maks"]["kist"],))
    kino.look(vin=0.36, con=0.20, sat=1.10)
    c = (Z @ np.r_[0, 0.35, 0.7, 1])[:3]
    return [Na.okno(v, t - T5, 2.2, turn=10, zoom=0.60, soft=1.1, kater=(106.5, -5.0, -2.2), k_=1.15), Near((D["pl"], X, v, (c, 1.0)), line=0.006, key=113)]


Zh.install(go.r5)
s1.build, s2.build, s3.build = K.init, init2, init3
SHOTS = [(s1, T3, None), (s2, T4, None), (s3, T5, p05.SHOTS[2][2])]

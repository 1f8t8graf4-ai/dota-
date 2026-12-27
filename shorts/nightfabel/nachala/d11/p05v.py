"""Проба: шеф на 0:20 целиком из форм (../d11/obem11.py), рисовка, действие, камера и время — как в p05.s1."""
from p05 import *
import p05, go, obem11 as Ob
from obem11 import Obem

DVIG = np.array([0.0, 0.035, 0.0])  # ось тела чуть дальше прежней плоскости рисунка: грудь и лицо теперь впереди неё
KIST = np.array([0.350, -0.485, DZ + 0.046])  # куда ложится кисть, отпустив очки: сбоку от дужки, а не на неё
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


def shef(t):
    """Тот же шеф, что p05.shef1, но в осях мира: от камеры ничего не зависит. Возвращает человека и место очков."""
    M_, fp, g = papka_m(t)
    a, d = io_(t, *OFF), io_(t, *DN)
    w = io_(t, T3 + 0.05, T3 + 0.75)
    on = at("на пенсию")
    uh = io_(t, SL[1] + 0.02, T4)
    ups = 0.004 * sin(t * 1.9)
    sadit = 0.010 * gorb(t, DN[1] - 0.08, DN[1] + 0.22) + 0.008 * gorb(t, SL[0] - 0.12, SL[0] + 0.14)
    nk = np.array([0.004 + 0.012 * d - 0.030 * g * (1 - uh), YK - 0.075 - 0.055 * d - 0.110 * g * (1 - 0.6 * uh), 1.140 - 0.020 * d - 0.040 * g * (1 - 0.6 * uh) + ups - sadit]) + DVIG
    dx = mix(-0.9, 0.0, w) + 0.5 * a - 0.5 * d
    P = dict(
        bare=1, puzo=1.8, sheya1=1, look=mix(-0.55, 0.0, w) + 0.30 * gorb(t, on - 0.05, on + 0.45), lookY=-0.18 * gorb(t, on - 0.05, on + 0.45) - 0.25 * gorb(t, DN[0], DN[1] + 0.1),
        open=(0.50 + 0.08 * a) * morg(t, 23.78, on + 0.42, at("последний кредит") + 0.05), mouth="smile" if on - 0.05 < t else "line", furrow=0, browUp=0.30,
    )
    m = Obem(
        "shef", nk, P, fwd=(0.10 * (1 - w), -1, 0), lean=2 + 3 * d + 6 * g * (1 - uh), roll=-1.2 * a + 2.6 * g * (1 - uh),
        yaw=15 * dx, nod=1.5 + 3.0 * a + 5.0 * gorb(t, on, on + 0.5) + 6.0 * gorb(t, DN[0], DN[1] + 0.25) - 7 * g, tilt=math.degrees(-0.030 + 0.050 * a - 0.035 * g),
    )
    kp = np.array([fp[0] - 0.015, fp[1] + 0.150, DZ + 0.052])
    kp = vlerp(kp, (-0.115, -0.50, DZ + 0.045), uh)
    kp = np.asarray(kp) + np.array([0, 0, 0.030]) * sin(pi * uh)
    m.ruka(-1, kp, [("press", 0.82), ("relax", 0.18)], (mix(0.34, 0.12, g), -1.0, -0.07), (-0.10, -0.06, 1.0), DZ, (-1.0, 0.30, -0.35), opora=opora(M_), lech=1.0 - io_(t, SL[1], SL[1] + 0.1))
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
        c = c0 + A0[:3, 1] * 0.150 * vp + np.array([0.030, 0.0, -0.080]) * vn
        c = vlerp(c, (G3[0], G3[1], DZ + (2.05 + 0.31 + 0.94) * U + 0.0008), d) + np.array([0.02, -0.02, 0.012]) * sin(pi * d)
        A[:3, 3] = c - A[:3, :3] @ PETLYA * U
    c = A[:3, 3] + A[:3, :3] @ PETLYA * U
    ps = [("pen", 0.55), ("relax", 0.45)]
    otp = io_(t, DN[1] + 0.02, DN[1] + 0.46)
    fing, back = vlerp((-0.42, 0.15, 0.90), (-0.50, -0.71, -0.50), d), vlerp((0.85, -0.30, 0.42), (0.31, -0.68, 0.66), d)
    W = c - shchepot(ps, un(np.asarray(fing)), un(np.asarray(back)), True) * 0.95
    if otp > 0:
        vv, vb, vr = io_(otp, 0.0, 0.34), io_(otp, 0.16, 1.0), io_(otp, 0.10, 0.46)  # пальцы разжались и сразу вверх, вбок — только когда дужка уже свободна
        W = np.asarray(vlerp(W, KIST, vb)) + np.array([0.022, 0.014, 0.050]) * vv * (1 - io_(otp, 0.50, 1.0))
        fing, back = vlerp(fing, (-0.30, -0.95, -0.11), vb), vlerp(back, (0.05, -0.11, 0.99), vb)
        ps = [("pen", 0.55 * (1 - vr)), ("relax", 0.45 * (1 - vr) + vb * vr), ("open2", vr * (1 - vb))]
    m.ruka(1, W, ps, un(np.asarray(fing)), un(np.asarray(back)), DZ, vlerp((0.42, -0.10, -1.0), (1.0, 0.10, -0.62), d), opora=opora(M_), lech=max(0.0, otp * 1.6 - 0.6))
    return m, A


def s1(t):
    """Снял очки, положил, сам толкнул договор к тебе."""
    X = Kucha()
    D = K.set_(X, krs=False)
    X.add(K.kreslo(), T_(0, YK + KR, 0), {K.KOZHT: KRESLO, K.KOZHS: KRESLOS})
    M, fp, g = papka_m(t)
    X.add(D["папка"], M)
    X.add(D["ручка"], T_(0.17, F1[1] - 0.02, DZ + 0.003) @ R_("z", 62))
    v = kam1(t)
    tq = kadr(t)
    e = io_(t, T4 - 0.75, T4 - 0.05)
    X.LT[0][7] *= mix(0.45, 0.75, e)  # лампа не выжигает кисть, лежащую рядом
    X.LT[1][7] *= 0.6
    m, A = odin(("шо", tq), lambda: shef(tq))
    pl = Ob.holst(D["pl"])
    pl.L = np.asarray(SVET)  # всю сцену один и тот же: тени не ползут
    Ob.holst_kadr(tq, m)
    m.v_scenu(X)
    Mo = np.eye(4)
    Mo[:3, :3], Mo[:3, 3] = A[:3, :3] * U, A[:3, 3]
    X.add(Ob.ochki(OCH), Mo)
    kino.look(vin=0.36, con=0.20, sat=1.08)
    return [gorod(v), Near((pl, X, v, ((0, -0.6, 1.0), 1.25)), line=0.006, key=111), Ob.stekla(OCH, A, U, v, 111)]


s1.build = K.init
SHOTS = [(s1, T3, None), *p05.SHOTS[1:]]

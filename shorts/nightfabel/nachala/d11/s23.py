"""Сцены 23–26 в новом виде: чёрное → пакет съезжает, рассвет → в мусоре звонит телефон → Юля в отделе полиции с трубкой →
ботинок с мусора на асфальт → фигура уходит к городу, название."""
from obsch14 import *
import f30 as _f, f26, yulya11 as YU, yulya13, glaza13, yulya14 as YU14, bolnitsa11 as BO, rty14 as RT_
from f30 import *
from f30 import _Z
import f26 as F26

TY, TB_, TC_, DUR = 7.42, 9.06, 11.24, VR.DUR["s23"]
_f.VSTAL = 1.45
K30 = otrezki([(0.0, 0.0), (1.40, 0.42), (2.05, 1.12), (2.65, 1.46), (3.50, 1.95), (4.90, 3.40), (5.55, 4.00), (9.0, 7.4)])
K32 = otrezki([(TB_, _f.TB + 0.45), (10.85, _f.STUP), (TC_, _f.STUP + 0.40)])
_i0 = _f.init


def init():
    if "с23" in _Z:
        return
    _i0(), BO.init()
    _Z["с23"] = 1
    _Z["pl"].tn = np.array([0.82, 0.70, 0.80, 1.0, 0.6])


def g1(t):
    return _f.s30(K30(t))


SL_Y = VR.rot("s23", "r24b", "r24c", "r24d")


def g2(t):
    """«Заберёшь меня?»: Юля в коридоре отдела, трубка у уха, за спиной решётка и синий отсвет."""
    init()
    k = io_(t, TY, TB_)
    o, f, zh = RT_.rech(t, SL_Y)
    v = (np.array([0.06 - 0.02 * k, -0.62 + 0.06 * k, 1.455]), np.array([0.035, 1.0, 1.415]), 22.0 - 1.2 * k, 0.0)
    mrg = gorb(t, 8.46, 8.62)
    P = dict(open=0.46 * (1 - 0.94 * mrg), mouth="spok", talk=0.95 * o, wi=f, szh=zh, by=-0.05, bi=-0.42, bo=0.10, browUp=0.0, look=-0.20, lookY=0.10)
    m = Obem("yulya", np.array([0.02, 0.60, 1.40]), P, lean=2, roll=-1.0, yaw=11, nod=5 + 1.5 * o, tilt=-7, k=0.94, L=(-0.70, -0.55, 0.46))
    H_ = m.lic(-66, 30, -6)
    m.ruka(-1, H_ + np.array([-0.030, -0.028, -0.085]), [("relax", 1.0)], un(np.array([0.22, 0.10, 1.0])), un(np.array([-0.85, -0.45, 0.20])), None, (-0.7, 0.0, -0.8))
    m.ruka(1, np.array([0.235, 0.56, 0.86]), [("relax", 1.0)], un(np.array([0.0, -0.10, -1.0])), un(np.array([1.0, -0.2, 0.0])), None, (0.6, 0.7, -0.2))
    X = Kucha()
    m.v_scenu(X), YU.pryadi(X, m, t)
    Mt = T_(*(H_ + np.array([0.004, -0.030, -0.012]))) @ R_("y", 14) @ R_("z", 62) @ R_("x", 4) @ S_(0.92)
    X.add(F26._E["телефон"], Mt)
    s = 0.5 + 0.5 * sin(2 * pi * 1.25 * t)
    X.light((-0.75, 0.10, 1.75), "cfe0ff", 1.5, 0.45), X.light((0.80, 0.95, 1.75), "5c8cff" if s > 0.5 else "ff5058", 1.3, 0.50 + 0.9 * abs(s - 0.5))
    q = Ob.holst(BO._Q["лицо каф"])
    q.L, q.tn = np.array([-0.62, -0.60, 0.50]), np.array([0.62, 0.70, 0.88, 1.0, 0.5])
    Ob.holst_kadr(("юп", t), m)
    Zh.vkl((), (), (Ob.MAT["yulya"]["kist"],))
    dx = -30 * k

    def fon(c):
        """Отдел: крашеная стена, решётка, стенд; всё вне фокуса."""
        c.drawRect(skia.Rect.MakeWH(1080, 1920), pt(sh=lin(0, 0, 0, 1920, ["223040", "2a3a48", "141c28"])))
        c.drawRect(skia.Rect.MakeLTRB(0, 980, 1080, 1920), pt(sh=lin(0, 980, 0, 1920, ["1c4a50", "0c2028"]), blur=5))
        c.drawRect(skia.Rect.MakeLTRB(0, 968, 1080, 986), pt("8ca0a8", 0.5, blur=4))
        c.drawRect(skia.Rect.MakeLTRB(560 + dx, 60, 1160, 1500), pt("070b14", 0.9, blur=8))
        for i in range(9):
            x = 590 + i * 66 + dx
            c.drawLine(x, 60, x, 1500, pt("5c7088", 1, 15, blur=4)), c.drawLine(x - 4, 60, x - 4, 1500, pt("a8bcd0", 0.5, 4, blur=3))
        for y in (300, 860):
            c.drawLine(560 + dx, y, 1160, y, pt("5c7088", 1, 18, blur=4))
        c.drawRect(skia.Rect.MakeLTRB(70 + dx, 300, 380 + dx, 640), pt("3a5878", 0.9, blur=6))
        for i in range(6):
            c.drawRect(skia.Rect.MakeLTRB(96 + 96 * (i % 3) + dx, 390 + 116 * (i // 3), 172 + 96 * (i % 3) + dx, 480 + 116 * (i // 3)), pt("b8c4d0", 0.7, blur=5))
        c.save()
        lab(c, "ПОЛИЦИЯ", 232 + dx, 236, 50, BLACK(), pt("e8f0ff", 0.85, blur=2)), c.restore()
        c.drawRect(skia.Rect.MakeWH(1080, 1920), pt(sh=lin(1080, 0, 0, 0, [C("3c6cff" if s > 0.5 else "ff3c44", 0.34 * abs(2 * s - 1)), C("3c6cff", 0.0)]), mode="Plus"))

    kino.look(vin=0.40, con=0.16, sat=1.04, bloom=0.08)
    N_ = Near((q, X, v, ((0, 0.6, 1.3), 0.6)), line=0.006, key=671)
    pus = Kucha()
    pus.add(F26._E["телефон"], T_(0, -30, 0))
    return [Far((BO._Q["каф"], pus, v, ((0, 2.6, 1.6), 5.0)), soft=0.0, dim=0.2), fon, N_]


def g3(t):
    return _f.s32(K32(t))


def g4(t):
    L = _f.s33(t - TC_ + _f.TC)
    NZ = 12.74

    def nadp(c, *_):
        k = back(t, NZ, NZ + 0.24, 1.3)
        if k > 0.02:
            q = k * (1 + 0.025 * io_(t, NZ, DUR))
            c.save(), c.translate(540, 330), c.scale(q, q), _f.p21.nazvanie(c, sv=min(1.0, k)), c.restore()
        j = io_(t, NZ + 0.45, NZ + 0.75)
        if j > 0.01:
            s_ = "По мотивам фильма «Духless» (2012)"
            h = 44 * min(1, 880 / lwid(s_, 44, BOLD()))
            lab(c, s_, 540, 474, h, BOLD(), pt("1c0c34", 0.9 * j, blur=10)), lab(c, s_, 540, 472, h, BOLD(), pt("ffffff", j))

    return [*L[:-1], nadp]


_f.NAZ = _f.TC + 1.50
_f.DUR = _f.TC + DUR - TC_
for f_ in (g1, g2, g3, g4):
    f_.build = init
SHOTS = [(g1, 0.0, None), (g2, TY, None), (g3, TB_, None), (g4, TC_, None)]
TITLES = []


def top(c, t):
    k = 1 - io_(t, 1.32, 1.62)
    if k > 0.01:
        c.drawPaint(pt("04040c", k))
    if TC_ - 0.05 < t < TC_ + 0.10:
        c.drawPaint(pt("fff0d8", 0.30 * (1 - abs(t - TC_ - 0.02) / 0.09)))
    if t > DUR - 0.5:
        c.drawPaint(pt("04040c", io_(t, DUR - 0.5, DUR - 0.03)))

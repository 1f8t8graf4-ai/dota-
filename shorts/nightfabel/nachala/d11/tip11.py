"""Незнакомец из клуба: лет сорок пять, залысина, бордовый бархат, расстёгнутый ворот. Подключается к obem11, чужие файлы не трогает."""
from math import sin, pi
import skia
import kostyum10 as K10, golovy10 as G10, obem11 as Ob
from risunok import *
from golovy10 import _kontur, kozha, lob, shcheki, soyuz
import ruki10

W = "tip"
SKIN[W] = dict(hi="f6b88a", base="dca07a", mid="be7f64", shade="8e534a", deep="5c2f38", glow="fcca9a", ear="a86252", line="703c3e", crease="80423e", nose="ac6754", strip="ffd6aa", lip="98564c", lipL="c8866e", socket="58301c30")
TK = dict(hi="9a3450", base="701e38", mid="541429", shade="380c1e", deep="1e0610", edge="e088a0", sh=("4c4862", "2c293e", "171522"))
ruki10.TKAN[W] = K10.TKAN[W] = TK
K10.MK[W] = dict(w=1.10, W=17.6, n=7.0, v=30.0, lt=4.9)
TIP = dict(tw=74, cw=79, jw=76, ch=38, jy=62, top=-106, by=103, sq=0.60, jr=0.80)


def golova(p, st, sv):
    T, J, pal, k = Turn(st["yaw"], 78), 7.0 * st["mo"], SKIN[W], TIP
    C = path(T.c(*_kontur(k, J)))
    kozha(p, T, C, pal, k, J, 1.08, 10)
    lob(p, T, C, pal, -92, -28)
    ln = pal["line"]
    for i, y in enumerate((-40, -51, -62)):  # складки высокого лба
        p.T(ln, 1.3, *T((-34 + i * 5, y), (-10, y - 5, 4, y - 1), (18, y + 3, 36 - i * 5, y - 1)), t0=0.1, t1=0.1, a=0.46 - i * 0.08 + 0.3 * st.get("up", 0))
    # щетина: ровный тёмный тон снизу лица
    p.clip(C)
    p.P(D(-50, 30, 20, 100, "00503038", "80503038"), *T((-90, 18), (-60, 34, -34, 45), (0, 40), (34, 45, 60, 34, 92, 18)), (120, 140), (-120, 140))
    p.c.restore()
    shcheki(p, T, pal, 1.08, 3.0)
    q = dict(ex=30, ez=0.92, eo=0.86, lid=0.52, bags=1, iris=("2a1a12", "5c3c22", "a87c4a"), brow="2e1c1a", browL="6a463c", bw=1.18, bin=0.4, bou=0.6)
    for s in (-1, 1):
        glaz(p, T, s, st, q, pal)
        p.T(ln, 1.7, *T((s * 18, 16), (s * 30, 23, s * 43, 15)), t0=0.35, t1=0.3, a=0.62)  # мешки
        for j in range(2):
            p.T(ln, 1.1, *T((s * 50, 0 + j * 5), (s * 57, 0 + j * 7, s * 61, 4 + j * 8)), t0=0.2, t1=0.5, a=0.40)  # морщинки у глаз
    nos(p, T, pal, 1.22, -10, 38)
    for s in (-1, 1):
        p.T(ln, 1.9, *T((s * 17, 35), (s * 30, 42, s * 33, 62 + J * 0.4)), t0=0.4, t1=0.15, a=0.72)
    rot(p, T, 62 + J * 0.2, st, pal, 1.02, 0.72)
    p.T(ln, 1.5, *T((-16, 84 + J), (0, 88 + J, 16, 84 + J)), t0=0.3, t1=0.3, a=0.55)
    vozduh(p, C, T, sv["warm"], sv["rim"], sv["k"], J)
    # волосы: назад, глубокие залысины, редкий мыс, виски седые
    H = lambda *z: T(*z, h=3)
    V = path(H((-71, 10), (-82, -30, -82, -72, -68, -96), (-50, -120, -24, -127, 4, -127), (34, -127, 56, -118, 70, -94), (83, -70, 82, -28, 72, 10), (65, -4), (68, -30, 67, -52, 61, -68), (55, -96, 38, -108, 26, -98), (18, -88, 10, -82, 0, -82), (-10, -82, -17, -90, -25, -99), (-38, -108, -55, -96, -61, -68), (-67, -52, -68, -28, -65, -2)))
    p.P(D(-64, -120, 70, -40, "6a4a42", "46302e", "2e1f22", "1e1418"), V)
    p.clip(V)
    for s in (-1, 1):  # седина на висках
        p.P(X(*((-84, -62) if s < 0 else (62, 84)), *(("b0a4a4", "00907f80") if s < 0 else ("0070626a", "8a7c84"))), *H((s * 90, 14), (s * 90, -52), (s * 60, -60), (s * 62, 14)), a=0.75)
    p.c.restore()
    for i in range(7):
        x = -52 + i * 16
        p.T("8a665a" if i < 4 else "5c4444", 1.7, *H((x * 0.86, -84 - 13 * abs(sin(i * 1.9))), (x * 0.92, -106, x * 0.72 + 4, -122)), t0=0.2, t1=0.3, a=0.75)
    p.T("b48a78", 2.4, *H((-66, -70), (-60, -110, -30, -120, 2, -121)), t0=0.3, t1=0.2, a=0.8)
    F = soyuz(C, V)
    return F


G10.GOL[W] = golova
Ob.PROF[W] = dict(
    y=[-128, -126, -122, -114, -100, -78, -52, -26, 0, 30, 57, 80, 92, 101, 106],
    f=[0, 20, 38, 56, 73, 84, 90, 92, 89, 91, 93, 93, 89, 77, 55],
    b=[0, 30, 52, 72, 90, 104, 111, 111, 106, 95, 82, 70, 62, 55, 48],
)
Ob.PROBOR[W] = (0, -60, 11.0, 1.4)
Ob.NOS[W] = 1.16
Ob.ZHIV[W] = ((-1.8, 0.4, 0.8, 1.04), (1.2, -0.3, -0.5, 0.92))
Ob.VOROT[W] = (1.6, 1.2)
Ob.SHEYA[W] = 1.4
Ob.MAT[W] = Ob._odezh(W, ("9c3854", "6e1f39", "330b1c", "16040c", "ff9cb4", "7a2a42"), ("5c587a", "343048", "171424", "0a0812", "a8a0d0", "4a4666"), ("e8b84a", "a8741c", "4a2a0a", "241204", "fff0b8", "c08830"),
                      ("d8a860", "8a5a28", "3c2010", "1c0e08", "ffe8b0", "a87838"), ("6a4c44", "44302e", "221719", "120b0e", "c0a090", "4a3432"))

_o_kuski, _o_od, _o_sh = Ob._odezhda_kuski, K10.odezhda, K10.sheya


def _kuski(who, zb):
    r = _o_kuski(who, zb)
    return [q for q in r if q[1] != "gal"] if who == W else r


def _grud(p, m, pal):
    """Грудь в расстёгнутом вороте и тонкая цепочка."""
    n = m["n"]
    z = path([(-n - 0.2, 1), (-n * 0.66, 10, -0.3, 19.5), (n * 0.60, 10, n + 0.2, 1)])
    p.P(D(-7, 4, 6, 18, pal["base"], pal["mid"], pal["shade"]), z)
    p.clip(z)
    p.P(pal["shade"], (0.9, 0), (12, 0), (12, 24), (-0.3, 24), (0.4, 14), a=0.6)
    p.P(pal["deep"], (-12, -2), (12, -2), (12, 5.6), (0.8, 10.2), (-12, 5.0), a=0.72)
    p.c.restore()
    for c_, w_ in (("5a3410", 0.62), ("e2a63e", 0.40), ("fff0b4", 0.12)):
        p.L(c_, w_, (-n * 0.80, 6.4), (-n * 0.40, 13, -0.2, 14.6), (n * 0.42, 13, n * 0.80, 6.4))


def _odezhda(p, who, P, sv):
    if who != W:
        return _o_od(p, who, P, sv)

    def sh(p_, m, pal, y=7.6):
        _grud(p_, m, pal), _o_sh(p_, m, pal, y)

    K10.sheya = sh
    try:
        return _o_od(p, who, {**P, "loose": 1.1}, sv)
    finally:
        K10.sheya = _o_sh


Ob._odezhda_kuski, K10.odezhda = _kuski, _odezhda

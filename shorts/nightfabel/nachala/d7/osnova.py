"""Общее для куска «первые 15 секунд заново»: время слов со своими паузами, новая краска, вещи и свет."""
import os

os.environ.setdefault("SLOVA", os.path.join(os.path.dirname(os.path.abspath(__file__)), "slova.json"))
from baza import *
import r7, tankr
import base as Bs
from go import go4

r7.install(go4.r5)
CUT_END = to("кредитный отдел") + 0.42  # здесь кусок кончается

# ------------------------------------------------------------ краски
YEL = mat2("ffd45c", "e39a1c", "70402a", "2a1418", "fff2b4", "b87a58", tex=1, hiw=0.75)
YELS = mat2("ffd45c", "e39a1c", "70402a", "2a1418", "fff2b4", "b87a58", hard=0, hiw=0.75)
YELD = mat2("dc9a30", "ab6a1e", "4e2c26", "1e0f14", "ffdc90", "8a5a48", tex=1, hiw=0.6)
DRK = mat2("56628c", "343d62", "151a36", "080b1c", "b4c4ee", "44588e", tex=1, hiw=0.7)
DRKS = mat2("56628c", "343d62", "151a36", "080b1c", "b4c4ee", "44588e", hard=0, hiw=0.8)
IRON = mat2("a4b2d6", "6b7aa8", "252f58", "0c1230", "eaf1ff", "5672b4", hiw=0.8)
IRONS = mat2("a4b2d6", "6b7aa8", "252f58", "0c1230", "eaf1ff", "5672b4", hard=0, hiw=0.9)
RUSTY = mat2("b0704c", "7c4636", "38202c", "170c14", "f0b890", "7a4a48", hard=0, hiw=0.5)
TYR = mat2("4c587c", "2c3554", "12172e", "05070f", "a6b6de", "3c4e80", hard=0, hiw=0.28)
TYRL = mat2("5c688e", "353f62", "151a34", "05070f", "b4c2e8", "42558a", hiw=0.45)
GLS = mat2("6f9fd8", "35609e", "142a5c", "0a1230", "e2f2ff", "4a78c4", tex=1, hiw=0.8)
LMPW = lum("fff6d0", 0.55)
LMPR = lum("ff5a48", 0.35)
MUD = mat2("8c6242", "5f412e", "2c1c22", "140b10", "d9ae84", "6a4a44", hard=0, hiw=0.75, line=0.28)
MUDD = mat2("6a4a34", "452e24", "20151c", "0e080c", "b48c6a", "50383a", hard=0, hiw=0.8, line=0.28)
SMK = mat2("8f9cc4", "5c6a98", "2a3460", "141a38", "c8d4f4", "4a5c98", hard=0, hiw=0, line=0.35)
SMKL = mat2("e8eeff", "b9c6e8", "5a6ca8", "28366c", "ffffff", "7f98d4", hard=0, hiw=0, line=0.35)
DST = mat2("c8b094", "9a8274", "4e4460", "28223c", "f0dcc0", "7a7098", hard=0, hiw=0, line=0.3)

HOUSE = tankr.HOUSE
MUDRGB = (112, 78, 52)


def smear(M, mud=0.0, frm=(-0.9, -0.35, 0.1), lick=None, soot=0.0):
    """Что налипло на домик M: для Place.soot. lick = (откуда, докуда, ширина, доля)."""
    s = np.zeros(44)
    s[3] = 1.0
    s[4:16] = np.linalg.inv(M)[:3].ravel()
    s[16], s[17:20], s[28], s[29:32] = mud, unit(np.asarray(frm, "f8")), soot, MUDRGB
    if lick is not None:
        s[20:23], s[23:26], s[26], s[27] = lick
    return s


SL_ = np.zeros(4096, "u1")
for _m in HOUSE:
    SL_[_m] = 1
for _m in tankr.ARMS + (Bs.SKINM, Bs.NAILM, Bs.CUFF, Bs.SUIT):
    SL_[_m] = 0


def dirty(pl, s):
    """То же место, но с налипшим на домик."""
    p = Place.__new__(Place)
    p.__dict__.update(pl.__dict__)
    p.soot, p.sl = s, SL_
    return p


def hold(X, p, yaw=0.0, sw=0.0, k=1.0, sq=0.0, fin=0.0, tilt=0.0, hand=True):
    """Рука держит домик за конёк; p — низ домика. Возвращает матрицу домика."""
    P = tankr.init()["P"]
    R_t = tankr.R
    A = T_(*p) @ R_("z", yaw) @ S_(R_t.HS * k) @ T_(0, 0, R_t.PIN) @ R_("y", sw) @ R_("x", tilt)
    M = A @ T_(0, 0, -R_t.PIN) @ S_(1 + 0.10 * sq, 1 + 0.10 * sq, 1 - 0.12 * sq)
    X.add(P["house"], M)
    if hand:
        h = P["hand"]
        X.add(h, A @ T_(0, 0, -0.38 * sq) @ S_(R_t.HANDK), V=h["V"] * (1 - fin) + h["V2"] * fin, N=h["N"] * (1 - fin) + h["N2"] * fin)
    return M


def atlas_plus(fill, h=4096):
    """Лист: сверху рисунки домика, ниже свои. fill(tx)."""
    tx = Tex(4096, Bs.AH + h)
    tx.y = Bs.AH + 4
    fill(tx)
    a = tx.done()
    a[: Bs.AH, : Bs.AW] = Bs.atlas()
    return tx, a


def noisy(c, q, n, box, col, a=(0.1, 0.4), r=(0.01, 0.05), long=1.0):
    x0, y0, x1, y1 = box
    for _ in range(n):
        z = q.uniform(*r)
        c.drawPath(ell(q.uniform(x0, x1), q.uniform(y0, y1), z * q.uniform(1, long), z), pt(col, q.uniform(*a)))


def skydome(stops, clouds=None, extra=None, seed=8, el0=66, horizon=None, stars=0):
    """Небо кругом: stops сверху вниз [(доля, цвет)], как в сцене с танком. extra(c, X, Y, k) — что стоит вдали."""
    w, h = 5700, 2460
    k = Bs.SK_[2]
    a = np.zeros((h, w, 4), "u1")
    s = skia.Surface(a, colorType=skia.kRGBA_8888_ColorType)
    c = s.getCanvas()
    X, Y = (lambda az: (Bs.SK_[0] - az) * k), (lambda el: (Bs.SK_[1] - el) * k)
    c.drawRect(skia.Rect.MakeWH(w, h), pt(sh=lin(0, Y(el0), 0, Y(0), [q[1] for q in stops], [q[0] for q in stops])))
    q = rnd(seed)
    for _ in range(stars):
        el = 8 + 62 * q.random() ** 1.1
        c.drawCircle(q.uniform(0, w), Y(el), q.uniform(1.2, 3.4), pt("dbe9ff", q.uniform(0.25, 0.8)))
    if clouds:
        col, al, L_ = clouds
        for az, el, L in L_:
            x, y = X(az), Y(el)
            for dx, dy, l in ((0, 0, 1), (90, -26, 0.62), (-70, 22, 0.7)):
                c.drawPath(rr(x + dx - L * l / 2, y + dy - 12, L * l, 24, 12), pt(col, al))
    if extra:
        extra(c, X, Y, k)
    if horizon:
        c.drawRect(skia.Rect.MakeLTRB(0, Y(0) + 4, w, h), pt(horizon))
    s.flushAndSubmit()
    return a[..., :3].copy(), Bs.SK_

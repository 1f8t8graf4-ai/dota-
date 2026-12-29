"""«Ты» в отражении чёрного столика: тёмные короткие волосы, своё лицо, тёмный костюм. Целиком при свете не показывать — только отражение."""
from math import sin, pi
import skia
import kostyum10 as K10, golovy10 as G10, obem11 as Ob
from risunok import *
from golovy10 import _kontur, kozha, lob, shcheki, soyuz, nosogub, podborodok_
import ruki10

W = "ty"
SKIN[W] = dict(SKIN["vadim"])
TK = dict(hi="3c4468", base="262c4a", mid="1b2038", shade="101426", deep="080a16", edge="8c9cd8", sh=("d8def0", "a0a8c4", "5c6484"))
ruki10.TKAN[W] = K10.TKAN[W] = TK
K10.MK[W] = dict(K10.MK["vadim"])
TY = dict(tw=71, cw=74, jw=69, ch=33, jy=62, top=-105, by=100, sq=0.60, jr=0.55)


def golova(p, st, sv):
    T, J, pal, k = Turn(st["yaw"], 74), 8.0 * st["mo"], SKIN[W], TY
    C = path(T.c(*_kontur(k, J)))
    kozha(p, T, C, pal, k, J, 1.0, 12)
    lob(p, T, C, pal, -80, -24)
    p.clip(C)  # щетина: чуть темнее низ лица
    p.P(D(-50, 30, 20, 100, "00504048", "5a504048"), *T((-90, 26), (-60, 40, -34, 47), (0, 42), (34, 47, 60, 40, 92, 26)), (120, 140), (-120, 140))
    p.c.restore()
    q = dict(ex=30, ez=0.95, iris=("1c1410", "4a3222", "7c5a3c"), brow="1c1418", browL="4a3640", bw=1.20, bin=0.6, bou=0.2)
    for s in (-1, 1):
        glaz(p, T, s, st, q, pal)
    nos(p, T, pal, 1.10, -9, 35)
    nosogub(p, T, pal, 16, 28, 33, 48, 0.5, 1.4)
    rot(p, T, 57 + J * 0.2, st, pal, 1.06, 1.0)
    podborodok_(p, T, pal, 80 + J)
    shcheki(p, T, pal)
    H = lambda *z: T(*z, h=3)  # короткая стрижка, спереди чуть поднята
    V = path(H((-71, 6), (-81, -36, -80, -78, -64, -98), (-46, -122, -10, -127, 14, -124), (42, -122, 66, -108, 73, -84), (81, -58, 79, -26, 71, 6), (63, -4), (65, -30, 63, -50, 56, -62), (40, -74, 22, -70, 6, -76), (-14, -80, -36, -66, -55, -62), (-63, -48, -66, -26, -64, -2)))
    p.P(D(-64, -116, 70, -46, "6a4c40", "46302a", "2c1c1a", "1a1012"), V)
    for i in range(8):
        x = -52 + i * 15
        p.T("8c6a58" if i < 5 else "5a4038", 1.8, *H((x, -66 - 9 * abs(sin(i * 1.7))), (x + 2, -96, x + 10, -116 - 4 * sin(i * 2.1))), t0=0.25, t1=0.3, a=0.7)
    p.T("c09c84", 2.4, *H((-68, -60), (-62, -106, -30, -118, 6, -118)), t0=0.3, t1=0.2, a=0.6)
    return soyuz(C, V)


G10.GOL[W] = golova
Ob.PROF[W] = Ob.PROF["vadim"]
Ob.PROBOR[W] = (0, -70, 10.0, 1.4)
Ob.NOS[W] = 1.06
Ob.ZHIV[W] = ((-1.0, 0.3, 0.4, 1.0), (0.8, -0.2, -0.4, 0.97))
Ob.VOROT[W] = (1.2, 0.5)
Ob.SHEYA[W] = 2.0
Ob.MAT[W] = Ob._odezh(W, ("4a5480", "2c3354", "121628", "080a14", "a8b8f0", "343c64"), ("ffffff", "d8def0", "6c78a0", "2c3454", "ffffff", "a8b4d8"), ("5c2438", "3c1424", "1c0a12", "0c0408", "c88098", "4a1c2c"),
                      ("d8a860", "8a5a28", "3c2010", "1c0e08", "ffe8b0", "a87838"), ("5a4a5c", "382c3c", "1a141e", "0c090e", "c0a8c8", "4a3a4c"))

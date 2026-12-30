"""Лица Юли и Лёши тем же пером, что Вадим. Подключать после lesha13 и yulya13.
Андрей 30.12, три захода: «Лёша сильно анимешный» → «криповый», «у Юли смертельный взгляд» → «Вадим и Юля с Лёшей в разных стилях рисовки».
Значит, глаз, нос, рот и бровь рисуются теми же функциями risunok, что у Вадима: чёткое тёмное веко, грань тени на носу, бровь гранями, линия рта.
Возраст и характер дают только мерки: глаз чуть шире открыт, бровь тоньше, нос короче, подбородок мягче. Аниме давали не линии, а размер: ez 1.18, раскрытие 1.26, радужка 1.22 и бирюза."""
import golovy10 as G10, obem11 as Ob
import lesha11 as LE, yulya11 as YU
from risunok import *
from risunok import glaz as _gl, nos as _nos, rot as _rot

L, Y = LE.W, YU.W
SKIN[L].update(hi="ffd6b4", base="f4c09c", mid="dc9e80", shade="b0705f", deep="7a3e42", glow="ffe2b8", line="96545a", crease="c98a74", nose="c98468", strip="ffe6c0", lip="b86a5c", lipL="e6a283", socket="22a05a44")  # глазница светлее: тёмная старила
SKIN[Y].update(hi="ffd4b0", base="f2bd98", mid="dc9c7c", shade="b06e5e", deep="763a42", glow="ffe0b4", line="8a4854", crease="bc7c6a", nose="c07e64", strip="ffe4bc", lip="b85456", lipL="e6917c", socket="48823832")
Q = {
    L: dict(ex=29.5, ey=4.0, ez=1.04, eo=1.17, ir=1.09, lash=0.58, lashc="33262e", iris=("1c2c3c", "4c7488", "9cbcc0"), brow="9a6e50", browL="c89a72", bw=0.44, bdy=-3.4, bin=-1.8, bou=1.2),
    Y: dict(ex=29.0, ey=1.5, ez=1.03, eo=1.18, ir=1.09, lash=0.88, lashc="2a1a22", iris=("26160e", "6c4426", "b98a50"), brow="6a3c2c", browL="b0704c", bw=0.48, bdy=-3.4, bin=-1.8, bou=0.8),
}
LE.LES.update(ch=28, jw=60, jr=0.70)
YU.YUL.update(ch=18, jr=0.30)
Ob.NOS[L], Ob.NOS[Y] = 0.66, 0.72


def glaz_(who):
    def f(p, T, s, st, _q, pal):
        a, b, c, o = Ob.ZHIV[who][s > 0]
        _gl(p, T, s, {**st, "by": st.get("by", 0) + a, "bi": st.get("bi", 0) + b, "bo": st.get("bo", 0) + c, "o": st.get("o", 1.0) * o}, Q[who], {**SKIN[who], "crease": mixc(SKIN[who]["crease"], SKIN[who]["base"], 0.80 if who == L else 0.35)})

    return f


LE.glaz, YU.glaz = glaz_(L), glaz_(Y)
LE.nos = lambda p, T, pal, *_a, **_k: _nos(p, T, {**SKIN[L], "strip": mixc(SKIN[L]["strip"], SKIN[L]["base"], 0.25)}, 0.74, 4, 32)
YU.nos = lambda p, T, pal, *_a, **_k: _nos(p, T, SKIN[Y], 0.72, 0, 30)
LE.rot = lambda p, T, y, st, pal, *_a, **_k: _rot(p, T, 53 + 5.5 * st["mo"] * 0.2, st, {**SKIN[L], "crease": mixc(SKIN[L]["crease"], SKIN[L]["base"], 0.75)}, 0.78, 0.62)
YU.rot = lambda p, T, y, st, pal, *_a, **_k: _rot(p, T, 53 + 6.0 * st["mo"] * 0.2, st, {**SKIN[Y], "crease": mixc(SKIN[Y]["crease"], SKIN[Y]["base"], 0.60)}, 0.86, 1.20)

# краска кожи той же лестницей, что у Вадима в vid13.KOZHA: светлый, основной, холодная тень
for w_, a_, b_, c_, d_ in ((L, "fad6bc", "f0c2a6", "ac766c", "7c4444"), (Y, "f9d4ba", "eebfa2", "a87068", "7c4444")):
    m_ = mixc(b_, c_, 0.65)
    Ob.MAT[w_]["kozha"] = Ob.mat2(a_, b_, c_, d_, "ffeedc", m_, hard=0, hiw=0.10, line=0.10, tex=1)
    Ob.MAT[w_]["kist"] = Ob.mat2(a_, b_, mixc(c_, b_, 0.18), d_, "ffeedc", m_, hard=0, hiw=0.0, line=0.8)
Ob.MAT[L]["volos"] = Ob.MAT[L]["kozha"]


def rumyanets(who, gol, y, a):
    """Чуть румянца: у ребёнка и у Юли щёки живые, у Вадима их нет."""

    def f(p, st, sv):
        C = gol(p, st, sv)
        T = Turn(st["yaw"], 74)
        for s in (-1, 1):
            x, yy = T.one(s * 43, y)
            p.E("e8705c", x, yy, 15, 9, a=a, blur=6)
        return C

    return f


G10.GOL[L], G10.GOL[Y] = rumyanets(L, G10.GOL[L], 32, 0.15), rumyanets(Y, G10.GOL[Y], 29, 0.12)

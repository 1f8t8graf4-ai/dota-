"""Шеф и босс из Парижа рисунком Вадима «A» (24.12): плоскости света, глаз с белком и бликом, тонкие линии.

Тот же приём, что у голов «Драйва 2» (zavtra/drive2/heads.py), лица свои:
- шеф по образцу ChatGPT: лицо широкое и плотное, тяжёлая челюсть, тёмные с проседью волосы,
  округлая линия лба с залысинами, тяжёлые веки, спокойные брови, чёрная оправа с золотыми петлями;
- босс из Парижа: лицо уже и длиннее, седина гладко назад, тонкие усы.

Лист для Андрея: python lica.py лист out.jpg
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "zavtra", "drive2"))
import heads as Hd  # noqa: E402
from heads import SK, OLD, Build, Turn, air, feat, skin  # noqa: E402
from figure import G, L, P, m, pop, tr  # noqa: E402

def csym(j):
    """Ровный контур лица: у Вадима он чуть косой, под три четверти, у шефа и босса — симметричный."""
    return [(-71, -46), (-66, -92, 66, -92, 71, -46), (69, 12), (66, 46, 60, 64 + j, 58, 68 + j), (40, 88 + j, 22, 98 + j, 0, 99 + j), (-22, 98 + j, -40, 88 + j, -58, 68 + j), (-60, 64 + j, -66, 46, -69, 12)]


def asym(B):
    """Тот же ровный контур с макушкой — область, где лежит свет сцены."""
    j = B.j
    return B.c((-71, -46), (-80, -112, 80, -112, 71, -46), (69, 12), (66, 46, 60, 64 + j, 58, 68 + j), (40, 88 + j, 22, 98 + j, 0, 99 + j), (-22, 98 + j, -40, 88 + j, -58, 68 + j), (-60, 64 + j, -66, 46, -69, 12))


Hd.contour = csym  # skin() из heads берёт контур отсюда

def skin2(B, pal, ears=1.0):
    """Кожа как skin() из heads, но тень щеки и под подбородком — по ровному контуру: полумесяц снизу симметричен."""
    j, a = B.j, B.T.a
    for sd in (-1, 1):
        if sd * a > -0.12 and 1 - max(0, sd * a) * 2.2 > 0.1:
            Hd.one_ear(sd * 70 * B.w(10) + a * 9, 13, sd * (1 - max(0, sd * a) * 1.8), pal, ears)
    P([-61, -25, 64, 28, [pal["hi"], pal["base"], pal["mid"]]], *B.c(*csym(j)))
    o = -a * 34
    m.c.save()
    m.c.clipPath(m.path(B.c(*csym(j))), True)
    P(("ff" if abs(a) < 0.05 else "b8") + pal["shade"], *B.c((43 + o, -66), (90, -70), (90, 15), (90, 56, 84, 90 + j), (40, 134 + j, -40, 134 + j, -84, 90 + j),
                                                            (-66, 66 + j), (-34, 86 + j, 26, 88 + j, 44 + o * 0.6, 64 + j * 0.5), (50 + o * 0.7, 52, 41 + o, 37), (51 + o, 19), (53 + o, -29)))
    P(pal["glow"], *B.c((-67, -38), (-34, -66), (16, -73), (-38, -31, -65, -18)))
    m.c.restore()
    for sd in (-1, 1):
        if sd * a <= -0.12:
            x = B.T.one(sd * 68 * B.w(10), 0)[0] + a * 9
            q = dict(pal, ear=pal["mid"])
            m.c.drawPath(m.path([(x - sd * 4, -8), (x + sd * 9, -14, x + sd * 14, 2), (x + sd * 12, 22, x + sd * 2, 32), (x - sd * 8, 20, x - sd * 4, -8)]), Hd.paint("50" + pal["shade"], 5))
            Hd.one_ear(x + sd * 1, 13, sd * 0.96, q, ears)
            L("90" + pal["base"], 5, (x - sd * 6, 2), (x - sd * 4, 20))
            break
    for sd in (-1, 1):  # мягкие щёки
        P("33" + pal["line"], *B.f((sd * 63, 11), (sd * 54, 31), (sd * 33, 33), (sd * 51, 25)))
        L("62" + pal["line"], 1.1, *B.f((sd * 15, 31), (sd * 21, 34, sd * 26, 43)))
    L(pal["line"], 1.2, *B.f((-9, 76 + j + B.chin * 0.5), (1, 79 + j + B.chin * 0.5, 10, 75 + j + B.chin * 0.5)))


SHEF_PAL = dict(OLD, hi="ffcca4", base="eeb592", mid="d39178", shade="a6645c", glow="ffdab4")


def rrect(x0, y0, x1, y1, r, n=6):
    """Скруглённый прямоугольник точками, по часовой от верхнего левого края."""
    from math import cos, pi, sin

    pts = []
    for cx, cy, a0 in ((x1 - r, y0 + r, -pi / 2), (x1 - r, y1 - r, 0), (x0 + r, y1 - r, pi / 2), (x0 + r, y0 + r, pi)):
        for i in range(n + 1):
            a = a0 + pi / 2 * i / n
            pts.append((cx + r * cos(a), cy + r * sin(a)))
    return pts + pts[:1]


def glasses(B):
    """Чёрная оправа с золотыми петлями, сидит на глазах; в стёклах лёгкий блик."""
    for s in (-1, 1):
        q = rrect(s * 30 - 20, -11, s * 30 + 20, 14, 7)
        Q = B.f(*q, h=6)
        P("2266aacc", *Q)  # стекло, чуть холодное
        L("40ffffff", 2.5, *B.f((s * 30 - 13, -5), (s * 30 - 4, -8), h=7))
        L("16121a", 3.8, *Q)
        L("4a4048", 1.2, *B.f((s * 30 - 16, -10), (s * 30 + 16, -10), h=7))
        hx, hy = B.f((s * 51, -3), h=6)[0]
        P("e2b25a", (hx - 3, hy - 3), (hx + 3, hy - 3), (hx + 3, hy + 3), (hx - 3, hy + 3))
        L("16121a", 3.2, *B.f((s * 51, -3), (s * 66, -5), h=4))
    L("16121a", 3.4, *B.f((-10, -1), (-4, -6, 4, -6, 10, -1), h=8))


def head_shef(st, warm="ffbf78", rim="f37259", rk=1.0, specs=True):
    B = Build(Turn(st.get("yaw", 0), st.get("nod", 0)), top=1.06, cheek=1.07, jaw=1.08, chin=5, open_=8 * st.get("open", 0))
    a = B.T.a
    P(G(-105, 30, "5c5452", "2c2628"), *B.c((-68 - a * 24, 24), (-86 - a * 20, -24, -82, -84, -38, -98), (6, -112, 60, -106, 75, -62), (86 - a * 20, -18, 68 - a * 22, 24), (40, 0), (-40, 0)))
    skin2(B, SHEF_PAL, 1.06)
    ln = SHEF_PAL["line"]
    L("40" + ln, 1.1, *B.f((-26, -44), (-8, -48, 8, -48), (26, -44)))  # одна лёгкая складка на лбу
    for s in (-1, 1):
        L("80" + ln, 1.3, *B.f((s * 17, 31), (s * 30, 42, s * 32, 58)))  # носогубка
        L("50" + ln, 1.0, *B.f((s * 44, 68 + B.j), (s * 44, 79 + B.j, s * 34, 88 + B.j)))  # щёки тяжелее
    feat(B, st, dict(SK, ex=30, ez=0.98, lid=0.45, iris=("1e2a34", "52687a", "a5b6bd"), brow="4a4040", browL="9a8e8c", browW=1.05, browUp=4.5, lip="a65c52", lipH=0.8, lidc="d79c80"), SHEF_PAL, my=57, nw=1.15)
    H = lambda *p: B.f(*p, h=2)
    # короткая стрижка: тёмные с проседью, округлая линия лба, залысины на висках
    P(G(-112, 0, "7a706a", "463c38", "241e20"), *H((-70, 8), (-82, -36, -80, -84, -42, -99), (-8, -116, 40, -112, 58, -92), (78, -78, 79, -40, 69, 8), (62, -16), (63, -48, 56, -66), (48, -84, 36, -84, 24, -80), (8, -76, -10, -76, -26, -80), (-40, -84, -52, -82, -56, -64), (-62, -44, -63, -16)))
    P("3a3234", *H((-62, -16), (-60, -50, -50, -66, -40, -78), (-20, -88, 20, -90, 46, -80), (30, -94, 0, -96, -26, -92), (-54, -86, -66, -56, -62, -16)))
    L("c8c2c0", 2.4, *H((-74, -36), (-72, -94, -26, -108, 14, -104)))
    for i in range(4):  # проседь прядями
        L("a8a09e", 1.4, *H((-64 + i * 6, -50 - i * 8), (-50 + i * 5, -88 - i * 4, -10 + i * 6, -90 - i * 5, 34 + i * 4, -94 + i * 3)))
    for s in (-1, 1):  # седые виски
        L("d0cac8", 2.2, *H((s * 66, -6), (s * 70, -30, s * 66, -50)))
    air(B, warm, rim, rk, asym(B))
    if specs:
        glasses(B)
    return B


def head_paris(st, warm="ffbf78", rim="f37259", rk=1.0):
    B = Build(Turn(st.get("yaw", 0), st.get("nod", 0)), top=0.98, cheek=0.94, jaw=0.90, chin=9, open_=8 * st.get("open", 0))
    a = B.T.a
    P(G(-105, 30, "cfc9ce", "8d8696"), *B.c((-66 - a * 24, 24), (-84 - a * 20, -24, -80, -84, -38, -98), (6, -112, 60, -106, 73, -62), (84 - a * 20, -18, 66 - a * 22, 24), (40, 0), (-40, 0)))
    skin2(B, OLD, 1.0)
    ln = OLD["line"]
    for s in (-1, 1):
        L("80" + ln, 1.3, *B.f((s * 16, 31), (s * 30, 44, s * 31, 62)))
    feat(B, st, dict(SK, ex=29, ez=0.96, lid=0.32, iris=("1c2a2e", "4e6a6c", "a2b4b2"), brow="8c8490", browL="ece6e2", browW=0.85, browUp=2, lip="a05a52", lipH=0.6, lidc="d29a80"), OLD, my=59, nw=1.08)
    # тонкие усы
    x, y = B.f((0, 47))[0]
    for s in (-1, 1):
        P("b8b0b8", *B.f((s * 2, 44), (s * 12, 41, s * 20, 43, s * 26, 49), (s * 18, 48, s * 8, 49, s * 2, 49)))
    H = lambda *p: B.f(*p, h=2)
    # седина гладко назад
    P(G(-112, 0, "fffaf2", "cfc8cd", "8b8394"), *H((-68, 8), (-80, -36, -78, -84, -40, -99), (-8, -116, 40, -112, 56, -92), (76, -78, 77, -40, 67, 8), (60, -14), (60, -50, 50, -70), (30, -84, 0, -86, -28, -82), (-50, -74, -58, -50, -61, -14)))
    L("ffffff", 2.6, *H((-72, -36), (-70, -94, -26, -108, 14, -104)))
    for i in range(4):
        L("a69fae", 1.3, *H((-60 + i * 6, -60 - i * 6), (-44 + i * 5, -92 - i * 3, -6 + i * 6, -94 - i * 4, 36 + i * 4, -96 + i * 3)))
    air(B, warm, rim, rk, asym(B))
    return B


LICA = dict(shef=head_shef, paris=head_paris)

if __name__ == "__main__" and len(sys.argv) > 2 and sys.argv[1] == "лист":
    import cv2
    import numpy as np

    EX = [("спокоен", dict()), ("говорит", dict(open=0.6, up=0.25)), ("улыбается", dict(smile=1.0, open=0.3, teeth=1.0, squint=0.4, up=0.15)),
          ("строгий", dict(angry=1.0, squint=0.35, smile=-0.5)), ("удивлён", dict(up=1.0, wide=0.8, open=0.55)), ("хитрит", dict(gx=0.75, smirk=1.0, cock=1.0, squint=0.35)),
          ("грустит", dict(sad=1.0, smile=-0.6, gy=0.4, lid=0.3)), ("моргает", dict(blink=1.0))]
    from PIL import ImageFont

    F = ImageFont.truetype(os.path.join(os.environ.get("FONTS", ""), "new", "Montserrat[wght].ttf"), 28) if os.environ.get("FONTS") else None
    if F:
        F.set_variation_by_axes([700])
    W, H = 2000, 980
    m.begin(W, H)
    m.R(m.G(0, H, "38506c", "1c2a42"), 0, 0, W, H)
    for r, n in enumerate(("shef", "paris")):
        for i, (_, e) in enumerate(EX):
            tr(125 + i * 250, 200 + r * 470, 1.08)
            LICA[n](e)
            pop()
    im = cv2.cvtColor(m.v.C.b[:, :, :3], cv2.COLOR_RGB2BGR)
    if F:
        from PIL import Image, ImageDraw

        p = Image.fromarray(im[:, :, ::-1])
        d = ImageDraw.Draw(p)
        for r in range(2):
            for i, (t, _) in enumerate(EX):
                d.text((125 + i * 250, 345 + r * 470), t, font=F, fill=(235, 235, 235), anchor="mm")
        im = np.asarray(p)[:, :, ::-1]
    cv2.imwrite(sys.argv[2], im, [1, 94])

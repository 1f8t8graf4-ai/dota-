"""Люди в 2D для «Подписи» v2 (24.12): тот же рисунок, что у Вадима из «Драйва 2» (его Андрей хвалил).

- Макс — свой, с чертами Козловского: длинное лицо, высокие скулы, сильная челюсть с ямкой,
  светлые глаза под тяжёлым веком, тёмные волосы чёлкой вверх, лёгкая щетина.
- Шеф — из d7/lica.py (Андрей: «гораздо лучше»), лицо ровное, очки.
- Тела, руки и кисти — из zavtra/drive2 (body.py, figure.py, hand.py).
- Эмоции сильнее, чем в листах до этого, и профиль для кадров «сбоку».

Лист: python lyudi2d.py лист out.jpg
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "zavtra", "drive2"))
sys.path.insert(0, os.path.join(HERE, "..", "d7"))
import heads as Hd  # noqa: E402
from heads import SK, TANNED, Build, Turn, air, feat, shadow_beard  # noqa: E402
from figure import G, L, P, m, pop, tr, glow  # noqa: E402
import lica  # noqa: E402  ровный контур лица, кожа и шеф
import body  # noqa: E402

MAXPAL = dict(TANNED, hi="ffd3a8", base="ecb590", mid="d29274", shade="a5614f", glow="ffdcab", line="7f4048")


def head_max2(st, warm="ffbf78", rim="f37259", rk=1.0):
    B = Build(Turn(st.get("yaw", 0), st.get("nod", 0)), top=0.95, cheek=0.97, jaw=0.94, chin=9, open_=8 * st.get("open", 0))
    a = B.T.a
    P(G(-105, 25, "33241f", "1a1214"), *B.c((-64 - a * 24, 16), (-84 - a * 20, -30, -78, -88, -32, -100), (8, -112, 58, -106, 72, -60), (84 - a * 20, -20, 66 - a * 22, 16), (40, 0), (-40, 0)))
    lica.skin2(B, MAXPAL, 1.0)
    for s in (-1, 1):  # впадина под скулой
        P("30" + MAXPAL["shade"], *B.f((s * 60, 14), (s * 53, 30, s * 45, 46), (s * 40, 42), (s * 50, 26, s * 55, 13)))
        L("4a" + MAXPAL["line"], 1.0, *B.f((s * 57, 12), (s * 51, 30, s * 43, 44)))
    shadow_beard(B, "3a2a2c", "34", "1e")
    feat(B, st, dict(SK, ex=29, lid=0.24, iris=("1a2a38", "6d93a8", "c7dde4"), brow="2a1c1e", browL="6a4a40", browW=1.25, browUp=-1.0, lip="a25e52", lipH=0.72, mw=0.98, lidc="dba07e"), MAXPAL, my=56, nw=0.97)
    L("78" + MAXPAL["line"], 1.3, *B.f((-3, 85 + B.j + B.chin * 0.5), (0, 90 + B.j + B.chin * 0.5, 3, 85 + B.j + B.chin * 0.5)))  # ямка
    H = lambda *p: B.f(*p, h=2)
    # волосы: короткие виски, чёлка вверх и назад
    P(G(-128, -10, "604236", "3c2925", "1e1416"), *H((-68, 0), (-79, -38, -79, -82, -50, -100), (-28, -122, 12, -130, 42, -122), (66, -112, 80, -82, 71, -36), (68, 0), (62, -24), (62, -50, 54, -64), (38, -76, 20, -72, 2, -74), (-22, -76, -42, -66, -55, -52), (-62, -34, -63, -14)))
    P("2a1c1c", *H((-52, -72), (-32, -98, 0, -114, 30, -116), (52, -112, 64, -94, 62, -74), (42, -92, 12, -96, -14, -90), (-34, -86, -52, -72)))
    L("9c7462", 2.4, *H((-60, -70), (-42, -110, 0, -128, 40, -122)))
    for i in range(5):
        L("74594a", 1.3, *H((-46 + i * 12, -78 - i * 2), (-30 + i * 12, -106 - i * 3, 0 + i * 10, -118 - i * 2, 26 + i * 8, -116 + i)))
    air(B, warm, rim, rk, lica.asym(B))
    return B


Hd.HEADS["max"] = head_max2  # тела из body.py берут голову отсюда
Hd.HEADS["boss"] = lica.head_shef

# ——— профиль: лицо вправо, свет спереди ———


def _skin_grad(pal):
    return [10, -60, -80, 40, [pal["hi"], pal["base"], pal["mid"], pal["shade"]]]


def profile(who, st, warm="ffbf78", rim="f37259"):
    pal = MAXPAL if who == "max" else lica.SHEF_PAL
    fat = who == "shef"
    j = 8 * st.get("open", 0)
    # плечи пиджака и воротник: голова сидит на теле, а не на палке
    suit = ("1d2330", "2c3446", "0f131c") if who == "max" else ("221f2c", "353044", "120f18")
    P(G(120, 330, suit[1], suit[0], suit[2]), (-60, 128), (-120, 140, -170, 170, -178, 260), (-182, 330), (120, 330), (116, 250, 96, 170, 52, 140), (36, 132), (-20, 130))
    P("e9ecef", (-34, 104), (34, 112), (52, 142), (34, 150), (8, 134), (-40, 136))  # воротник рубашки
    P(suit[0], (40, 136), (70, 148, 92, 200, 96, 260), (62, 220, 46, 180, 30, 146))  # лацкан
    L("50ffffff", 1.6, (-170, 190), (-120, 150, -66, 134))
    # шея
    P(G(60, 150, pal["mid"], pal["shade"]), (-36, 60), (24 + (8 if fat else 0), 76), (34 + (10 if fat else 0), 128), (-44, 132))
    P("70" + pal["shade"], (-36, 60), (6, 96), (30, 100), (34, 128), (-44, 132))
    if fat:  # второй подбородок
        P(pal["mid"], (8, 92 + j), (40, 100 + j, 46, 112, 30, 122), (0, 124, -10, 110, 8, 92 + j))
    head = [(-74, -18), (-78, -82, -32, -120, 18, -116), (52, -110, 62, -80, 61, -44), (62, -28, 66, -16, 63, -8),
            (61, -2, 63, 3, 67, 7), (77, 19, 87 + (3 if fat else 0), 29, 85 + (3 if fat else 0), 34), (83, 38, 73, 38, 67, 40),
            (70, 46, 70, 50, 65, 53), (63, 56 + j * 0.3, 66, 60 + j, 63, 64 + j), (59, 68 + j, 59, 72 + j, 61, 76 + j),
            (66 if not fat else 62, 90 + j, 58, 99 + j, 40, 100 + j), (18, 100 + j, -2, 94, -16, 86), (-26, 78, -32, 60, -44, 48),
            (-60, 38, -76, 18, -74, -18)]
    if fat:
        head[10] = (62, 92 + j, 50, 104 + j, 30, 106 + j)
        head[11] = (10, 106 + j, -8, 98, -18, 88)
    P(_skin_grad(pal), *head)
    m.c.save()
    m.c.clipPath(m.path(head), True)
    P("c0" + pal["shade"], (-90, -130), (-6, -130), (-20, -60, -28, 10, -10, 70), (-30, 120), (-90, 120))  # тень на затылке
    glow(60, 10, 70, warm, 70)
    P("38" + pal["shade"], (30, 30), (44, 40, 52, 56, 46, 74), (36, 60, 30, 44, 30, 30))  # щека
    m.c.restore()
    L(warm, 1.8, (62, -60), (63, -30, 66, -14, 62, -6))
    L(pal["line"], 1.4, (70, 36), (74, 37, 76, 33))  # ноздря
    # ухо
    P(pal["ear"], (-26, -10), (-8, -24, 4, -6, -2, 14), (-6, 30, -22, 34, -28, 22))
    L(pal["line"], 1.8, (-18, -6), (-6, -10, -4, 8, -12, 18))
    # глаз сбоку
    lid = 0.24 if who == "max" else 0.45
    h = 7 * (1 + 0.4 * st.get("wide", 0) - 0.45 * st.get("squint", 0))
    eye = [(36, 2), (44, -h * (1.1 - lid * 0.6), 52, -h * 0.4, 56, 1), (50, 6, 42, 6, 36, 2)]
    P("f6ead8", *eye)
    m.c.save()
    m.c.clipPath(m.path(eye), True)
    m.E("1c2834", 50 + 2 * st.get("gx", 0), 1, 4.6, 6)
    m.E("ffffff", 51, -2, 1.2, 1.2)
    m.c.restore()
    L("271e30", 2.2, (35, 1), (44, -h * (1.25 - lid * 0.6) - 1, 54, -h * 0.5, 57, 0))
    if lid > 0.3:
        P("d39a80", (36, 0), (44, -h * 1.5 - 2, 54, -h * 0.9, 58, -1), (52, -h * 0.5, 44, -h * 0.9, 36, 0))
    # бровь
    b = -16 - 6 * st.get("up", 0) + 3 * st.get("angry", 0)
    inn = b + 4 * st.get("angry", 0) - 4 * st.get("sad", 0)
    brow = "2a1c1e" if who == "max" else "4a4040"
    P(brow, (34, b + 2), (40, b - 5, 52, inn - 6, 60, inn - 2), (52, inn + 1, 42, b + 2, 34, b + 2))
    # рот
    sm = st.get("smile", 0) + 0.6 * st.get("smirk", 0)
    L("401c26", 2.2, (58, 55 + j * 0.5), (61, 56 - 2 * sm + j * 0.5, 64, 55 + j * 0.5))
    if j > 2:
        P("401c26", (60, 54), (66, 54 + j * 0.4, 64, 58 + j, 59, 58 + j * 0.8))
    if who == "max":
        m.c.save()
        m.c.clipPath(m.path(head), True)
        m.c.drawPath(m.path([(-30, 70), (10, 96), (40, 102), (62, 90), (64, 60), (40, 70), (10, 74)]), Hd.paint("30" + "3a2a2c", 6))
        m.c.restore()
        P(G(-128, 10, "604236", "3c2925", "1e1416"), (-82, -18), (-90, -86, -40, -128, 16, -126), (50, -124, 66, -104, 58, -82), (44, -92, 30, -86, 18, -84),
          (-2, -82, -18, -64, -24, -40), (-30, -20, -40, -10, -52, -6), (-70, 6, -82, 0, -82, -18))
        L("9c7462", 2.2, (-60, -102), (-20, -128, 30, -128, 58, -96))
        for i in range(4):
            L("74594a", 1.2, (-60 + i * 6, -86 + i * 10), (-30 + i * 8, -112 + i * 6, 14 + i * 6, -116 + i * 8, 46 - i * 2, -98 + i * 6))
    else:
        # шеф: седые волосы назад, как в анфас (lica.head_shef), очки
        P(G(-128, 10, "8a817c", "5c5452", "2c2628"), (-84, -18), (-92, -82, -44, -126, 10, -124), (44, -122, 60, -104, 52, -88), (40, -96, 26, -94, 12, -94),
          (-8, -92, -20, -74, -26, -48), (-32, -22, -42, -10, -54, -6), (-72, 6, -84, 0, -84, -18))
        L("cfc9c6", 2.2, (-62, -104), (-22, -128, 26, -128, 52, -98))
        for i in range(4):
            L("a49c98", 1.2, (-62 + i * 6, -88 + i * 10), (-32 + i * 8, -114 + i * 6, 12 + i * 6, -118 + i * 8, 44 - i * 2, -100 + i * 6))
        L("16121a", 3.2, (34, -4), (60, -6))
        P("2266aacc", (36, -8), (56, -10), (58, 6), (38, 8))
        L("16121a", 3.4, (36, -8), (56, -10), (58, 6), (38, 8), (36, -8))
        L("16121a", 2.8, (36, -2), (-14, -4))
    return head


# ——— эмоции: сильнее, чем в старых листах ———
EMO = dict(
    спокоен=dict(),
    ухмылка=dict(smirk=1.0, cock=0.7, gx=0.35, squint=0.25),
    злится=dict(angry=1.0, squint=0.45, smile=-0.6),
    шок=dict(up=1.2, wide=1.0, open=0.75),
    грусть=dict(sad=1.2, smile=-0.8, gy=0.5, lid=0.35),
    смеётся=dict(smile=1.0, open=0.55, teeth=1.0, squint=0.55, up=0.2),
)

if __name__ == "__main__" and len(sys.argv) > 2 and sys.argv[1] == "лист":
    import cv2
    import numpy as np
    from PIL import Image, ImageDraw, ImageFont

    F = ImageFont.truetype(os.path.join(HERE, "fonts", "Manrope-SemiBold.ttf"), 26)
    W, H = 2600, 1900
    m.begin(W, H)
    m.R(m.G(0, H, "3a4c63", "1a2433"), 0, 0, W, H)
    labels = []
    for r, who in enumerate(("max", "shef")):
        y0 = 80 + r * 930
        # по пояс: знакомство
        m.c.save()
        m.c.clipRect(m.skia.Rect.MakeXYWH(20, y0 - 60, 760, 860))
        tr(400, y0 + 170, 0.95)
        if who == "max":
            body.sit_max(0, dict(yaw=0.26, smirk=0.8, cock=0.4, gx=0.25), "ffb46a", "ff8a5a")
        else:
            body.sit_boss(0, dict(yaw=-0.14, angry=0.5, gx=0.15, gy=-0.1), "ffb46a", "ff8a5a")
        pop()
        m.c.restore()
        labels.append((400, y0 - 40, ("Макс" if who == "max" else "Шеф") + " · знакомство, по пояс"))
        for i, (name, e) in enumerate(EMO.items()):
            x = 930 + (i % 3) * 330
            y = y0 + 150 + (i // 3) * 380
            tr(x, y, 1.05)
            (head_max2 if who == "max" else lica.head_shef)(dict(e, yaw=0.18 if i % 2 else -0.12))
            pop()
            labels.append((x, y + 150, name))
        tr(2280, y0 + 330, 1.6)
        profile(who, dict(smirk=0.6) if who == "max" else dict(angry=0.4))
        pop()
        labels.append((2280, y0 - 40, "профиль"))
    im = cv2.cvtColor(m.v.C.b[:, :, :3], cv2.COLOR_RGB2BGR)
    p = Image.fromarray(im[:, :, ::-1])
    d = ImageDraw.Draw(p)
    for x, y, t in labels:
        d.text((x, y), t, font=F, fill=(235, 235, 235), anchor="mm")
    cv2.imwrite(sys.argv[2], np.asarray(p)[:, :, ::-1], [1, 92])

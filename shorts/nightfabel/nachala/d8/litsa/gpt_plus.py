"""Головы ChatGPT (drive2/heads.py) как есть + две правки по Андрею (25.12):
1) при повороте низ лица и купол едут вместе с чертами — у Миши во 2 и 3 варианте было «кривое лицо»;
2) Юля — новая голова тем же приёмом: женский череп, большие глаза, тонкие брови, полные губы, волосы до плеч.
Файлы ChatGPT не меняются: Build подменяется только на время рисования.
Запуск: python gpt_plus.py <выход.jpg> [heads|yulia]
"""

import sys
from contextlib import contextmanager
from math import asin, sin
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import litsa as LI  # noqa: E402  (тянет drive2 в sys.path)
import cv2  # noqa: E402
from figure import G, L, P, R, S, X, glow, m, mix, paint, pop, tr  # noqa: E402
import heads as H0  # noqa: E402
from heads import Build, Turn, SK, BLOND  # noqa: E402


class Turned(Build):
    """Build ChatGPT, но контур, купол и тени при повороте едут вместе с чертами (как у настоящей головы)."""

    Rc = 84.0

    def c(self, *pts):
        o = []
        a = self.T.a
        for q in pts:
            z = []
            for i in range(0, len(q), 2):
                x, y = q[i], q[i + 1]
                x1 = x * self.w(y)
                if a:
                    kk = 0.80 * S(y, -50, 70) + 0.18
                    xc = self.Rc * sin(asin(max(-0.995, min(0.995, x1 / self.Rc))) + a)
                    x1 = mix(x1, xc, kk) + a * 9 * (1 - kk)
                z += [x1, y + self.chin * S(y, 55, 95)]
            o.append(tuple(z))
        return o


@contextmanager
def turned():
    old = H0.Build
    H0.Build = Turned
    try:
        yield
    finally:
        H0.Build = old


def head(n, st, warm="ffbf78", rim="f37259", rk=1.0):
    if n == "yulia":
        return head_yulia(st, warm, rim, rk)
    with turned():
        H0.HEADS[n](st, warm, rim, rk)


# ---------------- Юля ----------------

YP = dict(BLOND, hi="ffe3c8", base="f7cfb0", mid="e8b49a", shade="d09484", glow="ffecd2", ear="c88a78", line="93505c", nose="e6ae9c", hi2="fff3e2")


def cont_y(j):
    return [(-66, -44), (-60, -90, 58, -96, 66, -45), (66, 4), (66, 30, 60, 52 + j), (46, 76 + j, 24, 89 + j, 1, 90 + j), (-22, 89 + j, -46, 76 + j, -60, 52 + j), (-66, 30, -66, 4)]


def eye_f(T, s, st):
    """Женский глаз в той же манере: миндаль с приподнятым внешним углом, ресницы, складка века, тонкая бровь."""
    cx, cy = T.one(s * 29, 0)
    near = 1 - 0.32 * max(0, s * T.a / 0.6)
    ez = 1.17
    side_x = s * near * ez * 0.9
    tr(cx, cy, side_x, 0, ez)
    h = 6.3 * (1 + 0.35 * st.get("wide", 0) - 0.40 * st.get("squint", 0)) * (1 - st.get("blink", 0))
    tl = 1.6
    P("30" + "7a4034", (-21, -9), (-12, -19, 16, -22, 23, -6), (18, 2), (-17, 3))
    top = lambda x: -1.34 * h * (1 - ((x - 1) / 17.5) ** 2) - tl * max(0, x) / 18 * 0.5
    shape = [(-16, 1.5), (-9, -1.32 * h, 8, -1.40 * h - tl * 0.5, 18, -tl), (11, 0.82 * h - tl * 0.3, -6, 0.86 * h, -16, 1.5)]
    if h > 0.6:
        P(G(-9, 9, "cbbcb8", "fff8ee", "f2dfd2"), *shape)
        m.c.save()
        m.c.clipPath(m.path(shape), True)
        sx = 1 if side_x > 0 else -1
        tr(st.get("gx", 0) * 6.0 / near * s * s * sx, -0.4 + st.get("gy", 0) * 4)
        m.E("1c0f0d", 0, 0, 7.9, 8.5)
        m.E(G(-7, 7, "3a1c12", "7d4a2a", "c48e5c"), 0, 0, 6.9, 7.5)
        m.E("140b0b", 0, 0, 4.1, 4.7)
        m.E("ffffff", -2.8 * sx, -3.3, 1.65, 1.65)
        m.E("b0ffffff", 2.3 * sx, 2.5, 0.8, 0.8)
        pop()
        m.c.restore()
    if h > 0.6:
        P("1f1317", (-16.6, 1.5), (-9, -1.32 * h - 1.3, 8, -1.40 * h - tl * 0.5 - 2.1, 19, -tl - 1.1), (22.5, -tl - 3.2), (19.2, -tl + 0.5), (8, -1.40 * h - tl * 0.5 + 0.3, -9, -1.32 * h + 0.6, -16.6, 1.5))
        P0, P1, P2, P3 = (-16.6, 1.5), (-9, -1.32 * h - 1.3), (8, -1.40 * h - tl * 0.5 - 2.1), (19, -tl - 1.1)
        bez = lambda t: tuple((1 - t) ** 3 * P0[i] + 3 * (1 - t) ** 2 * t * P1[i] + 3 * (1 - t) * t * t * P2[i] + t ** 3 * P3[i] for i in (0, 1))
        for k, t in enumerate((0.58, 0.7, 0.81, 0.91)):
            x0, y0 = bez(t)
            L("1f1317", 1.0, (x0, y0 + 0.4), (x0 + 1.6 + k * 0.9, y0 - 2.6 + k * 0.35, x0 + 2.6 + k * 1.3, y0 - 3.6 + k * 0.5))
        L("4a" + YP["line"], 1.1, (-13, -1.32 * h - 4.8), (-4, -1.32 * h - 7.8, 9, -1.40 * h - 7.6, 18, -1.40 * h - 3.8))
        L("22" + YP["line"], 0.9, (-12, 0.86 * h + 0.9), (0, 0.98 * h + 1.3, 12, 0.84 * h + 0.7))
    else:
        L("1f1317", 1.8, (-16, 1.5), (0, 3.2, 18, -tl))
    # бровь: тонкая, мягкая дуга, кончик тоньше
    b = -15.5 - 6.5 * st.get("up", 0) - (5 * st.get("cock", 0) if s > 0 else 0) + 2.4 * st.get("angry", 0)
    inn = b + 0.6 - 4.5 * st.get("sad", 0) + 5 * st.get("angry", 0)
    tail = b + 2.8 + 3 * st.get("sad", 0) - 4 * st.get("angry", 0)
    ix = -20 - 2 * st.get("angry", 0)
    pk = b - 4.6
    P("5c3c32", (ix, inn + 1.3), (ix + 0.6, inn - 2.6), (-4, pk + 0.2, 4, pk - 1.0, 9, pk - 0.9), (17, pk - 0.4, 22, tail - 1.2, 25, tail), (19, tail - 0.2, 14, pk + 1.6, 8, pk + 1.7), (0, pk + 2.2, -9, inn + 1.9, ix, inn + 1.3))
    L("70a27460", 0.9, (ix + 2, inn - 1.8), (-3, pk - 0.4, 6, pk - 1.2, 14, pk - 0.6))
    pop()


def head_yulia(st, warm="ffbf78", rim="f37259", rk=1.0):
    st = dict(dict(up=0.2, smile=0.3, wide=0.2), **st)
    tr(0, 2, 0.96)
    B = Turned(Turn(st.get("yaw", 0), st.get("nod", 0)), open_=7 * st.get("open", 0))
    a, pal, j = B.T.a, YP, B.j
    C = cont_y(j)
    Hb = lambda *p: B.f(*p, h=-6) if False else B.c(*p)
    Hf = lambda *p: B.f(*p, h=3)
    # волосы сзади (за головой и шеей)
    P(G(-126, 160, "4c3029", "2e1c1b", "160d10"), *Hb((-80, -58), (-98, -136, 96, -136, 80, -58), (92, 0, 94, 90, 96, 150), (40, 160), (-40, 160), (-96, 150), (-94, 90, -92, 0, -80, -58)))
    # шея
    x0 = a * 14
    P(G(56, 160, pal["mid"], pal["shade"], "00" + pal["shade"]), (x0 - 23, 56), (x0 + 23, 56), (x0 + 25, 160), (x0 - 25, 160))
    m.c.save(); m.c.clipPath(m.path([(x0 - 25, 56), (x0 + 25, 56), (x0 + 27, 160), (x0 - 27, 160)]), True)
    m.c.drawPath(m.path([(x0 - 30, 70), (x0 + 30, 70), (x0 + 30, 104), (x0 - 30, 98)]), paint("a0" + pal["shade"], 6))
    m.c.restore()
    # кожа: приём ChatGPT по своему контуру, без складок на щеках
    LI.skin2(B, pal, C, cy=90, ears=0, cheeks=0.0, chinl=False, sa="c8")
    L("2c" + pal["line"], 1.0, *B.f((-6, 76 + j), (1, 78 + j, 8, 75 + j)))
    for s in (-1, 1):
        glow(*B.f((s * 37, 34))[0], 22, "f08a80", 30)
    for s in (-1, 1):
        tr(B.T.a * 9, 0)
        eye_f(B.T, s, st)
        pop()
    LI.nose3(B, pal, 0.72, 0.8, 0.8, 1.05)
    tr(B.T.a * 9, 0)
    LI.mouth2(B.T, 51 + j * 0.2, st, dict(SK, mw=1.04, lipH=1.6, lipU=1.55, lip="d67a80", lipT="b35a68", lipL="90fde8de", crease="c08078", lineC="8a3440", lineW=1.45, cornerA="20", ulA="38"))
    pop()
    # пробор посередине, пряди обрамляют лицо и закрывают уши
    for s in (-1, 1):
        lit = s < 0
        P(G(-112, 150, "6a4636" if lit else "4e3229", "36221e" if lit else "2a1a18", "180e11"),
          *Hf((s * 3, -114), (s * 46, -126, s * 82, -108, s * 88, -62), (s * 96, -16, s * 92, 50, s * 96, 118), (s * 96, 142, s * 86, 156, s * 72, 158), (s * 72, 142, s * 66, 120, s * 63, 96),
              (s * 61, 60, s * 60, 24, s * 60, 0), (s * 59, -30, s * 48, -58, s * 26, -74), (s * 14, -82, s * 6, -92, s * 3, -114)))
        for k in range(4):
            L(("90b07c62" if lit else "50805040"), 1.2, *Hf((s * (8 + k * 6), -106 + k * 3), (s * (48 + k * 6), -108 + k * 5, s * (80 + k * 2), -60 + k * 6, s * (84 + k * 2), 30 + k * 24)))
    P("48d6a07c", *Hf((-8, -110), (-42, -122, -74, -104, -84, -66), (-74, -80, -42, -106, -8, -106)))
    L("ffd8a684", 1.9, *Hf((-6, -110), (-40, -120, -70, -102, -82, -64)))
    L("70d8a684", 1.3, *Hf((-14, -104), (-44, -110, -66, -90, -74, -40)))
    out = [(-66, -44), (-60, -102, 58, -106, 66, -45)] + C[2:]
    m.c.save()
    m.c.clipPath(m.path(B.c(*out)), True)
    R(X(-73, 72, "40ffde83", "00ff9a54", "12215d90", "40233868", "70352042"), -100, -140, 100, 140)
    glow(-61, -19, 93, warm, int(50 * rk))
    glow(71, 28, 69, rim, int(70 * rk))
    m.c.restore()
    pop()


if __name__ == "__main__":
    out, mode = sys.argv[1], (sys.argv[2] if len(sys.argv) > 2 else "heads")
    ex = [dict(), dict(yaw=0.42, smirk=0.8, cock=0.5, gx=0.4), dict(yaw=-0.42, angry=0.8, squint=0.3, gx=-0.3, smile=0.0), dict(yaw=0.2, open=0.7, sad=0.8, wide=0.5, up=0.4)]
    if mode == "big":
        W, Hh = 1800, 640
        m.begin(W, Hh)
        m.R(m.G(0, Hh, "38506c", "1c2a42"), 0, 0, W, Hh)
        for i, e in enumerate(ex):
            tr(225 + i * 450, 300, 2.35)
            head("yulia", e)
            pop()
        cv2.imwrite(out, cv2.cvtColor(m.v.C.b[:, :, :3], cv2.COLOR_RGB2BGR), [1, 94])
        sys.exit()
    rows = ("vadim", "max", "boss", "misha", "yulia") if mode == "heads" else ("yulia",)
    W, Hh = 1600, 400 * len(rows) + 30
    m.begin(W, Hh)
    m.R(m.G(0, Hh, "38506c", "1c2a42"), 0, 0, W, Hh)
    for r, n in enumerate(rows):
        for i, e in enumerate(ex):
            tr(200 + i * 400, 215 + r * 400, 1.55)
            head(n, dict(e, yaw=0 if n == "vadim" else e.get("yaw", 0)))
            pop()
    buf = m.v.C.b[:, :, :3].copy()
    h0, w0 = buf.shape[:2]
    bl = m.blur(cv2.subtract(cv2.resize(buf, (w0 // 4, h0 // 4)), (164, 156, 145)), 5.4)
    buf = cv2.addWeighted(buf, 1, cv2.resize(bl, (w0, h0)), 0.32, 0)
    import numpy as np
    nz = np.empty((h0, w0), np.int16)
    cv2.setRNGSeed(7)
    cv2.randn(nz, 0, 2.1)
    buf = cv2.add(buf, cv2.merge([nz] * 3), dtype=cv2.CV_8U)
    cv2.imwrite(out, cv2.cvtColor(buf, cv2.COLOR_RGB2BGR), [1, 94])

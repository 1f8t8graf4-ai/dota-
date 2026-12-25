"""Шеф всеми способами со скелетом (Андрей, 25.12: «пробуй все варианты, с учётом что должны двигаться — скелет»).

Одно действие на 4 с: смотрит в камеру → говорит → поднимает ладонь → поворачивает голову.
Тело и руки — скелет ChatGPT (figure.arm: плечо, локоть, кисть считаются в объёме), кабинет, стол и отделка — его.
Голова:
  v0 — ChatGPT как есть (с поправкой поворота);
  v1 — изгиб картинки: шеф нарисован анфас слоями, при повороте слои гнутся на цилиндре, нос и уши со своим сдвигом;
  v2 — два рисунка: анфас и полуоборот (контур, уши, нос заданы для каждого), между ними перетекание;
  v3 — спрайты с листа Gemini: анфас, полуоборот, «говорит», с изгибом и светом сцены.
Файлы ChatGPT не меняются. Запуск: python shef_vars.py <папка> v0|v1|v2|v3 [кадры]
"""

import os
import sys
from math import asin, sin
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import litsa as LI  # noqa: E402
import gpt_plus as GP  # noqa: E402
import cv2  # noqa: E402
import numpy as np  # noqa: E402
import skia  # noqa: E402
from figure import CLOTH, G, L, Lens, P, R, S, X, arm, glow, m, mix, paint, pop, tr, v  # noqa: E402
import heads as H0  # noqa: E402
from heads import Turn, SK  # noqa: E402
import body  # noqa: E402
import clip  # noqa: E402

N = 120
WARM, RIM = "ffbf78", "ff9a62"


# ---------------- действие и скелет ----------------

def act(i):
    t = i / 30
    tk = m.v.pulse(i, 30, 34, 74, 78)
    st = dict(yaw=-0.36 * S(t, 2.55, 3.25), open=0.55 * max(0, sin(i * 0.62)) * tk,
              angry=0.12 + 0.55 * S(t, 1.0, 1.7) - 0.3 * S(t, 3.0, 3.6), squint=0.15 * S(t, 1.0, 1.7),
              gx=mix(0.0, -0.5, S(t, 2.35, 2.9)), blink=max(m.beat(i, 22, 1.1), m.beat(i, 100, 1.1)),
              roll=mix(1.0, -2.5, S(t, 2.55, 3.25)))
    g = S(t, 1.45, 2.1) * (1 - S(t, 3.2, 3.85))
    return st, g


def unit(a):
    a = np.array(a, float)
    return tuple(a / (np.linalg.norm(a) + 1e-9))


def lerp3(p, q, g):
    return [mix(x, y, g) for x, y in zip(p, q)]


def sit_boss_g(t, st, head, g, only_hands=False):
    """Поза ChatGPT «шеф за столом», правая рука поднимается открытой ладонью (скелет: плечо → локоть → кисть)."""
    cl, sk = CLOTH["coal"], body.RUDDY
    b = sin(t * 1.3)
    ln, sh = Lens(2100, 250), body.shoulders("boss", -0.12, b)
    if not only_hands:
        body.torso("boss", -0.12, 560, b, rim=RIM, warm=WARM, square=False)
    W = v(*lerp3((34, 470, 250), (182, 226, 330), g))
    fin = unit(lerp3((-0.86, -0.12, 0.45), (0.10, -0.97, 0.2), g))
    pal = unit(lerp3((-0.1, 0.55, -0.9), (0.06, 0.08, 1.0), g))
    pole = v(*lerp3((1.0, 0.45, -0.1), (1.0, 1.1, -0.5), g))
    arm(-1, sh[-1], v(-44, 462, 262), ln, cl, "table", (0.90, 0.08, 0.36), (0.15, 0.9, -0.42), v(-1.0, 0.45, -0.1), sk, rim="50" + RIM, wide=1.12, hand_size=1.1, watch=False)
    if not only_hands:
        tr(-4, 8 - 2 * b, 1.04, st.get("roll", 2))
        head(st)
        pop()
    arm(1, sh[1], W, ln, cl, "open" if g > 0.45 else "loose", fin, pal, pole, sk, rim="b0" + RIM, wide=1.12, hand_size=1.1)


_BG = {}


def scene(i, head):
    t = i / 30
    st, g = act(i)
    z = 1.0 + 0.06 * S(i / N)
    if "bg" not in _BG:
        _BG["bg"] = clip.office("boss")
    m.begin(1080, 1920)
    tr(540, 800, 1 + 0.03 * S(i / N))
    m.image(_BG["bg"], -560, -830, 1120, 1991)
    pop()
    tr(545, 700, 1.72 * z)
    sit_boss_g(t, st, head, g)
    pop()
    clip.table("boss", i)
    m.c.save()
    m.c.clipRect(skia.Rect.MakeLTRB(0, 1392, 1080, 1920))
    tr(545, 700, 1.72 * z)
    sit_boss_g(t, dict(st), head, g, only_hands=True)
    pop()
    m.c.restore()
    return clip.finish(i, 0.30)


# ---------------- новый шеф: части рисунка ----------------

PAL = dict(H0.OLD, hi="fcc8a2", base="e8b094", mid="cf8b78", shade="a4625f", glow="ffd8b2", ear="b06c62", nose="c27a6a", hi2="ffd9b8")
FACE = [(-73, -44), (-67, -90, 59, -97, 71, -47), (74, 8), (78, 44, 73, 76), (62, 96, 38, 104, 8, 105), (-22, 104), (-48, 101, -71, 88, -75, 74), (-77, 40, -74, 8)]
FACE_Q = [(-66, -44), (-60, -90, 60, -98, 72, -47), (75, 8), (78, 44, 72, 78), (56, 98, 20, 106, -12, 106), (-28, 105), (-46, 100, -62, 84, -66, 66), (-69, 36, -67, 6)]
DOME = [(-75, 6), (-84, -50, -70, -98, -2, -101), (64, -100, 82, -50, 75, 6), (70, 34), (-70, 34)]


class Mp:
    """Куда ставить точки: a — поворот; key — контур полуоборота для v2 (None — цилиндр)."""

    def __init__(self, a=0.0, two=False):
        self.a, self.two = a, two

    def cyl(self, pts, Rr=80.0, k=1.0, shift=6.0):
        if not self.a:
            return list(pts)
        o = []
        for q in pts:
            z = []
            for i in range(0, len(q), 2):
                ang = max(-1.52, min(1.52, asin(max(-0.995, min(0.995, q[i] / Rr))) + self.a * k))
                z += [Rr * sin(ang) + self.a * shift, q[i + 1]]
            o.append(tuple(z))
        return o

    def face(self):
        if not self.two or not self.a:
            return self.cyl(FACE, 80)
        t = min(1.0, abs(self.a) / 0.36)
        sg = -1 if self.a < 0 else 1
        Q = [tuple(-c if k % 2 == 0 else c for k, c in enumerate(q)) for q in FACE_Q] if sg > 0 else FACE_Q
        return [tuple(mix(p, q, t) for p, q in zip(a, b)) for a, b in zip(FACE, Q)]


def d_back(M, st):
    """Седина сзади и по бокам (подкова) и голый купол — неподвижная часть головы."""
    sh = M.a * 4
    for s in (-1, 1):
        lit = s < 0
        P(G(-70, 36, "c9c2c8" if lit else "8e8794", "8b8494" if lit else "5c5664"), *[(x + sh, y) for x, y in ((s * 72, -56), (s * 86, -36), (s * 88, -6), (s * 84, 24), (s * 76, 36), (s * 68, 24), (s * 70, -20), (s * 66, -44))])
    D = [tuple(c + (sh if k % 2 == 0 else 0) for k, c in enumerate(q)) for q in DOME]
    P([-60, -100, 60, 10, [PAL["glow"], PAL["base"], PAL["mid"]]], *D)
    m.c.save()
    m.c.clipPath(m.path(D), True)
    o = -M.a * 30
    m.c.drawPath(m.path([(44 + o + sh, -60), (50 + o + sh, -84, 32 + o + sh, -98, 8 + sh, -110), (112, -116), (112, 40), (54 + o + sh, 40)]), paint("d0" + PAL["shade"], 5))
    m.c.drawPath(m.path([(-58 + sh, -48), (-54 + sh, -86, -28 + sh, -98, 6 + sh, -98), (-22 + sh, -90, -42 + sh, -76, -46 + sh, -46)]), paint("b0fff4e4", 5))
    m.c.restore()


def d_ears(M, st):
    for s in (-1, 1):
        x0 = s * 76
        (x1, _), = M.cyl([(x0, 12)], 80)
        vis = 1 - max(0, (s * M.a) / 0.3) if M.a else 1
        if M.a and s * M.a > 0 and abs(x1) > 77:
            continue
        H0.one_ear(x1, 13, s * (1 - max(0, s * M.a) * 1.6) if M.a else s, PAL, 1.12)


def d_dchin(M, st, j):
    pts = M.cyl([(-48, 90 + j), (-30, 120 + j, 30, 121 + j, 50, 90 + j)], 80)
    P(G(90, 124, PAL["mid"], PAL["shade"]), *pts)


def d_face(M, st, j):
    C = [tuple(c + (j if (k % 2 == 1 and c > 60) else 0) for k, c in enumerate(q)) for q in M.face()]
    P([-61, -25, 64, 28, [PAL["hi"], PAL["base"], PAL["mid"]]], *C)
    o = -M.a * 34
    m.c.save()
    m.c.clipPath(m.path(C), True)
    P("ff" + PAL["shade"], *M.cyl([(43 + o, -66), (90, -70), (90, 15), (90, 56, 80, 92 + j), (40, 126 + j, 10, 118 + j), (-12, 113 + j), (-32, 104 + j, -49, 84 + j), (0, 99 + j, 27 + o * 0.3, 90 + j), (50 + o * 0.7, 58, 41 + o, 37), (51 + o, 19), (53 + o, -29)], 80))
    P(PAL["glow"], *M.cyl([(-67, -38), (-34, -66), (16, -73), (-38, -31, -65, -18)], 80))
    glow(*M.cyl([(0, 26)], 96)[0], 20, "e2725e", 42)
    for s in (-1, 1):
        glow(*M.cyl([(s * 40, 30)], 80)[0], 22, "e07060", 30)
    ln = PAL["line"]
    for i, yy in enumerate((-38, -48)):
        L("50" + ln, 1.2, *M.cyl([(-32 + i * 4, yy), (-10, yy - 5, 4, yy), (18, yy + 3, 34 - i * 4, yy - 1)], 80))
    for s in (-1, 1):
        L("a8" + ln, 1.6, *M.cyl([(s * 18, 31), (s * 36, 44, s * 38, 64)], 84))
        L("78" + ln, 1.3, *M.cyl([(s * 32, 70 + j), (s * 40, 80 + j, s * 45, 92 + j)], 80))
        if st.get("angry", 0) > 0.2:
            L("90" + ln, 1.3, *M.cyl([(s * 5, -13), (s * 7, -20, s * 5, -26)], 78))
    # воздух сцены, как у Вадима: тёплый край слева, красный отсвет справа
    R(X(-73, 72, "4fffde83", "00ff9a54", "17215d90", "5a233868", "92352042"), -110, -140, 110, 140)
    glow(-61, -19, 93, WARM, 60)
    glow(71, 28, 69, RIM, 100)
    m.c.restore()
    L("90" + PAL["line"], 1.3, *M.cyl([(-30, 106 + j), (0, 113 + j, 30, 106 + j)], 80))


def d_eyes(M, st):
    T = Turn(M.a)
    spec = dict(SK, ex=30, ez=0.93, lid=0.56, bags=1, iris=("22303a", "5c7482", "a9b8bb"), brow="6a6068", browL="e8e2de", browW=1.3, browUp=3.0, lidc="d29a80")
    for s in (-1, 1):
        tr(M.a * 6, 0)
        H0.eye(T, s, st, spec)
        pop()


def d_nose(M, st):
    w, ln, tip = 1.24, 1.06, 1.2
    f = lambda x, y: M.cyl([(x * w, -8 + (y + 8) * ln)], 96 if y > 10 else 86)[0]
    s = 1
    top, mid_, tipR, bot, tipL = f(3, -8), f(4, 16), f(13 * tip, 28), f(0, 34), f(-12 * tip, 29)
    P(PAL["nose"], top, (*mid_, *tipR), bot, tipL, f(2, 26))
    L(PAL["line"], 1.65, f(-11 * tip, 29), (*f(-6 * tip, 28), *f(-1, 32)), (*f(8 * tip, 29), *f(11 * tip, 29)))
    L(PAL["hi2"], 3, f(-2, 7), f(-6, 22))
    if M.two and M.a:  # на полуобороте видна линия спинки носа на фоне дальней щеки
        t = min(1.0, abs(M.a) / 0.36)
        sg = -1 if M.a < 0 else 1
        L("%02x" % int(170 * t) + PAL["line"], 1.4, f(sg * 4, -6), f(sg * 8, 14), f(sg * 15 * tip, 27))


def d_mouth(M, st, j):
    T = Turn(M.a)
    x, y = M.cyl([(0, 61 + j * 0.2)], 86)[0]
    tr(x - T.one(0, 0)[0], 0)
    LI.mouth2(T, 61 + j * 0.2, st, dict(SK, mw=1.1, lipH=0.7, lipU=0.85, down=0.2, lip="a55d54", lipL="d89078"))
    pop()


def d_tufts(M, st):
    for s in (-1, 1):
        lit = s < 0
        pts = M.cyl([(s * 72, -50), (s * 80, -40), (s * 82, -22), (s * 80, -6), (s * 76, 4), (s * 72, -8), (s * 71, -26), (s * 68, -42)], 83)
        if M.a and s * M.a > 0.2:
            continue
        P(G(-52, 6, "dcd5d4" if lit else "8a838c", "a29ba3" if lit else "625c68"), *pts)
        for k in range(3):
            L(("a0f6f2f0" if lit else "60c0bac4"), 1.0, *M.cyl([(s * (68 + k * 3), -44 + k * 3), (s * (76 + k * 1.5), -28 + k * 4, s * (77 + k), -10 + k * 4)], 83))


def head_vec(st, two):
    """v2 (и проверка v1 без изгиба): всё рисуется сразу в повороте."""
    M = Mp(st.get("yaw", 0), two)
    j = 8 * st.get("open", 0)
    d_back(M, st)
    d_ears(M, st)
    d_dchin(M, st, j)
    d_face(M, st, j)
    d_eyes(M, st)
    d_mouth(M, st, j)
    d_nose(M, st)
    d_tufts(M, st)


# ---------------- v1: слои анфас → изгиб на цилиндре ----------------

SC, CX, CY, LW, LH = 4.0, 512, 600, 1024, 1100


def lay(fn):
    return clip.layer(LW, LH, lambda: (tr(CX, CY, SC), fn(), pop()))


def bend(img, a, Rr, shift=6.0):
    if abs(a) < 1e-4:
        return img
    xo = (np.arange(LW) - CX) / SC - a * shift
    ang = np.arcsin(np.clip(xo / Rr, -0.999, 0.999)) - a
    ok = (np.abs(xo) < Rr * 0.999) & (np.abs(ang) < 1.52)
    mx = (CX + Rr * np.sin(ang) * SC).astype(np.float32)
    mx[~ok] = -20
    return cv2.remap(img, np.repeat(mx[None, :], LH, 0), np.repeat(np.arange(LH, dtype=np.float32)[:, None], LW, 1), cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT, borderValue=(0, 0, 0, 0))


def over(dst, src):
    a = src[:, :, 3:4].astype(np.float32) / 255
    return (src.astype(np.float32) + dst.astype(np.float32) * (1 - a)).clip(0, 255).astype(np.uint8)


def draw_img(a):
    img = skia.Image.fromarray(np.ascontiguousarray(a), colorType=skia.kRGBA_8888_ColorType, alphaType=skia.kPremul_AlphaType)
    m.c.drawImageRect(img, skia.Rect.MakeXYWH(-CX / SC, -CY / SC, LW / SC, LH / SC), skia.SamplingOptions(skia.FilterMode.kLinear))


def head_bend(st):
    a = st.get("yaw", 0)
    j = 8 * st.get("open", 0)
    M0 = Mp(0.0)
    f = dict(st, yaw=0.0)
    out = lay(lambda: d_back(Mp(a), f))  # неподвижная часть: купол и седина сзади
    face = lay(lambda: (d_dchin(M0, f, j), d_face(M0, f, j)))
    yy = (np.arange(LH) - CY) / SC
    fade = np.clip((yy + 96) / 30, 0, 1)[:, None, None]  # верх лица растворяется в куполе — без шва
    face = (face.astype(np.float32) * fade).astype(np.uint8)
    for img, Rr in ((lay(lambda: d_ears(M0, f)), 80), (face, 80), (lay(lambda: d_eyes(M0, f)), 77), (lay(lambda: d_mouth(M0, f, j)), 86), (lay(lambda: d_nose(M0, f)), 96), (lay(lambda: d_tufts(M0, f)), 83)):
        out = over(out, bend(img, a, Rr))
    draw_img(out)


# ---------------- v3: спрайты с листа Gemini ----------------

SPR = {}


def sprites():
    if SPR:
        return SPR
    base = Path(os.environ.get("MX", "/tmp/claude-0/s/824740004939/scratchpad/mx")) / "shef"
    import json
    E = json.load(open(base / "eyes.json"))
    mx, my = (E["L"][0] + E["R"][0]) / 2, (E["L"][1] + E["R"][1]) / 2
    k = 60.0 / (E["R"][0] - E["L"][0])  # пикселей листа → единицы головы
    for name in ("al_calm", "al_talk", "q34"):
        I = cv2.cvtColor(cv2.imread(str(base / f"{name}.png")), cv2.COLOR_BGR2RGB)
        d = np.linalg.norm(I.astype(np.float32) - [22, 29, 40], axis=2)
        fg = (d > 34).astype(np.uint8)
        n, lab, stt, _ = cv2.connectedComponentsWithStats(fg)
        big = 1 + int(np.argmax(stt[1:, 4]))
        fg = (lab == big).astype(np.uint8)
        fg = cv2.morphologyEx(fg, cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8))
        h0, w0 = fg.shape
        ey = my if name != "q34" else 558  # глаза полуоборота на листе (по линейке)
        ys = (np.arange(h0) - ey) * k
        al = cv2.GaussianBlur(fg.astype(np.float32), (0, 0), 1.6)
        al *= np.clip((104 - ys) / 14, 0, 1)[:, None]  # пиджак и воротник — свои, от скелета ChatGPT
        A = np.dstack([I.astype(np.float32) * al[..., None], al * 255]).astype(np.uint8)
        k2 = k * 1.16  # голова под тело ChatGPT
        SPR[name] = (A, mx, my, k2) if name != "q34" else (A, 530, 558, k2)
    # полуоборот: глаза ищем по самой картинке — ставим по уровню глаз анфаса
    return SPR


def head_sprite(st):
    S_ = sprites()
    a = st.get("yaw", 0)
    talk = st.get("open", 0) > 0.18
    A, mx, my, k = S_["al_talk" if talk else "al_calm"]
    tq = S(abs(a), 0.12, 0.34)
    items = []  # (картинка, x центра, y глаз, масштаб, зеркало)
    if tq < 1:
        h0, w0 = A.shape[:2]
        pad = 260
        AA = cv2.copyMakeBorder(A, 0, 0, pad, pad, cv2.BORDER_CONSTANT, value=(0, 0, 0, 0))
        if a:  # анфас гнётся на цилиндре
            xo = (np.arange(w0 + 2 * pad) - (mx + pad)) * k - a * 6
            ang = np.arcsin(np.clip(xo / 82, -0.999, 0.999)) - a
            ok = (np.abs(xo) < 82 * 0.999) & (np.abs(ang) < 1.52)
            mxp = ((mx + pad) + 82 * np.sin(ang) / k).astype(np.float32)
            mxp[~ok] = -20
            AA = cv2.remap(AA, np.repeat(mxp[None, :], h0, 0), np.repeat(np.arange(h0, dtype=np.float32)[:, None], w0 + 2 * pad, 1), cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT, borderValue=(0, 0, 0, 0))
        items.append(((AA.astype(np.float32) * (1 - tq)).astype(np.uint8), mx + pad, my, k, 1.0))
    if tq > 0:
        Q, qx, qy, qk = S_["q34"]
        items.append(((Q.astype(np.float32) * tq).astype(np.uint8), qx, qy, qk, 1.0 if a < 0 else -1.0))

    def draw_all():
        for img_a, cx, cy, kk, sx in items:
            h0, w0 = img_a.shape[:2]
            img = skia.Image.fromarray(np.ascontiguousarray(img_a), colorType=skia.kRGBA_8888_ColorType, alphaType=skia.kPremul_AlphaType)
            tr(a * 4, 0, sx, 0, 1)
            m.c.drawImageRect(img, skia.Rect.MakeXYWH(-cx * kk, -cy * kk, w0 * kk, h0 * kk), skia.SamplingOptions(skia.FilterMode.kLinear))
            pop()

    draw_all()
    # свет сцены поверх, только по силуэту головы
    m.c.saveLayer(None, None)
    R(X(-73, 72, "3cffde83", "00ff9a54", "22215d90", "50233868", "70352042"), -120, -140, 120, 140)
    glow(-61, -19, 93, WARM, 50)
    glow(71, 28, 69, RIM, 80)
    q = skia.Paint()
    q.setBlendMode(skia.BlendMode.kDstIn)
    m.c.saveLayer(None, q)
    draw_all()
    m.c.restore()
    m.c.restore()


HEADS = dict(v0=lambda st: GP.head("boss", st, WARM, RIM), v1=head_bend, v2=lambda st: head_vec(st, True), v3=head_sprite)


if __name__ == "__main__":
    outd, var = Path(sys.argv[1]), sys.argv[2]
    frames = [int(x) for x in sys.argv[3].split(",")] if len(sys.argv) > 3 else range(N)
    outd.mkdir(parents=True, exist_ok=True)
    for i in frames:
        buf = scene(i, HEADS[var])
        cv2.imwrite(str(outd / f"{var}_{i:03d}.png"), cv2.cvtColor(buf, cv2.COLOR_RGB2BGR))

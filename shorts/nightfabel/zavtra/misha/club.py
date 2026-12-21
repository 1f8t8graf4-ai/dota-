"""«Завтра» · Миша в клубе, 5 с, одна камера без склеек.

Камера опускается от светильника над столом к Мише: «А это Миша Вуду» — смотрит
на тебя и улыбается; «его уже тошнит от ночных клубов» — отворачивается к залу;
«поэтому он открывает ещё один» — палец встаёт на танцпол на плане VOODOO.

Всё нарисовано кодом: Миша — модель из people.py, руки и стол — arms.py,
клуб, светильник, стакан и план — здесь. Картинок со стороны нет.

  python club.py frames <папка> [кадры через запятую]   — кадры PNG
  python club.py video <папка> <out.mp4> [потоков]       — весь ролик (ffmpeg)
"""

import os, sys, subprocess
import numpy as np, skia
from rig import Persp, unit, mix, col4, smooth, curve
from paint import Light, paint
from actor import Actor
import arms as A
import face as F
import people

W, H, FPS, DUR = 1080, 1920, 30, 5.0
NF = int(FPS * DUR)
HERE = os.path.dirname(os.path.abspath(__file__))
FONTS = os.path.join(HERE, "../../../../tools/tt_demo_fonts")
BOLD = skia.Typeface.MakeFromFile(os.path.join(FONTS, "Montserrat-700.ttf"))

LAMP = np.array([110.0, -1010, -80])  # низ абажура подвесного светильника над столом
FACE = np.array([0.0, -500, -500])
LIGHT = Light(key=tuple(unit(np.array([0.2, -0.78, 0.6]))), key_col=(1, 0.88, 0.72), amb_col=(0.5, 0.48, 0.66),
              rim=tuple(unit(np.array([-0.55, -0.5, -0.67]))), rim_col=(0.45, 0.7, 1.0), rim_k=1.0)
TABLE = dict(x0=-560, x1=560, z0=-340, z1=380)
PLAN_C = np.array([-30.0, -1.0, 10.0])
PLAN_ROT = -0.12
PLAN_E = (300, 210)
GLASS = np.array([-370.0, 0, 215])

# ---------------- время ----------------


def ease(t, a, b):
    return smooth(t, a, b)


def keys(t, ks):
    """Плавная интерполяция по ключам [(время, значение)] — монотонный кубический сплайн."""
    ts = [k[0] for k in ks]
    vs = np.array([np.atleast_1d(k[1]) for k in ks], float)
    out = [curve(list(zip(ts, vs[:, i])))(np.clip(t, ts[0], ts[-1])) for i in range(vs.shape[1])]
    return np.array(out).ravel()


CAM = [
    (0.0, (270, -1210, 400, 110, -1010, -80)),
    (0.6, (220, -960, 440, 60, -700, -300)),
    (1.35, (240, -650, 380, 60, -440, -540)),
    (2.3, (-150, -630, 280, -30, -430, -540)),
    (3.2, (-400, -610, 200, -120, -395, -490)),
    (4.2, (-200, -640, 250, -60, -90, -150)),
    (5.0, (-110, -600, 250, -95, -10, -95)),
]


def camera(t):
    v = keys(t, CAM)
    pos, look = v[:3], v[3:]
    roll = 0.035 * np.sin(t * 1.3)
    return Persp(pos, look, 1580, W / 2, H / 2, roll=roll)


def misha_state(t):
    """Поза, взгляд и мимика Миши во времени."""
    yaw = keys(t, [(0, -6), (0.9, -4), (1.25, 4), (1.75, 3), (2.2, -40), (2.65, -37), (3.05, -4), (3.5, -6), (4.2, -3), (4.6, 6), (5, 5)])[0]
    pitch = keys(t, [(0, 14), (0.9, 12), (1.25, -2), (1.75, -1), (2.2, -3), (2.65, -2), (2.95, -8), (3.2, -2), (3.6, 16), (4.3, 15), (4.6, 2), (5, 0)])[0]
    roll = keys(t, [(0, 0), (1.3, 3), (2.2, -4), (3.2, -3), (4.4, 4), (5, 4)])[0]
    e = dict(open=1.0)

    def w(a, b, c, d):  # окно: нарастает a→b, держится, спадает c→d
        return ease(t, a, b) * (1 - ease(t, c, d))

    grin = w(0.95, 1.35, 1.75, 2.05)
    sick = w(1.8, 2.2, 3.05, 3.4)
    roll_eyes = w(2.7, 2.88, 3.02, 3.22)  # «опять клубы» — закатывает глаза
    sly = ease(t, 4.35, 4.7)
    look_down = w(-1, 0, 0.9, 1.2) + w(3.3, 3.6, 4.35, 4.6)
    e["smile"] = 0.5 * grin + 0.1  # сдержанно: Андрей отмечал, что Миша «слишком явно улыбается»
    e["teeth"] = 0.2 * grin
    e["jaw"] = 0.06 * grin + 0.05 * sick
    e["brow_l"] = 0.35 * grin - 0.1 * sick + 0.5 * roll_eyes
    e["brow_r"] = 0.35 * grin + 0.55 * sly + 0.5 * roll_eyes
    e["sneer"] = 0.9 * sick
    e["frown"] = 0.75 * sick
    e["squint"] = 0.35 * sick + 0.35 * sly + 0.05 * grin
    e["brow_in"] = -0.5 * sick
    e["smirk"] = -0.35 * sick + 0.85 * sly
    turn = w(1.85, 2.15, 2.6, 2.8)  # глаза ведут голову к танцполу
    e["gx"] = -0.85 * turn + 0.2 * sly
    e["gy"] = 0.35 * look_down - 0.1 * sick - 1.9 * roll_eyes
    # моргание
    for tb in (0.75, 2.45, 4.45):
        e["blink"] = max(e.get("blink", 0), 1 - min(1, abs(t - tb) / 0.07))
    breathe = 0.6 * np.sin(t * 2 * np.pi / 3.2)
    lean = keys(t, [(0, 6), (1.3, 3), (3.3, 2), (4.4, 8), (5, 6)])[0]
    st = dict(pos=(0, -300 + breathe, -540), body_yaw=yaw * 0.25, body_pitch=lean, yaw=yaw * 0.75, pitch=pitch,
              roll=roll, expr=e, torso_len=460)
    return st


def finger_tip(t):
    """Кончик указательного пальца: зависает над планом и встаёт на танцпол."""
    u, v = -40, -30  # центр танцпола на плане (в координатах листа)
    base = plan_world(np.array([[u, v]]))[0]
    lift = keys(t, [(0, 70), (3.5, 70), (3.95, 42), (4.18, 2), (4.4, 2), (4.7, 6), (5, 6)])[0]
    drift = keys(t, [(0, -40), (3.5, -40), (4.1, 0), (5, 0)])[0]
    return base + np.array([drift * 0.6, -lift - 3, drift])


# ---------------- геометрия стола и плана ----------------


def plan_world(uv):
    ca, sa = np.cos(PLAN_ROT), np.sin(PLAN_ROT)
    u, v = uv[:, 0], uv[:, 1]
    return np.stack([PLAN_C[0] + u * ca + v * sa, np.full_like(u, PLAN_C[1]), PLAN_C[2] - u * sa + v * ca], -1)


def scene_meshes(act, st, t):
    """Стол, план, руки и кисти Миши — меши для общей растеризации."""
    ex = []
    tm = A.plane(((TABLE["x0"] + TABLE["x1"]) / 2, 0, (TABLE["z0"] + TABLE["z1"]) / 2), (TABLE["x1"] - TABLE["x0"]) / 2,
                 (TABLE["z1"] - TABLE["z0"]) / 2, 30, 22, name="table")
    ex.append(dict(mesh=tm, name="table", layer="table", alb=(0.33, 0.19, 0.12), flat=True))
    ex.append(dict(mesh=A.wall(TABLE["x0"], TABLE["x1"], 0, 48, TABLE["z1"], name="edge"), name="edge", layer="edge",
                   alb=(0.2, 0.11, 0.07), flat=True))
    pm = A.plane(PLAN_C, PLAN_E[0], PLAN_E[1], 24, 18, name="plan", rot_y=PLAN_ROT)
    ex.append(dict(mesh=pm, name="plan", layer="plan", alb=(0.2, 0.36, 0.62), flat=True))
    hands, lines = [], []
    # правая по кадру — лежит на краю плана
    S = act.shoulder(st, 1)
    Wr = np.array([205.0, -24, -235])
    sl, E, W2 = A.arm(S, Wr, pole=np.array([1.0, 0.9, -0.3]), L1=300, L2=268, r=(56, 46, 36))
    ex.append(dict(mesh=sl, name="sleeveR", layer="sleeve"))
    ms, ln, _ = A.hand_flat(W2, fwd=(-0.42, 0.0, 1.0), palm=(0, 1, 0), length=190, width=45, side=-1)
    for k, m in enumerate(ms):
        ex.append(dict(mesh=m, name=f"handR{k}", layer="skin"))
        hands.append(f"handR{k}")
    lines += ln
    # левая по кадру — указывает пальцем
    S = act.shoulder(st, -1)
    tip = finger_tip(t)
    Wl = tip - unit(np.array([0.22, 0.5, 1.0])) * 172
    sl, E, W2 = A.arm(S, Wl, pole=np.array([-1.0, 0.8, -0.2]), L1=300, L2=268, r=(56, 46, 36))
    ex.append(dict(mesh=sl, name="sleeveL", layer="sleeve"))
    fwd = unit(tip - W2) * np.array([1, 0.35, 1])
    ms, ln, _ = A.hand_point(W2, fwd=fwd, tip=tip, palm=(0, 1, 0), width=42, side=-1)
    for k, m in enumerate(ms):
        ex.append(dict(mesh=m, name=f"handL{k}", layer="skin"))
        hands.append(f"handL{k}")
    lines += ln
    return ex, hands, lines


# ---------------- текстура плана ----------------

_PLAN_IMG = None


def plan_image():
    global _PLAN_IMG
    if _PLAN_IMG is not None:
        return _PLAN_IMG
    w, h = 1200, 840
    s = skia.Surface(w, h)
    c = s.getCanvas()
    c.clear(skia.Color4f(0.2, 0.36, 0.62, 1))
    ln = lambda a, wd=3: skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=wd,
                                    Color4f=skia.Color4f(0.92, 0.96, 1, a))
    fill = lambda a: skia.Paint(AntiAlias=True, Color4f=skia.Color4f(0.92, 0.96, 1, a))
    for x in range(0, w, 40):
        c.drawLine(x, 0, x, h, ln(0.07, 1))
    for y in range(0, h, 40):
        c.drawLine(0, y, w, y, ln(0.07, 1))
    # стены с входом
    p = skia.Path()
    p.moveTo(70, 60); p.lineTo(1130, 60); p.lineTo(1130, 640); p.lineTo(760, 640); p.moveTo(640, 640)
    p.lineTo(70, 640); p.lineTo(70, 60)
    c.drawPath(p, ln(0.95, 6))
    # танцпол
    cx, cy, r = 520, 360, 165
    for k, rr in enumerate((r, r * 0.72, r * 0.44)):
        c.drawCircle(cx, cy, rr, ln(0.85 if k == 0 else 0.45, 4 if k == 0 else 2))
    for a in np.linspace(0, np.pi, 6, endpoint=False):
        c.drawLine(cx + r * np.cos(a), cy + r * np.sin(a), cx - r * np.cos(a), cy - r * np.sin(a), ln(0.25, 2))
    # бар вдоль верхней стены
    c.drawRoundRect(skia.Rect(260, 90, 900, 140), 22, 22, ln(0.85, 4))
    for x in range(300, 880, 46):
        c.drawCircle(x, 168, 10, ln(0.6, 2))
    # VIP-кабинки справа
    for y in (210, 350, 490):
        c.drawArc(skia.Rect(960, y - 55, 1100, y + 55), 90, 180, False, ln(0.85, 4))
        c.drawCircle(1040, y, 24, ln(0.55, 2))
    # диджей
    c.drawRoundRect(skia.Rect(470, 575, 570, 615), 8, 8, ln(0.85, 3))
    f1 = skia.Font(BOLD, 26)
    for txt, x, y in (("ТАНЦПОЛ", 520, 368), ("БАР", 580, 124), ("VIP", 1040, 130), ("DJ", 520, 604)):
        c.drawString(txt, x - f1.measureText(txt) / 2, y, f1, fill(0.85))
    # штамп названия
    f2 = skia.Font(BOLD, 104)
    c.drawString("VOODOO", 300, 770, f2, fill(0.97))
    f3 = skia.Font(BOLD, 24)
    c.drawString("КЛУБ · МОСКВА · ЛИСТ 1", 304, 808, f3, fill(0.75))
    c.drawLine(860, 760, 1120, 760, ln(0.8, 4))
    for x in (860, 925, 990, 1055, 1120):
        c.drawLine(x, 748, x, 772, ln(0.8, 3))
    _PLAN_IMG = s.makeImageSnapshot()
    return _PLAN_IMG


# ---------------- окружение ----------------


def P2(cam, X):
    S = cam.proj(np.asarray(X, float))
    return S[..., 0], S[..., 1], S[..., 2]


def poly(cam, pts):
    x, y, _ = P2(cam, pts)
    p = skia.Path()
    p.moveTo(float(x[0]), float(y[0]))
    for a, b in zip(x[1:], y[1:]):
        p.lineTo(float(a), float(b))
    p.close()
    return p


def blurred(c, sigma, fn):
    """Нарисовать fn в слой и размыть (глубина резкости)."""
    pt = skia.Paint(ImageFilter=skia.ImageFilters.Blur(sigma, sigma)) if sigma > 0.3 else None
    c.saveLayer(None, pt)
    fn()
    c.restore()


RNG = np.random.default_rng(7)
BOKEH = np.column_stack([RNG.uniform(-3600, 3600, 90), RNG.uniform(-2300, -150, 90), RNG.uniform(-7500, -2600, 90)])
BOKEH_C = RNG.choice(4, 90, p=[0.35, 0.25, 0.25, 0.15])
BOKEH_R = RNG.uniform(25, 70, 90)
PAL = [(1.0, 0.62, 0.3), (0.95, 0.3, 0.75), (0.35, 0.8, 1.0), (1, 0.95, 0.85)]
DANCERS = np.column_stack([RNG.uniform(-2800, 2800, 40), RNG.uniform(-3600, -1900, 40)])
FLOOR = 750.0  # пол зала (стол — y = 0, единицы — мм)
BOOTH_TOP = -430.0  # верх спинки дивана — ниже затылка Миши


def club_far(c, cam, t):
    sh = skia.GradientShader.MakeLinear([skia.Point(0, 0), skia.Point(0, H)],
                                        [col4((0.2, 0.15, 0.36)), col4((0.3, 0.16, 0.27)), col4((0.18, 0.1, 0.1))],
                                        [0, 0.55, 1])
    c.drawRect(skia.Rect(0, 0, W, H), skia.Paint(Shader=sh))

    def far():
        # барная стойка с подсвеченными полками
        z = -6200
        c.drawPath(poly(cam, [(-2600, -1500, z), (2600, -1500, z), (2600, FLOOR, z), (-2600, FLOOR, z)]),
                   paint(c, (0.36, 0.2, 0.14)))
        for yy in (-1350, -1060, -770):
            c.drawPath(poly(cam, [(-2400, yy, z + 5), (2400, yy, z + 5), (2400, yy + 230, z + 5), (-2400, yy + 230, z + 5)]),
                       paint(c, (1.0, 0.66, 0.34), 0.55))
            xs = np.arange(-2350, 2350, 95)
            for k, x in enumerate(xs):
                hh = 150 + 50 * ((k * 7) % 3)
                c.drawPath(poly(cam, [(x, yy + 230 - hh, z + 10), (x + 55, yy + 230 - hh, z + 10), (x + 55, yy + 228, z + 10),
                                      (x, yy + 228, z + 10)]), paint(c, (0.2, 0.09, 0.06), 0.85))
        c.drawPath(poly(cam, [(-2600, -350, z + 600), (2600, -350, z + 600), (2600, FLOOR, z + 600), (-2600, FLOOR, z + 600)]),
                   paint(c, (0.26, 0.12, 0.1)))
        # лучи прожекторов
        for k, (col, ph) in enumerate(((PAL[2], 0.0), (PAL[1], 1.9), (PAL[2], 3.4), (PAL[1], 4.6))):
            x0 = -1800 + k * 1200
            sw = 900 * np.sin(t * 1.4 + ph)
            top = np.array([x0, -2600, -4200])
            bot = np.array([x0 + sw, FLOOR, -3400])
            a, b = cam.proj(top), cam.proj(bot)
            if a[2] <= 0 or b[2] <= 0:
                continue
            wa, wb = 10 * cam.f * a[2], 340 * cam.f * b[2]
            d = np.array([b[1] - a[1], -(b[0] - a[0])])
            d = d / max(np.linalg.norm(d), 1e-6)
            p = skia.Path()
            p.moveTo(a[0] + d[0] * wa, a[1] + d[1] * wa)
            p.lineTo(b[0] + d[0] * wb, b[1] + d[1] * wb)
            p.lineTo(b[0] - d[0] * wb, b[1] - d[1] * wb)
            p.lineTo(a[0] - d[0] * wa, a[1] - d[1] * wa)
            p.close()
            sh2 = skia.GradientShader.MakeLinear([skia.Point(a[0], a[1]), skia.Point(b[0], b[1])],
                                                 [col4(col, 0.4), col4(col, 0.0)])
            pt = skia.Paint(AntiAlias=True, Shader=sh2)
            pt.setBlendMode(skia.BlendMode.kScreen)
            c.drawPath(p, pt)
        # танцующие — силуэты
        for k, (x, z) in enumerate(DANCERS):
            bob = 30 * abs(np.sin(t * 4.4 + k))
            hd = cam.proj(np.array([x, FLOOR - 1640 - bob, z]))
            ft = cam.proj(np.array([x, FLOOR, z]))
            if hd[2] <= 0:
                continue
            s = cam.f * hd[2]
            pt = paint(c, (0.12, 0.07, 0.17), 0.95)
            c.drawCircle(hd[0], hd[1], 105 * s, pt)
            r = skia.RRect.MakeRectXY(skia.Rect(hd[0] - 190 * s, hd[1] + 110 * s, hd[0] + 190 * s, ft[1]), 120 * s, 120 * s)
            c.drawRRect(r, pt)
            if k % 3 == 0:
                arm_ = skia.Path()
                arm_.moveTo(hd[0] + 150 * s, hd[1] + 200 * s)
                arm_.lineTo(hd[0] + 260 * s, hd[1] - 300 * s - bob * s)
                c.drawPath(arm_, skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=70 * s,
                                            StrokeCap=skia.Paint.kRound_Cap, Color4f=col4((0.12, 0.07, 0.17), 0.95)))
        # дымка зала, подсвеченная лучами: плотнее на уровне людей, реже к потолку
        hz0 = cam.proj(np.array([0.0, FLOOR - 900, -3200]))
        hz1 = cam.proj(np.array([0.0, -2800, -3200]))
        if hz0[2] > 0 and hz1[2] > 0 and abs(hz0[1] - hz1[1]) > 1:
            g = skia.GradientShader.MakeLinear([skia.Point(W / 2, hz0[1]), skia.Point(W / 2, hz1[1])],
                                               [col4((0.46, 0.34, 0.66), 0.34), col4((0.3, 0.22, 0.5), 0.1)])
            ph = skia.Paint(Shader=g)
            ph.setBlendMode(skia.BlendMode.kScreen)
            c.drawRect(skia.Rect(-W, -H, 2 * W, 2 * H), ph)
        # боке
        for (x, y, z), ci, r in zip(BOKEH, BOKEH_C, BOKEH_R):
            q = cam.proj(np.array([x, y + 40 * np.sin(t * 0.7 + x), z]))
            if q[2] <= 0:
                continue
            rr = max(4.0, r * cam.f * q[2] * 1.6)
            pt = paint(c, PAL[ci], 0.55)
            pt.setBlendMode(skia.BlendMode.kScreen)
            c.drawCircle(q[0], q[1], rr, pt)

    blurred(c, 7.0, far)


def booth(c, cam, t):
    """Низкая спинка дивана за Мишей: стёганый синий бархат, ореховая рама, латунная планка.
    Спинка ниже плеч сидящего — над ней виден зал (бар, танцпол, лучи)."""
    z = -780
    top = BOOTH_TOP

    def draw():
        c.drawPath(poly(cam, [(-1400, top - 75, z - 30), (1400, top - 75, z - 30), (1400, 300, z - 30), (-1400, 300, z - 30)]),
                   paint(c, (0.2, 0.1, 0.07)))
        pts = [(-1000, top, z), (1000, top, z), (1000, 200, z), (-1000, 200, z)]
        path = poly(cam, pts)
        a = cam.proj(np.array([0, top, z]))
        b = cam.proj(np.array([0, 150, z]))
        sh = skia.GradientShader.MakeLinear([skia.Point(a[0], a[1]), skia.Point(b[0], b[1])],
                                            [col4((0.14, 0.27, 0.47)), col4((0.06, 0.12, 0.24))])
        c.drawPath(path, skia.Paint(AntiAlias=True, Shader=sh))
        c.save()
        c.clipPath(path, doAntiAlias=True)
        # пятно света от светильника
        q = cam.proj(np.array([LAMP[0], top + 160, z]))
        rr = 700 * cam.f * q[2]
        g = skia.GradientShader.MakeRadial(skia.Point(q[0], q[1]), max(rr, 1), [col4((1, 0.7, 0.45), 0.22), col4((1, 0.7, 0.45), 0)])
        pt = skia.Paint(AntiAlias=True, Shader=g)
        pt.setBlendMode(skia.BlendMode.kScreen)
        c.drawCircle(q[0], q[1], rr, pt)
        # холодный свет зала слева
        a2 = cam.proj(np.array([-1300, top + 150, z]))
        b2 = cam.proj(np.array([300, top + 150, z]))
        g2 = skia.GradientShader.MakeLinear([skia.Point(a2[0], a2[1]), skia.Point(b2[0], b2[1])],
                                            [col4((0.25, 0.55, 1.0), 0.3), col4((0.25, 0.55, 1.0), 0.0)])
        pt2 = skia.Paint(AntiAlias=True, Shader=g2)
        pt2.setBlendMode(skia.BlendMode.kScreen)
        c.drawRect(skia.Rect(-4000, -4000, 8000, 8000), pt2)
        # клубный свет скользит по бархату
        for k, (col, ph, sp) in enumerate(((PAL[1], 0.0, 1.1), (PAL[2], 2.2, 0.8), (PAL[2], 4.0, 0.6))):
            x = 900 * np.sin(t * sp + ph)
            y = top + 200 + 110 * np.cos(t * 0.9 + ph)
            q = cam.proj(np.array([x, y, z]))
            rr = 360 * cam.f * q[2]
            g = skia.GradientShader.MakeRadial(skia.Point(q[0], q[1]), max(rr, 1), [col4(col, 0.32), col4(col, 0)])
            pt = skia.Paint(AntiAlias=True, Shader=g)
            pt.setBlendMode(skia.BlendMode.kScreen)
            c.drawCircle(q[0], q[1], rr, pt)
        # стёжка ромбами и пуговицы
        step = 150
        lnp = skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=max(1.0, 9 * cam.f * b[2]),
                         Color4f=col4((0.03, 0.06, 0.13), 0.6))
        for i in range(-8, 9):
            for j in range(0, 6):
                x = i * step + (step / 2 if j % 2 else 0)
                y = top + 70 + j * step * 0.8
                p0 = np.array([x, y, z])
                for dx, dy in ((step / 2, step * 0.8), (-step / 2, step * 0.8)):
                    s0, s1 = cam.proj(p0), cam.proj(p0 + [dx, dy, 0])
                    c.drawLine(s0[0], s0[1], s1[0], s1[1], lnp)
                s0 = cam.proj(p0)
                rr = 12 * cam.f * s0[2]
                c.drawCircle(s0[0], s0[1], rr, paint(c, (0.55, 0.4, 0.2), 0.95))
                c.drawCircle(s0[0] - rr * 0.3, s0[1] - rr * 0.3, rr * 0.4, paint(c, (1.0, 0.85, 0.55), 0.6))
        c.restore()
        # валик сверху и латунная планка
        c.drawPath(poly(cam, [(-1000, top - 60, z + 20), (1000, top - 60, z + 20), (1000, top + 5, z + 20), (-1000, top + 5, z + 20)]),
                   paint(c, (0.17, 0.31, 0.52)))
        c.drawPath(poly(cam, [(-1000, top - 72, z + 25), (1000, top - 72, z + 25), (1000, top - 58, z + 25), (-1000, top - 58, z + 25)]),
                   paint(c, (0.86, 0.66, 0.36)))

    blurred(c, 2.2, draw)


def lamp(c, cam, t):
    """Подвесной светильник: латунный конус, шнур, тёплое свечение."""
    top, bot = LAMP + [0, -150, 0], LAMP
    q0, q1 = cam.proj(top), cam.proj(bot)
    if q1[2] <= 0:
        return
    ang = np.linspace(0, 2 * np.pi, 48, endpoint=False)
    ring = lambda C, r: cam.proj(C + np.stack([r * np.cos(ang), np.zeros_like(ang), r * np.sin(ang)], -1))
    R0, R1 = ring(top, 46), ring(bot, 165)
    sig = max(0.0, 4.0 * (1 - ease(t, 0.0, 0.5)) + 6.0 * ease(t, 0.5, 1.4))

    def draw():
        cord = cam.proj(top + [0, -1600, 0])
        c.drawLine(q0[0], q0[1], cord[0], cord[1], skia.Paint(AntiAlias=True, StrokeWidth=max(1.5, 7 * cam.f * q0[2]),
                                                               Color4f=col4((0.12, 0.08, 0.06))))
        # абажур: контур из двух эллипсов
        hull = np.concatenate([R0[:, :2], R1[:, :2]])
        import cv2
        hp = cv2.convexHull(hull.astype(np.float32)).reshape(-1, 2)
        p = skia.Path()
        p.moveTo(*hp[0])
        for v in hp[1:]:
            p.lineTo(*v)
        p.close()
        cxs = hull[:, 0]
        sh = skia.GradientShader.MakeLinear([skia.Point(cxs.min(), 0), skia.Point(cxs.max(), 0)],
                                            [col4((0.36, 0.24, 0.1)), col4((0.98, 0.8, 0.46)), col4((0.6, 0.42, 0.18)),
                                             col4((0.26, 0.17, 0.08))], [0, 0.32, 0.55, 1])
        c.drawPath(p, skia.Paint(AntiAlias=True, Shader=sh))
        # видна изнанка: нижний эллипс светится, если камера ниже кромки
        cam_y = cam.pos[1]
        p2 = skia.Path()
        p2.moveTo(*R1[0, :2])
        for v in R1[1:, :2]:
            p2.lineTo(*v)
        p2.close()
        if cam_y > bot[1]:
            c.drawPath(p2, paint(c, (1, 0.93, 0.75)))
        else:
            c.drawPath(p2, skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=2,
                                      Color4f=col4((1, 0.85, 0.55), 0.9)))
        # свечение
        rr = 520 * cam.f * q1[2]
        g = skia.GradientShader.MakeRadial(skia.Point(q1[0], q1[1] + 0.2 * rr), max(rr, 1),
                                           [col4((1, 0.78, 0.5), 0.55), col4((1, 0.7, 0.4), 0.12), col4((1, 0.7, 0.4), 0)],
                                           [0, 0.35, 1])
        pt = skia.Paint(AntiAlias=True, Shader=g)
        pt.setBlendMode(skia.BlendMode.kScreen)
        c.drawCircle(q1[0], q1[1] + 0.2 * rr, rr, pt)

    blurred(c, sig, draw)


def glass(c, cam, t):
    """Стакан виски на ближнем краю стола."""
    ang = np.linspace(0, 2 * np.pi, 56, endpoint=False)
    r, h = 44, 98
    C = GLASS

    def ring(y, rr):
        return cam.proj(C + np.stack([rr * np.cos(ang), np.full_like(ang, y), rr * np.sin(ang)], -1))

    top, bot, liq = ring(-h, r), ring(0, r * 0.94), ring(-40, r * 0.95)
    if bot[:, 2].min() <= 0:
        return

    def path(pts):
        p = skia.Path()
        p.moveTo(*pts[0, :2])
        for v in pts[1:, :2]:
            p.lineTo(*v)
        p.close()
        return p

    import cv2

    def hull(*rs):
        hh = cv2.convexHull(np.concatenate([q[:, :2] for q in rs]).astype(np.float32)).reshape(-1, 2)
        p = skia.Path()
        p.moveTo(*hh[0])
        for v in hh[1:]:
            p.lineTo(*v)
        p.close()
        return p

    sig = 2.5 * ease(t, 1.0, 2.0)

    def draw():
        # тень и янтарный блик на столе
        sh = ring(0, r * 1.6)
        sp = path(sh + np.array([30 * cam.f * bot[0, 2], 10 * cam.f * bot[0, 2], 0]))
        pt = paint(c, (0.05, 0.02, 0.02), 0.45)
        pt.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 10))
        c.drawPath(sp, pt)
        body = hull(top, bot)
        c.drawPath(body, paint(c, (0.75, 0.8, 0.9), 0.18))
        c.drawPath(hull(liq, bot), paint(c, (0.78, 0.4, 0.12), 0.85))
        c.drawPath(path(liq), paint(c, (0.98, 0.66, 0.3), 0.9))
        # лёд
        ic = cam.proj(C + [8, -52, -6])
        s = cam.f * ic[2]
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect(ic[0] - 26 * s, ic[1] - 18 * s, ic[0] + 22 * s, ic[1] + 14 * s), 8 * s, 8 * s),
                    paint(c, (0.98, 0.93, 0.86), 0.75))
        # кромка и блики стекла
        c.drawPath(path(top), skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=2.2,
                                         Color4f=col4((1, 0.97, 0.9), 0.85)))
        for k, a0 in enumerate((-0.62, -0.38)):
            x0 = cam.proj(C + [r * np.cos(np.pi + a0), -h + 6, r * np.sin(np.pi + a0) * 0 + 30])
            x1 = cam.proj(C + [r * np.cos(np.pi + a0), -8, 30])
            c.drawLine(x0[0], x0[1], x1[0], x1[1], skia.Paint(AntiAlias=True, StrokeWidth=(6 - 3 * k) * s,
                                                              Color4f=col4((1, 1, 1), 0.5 - 0.2 * k)))
        c.drawPath(path(bot), skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=3,
                                         Color4f=col4((1, 0.85, 0.6), 0.45)))

    blurred(c, sig, draw)


# ---------------- титры ----------------

SUBS = [(0.15, 0.78, "А это"), (0.78, 1.6, "Миша Вуду."), (1.62, 2.25, "Его уже тошнит"),
        (2.25, 3.2, "от ночных клубов."), (3.22, 3.9, "Поэтому он"), (3.9, 4.98, "открывает ещё один.")]


def caption(c, t):
    for a, b, txt in SUBS:
        if a <= t < b:
            k = min(1, (t - a) / 0.08)
            f = skia.Font(BOLD, 66)
            w = f.measureText(txt)
            x, y = W / 2 - w / 2, 330 + 12 * (1 - k)
            shp = skia.Paint(AntiAlias=True, Color4f=col4((0.05, 0.02, 0.06), 0.75 * k))
            shp.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 14))
            c.drawString(txt, x, y + 4, f, shp)
            c.drawString(txt, x, y, f, skia.Paint(AntiAlias=True, Color4f=col4((1, 1, 1), k)))


# ---------------- кадр ----------------

ACT = None


def cam_motion(t):
    """Смещение за кадр самой быстрой опорной точки сцены (px, вектор) — для размытия движения."""
    pts = np.array([FACE, PLAN_C, LAMP, [0.0, -600, -3000]])
    a, b = camera(t).proj(pts), camera(t + 1 / FPS).proj(pts)
    ok = (a[:, 2] > 0) & (b[:, 2] > 0) & (np.abs(a[:, 0] - W / 2) < W) & (np.abs(a[:, 1] - H / 2) < H)
    if not ok.any():
        return np.zeros(2)
    d = (b[ok, :2] - a[ok, :2])
    return d[np.argmax(np.hypot(*d.T))]


def cam_speed(t):
    return float(np.hypot(*cam_motion(t)))


def line_kernel(d, L):
    """Ядро размытия вдоль направления d длиной L px."""
    u = d / max(np.hypot(*d), 1e-6)
    K = int(L) | 1
    k = np.zeros((K, K), np.float32)
    for s in np.linspace(-(L - 1) / 2, (L - 1) / 2, 4 * K):
        x, y = K // 2 + s * u[0], K // 2 + s * u[1]
        x0, y0 = int(np.floor(x)), int(np.floor(y))
        fx, fy = x - x0, y - y0
        for xx, yy, ww in ((x0, y0, (1 - fx) * (1 - fy)), (x0 + 1, y0, fx * (1 - fy)), (x0, y0 + 1, (1 - fx) * fy), (x0 + 1, y0 + 1, fx * fy)):
            if 0 <= xx < K and 0 <= yy < K:
                k[yy, xx] += ww
    return k / k.sum()


def subframes(t):
    """Затвор 180°: на быстрой камере (от 35 px за кадр) кадр — среднее 2–4 подкадров."""
    sp = cam_speed(t)
    return 1 if sp < 35 else int(np.clip(np.ceil(sp * 0.5 / 10), 1, 4))


def render(t, path):
    n = subframes(t)
    if n == 1:
        draw(t).save(path)
        return
    import cv2
    acc = None
    for k in range(n):
        dt = (k / (n - 1) - 0.5) * 0.5 / FPS
        a = draw(t + dt, cap=False).toarray(colorType=skia.kRGBA_8888_ColorType).astype(np.float32)
        acc = a if acc is None else acc + a
    img = acc / n
    d = cam_motion(t)
    L = min(np.hypot(*d) * 0.5 / (n - 1), 24)  # промежуток между подкадрами заливаем размытием вдоль движения
    if L >= 2.5:
        img = cv2.filter2D(img, -1, line_kernel(d, L), borderType=cv2.BORDER_REFLECT)
    img = np.clip(np.round(img), 0, 255).astype(np.uint8)
    surf = skia.Surface(W, H)
    c = surf.getCanvas()
    c.drawImage(skia.Image.fromarray(img, colorType=skia.kRGBA_8888_ColorType), 0, 0)
    caption(c, t)
    surf.makeImageSnapshot().save(path)


def draw(t, cap=True):
    global ACT
    if ACT is None:
        ACT = Actor(people.MISHA, people.MISHA_LOOK)
    act = ACT
    cam = camera(t)
    surf = skia.Surface(W, H)
    c = surf.getCanvas()
    club_far(c, cam, t)
    booth(c, cam, t)
    st = misha_state(t)
    ex, hand_names, finger_lines = scene_meshes(act, st, t)

    def decor(c, fr, ids, paths):
        # блик светильника на лаке стола
        if "table" in paths:
            c.save()
            c.clipPath(paths["table"], doAntiAlias=True)
            q = cam.proj(LAMP * [1, 0, 1] + [0, 0, 60])
            rr = 520 * cam.f * max(q[2], 1e-6)
            g = skia.GradientShader.MakeRadial(skia.Point(q[0], q[1]), max(rr, 1), [col4((1, 0.75, 0.48), 0.55), col4((1, 0.7, 0.4), 0)])
            pt = skia.Paint(AntiAlias=True, Shader=g)
            pt.setBlendMode(skia.BlendMode.kScreen)
            c.drawCircle(q[0], q[1], rr, pt)
            c.restore()
        if "edge" in paths:
            a = cam.proj(np.array([TABLE["x0"], 0, TABLE["z1"]]))
            b = cam.proj(np.array([TABLE["x1"], 0, TABLE["z1"]]))
            c.drawLine(a[0], a[1], b[0], b[1], skia.Paint(AntiAlias=True, StrokeWidth=max(2, 8 * cam.f * a[2]),
                                                          Color4f=col4((0.95, 0.74, 0.42), 0.9)))
        if "plan" in paths:
            img = plan_image()
            corners = plan_world(np.array([[-PLAN_E[0], -PLAN_E[1]], [PLAN_E[0], -PLAN_E[1]], [PLAN_E[0], PLAN_E[1]],
                                           [-PLAN_E[0], PLAN_E[1]]], float))
            S = cam.proj(corners)
            m = skia.Matrix()
            m.setPolyToPoly([skia.Point(0, 0), skia.Point(img.width(), 0), skia.Point(img.width(), img.height()),
                             skia.Point(0, img.height())], [skia.Point(float(x), float(y)) for x, y in S[:, :2]])
            c.save()
            c.clipPath(paths["plan"], doAntiAlias=True)
            c.concat(m)
            c.drawImage(img, 0, 0, skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear))
            c.restore()
        # промежутки между пальцами
        hm = np.isin(fr.id, [ids[n] for n in hand_names])
        if hm.any():
            c.save()
            c.clipPath(fr.path(hm, 0.6), doAntiAlias=True)
            for L in finger_lines:
                S = cam.proj(L)[:, :2]
                F.strokep(c, S, np.asarray(people.MISHA["skin"]) * np.array([0.55, 0.36, 0.33]), 1.6, 0.7)
            c.restore()

    act.render(c, cam, st, LIGHT, (0, 0, W, H), ss=1.25, shadow_res=1600, extra=ex, decor=decor)
    lamp(c, cam, t)
    glass(c, cam, t)
    # дымка и виньетка
    g = skia.GradientShader.MakeRadial(skia.Point(W / 2, H * 0.45), H * 0.75, [col4((0, 0, 0), 0), col4((0.03, 0.0, 0.05), 0.35)],
                                       [0.6, 1])
    c.drawRect(skia.Rect(0, 0, W, H), skia.Paint(Shader=g))
    if cap:
        caption(c, t)
    return surf.makeImageSnapshot()


def frames(out, idx):
    os.makedirs(out, exist_ok=True)
    for i in idx:
        render(i / FPS, os.path.join(out, f"f{i:04d}.png"))


if __name__ == "__main__":
    mode = sys.argv[1]
    if mode == "frames":
        out = sys.argv[2]
        idx = [int(round(float(v) * FPS)) for v in sys.argv[3].split(",")] if len(sys.argv) > 3 else range(NF)
        frames(out, idx)
    elif mode == "video":
        out, mp4 = sys.argv[2], sys.argv[3]
        nw = int(sys.argv[4]) if len(sys.argv) > 4 else 4
        os.makedirs(out, exist_ok=True)
        procs = [subprocess.Popen([sys.executable, __file__, "chunk", out, str(k), str(nw)]) for k in range(nw)]
        for p in procs:
            p.wait()
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", os.path.join(out, "f%04d.png"),
                        "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "17", "-preset", "medium", mp4], check=True)
    elif mode == "chunk":
        out, k, nw = sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
        frames(out, [i for i in range(NF) if i % nw == k and not os.path.exists(os.path.join(out, f"f{i:04d}.png"))])

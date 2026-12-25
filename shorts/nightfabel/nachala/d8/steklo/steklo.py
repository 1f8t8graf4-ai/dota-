"""20 подходов «герой в стекле» на движке ChatGPT (rush/mirror.py + drive2).
Файлы ChatGPT не меняются: на время кадра подменяем «кто в стекле», улицу и форму стекла.
python steklo.py <папка> <номера через запятую|all> [кадр]"""
import os, sys
from pathlib import Path
from math import sin, cos, pi
HERE = Path(__file__).resolve().parent
D2 = HERE.parents[2] / 'zavtra' / 'drive2'
sys.path.insert(0, str(D2))
sys.path.insert(0, '/tmp/claude-0/s/824740004939/scratchpad/mx')
os.environ.setdefault('DUET', '/tmp/claude-0/s/824740004939/scratchpad/d2')
import cv2, numpy as np, skia
import clip, body
from figure import m, tr, pop, S, mix, P, G, X, L, R, glow
from heads import HEADS

# ---------- общий кадр «зеркало» ChatGPT без титров ----------
def street_city(sc_w=960, sc_h=690, cam_y=-4.41, blur_k=1.0):
    sc = clip.avenue(sc_w, sc_h)
    original = m.city
    def city(k, outer):
        if outer:
            return original(k, outer)
        x = 53 + 0.07 * k + 0.0024 * k * k
        eye = np.array([x, cam_y, 1.42 + 0.012 * sin(k * 0.58)])
        im, _, _ = sc.sample(k, (eye, eye + [-1.0, 0.0, 0.0], 64, 0.0, k / 35.0, x))
        im = cv2.convertScaleAbs(cv2.cvtColor(im, cv2.COLOR_BGR2RGBA), alpha=0.93, beta=2.5)
        im = cv2.addWeighted(im, 1, m.blur(cv2.subtract(im, (123, 116, 112, 255)), 12), 0.24, 0)
        im[:, :, 3] = 255
        return m.blur(im, (5.25 - 3.68 * S(k, 11, 57)) * blur_k)
    return city, original

def mirror_frame(i, actor, glass=None, cam_y=-4.41, blur_k=1.0):
    city, original = street_city(cam_y=cam_y, blur_k=blur_k)
    old_actor, old_glass = m.actor, m.glass
    m.city, m.actor = city, actor
    if glass is not None:
        m.glass = glass
    try:
        a = cv2.cvtColor(m.frame(i), cv2.COLOR_BGR2RGB)
    finally:
        m.city, m.actor, m.glass = original, old_actor, old_glass
    return a

# ---------- кто в стекле ----------
def gpt_head(kind, st, x=-40, y=-10, sc=2.55, rot=-4, turn=.18, cloth_rim='74cadd', warm='edac71'):
    tr(x, y, sc, rot)
    body.torso(kind, turn, 520, 0, rim=cloth_rim, warm=warm, square=False)
    tr(6, 0, 1.0, st.get('roll', 0))
    HEADS[kind](st, 'ffbf78', cloth_rim)
    pop(); pop()

MAXIMG = {}
def code_max_img(p, key):
    """мой Макс (maxcode) в RGBA, кэш по ключу"""
    if key in MAXIMG: return MAXIMG[key]
    import maxcode as MX
    s = skia.Surface(1068, 2300); c = s.getCanvas(); c.clear(skia.Color4f(0, 0, 0, 0))
    MX.draw_head(c, p)
    a = s.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType)
    # тон под ночное зеркало ChatGPT: теплее слева, холодный край справа
    f = a.astype(np.float32)
    f[..., 0] *= .97; f[..., 1] *= .90; f[..., 2] *= .86
    MAXIMG[key] = np.clip(f, 0, 255).astype(np.uint8)
    return MAXIMG[key]

def code_max(p, key, x=-40, y=-30, w=300, rot=-3):
    img = code_max_img(p, key)
    h = w * img.shape[0] / img.shape[1]
    tr(x, y, 1, rot)
    m.image(img, -w * 534 / 1068, -h * 630 / 2300, w, h)
    pop()

def vadim_runner(i):
    clip.runner(i)

# ---------- грейды ----------
def grade(a, kind):
    f = a.astype(np.float32)
    if kind == 'dawn':
        f = f * [1.10, .96, .82] + [18, 6, -6]
    elif kind == 'neon':
        f = f * [1.06, .86, 1.10] + [14, -4, 16]
    elif kind == 'noir':
        g = f.mean(2, keepdims=True); f = g * .85 + f * .15; f = f * [.95, 1.0, 1.08]
    elif kind == 'cold':
        f = f * [.88, .98, 1.10]
    return np.clip(f, 0, 255).astype(np.uint8)

# ---------- подходы ----------
def a01(i):  # Макс ChatGPT в боковом зеркале, ухмылка
    def act(k):
        st = dict(yaw=-.18, smirk=.85 * S(k, 18, 34), smile=.5 * S(k, 18, 34), cock=.6 * S(k, 18, 34), gx=-.55,
                  blink=m.beat(k, 12, 1.05), open=.35 * max(0, sin(k * .9)) * (1 if 34 < k < 52 else 0), roll=-3)
        gpt_head('max', st)
    return mirror_frame(i, act)

def a02(i):  # мой Макс в том же зеркале
    def act(k):
        e = S(k, 16, 30)
        p = {'emo': {'smirk': .7 * e, 'angry': .45 * (1 - e) + .2}, 'smile': .55 * e, 'gaze': (-.45, -.05), 'blink': 0}
        code_max(p, f'a02-{round(e, 2)}', x=-30, y=-60, w=600)
    return mirror_frame(i, act)

def a03(i):  # Вадим бежит далеко, Макс крупно у края стекла (две глубины в одном зеркале)
    def act(k):
        tr(330, 120, .42); vadim_runner(k); pop()
        e = S(k, 16, 30)
        p = {'emo': {'smirk': .8 * e, 'angry': .3}, 'smile': .6 * e, 'gaze': (.6, 0)}
        code_max(p, f'a03-{round(e, 2)}', x=-300, y=-40, w=640, rot=-6)
    return mirror_frame(i, act)

def a04(i):  # шеф ChatGPT в боковом зеркале своей машины
    def act(k):
        st = dict(yaw=.1, angry=.6, squint=.25, open=.4 * max(0, sin(k * .7)), gx=.3, blink=m.beat(k, 20, 1.1), roll=2)
        gpt_head('boss', st, x=-20, y=0, sc=2.6, rot=3, turn=-.12, cloth_rim='9fd2ff')
    return mirror_frame(i, act)

def a05(i):  # рассвет: Макс едет за Юлей (финал), тёплое солнце
    def act(k):
        p = {'emo': {'calm': .6, 'smirk': .4}, 'smile': .25, 'gaze': (-.3, -.1)}
        code_max(p, 'a05', x=-40, y=-60, w=600, rot=-2)
    return grade(mirror_frame(i, act), 'dawn')

def a06(i):  # неон у клуба Миши
    def act(k):
        st = dict(yaw=-.25, smirk=.5, smile=.3, cock=.5, gx=-.6, blink=m.beat(k, 25, 1.05), roll=-4)
        gpt_head('max', st, x=-60)
    return grade(mirror_frame(i, act), 'neon')

def a07(i):  # нуар: почти ч/б, только огни
    def act(k):
        e = S(k, 10, 30)
        p = {'emo': {'angry': .6 * (1 - e), 'smirk': .7 * e}, 'smile': .5 * e, 'gaze': (-.5, 0)}
        code_max(p, f'a07-{round(e, 2)}', x=-20, y=-60, w=620)
    return grade(mirror_frame(i, act), 'noir')

def a08(i):  # Вадим как у ChatGPT + в стекле поверх отражается Макс (двойная экспозиция)
    def act(k):
        vadim_runner(k)
        p = {'emo': {'smirk': .75, 'angry': .25}, 'smile': .5, 'gaze': (.6, 0)}
        img = code_max_img(p, 'a08')
        tr(-120, -40, 1, -4)
        q = skia.Paint(Alphaf=.55); q.setBlendMode(skia.BlendMode.kScreen)
        im = skia.Image.fromarray(img, colorType=skia.kRGBA_8888_ColorType)
        m.c.drawImageRect(im, skia.Rect.MakeXYWH(-560, -380, 640, 1378), skia.SamplingOptions(skia.FilterMode.kLinear), q)
        pop()
    return mirror_frame(i, act)


# ---------- общие куски для остальных стёкол (всё из набора ChatGPT) ----------
def rrect(x, y, w, h, r):
    q = skia.Path(); q.addRoundRect(skia.Rect.MakeXYWH(x, y, w, h), r, r); return q

def outside(i):
    """улица за стеклом: тот же размытый город, что у ChatGPT снаружи зеркала"""
    return m.city(i, True)

def reflection(i, blur_k=1.0):
    city, _ = street_city(blur_k=blur_k)
    return city(i, False)

def beads_in(i, cx, cy, sx, path=None, rot=0):
    m.c.save()
    if path is not None: m.c.clipPath(path, True)
    tr(cx, cy, sx / 860, rot)
    m.beads(i)
    pop(); m.c.restore()

def rain_in(i, cx, cy, n, w, h):
    tr(cx, cy, 1); m.rain(i, n, w, h); pop()

def put(img, x, y, w, alpha=1.0, blend=None, flip=False):
    h = w * img.shape[0] / img.shape[1]
    im = skia.Image.fromarray(np.ascontiguousarray(img[:, ::-1] if flip else img), colorType=skia.kRGBA_8888_ColorType)
    q = skia.Paint(Alphaf=alpha)
    if blend: q.setBlendMode(blend)
    m.c.drawImageRect(im, skia.Rect.MakeXYWH(x, y, w, h), skia.SamplingOptions(skia.FilterMode.kLinear), q)

def maxface(p, key, cx, cy_eyes, face_w, alpha=1.0, blend=None, flip=False):
    """мой Макс: центр между глаз в (cx, cy_eyes), ширина лица face_w"""
    img = code_max_img(p, key)
    w = face_w * 1068 / 640
    h = w * img.shape[0] / img.shape[1]
    put(img, cx - w * 534 / 1068, cy_eyes - h * 630 / 2300, w, alpha, blend, flip)

def tint(img, mul, add=(0, 0, 0)):
    f = img.astype(np.float32); f[..., 0] = f[..., 0] * mul[0] + add[0]; f[..., 1] = f[..., 1] * mul[1] + add[1]; f[..., 2] = f[..., 2] * mul[2] + add[2]
    a = img[..., 3:].astype(np.float32) / 255
    f[..., :3] *= a
    out = np.clip(f, 0, 255).astype(np.uint8); out[..., 3] = img[..., 3]
    return out

def sheen(x0, y0, x1, y1, a='22'):
    P(X(x0, x1, '00ffffff', a + 'e8f4ff', '00ffffff'), (x0, y0), (x0 + (x1 - x0) * .55, y0), (x1, y1), (x0 + (x1 - x0) * .45, y1))

def housing(path_fn, layers):
    for grow, col in layers:
        P(col, *path_fn(grow))

def end(i, k=.34):
    return clip.finish(i, k)

def bag(cx, cy, w):
    """чёрная спортивная сумка в стиле ChatGPT: плоские плоскости, блик, молния"""
    h = w * .52
    P(G(cy - h / 2, cy + h / 2, '3a3f4c', '15171f', '07080c'), (cx - w / 2, cy - h * .2), (cx - w / 2 + 30, cy - h / 2, cx + w / 2 - 30, cy - h / 2, cx + w / 2, cy - h * .2), (cx + w / 2, cy + h / 2), (cx - w / 2, cy + h / 2))
    L('8a93a4', 3, (cx - w * .42, cy - h * .36), (cx + w * .42, cy - h * .36))
    L('c9d2dd', 1.4, (cx - w * .42, cy - h * .38), (cx + w * .42, cy - h * .38))
    R('d0d6de', cx + w * .30, cy - h * .42, cx + w * .34, cy - h * .28)
    for sx in (-1, 1):
        L('0c0d12', 9, (cx + sx * w * .22, cy - h * .45), (cx + sx * w * .10, cy - h * 1.0, cx - sx * w * .02, cy - h * 1.0, cx - sx * w * .06, cy - h * .45))
    P('40' + 'e8f0ff', (cx - w * .46, cy - h * .1), (cx - w * .30, cy - h * .40), (cx - w * .20, cy - h * .38), (cx - w * .38, cy - h * .02))
    P('35d8c8a0', (cx - w * .1, cy - h * .37), (cx + .02 * w, cy - h * .39), (cx + .03 * w, cy - h * .33), (cx - .1 * w, cy - h * .31))

# ---------- 9–20 ----------
def a09(i):  # внутреннее зеркало: полоска глаз
    m.begin(1080, 1920)
    m.image(outside(i), 0, 0, 1080, 1920)
    R(G(0, 1920, '700a1020', '30101a28', 'c0060a12'), 0, 0, 1080, 1920)
    rain_in(i, 540, 960, 260, 1100, 1920)
    beads_in(i, 540, 960, 1150)
    tr(540, 760, 1, -3)
    L('05070c', 26, (40, -400), (30, -150))                    # крепление
    housing(lambda g: [(-460 - g, -150 - g), (460 + g, -150 - g), (480 + g, 150 + g), (-480 - g, 150 + g)], [])
    m.c.drawPath(rrect(-490, -170, 980, 340, 90), clip.paint('0a0e16'))
    m.c.drawPath(rrect(-480, -160, 960, 320, 84), clip.paint('2c3a4e'))
    inner = rrect(-462, -142, 924, 284, 74)
    m.c.save(); m.c.clipPath(inner, True)
    m.image(reflection(i, 1.6), -700, -400, 1400, 800)
    R(G(-142, 142, '30060a12', 'a0060a12'), -470, -150, 470, 150)
    p = {'emo': {'smirk': .55, 'angry': .45}, 'smile': .4, 'gaze': (.15, -.05), 'squint': .1}
    maxface(p, 'a09', -10, 0, 780)
    sheen(-470, -150, -60, 150, '30')
    m.c.restore()
    L('6a8aa6', 2.5, (-440, -160), (440, -160))
    pop()
    return end(i)

def a10(i):  # внутреннее зеркало: Макс и сумка на заднем сиденье
    m.begin(1080, 1920)
    m.image(outside(i), 0, 0, 1080, 1920)
    R(G(0, 1920, '700a1020', '30101a28', 'c0060a12'), 0, 0, 1080, 1920)
    rain_in(i, 540, 960, 260, 1100, 1920)
    beads_in(i, 540, 960, 1150)
    tr(540, 780, 1, 2)
    L('05070c', 26, (-10, -420), (0, -170))
    m.c.drawPath(rrect(-500, -190, 1000, 380, 100), clip.paint('0a0e16'))
    m.c.drawPath(rrect(-490, -180, 980, 360, 94), clip.paint('2c3a4e'))
    inner = rrect(-472, -162, 944, 324, 84)
    m.c.save(); m.c.clipPath(inner, True)
    m.image(reflection(i, 1.8), -700, -420, 1400, 840)
    R(G(-60, 170, '00060a12', 'e0060a12'), -480, -170, 480, 170)
    R(G(40, 170, '1c2430', '0b0f16'), -480, 40, 480, 170)          # заднее сиденье
    bag(250, 70, 300)
    p = {'emo': {'smirk': .6, 'angry': .3}, 'smile': .45, 'gaze': (.55, .05)}
    maxface(p, 'a10', -220, -40, 420)
    sheen(-480, -170, -80, 170, '28')
    m.c.restore()
    pop()
    return end(i)

def a11(i):  # окно водителя изнутри: улица и отражение Макса (двойная экспозиция)
    m.begin(1080, 1920)
    m.image(reflection(i, .6), -300, 0, 1680, 1920)
    R(G(0, 1920, '20000000', '60060a12'), 0, 0, 1080, 1920)
    p = {'emo': {'smirk': .7, 'angry': .3}, 'smile': .5, 'gaze': (-.6, 0)}
    img = tint(code_max_img(p, 'a11'), (.9, 1.0, 1.15), (0, 6, 18))
    w = 900 * 1068 / 640
    put(img, 380 - w * 534 / 1068, 700 - w * 2300 / 1068 * 630 / 2300, w, .52, skia.BlendMode.kScreen, flip=True)
    rain_in(i, 540, 900, 300, 1100, 1100)
    beads_in(i, 540, 820, 1000)
    # дверь и стойка, как пояс у ChatGPT
    P(G(1250, 1860, '57738c', '131d2b', '050914', '131f2f'), (-20, 1500), (1100, 1340), (1100, 2000), (-20, 2000))
    L(X(0, 1050, '181b28', 'abada9', 'de8550', '213044', '52799b'), 21, (-10, 1508), (1100, 1346))
    P(G(0, 1920, '0b1018', '04060a'), (930, -20), (1100, -20), (1100, 1400), (1010, 1360))
    L('6c88a0', 3, (936, -20), (1012, 1356))
    return end(i)

def a12(i):  # лобовое снаружи: Макс за мокрым стеклом, свет приборки, дворник
    m.begin(1080, 1920)
    R(G(0, 1920, '0c1420', '060a12', '020408'), 0, 0, 1080, 1920)
    p = {'emo': {'smirk': .65, 'angry': .35}, 'smile': .45, 'gaze': (0, 0)}
    img = tint(code_max_img(p, 'a12'), (.78, .98, 1.05), (0, 10, 14))
    put(img, 540 - 620 * 1068 / 640 * 534 / 1068, 820 - 620 * 1068 / 640 * 630 / 1068, 620 * 1068 / 640, 1.0)
    glow(540, 1500, 620, '3fd0c8', 70)                         # свет приборной панели снизу
    # отражения фонарей на стекле
    for x0, col, a in ((80, 'ffd38a', '30'), (620, 'ff7a4a', '22'), (380, 'a8d8ff', '1c')):
        P(X(x0, x0 + 260, '00ffffff', a + col, '00ffffff'), (x0, -20), (x0 + 180, -20), (x0 + 520, 1940), (x0 + 340, 1940))
    rain_in(i, 540, 960, 380, 1100, 1920)
    beads_in(i, 540, 960, 1150)
    L('0b0e14', 34, (-40, 1680), (820, 1180)); L('5b6d80', 3, (-40, 1662), (820, 1162))   # дворник
    P(G(0, 400, '0e141e', '05070c'), (-20, -20), (1100, -20), (1100, 160), (540, 230), (-20, 160))  # крыша
    return end(i)

def a13(i):  # окно водителя снаружи, глазами Вадима: стекло в каплях
    m.begin(1080, 1920)
    R(G(0, 1400, '101824', '070b12'), 0, 0, 1080, 1920)
    p = {'emo': {'smirk': .5, 'angry': .5}, 'smile': .35, 'gaze': (-.7, 0)}
    maxface(p, 'a13', 600, 760, 640)
    m.image(outside(i), 0, 0, 1080, 1920) if False else None
    q = outside(i).copy(); q[..., 3] = 70
    m.image(q, 0, 0, 1080, 1920)
    rain_in(i, 540, 800, 520, 1100, 1400)
    beads_in(i, 540, 760, 1250)
    L('aab6c4', 10, (-20, 300), (1100, 240)); L('e8f0f8', 2, (-20, 296), (1100, 236))
    P(G(1300, 1920, '2a3446', '101622', '05070c'), (-20, 1320), (1100, 1270), (1100, 1940), (-20, 1940))
    L('c8d2dc', 8, (-20, 1330), (1100, 1280))
    R(G(1500, 1560, '9aa6b4', '3a4454'), 640, 1500, 900, 1556)   # ручка двери
    return end(i)

def a14(i):  # экран телефона: звонит Вадим, в чёрном стекле — Макс
    m.begin(1080, 1920)
    m.image(outside(i), 0, 0, 1080, 1920)
    R(G(0, 1920, '900a1020', 'e0040810'), 0, 0, 1080, 1920)
    P(G(1300, 1920, '1a2230', '07090e'), (-20, 1250), (1100, 1180), (1100, 1940), (-20, 1940))
    scr = rrect(250, 360, 580, 1180, 70)
    m.c.drawPath(rrect(232, 342, 616, 1216, 84), clip.paint('0b0d12'))
    m.c.drawPath(rrect(240, 350, 600, 1200, 78), clip.paint('2a3140'))
    m.c.save(); m.c.clipPath(scr, True)
    R(G(360, 1540, '0a0f18', '05070b'), 250, 360, 830, 1540)
    p = {'emo': {'smirk': .7, 'angry': .3}, 'smile': .5, 'gaze': (0, .1)}
    maxface(p, 'a14', 560, 860, 520, .38, skia.BlendMode.kScreen)
    f = skia.Font(clip.face(), 86); f2 = skia.Font(clip.face(), 38)
    m.c.drawString('Вадим', 540 - f.measureText('Вадим') / 2, 560, f, clip.paint('ffffff'))
    m.c.drawString('мобильный', 540 - f2.measureText('мобильный') / 2, 620, f2, clip.paint('9aa6b6'))
    m.E('e5484d', 380, 1380, 62, 62); m.E('34c759', 700, 1380, 62, 62)
    L('ffffff', 7, (352, 1372), (408, 1392)); L('ffffff', 7, (676, 1392), (724, 1368))
    sheen(250, 360, 700, 1540, '20')
    m.c.restore()
    return end(i)

def a15(i):  # тонированное стекло поднимается и закрывает Макса
    m.begin(1080, 1920)
    R(G(0, 1400, '101824', '070b12'), 0, 0, 1080, 1920)
    p = {'emo': {'smirk': .8, 'angry': .2}, 'smile': .6, 'gaze': (-.5, 0)}
    maxface(p, 'a15', 560, 720, 620)
    top = 820
    q = outside(i).copy(); q[..., 3] = 120
    m.c.save(); m.c.clipRect(skia.Rect.MakeLTRB(0, top, 1080, 1300))
    R('d0040608', 0, top, 1080, 1300)
    m.image(q, 0, 0, 1080, 1920)
    beads_in(i, 540, 1060, 900)
    m.c.restore()
    L('e8f4ff', 3, (-20, top), (1100, top)); L('60a8c8d8', 9, (-20, top + 6), (1100, top + 6))
    rain_in(i, 540, 500, 240, 1100, 500)
    P(G(1300, 1920, '2a3446', '101622', '05070c'), (-20, 1300), (1100, 1260), (1100, 1940), (-20, 1940))
    L('c8d2dc', 8, (-20, 1306), (1100, 1266))
    L('aab6c4', 10, (-20, 250), (1100, 210))
    return end(i)

def a16(i):  # лужа: окно машины с Максом вверх ногами, круги от капель
    m.begin(1080, 1920)
    R(G(0, 1920, '15191f', '0b0e13'), 0, 0, 1080, 1920)
    # отражение: собираем окно с Максом отдельным слоем, переворачиваем, рябь
    def win():
        R(G(0, 1920, '0f1622', '060a10'), 0, 0, 1080, 1920)
        p = {'emo': {'smirk': .6, 'angry': .4}, 'smile': .4, 'gaze': (0, .2)}
        maxface(p, 'a16', 540, 820, 600)
        P(G(1250, 1920, '2a3446', '0b101a'), (-20, 1280), (1100, 1240), (1100, 1940), (-20, 1940))
        L('c8d2dc', 8, (-20, 1286), (1100, 1246))
        glow(900, 300, 380, 'ff3f8a', 110); glow(150, 400, 300, '4a8aff', 90)
    a = clip.layer(1080, 1920, win)[::-1]
    yy, xx = np.mgrid[0:1920, 0:1080].astype(np.float32)
    rip = (xx + 7 * np.sin(yy / 23 + i * .4)).astype(np.float32)
    a = cv2.remap(a, rip, yy, cv2.INTER_LINEAR)
    pud = skia.Path(); pud.addOval(skia.Rect.MakeLTRB(-260, 520, 1340, 1820))
    m.c.save(); m.c.clipPath(pud, True)
    m.image(a, 0, 0, 1080, 1920)
    R('400a0e14', -300, 500, 1400, 1900)
    rng = np.random.default_rng(i)
    for k in range(9):
        x, y, r = rng.uniform(100, 980), rng.uniform(700, 1700), rng.uniform(30, 90)
        L('60cfe6ff', 2, (x - r, y), (x - r, y - r * .3, x + r, y - r * .3, x + r, y), (x + r, y + r * .3, x - r, y + r * .3, x - r, y))
    m.c.restore()
    L('50607080', 3, (-260, 1170), (-260, 820, 1340, 820, 1340, 1170))
    return end(i)

def a17(i):  # шеф в оконном стекле кабинета вечером
    m.begin(1080, 1920)
    clip.skyline(11, 1, .6)
    a = m.v.C.b.copy()
    m.begin(1080, 1920); m.image(m.blur(a, 3), 0, 0, 1080, 1920)
    def boss():
        st = dict(yaw=.12, angry=.2, smirk=.5, smile=.3, gx=.2, roll=2)
        gpt_head('boss', st, x=560, y=760, sc=2.7, rot=2, turn=-.12, cloth_rim='9fd2ff')
    ref = clip.layer(1080, 1920, boss)
    put(ref, 0, 0, 1080, .62, skia.BlendMode.kScreen)
    for x in (120, 960):
        R(X(x - 24, x + 24, '0b0d18', '2a2c42', '0a0b14'), x - 24, 0, x + 24, 1920)
    R(X(0, 1080, '0b0d18', '2a2c42', '0a0b14'), 0, 1160, 1080, 1200)
    sheen(0, 0, 700, 1920, '18')
    return end(i)

def a18(i):  # шеф сквозь стакан виски: лицо в кривом стекле
    m.begin(1080, 1920)
    m.image(m.blur(clip.office('boss'), 6), 0, 0, 1080, 1920)
    R('60060a12', 0, 0, 1080, 1920)
    def boss():
        st = dict(yaw=.05, angry=.4, smirk=.4, open=.2, gx=.1, roll=1)
        gpt_head('boss', st, x=540, y=900, sc=3.1, rot=1, turn=-.08, cloth_rim='ffd08a')
    ref = clip.layer(1080, 1920, boss)
    yy, xx = np.mgrid[0:1920, 0:1080].astype(np.float32)
    cx, cy = 540, 980; dx, dy = (xx - cx) / 420, (yy - cy) / 520
    r2 = dx * dx + dy * dy; k = 1 / (1 + .55 * r2)
    wr = cv2.remap(ref, (cx + (xx - cx) * k).astype(np.float32), (cy + (yy - cy) * k).astype(np.float32), cv2.INTER_LINEAR)
    put(m.blur(ref, 10), 0, 0, 1080, .55)
    gl = skia.Path(); gl.moveTo(230, 520); gl.lineTo(850, 520); gl.lineTo(800, 1500); gl.cubicTo(790, 1560, 290, 1560, 280, 1500); gl.close()
    m.c.save(); m.c.clipPath(gl, True)
    put(wr, 0, 0, 1080, 1.0)
    R(G(1180, 1520, 'a0e89a3c', 'e07a3a12'), 200, 1180, 880, 1560)     # виски
    L('fff0c8', 3, (240, 1182), (840, 1182))
    sheen(230, 520, 520, 1560, '40')
    m.c.restore()
    L('d0ffffff', 4, (252, 540), (296, 1490)); L('90ffffff', 3, (820, 540), (782, 1490))
    m.E('a0ffffff', 540, 520, 312, 22)
    return end(i)

def a19(i):  # Макс в зеркале бара между бутылок
    m.begin(1080, 1920)
    m.image(clip.bar(), 0, 0, 1080, 1920)
    mirror = rrect(150, 520, 780, 520, 20)
    m.c.save(); m.c.clipPath(mirror, True)
    R(G(520, 1040, '5a1f30', '2a1020'), 150, 520, 930, 1040)
    p = {'emo': {'smirk': .7, 'angry': .3}, 'smile': .5, 'gaze': (.3, 0)}
    img = tint(code_max_img(p, 'a19'), (1.08, .86, .82), (16, 0, 6))
    w = 470 * 1068 / 640
    put(img, 540 - w * 534 / 1068, 760 - w * 2300 / 1068 * 630 / 2300, w, .92)
    sheen(150, 520, 560, 1040, '28')
    m.c.restore()
    L('e8a35e', 6, (150, 1046), (930, 1046))
    rng = np.random.default_rng(9); x = 160
    while x < 920:   # бутылки на переднем плане, тёмные силуэты с бликом
        w = rng.integers(40, 62); h = rng.integers(160, 250)
        P(X(x, x + w, '12060c', '5a2a2a', '12060c'), (x, 1046), (x, 1046 - h * .6), (x + w * .34, 1046 - h * .74), (x + w * .36, 1046 - h), (x + w * .64, 1046 - h), (x + w * .66, 1046 - h * .74), (x + w, 1046 - h * .6), (x + w, 1046))
        L('70ffd8a0', 2, (x + w * .2, 1040 - h * .55), (x + w * .2, 1040))
        x += w + rng.integers(40, 110)
    return end(i)

def a20(i):  # Вадим в боковом зеркале (как у ChatGPT) + сверху во внутреннем зеркале глаза Макса
    base = mirror_frame(30, vadim_runner)
    m.begin(1080, 1920)
    m.image(cv2.cvtColor(base, cv2.COLOR_RGB2RGBA), 0, 0, 1080, 1920)
    tr(540, 250, 1, -2)
    m.c.drawPath(rrect(-470, -140, 940, 280, 80), clip.paint('080b12'))
    m.c.drawPath(rrect(-460, -130, 920, 260, 74), clip.paint('2c3a4e'))
    inner = rrect(-442, -112, 884, 224, 64)
    m.c.save(); m.c.clipPath(inner, True)
    R(G(-112, 112, '101826', '05070c'), -450, -120, 450, 120)
    p = {'emo': {'angry': .6, 'smirk': .3}, 'smile': .2, 'gaze': (.1, .2), 'squint': .15}
    maxface(p, 'a20', 0, 6, 700)
    sheen(-450, -120, -40, 120, '28')
    m.c.restore()
    pop()
    return end(i, .2)

APPROACHES = {k: globals()[f'a{k:02d}'] for k in range(1, 21)}

if __name__ == '__main__':
    out = Path(sys.argv[1]); out.mkdir(parents=True, exist_ok=True)
    ids = list(APPROACHES) if sys.argv[2] == 'all' else [int(x) for x in sys.argv[2].split(',')]
    fr = int(sys.argv[3]) if len(sys.argv) > 3 else 16
    for n in ids:
        a = APPROACHES[n](fr)
        cv2.imwrite(str(out / f'{n:02d}.jpg'), cv2.cvtColor(a, cv2.COLOR_RGB2BGR), [1, 93])
        print(n, flush=True)

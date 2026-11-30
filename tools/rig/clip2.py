# Тест «кукла из рисунка Gemini»: вип, Миша говорит, оба моргают и дышат, камера наезжает. 5 с, 30 к/с.
import cv2, numpy as np, json, subprocess, math, sys, os
from PIL import Image, ImageDraw, ImageFont
D = os.path.dirname(os.path.abspath(__file__)) + '/..'
W, H, FPS, DUR = 1080, 1920, 30, 5.0
OUT = sys.argv[1] if len(sys.argv) > 1 else D + '/test.mp4'
ONLY = [float(v) for v in sys.argv[2].split(',')] if len(sys.argv) > 2 else None
f32 = lambda im: im.astype(np.float32) / 255.
# --- комната
room = cv2.imread(D + '/src/room.jpg'); rs = W / room.shape[1]
room = cv2.resize(room, (W, round(room.shape[0] * rs)), interpolation=cv2.INTER_LANCZOS4 if rs > 1 else cv2.INTER_AREA)
if rs > 1:  # мелкая картинка — чуть резкости после увеличения
    bl = cv2.GaussianBlur(room, (0, 0), 1.6); room = cv2.addWeighted(room, 1.6, bl, -.6, 0)
room = room[8:8 + H]
room = f32(room)
LAMP = (round(720 * rs), round(800 * rs) - 8)
# --- «ночь» для людей: меньше насыщенности, холоднее, чуть темнее
def night(bgr, sat=.88, mul=(1.05, 1.01, .94), gam=.92):
    l = (bgr * [.114, .587, .299]).sum(-1, keepdims=True)
    c = l + (bgr - l) * sat
    c = c * np.array(mul, np.float32)
    return np.clip(c, 0, 1) ** gam
def ell(shape, cx, cy, rx, ry, fe):
    m = np.zeros(shape[:2], np.float32); cv2.ellipse(m, (int(cx), int(cy)), (int(rx), int(ry)), 0, 0, 360, 1, -1)
    return cv2.GaussianBlur(m, (0, 0), fe)
class Puppet:
    def __init__(s, name, cut, sheet, heads, place, sc, lampSide, eyes, mouth, rig):
        a = cv2.imread(D + '/' + cut, cv2.IMREAD_UNCHANGED); s.base = night(f32(a[..., :3])); al = f32(a[..., 3])
        # край: на 1 px внутрь, цвет края берём изнутри (без серой каймы фона)
        al = cv2.erode(al, np.ones((3, 3), np.uint8), iterations=3); inner = cv2.erode((al > .99).astype(np.float32), np.ones((5, 5), np.uint8))
        num = cv2.GaussianBlur(s.base * inner[..., None], (0, 0), 2.5); den = cv2.GaussianBlur(inner, (0, 0), 2.5)[..., None]
        band = (al > 0) & (inner < 1)
        s.base[band] = (num / np.maximum(den, 1e-4))[band]
        s.al = cv2.GaussianBlur(al, (0, 0), .8)
        h, w = s.al.shape
        s.var = []
        S = cv2.imread(D + '/' + sheet) if sheet else None; J = json.load(open(D + '/' + heads)) if heads else {'M': []}
        for M in J['M']:
            v = night(f32(cv2.warpAffine(S, np.array(M, np.float32), (w, h), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)))
            s.var.append(v)
        s.meye = ell(s.al.shape, *eyes, 9); s.mmouth = ell(s.al.shape, *mouth, 12); s.fixed = []
        # подгонка тона заплаток под основу (по кольцу маски)
        for i, v in enumerate(s.var):
            for m in (s.meye, s.mmouth):
                ring = (m > .05) & (m < .5)
                if ring.sum() > 50:
                    d = (s.base[ring] - v[ring]).mean(0); v += d * m[..., None]
        s.place, s.sc, s.side, s.rig = place, sc, lampSide, rig
        # контурный свет со стороны лампы
        k = 5; sh = np.zeros_like(s.al); dx = -s.side * k
        if dx > 0: sh[:, dx:] = s.al[:, :-dx]
        else: sh[:, :dx] = s.al[:, -dx:]
        rim = np.clip(s.al - sh, 0, 1); rim = cv2.GaussianBlur(rim, (0, 0), 1.6)
        yy = np.linspace(1, .25, h)[:, None]; s.rim = rim * yy
    @staticmethod
    def warp(imgs, ops):
        ops = [o for o in ops if abs(o[2]) + abs(o[3]) > .05]
        if not ops: return imgs
        h, w = imgs[0].shape[:2]
        x0 = int(max(0, min(o[0] - 2.5 * o[4] for o in ops))); x1 = int(min(w, max(o[0] + 2.5 * o[4] for o in ops)))
        y0 = int(max(0, min(o[1] - 2.5 * o[4] for o in ops))); y1 = int(min(h, max(o[1] + 2.5 * o[4] for o in ops)))
        Y, X = np.mgrid[y0:y1, x0:x1].astype(np.float32); DX = np.zeros_like(X); DY = np.zeros_like(X)
        for cx, cy, dx, dy, r, yA, yB in ops:
            g = np.exp(-((X - cx) ** 2 + (Y - cy) ** 2) / (r * r))
            if yA is not None: g *= np.clip((Y - yA) / 12, 0, 1)
            if yB is not None: g *= np.clip((yB - Y) / 14, 0, 1)
            DX += dx * g; DY += dy * g
        out = []
        for im in imgs:
            o = im.copy(); o[y0:y1, x0:x1] = cv2.remap(im, X - DX, Y - DY, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE); out.append(o)
        return out
    def jaw(s, b, o, wf):
        # o 0..1 — насколько открыт рот, wf — ширина щели (А шире, О уже)
        if o < .02: return b
        mx, my, mw, chin, fw, J = s.rig; h, w = b.shape[:2]
        x0, x1, y0, y1 = int(mx - fw * 2), int(mx + fw * 2), int(my - 10), int(chin + 40)
        Y, X = np.mgrid[y0:y1, x0:x1].astype(np.float32)
        d = o * J
        fy = np.clip((Y - my + 1) / 4, 0, 1) * np.clip(1 - (Y - chin) / 26, 0, 1)
        fx = np.exp(-((X - mx) / fw) ** 2)
        dy = d * fy * fx
        out = b.copy(); out[y0:y1, x0:x1] = cv2.remap(b, X, Y - dy, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
        # щель рта: тёмная, сверху тонкая полоска зубов (только на широком «А»)
        cav = np.zeros((h, w), np.float32); ry = max(1., d * .55); rx = mw / 2 * wf
        cv2.ellipse(cav, (int(mx * 4), int((my + d * .5) * 4)), (int(rx * 4), int(ry * 4)), 0, 0, 360, 1, -1, cv2.LINE_AA, 2)
        cav = cv2.GaussianBlur(cav, (0, 0), .7)[..., None]
        out = out * (1 - cav) + np.array([.07, .05, .09], np.float32) * cav
        if wf > .6 and d > 4:
            th = np.zeros((h, w), np.float32)
            cv2.ellipse(th, (int(mx * 4), int((my + d * .18) * 4)), (int(rx * .7 * 4), int(d * .16 * 4)), 0, 0, 360, 1, -1, cv2.LINE_AA, 2)
            th = cv2.GaussianBlur(th, (0, 0), .6)[..., None] * cav
            out = out * (1 - th * .8) + np.array([.62, .64, .68], np.float32) * th * .8
        return out
    def img(s, eye=0, mouth=(0, .7)):
        b = s.base.copy()
        if eye: b = b * (1 - s.meye[..., None]) + s.var[eye] * s.meye[..., None]
        b = s.jaw(b, *mouth)
        b = b + s.rim[..., None] * np.array([1., .93, .82], np.float32) * .8
        # книзу (к столу) темнее, лёгкий холодный налёт
        h = b.shape[0]; g = np.linspace(0, 1, h)[:, None, None]
        b = b * (1 - .22 * np.clip((g - .55) / .45, 0, 1)) * np.array([1.0, .98, .95], np.float32)
        return np.clip(b, 0, 1)
    def draw(s, dst, t, eye, mouth, shadowOnly=False, ops=None, rect=None):
        ax, ay, fx, fy = s.place  # точка картинки (ax,ay) → кадр (fx,fy)
        br = 1 + .007 * math.sin(t * 2 * math.pi / 3.6 + s.side)  # дыхание: плечи вверх, низ на месте
        sway = 1.2 * math.sin(t * 2 * math.pi / 5.3 + s.side * 2)
        M = np.array([[s.sc, -sway / 600, fx - s.sc * ax], [0, s.sc * br, fy - s.sc * br * ay]], np.float32)
        ops = (ops or []) + s.fixed
        al = cv2.warpAffine(Puppet.warp([s.al], ops)[0] if ops else s.al, M, (W, H), flags=cv2.INTER_LINEAR)
        if shadowOnly:
            m = cv2.GaussianBlur(np.roll(al, 10, 0), (0, 0), 9) * .55; m[:1290] = 0; m = cv2.GaussianBlur(m, (0, 0), 3)  # тень только на столе
            return dst * (1 - m[..., None] * .8)
        rgb = s.img(eye, mouth); ops = (ops or []) + s.fixed
        if ops:
            rgb, a0 = Puppet.warp([rgb, s.al], ops); al = cv2.warpAffine(a0, M, (W, H), flags=cv2.INTER_LINEAR)
        if rect is not None:  # только часть рисунка (то, что лежит на столе)
            r = np.zeros_like(s.al); x0, y0, x1, y1 = rect; r[y0:y1, x0:x1] = 1; r = cv2.GaussianBlur(r, (0, 0), 3)
            al = al * cv2.warpAffine(r, M, (W, H))
        im = cv2.warpAffine(rgb, M, (W, H), flags=cv2.INTER_CUBIC)
        return dst * (1 - al[..., None]) + im * al[..., None]
MI = Puppet('mi', 'mi2_a.png', 'src/mi_h.jpg', 'mi_heads.json', (385, 880, 372, 1400), .64, +1, (425, 238, 78, 30), (428, 338, 82, 58), (426, 327, 66, 372, 46, 13))
MI.fixed = [(585, 705, 0, 34, 40, 640, None)]
_st = (cv2.imread(D + '/src/mi2.jpg').astype(int)); _w = (_st[..., 2] - _st[..., 0] > 14)
_bx = np.zeros(_w.shape, bool); _bx[745:890, 176:305] = True
MI.al[cv2.dilate((_w & _bx).astype(np.uint8), np.ones((5, 5), np.uint8)).astype(bool) & _bx] = 0  # рукав правой руки уходит вниз, за стол (руки нет — она под столом)
VA = Puppet('va', 'vad_a.png', 'src/vad_h.jpg', 'vad_heads.json', (490, 880, 792, 1327), .66, -1, (448, 257, 72, 27), (432, 345, 70, 50), (433, 342, 56, 386, 42, 9))
# --- стол из комнаты отдельным слоем: перекрывает туловища, под руками и телефоном
def table_mask():
    m = np.zeros((H, W), np.float32); k = rs
    cx, cy, rx, ry = 286 * k, 800 * k - 8, 292 * k, 107 * k
    cv2.ellipse(m, (int(cx), int(cy)), (int(rx), int(ry)), 0, 0, 360, 1, -1, cv2.LINE_AA)
    cv2.ellipse(m, (int(cx), int(cy + 52 * k)), (int(rx), int(ry)), 0, 0, 360, 1, -1, cv2.LINE_AA)
    m[int(cy):int(cy + 52 * k)] = np.maximum(m[int(cy):int(cy + 52 * k)], (np.abs(np.arange(W) - cx) < rx).astype(np.float32))
    return cv2.GaussianBlur(m, (0, 0), 1.2)[..., None]
TMASK = table_mask(); ROOM0 = room.copy()
def table_over(dst): return dst * (1 - TMASK) + ROOM0 * TMASK
# --- рука Миши с телефоном — отдельный слой (рисунок Gemini), экран дорисован
ARM = cv2.imread(D + '/arm_a.png', cv2.IMREAD_UNCHANGED)
ARM_RGB = night(f32(ARM[..., :3]))
_a = ARM[..., :3].astype(int); _cool = (_a[..., 2] - _a[..., 0] < 8) & (_a.mean(-1) > 120)  # белый рукав
_ka = f32(ARM[..., 3]); _ka[:, :236] = 0; _ka[(_cool) & (np.arange(_ka.shape[1])[None, :] < 330)] = 0
ARM_A = cv2.GaussianBlur(cv2.erode(_ka, np.ones((3, 3), np.uint8), iterations=2), (0, 0), .8)
def arm_screen():
    g = ARM[..., :3].astype(int); Lm = g.mean(-1); st = g.max(-1) - g.min(-1)
    m = np.zeros(Lm.shape, np.uint8); m[425:560, 600:985] = ((Lm > 52) & (Lm < 110) & (st < 16))[425:560, 600:985]
    m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
    cs, _ = cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE); c = max(cs, key=cv2.contourArea)
    hull = cv2.convexHull(c); full = np.zeros_like(m); cv2.fillPoly(full, [hull], 1)
    box = cv2.boxPoints(cv2.minAreaRect(hull)); box = box[np.argsort(box[:, 0])]
    L2 = box[:2][np.argsort(box[:2, 1])]; R2 = box[2:][np.argsort(box[2:, 1])]
    quad = np.float32([L2[0], R2[0], R2[1], L2[1]])  # лев-верх, прав-верх, прав-низ, лев-низ
    return quad, (m > 0), full > 0
QUAD, SCR, SCRF = arm_screen()
def screen_img(t):
    w, h = 600, 230; P = Image.new('RGB', (w, h), (14, 18, 30)); d = ImageDraw.Draw(P)
    f1 = ImageFont.truetype('/home/user/dota-/shorts/fonts/rubik-var.ttf', 92); f2 = ImageFont.truetype('/home/user/dota-/shorts/fonts/rubik-var.ttf', 34)
    try: f1.set_variation_by_axes([800])
    except Exception: pass
    d.text((w / 2, 52), 'Счёт клуба', font=f2, fill=(160, 172, 190), anchor='mm')
    d.text((w / 2, 140), '−600 000 $', font=f1, fill=(255, 84, 84), anchor='mm')
    im = f32(np.array(P)[..., ::-1])
    Mq = cv2.getPerspectiveTransform(np.float32([[0, 0], [w, 0], [w, h], [0, h]]), QUAD)
    return cv2.warpPerspective(im, Mq, (ARM.shape[1], ARM.shape[0]), flags=cv2.INTER_LINEAR)
SCR_IM = screen_img(0)
def arm_rgb():
    b = ARM_RGB.copy(); m = SCR[..., None].astype(np.float32)
    m = cv2.GaussianBlur(m[..., 0], (0, 0), .7)[..., None]
    return b * (1 - m) + SCR_IM * m
ARM_IMG = arm_rgb()
AS = .66  # масштаб руки к рисунку Миши (по толщине предплечья)
def arm_draw(dst, t, shadowOnly=False):
    k = push(t); d = 150 * k  # толчок: предплечье выдвигается из рукава к Вадиму (px рисунка Миши)
    ang = -.03 * k
    ax, ay, fx, fy = MI.place; sc = MI.sc
    # начало предплечья (262,350) на картинке руки → под манжетой Миши (196,818), едет вдоль руки
    px, py = 150 + d, 815 + .1 * d
    c, s_ = math.cos(ang) * AS, math.sin(ang) * AS
    A = np.array([[c, -s_, px - (c * 262 - s_ * 350)], [s_, c, py - (s_ * 262 + c * 350)], [0, 0, 1]])
    B = np.array([[sc, 0, fx - sc * ax], [0, sc, fy - sc * ay], [0, 0, 1]])
    M = (B @ A)[:2].astype(np.float32)
    al = cv2.warpAffine(ARM_A, M, (W, H))
    if shadowOnly:
        m = cv2.GaussianBlur(np.roll(al, 9, 0), (0, 0), 7) * .55
        return dst * (1 - m[..., None] * .8)
    im = cv2.warpAffine(ARM_IMG, M, (W, H), flags=cv2.INTER_CUBIC)
    glow = cv2.GaussianBlur(cv2.warpAffine(SCRF.astype(np.float32), M, (W, H)), (0, 0), 16)[..., None] * np.array([.5, .45, 1.], np.float32) * .12
    return dst * (1 - al[..., None]) + im * al[..., None] + glow
# --- речь Миши: слоги → рот (0 закрыт, 2 «А», 3 «О», 4 «М/Е»)
SYL = [('О', .45), ('Е', .70), ('А', .90), ('О', 1.18), ('Е', 1.38), ('О', 1.62), ('Е', 1.82), ('Е', 2.08), ('Е', 2.30)]
VIS = {'А': 2, 'О': 3, 'Е': 4}
SHP = {'А': (1.0, .8), 'О': (.8, .48), 'Е': (.5, .9)}
def mouth_at(t):
    best = (0., .7)
    for v, t0 in SYL:
        u = (t - t0 + .03) / .2
        if 0 <= u <= 1:
            o = math.sin(math.pi * u) ** 1.3 * SHP[v][0]
            if o > best[0]: best = (o, SHP[v][1])
    return best
WORDS = [('ДРУГ', .40, 0), ('МИША', .66, 0), ('ХОЧЕТ', 1.12, 1), ('ТВОИ', 1.58, 0), ('ДЕНЬГИ', 2.02, 1)]
def blink(t, ts): return 1 if any(b <= t < b + .14 for b in ts) else 0
FB = ImageFont.truetype('/home/user/dota-/shorts/fonts/rubik-var.ttf', 78)
try: FB.set_variation_by_axes([900])
except Exception: pass
FH = ImageFont.truetype('/home/user/dota-/shorts/fonts/rubik-var.ttf', 34)
try: FH.set_variation_by_axes([600])
except Exception: pass
def text_layer(t):
    P = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(P)
    d.rounded_rectangle((44, 78, 44 + d.textlength('23:40 · КЛУБ, ВИП', font=FH) + 32, 132), 14, fill=(10, 14, 22, 150))
    d.text((60, 88), '23:40 · КЛУБ, ВИП', font=FH, fill=(240, 243, 248, 240))
    if t >= WORDS[0][1] - .05:
        lines = [WORDS[:2], WORDS[2:]]
        y = 1700
        for ln in lines:
            ws = [w for w in ln]; tw = sum(d.textlength(w[0] + ' ', font=FB) for w in ws); x = (W - tw) / 2
            for w, t0, k in ws:
                col = (255, 160, 60, 255) if (k and t >= t0) else ((255, 255, 255, 255) if t >= t0 else (150, 155, 165, 255))
                d.text((x, y), w, font=FB, fill=col, stroke_width=7, stroke_fill=(8, 10, 16, 255))
                x += d.textlength(w + ' ', font=FB)
            y += 92
    a = np.array(P).astype(np.float32) / 255.; return a[..., [2, 1, 0]], a[..., 3:4]
def vignette():
    yy, xx = np.mgrid[0:H, 0:W]; r = np.hypot((xx - W / 2) / (W * .75), (yy - H * .48) / (H * .62))
    return np.clip(1 - .55 * np.clip(r - .45, 0, 1) ** 1.4, 0, 1)[..., None].astype(np.float32)
VIG = vignette()
ease = lambda u: 0 if u <= 0 else 1 if u >= 1 else u * u * (3 - 2 * u)
def push(t):  # Миша подталкивает телефон к Вадиму: 2.45–3.25 с
    return ease((t - 2.45) / .8)
NODS = [(1.12, 1.0), (2.02, 1.2), (.66, .5)]  # «ХОЧЕТ», «ДЕНЬГИ», «МИША»
def nod(t):
    v = 0.
    for t0, a in NODS:
        u = (t - t0 + .05) / .45
        if 0 <= u <= 1: v += a * math.sin(math.pi * u)
    return v
def mi_ops(t):
    k = push(t); n = nod(t)
    return [(425, 235, 1.2 * n + 5 * k, 4.2 * n + 2 * k, 120, None, 392), (250, 600, 9 * k, 3 * k, 200, None, 760),
            (150, 805, 75 * k, 8 * k, 95, 705, None)]  # манжета (локоть) едет за рукой
def va_ops(t):
    sw = 2.6 * math.sin(2 * math.pi * 1.7 * t) * ease((t - .35) / .3) * (1 - ease((t - 1.7) / .3))
    br = -4.5 * ease((t - 2.0) / .18) * (1 - .6 * ease((t - 2.9) / .5))
    lk = ease((t - 2.7) / .35)
    return [(312, 845, sw, -abs(sw) * .25, 52, None, None),
            (402, 233, 0, br, 17, None, 248), (468, 230, 0, br, 19, None, 246),
            (407, 257, -2.2 * lk, 1.6 * lk, 6, None, None), (464, 257, -2.2 * lk, 1.6 * lk, 6, None, None),
            (470, 260, -3.5 * lk, 4.5 * lk, 115, None, 398)]
def frame(t):
    sc = room.copy()
    sc = VA.draw(sc, t, blink(t, [1.5, 4.3]) and 1, (0, .7), False, va_ops(t))
    sc = MI.draw(sc, t, blink(t, [.15, 3.5, 4.6]) and 1, mouth_at(t), False, mi_ops(t))
    sc = table_over(sc)
    sc = VA.draw(sc, t, 0, 0, True, va_ops(t))
    sc = VA.draw(sc, t, blink(t, [1.5, 4.3]) and 1, (0, .7), False, va_ops(t), rect=(170, 730, 585, 925))
    sc = arm_draw(sc, t, True)
    sc = arm_draw(sc, t)
    sc = MI.draw(sc, t, 0, (0, .7), False, mi_ops(t), rect=(55, 700, 335, 892))
    # свет лампы мягко поверх (воздух)
    yy, xx = np.mgrid[0:H, 0:W]
    # камера: медленный наезд на Мишу
    k = 1.28 * (1 + .05 * (0.5 - 0.5 * math.cos(math.pi * min(1, t / DUR))))
    cx, cy, tx, ty = 545, 1150, 540, 985  # точка сцены (cx,cy) → в кадр (tx,ty): головы выше, стол под сабами
    M = np.array([[k, 0, tx - k * cx], [0, k, ty - k * cy]], np.float32)
    sc = cv2.warpAffine(sc, M, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT)
    sc = sc * VIG
    rng = np.random.default_rng(int(t * FPS)); sc = sc + (rng.standard_normal((H, W, 1)).astype(np.float32) * .012)
    tc, ta = text_layer(t); sc = sc * (1 - ta) + tc * ta
    return (np.clip(sc, 0, 1) * 255).astype(np.uint8)
if ONLY:
    for t in ONLY: cv2.imwrite(f'{D}/fr_{t:.2f}.jpg', frame(t), [cv2.IMWRITE_JPEG_QUALITY, 92])
    sys.exit()
p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                      '-c:v', 'libx264', '-crf', '18', '-preset', 'medium', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', OUT], stdin=subprocess.PIPE)
for i in range(int(DUR * FPS)): p.stdin.write(frame(i / FPS).tobytes())
p.stdin.close(); p.wait(); print('ok', OUT)

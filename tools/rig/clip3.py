# v9: одна картинка Gemini (оба в комнате), стол поднят (scene3.py). Оживление сдвигами частей, телефон рисуем сами.
import cv2, numpy as np, subprocess, math, sys, os
from PIL import Image, ImageDraw, ImageFont
D = os.path.dirname(os.path.abspath(__file__)) + '/..'
W, H, FPS, DUR = 1080, 1920, 30, 5.0
OUT = sys.argv[1] if len(sys.argv) > 1 else D + '/test9.mp4'
ONLY = [float(v) for v in sys.argv[2].split(',')] if len(sys.argv) > 2 else None
BASE = cv2.imread(D + '/scene_moved.png').astype(np.float32) / 255.; HB = BASE.shape[0]
HAND = np.load(D + '/scene_hand.npy').astype(np.float32)
FONT = '/home/user/dota-/shorts/fonts/rubik-var.ttf'
def font(sz, wg):
    f = ImageFont.truetype(FONT, sz)
    try: f.set_variation_by_axes([wg])
    except Exception: pass
    return f
ease = lambda u: 0 if u <= 0 else 1 if u >= 1 else u * u * (3 - 2 * u)
def warp(imgs, ops):
    ops = [o for o in ops if abs(o[2]) + abs(o[3]) > .05]
    if not ops: return imgs
    h, w = imgs[0].shape[:2]
    x0 = int(max(0, min(o[0] - 2.5 * o[4] for o in ops))); x1 = int(min(w, max(o[0] + 2.5 * o[4] for o in ops)))
    y0 = int(max(0, min(o[1] - 2.5 * o[4] for o in ops))); y1 = int(min(h, max(o[1] + 2.5 * o[4] for o in ops)))
    Y, X = np.mgrid[y0:y1, x0:x1].astype(np.float32); DX = np.zeros_like(X); DY = np.zeros_like(X)
    for cx, cy, dx, dy, r, yA, yB in ops:
        g = np.exp(-((X - cx) ** 2 + (Y - cy) ** 2) / (r * r))
        if yA is not None: g *= np.clip((Y - yA) / 10, 0, 1)
        if yB is not None: g *= np.clip((yB - Y) / 10, 0, 1)
        DX += dx * g; DY += dy * g
    out = []
    for im in imgs:
        o = im.copy(); o[y0:y1, x0:x1] = cv2.remap(im, X - DX, Y - DY, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE); out.append(o)
    return out
# --- рот: челюсть вниз + щель (одна и та же картинка)
def jaw(b, rig, o, wf):
    if o < .02: return b
    mx, my, mw, chin, fw, J = rig; h, w = b.shape[:2]
    x0, x1, y0, y1 = int(mx - fw * 2.2), int(mx + fw * 2.2), int(my - 8), int(chin + 30)
    Y, X = np.mgrid[y0:y1, x0:x1].astype(np.float32); d = o * J
    fy = np.clip((Y - my + 1) / 3, 0, 1) * np.clip(1 - (Y - chin) / 18, 0, 1); fx = np.exp(-((X - mx) / fw) ** 2)
    out = b.copy(); out[y0:y1, x0:x1] = cv2.remap(b, X, Y - d * fy * fx, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    cav = np.zeros((h, w), np.float32); ry = max(.8, d * .55); rx = mw / 2 * wf
    cv2.ellipse(cav, (int(mx * 4), int((my + d * .5) * 4)), (int(rx * 4), int(ry * 4)), 0, 0, 360, 1, -1, cv2.LINE_AA, 2)
    cav = cv2.GaussianBlur(cav, (0, 0), .6)[..., None]
    out = out * (1 - cav) + np.array([.09, .07, .1], np.float32) * cav
    if wf > .6 and d > 3:
        th = np.zeros((h, w), np.float32)
        cv2.ellipse(th, (int(mx * 4), int((my + d * .18) * 4)), (int(rx * .7 * 4), int(d * .16 * 4)), 0, 0, 360, 1, -1, cv2.LINE_AA, 2)
        th = cv2.GaussianBlur(th, (0, 0), .5)[..., None] * cav; out = out * (1 - th * .8) + np.array([.78, .8, .82], np.float32) * th * .8
    return out
# --- моргание: веко цветом кожи над глазом + линия ресниц
def blink(b, eyes):
    for cx, cy, rx, ry in eyes:
        lid = np.median(b[int(cy - ry - 7):int(cy - ry - 3), int(cx - rx * .6):int(cx + rx * .6)].reshape(-1, 3), 0)
        m = np.zeros(b.shape[:2], np.float32); cv2.ellipse(m, (int(cx * 4), int(cy * 4)), (int(rx * 1.15 * 4), int(ry * 1.4 * 4)), 0, 0, 360, 1, -1, cv2.LINE_AA, 2)
        m = cv2.GaussianBlur(m, (0, 0), 1.1)[..., None]; b = b * (1 - m) + lid * m
        ln = np.zeros(b.shape[:2], np.float32); cv2.ellipse(ln, (int(cx * 4), int((cy - 1) * 4)), (int(rx * 4), int(ry * .7 * 4)), 0, 15, 165, 1, 3, cv2.LINE_AA, 2)
        ln = cv2.GaussianBlur(ln, (0, 0), .5)[..., None] * .55; b = b * (1 - ln) + np.array([.24, .2, .22], np.float32) * ln
    return b
MI_EYES = [(288, 761, 12, 6), (321, 756, 8, 6)]; VA_EYES = [(763, 772, 9, 5), (806, 771, 12, 6)]
MI_RIG = (301, 815, 38, 846, 28, 7)
# --- телефон (рисуем сами): плоскость стола, перспектива по эллипсу стола
def phone_tex():
    w, h = 360, 720; P = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(P)
    d.rounded_rectangle((0, 0, w - 1, h - 1), 58, fill=(22, 24, 30, 255), outline=(168, 176, 188, 255), width=7)
    d.rounded_rectangle((18, 18, w - 19, h - 19), 44, fill=(12, 16, 26, 255))
    d.rounded_rectangle((w / 2 - 50, 30, w / 2 + 50, 52), 11, fill=(4, 5, 8, 255))
    d.text((w / 2, 262), 'Счёт клуба', font=font(30, 500), fill=(150, 162, 182, 255), anchor='mm')
    d.text((w / 2, 340), '−600 000 $', font=font(50, 800), fill=(214, 82, 86, 255), anchor='mm')
    d.rounded_rectangle((60, 420, w - 60, 424), 2, fill=(48, 56, 72, 255)); d.rounded_rectangle((60, 450, w - 120, 454), 2, fill=(40, 46, 60, 255))
    t = np.array(P).astype(np.float32) / 255.
    # стекло экрана: холодный косой блик
    yy, xx = np.mgrid[0:h, 0:w]; g = np.clip(1 - np.abs((xx * .6 - yy + 260) / 120), 0, 1) * .10
    t[..., :3] = t[..., :3] + g[..., None] * t[..., 3:4]
    return t[..., [2, 1, 0, 3]]
PH = phone_tex()
def push(t): return ease((t - 2.45) / .8)
PU = np.array([46., 12.])  # куда уезжают пальцы и телефон при толчке (px картинки)
def draw_phone(dst, k):
    h, w = PH.shape[:2]; cx, cy = 590 + PU[0] * k, 1262 + PU[1] * k
    a = math.radians(-62); L, Wd, sq = 150, 74, .5  # длинная сторона — вглубь стола, повернут
    def pt(u, v):  # u — поперёк, v — вдоль телефона (в см стола), sq — сплющивание по глубине
        x = u * Wd * math.cos(a) - v * L * math.sin(a); y = (u * Wd * math.sin(a) + v * L * math.cos(a)) * sq
        return [cx + x, cy + y]
    quad = np.float32([pt(-.5, -.5), pt(.5, -.5), pt(.5, .5), pt(-.5, .5)])
    Mp = cv2.getPerspectiveTransform(np.float32([[0, 0], [w, 0], [w, h], [0, h]]), quad)
    im = cv2.warpPerspective(PH, Mp, (dst.shape[1], dst.shape[0]), flags=cv2.INTER_LINEAR); al = im[..., 3:4]
    sh = cv2.GaussianBlur(np.roll(al[..., 0], 5, 0), (0, 0), 5)[..., None] * .5
    dst = dst * (1 - sh)
    return dst * (1 - al) + im[..., :3] * al
# --- речь Миши
SYL = [('О', .45), ('Е', .70), ('А', .90), ('О', 1.18), ('Е', 1.38), ('О', 1.62), ('Е', 1.82), ('Е', 2.08), ('Е', 2.30)]
SHP = {'А': (1.0, .8), 'О': (.8, .48), 'Е': (.5, .9)}
def mouth_at(t):
    best = (0., .7)
    for v, t0 in SYL:
        u = (t - t0 + .03) / .2
        if 0 <= u <= 1:
            o = math.sin(math.pi * u) ** 1.3 * SHP[v][0]
            if o > best[0]: best = (o, SHP[v][1])
    return best
NODS = [(1.12, 1.0), (2.02, 1.2), (.66, .5)]
def nod(t):
    v = 0.
    for t0, a in NODS:
        u = (t - t0 + .05) / .45
        if 0 <= u <= 1: v += a * math.sin(math.pi * u)
    return v
def ops(t):
    k = push(t); n = nod(t); br = math.sin(t * 2 * math.pi / 3.6); bv = math.sin(t * 2 * math.pi / 4.1 + 1.3)
    sw = 2.2 * math.sin(2 * math.pi * 1.7 * t) * ease((t - .35) / .3) * (1 - ease((t - 1.7) / .3))
    bw = -3.2 * ease((t - 2.0) / .18) * (1 - .6 * ease((t - 2.9) / .5)); lk = ease((t - 2.7) / .35)
    return [
        # Миша: голова кивает, корпус подаётся вперёд при толчке, кисть уходит вперёд от локтя, дыхание
        (282, 770, .8 * n + 2.5 * k, 2.6 * n + 1 * k, 70, None, 852),
        (250, 990, 5 * k, 2 * k, 150, None, 1125),
        (560, 1222, PU[0] * k, PU[1] * k, 62, 1168, None), (455, 1185, PU[0] * .55 * k, PU[1] * .5 * k, 52, 1160, None),
        (250, 1000, 0, -1.6 * br, 150, None, 1120),
        # Вадим: стакан, брови, взгляд и голова к телефону, дыхание
        (650, 1205, sw, -abs(sw) * .25, 46, None, None),
        (770, 752, 0, bw, 12, None, 764), (806, 748, 0, bw, 14, None, 762),
        (763, 772, -1.6 * lk, 1.1 * lk, 4, None, None), (806, 771, -1.6 * lk, 1.1 * lk, 4, None, None),
        (790, 775, -2.5 * lk, 3 * lk, 70, None, 852),
        (860, 1000, 0, -1.4 * bv, 150, None, 1120)]
def blinkt(t, ts): return any(b <= t < b + .14 for b in ts)
WORDS = [('ДРУГ', .40, 0), ('МИША', .66, 0), ('ХОЧЕТ', 1.12, 1), ('ТВОИ', 1.58, 0), ('ДЕНЬГИ', 2.02, 1)]
FB = font(80, 900); FH = font(34, 600)
def text_layer(t):
    P = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(P)
    d.rounded_rectangle((44, 78, 44 + d.textlength('23:40 · КЛУБ, ВИП', font=FH) + 32, 132), 14, fill=(10, 14, 22, 150))
    d.text((60, 88), '23:40 · КЛУБ, ВИП', font=FH, fill=(240, 243, 248, 240))
    if t >= WORDS[0][1] - .05:
        y = 1660
        for ln in [WORDS[:2], WORDS[2:]]:
            tw = sum(d.textlength(w[0] + ' ', font=FB) for w in ln); x = (W - tw) / 2
            for w, t0, kk in ln:
                col = (255, 160, 60, 255) if (kk and t >= t0) else ((255, 255, 255, 255) if t >= t0 else (150, 155, 165, 255))
                d.text((x, y), w, font=FB, fill=col, stroke_width=7, stroke_fill=(8, 10, 16, 255)); x += d.textlength(w + ' ', font=FB)
            y += 96
    a = np.array(P).astype(np.float32) / 255.; return a[..., [2, 1, 0]], a[..., 3:4]
yy, xx = np.mgrid[0:H, 0:W]; r = np.hypot((xx - W / 2) / (W * .75), (yy - H * .45) / (H * .62))
VIG = np.clip(1 - .4 * np.clip(r - .5, 0, 1) ** 1.4, 0, 1)[..., None].astype(np.float32)
def frame(t):
    k = push(t)
    img, hm = warp([BASE, HAND], ops(t))
    img = jaw(img, (MI_RIG[0] + .8 * nod(t) + 2.5 * k, MI_RIG[1] + 2.6 * nod(t) + k) + MI_RIG[2:], *mouth_at(t))
    if blinkt(t, [.15, 3.5, 4.6]): img = blink(img, [(e[0] + 2.5 * k, e[1] + k, e[2], e[3]) for e in MI_EYES])
    if blinkt(t, [1.5, 4.25]): img = blink(img, VA_EYES)
    sc = draw_phone(img, k)
    hm = hm[..., None]; sc = sc * (1 - hm) + img * hm  # пальцы поверх телефона
    # камера: наезд
    kk = 1.12 * (1 + .05 * (0.5 - 0.5 * math.cos(math.pi * min(1, t / DUR))))
    cx, cy, tx, ty = 540, 1050, 540, 950
    M = np.array([[kk, 0, tx - kk * cx], [0, kk, ty - kk * cy]], np.float32)
    sc = cv2.warpAffine(sc, M, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT) * VIG
    rng = np.random.default_rng(int(t * FPS)); sc = sc + rng.standard_normal((H, W, 1)).astype(np.float32) * .01
    tc, ta = text_layer(t); sc = sc * (1 - ta) + tc * ta
    return (np.clip(sc, 0, 1) * 255).astype(np.uint8)
if ONLY:
    for t in ONLY: cv2.imwrite(f'{D}/fr_{t:.2f}.jpg', frame(t), [cv2.IMWRITE_JPEG_QUALITY, 92])
    sys.exit()
p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                      '-c:v', 'libx264', '-crf', '18', '-preset', 'medium', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', OUT], stdin=subprocess.PIPE)
for i in range(int(DUR * FPS)): p.stdin.write(frame(i / FPS).tobytes())
p.stdin.close(); p.wait(); print('ok', OUT)

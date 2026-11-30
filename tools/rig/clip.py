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
def night(bgr, sat=.92, mul=(1.0, 1.0, .97), gam=.97):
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
        S = cv2.imread(D + '/' + sheet); J = json.load(open(D + '/' + heads))
        h, w = s.al.shape
        s.var = []
        for M in J['M']:
            v = night(f32(cv2.warpAffine(S, np.array(M, np.float32), (w, h), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)))
            s.var.append(v)
        s.meye = ell(s.al.shape, *eyes, 9); s.mmouth = ell(s.al.shape, *mouth, 12)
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
    def draw(s, dst, t, eye, mouth, shadowOnly=False, ops=None):
        ax, ay, fx, fy = s.place  # точка картинки (ax,ay) → кадр (fx,fy)
        br = 1 + .007 * math.sin(t * 2 * math.pi / 3.6 + s.side)  # дыхание: плечи вверх, низ на месте
        sway = 1.2 * math.sin(t * 2 * math.pi / 5.3 + s.side * 2)
        M = np.array([[s.sc, -sway / 600, fx - s.sc * ax], [0, s.sc * br, fy - s.sc * br * ay]], np.float32)
        al = cv2.warpAffine(Puppet.warp([s.al], ops)[0] if ops else s.al, M, (W, H), flags=cv2.INTER_LINEAR)
        if shadowOnly:
            m = cv2.GaussianBlur(np.roll(al, 10, 0), (0, 0), 9) * .55; m[:1440] = 0; m = cv2.GaussianBlur(m, (0, 0), 3)  # тень только на столе
            return dst * (1 - m[..., None] * .8)
        rgb = s.img(eye, mouth)
        if ops:
            rgb, a0 = Puppet.warp([rgb, s.al], ops); al = cv2.warpAffine(a0, M, (W, H), flags=cv2.INTER_LINEAR)
        im = cv2.warpAffine(rgb, M, (W, H), flags=cv2.INTER_CUBIC)
        return dst * (1 - al[..., None]) + im * al[..., None]
MI = Puppet('mi', 'mi_a.png', 'src/mi_h.jpg', 'mi_heads.json', (385, 880, 330, 1522), .64, +1, (425, 238, 78, 30), (428, 338, 82, 58), (426, 327, 66, 372, 46, 13))
VA = Puppet('va', 'vad_a.png', 'src/vad_h.jpg', 'vad_heads.json', (490, 880, 752, 1522), .64, -1, (448, 257, 72, 27), (432, 345, 70, 50), (433, 342, 56, 386, 42, 9))
# --- телефон под пальцами Миши
def phone_layer():
    w, h = 300, 600; P = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(P)
    d.rounded_rectangle((0, 0, w - 1, h - 1), 46, fill=(18, 20, 26, 255), outline=(150, 160, 175, 255), width=6)
    d.rounded_rectangle((16, 16, w - 17, h - 17), 34, fill=(10, 12, 18, 255))
    fnt = ImageFont.truetype('/home/user/dota-/shorts/fonts/rubik-var.ttf', 46)
    try: fnt.set_variation_by_axes([800])
    except Exception: pass
    f2 = ImageFont.truetype('/home/user/dota-/shorts/fonts/rubik-var.ttf', 26)
    d.text((w / 2, 150), 'Счёт клуба', font=f2, fill=(170, 180, 195, 255), anchor='mm')
    d.text((w / 2, 290), '−600 000 $', font=fnt, fill=(255, 80, 80, 255), anchor='mm')
    d.rectangle((40, 360, w - 40, 364), fill=(60, 66, 80, 255))
    return f32(np.array(P)[..., [2, 1, 0, 3]])
PH = phone_layer()
def draw_phone(dst, t):
    h, w = PH.shape[:2]
    k = push(t); cx, cy = 490 + 26 * k * MI.sc, 1556 + 11 * k * MI.sc; L, Wd, ang = 190, 80, -.3  # длина вдаль (сжата перспективой), ширина
    ca, sa = math.cos(ang), math.sin(ang)
    # углы телефона на столе: верх (дальний край) уже — лёгкая перспектива
    def pt(u, v): return [cx + u * Wd * ca - v * L * .42 * sa, cy + u * Wd * sa * .45 + v * L * .42 * ca]
    dstp = np.float32([pt(-.5 * .92, -.5), pt(.5 * .92, -.5), pt(.5, .5), pt(-.5, .5)])
    srcp = np.float32([[0, 0], [w, 0], [w, h], [0, h]])
    Mp = cv2.getPerspectiveTransform(srcp, dstp)
    im = cv2.warpPerspective(PH, Mp, (W, H), flags=cv2.INTER_LINEAR)
    a = im[..., 3:4]
    sh = cv2.GaussianBlur(np.roll(a[..., 0], 6, 0), (0, 0), 6)[..., None] * .6
    dst = dst * (1 - sh)
    glow = cv2.GaussianBlur(a[..., 0], (0, 0), 18)[..., None] * np.array([.35, .35, .9], np.float32) * .18
    return dst * (1 - a) + im[..., :3] * a + glow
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
def push(t):  # Миша подталкивает телефон к Вадиму: 2.45–3.05 с
    return ease((t - 2.45) / .6)
NODS = [(1.12, 1.0), (2.02, 1.2), (.66, .5)]  # «ХОЧЕТ», «ДЕНЬГИ», «МИША»
def nod(t):
    v = 0.
    for t0, a in NODS:
        u = (t - t0 + .05) / .45
        if 0 <= u <= 1: v += a * math.sin(math.pi * u)
    return v
def mi_ops(t):
    k = push(t); n = nod(t)
    return [(425, 235, 1.2 * n, 4.2 * n, 120, None, 392),(590, 880, 26 * k, 11 * k, 52, 814, None), (515, 840, 14 * k, 6 * k, 46, 814, None)]
def va_ops(t):
    sw = 2.6 * math.sin(2 * math.pi * 1.7 * t) * ease((t - .35) / .3) * (1 - ease((t - 1.7) / .3))  # покачивает стакан
    br = -4.5 * ease((t - 2.0) / .18) * (1 - .6 * ease((t - 2.9) / .5))                            # брови вверх на «ДЕНЬГИ»
    lk = ease((t - 2.55) / .35)                                                                    # взгляд на телефон, голова чуть вниз
    return [(312, 845, sw, -abs(sw) * .25, 52, None, None),
            (402, 233, 0, br, 17, None, 248), (468, 230, 0, br, 19, None, 246),
            (407, 257, -2.2 * lk, 1.6 * lk, 6, None, None), (464, 257, -2.2 * lk, 1.6 * lk, 6, None, None),
            (470, 260, -3.5 * lk, 4.5 * lk, 115, None, 398)]
def frame(t):
    sc = room.copy()
    sc = MI.draw(sc, t, 0, 0, True, mi_ops(t)); sc = VA.draw(sc, t, 0, 0, True, va_ops(t))
    sc = draw_phone(sc, t)
    sc = VA.draw(sc, t, blink(t, [1.5, 4.3]) and 1, (0, .7), False, va_ops(t))
    sc = MI.draw(sc, t, blink(t, [.15, 3.5, 4.6]) and 1, mouth_at(t), False, mi_ops(t))
    # свет лампы мягко поверх (воздух)
    yy, xx = np.mgrid[0:H, 0:W]
    # камера: медленный наезд на Мишу
    k = 1.22 * (1 + .06 * (0.5 - 0.5 * math.cos(math.pi * min(1, t / DUR))))
    cx, cy = 540, 1400
    M = np.array([[k, 0, cx - k * cx], [0, k, cy - k * cy]], np.float32)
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

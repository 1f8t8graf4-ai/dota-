"""«Духless» · клуб VOODOO — общая сцена для обеих проб (15.12).
Битком → рубильник → голые стены, 8 с, один ракурс вглубь зала.
Метры, Y вверх, камера смотрит в −Z. Геометрия — классом Mesh из движка ChatGPT
(shorts/nightfabel/overnight/engine.py), её же берёт вариант Б (выгрузка в three.js).
state(t) — всё, что меняется во времени: камера, части сцены, свет, дымка."""
import os
import numpy as np
from math import sin, cos, pi, radians, sqrt
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import engine as EN
from engine import Mesh, R

HERE = os.path.dirname(os.path.abspath(__file__))
FONTS = os.environ.get('FONTS') or os.path.join(HERE, '../../../../tools/tt_demo_fonts')

DUR, FPS, BPM = 8.0, 30, 124.0
T_CUT = 3.55          # рубильник
T_DARK1 = 4.10        # первая лампа пустого зала
XW, HC, ZE = 5.6, 6.2, -28.0      # полуширина, потолок, торцевая стена
CX, CS = 2.45, 0.56               # ряды колонн и их сечение
CZ = [-3.0, -7.4, -11.8, -16.2]
ZS = -23.6                        # край сцены

c3 = lambda *a: np.array(a, float)
MAG, CYN, LAV, AMB = c3(1, .2, .62), c3(.22, .78, 1), c3(.8, .66, 1), c3(1, .55, .22)
WARM, COLD, FLOOD = c3(1, .64, .34), c3(.62, .74, .9), c3(1, .96, .88)


def sm(x, a=0., b=1.):
    t = min(1., max(0., (x - a) / (b - a)))
    return t * t * (3 - 2 * t)


# ---------- матрицы ----------
def T(p):
    m = np.eye(4); m[:3, 3] = p; return m


def S(k):
    m = np.eye(4); m[0, 0] = m[1, 1] = m[2, 2] = k; return m


def Rot(a=0, b=0, c=0):
    m = np.eye(4); m[:3, :3] = R(a, b, c); return m


def nrm(v):
    v = np.asarray(v, float); return v / (np.linalg.norm(v) + 1e-12)


# ---------- текстуры (атлас 4×4 плитки по 512) ----------
def font(size, name='Montserrat-700.ttf'):
    return ImageFont.truetype(os.path.join(FONTS, name), size)


def _noise(rng, n, k):
    a = rng.random((k, k)).astype(np.float32)
    return np.asarray(Image.fromarray((a * 255).astype(np.uint8)).resize((n, n), Image.BICUBIC), np.float32) / 255


def _pnoise(rng, n, k):
    """Тот же шум, но бесшовный: плитки пола стыкуются без видимых квадратов."""
    a = np.tile(rng.random((k, k)).astype(np.float32), (3, 3))
    big = np.asarray(Image.fromarray(a, 'F').resize((3 * n, 3 * n), Image.BICUBIC), np.float32)
    return big[n:2 * n, n:2 * n]


def atlas_img():
    rng = np.random.default_rng(5)
    pic = Image.new('RGB', (2048, 2048), (128, 128, 128))

    def put(j, img):
        pic.paste(img, (512 * (j % 4), 512 * (j // 4)))

    # 0 — стена из блоков (пустой зал): блоки 0,4×0,2 м, плитка = 2,4 м
    a = np.zeros((512, 512, 3), np.float32)
    bw, bh = 512 / 6, 512 / 12
    for j in range(12):
        for i in range(-1, 7):
            x0 = int(i * bw + (j % 2) * bw / 2); y0 = int(j * bh)
            v = .74 + .1 * rng.random()
            a[y0:y0 + int(bh), max(0, x0):max(0, x0 + int(bw))] = (v, v * .985, v * .955)
    a[np.arange(512) % int(bh) < 3] *= .62
    for j in range(12):
        for i in range(-1, 8):
            x = int(i * bw + (j % 2) * bw / 2)
            if 0 <= x < 510: a[int(j * bh):int((j + 1) * bh), x:x + 3] *= .62
    a *= (.82 + .3 * _noise(rng, 512, 9))[..., None]
    for k in range(9):                        # подтёки
        x = rng.integers(0, 512); w = rng.integers(6, 26)
        a[200 + rng.integers(0, 200):, x:x + w] *= .9
    put(0, Image.fromarray(np.clip(a * 255, 0, 255).astype(np.uint8)))

    # 1 — бетон после опалубки (колонны)
    a = np.ones((512, 512, 3), np.float32) * (.78, .77, .74)
    a *= (.86 + .22 * _noise(rng, 512, 7) + .08 * _noise(rng, 512, 40))[..., None]
    for x in (0, 170, 340): a[:, x:x + 2] *= .72
    for y in (128, 384):
        for x in (85, 255, 425):
            yy, xx = np.ogrid[:512, :512]; a[(yy - y) ** 2 + (xx - x) ** 2 < 36] *= .45
    put(1, Image.fromarray(np.clip(a * 255, 0, 255).astype(np.uint8)))

    # 3 — баннер «VOODOO · скоро открытие» (виниловая печать)
    b = Image.new('RGB', (512, 512), (236, 234, 228)); d = ImageDraw.Draw(b)
    d.rectangle((0, 0, 512, 150), fill=(18, 14, 22))
    d.text((256, 78), 'V O O D O O', font=font(58), anchor='mm', fill=(255, 64, 150))
    d.text((256, 255), 'СКОРО', font=font(96), anchor='mm', fill=(22, 20, 26))
    d.text((256, 370), 'ОТКРЫТИЕ', font=font(78), anchor='mm', fill=(22, 20, 26))
    d.text((256, 462), 'клуб · бар · сцена', font=font(30), anchor='mm', fill=(120, 116, 112))
    ba = np.asarray(b, np.float32) / 255
    ba *= (.9 + .12 * _noise(rng, 512, 6))[..., None]
    put(3, Image.fromarray(np.clip(ba * 255, 0, 255).astype(np.uint8)))

    # 5 — бетонный пол: пятна, затирка, трещины
    a = np.ones((512, 512, 3), np.float32) * (.6, .585, .56)
    a *= (.78 + .3 * _pnoise(rng, 512, 4) + .1 * _pnoise(rng, 512, 32))[..., None]
    im = Image.fromarray(np.clip(a * 255, 0, 255).astype(np.uint8)); d = ImageDraw.Draw(im)
    for k in range(3):
        p = [(rng.integers(150, 362), rng.integers(150, 362))]
        for q in range(7): p.append((p[-1][0] + rng.integers(-40, 40), p[-1][1] + rng.integers(-40, 40)))
        d.line(p, fill=(70, 66, 62), width=2)
    put(5, im)

    # 7 — «ВЫХОД»
    b = Image.new('RGB', (512, 512), (20, 210, 90)); d = ImageDraw.Draw(b)
    d.text((256, 256), 'ВЫХОД', font=font(110), anchor='mm', fill=(240, 255, 245))
    put(7, b)
    return pic


def led_tile(t):
    """Плитка 2 — LED-экран за диджеем: полосы, бегущие вниз, сетка модулей, пульс в долю."""
    b = t * BPM / 60
    y = np.linspace(0, 1, 512, dtype=np.float32)[:, None]
    x = np.linspace(0, 1, 512, dtype=np.float32)[None, :]
    band = .5 + .5 * np.sin((y * 3.2 - b * .5) * 2 * pi)
    band2 = .5 + .5 * np.sin((x * 1.3 + y * .6 + b * .25) * 2 * pi)
    pulse = .75 + .25 * max(0., cos(2 * pi * b)) ** 6
    r = (.35 + .65 * band) * pulse
    g = (.05 + .18 * band2 * band) * pulse
    bl = (.45 + .45 * band2) * pulse
    img = np.stack([r * np.ones_like(x), g * np.ones_like(x), bl * np.ones_like(x)], -1)
    grid = ((np.arange(512) % 64) < 3)
    img[grid] *= .25; img[:, grid] *= .25
    return np.clip(img * 255, 0, 255).astype(np.uint8)


# ---------- буквы неона ----------
def letter_paths(x0, yb, h=1.4, w=.88):
    """VOODOO: каждая буква — список ломаных (точки в плоскости xy)."""
    out, yc, yt = [], yb + h / 2, yb + h
    x = x0
    for ch in 'VOODOO':
        if ch == 'V':
            out.append([(x, yt), (x + w * .25, yc), (x + w / 2, yb), (x + w * .75, yc), (x + w, yt)])
        elif ch == 'O':
            a = np.linspace(0, 2 * pi, 30)
            out.append([(x + w / 2 + .46 * w * cos(q), yc + .49 * h * sin(q)) for q in a])
        else:
            a = np.linspace(pi / 2, -pi / 2, 16)[1:]
            p = [(x + .08, yb), (x + .08, yt), (x + .4, yt)] + [(x + .4 + .5 * cos(q), yc + .5 * h * sin(q)) for q in a] + [(x + .08, yb)]
            out.append(p)
        x += w + .22
    return out


# ---------- люди (силуэты на фоне сцены) ----------
SHO = {'m': .205, 'f': .182, 'd': .18}


def body_mesh(kind, col, hair='0c0909'):
    m = Mesh()
    leg, shoe, skin = col, '0b0a0c', '2a201e'
    if kind == 'd':
        m.tube([(0, .97, 0), (0, .75, 0), (0, .5, .0)], [.16, .2, .26], col, 4, 12, flat=((0, 0, 1), .7))
        for sx in (-1, 1):
            m.tube([(sx * .07, .55, 0), (sx * .075, .1, 0)], [.05, .036], skin, 4, 8)
            m.box((sx * .075, .04, -.04), (.07, .08, .2), shoe, 0, .02)
    else:
        for sx in (-1, 1):
            x = sx * (.095 if kind == 'm' else .085)
            m.tube([(x, .95, 0), (x * 1.04, .52, .01), (x * 1.06, .1, 0)], [.088, .062, .046], leg, 1, 8)
            m.box((x * 1.06, .045, -.05), (.1, .09, .26), shoe, 0, .03)
    w = 1.0 if kind == 'm' else .9
    m.tube([(0, .9, 0), (0, 1.03, 0), (0, 1.17, 0), (0, 1.33, 0), (0, 1.44, 0), (0, 1.5, 0)],
           [.16 * w, .148 * w, .15 * w, .195 * w, .2 * w, .1], col, 1, 12, flat=((0, 0, 1), .62))
    m.tube([(0, 1.47, 0), (0, 1.6, 0)], [.055, .05], skin, 1, 8)
    hy = [1.57, 1.6, 1.64, 1.69, 1.74, 1.78, 1.8]
    m.tube([(0, y, 0) for y in hy], [.012, .075, .094, .1, .093, .07, .012], skin, 1, 12)
    if kind != 'm':
        m.tube([(0, 1.79, .01), (0, 1.72, .07), (0, 1.55, .085), (0, 1.38, .075)], [.1, .105, .09, .05], hair, 1, 10)
    else:
        m.tube([(0, 1.725, .015), (0, 1.765, .006), (0, 1.792, 0), (0, 1.808, -.004), (0, 1.814, -.006)], [.101, .092, .068, .036, .004], hair, 1, 12)
    return m


def arm_mesh(col):
    m = Mesh()
    m.tube([(0, 0, 0), (0, -.29, .01), (0, -.55, .03), (0, -.63, .035), (0, -.7, .03)], [.052, .045, .036, .042, .012], col, 1, 8)
    return m


def crowd():
    rng = np.random.default_rng(11)
    P = []

    def ok(x, z, d=.48):
        for p in P:
            if (p['x'] - x) ** 2 + (p['z'] - z) ** 2 < d * d: return False
        for cz in CZ:
            for sx in (-1, 1):
                if abs(x - sx * CX) < .55 and abs(z - cz) < .55: return False
        return True

    def add(x, z, yaw, style, fg=False):
        kinds = 'mmfdmf'
        k = kinds[rng.integers(0, len(kinds))]
        cols = ['1a161c', '1e1618', '14181c', '221a20', '151518', '261c22', '18181e']
        P.append(dict(x=x, z=z, yaw=yaw, style=style, kind=k, col=cols[rng.integers(0, len(cols))],
                      h=(1.66 + .22 * rng.random()) if k == 'm' else (1.6 + .16 * rng.random()),
                      ph=rng.random() * 2 * pi, fg=fg))

    # танцпол: плотнее к сцене
    n = 0
    while n < 118:
        z = -4.6 - 18.4 * (1 - rng.random() ** 1.6)
        x = (rng.random() * 2 - 1) * (2.0 if rng.random() < .82 else 2.9)
        if ok(x, z):
            st = ['bob', 'bob', 'pump', 'hands', 'sway', 'pump'][rng.integers(0, 6)]
            add(x, z, (rng.random() - .5) * .9, st); n += 1
    # у бара (лицом к стойке) и у диванов
    for z in np.linspace(-7, -19.5, 9):
        x = 3.22 + rng.random() * .12; zz = z + rng.random() * .5
        if ok(x, zz, .4): add(x, zz, -pi / 2 + (rng.random() - .5) * .8, 'bar')
    for z in np.linspace(-8, -20, 6):
        x = -3.35 - rng.random() * .3; zz = z + rng.random()
        if ok(x, zz, .4): add(x, zz, (rng.random() - .5) * 2.4, 'sway')
    # передний край танцпола — плотнее, чтобы толпа стояла стеной, а не «ногами»
    n = 0
    while n < 40:
        z = -3.4 - 7.6 * rng.random(); x = (rng.random() * 2 - 1) * 2.05
        if rng.random() > min(1., max(0., (-z - 3.4) / 5.5)) ** 1.5: continue
        if ok(x, z, .42):
            add(x, z, (rng.random() - .5) * .9, ['bob', 'bob', 'pump', 'sway', 'hands'][rng.integers(0, 5)]); n += 1
    return P


CROWD = crowd()
DJ = dict(x=0., z=-25.75, yaw=pi, kind='m', col='121015', h=1.82, ph=0., style='dj', fg=False)
LONE = dict(x=.62, z=-16.9, yaw=.08, kind='m', col='1c1c22', h=1.83, ph=0., style='lone', fg=False)


def person_parts(p, t, base_y=0.):
    """Матрицы тела и рук на момент t."""
    b = t * BPM / 60 + p['ph'] / (2 * pi)
    st, k = p['style'], p['h'] / 1.8
    bob = sway = 0.
    ar = al = (0., .12)          # (вперёд, в сторону) для правой/левой руки
    if st in ('bob', 'pump', 'hands', 'sway'):
        bob = .035 * abs(sin(pi * b))
    if st == 'sway':
        sway = .14 * sin(pi * b)
    if st == 'pump':
        ar = (.25, 2.55 + .3 * sin(2 * pi * b)); al = (.15, .18)
    if st == 'hands':
        q = .22 * sin(2 * pi * b)
        ar = (.15, 2.6 + q); al = (.15, 2.6 - q)
    if st == 'bar':
        ar = (.9, .1); al = (.2, .15)
    if st == 'dj':
        ar = (1.15, .2); al = (.4 + .9 * max(0, sin(pi * b * .5)) ** 8, .3 + 2.2 * max(0, sin(pi * b * .5)) ** 8)
    if st == 'lone':
        ar = (-.1, .08); al = (-.1, .08)
        bob = .004 * sin(t * 1.6)
    M = T((p['x'], base_y + bob, p['z'])) @ Rot(0, p['yaw'] + sway, 0) @ S(k)
    so = SHO[p['kind']]
    Mr = M @ T((so, 1.43, 0)) @ Rot(0, 0, ar[1]) @ Rot(-ar[0], 0, 0)
    Ml = M @ T((-so, 1.43, 0)) @ Rot(0, 0, -al[1]) @ Rot(-al[0], 0, 0)
    return M, Mr, Ml


# ---------- сборка зала ----------
def floor_full():
    m = Mesh(); m.box((0, -.1, -10.5), (2 * XW, .2, 35), '16141b', 8); return m


def floor_empty():
    m = Mesh(); m.box((0, -.11, -10.5), (2 * XW, .2, 35), '4c4945', 8)
    for z in np.arange(7, ZE - .1, -2.8):
        for x in np.arange(-XW, XW - .1, 2.8):
            m.panel((x + 1.4, 0, z - 1.4), (2.8, 0, 0), (0, 0, -2.8), 'ffffff', 8, 5)
    return m


def shell(m, full):
    b = m.box
    wall, ceil, beam, colc = ('120d16', '08070b', '0d0b11', '15121b') if full else ('8c877e', '3a3835', '77726b', '8e897f')
    for sx in (-1, 1):
        b((sx * (XW + .1), HC / 2, -10.5), (.2, HC, 35), wall, 4 if full else 6)
    b((0, HC + .1, -10.5), (2 * XW, .2, 35), ceil, 6)
    b((0, HC / 2, ZE - .15), (2 * XW, HC, .3), '0a080d' if full else '8a857c', 6)
    for z in CZ + [1.4, -20.6, -25.2]:
        b((0, HC - .22, z), (2 * XW, .44, .42), beam, 6 if full else 2)
    for cz in CZ:
        for sx in (-1, 1):
            b((sx * CX, HC / 2, cz), (CS, HC, CS), colc, 0 if full else 2, .02)
            if not full:
                for (p, u) in [((sx * CX, 0, cz + CS / 2 + .004), (CS, 0, 0)), ((sx * CX, 0, cz - CS / 2 - .004), (CS, 0, 0)),
                               ((sx * (CX - CS / 2 - .004), 0, cz), (0, 0, CS)), ((sx * (CX + CS / 2 + .004), 0, cz), (0, 0, CS))]:
                    for y0 in (0, 2.07, 4.14):
                        m.panel((p[0], y0 + 1.035, p[2]), u, (0, 2.07, 0), 'ffffff', 2, 1)
    if full:
        for sx in (-1, 1):                     # мягкие панели на стенах — рёбра ловят свет
            for z in np.arange(6.6, ZE, -.62):
                b((sx * (XW - .03), HC / 2 - .3, z), (.06, HC - 1.0, .15), '1d1622', 4, .02)
    else:
        for sx in (-1, 1):
            for z in np.arange(7, ZE - .1, -2.4):
                for y0 in (0, 2.4, 4.8):
                    m.panel((sx * (XW - .005), y0 + 1.2, z - 1.2), (0, 0, 2.4), (0, 2.4, 0), 'ffffff', 6, 0)
        for x in np.arange(-XW, XW - .1, 2.4):
            for y0 in (0, 2.4, 4.8):
                m.panel((x + 1.2, y0 + 1.2, ZE + .006), (2.4, 0, 0), (0, 2.4, 0), 'ffffff', 6, 0)


def room_full():
    m = Mesh(); b = m.box
    shell(m, True)
    # сцена, колонки, пульт
    b((0, .375, (ZS + ZE) / 2), (8.6, .75, ZE - ZS if ZE > ZS else ZS - ZE), '100d14', 0)
    for sx in (-1, 1):
        b((sx * 4.25, 1.35, -24.9), (1.05, 2.7, .95), '09090b', 0, .02)
        b((sx * 4.25, 3.05, -24.9), (.9, .65, .85), '0b0b0e', 0, .02)
    b((0, .75 + .56, -25.15), (2.7, 1.12, .85), '0c0a10', 0, .03)
    b((0, 3.95, ZE + .04), (8.0, .14, .05), '0a090c', 0)       # рама экрана
    b((0, 1.15, ZE + .04), (8.0, .14, .05), '0a090c', 0)
    # фермы с головами
    for zt in (-8.5, -14.0, -19.5):
        for y in (5.45, 5.2):
            m.tube([(-2.4, y, zt), (2.4, y, zt)], .03, '1a1a1f', 0, 6)
        for x in np.linspace(-2.3, 2.3, 13):
            m.tube([(x, 5.2, zt), (x + .19, 5.45, zt)], .012, '1a1a1f', 0, 5)
        for x in (-1.4, 1.4):
            b((x, 5.07, zt), (.3, .16, .3), '111015', 0, .03)
            m.tube([(x, 4.98, zt), (x, 4.9, zt)], [.1, .09], '0e0d11', 0, 12)
        for x in (-2.4, 2.4):
            m.tube([(x, 5.45, zt), (x, HC - .44, zt)], .02, '1a1a1f', 0, 5)
    # бар справа
    b((3.92, .56, -12.75), (.75, 1.12, 13.5), '24150e', 1, .02)
    b((3.9, 1.135, -12.75), (.86, .04, 13.6), 'c08a4c', 3, .01)
    m.tube([(3.46, .22, -6.0), (3.46, .22, -19.5)], .022, 'b9864e', 3, 8)
    for y in (1.45, 2.0, 2.55):
        b((5.3, y, -12.75), (.34, .035, 13.4), 'b98652', 3)
    rng = np.random.default_rng(3)
    for y in (1.47, 2.02, 2.57):
        for z in np.arange(-6.2, -19.4, -.16):
            hh = .26 + .08 * rng.random(); x = 5.24 + .06 * rng.random()
            c = ['1a0d06', '2a1408', '0d1408', '3a2010'][rng.integers(0, 4)]
            m.tube([(x, y, z), (x, y + hh * .62, z), (x, y + hh * .72, z), (x, y + hh * .86, z), (x, y + hh, z)],
                   [.036, .038, .03, .014, .013], c, 0, 9)
    # диваны слева
    for zc in (-7.0, -11.4, -15.8, -20.2):
        b((-5.2, .75, zc), (.5, 1.1, 2.6), '3a0b18', 4, .08)
        b((-4.85, .24, zc), (.9, .48, 2.6), '4a0f1f', 4, .06)
        x = -3.78
        m.tube([(x, 0, zc), (x, .55, zc)], .035, '151015', 0, 8)
        m.tube([(x, .53, zc), (x, .56, zc)], .33, '1a1418', 1, 24)
    return m


def neon_full():
    m = Mesh()
    for path in letter_paths(-3.19, 4.32):
        m.tube([(x, y, ZE + .12) for x, y in path], .046, 'ff3d8f', 15, 8)
    return m


def strips_full():
    """Свет, который гаснет по рубильнику: неон колонн, линии на потолке, бар, пульт, край сцены, лампы диванов."""
    parts = {}
    m = Mesh()
    for cz in CZ:
        for sx in (-1, 1):
            for dz in (-.27, .27):
                m.box((sx * (CX - CS / 2 - .01), 3.0, cz + dz), (.03, 5.4, .03), 'ff2f8e', 13)
    parts['colnF'] = m
    m = Mesh()
    for sx in (-1, 1):
        m.box((sx * 1.25, HC - .5, -10.6), (.05, .03, 34.6), '4fd8ff', 12)
    parts['ceilF'] = m
    m = Mesh()
    m.box((5.5, 2.0, -12.75), (.02, 1.7, 13.4), 'ff9440', 11)
    m.box((3.53, .07, -12.75), (.02, .03, 13.4), 'ff8a30', 13)
    m.box((0, .73, ZS + .012), (8.6, .03, .02), '3fe0ff', 12)
    m.box((0, .82, -24.71), (2.6, .03, .02), '3fe0ff', 13)
    m.box((0, 1.86, -24.71), (2.6, .03, .02), '3fe0ff', 13)
    for zc in (-7.0, -11.4, -15.8, -20.2):
        m.tube([(-3.78, .6, zc), (-3.78, .78, zc)], [.12, .07], 'ffb060', 12, 16)
    parts['warmF'] = m
    m = Mesh()                                   # огни дорожки на полу и линзы голов
    for z in np.arange(2.4, -23.2, -1.15):
        for sx in (-1, 1):
            m.box((sx * .95, .006, z), (.07, .012, .15), 'ffb070', 14)
    for zt in (-8.5, -14.0, -19.5):
        for x in (-1.4, 1.4):
            m.tube([(x, 4.905, zt), (x, 4.9, zt)], .075, 'fff0ff', 15, 16)
    parts['dotsF'] = m
    m = Mesh()
    m.panel((0, 2.55, ZE + .07), (7.8, 0, 0), (0, 2.7, 0), 'ffffff', 11, 2)
    parts['ledF'] = m
    m = Mesh()
    m.panel((-4.45, 3.3, ZE + .07), (.62, 0, 0), (0, .26, 0), 'ffffff', 11, 7)
    parts['exitF'] = m
    return parts


def sheet(m, x0, x1, y0, y1, z, amp=.08, seed=1, col='aab4b8', nx=14, ny=26):
    rng = np.random.default_rng(seed)
    fx = rng.random(3) * 2 + 2; ph = rng.random(3) * 6
    X = np.linspace(x0, x1, nx)[None, :].repeat(ny, 0)
    Y = np.linspace(y1, y0, ny)[:, None].repeat(nx, 1)
    u = (X - x0) / (x1 - x0); v = (y1 - Y) / (y1 - y0)
    Z = z + amp * (np.sin(u * fx[0] * pi + ph[0]) * (.4 + .9 * v) + .5 * np.sin(u * fx[1] * 2 * pi + ph[1]) * v * v)
    X = X + .06 * np.sin(v * 5 + ph[2]) * u
    m.grid(np.stack([X, Y, Z], -1), col, 4)


def room_empty():
    m = Mesh(); b = m.box
    shell(m, False)
    # потолок: короб вентиляции, лоток с кабелем, свисающие провода
    m.tube([(-1.6, 5.45, 6.5), (-1.6, 5.45, ZE + .4)], .32, '8f959b', 3, 16)
    for z in np.arange(5, ZE, -3.0):
        m.tube([(-1.6, 5.45, z), (-1.6, 5.45, z - .08)], .335, '6d7277', 3, 16)
        m.tube([(-1.6, 5.77, z), (-1.6, HC, z)], .012, '303236', 0, 4)
    b((1.9, 5.72, -10.6), (.42, .06, 34.6), '6c6e72', 0)
    for dx in (-.12, -.04, .05, .13):
        m.tube([(1.9 + dx, 5.77, 6.8), (1.9 + dx, 5.77, ZE + .3)], .014, '18181a', 0, 5)
    rng = np.random.default_rng(9)
    for k in range(7):
        x = (rng.random() * 2 - 1) * 4; z0 = 4 - k * 4.4; L = 1.6 + rng.random() * 1.6
        m.tube([(x, 5.75, z0), (x + .1, 5.75 - L * .45, z0 - L * .3), (x + .2, 5.75 - L * .2, z0 - L * .7), (x + .25, 5.75, z0 - L)], .011, '111113', 0, 4, 24)
    # стойка бара — голые блоки
    b((3.92, .5, -12.75), (.7, 1.0, 13.5), '6f6a62', 2)
    for z in np.arange(-6.4, -19.4, -1.3):
        b((5.5, 2.3, z), (.2, .05, .05), '3a3b3e', 0)
    # мешки, лестница, поддоны, гипсокартон, вёдра, катушка
    for i in range(14):
        r = i // 6
        b((-3.6 + (i % 6) * .02 + (r % 2) * .18, .1 + r * .19, -9.0 - (i % 6) * .48), (.42, .18, .62), 'b6aa95', 4, .06, R(0, .08 * (i % 3), 0))
    for x, z, a in [(-1.25, -12.7, .0)]:
        for sx in (-1, 1):
            m.tube([(x + sx * .22, 0, z - .45), (x + sx * .17, 1.95, z)], .02, 'a7a9ad', 3, 6)
            m.tube([(x + sx * .22, 0, z + .45), (x + sx * .17, 1.95, z)], .02, 'a7a9ad', 3, 6)
        for k in range(6):
            y = .3 + k * .3; f = y / 1.95
            m.tube([(x - .2 * (1 - f * .2), y, z - .45 * (1 - f)), (x + .2 * (1 - f * .2), y, z - .45 * (1 - f))], .012, '9a9ca0', 3, 5)
    for k in range(4):
        y = .07 + k * .15
        for dx in (-.55, 0, .55):
            b((-1.6 + dx, y, -25.2), (.12, .1, 1.2), '7d6a4c', 6)
        b((-1.6, y + .06, -25.2), (1.2, .025, 1.2), '8a7656', 6)
    for k in range(9):
        b((2.9 + k * .02, .03 + k * .026, -25.8), (1.2, .025, 2.4), 'd6d2ca', 4, 0, R(0, .02 * k, 0))
    for k in range(5):
        b((3.85 - k * .05, 1.2, ZE + .45 + k * .03), (1.2, 2.4, .013), 'd8d4cc', 4, 0, R(-.16, 0, 0))
    for x, z, c in [(1.4, -10.2, 'c8c4bc'), (1.7, -10.5, 'd0682a'), (-2.0, -18.4, 'c8c4bc')]:
        m.tube([(x, 0, z), (x, .36, z)], [.13, .16], c, 4, 16)
    m.tube([(-3.4, .45, -19.6), (-3.4, .45, -19.95)], .45, '6d5236', 6, 24)
    # плёнка
    sheet(m, -5.5, -2.78, .25, 5.9, -7.15, .1, 3)
    sheet(m, 2.78, 5.5, .3, 5.9, -16.0, .12, 5)
    sheet(m, -1.95, -.62, .35, 5.9, -4.35, .07, 8, 'b8c1c5', 10, 26)
    # мёртвые буквы, одна «О» висит криво, под ними баннер
    paths = letter_paths(-3.19, 4.32)
    for i, path in enumerate(paths):
        p = np.array([(x, y, ZE + .12) for x, y in path])
        if i == 5:
            pv = p[np.argmax(p[:, 1] - p[:, 0] * .2)]
            p = (p - pv) @ R(0, 0, -.42).T + pv + (0, -.12, .02)
        m.tube(p, .042, '585a60', 3, 8)
    m.panel((0, 2.55, ZE + .05), (5.0, -.18, 0), (0, 2.5, .02), 'f4f2ec', 4, 3)
    # прожектор на треноге (корпус; стекло — отдельно)
    hx, hz = FL_HEAD[0], FL_HEAD[2]
    for a in (0, 2.1, 4.2):
        m.tube([(hx, 1.0, hz), (hx + .55 * cos(a), 0, hz + .55 * sin(a))], .015, '1c1c1f', 0, 5)
    m.tube([(hx, .95, hz), (hx, FL_HEAD[1] - .15, hz)], .02, '1c1c1f', 0, 5)
    Rf = fl_rot()
    m.box(FL_HEAD, (.42, .34, .2), 'b9902f', 1, .03, Rf)
    m.box(np.array(FL_HEAD) + Rf @ (0, 0, -.11), (.44, .36, .03), '242426', 0, .01, Rf)
    # мусор
    for j in range(170):
        x, y, z = rng.uniform([-4.8, .01, -26], [4.8, .08, 2])
        b((x, .012, z), (y * 1.8, y, y * .9), '77706a', 6, 0, R(y, z, .2))
    return m


FL_HEAD = (2.25, 1.72, -20.3)
FL_AIM = (-2.7, .05, -6.4)


def fl_rot():
    d = nrm(np.array(FL_AIM) - FL_HEAD)          # корпус смотрит −z локально
    z = -d; x = nrm(np.cross([0, 1, 0], z)); y = np.cross(z, x)
    return np.stack([x, y, z], 1)


def flood_lens():
    m = Mesh(); Rf = fl_rot()
    m.box(np.array(FL_HEAD) + Rf @ (0, 0, -.125), (.36, .28, .012), 'fff2d8', 15, 0, Rf)
    return m


BULBS = [(-.25, -2.4, 2.75), (.35, -9.6, 2.6), (-.45, -14.6, 2.85), (.2, -21.5, 2.5)]   # x, z, длина провода
FLUO = [(.95, -6.2), (-.4, -13.4), (.9, -20.0)]


def bulb_mesh(L):
    m = Mesh()
    m.tube([(0, 0, 0), (0, -L + .1, 0)], .008, '141416', 0, 4)
    m.tube([(0, -L + .12, 0), (0, -L + .04, 0)], [.025, .022], '1e1e20', 0, 8)
    m.tube([(0, -L + .05, 0), (0, -L + .02, 0), (0, -L - .03, 0), (0, -L - .08, 0), (0, -L - .1, 0)], [.02, .035, .05, .04, .006], 'ffd9a0', 14, 12)
    return m


def fluo_mesh(i):
    m = Mesh(); x, z = FLUO[i]
    m.box((x, 5.42, z), (.22, .06, 1.34), '5a5c60', 0, .01)
    m.tube([(x, 5.38, z - .62), (x, 5.38, z + .62)], .018, 'e6f4ff', 13, 8)
    m.tube([(x, 5.45, z - .5), (x, HC - .44, z - .5)], .006, '202024', 0, 4)
    m.tube([(x, 5.45, z + .5), (x, HC - .44, z + .5)], .006, '202024', 0, 4)
    return m


def meshes():
    """Все сетки сцены: имя → Mesh. Люди — по одной сетке на тип и цвет, руки общие."""
    M = {'floorF': floor_full(), 'floorE': floor_empty(), 'roomF': room_full(), 'neonF': neon_full(),
         'roomE': room_empty(), 'floodL': flood_lens()}
    M.update(strips_full())
    for i, (x, z, L) in enumerate(BULBS): M[f'bulb{i}'] = bulb_mesh(L)
    for i in range(len(FLUO)): M[f'fluo{i}'] = fluo_mesh(i)
    seen = {}
    for p in CROWD + [DJ, LONE]:
        key = f"body_{p['kind']}_{p['col']}"
        if key not in seen: seen[key] = body_mesh(p['kind'], p['col'])
        p['mesh'] = key
        ak = f"arm_{p['col']}"
        if ak not in seen: seen[ak] = arm_mesh(p['col'])
        p['arm'] = ak
    M.update(seen)
    return M


def aliases():
    """Имена частей-людей → сетка (для движка с одной сеткой на много экземпляров)."""
    a = {}
    for i, p in enumerate(CROWD + [DJ, LONE]):
        a[f'pb{i}'] = p['mesh']; a[f'pr{i}'] = p['arm']; a[f'pl{i}'] = p['arm']
    return a


# ---------- время ----------
def flick(t, t0, pat):
    """Мигание при включении: pat — пары (длительность, уровень)."""
    if t < t0: return 0.
    u = t - t0
    for d, v in pat:
        if u < d: return v
        u -= d
    return 1.


def cam(t):
    u = t / DUR
    z = 3.0 - 8.2 * u
    x = -.36 + .5 * u + .02 * sin(1.7 * t)
    k = sm(t, 0., 5.2)
    y = 2.55 - .72 * k + .012 * sin(2.3 * t + 1)
    tgt = (.28 * u - .06, -.4 + 2.2 * k, -60.)
    fov = 64. - 3.0 * u
    roll = .006 * sin(.9 * t)
    return np.array((x, y, z)), np.array(tgt), fov, roll


def bulb_pos(i, t):
    x, z, L = BULBS[i]
    a = .045 * sin(t * 1.87 + i * 1.3); b2 = .03 * sin(t * 1.4 + i)
    return T((x, HC, z)) @ Rot(b2, 0, a), (T((x, HC, z)) @ Rot(b2, 0, a) @ np.array([0, -L - .04, 0, 1]))[:3]


def state(t):
    """Всё на момент t: камера, части {имя: (матрица, множитель свечения)}, проходы света, объёмный свет, дымка."""
    eye, tgt, fov, roll = cam(t)
    full = t < T_CUT
    I = np.eye(4)
    parts, passes, vol = {}, [], []
    b = t * BPM / 60
    if full:
        kF = 1.
        parts.update({'floorF': (I, 1), 'roomF': (I, 1), 'neonF': (I, 1), 'colnF': (I, 1), 'ceilF': (I, 1),
                      'warmF': (I, 1), 'ledF': (I, 1), 'exitF': (I, 1), 'dotsF': (I, 1)})
        for i, p in enumerate(CROWD + [DJ]):
            Mb, Mr, Ml = person_parts(p, t, .75 if p is DJ else 0.)
            parts[f'pb{i}'] = (Mb, 1); parts[f'pr{i}'] = (Mr, 1); parts[f'pl{i}'] = (Ml, 1)
        pulse = .8 + .2 * max(0., cos(2 * pi * b)) ** 4
        passes.append(dict(key=(0, 3.75, -25.9), focus=(0, .9, -12.), cone=110, light=MAG * 110 * pulse,
                           tint=c3(.045, .022, .07), fill=c3(.1, .24, .34) * 1.6, emk=1, envk=1))
        passes.append(dict(key=(0, 5.55, -11.), focus=(0, 0, -11.01), cone=150, light=CYN * 16, emk=0, envk=0))
        for j, (x, zt) in enumerate([(-1.4, -8.5), (1.4, -8.5), (-1.4, -14.), (1.4, -14.), (-1.4, -19.5), (1.4, -19.5)]):
            ph = j * 1.7
            aim = np.array((x * .45 + 1.5 * sin(.85 * t + ph), 0., zt - (1.2 if j < 2 else 0.) + 2.4 * cos(.6 * t + ph * 1.3)))
            if j == 0: aim = np.array((1.1 * sin(.9 * t + .6), 0., -4.1 + 1.0 * cos(.7 * t)))
            key = np.array((x, 4.93, zt)); d = nrm(aim - key)
            col = [MAG, CYN, LAV][j % 3]
            pj = .85 + .15 * max(0., cos(2 * pi * (b + j * .25))) ** 6
            passes.append(dict(key=key, focus=aim, cone=24, sdir=d, sc0=cos(radians(9.5)), sc1=cos(radians(5.)),
                               light=col * 150 * pj, emk=0, envk=0))
            vol.append(dict(pos=key, dir=d, c0=cos(radians(9.5)), c1=cos(radians(5.)), col=col * 150 * pj, k=2.4))
        passes.append(dict(key=(4.35, 3.0, -12.75), focus=(4.35, 0, -12.74), cone=150, light=AMB * 9, emk=0, envk=0))
        vol.append(dict(pos=np.array((0, 3.75, -25.9)), dir=nrm((0, -.2, 1)), c0=-2, c1=-1.9, col=MAG * 110 * pulse, k=.05))
        fog = dict(sigma=.036, col=c3(.03, .011, .046), dust=.5, exp=1.45)
    else:
        parts.update({'floorE': (I, 1), 'roomE': (I, 1)})
        # рубильник: всё гаснет, буквы ещё раз вспыхивают, потом лампы по очереди
        if t < T_DARK1:
            kF = 0.
            parts.update({'floorF': (I, 1), 'roomF': (I, 1), 'exitF': (I, 1)})
            parts.pop('floorE'); parts.pop('roomE')
            nf = .42 if abs(t - 3.70) < .02 else (.18 if abs(t - 3.77) < .02 else 0.)
            parts['neonF'] = (I, nf)
            for i, p in enumerate(CROWD + [DJ]):
                Mb, Mr, Ml = person_parts(p, T_CUT, .75 if p is DJ else 0.)
                parts[f'pb{i}'] = (Mb, 1); parts[f'pr{i}'] = (Mr, 1); parts[f'pl{i}'] = (Ml, 1)
            passes.append(dict(key=(0, 3.75, -25.9), focus=(0, .9, -12.), cone=110, light=MAG * 0., tint=c3(0, 0, 0), fill=c3(0, 0, 0), emk=1, envk=1))
            fog = dict(sigma=.036, col=c3(0, 0, 0), dust=0., exp=1.)
            return dict(eye=eye, tgt=tgt, fov=fov, roll=roll, full=True, parts=parts, passes=passes, vol=vol, fog=fog, t=t, dark=True)
        on = [flick(t, T_DARK1 + .19 * i, [(.033, 1), (.067, 0), (.034, .5)]) for i in range(4)]
        fl = flick(t, 5.05, [(.034, 1.35), (.034, 1.15)])
        fo = [flick(t, 4.85, [(.034, 1), (.1, 0), (.034, .7), (.067, 0)]),
              flick(t, 5.0, [(.034, .6), (.067, 0), (.034, 1), (.17, 0), (.034, 1)]),
              .0 if t < 6.2 else (1. if 6.27 < t < 6.33 or 7.1 < t < 7.14 else 0.)]
        for i in range(4):
            Mb, bp = bulb_pos(i, t)
            parts[f'bulb{i}'] = (Mb, on[i])
            passes.append(dict(key=bp, focus=(bp[0] + .01, 0, bp[2] + .01), cone=125, light=WARM * 2.6 * on[i], emk=0, envk=0, near=.25))
            vol.append(dict(pos=bp, dir=c3(0, -1, 0), c0=-2, c1=-1.9, col=WARM * 2.6 * on[i], k=.45))
        for i in range(3): parts[f'fluo{i}'] = (I, fo[i])
        if fo[0] + fo[1] > 0:
            passes.append(dict(key=(.3, 5.25, -10.), focus=(.3, 0, -9.99), cone=140, light=COLD * 3.2 * (fo[0] + fo[1]) / 2, emk=0, envk=0))
        parts['floodL'] = (I, fl)
        Mb, Mr, Ml = person_parts(LONE, t)
        n = len(CROWD) + 1
        parts[f'pb{n}'] = (Mb, 1); parts[f'pr{n}'] = (Mr, 1); parts[f'pl{n}'] = (Ml, 1)
        Rf = fl_rot(); key = np.array(FL_HEAD) + Rf @ (0, 0, -.3); d = nrm(np.array(FL_AIM) - key)
        amb = .25 + .25 * sum(on) / 4 + .5 * fl + .25 * (fo[0] + fo[1]) / 2
        passes.insert(0, dict(key=key, focus=FL_AIM, cone=74, sdir=d, sc0=cos(radians(34)), sc1=cos(radians(19)),
                              light=FLOOD * 30 * fl, tint=c3(.045, .05, .06) * amb, fill=c3(.03, .036, .046) * amb, emk=1, envk=1))
        for ps in passes: ps['fspec'] = .085
        vol.append(dict(pos=key, dir=d, c0=cos(radians(34)), c1=cos(radians(19)), col=FLOOD * 30 * fl, k=.25))
        fog = dict(sigma=.028, col=c3(.028, .032, .038) * amb, dust=1., exp=1.)
    return dict(eye=eye, tgt=tgt, fov=fov, roll=roll, full=full, parts=parts, passes=passes, vol=vol, fog=fog, t=t, dark=False)

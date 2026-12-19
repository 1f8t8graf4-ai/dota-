"""Условная ночная Москва 2012 года: проспект под дождём.

Проспект идёт вдоль +Y. Восемь полос, тротуары, сталинские дома,
фонари, троллейбусные провода, перекрёсток со светофором, вывески,
высотка в конце проспекта, поток машин и прохожие с зонтами.
"""

import bpy, math, random, os
from math import pi, radians
from mathutils import Vector
import vol
from vol import D, NB, material, simple, emissive, k2rgb, box, cyl, cone, sphere, tube, text, obj, coll

HERE = os.path.dirname(os.path.abspath(__file__))
FONT_BOLD = "/usr/share/fonts/opentype/inter/Inter-Bold.otf"
FONT_BLACK = "/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf"

RW = 15.0      # половина ширины проезжей части
SW = 7.0       # тротуар
FX = RW + SW   # линия фасадов
Y0, Y1 = -90.0, 1000.0
LAMP = k2rgb(3100)
SODIUM = k2rgb(2200)


# ---------------------------------------------------------------- материалы

def m_asphalt(name="Асфальт мокрый", wet=1.0, tile=None):
    m, nb, out = material(name)
    P, _ = nb.geo()
    pud, _ = nb.noise(P, scale=0.055, detail=3, rough=0.55)
    pud2, _ = nb.noise(P, scale=0.6, detail=2, rough=0.5)
    puddle = nb.mul(nb.smooth(0.55, 0.62, nb.add(pud, nb.mul(pud2, 0.10))), wet)
    grain, _ = nb.noise(P, scale=38, detail=4, rough=0.7)
    blot, _ = nb.noise(P, scale=1.4, detail=3, rough=0.6)
    base = nb.ramp(nb.add(nb.mul(grain, 0.5), nb.mul(blot, 0.5)),
                   [(0.3, (0.018, 0.018, 0.02)), (0.7, (0.045, 0.044, 0.046))])
    if tile:
        br = nb.new("ShaderNodeTexBrick")
        nb.put(br.inputs["Vector"], P)
        nb.put(br.inputs["Scale"], 1.0 / tile)
        nb.put(br.inputs["Mortar Size"], 0.012)
        nb.put(br.inputs["Color1"], (0.09, 0.088, 0.085))
        nb.put(br.inputs["Color2"], (0.06, 0.06, 0.062))
        nb.put(br.inputs["Mortar"], (0.02, 0.02, 0.02))
        base = br.outputs["Color"]
    base = nb.mixc(nb.mul(puddle, 0.55), base, (0.006, 0.006, 0.008))
    damp, _ = nb.noise(P, scale=0.35, detail=3, rough=0.6)
    rough = nb.lerp(puddle, nb.lerp(wet, 0.6, nb.rng(damp, 0.3, 0.7, 0.18, 0.42)), 0.02)
    bump = nb.new("ShaderNodeBump")
    nb.put(bump.inputs["Strength"], nb.mul(nb.sub(1.0, puddle), 0.35))
    nb.put(bump.inputs["Distance"], 0.02)
    nb.put(bump.inputs["Height"], grain)
    s = nb.bsdf(base=base, rough=rough, normal=bump.outputs["Normal"], spec=0.6)
    nb.L.new(s, out.inputs[0])
    return m


def m_facade(name, wall, win_w=3.0, flr=3.3, ground=5.2, lit=0.32, glow=0.0, frame=(0.55, 0.53, 0.5),
             shop=0.65, emis=1.0):
    """Фасад: окна по сетке, у каждого окна свой случайный свет."""
    m, nb, out = material(name)
    P, Nn = nb.geo()
    px, py, pz = nb.sep(P)
    nx, ny, nz = nb.sep(Nn)
    rnd, _, _ = nb.objinfo()
    isx = nb.gt(nb.m("ABSOLUTE", nx), 0.5)
    u = nb.lerp(isx, px, py)
    roof = nb.gt(nz, 0.6)
    v = nb.sub(pz, ground)
    uw = nb.m("DIVIDE", u, win_w)
    vh = nb.m("DIVIDE", v, flr)
    col_ = nb.m("FLOOR", uw)
    row = nb.m("FLOOR", vh)
    fu = nb.m("FRACT", uw)
    fv = nb.m("FRACT", vh)
    r1, rc = nb.white(nb.comb(col_, row, nb.mul(rnd, 977.0)))
    r2, r3, r4 = nb.sep(rc)

    def rect(a, b0, b1, x, y):
        k = nb.mul(nb.gt(x, a), nb.lt(x, 1 - a))
        return nb.mul(k, nb.mul(nb.gt(y, b0), nb.lt(y, b1)))

    above = nb.gt(v, 0.25)
    win = nb.mul(rect(0.27, 0.24, 0.84, fu, fv), above)
    frm = nb.mul(nb.sub(rect(0.235, 0.2, 0.88, fu, fv), rect(0.27, 0.24, 0.84, fu, fv)), above)
    fl, _ = nb.white(nb.comb(row, nb.mul(rnd, 331.0), 5.0))
    floor_on = nb.gt(fl, 0.22)
    litk = nb.mul(nb.lt(r1, nb.add(lit, nb.mul(nb.sub(rnd, 0.5), 0.3))), floor_on)
    tint = nb.ramp(r2, [(0.0, k2rgb(2600)), (0.38, k2rgb(3100)), (0.55, (1.0, 0.5, 0.28)), (0.66, k2rgb(2200)),
                        (0.8, k2rgb(4300)), (0.93, (0.32, 0.5, 1.0))], mode="CONSTANT")
    curtain = nb.add(0.45, nb.mul(0.55, nb.smooth(0.15, 0.95, fv)))
    bright = nb.add(0.25, nb.mul(nb.mul(r3, r3), 3.2))
    estr = nb.mul(nb.mul(nb.mul(win, litk), bright), nb.mul(curtain, emis))
    # витрины первого этажа: широкие, светятся чаще
    gw = nb.m("DIVIDE", u, 6.5)
    gfu = nb.m("FRACT", gw)
    gr1, grc = nb.white(nb.comb(nb.m("FLOOR", gw), -7.0, nb.mul(rnd, 911.0)))
    gr2, gr3, _ = nb.sep(grc)
    gv = nb.m("DIVIDE", pz, ground)
    shopwin = nb.mul(nb.mul(nb.gt(gfu, 0.08), nb.lt(gfu, 0.92)), nb.mul(nb.gt(gv, 0.08), nb.lt(gv, 0.72)))
    # витрина: импосты, полки и товар внутри, свет сверху — а не белый прямоугольник
    mull = nb.gt(nb.m("FRACT", nb.m("DIVIDE", u, 1.6)), 0.06)
    shelf = nb.add(0.35, nb.mul(0.65, nb.gt(nb.m("FRACT", nb.m("DIVIDE", pz, 0.55)), 0.18)))
    goods, _ = nb.noise(nb.vm("MULTIPLY", P, (2.2, 2.2, 6.0)), scale=1.0, detail=2)
    inside = nb.mul(nb.mul(mull, shelf), nb.add(0.45, nb.mul(goods, 0.9)))
    toplight = nb.rng(gv, 0.08, 0.72, 0.55, 1.0)
    shoplit = nb.mul(shopwin, nb.lt(gr1, shop))
    stint = nb.ramp(gr2, [(0.0, k2rgb(3000)), (0.5, k2rgb(4500)), (0.8, (1.0, 0.85, 0.6))], mode="CONSTANT")
    sstr = nb.mul(nb.mul(shoplit, nb.add(0.25, nb.mul(gr3, 0.7))), nb.mul(inside, toplight))
    # стена с грязью и подтёками
    dirt, _ = nb.noise(P, scale=0.35, detail=5, rough=0.6)
    streak, _ = nb.noise(nb.vm("MULTIPLY", P, (3.0, 3.0, 0.15)), scale=1.0, detail=3)
    wallc = nb.scale(wall, nb.add(0.72, nb.mul(nb.add(dirt, nb.mul(streak, 0.5)), 0.45)))
    groundc = nb.scale(wall, 0.45)
    isground = nb.lt(v, 0.0)
    base = nb.mixc(isground, wallc, groundc)
    glass = (0.012, 0.014, 0.018)
    base = nb.mixc(win, base, glass)
    base = nb.mixc(frm, base, frame)
    base = nb.mixc(nb.mul(isground, shopwin), base, glass)
    base = nb.mixc(roof, base, (0.03, 0.03, 0.032))
    rough = nb.lerp(nb.add(win, nb.mul(isground, shopwin)), 0.8, 0.06)
    rough = nb.lerp(roof, rough, 0.7)
    ecol = nb.mixc(isground, tint, stint)
    e = nb.add(nb.mul(estr, nb.sub(1.0, isground)), nb.mul(sstr, isground))
    e = nb.mul(e, nb.sub(1.0, roof))
    if glow > 0:  # подсветка фасада прожекторами снизу
        g = nb.mul(nb.rng(pz, 0, 120, 1.0, 0.25), glow)
        e = nb.add(e, nb.mul(g, nb.sub(1.0, nb.add(win, roof))))
        ecol = nb.mixc(nb.mul(nb.sub(1.0, win), nb.gt(glow, 0)), ecol, nb.scale(wall, 2.0))
    s = nb.bsdf(base=base, rough=rough, emit=ecol, estr=e, spec=0.5)
    nb.L.new(s, out.inputs[0])
    m.cycles.emission_sampling = "NONE"   # окна видны и отражаются, но не считаются источниками: быстрее
    return m


def m_paint(name, palette, rough=0.28, coat=1.0):
    """Краска машин: цвет по случайному числу экземпляра."""
    m, nb, out = material(name)
    rnd, _, _ = nb.objinfo()
    stops = [(i / len(palette), c) for i, c in enumerate(palette)]
    col_ = nb.ramp(rnd, stops, mode="CONSTANT")
    s = nb.bsdf(base=col_, rough=rough, coat=coat, coat_rough=0.03, metal=0.35)
    nb.L.new(s, out.inputs[0])
    return m


def m_rain(name="Дождь", near=2.5, far=30.0, strength=0.75, alpha=0.2, top=13.0):
    """Капли видны вблизи камеры и гаснут к дали: на фоне тёмного неба дождь не царапает кадр."""
    m, nb, out = material(name)
    cam = nb.new("ShaderNodeCameraData")
    d = cam.outputs["View Distance"]
    vis = nb.mul(nb.smooth(near, near + 2.5, d), nb.sub(1.0, nb.smooth(far * 0.55, far, d)))
    P, _ = nb.geo()
    vis = nb.mul(vis, nb.sub(1.0, nb.smooth(top - 6.0, top, nb.sep(P)[2])))
    tr = nb.new("ShaderNodeBsdfTransparent")
    em = nb.new("ShaderNodeEmission")
    nb.put(em.inputs[0], (0.66, 0.71, 0.82))
    nb.put(em.inputs[1], strength)
    mix = nb.new("ShaderNodeMixShader")
    nb.put(mix.inputs[0], nb.mul(vis, alpha))
    nb.L.new(tr.outputs[0], mix.inputs[1])
    nb.L.new(em.outputs[0], mix.inputs[2])
    nb.L.new(mix.outputs[0], out.inputs[0])
    return m


class Mats:
    def __init__(self):
        self.asph = m_asphalt()
        self.walk = m_asphalt("Тротуар", wet=0.7, tile=0.42)
        self.paint = simple("Разметка", (0.62, 0.62, 0.6), rough=0.35)
        self.curb = simple("Бордюр", (0.22, 0.22, 0.23), rough=0.45)
        self.metal = simple("Металл тёмный", (0.04, 0.045, 0.05), rough=0.35, metal=0.9)
        self.steel = simple("Сталь", (0.55, 0.56, 0.58), rough=0.25, metal=1.0)
        self.wire = simple("Провод", (0.02, 0.02, 0.02), rough=0.5)
        self.lamp = emissive("Фонарь", LAMP, 55.0)
        self.glass = simple("Стекло машин", (0.01, 0.012, 0.016), rough=0.04, coat=1.0)
        self.rubber = simple("Резина", (0.012, 0.012, 0.012), rough=0.7)
        self.rim = simple("Диск", (0.5, 0.5, 0.52), rough=0.2, metal=1.0)
        self.head = emissive("Фара", (1.0, 0.95, 0.88), 45.0)
        self.tail = emissive("Габарит", (1.0, 0.03, 0.01), 14.0)
        self.paintcar = m_paint("Краска машин", [
            (0.008, 0.008, 0.01), (0.35, 0.36, 0.38), (0.7, 0.7, 0.72), (0.012, 0.02, 0.06),
            (0.15, 0.01, 0.012), (0.06, 0.06, 0.065), (0.008, 0.008, 0.01), (0.5, 0.5, 0.48)])
        self.taxi = simple("Такси", (0.75, 0.48, 0.02), rough=0.3, coat=1.0)
        self.rain = m_rain()
        self.coat = m_paint("Пальто", [(0.02, 0.02, 0.022), (0.08, 0.06, 0.05), (0.03, 0.035, 0.05),
                                       (0.12, 0.11, 0.1), (0.02, 0.02, 0.022), (0.2, 0.03, 0.03)], rough=0.8, coat=0)
        self.umb = m_paint("Зонт", [(0.01, 0.01, 0.012), (0.01, 0.01, 0.012), (0.4, 0.02, 0.03),
                                    (0.02, 0.05, 0.2), (0.01, 0.01, 0.012), (0.5, 0.35, 0.02)], rough=0.45, coat=0)
        self.skin = simple("Кожа", (0.55, 0.36, 0.27), rough=0.5)
        self.ground = simple("Земля", (0.02, 0.02, 0.022), rough=0.6)
        self.fac = [
            m_facade("Фасад охра", (0.40, 0.27, 0.13)),
            m_facade("Фасад беж", (0.46, 0.39, 0.29), lit=0.36),
            m_facade("Фасад серый", (0.28, 0.28, 0.29), lit=0.28),
            m_facade("Фасад розовый", (0.44, 0.27, 0.22), lit=0.33),
            m_facade("Фасад белый", (0.56, 0.54, 0.5), lit=0.3),
            m_facade("Фасад кирпич", (0.22, 0.10, 0.07), lit=0.38, frame=(0.4, 0.4, 0.4)),
        ]
        self.tower = m_facade("Высотка", (0.62, 0.5, 0.36), win_w=2.4, flr=3.6, lit=0.30, glow=0.55, shop=0.2)
        self.gold = simple("Золото", (1.0, 0.62, 0.22), rough=0.2, metal=1.0, emit=(1.0, 0.6, 0.25), estr=1.2)
        self.star = emissive("Звезда", (1.0, 0.04, 0.02), 30.0)
        self.font = D.fonts.load(FONT_BOLD)
        self.font_b = D.fonts.load(FONT_BLACK)


# ---------------------------------------------------------------- улица

def street(c, M):
    L = Y1 - Y0
    yc = (Y0 + Y1) / 2
    box("Проезжая часть", c, (0, yc, -0.05), (2 * RW, L, 0.1), M.asph)
    for s in (-1, 1):
        box("Бордюр", c, (s * (RW + 0.12), yc, 0), (0.24, L, 0.16), M.curb)
        box("Тротуар", c, (s * (RW + 0.24 + (SW - 0.24) / 2), yc, 0), (SW - 0.24, L, 0.15), M.walk)
    box("Земля", c, (0, yc + 400, -0.12), (4000, L + 4000, 0.1), M.ground)
    # разметка: двойная сплошная и прерывистые между полосами
    for s in (-1, 1):
        box("Двойная", c, (s * 0.2, yc, 0.0), (0.14, L, 0.012), M.paint)
        for lane in (1, 2, 3):
            x = s * (1.0 + lane * 3.5)
            y = Y0
            k = 0
            while y < Y1:
                box(f"Штрих {s}{lane}{k}", c, (x, y + 1.5, 0.0), (0.13, 3.0, 0.01), M.paint)
                y += 12.0
                k += 1


def crossing(c, M, y=150.0, width=26.0):
    """Перекрёсток: зебра, светофоры."""
    for i in range(int(2 * RW / 1.0)):
        x = -RW + 0.5 + i * 1.0
        if i % 2 == 0:
            box("Зебра", c, (x, y - width / 2 - 3.5, 0.0), (0.5, 4.0, 0.012), M.paint)
    box("Стоп-линия", c, (RW / 2, y - width / 2 - 6.5, 0.0), (RW - 1.0, 0.4, 0.012), M.paint)
    red = emissive("Светофор красный", (1.0, 0.05, 0.02), 40.0)
    amber = emissive("Светофор жёлтый", (1.0, 0.45, 0.02), 0.4)
    green = emissive("Светофор зелёный", (0.05, 1.0, 0.35), 0.3)
    for s in (-1, 1):
        x = s * (RW + 0.8)
        yy = y - width / 2 - 2.0 if s > 0 else y + width / 2 + 2.0
        cyl("Столб светофора", c, (x, yy, 0.15), 0.09, 6.2, M.metal, verts=10)
        arm = tube("Кронштейн", c, [(x, yy, 6.1), (x - s * 7.0, yy, 6.1)], 0.07, M.metal)
        for k, xx in enumerate((x - s * 3.0, x - s * 6.6)):
            box("Светофор", c, (xx, yy, 5.0), (0.36, 0.3, 1.05), M.metal, bevel=0.03)
            for j, (z, mm) in enumerate(((5.84, red), (5.52, amber), (5.2, green))):
                d = -0.16 if s > 0 else 0.16
                cyl("Сигнал", c, (xx, yy + d, z), 0.1, 0.03, mm, verts=16, rot=(radians(90), 0, 0))
    # поперечная улица
    box("Поперечная", c, (0, y, -0.06), (600, width, 0.1), M.asph)


def lamps(c, M, step=30.0):
    """Фонари по обеим сторонам, кронштейн над дорогой, провода троллейбуса."""
    n = 0
    y = Y0 + 8
    pole_mat = M.metal
    while y < Y1 - 10:
        for s in (-1, 1):
            x = s * (RW + 0.7)
            cyl(f"Опора {n}", c, (x, y, 0.15), 0.13, 10.5, pole_mat, verts=12)
            tube(f"Кронштейн {n}", c, [(x, y, 10.2), (x - s * 1.4, y, 10.9), (x - s * 3.0, y, 10.95)], 0.06, pole_mat)
            hx = x - s * 3.2
            box(f"Плафон {n}", c, (hx, y, 10.75), (0.9, 0.42, 0.22), pole_mat, bevel=0.06)
            box(f"Стекло {n}", c, (hx, y, 10.72), (0.78, 0.34, 0.03), M.lamp)
            ld = D.lights.new(f"Свет {n}", "SPOT")
            ld.energy = 2600
            ld.color = LAMP
            ld.spot_size = radians(128)
            ld.spot_blend = 0.55
            ld.shadow_soft_size = 0.35
            if hasattr(ld, "use_soft_falloff"):
                ld.use_soft_falloff = False
            L = obj(f"Свет {n}", ld, c, (hx, y, 10.6))
            n += 1
        # растяжка через дорогу для троллейбусных проводов
        tube(f"Растяжка {n}", c, [(-RW - 0.7, y, 8.6), (0, y, 8.3), (RW + 0.7, y, 8.6)], 0.012, M.wire)
        y += step
    for x in (8.2, 8.8, -8.2, -8.8):
        tube("Контактный провод", c, [(x, Y0, 6.1), (x, Y1, 6.1)], 0.012, M.wire)
    return n


def buildings(c, M, rng, near=320.0):
    """Сталинские дома вдоль проспекта."""
    blocks = []
    for s in (-1, 1):
        y = Y0 - 10
        while y < Y1 - 40:
            Lb = rng.uniform(38, 80)
            if 150 - 18 < y + Lb / 2 < 150 + 18 or 120 < y < 165:
                y = 166
                continue
            H = rng.uniform(25, 37)
            Dp = 22.0
            x0 = s * (FX + rng.uniform(0, 1.2))
            mat = rng.choice(M.fac)
            yc = y + Lb / 2
            b = box(f"Дом {s} {int(y)}", c, (x0 + s * Dp / 2, yc, 0.15), (Dp, Lb, H), mat)
            blocks.append((s, x0, yc, Lb, H))
            # карниз и тяга над первым этажом
            box("Карниз", c, (x0 + s * (Dp / 2 - 0.4), yc, 0.15 + H - 1.1), (Dp + 0.8, Lb + 0.8, 1.1), M.fac[2])
            box("Тяга", c, (x0 + s * (Dp / 2 - 0.15), yc, 5.3), (Dp + 0.3, Lb + 0.3, 0.35), M.fac[2])
            if -60 < yc < 260:
                yy = y + 5.0
                while yy < y + Lb - 3:
                    ld = D.lights.new("Подсветка", "SPOT")
                    ld.energy = 900
                    ld.color = k2rgb(2700)
                    ld.spot_size = radians(62)
                    ld.spot_blend = 0.8
                    ld.shadow_soft_size = 0.15
                    up = obj("Подсветка", ld, c, (x0 - s * 0.55, yy, 5.75))
                    vol.look_at(up, (x0 + s * 0.6, yy, 30.0))
                    yy += 11.0
            if abs(y) < near:
                k = 0
                xx = y + 3.0
                while xx < y + Lb - 2:
                    box("Пилястра", c, (x0 - s * 0.18, xx, 5.7), (0.36, 0.55, H - 7.2), mat)
                    xx += 6.0
                    k += 1
            # крыша: шахты, будки, антенны
            for k in range(rng.randint(2, 5)):
                bx = x0 + s * rng.uniform(3, Dp - 3)
                by = y + rng.uniform(3, Lb - 3)
                box("Будка", c, (bx, by, 0.15 + H), (rng.uniform(2, 5), rng.uniform(2, 5), rng.uniform(1.5, 3.2)), M.fac[2])
            for k in range(rng.randint(0, 3)):
                bx = x0 + s * rng.uniform(3, Dp - 3)
                by = y + rng.uniform(3, Lb - 3)
                cyl("Антенна", c, (bx, by, 0.15 + H), 0.03, rng.uniform(2.5, 5), M.wire, verts=6)
            y += Lb + (rng.choice([0, 0, 6, 10, 14]))
    return blocks


def far_city(c, M, rng):
    """Дальние кварталы за перекрёстками и высотка в конце проспекта."""
    for k in range(70):
        a = rng.uniform(-1, 1)
        y = rng.uniform(Y1 - 60, Y1 + 900)
        x = rng.uniform(40, 420) * (1 if rng.random() < 0.5 else -1)
        if abs(x) < 60 and y < Y1 + 350:
            continue
        H = rng.uniform(22, 70)
        box("Квартал", c, (x, y, 0), (rng.uniform(25, 60), rng.uniform(25, 60), H), rng.choice(M.fac))
    stalin_tower(c, M, (0, Y1 + 380, 0))


def stalin_tower(c, M, at):
    x, y, z = at
    T = M.tower
    # крылья
    box("Крыло", c, (x - 70, y + 10, 0), (60, 34, 52), T)
    box("Крыло", c, (x + 70, y + 10, 0), (60, 34, 52), T)
    box("Крыло верх", c, (x - 58, y + 10, 52), (34, 26, 18), T)
    box("Крыло верх", c, (x + 58, y + 10, 52), (34, 26, 18), T)
    # ступени центральной башни
    tiers = [(70, 56, 60), (52, 44, 28), (40, 34, 24), (28, 24, 22), (18, 16, 16), (11, 10, 12)]
    h = 0
    for i, (sx, sy, sh) in enumerate(tiers):
        box(f"Ярус {i}", c, (x, y, h), (sx, sy, sh), T)
        box(f"Карниз яруса {i}", c, (x, y, h + sh - 0.8), (sx + 1.2, sy + 1.2, 0.8), M.fac[4])
        if i < 4:
            for dx in (-1, 1):
                for dy in (-1, 1):
                    box(f"Башенка {i}", c, (x + dx * (sx / 2 - 2), y + dy * (sy / 2 - 2), h + sh),
                        (3.4, 3.4, 7 - i), T)
                    cone(f"Шпилёк {i}", c, (x + dx * (sx / 2 - 2), y + dy * (sy / 2 - 2), h + sh + 7 - i),
                         1.3, 0.05, 6, M.gold, verts=8)
        h += sh
    cone("Шпиль", c, (x, y, h), 3.2, 0.25, 38, M.gold, verts=12)
    # звезда
    star_mesh(c, M.star, (x, y - 0.1, h + 41), 4.2)
    cyl("Штанга", c, (x, y, h + 37), 0.25, 3, M.gold)


def star_mesh(c, mat, loc, r):
    vs = [(0, 0, 0)]
    for i in range(10):
        a = pi / 2 + i * pi / 5
        rr = r if i % 2 == 0 else r * 0.42
        vs.append((rr * math.cos(a), 0, rr * math.sin(a)))
    fs = [(0, 1 + i, 1 + (i + 1) % 10) for i in range(10)]
    me = D.meshes.new("Звезда")
    me.from_pydata(vs, [], fs)
    me.materials.append(mat)
    o = obj("Звезда", me, c, loc)
    sol = o.modifiers.new("sol", "SOLIDIFY")
    sol.thickness = 0.6
    return o


# ---------------------------------------------------------------- вывески и реклама

SIGNS = ["ПРОДУКТЫ 24", "АПТЕКА", "ЦВЕТЫ", "ОБМЕН ВАЛЮТ", "КАФЕ", "СУШИ", "ОПТИКА", "ШАУРМА", "САЛОН СВЯЗИ",
         "КОФЕ С СОБОЙ", "РЕСТОРАН", "БАР", "ЧАСЫ", "ОБУВЬ", "БАНК МЕГАПОЛИС"]
SIGN_COL = [(1.0, 0.25, 0.12), (0.1, 1.0, 0.4), (1.0, 0.85, 0.5), (0.3, 0.6, 1.0), (1.0, 0.55, 0.1),
            (1.0, 0.1, 0.35), (0.8, 0.9, 1.0)]


def signs(c, M, blocks, rng, near=420.0):
    k = 0
    for (s, x0, yc, Lb, H) in blocks:
        if abs(yc) > near:
            continue
        n = max(1, int(Lb // 22))
        for j in range(n):
            word = SIGNS[(k * 7 + j * 3) % len(SIGNS)]
            col_ = SIGN_COL[(k + j) % len(SIGN_COL)]
            if "МЕГАПОЛИС" in word:
                col_ = (0.25, 0.55, 1.0)
            mat = emissive(f"Вывеска {k}{j}", col_, 9.0)
            mat.cycles.emission_sampling = "NONE"
            yy = yc - Lb / 2 + (j + 0.5) * Lb / n
            t = text(f"Вывеска {word}", c, word, M.font_b, size=0.95, loc=(x0 - s * 0.12, yy, 4.55),
                     rot=(radians(90), 0, radians(-90 * s)), mat=mat, extrude=0.04)
            box("Короб", c, (x0 - s * 0.05, yy, 4.05), (0.1, len(word) * 0.72 + 1.0, 1.1), M.metal)
        k += 1


def billboard(c, M, at, rot_z, w=12.0, h=4.2):
    """Щит «Рай миллионеров» — посёлок, который финансирует банк Макса."""
    x, y, z = at
    g = vol.coll("Реклама", c)
    for dx in (-w / 3, w / 3):
        cyl("Нога щита", g, (x + dx * math.cos(rot_z), y + dx * math.sin(rot_z), z), 0.22, 7.0, M.metal)
    panel = emissive("Щит фон", (0.35, 0.55, 0.9), 2.2)
    sky = box("Щит", g, (x, y, z + 7.0), (w, 0.3, h), panel, rot=(0, 0, rot_z))
    box("Рама щита", g, (x, y + 0.02, z + 7.0 - 0.15), (w + 0.4, 0.4, h + 0.3), M.metal, rot=(0, 0, rot_z))
    gold = emissive("Щит золото", (1.0, 0.75, 0.3), 6.0)
    white = emissive("Щит белый", (1.0, 1.0, 1.0), 7.0)
    dark = emissive("Щит тёмный", (0.02, 0.08, 0.05), 0.3)
    fwd = Vector((math.sin(rot_z), -math.cos(rot_z), 0))   # лицевая сторона щита
    side = Vector((math.cos(rot_z), math.sin(rot_z), 0))
    base = Vector((x, y, z + 7.0 + h / 2)) + fwd * 0.2
    r = (radians(90), 0, rot_z)
    text("РАЙ", g, "РАЙ МИЛЛИОНЕРОВ", M.font_b, size=0.95, loc=base + Vector((0, 0, 0.75)),
         rot=r, mat=white, extrude=0.03)
    text("Посёлок", g, "коттеджный посёлок · кредит «Мегаполис»", M.font, size=0.34,
         loc=base + Vector((0, 0, -0.15)), rot=r, mat=gold, extrude=0.01)
    # силуэты коттеджей и сосен на щите
    for i in range(7):
        px = -w / 2 + 1.2 + i * (w - 2.4) / 6
        hh = 0.55 + 0.25 * (i % 3)
        p = base + side * px + Vector((0, 0, -h / 2 + 0.35 + hh / 2)) + fwd * 0.03
        box("Коттедж", g, tuple(p), (1.1, 0.05, hh), dark, rot=(0, 0, rot_z))
        roofp = p + Vector((0, 0, hh / 2))
        cone("Крыша", g, tuple(roofp), 0.72, 0.0, 0.45, dark, verts=4, rot=(0, 0, rot_z + pi / 4))
    return g


# ---------------------------------------------------------------- транспорт и люди

def car_proxy(name, M, kind="sedan"):
    """Простая машина для потока: кузов по профилю, стекло, колёса, фары."""
    c = D.collections.new(name)
    if kind == "suv":
        prof = [(-2.4, 0.38), (-2.43, 0.8), (-2.3, 1.12), (-2.15, 1.75), (0.55, 1.78), (1.25, 1.2),
                (2.2, 1.02), (2.42, 0.82), (2.43, 0.4), (2.2, 0.34), (-2.2, 0.34)]
        Wd, belt = 1.92, 1.16
    elif kind == "hatch":
        prof = [(-1.95, 0.32), (-2.0, 0.7), (-1.9, 1.0), (-1.75, 1.42), (0.35, 1.46), (1.05, 0.98),
                (1.85, 0.84), (2.0, 0.66), (2.02, 0.34), (1.8, 0.28), (-1.8, 0.28)]
        Wd, belt = 1.74, 0.98
    else:
        prof = [(-2.3, 0.32), (-2.33, 0.64), (-2.2, 0.93), (-1.55, 0.99), (-0.85, 1.42), (0.38, 1.45),
                (1.15, 1.0), (2.05, 0.86), (2.31, 0.7), (2.33, 0.34), (2.1, 0.28), (-2.1, 0.28)]
        Wd, belt = 1.82, 1.0
    n = len(prof)
    vs = []
    for sgn in (-1, 1):
        for (px, pz) in prof:
            w = Wd / 2 * (0.8 if pz > belt + 0.05 else 1.0)
            vs.append((px, sgn * w, pz))
    fs = [tuple(range(n))[::-1], tuple(range(n, 2 * n))]
    for i in range(n):
        j = (i + 1) % n
        fs.append((i, j, n + j, n + i))
    me = D.meshes.new(name + " кузов")
    me.from_pydata(vs, [], fs)
    me.materials.append(M.paintcar if kind != "taxi" else M.taxi)
    me.materials.append(M.glass)
    for p in me.polygons:
        cz = sum(me.vertices[v].co.z for v in p.vertices) / len(p.vertices)
        if cz > belt + 0.04 and abs(p.normal.z) < 0.75 and len(p.vertices) == 4:
            p.material_index = 1
    body = obj(name + " кузов", me, c)
    bev = body.modifiers.new("bev", "BEVEL")
    bev.width = 0.07
    bev.segments = 3
    bev.limit_method = "ANGLE"
    for p in me.polygons:
        p.use_smooth = True
    if hasattr(me, "set_sharp_from_angle"):
        me.set_sharp_from_angle(angle=radians(40))
    L = max(p[0] for p in prof)
    R = min(p[0] for p in prof)
    for wx in (R + 0.75, L - 0.8):
        for sgn in (-1, 1):
            cyl("Колесо", c, (wx, sgn * (Wd / 2 - 0.13), 0.33), 0.33, 0.24, M.rubber, verts=18,
                rot=(radians(90), 0, 0)).location.y -= 0.12 * 0
            cyl("Диск", c, (wx, sgn * (Wd / 2 - 0.0), 0.33), 0.2, 0.02, M.rim, verts=16, rot=(radians(90), 0, 0))
    zl = [p[1] for p in prof if abs(p[0] - L) < 0.1]
    for sgn in (-1, 1):
        box("Фара", c, (L - 0.03, sgn * (Wd / 2 - 0.32), 0.7 if kind != "suv" else 0.86), (0.08, 0.36, 0.12), M.head)
        box("Фонарь", c, (R + 0.02, sgn * (Wd / 2 - 0.25), 0.84 if kind != "suv" else 1.0), (0.06, 0.34, 0.11), M.tail)
    if kind == "taxi":
        box("Шашечки", c, (-0.2, 0, 1.45), (0.55, 0.22, 0.18), emissive("Шашечки", (1.0, 0.7, 0.15), 6.0))
    return c


def trolleybus(M):
    c = D.collections.new("Троллейбус")
    body = simple("Троллейбус кузов", (0.55, 0.56, 0.58), rough=0.4, coat=0.6)
    interior = emissive("Салон", k2rgb(4800), 4.0)
    box("Кузов", c, (0, 0, 0.35), (12.0, 2.5, 2.95), body, bevel=0.12)
    box("Окна", c, (0.3, 0, 1.45), (10.6, 2.52, 1.25), interior)
    box("Лоб", c, (6.0, 0, 1.6), (0.04, 2.3, 1.35), M.glass)
    box("Маршрут", c, (6.02, 0, 2.95), (0.03, 1.4, 0.28), emissive("Маршрут", (1.0, 0.55, 0.05), 8.0))
    for sgn in (-1, 1):
        box("Фара", c, (6.02, sgn * 0.95, 0.75), (0.05, 0.28, 0.14), M.head)
        box("Фонарь", c, (-6.02, sgn * 1.0, 0.9), (0.05, 0.2, 0.3), M.tail)
        for wx in (-3.6, 3.8):
            cyl("Колесо", c, (wx, sgn * 1.12, 0.5), 0.5, 0.3, M.rubber, rot=(radians(90), 0, 0))
    for sgn in (-1, 1):
        tube("Штанга", c, [(-1.0, sgn * 0.3, 3.3), (-5.6, sgn * 0.3 + 0.0, 5.75)], 0.03, M.metal)
    return c


def person_proxy(name, M, umbrella=True):
    c = D.collections.new(name)
    for sgn in (-1, 1):
        cyl("Нога", c, (0, sgn * 0.1, 0), 0.075, 0.85, M.coat, verts=8)
    cone("Пальто", c, (0, 0, 0.75), 0.27, 0.21, 0.75, M.coat, verts=12)
    sphere("Плечи", c, (0, 0, 1.47), 0.23, M.coat, scl=(0.75, 1.0, 0.45))
    sphere("Голова", c, (0, 0, 1.64), 0.11, M.skin)
    if umbrella:
        cyl("Ручка", c, (0.05, 0.1, 1.2), 0.012, 0.95, M.metal, verts=6)
        sphere("Зонт", c, (0.05, 0.1, 2.08), 0.55, M.umb, seg=16, ring=8, scl=(1, 1, 0.42))
    return c


LANE_V = {2.75: 16.0, 6.25: 13.5, 9.75: 9.0, -2.75: -16.5, -6.25: -14.0, -9.75: -10.0}


def traffic(c, M, rng, protos, n_right=26, n_left=30, busy=(), gap=11.0):
    """Машины: справа уезжают (красные огни), слева едут навстречу (фары).
    В каждой полосе своя скорость (LANE_V): никто не догоняет соседа и не проезжает сквозь него.
    busy — уже занятые места (x, y, полудлина), например троллейбусы."""
    cars = []
    taken = [(x, y, h) for (x, y, h) in busy]
    for s, lanes, n in ((1, (2.75, 6.25, 9.75), n_right), (-1, (-2.75, -6.25, -9.75), n_left)):
        for i in range(n):
            x = rng.choice(lanes)
            y = rng.uniform(-60, 780) if s > 0 else rng.uniform(-40, 1000)
            if any(abs(x - xx) < 1.0 and abs(y - yy) < gap + h for (xx, yy, h) in taken):
                continue
            p = rng.choice(protos)
            rot = (0, 0, radians(90) if s > 0 else radians(-90))
            e = vol.group_instance(p, f"Машина {s} {i}", c, (x, y, 0), rot)
            e["v"] = LANE_V[x]
            cars.append(e)
            taken.append((x, y, 2.5))
    return cars


def walkers(c, M, rng, protos, n=46, y_max=260):
    ppl = []
    for i in range(n):
        s = rng.choice((-1, 1))
        x = s * rng.uniform(RW + 1.4, FX - 1.2)
        y = rng.uniform(-30, y_max)
        e = vol.group_instance(rng.choice(protos), f"Прохожий {i}", c, (x, y, 0.15),
                               (0, 0, radians(rng.choice((90, -90)) + rng.uniform(-15, 15))))
        e["v"] = rng.uniform(1.0, 1.6) * (1 if e.rotation_euler.z > 0 else -1)
        ppl.append(e)
    return ppl


def parked(c, M, rng, protos, ys, side=1):
    for i, y in enumerate(ys):
        vol.group_instance(rng.choice(protos), f"Стоит {side} {i}", c, (side * (RW - 1.6), y, 0),
                           (0, 0, radians(90 if side > 0 else -90)))


# ---------------------------------------------------------------- дождь

def rain(c, M, center, size=(22, 44, 18), count=9000, length=0.75, radius=0.005, tilt=0.16,
         alpha=0.2, near=2.5, far=30.0, strength=0.75, top=13.0):
    """Дождь: точки случайны в каждом кадре, на каждой — тонкая трёхгранная черта."""
    me = D.meshes.new("Дождь")
    o = obj("Дождь", me, c, center)
    ng = D.node_groups.new("Дождь", "GeometryNodeTree")
    ng.interface.new_socket("Geometry", in_out="INPUT", socket_type="NodeSocketGeometry")
    ng.interface.new_socket("Geometry", in_out="OUTPUT", socket_type="NodeSocketGeometry")
    N, Lk = ng.nodes, ng.links
    gout = N.new("NodeGroupOutput")
    N.new("NodeGroupInput")
    st = N.new("GeometryNodeInputSceneTime")
    pts = N.new("GeometryNodePoints")
    pts.inputs["Count"].default_value = count
    rv = N.new("FunctionNodeRandomValue")
    rv.data_type = "FLOAT_VECTOR"
    rv.inputs["Min"].default_value = (-size[0] / 2, -size[1] / 2, -size[2] / 2)
    rv.inputs["Max"].default_value = (size[0] / 2, size[1] / 2, size[2] / 2)
    Lk.new(st.outputs["Frame"], rv.inputs["Seed"])
    vec_out = [s for s in rv.outputs if s.type == "VECTOR"][0]
    Lk.new(vec_out, pts.inputs["Position"])
    cy_ = N.new("GeometryNodeMeshCylinder")
    cy_.inputs["Vertices"].default_value = 3
    cy_.inputs["Radius"].default_value = radius
    cy_.inputs["Depth"].default_value = length
    inst = N.new("GeometryNodeInstanceOnPoints")
    Lk.new(pts.outputs[0], inst.inputs["Points"])
    Lk.new(cy_.outputs["Mesh"], inst.inputs["Instance"])
    rr = N.new("FunctionNodeRandomValue")
    rr.data_type = "FLOAT_VECTOR"
    rr.inputs["Min"].default_value = (tilt - 0.05, -0.06, 0)
    rr.inputs["Max"].default_value = (tilt + 0.05, 0.06, 0)
    plus = N.new("ShaderNodeMath")
    plus.operation = "ADD"
    Lk.new(st.outputs["Frame"], plus.inputs[0])
    plus.inputs[1].default_value = 7.0
    Lk.new(plus.outputs[0], rr.inputs["Seed"])
    Lk.new([s_ for s_ in rr.outputs if s_.type == "VECTOR"][0], inst.inputs["Rotation"])
    sm = N.new("GeometryNodeSetMaterial")
    sm.inputs["Material"].default_value = m_rain(f"Дождь {len(D.materials)}", near, far, strength, alpha, top)
    Lk.new(inst.outputs[0], sm.inputs["Geometry"])
    Lk.new(sm.outputs[0], gout.inputs[0])
    mod = o.modifiers.new("Дождь", "NODES")
    mod.node_group = ng
    return o


# ---------------------------------------------------------------- герой: машина Макса

NOIR = os.path.join(HERE, "..", "noir", "Noir-Car.blend")


def hero_car(c, loc, rot_z, lights=True):
    with D.libraries.load(NOIR, link=False) as (src, dst):
        dst.objects = list(src.objects)
    root = None
    for o in dst.objects:
        if o is None:
            continue
        c.objects.link(o)
        if o.name.startswith("NOIR"):
            root = o
    look = {
        "enamel": dict(base=(0.006, 0.007, 0.009), rough=0.22, coat=1.0, metal=0.4),
        "smoke": dict(base=(0.004, 0.005, 0.007), rough=0.03, coat=1.0),
        "nickel": dict(base=(0.9, 0.9, 0.92), metal=1.0, rough=0.08),
        "gasket": dict(base=(0.012, 0.012, 0.012), rough=0.6),
        "tyre": dict(base=(0.012, 0.012, 0.012), rough=0.75),
        "alloy": dict(base=(0.55, 0.56, 0.6), metal=1.0, rough=0.22),
        "recess": dict(base=(0.015, 0.015, 0.016), rough=0.45),
        "inlay": dict(base=(0.6, 0.6, 0.62), metal=1.0, rough=0.15),
        "ivory": dict(base=(0.8, 0.78, 0.7), rough=0.4),
        "bronze": dict(base=(0.8, 0.5, 0.25), metal=1.0, rough=0.25),
        "registration": dict(base=(0.8, 0.8, 0.78), rough=0.4),
        "ruby": dict(base=(0.3, 0.0, 0.0), rough=0.15, emit=(1, 0.02, 0.01), estr=6.0 if lights else 0.0),
        "brake": dict(base=(0.3, 0.0, 0.0), rough=0.15, emit=(1, 0.02, 0.01), estr=18.0 if lights else 0.0),
        "xenon": dict(base=(0.9, 0.9, 0.95), rough=0.05, emit=(0.85, 0.92, 1.0), estr=60.0 if lights else 0.0),
    }
    for m in list(D.materials):
        key = m.name.split(".")[0]
        if key in look:
            mm, nb, out = vol.material("tmp_" + m.name)
            s = nb.bsdf(**look[key])
            nb.L.new(s, out.inputs[0])
            for o in dst.objects:
                if o and o.type == "MESH":
                    for slot in o.material_slots:
                        if slot.material == m:
                            slot.material = mm
    root.location = loc
    root.rotation_euler = (0, 0, rot_z)
    return root

"""Кабинет Кондратьева. blender -b --python boss.py -- <что> [ширина] [сэмплы]"""
import sys, os
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from kit import *
import kit
from props import *

TOP = 0.765
DESK = (-0.96, -0.50, 0.96, 0.42)  # x0, y0, x1, y1


def room(actor=True, mode="closed"):
    stage("0d1626", 0.25)
    L = lib()
    kit.place = "room"
    # ---- окно и город
    kit.group = "Window"
    city = M("Moscow", image=A / "P/moscow.png", emit=1.15)
    # Вырез панорамы с высоткой, без моста. Щит стоит за стеклом.
    q = 330  # точек панорамы на метр щита; Спасская башня левее кресла, набережная ниже горизонта
    x0, x1, z0, z1, u0, bank = -7.4, 3.0, -3.0, 5.0, -0.028, 0.25
    o = mesh("City", city, [(x0, 9.0, z0), (x1, 9.0, z0), (x1, 9.0, z1), (x0, 9.0, z1)], [(0, 1, 2, 3)],
             uvi=[(u0 + (x - x0) * q / 3300, 0.545 + (z - bank) * q / 2200) for x, z in ((x0, z0), (x1, z0), (x1, z1), (x0, z1))])
    o.lightgroup = lg("window")
    move_to(o, "city")
    steel = L["gunmetal"]
    for x in (-1.92, -1.19, -0.46, 0.27):
        box(steel, x, 2.30, 1.75, 0.055, 0.11, 3.5, 0.004)
        box(L["brass"], x, 2.243, 1.75, 0.010, 0.006, 3.5, 0.001)
    for z in (0.52, 2.62):
        box(steel, -0.82, 2.30, z, 2.3, 0.10, 0.06, 0.004)
    box(L["black marble"], -0.82, 2.17, 0.50, 2.3, 0.36, 0.045, 0.006)
    # Деревянные жалюзи с тесьмой: закат ложится на рёбра ламелей.
    kit.group = "Blind"
    for i in range(24):
        z = 1.80 + i * 0.044
        a = 0.62
        for k0, k1 in ((-1.89, -1.22), (-1.16, -0.49), (-0.43, 0.24)):
            c, d = (k0 + k1) / 2, k1 - k0
            v = [(c + p * d / 2, 2.19 + e * 0.023 * cos(a) - f * 0.0014 * sin(a), z + e * 0.023 * sin(a) + f * 0.0014 * cos(a)) for f in (-1, 1) for p, e in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
            poly(L["walnut"], v, [(3, 2, 1, 0), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)], 0.0006)
    for x in (-1.75, -1.36, -1.02, -0.63, -0.29, 0.10):
        box(L["burgundy hide"], x, 2.163, 2.35, 0.020, 0.0015, 1.14, 0)
    for k0, k1 in ((-1.89, -1.22), (-1.16, -0.49), (-0.43, 0.24)):
        box(L["walnut"], (k0 + k1) / 2, 2.19, 1.765, k1 - k0, 0.045, 0.020, 0.004)
    kit.group = "Curtains"
    curtain("Curtain R", L["velvet green"], 0.13, 0.52, 2.06, 0.02, 3.05, 4, deep=0.045, gather=(1.0, 0.62, 1), seed=8)
    curtain("Curtain L", L["velvet green"], -2.5, -1.75, 2.02, 0.02, 3.05, 6, seed=5)
    rope(L["brass aged"], 0.27, 0.53, 2.03, 1.02)
    prof = [(0.050, 0), (0.046, 0.010), (0.036, 0.016), (0.024, 0.018), (0.016, 0.012), (0.008, 0.010), (0, 0.004)]
    # ---- библиотека справа
    kit.group = "Library"
    wal, wv = L["walnut"], L["walnut v"]
    x0, x1 = 0.47, 2.05
    box(L["panel"], (x0 + x1) / 2, 2.34, 1.6, x1 - x0, 0.04, 3.2, 0.002)
    for x in (x0, 1.25, x1):
        box(wv, x, 2.12, 1.6, 0.045, 0.44, 3.2, 0.004)
        for k in (-0.009, 0, 0.009):
            box(L["brass"], x + k, 1.8985, 1.6, 0.0022, 0.003, 3.0, 0.0006)
    zs = [0.62, 1.00, 1.385, 1.77, 2.155, 2.54]
    for z in zs:
        box(wal, (x0 + x1) / 2, 2.12, z, x1 - x0, 0.43, 0.030, 0.004)
        box(L["brass"], (x0 + x1) / 2, 1.903, z, x1 - x0, 0.004, 0.006, 0.001)
        strip = glowing("Shelf strip", "ffb566", 9.0, 2.6)
        for bx in (0.86, 1.65):
            area("Shelf light", (bx, 1.97, z - 0.03), (bx, 2.12, z - 0.30), "ffb45e", 1.7, 0.62, 0.03, "shelf")
        q = mesh("Strip", strip, [(x0 + 0.05, 1.93, z - 0.0165), (x1 - 0.05, 1.93, z - 0.0165), (x1 - 0.05, 1.938, z - 0.0165), (x0 + 0.05, 1.938, z - 0.0165)], [(0, 1, 2, 3)])
        q.lightgroup = lg("shelf")
    box(L["walnut"], (x0 + x1) / 2, 2.10, 0.30, x1 - x0, 0.46, 0.60, 0.004)
    for i in range(2):
        a = x0 + 0.04 + i * 0.78
        frame_y(L["walnut"], a + 0.06, 0.10, a + 0.68, 0.52, 1.87, prof)
        bead(L["brass polished"], a + (0.66 if i == 0 else 0.08), 1.855, 0.36, 0.013)
    for n, c in (("bind red", "4a1414"), ("bind green", "17301f"), ("bind blue", "16233d"), ("bind tan", "7a4a22"), ("bind black", "17161a")):
        L[n] = M(n, c=c, key="fabric_leather_01", rep=0.2, grain=1.0, r=(0.35, 0.6), bump=1.0, wear=0.25)
    tones = ["bind red", "bind red", "bind green", "bind blue", "bind tan", "bind black"]
    kit.group = "Books"
    shelf_books(0.50, 1.22, 2.03, zs[0] + 0.015, 0.34, tones, 4)
    model_("book_encyclopedia_set_01", (0.785, 2.02, 0), zs[1] + 0.015, 1.02)
    shelf_books(1.08, 1.22, 2.03, zs[1] + 0.015, 0.34, tones, 11)
    model_("mantel_clock_01", (0.775, 2.0, 0), zs[2] + 0.015, 1.05)
    shelf_books(1.06, 1.22, 2.03, zs[2] + 0.015, 0.34, tones, 17)
    shelf_books(0.88, 1.10, 2.03, zs[3] + 0.015, 0.34, tones, 23)
    model_("bull_head", (0.70, 1.98, 0), zs[3] + 0.015, 0.76, rot=0.28)
    shelf_books(1.12, 1.22, 2.03, zs[3] + 0.015, 0.34, tones, 29)
    shelf_books(0.50, 1.22, 2.03, zs[4] + 0.015, 0.34, tones, 31)
    for k in range(5):
        shelf_books(1.34, 2.02, 2.03, zs[k] + 0.015, 0.34, tones, 41 + k)
    # ---- пол: ковёр и паркет в отражениях
    kit.group = "Floor"
    L["parquet"] = M("parquet", c="3a2012", key="herringbone_parquet", rep=2.2, grain=1.1, r=(0.25, 0.5), coat=0.3)
    box(L["parquet"], 0, 0.4, -0.02, 6, 6, 0.04, 0)
    flush()
    kit.place = "chair"
    wing_chair(0.0, 0.98, top=1.33, w=0.72)
    flush()
    desk(mode)
    actor_proxy(actor)
    lights()
    return L


def move_to(o, where):
    for c in list(o.users_collection):
        c.objects.unlink(o)
    layer(where).objects.link(o)


def model_(name, loc, z, scale=1.0, rot=0.0, **k):
    r = model(name, loc, rot, scale, **k)
    rest(r, z)
    return r


def desk(mode="closed"):
    L = LIB
    kit.place = "desk"
    kit.group = "Desk"
    x0, y0, x1, y1 = DESK
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    w, d = x1 - x0, y1 - y0
    b = 0.085  # фриз вокруг кожи
    ix0, iy0, ix1, iy1 = -0.46, -0.355, 0.46, 0.235  # кожаное поле
    # Фанеровка: поле, фриз поперёк, жилка клёна и латунь.
    for (a0, c0, a1, c1), m in (
        ((x0 + 0.03, y0 + 0.03, ix0 - 0.02, y1 - 0.03), "rosewood x"),
        ((ix1 + 0.02, y0 + 0.03, x1 - 0.03, y1 - 0.03), "rosewood x"),
        ((ix0 - 0.02, y0 + 0.03, ix1 + 0.02, iy0 - 0.02), "rosewood"),
        ((ix0 - 0.02, iy1 + 0.02, ix1 + 0.02, y1 - 0.03), "rosewood"),
    ):
        box(L[m], (a0 + a1) / 2, (c0 + c1) / 2, TOP - 0.010, a1 - a0, c1 - c0, 0.020, 0)
    for g, m, k in ((0.020, "maple line", 0.0065), (0.0125, "ebony", 0.0045), (0.007, "brass", 0.0028)):
        X0, Y0, X1, Y1 = ix0 - g, iy0 - g, ix1 + g, iy1 + g
        for a0, c0, a1, c1 in ((X0, Y0, X1, Y0 + k), (X0, Y1 - k, X1, Y1), (X0, Y0, X0 + k, Y1), (X1 - k, Y0, X1, Y1)):
            box(L[m], (a0 + a1) / 2, (c0 + c1) / 2, TOP - 0.0098, a1 - a0, c1 - c0, 0.0202, 0)
    box(L["green hide"], (ix0 + ix1) / 2, (iy0 + iy1) / 2, TOP - 0.0102, ix1 - ix0 + 0.006, iy1 - iy0 + 0.006, 0.020, 0.0008)
    # Золотое тиснение по коже.
    for g, k in ((0.016, 0.0010), (0.021, 0.0004), (0.034, 0.0004), (0.038, 0.0009)):
        pts = [(ix0 + g, iy0 + g), (ix1 - g, iy0 + g), (ix1 - g, iy1 - g), (ix0 + g, iy1 - g)]
        for (ax, ay), (bx, by) in zip(pts, pts[1:] + pts[:1]):
            box(L["gold foil"], (ax + bx) / 2, (ay + by) / 2, TOP - 0.00012, abs(bx - ax) + k, abs(by - ay) + k, 0.0004, 0)
    n = 62
    for i in range(n):
        px = ix0 + 0.0275 + (ix1 - ix0 - 0.055) * i / (n - 1)
        for py in (iy0 + 0.0275, iy1 - 0.0275):
            lathe(L["gold foil"], px, py, TOP - 0.0003, [(0, 0.0030), (0.0004, 0.0028), (0.0004, 0)], 8)
    n = 38
    for i in range(1, n - 1):
        py = iy0 + 0.0275 + (iy1 - iy0 - 0.055) * i / (n - 1)
        for px in (ix0 + 0.0275, ix1 - 0.0275):
            lathe(L["gold foil"], px, py, TOP - 0.0003, [(0, 0.0030), (0.0004, 0.0028), (0.0004, 0)], 8)
    # Кромка: полувал, выкружка, полка.
    prof = [(-0.03, 0.0), (-0.004, 0.0), (0.004, -0.002), (0.009, -0.007), (0.011, -0.014), (0.009, -0.021), (0.003, -0.026), (0.003, -0.030), (-0.002, -0.033), (-0.010, -0.044), (-0.013, -0.056), (-0.013, -0.060), (-0.02, -0.062), (-0.02, -0.08), (-0.06, -0.08)]
    moulding(L["rosewood"], x0, y0, x1, y1, TOP, prof)
    pipe(L["brass"], [(x0 - 0.0015, y0 - 0.0015, TOP - 0.0285), (x1 + 0.0015, y0 - 0.0015, TOP - 0.0285), (x1 + 0.0015, y1, TOP - 0.0285), (x0 - 0.0015, y1, TOP - 0.0285)], 0.0022, 8, True)
    # Передняя стенка с филёнками и пилястрами.
    fy = y0 + 0.035
    box(L["rosewood"], cx, fy + 0.02, 0.35, w - 0.10, 0.04, 0.70, 0.003)
    pr = [(0.030, 0), (0.028, 0.008), (0.020, 0.013), (0.012, 0.012), (0.006, 0.006), (0, 0.004)]
    for i in range(3):
        a = x0 + 0.13 + i * 0.58
        frame_y(L["rosewood x"], a, 0.14, a + 0.50, 0.58, fy, pr)
        box(L["rosewood x"], a + 0.25, fy - 0.003, 0.36, 0.44, 0.006, 0.38, 0.003)
    flush()
    # ---- вещи
    kit.place = "stuff"
    banker_lamp(-0.335, 0.10, TOP, 1.0, power=1.0, a=-0.14)
    decanter(0.335, 0.135, TOP)
    tumbler(0.245, 0.035, TOP, "cognac", 0.34, ice=0)
    ashtray(0.285, -0.165, TOP)
    nameplate(-0.115, -0.415, TOP, "КОНДРАТЬЕВ", "ДИРЕКТОР БАНКА")
    if mode == "contract":
        signing()
        return
    if mode == "cover":  # та же камера, папка ещё закрыта и лежит там, где откроется
        flush()
        kit.place = "file"
        folder(SHEET[0], SHEET[1], TOP + 0.0005, SHEET[2], "РАЙ МИЛЛИОНЕРОВ", w=0.250, h=0.340, sub="КРЕДИТНОЕ ДЕЛО")
        flush()
        return
    # Часы на цепочке: шеф считает дни до пенсии.
    r = model("pocket_watch", (0.115, -0.330, TOP + 0.012), 0.35, 1.0, tilt=(-pi / 2, 0))
    rest(r, TOP)
    flush()
    kit.place = "file"
    folder(0.035, -0.115, TOP + 0.0005, -0.07, "РАЙ МИЛЛИОНЕРОВ", sub="КРЕДИТНОЕ ДЕЛО")
    flush()


SHEET = (0.105, -0.115, -0.045)  # центр листа и поворот; те же числа берёт shots.py


def signing():
    """Раскрытая папка, договор и ручка. Ручка — отдельный слой, её ведёт подпись."""
    L = LIB
    kit.place = "desk"
    kit.group = "Open folder"
    x, y, a = SHEET
    ca, sa = cos(a), sin(a)
    T = lambda px, py: (x + px * ca - py * sa, y + px * sa + py * ca)
    L["moire"] = M("moire", c="7a5a34", key="crepe_satin", rep=0.18, grain=1.6, r=(0.3, 0.55), bump=1.0, sheen=0.4)
    for cx, m2 in ((0.0, "page edges"), (-0.262, "moire")):
        c = T(cx, 0)
        box(L["burgundy hide"], *c, TOP + 0.0016, 0.250, 0.340, 0.0032, 0.0013, a)
        box(L[m2], *c, TOP + 0.0034, 0.236, 0.326, 0.0006, 0.0002, a)
        pts = [T(cx + px * 0.1205, py * 0.1655) for px, py in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
        pipe(L["gold foil"], [(px, py, TOP + 0.0034) for px, py in pts], 0.0006, 6, True)
        for px in (-1, 1):
            for py in (-1, 1):
                box(L["brass polished"], *T(cx + px * 0.1185, py * 0.1635), TOP + 0.0022, 0.016, 0.016, 0.0048, 0.0010, a)
    box(L["burgundy hide"], *T(-0.131, 0), TOP + 0.0011, 0.026, 0.338, 0.0022, 0.001, a)
    # Карман и визитка на левой створке.
    box(L["burgundy hide"], *T(-0.262, -0.105), TOP + 0.0044, 0.232, 0.112, 0.0014, 0.0008, a)
    box(L["paper"], *T(-0.300, -0.060), TOP + 0.0056, 0.090, 0.050, 0.0006, 0.0002, a)
    paper_stack(x, y, TOP + 0.0038, a, 6, image=A / "P/contract.png", name="Contract")
    # Скрепка-зажим.
    c = T(-0.062, 0.143)
    box(L["brass polished"], *c, TOP + 0.0085, 0.030, 0.016, 0.0022, 0.0009, a)
    pipe(L["brass polished"], [(*T(-0.074, 0.151), TOP + 0.009), (*T(-0.070, 0.166), TOP + 0.010), (*T(-0.054, 0.166), TOP + 0.010), (*T(-0.050, 0.151), TOP + 0.009)], 0.0011, 8)
    flush()
    kit.place = "hero"
    tip = Vector((0, 0, TOP + 0.0068))
    d = Vector((0.56, -0.40, 0.76)).normalized()
    p0 = Vector((*T(-0.080, -0.086), TOP + 0.0068))
    fountain_pen(p0, p0 + d * 0.142)
    flush()


def actor_proxy(on=True):
    """Тело для теней и отражений. В кадр не попадает, героя рисует people.py."""
    if not on:
        return
    kit.place = "actor"
    kit.group = "Actor"
    suit = M("proxy suit", c="1d1c28", rough=0.85)
    skin = M("proxy skin", c="c98a62", rough=0.6)
    shirt = M("proxy shirt", c="e8e0d2", rough=0.8)
    lathe(suit, 0, 0.72, 0.60, [(0, 0.16), (0.22, 0.19), (0.38, 0.215), (0.46, 0.20), (0.50, 0.14), (0.52, 0.06), (0.52, 0)], 32, 1.12, 0.62)
    box(shirt, 0, 0.60, 1.0, 0.07, 0.02, 0.2, 0.01)
    lathe(skin, 0, 0.70, 1.10, [(0, 0.05), (0.02, 0.058), (0.05, 0.075), (0.12, 0.092), (0.19, 0.088), (0.23, 0.06), (0.24, 0)], 24, 0.88, 1.0)
    for q in (-1, 1):
        pipe(suit, [(q * 0.21, 0.70, 1.04), (q * 0.275, 0.62, 0.90), (q * 0.27, 0.42, 0.835), (q * 0.135, 0.20, 0.808)], [0.066, 0.058, 0.050, 0.036], 14)
        pipe(skin, [(q * 0.125, 0.185, 0.80), (q * 0.075, 0.13, 0.786), (q * 0.035, 0.09, 0.778)], [0.026, 0.030, 0.012], 12)
    for o in flush():
        o.visible_camera = False


def lights():
    # Закат из окна: косой, оранжевый, цепляет кресло и край стола.
    area("Sunset", (-2.6, 4.6, 1.75), (0.15, 0.6, 1.0), "ff8a4a", 260, 0.9, 1.3, "window", spread=70)
    area("Sky", (-1.0, 2.6, 2.1), (-0.2, 0.4, 0.8), "8a8fd0", 26, 1.1, 1.9, "window")
    # Мягкий верхний свет над столом: рисунок дерева и кожи.
    area("Ceiling", (0.25, -0.35, 2.75), (0.05, 0.35, 0.7), "ffd9ab", 30, 0.55, 0.30, "ceiling", spread=95)
    area("Cool side", (2.1, -1.7, 1.9), (0.1, 0.3, 0.95), "7f9fe0", 34, 0.5, 1.5, "fill", spread=100)
    area("Front", (-1.0, -2.6, 2.1), (0, 0.4, 0.95), "ffd6b0", 16, 1.2, 1.2, "fill", gloss=False)
    spot("Drapery", (0.0, 0.6, 2.9), (0.36, 2.05, 1.5), "ffcf9a", 42, 40, 0.9, 0.1, "ceiling")
    # Узкая полоса для блика на латуни, стекле и лаке.
    area("Strip", (-0.75, -0.9, 1.85), (0, 0.1, 0.8), "fff0dc", 5, 0.05, 1.1, "ceiling")
    spot("Library", (0.9, 0.7, 2.9), (0.95, 2.1, 1.5), "ffc27a", 60, 62, 0.8, 0.08, "shelf")


MID = Vector((0, 0.45, 1.0))
CAMS = {
    # имя: (глаз, цель, угол, диафрагма, точка фокуса)
    "wide": ((0.20, -1.90, 1.44), (0.03, 0.55, 1.02), 40, 6.3, MID),
    "sign": ((0.100, -0.66, 1.27), (0.095, -0.150, 0.77), 34, 11, None),
    "cover": ((0.100, -0.66, 1.27), (0.095, -0.150, 0.77), 34, 11, None),
}

if __name__ == "__main__":
    a = sys.argv[sys.argv.index("--") + 1 :]
    job, what = a[0], a[1]
    w, spp = int(a[2]), int(a[3])
    room(actor="noactor" not in a and what == "wide", mode={"sign": "contract", "cover": "cover"}.get(what, "closed"))
    eye, tgt, fov, stop, foc = CAMS[what]
    camera(eye, tgt, fov, fstop=stop, focus=(foc - Vector(eye)).length if foc else None)
    if job == "bake":
        parts = [k for k in a[4:] if k != "noactor" and "=" not in k] or (["desk", "stuff", "hero"] if what == "sign" else ["room", "chair", "desk", "stuff", "file"])
        name = ([k[3:] for k in a if k.startswith("as=")] or ["boss-" + what])[0]
        bake(name, {k: [k] for k in parts}, w, spp)
    else:
        preview(OUT / f"boss-{what}.png", w, spp)

"""Кабинет Макса: чёрное стекло, сталь, мрамор. blender -b --python maxim.py -- draft|bake wide ширина сэмплы [слои]"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from kit import *
import kit
from props import *
from boss import move_to, model_

TOP = 0.755


def room(actor=True, fired=False):
    stage("0e1830", 0.25)
    L = lib()
    L["marquina"] = marble("marquina")
    L["black glass"] = M("black glass", c="050609", rough=0.025, spec=0.6, coat=1.0, coatr=0.01, smudge=0.05)
    L["oak smoked"] = M("oak smoked", c="2a1f1a", key="black_walnut_veneer_02", rep=0.9, grain=1.6, turn=90, r=(0.35, 0.55), bump=0.6)
    L["felt wall"] = M("felt wall", c="23262d", key="poly_wool_herringbone", rep=0.5, r=(0.9, 1), bump=1.2, spec=0.1)
    kit.place = "room"
    # ---- окно во всю стену справа
    city = M("Moscow", image=A / "P/moscow.png", emit=1.15)
    q = 300
    x0, x1, z0, z1, u0, bank = -5.0, 6.0, -3.0, 5.0, -0.146, 0.25
    o = mesh("City", city, [(x0, 9.0, z0), (x1, 9.0, z0), (x1, 9.0, z1), (x0, 9.0, z1)], [(0, 1, 2, 3)],
             uvi=[(u0 + (x - x0) * q / 3300, 0.545 + (z - bank) * q / 2200) for x, z in ((x0, z0), (x1, z0), (x1, z1), (x0, z1))])
    o.lightgroup = lg("window")
    move_to(o, "city")
    st = L["gunmetal"]
    for x in (-0.40, 0.42, 1.24, 2.06):
        box(st, x, 2.30, 1.6, 0.045, 0.12, 3.2, 0.003)
        box(L["steel"], x, 2.2385, 1.6, 0.008, 0.003, 3.2, 0.0006)
    for z in (0.06, 2.30):
        box(st, 0.85, 2.30, z, 2.6, 0.11, 0.05, 0.003)
    # Рулонная штора из тёмного экрана: ткань пропускает закат.
    kit.group = "Screen blind"
    L["screen"] = M("screen", c="191a20", key="rough_linen", rep=0.16, r=(0.8, 0.95), bump=0.6, alpha=0.86)
    for a, b in ((-0.375, 0.395), (0.445, 1.215), (1.265, 2.035)):
        box(L["screen"], (a + b) / 2, 2.215, 2.40, b - a, 0.002, 1.12, 0)
        box(L["steel"], (a + b) / 2, 2.215, 1.835, b - a, 0.012, 0.022, 0.003)
    # ---- стена слева: мрамор, ниша с полками, линия света
    kit.group = "Wall"
    box(L["marquina"], -1.30, 2.36, 1.6, 1.76, 0.08, 3.2, 0.002)
    box(L["steel"], -0.425, 2.30, 1.6, 0.006, 0.06, 3.2, 0.001)
    for i in range(7):
        box(L["oak smoked"], -0.462 - i * 0.026, 2.285, 1.6, 0.016, 0.05, 3.2, 0.002)
    for z in (0.92, 1.36, 1.80):
        box(L["gunmetal"], -1.05, 2.20, z, 0.80, 0.24, 0.016, 0.002)
        box(L["steel"], -1.05, 2.079, z, 0.80, 0.003, 0.016, 0.0006)
        strip = glowing("Shelf cold", "ffe2c0", 9.0, 2.4)
        g = mesh("Strip", strip, [(-1.43, 2.30, z + 0.012), (-0.67, 2.30, z + 0.012), (-0.67, 2.31, z + 0.012), (-1.43, 2.31, z + 0.012)], [(0, 1, 2, 3)])
        g.lightgroup = lg("shelf")
        area("Shelf light", (-1.05, 2.30, z + 0.03), (-1.05, 2.14, z + 0.40), "ffd9b0", 1.5, 0.7, 0.02, "shelf")
    flush()
    model_("horse_statue_01", (-0.80, 2.17, 0), 1.368, 1.25, rot=0.5)
    model_("vintage_lighter", (-0.72, 2.12, 0), 0.928, 1.3, rot=0.3)
    # Кубок «Менеджер года»: хрустальный клин на чёрном камне.
    kit.group = "Award"
    box(L["enamel"], -0.80, 2.17, 0.958, 0.11, 0.09, 0.06, 0.003)
    v = [(-0.84, 2.145, 0.988), (-0.76, 2.145, 0.988), (-0.76, 2.195, 0.988), (-0.84, 2.195, 0.988), (-0.84, 2.155, 1.175), (-0.76, 2.155, 1.225), (-0.76, 2.185, 1.225), (-0.84, 2.185, 1.175)]
    mesh("Award", L["crystal"], v, [(3, 2, 1, 0), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)])
    text("2012", L["gold foil"], (-0.80, 2.124, 0.958), 0.028, (pi / 2, 0, 0), ext=0.0003)
    kit.group = "Books"
    for n, c in (("bind white", "cfcac2"), ("bind grey", "4a4d55"), ("bind blue", "1b2c4c"), ("bind red", "6b1b1f")):
        L[n] = M(n, c=c, key="rough_linen", rep=0.1, grain=0.5, r=(0.5, 0.8), bump=0.6)
    x = -1.30
    for i in range(9):
        w = U(0.018, 0.036)
        box(L[rng.choice(["bind white", "bind grey", "bind blue", "bind red", "bind grey"])], x + w / 2, 2.18, 1.808 + 0.125, w - 0.001, 0.17, 0.25 - U(0, 0.05), 0.001)
        x += w
    kit.place = "chair"
    ribbed_chair(0.0, 0.96)
    flush()
    # ---- стол
    kit.place = "desk"
    kit.group = "Desk"
    box(L["black glass"], 0, 0.0, TOP - 0.0075, 1.90, 0.90, 0.015, 0.0025)
    for yy in (-0.36, 0.36):
        box(L["steel"], 0, yy, TOP - 0.032, 1.84, 0.05, 0.032, 0.003)
    for q_ in (-1, 1):
        box(L["steel"], q_ * 0.90, 0, TOP - 0.032, 0.05, 0.80, 0.032, 0.003)
        for yy in (-0.36, 0.36):
            box(L["steel"], q_ * 0.90, yy, 0.36, 0.05, 0.05, 0.72, 0.003)
    box(L["oak smoked"], 0, 0.30, 0.42, 1.74, 0.02, 0.56, 0.002)
    # Бювар: чёрная кожа со строчкой.
    box(L["black hide"], 0.0, -0.10, TOP + 0.0015, 0.56, 0.36, 0.003, 0.0012)
    for k in range(94):
        for yy in (-0.272, 0.072):
            box(L["paper"], -0.268 + k * 0.00576, yy, TOP + 0.0031, 0.0032, 0.0007, 0.0004, 0)
    flush()
    if fired:
        carton()
        lights()
        return
    kit.place = "stuff"
    laptop(0.40, 0.02, TOP, -0.30)
    espresso(-0.355, 0.03, TOP)
    phone(-0.245, -0.255, TOP, 0.22)
    aviators(0.255, -0.262, TOP, 0.30)
    steel_plate(-0.02, -0.365, TOP, "МАКС АНДРЕЕВ", "ГЛАВА КРЕДИТНОГО ОТДЕЛА")
    r = model("chess_set", (0, 0, 0), 0, 1.0, only=["piece_king_black"])
    lo, hi = bounds(r)
    r.location = (0.330 - (lo.x + hi.x) / 2, -0.135 - (lo.y + hi.y) / 2, 0)
    r.scale = (1.0,) * 3
    rest(r, TOP)
    fountain_pen((0.105, -0.205, TOP + 0.009), (0.205, -0.115, TOP + 0.0095), 0.006)
    flush()
    kit.place = "file"
    paper_stack(-0.01, -0.095, TOP + 0.0032, 0.05, 5, image=A / "P/doc_credit.png" if (A / "P/doc_credit.png").exists() else None)
    flush()
    if actor:
        kit.place = "actor"
        kit.group = "Actor"
        suit = M("proxy suit", c="24386a", rough=0.85)
        skin = M("proxy skin", c="c98a62", rough=0.6)
        lathe(suit, 0, 0.70, 0.58, [(0, 0.15), (0.22, 0.17), (0.40, 0.195), (0.46, 0.185), (0.50, 0.13), (0.52, 0.06), (0.52, 0)], 32, 1.10, 0.60)
        lathe(skin, 0, 0.69, 1.12, [(0, 0.05), (0.03, 0.06), (0.06, 0.078), (0.13, 0.09), (0.20, 0.084), (0.235, 0.05), (0.24, 0)], 24, 0.88, 1.0)
        for k in (-1, 1):
            pipe(suit, [(k * 0.20, 0.69, 1.03), (k * 0.245, 0.62, 0.88), (k * 0.235, 0.52, 0.80), (-k * 0.10, 0.46, 0.86)], [0.06, 0.054, 0.05, 0.042], 14)
        for o in flush():
            o.visible_camera = False
    lights()


def carton():
    """Стол после увольнения: гофрокоробка с вещами, заявление и пустой бювар."""
    L = LIB
    kit.place = "stuff"
    a = lambda n, **k: L.__setitem__(n, M(n, **k))
    a("board", c="9a6f42", key="rough_linen", rep=0.34, grain=0.30, r=(0.78, 0.95), bump=0.18, spec=0.12)
    a("board in", c="8a6239", key="rough_linen", rep=0.34, grain=0.30, r=(0.82, 0.95), bump=0.18, spec=0.10)
    a("flute", c="a67c4c", rough=0.95, brushed=(420, 420, 60))
    a("tape", c="b48a4e", rough=0.12, coat=0.8, coatr=0.05, alpha=0.62, fine=0.006)
    a("bind blue", c="1b2c4c", key="rough_linen", rep=0.1, grain=0.5, r=(0.5, 0.8), bump=0.6)
    a("bind red", c="6b1b1f", key="rough_linen", rep=0.1, grain=0.5, r=(0.5, 0.8), bump=0.6)
    a("glaze", c="1f2a3a", rough=0.1, coat=1.0, coatr=0.03, fine=0.006)
    cx, cy, an = 0.055, 0.075, -0.16
    W_, D_, H_, k = 0.40, 0.28, 0.235, 0.005
    ca, sa = cos(an), sin(an)
    T = lambda px, py, pz: (cx + px * ca - py * sa, cy + px * sa + py * ca, TOP + pz)
    kit.group = "Carton"

    def slab(m, x0, x1, y0, y1, z0, z1, r=0.0012):
        v = [T(px, py, pz) for pz in (z0, z1) for px, py in ((x0, y0), (x1, y0), (x1, y1), (x0, y1))]
        poly(L[m], v, [(3, 2, 1, 0), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)], r)

    slab("board", -W_ / 2, W_ / 2, -D_ / 2, D_ / 2, 0.0005, k)
    slab("board", -W_ / 2, W_ / 2, -D_ / 2, -D_ / 2 + k, 0.0005, H_)
    slab("board in", -W_ / 2, W_ / 2, D_ / 2 - k, D_ / 2, 0.0005, H_)
    for q in (-1, 1):
        slab("board", q * (W_ / 2 - k / 2) - k / 2, q * (W_ / 2 - k / 2) + k / 2, -D_ / 2, D_ / 2, 0.0005, H_)
    # Клапаны отогнуты наружу, на торцах видна волна картона.
    for (px, py), (dx, dy), ln, wd, drop in (((0, -D_ / 2), (0, -1), 0.135, W_, 0.62), ((0, D_ / 2), (0, 1), 0.135, W_, 0.35), ((-W_ / 2, 0), (-1, 0), 0.125, D_, 0.42), ((W_ / 2, 0), (1, 0), 0.125, D_, 0.80)):
        th = drop
        n = Vector((dx * sin(th), dy * sin(th), cos(th)))
        d = Vector((dx * cos(th), dy * cos(th), -sin(th)))
        s_ = Vector((-dy, dx, 0))
        o = Vector((px, py, H_))
        v = []
        for h in (0, k):
            for a_, b_ in ((-wd / 2 + 0.002, 0), (wd / 2 - 0.002, 0), (wd / 2 - 0.008, ln), (-wd / 2 + 0.008, ln)):
                v.append(T(*(o + s_ * a_ + d * b_ + n * h)))
        poly(L["board"], v, [(3, 2, 1, 0), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)], 0.0008)
        e = [T(*(o + s_ * a_ + d * (ln + 0.0004) + n * h)) for h in (0.0006, k - 0.0006) for a_ in (-wd / 2 + 0.009, wd / 2 - 0.009)]
        poly(L["flute"], [e[0], e[1], e[3], e[2]], [(0, 1, 2, 3)])
    slab("tape", -0.027, 0.027, -D_ / 2 - 0.0005, -D_ / 2 - 0.0001, 0.0, 0.085, 0)
    text("ЛИЧНОЕ", L["ink"], T(-0.108, -D_ / 2 - 0.0008, 0.058), 0.052, (pi / 2, 0, an), "Caveat[wght].ttf", ext=0.0001, space=1.05, width=0.145)
    # Содержимое.
    kit.group = "Things"
    x = -0.165
    for m, w, h in (("bind blue", 0.026, 0.255), ("bind red", 0.032, 0.240), ("black hide", 0.022, 0.265), ("bind blue", 0.018, 0.232)):
        slab(m, x, x + w, -0.02, 0.125, 0.012, 0.012 + h)
        slab("paper", x + 0.003, x + w - 0.003, -0.018, 0.123, 0.0125, 0.0125 + h + 0.001, 0.0003)
        x += w + 0.001
    v = [T(px, py, pz) for px, py, pz in ((-0.055, -0.085, 0.115), (0.175, -0.060, 0.120), (0.170, 0.000, 0.300), (-0.062, -0.025, 0.297))]
    flush()
    p0, p1, p2, p3 = [Vector(q) for q in v]
    ux, uy = (p1 - p0).normalized(), (p3 - p0).normalized()
    nn = ux.cross(uy).normalized()
    vs = [tuple(q + nn * h) for h in (-0.004, 0) for q in (p0, p1, p2, p3)]
    poly(L["satin plate"], vs, [(3, 2, 1, 0), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)], 0.001)
    flush()
    ey = nn.cross(ux)
    e = Matrix((ux, ey, nn)).transposed().to_euler()
    c = (p0 + p1 + p2 + p3) / 4
    text("МАКС АНДРЕЕВ", L["ink"], tuple(c + ey * 0.030 + nn * 0.0002), 0.030, tuple(e), "PT_Sans-Web-Bold.ttf", ext=0.0002, space=1.10, width=0.205)
    text("ГЛАВА КРЕДИТНОГО ОТДЕЛА", L["ink"], tuple(c - ey * 0.010 + nn * 0.0002), 0.0125, tuple(e), "PT_Sans-Web-Bold.ttf", ext=0.0002, space=1.14, width=0.205)
    r = model("horse_statue_01", (0, 0, 0), 0.6, 1.05)
    rest(r, TOP + 0.150)
    q = T(0.120, 0.075, 0)
    r.location.x, r.location.y = q[0], q[1]
    r = model("chess_set", (0, 0, 0), 0, 1.0, only=["piece_king_black"])
    lo, hi = bounds(r)
    r.location = (-0.305 - (lo.x + hi.x) / 2, -0.175 - (lo.y + hi.y) / 2, 0)
    rest(r, TOP)
    kit.group = "Cable"
    pipe(L["rubber"], [T(0.02 + 0.055 * cos(i * 0.5), 0.045 + 0.030 * sin(i * 0.5), 0.236 + 0.004 * sin(i * 1.7)) for i in range(20)], 0.0032, 8)
    flush()
    kit.place = "file"
    paper_stack(-0.060, -0.200, TOP + 0.0032, 0.10, 2, image=A / "P/dismissal.png", name="Dismissal")
    fountain_pen((0.100, -0.215, TOP + 0.009), (0.205, -0.140, TOP + 0.0095), 0.006)
    flush()


def lights():
    area("Sunset", (3.0, 4.6, 1.75), (0.0, 0.6, 1.0), "ff8a4a", 300, 0.9, 1.3, "window", spread=70)
    area("Sky", (0.9, 2.6, 2.0), (0.2, 0.4, 0.8), "8a8fd0", 24, 1.4, 1.6, "window")
    area("Ceiling", (-0.2, -0.3, 2.75), (0.0, 0.35, 0.7), "e8ecff", 26, 0.9, 0.12, "ceiling", spread=95)
    area("Side", (-2.1, -1.5, 1.9), (0.0, 0.3, 0.95), "9fb4e8", 30, 0.5, 1.5, "fill", spread=100)
    area("Front", (1.0, -2.6, 2.1), (0, 0.4, 0.95), "ffd6b0", 13, 1.2, 1.2, "fill", gloss=False)
    area("Strip", (0.7, -0.9, 1.85), (0, 0.1, 0.8), "fff0dc", 4, 0.04, 1.2, "ceiling")
    area("Marble wash", (-1.2, 1.3, 2.7), (-1.2, 2.3, 1.5), "ffd8b0", 9, 0.9, 0.06, "shelf", spread=80)


MID = Vector((0, 0.45, 1.0))
CAMS = {"wide": ((-0.18, -1.90, 1.40), (-0.03, 0.55, 1.03), 40, 6.3, MID)}

if __name__ == "__main__":
    a = sys.argv[sys.argv.index("--") + 1 :]
    job, what = a[0], a[1]
    w, spp = int(a[2]), int(a[3])
    room(actor="noactor" not in a and what == "wide", fired=what == "fired")
    eye, tgt, fov, stop, foc = CAMS["wide"]
    camera(eye, tgt, fov, fstop=stop, focus=(foc - Vector(eye)).length if foc else None)
    if job == "bake":
        parts = [k for k in a[4:] if k != "noactor" and "=" not in k] or ["room", "chair", "desk", "stuff", "file"]
        name = ([k[3:] for k in a if k.startswith("as=")] or ["max-" + what])[0]
        bake(name, {k: [k] for k in parts}, w, spp)
    else:
        preview(OUT / f"max-{what}.png", w, spp)

"""Дом Вадима. blender -b --python home.py -- draft|bake wide|tin ширина сэмплы [слои]
wide — кухня ночью, tin — жестянка с накоплениями."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from props2 import *
import kit
from boss import model_, move_to


def mats():
    L = lib()
    lib2()
    a = lambda n, **k: L.__setitem__(n, M(n, **k))
    a("tiles", c="b9c4bb", key="long_white_tiles", rep=0.62, grain=0.8, r=(0.08, 0.35), bump=0.9, coat=0.5, coatr=0.05)
    a("plaster", c="8f9a8c", key="worn_plaster_wall", rep=2.0, grain=0.35, r=(0.75, 0.95), bump=0.7)
    a("gingham", c="7f2a2c", key="gingham_check", rep=0.22, keep=0.55, r=(0.8, 0.95), bump=0.9, spec=0.12, sheen=0.3)
    a("knit", c="6e7c86", key="knitted_fleece", rep=0.30, grain=0.9, r=(0.85, 1), bump=1.3, spec=0.08, sheen=0.4)
    a("linen", c="c9bfa8", key="rough_linen", rep=0.22, grain=0.7, r=(0.8, 0.95), bump=1.0, spec=0.12, sheen=0.3)
    a("enamel white", c="e6e2d6", rough=0.16, coat=0.8, coatr=0.04, fine=0.004)
    a("glaze blue", c="2f5573", rough=0.12, coat=1.0, coatr=0.03, fine=0.006)
    a("clay raw", c="a9835c", rough=0.85, fine=0.0014)
    a("cabinet", c="5d6f63", key="oak_veneer_01", rep=0.9, grain=0.35, turn=90, r=(0.42, 0.6), bump=0.6, coat=0.15, coatr=0.25)
    a("black iron", c="17181b", rough=0.5, metal=0.8, fine=0.0016)
    a("soil", c="2c1e14", rough=1.0, fine=0.002)
    return L


def mug(x, y, z, m="glaze blue", a=0.6, r=0.041, h=0.092):
    L = LIB
    kit.group = "Mug"
    lathe(L["clay raw"], x, y, z, [(0, 0), (0, r * 0.82), (0.010, r * 0.95)], 48)
    lathe(L[m], x, y, z, [(0.009, r * 0.95), (0.014, r), (h * 0.96, r * 1.02), (h, r * 0.99), (h * 0.985, r * 0.93), (0.012, r * 0.88), (0.010, 0)], 56)
    lathe(L["coffee"] if "coffee" in L else L["enamel"], x, y, z, [(h * 0.80, r * 0.93), (h * 0.80, 0)], 40)
    pts = [(x + (r + 0.026 * sin(pi * i / 14)) * cos(a), y + (r + 0.026 * sin(pi * i / 14)) * sin(a), z + h * (0.20 + 0.62 * i / 14)) for i in range(15)]
    pipe(L[m], pts, 0.0058, 14)


def wide():
    stage("0e1626", 0.30)
    L = mats()
    kit.place = "room"
    # ---- стена: плитка, штукатурка, полки
    kit.group = "Wall"
    box(L["tiles"], 0.9, 2.3, 1.18, 2.6, 0.06, 0.62, 0)
    box(L["plaster"], 0.9, 2.32, 2.2, 2.6, 0.06, 1.5, 0)
    box(L["plaster"], 0, 2.32, 0.3, 6, 0.06, 1.2, 0)
    box(L["oak"], 0.95, 2.02, 0.865, 2.6, 0.62, 0.036, 0.004)
    for i in range(4):
        box(L["cabinet"], -0.10 + 0.60 * i, 1.74, 0.44, 0.585, 0.022, 0.78, 0.004)
        lathe(L["brass aged"], -0.10 + 0.60 * i + 0.22, 1.72, 0.72, [(0, 0), (0, 0.012), (0.012, 0.014), (0.02, 0.0)], 20)
    for z in (1.52, 1.86):
        box(L["oak"], 0.92, 2.17, z, 1.5, 0.21, 0.026, 0.003)
        for x in (0.30, 1.52):
            pipe(L["black iron"], [(x, 2.08, z - 0.013), (x, 2.28, z - 0.013), (x, 2.28, z - 0.15)], 0.005, 8)
    # ---- окно слева: рама, ночь, дождь на стекле
    kit.group = "Window"
    city = M("Moscow", image=A / "P/moscow.png", emit=0.55)
    o = mesh("City", city, [(-6.2, 8.0, -1.5), (1.2, 8.0, -1.5), (1.2, 8.0, 4.0), (-6.2, 8.0, 4.0)], [(0, 1, 2, 3)], uvi=[(0.18, 0.40), (0.75, 0.40), (0.75, 1.0), (0.18, 1.0)])
    o.lightgroup = lg("window")
    move_to(o, "city")
    for x in (-1.62, -1.02, -0.42):
        box(L["enamel white"], x, 2.28, 1.72, 0.055, 0.09, 1.70, 0.006)
    for z in (0.90, 1.98, 2.55):
        box(L["enamel white"], -1.02, 2.28, z, 1.26, 0.09, 0.055, 0.006)
    box(L["enamel white"], -1.02, 2.16, 0.875, 1.36, 0.26, 0.036, 0.006)
    curtain("Linen", L["linen"], -0.72, -0.30, 2.12, 0.92, 2.62, 5, deep=0.030, seed=4)
    curtain("Linen L", L["linen"], -1.85, -1.42, 2.12, 0.92, 2.62, 5, deep=0.030, seed=9)
    pipe(L["black iron"], [(-1.95, 2.12, 2.64), (-0.22, 2.12, 2.64)], 0.010, 12)
    flush()
    # ---- жизнь на полках
    for n, x, y, z, k, r_ in (("vintage_electric_kettle", 0.62, 1.98, 0.883, 1.0, 0.6), ("wicker_basket_01", 1.10, 2.0, 0.883, 0.55, 0.2), ("potted_plant_04", -0.98, 2.14, 0.893, 0.42, 0.0),
                              ("standing_picture_frame_01", 0.40, 2.14, 1.533, 0.62, 0.25), ("mantel_clock_01", 0.86, 2.14, 1.873, 0.55, 0.0)):
        try:
            q = model(n, (x, y, 0), r_, k)
            rest(q, z)
            lo, hi = bounds(q)
            print(n, [round(v, 2) for v in (*lo, *hi)])
        except Exception as e:
            print("skip", n, e)
    r = random.Random(6)
    kit.group = "Shelf jars"
    for i in range(5):  # банки с крупой
        x = 0.62 + 0.098 * i
        lathe(L["crystal"], x, 2.15, 1.533, [(0, 0), (0, 0.040), (0.004, 0.043), (0.115, 0.043), (0.125, 0.036), (0.125, 0.033), (0.112, 0.040), (0.006, 0.040), (0.005, 0)], 36)
        m = ("cork", "note edges", "coffee bean", "oak", "strap")[i]
        if m not in L:
            L[m] = M(m, c="2a1408", rough=0.5, fine=0.004)
        lathe(L[m], x, 2.15, 1.539, [(0, 0), (0, 0.0385), (0.07 + 0.03 * r.random(), 0.0385), (0.075 + 0.03 * r.random(), 0)], 30)
        lathe(L["oak"], x, 2.15, 1.655, [(0, 0), (0, 0.041), (0.016, 0.041), (0.018, 0.038), (0.018, 0)], 30)
    x = 1.18
    for i in range(6):
        w = r.uniform(0.018, 0.034)
        m = r.choice(["bookA", "bookB", "bookC", "bookD"])
        if m not in L:
            L[m] = M(m, c={"bookA": "7a2b22", "bookB": "2b4a56", "bookC": "b08a4a", "bookD": "3a3a3e"}[m], key="rough_linen", rep=0.1, grain=0.5, r=(0.5, 0.8), bump=0.6)
        box(L[m], x + w / 2, 2.16, 1.533 + 0.105, w - 0.001, 0.15, 0.21 - r.uniform(0, 0.03), 0.001)
        x += w
    for i in range(3):
        mug(0.30 + 0.115 * i, 2.15, 1.873, ("glaze blue", "enamel white", "clay raw")[i], 0.4 + i)
    # Лампа над столом: чёрная эмаль снаружи, белая внутри.
    kit.group = "Pendant"
    lx, ly, lz = 0.38, 1.05, 1.66
    lathe(L["enamel"], lx, ly, lz, [(0, 0.150), (0.002, 0.152), (0.040, 0.128), (0.085, 0.070), (0.115, 0.036), (0.150, 0.030), (0.165, 0.020), (0.170, 0)], 64)
    inn = lampglass("pendant in", "fff4de", "ffcf90", 3.2, 0.5)
    lathe(inn, lx, ly, lz, [(0.001, 0.149), (0.038, 0.125), (0.082, 0.066), (0.108, 0.030), (0.108, 0)], 64)
    bead(glowing("pendant bulb", "ffdca0", 40, 14), lx, ly, lz + 0.045, 0.028, 24)
    pipe(L["rubber"], [(lx, ly, lz + 0.165), (lx, ly, 3.0)], 0.0035, 8)
    for o in flush():
        if "pendant" in o.name:
            o.lightgroup = lg("lamp")
    spot("Pendant", (lx, ly, lz + 0.03), (lx, ly - 0.10, 0), "ffcf90", 95, 118, 0.6, 0.05, "lamp")
    # ---- стол
    kit.place = "desk"
    kit.group = "Table"
    box(L["oak"], 0, 0.15, 0.735, 1.7, 0.90, 0.036, 0.006)
    flush()
    kit.place = "stuff"
    mug(-0.285, 0.02, 0.753, "glaze blue", 2.6)
    kit.group = "Bills"  # квитанции и карандаш
    paper_stack(0.10, -0.12, 0.7535, 0.22, 3, 0.148, 0.210, name="Bills")
    pipe(L["strap"], [(0.02, -0.20, 0.7600), (0.165, -0.115, 0.7600)], 0.0036, 6)
    pipe(L["ink"], [(0.165, -0.115, 0.7600), (0.176, -0.1085, 0.7596)], [0.0034, 0.0003], 6)
    flush()
    kit.place = "actor"
    kit.group = "Actor"
    suit = M("proxy suit", c="24344a", rough=0.85)
    skin = M("proxy skin", c="d59a72", rough=0.6)
    lathe(suit, 0, 0.72, 0.58, [(0, 0.16), (0.22, 0.18), (0.40, 0.20), (0.46, 0.19), (0.50, 0.13), (0.52, 0.06), (0.52, 0)], 32, 1.12, 0.62)
    lathe(skin, 0, 0.70, 1.11, [(0, 0.05), (0.03, 0.06), (0.06, 0.08), (0.13, 0.093), (0.20, 0.088), (0.24, 0.05), (0.245, 0)], 24, 0.9, 1.0)
    for o in flush():
        o.visible_camera = False
    area("Moon", (-1.6, 2.0, 1.9), (0, 0.6, 0.9), "7f9ff0", 40, 0.9, 1.3, "window", spread=110)
    area("Fill", (-1.2, -1.5, 1.7), (0, 0.5, 1.0), "9fb4e0", 10, 1.0, 1.0, "fill", gloss=False)
    area("Kitchen", (1.1, 1.2, 2.4), (0.9, 2.2, 1.3), "ffc88c", 16, 0.9, 0.2, "lamp", spread=110)


def tin():
    """Жестянка из-под печенья: купюры под резинкой, мелочь, тетрадь с расчётами."""
    stage("131419", 0.35)
    L = mats()
    a = lambda n, **k: L.__setitem__(n, M(n, **k))
    a("tin lacquer", c="123a5a", rough=0.24, metal=0.3, coat=0.8, coatr=0.05, wear=0.4, worn=(2.2, 1.9, 1.5), fine=0.004)
    a("tin raw", c="b7b6ae", rough=0.26, metal=1, fine=0.003, smudge=0.15)
    a("tin gold", c="c59a4a", rough=0.28, metal=0.9, fine=0.004)
    a("rubber band", c="b0562a", rough=0.55, fine=0.002)
    a("nickel", c="c3bfb2", rough=0.24, metal=1, fine=0.0014)
    kit.place = "desk"
    kit.group = "Table"
    box(L["oak"], 0, 0, -0.02, 1.6, 1.8, 0.04, 0)

    def cloth(u, v):
        x, y = (u - 0.5) * 0.62, (v - 0.5) * 0.70
        k = 0.0022 * sin(19 * x + 7 * y) + 0.0018 * sin(31 * y - 11 * x + 1) + 0.0012 * sin(57 * x + 41 * y)
        e = max(abs(2 * u - 1), abs(2 * v - 1))
        ca, sa = cos(0.16), sin(0.16)
        return (0.0 + x * ca - y * sa, 0.01 + x * sa + y * ca, 0.0072 + k * (0.5 + 0.8 * e))

    sheet("Cloth", L["gingham"], cloth, 150, 160, 0.62, 0.70)
    flush()
    kit.place = "stuff"
    kit.group = "Tin"
    R, H_ = 0.118, 0.066
    lathe(L["tin lacquer"], 0, 0.02, 0.0085, [(0, 0), (0, R * 0.97), (0.003, R), (H_ - 0.006, R), (H_ - 0.004, R + 0.0012), (H_, R + 0.0012)], 96)
    lathe(L["tin raw"], 0, 0.02, 0.0085, [(H_, R + 0.0012), (H_ + 0.0012, R), (H_, R - 0.0014), (0.0022, R - 0.0016), (0.0020, 0)], 96)
    for z0 in (0.010, H_ - 0.013):
        lathe(L["tin gold"], 0, 0.02, 0.0085, [(z0, R + 0.0003), (z0 + 0.0028, R + 0.0003)], 96)
    for i in range(24):  # литография по борту
        t = 2 * pi * i / 24
        x, y = (R + 0.0006) * cos(t), 0.02 + (R + 0.0006) * sin(t)
        lathe(L["tin gold"], x, y, 0.0085 + 0.030, [(-0.008, 0), (-0.004, 0.0035), (0, 0.0055), (0.004, 0.0035), (0.008, 0)], 8, 0.6, 0.6)
    # Крышка прислонена сзади.
    lid = []
    tilt = 1.05
    c = Vector((0.085, 0.185, 0.079))
    q = Euler((tilt, 0.0, -0.25)).to_matrix()

    def disc(m, prof):
        v, f = [], []
        n = 96
        for h, r_ in prof:
            for j in range(n):
                t = 2 * pi * j / n
                v.append(tuple(c + q @ Vector((r_ * cos(t), r_ * sin(t), h))))
        for i in range(len(prof) - 1):
            for j in range(n):
                f.append((i * n + j, i * n + (j + 1) % n, i * n + n + (j + 1) % n, i * n + n + j))
        poly(m, v, f, smooth=True)

    disc(L["tin lacquer"], [(0, R + 0.003), (0.013, R + 0.003), (0.0155, R - 0.002), (0.0165, R * 0.80), (0.0185, R * 0.78), (0.0190, 0)])
    disc(L["tin raw"], [(0, R + 0.003), (0.0, R + 0.0016), (0.0118, R + 0.0014), (0.0125, 0)])
    for r_ in (R * 0.93, R * 0.72, R * 0.69):
        k = 0.0162 if r_ > R * 0.8 else 0.0190
        pts = [tuple(c + q @ Vector((r_ * cos(2 * pi * i / 90), r_ * sin(2 * pi * i / 90), k))) for i in range(90)]
        pipe(L["tin gold"], pts, 0.0011, 6, True)
    flush()
    e = tuple(q.to_euler())
    for t_, dy, h in (("ПЕЧЕНЬЕ", 0.012, 0.030), ("К ЧАЮ", -0.022, 0.016)):
        text(t_, L["tin gold"], tuple(c + q @ Vector((0, dy, 0.0193))), h, e, "Oranienbaum-Regular.ttf", ext=0.0003, space=1.1, width=0.13)
    # Рулоны и стопка купюр под резинкой.
    r = random.Random(5)

    def roll(x, y, z, a_, ln=0.066, rr=0.0165, m="note"):
        d = Vector((cos(a_), sin(a_), 0))
        n_ = Vector((-sin(a_), cos(a_), 0))
        turns, N = 3.4, 130

        def fn(u, v):
            t = 2 * pi * turns * u
            k = rr * (0.45 + 0.55 * u) + 0.0004 * sin(7 * t)
            return tuple(Vector((x, y, z + rr)) + d * ((v - 0.5) * ln) + n_ * (k * cos(t)) + Vector((0, 0, k * sin(t))))

        sheet("Roll", L[m], fn, N, 3, 0.156, 0.066, img=True)
        kit.group = "Bands"
        for s_ in (-0.004, 0.003):
            pts = [tuple(Vector((x, y, z + rr)) + d * (s_ + 0.0012 * sin(3 * w)) + n_ * ((rr + 0.0012) * cos(w)) + Vector((0, 0, (rr + 0.0012) * sin(w)))) for w in [2 * pi * i / 40 for i in range(40)]]
            pipe(L["rubber band"], pts, 0.0011, 8, True)

    base = 0.0085 + 0.004
    for x, y, z, t in ((-0.052, 0.058, base, 0.35), (-0.066, 0.004, base, 1.25), (0.050, 0.068, base, -0.45), (-0.018, -0.040, base, 0.15), (0.062, 0.010, base, 1.75), (-0.010, 0.030, base + 0.022, 0.8), (0.026, 0.052, base + 0.026, -0.2)):
        roll(x, y, z, t)
    for i in range(22):
        x, y = r.uniform(-0.085, 0.085), 0.02 + r.uniform(-0.085, 0.085)
        if hypot(x, y - 0.02) > 0.098:
            continue
        kit.group = "Coins"
        m = r.choice(["nickel", "brass aged", "nickel", "copper"])
        k = r.choice([0.0100, 0.0115, 0.0125])
        t1, t2 = r.uniform(-0.25, 0.25), r.uniform(-0.25, 0.25)
        c_ = Vector((x, y, base + r.uniform(0.001, 0.006)))
        E_ = Euler((t1, t2, 0)).to_matrix()
        v, f = [], []
        pr = [(0, 0), (0, k * 0.96), (0.0004, k), (0.0013, k), (0.0017, k * 0.96), (0.0015, k * 0.86), (0.0015, 0)]
        for h, q_ in pr:
            for j in range(32):
                w = 2 * pi * j / 32
                v.append(tuple(c_ + E_ @ Vector((q_ * cos(w), q_ * sin(w), h))))
        for i_ in range(len(pr) - 1):
            for j in range(32):
                f.append((i_ * 32 + j, i_ * 32 + (j + 1) % 32, i_ * 32 + 32 + (j + 1) % 32, i_ * 32 + 32 + j))
        poly(L[m], v, f, smooth=True)
    # Тетрадь: сколько отложил за каждый месяц.
    kit.group = "Notebook"
    box(L["burgundy hide"], -0.112, -0.190, 0.0115, 0.158, 0.208, 0.0030, 0.0012, 0.16)
    paper_stack(-0.112, -0.190, 0.0132, 0.16, 5, 0.148, 0.200, image=A / "P/savings.png", name="Savings")
    pipe(L["strap"], [(0.040, -0.205, 0.0140), (0.150, -0.125, 0.0140)], 0.0037, 6)
    pipe(L["ink"], [(0.040, -0.205, 0.0140), (0.030, -0.2122, 0.0134)], [0.0034, 0.0003], 6)
    flush()
    area("Pendant", (0.25, 0.25, 0.75), (0, 0, 0), "ffcf90", 11, 0.10, 0.10, "lamp", spread=120)
    area("Window", (-0.9, 0.6, 0.5), (0, 0, 0), "86a2f0", 9, 0.5, 0.5, "window", spread=100)
    area("Rake", (0.7, -0.5, 0.35), (0, 0, 0), "ffe0b8", 3, 0.4, 0.05, "lamp")


CAMS = {
    "wide": ((0.0, -1.55, 1.34), (0.0, 0.5, 1.10), 38, 2.8, (0, 0.5, 1.1), ["room", "desk", "stuff"]),
    "tin": ((0.00, -0.52, 0.57), (-0.026, -0.014, 0.0), 42, 9, (0, 0, 0.03), ["desk", "stuff"]),
}

if __name__ == "__main__":
    a = sys.argv[sys.argv.index("--") + 1 :]
    job, what = a[0], a[1]
    w, spp = int(a[2]), int(a[3])
    globals()[what]()
    eye, tgt, fov, stop, foc, parts = CAMS[what]
    camera(eye, tgt, fov, fstop=stop, focus=(Vector(foc) - Vector(eye)).length)
    if job == "bake":
        parts = [k for k in a[4:] if "=" not in k] or parts
        bake("home-" + what, {k: [k] for k in parts}, w, spp)
    else:
        preview(OUT / f"home-{what}.png", w, spp)

"""Реквизит клуба, денег и дома. Размеры в метрах, опора — z."""
from props import *
import props, kit


def lib2():
    L = LIB
    a = lambda n, **k: L.__setitem__(n, M(n, **k))
    a("velvet wine", c="4a0c1c", key="velour_velvet", rep=0.24, grain=0.6, r=(0.7, 0.95), bump=0.6, sheen=1.0, sheenr=0.30, spec=0.12)
    a("velvet drape", c="3a0a18", key="velour_velvet", rep=0.24, grain=0.6, r=(0.75, 0.95), bump=0.7, sheen=0.9, sheenr=0.34, spec=0.12)
    a("cognac hide", c="6b341a", key="brown_leather", rep=0.34, grain=1.0, r=(0.26, 0.5), bump=1.0, spec=0.55, wear=0.35, worn=(0.8, 0.6, 0.45))
    a("pleat", c="e6cfa6", key="crepe_satin", rep=0.12, grain=0.8, r=(0.5, 0.75), bump=0.8, sheen=0.3)
    a("cork", c="b98a58", rough=0.9, fine=0.0016)
    a("kraft", c="a37a4c", key="rough_linen", rep=0.2, grain=0.35, r=(0.8, 0.95), bump=0.15, spec=0.15)
    a("copper", c="b5623a", rough=0.18, metal=1, brushed=(900, 80, 80))
    a("cast iron", c="1b1c1f", rough=0.55, metal=0.7, fine=0.0014)
    a("note edges", c="cfc8ae", rough=0.9, brushed=(6, 6, 5200))
    a("strap", c="cfc4a6", key="rough_linen", rep=0.09, grain=0.25, r=(0.7, 0.9), bump=0.12, spec=0.2)
    a("strap line", c="9a5a1c", rough=0.7)
    a("note", c="dfe2d0", key="rough_linen", rep=0.05, grain=0.10, r=(0.72, 0.9), bump=0.10, spec=0.2, image=A / "P/period.jpg")
    a("hammered", c="cdd1d4", rough=0.13, metal=1, fine=0.011)
    a("oak", c="b07a46", key="oak_veneer_01", rep=0.9, grain=1.1, r=(0.38, 0.6), bump=0.5, coat=0.25, coatr=0.2)
    a("porcelain", c="ece8e0", rough=0.10, coat=0.8, coatr=0.02, sss=0.1)
    L["champagne"] = glass("champagne", "e8c66a", 0.0, 1.34)
    L["green glass"] = glass("green glass", "2f6b3a", 0.0, 1.5)
    L["black glass b"] = M("black glass b", c="0b1410", rough=0.04, spec=0.7, coat=1, coatr=0.01)
    L["amber glass"] = glass("amber glass", "8a4210", 0.0, 1.5)
    L["foil"] = M("foil", c="c9a04a", rough=0.28, metal=1, fine=0.0022)
    return L


# ---------------------------------------------------------------- деньги
_packs = []


def pack_protos():
    """Пять разных пачек по 100 листов: обрез, верхний лист с печатью, бандероль."""
    _packs.clear()
    L = LIB
    was = kit.place
    kit.place = "proto"
    for q in range(5):
        r = random.Random(40 + q)
        kit.group = f"Pack {q}"
        box(L["note edges"], 0, 0, 0.0054, 0.1545, 0.0652, 0.0102, 0.0003)
        for k in range(12):  # отдельные листы выступают
            box(L["note edges"], r.uniform(-0.0007, 0.0007), r.uniform(-0.0005, 0.0005), 0.0008 + 0.0009 * k, 0.1558, 0.0662, 0.00022, 0)
        bx = r.uniform(0.022, 0.036)
        ph = r.uniform(-2, 3)

        def top(u, v, h=0.0, ph=ph, bx=bx):
            x, y = (u - 0.5) * 0.156, (v - 0.5) * 0.0663
            d = (x - bx) / 0.112
            c = d * d * (0.0013 + 0.0009 * sin(80 * y + ph)) + 0.0022 * abs(x / 0.078) ** 12 * abs(y / 0.033) ** 6
            return (x, y, 0.0114 + h + c + 0.00022 * sin(89 * x + ph + 36 * y) * d)

        sheet(f"Note {q}", L["note"], top, 34, 14, 0.156, 0.0663, img=True, where="proto")
        sheet(f"Under {q}", L["note edges"], lambda u, v: tuple(Vector(top(u, v)) - Vector((0.0004, -0.0003, 0.00035))), 34, 14, 0.156, 0.0663, where="proto")
        box(L["strap"], bx, 0, 0.0060, 0.030, 0.0672, 0.0126, 0.0004)
        for dx in (-0.0118, 0.0118):
            box(L["strap line"], bx + dx, 0, 0.0060, 0.0016, 0.0674, 0.01275, 0)
        t = text("10 000 $", L["strap line"], (bx, 0, 0.01236), 0.0088, (0, 0, pi / 2), "PT_Sans-Web-Bold.ttf", ext=0.00005, where="proto")
        made = flush()
        c = layer("proto")
        _packs.append([o for o in c.objects if o not in sum(_packs, [])])
    for p in _packs:
        for o in p:
            layer("proto").objects.unlink(o)
    kit.place = was


def pack(x, y, z, a=0.0, tilt=(0, 0), seed=0, where=None):
    if not _packs:
        pack_protos()
    w = Matrix.Translation((x, y, z)) @ Euler((tilt[0], tilt[1], a)).to_matrix().to_4x4()
    bpy.context.view_layer.update()
    for o in _packs[seed % len(_packs)]:
        k = o.copy()
        k.matrix_world = w @ (Matrix.Translation(o.location) @ o.rotation_euler.to_matrix().to_4x4() @ Matrix.Diagonal((*o.scale, 1)))
        layer(where or kit.place).objects.link(k)


# ---------------------------------------------------------------- стекло и бар
BOTTLES = {
    # высота, профиль (доля высоты, радиус), стекло, цвет этикетки
    "whisky": (0.29, [(0, 0), (0, 0.036), (0.02, 0.041), (0.60, 0.041), (0.68, 0.030), (0.74, 0.0155), (0.93, 0.0145), (0.935, 0.0165), (0.965, 0.0165), (0.965, 0.0)], "amber glass"),
    "wine": (0.31, [(0, 0), (0, 0.033), (0.015, 0.0375), (0.58, 0.0375), (0.70, 0.022), (0.76, 0.0145), (0.97, 0.0140), (0.98, 0.0155), (1.0, 0.0155), (1.0, 0.0)], "black glass b"),
    "vodka": (0.30, [(0, 0), (0, 0.034), (0.02, 0.0375), (0.66, 0.0375), (0.72, 0.034), (0.76, 0.017), (0.93, 0.0150), (0.93, 0.0)], "crystal"),
    "gin": (0.24, [(0, 0), (0, 0.041), (0.02, 0.046), (0.55, 0.046), (0.66, 0.036), (0.74, 0.017), (0.92, 0.0160), (0.92, 0.0)], "green glass"),
    "cognac": (0.21, [(0, 0), (0, 0.040), (0.03, 0.052), (0.30, 0.060), (0.52, 0.046), (0.66, 0.020), (0.92, 0.0145), (0.92, 0.0)], "amber glass"),
    "champagne": (0.32, [(0, 0), (0, 0.040), (0.02, 0.0445), (0.50, 0.0445), (0.66, 0.030), (0.78, 0.0165), (0.93, 0.0145), (0.94, 0.0175), (0.99, 0.0165), (1.0, 0.012), (1.0, 0.0)], "black glass b"),
}


def bottle(x, y, z, kind, label="efe3c8", cap="brass polished", turn=0.0, tag=None, n=36, sc=1.0):
    L = LIB
    H_, prof, g = BOTTLES[kind]
    H_ *= sc
    v, f = [], []
    rows = [(h * H_, r * sc) for h, r in prof]
    for h, r in rows:
        for j in range(n):
            a = 2 * pi * j / n
            v.append((x + r * cos(a), y + r * sin(a), z + h))
    for i in range(len(rows) - 1):
        for j in range(n):
            e = (j + 1) % n
            f.append((i * n + j, i * n + e, i * n + n + e, i * n + n + j))
    mesh("Bottle", L[g], v, f, smooth=True)
    kit.group = "Bottle trim"
    body = max(r for _, r in rows)
    top = rows[-1][0]
    neck = rows[-2][1]
    if kind == "champagne":
        lathe(L["foil"], x, y, z, [(top * 0.70, body * 0.62), (top * 0.80, neck * 1.16), (top * 0.94, neck * 1.12), (top * 0.955, neck * 1.28), (top * 1.0, neck * 1.15), (top * 1.012, neck * 0.7), (top * 1.012, 0)], 40, flute=(20, 0.05))
    else:
        lathe(L[cap], x, y, z, [(top * 0.90, neck * 1.08), (top * 0.90, neck * 1.14), (top * 1.06, neck * 1.14), (top * 1.07, neck * 1.0), (top * 1.07, 0)], 28)
    if label:
        m = L.get("lb " + label) or L.setdefault("lb " + label, M("lb " + label, c=label, key="rough_linen", rep=0.06, grain=0.15, r=(0.5, 0.75), bump=0.1))
        a0, a1 = turn - 1.15, turn + 1.15
        z0, z1 = top * 0.16, top * 0.46

        def fn(u, w):
            a = -pi / 2 + a0 + (a1 - a0) * u
            return (x + (body + 0.0004) * cos(a), y + (body + 0.0004) * sin(a), z + z0 + (z1 - z0) * w)

        sheet("Label", m, fn, 20, 2, 0.08, 0.08)
        for w0, w1 in ((0.05, 0.075), (0.92, 0.945)):
            sheet("Label line", L["gold foil"], lambda u, w: tuple(Vector(fn(u, w0 + (w1 - w0) * w)) + Vector((cos(-pi / 2 + a0 + (a1 - a0) * u), sin(-pi / 2 + a0 + (a1 - a0) * u), 0)) * 0.0002), 20, 1, 0.08, 0.004)
        if tag:
            text(tag, L["ink"], (x, y - body - 0.0009, z + (z0 + z1) / 2), 0.017, (pi / 2, 0, 0), "Oranienbaum-Regular.ttf", ext=0.0001, width=body * 1.5)


def champagne_bucket(x, y, z, r=0.105, h=0.20):
    """Чеканное ведёрко со льдом и бутылкой."""
    L = LIB
    kit.group = "Bucket"
    lathe(L["hammered"], x, y, z, [(0, 0), (0, r * 0.62), (0.006, r * 0.70), (0.012, r * 0.62), (0.022, r * 0.66), (h * 0.4, r * 0.84), (h * 0.8, r * 0.96), (h, r)], 72)
    lathe(L["chrome"], x, y, z, [(h - 0.004, r), (h + 0.004, r + 0.004), (h + 0.009, r), (h + 0.004, r - 0.004), (h - 0.03, r - 0.004)], 72)
    for q in (-1, 1):
        pts = [(x + q * (r * 0.93 + 0.022 * sin(pi * i / 12)), y + 0.034 * cos(pi * i / 12), z + h * 0.78 + 0.0) for i in range(13)]
        pipe(L["brass polished"], pts, 0.0042, 12)
        for k in (-1, 1):
            bead(L["brass polished"], x + q * r * 0.93, y + k * 0.034, z + h * 0.78, 0.0085)
    rr = random.Random(8)
    for i in range(34):
        a, d = rr.uniform(0, 6.28), r * 0.86 * sqrt(rr.random())
        ice_cube(x + d * cos(a), y + d * sin(a), z + h - 0.018 + rr.uniform(-0.008, 0.014), 0.028, rr)
    lathe(L["water"], x, y, z, [(h - 0.040, r * 0.90), (h - 0.039, 0)], 48)
    flush()


def ice_cube(x, y, z, a, rr):
    rot = Euler((rr.uniform(-1, 1), rr.uniform(-1, 1), rr.uniform(0, 3))).to_matrix()
    vs = [tuple(Vector((x, y, z)) + rot @ Vector((i * a / 2, j * a / 2, q * a / 2))) for q in (-1, 1) for i, j in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
    o = mesh("Ice", LIB["ice"], vs, [(3, 2, 1, 0), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)])
    b = o.modifiers.new("b", "BEVEL")
    b.width = a * 0.17
    b.segments = 4
    o.data.polygons.foreach_set("use_smooth", [True] * len(o.data.polygons))


def pleated_lamp(x, y, z, sc=1.0, grp="lamp", power=1.0):
    """Лампа с плиссированным абажуром: латунь, шёлк, бахрома."""
    L = LIB
    kit.group = "Pleated lamp"
    S = sc
    lathe(L["brass"], x, y, z, [(h * S, r * S) for h, r in [(0, 0), (0, 0.060), (0.005, 0.063), (0.012, 0.060), (0.017, 0.046), (0.024, 0.028), (0.034, 0.016), (0.046, 0.013), (0.060, 0.018), (0.072, 0.020), (0.084, 0.014), (0.100, 0.0085), (0.180, 0.0075), (0.196, 0.012), (0.204, 0.012), (0.212, 0.006), (0.216, 0)]], 56)
    sh = lampglass("pleat glow", "f0cf98", "ffb45c", 0.95 * power, 0.40)
    N = 84
    v, f = [], []
    rows = 14
    for i in range(rows + 1):
        t = i / rows
        r = (0.088 - 0.036 * t - 0.010 * sin(pi * t)) * S
        for j in range(N * 2):
            a = 2 * pi * j / (N * 2)
            k = r * (1.0 + (0.018 if j % 2 else -0.018))
            v.append((x + k * cos(a), y + k * sin(a), z + (0.165 + 0.120 * t) * S))
    n = N * 2
    f = [(i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j) for i in range(rows) for j in range(n)]
    o = mesh("Pleats", sh, v, f)
    o.lightgroup = lg(grp)
    for h, r in ((0.165, 0.0885), (0.285, 0.0525)):
        pipe(L["brass polished"], [(x + r * S * cos(2 * pi * i / 60), y + r * S * sin(2 * pi * i / 60), z + h * S) for i in range(60)], 0.0017 * S, 8, True)
    for i in range(120):  # бахрома
        a = 2 * pi * i / 120
        pipe(L["gold foil"], [(x + 0.0885 * S * cos(a), y + 0.0885 * S * sin(a), z + 0.164 * S), (x + 0.0890 * S * cos(a), y + 0.0890 * S * sin(a), z + (0.150 + 0.001 * sin(9 * a)) * S)], 0.0008 * S, 5)
    point("Pleat bulb", (x, y, z + 0.215 * S), "ffb060", 3.2 * power, 0.02, grp)


def back_bar(x0, x1, y, z0, zs, seed=5, grp="bar", dens=0.092):
    """Полки с подсветкой и бутылками. Зеркало за ними."""
    L = LIB
    kit.group = "Back bar"
    L["mirror"] = L.get("mirror") or M("mirror", c="6a5a52", rough=0.05, metal=1, smudge=0.05)
    box(L["mirror"], (x0 + x1) / 2, y + 0.17, (z0 + zs[-1] + 0.4) / 2, x1 - x0, 0.01, zs[-1] + 0.4 - z0, 0)
    r = random.Random(seed)
    kinds = ["whisky", "wine", "vodka", "gin", "cognac", "whisky", "champagne"]
    for z in zs:
        gl = glowing("Bar strip", "ffa64a", 10.0, 3.2)
        o = mesh("Bar strip", gl, [(x0, y - 0.115, z + 0.012), (x1, y - 0.115, z + 0.012), (x1, y - 0.10, z + 0.012), (x0, y - 0.10, z + 0.012)], [(0, 1, 2, 3)])
        o.lightgroup = lg(grp)
        box(L["brass"], (x0 + x1) / 2, y - 0.124, z, x1 - x0, 0.010, 0.026, 0.002)
        box(L["walnut"], (x0 + x1) / 2, y, z, x1 - x0, 0.24, 0.018, 0.001)
        k = max(1, int((x1 - x0) / 1.2))
        for i in range(k):
            c = x0 + (i + 0.5) * (x1 - x0) / k
            area("Bar light", (c, y + 0.10, z + 0.016), (c, y - 0.02, z + 0.5), "ffa24a", 7, (x1 - x0) / k, 0.04, grp)
        x = x0 + 0.05
        while x < x1 - 0.05:
            q = r.choice(kinds)
            for i in range(r.choice([1, 2, 2, 3])):
                if x > x1 - 0.05:
                    break
                bottle(x, y - 0.02 + r.uniform(-0.03, 0.03), z + 0.012, q, r.choice(["efe3c8", "c8a24c", "e8e2d6", "7a1c20", "1d2430"]), r.choice(["brass polished", "enamel", "ink red", "chrome"]), r.uniform(-0.6, 0.6), n=20, sc=r.uniform(0.92, 1.08))
                x += dens
            x += r.uniform(0, 0.04)
    flush()


# ---------------------------------------------------------------- неон
def _arc(cx, cz, rx, rz, a0, a1, n=26):
    return [(cx + rx * cos(a0 + (a1 - a0) * i / n), cz + rz * sin(a0 + (a1 - a0) * i / n)) for i in range(n + 1)]


LETTER = {
    "V": lambda w, h: [[(0.0, h), (w / 2, 0), (w, h)]],
    "O": lambda w, h: [_arc(w / 2, h / 2, w / 2, h / 2, pi / 2, pi / 2 + 2 * pi, 44)],
    "D": lambda w, h: [[(0, 0), (0, h)] + _arc(w * 0.34, h / 2, w * 0.66, h / 2, pi / 2, -pi / 2, 26) + [(0, 0)]],
}


def neon_word(word, cx, y, z, h, tube_c="ff3a5e", power=26.0, camera_=5.0, back="enamel", rim="brass polished", w=0.72, gap=0.26, r=0.0075, lights_=9.0):
    """Буквы-короба с латунным кантом и двойной неоновой трубкой. Каждая буква — своя группа света."""
    L = LIB
    W_ = w * h
    n = len(word)
    x = cx - (n * W_ + (n - 1) * gap * h) / 2
    for i, ch in enumerate(word):
        g = f"n{i}"
        st = LETTER[ch](W_, h)
        gl = glowing(f"neon {i}", tube_c, power, camera_)
        for s_ in st:
            pts = [(x + a, b) for a, b in s_]
            kit.group = "Neon back"
            # короб: толстая плоская обводка штриха
            pipe(L[back], [(a, y + 0.020, z + b) for a, b in pts], 0.052 * h / 0.3, 4)
            kit.group = "Neon rim"
            pipe(L[rim], [(a, y - 0.012, z + b) for a, b in pts], 0.0, 4) if False else None
            for d in (-0.016, 0.016):
                q = []
                for j, (a, b) in enumerate(pts):
                    a0, b0 = pts[max(0, j - 1)]
                    a1, b1 = pts[min(len(pts) - 1, j + 1)]
                    if ch == "O":
                        a0, b0 = pts[(j - 1) % (len(pts) - 1)]
                        a1, b1 = pts[(j + 1) % (len(pts) - 1)]
                    t = Vector((a1 - a0, b1 - b0)).normalized()
                    q.append((a - t.y * d * h / 0.3, y - 0.030, z + b + t.x * d * h / 0.3))
                vs0 = len(q)
                kit.group = f"Tube {i} {d}"
                pipe(gl, q, r * h / 0.3, 10)
            for a, b in pts[:: max(1, len(pts) // 5)]:  # стеклянные держатели
                pipe(L["porcelain"], [(a, y + 0.0, z + b), (a, y - 0.03, z + b)], 0.004, 8)
        for o in flush():
            if "Tube" in o.name:
                o.lightgroup = lg(g)
        area(f"Neon {i}", (x + W_ / 2, y - 0.05, z + h / 2), (x + W_ / 2, y + 1, z + h / 2), tube_c, lights_ * 0.5, W_, h, g, gloss=False)
        area(f"Neon {i}", (x + W_ / 2, y - 0.05, z + h / 2), (x + W_ / 2, y - 1, z + h / 2 - 0.4), tube_c, lights_, W_, h, g, gloss=False)
        x += W_ + gap * h

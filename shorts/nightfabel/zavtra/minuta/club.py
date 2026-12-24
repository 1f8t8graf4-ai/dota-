"""VOODOO и всё вокруг денег. blender -b --python club.py -- draft|bake <план> ширина сэмплы [слои]
Планы: wide — столик Миши, neon — вход и вывеска, italy — диван в стройке, board — образцы японца,
safe — пустой сейф, stack — половина суммы и телефон."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from props2 import *
import kit
from boss import model_, move_to

TT = 0.80  # высота стола Миши


def marble_table(x0, y0, x1, y1, top, m="nero"):
    """Мраморная плита с фаской и латунным кантом."""
    L = LIB
    kit.group = "Marble table"
    box(L[m], (x0 + x1) / 2, (y0 + y1) / 2, top - 0.014, x1 - x0, y1 - y0, 0.028, 0.004)
    prof = [(0.0, -0.002), (0.004, -0.003), (0.0065, -0.008), (0.0065, -0.022), (0.004, -0.027), (0.0, -0.028)]
    moulding(L["brass polished"], x0, y0, x1, y1, top, prof)
    moulding(L["brass"], x0 + 0.03, y0 + 0.03, x1 - 0.03, y1 - 0.03, top, [(0, -0.028), (0, -0.075), (-0.02, -0.075)])


def wide():
    stage("140a18", 0.22)
    L = lib2_all()
    kit.place = "room"
    # ---- задний план: бар, зеркало, портьеры, люстра
    back_bar(-1.7, 1.7, 3.6, 0.7, [0.86, 1.19, 1.52, 1.85], 5)
    kit.group = "Arch"
    for q in (-1, 1):
        box(L["walnut"], q * 2.45, 4.0, 1.6, 0.26, 0.40, 3.4, 0.01)
        for k in (-0.08, 0, 0.08):
            box(L["brass"], q * 2.45 + k, 3.795, 1.6, 0.010, 0.006, 3.2, 0.001)
    box(L["walnut"], 0, 3.98, 2.52, 5.2, 0.44, 0.24, 0.01)
    box(L["brass polished"], 0, 3.755, 2.42, 5.2, 0.006, 0.014, 0.001)
    box(L["ebony"], 0, 2.9, 0.42, 4.6, 0.6, 0.84, 0.01)
    box(L["brass polished"], 0, 2.59, 0.83, 4.6, 0.02, 0.02, 0.004)
    kit.place = "sign"  # вывеска и люстра — отдельный слой: тонкие трубки едут по своей глубине
    neon_word("VOODOO", 0.0, 2.25, 1.475, 0.19, "ff3f62", 22, 4.2, lights_=3.4)
    kit.place = "room"
    curtain("Drape L", L["velvet drape"], -1.30, -0.62, 2.35, 0.0, 3.2, 6, deep=0.06, seed=3)
    curtain("Drape R", L["velvet drape"], 0.66, 1.34, 2.35, 0.0, 3.2, 6, deep=0.06, seed=7)
    L["parquet"] = M("parquet", c="2c170d", key="herringbone_parquet", rep=2.2, grain=1.1, r=(0.2, 0.45), coat=0.4)
    box(L["parquet"], 0, 2, -0.02, 7, 7, 0.04, 0)
    flush()
    kit.place = "sign"
    c = model("Chandelier_03", (0.62, 2.9, 1.72), 0.3, 1.0)
    lo, hi = bounds(c)
    k = 0.52 / max(hi.x - lo.x, 0.01)
    c.scale = (k,) * 3
    lo, hi = bounds(c)
    c.location = (-0.60 + c.location.x - (lo.x + hi.x) / 2, 1.95 + c.location.y - (lo.y + hi.y) / 2, 1.42 + c.location.z - lo.z)
    for i in range(6):
        a = 2 * pi * i / 6
        point("Candle", (-0.60 + 0.19 * cos(a), 1.95 + 0.19 * sin(a), 1.55), "ffc070", 1.6, 0.02, "bar")
        bead(glowing("candle glow", "ffd08a", 30, 12), -0.60 + 0.19 * cos(a), 1.95 + 0.19 * sin(a), 1.56, 0.008)
    for o in flush():
        o.lightgroup = lg("bar")
    kit.place = "room"
    # ---- диван: бархат, стяжка, латунный кант
    kit.place = "chair"
    kit.group = "Booth"
    w, h0, h1 = 2.3, 0.52, 1.11

    def surf(u, v):
        k = 2 * u - 1
        x = k * w / 2
        y = 1.04 - 0.24 * abs(k) ** 2.6 + 0.09 * v
        z = h0 + (h1 - h0) * v
        n = Vector((0.55 * k * abs(k) ** 1.2, -1, 0.10)).normalized()
        return Vector((x, y, z)), n

    tufted("Booth back", L["velvet wine"], w, h1 - h0, 13, 5, surf, puff=0.034, nu=520, nv=150, seed=6, button=L["velvet wine"], br=0.010)
    rail = [surf(i / 40, 1)[0] + Vector((0, 0.03, 0.018)) for i in range(41)]
    pipe(L["velvet wine"], rail, 0.040, 16)
    pipe(L["brass polished"], [p + Vector((0, 0.0, 0.052)) for p in rail], 0.010, 12)
    box(L["velvet wine"], 0, 0.66, 0.47, 2.4, 0.62, 0.14, 0.05)
    flush()
    # ---- стол
    kit.place = "desk"
    marble_table(-0.74, -0.46, 0.74, 0.64, TT)
    paper_stack(0.020, 0.050, TT + 0.0004, -0.05, 1, 0.42, 0.30, image=A / "P/voodoo_plan.png", name="Plan")
    for x, y, a in ((-0.176, 0.186, 0.4), (0.214, -0.082, 0.1)):  # латунные грузики по углам плана
        kit.group = "Weights"
        lathe(L["brass"], x, y, TT + 0.001, [(0, 0), (0, 0.016), (0.002, 0.0175), (0.012, 0.0175), (0.014, 0.015), (0.015, 0.006), (0.020, 0.005), (0.027, 0.008), (0.030, 0.005), (0.031, 0)], 40)
    flush()
    kit.place = "stuff"
    pleated_lamp(-0.350, 0.370, TT, 1.0)
    tumbler(-0.292, 0.060, TT, "whisky", 0.42, ice=2, seed=4)
    kit.group = "Coaster"
    lathe(L["cognac hide"], -0.292, 0.060, TT - 0.0002, [(0, 0), (0, 0.050), (0.0025, 0.050), (0.0025, 0)], 40)
    ashtray(0.310, 0.060, TT, 0.058)
    champagne_bucket(0.385, 0.375, TT, 0.080, 0.155)
    bottle(0.390, 0.390, TT + 0.055, "champagne", "efe3c8", sc=0.90)
    L["ring sw"] = L["brass polished"]
    kit.group = "Swatches"  # веер образцов бархата и кожи на кольце
    for i, m in enumerate(("velvet wine", "velvet green", "cognac hide", "oxblood", "green hide", "felt")):
        a = -0.75 + i * 0.27
        c_ = (0.170, -0.235)
        box(L[m], c_[0] + 0.062 * cos(a), c_[1] + 0.062 * sin(a), TT + 0.0022 + 0.0018 * i, 0.105, 0.050, 0.0022, 0.0009, a)
    pipe(L["brass polished"], [(0.167 + 0.012 * cos(t), -0.235 + 0.012 * sin(t), TT + 0.008 + 0.004 * sin(t)) for t in [2 * pi * i / 24 for i in range(24)]], 0.0013, 8, True)
    phone(-0.175, -0.215, TT, 0.35)
    flush()
    proxy_misha()
    # ---- свет
    area("Key", (-1.4, -1.0, 2.1), (0, 0.4, 0.95), "ffd3a0", 62, 0.5, 1.2, "key", spread=100)
    area("Pink rim", (1.7, 1.7, 1.9), (0, 0.6, 1.0), "ff4a78", 80, 0.6, 1.4, "rim", spread=100)
    area("Violet", (-1.9, 2.0, 1.8), (0, 0.6, 0.9), "7a5aff", 34, 0.6, 1.4, "rim", spread=100)
    area("Table", (0.1, 0.0, 2.4), (0, 0.1, 0.8), "ffe0b8", 30, 0.5, 0.3, "key", spread=70)
    area("Strip", (0.75, -0.9, 1.9), (0, 0.1, 0.8), "fff0dc", 5, 0.05, 1.1, "key")
    spot("Drape light L", (-1.1, 1.0, 2.9), (-1.3, 2.5, 1.3), "ff9a62", 60, 50, 0.9, 0.1, "bar")
    spot("Drape light R", (1.1, 1.0, 2.9), (1.35, 2.5, 1.3), "ff7a72", 60, 50, 0.9, 0.1, "bar")


def lib2_all():
    L = lib()
    lib2()
    L["nero"] = marble("nero", "0b0a0d", "cda45e", 2.2, 0.06, 2.2, 0.030)
    return L


def proxy_misha():
    kit.place = "actor"
    kit.group = "Actor"
    sh = M("proxy shirt", c="e8e0d2", rough=0.85)
    sk = M("proxy skin", c="c98a62", rough=0.6)
    lathe(sh, 0, 0.68, 0.62, [(0, 0.17), (0.2, 0.21), (0.36, 0.225), (0.43, 0.20), (0.47, 0.13), (0.49, 0.06), (0.49, 0)], 32, 1.12, 0.62)
    lathe(sk, 0, 0.66, 1.09, [(0, 0.05), (0.03, 0.062), (0.06, 0.080), (0.14, 0.097), (0.21, 0.092), (0.25, 0.06), (0.262, 0)], 24, 0.88, 1.0)
    for q in (-1, 1):
        pipe(sh, [(q * 0.22, 0.66, 1.02), (q * 0.30, 0.52, 0.90), (q * 0.22, 0.38, 0.860), (q * 0.09, 0.31, 0.846)], [0.066, 0.056, 0.048, 0.036], 14)
        pipe(sk, [(q * 0.10, 0.31, 0.842), (q * 0.05, 0.25, 0.832), (q * 0.02, 0.20, 0.812)], [0.028, 0.028, 0.012], 12)
    for o in flush():
        o.visible_camera = False


def neon():
    """Вход: кирпич, латунь, стёганые двери, канат, мокрый камень."""
    stage("0c1022", 0.35)
    L = lib2_all()
    a = lambda n, **k: L.__setitem__(n, M(n, **k))
    a("brick", c="241a1e", key="worn_brick_wall", rep=1.7, grain=0.9, r=(0.35, 0.7), bump=1.6, keep=0.10)
    a("wet stone", c="14151a", key="granite_tile_02", rep=2.6, grain=0.8, r=(0.04, 0.32), bump=0.35, coat=0.7, coatr=0.02)
    a("carpet", c="5a0a16", key="dirty_carpet", rep=0.7, grain=0.7, r=(0.85, 1), bump=1.2, sheen=0.5)
    kit.place = "room"
    kit.group = "Wall"
    box(L["brick"], 0, 0.15, 2.4, 6, 0.30, 5.4, 0)
    # Портал из чёрного мрамора с латунью.
    for q in (-1, 1):
        box(L["nero"], q * 0.86, -0.06, 1.22, 0.24, 0.16, 2.44, 0.006)
        for k in (-0.085, 0.085):
            box(L["brass polished"], q * 0.86 + k, -0.1425, 1.22, 0.012, 0.008, 2.40, 0.002)
        lathe(L["brass"], q * 0.86, -0.10, 1.60, [(0, 0.02), (0.02, 0.05), (0.05, 0.055), (0.07, 0.03)], 32)
        sh = lampglass("sconce", "ffe2b0", "ffb45a", 5.0, 0.3)
        lathe(sh, q * 0.86, -0.19, 1.62, [(0, 0.030), (0.05, 0.045), (0.16, 0.058), (0.165, 0.056), (0.05, 0.042), (0.004, 0.028)], 40, flute=(18, 0.05))
        point("Sconce", (q * 0.86, -0.19, 1.72), "ffb060", 9, 0.04, "lamp")
    box(L["nero"], 0, -0.06, 2.54, 1.96, 0.18, 0.20, 0.006)
    box(L["brass polished"], 0, -0.153, 2.455, 1.96, 0.008, 0.012, 0.002)
    box(L["brass polished"], 0, -0.153, 2.625, 1.96, 0.008, 0.012, 0.002)
    for o in flush():
        if "sconce" in o.name:
            o.lightgroup = lg("lamp")
    # Двери: кожа со стяжкой, гвозди, длинные ручки.
    kit.group = "Doors"
    for q in (-1, 1):
        cx = q * 0.37
        box(L["ebony"], cx, 0.0, 1.2, 0.735, 0.06, 2.40, 0.004)

        def surf(u, v, cx=cx):
            return Vector((cx + (u - 0.5) * 0.60, -0.034, 0.16 + 2.10 * v)), Vector((0, -1, 0))

        tufted(f"Door {q}", L["oxblood"], 0.60, 2.10, 4, 25, surf, puff=0.022, pin=0.014, nu=150, nv=420, seed=9 + q, button=L["brass polished"], br=0.0075)
        rim = [(cx + sx * 0.315, -0.036, z) for sx, z in ((-1, 0.145), (1, 0.145), (1, 2.275), (-1, 2.275), (-1, 0.145))]
        nailheads(L["brass polished"], [(p, (0, -1, 0)) for p in rim], 0.026, 0.0062)
        hx = q * 0.075
        pipe(L["brass polished"], [(hx, -0.115, 0.86), (hx, -0.115, 1.48)], 0.0135, 20)
        for z in (0.90, 1.44):
            pipe(L["brass"], [(hx, -0.03, z), (hx, -0.115, z)], 0.009, 14)
        for z in (0.853, 1.487):
            bead(L["brass polished"], hx, -0.115, z, 0.021, 24)
    # Пол, дорожка, стойки с канатом.
    kit.group = "Floor"
    box(L["wet stone"], 0, -2.2, -0.05, 7, 4.8, 0.10, 0)
    box(L["nero"], 0, -0.28, 0.035, 2.1, 0.42, 0.07, 0.006)
    kit.group = "Carpet"
    box(L["carpet"], 0, -1.95, 0.004, 0.98, 2.95, 0.012, 0.003)
    for q in (-1, 1):
        for y in (-0.70, -1.75):
            x = q * 0.66
            kit.group = "Post"
            lathe(L["brass polished"], x, y, 0, [(0, 0), (0, 0.135), (0.008, 0.140), (0.018, 0.132), (0.032, 0.060), (0.045, 0.026), (0.060, 0.022), (0.86, 0.022), (0.875, 0.034), (0.90, 0.034), (0.915, 0.022), (0.935, 0.030), (0.965, 0.034), (0.995, 0.024), (1.005, 0.0)], 56)
        pts = [(q * 0.66, -0.70 - 1.05 * i / 40, 0.885 - 0.26 * sin(pi * i / 40) ** 1.0) for i in range(41)]
        kit.group = "Velvet rope"
        pipe(L["velvet wine"], pts[1:-1], 0.021, 18)
        for i in (1, 39):
            p = pts[i]
            bead(L["brass polished"], *p, 0.025, 20)
    flush()
    bh = model("bull_head", (0, -0.10, 2.62), 0, 1.0)
    lo, hi = bounds(bh)
    k = 0.42 / (hi.x - lo.x)
    bh.scale = (k,) * 3
    lo, hi = bounds(bh)
    bh.location = (bh.location.x - (lo.x + hi.x) / 2, bh.location.y - hi.y + 0.03, bh.location.z - lo.z + 2.66)
    neon_word("VOODOO", 0.0, -0.10, 3.10, 0.36, "ff3358", 30, 5.0, lights_=16)
    kit.group = "Cables"
    for q in (-1, 1):
        pipe(L["rubber"], [(q * 1.02, 0.0, 3.2), (q * 1.12, -0.02, 3.0), (q * 1.10, -0.02, 2.75), (q * 1.02, -0.02, 2.62)], 0.010, 10)
    box(L["cast iron"], 1.10, -0.03, 2.72, 0.16, 0.08, 0.12, 0.006)
    flush()
    area("Moon", (-2.8, -3.2, 4.2), (0, 0, 1.6), "7f9dff", 210, 1.4, 1.4, "fill", spread=120)
    area("Street", (2.6, -4.0, 1.4), (0, 0, 1.2), "ffb070", 120, 0.6, 1.4, "fill", spread=120)


def italy():
    """Кожаный диван приехал в голый бетон: плёнка, ящик, бирка."""
    stage("10141f", 0.35)
    L = lib2_all()
    a = lambda n, **k: L.__setitem__(n, M(n, **k))
    a("raw wall", c="6c6862", key="concrete_wall_008", rep=2.2, grain=1.0, r=(0.7, 0.95), bump=1.2)
    a("raw floor", c="57534d", key="concrete_floor_02", rep=2.4, grain=1.0, r=(0.35, 0.8), bump=1.0)
    a("crate", c="b0834e", key="wood_table_001", rep=0.9, grain=0.6, r=(0.6, 0.85), bump=1.0)
    kit.place = "room"
    kit.group = "Shell"
    box(L["raw wall"], 0, 2.1, 1.6, 7, 0.2, 3.4, 0)
    box(L["raw floor"], 0, 0, -0.05, 7, 6, 0.10, 0)
    for x in (-1.5, 1.7):
        kit.group = "Rebar"
        for k in range(3):
            pipe(L["cast iron"], [(x + 0.08 * k, 1.98, 0), (x + 0.08 * k, 1.97, 3.2)], 0.008, 8)
    flush()
    model_("flood_lights", (-1.25, 1.2, 0), 0, 1.0, rot=2.5)
    model_("cement_bag", (1.35, 1.25, 0), 0, 1.0, rot=0.6)
    kit.place = "desk"
    kit.group = "Crate"
    for i in range(5):
        box(L["crate"], 0.0, 0.92, 0.12 + 0.175 * i, 2.1, 0.022, 0.155, 0.003)
    for x in (-0.98, 0, 0.98):
        box(L["crate"], x, 0.90, 0.48, 0.09, 0.024, 0.92, 0.003)
    flush()
    for t_, x, z, h in (("MILANO — MOSCA", -0.49, 0.83, 0.075), ("FRAGILE", 0.36, 0.82, 0.105)):
        text(t_, L["ink"], (x, 0.9086, z), h, (pi / 2, 0, 0), "PT_Sans-Web-Bold.ttf", ext=0.0002, space=1.08, width=0.86)
    so = model("sofa_02", (0, 0.30, 0), 0, 1.0)
    lo, hi = bounds(so)
    print("SOFA", lo, hi)
    rest(so, 0)
    kit.place = "stuff"
    bpy.context.view_layer.update()
    dg = bpy.context.evaluated_depsgraph_get()

    def hit(x, z):
        ok, loc, no, *_ = kit.s.ray_cast(dg, Vector((x, -1.5, z)), Vector((0, 1, 0)), distance=2.35)
        return (loc, no) if ok and loc.y < 0.85 else (None, None)

    # Бирка с триколором висит на пуговице спинки.
    kit.group = "Tag"
    p0, no = hit(-0.02, 0.585)
    fw = (Vector((0, -1, 0)) + 0.35 * no).normalized()
    up = (Vector((0, 0, 1)) - fw * fw.z).normalized()
    rt = up.cross(fw) * -1
    o = p0 + fw * 0.046
    F = lambda a_, b_, c_=0.0: tuple(o + rt * -a_ + up * b_ + fw * c_)

    def slab(m, x0, x1, z0, z1, c0, c1, r=0.0):
        poly(L[m], [F(px, pz, c_) for c_ in (c0, c1) for px, pz in ((x0, z0), (x1, z0), (x1, z1), (x0, z1))], [(3, 2, 1, 0), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)], r)

    slab("paper", -0.105, 0.105, -0.075, 0.062, -0.0012, 0.0012, 0.0004)
    a("it green", c="1c6b3a", rough=0.7), a("it red", c="a3202a", rough=0.7)
    for m, x0, x1 in (("it green", -0.105, -0.035), ("it red", 0.035, 0.105)):
        slab(m, x0, x1, -0.075, -0.052, 0.0012, 0.0015)
    pipe(L["cork"], [F(0, 0.056, 0.002), F(-0.010, 0.085, 0.004), F(-0.004, 0.115, 0.0), F(0.0, 0.135, -0.010)], 0.0016, 8)
    pipe(L["cork"], [F(0, 0.056, 0.002), F(0.012, 0.085, 0.002), F(0.006, 0.115, 0.0), F(0.0, 0.135, -0.010)], 0.0016, 8)
    flush()
    q_ = Matrix((rt * -1, up, fw)).transposed().to_euler()
    for t_, z, h in (("MADE IN", 0.026, 0.026), ("ITALY", -0.014, 0.046)):
        text(t_, L["ink"], F(0, z, 0.0014), h, tuple(q_), "PT_Serif-Web-Bold.ttf", ext=0.0001, space=1.08, width=0.18)
    # Защитная плёнка ещё не снята с правой части.
    film = M("film", c="f4f8fa", rough=0.05, alpha=0.05, spec=1.0, coat=1.0, coatr=0.02, fine=0.03)
    nu, nv = 70, 90
    grid = []
    for j in range(nv + 1):
        z = 0.80 - 0.70 * j / nv
        row = []
        for i in range(nu + 1):
            x = 0.24 + 0.72 * i / nu
            l, n_ = hit(x, z)
            row.append(None if l is None else l.y)
        grid.append(row)
    top_y = [next((grid[j][i] for j in range(nv + 1) if grid[j][i] is not None), 0.5) for i in range(nu + 1)]
    v = []
    for j in range(nv + 1):
        z = 0.80 - 0.70 * j / nv
        for i in range(nu + 1):
            y = grid[j][i]
            if y is None:
                y, zz = top_y[i] + 0.10, 0.725
            else:
                zz = z
            x = 0.24 + 0.72 * i / nu
            w = 0.006 * sin(31 * x + 9 * z) + 0.005 * sin(17 * z - 23 * x + 1) + 0.003 * sin(71 * x + 40 * z)
            v.append((x + 0.4 * w, y - 0.014 - abs(w) * 1.6, zz + 0.012 + 0.5 * w))
    arr = np.array(v).reshape(nv + 1, nu + 1, 3)
    for _ in range(3):  # плёнка натягивается между выступами
        arr[1:-1, :, 1] = np.minimum(arr[1:-1, :, 1], (arr[:-2, :, 1] + arr[2:, :, 1]) / 2)
    n = nu + 1
    mesh("Film", film, [tuple(q) for q in arr.reshape(-1, 3)], [(j * n + i, j * n + i + 1, j * n + n + i + 1, j * n + n + i) for j in range(nv) for i in range(nu)], None, True)
    area("Work light", (-1.6, -1.4, 2.2), (0.1, 0.3, 0.5), "ffe6c4", 95, 0.35, 0.35, "key", spread=100)
    area("Cool", (2.2, -0.6, 1.8), (0, 0.3, 0.5), "8fb0ff", 50, 0.8, 1.4, "fill", spread=110)
    area("Back", (0.6, 1.8, 2.4), (0, 0.3, 0.6), "ffbe80", 36, 1.0, 0.3, "rim", spread=110)


def board():
    """Стол японца: васи, красная печать, обугленный кедр, камень, латунь, ткани."""
    stage("151216", 0.35)
    L = lib2_all()
    a = lambda n, **k: L.__setitem__(n, M(n, **k))
    a("hinoki", c="a27545", key="oak_veneer_01", rep=0.8, grain=0.9, r=(0.45, 0.65), bump=0.5)
    a("yakisugi", c="17130f", key="wood_table_001", rep=0.35, grain=0.8, r=(0.35, 0.75), bump=2.2)
    a("washi", c="ece4d2", key="rough_linen", rep=0.07, grain=0.30, r=(0.8, 0.95), bump=0.35, spec=0.12)
    a("vermilion", c="b3231b", rough=0.55, fine=0.001)
    a("bone", c="d9ceb4", rough=0.35, fine=0.002, coat=0.3)
    a("travertine", c="c9b492", key="marble_01", rep=0.5, grain=1.0, r=(0.35, 0.6), bump=0.6)
    a("jacquard", c="6b5326", key="quatrefoil_jacquard_fabric", rep=0.10, grain=1.0, r=(0.5, 0.8), bump=1.0, sheen=0.4)
    a("silk ink", c="1c2740", key="floral_jacquard", rep=0.14, grain=1.0, r=(0.4, 0.7), bump=1.0, sheen=0.5)
    a("ink stone", c="17181a", rough=0.35, fine=0.0014)
    kit.place = "desk"
    kit.group = "Table"
    box(L["hinoki"], 0, 0, -0.02, 1.6, 1.8, 0.04, 0)
    flush()
    # Лист с эскизом клуба кистью.
    paper_stack(0.012, 0.030, 0.0004, 0.04, 1, 0.300, 0.420, m="washi", image=A / "P/japan.png", name="Washi")
    r = random.Random(2)
    kit.group = "Samples"
    items = [  # материал, x, y, ширина, глубина, толщина, поворот
        ("yakisugi", -0.232, 0.205, 0.100, 0.150, 0.014, 0.10), ("nero", -0.222, 0.055, 0.095, 0.100, 0.012, -0.08),
        ("brass", -0.200, -0.052, 0.072, 0.072, 0.004, 0.22), ("copper", -0.232, -0.112, 0.078, 0.078, 0.005, -0.25),
        ("travertine", 0.228, 0.215, 0.100, 0.085, 0.014, -0.06), ("rosewood", 0.236, 0.108, 0.095, 0.105, 0.010, 0.09),
        ("walnut", 0.222, 0.010, 0.085, 0.090, 0.010, -0.12),
    ]
    for m, x, y, w, d, h, t in items:
        box(L[m], x, y, h / 2, w, d, h, 0.0012, t)
    for i, m in enumerate(("velvet wine", "jacquard", "silk ink", "velvet green", "cognac hide", "burgundy hide")):
        t = 0.55 - i * 0.20
        box(L[m], 0.185 + 0.040 * cos(t + 2.6) + 0.012 * i, -0.215 - 0.013 * i, 0.0022 + 0.0024 * i, 0.125, 0.062, 0.0024, 0.0010, t)
    # Кисть, тушечница, оригами-журавль.
    kit.group = "Brush"
    pipe(L["ebony"], [(-0.215, -0.205, 0.012), (-0.040, -0.232, 0.012)], 0.0048, 16)
    pipe(L["bone"], [(-0.040, -0.232, 0.012), (-0.014, -0.236, 0.012)], 0.0060, 16)
    pipe(L["ink"], [(-0.014, -0.236, 0.012), (0.002, -0.2385, 0.0115), (0.028, -0.2425, 0.007)], [0.0058, 0.0062, 0.0004], 16)
    kit.group = "Inkstone"
    box(L["ink stone"], -0.195, -0.300, 0.010, 0.078, 0.110, 0.020, 0.004, 0.2)
    flush()
    crane(0.040, -0.335, 0.0, 0.050, -0.5)
    # Печать: мрамор с красной подушечкой, ставится сверху.
    kit.place = "hero"
    kit.group = "Hanko"
    x, y = HANKO
    box(L["bone"], x, y, 0.0375, 0.030, 0.030, 0.075, 0.003, 0.04)
    lathe(L["brass"], x, y, 0.075, [(0, 0.013), (0.004, 0.0145), (0.008, 0.012), (0.012, 0.014), (0.022, 0.011), (0.028, 0.0)], 32)
    box(L["vermilion"], x, y, 0.0016, 0.0285, 0.0285, 0.0030, 0.0008, 0.04)
    flush()
    area("Window", (-1.0, 0.9, 1.1), (0, 0, 0), "cfdcff", 24, 0.8, 0.8, "key", spread=100)
    area("Lamp", (0.7, -0.5, 0.9), (0, 0, 0), "ffcf96", 13, 0.12, 0.12, "lamp", spread=110)
    area("Rake", (0.9, 0.9, 0.22), (0, 0, 0), "ffd9b0", 7, 0.3, 0.10, "lamp", spread=100)


HANKO = (0.096, -0.098)


def crane(x, y, z, k, a):
    """Бумажный журавль из граней."""
    L = LIB
    kit.group = "Crane"
    p = dict(c=(0, 0, 0.42), t=(0, 0, 0.62), l=(-1.05, 0.05, 0.86), r=(1.05, 0.05, 0.86), n=(0, -0.95, 0.98), h=(0, -1.32, 0.74), q=(0, 1.15, 1.05), bl=(-0.26, 0.02, 0.20), br=(0.26, 0.02, 0.20), f=(0, -0.42, 0.24), b=(0, 0.42, 0.24), bot=(0, 0, 0.0))
    v = []
    f = []
    ca, sa = cos(a), sin(a)

    def tri(*n_):
        i = len(v)
        for q in n_:
            px, py, pz = p[q]
            v.append((x + k * (px * ca - py * sa), y + k * (px * sa + py * ca), z + k * pz))
        f.append((i, i + 1, i + 2))

    for s_ in ("l", "r"):
        o = "b" + s_
        for t in ((s_, "f", "t"), (s_, "t", "b"), (s_, o, "f"), (s_, "b", o), (o, "bot", "f"), (o, "b", "bot"), ("n", "f", o), ("q", o, "b"), ("n", "h", "f")):
            tri(*t)
    tri("n", "t", "f")
    tri("q", "b", "t")
    m = L.get("crane") or L.setdefault("crane", M("crane", c="b3231b", key="rough_linen", rep=0.05, grain=0.2, r=(0.6, 0.8), bump=0.2))
    mesh("Crane", m, v, f)


def safe():
    """Сейф открыт и пуст: сталь, фетр, обрывок бандероли, одна монета."""
    stage("0d1018", 0.25)
    L = lib2_all()
    a = lambda n, **k: L.__setitem__(n, M(n, **k))
    a("safe paint", c="1f3a36", rough=0.38, fine=0.0010, coat=0.35, coatr=0.18, smudge=0.12)
    a("felt red", c="2b080d", key="velour_velvet", rep=0.12, grain=0.5, r=(0.85, 1), bump=0.35, sheen=0.25, spec=0.08)
    a("wall paper", c="3a2420", key="quatrefoil_jacquard_fabric", rep=0.42, grain=0.55, r=(0.5, 0.8), bump=0.6)
    kit.place = "room"
    kit.group = "Wall"
    W_, H_, D_ = 0.56, 0.62, 0.46  # проём
    for x, z, w, h in ((-1.28, 0, 2.0, 3), (1.28, 0, 2.0, 3), (0, 0.31 + 0.75, 0.56, 1.5), (0, -0.31 - 0.75, 0.56, 1.5)):
        box(L["wall paper"], x, 0.05, z, w, 0.10, h, 0)
    kit.group = "Frame"
    pr = [(0.105, 0), (0.105, 0.016), (0.095, 0.022), (0.030, 0.022), (0.018, 0.012), (0.010, 0.012), (0.0, 0.004), (0, -0.05)]
    frame_y(L["safe paint"], -W_ / 2, -H_ / 2, W_ / 2, H_ / 2, 0, pr)
    for sx in (-1, 1):
        for z in [-0.36 + 0.12 * i for i in range(7)]:
            lathe(L["steel"], 0, 0, 0, [], 1) if False else bead(L["steel"], sx * (W_ / 2 + 0.062), -0.022, z, 0.0095, 18)
    for sz in (-1, 1):
        for x in [-0.24 + 0.12 * i for i in range(5)]:
            bead(L["steel"], x, -0.022, sz * (H_ / 2 + 0.062), 0.0095, 18)
    # Нутро: стальные стенки, полка, фетр с вмятинами от пачек.
    kit.group = "Inside"
    box(L["gunmetal"], 0, D_ + 0.01, 0, W_, 0.02, H_, 0)
    for q in (-1, 1):
        box(L["gunmetal"], q * (W_ / 2 + 0.01), D_ / 2, 0, 0.02, D_ + 0.02, H_, 0)
    box(L["gunmetal"], 0, D_ / 2, H_ / 2 + 0.01, W_, D_, 0.02, 0)
    box(L["gunmetal"], 0, D_ / 2, -H_ / 2 - 0.01, W_, D_, 0.02, 0)
    box(L["steel"], 0, D_ / 2 + 0.03, 0.055, W_, D_ - 0.06, 0.010, 0.002)

    def dents(u, v):
        x, y = (u - 0.5) * (W_ - 0.01), 0.012 + v * (D_ - 0.02)
        d = 0
        for i in range(3):
            for j in range(4):
                cx, cy = -0.168 + 0.168 * i, 0.075 + 0.088 * j
                ex, ey = abs(x - cx) / 0.074, abs(y - cy) / 0.030
                d += 1 / (1 + exp((max(ex, ey) - 1) * 22))
        return (x, y, 0.0085 - 0.0055 * min(1, d) + 0.0004 * sin(190 * x) * sin(170 * y))

    for zz, n in ((-H_ / 2, "Felt low"), (0.060, "Felt shelf")):
        o = sheet(n, L["felt red"], dents, 170, 140, W_, D_)
        o.location.z = zz
    # Обрывки бандеролей, одна забытая купюра, монета.
    kit.group = "Scraps"
    for x, y, t, b in ((-0.10, 0.10, 0.5, 0.030), (0.07, 0.17, -0.7, 0.026), (0.15, 0.085, 1.9, 0.022)):
        pts = 26

        def fn(u, v, x=x, y=y, t=t, b=b):
            s_ = (u - 0.5) * 0.15
            c = b * (1 - (2 * u - 1) ** 2) * 0.9
            px, py = s_, (v - 0.5) * 0.028 + 0.008 * sin(3 * u + t)
            return (x + px * cos(t) - py * sin(t), y + px * sin(t) + py * cos(t), -H_ / 2 + 0.010 + c + 0.003 * sin(9 * u + t))

        sheet("Strap", L["strap"], fn, 26, 3, 0.15, 0.028)
    lathe(L["brass polished"], 0.03, 0.075, -H_ / 2 + 0.0085, [(0, 0), (0, 0.0125), (0.0009, 0.0132), (0.0019, 0.0125), (0.0017, 0.0112), (0.0017, 0)], 48)
    flush()
    # Дверь распахнута вправо: ригели, штурвал, лимб.
    kit.place = "desk"
    ang = radians(112)
    hx, hy = W_ / 2 + 0.035, -0.012
    ca, sa = cos(ang), sin(ang)

    def T(px, py, pz):  # px — от петли влево в закрытом виде
        x, y = -px, py
        return (hx + x * ca + y * sa, hy - (-x * sa + y * ca) * 1.0, pz)

    def slab(m, x0, x1, y0, y1, z0, z1, r=0.003):
        v = [T(px, py, pz) for pz in (z0, z1) for px, py in ((x0, y0), (x1, y0), (x1, y1), (x0, y1))]
        poly(m, v, [(3, 2, 1, 0), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)], r)

    kit.group = "Door"
    slab(L["safe paint"], 0.0, 0.63, 0.0, 0.055, -0.345, 0.345, 0.006)
    slab(L["steel"], 0.035, 0.595, -0.045, 0.0, -0.305, 0.305, 0.004)
    slab(L["gunmetal"], 0.075, 0.555, -0.052, -0.045, -0.265, 0.265, 0.003)
    for z in (-0.20, 0, 0.20):
        pipe(L["chrome"], [T(0.555, -0.022, z), T(0.640, -0.022, z)], 0.0175, 24)
        pipe(L["brass"], [T(0.592, -0.022, z), T(0.600, -0.022, z)], 0.023, 24)
    for z in (-0.12, 0.12):
        slab(L["brass"], 0.11, 0.52, -0.060, -0.052, z - 0.012, z + 0.012, 0.002)
    lo = [T(0.315 + 0.075 * cos(i * pi / 24), -0.075, 0.075 * sin(i * pi / 24)) for i in range(48)]
    pipe(L["brass polished"], lo, 0.0080, 14, True)
    for k in range(3):
        t = k * 2 * pi / 3 + 0.4
        pipe(L["brass polished"], [T(0.315, -0.066, 0), T(0.315 + 0.075 * cos(t), -0.075, 0.075 * sin(t))], 0.0055, 12)
    pipe(L["steel"], [T(0.315, -0.045, 0), T(0.315, -0.084, 0)], 0.017, 28)
    for z in (-0.24, 0.24):
        pipe(L["steel"], [(hx + 0.004, hy - 0.006, z - 0.045), (hx + 0.004, hy - 0.006, z + 0.045)], 0.016, 24)
    flush()
    area("Key", (-0.9, -1.5, 0.9), (0, 0.2, -0.1), "ffe0b4", 26, 0.3, 0.3, "key", spread=90)
    area("Cool", (1.3, -1.2, 0.3), (0, 0, 0), "86a6ff", 16, 0.4, 1.0, "fill", spread=100)
    area("Inner", (0, 0.10, H_ / 2 - 0.01), (0, 0.25, -0.3), "ffe9c4", 9, 0.40, 0.04, "inner", spread=160)
    area("Inner low", (0, 0.06, 0.045), (0, 0.25, -0.3), "ffe9c4", 5, 0.40, 0.03, "inner", spread=160)
    area("Strip", (-0.4, -1.4, 0.1), (0, 0, 0), "ffffff", 3, 0.04, 1.2, "key")


def stack():
    """Мрамор, план клуба, тридцать пачек слева, пустое место справа, телефон между ними."""
    stage("120c16", 0.25)
    L = lib2_all()
    kit.place = "desk"
    L["nero"] = marble("nero fine", "0b0a0d", "cda45e", 6.0, 0.06, 2.0, 0.026)
    marble_table(-0.70, -0.62, 0.70, 0.66, 0.0)
    paper_stack(0.0, 0.03, 0.0004, 0.0, 1, 0.76, 0.54, image=A / "P/voodoo_plan.png", name="Plan")
    flush()
    pack_protos()
    r = random.Random(12)

    def pile(cx, cy, where, seed):
        r = random.Random(seed)
        n = 0
        for k in range(10):
            for i in range(1):
                for j in range(3):
                    x = cx + r.uniform(-0.0045, 0.0045)
                    y = cy + (j - 1) * 0.0695 + r.uniform(-0.002, 0.002)
                    pack(x, y, 0.0012 + 0.0137 * k, r.uniform(-0.05, 0.05) + (pi if r.random() < 0.3 else 0), seed=n + seed, where=where)
                    n += 1

    pile(-0.098, 0.085, "stuff", 1)
    pile(0.098, 0.085, "file", 7)
    kit.place = "stuff"
    phone(0.006, -0.118, 0.0010, -0.06, A / "P/tel_call.png", 1.6)
    ashtray(-0.205, -0.085, 0.0, 0.050)
    flush()
    kit.place = "room"  # лампа и бокал далеко за пачками: своя глубина, иначе край купюр рвётся
    pleated_lamp(-0.235, 0.46, 0.0, 1.1)
    tumbler(0.205, 0.335, 0.0, "whisky", 0.40, ice=2, seed=2)
    flush()
    kit.place = "stuff"
    area("Key", (-0.9, 0.7, 1.4), (0, 0, 0), "ffd3a0", 17, 0.4, 0.4, "key", spread=100)
    area("Pink", (1.2, 0.6, 0.8), (0, 0, 0), "ff4a78", 15, 0.3, 0.8, "rim", spread=100)
    area("Front", (0.2, -1.4, 1.2), (0, 0, 0), "cdd8ff", 9, 0.6, 0.3, "fill", spread=100)
    area("Strip", (1.15, 0.75, 0.55), (0, 0, 0), "fff0dc", 5, 0.5, 0.05, "key")


CAMS = {
    # имя: глаз, цель, угол, диафрагма, точка фокуса, слои
    "wide": ((0.05, -1.75, 1.78), (0.0, 0.5, 1.02), 37, 3.4, (0, 0.35, 0.95), ["room", "sign", "chair", "desk", "stuff"]),
    "neon": ((0.12, -5.4, 1.10), (0.0, 0.0, 1.64), 47, 8, (0, 0, 2), ["room"]),
    "italy": ((0.36, -1.85, 1.10), (0.06, 0.35, 0.53), 42, 5.6, (0, -0.1, 0.5), ["room", "desk", "stuff"]),
    "board": ((0.03, -0.64, 0.98), (0.0, -0.045, 0.0), 40, 11, (0, 0, 0), ["desk", "hero"]),
    "safe": ((-0.26, -1.66, 0.17), (0.125, 0.10, -0.030), 42, 8, (0, 0.05, -0.1), ["room", "desk"]),
    "stack": ((0.03, -0.76, 0.56), (0.0, 0.045, 0.030), 42, 9, (0, 0, 0.05), ["room", "desk", "stuff", "file"]),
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
        name = ([k[3:] for k in a if k.startswith("as=")] or [what if what != "wide" else "club-wide"])[0]
        bake(name, {k: [k] for k in parts}, w, spp)
    else:
        for k in a[4:]:
            layer(k[1:]).hide_render = True
        preview(OUT / f"club-{what}.png", w, spp)

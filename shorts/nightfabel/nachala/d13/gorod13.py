"""Ночная мокрая улица. Ось +y — назад от машины, земля z=0. Всё, что проезжает мимо, висит на пустышке «doroga».
Машина стоит на месте, а улица едет: поэтому кадры в салоне и в зеркале сходятся."""
from klub13 import *

R_ul = random.Random(12)


def mokriy_asfalt():
    m = M("asfalt", c="1b1d22", key="asphalt_02", rep=2.4, grain=1.0, r=(0.10, 0.55), bump=0.55)
    nt = m.node_tree
    p = nt.nodes["Principled BSDF"]
    N, L = nt.nodes.new, nt.links.new
    co = N("ShaderNodeTexCoord")
    mp = N("ShaderNodeMapping")
    mp.inputs["Scale"].default_value = (0.55, 0.22, 1)
    t = N("ShaderNodeTexNoise")
    t.inputs["Scale"].default_value, t.inputs["Detail"].default_value = 1.0, 5
    L(co.outputs["Object"], mp.inputs[0]), L(mp.outputs[0], t.inputs[0])
    mr = N("ShaderNodeMapRange")
    mr.inputs[1].default_value, mr.inputs[2].default_value = 0.50, 0.60
    L(t.outputs[0], mr.inputs[0])
    # где лужа: зеркально и гладко
    old = p.inputs["Roughness"].links[0].from_socket
    mx = N("ShaderNodeMix")
    L(mr.outputs[0], mx.inputs[0]), L(old, mx.inputs[2])
    mx.inputs[3].default_value = 0.03
    L(mx.outputs[0], p.inputs["Roughness"])
    nm = next(n for n in nt.nodes if n.type == "NORMAL_MAP")
    k = N("ShaderNodeMath")
    k.operation = "MULTIPLY_ADD"
    k.inputs[1].default_value, k.inputs[2].default_value = -0.50, 0.55
    L(mr.outputs[0], k.inputs[0]), L(k.outputs[0], nm.inputs[0])
    return m


def mashina(x, y, cvet, a=0.0, fary=False):
    """Припаркованная машина: кузов, кабина, стёкла, колёса, огни."""
    L = LIB
    m = L.get("kuz" + cvet) or L.setdefault("kuz" + cvet, M("kuz" + cvet, c=cvet, rough=0.35, metal=0.4, coat=1.0, coatr=0.04))
    pr = [(-2.25, 0.42, 0.62), (-2.18, 0.30, 0.74), (-1.5, 0.24, 0.86), (-0.95, 0.24, 0.92), (-0.25, 0.24, 1.42), (0.75, 0.24, 1.44), (1.55, 0.24, 1.02), (2.1, 0.26, 0.98), (2.24, 0.40, 0.70)]
    P = np.array(pr)
    q = np.linspace(-2.25, 2.24, 40)
    lo, hi = np.interp(q, P[:, 0], P[:, 1]), np.interp(q, P[:, 0], P[:, 2])
    v, f, n = [], [], 20
    c, s_ = cos(a), sin(a)
    for i, yy in enumerate(q):
        zc, hz = (lo[i] + hi[i]) / 2, (hi[i] - lo[i]) / 2
        for j in range(n):
            t = 2 * pi * j / n
            e = 0.42
            cx, cz = np.sign(cos(t)) * abs(cos(t)) ** e, np.sign(sin(t)) * abs(sin(t)) ** e
            w = 0.90 * (1 - 0.10 * (abs(yy) / 2.25) ** 4)
            z = zc + hz * cz
            if z > 0.95:
                w *= 1 - 0.42 * (z - 0.95)
            xx = w * cx
            v.append((x + xx * c - yy * s_, y + xx * s_ + yy * c, z))
    for i in range(len(q) - 1):
        for j in range(n):
            f.append((i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j))
    f += [tuple(range(n))[::-1], tuple((len(q) - 1) * n + j for j in range(n))]
    mesh("Kuzov", m, v, f, smooth=True)
    st = L.get("steklo m") or L.setdefault("steklo m", M("steklo m", c="05070a", rough=0.05, coat=1.0))
    for sx in (-1, 1):  # боковые окна
        card("Okno", st, [(x + sx * 0.842, y - 0.62, 0.99), (x + sx * 0.842, y + 1.02, 0.99), (x + sx * 0.755, y + 0.72, 1.32), (x + sx * 0.755, y - 0.20, 1.32)])
        for yy in (-1.38, 1.42):
            kit.group = "Kolesa"
            sheet("Koleso", L.get("rezina") or L.setdefault("rezina", M("rezina", c="0a0a0b", rough=0.7)), lambda u, w_, yy=yy, sx=sx: (x + sx * (0.72 + 0.17 * min(1, w_ * 3)), y + yy + 0.32 * cos(2 * pi * u) * (1 if w_ < 0.34 else (1 - w_) / 0.66), 0.32 + 0.32 * sin(2 * pi * u) * (1 if w_ < 0.34 else (1 - w_) / 0.66)), 24, 3)
        kr = L.get("fonar zad") or L.setdefault("fonar zad", glowing("fonar zad", "ff1a10", 5))
        box(kr, x + sx * 0.66, y + 2.20, 0.80, 0.34, 0.06, 0.12, 0.02)


GORIZONT = ((13, 9, -15), (12, 11, 14), (8, 15, -8), (7, 7, 0.5), (9, 13.5, 7), (6, 20, -1.5), (5, 24, 11))  # дома в конце улицы: ширина, высота, сдвиг вбок


def ulica(dl=150, y0=-45, sem=12, visot=GORIZONT):
    """Проспект: проезжая часть, бордюры, дома с окнами и витринами, фонари, машины у тротуара."""
    r = random.Random(sem)
    L = LIB
    kit.place, kit.group = "ulica", "Ulica"
    L["asfalt"] = mokriy_asfalt()
    a = lambda n, **k: L.setdefault(n, M(n, **k))
    a("trotuar", c="33343a", key="granite_tile_02", rep=1.8, r=(0.12, 0.45), bump=0.5)
    a("bordyur", c="55565c", key="concrete_floor_02", rep=1.0, r=(0.3, 0.6))
    a("razmetka", c="c8ccd4", rough=0.35)
    a("stolb", c="1c2026", rough=0.4, metal=0.6)
    a("rama", c="14161a", rough=0.5)
    sheet("Doroga", L["asfalt"], lambda u, v: (-6.6 + 13.2 * u, y0 + dl * v, 0), 2, 40, 13.2, dl, smooth=False)
    for sx in (-1, 1):
        box(L["bordyur"], sx * 6.7, y0 + dl / 2, 0.07, 0.2, dl, 0.16, 0.01)
        box(L["trotuar"], sx * 9.3, y0 + dl / 2, 0.06, 5.0, dl, 0.16, 0)
    for i in range(int(dl / 6)):
        for x in (-2.1, 2.1):
            box(L["razmetka"], x, y0 + 3 + i * 6, 0.004, 0.13, 2.6, 0.008, 0)
    ok = [a_ for a_ in (L.setdefault("okno t", glowing("okno t", "ffbe72", 4.5)), L.setdefault("okno b", glowing("okno b", "ffe6c0", 2.4)), L.setdefault("okno s", glowing("okno s", "8fb6ff", 1.8)), a("okno temn", c="070b14", rough=0.06, coat=1.0))]
    vit = [L.setdefault(f"vitr{i}", glowing(f"vitr{i}", c, p)) for i, (c, p) in enumerate((("ffb060", 7), ("ffe0b0", 6), ("ff5a78", 5), ("5ac8ff", 5), ("a070ff", 4)))]
    kam = [a(f"dom{i}", c=c, key=k, rep=2.2, r=(0.5, 0.8)) for i, (c, k) in enumerate((("4a4038", "patterned_clay_plaster"), ("38414c", "concrete_wall_008"), ("4c3a30", "worn_brick_wall")))]
    for sx in (-1, 1):
        y = y0
        while y < y0 + dl:
            w, h, d = r.uniform(13, 22), r.choice([5, 6, 7, 9]), 0
            fx = sx * 11.8
            m = kam[r.randrange(3)]
            H = 4.2 + h * 3.1
            box(m, fx + sx * 4, y + w / 2, H / 2, 8, w - 0.15, H, 0)
            box(m, fx - sx * 0.10, y + w / 2, 4.05, 0.35, w - 0.1, 0.28, 0.03)
            box(m, fx - sx * 0.15, y + w / 2, H - 0.1, 0.5, w - 0.05, 0.4, 0.03)
            n = int(w / 2.7)
            for i in range(n):
                yy = y + (i + 0.5) * w / n
                if i % 3 != 2:  # витрины
                    mt = r.choice(vit) if r.random() < 0.62 else ok[3]
                    box(mt, fx - sx * 0.02, yy, 1.75, 0.10, w / n * 0.86, 2.6, 0)
                    box(L["rama"], fx - sx * 0.08, yy, 3.12, 0.16, w / n * 0.90, 0.12, 0)
                    for q in (-0.43, 0.43):
                        box(L["rama"], fx - sx * 0.08, yy + q * w / n, 1.7, 0.12, 0.09, 2.8, 0)
                for k in range(h):
                    zz = 5.6 + k * 3.1
                    if zz > H - 1.4:
                        break
                    q = r.random()
                    mt = ok[3] if q < 0.62 else ok[0] if q < 0.82 else ok[1] if q < 0.94 else ok[2]
                    box(mt, fx - sx * 0.01, yy, zz, 0.06, 1.25, 1.75, 0)
                    box(m, fx - sx * 0.07, yy, zz - 0.98, 0.22, 1.5, 0.12, 0.01)
                    box(L["rama"], fx - sx * 0.05, yy, zz, 0.06, 0.05, 1.75, 0)
            y += w
    # в конце улицы высотка: небо не пустое
    vy = y0 + dl + 6
    for i_, (w, h, sx_) in enumerate(visot):
        vy = y0 + dl + 6 + 2.5 * i_
        box(a(f"vysotka{i_}", c=("2c3140", "333b4e", "3b465e", "44526e")[i_ % 4], rough=0.85), sx_, vy + 6, h / 2, w, 12, h, 0)
        for zz in np.arange(2.2, h - 1, 2.0):
            for xx in np.arange(-w / 2 + 0.8, w / 2 - 0.4, 1.25):
                q = r.random()
                box(ok[3] if q < 0.62 else ok[0] if q < 0.88 else ok[1] if q < 0.95 else ok[2], sx_ + xx, vy - 0.02, zz, 0.6, 0.06, 1.05, 0)
    lam = L.setdefault("lampa", glowing("lampa", "ffb45e", 120, 60))
    i = 0
    y = y0 + 4
    while y < y0 + dl:
        for sx in (-1, 1):
            pipe(L["stolb"], [(sx * 7.3, y, 0.1), (sx * 7.3, y, 6.6), (sx * 7.0, y, 7.1), (sx * 5.6, y, 7.35)], 0.07, 10)
            box(L["stolb"], sx * 5.5, y, 7.36, 0.7, 0.24, 0.12, 0.03)
            box(lam, sx * 5.5, y, 7.28, 0.5, 0.17, 0.04, 0)
            spot("Fonar", (sx * 5.5, y, 7.2), (sx * 3.6, y, 0), "ffa95a", 2600, 130, 0.8, 0.15, "ulica")
        y += 17
    cv = ("20262e", "6a1a1c", "8a8f98", "101418", "2c3f5a")
    y = y0 + 6
    while y < y0 + dl - 6:
        for sx in (-1, 1):
            if r.random() < 0.72:
                mashina(sx * 5.55, y + r.uniform(-1, 1), r.choice(cv), 0 if sx < 0 else pi)
        y += 7.0
    flush()
    d = bpy.data.objects.new("doroga", None)
    kit.s.collection.objects.link(d)
    for o in list(layer("ulica").objects):
        if o.parent is None and o is not d:
            o.parent = d
    return d


def otsvet(sila=1.0, cvet="ffb27a", dymka=("1c2340", "232b4e", "2c365e", "38446e"), ds=0.35):
    """Город подсвечивает стены: дома видны стенами, а не одними окнами. Дальние высотки уходят в синюю дымку."""
    for n, m in LIB.items():
        if not (n.startswith("dom") and n[3:].isdigit() or n.startswith("vysotka")):
            continue
        nt = m.node_tree
        p = nt.nodes["Principled BSDF"]
        if n.startswith("vysotka"):
            k = int(n[7:])
            p.inputs["Emission Color"].default_value = (*lin(dymka[min(k // 2, 3)]), 1)
            p.inputs["Emission Strength"].default_value = ds
            continue
        x = nt.nodes.new("ShaderNodeMix")
        x.data_type, x.blend_type = "RGBA", "MULTIPLY"
        x.inputs["Factor"].default_value = 1
        q = p.inputs["Base Color"]
        if q.is_linked:
            nt.links.new(q.links[0].from_socket, x.inputs[6])
        else:
            x.inputs[6].default_value = q.default_value
        x.inputs[7].default_value = (*lin(cvet), 1)
        nt.links.new(x.outputs[2], p.inputs["Emission Color"])
        p.inputs["Emission Strength"].default_value = 0.55 * sila


def dozhd(n, bx, by, bz, dl=0.42, r_=0.0016, where="ulica"):
    """Дождь: короткие светлые штрихи; dozhd.novyi(i) ставит капли заново в каждом кадре."""
    m = bpy.data.materials.new("dozhd")
    m.use_nodes = True
    nt = m.node_tree
    nt.nodes.clear()
    a, b, c, o = (nt.nodes.new("ShaderNode" + k) for k in ("BsdfTransparent", "BsdfGlossy", "MixShader", "OutputMaterial"))
    b.inputs["Roughness"].default_value = 0.25
    c.inputs[0].default_value = 0.62
    nt.links.new(a.outputs[0], c.inputs[1]), nt.links.new(b.outputs[0], c.inputs[2]), nt.links.new(c.outputs[0], o.inputs[0])
    F = [(8 * i + j, 8 * i + (j + 1) % 4, 8 * i + 4 + (j + 1) % 4, 8 * i + 4 + j) for i in range(n) for j in range(4)]
    ob = mesh("Dozhd", m, [(0, 0, 0)] * (8 * n), F, where=where)
    ob.visible_shadow = ob.visible_diffuse = False

    def novyi(i):
        q = np.random.default_rng(1000 + i)
        P = q.uniform([bx[0], by[0], bz[0]], [bx[1], by[1], bz[1]], (n, 3))
        k = q.uniform(0.6, 1.3, n)[:, None]
        T = P + np.array([0.05, 0.10, 1.0]) * dl * k
        e = np.array([[-1, 0, 0], [0, -1, 0], [1, 0, 0], [0, 1, 0]]) * r_
        V = np.concatenate([P[:, None] + e, T[:, None] + e], 1).reshape(-1, 3)
        ob.data.vertices.foreach_set("co", V.astype("f").ravel())
        ob.data.update()

    ob["n"] = n
    return novyi


def edet(ob, put, n, kadry=(-1, 200)):
    """Положение по времени ключами: put(t) → (x, y, z)."""
    for i in range(kadry[0], n + 2):
        ob.location = put(i / 30)
        ob.keyframe_insert("location", frame=i)
    act = ob.animation_data.action
    fc = getattr(act, "fcurves", None) or [f for l in act.layers for s in l.strips for b in s.channelbags for f in b.fcurves]
    for f in fc:
        for k in f.keyframe_points:
            k.interpolation = "LINEAR"

"""Макет «Рая миллионеров»: орех, латунь, смоляное озеро, виллы с огнями. Спереди съёмная доска,
за ней разрез земли с бочками. blender -b --python maquette.py -- draft|bake over|cut ширина сэмплы [слои]"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from kit import *
import kit
from props import *
from boss import move_to, model_

W2, D2 = 0.95, 0.72  # половина ширины и глубины
G = 0.0  # уровень газона
DEEP = 0.40


def lake(x, y):
    """Отрицательно внутри озера. Метры макета."""
    a = atan2(y - 0.03, x + 0.02)
    r = hypot((x + 0.02) / 1.28, (y - 0.03))
    e = 0.255 + 0.045 * sin(2 * a + 0.6) + 0.030 * sin(3 * a - 1.1) + 0.012 * sin(5 * a + 2)
    return r - e


def hill(x, y):
    d = lake(x, y)
    if d < 0:
        return -0.030 * min(1, -d / 0.05) ** 0.7
    h = 0.020 * (sin(3.1 * x + 1) * cos(2.7 * y) * 0.5 + 0.5) * min(1, d / 0.16)
    e = max(abs(x) / W2, abs(y) / D2)
    return h + 0.050 * max(0, (y - 0.38) / 0.34) ** 1.5 * (0.7 + 0.3 * sin(5 * x))


VILLAS = [
    # x, y, поворот, размер, группа огней
    (-0.53, 0.02, 0.35, 1.05, 0), (-0.42, 0.30, -0.3, 1.0, 0), (-0.13, 0.42, -0.08, 1.15, 1), (0.20, 0.42, 0.12, 1.0, 1),
    (0.47, 0.27, 0.5, 1.1, 1), (0.56, -0.03, 1.4, 1.0, 2), (0.40, -0.30, -0.5, 1.05, 2), (-0.44, -0.28, 0.6, 1.0, 0),
    (-0.78, 0.22, 0.2, 0.9, 0), (-0.74, -0.14, -0.2, 0.95, 2), (0.80, 0.16, -0.3, 0.92, 1), (0.78, -0.24, 0.3, 0.95, 2),
    (-0.62, 0.52, 0.1, 0.85, 1), (0.52, 0.55, -0.2, 0.85, 0), (0.06, 0.60, 0.05, 0.8, 2),
    (-0.20, -0.47, 0.22, 1.12, 0), (0.16, -0.50, -0.18, 1.18, 1), (0.50, -0.55, 0.12, 1.0, 2), (-0.56, -0.54, -0.12, 1.0, 1),
]


def villa(x, y, a, k, g):
    """Дом из плит: белый лак, тик, стекло с тёплым светом, бассейн."""
    L = LIB
    kit.group = "Villa"
    z = hill(x, y)
    ca, sa = cos(a), sin(a)
    T = lambda px, py, pz: (x + k * (px * ca - py * sa), y + k * (px * sa + py * ca), z + k * pz)

    def b(m, px, py, pz, w, d, h, r=0.0006):
        box(L[m], *T(px, py, pz + h / 2), w * k, d * k, h * k, r, a)

    kit.group = f"Villa {g}"
    b("terrace", 0, -0.004, -0.004, 0.140, 0.104, 0.008)
    b("lacquer", 0.004, 0.012, 0.004, 0.092, 0.058, 0.004)
    b("lacquer", 0.004, 0.012, 0.031, 0.104, 0.068, 0.0045)
    b("teak", -0.034, 0.020, 0.008, 0.020, 0.040, 0.023)
    b("lacquer", 0.022, 0.012, 0.0615, 0.074, 0.062, 0.0045)
    b("teak", 0.050, 0.014, 0.035, 0.012, 0.044, 0.027)
    b("lacquer", -0.030, 0.016, 0.0355, 0.030, 0.050, 0.003)
    # Светящиеся объёмы за стеклом: своя группа, огни зажигаются по очереди.
    for (px, py, pz, w, d, h) in ((0.010, 0.012, 0.008, 0.066, 0.050, 0.0228), (0.020, 0.012, 0.0355, 0.052, 0.050, 0.0258)):
        c = T(px, py, pz + h / 2)
        ww, dd, hh = w * k / 2, d * k / 2, h * k / 2
        v = [(c[0] + dx * ww * ca - dy * dd * sa, c[1] + dx * ww * sa + dy * dd * ca, c[2] + dz * hh) for dz in (-1, 1) for dx, dy in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
        o = mesh(f"Light {g}", L["window glow"], v, [(3, 2, 1, 0), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)])
        o.lightgroup = lg(f"villa{g}")
        n = 7
        for i in range(n + 1):
            t = -1 + 2 * i / n
            for q in (-1, 1):
                b("mullion", px + t * w / 2, py + q * (d / 2 + 0.0004), pz, 0.0010, 0.0010, h, 0)
    # Бассейн со светом под водой.
    b("terrace", 0.0, -0.066, -0.004, 0.110, 0.040, 0.007)
    c = T(0, -0.066, 0.0033)
    v = [T(px, py, 0.0034) for px, py in ((-0.040, -0.079), (0.040, -0.079), (0.040, -0.053), (-0.040, -0.053))]
    o = mesh(f"Pool {g}", L["pool"], v, [(0, 1, 2, 3)])
    o.lightgroup = lg(f"villa{g}")
    for i in range(3):
        b("lacquer", -0.034 + i * 0.012, -0.041, 0.003, 0.0050, 0.0130, 0.0022, 0.0003)


def trees(n=760):
    """Ели и лиственные из щетины и пены. Экземпляры одной сетки."""
    r = random.Random(7)
    protos = []
    for s_ in range(4):  # ели: ярусы с рваным краем
        v, f = [], []
        N = 26
        rows = []
        tiers = 7
        for t in range(tiers):
            z0 = 0.010 + t * 0.0088
            rr = 0.0185 * (1 - t / tiers) ** 0.85 + 0.002
            rows += [(z0, rr), (z0 + 0.0075, rr * 0.42)]
        rows.append((0.082, 0.0))
        for i, (h, q) in enumerate(rows):
            for j in range(N):
                a = 2 * pi * j / N
                k = 1 + (r.uniform(-0.22, 0.24) if i % 2 == 0 else r.uniform(-0.1, 0.1))
                v.append((q * k * cos(a), q * k * sin(a), h + (r.uniform(-0.0024, 0.0008) if i % 2 == 0 else 0)))
        for i in range(len(rows) - 1):
            for j in range(N):
                e = (j + 1) % N
                f.append((i * N + j, i * N + e, i * N + N + e, i * N + N + j))
        me = bpy.data.meshes.new("Fir")
        me.from_pydata(v, [], f)
        me.materials.append(LIB[("fir", "fir dark")[s_ % 2]])
        protos.append(me)
    for s_ in range(3):  # лиственные: комья пены
        v, f = [], []
        N, K = 16, 11
        ph = [r.uniform(0, 6) for _ in range(4)]
        for i in range(K + 1):
            t = pi * i / K
            for j in range(N):
                a = 2 * pi * j / N
                k = 0.0165 * (1 + 0.16 * sin(5 * a + ph[0]) * sin(4 * t + ph[1]) + r.uniform(-0.10, 0.10))
                v.append((k * sin(t) * cos(a), k * sin(t) * sin(a), 0.030 - k * cos(t) * 0.95))
        for i in range(K):
            for j in range(N):
                e = (j + 1) % N
                f.append((i * N + j, i * N + e, i * N + N + e, i * N + N + j))
        me = bpy.data.meshes.new("Leaf")
        me.from_pydata(v, [], f)
        me.materials.append(LIB[("leaf", "leaf warm", "leaf")[s_]])
        protos.append(me)
    c = 0
    while c < n:
        x, y = r.uniform(-W2 + 0.02, W2 - 0.02), r.uniform(-D2 + 0.03, D2 - 0.02)
        d = lake(x, y)
        if d < 0.022:
            continue
        if any(hypot(x - vx, y - vy) < 0.098 * k for vx, vy, _, k, _ in VILLAS):
            continue
        if abs(road(x, y)) < 0.026:
            continue
        w = 0.45 + 0.55 * (y > 0.2) + 0.3 * (sin(7 * x + 2) * sin(6 * y) > 0.1)
        if r.random() > w:
            continue
        me = protos[r.randrange(4)] if r.random() < 0.62 else protos[4 + r.randrange(3)]
        o = obj("Tree", me)
        o.location = (x, y, hill(x, y) - 0.002)
        k = r.uniform(0.7, 1.35)
        o.scale = (k, k, k * r.uniform(0.9, 1.25))
        o.rotation_euler = (r.uniform(-0.05, 0.05), r.uniform(-0.05, 0.05), r.uniform(0, 6))
        c += 1


def road(x, y):
    a = atan2(y - 0.03, x + 0.02)
    r = hypot((x + 0.02) / 1.22, (y - 0.03))
    return r - (0.375 + 0.030 * sin(2 * a + 0.6) + 0.016 * sin(3 * a - 1.1))


def scene(cut=False):
    stage("101a2e", 0.30)
    L = lib()
    a = lambda n, **k: L.__setitem__(n, M(n, **k))
    a("flock", c="2f4a22", key="leafy_grass" if (A / "P/leafy_grass-Diffuse.jpg").exists() else "velour_velvet", rep=0.16, grain=0.7, r=(0.85, 1), bump=0.8, spec=0.1, sheen=0.4)
    a("fir", c="1d3a22", rough=0.85, fine=0.002, sheen=0.5)
    a("fir dark", c="14291b", rough=0.85, fine=0.002, sheen=0.4)
    a("leaf", c="38521f", rough=0.9, fine=0.002, sheen=0.4)
    a("leaf warm", c="6e5a22", rough=0.9, fine=0.002, sheen=0.4)
    a("lacquer", c="cfccc4", rough=0.22, coat=0.6, coatr=0.05)
    a("teak", c="8a5227", key="rosewood_veneer_02", rep=0.12, grain=1.2, r=(0.35, 0.55))
    a("terrace", c="b9ad98", rough=0.7, fine=0.0015)
    a("mullion", c="17181b", rough=0.4, metal=0.6)
    a("asphalt", c="3b3a3a", rough=0.85, fine=0.001)
    L["window glow"] = glowing("window glow", "ffa648", 8.0, 1.9)
    L["pool"] = glowing("pool", "49d4dc", 3.0, 2.0)
    # Озеро: толстый слой прозрачной смолы с рябью поверх тёмного дна.
    w = glass("resin", "a8e0de", 0.02, 1.42, fine=0.012)
    L["resin"] = w
    a("lake bed", c="17646c", rough=0.6, fine=0.01)
    kit.place = "model"
    N = 190
    MH = int(N * D2 / W2)
    v, uv = [], []
    for j in range(MH + 1):
        for i in range(N + 1):
            x, y = (2 * i / N - 1) * W2, (2 * j / MH - 1) * D2
            v.append((x, y, hill(x, y)))
            uv.append((x, y))
    fs = [(j * (N + 1) + i, j * (N + 1) + i + 1, (j + 1) * (N + 1) + i + 1, (j + 1) * (N + 1) + i) for j in range(MH) for i in range(N)]
    land = [f for f in fs if lake(*uv[f[0]]) > -0.004]
    bed = [f for f in fs if lake(*uv[f[0]]) <= -0.004]
    mesh("Lawn", L["flock"], v, land, uv, True)
    mesh("Bed", L["lake bed"], v, bed, uv, True)
    # Поверхность воды и песчаная кромка.
    ring, n = [], 160
    for i in range(n):
        t = 2 * pi * i / n
        e = 0.255 + 0.045 * sin(2 * t + 0.6) + 0.030 * sin(3 * t - 1.1) + 0.012 * sin(5 * t + 2)
        ring.append((-0.02 + 1.28 * e * cos(t), 0.03 + e * sin(t)))
    a("sand", c="cdb58a", rough=0.95, fine=0.0012)
    pipe(L["sand"], [(x, y, 0.0012) for x, y in ring], 0.0062, 8, True)
    top = [(-0.02, 0.03, -0.0035)] + [(x, y, -0.0035) for x, y in ring]
    mesh("Water", L["resin"], top, [(0, i + 1, (i + 1) % n + 1) for i in range(n)], None, True)
    # Дорога кольцом и съезды к домам.
    v, f = [], []
    for i in range(220):
        t = 2 * pi * i / 220
        e = 0.375 + 0.030 * sin(2 * t + 0.6) + 0.016 * sin(3 * t - 1.1)
        for q in (-0.0125, 0.0125):
            x, y = -0.02 + 1.22 * (e + q) * cos(t), 0.03 + (e + q) * sin(t)
            v.append((x, y, hill(x, y) + 0.0016))
    f = [(2 * i, 2 * i + 1, (2 * i + 3) % 440, (2 * i + 2) % 440) for i in range(220)]
    mesh("Road", L["asphalt"], v, f, None, True)
    r = random.Random(5)
    for i in range(20):  # машинки
        t = r.uniform(0, 2 * pi)
        q = r.choice((-0.0055, 0.0055))
        e = 0.375 + 0.030 * sin(2 * t + 0.6) + 0.016 * sin(3 * t - 1.1) + q
        x, y = -0.02 + 1.22 * e * cos(t), 0.03 + e * sin(t)
        an = atan2(cos(t), -1.22 * sin(t))
        z = hill(x, y) + 0.0024
        kit.group = "Cars"
        c = r.choice(["lacquer", "enamel", "chrome", "ink red"])
        box(L[c], x, y, z + 0.0026, 0.0165, 0.0070, 0.0036, 0.0010, an)
        box(L["enamel"], x, y, z + 0.0056, 0.0092, 0.0060, 0.0030, 0.0010, an)
    # Пирс и катера.
    kit.group = "Pier"
    for i in range(16):
        box(L["teak"], 0.05, -0.225 + i * 0.0088, 0.004, 0.026, 0.0074, 0.0022, 0.0003)
    for k in (-1, 1):
        for i in range(4):
            tube(L["mullion"], 0.05 + k * 0.012, -0.215 + 0.04 * i, -0.012, 0.0013, 0.018, 8)
    for x, y, an in ((0.088, -0.150, 1.5), (0.010, -0.120, 1.7), (-0.12, 0.08, 0.5), (0.16, 0.12, -0.6)):
        ca, sa = cos(an), sin(an)
        T = lambda px, py: (x + px * ca - py * sa, y + px * sa + py * ca)
        hull = [(-0.022, -0.0062), (0.010, -0.0066), (0.026, 0), (0.010, 0.0066), (-0.022, 0.0062)]
        vs = [(*T(px * 0.86, py * 0.7), -0.004) for px, py in hull] + [(*T(px, py), 0.0052) for px, py in hull]
        poly(L["lacquer"], vs, [tuple(range(4, -1, -1)), tuple(range(5, 10))] + [(i, (i + 1) % 5, (i + 1) % 5 + 5, i + 5) for i in range(5)], 0.0004)
        box(L["teak"], *T(-0.006, 0), 0.0058, 0.024, 0.0096, 0.0012, 0.0002, an)
        box(L["enamel"], *T(0.004, 0), 0.0088, 0.0080, 0.0088, 0.0050, 0.0010, an)
    for q in VILLAS:
        villa(*q)
    trees()
    flush()
    # ---- разрез земли
    kit.place = "soil"
    kit.group = "Soil"
    a("turf", c="3a3019", key="forest_ground_04" if (A / "P/forest_ground_04-Diffuse.jpg").exists() else "dirty_carpet", rep=0.5, grain=1.0, r=(0.8, 1), bump=1.4)
    a("soil", c="4a3323", key="brown_mud_dry" if (A / "P/brown_mud_dry-Diffuse.jpg").exists() else "dirty_carpet", rep=0.55, grain=1.0, r=(0.75, 1), bump=1.6)
    a("clay", c="7a5434", key="excavated_soil_wall" if (A / "P/excavated_soil_wall-Diffuse.jpg").exists() else "dirty_carpet", rep=0.8, grain=1.0, r=(0.8, 1), bump=1.6)
    fy = -D2 + 0.055

    def band(z0f, z1f, m, dep):
        def fn(u, vv):
            x = (2 * u - 1) * (W2 - 0.02)
            z0, z1 = z0f(x), z1f(x)
            z = z0 + (z1 - z0) * vv
            w_ = 0.010 * sin(23 * x + 9 * z * 10) + 0.007 * sin(61 * x - 31 * z) + 0.005 * sin(113 * x + 80 * z)
            return (x, fy + dep + w_, z)

        sheet("Band", L[m], fn, 300, 34, 2 * W2, 0.2)

    g0 = lambda x: hill(x, -D2 + 0.02) + 0.001
    g1 = lambda x: -0.040 + 0.006 * sin(9 * x)
    g2 = lambda x: -0.150 + 0.014 * sin(5 * x + 1) + 0.006 * sin(17 * x)
    band(g1, g0, "turf", -0.012)
    band(g2, g1, "soil", 0.0)
    band(lambda x: -DEEP - 0.05, g2, "clay", 0.012)
    r = random.Random(3)
    names = ["Barrel_01", "barrel_03", "Barrel_01", "barrel_03", "Barrel_01"]
    kit.group = "Barrels"
    spots = []
    for row, (z0, n, off) in enumerate(((-0.330, 13, 0.0), (-0.232, 12, 0.070))):
        for i in range(n):
            x = -0.86 + off + i * 0.142 + r.uniform(-0.016, 0.016)
            lay = r.random() < 0.38
            k = 0.128 + r.uniform(-0.006, 0.008)
            z = z0 + r.uniform(-0.012, 0.014) + (0.055 if lay else 0)
            model(names[(i + row) % 5], (x, fy - 0.022 + r.uniform(-0.008, 0.016), z), r.uniform(0, 6.28), k,
                  tilt=(pi / 2 + r.uniform(-0.35, 0.35), r.uniform(-0.5, 0.5)) if lay else (r.uniform(-0.26, 0.26), r.uniform(-0.34, 0.34)))
            spots.append((x, z))
    # Со дна поднимается ядовитая вода: бочки стоят в ней, свет идёт снизу.
    goo = M("goo", c="2c5206", rough=0.07, coat=0.35, coatr=0.08, emit=0.55, fine=0.02)
    foam = M("goo rim", c="9fd42e", rough=0.3, emit=0.55)
    kit.group = "Goo"
    lv = lambda x: -0.338 + 0.004 * sin(11 * x) + 0.0025 * sin(37 * x + 1)
    gy = fy - 0.058
    N = 160
    xs = [-W2 + 0.01 + (2 * W2 - 0.02) * i / N for i in range(N + 1)]
    v = [(x, gy, -0.47) for x in xs] + [(x, gy, lv(x)) for x in xs] + [(x, fy + 0.03, lv(x) + 0.001) for x in xs]
    n = N + 1
    mesh("Goo", goo, v, [(q * n + i, q * n + i + 1, q * n + n + i + 1, q * n + n + i) for q in (0, 1) for i in range(N)], None, True).lightgroup = lg("toxic")
    pipe(foam, [(x, gy - 0.0006, lv(x)) for x in xs], 0.0016, 8)
    for i in range(46):  # пузыри у стенки
        x, z = r.uniform(-0.9, 0.9), r.uniform(-0.40, -0.342)
        bead(foam, x, gy - 0.0008, z, r.uniform(0.0008, 0.0026), 10)
    for j, (x, z) in enumerate(spots):  # тонкие потёки от швов до воды
        if z < -0.30 or j % 2:
            continue
        q = x + r.uniform(-0.03, 0.03)
        ln = z - 0.02 - lv(q)
        pipe(foam, [(q + 0.0012 * sin(3 * k + j), fy - 0.080, z - 0.02 - ln * k / 8) for k in range(9)], [0.0010 + 0.0008 * abs(sin(k * 1.7 + j)) for k in range(9)], 8)
    for i in range(7):
        point("Toxic glow", (-0.78 + 0.26 * i, gy - 0.05, -0.325), "a4ff48", 0.22, 0.03, "toxic").visible_glossy = False
    for o in flush():
        if o.name.startswith("Goo"):
            o.lightgroup = lg("toxic")
    # ---- короб: орех, латунь
    kit.place = "case"
    kit.group = "Case"
    t = 0.035
    for q in (-1, 1):
        box(L["walnut"], q * (W2 + t / 2), 0, -DEEP / 2 + 0.015, t, 2 * D2 + 2 * t, DEEP + 0.03, 0.004)
    box(L["walnut"], 0, D2 + t / 2, -DEEP / 2 + 0.03, 2 * W2 + 2 * t, t, DEEP + 0.06, 0.004)
    box(L["walnut"], 0, -D2 - t / 2 + 0.0, -DEEP - 0.045, 2 * W2 + 2 * t, t + 0.05, 0.09, 0.004)
    box(L["ebony"], 0, 0, -DEEP - 0.12, 2 * W2 + 0.16, 2 * D2 + 0.16, 0.06, 0.006)
    for z in (-DEEP - 0.001, -DEEP - 0.088):
        box(L["brass"], 0, -D2 - t - 0.0075, z, 2 * W2 + 2 * t, 0.003, 0.004, 0.0008)
    flush()
    # Съёмная передняя доска с табличкой.
    kit.place = "file"
    kit.group = "Front board"
    box(L["walnut"], 0, -D2 - t / 2, -DEEP / 2 + 0.012, 2 * W2 + 2 * t, t, DEEP + 0.024, 0.004)
    for z in (0.018, -DEEP + 0.012):
        box(L["brass"], 0, -D2 - t - 0.0010, z, 2 * W2 + 0.03, 0.003, 0.0035, 0.0008)
    box(L["brass"], 0, -D2 - t - 0.002, -0.185, 0.60, 0.006, 0.150, 0.003)
    box(L["enamel"], 0, -D2 - t - 0.0052, -0.185, 0.576, 0.002, 0.126, 0.002)
    text("РАЙ МИЛЛИОНЕРОВ", L["gold foil"], (0, -D2 - t - 0.0066, -0.168), 0.058, (pi / 2, 0, 0), "Oranienbaum-Regular.ttf", ext=0.0008, bev=0.0003, space=1.05, width=0.53)
    text("КОТТЕДЖНЫЙ ПОСЁЛОК У ОЗЕРА", L["gold foil"], (0, -D2 - t - 0.0066, -0.222), 0.0185, (pi / 2, 0, 0), "PT_Sans-Web-Bold.ttf", ext=0.0004, space=1.25, width=0.50)
    for x in (-0.283, 0.283):
        for z in (-0.125, -0.245):
            bead(L["brass polished"], x, -D2 - t - 0.0062, z, 0.0042)
    flush()
    # ---- окно с закатом за макетом: его видно в озере, лаке и латуни
    kit.place = "city"
    ct = M("Moscow", image=A / "P/moscow.png", emit=1.3)
    o = mesh("City", ct, [(-3.4, 3.6, -0.7), (3.4, 3.6, -0.7), (3.4, 3.6, 2.9), (-3.4, 3.6, 2.9)], [(0, 1, 2, 3)], uvi=[(0.16, 0.50), (0.78, 0.50), (0.78, 1.0), (0.16, 1.0)])
    o.lightgroup = lg("window")
    area("Dusk", (-2.2, 1.9, 1.5), (0, 0, 0), "ff9a5a", 46, 0.8, 1.4, "window", spread=90)
    area("Top", (0.2, -0.2, 2.1), (0, 0.05, 0), "dfe6ff", 20, 1.2, 0.8, "ceiling", spread=90)
    area("Rim", (2.1, 1.0, 1.1), (0, 0, 0), "8fb0ff", 26, 0.6, 1.2, "fill", spread=100)
    area("Front", (-0.5, -2.4, 0.9), (0, -0.5, -0.1), "ffd9b0", 22, 1.4, 0.7, "front", spread=110)
    area("Section", (0.0, -1.75, 0.35), (0, -0.7, -0.22), "ffe0b8", 13, 1.6, 0.12, "front", gloss=False, spread=100)


CAMS = {
    "over": ((0.10, -1.50, 0.86), (0.0, -0.02, 0.0), 40, 8, Vector((0, -0.25, 0))),
    "low": ((-0.03, -1.82, 0.14), (0.0, -0.55, -0.185), 36, 9, Vector((0, -0.72, -0.2))),
    "cut": ((0.02, -2.02, 0.42), (0.0, -0.30, -0.065), 36, 9, Vector((0, -0.72, -0.1))),
}

if __name__ == "__main__":
    a = sys.argv[sys.argv.index("--") + 1 :]
    job, what = a[0], a[1]
    w, spp = int(a[2]), int(a[3])
    scene()
    eye, tgt, fov, stop, foc = CAMS[what]
    camera(eye, tgt, fov, fstop=stop, focus=(foc - Vector(eye)).length if foc else None)
    if job == "bake":
        parts = [k for k in a[4:] if "=" not in k] or (["model", "case", "soil"] if what == "low" else ["model", "case", "soil", "file"])
        bake("maq-" + what, {k: [k] for k in parts}, w, spp)
    else:
        if "open" in a:
            layer("file").hide_render = True
        preview(OUT / f"maq-{what}.png", w, spp)

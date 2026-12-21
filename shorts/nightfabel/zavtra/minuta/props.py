"""Реквизит. Все размеры в метрах, вещь ставится на заданную опору z."""
from kit import *
import kit

LIB = {}


def lib():
    """Материалы строятся один раз на сцену."""
    L = LIB
    L.clear()
    a = lambda n, **k: L.__setitem__(n, M(n, **k))
    # дерево
    a("rosewood", c="5a2114", key="rosewood_veneer_02", rep=0.9, grain=1.5, r=(0.3, 0.5), bump=0.35, coat=0.75, coatr=0.05, smudge=0.10)
    a("rosewood x", c="4a180e", key="rosewood_veneer_02", rep=0.7, grain=1.5, turn=90, r=(0.3, 0.5), bump=0.35, coat=0.75, coatr=0.05, smudge=0.10)
    a("walnut", c="4b2a18", key="smoked_walnut_veneer", rep=1.0, grain=1.25, r=(0.28, 0.5), bump=0.4, coat=0.35, coatr=0.16)
    a("walnut v", c="4b2a18", key="smoked_walnut_veneer", rep=1.0, grain=1.25, turn=90, r=(0.28, 0.5), bump=0.4, coat=0.35, coatr=0.16)
    a("panel", c="3c1f12", key="american_walnut_veneer", rep=0.9, grain=1.7, turn=90, r=(0.3, 0.52), bump=0.5, coat=0.3, coatr=0.18)
    a("ebony", c="14100f", key="black_walnut_veneer_02", rep=0.8, grain=1.4, r=(0.22, 0.4), bump=0.5, coat=0.5, coatr=0.08)
    a("maple line", c="c59a5c", key="black_walnut_veneer_02", rep=0.5, grain=0.6, r=(0.3, 0.45), bump=0.2, coat=0.7, coatr=0.05)
    # металл
    a("brass", c="c08a3a", rough=0.21, metal=1, brushed=(120, 160, 1500))
    a("brass polished", c="d9a651", rough=0.09, metal=1, fine=0.012)
    a("brass aged", c="8d642e", rough=0.34, metal=1, fine=0.004, smudge=0.25)
    a("steel", c="b9bfc4", rough=0.16, metal=1, brushed=(60, 60, 1700))
    a("chrome", c="dfe3e6", rough=0.045, metal=1)
    a("satin plate", c="cfd3d6", rough=0.38, metal=0.55, brushed=(900, 60, 60))
    a("gunmetal", c="2a2d31", rough=0.3, metal=1, brushed=(700, 60, 60))
    # кожа и ткань
    a("oxblood", c="3b0f0c", key="brown_leather", rep=0.36, grain=1.0, r=(0.26, 0.52), bump=1.0, spec=0.55, wear=0.42, worn=(0.95, 0.62, 0.5))
    a("oxblood welt", c="2c0a08", key="brown_leather", rep=0.2, r=(0.26, 0.5), bump=0.8, spec=0.55)
    a("green hide", c="0f3322", key="brown_leather", rep=0.42, grain=0.9, r=(0.36, 0.62), bump=0.8)
    a("burgundy hide", c="4b0f14", key="brown_leather", rep=0.30, grain=0.8, r=(0.3, 0.55), bump=0.8)
    a("black hide", c="141416", key="brown_leather", rep=0.34, r=(0.24, 0.5), bump=1.0, spec=0.6, wear=0.3, worn=(1.4, 1.4, 1.5))
    a("velvet green", c="0f2f25", key="velour_velvet", rep=0.25, grain=0.6, r=(0.75, 0.95), bump=0.6, sheen=0.9, sheenr=0.32, spec=0.15)
    a("felt", c="1b1d22", key="poly_wool_herringbone", rep=0.27, r=(0.85, 1.0), bump=0.8, spec=0.1, sheen=0.3)
    # камень, эмаль, резина
    a("black marble", c="0d0e10", rough=0.12, fine=0.0, coat=0.6, coatr=0.03)
    a("enamel", c="08090c", rough=0.12, coat=1, coatr=0.03)
    a("rubber", c="0b0b0c", rough=0.75)
    # бумага
    a("paper", c="efe7d6", key="rough_linen", rep=0.12, grain=0.12, r=(0.75, 0.9), bump=0.08, spec=0.2)
    a("page edges", c="d9c9a4", rough=0.85, brushed=(8, 8, 2600))
    a("gilt edges", c="b88a3d", rough=0.35, metal=0.9, brushed=(8, 8, 2600))
    a("gold foil", c="e8b860", rough=0.34, metal=0.75, emit=0.06)
    a("ink", c="14151c", rough=0.6)
    a("ink red", c="7d1420", rough=0.6)
    a("ink blue", c="1c3a86", rough=0.45)
    L["crystal"] = glass("crystal", "f4f8fb", 0.0, 1.55)
    L["cognac"] = glass("cognac", "d2701c", 0.0, 1.36)
    L["whisky"] = glass("whisky", "e39a35", 0.0, 1.36)
    L["water"] = glass("water", "f4fbff", 0.0, 1.33)
    L["ice"] = glass("ice", "f2f8fc", 0.03, 1.31, fine=0.01)
    return L


def tufted(name, m, w, h, cols, rows, surf, puff=0.030, pin=0.018, nu=260, nv=300, seed=3, button=None, br=0.0085):
    """Глубокая каретная стяжка. surf(u, v) -> (точка, нормаль). Пуговицы в шахматном порядке,
    от каждой расходятся складки."""
    r = random.Random(seed)
    P = []
    for j in range(rows + 1):
        n = cols if j % 2 == 0 else cols - 1
        for i in range(n):
            x = (i + (0.5 if j % 2 == 0 else 1.0)) / cols
            P.append((x * w, (j + 0.5) / (rows + 1) * h))
    P = np.array(P)
    ang = np.array([r.uniform(0, 6.28) for _ in P])
    a = w / cols
    b = 2 * h / (rows + 1)
    gu, gv = np.meshgrid(np.linspace(0, 1, nu + 1), np.linspace(0, 1, nv + 1))
    X, Y = gu * w, gv * h
    # Ромбы ограничены линиями между соседними пуговицами.
    p = (X - a / 2) / a
    q = (Y - h / (rows + 1) / 2) / b
    s1, s2 = p + q, p - q
    d1 = np.abs(np.sin(pi * s1))
    d2 = np.abs(np.sin(pi * s2))
    z = (d1**0.55) * (d2**0.55)
    D = np.stack([np.hypot(X - x, Y - y) for x, y in P])
    k = D.argmin(0)
    d = D.min(0)
    th = np.arctan2(Y - P[k, 1], X - P[k, 0])
    wr = np.sin(th * 9 + ang[k]) * 0.6 + np.sin(th * 15 + ang[k] * 2.3) * 0.4
    z = z * puff - pin * np.exp(-((d / 0.017) ** 2)) + wr * 0.0021 * np.exp(-d / 0.028) * np.clip(d / 0.012, 0, 1)
    edge = np.minimum.reduce([X / 0.035, (w - X) / 0.035, Y / 0.035, (h - Y) / 0.035])
    z *= np.clip(edge, 0, 1) ** 0.5
    v, uv = [], []
    for j in range(nv + 1):
        for i in range(nu + 1):
            c, n = surf(gu[j, i], gv[j, i])
            v.append(tuple(Vector(c) + Vector(n) * z[j, i]))
            uv.append((X[j, i], Y[j, i]))
    W = nu + 1
    f = [(j * W + i, j * W + i + 1, j * W + W + i + 1, j * W + W + i) for j in range(nv) for i in range(nu)]
    o = mesh(name, m, v, f, uv, True)
    for x, y in P:
        c, n = surf(x / w, y / h)
        c, n = Vector(c), Vector(n)
        q = c - n * (pin * 0.72)
        t = n.to_track_quat("Z", "Y")
        prof = [(-0.004, br * 0.8), (0.0, br), (0.0025, br * 0.96), (0.0046, br * 0.7), (0.0056, br * 0.32), (0.0058, 0)]
        vs, fs = [], []
        N = 18
        for hh, rr in prof:
            for g in range(N):
                vs.append(tuple(q + t @ Vector((rr * cos(g * 2 * pi / N), rr * sin(g * 2 * pi / N), hh))))
        for i in range(len(prof) - 1):
            for g in range(N):
                e = (g + 1) % N
                fs.append((i * N + g, i * N + e, i * N + N + e, i * N + N + g))
        poly(button or m, vs, fs, smooth=True)
    return o


def nailheads(m, pts, step, r=0.0052):
    """Обивочные гвозди вдоль линии."""
    acc = 0
    for (p, n), (q, _) in zip(pts, pts[1:]):
        a, b = Vector(p), Vector(q)
        l = (b - a).length
        while acc < l:
            c = a.lerp(b, acc / l)
            t = Vector(n).to_track_quat("Z", "Y")
            vs, fs = [], []
            N = 12
            for hh, rr in ((0, r), (r * 0.35, r * 0.93), (r * 0.62, r * 0.68), (r * 0.76, r * 0.3), (r * 0.78, 0)):
                for g in range(N):
                    vs.append(tuple(c + t @ Vector((rr * cos(g * 2 * pi / N), rr * sin(g * 2 * pi / N), hh))))
            for i in range(4):
                for g in range(N):
                    e = (g + 1) % N
                    fs.append((i * N + g, i * N + e, i * N + N + e, i * N + N + g))
            poly(m, vs, fs, smooth=True)
            acc += step
        acc -= l


def wing_chair(x, y, seat=0.47, top=1.36, w=0.76, leather="oxblood", cols=5, rows=7, arms=False):
    """Кресло руководителя: стёганая спинка с ушами, валик и латунные гвозди."""
    L = LIB
    hh = top - seat

    def base(u, v):
        k = 2 * u - 1
        q = max(0, (v - 0.45) / 0.55)
        half = w / 2 * (0.92 + 0.08 * sin(pi * min(1, v * 1.15))) * (1 - 0.09 * q**2.2)
        X = x + k * half
        wing = 0.17 * abs(k) ** 3.2 * (0.55 + 0.45 * sin(pi * min(1, 0.15 + v * 0.8)))
        Y = y - wing + 0.10 * v * v
        arch = 0.075 * (1 - abs(k) ** 2.4)
        Z = seat + v * (hh - 0.075 + arch) - 0.060 * max(0, (abs(k) - 0.70) / 0.30) ** 2 * v**5
        return Vector((X, Y, Z))

    def surf(u, v):
        e = 0.004
        a = base(min(1, u + e), v) - base(max(0, u - e), v)
        b = base(u, min(1, v + e)) - base(u, max(0, v - e))
        n = a.cross(b).normalized()
        if n.y > 0:
            n = -n
        return base(u, v), n

    kit.group = "Chair"
    tufted("Tufted back", L[leather], w, hh, cols, rows, surf, button=L[leather])
    # Валик по контуру и задняя сторона.
    rim = [base(0, i / 24) for i in range(25)] + [base(i / 30, 1) for i in range(1, 30)] + [base(1, 1 - i / 24) for i in range(25)]
    pipe(L[leather], [p + Vector((0, 0.022, 0)) for p in rim], 0.034, 16)
    nailheads(L["brass polished"], [(p + Vector((0, -0.0125, 0)), (0, -1, 0)) for p in rim[2:-2]], 0.0185, 0.0062)
    for q in (-1, 1) if arms else ():
        ax = x + q * (w / 2 - 0.02)
        pipe(L[leather], [(ax, y - 0.02, seat + 0.20), (ax + q * 0.015, y - 0.2, seat + 0.215), (ax + q * 0.015, y - 0.42, seat + 0.205), (ax + q * 0.01, y - 0.50, seat + 0.17)], [0.04, 0.045, 0.047, 0.043], 18)
        box(L[leather], ax, y - 0.25, seat + 0.07, 0.07, 0.48, 0.24, 0.02)
        nailheads(L["brass polished"], [((ax, y - 0.505, seat + 0.02), (0, -1, 0)), ((ax, y - 0.505, seat + 0.17), (0, -1, 0))], 0.0175)
    box(L[leather], x, y - 0.26, seat - 0.03, w - 0.10, 0.52, 0.14, 0.045)


def banker_lamp(x, y, z, sc=1.0, grp="lamp", power=1.0, a=0.0):
    """Латунь с каннелюрами, зелёное накладное стекло, цепочка."""
    L = LIB
    kit.group = "Banker lamp"
    b, pol = L["brass"], L["brass polished"]
    S = sc
    lathe(b, x, y, z, [(h * S, r * S) for h, r in [(0, 0), (0, 0.084), (0.004, 0.088), (0.010, 0.088), (0.014, 0.083), (0.016, 0.074), (0.021, 0.070), (0.026, 0.058), (0.030, 0.040), (0.035, 0.026), (0.040, 0.022), (0.046, 0.026), (0.052, 0.026), (0.056, 0.019)]], 72)
    lathe(b, x, y, z, [(0.056 * S, 0.0165 * S), (0.215 * S, 0.0135 * S)], 60, flute=(12, 0.16))
    lathe(pol, x, y, z, [(h * S, r * S) for h, r in [(0.215, 0.014), (0.220, 0.022), (0.226, 0.022), (0.231, 0.015), (0.240, 0.013), (0.248, 0.019), (0.258, 0.021), (0.268, 0.015), (0.276, 0.006), (0.278, 0)]], 48)
    ca, sa = cos(a), sin(a)

    def T(px, py, pz):
        return (x + (px * ca - py * sa) * S, y + (px * sa + py * ca) * S, z + pz * S)

    for q in (-1, 1):
        pipe(pol, [T(0, 0, 0.246), T(0.05 * q, 0, 0.243), T(0.098 * q, 0, 0.250), T(0.121 * q, 0, 0.272), T(0.126 * q, 0, 0.300), T(0.126 * q, 0, 0.322)], 0.0058 * S, 14)
        c = T(0.127 * q, 0, 0.326)
        bead(pol, *c, 0.012 * S)
        bead(b, *T(0.139 * q, 0, 0.326), 0.0075 * S)
    # Плафон: половина цилиндра с выгнутыми торцами.
    out_ = lampglass("lamp emerald", "03442a", "0a8a48", 0.05 * power, 0.72)
    inn = lampglass("lamp opal", "fff1d6", "ffd9a0", 4.5 * power)
    vs, fs = [], []
    nu, nv = 36, 30
    for shell in (0, 1):
        i0 = len(vs)
        for j in range(nv + 1):
            t = -0.12 + (pi + 0.24) * j / nv
            for i in range(nu + 1):
                k = 2 * i / nu - 1
                R = (0.066 - 0.0035 * shell) * (1 - 0.34 * abs(k) ** 5)
                vs.append(T(0.122 * k * (1 - 0.02 * shell), -R * cos(t) * 1.02, 0.313 + R * sin(t) * 0.94))
        for j in range(nv):
            for i in range(nu):
                q = i0 + j * (nu + 1) + i
                fs.append((shell, (q, q + 1, q + nu + 2, q + nu + 1)))
    for shell, mt in ((0, out_), (1, inn)):
        sub = [f for g, f in fs if g == shell]
        o = mesh("Shade", mt, vs, sub, smooth=True)
        o.lightgroup = lg(grp)
    pipe(pol, [vs[i] for i in range(nu + 1)], 0.0021 * S, 10)
    pipe(pol, [vs[nv * (nu + 1) + i] for i in range(nu + 1)], 0.0021 * S, 10)
    chain = [T(0.045, -0.03, 0.300 - 0.0046 * i) for i in range(20)]
    for c in chain:
        bead(pol, *c, 0.0017 * S, 8)
    bead(pol, *T(0.045, -0.03, 0.203), 0.0055 * S)
    point("Lamp bulb", T(-0.04, 0, 0.318), "ffbf72", 1.5 * power, 0.02 * S, grp)
    point("Lamp bulb", T(0.05, 0, 0.318), "ffbf72", 1.5 * power, 0.02 * S, grp)


def tumbler(x, y, z, kind="whisky", fill=0.42, r=0.040, h=0.094, ice=2, seed=1):
    """Стакан олд-фешен: гранёный низ, толстое дно, лёд."""
    L = LIB
    kit.group = "Tumbler"
    n = 96

    def cutr(hh, base):
        k = hh / h
        return base

    v, f = [], []
    prof_out = [(0, 0), (0, r * 0.80), (0.002, r * 0.87), (0.006, r * 0.90)]
    for i in range(1, 15):
        k = i / 14
        prof_out.append((0.006 + (h * 0.62 - 0.006) * k, r * (0.90 + 0.055 * k)))
    prof_out += [(h * 0.66, r * 0.965), (h * 0.985, r), (h, r * 0.985)]
    prof_in = [(h, r * 0.955), (h * 0.985, r * 0.935), (h * 0.30, r * 0.865), (h * 0.20, r * 0.80), (h * 0.165, r * 0.5), (h * 0.16, 0)]
    rows = prof_out + prof_in
    for q, (hh, rr) in enumerate(rows):
        for j in range(n):
            a = 2 * pi * j / n
            k = 1
            if 3 <= q < len(prof_out) - 3 and rr:  # грани-«алмазы» нижней половины
                t = (hh - 0.006) / (h * 0.62)
                k = 1 - 0.055 * (abs(sin(a * 8 + t * 5.2)) * abs(sin(a * 8 - t * 5.2)))
            v.append((x + rr * k * cos(a), y + rr * k * sin(a), z + hh))
    for i in range(len(rows) - 1):
        for j in range(n):
            e = (j + 1) % n
            f.append((i * n + j, i * n + e, i * n + n + e, i * n + n + j))
    mesh("Tumbler", L["crystal"], v, f, smooth=True)
    lv = h * (0.165 + fill * 0.8)
    if fill:
        q = 0.0006
        rr = lambda hh: r * (0.80 + 0.13 * min(1, max(0, (hh / h - 0.18) / 0.8))) - q
        prof = [(h * 0.17 + q, 0), (h * 0.175 + q, r * 0.5 - q), (h * 0.21, r * 0.795 - q), (h * 0.31, r * 0.86 - q), (lv - 0.0012, rr(lv) + 0.0003), (lv, rr(lv) + 0.0004), (lv - 0.0006, rr(lv) * 0.94), (lv - 0.0008, 0)]
        v, f = [], []
        for hh, k in prof:
            for j in range(48):
                a = 2 * pi * j / 48
                v.append((x + k * cos(a), y + k * sin(a), z + hh))
        for i in range(len(prof) - 1):
            for j in range(48):
                e = (j + 1) % 48
                f.append((i * 48 + j, i * 48 + e, i * 48 + 48 + e, i * 48 + 48 + j))
        mesh("Drink", L[kind], v, f, smooth=True)
    rr = random.Random(seed)
    for k in range(ice):
        a = 0.029
        rot = Euler((rr.uniform(-0.5, 0.5), rr.uniform(-0.5, 0.5), rr.uniform(0, 3)))
        c = Vector((x + (k - (ice - 1) / 2) * 0.024, y + rr.uniform(-0.008, 0.008), z + lv - 0.007 + 0.006 * k))
        vs = [tuple(c + rot.to_matrix() @ Vector((i * a / 2, j * a / 2, q * a / 2))) for q in (-1, 1) for i, j in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
        o = mesh("Ice", L["ice"], vs, [(3, 2, 1, 0), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)])
        b = o.modifiers.new("b", "BEVEL")
        b.width = 0.005
        b.segments = 4
        o.data.polygons.foreach_set("use_smooth", [True] * len(o.data.polygons))


def decanter(x, y, z, kind="cognac", sc=1.0):
    """Гранёный графин с притёртой пробкой."""
    L = LIB
    n = 96
    out_ = [(0, 0), (0, 0.040), (0.003, 0.046), (0.014, 0.049)] + [(0.014 + 0.088 * i / 12, 0.049 + 0.002 * sin(pi * i / 12)) for i in range(1, 13)] + [(0.112, 0.045), (0.124, 0.032), (0.136, 0.020), (0.150, 0.015), (0.176, 0.0145), (0.184, 0.021), (0.190, 0.022)]
    inn = [(0.190, 0.014), (0.176, 0.0105), (0.150, 0.0105), (0.136, 0.015), (0.124, 0.027), (0.110, 0.040), (0.030, 0.0435), (0.018, 0.036), (0.016, 0)]
    rows = out_ + inn
    v, f = [], []
    for q, (h, r) in enumerate(rows):
        for j in range(n):
            a = 2 * pi * j / n
            k = 1
            if 3 <= q <= 16:
                t = (h - 0.014) / 0.088
                k = 1 - 0.075 * abs(sin(a * 7 + t * 4.4)) * abs(sin(a * 7 - t * 4.4))
            elif q in (18, 19, 20):
                k = 1 - 0.08 * abs(sin(a * 4))
            v.append((x + sc * r * k * cos(a), y + sc * r * k * sin(a), z + sc * h))
    for i in range(len(rows) - 1):
        for j in range(n):
            e = (j + 1) % n
            f.append((i * n + j, i * n + e, i * n + n + e, i * n + n + j))
    mesh("Decanter", L["crystal"], v, f, smooth=True)
    prof = [(0.0172, 0), (0.019, 0.035), (0.031, 0.0426), (0.078, 0.0408), (0.0788, 0.0404), (0.0782, 0.036), (0.078, 0)]
    v, f = [], []
    for h, r in prof:
        for j in range(48):
            a = 2 * pi * j / 48
            v.append((x + sc * r * cos(a), y + sc * r * sin(a), z + sc * h))
    for i in range(len(prof) - 1):
        for j in range(48):
            e = (j + 1) % 48
            f.append((i * 48 + j, i * 48 + e, i * 48 + 48 + e, i * 48 + 48 + j))
    mesh("Cognac", L[kind], v, f, smooth=True)
    v, f = [], []
    st = [(0.178, 0), (0.178, 0.0095), (0.196, 0.011), (0.199, 0.017), (0.210, 0.024), (0.226, 0.026), (0.242, 0.018), (0.250, 0.007), (0.251, 0)]
    for h, r in st:
        for j in range(16):
            a = 2 * pi * j / 16
            v.append((x + sc * r * cos(a), y + sc * r * sin(a), z + sc * h))
    for i in range(len(st) - 1):
        for j in range(16):
            e = (j + 1) % 16
            f.append((i * 16 + j, i * 16 + e, i * 16 + 16 + e, i * 16 + 16 + j))
    mesh("Stopper", L["crystal"], v, f)


def ashtray(x, y, z, r=0.062, cigar=True):
    L = LIB
    n = 72
    rows = [(0, 0), (0, r * 0.86), (0.004, r * 0.96), (0.026, r), (0.032, r * 0.97), (0.032, r * 0.78), (0.014, r * 0.62), (0.011, r * 0.4), (0.011, 0)]
    v, f = [], []
    for q, (h, rr) in enumerate(rows):
        for j in range(n):
            a = 2 * pi * j / n
            hh = h
            if q in (4, 5):
                d = min(abs((a - c + pi) % (2 * pi) - pi) for c in (0.5, 0.5 + 2.1, 0.5 + 4.2))
                hh = h - 0.011 * exp(-((d / 0.15) ** 4))
            k = 1 - (0.05 * abs(sin(a * 12)) if q in (2, 3) else 0)
            v.append((x + rr * k * cos(a), y + rr * k * sin(a), z + hh))
    for i in range(len(rows) - 1):
        for j in range(n):
            e = (j + 1) % n
            f.append((i * n + j, i * n + e, i * n + n + e, i * n + n + j))
    mesh("Ashtray", L["crystal"], v, f, smooth=True)
    if cigar:
        kit.group = "Cigar"
        leaf = LIB.get("cigar leaf") or LIB.setdefault("cigar leaf", M("cigar leaf", c="5b3520", key="fabric_leather_01", rep=0.06, grain=1.2, r=(0.5, 0.75), bump=1.0))
        ash = LIB.get("ash") or LIB.setdefault("ash", M("ash", c="8f8c88", rough=0.95, fine=0.003))
        d = Vector((cos(0.5), sin(0.5), 0.13)).normalized()
        c = Vector((x, y, z + 0.021)) - d * 0.012
        pipe(ash, [c - d * 0.012, c + d * 0.006], [0.0080, 0.0086], 18)
        pipe(leaf, [c + d * 0.006, c + d * 0.02, c + d * 0.10, c + d * 0.122, c + d * 0.13], [0.0088, 0.0092, 0.0092, 0.0078, 0.003], 20)
        pipe(L["burgundy hide"], [c + d * 0.078, c + d * 0.096], 0.0095, 20)
        pipe(L["gold foil"], [c + d * 0.0768, c + d * 0.0784], 0.0096, 20)
        pipe(L["gold foil"], [c + d * 0.0956, c + d * 0.0972], 0.0096, 20)


def fountain_pen(p, q, r=0.0062, cap=True, body="enamel"):
    """Перьевая ручка от пера p к торцу q."""
    L = LIB
    kit.group = "Pen"
    p, q = Vector(p), Vector(q)
    d = (q - p).normalized()
    ln = (q - p).length
    at = lambda t: p + d * (t * ln)
    pipe(L["gold foil"], [at(0), at(0.03), at(0.10), at(0.155)], [0.0003, 0.0016, 0.0036, 0.0034], 16)
    pipe(L[body], [at(0.13), at(0.16), at(0.34)], [0.0042, 0.0048, 0.0056], 20)
    pipe(L["brass polished"], [at(0.34), at(0.355)], 0.0060, 20)
    pipe(L[body], [at(0.355), at(0.60), at(0.92), at(0.99), at(1.0)], [0.0062, 0.0066, 0.0058, 0.0040, 0.0012], 22)
    for t in (0.60, 0.625, 0.95):
        pipe(L["brass polished"], [at(t), at(t + 0.010)], 0.0069 if t < 0.9 else 0.0057, 20)


def nameplate(x, y, z, t1, t2, w=0.27, h=0.066, a=0.0):
    """Латунная табличка с чернёной гравировкой в подставке."""
    L = LIB
    kit.group = "Nameplate"
    tilt = radians(24)
    ca, sa = cos(a), sin(a)

    def T(px, py, pz):
        return (x + px * ca - py * sa, y + px * sa + py * ca, z + pz)

    prof = [(-0.034, 0), (0.030, 0), (0.030, 0.010), (0.012, 0.018), (0.004, 0.020), (-0.030, 0.012)]
    vs = [T(k * (w / 2 + 0.012), py, pz) for k in (-1, 1) for py, pz in prof]
    n = len(prof)
    fs = [(i, (i + 1) % n, (i + 1) % n + n, i + n) for i in range(n)] + [tuple(range(n - 1, -1, -1)), tuple(range(n, 2 * n))]
    poly(L["rosewood"], vs, fs, 0.0018)
    up = Vector((0, sin(tilt), cos(tilt)))
    no = Vector((0, -cos(tilt), sin(tilt)))
    o = Vector((0, -0.012, 0.013))

    def F(px, k, out_=0.0):
        p = o + up * k + no * out_
        return T(px, p.y, p.z)

    def slab(m, x0, x1, k0, k1, a0, a1, r):
        v = [F(px, k, q) for q in (a0, a1) for px, k in ((x0, k0), (x1, k0), (x1, k1), (x0, k1))]
        poly(m, v, [(3, 2, 1, 0), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)], r)

    slab(L["brass"], -w / 2, w / 2, 0, h, -0.004, 0, 0.0012)
    slab(L["enamel"], -w / 2 + 0.007, w / 2 - 0.007, 0.007, h - 0.007, -0.001, 0.0006, 0.0004)
    slab(L["brass polished"], -w / 2 + 0.010, w / 2 - 0.010, 0.0098, 0.0104, 0.0002, 0.0009, 0)
    slab(L["brass polished"], -w / 2 + 0.010, w / 2 - 0.010, h - 0.0104, h - 0.0098, 0.0002, 0.0009, 0)
    for k in (-1, 1):
        bead(L["brass polished"], *F(k * (w / 2 - 0.016), h / 2, 0.0008), 0.0024)
    rot = (pi / 2 - tilt, 0, a)
    text(t1, L["gold foil"], F(0, h * 0.60, 0.0007), 0.0285, rot, ext=0.0004, bev=0.00018, space=1.08, width=w - 0.05)
    text(t2, L["gold foil"], F(0, h * 0.27, 0.0007), 0.0118, rot, "PT_Sans-Web-Bold.ttf", ext=0.0003, space=1.25, width=w - 0.06)


def book(x, y, z, w, d, h, m, bands=True, title=None, gilt="gilt edges"):
    """Том в коже: переплёт, обрез, бинты на корешке, тиснение. Корешок смотрит на зрителя."""
    L = LIB
    c = 0.0024
    box(L[gilt], x, y + 0.004, z + h / 2, w - 2 * c, d - 0.008, h - 0.008, 0.0006)
    for k in (-1, 1):
        box(m, x + k * (w / 2 - c / 2), y, z + h / 2, c, d, h, 0.0007)
    n = 8
    v, f = [], []
    for hh in (0, h):
        for i in range(n + 1):
            a = pi * i / n
            v.append((x - w / 2 * cos(a), y - d / 2 - 0.0055 * sin(a), z + hh))
    for i in range(n):
        f.append((i, i + 1, i + n + 2, i + n + 1))
    f += [tuple(range(n, -1, -1)), tuple(range(n + 1, 2 * n + 2))]
    poly(m, v, f, 0.0005, True)
    if bands:
        for k in (0.14, 0.30, 0.46, 0.62, 0.78):
            p = [(x - (w / 2 + 0.0004) * cos(pi * i / 8), y - d / 2 - 0.0062 * sin(pi * i / 8), z + h * k) for i in range(9)]
            pipe(m, p, 0.0022, 8)
            for e in (-0.0052, 0.0052):
                pipe(L["gold foil"], [(a, b - 0.0002, q + e) for a, b, q in p], 0.0004, 6)
    if title:
        text(title, L["gold foil"], (x, y - d / 2 - 0.0062, z + h * 0.70), min(0.011, w * 0.33), (pi / 2, 0, 0), ext=0.00015, width=w * 0.8)


def shelf_books(x0, x1, y, z, hmax, mats, seed=1, depth=0.19):
    r = random.Random(seed)
    x = x0
    kit.group = "Books"
    while x < x1 - 0.02:
        n = r.choice([1, 1, 2, 3, 4])
        m = r.choice(mats)
        h = r.uniform(0.70, 0.93) * hmax
        w = r.uniform(0.026, 0.05)
        d = depth * r.uniform(0.86, 1)
        t = r.choice(["I", "II", "III", "IV", "V", "VI", "VII"])
        for i in range(n):
            if x + w > x1:
                return x
            book(x + w / 2, y - depth / 2 + d / 2 + 0.004, z, w - 0.0008, d, h, LIB[m], r.random() < 0.8, t if n > 1 else None)
            x += w
        if r.random() < 0.12:
            x += r.uniform(0.012, 0.05)
    return x


def curtain(name, m, x0, x1, y, z0, z1, folds, deep=0.055, gather=None, seed=2):
    """Тяжёлая портьера. gather = (высота, доля ширины, край) — подхват шнуром."""
    r = random.Random(seed)
    ph = [r.uniform(0, 6.28) for _ in range(4)]
    wd = x1 - x0

    def fn(u, v):
        z = z0 + (z1 - z0) * v
        k = 1.0
        off = 0.0
        if gather:
            gz, gk, side = gather
            t = exp(-(((z - gz) / 0.33) ** 2)) if z > gz else exp(-(((z - gz) / 0.55) ** 2))
            k = 1 - (1 - gk) * t
            off = (1 - k) * wd * (0 if side < 0 else 1)
        a = u * folds * 2 * pi + ph[0] + 0.5 * sin(3 * v + ph[1])
        f = sin(a) + 0.28 * sin(2 * a + ph[2] + 2 * v) + 0.12 * sin(5 * a + ph[3])
        amp = deep * (0.55 + 0.45 * (1 - v)) * (0.55 + 0.45 * k)
        return (x0 + off + u * wd * k + 0.010 * cos(a), y - amp * f, z)

    return sheet(name, m, fn, folds * 26, 90, wd * 2.1, z1 - z0)


def rope(m, x0, x1, y, z, r=0.007):
    for k in (0, 1):
        pts = []
        for i in range(80):
            t = i / 79
            a = t * 60 + k * pi
            px = x0 + (x1 - x0) * t
            pz = z - 0.05 * sin(pi * t) * 1.0
            pts.append((px, y - 0.075 * sin(pi * t) + r * 0.6 * cos(a), pz + r * 0.6 * sin(a)))
        pipe(m, pts, r * 0.62, 8)


def paper_stack(x, y, z, a=0.0, n=4, w=0.210, h=0.297, m="paper", image=None, name="Sheets"):
    """Листы А4 чуть вразнобой. image печатается на верхнем листе."""
    r = random.Random(5)
    top = z
    for k in range(n):
        aa = a + r.uniform(-0.012, 0.012) * (k < n - 1)
        ox, oy = r.uniform(-0.0012, 0.0012), r.uniform(-0.0012, 0.0012)

        def fn(u, v, aa=aa, ox=ox, oy=oy, k=k):
            px, py = (u - 0.5) * w, (v - 0.5) * h
            lift = 0.0016 * (abs(2 * u - 1) ** 6) * (abs(2 * v - 1) ** 4) * (k + 1) / n
            return (x + ox + px * cos(aa) - py * sin(aa), y + oy + px * sin(aa) + py * cos(aa), z + 0.0004 * (k + 1) + lift)

        last = k == n - 1
        mt = LIB[m]
        if last and image:
            mt = M(name + " print", c="efe7d6", key="rough_linen", rep=0.12, grain=0.12, r=(0.7, 0.88), bump=0.08, spec=0.2, image=image)
        sheet(name, mt, fn, 24, 30, w, h, img=last and bool(image))
        top = z + 0.0004 * (k + 1)
    return top


def folder(x, y, z, a=0.0, title=None, m="burgundy hide", w=0.245, h=0.335, sub=None):
    """Папка с тиснением и латунными уголками."""
    L = LIB
    kit.group = "Folder"
    ca, sa = cos(a), sin(a)
    T = lambda px, py: (x + px * ca - py * sa, y + px * sa + py * ca)
    box(L[m], x, y, z + 0.0014, w, h, 0.0028, 0.0012, a)
    t = z + 0.0028
    box(L["page edges"], x, y, t + 0.002, w - 0.012, h - 0.010, 0.004, 0.0004, a)
    t += 0.004
    box(L[m], x, y, t + 0.0014, w, h, 0.0028, 0.0012, a)
    t += 0.0028
    for g, k in ((0.012, 0.0006), (0.0145, 0.0003)):
        pts = [T(px * (w / 2 - g), py * (h / 2 - g)) for px, py in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
        pipe(L["gold foil"], [(px, py, t + 0.0001) for px, py in pts], k, 6, True)
    for px in (-1, 1):
        for py in (-1, 1):
            c = T(px * (w / 2 - 0.006), py * (h / 2 - 0.006))
            box(L["brass polished"], *c, t - 0.0046, 0.014, 0.014, 0.0102, 0.0012, a)
    if title:
        c = T(0, h * 0.13)
        text(title, L["gold foil"], (*c, t + 0.0001), 0.030, (0, 0, a), "Oranienbaum-Regular.ttf", ext=0.00012, space=1.06, width=w - 0.05)
    if sub:
        c = T(0, h * 0.065)
        text(sub, L["gold foil"], (*c, t + 0.0001), 0.0105, (0, 0, a), "PT_Sans-Web-Bold.ttf", ext=0.0001, space=1.3, width=w - 0.07)
    return t


def marble(name, base="0c0d10", vein="b9b2a8", scale=1.6, rough=0.08, warp=1.8, thin=0.035, coat=0.5):
    """Полированный мрамор с прожилками, рисунок процедурный."""
    m = M(name, c=base, rough=rough, coat=coat, coatr=0.03)
    nt = m.node_tree
    n, L = nt.nodes, nt.links.new
    co = n.new("ShaderNodeTexCoord")
    a = n.new("ShaderNodeTexNoise")
    a.inputs["Scale"].default_value = scale
    a.inputs["Detail"].default_value = 8
    a.inputs["Roughness"].default_value = 0.62
    a.inputs["Distortion"].default_value = warp
    L(co.outputs["Object"], a.inputs[0])
    s1 = n.new("ShaderNodeMath"); s1.operation = "SUBTRACT"; s1.inputs[1].default_value = 0.5
    ab = n.new("ShaderNodeMath"); ab.operation = "ABSOLUTE"
    r = n.new("ShaderNodeMapRange")
    r.inputs[1].default_value = 0.0; r.inputs[2].default_value = thin; r.inputs[3].default_value = 1; r.inputs[4].default_value = 0
    L(a.outputs[0], s1.inputs[0]); L(s1.outputs[0], ab.inputs[0]); L(ab.outputs[0], r.inputs[0])
    b = n.new("ShaderNodeTexNoise")
    b.inputs["Scale"].default_value = scale * 0.8
    b.inputs["Detail"].default_value = 4
    L(co.outputs["Object"], b.inputs[0])
    k = n.new("ShaderNodeMapRange"); k.inputs[1].default_value = 0.42; k.inputs[2].default_value = 0.72
    L(b.outputs[0], k.inputs[0])
    mu = n.new("ShaderNodeMath"); mu.operation = "MULTIPLY"
    L(r.outputs[0], mu.inputs[0]); L(k.outputs[0], mu.inputs[1])
    mx = n.new("ShaderNodeMix"); mx.data_type = "RGBA"
    mx.inputs[6].default_value = (*lin(base), 1); mx.inputs[7].default_value = (*lin(vein), 1)
    L(mu.outputs[0], mx.inputs[0]); L(mx.outputs[2], n["Principled BSDF"].inputs["Base Color"])
    return m


def ribbed_chair(x, y, seat=0.47, top=1.24, w=0.60, m="black hide", ribs=11):
    """Современное кресло: горизонтальные валики, полированная рама."""
    L = LIB
    kit.group = "Ribbed chair"
    hh = top - seat

    def fn(u, v):
        k = 2 * u - 1
        half = w / 2 * (0.95 + 0.05 * sin(pi * v))
        t = v * ribs
        q = abs(sin(pi * t)) ** 0.62
        ed = min(1, (1 - abs(k)) / 0.06) ** 0.5
        wr = 0.0012 * sin(37 * u + 5 * floor(t)) * sin(pi * u)
        out_ = 0.024 * q * ed + wr
        c = 0.045 * k * k
        return (x + k * half, y - c + 0.13 * v * v - out_, seat + hh * v + 0.0 * q)

    sheet("Ribs", L[m], fn, 90, ribs * 16, w, hh)
    for q in (-1, 1):
        pts = []
        for i in range(25):
            v = i / 24
            half = w / 2 * (0.95 + 0.05 * sin(pi * v)) + 0.012
            pts.append((x + q * half, y - 0.045 + 0.13 * v * v + 0.004, seat - 0.02 + (hh + 0.03) * v))
        pipe(L["chrome"], pts, 0.0115, 16)
        a = pts[7]
        pipe(L["chrome"], [(a[0], a[1], a[2]), (a[0] + q * 0.02, a[1] - 0.10, a[2] + 0.02), (a[0] + q * 0.02, a[1] - 0.34, a[2] + 0.02)], 0.011, 14)
        box(L[m], a[0] + q * 0.02, a[1] - 0.24, a[2] + 0.042, 0.05, 0.26, 0.030, 0.012)
    tp = [(x + (2 * i / 20 - 1) * (w / 2 * 0.95 + 0.012), y + 0.13 - 0.045 * (2 * i / 20 - 1) ** 2 + 0.004, top + 0.010 + 0.012 * (1 - (2 * i / 20 - 1) ** 2)) for i in range(21)]
    pipe(L["chrome"], tp, 0.0115, 16)
    box(L[m], x, y - 0.26, seat - 0.04, w - 0.04, 0.50, 0.10, 0.03)
    # Тыльная оболочка, чтобы сквозь спинку не просвечивало окно.
    sheet("Shell", L["gunmetal"], lambda u, v: (x + (2 * u - 1) * w / 2, y - 0.045 * (2 * u - 1) ** 2 + 0.13 * v * v + 0.012, seat + hh * v), 20, 20, w, hh)


def laptop(x, y, z, a=0.0, openness=112):
    """Алюминиевый ноутбук, крышка смотрит на зрителя."""
    L = LIB
    kit.group = "Laptop"
    al = L.get("aluminium") or L.setdefault("aluminium", M("aluminium", c="a9adb2", rough=0.30, metal=1, brushed=(900, 60, 60)))
    ca, sa = cos(a), sin(a)
    T = lambda px, py, pz: (x + px * ca - py * sa, y + px * sa + py * ca, z + pz)
    w, d = 0.325, 0.227
    box(al, *T(0, 0, 0.0075), w, d, 0.011, 0.0045, a)
    box(L["enamel"], *T(0, 0.02, 0.0132), w * 0.86, d * 0.44, 0.0006, 0.0002, a)
    t = radians(openness - 90)
    # Крышка на петле у ближнего к зрителю края.
    vs = []
    for th in (0, 0.0055):
        for px, k in ((-w / 2, 0.004), (w / 2, 0.004), (w / 2, d - 0.004), (-w / 2, d - 0.004)):
            vs.append(T(px, -d / 2 + 0.004 - k * sin(t) - th * cos(t), 0.014 + k * cos(t) - th * sin(t)))
    poly(al, vs, [(0, 1, 2, 3), (7, 6, 5, 4), (0, 4, 5, 1), (1, 5, 6, 2), (2, 6, 7, 3), (3, 7, 4, 0)], 0.0024)
    k = d * 0.53
    c = Vector(T(0, -d / 2 + 0.004 - k * sin(t) - 0.0057 * cos(t), 0.014 + k * cos(t) - 0.0057 * sin(t)))
    n = Vector((sa * cos(t), -ca * cos(t), -sin(t)))
    ux = Vector((ca, sa, 0))
    uy = n.cross(ux)
    em = glowing("Emblem", "eef6ff", 2.2)
    vs = [tuple(c + ux * 0.017 * cos(i * pi / 24) + uy * 0.017 * sin(i * pi / 24)) for i in range(48)]
    vs += [tuple(c + ux * 0.0095 * cos(i * pi / 24) + uy * 0.0095 * sin(i * pi / 24)) for i in range(48)]
    o = mesh("Emblem", em, vs, [(i, (i + 1) % 48, (i + 1) % 48 + 48, i + 48) for i in range(48)])
    o.lightgroup = lg("lamp")
    for i in range(3):
        box(L["enamel"], *T(-w / 2 - 0.0001, -0.02 + i * 0.022, 0.0075), 0.0012, 0.010, 0.0042, 0.0003, a)


def espresso(x, y, z):
    L = LIB
    kit.group = "Espresso"
    pc = L.get("porcelain") or L.setdefault("porcelain", M("porcelain", c="ece8e0", rough=0.10, coat=0.8, coatr=0.02, sss=0.1))
    cf = L.get("coffee") or L.setdefault("coffee", M("coffee", c="3a1c0b", rough=0.12, fine=0.004, coat=0.6))
    lathe(pc, x, y, z, [(0, 0), (0, 0.036), (0.003, 0.038), (0.005, 0.045), (0.010, 0.060), (0.0125, 0.0635), (0.0135, 0.0625), (0.010, 0.050), (0.0068, 0.034), (0.0062, 0.026), (0.0045, 0.025), (0.0045, 0)], 72)
    k = z + 0.0045
    lathe(pc, x, y, k, [(0, 0), (0, 0.020), (0.004, 0.0215), (0.010, 0.027), (0.026, 0.0335), (0.052, 0.0365), (0.0535, 0.0360), (0.0525, 0.0345), (0.028, 0.0312), (0.012, 0.024), (0.008, 0.012), (0.0078, 0)], 72)
    lathe(cf, x, y, k, [(0.0440, 0.0335), (0.0445, 0.028), (0.0444, 0)], 48)
    pts = [(x + 0.035 + 0.021 * sin(pi * i / 10), y - 0.0, k + 0.014 + 0.030 * i / 10) for i in range(11)]
    pipe(pc, pts, 0.0036, 12)
    pipe(L["chrome"], [(x - 0.052, y - 0.020, z + 0.016), (x - 0.02, y - 0.048, z + 0.0145), (x + 0.018, y - 0.056, z + 0.014)], [0.0022, 0.0014, 0.0016], 10)
    lathe(L["chrome"], x + 0.027, y - 0.058, z + 0.0125, [(0, 0.004), (0.001, 0.0075), (0.002, 0.004), (0.0022, 0)], 20, 1.5, 1.0)


def phone(x, y, z, a=0.0, screen=None, glow_=1.4, up=True):
    """iPhone 4S: стекло с двух сторон, стальной ободок, круглая кнопка. Год 2011–2012."""
    L = LIB
    kit.group = "Phone"
    w, h, d = 0.0586, 0.1152, 0.0093
    ca, sa = cos(a), sin(a)
    T = lambda px, py: (x + px * ca - py * sa, y + px * sa + py * ca)
    fg = L.get("phone glass") or L.setdefault("phone glass", M("phone glass", c="050507", rough=0.03, coat=1, coatr=0.01, smudge=0.05))
    box(fg, *T(0, 0), z + 0.0012, w - 0.002, h - 0.002, 0.0022, 0.0009, a)
    box(L["steel"], *T(0, 0), z + d / 2, w, h, d - 0.0036, 0.0016, a)
    box(fg, *T(0, 0), z + d - 0.0011, w - 0.002, h - 0.002, 0.0022, 0.0009, a)
    t = z + d + 0.00002
    if screen:
        sc = M("phone screen", image=screen, emit=glow_)
        pw, ph = 0.0493, 0.0740
        p = [(*T(-pw / 2, -ph / 2 + 0.0003), t), (*T(pw / 2, -ph / 2 + 0.0003), t), (*T(pw / 2, ph / 2 + 0.0003), t), (*T(-pw / 2, ph / 2 + 0.0003), t)]
        o = card("Screen", sc, p)
        o.lightgroup = lg("screen")
    c = T(0, -h / 2 + 0.0095)
    lathe(L["gunmetal"], *c, t - 0.0002, [(0.0004, 0.0056), (0.0004, 0.0052), (0, 0.0050), (0, 0)], 40)
    box(L["gunmetal"], *T(0, -h / 2 + 0.0095), t + 0.00005, 0.0036, 0.0036, 0.0001, 0, a)
    box(L["steel"], *T(0, h / 2 - 0.0105), t, 0.0105, 0.0016, 0.0003, 0.0001, a)
    lathe(L["enamel"], *T(-0.0105, h / 2 - 0.0105), t - 0.0001, [(0.0002, 0.0016), (0.0002, 0)], 20)
    for k in (0.026, 0.036):
        c = T(-w / 2 - 0.0004, h / 2 - k)
        lathe(L["chrome"], c[0], c[1], z + d / 2 - 0.0022, [(0, 0), (0, 0.0018), (0.0044, 0.0018), (0.0044, 0)], 16)
    return [T(-0.0493 / 2, 0.0373), T(0.0493 / 2, 0.0373), T(0.0493 / 2, -0.0367), T(-0.0493 / 2, -0.0367)], t


def aviators(x, y, z, a=0.0):
    L = LIB
    kit.group = "Aviators"
    ln = L.get("lens") or L.setdefault("lens", glass("lens", "3a2f22", 0.0, 1.5))
    ca, sa = cos(a), sin(a)
    T = lambda px, py, pz: (x + px * ca - py * sa, y + px * sa + py * ca, z + pz)
    for q in (-1, 1):
        out_ = []
        for i in range(48):
            t = 2 * pi * i / 48
            rx = 0.0265 + 0.0035 * sin(t) + 0.0018 * cos(t)
            rz = 0.0235 + 0.003 * cos(t)
            out_.append((q * (0.0345 + rx * cos(t)), 0.004 * abs(cos(t)), 0.0265 + rz * sin(t) - 0.004 * (cos(t) > 0) * abs(sin(t))))
        pts = [T(px, py, pz) for px, py, pz in out_]
        pipe(L["brass polished"], pts, 0.0009, 8, True)
        c = T(q * 0.0345, 0.001, 0.0265)
        mesh("Lens", ln, [c] + pts, [(0, i + 1, (i + 1) % 48 + 1) for i in range(48)], smooth=True)
        pipe(L["brass polished"], [T(q * 0.063, 0.004, 0.036), T(q * 0.067, 0.012, 0.036), T(q * 0.066, 0.06, 0.032), T(q * 0.060, 0.115, 0.014), T(q * 0.057, 0.135, 0.002)], 0.0010, 8)
    pipe(L["brass polished"], [T(-0.009, 0, 0.034), T(0, -0.002, 0.036), T(0.009, 0, 0.034)], 0.0010, 8)
    pipe(L["brass polished"], [T(-0.016, 0, 0.047), T(0, -0.001, 0.049), T(0.016, 0, 0.047)], 0.0009, 8)


def steel_plate(x, y, z, t1, t2, w=0.25, h=0.062, a=0.0):
    """Современная табличка: сталь, чёрная гравировка."""
    L = LIB
    kit.group = "Steel plate"
    tilt = radians(18)
    ca, sa = cos(a), sin(a)
    T = lambda px, py, pz: (x + px * ca - py * sa, y + px * sa + py * ca, z + pz)
    F = lambda px, k, o=0.0: T(px, -0.004 + k * sin(tilt) - o * cos(tilt), 0.004 + k * cos(tilt) + o * sin(tilt))
    box(L["gunmetal"], *T(0, 0.012, 0.005), w * 0.9, 0.05, 0.010, 0.002, a)
    v = [F(px, k, o) for o in (-0.004, 0) for px, k in ((-w / 2, 0), (w / 2, 0), (w / 2, h), (-w / 2, h))]
    poly(L["satin plate"], v, [(3, 2, 1, 0), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)], 0.001)
    rot = (pi / 2 - tilt, 0, a)
    text(t1, L["ink"], F(0, h * 0.62, 0.0002), 0.026, rot, "PT_Sans-Web-Bold.ttf", ext=0.0002, space=1.12, width=w - 0.04)
    text(t2, L["ink"], F(0, h * 0.26, 0.0002), 0.0108, rot, "PT_Sans-Web-Bold.ttf", ext=0.0002, space=1.18, width=w - 0.04)

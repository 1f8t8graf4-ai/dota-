"""«Завтра», кадр 3: нога на газу и спидометр. Два окна в одном кадре: сверху стрелка, снизу ботинок."""
from z1 import *
import rooms
from go import Layer

_A = {}
FACE = mat2("ffffff", "ffffff", "5a5a7a", "060812", "ffffff", "ffffff", emit=1, tex=1, line=0.5, hiw=0)
BEZ = mat2("f6f8ff", "a8b4d8", "343c66", "0c1024", "ffffff", "8fb0ea", hard=0, line=0.5, hiw=0.9, ref=0.45)
DASH = mat2("3c3a5e", "221f3a", "0e0c1c", "050409", "9a8ac0", "38406e", hard=0, line=0.5, hiw=0.35)
NEED = lum("ff3a34", 0.9)
HUBM = mat2("5a5a7c", "2a2a42", "10101e", "05050a", "d8dcff", "5a6aa8", hard=0, line=0.6, hiw=0.9)
SHOEM = mat2("ffffff", "dcd6e4", "54486e", "05040a", "ffe4c4", "7a6aa4", hard=0, tex=1, line=0.75, hiw=0.75)
SOLEM = mat2("6a4a3c", "3c2a2a", "1a1218", "070508", "d8a878", "4a3a50", hard=0, line=0.7, hiw=0.4)
WELT = mat2("e0a468", "a06a44", "4a2c30", "1a0e14", "ffe0b0", "8a5a5c", hard=0, line=0.4, hiw=0.4)
CLOTH = mat2("ffffff", "dfe0f0", "4c4a78", "070a1c", "cfe0ff", "6a88d0", hard=0, tex=1, line=0.75, hiw=0.25)
SOCK = mat2("3a3448", "221e2e", "100e18", "050408", "6a6284", "302c44", hard=0, line=0.5, hiw=0.1)
PEDAL = mat2("eef2ff", "a2acc8", "3a4164", "0e1224", "ffffff", "8fa8e0", hard=0, line=0.8, hiw=0.9, ref=0.25)
RIBM = mat2("363850", "1e1e30", "0b0b16", "040406", "6a6a90", "28304e", hard=0, line=0.6, hiw=0.5)
MATM = mat2("4a4c74", "2c2e4c", "121428", "05060c", "6c78a8", "2e3a62", hard=0, line=0.35, hiw=0.15)
WALLM = mat2("46406e", "2a2548", "110f22", "040408", "6a64a0", "2a3054", hard=0, line=0.4, hiw=0.1)
SPD = 260.0
ang = lambda v: 222.0 - 264.0 * v / SPD  # градусы: 0 внизу слева


def face(c, small=0):
    """Циферблат 1000 × 1000."""
    c.translate(500, 500)
    c.drawCircle(0, 0, 500, pt("05060e"))
    c.drawCircle(0, 0, 492, pt(sh=rad(0, -40, 520, ["232a5a", "141838", "080a1a"], [0, 0.62, 1])))
    if small:
        lab_ = (("E", 210), ("½", 90), ("F", -30)) if small == 1 else (("50", 210), ("90", 90), ("130", -30))
        for i in range(13):
            a = math.radians(-(210 - i * 20))
            c.drawLine(410 * cos(a), 410 * sin(a), (330 if i % 6 == 0 else 366) * cos(a), (330 if i % 6 == 0 else 366) * sin(a), pt("ff4a3c" if (small == 1 and i < 2 or small == 2 and i > 10) else "eaf0ff", 1, 16 if i % 6 == 0 else 9, cap=False))
        for s, a in lab_:
            a = math.radians(-a)
            lab(c, s, 236 * cos(a), 236 * sin(a), 86, BOLD(), pt("eaf0ff"))
        return
    c.drawCircle(0, 0, 330, pt("5a78ff", 0.10, 60, blur=26))
    for v in range(0, 261, 5):
        a = math.radians(-ang(v))
        big, mid = v % 20 == 0, v % 10 == 0
        r1 = 452
        r0 = 384 if big else 408 if mid else 428
        c.drawLine(r0 * cos(a), r0 * sin(a), r1 * cos(a), r1 * sin(a), pt("ff4a3c" if v >= 200 else "f2f5ff", 1, 13 if big else 8 if mid else 4.5, cap=False))
        if big:
            lab(c, str(v), 326 * cos(a), 326 * sin(a), 37, BOLD(), pt("ff7a64" if v >= 200 else "f2f5ff"))
    lab(c, "км/ч", 0, 118, 34, BOLD(), pt("9aa8e0"))
    c.drawPath(rr(-150, 214, 300, 92, 16), pt("0a1024"))
    c.drawPath(rr(-150, 214, 300, 92, 16), pt("3a4a8c", 1, 4))
    lab(c, "D", -104, 260, 44, BOLD(), pt("ffd06a"))
    lab(c, "00:47", 40, 260, 42, BOLD(), pt("9fd4ff"))


def shoed(c):
    """Развёртка ботинка: вдоль 300 (носок справа), поперёк 180° (90 — верх)."""
    c.drawRect(skia.Rect.MakeLTRB(-5, -5, 305, 185), pt(sh=lin(0, 0, 0, 180, ["14101c", "2c2438", "4a3c54", "2c2438", "14101c"], [0, 0.28, 0.5, 0.72, 1])))
    for s in (1, -1):
        c.save()
        if s < 0:
            c.translate(0, 180)
            c.scale(1, -1)
        c.drawPath(kit.curve([(212, 92), (206, 60), (196, 30), (192, -6)]), pt("08060c", 1, 2.0))  # шов носка
        c.drawPath(kit.curve([(214.5, 92), (208.5, 60), (198.5, 30), (194.5, -6)]), pt("8a7492", 0.8, 0.9))
        for i in range(17):
            y = 88 - i * 5.4
            c.drawCircle(204.5 - (90 - y) ** 2 / 560, y, 0.9, pt("d8b48a", 0.9))
        c.drawPath(kit.curve([(120, 66), (150, 62), (172, 70), (176, 92)]), pt("08060c", 1, 1.8))  # союзка под шнурками
        c.drawPath(kit.curve([(118, 64), (150, 60), (174, 68), (178.5, 92)]), pt("8a7492", 0.7, 0.8))
        c.drawPath(kit.curve([(56, 70), (66, 44), (62, 20), (52, -6)]), pt("08060c", 0.95, 1.7))  # задник
        c.drawPath(kit.curve([(58, 70), (68, 44), (64, 20), (54, -6)]), pt("8a7492", 0.6, 0.8))
        c.drawPath(L.taper([(222, 58), (250, 50), (276, 58)], [0.4, 9, 0.6], 16), pt("ffd9b0", 0.42, blur=2.2))  # блики
        c.drawPath(L.taper([(226, 62), (250, 56), (270, 61)], [0.2, 3.4, 0.2], 16), pt("fff2dc", 0.95))
        c.drawPath(L.taper([(74, 44), (110, 36), (160, 40)], [0.4, 7, 0.4], 16), pt("b6a2cc", 0.40, blur=2.5))
        c.drawPath(L.taper([(186, 30), (214, 22), (262, 26)], [0.3, 5, 0.3], 16), pt("8aa4ff", 0.35, blur=1.6))
        for i in range(5):  # заломы на сгибе
            x = 178 + i * 4.6
            c.drawPath(L.taper([(x, 78), (x + 5, 56), (x + 1, 36)], [0.1, 1.3, 0.1], 12), pt("08060c", 0.65))
            c.drawPath(L.taper([(x + 1.6, 78), (x + 6.6, 56), (x + 2.6, 36)], [0.1, 0.8, 0.1], 12), pt("a892b8", 0.55))
        c.restore()
    c.drawPath(kit.curve([(118, 90 - 12), (150, 90 - 9), (172, 90), (150, 90 + 9), (118, 90 + 12)], True), pt("120e1a"))  # язычок
    for i in range(5):
        x = 126 + i * 10.2
        c.drawLine(x, 68, x + 7, 112, pt("050408", 1, 3.6))
        c.drawLine(x, 68, x + 7, 112, pt("6a5c80", 1, 2.0))
        c.drawLine(x + 7, 68, x, 112, pt("050408", 1, 3.6))
        c.drawLine(x + 7, 68, x, 112, pt("8a7aa0", 1, 2.0))


def clothd(c):
    """Штанина 600 × 700: обход × высота (низ — внизу листа)."""
    c.drawRect(skia.Rect.MakeLTRB(-5, -5, 605, 705), pt(sh=lin(0, 0, 0, 700, ["1d2744", "222e50", "182038"])))
    q = rnd(5)
    for i in range(34):
        x, y = q.uniform(0, 600), 700 * (1 - q.random() ** 1.7 * 0.95)
        w, d = q.uniform(60, 190), q.uniform(-40, 40)
        P = [(x - w / 2, y + d * 0.4), (x, y - q.uniform(6, 24)), (x + w / 2, y - d * 0.4)]
        L.stroke(c, P, [0.3, q.uniform(6, 13), 0.3], "0c1226", 0.60)
        L.stroke(c, [(a, b - 9) for a, b in P], [0.3, q.uniform(4, 8), 0.3], "5a74b0", 0.42)
    for x in (150, 450):  # стрелка
        c.drawLine(x, -5, x, 705, pt("0a1022", 0.8, 4))
        c.drawLine(x + 5, -5, x + 5, 705, pt("5f7ab8", 0.40, 3))
    c.drawRect(skia.Rect.MakeXYWH(0, 676, 600, 4), pt("121a38", 0.8))


def place():
    if "pl" in _A:
        return _A["pl"], _A["tx"]
    import desk
    from r5 import Place

    tx = Tex(3400, 2900)
    tx.add("face", 1000, 1000, face, 1.3)
    tx.add("f1", 1000, 1000, lambda c: face(c, 1), 0.6)
    tx.add("f2", 1000, 1000, lambda c: face(c, 2), 0.6)
    tx.add("shoe", 300, 180, shoed, 5.0)
    tx.add("cloth", 600, 700, clothd, 1.0)
    sk, skp = desk.plainsky("100e22", "1e1c3a")
    a = tx.done()
    P = lambda l, dk: Place(a, np.full((8, 8, 3), 24, "u1"), (-5, 5, 1.0), sk, skp, L=l, fog=(24, 24, 54, 60.0, 90.0, 1, 1))
    _A["pl"], _A["tx"] = (P((-0.40, -0.62, 0.68), 0), P((0.45, 0.30, 0.84), 0)), tx
    return _A["pl"], tx


# ------------------------------------------------------------ приборы: щиток в плоскости xz, лицом в −y
def dash(tx):
    if "d" in _A:
        return _A["d"]
    g = Geo()
    for x, z, r, nm in ((0, 0, 0.080, "face"), (-0.158, -0.012, 0.050, "f1"), (0.158, -0.012, 0.050, "f2")):
        M = T_(x, 0, z) @ R_("x", 90)
        a = np.linspace(0, 2 * pi, 73)[:-1]
        X0, Y0, K, w, h = tx.r[nm]
        V = np.concatenate([[[x, 0.006, z]], np.stack([x + r * np.cos(a), np.full(72, 0.006), z + r * np.sin(a)], 1)])
        U = np.concatenate([[[X0 + 500 * K, Y0 + 500 * K]], np.stack([X0 + (500 + 498 * np.cos(a)) * K, Y0 + (500 - 498 * np.sin(a)) * K], 1)])
        g.o = 10
        g.add(V, np.array([[0, i + 1, (i + 1) % 72 + 1] for i in range(72)]), FACE, (0, -1, 0), U)
        g.o = 11
        g.lathe([(r * 0.985, -0.006), (r * 0.99, 0.004), (r * 1.03, 0.015), (r * 1.085, 0.019), (r * 1.13, 0.015), (r * 1.15, 0.0), (r * 1.15, -0.01)], BEZ, M, 72)
        g.o = 12
        g.lathe([(r * 1.15, 0.004), (r * 1.21, 0.004), (r * 1.26, -0.004)], DASH, M, 60)
    g.o = 13
    P = np.stack(np.meshgrid(np.linspace(-0.40, 0.40, 9), [0.012], np.linspace(-0.30, 0.20, 7), indexing="ij"), -1)[:, 0]
    wheels.grid(g, P, np.broadcast_to(np.array([0, -1.0, 0]), P.shape), DASH)
    # козырёк со строчкой
    x = np.linspace(-0.34, 0.34, 33)
    zt = 0.112 + 0.022 * np.cos(x / 0.34 * pi / 2) - 0.02 * (np.abs(x) / 0.34) ** 3
    P = np.stack([np.stack([x, np.full(33, y_), zt + dz], -1) for y_, dz in ((0.01, 0.0), (-0.05, 0.004), (-0.10, 0.012), (-0.118, 0.022), (-0.10, 0.034), (-0.02, 0.045))], 1)
    n = np.cross(np.gradient(P, axis=0), np.gradient(P, axis=1))
    n /= np.linalg.norm(n, axis=-1, keepdims=True)
    n = np.where(((P - P.mean((0, 1)))[..., 1:] * n[..., 1:]).sum(-1, keepdims=True) < 0, -n, n)
    g.o = 14
    wheels.grid(g, P, n, DASH)
    for i in range(40):
        q = (i + 0.5) / 40 * 0.66 - 0.33
        z_ = float(np.interp(q, x, zt)) + 0.0135
        g.box((q, -0.1125, z_), (0.0085, 0.0016, 0.0016), WELT)
    _A["d"] = g.done()
    g = Geo()
    t = np.linspace(0, 2 * pi, 65)
    g.tube([(0.196 * cos(q), -0.255, -0.055 + 0.196 * sin(q)) for q in t], 0.0165, DASH, 12)
    for q in range(120):
        a = 2 * pi * q / 120
        g.box((0.196 * cos(a), -0.2718, -0.055 + 0.196 * sin(a)), (0.0052, 0.0014, 0.0014), WELT, None)
    _A["w"] = g.done()
    return _A["d"]


def arcg(v):
    """Дуга скорости из сегментов: от жёлтого к красному."""
    g = Geo()
    n = 66
    for i in range(int(n * min(v, SPD) / SPD)):
        a0, a1 = (math.radians(ang(SPD * (i + q) / n)) for q in (0.04, 0.96))
        r0, r1 = 0.0740, 0.0790
        m = ARCM[min(9, int(i / n * 13))]
        g.face([(r0 * cos(a0), 0.0045, r0 * sin(a0)), (r1 * cos(a0), 0.0045, r1 * sin(a0)), (r1 * cos(a1), 0.0045, r1 * sin(a1)), (r0 * cos(a1), 0.0045, r0 * sin(a1))][::-1], m)
    return g.done() if g.V else None


ARCM = [lum(cmix("ffd84a", "ff2a34", i / 9), 0.75, line=0) for i in range(10)]


def needle(v, M=None, L_=0.062, w=0.0026):
    a = math.radians(ang(v))
    M = (M if M is not None else np.eye(4)) @ T_(0, -0.004, 0) @ R_("y", -math.degrees(a))
    g = Geo()
    g.face([(-0.016, 0, -w * 1.3), (L_, 0, -w * 0.35), (L_, 0, w * 0.35), (-0.016, 0, w * 1.3)], NEED, None, M)
    g.face([(-0.016, 0.0016, -w * 1.3), (L_, 0.0016, -w * 0.35), (L_, 0, -w * 0.35), (-0.016, 0, -w * 1.3)], NEED, None, M)
    g.lathe([(0, 0.0095), (0.0075, 0.0090), (0.0105, 0.0065), (0.0108, 0.0)], HUBM, T_(0, -0.001, 0) @ R_("x", 90), 28)
    return g.done()


# ------------------------------------------------------------ ботинок: пятка в нуле, носок в +y, подошва в z = 0
SH = np.array([(0.000, 0.019, 0.078), (0.006, 0.027, 0.088), (0.024, 0.0345, 0.094), (0.060, 0.0365, 0.098), (0.100, 0.0375, 0.107), (0.128, 0.0405, 0.100), (0.160, 0.0455, 0.082), (0.196, 0.0490, 0.066), (0.230, 0.0480, 0.0555), (0.258, 0.0425, 0.0480), (0.278, 0.0330, 0.0405), (0.290, 0.0205, 0.0330), (0.2955, 0.0080, 0.0260)])


def shoe(tx):
    if "s" in _A:
        return _A["s"]
    from scipy.interpolate import PchipInterpolator

    g = Geo()
    y = np.concatenate([np.linspace(0, 0.03, 8)[:-1], np.linspace(0.03, 0.25, 26)[:-1], np.linspace(0.25, 0.2955, 12)])
    f = PchipInterpolator(SH[:, 0], SH[:, 1:])
    wh = f(y)
    a = np.linspace(0, pi, 33)
    Y_, A_ = np.meshgrid(y, a, indexing="ij")
    w, h = wh[:, :1], wh[:, 1:]
    bend = 0.55 + 0.0 * Y_
    X_ = w * np.sign(np.cos(A_)) * np.abs(np.cos(A_)) ** 0.72
    Z_ = 0.012 + (h - 0.012) * np.sin(A_) ** 0.62
    P = np.stack([-X_, Y_, Z_], -1)
    n = np.cross(np.gradient(P, axis=0), np.gradient(P, axis=1))
    n /= np.maximum(np.linalg.norm(n, axis=-1, keepdims=True), 1e-9)
    if (n[20, 16] @ [0, 0, 1]) < 0:
        n = -n
    x0, y0, k, W_, H_2 = tx.r["shoe"]
    uv = np.stack([x0 + np.clip(Y_ * 1000 / 295.5 * 299, 1, 299) * k, y0 + np.clip(np.degrees(A_), 1, 179) * k], -1)
    g.o = 20
    wheels.grid(g, P, n, SHOEM, uv)
    # подошва, рант, каблук
    e = f(np.linspace(0, 0.2955, 30))[:, 0]
    ys = np.linspace(-0.002, 0.2985, 30)
    out_ = [(-(q + 0.0035), y_) for q, y_ in zip(e, ys)] + [((q + 0.0035), y_) for q, y_ in zip(e[::-1], ys[::-1])]
    for m, z0, z1_, sc in ((WELT, 0.0095, 0.0135, 1.0), (SOLEM, 0.001, 0.0095, 0.985)):
        g.o += 1
        g.loft([(p[0] * sc, p[1], z0) for p in out_][::-1], [(p[0] * sc, p[1], z1_) for p in out_][::-1], m, True, True)
    hl = [p for p in out_ if p[1] < 0.078]
    g.o += 1
    g.loft([(p[0] * 0.95, p[1], -0.021) for p in hl][::-1], [(p[0] * 0.98, p[1], 0.002) for p in hl][::-1], SOLEM, True, True)
    # носок и штанина
    g.o += 1
    g.tube([(0, 0.052, 0.080), (0, 0.044, 0.150)], 0.040, SOCK, 16)
    _A["s"] = g.done()
    return _A["s"]


def leg(tx, A, B_):
    """Штанина от щиколотки A к колену B_."""
    g = Geo()
    u, v = np.linspace(0, 2 * pi, 49), np.linspace(0, 1, 30)
    U, V = np.meshgrid(u, v, indexing="ij")
    A, B_ = np.array(A, "f8"), np.array(B_, "f8")
    d = un(B_ - A)
    s = un(np.cross(d, [1, 0, 0.0]))
    r = 0.056 + 0.022 * V + 0.0045 * np.sin(V * 34 + 1.5 * np.sin(U)) * (1 - V) ** 1.5 + 0.007 * np.exp(-((V - 0.05) / 0.05) ** 2)
    C_ = A + d * (V * np.linalg.norm(B_ - A))[..., None] + s * (0.012 * np.sin(V * 3.0))[..., None]
    P = C_ + np.array([1.0, 0, 0]) * (np.cos(U) * r * 0.92)[..., None] + s * (np.sin(U) * r * 1.10)[..., None]
    n = np.cross(np.gradient(P, axis=0), np.gradient(P, axis=1))
    n /= np.maximum(np.linalg.norm(n, axis=-1, keepdims=True), 1e-9)
    n = np.where((n * (P - C_)).sum(-1, keepdims=True) < 0, -n, n)
    x0, y0, k, W_, H_2 = tx.r["cloth"]
    uv = np.stack([x0 + (U / (2 * pi)) * 598 * k + 1, y0 + (1 - V) * 698 * k + 1], -1)
    g.o = 30
    wheels.grid(g, P, n, CLOTH, uv)
    return g.done()


def well():
    """Ниша для ног: коврик в рёбрах, щит, тормоз, низ панели."""
    if "n" in _A:
        return _A["n"]
    g = Geo()
    g.box((0, 0.10, 0.018), (1.6, 1.3, 0.02), MATM)
    for i in range(34):
        g.box((-0.62 + i * 0.037, 0.02, 0.0300), (0.015, 1.1, 0.007), RIBM, ch=0.002)
    M = T_(0, 0.42, 0.02) @ R_("x", -38)
    g.box((0, 0.0, 0.25), (1.6, 0.03, 0.70), WALLM, M)
    for i in range(9):  # рёбра щита
        g.box((-0.62 + i * 0.155, -0.018, 0.25), (0.028, 0.012, 0.66), WALLM, M, ch=0.004)
    g.box((-0.36, 0.10, 0.10), (0.05, 1.2, 0.36), WALLM, ch=0.02)  # тоннель
    # тормоз
    M = T_(-0.165, 0.265, 0.115) @ R_("x", 62)
    rooms.pillow(g, (0.105, 0.062, 0.016), PEDAL, M, 5)
    for i in range(5):
        g.box((-0.038 + i * 0.019, 0, 0.010), (0.010, 0.046, 0.006), RIBM, M, ch=0.002)
    g.tube([(-0.165, 0.275, 0.12), (-0.165, 0.33, 0.24), (-0.165, 0.33, 0.55)], 0.010, PEDAL, 10)
    _A["n"] = g.done()
    return _A["n"]


def gaspedal(a):
    """Педаль газа на полу: a — угол к полу."""
    if "p" not in _A:
        g = Geo()
        rooms.pillow(g, (0.078, 0.215, 0.012), PEDAL, T_(0, 0.1075, 0), 6)
        for i in range(8):
            g.box((0, 0.028 + i * 0.0225, 0.0078), (0.058, 0.0115, 0.0055), RIBM, ch=0.002)
        g.tube([(-0.034, 0, -0.004), (0.034, 0, -0.004)], 0.008, HUBM, 10)
        _A["p"] = g.done()
    return _A["p"], T_(0, 0.060, 0.052) @ R_("x", a)


T3 = {"так": 0.0, "ты": 0.57, "жмёшь": 0.73, "газ": 1.09}
B3 = (770, 850)  # граница окон: слева, справа


def speed(t):
    p = T3["жмёшь"]
    k = out(t, p, p + 0.62, 2.4)
    return 9 + 2.0 * sin(t * 9) * (1 - k) + 150 * k + 26 * io_(t, p + 0.6, p + 1.6) + 2.4 * sin(t * 55) * k


UP = T_(0, 0, 1.0)


def top3(t):
    (pt_, _), tx = place()
    X = Heap()
    X.add(dash(tx), UP)
    v = speed(t)
    a = arcg(v)
    if a:
        X.add(a, UP)
    X.add(needle(v), UP)
    for s, q in ((-1, 0.30), (1, 0.52)):
        X.add(needle(0, L_=0.036, w=0.0022, M=T_(s * 0.158, 0, -0.012) @ R_("y", 60 if s < 0 else 88)), UP)
    X.add(_A["w"], UP)
    X.light((0, -0.10, 1.02), "7f9cff", 0.30, 0.40)
    k = io_(t, T3["жмёшь"], T3["жмёшь"] + 0.5)
    j = shake(t, [(T3["жмёшь"], 0.0022, 6), (T3["газ"], 0.0016, 5)]) + np.array([sin(t * 61), 0, cos(t * 53)]) * 0.0006 * k
    E = np.array([0.045 - 0.035 * k, -0.375 + 0.045 * k, 1.050]) + j
    return pt_, X, (E, np.array([0, 0, 1.006]) + j * 0.5, 33.0 - 1.5 * k, 2.5 - 4 * k), ((0, 0, 1.0), 0.30), None, None


def low3(t):
    (_, pl), tx = place()
    X = Heap()
    X.add(well())
    p = T3["жмёшь"]
    on = io_(t, 0.02, 0.42)  # перенёс ногу на педаль
    pr = out(t, p, p + 0.16, 2) + 0.05 * spring((t - p - 0.14) * 30, 0, 1.4, 0.2) * (t > p + 0.14)
    pr = pr + 0.018 * sin(t * 57) * (t > p + 0.2)
    a = 39 - 21 * pr - 2.5 * io_(t, 0.36, 0.46) * (1 - pr)
    G_, M = gaspedal(a)
    X.add(G_, M)
    con = M @ T_(0, -0.084, 0.0098)  # подошва лежит на рёбрах педали
    F_ = T_(-0.135 * (1 - on), -0.030 * (1 - on), 0.030 * (1 - on) + 0.045 * sin(pi * on)) @ con @ R_("x", 6 * (1 - on))
    X.add(shoe(tx), F_)
    an = (F_ @ np.array([0, 0.047, 0.098, 1.0]))[:3]
    X.add(leg(tx, an, an + np.array([-0.05, -0.27 + 0.05 * pr, 0.46])))
    X.light((0.30, 0.42, 0.40), "ffb070", 0.75, 0.55)
    X.light((0.55, -0.35, 0.20), "6a8cff", 0.80, 0.40)
    X.light((0.05, 0.10, 0.62), "ff4a34", 0.85, 0.75 * pr)
    j = shake(t, [(0.42, 0.002, 6), (p + 0.12, 0.006, 6)]) + np.array([0, sin(t * 57), cos(t * 49)]) * 0.0010 * io_(t, p + 0.2, p + 0.5)
    k = io_(t, 0.0, 1.5)
    E = np.array([0.560 - 0.05 * k, 0.330 - 0.03 * k, 0.245]) + j
    return pl, X, (E, np.array([-0.01, 0.085, 0.045]) + j * 0.6, 46.0 - 2 * k, -2.0), ((0, 0.1, 0.1), 0.45), None, None


def s3(t):
    a, b = B3
    L_ = [Layer(top3(t), (0, 0, 1, 0.45), [(-20, -20), (1100, -20), (1100, b), (-20, a)], (), key=1), Layer(low3(t), (0, 0.32, 1, 1.0), [(-20, a), (1100, b), (1100, 1950), (-20, 1950)], (), key=2, S=1536)]

    def line(c):
        c.drawPath(poly([(-20, a - 8), (1100, b - 8), (1100, b + 8), (-20, a + 8)]), pt("ffffff"))

    return L_ + [line, "вылет"]


SHOTS = [(s3, 0.0, None)]
TITLES = [([("Так", 0.0), ("почему", 0.17), ("ты", 0.57)], 0.70), ([("жмёшь", 0.73), ("на", 0.93), ("газ?", 1.09)], 1.5)]
DUR = 1.5

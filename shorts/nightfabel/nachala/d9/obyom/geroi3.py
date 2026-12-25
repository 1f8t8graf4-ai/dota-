"""Общая часть героев в объёме: костюм способом шефа ChatGPT, волосы лепкой с мазками, линии лица по анатомии, поворот головы."""
exec(open(__import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "osnova3.py")).read())
LIPS = np.load(os.path.join(MH.DATA, "lico0.npz"))["lips"]
ARM = {"clavicle.L": ((0, 1, 0), -3), "clavicle.R": ((0, 1, 0), 3), "upperarm01.L": ((0, 1, 0), -40), "upperarm01.R": ((0, 1, 0), 40)}
SRC = lambda f: open(os.path.join(BS, f)).read()
sm01 = lambda x: (lambda t: t * t * (3 - 2 * t))(min(1, max(0, x)))


def sheya(K, z=1.150):
    """Шея на высоте z: центр по y, полуширина, полуглубина."""
    fr = K.bvh.ray_cast(V((0, -.5, z)), V((0, 1, 0)))[0].y; bk = K.bvh.ray_cast(V((0, .5, z)), V((0, -1, 0)))[0].y
    ny = (fr + bk) / 2
    return ny, abs(K.bvh.ray_cast(V((.4, ny, z)), V((-1, 0, 0)))[0].x), (bk - fr) / 2


# ------------------------------------------------------------ костюм: выкройка шефа (suit.py), посаженная на другого человека
class Kostum:
    """W — полуширина плеч, D — глубина груди (у шефа .26 и .20), low — насколько ниже плечи, neck — запас воротника."""

    def __init__(s, K, W=.23, D=.19, low=.016, neck=.008, cols=None, arms=True, arm_out=.05):
        s.K, s.W, s.D, s.low = K, W, D, low
        s.ny, s.nx, s.nr = sheya(K)
        s.nx += neck; s.nr += neck
        c = dict(jk="1b2b45", lap="24385a", shirt="dfe6ee", tie="9c2a34", tie2=None, seam="3c5480", dark="0e1420")
        c.update(cols or {})
        s.jk, s.lap, s.shirt = mt("Пиджак", c["jk"], "ткань"), mt("Лацкан", c["lap"], "ткань"), mt("Рубашка", c["shirt"], "светлая")
        s.tie = mt("Галстук", c["tie"], "ткань"); s.seam = mt("Строчка", c["seam"], "плоско"); s.dark = mt("Складка", c["dark"], "плоско")
        s.c = c; s.o = []
        s.tor = [(.5, .18, .16), (.74, .214, .188), (.845, .254, .223), (.957, .257, .212), (1.068, .256, .171), (1.11, .26, .144), (1.144, .21, .115), (1.152, .152, .091), (1.19, .08, .066)]

    def w(s, p):
        """Из мерок шефа — в мерки героя."""
        x, y, z = p[:3]
        u = abs(x)
        X = float(np.interp(u, [0, .086, .26, .40], [0, s.nx, s.W, s.W + .14]))
        k = sm01((z - 1.075) / .10)  # 0 — грудь, 1 — у шеи
        Y = (y + .003) * ((s.D / .20) * (1 - k) + (s.nr / .084) * k) + s.ny * (.35 + .65 * k)
        Z = z - s.low * sm01((1.200 - z) / .06)
        return (math.copysign(X, x), Y, Z, *p[3:])

    def add(s, o):
        """Перекроить готовый предмет."""
        d = o.data
        if o.type == "MESH":
            for v in d.vertices:
                v.co = s.w(o.matrix_basis @ v.co)[:3]
        else:
            for sp in d.splines:
                for q in (sp.points if sp.type == "POLY" else sp.bezier_points):
                    a = s.w(tuple(q.co)[:3])
                    q.co = (*a[:3], 1) if sp.type == "POLY" else a[:3]
        o.matrix_basis = Matrix()
        s.o.append(o); return o

    def fr(s, x, z):
        for (z0, rx, ry), (z1, xx, yy) in zip(s.tor, s.tor[1:]):
            if z <= z1:
                t = (z - z0) / (z1 - z0)
                return -((1 - t) * ry + t * yy) * sqrt(max(.02, 1 - (x / ((1 - t) * rx + t * xx)) ** 2))
        return -.08

    def piece(s, n, points, ma, d=.006, r=.0016, bind=None, puff=.002):
        pts = []
        for j, (x, z) in enumerate(points):
            X, Z = points[(j + 1) % len(points)]
            for i in range(6):
                t = i / 6; u = x * (1 - t) + X * t; v = z * (1 - t) + Z * t; pts.append((u, s.fr(u, v) - d, v))
        mx = sum(x for x, z in points) / len(points); mz = sum(z for x, z in points) / len(points)

        def drape(u, v):
            x, _, z = pts[round(u * len(pts)) % len(pts)]
            x = x * (1 - v) + mx * v; z = z * (1 - v) + mz * v
            return (x, s.fr(x, z) - d - puff * sin(v * pi), z)
        o = s.add(grid(n, drape, len(pts), 8, ma, closed=True))
        s.add(curve("Кант", pts, r, bind or ma, None, True, True))
        return o

    def line(s, n, pts, r, m, d=.015):
        return s.add(curve(n, [(x, s.fr(x, z) - d, z, *w) for x, z, *w in pts], r, m))

    def obol(s, n, m, f=None, k=1.0, zr=90, nu=120, th=.0035, dz=0.0, shov=True):
        """Оболочка корпуса (рубашка под пиджаком, парка): f(z) — полуширина выреза спереди в мерках шефа, край ровный."""
        zz = np.linspace(.50, 1.188, zr); T_ = np.array(s.tor)

        def P(u, v):
            z = float(np.interp(v * (zr - 1), range(zr), zz)); rx, ry = float(np.interp(z, T_[:, 0], T_[:, 1])) * k, float(np.interp(z, T_[:, 0], T_[:, 2])) * k
            a0 = math.asin(min(.999, f(z) / rx)) if f and f(z) > 0 else 0
            a = a0 + (2 * pi - 2 * a0) * u
            return (rx * sin(a), -ry * cos(a), z + dz * sm01((z - 1.04) / .08))
        o = grid(n, P, nu, zr - 1, m)
        if shov is False:  # ниже выреза края срастаются — без шва спереди
            import bmesh
            b = bmesh.new(); b.from_mesh(o.data); bmesh.ops.remove_doubles(b, verts=b.verts, dist=1e-5); b.to_mesh(o.data); b.free()
        s.add(o)
        if th:
            md = o.modifiers.new("Ткань", "SOLIDIFY"); md.thickness = th; md.offset = -1
        return o

    def jacket(s, lapel="notch", vee=.824, gap=.0, stitch=True, tuck=True, vyr=None):
        if vyr:
            o = s.obol("Пиджак", s.jk, vyr)
        else:
            o = s.add(loft("Пиджак", s.tor, s.jk, None, 64))
        for v in o.data.vertices:  # ворот пиджака: сзади под волосами, спереди ниже — шею видно
            if v.co.z > 1.146 - s.low:
                v.co.z -= .042 * sm01((s.ny + .030 - v.co.y) / .09) * sm01((v.co.z - 1.146 + s.low) / .02)
        for q in (-1, 1):
            d = .012 if q == 1 else .016
            if lapel == "peak":
                lo = [(q * .150, 1.128), (q * .171, 1.098), (-q * .013 + q * gap, vee), (q * (.040 + gap), 1.010), (q * .085, 1.135)]
                up = [(q * .140, 1.112), (q * .082, 1.088), (q * .054, 1.155), (q * .089, 1.173)]
            elif lapel == "shawl":
                lo = [(q * .118, 1.150), (q * .156, 1.080), (q * (.004 + gap), vee), (q * (.034 + gap), .990), (q * .078, 1.120)]
                up = None
            else:
                lo = [(q * .146, 1.112), (q * .159, 1.079), (-q * .013 + q * gap, vee), (q * (.044 + gap), 1.019), (q * .085, 1.135)]
                up = [(q * .152, 1.124), (q * .085, 1.086), (q * .054, 1.155), (q * .089, 1.173)]
            s.piece("Лацкан", lo, s.lap, d)
            if up:
                s.piece("Воротник пиджака", up, s.lap, .011)
            if stitch:
                k = lo[1]
                s.line("Строчка", [(k[0] * .94, k[1] + .020), (k[0] * .955, k[1] - .002), (q * (.105 + gap * .5), 1.003), (q * (.057 + gap * .7), .932), (q * (.006 + gap), vee + .029)], .00055, s.seam, d + .0035)
            if tuck:
                for j in range(3):
                    rr_ = .146 + .012 * j
                    s.line("Складка", [(q * (rr_ + .048), .821, .05), (q * rr_, .918, .7), (q * (rr_ + .008), .96, .78), (q * (rr_ + .023), 1.026, .03)], .0008, s.dark if j % 2 == 0 else s.seam, .0026)

    def rubashka(s, vz=.874):
        s.piece("Манишка", [(-.10, 1.15), (-.012, vz), (.1, 1.15), (.054, 1.169), (-.057, 1.169)], s.shirt, .006)

    def vorotnik(s, loose=0.0, top=0.0):
        s.add(loft("Стойка", [(1.106, .096, .099, -.026), (1.128, .100, .104, -.011), (1.160 - top * .7, .087, .086, .001), (1.172 - top, .083, .081, .003), (1.1735 - top, .080, .078, .003)], s.shirt, None))
        for q in (-1, 1):
            s.piece("Крыло", [(q * .09, 1.152), (q * (.040 + loose * .012), 1.080), (q * (.009 + loose * .012), 1.143 - loose * .008), (q * .071, 1.168)], s.shirt, .030, .0013)
        s.piece("Планка", [(-.045, 1.16), (.052, 1.16), (.037, 1.12), (-.039, 1.12)], s.shirt, .022, .001)

    def galstuk(s, w=1.0, loose=0.0, stripes=0, end=.865):
        z = -loose * .018
        s.add(loft("Узел", [(1.083 + z, .009 * w, .009, -.181), (1.102 + z, .017 * w, .017, -.175), (1.133 + z, .028 * w, .021, -.155), (1.145 + z, .021 * w, .017, -.167), (1.155 + z, .017 * w, .013, -.156), (1.16 + z, .007, .003, -.141)], s.tie, None))
        s.piece("Полотно", [(-.014 * w, 1.102 + z), (-.034 * w, .945), (-.006, end), (.033 * w, .963), (.014 * w, 1.102 + z)], s.tie, .018)
        if stripes:
            m = mt("Полоска", s.c["tie2"] or "c98a4a", "ткань")
            for i in range(stripes):
                q = 1.061 + z - i * .021; b = (.016 + .002 * i) * w
                s.line("Полоска", [(x, q + x * .53) for x in (-b, 0, b)], .0011, m, .022)

    def platok(s, m, q=1):
        s.piece("Платок", [(q * .098, 1.008), (q * .109, 1.044), (q * .133, 1.029), (q * .159, 1.052), (q * .176, 1.011)], m, .006)
        s.piece("Карман", [(q * .094, 1.001), (q * .094, 1.017), (q * .182, 1.03), (q * .182, 1.012)], s.jk, .012)

    def rukava(s, out_=.055, back=.03, tol=1.0):
        """Плечо и верх рукава: руки опущены."""
        prof_ = [(-.095, .008), (-.081, .059), (-.046, .086), (.018, .096), (.065, .092), (.173, .083), (.213, .079), (.227, .082), (.235, .083), (.241, .073), (.253, .076), (.266, .081), (.298, .077), (.333, .068), (.359, .027), (.36, .001)]
        for q in (-1, 1):
            S = V((q * (s.W - .034), s.ny * .35 + .004, 1.034 - s.low))
            E = S + V((q * out_, back, -.30)); a = (E - S).normalized()
            R = a.to_track_quat("Z", "Y").to_matrix()

            def sl(u, v):
                b = 2 * pi * u; z, r = prof_[round(v * (len(prof_) - 1))]; r *= (1 + .028 * cos(3 * b + 5 * v) + .02 * sin(7 * b - 2.1 * v)) * (s.W / .26) ** .5 * .93 * tol
                return tuple(S + R @ V((r * sin(b), -r * .963 * cos(b), z + sin(2 * b + .53) * .012 * sin(pi * v))))
            o = grid("Рукав", sl, 26, len(prof_) - 1, s.jk, closed=True)
            md = o.modifiers.new("Fold", "SUBSURF"); md.render_levels = md.levels = 2
            s.o.append(o)


# ------------------------------------------------------------ волосы: пряди сливаются в одну лепную форму, сверху редкие мазки
def lepka(objs, vox, m, smooth=6, factor=.6, name="Волосы лепкой", keep=1.0):
    bpy.ops.object.select_all(action="DESELECT")
    for o in objs:
        o.select_set(True)
    bpy.context.view_layer.objects.active = objs[0]
    bpy.ops.object.convert(target="MESH")
    bpy.ops.object.join()
    bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)
    o = bpy.context.object; o.name = name
    o.data.remesh_voxel_size = vox
    bpy.ops.object.voxel_remesh()
    o.data.polygons.foreach_set("use_smooth", np.ones(len(o.data.polygons), dtype=bool))
    o.data.materials.clear(); o.data.materials.append(m)
    md = o.modifiers.new("Гладко", "SMOOTH"); md.factor = factor; md.iterations = smooth
    if keep < 1:
        md2 = o.modifiers.new("Легче", "DECIMATE"); md2.ratio = keep
    for q in list(o.modifiers):
        bpy.ops.object.modifier_apply(modifier=q.name)
    o.select_set(False)
    o["bvh"] = 0
    return o, BVHTree.FromObject(o, bpy.context.evaluated_depsgraph_get())


def mnogo(name, L, m, res=2):
    """Много тонких мазков одним предметом: L — [(точки (x, y, z, толщина), радиус)]."""
    d = bpy.data.curves.new(name, "CURVE"); d.dimensions = "3D"; d.resolution_u = res; d.bevel_depth = 1.0; d.bevel_resolution = 1; d.use_fill_caps = True
    for P, r in L:
        sp = d.splines.new("BEZIER"); a = sp.bezier_points; a.add(len(P) - 1)
        for q, p in zip(a, P):
            q.co = p[:3]; q.handle_left_type = q.handle_right_type = "AUTO"; q.radius = r * p[3]
    d.materials.append(m); return put(name, d)


def mazok(T_, P, r, m, c0, off=.0004, w=None):
    """Мазок по лепной форме: точки проецируются лучом к центру c0."""
    Q = []
    n = len(P); w = np.interp(np.linspace(0, 1, n), np.linspace(0, 1, len(w or [0, 0, 0])), w or [.1, 1, .1])
    for i, p in enumerate(P):
        p = V(p); c = V((c0[0], c0[1], min(max(p.z, c0[2] - .16), c0[2]))) if len(c0) == 3 else V((0, 0, p.z))
        d = (p - c).normalized(); h = T_.ray_cast(p + d * .06, -d)
        q = h[0] + d * off if h[0] and (h[0] - p).length < .03 else p
        Q.append((*q, float(w[i])))
    return curve("Мазок", Q, r, m, res=3)


def boroda_forma(K, w, h, m, name="Борода"):
    """Борода одной гладкой формой: кожа, приподнятая на h там, где вес w; край сходит на нет под кожу."""
    N = np.zeros_like(K.P); F = K.F
    n = np.cross(K.P[F[:, 2]] - K.P[F[:, 0]], K.P[F[:, 3]] - K.P[F[:, 1]])
    for j in range(4):
        np.add.at(N, F[:, j], n)
    N /= np.maximum(np.linalg.norm(N, axis=1, keepdims=True), 1e-9)
    use = (w[F] > .01).any(1); g = F[use]; u, inv = np.unique(g, return_inverse=True)
    P = K.P[u] + N[u] * ((h + .0016) * np.clip(w[u], 0, 1) ** .6 - .0016)[:, None]
    o = geo(name, P.tolist(), [tuple(f) if f[2] != f[3] else tuple(f[:3]) for f in inv.reshape(g.shape).tolist()], m, smooth=True)
    md = o.modifiers.new("Гладко", "SMOOTH"); md.factor = .5; md.iterations = 2
    md = o.modifiers.new("S", "SUBSURF"); md.levels = md.render_levels = 2
    bpy.context.view_layer.update()
    return o, BVHTree.FromObject(o, bpy.context.evaluated_depsgraph_get()), N


# ------------------------------------------------------------ линии лица по анатомии
def ten_podborodka(ny, z=1.150, k=.62, extra=()):
    """Мягкая тень головы на вороте, рубашке, галстуке и шее."""
    for n, a, r in (("Рубашка", k, (.115, .13, .075)), ("Галстук", k * .8, (.10, .13, .06)), ("Лацкан", k * .55, (.14, .13, .075)), ("Пиджак", k * .45, (.14, .13, .07)), ("Шея", k, (.10, .11, .05)), *extra):
        SHADES[n] = [((0, ny - .055, z), r, a)]


class Lico:
    """Опорные точки лица героя: глаза, крылья носа, рот, подбородок."""

    def __init__(s, T, K):
        s.T, s.K = T, K
        P = T.P
        L = P[np.unique(MH.FB[MH.BODY_Q][LIPS])]; F = L[L[:, 1] < L[:, 1].min() + .014]
        s.mw = float(np.abs(F[:, 0]).max()); M_ = L[np.abs(L[:, 0]) < .006]; M_ = M_[M_[:, 1] < M_[:, 1].min() + .0070]  # только наружная кайма, без полости рта
        s.mt, s.mb = float(M_[:, 2].max()), float(M_[:, 2].min())
        s.ez = float(T.eye[0][2]); s.ex = abs(float(T.eye[0][0])); s.r = T.r
        zs = np.linspace(s.mt + .003, s.ez - .008, 60); ys = [K.y(0, z) for z in zs]
        s.tip = float(zs[int(np.argmin(ys))]); s.ty = float(min(ys))
        # основание носа: где под кончиком профиль уходит назад
        zz = np.linspace(s.tip - .001, max(s.tip - .015, s.mt + .004), 40); yy = np.array([K.y(0, z) for z in zz])
        s.base = float(zz[int(np.argmax(np.diff(yy)))])
        # крыло носа: на высоте основания — где поверхность резко уходит к щеке
        x = np.linspace(.002, .032, 80); y = np.array([K.y(q, s.base + .0045) for q in x]); s.ala = float(x[int(np.argmax(np.diff(y)))])
        # линия смыкания губ: самая глубокая точка между ними
        # линия смыкания губ: сверху вниз нормаль верхней губы смотрит вниз, нижней — вверх
        s.lx = np.linspace(-s.mw * .97, s.mw * .97, 33); lz = []; mid = (s.mb + s.mt) / 2
        for q in s.lx:
            z = np.linspace(s.mt + .001, s.mb - .001, 60); n = [K.bvh.ray_cast(V((q, -1.0, a)), V((0, 1, 0)))[1] for a in z]; nz = np.array([a.z if a else 0 for a in n])
            c = [i for i in range(1, 60) if nz[i - 1] < -.02 and nz[i] > -.02]
            lz.append(float(z[min(c, key=lambda i: abs(z[i] - mid))]) if c else np.nan)
        lz = np.array(lz); ok = ~np.isnan(lz); lz = np.interp(s.lx, s.lx[ok], lz[ok]) if ok.any() else np.full(33, mid)
        lz = np.array([np.median(lz[max(0, i - 2):i + 3]) for i in range(33)]); s.lz = np.convolve(np.pad(lz, 3, "edge"), np.ones(7) / 7, "valid")

    def tr(s, pts, r, m, off=.0003, name="Линия лица"):
        q = krivaya([(x, z, w) for x, z, w in pts], 14)
        return curve(name, [(x, s.K.y(x, z, off), z, max(.02, w)) for x, z, w in q], r, m, res=2)

    def rot_(s, m, r=.0011, k=1.0):
        """Линия рта."""
        n = len(s.lx)
        curve("Линия рта", [(x * k, s.K.y(x * k, z, .0002), z, .25 + .9 * math.sin(math.pi * i / (n - 1)) ** .6) for i, (x, z) in enumerate(zip(s.lx, s.lz))], r, m, res=2)

    def nozdri_ten(s, col, a=.75, k=1.0):
        """Ноздри — тёмным пятном на самой коже (до paint)."""
        for q in (-1, 1):
            x = q * s.ala * .48; pyatno(s.K, col, (x, s.K.y(x, s.base + .0012), s.base + .0006), .0046 * k, a, (1.25, 1.6, .75))

    def nozdri(s, m, r=.0017, w=1.0):
        for q in (-1, 1):
            s.tr([(q * s.ala * .22, s.base + .0006, .05), (q * s.ala * .42, s.base + .0016, 1.0 * w), (q * s.ala * .64, s.base + .0014, .9 * w), (q * s.ala * .80, s.base + .0001, .05)], r, m, off=-r * .35, name="Ноздря")

    def krylo(s, m, r=.0007):
        for q in (-1, 1):
            a = s.ala
            s.tr([(q * a * 1.02, s.base + .0115, .05), (q * a * 1.16, s.base + .0070, .8), (q * a * 1.10, s.base + .0018, .8), (q * a * .92, s.base - .0008, .05)], r, m, name="Крыло носа")

    def nosogub(s, m, r=.0008, L=1.0):
        for q in (-1, 1):
            a = s.ala
            s.tr([(q * a * 1.30, s.base + .0070, .05), (q * (a * .70 + s.mw * .72), s.base - .004, .7), (q * s.mw * 1.36, s.mt + .001, 1.0), (q * s.mw * 1.48, s.mb - .002 * L, .05)], r, m, name="Носогубка")

    def pod_guboy(s, m, r=.0008):
        s.tr([(-s.mw * .50, s.mb - .0062, .05), (-s.mw * .1, s.mb - .0078, 1), (s.mw * .2, s.mb - .0076, .9), (s.mw * .52, s.mb - .0060, .05)], r, m, name="Под губой")

    def meshok(s, m, r=.0008, d=1.0):
        for q in (-1, 1):
            c, R = q * s.ex, s.r
            s.tr([(c - q * R * .95, s.ez - R * .52 * d, .05), (c - q * R * .30, s.ez - R * .88 * d, .8), (c + q * R * .55, s.ez - R * .86 * d, .9), (c + q * R * 1.15, s.ez - R * .52 * d, .05)], r, m, name="Мешок")

    def skladka(s, m, r=.0009, up=.62):
        """Складка верхнего века."""
        for q in (-1, 1):
            c, R = q * s.ex, s.r
            s.tr([(c - q * R * .95, s.ez + R * (up - .25), .05), (c - q * R * .35, s.ez + R * (up + .06), .8), (c + q * R * .45, s.ez + R * (up + .04), 1), (c + q * R * 1.25, s.ez + R * (up - .32), .05)], r, m, name="Складка века")

    def lapki(s, m, r=.0006, n=3):
        for q in (-1, 1):
            c, R = q * s.ex, s.r
            for j in range(n):
                a = .32 - .34 * j
                s.tr([(c + q * R * 1.42, s.ez + R * a * .5, .05), (c + q * R * 1.80, s.ez + R * a * .95, 1), (c + q * R * 2.12, s.ez + R * a * 1.55, .05)], r, m, name="Лучик")

    def lob(s, m, n=3, r=.0007, z0=2.75, w=2.6, gore=0.0):
        for j in range(n):
            z = s.ez + s.r * (z0 + .62 * j)
            s.tr([(x * s.r * w, z + s.r * (.10 * x * x + .05 * math.sin(3 * x + j) + gore * (1 - abs(x)) * .55), max(.03, 1 - abs(x) ** 2.2)) for x in np.linspace(-1, 1, 7)], r, m, name="Лоб")

    def mezhbrov(s, m, r=.0008, n=2):
        for q in ((-1, 1) if n == 2 else (1,)):
            s.tr([(q * s.r * .52, s.ez + s.r * 1.15, .05), (q * s.r * .62, s.ez + s.r * 1.65, 1), (q * s.r * .50, s.ez + s.r * 2.2, .05)], r, m, name="Межбровье")

    def blik_skuly(s, m, r=.0013):
        for q in (-1, 1):
            c, R = q * s.ex, s.r
            s.tr([(c + q * R * .15, s.ez - R * 1.42, .04), (c + q * R * .95, s.ez - R * 1.40, .9), (c + q * R * 1.55, s.ez - R * 1.02, .05)], r, m, name="Блик скулы")


# ------------------------------------------------------------ поворот головы: шея закручивается плавно, всё на голове едет вместе
def povorot(K, heads, yaw=0, pitch=0, roll=0, z0=1.085, z1=1.185, c=(0, .012, 1.150), myagko=()):
    """yaw — в сторону зрителя вправо (+), pitch — вниз (+), roll — к плечу; градусы. heads — всё, что на голове."""
    R = (Matrix.Rotation(radians(yaw), 4, "Z") @ Matrix.Rotation(radians(pitch), 4, "X") @ Matrix.Rotation(radians(roll), 4, "Y"))
    M = Matrix.Translation(V(c)) @ R @ Matrix.Translation(-V(c))
    for o in heads:
        o.matrix_world = M @ o.matrix_world
    q = R.to_quaternion()
    if q.angle > 1e-6:
        ax, an = np.array(q.axis), q.angle
        for o in (K.o, *myagko):  # кожа шеи и длинные волосы: у плеч стоят, у головы повёрнуты целиком
            co = np.empty(len(o.data.vertices) * 3); o.data.vertices.foreach_get("co", co); co = co.reshape(-1, 3)
            w = np.clip((co[:, 2] - z0) / (z1 - z0), 0, 1); w = w * w * (3 - 2 * w)
            p = co - np.array(c); a = an * w
            rot = p * np.cos(a)[:, None] + np.cross(ax, p) * np.sin(a)[:, None] + ax * (p @ ax)[:, None] * (1 - np.cos(a))[:, None]
            o.data.vertices.foreach_set("co", (rot + np.array(c)).ravel()); o.data.update()
    return M

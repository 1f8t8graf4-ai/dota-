"""Живой герой: мимика по формам MakeHuman, взгляд, моргание, поворот головы, корпус. Всё, что лежит на лице, едет вместе с кожей."""
_E = "expression/units/caucasian/"
MIMIKA = {
    "рот": {_E + "mouth-open": 1.0}, "улыбка": {_E + "mouth-corner-puller": 1.0}, "ширь": {_E + "mouth-retraction": 1.0}, "трубочка": {_E + "mouth-pursing": 1.0},
    "сжать": {_E + "mouth-compression": 1.0}, "губы вниз": {_E + "mouth-depression": 1.0}, "губа вверх": {_E + "mouth-elevation": 1.0}, "щёки": {"пара:cheek/cheek-volume-incr": 1.0},
    "веко+": {_E + "eye-left-closure": 1.0}, "веко-": {_E + "eye-right-closure": 1.0}, "шире": {_E + "eye-left-opened-up": 1.0, _E + "eye-right-opened-up": 1.0}, "прищур": {_E + "eye-left-slit": 1.0, _E + "eye-right-slit": 1.0},
    "бровь+": {_E + "eyebrows-left-up": 1.0}, "бровь-": {_E + "eyebrows-right-up": 1.0}, "домиком": {_E + "eyebrows-left-inner-up": 1.0, _E + "eyebrows-right-inner-up": 1.0}, "хмурь": {_E + "eyebrows-left-down": 1.0, _E + "eyebrows-right-down": 1.0},
}
NA_KOZHE = ("Линия рта", "Под губой", "Складка века", "Мешок", "Лучик", "Лоб", "Межбровье", "Носогубка", "Бровь", "Волосок брови", "Стрелка", "Низ века", "Ресница", "Ус", "Ус2", "Борода", "Мазок бороды", "Блик скулы")
OCHKI = ("Линза", "Оправа", "Дужка", "Мост")
SDV = {"Стрелка": .0012, "Ресница": .0012, "Низ века": -.0015, "Линия рта": .0020, "Складка века": .0008}


def polost(T, K, L, col="260a0e"):
    """Полость рта — тёмная (до paint)."""
    P = T.P[K.u]; lv = np.zeros(len(T.V), bool); lv[np.unique(MH.FB[MH.BODY_Q][LIPS])] = True
    fr = np.array([K.y(float(np.clip(x, -L.mw * .9, L.mw * .9)), (L.mt + L.mb) / 2) for x in P[lv[K.u]][:, 0]])
    d = np.zeros(len(K.u)); d[lv[K.u]] = np.clip((P[lv[K.u]][:, 1] - fr - .0045) / .004, 0, 1)
    K.col = mixv(K.col, lin(col), d)


def zuby(K, L, m, w=.76):
    """Верхние зубы полоской за губой: видны, только когда рот открыт."""
    z0 = float(np.interp(0, L.lx, L.lz)); y0 = K.y(0, z0 + .004) + .0085; a = L.mw * w
    return grid("Зубы", lambda u, v: ((u * 2 - 1) * a, y0 + .016 * (u * 2 - 1) ** 2, z0 + .009 - v * (.0125 - .003 * (u * 2 - 1) ** 2)), 24, 3, m)


class Rig:
    def __init__(s, K, T, heads, c=(0, .012, 1.150), z0=1.085, z1=1.185, moe=None):
        s.K, s.T, s.c, s.z0, s.z1 = K, T, np.array(c), z0, z1
        bpy.context.view_layer.update()
        s.P0 = K.P.copy(); s.D, s.col0, s.ochki0 = {}, K.col.copy(), None
        dg = bpy.context.evaluated_depsgraph_get()
        tree = BVHTree.FromPolygons(K.P.tolist(), [tuple(f) if f[2] != f[3] else tuple(f[:3]) for f in K.F.tolist()])
        g = {}
        for o in heads:
            n = o.name.split(".")[0]
            kind = "кожа" if n in NA_KOZHE else "очки" if n in OCHKI else "глаз" if n in ("Глаз", "Блик") else "жёстко"
            me = bpy.data.meshes.new_from_object(o.evaluated_get(dg)); me.transform(o.matrix_world)
            p = np.empty(len(me.vertices) * 3); me.vertices.foreach_get("co", p); p = p.reshape(-1, 3)
            if kind == "глаз":
                side = 0 if (p[:, 0].mean() > 0) == (T.eye[0][0] > 0) else 1
                g[(kind, side, o.name)] = [(me, p, n)]
            else:
                g.setdefault((kind, me.materials[0].name if me.materials else "", len(me.vertices) > 20000 and o.name), []).append((me, p, n))
            bpy.data.objects.remove(o)
        s.items = []
        for (kind, a, b), L_ in g.items():
            P = np.concatenate([p for _, p, _ in L_])
            if len(L_) == 1:
                me = L_[0][0]
            else:
                me = slit([m for m, _, _ in L_])
            o = put(L_[0][2], me); it = dict(o=o, p=P, kind=kind, side=a if kind == "глаз" else 0, blik=L_[0][2] == "Блик")
            if kind == "кожа":
                I, W_ = np.zeros((len(P), 4), "i4"), np.zeros((len(P), 4)); i = 0
                vek = np.linalg.norm(s.d("веко+") + s.d("веко-"), axis=1); kv = np.nonzero(vek > .45 * vek.max())[0]
                for m, p, n in L_:
                    dz = SDV.get(n, 0)
                    if n in ("Стрелка", "Ресница"):  # три ближайшие точки подвижного края века
                        for q in p:
                            r = np.linalg.norm(K.P[kv] - q, axis=1); j = np.argsort(r)[:4]; w = 1 / (r[j] + 3e-4) ** 2
                            I[i], W_[i] = kv[j], w / w.sum(); i += 1
                        continue
                    kor = n == "Мазок бороды"; q0 = p.mean(0) if kor else None
                    for q in ([q0] if kor else p):
                        f = tree.find_nearest((q[0], q[1], q[2] + dz))[2]; v = K.F[f]; w = 1 / (np.linalg.norm(K.P[v] - q - [0, 0, dz], axis=1) + 2e-4) ** 2
                        nn = len(p) if kor else 1
                        I[i:i + nn], W_[i:i + nn] = v, w / w.sum(); i += nn
                it["I"], it["W"] = I, W_
            s.items.append(it)
        s.all = [(o, o.matrix_world.copy()) for o in (moe or [q for q in scene.objects if q.type in ("MESH", "CURVE")])]

    def d(s, n):
        if n not in s.D:
            s.D[n] = s.T.sdvig(**MIMIKA.get(n, {n: 1.0}))[s.K.u]
        return s.D[n]

    def golova(s, p, q, w=None, t=(0, 0, 0)):
        """Поворот вокруг шеи: у плеч ноль, у головы целиком."""
        w = np.clip((p[:, 2] - s.z0) / (s.z1 - s.z0), 0, 1) if w is None else w
        w = w * w * (3 - 2 * w); a = p - s.c
        if q.angle > 1e-6:
            ax, an = np.array(q.axis), q.angle * w
            a = a * np.cos(an)[:, None] + np.cross(ax, a) * np.sin(an)[:, None] + ax * (a @ ax)[:, None] * (1 - np.cos(an))[:, None]
        return a + s.c + np.asarray(t) * w[:, None]

    def kadr(s, yaw=0, pitch=0, roll=0, t=(0, 0, 0), gaze=(0, 0), mim=None, telo=None, ochki=None, cvet=None, kosit=0.0):
        """yaw, pitch, roll — голова; gaze — взгляд (вправо, вверх); mim — {мимика: сила}; telo — матрица корпуса; ochki — матрица очков на голове; cvet — (цвет, сила) кожи; kosit — глаза к носу."""
        q = (Matrix.Rotation(radians(yaw), 3, "Z") @ Matrix.Rotation(radians(pitch), 3, "X") @ Matrix.Rotation(radians(roll), 3, "Y")).to_quaternion()
        dP = np.zeros_like(s.P0)
        for n, w in (mim or {}).items():
            if abs(w) > 1e-4:
                dP += s.d(n) * w
        me = s.K.o.data
        r = np.hypot(s.P0[:, 0], (s.P0[:, 1] - s.c[1]) * .9); w = np.clip((s.P0[:, 2] - s.z0) / (s.z1 - s.z0), 0, 1)
        w = w * np.where(s.P0[:, 2] < 1.185, 1 - np.clip((r - .066) / .030, 0, 1) * np.clip((1.185 - s.P0[:, 2]) / .012, 0, 1) * (s.P0[:, 1] > -.045), 1)  # плечи под рубашкой за головой не идут
        me.vertices.foreach_set("co", s.golova(s.P0 + dP, q, w, t).ravel()); me.update()
        if cvet:
            k = np.full(len(s.P0), cvet[1])
            me.color_attributes["Skin tone"].data.foreach_set("color", np.hstack([mixv(s.col0, lin(cvet[0]) * (s.col0.mean(1) / np.median(s.col0.mean(1)))[:, None], k), np.ones((len(s.col0), 1))]).astype("f4").ravel())
        for it in s.items:
            p = it["p"]
            if it["kind"] == "кожа":
                p = p + (dP[it["I"]] * it["W"][..., None]).sum(1)
            elif it["kind"] == "глаз":
                c = np.array(s.T.eye[it["side"]]); sg = 1 if c[0] > 0 else -1; k = .35 if it["blik"] else 1.0
                R = np.array(Matrix.Rotation(radians((gaze[0] - sg * kosit) * k), 3, "Z") @ Matrix.Rotation(radians(-gaze[1] * k), 3, "X"))
                p = (p - c) @ R.T + c
            elif it["kind"] == "очки" and (ochki if ochki is not None else s.ochki0) is not None:
                ochki = ochki if ochki is not None else s.ochki0
                p = p @ np.array(ochki.to_3x3()).T + np.array(ochki.translation)
                p = s.golova(p, q, np.ones(len(p)), t); it["o"].data.vertices.foreach_set("co", p.ravel()); it["o"].data.update(); continue
            it["o"].data.vertices.foreach_set("co", s.golova(p, q, np.clip((it["p"][:, 2] - s.z0) / (s.z1 - s.z0), 0, 1), t).ravel()); it["o"].data.update()
        if telo is not None:
            for o, m in s.all:
                o.matrix_world = telo @ m


def slit(L_):
    """Несколько сеток одной краски — в одну."""
    V_, LV, LS, LT, n, nl = [], [], [], [], 0, 0
    for m in L_:
        a = np.empty(len(m.vertices) * 3); m.vertices.foreach_get("co", a); V_.append(a)
        b = np.empty(len(m.loops), "i4"); m.loops.foreach_get("vertex_index", b); LV.append(b + n)
        c = np.empty(len(m.polygons), "i4"); m.polygons.foreach_get("loop_start", c); LS.append(c + nl)
        d = np.empty(len(m.polygons), "i4"); m.polygons.foreach_get("loop_total", d); LT.append(d)
        n += len(m.vertices); nl += len(m.loops)
    V_, LV, LS, LT = map(np.concatenate, (V_, LV, LS, LT))
    me = bpy.data.meshes.new("Вместе"); me.vertices.add(n); me.vertices.foreach_set("co", V_); me.loops.add(nl); me.loops.foreach_set("vertex_index", LV)
    me.polygons.add(len(LS)); me.polygons.foreach_set("loop_start", LS); me.polygons.foreach_set("loop_total", LT); me.polygons.foreach_set("use_smooth", np.ones(len(LS), bool))
    me.update(calc_edges=True); me.materials.append(L_[0].materials[0])
    return me


def ochki_na_nos(K, L, zo, tl, a=.0275, b=.0185):
    """Очки настоящей формы, надетые на нос. Возвращает поворот(угол вверх, съехали на кончик носа): дужки держатся за уши."""
    zc = L.ez + .0015; x0 = max(L.ex, .0335); yl = min(K.y(0, L.ez + .006), K.y(x0, L.ez + .020), K.y(-x0, L.ez + .020)) - .0045

    def ln(t, r, s_):
        xx = x0 + r * a * copysign(abs(cos(t)) ** .62, cos(t)); zz = r * (b * copysign(abs(sin(t)) ** .75, sin(t)) - (.0035 if sin(t) < 0 else 0) * abs(cos(t)))
        return (s_ * xx, yl + .22 * max(0, xx - .02) - .0022 * (1 - r * r), zc + zz)
    for s_ in (-1, 1):
        grid("Линза", lambda u, v: ln(2 * pi * u, max(v, .001), s_), 48, 8, tl, closed=True, rev=s_ < 0)
        curve("Оправа", [ln(2 * pi * i / 48, 1.02, s_) for i in range(48)], .0019, zo, cyc=True)
        h = V(ln(.32, 1.03, s_)); H_ = []
        for y in (-.055, -.030, -.006):  # дужка снаружи головы
            hit = K.bvh.ray_cast(V((s_ * .3, y, h.z)), V((-s_, 0, 0)))[0]; H_.append((s_ * ((abs(hit.x) if hit else .08) + .0032), y, h.z - .001))
        curve("Дужка", [tuple(h), (h.x + s_ * .004, h.y + .006, h.z), *H_, (H_[-1][0], .008, h.z - .004), (H_[-1][0] - s_ * .002, .018, h.z - .016)], .0017, zo)
    curve("Мост", [ln(pi * .92, 1.02, -1), (0, yl - .0022, zc + .0085), ln(pi * .92, 1.02, 1)], .0018, zo)
    ear = V((0, .006, zc + .004)); dk = L.ty - .0005 - yl  # на кончике носа мостик лежит перед ним

    def M(vverh=0.0, s_=0.0, dy=0.0):
        """vverh — градусы вверх (на лоб), s_ — съехали на кончик носа 0…1, dy — отодвинуть от лба."""
        return Matrix.Translation((0, min(dk, -.010) * s_ + dy, -.0185 * s_)) @ Matrix.Translation(ear) @ Matrix.Rotation(radians(-vverh + 9 * s_), 4, "X") @ Matrix.Translation(-ear)
    return M, (yl, zc, a, b)


def morg(t, *T_):
    """Моргание: 0 — открыты, 1 — закрыты."""
    return max([0.0] + [max(0.0, 1 - abs(t - x) / .085) for x in T_])


def rech(t, a, b, seed=0):
    """Рот на речи от a до b: слоги неровные, между словами смыкается. Возвращает мимику."""
    if not a < t < b:
        return {}
    k = (t - a) * (5.6 + (seed % 3) * .4); i, f = int(k), k % 1.0
    A = (.75, .45, .95, .30, .65, .12, .85, .5)[(i * 5 + seed) % 8] * math.sin(math.pi * f) ** .8 * sm01((t - a) / .08) * sm01((b - t) / .10)
    o = (i * 3 + seed) % 4 == 1
    return {"рот": .62 * A * (.7 if o else 1), "трубочка": .55 * A if o else 0, "ширь": 0 if o else .28 * A}

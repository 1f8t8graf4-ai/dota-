"""Человек из vygr.py в сцене Blender: пиджак одной вещью без шва у плеча, кожа, ткань, волосы."""
import sys, os
from pathlib import Path

NF = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(NF / "zavtra/minuta")]
from props2 import *  # noqa
import kit

R13 = Path(os.environ["NF_OUT"])


def kozha(name, tone, lico=None, sss=0.16, rough=0.50, pory=1.0):
    """Кожа: один тон у лица, ушей и кистей; lico — рисунок черт поверх тона."""
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    N, L = nt.nodes.new, nt.links.new
    p = nt.nodes["Principled BSDF"]
    p.inputs["Base Color"].default_value = (*lin(tone), 1)
    p.inputs["Roughness"].default_value = rough
    p.inputs["Subsurface Weight"].default_value = sss
    p.inputs["Subsurface Radius"].default_value = (1.0, 0.32, 0.16)
    p.inputs["Subsurface Scale"].default_value = 0.012
    p.inputs["Specular IOR Level"].default_value = 0.42
    p.inputs["Coat Weight"].default_value = 0.12
    p.inputs["Coat Roughness"].default_value = 0.16
    if lico:
        t = N("ShaderNodeTexImage")
        t.image = kit._image(lico, True)
        t.interpolation = "Cubic"
        t.extension = "EXTEND"
        u = N("ShaderNodeUVMap")
        u.uv_map = "i"
        L(u.outputs[0], t.inputs[0])
        L(t.outputs[0], p.inputs["Base Color"])
    co = N("ShaderNodeTexCoord")
    prev = None
    for sc, d, st in ((1500, 0.00012, 0.30), (420, 0.00035, 0.16)):
        x = N("ShaderNodeTexNoise")
        x.inputs["Scale"].default_value = sc
        x.inputs["Detail"].default_value = 3
        L(co.outputs["Object"], x.inputs[0])
        b = N("ShaderNodeBump")
        b.inputs["Distance"].default_value = d
        b.inputs["Strength"].default_value = st * pory
        L(x.outputs[0], b.inputs["Height"])
        if prev:
            L(prev, b.inputs["Normal"])
        prev = b.outputs[0]
    L(prev, p.inputs["Normal"])
    return m


def setka(name, m, V, T, uv=None, where=None, smooth=True):
    me = bpy.data.meshes.new(name)
    V, T = np.asarray(V, "f4"), np.asarray(T, "i4")
    me.vertices.add(len(V)), me.vertices.foreach_set("co", V.ravel())
    me.loops.add(len(T) * 3), me.loops.foreach_set("vertex_index", T.ravel())
    me.polygons.add(len(T))
    me.polygons.foreach_set("loop_start", np.arange(len(T), dtype="i4") * 3)
    me.polygons.foreach_set("loop_total", np.full(len(T), 3, "i4"))
    me.update(calc_edges=True)
    me.validate()
    for q in m if isinstance(m, (list, tuple)) else (m,):
        me.materials.append(q)
    kit.boxuv(me)
    if uv is not None:
        lay = me.uv_layers.new(name="i")
        idx = np.empty(len(me.loops), "i")
        me.loops.foreach_get("vertex_index", idx)
        lay.data.foreach_set("uv", np.asarray(uv, "f4")[idx].ravel())
    if smooth:
        me.polygons.foreach_set("use_smooth", [True] * len(me.polygons))
    return obj(name, me, where)


def zakryt(V, T):
    """Закрыть открытые края сетки веером: без этого объединение форм теряет объём."""
    e = np.sort(np.concatenate([T[:, [0, 1]], T[:, [1, 2]], T[:, [2, 0]]]), 1)
    q, c = np.unique(e, axis=0, return_counts=True)
    q = q[c == 1]
    if not len(q):
        return V, T
    sos = {}
    for a, b in q:
        sos.setdefault(a, []).append(b), sos.setdefault(b, []).append(a)
    vid, VV, TT = set(), [V], [T]
    n = len(V)
    for a0 in sos:
        if a0 in vid:
            continue
        kr, a = [a0], a0
        vid.add(a0)
        while True:
            d = [b for b in sos[a] if b not in vid]
            if not d:
                break
            a = d[0]
            vid.add(a), kr.append(a)
        if len(kr) < 3:
            continue
        VV.append(V[kr].mean(0, keepdims=True))
        TT.append(np.array([(kr[i], kr[(i + 1) % len(kr)], n) for i in range(len(kr))], "i4"))
        n += 1
    return np.concatenate(VV), np.concatenate(TT)


def svarit(V, T, eps=2e-5):
    """Склеить совпавшие точки."""
    _, i, j = np.unique(np.round(V / eps).astype("i8"), axis=0, return_index=True, return_inverse=True)
    T = j.reshape(-1)[T]
    T = T[(T[:, 0] != T[:, 1]) & (T[:, 1] != T[:, 2]) & (T[:, 0] != T[:, 2])]
    return V[i], T


def shcheli(V, T):
    """Заделать последние микрощели: через них сварка вокселями протекает и теряет грудь пиджака."""
    import bmesh
    b = bmesh.new()
    vv = [b.verts.new(v) for v in V]
    for t in T:
        try:
            b.faces.new([vv[i] for i in t])
        except ValueError:
            pass
    for d in (1e-4, 5e-4, 2e-3):
        e = [q for q in b.edges if q.is_boundary]
        if not e:
            break
        bmesh.ops.remove_doubles(b, verts=list({v for q in e for v in q.verts}), dist=d)
        bmesh.ops.holes_fill(b, edges=[q for q in b.edges if q.is_boundary], sides=0)
    n = sum(q.is_boundary for q in b.edges)
    if n:
        print("осталось открытых краёв", n, flush=True)
    bmesh.ops.triangulate(b, faces=[f for f in b.faces if len(f.verts) > 3])
    b.verts.index_update()
    V = np.array([v.co for v in b.verts])
    T = np.array([[v.index for v in f.verts] for f in b.faces])
    b.free()
    return V, T


def pokrytie(me, V, shag):
    """Какая доля наружной поверхности туловища осталась после сварки: лучи снаружи внутрь по кругу."""
    from mathutils.bvhtree import BVHTree
    me.calc_loop_triangles()
    b = BVHTree.FromPolygons([v.co for v in me.vertices], [t.vertices for t in me.loop_triangles])
    V = np.asarray(V)
    lo, hi = np.percentile(V[:, 2], [12, 88])
    n = ok = 0
    for z in np.linspace(lo, hi, 14):
        s = V[abs(V[:, 2] - z) < 0.02]
        if len(s) < 20:
            continue
        c = Vector((*((s[:, :2].max(0) + s[:, :2].min(0)) / 2), z))
        R_ = float(np.linalg.norm(s[:, :2] - np.array(c[:2]), axis=1).max())
        for f in np.linspace(0, 2 * pi, 24, endpoint=False):
            d = Vector((cos(f), sin(f), 0))
            p = b.ray_cast(c, d, R_ + 0.25)
            n += 1
            ok += p[0] is not None
    return ok / max(n, 1)


def obedinit(name, kuski, m, shag=0.0035, glad=6, where=None):
    """Несколько закрытых форм одной вещью: воксельное объединение и сглаживание стыка."""
    VV, TT, n = [], [], 0
    for V, T in kuski:
        V, T = shcheli(*zakryt(*svarit(np.asarray(V, "f8"), np.asarray(T))))
        VV.append(V), TT.append(T + n)
        n += len(V)
    o = setka(name, m, np.concatenate(VV), np.concatenate(TT), where=where)
    bpy.context.view_layer.update()
    ish = np.concatenate(VV)
    r = o.modifiers.new("r", "REMESH")
    r.mode, r.voxel_size, r.use_smooth_shade = "VOXEL", shag, True
    sm = o.modifiers.new("s", "CORRECTIVE_SMOOTH")
    o.modifiers.remove(sm)
    sm = o.modifiers.new("s", "SMOOTH")
    sm.factor, sm.iterations = 0.5, glad
    # на неудачной позе сетка вокселей протекает и в пиджаке дыра: проверить и повторить с другим шагом
    luch = None
    for k in (1, 1.04, 0.96, 1.09, 0.92, 1.15):
        r.voxel_size = shag * k
        dg = bpy.context.evaluated_depsgraph_get()
        me = bpy.data.meshes.new_from_object(o.evaluated_get(dg), depsgraph=dg)
        q = pokrytie(me, VV[0], shag)
        if luch is None or q > luch[0]:
            luch = (q, me, k)
        if q > 0.97:
            break
    q, me, k = luch
    print(name, "покрытие груди %.3f, шаг x%.2f" % (q, k), flush=True)
    o.modifiers.clear()
    o.data = me
    me.polygons.foreach_set("use_smooth", [True] * len(me.polygons))
    kit.boxuv(me)
    return o


class Chel:
    def __init__(s, f, mats, where="actor", pidzhak=True, V_=None, golova=True):
        """mats: {имя детали: материал}. Детали пиджака собираются в одну вещь."""
        s.D = D = np.load(f, allow_pickle=True)
        s.B, s.H = D["B"].copy(), D["H"].copy()
        for Q in (s.B, s.H):
            Q[2, 3] -= float(D["FL"]) if "FL" in D else 4.22
        s.o = []
        P = [(str(D[f"m{i}"]), D[f"v{i}"], D[f"t{i}"], D[f"u{i}"]) for i in range(int(D["n"]))]
        s.P = P
        i0 = next((i for i, p in enumerate(P) if p[0] == "tkan|kost"), None)
        ruk = [i for i, p in enumerate(P) if p[0] == "tkan"]
        sheya = [i for i, p in enumerate(P) if p[0] == "kozha"][:1]  # шея срастается с грудью: стыка у ворота нет
        skip = set()
        if not golova:  # голова придёт из golova13: пропустить кожу до шеи
            k = [i for i, p in enumerate(P) if p[0].split("|")[-1] == "lico" or p[0] in ("volos",)]
            skip |= set(k)
        if pidzhak and i0 is not None:
            tors = np.concatenate([P[i0][1], P[i0 + 1][1]])
            tt = np.concatenate([P[i0][2], P[i0 + 1][2] + len(P[i0][1])])
            s.pid = obedinit("Pidzhak", [(tors, tt)] + [(P[i][1], P[i][2]) for i in ruk + sheya], [mats["tkan"], mats["rub"], mats["kozha"]], where=where)
            s._skladki()
            if V_ is not None:
                s._vyrez(V_)
                s._vyrez([(-6.9, -14), (-6.9, -1.5), (0, 9.8), (6.9, -1.5), (6.9, -14)], 2)
            s._vyrez([(-6.9, -14), (-6.9, 1.5), (6.9, 1.5), (6.9, -14)], 2, True) if V_ is None else None
            skip |= {i0, i0 + 1, *ruk, *sheya}
        for i, (nm, V, T, uv) in enumerate(P):
            if i in skip:
                continue
            k = nm.split("|")
            mt = mats.get(nm) or mats.get(k[0])
            if mt is None:
                continue
            o = setka(nm + str(i), mt, V, T, uv if len(k) > 1 else None, where)
            s.o.append((nm, o))

    def _skladki(s):
        """Плечо без шара и складки сукна: у локтя, у проймы и к пуговице."""
        from mathutils import noise
        from scipy_lite import razgladit
        me = s.pid.data
        n = len(me.vertices)
        V = np.empty(n * 3, "f")
        me.vertices.foreach_get("co", V)
        V = V.reshape(-1, 3).astype("f8")
        E = np.empty(len(me.edges) * 2, "i")
        me.edges.foreach_get("vertices", E)
        E = E.reshape(-1, 2)
        fl = np.array([0, 0, float(s.D["FL"]) if "FL" in s.D else 4.22])
        A = [{k: s.D[f"a{i}{k}"] - fl for k in "SEW"} for i in range(2) if f"a{i}S" in s.D]
        w = np.zeros(n)
        for a in A:
            c = a["S"] + (a["E"] - a["S"]) * 0.10
            w = np.maximum(w, np.clip(1.25 - np.linalg.norm(V - c, axis=1) / 0.105, 0, 1))
        V = razgladit(V, E, w, 90)
        me.vertices.foreach_set("co", V.astype("f").ravel())
        me.update()
        N = np.empty(n * 3, "f")
        me.vertices.foreach_get("normal", N)
        N = N.reshape(-1, 3)
        d = np.zeros(n)
        ruk = np.full(n, 9.0)
        for a in A:
            for P, Q, z in ((a["S"], a["E"], 0), (a["E"], a["W"], 1)):
                ax = Q - P
                l = np.linalg.norm(ax)
                ax /= l
                t = np.clip((V - P) @ ax, 0, l)
                q = V - P - t[:, None] * ax
                r = np.linalg.norm(q, axis=1)
                k = (r < 0.085) & (r < ruk)
                ruk = np.where(k, r, ruk)
                o = np.cross(ax, [0.3, 0.2, 1.0])
                o /= np.linalg.norm(o)
                b = np.cross(ax, o)
                an = np.arctan2(q @ b, q @ o)
                sil = 0.0052 * np.exp(-(((t - (l if z == 0 else 0)) / 0.075) ** 2)) + 0.0036 * np.exp(-(((t - (0 if z == 0 else l)) / 0.07) ** 2)) + 0.0012
                for i in np.nonzero(k)[0]:
                    x = noise.noise((t[i] * 34 + 1.7 * math.sin(an[i] + 1.0 + z), math.cos(an[i]) * 1.1 + 5 * z, math.sin(an[i]) * 1.1))
                    d[i] = sil[i] * (1 - 2.6 * abs(x))
        tr = ruk > 0.085
        for i in np.nonzero(tr)[0]:
            x, y, z = V[i]
            d[i] = 0.0022 * (1 - 2.4 * abs(noise.noise((x * 16 + z * 7, y * 9, z * 5)))) * (z > 0.45)
        V += N * d[:, None]
        me.vertices.foreach_set("co", V.astype("f").ravel())
        me.update()
        kit.boxuv(me)

    def _vyrez(s, poly, k_=1, krugom=False):
        """Рубашка в вырезе: грани внутри контура получают вторую краску."""
        me = s.pid.data
        # точки у контура ложатся на него: край рубашки ровный, а не зубчатый
        nv = len(me.vertices)
        V = np.empty(nv * 3, "f")
        me.vertices.foreach_get("co", V)
        V = V.reshape(-1, 3).astype("f8")
        iB = np.linalg.inv(s.B)
        q = (np.c_[V, np.ones(nv)] @ iB.T)[:, :3]
        fr = np.ones(nv, bool) if krugom else q[:, 2] > 0
        bl, dm = q[:, :2].copy(), np.full(nv, 1e9)
        p = np.asarray(poly, "f8")
        for a, b in zip(p, np.roll(p, -1, 0)):
            ab = b - a
            t = np.clip(((q[:, :2] - a) @ ab) / (ab @ ab + 1e-12), 0, 1)
            z = a + t[:, None] * ab
            d = np.linalg.norm(q[:, :2] - z, axis=1)
            k = d < dm
            bl[k], dm[k] = z[k], d[k]
        sh = 0.0035 / np.linalg.norm(s.B[:3, 0]) * 0.85
        k = fr & (dm < sh)
        q[k, :2] = bl[k]
        V[k] = (np.c_[q[k], np.ones(k.sum())] @ s.B.T)[:, :3]
        me.vertices.foreach_set("co", V.astype("f").ravel())
        n = len(me.polygons)
        c = np.empty(n * 3, "f")
        me.polygons.foreach_get("center", c)
        c = c.reshape(-1, 3)
        q = (np.c_[c, np.ones(n)] @ np.linalg.inv(s.B).T)[:, :3]
        x, y = q[:, 0], q[:, 1]
        ins = np.zeros(n, bool)
        p = np.asarray(poly)
        for a, b in zip(p, np.roll(p, -1, 0)):
            k = (a[1] > y) != (b[1] > y)
            ins ^= k & (x < (b[0] - a[0]) * (y - a[1]) / (b[1] - a[1] + 1e-12) + a[0])
        i = np.empty(n, "i")
        me.polygons.foreach_get("material_index", i)
        i[ins & (krugom | (q[:, 2] > 0))] = k_
        me.polygons.foreach_set("material_index", i)
        me.update()

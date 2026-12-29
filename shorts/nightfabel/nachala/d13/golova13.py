"""Голова из lico13.py в сцене Blender: кожа с веками, глазные яблоки, волосы, брови и ресницы кривыми."""
from lyudi13 import *


def vlosy_mat(name, c1, c2, rough=0.22, mokr=0.6):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    n = nt.nodes
    n.clear()
    h = n.new("ShaderNodeBsdfHairPrincipled")
    h.model = "CHIANG"
    h.parametrization = "COLOR"
    i = n.new("ShaderNodeHairInfo")
    mx = n.new("ShaderNodeMix")
    mx.data_type = "RGBA"
    mx.inputs[6].default_value, mx.inputs[7].default_value = (*lin(c1), 1), (*lin(c2), 1)
    nt.links.new(i.outputs["Random"], mx.inputs[0])
    nt.links.new(mx.outputs[2], h.inputs["Color"])
    h.inputs["Roughness"].default_value = rough
    h.inputs["Radial Roughness"].default_value = 0.35
    h.inputs["Coat"].default_value = mokr
    h.inputs["Random Roughness"].default_value = 0.15
    o = n.new("ShaderNodeOutputMaterial")
    nt.links.new(h.outputs[0], o.inputs[0])
    return m


def krivye(name, m, V, R, where):
    n, k, _ = V.shape
    hc = bpy.data.hair_curves.new(name)
    hc.add_curves([k] * n)
    hc.attributes["position"].data.foreach_set("vector", V.astype("f4").ravel())
    a = hc.attributes.get("radius") or hc.attributes.new("radius", "FLOAT", "POINT")
    a.data.foreach_set("value", R.astype("f4").ravel())
    hc.materials.append(m)
    return obj(name, hc, where)


def glaz_mat(name, r1, r2, wzgl, re):
    """Радужка и зрачок по углу от оси взгляда; сверху влажная роговица."""
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    N, L = nt.nodes.new, nt.links.new
    p = nt.nodes["Principled BSDF"]
    co = N("ShaderNodeAttribute")
    co.attribute_name = "loc"
    sep = N("ShaderNodeSeparateXYZ")
    L(co.outputs["Vector"], sep.inputs[0])
    ln = N("ShaderNodeVectorMath")
    ln.operation = "LENGTH"
    cb = N("ShaderNodeCombineXYZ")
    L(sep.outputs[0], cb.inputs[0]), L(sep.outputs[1], cb.inputs[1])
    L(cb.outputs[0], ln.inputs[0])
    at = N("ShaderNodeMath")
    at.operation = "ARCTAN2"
    L(sep.outputs[1], at.inputs[0]), L(sep.outputs[0], at.inputs[1])
    # волокна радужки
    c2 = N("ShaderNodeCombineXYZ")
    k = N("ShaderNodeMath")
    k.operation = "MULTIPLY"
    k.inputs[1].default_value = 5.0
    L(at.outputs[0], k.inputs[0]), L(k.outputs[0], c2.inputs[0]), L(ln.outputs["Value"], c2.inputs[1])
    tx = N("ShaderNodeTexNoise")
    tx.inputs["Scale"].default_value, tx.inputs["Detail"].default_value = 3.0, 4
    L(c2.outputs[0], tx.inputs[0])
    ir = N("ShaderNodeMix")
    ir.data_type = "RGBA"
    ir.inputs[6].default_value, ir.inputs[7].default_value = (*lin(r1), 1), (*lin(r2), 1)
    mr = N("ShaderNodeMapRange")
    mr.inputs[1].default_value, mr.inputs[2].default_value = 0.35, 0.68
    L(tx.outputs[0], mr.inputs[0]), L(mr.outputs[0], ir.inputs[0])
    rp = N("ShaderNodeValToRGB")
    e = rp.color_ramp.elements
    e[0].position, e[0].color = 0.150, (0.002, 0.002, 0.003, 1)
    e[1].position, e[1].color = 0.185, (1, 1, 1, 1)
    q = e.new(0.375)
    q.color = (0.75, 0.75, 0.75, 1)
    q = e.new(0.415)
    q.color = (0.06, 0.07, 0.08, 1)
    L(ln.outputs["Value"], rp.inputs[0])
    mu = N("ShaderNodeMix")
    mu.data_type, mu.blend_type = "RGBA", "MULTIPLY"
    mu.inputs[0].default_value = 1
    L(ir.outputs[2], mu.inputs[6]), L(rp.outputs[0], mu.inputs[7])
    ed = N("ShaderNodeMapRange")
    ed.inputs[1].default_value, ed.inputs[2].default_value = 0.405, 0.455
    L(ln.outputs["Value"], ed.inputs[0])
    bel = N("ShaderNodeMix")
    bel.data_type = "RGBA"
    bel.inputs[7].default_value = (*lin("d8cfc6"), 1)
    L(ed.outputs[0], bel.inputs[0]), L(mu.outputs[2], bel.inputs[6]), L(bel.outputs[2], p.inputs["Base Color"])
    p.inputs["Roughness"].default_value = 0.28
    p.inputs["Coat Weight"].default_value = 1.0
    p.inputs["Coat Roughness"].default_value = 0.02
    p.inputs["Coat IOR"].default_value = 1.38
    p.inputs["Subsurface Weight"].default_value = 0.08
    p.inputs["Subsurface Scale"].default_value = 0.003
    return m


def golova13(f, H, where="actor", mokr=0.9, ton=None):
    """H — матрица из единиц головы (x вправо, y вниз, z вперёд) в сцену."""
    D = np.load(f, allow_pickle=True)
    mst = float(np.linalg.norm(H[:3, 0]))
    W = lambda P: (np.asarray(P, "f8") @ H[:3, :3].T + H[:3, 3])
    o = []
    tn = str(D["ton"]) if "ton" in D else "d59c78"
    kz = kozha("kozha " + f.stem, tn, str(f.with_name(f.stem + "-kozha.png")), sss=0.14, rough=0.47)
    nt = kz.node_tree
    p = nt.nodes["Principled BSDF"]
    im = next(n for n in nt.nodes if n.type == "TEX_IMAGE")
    nt.links.new(im.outputs["Alpha"], p.inputs["Alpha"])
    # под волосами кожа в цвет корней
    at = nt.nodes.new("ShaderNodeAttribute")
    at.attribute_name = "vol"
    mx = nt.nodes.new("ShaderNodeMix")
    mx.data_type = "RGBA"
    mx.inputs[7].default_value = (*lin(str(D["volcv"][0])), 1)
    nt.links.new(at.outputs["Fac"], mx.inputs[0]), nt.links.new(im.outputs["Color"], mx.inputs[6]), nt.links.new(mx.outputs[2], p.inputs["Base Color"])
    rg = nt.nodes.new("ShaderNodeMapRange")
    rg.inputs[3].default_value, rg.inputs[4].default_value = 0.45, 0.95
    nt.links.new(at.outputs["Fac"], rg.inputs[0]), nt.links.new(rg.outputs[0], p.inputs["Roughness"])
    sg = nt.nodes.new("ShaderNodeMapRange")
    sg.inputs[3].default_value, sg.inputs[4].default_value = 0.42, 0.0
    nt.links.new(at.outputs["Fac"], sg.inputs[0]), nt.links.new(sg.outputs[0], p.inputs["Specular IOR Level"])
    ku = kozha("uho", "d29874", sss=0.22, rough=0.48)
    for i in range(int(D["n"])):
        nm = str(D[f"m{i}"])
        V, T = D[f"v{i}"], D[f"t{i}"]
        if nm == "zatyl":
            uv = np.full((len(V), 2), 0.5)
            a = np.where(V[:, 1] < 42, 1.0, 0.0)
        elif nm == "kozha":
            uv, a = D[f"u{i}"], D["vol"]
        ob = setka("Golova " + nm + str(i), ku if nm == "uho" else kz, W(V), T, uv if nm != "uho" else None, where)
        if nm != "uho":
            q = ob.data.attributes.new("vol", "FLOAT", "POINT")
            q.data.foreach_set("value", np.asarray(a, "f4"))
        o.append(ob)
    # глаза
    re = float(D["re"])
    gx, gy = D["glaz"]
    gm = glaz_mat("glaz", str(D["raduga"][0]), str(D["raduga"][1]), (gx, gy), re)
    for sd in (-1, 1):
        c = D[f"c{sd}"]
        nu, nv = 96, 64
        th, ph = np.linspace(0, math.pi, nv), np.linspace(0, 2 * math.pi, nu, endpoint=False)
        P = np.stack([np.sin(th)[:, None] * np.cos(ph), np.sin(th)[:, None] * np.sin(ph), np.cos(th)[:, None] * np.ones(nu)], -1)
        rr = 1 + 0.045 * np.exp(-((np.hypot(P[..., 0], P[..., 1]) / 0.40) ** 4)) * (P[..., 2] > 0)
        ax, ay = math.radians(gx - sd * 0.5), math.radians(gy)
        Ry = np.array([[math.cos(ax), 0, math.sin(ax)], [0, 1, 0], [-math.sin(ax), 0, math.cos(ax)]])
        Rx = np.array([[1, 0, 0], [0, math.cos(ay), math.sin(ay)], [0, -math.sin(ay), math.cos(ay)]])
        Q = (P * rr[..., None] * re).reshape(-1, 3) @ (Ry @ Rx).T + c
        T = np.array([t for i in range(nv - 1) for j in range(nu) for t in ((i * nu + j, i * nu + (j + 1) % nu, (i + 1) * nu + j), (i * nu + (j + 1) % nu, (i + 1) * nu + (j + 1) % nu, (i + 1) * nu + j))], "i4")
        ob = setka("Glaz", gm, W(Q), T, None, where)
        l_ = P.reshape(-1, 3).copy()
        l_[l_[:, 2] < 0, :2] = 2.0
        q = ob.data.attributes.new("loc", "FLOAT_VECTOR", "POINT")
        q.data.foreach_set("vector", l_.astype("f4").ravel())
        o.append(ob)
        # влажный край века
        kr = M(f"kray {sd}", c="cf9482", rough=0.22, sss=0.2, coat=0.6, coatr=0.05)
        for nm, w in (("v", 0.55), ("n", 0.6)):
            K = D[f"kr{nm}{sd}"].copy()
            K[:, 2] += -0.1
            kit.place = where
            pipe(kr, [tuple(x) for x in W(K)[::2]], w * mst, 8)
    if "rot" in D and float(D["rot"]) > 0:  # полость рта, верхние и нижние зубы, язык
        ro, c = float(D["rot"]), D["rotc"]
        kit.place, kit.group = where, "Rot"
        tm = M("rot temno", c="6a2420", rough=0.5, sss=0.2)
        zu = M("zuby", c="d8cdb8", rough=0.25, coat=0.5, coatr=0.1, sss=0.1)
        yz = M("yazyk", c="7a2f2a", rough=0.35, sss=0.2)

        def lst(m, fn, nu, nv):
            uu, vv_ = np.meshgrid(np.linspace(0, 1, nu), np.linspace(0, 1, nv))
            Q = np.stack(np.broadcast_arrays(*fn(uu, vv_)), -1).reshape(-1, 3)
            i = np.arange((nv - 1) * nu).reshape(nv - 1, nu)[:, :-1].ravel()
            o.append(setka("Rot", m, W(Q), np.concatenate([np.stack([i, i + 1, i + nu], 1), np.stack([i + 1, i + nu + 1, i + nu], 1)]).astype("i4"), None, where))

        J = 24.0 * ro
        z0 = float(c[2]) - 4
        lst(tm, lambda u, v: (21 * np.cos(pi * u) * np.sin(pi * v), 58 + J * 0.45 + (9 + J * 0.62) * np.cos(pi * v), z0 - 13 - 30 * np.sin(pi * u) * np.sin(pi * v)), 24, 16)
        duga = lambda u: (20.5 * np.sin((u - 0.5) * 2.5), z0 - 3 - 15 * (1 - np.cos((u - 0.5) * 2.5)))
        zub = lambda u: 0.55 * np.abs(np.sin(pi * 10 * u)) ** 0.5
        lst(zu, lambda u, v: (duga(u)[0], 52.0 + 7.6 * v + 0.6 * zub(u) * v, duga(u)[1] + 1.5 + zub(u) - 1.2 * (1 - v)), 121, 6)
        lst(zu, lambda u, v: (duga(u)[0] * 0.93, 57.5 + J * 0.92 + 6.0 * v, duga(u)[1] - 2.2 + zub(u)), 121, 5)
        lst(yz, lambda u, v: (13 * np.cos(pi * u), 60 + J * 0.85 - 5 * np.sin(pi * u), z0 - 8 - 22 * v), 16, 8)
    v1, v2 = [str(x) for x in D["volcv"]]
    vm = vlosy_mat("volosy", v1, v2, 0.20, mokr)
    bm = vlosy_mat("brovi", str(D["brcv"]), v2, 0.35, 0.1)
    em = vlosy_mat("resnicy", "140c08", "1c100a", 0.35, 0.1)
    o.append(krivye("Volosy", vm, W(D["hv"]), D["hr"] * mst, where))
    o.append(krivye("Brovi", bm, W(D["bv"]), D["br"] * mst, where))
    o.append(krivye("Resnicy", em, W(D["ev"]), D["er"] * mst, where))
    return o

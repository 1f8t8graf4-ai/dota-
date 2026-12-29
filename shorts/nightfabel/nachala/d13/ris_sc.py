"""Рисованный Вадим в реалистичном клубе. blender -b --python ris_sc.py -- выход npz план ширина лучи"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from faza1 import *

KOZH = "dd9f7a"


def ris(name, c=None, tex=None, svoi=0.46, dif=0.62, proj=None, blik=0.0, tkan=None):
    """Краска рисунка: часть светится сама, часть ловит мягкий свет сцены. proj — сколько рисунка, остальное ровный тон."""
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    nt.nodes.clear()
    N, L = nt.nodes.new, nt.links.new
    cv = None
    if tex:
        t = N("ShaderNodeTexImage")
        t.image = bpy.data.images.load(str(tex), check_existing=True)
        t.interpolation, t.extension = "Cubic", "EXTEND"
        u = N("ShaderNodeUVMap")
        u.uv_map = "i"
        L(u.outputs[0], t.inputs[0])
        cv = t.outputs[0]
        if proj:
            at = N("ShaderNodeAttribute")
            at.attribute_name = proj
            q = N("ShaderNodeMix")
            q.data_type = "RGBA"
            q.inputs[6].default_value = (*lin(c), 1)
            L(at.outputs["Fac"], q.inputs[0]), L(cv, q.inputs[7])
            cv = q.outputs[2]
    d, e, a, o = N("ShaderNodeBsdfPrincipled"), N("ShaderNodeEmission"), N("ShaderNodeAddShader"), N("ShaderNodeOutputMaterial")
    d.inputs["Roughness"].default_value = 0.62
    d.inputs["Specular IOR Level"].default_value = blik
    e.inputs["Strength"].default_value = svoi
    # рассеянная доля: краска темнее, чтобы вместе со своим светом не выбелило
    mu = N("ShaderNodeMix")
    mu.data_type, mu.blend_type = "RGBA", "MULTIPLY"
    mu.inputs[0].default_value = 1
    mu.inputs[7].default_value = (dif, dif, dif, 1)
    if cv:
        L(cv, mu.inputs[6]), L(cv, e.inputs[0])
    else:
        mu.inputs[6].default_value, e.inputs[0].default_value = (*lin(c), 1), (*lin(c), 1)
    L(mu.outputs[2], d.inputs["Base Color"])
    if tkan:  # едва заметная ткань: вещь рядом с настоящим столом не выглядит пустой
        co, w, b = N("ShaderNodeTexCoord"), N("ShaderNodeTexNoise"), N("ShaderNodeBump")
        w.inputs["Scale"].default_value, w.inputs["Detail"].default_value = 700, 3
        b.inputs["Distance"].default_value, b.inputs["Strength"].default_value = 0.0003, tkan
        L(co.outputs["Object"], w.inputs[0]), L(w.outputs[0], b.inputs["Height"]), L(b.outputs[0], d.inputs["Normal"])
    L(d.outputs[0], a.inputs[0]), L(e.outputs[0], a.inputs[1]), L(a.outputs[0], o.inputs[0])
    return m


def vadim_ris(f):
    f = Path(f)
    li, ko = f.with_name(f.stem + "-lico.png"), f.with_name(f.stem + "-kost.png")
    lm, km = ris("lico", tex=li), ris("kost", tex=ko, tkan=0.5)
    sheya = ris("sheya", "bd7458", svoi=0.36)
    mats = {"kozha|lico": lm, "volos|lico": lm, "tkan|kost": km, "rub|kost": km, "gal|kost": km, "kozha": sheya, "kist": ris("kist", KOZH), "nogot": ris("nogot", "f0c0a2"), "tkan": ris("pidzhak", "35587f", ko, proj="ris", tkan=0.5), "rub": ris("rub", "d8dee8"), "pug": ris("pug", "2c4c70", blik=0.4)}
    c = Chel(f, mats, where="vadim", V_=None)
    iB = np.linalg.inv(c.B)
    for nm, o in c.o:  # клапаны карманов торчат по бокам: на рисунке они уже есть
        if nm.startswith("tkan|kost"):
            V = np.array([v.co for v in o.data.vertices])
            q = (np.c_[V, np.ones(len(V))] @ iB.T)[:, :3]
            o.hide_render = bool(q[:, 1].mean() > 26 and np.abs(q[:, 0]).max() > 9)
            print("кусок", nm, q.min(0).round(1), q.max(0).round(1), "убран" if o.hide_render else "")
    # рисунок пиджака спереди ложится на сросшуюся форму
    me = c.pid.data
    n = len(me.vertices)
    V = np.empty(n * 3, "f")
    me.vertices.foreach_get("co", V)
    V = V.reshape(-1, 3).astype("f8")
    q = (np.c_[V, np.ones(n)] @ np.linalg.inv(c.B).T)[:, :3]
    fl = np.array([0, 0, float(c.D["FL"])])
    w = np.clip((q[:, 2] + 1.0) / 3.0, 0, 1)
    for i in range(2):
        S_, E_, W_ = [c.D[f"a{i}{k}"] - fl for k in "SEW"]
        for a, b in ((S_, E_), (E_, W_)):
            ax = b - a
            t = np.clip(((V - a) @ ax) / (ax @ ax), 0, 1)
            d = np.linalg.norm(V - a - t[:, None] * ax, axis=1)
            w = np.minimum(w, np.clip((d - 0.066) / 0.03, 0, 1))
    w = np.minimum(w, np.clip((15.0 - np.abs(q[:, 0])) / 2.5, 0, 1))
    at = me.attributes.new("ris", "FLOAT", "POINT")
    at.data.foreach_set("value", w.astype("f"))
    TB = (-30.0, -3.0, 30.0, 71.0)
    uv = np.stack([(q[:, 0] - TB[0]) / 60, 1 - (q[:, 1] - TB[1]) / 74], 1)
    ul = me.uv_layers.get("i") or me.uv_layers.new(name="i")
    vi = np.empty(len(me.loops), "i")
    me.loops.foreach_get("vertex_index", vi)
    ul.data.foreach_set("uv", uv[vi].astype("f").ravel())
    return c


PL = dict(
    kist=((0.060, -1.05, 1.205), (-0.050, 0.135, 0.728), 12.5, 8.0, 1.27),
    lico=((0.050, -0.72, 1.215), (0.030, 0.50, 1.085), 33, 2.6, 1.13),
    stol=((0.060, -1.05, 1.205), (0.0, 0.50, 0.872), 39, 2.2, 1.50),
)


def scena_ris(f, plan):
    stage("0a0d1a", 0.10)
    s = kit.s
    s.cycles.transparent_max_bounces, s.cycles.transmission_bounces, s.cycles.max_bounces = 20, 12, 14
    materialy()
    zadnik(), divan(), stol()
    kit.place = "stakan"
    stakan(*SG, podstavka(*SG, ZT))
    luzha(), flush()
    c = vadim_ris(f)
    flush()
    svet(0.08)
    tolko_vadim(), svet_stola()
    for n, k in dict(Lico=0.8, Lico2=0.42, Kontur=0.16, Blik=0.0, Holod=0.7).items():  # на лице ровно и мягко
        bpy.data.objects[n].data.energy *= k
    camera(*PL[plan][:3], 0, *PL[plan][3:])
    return c


if __name__ == "__main__":
    a = sys.argv[sys.argv.index("--") + 1 :]
    scena_ris(a[1], a[2])
    preview(a[0], int(a[3]), int(a[4]))

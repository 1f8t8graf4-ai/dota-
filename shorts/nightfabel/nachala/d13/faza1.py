"""Первая фраза в движении: капля с манжеты и стакан → глаза поверх стакана → весь стол.
blender -b --python faza1.py -- karta | kadry <папка> <от> <до> <ширина> <лучи> [шаг]"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from klub13 import *

FPS = 30
KE, KF = (0.085, -1.36, 1.235), 82.0
KD = 14.4


def karta(w=1700, spp=36):
    """Зал один раз в HDR-картинку: дальше он светящийся задник, блики в расфокусе остаются яркими."""
    stage("0a0d1a", 0.10)
    materialy()
    zal()
    camera(KE, (KE[0], KE[1] + 5, KE[2]), KF)
    s = kit.s
    s.render.resolution_x = s.render.resolution_y = w
    s.render.resolution_percentage = 100
    s.cycles.samples, s.cycles.use_denoising, s.cycles.denoiser = spp, True, "OPENIMAGEDENOISE"
    s.cycles.use_adaptive_sampling, s.cycles.adaptive_threshold = True, 0.02
    s.cycles.sample_clamp_direct = 0
    s.render.film_transparent = False
    s.render.image_settings.file_format = "OPEN_EXR"
    s.render.image_settings.color_depth = "16"
    s.render.filepath = str(R13 / "zal.exr")
    bpy.ops.render.render(write_still=True)


def zadnik():
    h = KD * math.tan(math.radians(KF / 2))
    x, y, z = KE[0], KE[1] + KD, KE[2]
    m = bpy.data.materials.new("zal")
    m.use_nodes = True
    nt = m.node_tree
    nt.nodes.clear()
    t = nt.nodes.new("ShaderNodeTexImage")
    t.image = bpy.data.images.load(str(R13 / "zal.exr"))
    u = nt.nodes.new("ShaderNodeUVMap")
    u.uv_map = "i"
    e = nt.nodes.new("ShaderNodeEmission")
    o = nt.nodes.new("ShaderNodeOutputMaterial")
    nt.links.new(u.outputs[0], t.inputs[0]), nt.links.new(t.outputs[0], e.inputs[0]), nt.links.new(e.outputs[0], o.inputs[0])
    c = card("Zadnik zala", m, [(x - h, y, z - h), (x + h, y, z - h), (x + h, y, z + h), (x - h, y, z + h)], "zal")
    c.visible_diffuse = False
    return c


ease = lambda t, a, b: (lambda k: k * k * (3 - 2 * k))(min(1, max(0, (t - a) / (b - a))))
mx = lambda a, b, k: tuple(np.asarray(a) * (1 - k) + np.asarray(b) * k)
"""Планы: (начало, конец)."""
A_, B_, C_ = (0.0, 0.95), (0.95, 2.15), (2.15, 3.70)
"""Голова: (время, файл)."""
GOL = [(0.0, "gv_d"), (1.14, "gv_n1"), (1.20, "gv_n"), (2.15, "gv"), (2.62, "gv_m2"), (2.68, "gv_b"), (2.76, "gv_m2"), (2.82, "gv")]


def kamera(t):
    if t < A_[1]:
        k = ease(t, -0.4, 1.2)
        return mx((-0.315, -0.300, 0.822), (-0.272, -0.262, 0.806), k), mx((-0.090, 0.190, 0.732), (-0.082, 0.180, 0.730), k), 33, 4.5, mx((0.535,), (0.475,), k)[0]
    if t < B_[1]:
        k = ease(t, 0.85, 2.4)
        f = ease(t, 0.98, 1.28)
        e = mx((-0.010, -0.640, 0.800), (0.004, -0.300, 0.990), k)
        return e, mx((0.004, 0.45, 1.010), (0.026, 0.45, 1.130), k), 34, 2.4, mx((0.80,), (1.06 - 0.33 * k,), f)[0]
    k = 1 - (1 - min(1, max(0, (t - C_[0]) / 1.7))) ** 2.2
    return mx((0.075, -1.12, 1.230), (0.085, -1.36, 1.235), k), mx((0.0, 0.50, 0.850), (0.0, 0.50, 0.812), k), 43.5, 2.2, 1.64 + 0.24 * k


def kaplya_s_manzhety(c):
    """Капля набухает на манжете, срывается, по лужице идут круги."""
    D = c.D
    fl = np.array([0, 0, 4.22])
    W, E = D["a0W"] - fl, D["a0E"] - fl
    rub = [o for n, o in c.o if n == "rub"]
    P = np.concatenate([np.array([v.co for v in o.data.vertices]) for o in rub])
    P = P[np.linalg.norm(P - W, axis=1) < 0.09]
    p = P[np.argmin(P[:, 2] + 0.45 * P[:, 0])]  # нижний край манжеты со стороны камеры
    print("манжета", p, "запястье", W, "локоть", E)
    return p


def scena1():
    stage("0a0d1a", 0.10)
    s = kit.s
    s.cycles.transparent_max_bounces, s.cycles.transmission_bounces, s.cycles.max_bounces = 20, 12, 14
    materialy()
    zadnik()
    divan(), stol()
    kit.place = "stakan"
    stakan(*SG, podstavka(*SG, ZT))
    c = vadim(g="gv.npz")
    luzha()
    flush()
    G = {}
    # головы разных поз: меняются целиком, капли остаются на коже
    was = [o for o in layer("vadim").objects if o.name.startswith(("Golova", "Glaz", "Volosy", "Brovi", "Resnicy")) or "kray" in o.name]
    G["gv"] = was
    for n in sorted({g for _, g in GOL} - {"gv"}):
        b = set(layer("vadim").objects)
        kit.place, kit.group = "vadim", "Veki " + n
        golova13(R13 / f"{n}.npz", c.H, "vadim")
        flush()
        G[n] = [o for o in layer("vadim").objects if o not in b]
    svet(0.08)
    tolko_vadim(), svet_stola()
    p = kaplya_s_manzhety(c)
    # капля
    kit.place, kit.group = "stakan", "Kaplya"
    lathe(LIB["kapli"], 0, 0, 0, [(-0.0026, 0), (-0.0024, 0.0011), (-0.0014, 0.0022), (0, 0.0026), (0.0014, 0.0021), (0.0030, 0.0011), (0.0046, 0.0004), (0.0050, 0)], 24)
    kp = flush()[0]
    # лужица с кругами
    n_, m_ = 44, 96
    luz = mesh("Luzhica", LIB["kapli"], [(0, 0, 0)] * (n_ * m_), [(i * m_ + j, i * m_ + (j + 1) % m_, (i + 1) * m_ + (j + 1) % m_, (i + 1) * m_ + j) for i in range(n_ - 1) for j in range(m_)], smooth=True, where="stakan")
    luz.visible_shadow = False
    th = np.linspace(0, 2 * pi, m_, endpoint=False)
    R_ = np.linspace(0, 1, n_)
    kont = 1 + 0.10 * np.sin(2 * th + 1) + 0.07 * np.sin(3 * th + 0.4) + 0.04 * np.sin(5 * th)
    lx, ly = p[0], p[1] - 0.004
    T0, TP = 0.40, 0.40 + math.sqrt(2 * max(0.004, p[2] - ZT) / 9.8)

    led = [(o, o.location.copy(), o.rotation_euler.copy()) for o in bpy.data.objects if o.name.startswith("Led")]
    TL = 0.52  # лёд осел и звякнул о стекло

    def shag(t):
        n = t - TL
        if n > 0:
            for i, (o, p_, q_) in enumerate(led):
                k = 1 - math.exp(-16 * n) * math.cos(38 * n)
                o.location = p_ + Vector((0.0008 * (1 - 2 * i), -0.0006, -0.0022 * k))
                o.rotation_euler = (q_[0] + 0.05 * k * (1 - 2 * i), q_[1] + 0.07 * k, q_[2])
        for q, ob in G.items():
            nado = [g for tt, g in GOL if t >= tt - 1e-6][-1] == q
            for o in ob:
                if o.hide_render == nado:
                    o.hide_render = not nado
        if t < T0:
            k = min(1, 0.55 + 0.45 * t / T0)
            kp.location, kp.scale = (p[0], p[1], p[2] - 0.0012 * k), (0.8 * k, 0.8 * k, k)
        else:
            kp.location, kp.scale = (p[0], p[1], p[2] - 4.9 * (t - T0) ** 2), (0.85, 0.85, 1.1)
        kp.hide_render = TP < t < A_[1] or t >= A_[1]
        tt = max(0, t - TP)
        r0 = 0.023 + 0.003 * ease(t, TP, TP + 0.5)
        rr = R_[:, None] * r0 * kont[None]
        h = 0.0011 * np.clip(1 - R_[:, None] ** 6, 0, 1) ** 0.5
        if tt > 0:
            fr = 0.11 * tt
            h = h + 0.0011 * math.exp(-3.2 * tt) * np.cos((rr - fr) * 2 * pi / 0.0065) * np.exp(-(((rr - fr * 0.6) / (0.004 + fr * 0.6)) ** 2)) * np.clip(1 - R_[:, None] ** 4, 0, 1)
        V = np.stack([lx + rr * np.cos(th), ly + 0.8 * rr * np.sin(th), ZT + 0.0001 + np.maximum(h, 0) * np.ones(m_)], -1)
        luz.data.vertices.foreach_set("co", V.astype("f").ravel())
        luz.data.update()
        e, g, fov, fs, fo = kamera(t)
        camera(e, g, fov, 0, fs, fo)

    return shag


def kadry(pap, a, b, w, spp, sh=1):
    shag = scena1()
    s = kit.s
    s.cycles.use_animated_seed = True
    P = Path(pap)
    P.mkdir(parents=True, exist_ok=True)
    for i in range(a, b, sh):
        f = P / f"{i:04d}.png"
        if f.exists():
            continue
        shag(i / FPS)
        s.frame_current = i
        s.cycles.seed = i
        preview(f, w, spp)
        print("кадр", i, flush=True)


if __name__ == "__main__":
    a = sys.argv[sys.argv.index("--") + 1 :]
    if a[0] == "karta":
        karta()
    else:
        kadry(a[1], int(a[2]), int(a[3]), int(a[4]), int(a[5]), int(a[6]) if len(a) > 6 else 1)

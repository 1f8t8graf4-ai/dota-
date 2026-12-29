"""Разговор в клубе. blender -b --python klubb13.py -- <план> kadry <папка> <от> <до> <ширина> <лучи> [шаг]
план: razg — глаза, наклон, слова; otr — твоё отражение в столе; ruka — пальцы идут по столу и ложатся на колено."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from faza1 import *

NN = 12
S_ = lambda k: (lambda q: q * q * (3 - 2 * q))(min(1.0, max(0.0, k)))
# планы разговора: начало каждого, с
P1, P2, P3, P4, P5, P7, KON = 0.0, 1.3, 3.1, 4.5, 5.6, 6.6, 7.7
UR = (0.0, 0.30, 0.55, 0.80)
"""Рот: (время, открытость)."""
ROT = ((0, 0), (3.12, 0), (3.20, .5), (3.32, .2), (3.42, .7), (3.56, .3), (3.68, .6), (3.82, .2), (3.96, .7), (4.10, .3), (4.22, .55), (4.36, .15), (4.48, 0),
       (4.6, 0), (4.68, .6), (4.84, .2), (5.0, .1), (5.14, .6), (5.3, .2), (5.55, 0), (5.66, .3), (5.76, .7), (5.90, .3), (6.02, .6), (6.16, .2), (6.28, .55), (6.44, .1), (6.6, 0),
       (6.72, 0), (6.80, .45), (6.90, .2), (7.00, .5), (7.12, .2), (7.24, .55), (7.40, .1), (7.7, 0))
MORG = ((0.55, 0.70), (2.55, 2.70), (6.44, 6.60))


def rot(t):
    v = np.interp(t, [a for a, _ in ROT], [b for _, b in ROT])
    return int(np.argmin([abs(v - u) for u in UR]))


def golov(t):
    for a, b in MORG:
        if a <= t < b:
            return "gv_b"
    return f"gvr{rot(t)}"


def nakl(t):
    return int(round(S_((t - P2 - 0.25) / 1.25) * (NN - 1)))


def kam(t):
    k = lambda a, b: ease(t, a, b)
    if t < P2:
        q = k(P1 - 0.3, P2 + 0.3)
        return mx((0.030, -0.34, 1.105), (0.030, -0.25, 1.120), q), mx((0.030, 0.45, 1.165), (0.030, 0.45, 1.175), q), 26, 2.6, mx((0.76,), (0.67,), q)[0]
    if t < P3:
        q = k(P2, P3 + 0.4)
        return mx((0.085, -1.10, 1.235), (0.080, -0.98, 1.215), q), mx((0.005, 0.50, 0.870), (0.020, 0.30, 0.950), q), 43.5, 2.4, mx((1.60,), (1.30,), q)[0]
    if t < P4:
        q = k(P3 - 0.2, P4 + 0.2)
        return mx((0.120, -0.56, 1.175), (0.100, -0.50, 1.165), q), mx((0.045, 0.27, 1.125), (0.045, 0.27, 1.130), q), 33, 2.4, mx((0.76,), (0.70,), q)[0]
    if t < P5:
        q = k(P4 - 0.2, P5 + 0.2)
        return mx((-0.080, -0.330, 0.800), (-0.125, -0.325, 0.792), q), mx((-0.060, 0.160, 0.755), (-0.062, 0.160, 0.755), q), 31, 4.0, 0.455
    if t < P7:
        q = k(P5 - 0.2, P7 + 0.2)
        return mx((-0.075, -0.40, 1.120), (-0.060, -0.34, 1.120), q), mx((0.045, 0.27, 1.130), (0.045, 0.27, 1.135), q), 28, 2.4, mx((0.60,), (0.54,), q)[0]
    q = k(P7 - 0.2, KON + 0.2)
    return mx((0.050, -0.46, 1.135), (0.048, -0.36, 1.140), q), mx((0.045, 0.27, 1.128), (0.045, 0.27, 1.135), q), 31, 2.4, mx((0.66,), (0.56,), q)[0]


def mats_v():
    L = LIB
    return {"kozha": kozha("sheya", T_), "kist": kozha("kist", "cb9370"), "nogot": L["nogot"], "tkan": L["sukno"], "rub": L["rubaha"], "gal": L["galstuk"], "pug": L["pug"]}


VYR = [(-7.2, -6), (-7.8, 2), (-8.0, 8), (-5.4, 15), (0, 26.6), (5.4, 15), (8.0, 8), (7.8, 2), (7.2, -6)]


def grup(name, ly, fn):
    """Всё, что создаёт fn, висит на одной пустышке."""
    e = bpy.data.objects.new(name, None)
    kit.s.collection.objects.link(e)
    b = set(ly.objects)
    fn()
    for o in flush():
        o.visible_shadow = False
    ob = [o for o in ly.objects if o not in b]
    for o in ob:
        if o.parent is None:
            o.parent = e
    return e, ob


def scena_razg(kd):
    stage("0a0d1a", 0.10)
    s = kit.s
    s.cycles.transparent_max_bounces, s.cycles.transmission_bounces, s.cycles.max_bounces = 20, 12, 14
    materialy()
    zadnik(), divan(), stol()
    kit.place = "stakan"
    stakan(*SG, podstavka(*SG, ZT))
    luzha(), flush()
    ly = layer("vadim")
    T = [i / FPS for i in kd]
    F, HH, BB, C0 = {}, {}, {}, None
    ma = mats_v()
    for k in sorted({nakl(t) for t in T}):
        b = set(ly.objects)
        c = Chel(R13 / f"klub/nak{k:02d}.npz", ma, where="vadim", V_=VYR, golova=False)
        F[k], HH[k], BB[k] = [o for o in ly.objects if o not in b], Matrix(c.H.tolist()), Matrix(c.B.tolist())
        C0 = C0 or c
        k0 = min(HH)
    G = {}
    for n in sorted({golov(t) for t in T} | {"gvr0"}):
        kit.place, kit.group = "vadim", "Golova " + n
        G[n] = grup("g " + n, ly, lambda: golova13(R13 / f"{n}.npz", np.array(HH[k0]), "vadim"))
    # капли: на лице едут с головой, на груди — с корпусом
    r = random.Random(5)
    m = LIB["vlaga"]

    def na_lice():
        kit.place, kit.group = "vadim", "Kapli lica"
        me = next(o for o in G["gvr0"][1] if o.name.startswith("Golova kozha")).data
        D = np.load(R13 / "gvr0.npz", allow_pickle=True)
        V = D["v0"]
        ok = np.nonzero((V[:, 2] > 14) & (D["vol"] < 0.03) & (V[:, 1] > -66) & (V[:, 1] < 44) & (np.hypot((np.abs(V[:, 0]) - 30) / 19, (V[:, 1]) / 12) > 1))[0]
        for _ in range(60):
            j = int(r.choice(ok))
            p, q = me.vertices[j].co, me.vertices[j].normal
            kaplya(m, p, q if q.y < 0.2 else -q, r.choice([0.0007, 0.0009, 0.0011, 0.0014, 0.0019]), r.uniform(1.0, 1.6))

    def na_grudi():
        kit.place, kit.group = "vadim", "Kapli kostyum"
        me = C0.pid.data
        k = 0
        while k < 150:
            j = r.randrange(len(me.vertices))
            p, q = me.vertices[j].co, me.vertices[j].normal
            if q.y < -0.2 and p.z > 0.85 and abs(p.x - 0.04) < 0.17:
                kaplya(m, p, q, r.choice([0.0008, 0.0011, 0.0015]), 1.15)
                k += 1

    kl, kg = grup("kapli lica", ly, na_lice), grup("kapli grudi", ly, na_grudi)
    svet(0.08)
    tolko_vadim(), svet_stola()
    # капля с манжеты и лёд для плана со стаканом
    kit.place, kit.group = "stakan", "Kaplya"
    lathe(LIB["kapli"], 0, 0, 0, [(-0.0026, 0), (-0.0024, 0.0011), (-0.0014, 0.0022), (0, 0.0026), (0.0014, 0.0021), (0.0030, 0.0011), (0.0046, 0.0004), (0.0050, 0)], 24)
    kp = flush()[0]
    p = kaplya_s_manzhety(C0)
    led = [(o, o.location.copy(), o.rotation_euler.copy()) for o in bpy.data.objects if o.name.startswith("Led")]

    def shag(i):
        t = i / FPS
        k, g = nakl(t), golov(t)
        for q, ob in F.items():
            for o in ob:
                o.hide_render = q != k
        dy = 0.0012 * sin(2.1 * t)
        kiv = Matrix.Translation(HH[k].translation) @ Euler((radians(1.6 * sin(4.4 * t) * (rot(t) > 0) + 0.8 * sin(1.1 * t)), radians(0.9 * sin(0.9 * t)), radians(1.4 * sin(1.7 * t + 1)))).to_matrix().to_4x4() @ Matrix.Translation(-HH[k].translation)
        MH = Matrix.Translation((0, 0, dy)) @ kiv @ HH[k] @ HH[k0].inverted()
        for q, (e, ob) in G.items():
            e.matrix_world = MH
            for o in ob:
                o.hide_render = q != g
        kl[0].matrix_world, kg[0].matrix_world = MH, BB[k] @ BB[k0].inverted()
        n = t - (P4 + 0.42)
        for j, (o, p_, q_) in enumerate(led):
            q = 1 - math.exp(-16 * n) * math.cos(38 * n) if n > 0 else 0
            w = 0.05 * sin(1.5 * t)
            o.location = p_ + Vector((0.0008 * (1 - 2 * j), -0.0006, -0.0022 * q))
            o.rotation_euler = (q_[0] + 0.05 * q * (1 - 2 * j), q_[1] + 0.07 * q, q_[2] + w)
        u = t - (P4 + 0.30)
        kp.hide_render = not (P4 <= t < P5) or u > 0.2
        kp.location = (p[0], p[1], p[2] - (0.0012 if u < 0 else 4.9 * u * u))
        s.frame_set(i)
        e, g_, fov, fs, fo = kam(t)
        camera(e, g_, fov, 0.5 * sin(0.8 * t), fs, fo)

    return shag


# ------------------------------------------------------------ отражение
def scena_otr(kd):
    """Ты смотришь в стол: в чёрном лаке твоё лицо, губы двигаются. Себя видно только в отражении."""
    stage("0a0d1a", 0.05)
    s = kit.s
    s.cycles.max_bounces, s.cycles.transparent_max_bounces = 12, 24
    materialy()
    L = LIB
    L["lak"] = M("lak", c="2a0f0a", key="rosewood_veneer_02", rep=0.8, grain=1.5, r=(0.02, 0.05), bump=0.05, spec=1.0, ior=2.1, coat=1.0, coatr=0.01)
    divan(), stol()
    kit.place = "stakan"
    stakan(*SG, podstavka(*SG, ZT))
    luzha()
    r = random.Random(8)
    kit.group = "Voda2"
    for _ in range(40):
        a, d = r.uniform(0, 6.28), r.uniform(0.10, 0.36)
        x, y = 0.05 + d * cos(a), -0.24 + d * sin(a) * 0.9
        rr = r.choice([0.0016, 0.0026, 0.0040, 0.0060])
        if hypot(x - ST[0], y - ST[1]) < RT - 0.03 and hypot(x - SG[0], y - SG[1]) > 0.07:
            lathe(L["vlaga"], x, y, ZT, [(0, rr), (rr * 0.18, rr * 0.93), (rr * 0.30, rr * 0.68), (rr * 0.36, rr * 0.3), (rr * 0.37, 0)], 20, r.uniform(0.9, 1.25), 1)
    flush()
    # потолок с огнями: в лаке за головой мягкие круги света
    kit.place, kit.group = "verh", "Ogni"
    L["ogon v"] = glowing("ogon v", "ffb45e", 26)
    L["potolok v"] = M("potolok v", c="120a0c", rough=0.9)
    box(L["potolok v"], 0, 0, 4.3, 9, 9, 0.1, 0)
    for i in range(9):
        for j in range(7):
            bead(L["ogon v"], -2.4 + i * 0.6 + r.uniform(-0.04, 0.04), -2.6 + j * 0.8, 4.0, 0.030)
    flush()
    tn = "d2a07e"
    L["kostyum"] = M("kostyum", c="101116", key="poly_wool_herringbone", rep=0.075, grain=0.8, r=(0.6, 0.85), bump=1.2, sheen=0.35, sheenr=0.4, spec=0.35)
    ma = {"kozha": kozha("sheya m", tn), "kist": kozha("kist m", "c8926e"), "nogot": L["nogot"], "tkan": L["kostyum"], "rub": L["rubaha"], "pug": L["pug"]}
    ly = layer("maks")
    c = Chel(R13 / "klub/maks_o.npz", ma, where="maks", V_=[(-7.2, -6), (-7.8, 2), (-8.0, 8), (-5.4, 15), (0, 24.0), (5.4, 15), (8.0, 8), (7.8, 2), (7.2, -6)], golova=False)
    G = {}
    for k in sorted({rot_o(i / FPS) for i in kd}):
        kit.place, kit.group = "maks", f"Golova m{k}"
        G[k] = grup(f"gm {k}", ly, lambda: golova13(R13 / f"gmo{k}.npz", c.H, "maks", mokr=0.25))
    for o in ly.objects:
        o.visible_camera = False
    H = Matrix(c.H.tolist())
    gl = lambda *p: H @ Vector(p)
    lob, nos = gl(0, 0, 118), gl(0, 20, 110)
    area("Lico m", tuple(Vector(nos) + Vector((-0.55, 0.30, -0.12))), tuple(nos), "ffbe84", 13, 0.35, 0.35, "verh")
    area("Lico m2", tuple(Vector(nos) + Vector((0.55, 0.20, 0.10))), tuple(nos), "86a8ff", 7, 0.20, 0.5, "verh")
    area("Kontur m", tuple(Vector(nos) + Vector((0.3, -0.45, 0.75))), tuple(gl(0, -60, 0)), "ffbf80", 10, 0.4, 0.3, "verh")
    svet_stola()
    area("Steklo", (-0.35, 0.55, 1.1), (SG[0], SG[1], ZT + 0.05), "ffb066", 5, 0.4, 0.4, "verh")
    print("нос", nos, "лоб", lob)

    def shag(i):
        t = i / FPS
        q = rot_o(t)
        kiv = Matrix.Translation(H.translation) @ Euler((radians(1.5 * sin(3.1 * t)), radians(1.2 * sin(1.3 * t)), radians(1.5 * sin(1.9 * t)))).to_matrix().to_4x4() @ Matrix.Translation(-H.translation)
        for k, (e, ob) in G.items():
            e.matrix_world = kiv
            for o in ob:
                o.hide_render = k != q
        s.frame_set(i)
        n = Vector(nos)
        g = Vector((n.x, n.y + 0.045, ZT - (n.z - ZT)))  # отражённое лицо
        k = ease(t, -0.2, DLO + 0.3)
        e = Vector((n.x + 0.03, n.y - 0.17 + 0.03 * k, n.z + 0.20 - 0.05 * k))
        camera(e, g + Vector((-0.005, -0.020, 0)), 33 - 2 * k, 0.8 * sin(1.2 * t), 9.0, (g - e).length)

    return shag


DLO = 1.8
ROTO = ((0, 0), (0.12, 0), (0.20, .6), (0.32, .3), (0.44, .7), (0.60, .2), (0.72, .6), (0.86, .8), (1.00, .3), (1.12, .6), (1.26, .3), (1.40, .6), (1.54, .1), (1.8, 0))


def rot_o(t):
    v = np.interp(t, [a for a, _ in ROTO], [b for _, b in ROTO])
    return int(np.argmin([abs(v - u) for u in UR]))


# ------------------------------------------------------------ рука
def scena_ruka(kd):
    stage("0a0d1a", 0.10)
    s = kit.s
    s.cycles.transparent_max_bounces, s.cycles.transmission_bounces, s.cycles.max_bounces = 16, 10, 12
    materialy()
    zadnik(), divan(), stol()
    kit.place = "stakan"
    stakan(*SG, podstavka(*SG, ZT))
    luzha(), flush()
    # твои колени и край дивана
    L = LIB
    kit.place, kit.group = "nogi", "Bedra"
    br = L["bryuki m"] = M("bryuki m", c="14151b", key="poly_wool_herringbone", rep=0.075, grain=0.8, r=(0.6, 0.85), bump=1.2, sheen=0.35, sheenr=0.4, spec=0.35)
    for sx, kx in ((-1, -0.075), (1, 0.165)):
        A_, B_, C_ = Vector((0.045 + sx * 0.085, -1.25, 0.540)), Vector((kx, -0.615, 0.548)), Vector((kx - 0.01, -0.50, 0.08))
        P_ = [A_ + (B_ - A_) * q for q in np.linspace(0, 0.86, 12)] + [B_ + Vector((0, 0.0, 0.0)) + Vector((0, 0.045 * sin(a), -0.055 * (1 - cos(a)))) for a in np.linspace(0, pi / 2, 7)] + [B_ + (C_ - B_) * q for q in np.linspace(0.25, 1, 8)]
        P_ = np.array([tuple(p) for p in P_])
        n = len(P_)
        Tn = np.gradient(P_, axis=0)
        Tn /= np.linalg.norm(Tn, axis=1, keepdims=True)
        S = np.array([1.0, 0, 0])

        def noga(u, v, P_=P_, Tn=Tn, n=n):
            x = v * (n - 1)
            i = min(int(x), n - 2)
            q = x - i
            p, tt = P_[i] * (1 - q) + P_[i + 1] * q, Tn[i] * (1 - q) + Tn[i + 1] * q
            N_ = np.cross(tt, S)
            N_ /= np.linalg.norm(N_)
            a = 2 * pi * u
            r_ = np.interp(v, [0, 0.5, 0.72, 1], [0.095, 0.066, 0.060, 0.052]) + 0.0032 * abs(sin(17 * v + 1.6 * sin(a + 0.5))) ** 3 * np.interp(v, [0, 0.45, 0.62, 0.9], [0.4, 1, 0.3, 1]) + 0.0045 * np.exp(-((((a - pi / 2 + pi) % (2 * pi) - pi) / 0.07) ** 2))
            return tuple(p + r_ * (cos(a) * S + 0.94 * sin(a) * N_))

        sheet("Noga", br, noga, 64, 150, 0.4, 1.1)
    box(L["barhat"], 0.05, -1.20, 0.36, 1.6, 0.70, 0.18, 0.05)
    box(L["pol"], 0, -0.3, -0.01, 4, 4, 0.02, 0)
    flush()
    ly = layer("vadim")
    ma = mats_v()
    F = {}
    for i in kd:
        b = set(ly.objects)
        c = Chel(R13 / f"klub/shag{i:03d}.npz", ma, where="vadim", V_=VYR, golova=False)
        F[i] = [o for o in ly.objects if o not in b]
        if i == kd[0]:
            kit.place, kit.group = "vadim", "Golova"
            G = grup("golova", ly, lambda: golova13(R13 / "gvr0.npz", c.H, "vadim"))
    svet(0.08)
    tolko_vadim(), svet_stola()
    for nm, k in (("Lico", 0.45), ("Lico2", 0.30), ("Blik", 0.3), ("Kontur", 0.6)):  # рука ближе к лампам, чем лицо: тон тот же
        bpy.data.objects[nm].data.energy *= k
    area("Koleno", (0.75, -0.95, 1.55), (0.17, -0.55, 0.62), "ffc890", 9, 0.4, 0.4, "nogi", spread=80)
    area("Koleno2", (-0.70, -0.70, 1.10), (0.10, -0.55, 0.62), "86a8ff", 5, 0.25, 0.5, "nogi", spread=80)

    def shag(i):
        t = i / FPS - 0.65
        for q, ob in F.items():
            for o in ob:
                o.hide_render = q != i
        s.frame_set(i)
        k, z = ease(t, 0.0, 2.2), ease(t, 2.2, 3.7)
        e = mx(mx((0.110, -0.95, 1.060), (0.120, -0.98, 1.070), k), (0.100, -1.14, 1.190), z)
        g = mx(mx((0.150, -0.20, 0.720), (0.165, -0.32, 0.710), k), (0.150, -0.560, 0.625), z)
        camera(e, g, 34 + 3 * z, 0, 4.0, (Vector(g) - Vector(e)).length)

    return shag


SC = dict(razg=scena_razg, otr=scena_otr, ruka=scena_ruka)


def kadry_b(plan, pap, a, b, w, spp, sh=1):
    kd = list(range(a, b, sh))
    P = Path(pap)
    P.mkdir(parents=True, exist_ok=True)
    kd = [i for i in kd if not (P / f"{i:04d}.png").exists()]
    if not kd:
        return
    shag = SC[plan](kd)
    kit.s.cycles.use_animated_seed = True
    for i in kd:
        shag(i)
        kit.s.cycles.seed = i
        preview(P / f"{i:04d}.png", w, spp)
        print("кадр", i, flush=True)


if __name__ == "__main__":
    a = sys.argv[sys.argv.index("--") + 1 :]
    kadry_b(a[0], a[2], int(a[3]), int(a[4]), int(a[5]), int(a[6]), int(a[7]) if len(a) > 7 else 1)

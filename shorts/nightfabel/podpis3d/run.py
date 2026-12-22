"""Проба: тот же момент с танком, но объёмный. Кадры — в счёте большого ролика, 90..206.

python run.py лист 92,110,128 лист.jpg [столбцов]     кадры на проверку в половину размера
python run.py видео выход.mp4 [звук.wav|-] [142-206]  1080x1920, 30 к/с; можно только часть кадров
python run.py замена был.mp4 стал.mp4 142-206          пересчитать только эти кадры готового ролика
POD, FONTS — как в ../podpis15m
"""
import os, subprocess, sys, time
from multiprocessing import Pool
from base import *

A0, B0, CUTF, BANG = 90, 206, 145, 142
L = np.array([-0.56, -0.50, 0.70])
_S = {}


def key(f, K, p=None):
    """Плавный ход по ключам [(кадр, значение)] — без рывков в ключах."""
    x = [k[0] for k in K]
    v = np.array([np.atleast_1d(k[1]) for k in K], "f8")
    if f <= x[0]:
        return v[0]
    if f >= x[-1]:
        return v[-1]
    i = max(j for j in range(len(x)) if x[j] <= f)
    h = x[i + 1] - x[i]
    d = lambda j: np.zeros(v.shape[1]) if j in (0, len(x) - 1) else (v[j + 1] - v[j - 1]) / (x[j + 1] - x[j - 1])
    t = (f - x[i]) / h
    return (2 * t**3 - 3 * t**2 + 1) * v[i] + (t**3 - 2 * t**2 + t) * h * d(i) + (3 * t**2 - 2 * t**3) * v[i + 1] + (t**3 - t**2) * h * d(i + 1)


HX, HY = -7.2, -1.25  # куда домик поставили


def tank_x(f):
    if f < 160:
        return 5.2 * (1 - out(f, 88, 113, 2.4)) + 0.42 * (f >= BANG) * exp(-(f - BANG) / 7) * min(1, (f - BANG) / 1.5)
    if f < 176:
        return -0.011 * (f - 160) ** 2
    return -2.816 - 0.352 * (f - 176)


def tank_m(f):
    """Место и наклон: качок от выстрела, наезд на домик."""
    x = tank_x(f)
    n = f - BANG
    pit = 5.5 * exp(-n / 8) * sin(n * 0.52) if n > 0 else 0
    if f < 116:
        pit += -2.4 * exp(-abs(f - 107) / 4.0) * io_(f, 98, 107)
    up = io_(f, 175.5, 182) * (1 - io_(f, 186, 192))
    pit += 8.5 * up - 3.0 * io_(f, 186, 191) * (1 - io_(f, 191, 198))
    z = 0.42 * up
    if f > 160 or f < 110:
        z += 0.018 * sin(f * 2.9)
        pit += 0.25 * sin(f * 2.3)
    return T_(x, 0, z) @ R_("y", pit), x


def aim3(f):
    """Башня и пушка: поворот, подъём, откат."""
    th = 27.6 * io_(f, 107, 130) + 1.9 * spring(f, 131, 0.9, 0.35) * (f >= 131) - 2.2 * (io_(f, 135, 136.5) - io_(f, 137.5, 139))
    th *= 1 - io_(f, 160, 173)
    el = 1.6 * io_(f, 110, 130) + (5.5 * (1 - io_(f, 156, 170)) if f >= CUTF else 0)
    n = f - BANG
    rec = 0.62 * min(1, n / 0.8) * exp(-max(0, n - 0.8) / 4.5) if n >= 0 else 0
    return th, el, rec


def house_at(f):
    """Где низ домика, поворот, качание, копоть, насколько раздавлен."""
    if f < CUTF:
        z = mix(7.6, 1.55, back(f, 88, 102, 1.1)) + 0.05 * sin(f * 0.35) + 13 * in_(f, 130, 138, 1.7)  # отдёрнули от дула
        return (-5.7, -5.7, z), 10 - 6 * io_(f, 100, 125), 7 * spring(f, 97, 0.36, 0.10) if f > 97 else 0, 0.0, 0.0
    n = f - CUTF
    p = np.array([-7.0, -3.05, 2.55]) + np.array([0.0, -0.25, 1.5]) * exp(-n / 3.2)
    k = io_(f, 150, 158.5)
    p = p * (1 - k) + np.array([HX, HY, 1.35]) * k
    if f > 160:
        p[2] = max(0.0, 1.35 - 0.058 * (f - 160) ** 2) + 0.16 * abs(spring(f, 164.8, 0.75, 0.42)) * (f > 164.8)
    sw = 17 * exp(-n / 7) * cos(n * 0.55) * (f < 164.8)
    return tuple(p), -90 + 8 * (1 - k), sw, 1.0, io_(f, 176, 180.5)


PIN = 3.14  # высота, за которую держат
HS, HANDK = 0.80, 33.5


def house_m(f):
    p, yaw, sw, so, cr = house_at(f)
    M = T_(*p) @ R_("z", yaw) @ S_(HS) @ T_(0, 0, PIN) @ R_("y", sw) @ T_(0, 0, -PIN)
    return M @ S_(1 + 0.22 * cr, 1 + 0.22 * cr, 1 - 0.87 * cr), p, so


def hand_m(f):
    """Рука держит домик, после 160 разжимает пальцы и уходит вверх."""
    g = min(f, 160)
    p, yaw, sw, _, _ = house_at(g)
    M = T_(*p) @ R_("z", yaw) @ S_(HS) @ T_(0, 0, PIN) @ R_("y", sw)
    if f > 160:
        k = in_(f, 161, 176, 1.8)
        M = T_(1.0 * k, -5.5 * k, 11 * k) @ M @ R_("y", -8 * io_(f, 160, 166))
    return M @ S_(HANDK), io_(f, 158.6, 162)


def camera(f, W_, H_):
    n = f - BANG
    sh = np.zeros(3)
    for h, a, d in ((BANG, 0.20, 5.0), (165, 0.10, 3.2), (177, 0.10, 5.0), (180, 0.08, 6.0)):
        if f >= h:
            m = f - h
            sh += a * exp(-m / d) * np.array([sin(m * 2.7 + h), sin(m * 3.3 + 1), cos(m * 2.9 + h)])
    if f < CUTF:
        E = key(f, [(90, (-4.2, -15.7, 2.75)), (103, (-4.5, -15.0, 2.70)), (113, (-8.9, -13.0, 2.15)), (122, (-12.2, -8.0, 1.55)), (131, (-9.9, -4.35, 1.72)), (142, (-6.5, -3.05, 1.98)), (145, (-6.4, -3.0, 2.0))])
        at = key(f, [(90, (-3.9, 0, 3.25)), (103, (-4.0, 0, 3.15)), (113, (-3.6, -1.2, 2.9)), (122, (-2.6, -0.9, 2.55)), (131, (-1.4, -0.4, 2.45)), (142, (-1.0, -0.25, 2.55)), (145, (-1, -0.25, 2.55))])
        fov = key(f, [(90, 47), (103, 47), (113, 51), (122, 54), (131, 50), (142, 56), (145, 60)])[0]
        ro = key(f, [(90, 0), (103, 0), (113, -4), (122, -5), (131, 1), (145, 0)])[0]
        sh *= 0.35
    else:
        E = key(f, [(145, (-14.6, -2.3, 1.55)), (150, (-15.0, -2.35, 1.45)), (166, (-15.0, -1.9, 1.05)), (182, (-14.2, -0.7, 0.45)), (196, (-13.4, -0.05, 0.21)), (206, (-13.3, 0.0, 0.20))])
        at = key(f, [(145, (-4.6, -2.15, 3.0)), (150, (-4.6, -2.15, 2.9)), (166, (-5.0, -1.1, 2.0)), (182, (-5.0, -0.35, 1.75)), (196, (-5.0, 0.0, 1.35)), (206, (-5.0, 0.0, 0.62))])
        fov = key(f, [(145, 60), (150, 52), (166, 50), (182, 60), (196, 78), (206, 84)])[0]
        ro = key(f, [(145, 2), (150, 0), (206, 0)])[0]
        if f > 164:
            sh += 0.02 * io_(f, 164, 196) * np.array([sin(f * 2.1), sin(f * 2.7), sin(f * 3.1)])
    return View(E + sh * 0.35, at + sh, fov, W_, H_, ro)


# ------------------------------------------------------------ сборка кадра
BITS = 40


def parts():
    if "sc" in _S:
        return _S["sc"], _S["P"]
    s, P = scene()
    cube = Geo()
    cube.box((0, 0, 0), (1, 1, 1), 0)
    cube = cube.done()
    q = rnd(21)
    bm = [WALLM, ROOFM, ROOFM, TRIM, BRICK, TEALM, GRASS, WALLM]
    order = [(P["world"], 1), (P["hull"], 1), (P["turret"], 1), (P["gun"], 1), (P["wheel"], 12), (P["link"], 2 * NL), (P["house"], 1), (P["lamp"], 1), (P["hand"], 1), (cube, BITS)]
    T, G, O, U, k = [], [], [], [], 0
    for g, m in order:
        for i in range(m):
            T.append(g["T"] + k)
            G.append(np.full(len(g["T"]), bm[i % len(bm)]) if g is cube else g["G"])
            O.append(np.full(len(g["T"]), 200 + i) if g is cube else g["O"])
            U.append(g["U"])
            k += len(g["V"])
    s["T"], s["G"], s["O"], s["U"] = np.concatenate(T).astype("i4"), np.concatenate(G).astype("i4"), np.concatenate(O).astype("i4"), np.concatenate(U).astype("f8")
    s["bits"] = dict(p=q.uniform([-1.3, -1.3, 0.3], [1.3, 1.3, 2.6], (BITS, 3)), v=np.stack([q.uniform(-0.34, 0.02, BITS), q.uniform(-0.17, 0.17, BITS), q.uniform(0.16, 0.46, BITS)], 1), s=np.stack([q.uniform(0.25, 0.85, BITS), q.uniform(0.10, 0.30, BITS), q.uniform(0.05, 0.13, BITS)], 1), w=q.uniform(-24, 24, (BITS, 3)), t=q.uniform(0, 4.5, BITS))
    _S["sc"], _S["P"], _S["cube"] = s, P, cube
    return s, P


def put(g, M, V="V", N="N"):
    n = g[N] @ np.linalg.inv(M[:3, :3])
    return g[V] @ M[:3, :3].T + M[:3, 3], n


def pose(f):
    s, P = parts()
    V, N = [P["world"]["V"]], [P["world"]["N"]]

    def add(g, M):
        v, n = put(g, M)
        V.append(v)
        N.append(n)

    TM, x = tank_m(f)
    th, el, rec = aim3(f)
    add(P["hull"], TM)
    TU = TM @ T_(0.1) @ R_("z", th) @ T_(-0.1)
    add(P["turret"], TU)
    GM = TU @ T_(-1.25 + rec, 0, TZ) @ R_("y", -90 + el)
    add(P["gun"], GM)
    a = math.degrees(x / 0.42)
    for sy in (-1, 1):
        for i in range(6):
            add(P["wheel"], TM @ T_(-2.22 + i * 0.888, sy * 1.36, 0.50) @ S_(1, -sy, 1) @ R_("y", a))
    B = belt(x)
    g = P["link"]
    for sy in (-1, 1):
        for M in B:
            add(g, TM @ T_(0, sy * 1.36, 0) @ M)
    HM, hp, so = house_m(f)
    add(P["house"], HM)
    # прожектор водит лучом и цепляется за домик
    tgt = np.array(hp) + [0, 0, 1.6]
    if f < CUTF:
        tgt = np.array([-15.0, -1.0, 0.0]) * (1 - io_(f, 92, 110)) + tgt * io_(f, 92, 110)
        tgt = mix(mix(tuple(tgt), (-4.6, 0.6, 0.0), io_(f, 116, 125)), (-9.5, 3.2, 0.0), io_(f, 123, 135))
    d = un(tgt - LAMP0)
    r = un(np.cross(d, [0, 0, 1.0]))
    add(P["lamp"], fr(LAMP0, r, np.cross(d, r), d))
    M, k = hand_m(f)
    h = P["hand"]
    v, n = put(dict(V=h["V"] * (1 - k) + h["V2"] * k, N=h["N"] * (1 - k) + h["N2"] * k), M)
    V.append(v)
    N.append(n)
    # обломки
    b, cu = s["bits"], _S["cube"]
    for i in range(BITS):
        t = f - 176.4 - b["t"][i]
        if t <= 0:
            V.append(np.full_like(cu["V"], -500.0))
            N.append(cu["N"])
            continue
        p = b["p"][i] * [0.9, 0.9, 0.6] + [HX, HY, 0] + b["v"][i] * [t, t, t] - [0, 0, 0.0145 * t * t]
        w = b["w"][i] * t
        if p[2] < 0.05:
            p[2] = 0.05
        R = R_("z", w[0]) @ R_("x", w[1]) @ R_("y", w[2])
        z = b["s"][i] * 0.95
        V.append(cu["V"] * z @ R[:3, :3].T + p)
        N.append(cu["N"] @ R[:3, :3].T)
    N = np.concatenate(N)
    N /= np.maximum(np.linalg.norm(N, axis=1, keepdims=True), 1e-9)
    mz = (GM @ [0, 0, 4.19, 1])[:3]
    lamp = np.concatenate([LAMP0, d, [cos(rad_(5.6)) ** 2, 27.0 if f < CUTF else 21.0, 0.72]])
    return np.concatenate(V), N, mz, GM[:3, 2], lamp, (hp[0], hp[1], hp[2], so)


def smoke(f, mz, d):
    """Клубы: выстрел, удар домика о дорогу, наезд."""
    B, K = [], []
    q = rnd(31)
    n = f - BANG
    m0, _, _ = _S.setdefault("mz", (None, None, None))
    for i in range(34):
        a, r0, sp, t0, u = q.uniform(-1, 1, 3), q.uniform(0.26, 0.62), q.uniform(0.5, 3.3), q.uniform(0, 2.5), q.uniform(16, 34)
        t = n - t0
        if t <= 0:
            continue
        k = 1 - exp(-t / 4.2)
        side = 1.0 if i % 3 else 2.6  # из прорезей дульного тормоза — вбок
        p = SMK + SMD * sp * k * (0.35 if i % 3 == 0 else 1) + a * [0.5, 0.5, 0.42] * k * side + [0.012 * t, 0, 0.028 * t + 0.5 * k * (i % 4 == 0)]
        g = SMK + SMD * 1.5 * (1 - exp(-n / 4.2)) + [0.012 * n, 0, 0.028 * n]
        B.append((*p, r0 * (0.35 + 1.05 * out(t, 0, 8)) * (1 - io_(t, u * 0.45, u)), *g))
        K.append(FIRE if t < 2.6 + (i % 3) else SMOKE)
    for t0, x, y, c, w in ((164.8, HX, HY, 22, 1.9), (177.0, HX + 1.0, HY, 30, 2.6)):
        for i in range(c):
            a, r0, u, z = q.uniform(0, 6.283), q.uniform(0.16, 0.44), q.uniform(11, 21), q.uniform(0.02, 0.10)
            t = f - t0 - q.uniform(0, 1.2)
            if t <= 0:
                continue
            k = 1 - exp(-t / 3.6)
            B.append((x + cos(a) * (1.1 + w * k), y + sin(a) * (1.1 + w * k), 0.12 + z * t, r0 * (0.4 + out(t, 0, 5)) * (1 - io_(t, u * 0.4, u)) * (1.35 if c > 25 else 1), x + 0.6 * cos(a) * (1.1 + w * k), y + 0.6 * sin(a) * (1.1 + w * k), 0.42))
            K.append(DUST)
    # гарь из трубы и окон
    if CUTF <= f < 176:
        p = house_at(f)[0]
        for i in range(9):
            t = (f * 0.9 + i * 3.1) % 28
            v = (p[0] + 0.5 * sin(i * 2.1) + 0.02 * t, p[1] + 0.45 * cos(i * 1.7), p[2] + 2.4 + 0.085 * t)
            B.append((*v, (0.10 + 0.020 * t) * (1 - io_(t, 15, 28)), *v))
            K.append(SMOKE)
    return B, K


def muzzle0():
    """Дуло в миг выстрела: дым остаётся там, а танк откатывается."""
    TM, _ = tank_m(BANG)
    th, el, _ = aim3(BANG)
    GM = TM @ T_(0.1) @ R_("z", th) @ T_(-0.1) @ T_(-1.25, 0, TZ) @ R_("y", -90 + el)
    return (GM @ [0, 0, 4.3, 1])[:3], GM[:3, 2]


SMK, SMD = muzzle0()


def over(c, f, view, mz, W_):
    """Плоская вспышка поверх: та же звезда, что в рисованной версии."""
    n = f - BANG
    if f > 197:  # под танком темно
        c.drawRect(skia.Rect.MakeWH(4000, 4000), pt("070d26", io_(f, 197, 206) * 0.97))
    if not 0 <= n < 8:
        return
    q = W_ / W
    x, y, w = view.to2d(mz)
    if f < CUTF:
        z = out(n, 0, 1.8, 2)
        c.drawPath(star(x, y, 1900 * z * q, 15, 5, 0.42, 0.2), pt("ff8a2c"))
        c.drawPath(star(x, y, 1330 * z * q, 13, 6, 0.45), pt("fff3b8"))
        c.drawRect(skia.Rect.MakeWH(4000, 4000), pt("fff6d2", io_(n, 1.0, 2.6)))
    else:
        z = 1 - io_(n, 3.0, 6.4)
        if z > 0.02 and w > 0:
            c.drawPath(star(x, y, 520 * z * q, 13, 5, 0.42, 0.2), pt("ff8a2c"))
            c.drawPath(star(x, y, 350 * z * q, 11, 6, 0.45), pt("fff3b8"))
        c.drawRect(skia.Rect.MakeWH(4000, 4000), pt("fff6d2", 0.95 * (1 - io_(n, 3.0, 4.8))))
    


BLUR = [(90, 103, 0.40, 12), (103, 131, 0.42, 18), (131, 142, 0.35, 10), (142, 156, 0.40, 18), (156, 176, 0.38, 12), (176, 200, 0.40, 14), (200, 207, 0.40, 8)]


def halton(i, b):
    f, r = 1.0, 0.0
    while i:
        f /= b
        r += f * (i % b)
        i //= b
    return r


def frame(f, k=1.0, n=None, cap=True):
    """Кадр f: среднее n проходов со сдвигом времени и точек."""
    s, P = parts()
    W_, H_ = int(W * k), int(H * k)
    sh = _S.setdefault(("shot", W_), Shot(W_, H_))
    o, m = next(((o, m) for a, b, o, m in BLUR if a <= f < b), (0.4, 12))
    n = n or m
    acc = np.zeros((H_, W_, 4), "u4")
    for i in range(n):
        t = f + o * (i + 0.5) / n if n > 1 else f
        V, N, mz, d, lamp, so = pose(t)
        B, K = smoke(t, mz, d)
        v = camera(t, W_, H_)
        late = t >= CUTF
        im = sh.go(v, V, N, s, L, np.array([-6.0, -0.5, 0]) if late else np.array([-2.5, -1.5, 0]), 14.0, B, K, (halton(i + 1, 2) - 0.5, halton(i + 1, 3) - 0.5), (halton(i + 1, 5) - 0.5, halton(i + 1, 7) - 0.5), lamp, so)
        q = skia.Surface(im, colorType=skia.kBGRA_8888_ColorType)
        over(q.getCanvas(), t, v, mz, W_)
        q.flushAndSubmit()
        acc += im
    im = ((acc + n // 2) // n).astype("u1")
    im[..., 3] = 255
    if cap and f >= 92:  # раньше звучит хвост прошлой фразы
        from run15 import titles

        q = skia.Surface(im, colorType=skia.kBGRA_8888_ColorType)
        c = q.getCanvas()
        c.scale(k, k)
        titles(c, f)
        q.flushAndSubmit()
    return im[..., :3].copy()


def _one(a):
    return frame(*a)


def video(out_, wav=None, a=A0, b=B0):
    """Кадры a..b; звук только у целого ролика."""
    t = time.time()
    parts()
    cmd = ["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-"] + (["-i", wav] if wav else [])
    cmd += ["-vf", "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p", "-c:v", "libx264", "-preset", "medium", "-crf", "15", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709"] + (["-c:a", "aac", "-b:a", "256k"] if wav else [])
    p = subprocess.Popen(cmd + ["-t", str((b - a) / FPS), "-movflags", "+faststart", out_], stdin=subprocess.PIPE)
    with Pool(4) as pool:
        for i, im in enumerate(pool.imap(_one, [(f,) for f in range(a, b)], 1)):
            p.stdin.write(im.tobytes())
            if i % 30 == 29:
                print(i + 1, "кадров,", round(time.time() - t), "с", flush=True)
    p.stdin.close()
    assert p.wait() == 0
    print("готово", out_, round(time.time() - t), "с")


def patch(src, out_, *rs):
    """Пересчитать только куски готового ролика: замена был.mp4 стал.mp4 142-206."""
    t, n = time.time(), W * H * 3 // 2
    F = [f for r in rs for f in range(*map(int, r.split("-")))]
    raw = lambda px: ["-f", "rawvideo", "-pix_fmt", px, "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-"]
    ff = ["ffmpeg", "-v", "error", "-y"]
    parts()
    with Pool(4) as pool:
        im = b"".join(x.tobytes() for x in pool.imap(_one, [(f,) for f in F], 1))
    q = subprocess.run(ff + raw("bgr24") + ["-vf", "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p", "-f", "rawvideo", "-"], input=im, stdout=subprocess.PIPE, check=True).stdout
    new = {f: q[i * n : (i + 1) * n] for i, f in enumerate(F)}
    a = subprocess.Popen(ff + ["-i", src, "-f", "rawvideo", "-pix_fmt", "yuv420p", "-"], stdout=subprocess.PIPE)
    b = subprocess.Popen(ff + raw("yuv420p") + ["-vf", "setparams=range=tv:colorspace=bt709:color_primaries=bt709:color_trc=bt709", "-c:v", "libx264", "-preset", "medium", "-crf", "15", "-movflags", "+faststart", out_], stdin=subprocess.PIPE)
    for f in range(A0, B0):
        old = a.stdout.read(n)
        b.stdin.write(new.get(f, old))
    b.stdin.close()
    assert a.wait() == 0 and b.wait() == 0
    print("готово", out_, len(F), "кадров заново,", round(time.time() - t), "с")


if __name__ == "__main__":
    if sys.argv[1] == "замена":
        patch(*sys.argv[2:])
    elif sys.argv[1] == "кадр":
        parts()
        with Pool(4) as pool:
            for f, im in zip(sys.argv[3:], pool.imap(_one, [(float(f),) for f in sys.argv[3:]], 1)):
                cv2.imwrite(f"{sys.argv[2]}-{f}.png", im)
    elif sys.argv[1] == "видео":
        r = [int(x) for x in sys.argv[4].split("-")] if len(sys.argv) > 4 else (A0, B0)
        video(sys.argv[2], sys.argv[3] if len(sys.argv) > 3 and sys.argv[3] != "-" else None, *r)
    else:
        F = [float(x) for x in sys.argv[2].split(",")]
        c = int(sys.argv[4]) if len(sys.argv) > 4 else len(F)
        n = int(sys.argv[5]) if len(sys.argv) > 5 else 4
        t = time.time()
        parts()
        print("сцена", round(time.time() - t, 1), "с,", len(_S["sc"]["T"]), "граней")
        with Pool(4) as pool:
            R = pool.map(_one, [(f, 0.5, n) for f in F], 1)
        print("кадры", round(time.time() - t, 1), "с")
        R += [np.zeros_like(R[0])] * (-len(R) % c)
        cv2.imwrite(sys.argv[3], np.vstack([np.hstack(R[i : i + c]) for i in range(0, len(R), c)]), [1, 90])

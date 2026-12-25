"""Герои «Подписи» в объёме рядом с шефом ChatGPT. WHO=vadim|misha|parizh|yulia, OUT=папка, W=ширина, BG=цвет (пусто — прозрачно)."""
exec(open(__import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "geroi3.py")).read())
exec(open(os.path.join(HERE, "zhizn.py")).read())
WHO = os.environ.get("WHO", "vadim")
rr = random.Random(7)


def golova_(K, CZ=1.325, cy=.006):
    def f(az, el, off=0.0):
        a, e = radians(az), radians(el)
        d = V((math.sin(a) * math.cos(e), -math.cos(a) * math.cos(e), math.sin(e))).normalized()
        c = V((0, cy, CZ)); h = K.bvh.ray_cast(c + d * .4, -d)
        return np.array(h[0] + d * off) if h[0] else np.array(c + d * .1)
    return f


def kozha(T, base, ball, zmin=1.07, plechi=False):
    """plechi — оставить плечи и грудь (открытый ворот), иначе кожа кончается под воротником."""
    sk = skinmat(); sk["шар"] = ball
    keep = (lambda c: (c[:, 2] > 1.172) | (abs(c[:, 0]) < plechi + .026 * np.clip((c[:, 2] - 1.105) / .035, 0, 1))) if plechi else (lambda c: (c[:, 2] > 1.175) | (np.hypot(c[:, 0], c[:, 1] - .015) < .086) | ((c[:, 1] < -.03) & (c[:, 2] > 1.13) & (abs(c[:, 0]) < .062)))
    K = Koja(T, sk, zmin=zmin, keep=keep); K.col[:] = lin(base)
    return K


def guby_(T, K, col, a):
    lv = np.zeros(len(T.V)); lv[np.unique(MH.FB[MH.BODY_Q][LIPS])] = 1
    K.col = mixv(K.col, lin(col), lv[K.u] * a)
    return lv


def volosy_pod(K, col, HL, CZ=1.325):
    """Кожа под волосами — цвета волос: граница по углам HL = (азимуты, высоты)."""
    d = K.P - np.array([0, .0, CZ]); el = np.degrees(np.arctan2(d[:, 2], np.maximum(np.linalg.norm(d[:, :2], axis=1), 1e-6))); az = np.degrees(np.arctan2(np.abs(d[:, 0]), -d[:, 1]))
    K.col = mixv(K.col, lin(col), np.clip((el - np.interp(az, *HL)) / 3.0, 0, 1) * (K.P[:, 2] > 1.19))


def glaza(T, K, iris, iris2, lash, look=(0, 0), ir=31, pu=13, white="cfc6bd", up=.0010, lashes=0, lo=.25, wing=.0012, long_=.006):
    cols = dict(pup=mt("Зрачок", "100c16", "плоско"), ir1=mt("Радужка", iris, "плоско"), ir2=mt("Радужка2", iris2, "плоско"), rim=mt("Кайма", "1a1620", "плоско"), wh=mt("Белок", white, "плоско", сила=.74), gl=mt("Искра", "ffffff", "плоско", сила=1.35))
    for i in (0, 1):
        glaz(T, i, cols, look=look, ir=ir, pu=pu)
        resnicy(K, T, i, lash, n=lashes, th=up, wing=wing, lo=lo, long_=long_)


heads0 = lambda: set(scene.objects)

# ============================================================ Вадим
if WHO == "vadim":
    T = Telo(sex=1.0, age=27, muscle=0.45, weight=0.40, height=0.5, k=1.06, pose=ARM, mods={
        "head/head-oval": .45, "head/head-rectangular": .15, "forehead/forehead-scale-vert-decr": .35,
        "пара:eyes/eye-scale-incr": .45, "пара:eyes/eye-height2-incr": .45, "пара:eyes/eye-height1-incr": .35, "пара:eyes/eye-corner2-down": .55, "пара:eyes/eye-bag-incr": .15,
        "nose/nose-scale-vert-decr": .20, "nose/nose-scale-horiz-decr": .30, "nose/nose-point-up": .15, "nose/nose-volume-decr": .2, "nose/nose-hump-decr": .2, "nose/nose-point-width-decr": .2,
        "mouth/mouth-scale-horiz-decr": .10, "mouth/mouth-lowerlip-volume-incr": .10, "mouth/mouth-angles-down": .30, "mouth/mouth-upperlip-volume-decr": .2,
        "chin/chin-width-decr": .15, "chin/chin-prominent-incr": .1, "chin/chin-bones-incr": .25, "пара:cheek/cheek-volume-decr": .10, "пара:cheek/cheek-bones-incr": .25, "eyebrows/eyebrows-angle-up": .5,
        "neck/neck-scale-horiz-decr": .25, "neck/neck-scale-depth-decr": .15, "neck/neck-scale-vert-decr": .4})
    K = kozha(T, "d29f86", (0, .010, 1.295, .082, .105, .125, .34)); L = Lico(T, K); G = golova_(K); ez = L.ez
    for s in (-1, 1):
        pyatno(K, "c06352", (s * .046, -.075, ez - .038), .020, .40); pyatno(K, "86504c", (s * .030, -.10, ez + .008), .011, .45, (1.5, 1, .6)); pyatno(K, "94605c", (s * .031, -.10, ez - .012), .010, .42, (1.4, 1, .5)); pyatno(K, "b8604e", (s * .080, .0, ez - .008), .020, .4)
    pyatno(K, "bf6b58", (0, -.13, L.tip - .002), .011, .38); pyatno(K, "a98a7c", (0, -.10, L.mb - .030), .034, .30, (1.4, 1, .8))
    guby_(T, K, "a65f56", .75)
    if os.environ.get('ОТЛ'):
        q = [n for n in MH._TN if n.startswith('ears/')]; m_ = T.mask(*q) > .25; E_ = T.P[m_]; E_ = E_[E_[:, 0] > 0]; print('УХО', E_.min(0).round(3), E_.max(0).round(3))
        for a in (50, 56, 62, 68, 74, 80, 86):
            print('УХО', a, [tuple(round(float(c), 3) for c in G(a, e)) for e in (20, 5, -10)])
    HL = ([0, 25, 46, 54, 60, 66, 72, 84, 96, 112, 140, 180], [37, 36, 25, 15, 6, -5, -14, -18, -16, -30, -36, -40]); volosy_pod(K, "5a4128", HL); L.nozdri_ten("4a2520"); polost(T, K, L); K.paint()
    h0 = heads0()
    glaza(T, K, "3b617f", "6f98b4", mt("Ресницы", "382820", "плоско"), look=(3, 0), ir=31, pu=12, up=.0008, wing=0, lo=.2)
    b1, b2 = mt("Бровь", "6b4b2e", "плоско"), mt("Бровь2", "4d3420", "плоско")
    for i in (0, 1):
        brov(K, T, i, b1, [(-1.10, 1.92, .85), (-.70, 1.92, 1.1), (.1, 1.74, 1.05), (.95, 1.50, .8), (1.6, 1.14, .4), (1.95, .90, .05)], th=.0027, m2=b2, strokes=14)
    zuby(K, L, mt("Зубы", "d8cbb8", "плоско", сила=.72))
    f1, f2, dk = mt("Складка лица", "8c4f40", "плоско"), mt("Складка мягкая", "b47a66", "плоско"), mt("Тёмная линия", "4c2a28", "плоско")
    L.rot_(dk, .00095);  L.pod_guboy(f1, .0007); L.skladka(f1, .0008); L.meshok(f2, .0008); L.lob(f2, 2, .0007, z0=2.85, w=2.1, gore=.5); L.mezhbrov(f2, .0008)
    hm = mt("Волосы", "8a683f", "волосы", блеск=.10, край=.4)
    P_ = []
    def klok(P, r, w=None, ph=0, wv=.0012):
        P_.append(pryad(krivaya(P, 18), r, hm, w or [.5, 1, 1.05, 1, .85, .3], wave=wv, ph=ph))
    def chub(a, l=0.0, f=None, lob=0.0):
        """Чуб от пробора в сторону: невысокий, концы ложатся на висок; lob — насколько прядь падает на лоб."""
        e0 = 29 + 99 * a; f = max(0, 1 - a * 2.4) if f is None else f
        return [G(26, e0, .002 + l), G(11, e0 + 5, .010 + .005 * f + l), G(-8, e0 + 3 - 5 * f - 3 * lob, .0135 + .006 * f + l), G(-26, e0 - 3 - 7 * f - 9 * lob, .012 + .004 * f + l), G(-43 + 8 * lob, e0 - 12 - 5 * f - 12 * lob, .009 + l), G(-58 + 6 * f + 16 * lob, max(e0 - 27 - 8 * lob, 4), .004 + l)]
    for j in range(120):  # чуб от пробора в сторону
        klok(chub((j + rr.random()) / 120, rr.uniform(0, .003)), rr.uniform(.0040, .0062), ph=rr.uniform(0, 6))
    for j in range(16):  # растрёпанные пряди на лоб
        klok(chub(rr.uniform(0, .10), rr.uniform(.001, .004), lob=rr.uniform(.35, 1.15)), rr.uniform(.0028, .0042), [.5, 1, 1.05, 1, .7, .08], ph=rr.uniform(0, 6), wv=.003)
    for j in range(60):  # короткая сторона
        a = (j + rr.random()) / 60; e0 = 29 + 97 * a
        klok([G(28, e0, .002), G(42, e0 - 3, .010), G(56, e0 - 12, .010), G(69, e0 - 24, .008), G(78 + 30 * a, max(6, e0 - 42) + rr.uniform(-5, 3), .003)], rr.uniform(.0040, .0058), ph=rr.uniform(0, 6))
    for j in range(290):  # виски и затылок
        s = rr.choice((-1, 1)); az0 = rr.uniform(62, 180) if j % 3 else rr.uniform(54, 86); lo_ = float(np.interp(az0, [54, 60, 66, 72, 84, 90, 100, 112, 140, 180], [16, 8, -2, -12, -17, -8, -6, -28, -38, -42])); e0 = rr.uniform(lo_ + 5, 60)
        klok([G(s * az0, e0 + 12, .004), G(s * (az0 + 2), e0 + 3, .0055), G(s * (az0 + 3), e0 - 5, .0045), G(s * (az0 + 4), max(e0 - 13, lo_ - 1), .0025)], rr.uniform(.0040, .0052), [.6, 1, 1, .7])
    H, HB_ = lepka(P_, .0026, hm, smooth=5)
    ms = [mt("Мазок%d" % i, c, "волосы", блеск=.0, край=.3) for i, c in enumerate(("553a1f", "b8925c", "6b4d2b"))]
    for j in range(34):
        P = krivaya(chub(rr.uniform(0, .9) ** 1.2, .010), 22)
        i0 = rr.randrange(0, 9); i1 = min(22, i0 + rr.randrange(8, 15))
        mazok(HB_, P[i0:i1], rr.uniform(.0005, .0011), ms[j % 3], (0, .006, 1.325))
    for j in range(16):
        e0 = rr.uniform(34, 100)
        P = krivaya([G(30, e0, .010), G(42, e0 - 3, .020), G(56, e0 - 12, .018), G(69, e0 - 24, .014), G(80, max(4, e0 - 42), .006)], 18); i0 = rr.randrange(0, 7)
        mazok(HB_, P[i0:i0 + rr.randrange(7, 11)], rr.uniform(.0005, .0009), ms[j % 3], (0, .006, 1.325))
    heads = list(heads0() - h0)
    S_ = Kostum(K, W=.222, D=.178, low=.020, cols=dict(jk="1c2f50", lap="263c60", shirt="cfdae6", tie="8e2a33", seam="41598a", dark="14223c"))
    S_.jacket("notch", gap=.004); S_.rubashka(); S_.vorotnik(loose=1.0); S_.galstuk(.86, loose=1.0); S_.rukava()
    ten_podborodka(S_.ny); POZA0 = dict(yaw=-9, pitch=3, roll=-5)
# ============================================================ Миша Вуду
if WHO == "misha":
    E = "expression/units/caucasian/"
    T = Telo(sex=1.0, age=42, muscle=0.74, weight=0.70, height=0.5, k=1.07, pose=ARM, mods={
        "head/head-square": .50, "head/head-fat-incr": .25, "head/head-scale-horiz-incr": .15, "neck/neck-scale-horiz-incr": .50, "neck/neck-scale-depth-incr": .4, "neck/neck-double-incr": .2, "neck/neck-scale-vert-decr": .4,
        "пара:eyes/eye-scale-decr": .10, "пара:eyes/eye-bag-incr": .35, "пара:eyes/eye-eyefold-down": .3, "пара:eyes/eye-height2-incr": .3,
        "nose/nose-scale-horiz-incr": .50, "nose/nose-volume-incr": .45, "nose/nose-hump-incr": .45, "nose/nose-width3-incr": .35, "nose/nose-scale-depth-incr": .3,
        "mouth/mouth-scale-horiz-incr": .45, "mouth/mouth-lowerlip-volume-incr": .30, "mouth/mouth-angles-up": .4, E + "mouth-corner-puller": .75, E + "eye-left-slit": .35, E + "eye-right-slit": .5, E + "eyebrows-left-extern-up": .8,
        "chin/chin-width-incr": .50, "chin/chin-prominent-incr": .35, "chin/chin-bones-incr": .3, "пара:ears/ear-wing-incr": .5, "пара:ears/ear-scale-incr": .35, "пара:cheek/cheek-bones-incr": .4})
    K = kozha(T, "b27c60", (0, .010, 1.292, .090, .105, .122, .30), zmin=.90, plechi=.094); L = Lico(T, K); G = golova_(K); ez = L.ez
    for s in (-1, 1):
        pyatno(K, "a24e3c", (s * .048, -.075, ez - .038), .022, .45); pyatno(K, "633229", (s * .031, -.10, ez + .008), .012, .55, (1.5, 1, .6)); pyatno(K, "6f3e34", (s * .031, -.10, ez - .012), .010, .5, (1.4, 1, .5)); pyatno(K, "a2503c", (s * .084, 0, ez - .01), .022, .4)
    pyatno(K, "a8503e", (0, -.13, L.tip - .002), .014, .5)
    HL = ([0, 25, 46, 60, 72, 84, 96, 112, 140, 180], [42, 42, 30, 14, -4, -14, -16, -30, -36, -40])
    c0 = K.col.copy(); volosy_pod(K, "7d6256", HL); K.col = c0 * .55 + K.col * .45  # бритая голова
    lv = guby_(T, K, "8f5046", .9)
    x, y, z = K.P.T; ax_ = np.abs(x); zm = (L.mb + L.mt) / 2; w_ = L.mw; us = L.base - .0030
    top_ = np.interp(ax_, [0, .010, w_ * .80, w_ * 1.12, w_ * 1.6, .062, .070, .076, .084], [us, us, us - .0010, us - .0060, zm + .004, zm + .016, zm + .036, zm + .056, zm + .060])
    low_ = np.interp(ax_, [0, .04, .08], [1.158, 1.164, 1.20])
    bm = np.clip((top_ - z) / .0065 + .2, 0, 1) * np.clip((z - low_) / .010, 0, 1) * np.clip((.004 - y) / .012, 0, 1) * np.clip((.0885 - ax_) / .004, 0, 1)
    gb = np.clip(1 - lv[K.u] * 1.3, 0, 1); bm = bm * gb
    K.col = mixv(K.col, lin("2c1e1b"), np.clip(bm * 1.3, 0, 1) * .85); L.nozdri_ten("331512", .8, 1.25); polost(T, K, L); K.paint()
    h0 = heads0()
    glaza(T, K, "3c261a", "6b4428", mt("Ресницы", "1a1012", "плоско"), look=(4, 0), ir=30, pu=13, up=.0010, wing=0, lo=.2)
    b1, b2 = mt("Бровь", "241816", "плоско"), mt("Бровь2", "120c0c", "плоско")
    for i in (0, 1):
        u = .42 if T.eye[i][0] > 0 else 0
        brov(K, T, i, b1, [(-1.12, 1.18 + u * .4, .9), (-.7, 1.36 + u * .6, 1.25), (.2, 1.52 + u, 1.2), (.95, 1.58 + u * 1.1, .95), (1.6, 1.20 + u * .8, .5), (1.95, .84 + u * .4, .05)], th=.0034, m2=b2, strokes=12)
    zuby(K, L, mt("Зубы", "d8cbb8", "плоско", сила=.72))
    f1, f2, dk = mt("Складка лица", "713a2d", "плоско"), mt("Складка мягкая", "8f5843", "плоско"), mt("Тёмная линия", "331a18", "плоско")
    L.rot_(dk, .0012, .95);   L.skladka(f1, .0010); L.meshok(f1, .0009); L.lapki(f1, .0007); L.lob(f2, 3, .0008, z0=2.6, w=3.0); L.mezhbrov(f1, .0009)
    bh = mt("Борода", "33221e", "волосы", блеск=.05, край=.35)
    B_, BB, Nb = boroda_forma(K, bm, .0050, bh)
    bs = [mt("Мазок бороды%d" % i, c, "волосы", блеск=0, край=.2) for i, c in enumerate(("150e0d", "6a4c40", "1d1312"))]
    F_ = K.F; R_ = np.random.default_rng(3); wb = bm[F_].mean(1)
    ar = np.linalg.norm(np.cross(K.P[F_[:, 2]] - K.P[F_[:, 0]], K.P[F_[:, 3]] - K.P[F_[:, 1]]), axis=1)

    def volosok(f, l):
        q = K.P[F_[f]]; u, v = rr.random(), rr.random(); p = (q[0] * (1 - u) + q[1] * u) * (1 - v) + (q[3] * (1 - u) + q[2] * u) * v
        n = V(Nb[F_[f]].mean(0)).normalized(); d = V((p[0] * 7, -.12, -1.0)); d = (d - n * d.dot(n)).normalized(); sd = n.cross(d) * rr.uniform(-.18, .18)
        return [np.array(V(p) + n * .006 + (d + sd * t) * l * t) for t in np.linspace(0, 1, 6)]
    for j, f in enumerate(R_.choice(len(F_), 210, p=(w0 := ar * (wb > .8)) / w0.sum())):  # редкие мазки по росту волос
        mazok(BB, volosok(f, rr.uniform(.010, .020)), rr.uniform(.00035, .0007), bs[j % 3], (0, .0, 1.30))
    for j, f in enumerate(R_.choice(len(F_), 330, p=(w0 := ar * ((wb > .12) & (wb < .75))) / w0.sum())):  # край бороды — короткими волосками
        mazok(BB, volosok(f, rr.uniform(.004, .008)), rr.uniform(.0003, .0005), bs[0 if j % 2 else 2], (0, .0, 1.30), off=.0002)
    zo, tl = mt("Оправа", "d89a3a", "металл"), mt("Линзы", "151020", "лак", блеск=.55)
    OCH, och_ = ochki_na_nos(K, L, zo, tl)

    def lob_zazor(u):  # насколько отодвинуть, чтобы очки легли на лоб
        d = 0
        for q in (-.058, -.034, 0, .034, .058):
            for z in (-.017, .0, .015):
                p = OCH(u) @ V((q, och_[0] + .22 * max(0, abs(q) - .02), och_[1] + z)); d = min(d, K.y(p.x, p.z) - .0035 - p.y)
        return d
    UG = 29.0; OCH0 = OCH(UG, 0, lob_zazor(UG)); print("ОЧКИ зазор", round(lob_zazor(UG), 4))
    heads = list(heads0() - h0)
    S_ = Kostum(K, W=.262, D=.205, low=.008, neck=.012, cols=dict(jk="b9bfcd", lap="cdd2dd", shirt="2d1f45", seam="8f97ab", dark="8a90a4"))
    S_.jk["вид"] = S_.lap["вид"] = "светлая"; S_.shirt["вид"] = "ткань"
    vs = lambda z: max(0, .070 * (z - .965) / .185); vj = lambda z: max(0, .100 * (z - .800) / .35)
    S_.obol("Рубашка", S_.shirt, vs, k=.965, dz=-.010)
    S_.jacket("shawl", vee=.800, gap=.022, vyr=vj); S_.rukava()
    for q in (-1, 1):
        S_.piece("Крыло рубашки", [(q * .088, 1.160), (q * .112, 1.118), (q * .062, 1.052), (q * .030, 1.050), (q * .058, 1.132)], S_.shirt, .010, .0016)
        S_.line("Край рубашки", [(q * vs(z), z) for z in np.linspace(.966, 1.13, 9)], .0022, S_.shirt, -.004)
    zol = mt("Золото", "d69c3c", "металл")
    zp = lambda x: 1.045 + .062 * (abs(x) / .062) ** 1.7 - S_.low
    for i in range(46):
        x_ = -.062 + .124 * i / 45; orb("Звено", (x_, K.y(x_, zp(x_), .0026), zp(x_)), (.0030, .0022, .0030), zol, N=10)
    z0 = zp(0) - .019; y0 = K.y(0, z0, .0050)
    lathe("Медальон", (0, y0, z0), [(-.0025, .0135), (-.0015, .0155), (.0015, .0155), (.0028, .0142), (.0024, .0122)], zol, rot=(pi / 2, 0, 0))
    vm = mt("Буква", "4a2a0e", "плоско"); kk = .80
    for P in ([(-.0055, -.0085), (-.0055, .0085)], [(-.0055, .0085), (.0019, .0079), (.0041, .00455), (.0019, .0012), (-.0055, .0006)], [(-.0055, .0006), (.0031, 0), (.0056, -.00395), (.0031, -.0079), (-.0055, -.0085)]):
        curve("В", [(a * kk, y0 - .0034, z0 + b * kk) for a, b in P], .0012, vm)
    ten_podborodka(S_.ny, extra=(("Кожа лица", .0, (.10, .11, .05)),)); POZA0 = dict(yaw=8, pitch=-2, roll=5)
# ============================================================ босс из Парижа
if WHO == "parizh":
    E = "expression/units/caucasian/"
    T = Telo(sex=1.0, age=60, muscle=0.34, weight=0.24, height=0.6, k=1.05, pose=ARM, mods={
        "head/head-oval": .3, "head/head-rectangular": .5, "head/head-scale-horiz-decr": .40, "head/head-scale-vert-incr": .30, "head/head-fat-decr": .35,
        "пара:eyes/eye-scale-incr": .10, "пара:eyes/eye-eyefold-down": .35, "пара:eyes/eye-corner2-up": .25, "пара:eyes/eye-bag-incr": .35, "пара:eyes/eye-height2-incr": .2, E + "eye-left-closure": .16, E + "eye-right-closure": .16, E + "eyebrows-left-extern-up": .6, E + "eyebrows-right-extern-up": .6,
        "nose/nose-scale-vert-incr": .40, "nose/nose-hump-incr": .55, "nose/nose-scale-horiz-decr": .35, "nose/nose-point-down": .40, "nose/nose-scale-depth-incr": .4,
        "mouth/mouth-upperlip-volume-decr": .6, "mouth/mouth-lowerlip-volume-decr": .2, "mouth/mouth-scale-horiz-decr": .1, "chin/chin-height-incr": .3, "chin/chin-prominent-incr": .35, "chin/chin-width-decr": .25, "chin/chin-cleft-incr": .3,
        "пара:cheek/cheek-bones-incr": .75, "пара:cheek/cheek-volume-decr": .75, "neck/neck-scale-horiz-decr": .3, "neck/neck-scale-vert-incr": .1})
    K = kozha(T, "c69a80", (0, .010, 1.295, .080, .105, .125, .26)); L = Lico(T, K); G = golova_(K); ez = L.ez
    for s in (-1, 1):
        pyatno(K, "ab5c4c", (s * .042, -.075, ez - .035), .018, .35); pyatno(K, "774a44", (s * .030, -.10, ez + .008), .012, .5, (1.5, 1, .6)); pyatno(K, "85564c", (s * .030, -.10, ez - .012), .010, .45, (1.4, 1, .5)); pyatno(K, "8c5c4c", (s * .052, -.06, ez - .062), .017, .5, (1, 1, 1.5))
    guby_(T, K, "965a50", .8)
    HL = ([0, 18, 34, 48, 56, 64, 72, 84, 96, 112, 140, 180], [30, 36, 38, 24, 10, -2, -10, -14, -16, -30, -36, -40]); volosy_pod(K, "6f7484", HL); L.nozdri_ten("4a2520"); polost(T, K, L); K.paint()
    h0 = heads0()
    glaza(T, K, "3f5a6c", "708a9b", mt("Ресницы", "33262a", "плоско"), look=(5, -2), ir=30, pu=12, up=.0008, wing=0, lo=.2)
    b1, b2 = mt("Бровь", "777b87", "плоско"), mt("Бровь2", "565a66", "плоско")
    for i in (0, 1):
        brov(K, T, i, b1, [(-1.05, 1.24, .8), (-.6, 1.46, 1.05), (.25, 1.76, 1.0), (1.0, 1.80, .8), (1.6, 1.42, .4), (1.95, 1.05, .05)], th=.0026, m2=b2, strokes=12)
    zuby(K, L, mt("Зубы", "d8cbb8", "плоско", сила=.72))
    f1, f2, dk = mt("Складка лица", "7f4b3d", "плоско"), mt("Складка мягкая", "a06d59", "плоско"), mt("Тёмная линия", "452625", "плоско")
    L.rot_(dk, .0010);   L.pod_guboy(f1, .0008); L.skladka(f1, .0009); L.meshok(f1, .0009); L.meshok(f2, .0007, d=1.5); L.lapki(f1, .0007); L.lob(f1, 4, .0008, z0=2.7, w=2.7); L.mezhbrov(f1, .0008); L.nosogub(f1, .0010)
    hm = mt("Волосы", "9094a2", "волосы", блеск=.08, край=.5); P_ = []
    dv = lambda a, e: np.array([math.sin(radians(a)) * math.cos(radians(e)), -math.cos(radians(a)) * math.cos(radians(e)), math.sin(radians(e))])

    def nazad(a0, e0, L_, h, r):
        """Прядь назад по дуге большого круга."""
        s = 1 if a0 > 0 else -1; b = abs(a0)
        d0 = dv(a0, e0); d1 = dv(s * float(np.interp(b, [0, 40, 70, 100], [165, 150, 140, 150])), float(np.interp(b, [0, 40, 70, 100], [30, 16, 2, -16])))
        om = math.acos(np.clip(d0 @ d1, -1, 1)); P = []
        for i in range(8):
            t = i / 7 * L_; q = (math.sin((1 - t) * om) * d0 + math.sin(t * om) * d1) / math.sin(om)
            aa, ee = math.degrees(math.atan2(q[0], -q[1])), math.degrees(math.asin(np.clip(q[2], -1, 1)))
            P.append(G(aa, ee, .001 + (.0190 * h if b < 42 else .0105 * h) * math.sin(min(1, i / 7 * 2.0 + .05) * pi / 2)))
        return krivaya(P, 18)
    for j in range(430):
        a0 = rr.uniform(-104, 104); e0 = float(np.interp(abs(a0), *HL)) + 2 + (rr.uniform(0, 62) if j % 3 else rr.uniform(0, 4)) * (1 if abs(a0) < 66 else .5)
        P_.append(pryad(nazad(a0, e0, rr.uniform(.7, 1.0), rr.uniform(.85, 1.05), 0), rr.uniform(.0038, .0056), hm, [.7, 1, 1, 1, 1, .8], wave=.001, ph=rr.uniform(0, 6)))
    H, HB_ = lepka(P_, .0026, hm, smooth=5)
    ms = [mt("Мазок%d" % i, c, "волосы", блеск=0, край=.3) for i, c in enumerate(("5c606e", "c3c7d1", "70748a"))]
    for j in range(80):
        a0 = rr.uniform(-96, 96); e0 = float(np.interp(abs(a0), *HL)) + rr.uniform(3, 50) * (1 if abs(a0) < 60 else .4)
        P = nazad(a0, e0, .8, 1.5, 0); i0 = rr.randrange(0, 5); mazok(HB_, P[i0:i0 + rr.randrange(7, 12)], rr.uniform(.0005, .0011), ms[j % 3], (0, .006, 1.325))
    um = [mt("Усы%d" % i, c, "плоско") for i, c in enumerate(("7f838f", "a4a8b3", "5b5f6b"))]
    zu_ = L.mt * .62 + L.base * .38
    for s in (-1, 1):
        dorozhka(K, [(s * .0022, zu_ + .0016, .9), (s * .010, zu_ + .0012, 1.15), (s * .019, zu_ - .0020, .85), (s * .0285, zu_ - .0075, .06)], .0023, um[0], off=.0002, name="Ус")
        for j in range(9):
            t = rr.random(); x0 = .003 + .018 * t; zz = zu_ + .0024 - .0052 * t * t + rr.uniform(-.0014, .0010)
            dorozhka(K, [(s * x0, zz, .6), (s * (x0 + .004), zz - .0014, 1), (s * (x0 + .009), zz - .0044, .05)], .00045, um[1 + j % 2], off=.0022, name="Ус2")
    heads = list(heads0() - h0)
    S_ = Kostum(K, W=.196, D=.160, low=.026, cols=dict(jk="431a2a", lap="562436", shirt="d9d6d3", seam="8a4a5e", dark="260e18"))
    S_.jacket("peak", gap=.006, vee=.890); S_.rubashka(.93); S_.vorotnik(top=.014)
    pl, tk = mt("Платок", "22375c", "ткань"), mt("Горошек", "bfae7c", "плоско")
    S_.add(loft("Узел платка", [(1.070, .016, .010, -.176), (1.092, .034, .020, -.166), (1.118, .042, .026, -.150), (1.138, .044, .026, -.134), (1.152, .036, .020, -.124)], pl, None))
    S_.piece("Платок", [(-.030, 1.100), (-.046, 1.010), (-.020, .945), (.020, .945), (.046, 1.010), (.030, 1.100)], pl, .016, .0018, puff=.008)
    for q, w in ((-1, 1), (1, 1)):
        S_.line("Складка", [(q * .006, 1.088, .05), (q * .018, 1.040, 1), (q * .014, .975, .05)], .0012, mt("Складка платка", "14223e", "плоско"), .026)
    for i in range(9):
        for j in range(5):
            x_, z_ = -.034 + .017 * j + (i % 2) * .0085, 1.078 - i * .0145
            if abs(x_) < .036 - max(0, 1.0 - z_) * .32:
                S_.add(orb("Точка", (x_, S_.fr(x_, z_) - .0255, z_), (.0019, .0010, .0019), tk, N=8) if False else lathe("Точка", (x_, S_.fr(x_, z_) - .0262, z_), [(-.0006, .0018), (.0006, .0018)], tk, rot=(pi / 2, 0, 0), N=10))
    S_.platok(mt("Платочек", "d9c9a0", "светлая"), 1); S_.rukava()
    ten_podborodka(S_.ny, extra=(("Платок", .45, (.10, .13, .06)), ("Узел платка", .5, (.10, .13, .06)))); POZA0 = dict(yaw=10, pitch=-6, roll=-2)
# ============================================================ Юля
if WHO == "yulia":
    E = "expression/units/caucasian/"
    T = Telo(sex=0.0, age=22, muscle=0.40, weight=0.38, height=0.5, k=1.07, pose=ARM, mods={
        "forehead/forehead-scale-vert-decr": .55, "head/head-scale-vert-decr": .10, "head/head-oval": .55, "head/head-scale-horiz-decr": .05,
        "пара:eyes/eye-scale-incr": .80, "пара:eyes/eye-corner2-up": .50, "пара:eyes/eye-height2-incr": .55, "пара:eyes/eye-height1-incr": .30, "пара:eyes/eye-height3-incr": .35, "пара:eyes/eye-bag-decr": .6,
        "nose/nose-scale-horiz-decr": .55, "nose/nose-scale-vert-decr": .30, "nose/nose-point-up": .30, "nose/nose-volume-decr": .45, "nose/nose-width3-decr": .4, "nose/nose-point-width-decr": .35, "nose/nose-scale-depth-decr": .2,
        "mouth/mouth-upperlip-volume-incr": .45, "mouth/mouth-lowerlip-volume-incr": .55, "mouth/mouth-cupidsbow-incr": .35, "mouth/mouth-angles-up": .35, E + "mouth-corner-puller": .42, E + "eye-left-closure": .09, E + "eye-right-closure": .09,
        "chin/chin-width-decr": .45, "chin/chin-height-decr": .25, "chin/chin-triangle": .30, "chin/chin-jaw-drop-decr": .35,
        "пара:cheek/cheek-bones-incr": .45, "пара:cheek/cheek-volume-decr": .05, "neck/neck-scale-horiz-decr": .35, "neck/neck-scale-depth-decr": .25})
    K = kozha(T, "d3a08a", (0, .010, 1.295, .080, .105, .122, .46), zmin=.93, plechi=.100); L = Lico(T, K); G = golova_(K, cy=.004); ez = L.ez
    for s in (-1, 1):
        pyatno(K, "c65f54", (s * .046, -.075, ez - .040), .020, .48); pyatno(K, "85443f", (s * .031, -.10, ez + .0105), .0115, .50, (1.55, 1, .62)); pyatno(K, "a4594d", (s * .031, -.10, ez - .010), .010, .22, (1.5, 1, .6)); pyatno(K, "b8604e", (s * .076, 0, ez - .008), .018, .35)
    pyatno(K, "c87a66", (0, -.12, L.tip), .008, .40)
    lv = guby_(T, K, "b04a50", 1.0)
    HL = ([0, 15, 30, 45, 60, 78, 90, 110, 140, 180], [25, 22, 14, 2, -8, -16, -18, -34, -46, -52]); volosy_pod(K, "20130f", HL); L.nozdri_ten("6a332c", .7, .85); polost(T, K, L); K.paint()
    gub = skinmat("Губы"); gub["вид"] = "губы"; gub["блеск"] = .26; gub["край"] = .3; razrezat(K, LIPS, gub)
    h0 = heads0()
    lash, b1, b2 = mt("Тушь", "160f16", "плоско"), mt("Бровь", "3c2722", "плоско"), mt("Бровь2", "2a1a17", "плоско")
    glaza(T, K, "4a2e1a", "865527", lash, look=(5, -1), ir=33, pu=14, white="d9cec6", up=.0011, lashes=5, lo=.28, wing=.0050, long_=.0088)
    for i in (0, 1):
        brov(K, T, i, b1, [(-1.05, 1.18, .75), (-.70, 1.32, 1.05), (.05, 1.55, 1.05), (.80, 1.66, .85), (1.45, 1.38, .45), (1.85, 1.02, .05)], th=.0024, m2=b2, strokes=12)
    zuby(K, L, mt("Зубы", "d8cbb8", "плоско", сила=.72))
    f1, f2, dk = mt("Складка лица", "9a5c50", "плоско"), mt("Складка мягкая", "bd8672", "плоско"), mt("Тёмная линия", "5e2a2c", "плоско")
    L.rot_(dk, .0008, .97);  L.skladka(f1, .0008)
    # ---- волосы: пробор чуть сбоку; слева от зрителя падают вперёд, справа уходят за плечо
    hm = mt("Волосы", "3a241f", "волосы", блеск=.26, край=.14); XP = -.012
    A_ = [0, .12, .30, .60, 1.0]; tab = lambda a, q: float(np.interp(a, A_, q))

    def pr(s, a, lift=0.0, out_=0.0, end=0.0):
        """Направляющая: a — 0 у лба … 1 на затылке."""
        u = tab(a, [25, 42, 66, 96, 132]); f = 1 - a; vp = s < 0
        P = [G(s * 1.5 + math.degrees(math.asin(XP / .09)) * (u < 90) * math.cos(radians(min(u, 90))) * .8, u, .004 + lift)]
        P[0][0] = XP + s * .001
        P.append(G(s * tab(a, [12, 24, 42, 70, 120]), tab(a, [22, 38, 60, 74, 70]), .0140 + lift + .005 * f))
        P.append(G(s * tab(a, [27, 46, 72, 96, 126]), tab(a, [9, 23, 42, 48, 42]), .0165 + lift + .005 * f))
        P.append(G(s * tab(a, [44, 62, 82, 100, 124]), tab(a, [-9, 4, 19, 21, 16]), .0160 + lift + out_ * .5))
        if vp:
            P += [np.array([s * (tab(a, [.0770, .0890, .099, .102, .092]) + out_), tab(a, [-.060, -.042, -.006, .030, .070]), 1.268]),
                  np.array([s * (tab(a, [.0800, .0920, .104, .108, .096]) + out_), tab(a, [-.064, -.050, -.016, .032, .074]), 1.212]),
                  np.array([s * (tab(a, [.0820, .0980, .114, .116, .100]) + out_ * 1.3), tab(a, [-.098, -.086, -.046, .034, .076]), 1.148]),
                  np.array([s * (tab(a, [.0700, .0860, .104, .118, .102]) + out_ * 1.5), tab(a, [-.176, -.172, -.146, .040, .078]), 1.072]),
                  np.array([s * (tab(a, [.0800, .0860, .092, .114, .098]) + out_ * .4), tab(a, [-.206, -.206, -.200, .040, .076]), .955 + end * .8])]
        else:
            P += [np.array([s * (tab(a, [.0800, .0890, .097, .099, .090]) + out_), tab(a, [-.044, -.026, .004, .034, .070]), 1.268]),
                  np.array([s * (tab(a, [.0800, .0880, .097, .100, .092]) + out_), tab(a, [-.024, -.008, .014, .044, .078]), 1.212]),
                  np.array([s * (tab(a, [.0860, .0930, .102, .104, .094]) + out_ * 1.3), tab(a, [.014, .026, .042, .060, .088]), 1.150]),
                  np.array([s * (tab(a, [.1020, .1060, .110, .108, .096]) + out_ * 1.4), tab(a, [.062, .070, .080, .088, .100]), 1.085]),
                  np.array([s * (tab(a, [.1040, .1060, .108, .104, .094]) + out_), tab(a, [.084, .090, .098, .104, .112]), 1.00 + end])]
        return P
    P_ = []; W_ = [.55, .95, 1.05, 1.05, 1, .75, .10]
    for j in range(40):
        x_ = -.092 + .184 * j / 39; y_ = .050 + .036 * (1 - (x_ / .096) ** 2)
        P_.append(pryad(krivaya([(x_ * .70, .050, 1.355), (x_ * .92, y_ + .004, 1.31), (x_, y_ + .010, 1.22), (x_ * 1.04, y_ + .020, 1.12), (x_ * 1.08, y_ + .030, 1.03), (x_ * 1.05, y_ + .030, .95)], 14), .0085, hm, [.8, 1, 1, 1, 1, .9, .7]))
    for s in (-1, 1):
        for j in range(170):
            a = min(1, (j + rr.random()) / 170) ** 1.15
            P = snaruzhi(K, krivaya(pr(s, a, lift=rr.uniform(0, .004), out_=rr.uniform(-.002, .006), end=rr.uniform(-.03, .03)), 30), .0065)
            P_.append(pryad(P, rr.uniform(.0052, .0080), hm, W_, wave=.0210, ph=.6 + 2.6 * a + (0 if s < 0 else 1.4) + rr.uniform(-.25, .25)))
    H, HB_ = lepka(P_, .0031, hm, smooth=7)
    ms = [mt("Мазок%d" % i, c, "волосы", блеск=0, край=.3) for i, c in enumerate(("180d0c", "6e4834", "20120f", "54362a"))]
    for s in (-1, 1):
        for j in range(56):
            a = rr.uniform(0, 1) ** 1.3
            P = krivaya(pr(s, a, lift=.010, out_=.006), 30); P = np.array([(p[0] + .0210 * (i / 29) * math.sin(.6 + 2.6 * a + (0 if s < 0 else 1.4) + i / 29 * 7.5), p[1], p[2]) for i, p in enumerate(P)])
            i0 = rr.randrange(0, 17); mazok(HB_, P[i0:i0 + rr.randrange(8, 14)], rr.uniform(.0005, .0011), ms[j % 4], (0, .02, 1.325))
    heads = list(heads0() - h0)
    # ---- светлая кофта, парка с мехом, цепочка
    S_ = Kostum(K, W=.190, D=.165, low=.022, neck=.010, cols=dict(jk="3b3f2b", lap="4a4f36", shirt="cbbfb2", seam="6b7350", dark="262b1a"))
    vk = lambda z: .092 * math.sqrt(max(0, 1 - ((1.178 - z) / .096) ** 2)) if z < 1.178 else .092
    vp_ = lambda z: float(np.interp(z, [.5, .86, 1.00, 1.08, 1.13, 1.16, 1.19], [.050, .058, .072, .088, .104, .125, .15]))
    S_.obol("Кофта", S_.shirt, vk, k=.955, dz=-.010, shov=False)
    S_.line("Кант", [(vk(z) * q, z) for q, z in [(1, z) for z in np.linspace(1.150, 1.0826, 12)] + [(-1, z) for z in np.linspace(1.0826, 1.150, 12)]], .0026, S_.shirt, -.0035)
    S_.obol("Парка", S_.jk, vp_, k=1.03, th=.010); S_.rukava(tol=1.08)
    M_ = [S_.w((q * vp_(z), S_.fr(vp_(z), z) - .012, z)) for q, z in [(-1, z) for z in np.linspace(.84, 1.150, 26)]]
    M2 = [S_.w((q * vp_(z), S_.fr(vp_(z), z) - .012, z)) for q, z in [(1, z) for z in np.linspace(1.150, .84, 26)]]
    zad = [(-.104, .030, 1.150), (-.082, .076, 1.166), (0, .100, 1.172), (.082, .076, 1.166), (.104, .030, 1.150)]
    R = krivaya([np.array(p) for p in M_[::3]] + [np.array(p) for p in zad] + [np.array(p) for p in M2[::3]], 170)
    D = np.gradient(R, axis=0); D /= np.linalg.norm(D, axis=1, keepdims=True); mm = mt("Мех", "9c8263", "ткань"); Q_ = []

    def okolo(i):
        b = rr.uniform(0, 2 * math.pi); e1 = np.cross(D[i], [0, 0, 1.0]); e1 /= np.linalg.norm(e1); e2 = np.cross(e1, D[i])
        return e1 * math.cos(b) + e2 * math.sin(b)
    Q_.append(curve("Основа меха", [tuple(p) for p in R[::4]], .0150, mm))
    for j in range(420):  # комья
        i = rr.randrange(len(R)); w = .0100 + .0050 * math.sin(math.pi * i / (len(R) - 1)); p = R[i] + okolo(i) * w * rr.uniform(.5, 1.0)
        Q_.append(orb("Ком", tuple(p), (rr.uniform(.0070, .0105),) * 3, mm, N=10))
    F_, FB_ = lepka(Q_, .0030, mm, smooth=8, name="Мех лепкой")
    for k, (c, n_, r0, l0) in enumerate((("5f4a34", 1500, .00060, .013), ("8c7253", 2800, .0008, .015), ("b9a07c", 3000, .0007, .016), ("dccbae", 1500, .00048, .015))):
        W_ = []
        for j in range(n_):
            i = rr.randrange(len(R)); n = okolo(i); h = FB_.find_nearest(V(R[i] + n * .026)); p = np.array(h[0]); nn = np.array(h[1])
            d_ = nn * rr.uniform(.35, .9) + np.array([n[0] * .3, n[1] * .3, -.75]) + D[i] * rr.uniform(-.35, .35); d_ /= np.linalg.norm(d_); l = l0 * rr.uniform(.6, 1.15)
            W_.append(([(*(p - nn * .001), .8), (*(p + d_ * l * .5 + nn * .001), 1.0), (*(p + d_ * l + np.array([0, 0, -l * .22])), .08)], r0 * rr.uniform(.8, 1.3)))
        mnogo("Ворс", W_, mt("Ворс%d" % k, c, "ткань", край=.5))
    zol = mt("Золото", "d69c3c", "металл"); zc_ = lambda x: 1.096 + .040 * (abs(x) / .058) ** 1.8 - S_.low
    curve("Цепочка", [(x_, K.y(x_, zc_(x_), .0010), zc_(x_)) for x_ in np.linspace(-.058, .058, 40)], .00075, zol)
    orb("Кулон", (0, K.y(0, zc_(0) - .005, .002), zc_(0) - .005), (.0036, .0018, .0046), zol, N=16)
    SHADES["Кожа лица"] = [((0, S_.ny - .045, 1.150), (.085, .10, .045), .42)]
    ten_podborodka(S_.ny, k=.30); POZA0 = dict(yaw=-11, pitch=2, roll=5)
RIG = Rig(K, T, heads)
if WHO == "misha":
    RIG.ochki0 = OCH0
if os.environ.get("KLIP"):  # движение: сцена лежит в отдельном файле
    exec(open(os.environ["KLIP"]).read())
else:
    RIG.kadr(**POZA0)
    cam = camera("П", (.17, -1.60, 1.300), (0, -.05, float(os.environ.get("CZ", 1.215))), float(os.environ.get("LENS", 92)), 0)
    snyat(cam, os.path.join(os.environ.get("OUT", "."), WHO + ".png"), w=int(os.environ.get("W", 540)), h=int(os.environ.get("W", 540)) * 16 // 9, s=int(os.environ.get("SMP", 6)), bg=os.environ.get("BG") or None)

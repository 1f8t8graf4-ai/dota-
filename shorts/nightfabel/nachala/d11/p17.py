"""«Всю ночь ты ищешь Мишу, забираешь деньги и сразу едешь к Вадиму, отдать его половину.»
Ночной проспект из-за руля, часы бегут на стекле; сумка падает на задний диван; навигатор ведёт к Вадиму; ремень защёлкивает сумку."""
from forma import *
import kino, ulitsa11 as Ul, salon11 as Sa
import mixkit as MX, night
from go import Far, Near

T0 = at("Всю ночь") - 0.05
T1 = at("Мишу, забираешь") + 0.36
LAND = at("забираешь деньги") + 0.27
T2 = at("и сразу") - 0.05
T3 = at("отдать его") - 0.05
KLIK = at("половину. А он") + 0.10
DUR = at("А он уже") - 0.05
CX = -9.0


def init():
    Ul.init(), Sa.init()


def kd(t, m=2):
    """Начало кадра готового ролика: цифры не двоятся, меняются раз в m кадров."""
    if os.environ.get("KARTA"):  # времена кадров берём из карты ролика
        if "т" not in _K:
            _K["т"] = np.sort(np.asarray(json.load(open(os.environ["KARTA"], encoding="utf8"))["t"], "f8"))  # вставки стоят в карте не по порядку
        return float(_K["т"][max(0, int(np.searchsorted(_K["т"], t + 1e-6, "right")) - 1) // m * m])
    d = 1.18 / 30
    return (math.floor((t - 26.045) / d + 1e-4) // m * m) * d + 26.045


_K = {}


def chasy(k):
    """Время от 23:10 до 04:50."""
    m = int(23 * 60 + 10 + 340 * k)
    return f"{m // 60 % 24:02d}:{m % 60:02d}"


def hud(c, v, m, kmh, a=1.0):
    """Проекция на лобовое: часы крупно, скорость мельче."""
    P = [(CX + x, v[0][1] + 2.2, z) for x, z in ((-0.98, 0.99), (0.44, 0.99), (0.44, 1.62), (-0.98, 1.62))]

    def f(q):
        for bl, al in ((130, 0.55), (45, 0.45), (0, 1.0)):
            p = lambda col: pt(col, al * a, blur=bl) if bl else pt(col, al * a)
            lab(q, m, 36, 11, 15, BLACK(), p("8ce4ff" if bl else "dcf8ff"))
            lab(q, f"{kmh} км/ч", 36, 26, 5, BLACK(), p("ffd08c" if bl else "ffe8c4"))

    kk = c.getTotalMatrix().getScaleX()
    view = go.View(*v[:3], int(round(W * kk)), int(round(H * kk)), v[3])
    MX.pic(c, view, kk, P, 72, 32, f)


import go


def mashina(y):
    return T_(CX, y, 0)


def ulica(t, y, v, rassvet=0.0, dozhd=0.0, seed=9, n=26, v0=9.0, skor=0.0):
    X = Heap()
    Ul.town(X)
    Ul.svet(X, y + 12, 1)
    Ul.potok(X, t, seed=seed, n=n, hole=(CX, y, 26), eye=(CX, y), v0=v0)

    def over(c):
        if rassvet > 0:
            c.drawRect(skia.Rect.MakeWH(W, H), skia.Paint(Shader=lin(0, 200, 0, 1000, [C("4c3c9c", 0.25 * rassvet), C("f08c94", 0.42 * rassvet), C("ffc890", 0.50 * rassvet)], [0, 0.72, 1]), BlendMode=skia.BlendMode.kScreen))
        if dozhd:
            kk = c.getTotalMatrix().getScaleX()
            view = go.View(*v[:3], int(round(W * kk)), int(round(H * kk)), v[3])
            MX.rain(c, view, kk, t, v=(0, skor, 0), n=360, seed=5, near=1.2, a=0.40 * dozhd)

    return X, over


def fonari(X, y, dy=0.0, k=0.55):
    """Свет фонарей пробегает по салону."""
    for i in range(int(y // night.LY) - 1, int(y // night.LY) + 3):
        for s in (-1, 1):
            X.light((s * 11.2, i * night.LY, 9.7), "ffca88", 26.0, k)


def pered_(t, y, v, rul=0.0, dv=4.0, ekran=None, tn=None):
    """Слой переда салона с рулём и экранами."""
    D = Sa.init()
    M = mashina(y)
    X = Heap()
    X.add(D["перёд"], M).add(D["капот"], M), X.add(D["руль"], M @ Sa.RULM @ R_("z", rul))
    Y_ = Sa.Sbor()
    Sa.dvorniki(Y_, dv)
    for a, b in Y_:
        X.add(a, M @ b)
    X.light((CX - 0.36, y + 0.30, 0.93), "a8c8ff", 0.75, 0.35), X.light((CX - 0.02, y + 0.30, 1.08), "9cc4ff", 0.55, 0.30), X.light((CX + 0.0, y - 0.05, 1.27), "ffd8a0", 1.5, 0.30)
    fonari(X, y)

    def over(c, w, k_, *_):
        Sa.na_ekran(c, w, k_, M @ Sa.TELM, 0.0735, 0.1565, 390, 830, ekran)

    return Near((D["pl"], X, v, ((CX, y + 0.3, 1.0), 1.1), None, over), line=0.003, key=171)


def s1(t):
    k = cl((t - T0) / (T1 - T0))
    y = -150 + 62 * (t - T0) * 1.05
    kk = 0.03 + 0.97 * cl((kd(t) - T0) / (T1 - T0)) ** 0.92
    E = np.array([CX - 0.270, y + 0.01 + 0.05 * k, 1.135]) + np.array([0.0012 * sin(t * 23), 0, 0.0018 * sin(t * 31)])
    A = E + np.array([0.135, 1.0, -0.135])
    v = (E, A, 60, 0.6 * sin(t * 5))
    X, ov = ulica(t, y, v, rassvet=io_(k, 0.45, 1.0))
    vyv(X, y)
    n = 3 + int(15 * kk)
    kino.look(vin=0.36, con=0.15, sat=1.08, bloom=0.22)
    return [Far((Ul.init()["pl"], X, v, ((CX, y + 14, 2), 26.0)), soft=1.6, over=ov), lambda c: hud(c, v, chasy(kk), 96), pered_(t, y, v, rul=5 * sin(t * 6), ekran=Sa.zvonok("МИША ВУДУ", n))]


_V = {}


def vyv(X, y):
    """Неоновые вывески клубов на кронштейнах вдоль проспекта."""
    if "г" not in _V:
        D = Ul.init()
        tx, g = D["tx"], Geo()
        q = rnd(12)
        j = 0
        for i in range(-20, 24):
            yy = i * 13.0 + 4
            for s in (-1, 1):
                nm = f"н{j % 6}"
                w, h = Ul.NEONY[j % 6][1:3]
                k = 1.35
                x = s * (Ul.FX - 0.35) - (w * k if s > 0 else 0)
                z = 5.6 + 2.2 * ((i + (s > 0)) % 3) * 0.6
                quad(g, (x, yy + 3 * s, z), (1, 0, 0), (0, 0, 1), w * k, h * k, Ul.NEON, tx.full(nm))
                g.box((x + w * k / 2, yy + 3 * s + 0.16, z + h * k / 2), (w * k * 0.86, 0.22, h * k * 0.92), Ul.STOLB)
                for zz in (z + 0.4, z + h * k - 0.4):
                    g.tube([(s * Ul.FX, yy + 3 * s + 0.16, zz), (x + w * k / 2, yy + 3 * s + 0.16, zz)], 0.05, Ul.STOLB, 6)
                j += 1
        _V["г"] = g.done()
    X.add(_V["г"])
    i0 = round((y + 14 - 4) / 13.0)
    for i in range(i0 - 1, i0 + 3):
        for s in (-1, 1):
            X.light((s * 20.0, i * 13.0 + 4 + 3 * s, 7.5), ("ff4fb4", "ffb43c", "8c6cff", "4fe0ff")[(i * 2 + (s > 0)) % 4], 17.0, 0.55)


# ------------------------------------------------------------ назад, на диван
def zad_(t, v, Y_, press, key, sv=1.0, over=None, y=0.0):
    """Слой заднего дивана: Y_(X, M) кладёт вещи."""
    D = Sa.init()
    M = mashina(y)
    X = Heap()
    X.add(D["спинка"], M).add(Sa.podushka(press), M)
    Y_(X, M)
    X.light((CX + 0.15, y - 0.62, 1.26), "ffd4a0", 2.6, 0.75 * sv), X.light((CX - 0.62, y - 1.0, 1.10), "7ca4ff", 1.6, 0.35), X.light((CX + 0.3, y - 1.9, 1.15), "ff5c50", 1.2, 0.22)
    return Near((D["pl"], X, v, ((CX, y - 1.25, 0.7), 0.85), None, over), line=0.0028, key=key)


def steklo_szadi(c, v, y, t, dozhd=1.0):
    """Капли и нити обогрева на заднем стекле."""
    kk = c.getTotalMatrix().getScaleX()
    view = go.View(*v[:3], int(round(W * kk)), int(round(H * kk)), v[3])
    pt3 = lambda a, b: np.array([CX + mix(0.625, 0.495, b) * a, y + mix(-1.985, -1.45, b), mix(1.0, 1.298, b)])
    X_, Y_, d = MX.p2(view, kk, np.array([pt3(-1, 0), pt3(1, 0), pt3(1, 1), pt3(-1, 1)]))
    if min(d) < 0.05:
        return
    c.save(), c.clipPath(poly(list(zip(X_.tolist(), Y_.tolist()))), doAntiAlias=True)
    for i in range(11):
        a, b = [MX.p2(view, kk, pt3(s, 0.06 + 0.085 * i)) for s in (-1, 1)]
        c.drawLine(float(a[0]), float(a[1]), float(b[0]), float(b[1]), pt("d08c5c", 0.30, 1.6))
    q = rnd(8).random((150, 4))
    for i, (a, b, r, e) in enumerate(q):
        run = (t * (0.05 + 0.25 * e) if r > 0.8 else 0)
        x, z, _ = MX.p2(view, kk, pt3(2 * a - 1, (b - run) % 1.0))
        R = 2.4 + 6.5 * r**3
        c.drawPath(ell(float(x), float(z), R * 0.9, R), pt(sh=lin(float(x), float(z) - R, float(x), float(z) + R, [C("0a1230", 0.55 * dozhd), C("4464a8", 0.25 * dozhd), C("eaf2ff", 0.75 * dozhd)], [0, 0.55, 1])))
    c.restore()


def szadi(t, y, v, seed=9):
    X = Heap()
    Ul.town(X)
    Ul.svet(X, y - 14, 1)
    Ul.potok(X, t, seed=seed, n=22, hole=(CX, y, 12), eye=(CX, y), v0=6.0)
    return X


def povorot(A, B, f):
    """Поворот от места A к месту B короткой дорогой, без масштаба."""
    a, b = (Q[:3, :3] / np.linalg.norm(Q[:3, 0]) for Q in (A, B))
    r = a.T @ b
    w = math.acos(max(-1.0, min(1.0, (np.trace(r) - 1) / 2)))
    k = np.array([r[2, 1] - r[1, 2], r[0, 2] - r[2, 0], r[1, 0] - r[0, 1]])
    k = k / max(1e-9, np.linalg.norm(k))
    K = np.array([[0, -k[2], k[1]], [k[2], 0, -k[0]], [-k[1], k[0], 0]])
    M = np.eye(4)
    M[:3, :3] = a @ (np.eye(3) + math.sin(w * f) * K + (1 - math.cos(w * f)) * K @ K)
    return M


def s2(t):
    """Сумка падает на диван: он проминается, пачки подскакивают."""
    n = t - LAND
    f = cl((LAND - t) / 0.30)
    h = 0.95 * f**2 if n < 0 else 0.0
    b = exp(-n * 7) * sin(n * 24) if n > 0 else 0.0
    press = 0.0 if n < 0 else 1.0 + 0.45 * exp(-n * 7) * cos(n * 24)
    press *= io_(n, 0, 0.03) if n > 0 else 0
    z = h - 0.034 * press + 0.006
    sq = 1 - 0.10 * exp(-n * 12) if n > 0 else 1 + 0.03 * f
    k = cl((t - T1) / (T2 - T1))
    y = 0.0
    sh = shake(t, [(LAND, 0.010, 5.5)])
    E = np.array([CX + 0.06 - 0.02 * k, y - 0.32 - 0.09 * k, 1.115 - 0.02 * k]) + sh
    A = np.array([CX + Sa.SX + 0.035, y - 1.27, 0.580]) + 0.6 * sh
    v = (E, A, 54, mix(-3.5, -1.5, k))
    M0 = Sa.mesto(z, 183 + 16 * f)

    def vesh(X, M):
        skok = 0.030 * sin(pi * cl(n / 0.20)) if n > 0 else 0.012 * f
        g = cl((n - 0.01) / 0.46)  # верхнюю подбросило выше всех: перевернулась в воздухе и легла обратно на кучу
        V_ = Sa._K["верх"]
        hop = 0.19 * 4 * g * (1 - g) + (0.008 * abs(sin((n - 0.47) * 18)) * exp(-(n - 0.47) * 11) if g >= 1 else 0.0)
        c_ = T_(*V_[:3, 3])
        pc = M @ M0 @ R_("y", 9 * f) @ T_(0, 0, hop + (skok if g <= 0 else 0.0)) @ c_ @ R_("z", 34 * sin(pi * g)) @ R_("x", -360 * io_(g, 0.05, 0.97)) @ np.linalg.inv(c_) @ V_
        Sa.sumka(X, M @ M0 @ R_("y", 9 * f), birka=False, skok=skok, pach=pc, sq=sq)

    kino.look(vin=0.36, con=0.15, sat=1.08, bloom=0.14)
    return [Far((Ul.init()["pl"], szadi(t, y, v), v, ((CX, y - 14, 2), 26.0)), soft=5.0), lambda c: steklo_szadi(c, v, y, t, 0.6), zad_(t, v, vesh, press, 172, y=y)]


def s3(t):
    """К Вадиму: телефон в держателе ведёт, за стеклом мокрый проспект, дворники ходят."""
    n = t - T2
    k = cl(n / (T3 - T2))
    y = 6 + 15 * n
    E = np.array([CX - 0.150 + 0.045 * io_(k, 0, 1), y + 0.10 + 0.09 * io_(k, 0, 1), 1.140 - 0.010 * k]) + np.array([0.0010 * sin(t * 21), 0, 0.0014 * sin(t * 27)])
    A = E + np.array([0.215 + 0.03 * k, 1.0, -0.060 - 0.108 * k])  # телефон не ниже титра
    v = (E, A, 50, 0.4 * sin(t * 3))
    X, ov = ulica(t, y, v, dozhd=1.0, skor=15, n=30)
    dv = 50 - 46 * cos(2 * pi * (t - T2 + 0.15) / 1.15)
    mm = "6 минут" if t < at("Вадиму, отдать") else "5 минут"
    kino.look(vin=0.36, con=0.15, sat=1.08, bloom=0.18)
    return [Far((Ul.init()["pl"], X, v, ((CX, y + 14, 2), 26.0)), soft=3.4, over=ov), pered_(t, y, v, rul=3 * sin(t * 2), dv=dv, ekran=Sa.karta(150 * n, mm))]


def s4(t):
    """Его половина: бирка на деньгах, ремень сам перехватывает сумку и щёлкает."""
    k = cl((t - T3) / (DUR - T3))
    p = io_(t, T3 + 0.05, KLIK)
    n = t - KLIK
    tug = 0.0 if n < 0 else 1 - 0.0 * n
    tug = io_(n, 0.0, 0.10) if n > 0 else 0.0
    y = 40.0 + 10 * (t - T3)
    press = 1.0 + (0.10 * tug + 0.12 * exp(-n * 9) * sin(n * 30) if n > 0 else 0)
    E = np.array([CX + 0.03, y - 0.31 - 0.12 * io_(k, 0, 1), 1.075]) + (shake(t, [(KLIK, 0.004, 7.0)]) if n > 0 else 0)
    A = np.array([CX + Sa.SX, y - 1.24, 0.560])
    v = (E, A, 50, mix(1.5, 0.0, k))
    M0 = Sa.mesto(-0.034 * press + 0.006)

    q = t - T3 - 0.06  # бирку вешают при тебе: опустилась сверху на ручку и качнулась
    u = cl(q / 0.24)
    kch = 26 * exp(-(q - 0.24) * 7) * cos((q - 0.24) * 19) if u >= 1 else 26.0
    Mb = T_(0, 0.30 * (1 - u) ** 1.6, 0.05 * (1 - u)) @ T_(0, 0.060, 0) @ R_("x", kch) @ R_("z", 14 * (1 - u)) @ T_(0, -0.060, 0)

    def vesh(X, M):
        Sa.sumka(X, M @ M0, birka=Mb)
        X.add(Sa.remen(0.06 + 0.94 * p, tug), M @ M0)

    kino.look(vin=0.36, con=0.15, sat=1.08, bloom=0.14)
    return [Far((Ul.init()["pl"], szadi(t, y, v), v, ((CX, y - 14, 2), 26.0)), soft=5.0), lambda c: steklo_szadi(c, v, y, t), zad_(t, v, vesh, press, 174, y=y)]


for f_ in (s1, s2, s3, s4):
    f_.build = init
SHOTS = [(s1, T0, None), (s2, T1, ("рывок", 0.0, 1.0, 0.14)), (s3, T2, None), (s4, T3, ("рывок", -1.0, 0.1, 0.16))]
import baza

TITLES = [(q, min(e, DUR)) for q, e in baza.TITLES if T0 - 0.1 < q[0][1] < DUR - 0.1]
top = lambda c, t: None

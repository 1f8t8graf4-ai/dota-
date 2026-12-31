"""Сцена 10, новые кадры 31.12 по блокноту Андрея: приют с собакой, кружка на пачке денег, реквизит клоуна, шарик у тапочек.
Правило: рука и вещь в ней — в одной куче, иначе пальцы рисуются поверх."""
from obsch14 import *
import bolnitsa14, bolnitsa11 as BO, yulya11 as YU, yulya14 as YU14, sobaka16 as SO, hvat15 as H15, dengi as DG
from lepka16 import *

_N = {}
DOSKA = [mat2(a, b, d, e, "ffe4c0", b, hard=0, hiw=0.10, line=0.30) for a, b, d, e in (("a87850", "845838", "402820", "1c1014"), ("9c6c48", "784e34", "3a241e", "1a0e12"), ("b48458", "8e6040", "482c22", "201216"))]
STAL = mat2("f0f4fa", "a4b0c0", "404c60", "161c28", "ffffff", "c4ccd8", hard=0, hiw=1.0, line=0.35, ref=0.10)
KORM = [mat2(a, b, d, e, "ffe0b0", b, hard=0, hiw=0.15, line=0.30) for a, b, d, e in (("b47848", "8c5834", "40241c", "1c0e10"), ("9c6038", "78442c", "381c18", "180a0e"), ("c8905c", "a06c44", "4c2c20", "201216"))]
SOLOM = mat2("f8dc90", "dcb460", "84603c", "3c2818", "ffffff", "c49c54", hard=0, hiw=0.1, line=0.15)
MYACH = mat2("dcf070", "b4cc3c", "5c7024", "28340f", "ffffff", "94ac34", hard=0, hiw=0.05, line=0.30)
SHOV = mat2("ffffff", "e8ecd8", "9ca48c", "4c5440", "ffffff", "d0d8bc", hard=0, hiw=0.0, line=0.0)


class Tex2(BO.Tex):
    """К листу больницы добавляются торец и лента пачки и записка."""

    def __init__(s, W_=4096, H_=4096):
        super().__init__(W_, H_ + 1024)

    def done(s):
        if "stack" not in s.r:
            s.add("stack", 1560, 130, DG.stack, 0.60), s.add("strap", 380, 664, DG.strap, 0.60), s.add("записка", 76, 76, zapiska, 9), s.add("рисунок", 1, 1.3, lambda c: BO.ris_det(c, 0, 0, 2, 1.0), 420)
        return super().done()


BO.Tex = Tex2


def braslet16(c):
    """Надпись целиком слева, штрихкод отдельно справа: раньше «палата 7» уходила под него."""
    c.drawRect(skia.Rect.MakeWH(60, 14), pt("f6fafc"))
    for y in (0.5, 13.5):
        c.drawLine(0, y, 60, y, pt("4c98c8", 1, 0.7))
    lab(c, "ЛЁША, 9 лет", 26, 4.5, 3.9, BLACK(), pt("1c2840")), lab(c, "палата 7", 26, 9.7, 3.9, BLACK(), pt("c03848"))
    q = np.random.default_rng(3)
    x = 46.0
    while x < 54:
        w = q.choice([0.25, 0.45, 0.7])
        c.drawRect(skia.Rect.MakeXYWH(x, 2.6, w, 8.8), pt("141c2c"))
        x += w + q.choice([0.3, 0.5])


BO.braslet = braslet16


def zapiska(c):
    c.drawRect(skia.Rect.MakeWH(76, 76), pt(sh=lin(0, 0, 0, 76, ["ffe880", "fcd850"])))
    c.drawRect(skia.Rect.MakeWH(76, 13), pt("e8bc38", 0.45))
    f = kit.HAND() if hasattr(kit, "HAND") else BOLD()
    lab(c, "Юле", 38, 30, 21, f, pt("28345c")), lab(c, "от Макса", 38, 55, 10.5, f, pt("28345c"))


def sloy_u(X, v, m, t, c_, key, pl="лицо день", kk="юля10н", line=0.005, tn=None):
    """Юля (или только её рука) и вещи одной глубиной: рукав её, сиреневый."""
    q = Ob.holst(BO._Q[pl])
    q.L = np.array(BO._Q[pl].L, "f8")
    if tn is not None:
        q.tn = np.array(tn, "f8")
    Ob.holst_kadr((kk, t), m)
    Zh.vkl((), (), (Ob.MAT[m.who]["kist"],))
    return Near((q, X, v, c_), line=line, key=key)


def rand_mel(g, q, n, mats, box, l, r):
    """Соломинки по полу."""
    for i in range(n):
        x, y, a, b = q.uniform(*box[0]), q.uniform(*box[1]), q.uniform(0, 6.3), l * q.uniform(0.5, 1.3)
        d = np.array([cos(a), sin(a), 0]) * b
        z = r + q.uniform(0, 0.006)
        g.tube([(x, y, z), (x + 0.5 * d[0], y + 0.5 * d[1], z + 0.003), (x + d[0], y + d[1], z)], r, mats, 5)


def init_priyut():
    if "миска" in _N:
        return
    SO.init_pes()
    q = np.random.default_rng(4)
    g = Geo()
    for i in range(-9, 10):  # пол из досок с солнцем в щелях
        for j in range(3 if i % 3 < 2 else 3):
            rbox(g, (i * 0.121 + 0.01, j * 0.62 - 0.85 + 0.21 * (i % 3), -0.007), (0.117, 0.615, 0.024), 0.003, DOSKA[(i * 5 + j) % 3], n=2)
    rand_mel(g, q, 90, SOLOM, ((-0.75, 0.75), (-0.62, 0.55)), 0.075, 0.0013)
    _N["пол приюта"] = g.done()
    g = Geo()  # миска с кормом
    g.lathe([(0, 0.010), (0.060, 0.010), (0.074, 0.044), (0.080, 0.049), (0.084, 0.045), (0.094, 0.002), (0.090, 0.0), (0, 0.004)], STAL, None, 48, 50)
    for i in range(150):
        a, r = q.uniform(0, 6.3), 0.066 * q.uniform(0, 1) ** 0.5
        z = 0.036 + 0.018 * (1 - (r / 0.066) ** 2) + q.uniform(-0.004, 0.004)
        g.lathe([(0, 0.0036), (0.0056, 0.0026), (0.0066, 0), (0.0056, -0.0026), (0, -0.0036)], KORM[i % 3], T_(r * cos(a), r * sin(a), z) @ R_("x", q.uniform(-50, 50)) @ R_("y", q.uniform(-50, 50)), 10, 50)
    _N["миска"] = g.done()
    g = Geo()
    R = 0.0335
    g.lathe([(R * sin(a), -R * cos(a)) for a in np.linspace(0, pi, 20)], MYACH, None, 32, 60)
    s = np.linspace(0, 2 * pi, 70)
    g.tube([un(np.array([cos(a) + 0.35 * cos(3 * a), sin(a) - 0.35 * sin(3 * a), 0.95 * sin(2 * a)])) * (R + 0.0002) for a in s], 0.0015, SHOV, 6)
    _N["мячик"] = g.done()
    g = Geo()  # сетка вольера сбоку, в рамке
    for z in (0.03, 0.98):
        g.tube([(-0.42, 0, z), (0.42, 0, z)], 0.016, STAL, 16)
    for x in (-0.42, 0.42):
        g.tube([(x, 0, 0), (x, 0, 1.0)], 0.016, STAL, 16)
    n = 17
    for i in range(-n, n + 1):
        for sg in (-1, 1):
            x0 = i * 0.050
            P = [(x0 + sg * u, 0.0016 * sin(80 * u + (sg > 0) * pi), 0.03 + u) for u in np.linspace(0, 0.95, 40)]
            P = [p for p in P if -0.42 < p[0] < 0.42]
            if len(P) > 2:
                g.tube(P, 0.0017, STAL, 6)
    _N["сетка"] = g.done()


def fon_priyuta(c, t, dx=0.0):
    """Проход между вольерами: дощатые перегородки, сетка, чужие носы, лампа, вывеска. Всё не в фокусе, кроме вывески."""
    c.drawPaint(pt(sh=lin(0, 0, 0, 1920, ["2c2030", "4c3438", "6c4a40", "3c2a30"], [0, 0.3, 0.62, 1])))
    c.save(), c.translate(dx, 0)
    q = np.random.default_rng(8)
    c.save()
    for i in range(16):  # доски задней стены
        x = -60 + i * 78
        k = 0.85 + 0.3 * q.random()
        c.drawRect(skia.Rect.MakeXYWH(x, 150, 73, 1010), pt(sh=lin(x, 0, x + 73, 0, [cmix("7c5440", "2a1c22", 1 - 0.55 * k), cmix("946850", "2a1c22", 1 - 0.62 * k), cmix("5c3c34", "2a1c22", 1 - 0.55 * k)]), blur=2.0))
    c.restore()
    for x0, w in ((-70, 470), (690, 480)):  # вольеры слева и справа
        c.drawRect(skia.Rect.MakeXYWH(x0, 420, w, 760), pt("1c141e", 0.86, blur=5))
    for x, y, s, col, uh in ((190, 1060, 1.0, "3c3440", 1), (905, 1040, 1.15, "d8c4ac", 0)):  # соседи смотрят сквозь сетку
        hv = 6 * sin(3.1 * t + x)
        c.save(), c.translate(x + hv, y), c.scale(s, s)
        c.drawPath(ell(0, 95, 92, 120), pt(cmix(col, "1c141e", 0.35), blur=3)), c.drawPath(ell(0, -20, 74, 70), pt(col, blur=2.5))
        for sg in (-1, 1):
            c.drawPath(kit.poly([(sg * 34, -70), (sg * 78, -122 if uh else -58), (sg * 74, -20 if uh else 46), (sg * 52, -10)]), pt(cmix(col, "120c14", 0.35), blur=2.5))
            c.drawCircle(sg * 28, -26, 9, pt("120c14", blur=1.0)), c.drawCircle(sg * 28 - 3, -30, 2.8, pt("ffffff", blur=0.6))
        c.drawPath(ell(0, 16, 36, 28), pt(cmix(col, "ffffff", 0.35), blur=2)), c.drawPath(ell(0, 4, 13, 10), pt("120c14", blur=0.8))
        c.restore()
    for x0, x1 in ((-70, 400), (690, 1170)):  # сетка вольеров
        c.save(), c.clipRect(skia.Rect.MakeLTRB(x0, 420, x1, 1180))
        for i in range(-24, 40):
            for sg in (-1, 1):
                c.drawLine(x0 + i * 40, 420, x0 + i * 40 + sg * 760, 1180, pt("a8b0c0", 0.55, 3.0, blur=1.2))
        c.restore()
        c.drawRect(skia.Rect.MakeLTRB(x0, 420, x1, 1180), pt("b4bccc", 0.9, 13.0, blur=1.6))
        c.drawRect(skia.Rect.MakeLTRB(x0, 416, x1, 424), pt("ffffff", 0.35, blur=1.2))
    # объявление на стене
    c.save(), c.translate(545, 760), c.rotate(-3)
    c.drawRect(skia.Rect.MakeXYWH(-84, -110, 168, 220), pt("f4ead8", blur=1.2)), lab(c, "ИЩУ ДОМ", 0, -72, 30, BLACK(), pt("d8483c"))
    c.drawPath(ell(0, 10, 46, 44), pt("c8844c", blur=1.0)), c.drawPath(ell(-44, -8, 15, 34), pt("7c4830", blur=1.0)), c.drawPath(ell(44, -8, 15, 34), pt("7c4830", blur=1.0))
    c.drawCircle(-16, 4, 5, pt("20140f")), c.drawCircle(16, 4, 5, pt("20140f")), c.drawPath(ell(0, 24, 20, 15), pt("fff4e4")), c.drawPath(ell(0, 18, 8, 6), pt("20140f")), lab(c, "Бим, 3 года", 0, 86, 22, BOLD(), pt("3c3440"))
    c.restore()
    # вывеска
    c.drawPath(rr(110, 196, 860, 170, 22), pt("140c14", 0.55, blur=14))
    c.drawPath(rr(110, 184, 860, 170, 22), pt(sh=lin(0, 184, 0, 354, ["2f8a80", "1c5c5c"]))), c.drawPath(rr(122, 196, 836, 146, 16), pt("bfeee0", 0.55, 4))
    c.drawPath(rr(116, 188, 848, 26, 13), pt("ffffff", 0.12))
    for px in (196, 884):
        c.drawPath(ell(px, 284, 25, 21), pt("ffe8b4"))
        for a, b in ((-28, -22), (-10, -36), (10, -36), (28, -22)):
            c.drawPath(ell(px + a, 284 + b, 9, 12), pt("ffe8b4"))
    lab(c, "ПРИЮТ", 540, 236, 60, BLACK(), pt("fff0cc")), lab(c, "ДЛЯ ЖИВОТНЫХ", 540, 304, 41, BLACK(), pt("fff0cc"))
    for x in (290, 790):  # лампы под потолком
        c.drawCircle(x, 70, 360, pt(sh=skia.GradientShader.MakeRadial(skia.Point(x, 70), 360, [C("ffc878", 0.50), C("ffc878", 0.0)]), mode="Plus"))
        c.drawPath(kit.poly([(x - 62, 80), (x + 62, 80), (x + 24, 26), (x - 24, 26)]), pt("28343c", blur=1.5)), c.drawLine(x, -10, x, 28, pt("14181c", 1, 6)), c.drawPath(ell(x, 84, 40, 13), pt("fff0c4", blur=3))
    c.restore()


def priyut(t, T0, T1):
    """«Она волонтёр»: приют. Рыжий пёс жмурится под её ладонью, хвост метёт солому."""
    init_priyut()
    n = t - T0
    u = io_(n, 0, T1 - T0)
    X = Kucha()
    gl = sin(2 * pi * 1.55 * n + 0.4)  # ладонь ходит по голове
    mrg = cl(0.62 + 0.55 * sin(2 * pi * 1.55 * n + 0.2)) * io_(n, 0.10, 0.30)
    M0 = T_(-0.035, 0.0, 0.0) @ R_("z", 10)
    ug = (-6 + 4 * gl, -7 - 4 * gl, 9 + 5 * gl)
    MG = SO.pes(X, M0, t, mrg=mrg, ug=ug, prizh=0.35)
    m = Obem("yulya", np.array([0.62, 0.130, 0.905]), dict(open=0.5), fwd=tuple(un(np.array([-0.75, -0.66, 0]))), lean=26, k=0.94, L=(-0.70, -0.55, 0.46))
    # ладонь лежит на темени между ушей: берём точку на голове и её нормаль
    c = (MG @ np.array([0.012, 0.012 + 0.010 * gl, 0.074, 1]))[:3]
    b = un((MG[:3, :3] @ np.array([0.18, 0.10, 1.0])))
    f = un(np.array([-0.94, -0.30, 0.0]) - b * (np.array([-0.94, -0.30, 0.0]) @ b))
    m.ruka(-1, c - f * 0.082 + b * 0.0145, [("gladit16", 1.0)], f, b, None, (0.5, 0.3, -0.2))
    m.v_scenu(X)
    X.add(_N["пол приюта"]), X.add(_N["миска"], T_(-0.235, -0.185, 0)), X.add(_N["мячик"], T_(0.205, -0.225, 0.0335) @ R_("x", 40))
    X.add(_N["сетка"], T_(-0.62, 0.30, 0) @ R_("z", 64)), X.add(_N["сетка"], T_(0.66, 0.42, 0) @ R_("z", -62))
    X.light((0.55, 0.45, 1.05), "ffc070", 1.5, 1.1), X.light((-0.65, -0.75, 1.0), "fff0dc", 1.5, 0.45), X.light((0.0, 0.7, 0.9), "ffb060", 1.1, 0.7)
    E = np.array([0.045 - 0.03 * u, -1.36 + 0.10 * u, 0.560])
    v = (E, np.array([0.005, 0.0, 0.372]), 26.0 - 1.4 * u, 1.0 - 1.5 * u)
    kino.look(vin=0.32, con=0.16, sat=1.08, bloom=0.10)
    return [lambda c: fon_priyuta(c, t, -10 * u), sloy_u(X, v, m, t, ((0, 0, 0.3), 0.75), 971)]


kist10.POZY["gladit16"] = dict(index=(4, 14, 16, 10), middle=(0, 16, 18, 11), ring=(-4, 18, 18, 11), little=(-10, 20, 20, 12), thumb=(20, 10, 4, 12, 10))


# ------------------------------------------------------------ «которой плевать на твои деньги»: пачка вместо подставки под чай
BLYU = mat2("ffffff", "f0ecea", "a8a4bc", "545070", "ffffff", "d8d0dc", hard=0, hiw=0.9, line=0.35)
KRUZH = mat2("ff9a78", "ec6c50", "8c3038", "3c141c", "ffffff", "d0584c", hard=0, hiw=0.9, line=0.40)
KRUV = mat2("fff4e4", "ecdccc", "a08c90", "4c4050", "ffffff", "d8c4b8", hard=0, hiw=0.8, line=0.30)
CHAY = mat2("b45c20", "7c3410", "401408", "200804", "ffe0a8", "8c4418", hard=0, hiw=1.0, line=0.20)
PYATNO = mat2("a8683c", "8c5230", "542c1c", "2c1410", "ffe0b0", "8c5230", hard=0, hiw=0.5, line=0.0)
ZAPM = mat2("ffffff", "f4f0e4", "b0a498", "5c5058", "ffffff", "e0d4c0", hard=0, hiw=0.0, line=0.25, tex=1)
NITKA = mat2("ffffff", "f0ece4", "a8a0a8", "5c5460", "ffffff", "dcd4cc", hard=0, hiw=0.0, line=0.2)
YARL = mat2("7cd8a4", "4cb07c", "1f5c44", "0c2c20", "ffffff", "4ca074", hard=0, hiw=0.1, line=0.3)
STOLM = [mat2(a, b, d, e, "ffeccc", b, hard=0, hiw=0.22, line=0.22) for a, b, d, e in (("d8a878", "b88858", "64402f", "2c1a18"), ("cc9c6c", "ac7c50", "5c3a2c", "281816"))]
KAR = [mat2(a, b, d, e, "ffffff", b, hard=0, hiw=0.4, line=0.35) for a, b, d, e in (("ff7c78", "e84c54", "802438", "3c1020"), ("7cb4ff", "4c84e0", "24408c", "101c48"), ("ffe07c", "f4bc3c", "94601c", "44280c"), ("8ce08c", "54b45c", "205c38", "0c2c1c"))]
DEREV = mat2("ffe0b4", "f0c490", "a0744c", "543420", "ffffff", "e0b080", hard=0, hiw=0.05, line=0.25)
PECH = mat2("f0c078", "d09850", "7c4c28", "3c2014", "fff0c0", "c08848", hard=0, hiw=0.08, line=0.35)
SHOK = mat2("7c4c38", "5c3428", "2c1614", "14090a", "d8a890", "4c2c24", hard=0, hiw=0.5, line=0.3)


def karandash(g, M, m, l=0.13):
    r = 0.0036
    g.lathe([(0, 0), (r, 0.0004), (r, l - 0.018), (0.0012, l - 0.003)], m, M, 6, 10)
    g.lathe([(r * 1.001, l - 0.0185), (0.00125, l - 0.0030)], DEREV, M, 6, 10), g.lathe([(0.0013, l - 0.0031), (0, l)], m, M, 8, 10)


def init_kruzhka():
    if "кружка" in _N:
        return
    tx = BO._Q["tx"]
    _N["пачка"] = DG.bundle(tx, 0)
    q = np.random.default_rng(6)
    g = Geo()
    P = [(0, 0.0032), (0.031, 0.0030), (0.0335, 0.0), (0.0365, 0.0012), (0.0405, 0.008), (0.0415, 0.020), (0.0415, 0.084), (0.0412, 0.0905), (0.0398, 0.0925), (0.0384, 0.0905), (0.0380, 0.078)]
    g.lathe(P, KRUZH, None, 64, 50), g.lathe([(0.0380, 0.0785), (0.0378, 0.050), (0, 0.050)], KRUV, None, 48, 50)
    a_ = np.linspace(-1.25, 1.25, 26)
    g.tube([(0.0405 + 0.026 * cos(a) - 0.0075, 0.0, 0.050 + 0.030 * sin(a)) for a in a_], 0.0056, KRUZH, 16)
    gl = Geo()
    for cx, cz, rx, rz in ((0, 0.044, 0.0115, 0.0095), (-0.0140, 0.0590, 0.0042, 0.0058), (-0.0050, 0.0650, 0.0044, 0.0062), (0.0050, 0.0650, 0.0044, 0.0062), (0.0140, 0.0590, 0.0042, 0.0058)):  # лапа на боку

        def F(u, w, cx=cx, cz=cz, rx=rx, rz=rz):
            x = cx + rx * u * np.cos(2 * pi * w)
            th = x / 0.0417
            return 0.0417 * np.sin(th), -0.0417 * np.cos(th), cz + rz * u * np.sin(2 * pi * w)

        grid(gl, F, 4, 26, KRUV), grid(gl, F, 4, 26, KRUV, flip=True)
    _N["кружка"], _N["лапа"] = g.done(), gl.done()
    g = Geo()
    g.lathe([(0, 0.0), (0.0381, 0.0)], CHAY, None, 48, 50)
    _N["чай"] = g.done()
    g = Geo()  # нитка пакетика через край и ярлычок
    g.tube([(-0.022, -0.026, 0.078), (-0.0270, -0.0300, 0.0920), (-0.0288, -0.0318, 0.0905), (-0.0290, -0.0322, 0.060)], 0.0006, NITKA, 6)
    M = T_(-0.0290, -0.0326, 0.050) @ R_("z", -42)
    rbox(g, (0, 0, 0), (0.017, 0.0008, 0.021), 0.0004, YARL, M=M, n=1), rbox(g, (0, -0.0006, 0.001), (0.010, 0.0004, 0.010), 0.0002, KRUV, M=M, n=1)
    _N["нитка"] = g.done()
    g = Geo()
    for i in range(-6, 7):
        rbox(g, (0, i * 0.092 + 0.02, -0.004), (1.4, 0.0905, 0.022), 0.0022, STOLM[i % 2], n=2)
    _N["стол"] = g.done()
    g = Geo()  # рисунок, карандаши, печенье
    M = T_(-0.115, 0.165, 0.0082) @ R_("z", 14)
    g.face([tuple((M @ [x, y, 0, 1])[:3]) for x, y in ((-0.085, -0.11), (0.085, -0.11), (0.085, 0.11), (-0.085, 0.11))], ZAPM, tx.full("рисунок"))
    for i, (x, y, a) in enumerate(((0.120, 0.150, 32), (0.150, 0.060, 58), (-0.165, 0.02, 12), (0.075, 0.215, -14))):
        karandash(g, T_(x, y, 0.0072 + 0.0036) @ R_("z", a) @ R_("x", 90), KAR[i])
    for x, y, r in ((-0.130, -0.125, 0.0255), (-0.098, -0.160, 0.0245)):
        g.lathe([(0, 0.0095), (r * 0.6, 0.0090), (r * 0.93, 0.0062), (r, 0.003), (r * 0.94, 0.0), (0, 0)], PECH, T_(x, y, 0.0072 + 0.004 * (x > -0.11)) @ R_("x", 7 * (x > -0.11)), 34, 50)
        for j in range(8):
            a, rr_ = q.uniform(0, 6.3), r * 0.75 * q.uniform(0.2, 1)
            g.lathe([(0, 0.0030), (0.0030, 0.0012), (0.0034, -0.001)], SHOK, T_(x + rr_ * cos(a), y + rr_ * sin(a), 0.0163 + 0.003 * (x > -0.11)), 10, 60)
    for i in range(16):
        g.lathe([(0, 0.0016), (0.0018, 0), (0, -0.0012)], PECH, T_(-0.11 + q.normal(0, 0.035), -0.135 + q.normal(0, 0.03), 0.0080), 7, 60)
    _N["мелочь"] = g.done()
    g = Geo()
    M = np.eye(4)
    f = lambda u, v: ((u - 0.5) * 0.046, (v - 0.5) * 0.046, 0.0006 + 0.0065 * np.clip((0.35 - np.asarray(v)) / 0.35, 0, 1) ** 1.6)
    x, y, k, w, h = tx.r["записка"]
    grid(g, f, 8, 12, ZAPM, uv=(x, y + h * k, w * k, -h * k)), grid(g, lambda u, v: tuple(a - (0.0003 if i == 2 else 0) for i, a in enumerate(f(u, v))), 8, 12, ZAPM, uv=(x, y + h * k, w * k, -h * k), flip=True)
    _N["листок"] = g.done()


def lapa_chaya(n):
    """След от кружки: кольцо и затёк по купюре."""
    g = Geo()
    a = np.linspace(0, 2 * pi, 60)
    r = lambda q: 0.0350 + 0.0012 * np.sin(3 * q) + 0.0008 * np.sin(7 * q + 1)
    for i in range(59):
        w0, w1 = (0.0022 + 0.0012 * sin(2 * a[j] + 0.6) for j in (i, i + 1))
        P = [((r(a[i]) - w0) * cos(a[i]), (r(a[i]) - w0) * sin(a[i])), ((r(a[i]) + w0) * cos(a[i]), (r(a[i]) + w0) * sin(a[i])), ((r(a[i + 1]) + w1) * cos(a[i + 1]), (r(a[i + 1]) + w1) * sin(a[i + 1])), ((r(a[i + 1]) - w1) * cos(a[i + 1]), (r(a[i + 1]) - w1) * sin(a[i + 1]))]
        g.face([(x, y, 0) for x, y in P], PYATNO)
    return g.done()


def par(c, v, P, n, a=1.0):
    """Пар над чаем: две мягкие ленты."""
    w = cam(v)
    d = w.R @ (np.asarray(P) - w.E)
    x, y, k = 540 + 1080 * w.F / w.W * d[0] / d[2], 960 - 1080 * w.F / w.W * d[1] / d[2], 1080 * w.F / w.W / d[2]
    for i, (dx, f) in enumerate(((-0.010, 0.0), (0.012, 1.9))):
        L = [(x + (dx + 0.010 * sin(5.0 * s + 3.4 * n + f) * s) * k, y - 0.105 * s * k) for s in np.linspace(0.02, 1, 20)]
        for j in range(19):
            s = j / 19
            c.drawLine(*L[j], *L[j + 1], pt("fff4e8", a * 0.20 * sin(pi * min(1, s * 1.05)) ** 0.8, (0.004 + 0.012 * s) * k, blur=0.004 * k))


def kruzhka(t, T0, T1, TK):
    """Она ставит горячую кружку на твои десять тысяч: стол чистый, а пачка — удобная подставка."""
    init_kruzhka()
    n = t - T0
    kr = t >= TK
    a = 1 - (1 - cl(n / 0.40)) ** 2.4  # опускает
    ud = max(0.0, n - 0.40)
    otp = io_(n, 0.82, 1.02)  # пальцы раскрылись
    uh = in_(n, 0.94, 1.50, 1.5)  # ушла
    X = Kucha()
    ZS = 0.0072
    MP = T_(0.012, -0.012, ZS) @ R_("z", -17)
    szh = 0.0012 * exp(-9 * ud) * cos(40 * ud) * (ud > 0)
    X.add(_N["пачка"], MP @ S_(1.0))
    X.add(_N["листок"], MP @ T_(-0.052, 0.002, DG.BH + 0.0006) @ R_("z", 9))
    zt = ZS + DG.BH + 0.0008
    MK = T_(0.036 + 0.010 * (1 - a), 0.0, zt + 0.150 * (1 - a) + szh) @ R_("z", -17) @ R_("y", 5 * (1 - a) + 1.4 * exp(-7 * ud) * sin(30 * ud) * (ud > 0))
    X.add(_N["кружка"], MK @ R_("z", 128) @ T_(0, 0, 0)), X.add(_N["нитка"], MK @ R_("z", 82)), X.add(_N["лапа"], MK @ R_("z", 9))
    pl_ = 3.2 * exp(-4 * ud) * sin(22 * ud) * (ud > 0)
    X.add(_N["чай"], MK @ T_(0, 0, 0.0775) @ R_("x", pl_) @ R_("y", 0.6 * pl_))
    if ud > 0.02:
        X.add(lapa_chaya(n), T_(0.036, 0.0, zt - 0.0004 + 0.0002) @ R_("z", 20))
        g = Geo()  # капля сбежала по купюре: плоская дорожка с набухшим концом
        s_ = min(1.0, (ud - 0.02) / 0.55) ** 0.7
        P0, d = np.array([0.036 - 0.0215, -0.0290, zt]), un(np.array([-0.40, -0.91, 0]))
        nz = np.array([-d[1], d[0], 0])

        def F(u, w):
            a_ = np.pi * np.asarray(w)
            r = 0.00135 + 0.0003 * np.sin(9 * u) + 0.0016 * np.clip((u - 0.80) / 0.12, 0, 1) * np.sqrt(np.clip(1 - ((u - 0.90) / 0.10).clip(0, 1) ** 2, 0, 1))
            r = r * np.sqrt(np.clip((1 - u) / 0.03, 0, 1))
            x_ = 0.0010 * np.sin(5 * u + 1)
            return tuple(P0[k] + d[k] * 0.024 * s_ * u + nz[k] * (x_ + r * np.cos(a_)) + (0.42 * r * np.sin(a_) if k == 2 else 0) for k in range(3))

        grid(g, F, 40, 8, CHAY), grid(g, F, 40, 8, CHAY, flip=True)
        X.add(g.done())
    X.add(_N["стол"]), X.add(_N["мелочь"])
    m = Obem("yulya", np.array([0.40, 0.34, 0.50]), dict(open=0.5), fwd=tuple(un(np.array([-0.55, -0.83, 0]))), lean=20, k=0.94, L=(-0.70, -0.55, 0.46))
    if uh < 1:
        h = H15.H("стакан", -1, 0.94)
        W, f, b = h.na(MK @ R_("z", UGK[0])).mir_(np.eye(4))
        W = W + np.array([0.030, 0.012, 0.004]) * otp + np.array([0.23, 0.17, 0.10]) * uh
        m.ruka(-1, W, [(h.imya, 1.0)] if otp < 0.02 else [(h.imya, 1 - otp), ("open2", otp)], f, b, None, (0.5, 0.35, -0.2))
        m.v_scenu(X)
    X.light((-0.30, 0.10, 0.45), "ffd8a0", 0.9, 0.9), X.light((0.35, -0.30, 0.50), "ffb070", 0.8, 0.5)
    if kr:
        k = io_(t, TK, T1)
        v = (np.array([-0.080 + 0.02 * k, -0.300, 0.245 - 0.01 * k]), np.array([0.014, -0.006, 0.026]), 21.5 - 1.5 * k, -4 + 2 * k)
    else:
        k = io_(n, 0, TK - T0)
        v = (np.array([0.02, -0.40 + 0.02 * k, 0.40 - 0.01 * k]), np.array([0.012, 0.012, 0.045]), 31.0 - 1.5 * k, 2.5 - 2 * k)
    kino.look(vin=0.30, con=0.16, sat=1.08, bloom=0.07)
    P = (MK @ np.array([0, 0, 0.080, 1]))[:3]
    if not m.arms:
        m.ruka(-1, (0.9, 0.9, 0.2), [("relax", 1.0)], (0, 0, -1), (1, 0, 0))

    def fon(c):  # за столом тот же приют, совсем не в фокусе
        q_ = skia.Paint()
        q_.setImageFilter(skia.ImageFilters.Blur(9, 9))
        c.saveLayer(None, q_), c.translate(0, -640), fon_priyuta(c, t), c.restore()
        c.drawPaint(pt("20141c", 0.25))

    return [fon, sloy_u(X, v, m, t, ((0.0, 0.0, 0.03), 0.24), 972, line=0.0022, kk="юля10к"), lambda c: par(c, v, P, n, 0.4 + 0.6 * a)]


UGK = [58.0]


# ------------------------------------------------------------ «смешить детей»: сундук клоуна; ты берёшь нос
ZHB = mat2("ffd84c", "f4b428", "94601c", "44280c", "ffffff", "d89c2c", hard=0, hiw=0.7, line=0.35)
KRB = mat2("ff6c64", "e03c44", "7c1c30", "380c18", "ffffff", "c03c48", hard=0, hiw=0.7, line=0.35)
PODM = mat2("f4ece4", "d0c4c4", "7c7088", "3c3448", "ffffff", "b0a4ac", hard=0, hiw=0.1, line=0.35)
SIN = mat2("4c74f0", "2c50d0", "182878", "0c1238", "b0c4ff", "2c48b4", hard=0, hiw=0.05, line=0.30)
TOCH = [mat2(a, b, d, e, "ffffff", b, hard=0, hiw=0.05, line=0.0) for a, b, d, e in (("ffe07c", "fcc83c", "a0701c", "5c3810"), ("ff8880", "ec4c4c", "8c2434", "4c1020"), ("ffffff", "f0ecf0", "9c98b8", "54506c"))]
KUDR = [mat2(a, b, d, e, "ffffff", b, hard=0, hiw=0.10, line=0.30) for a, b, d, e in (("ff7468", "e8404c", "7c1c38", "380c1c"), ("ffb84c", "f48c28", "94481c", "44200c"), ("ffe864", "f8cc34", "98701c", "48340c"), ("7ce078", "48b85c", "1c6444", "0c2c20"), ("6cb4ff", "3c7ce8", "1c3c8c", "0c1844"), ("c08cff", "8c54e0", "44248c", "1c0c44"))]
SUND = [mat2(a, b, d, e, "ffeccc", b, hard=0, hiw=0.18, line=0.30) for a, b, d, e in (("48a89c", "2c8078", "14443f", "08201f"), ("ecb870", "c48c48", "6c4424", "30190f"))]


def bashmak_(p):
    x, y, z = p[..., 0], p[..., 1], p[..., 2]
    d = ell_(p, (0, -0.135, 0.062), (0.074, 0.082, 0.056))
    d = smin(d, ell_(p, (0, -0.02, 0.055), (0.050, 0.130, 0.048)), 0.05)
    d = smin(d, kap_(p, (0, 0.085, 0.055), (0, 0.075, 0.130), 0.043, 0.040), 0.05)
    d = smax(d, -kap_(p, (0, 0.075, 0.110), (0, 0.070, 0.200), 0.034, 0.036), 0.008)
    d = smax(d, z - 0.150, 0.006)
    pod = np.maximum(np.minimum(ell_(p * np.array([1, 1, 0.0], "f4"), (0, -0.135, 0), (0.082, 0.090, 1.0)), smin(ell_(p * np.array([1, 1, 0.0], "f4"), (0, 0.06, 0), (0.054, 0.080, 1.0)), ell_(p * np.array([1, 1, 0.0], "f4"), (0, -0.03, 0), (0.056, 0.11, 1.0)), 0.03)), np.abs(z - 0.012) - 0.012)
    return np.minimum(d, pod - 0.002)


def init_rekvizit():
    if "парик" in _N:
        return
    from scipy.spatial import cKDTree
    q = np.random.default_rng(12)
    C_, R_l = [], []
    n = 210
    for i in range(n):  # кудри по куполу
        z = 1 - 1.45 * (i + 0.5) / n
        a = i * 2.39996
        r = (1 - z * z) ** 0.5
        k = 1.0 + 0.10 * q.normal()
        C_.append([0.108 * k * r * cos(a), 0.100 * k * r * sin(a), 0.100 * k * z + 0.075]), R_l.append(q.uniform(0.0165, 0.0235))
    C_, R_l = np.array(C_), np.array(R_l)
    tr = cKDTree(C_)
    OS = np.array([un(v) for v in q.normal(size=(n, 3))])

    def parik_(p):
        P = p.reshape(-1, 3)
        d, j = tr.query(P, k=3)
        e = P[:, None] - C_[j]
        h = (e * OS[j]).sum(-1)
        ph = np.arctan2(e[..., 1], e[..., 0])
        f = d - R_l[j] - 0.0016 * np.sin(h * 620 + 1.0 * ph)  # завиток — винтовая бороздка
        return np.maximum(f.min(1), -(P[:, 2] - 0.0)).reshape(p.shape[:-1])

    def kr_par(V, N):
        d, j = tr.query(V)
        a = (np.arctan2(C_[j, 1], C_[j, 0]) + 0.35 * np.sin(9 * C_[j, 2] / 0.1) + pi) / (2 * pi)
        return np.array(KUDR)[(a * 12).astype(int) % 6]

    _N["парик"] = setka(parik_, ((-0.16, -0.15, -0.002), (0.16, 0.15, 0.215)), 0.0022, kr_par, "parik")

    def kr_b(V, N):
        x, y, z = V.T
        return np.where(z < 0.025, PODM, np.where((y < -0.105) & (z < 0.118), KRB, ZHB))

    _N["башмак"] = setka(bashmak_, ((-0.10, -0.24, -0.004), (0.10, 0.15, 0.16)), 0.0026, kr_b, "bashmak")
    g = Geo()  # шнурки бантом
    for i, y in enumerate((-0.045, -0.018, 0.010)):
        z = 0.1035 + 0.0035 * i
        g.tube([(x * 0.036, y + 0.010 * x, z + 0.006 * (1 - x * x)) for x in np.linspace(-1, 1, 14)], 0.0033, KRUV, 8)
    for s in (-1, 1):
        g.tube([(s * (0.002 + 0.034 * sin(a)), 0.018 - 0.030 * (1 - cos(a)) * 0.6, 0.118 + 0.010 * sin(a)) for a in np.linspace(0, 2 * pi * 0.96, 26)], 0.0030, KRUV, 8)
        g.tube([(s * 0.002, 0.018, 0.118), (s * 0.018, -0.006, 0.116), (s * 0.034, -0.022, 0.095)], 0.0030, KRUV, 8)
    _N["шнурки"] = g.done()

    def kostum_(p):
        x, y, z = p[..., 0], p[..., 1], p[..., 2]
        sk = 0.0045 * np.sin(38 * x + 5 * np.sin(14 * y)) + 0.0035 * np.sin(55 * y + 3 * np.sin(20 * x))
        d = None
        for i, (h, wx, wy) in enumerate(((0.020, 0.165, 0.115), (0.050, 0.158, 0.110), (0.078, 0.150, 0.104))):  # три сгиба стопкой
            c = np.stack([np.abs(x) - wx, np.abs(y - 0.004 * i) - wy, np.abs(z - h - 0.6 * sk) - 0.0045], -1)
            e = np.linalg.norm(np.maximum(c, 0), axis=-1) + np.minimum(c.max(-1), 0) - 0.0115
            d = e if d is None else np.minimum(d, e)
        return d

    TK = cKDTree(np.array([(0.058 * i + 0.029 * (j % 2), 0.050 * j) for i in range(-6, 7) for j in range(-6, 7)]))

    def kr_k(V, N):
        U_ = np.stack([V[:, 0] + 0.6 * np.minimum(0, V[:, 2] - 0.085) * np.sign(V[:, 0]) * (np.abs(N[:, 0]) > 0.6), V[:, 1] + (0.6 * V[:, 2] if True else 0)], 1)
        d, j = TK.query(U_)
        return np.where(d < 0.0145, np.array(TOCH)[j % 3], SIN)

    _N["костюм"] = setka(kostum_, ((-0.20, -0.15, -0.002), (0.20, 0.15, 0.12)), 0.0024, kr_k, "kostum")
    g = Geo()  # жёлтое жабо сверху
    for k in range(3):
        def F(u, w, k=k):
            A = 2 * pi * np.asarray(u)
            vol = np.sin(13 * A + 1.7 * k) * w
            r = 0.030 + (0.058 - 0.006 * k) * w + 0.004 * vol
            return r * np.cos(A), 0.86 * r * np.sin(A), 0.099 + 0.009 * k + 0.012 * vol + 0.004 * w

        grid(g, F, 200, 8, ZHB, cu=True), grid(g, F, 200, 8, ZHB, cu=True, flip=True)
    _N["жабо"] = g.done()
    g = Geo()  # крышка сундука, на ней всё лежит
    for i in range(-3, 4):
        rbox(g, (0, i * 0.112, -0.012), (0.92, 0.110, 0.030), 0.004, SUND[0], n=2)
    for x in (-0.36, 0.36):
        rbox(g, (x, 0, 0.0055), (0.050, 0.80, 0.006), 0.002, SUND[1], n=2)
        for y in np.linspace(-0.36, 0.36, 9):
            g.lathe([(0, 0.0045), (0.006, 0.0036), (0.0085, 0.0)], SUND[1], T_(x, y, 0.0085), 14, 60)
    rbox(g, (0, -0.40, -0.10), (0.92, 0.02, 0.20), 0.004, SUND[0], n=2)
    rbox(g, (0, -0.414, -0.030), (0.10, 0.010, 0.075), 0.006, STAL, n=3)
    _N["сундук"] = g.done()


def rekvizit(t, T0, T1, fon):
    """«Смешить детей»: на сундуке парик, башмаки, костюм в горох. Ты берёшь красный нос — свою новую работу."""
    init_rekvizit()
    n = t - T0
    b = io_(n, 0.05, 0.34)  # потянулся
    vz = io_(n, 0.40, 0.98)  # взял и поднёс
    zs = 0.0030
    X = Kucha()
    X.add(_N["сундук"])
    X.add(_N["костюм"], T_(-0.115, 0.075, zs) @ R_("z", 9)), X.add(_N["жабо"], T_(-0.115, 0.075, zs) @ R_("z", 9))
    X.add(_N["парик"], T_(0.165, 0.215, zs) @ R_("z", 30) @ S_(1.0))
    for x, y, a in ((0.175, 0.000, -26), (0.318, 0.045, -12)):
        X.add(_N["башмак"], T_(x, y, zs) @ R_("z", a) @ S_(0.92)), X.add(_N["шнурки"], T_(x, y, zs) @ R_("z", a) @ S_(0.92))
    N0 = np.array([-0.085, -0.150, zs + 0.0250])
    E = np.array([0.010, -0.640, 0.560])
    N1 = np.array([-0.012, -0.300, 0.345])
    N = vlerp(N0, N1, vz) + np.array([0, 0, 0.05]) * sin(pi * vz) * 0.5
    X.add(BO._Q["нос"], T_(*N))
    m = Obem("ty", E + np.array([0.05, -0.12, -0.26]), dict(open=0.5), fwd=(0, 1, 0), lean=10)
    m.tolko = True
    h = H15.H("нос")
    f, bk = H15.ot_glaza((-0.30, 0.62, -0.72), (-0.42, 0.72, -0.55))
    f1, bk1 = H15.ot_glaza((-0.20, 0.90, -0.40), (-0.62, 0.40, 0.66))
    ff, bb = un(vlerp(f, f1, vz)), un(vlerp(bk, bk1, vz))
    W, ff, bb = h.osi(N, ff, bb)
    W = W + np.array([0.10, -0.16, 0.10]) * (1 - b)
    m.ruka(-1, W, [(h.imya, 1.0)] if b > 0.98 else [(h.imya, b), ("open2", 1 - b)], ff, bb, None, (0.8, -0.3, -0.5))
    m.v_scenu(X)
    X.light((-0.35, -0.10, 0.55), "fff0d8", 1.1, 0.75), X.light((0.45, 0.35, 0.50), "ffb878", 1.0, 0.8)
    v = (E + np.array([0, 0.03, -0.01]) * io_(n, 0, 1.0), np.array([0.015, 0.010, 0.085]) + np.array([-0.01, 0, 0.05]) * vz, 33.0, 2.0 - 2.5 * io_(n, 0, 1.0))
    kino.look(vin=0.30, con=0.15, sat=1.08, bloom=0.06)
    return [fon, v_sloy(BO._Q["день"], X, v, ((0.02, 0.0, 0.08), 0.42), 973, L=(-0.55, -0.60, 0.58), line=0.003, tn=(1.0, 0.95, 0.94, 1.0, 0.5))]


def fon_igrovoy(c, t):
    """Игровая за сундуком, не в фокусе: бирюзовая стена, рисунки, шарики, дети на стульчиках ждут."""
    c.drawPaint(pt(sh=lin(0, 0, 0, 1000, ["3c9c98", "2c7c80", "1f5c64"])))
    q_ = skia.Paint()
    q_.setImageFilter(skia.ImageFilters.Blur(26, 26))
    c.saveLayer(None, q_)
    for i, (x, y) in enumerate(((110, 60), (420, 30), (760, 70), (980, 40))):
        c.save(), c.translate(x - 70, y), c.scale(150, 150), BO.ris_det(c, 0, 0, i, 1.0), c.restore()
    for x, y, r, k in ((250, 150, 62, "f45058"), (335, 95, 56, "ffc83c"), (640, 120, 64, "5c8cf0"), (900, 200, 58, "f45058")):
        y = y + 8 * sin(1.7 * t + x)
        c.drawLine(x, y + r, x + 12, y + 420, pt("ffffff", 0.5, 3)), c.drawPath(ell(x, y, r, r * 1.16), pt(k)), c.drawPath(ell(x - r * 0.35, y - r * 0.45, r * 0.2, r * 0.3), pt("ffffff", 0.7))
    for i, (x, col, kr) in enumerate(((90, "ff9c3c", "7c4c30"), (330, "e85c9c", "30202c"), (590, "5cb85c", "c88c4c"), (850, "f4c43c", "4c3024"), (1040, "6c7cf0", "8c5434"))):
        y = 440 + 7 * abs(sin(5.5 * t + 1.7 * i))
        c.drawPath(rr(x - 62, y + 62, 124, 260, 46), pt(col)), c.drawCircle(x, y, 60, pt("f0c0a0")), c.drawPath(kit.poly([(x - 62, y + 4), (x - 56, y - 44), (x, y - 72), (x + 56, y - 44), (x + 62, y + 4), (x + 30, y - 26), (x - 26, y - 24)]), pt(kr))
        c.drawPath(ell(x, y + 24, 20, 13), pt("7c2434")), c.drawCircle(x - 20, y - 2, 6, pt("30202c")), c.drawCircle(x + 20, y - 2, 6, pt("30202c"))
    c.restore()


# ------------------------------------------------------------ Юля в полный рост: джинсы, кеды
DZH = mat2("4c6ca4", "34508a", "1a2a58", "0c1430", "a8c0f0", "2c4478", hard=0, hiw=0.05, line=0.35)
DZHT = mat2("7494c8", "5474ac", "283c70", "141e40", "ccdcff", "44609a", hard=0, hiw=0.05, line=0.25)
STROK = mat2("f0b45c", "d8944c", "805430", "402818", "ffffff", "c08840", hard=0, hiw=0.0, line=0.1)
KED = mat2("fffaf0", "ece4e0", "a098b4", "504868", "ffffff", "d0c8d4", hard=0, hiw=0.15, line=0.35)
KEDZ = mat2("ffc84c", "f0a830", "94601c", "44280c", "ffffff", "d8962c", hard=0, hiw=0.10, line=0.35)


def dzhinsy_(p):
    x, y, z = p[..., 0], p[..., 1], p[..., 2]
    d = ell_(p, (0, 0.004, 0.870), (0.148, 0.106, 0.115))
    for s, (kx, ky), (ax, ay) in ((-1, (-0.082, -0.012), (-0.088, 0.012)), (1, (0.092, -0.052), (0.112, -0.020))):  # левая чуть согнута: стоит свободно
        n = lomanaya(p, [(s * 0.074, 0.004, 0.800), (0.5 * (s * 0.074 + kx), 0.5 * ky - 0.006, 0.640), (kx, ky, 0.470), (0.5 * (kx + ax) + 0.002 * s, 0.5 * (ky + ay) + 0.010, 0.320), (ax, ay, 0.105)], [0.079, 0.069, 0.056, 0.0515, 0.0445], 0.035)
        e = 0.0
        for z0, w, a in ((0.150, 0.018, 0.0036), (0.190, 0.020, 0.0026), (0.455, 0.022, 0.0026), (0.500, 0.022, 0.0020), (0.735, 0.026, 0.0024)):  # гармошка у щиколотки, заломы под коленом и в паху
            u = (z - z0 - 0.022 * np.sin(18 * (x - ax) + 40 * z0) - 0.35 * (y - ay)) / w
            e = e + a * np.exp(-u * u)
        d = smin(d, n - e, 0.030)
    d = smax(d, z - 0.930, 0.004)
    for s, ax, ay in ((-1, -0.088, 0.012), (1, 0.112, -0.020)):  # подворот
        q = np.stack([np.linalg.norm(p[..., :2] - np.array([ax, ay], "f4"), axis=-1) - 0.0490, np.abs(z - 0.100) - 0.018], -1)
        d = np.minimum(d, np.linalg.norm(np.maximum(q, 0), axis=-1) + np.minimum(q.max(-1), 0) - 0.003)
    return d


def ked_(p):
    z = p[..., 2]
    d = ell_(p, (0, -0.110, 0.040), (0.045, 0.062, 0.030))
    d = smin(d, ell_(p, (0, -0.030, 0.046), (0.038, 0.100, 0.034)), 0.03)
    d = smin(d, kap_(p, (0, 0.030, 0.045), (0, 0.022, 0.092), 0.036, 0.036), 0.03)
    d = smax(d, -kap_(p, (0, 0.022, 0.085), (0, 0.02, 0.15), 0.030, 0.030), 0.005)
    q = p * np.array([1, 1, 0.0], "f4")
    pod = np.maximum(smin(ell_(q, (0, -0.105, 0), (0.049, 0.070, 1.0)), smin(ell_(q, (0, 0.020, 0), (0.040, 0.054, 1.0)), ell_(q, (0, -0.04, 0), (0.041, 0.090, 1.0)), 0.02), 0.02), np.abs(z - 0.013) - 0.013)
    return np.minimum(d, pod - 0.0015)


def init_nogi():
    if "джинсы" in _N:
        return

    def kr_d(V, N):
        x, y, z = V.T
        a = np.where(x < 0, -0.088, 0.112)
        return np.where((z < 0.121), DZHT, DZH)

    _N["джинсы"] = setka(dzhinsy_, ((-0.19, -0.16, 0.070), (0.20, 0.14, 0.94)), 0.0032, kr_d, "dzhinsy2")
    _N["кед"] = setka(ked_, ((-0.06, -0.19, -0.004), (0.06, 0.09, 0.14)), 0.0022, lambda V, N: np.where(V[:, 2] < 0.0265, KED, np.where((V[:, 1] < -0.128), KED, KEDZ)), "ked")
    g = Geo()
    for i, y in enumerate((-0.085, -0.066, -0.047, -0.028, -0.010)):
        z = 0.0740 + 0.0042 * i
        g.tube([(x * 0.021, y + 0.006 * x, z + 0.004 * (1 - x * x)) for x in np.linspace(-1, 1, 10)], 0.0021, KED, 7)
    for s in (-1, 1):
        g.tube([(s * (0.001 + 0.022 * sin(a)), -0.012 - 0.016 * (1 - cos(a)) * 0.5, 0.0985 + 0.004 * sin(a)) for a in np.linspace(0, 2 * pi * 0.96, 20)], 0.0018, KED, 7)
    _N["шнурки кед"] = g.done()


def nogi_yuli(X, M):
    """Ноги Юли: M — точка на полу под тазом, лицом к −y."""
    init_nogi()
    M = M @ np.diag([0.90, 0.90, 1.0, 1.0])
    X.add(_N["джинсы"], M)
    if "подол" not in _N:  # свитер закрывает пояс: резинка в рубчик
        g = Geo()
        def F(u, v):
            a, q = 2 * pi * np.asarray(u), np.asarray(v)
            k = 1 + 0.012 * np.sign(np.sin(46 * a)) * np.clip((q - 0.45) * 9, 0, 1) - 0.05 * np.clip((q - 0.45) * 3, 0, 1) + 0.020 * np.sin(3 * a + 1.0) * np.sin(pi * np.clip(q * 1.6, 0, 1))
            w = np.clip(q / 0.74, 0, 1)
            w = w * w * (3 - 2 * w)
            return (0.084 + 0.070 * w) * k * np.cos(a), 0.004 + (0.060 + 0.055 * w) * k * np.sin(a), 1.075 - 0.255 * q  # верх уходит внутрь свитера: без ступеньки на талии
        for fl in (False, True):
            grid(g, F, 368, 26, Ob.MAT["yulya"]["tkan"], cu=True, flip=fl)
        _N["подол"] = g.done()
    X.add(_N["подол"], M)
    for x, y, a in ((-0.088, 0.012, -10), (0.112, -0.020, 16)):
        X.add(_N["кед"], M @ T_(x, y - 0.004, 0) @ R_("z", a)), X.add(_N["шнурки кед"], M @ T_(x, y - 0.004, 0) @ R_("z", a))


def pyatno(c, v, C, rx, ry, a=0.5, blur=26, kol="0a0c1c"):
    """Мягкая тень на плоскости пола под стоящей вещью."""
    w = cam(v)
    f = 1080 * w.F / w.W
    P = []
    for q in np.linspace(0, 2 * pi, 40, endpoint=False):
        d = w.R @ (np.array([C[0] + rx * cos(q), C[1] + ry * sin(q), C[2]]) - w.E)
        if d[2] < 0.05:
            return
        P.append((540 + f * d[0] / d[2], 960 - f * d[1] / d[2]))
    c.drawPath(kit.poly(P), pt(kol, a, blur=blur))


def vhod(t, T0, T1, soft=1.2):
    """«А она привела тебя в детскую больницу»: Юля у входа машет «пошли», камера поднимается на вывеску."""
    init_nogi()
    n = t - T0
    a = io_(n, 0.55, 1.25)  # к вывеске
    Y0 = 1.05
    ve = sin(2 * pi * 2.3 * n)
    m = Obem("yulya", np.array([0.0, Y0, 1.400 + 0.002 * sin(9 * n)]), dict(open=0.42, look=0.0, lookY=0.02, mouth="ulyb", by=-0.10, bi=-0.10, bo=0.10, wi=0.95), lean=2, roll=-1.5 + 1.0 * ve, yaw=-4, nod=-2 + 1.2 * ve, tilt=-6, k=0.94, L=(-0.70, -0.55, 0.46))
    m.ruka(1, np.array([0.200, Y0 - 0.03, 0.845]), [("relax", 1.0)], un(np.array([0.05, -0.10, -1.0])), un(np.array([1.0, -0.2, 0.0])), None, (0.6, 0.7, -0.2))
    z = 0.5 + 0.5 * ve  # зовёт ладонью
    m.ruka(-1, np.array([-0.262, Y0 - 0.175, 1.335 + 0.012 * z]), [("mah16", 1.0)], un(np.array([-0.08 + 0.10 * ve, -0.20 - 0.35 * z, 1.0])), un(np.array([-0.15, 0.95, 0.25 + 0.3 * z])), None, (-0.55, 0.35, -0.75))
    X = Kucha()
    m.v_scenu(X), YU.pryadi(X, m, t), YU14.nadet(m, BO._Q["tx"], X)
    nogi_yuli(X, T_(0.006, Y0 + 0.015, 0))
    X.light((0.85, Y0 + 0.9, 1.9), "ffe0b0", 2.0, 1.1), X.light((-0.85, Y0 + 0.75, 1.8), "bfe0ff", 1.8, 0.55), X.light((-0.7, Y0 - 1.2, 1.2), "fff0dc", 1.8, 0.40)
    E = np.array([-0.10 + 0.08 * a, -1.72 + 0.20 * io_(n, 0, T1 - T0), 1.18 - 0.10 * a])
    A = vlerp(np.array([0.0, Y0, 0.86]), np.array([0.0, 4.82, 2.34]), a)
    v = (E, A, mix(29.0, 25.0, a), mix(-1.5, 0.0, a))
    kino.look(vin=0.28, con=0.16, sat=1.06, bloom=0.07)
    H_ = Kucha()
    H_.add(BO._Q["вход"])
    BO._Q["день"].bias = max(BO._Q["день"].bias, 0.05)
    return [Far((BO._Q["день"], H_, v, ((0, 2.6, 1.6), 5.0)), soft=soft * (1 - a) + 0.2 * a, dim=0.86), lambda c: (pyatno(c, v, (0.02, Y0 + 0.02, 0.0), 0.27, 0.17, 0.55), pyatno(c, v, (-0.095, Y0 - 0.02, 0.0), 0.075, 0.13, 0.6, 10), pyatno(c, v, (0.105, Y0 - 0.05, 0.0), 0.075, 0.13, 0.6, 10)), sloy_u(X, v, m, t, ((0, Y0, 0.85), 1.05), 974, kk="юля10в", line=0.006)]


kist10.POZY["mah16"] = dict(index=(4, 4, 8, 5), middle=(0, 2, 8, 5), ring=(-4, 5, 9, 6), little=(-10, 8, 10, 6), thumb=(24, 2, 0, 8, 8))


# ------------------------------------------------------------ «Дети рыдали от смеха»: нос катится перед стульчиками и упирается в тапочек-зайца
def sharik(t, T0, T1):
    import f15, lesha13, tapki14
    f15.init()
    n = t - T0
    pl = f15._V["pl"]
    r = 0.029
    u = 1 - (1 - cl(n / 1.22)) ** 1.55
    xk = 0.5520  # здесь он касается тапочка
    x = mix(-1.02, xk, u)
    z, q = r + 0.004, n + 0.06
    for d, h in ((0.26, 0.13), (0.18, 0.05), (0.12, 0.016)):
        if 0 <= q < d:
            z += h * 4 * (q / d) * (1 - q / d)
            break
        q -= d
    ot = max(0.0, n - 1.22)
    x -= 0.016 * exp(-5 * ot) * abs(sin(9 * ot)) * (ot > 0)  # чуть отскочил от тапка и замер
    P = np.array([x, 1.020 - 0.02 * u, z])
    k = io_(n, 0.10, 1.25)
    E = np.array([mix(-0.52, 0.40, k), mix(0.24, 0.36, k), mix(0.175, 0.150, k)])
    A = np.array([mix(-0.66, 0.565, k), 1.22, mix(0.050, 0.070, k)])
    v = (E, A, mix(27.0, 25.0, k), mix(-2.5, 1.0, k))
    X, Y = Kucha(), Kucha()
    X.add(f15._V["комната"])
    za, f15.ZA = f15.ZA, 99.0
    try:
        f15.detki(Y, 3.0 + n)
    finally:
        f15.ZA = za
    Y.add(BO._Q["нос"], T_(*P) @ R_("y", math.degrees((x + 1.02) / r)) @ S_(r / 0.025))
    dr = 1.6 * exp(-6 * ot) * sin(26 * ot) * (ot > 0)
    for s in (-1, 1):
        Y.add(tapki14.tapok(s), T_(0.690 + s * 0.058, 1.105, 0.004) @ R_("z", s * 7 + (dr if s < 0 else 0)) @ R_("x", dr if s < 0 else 0) @ S_(1.12))
        Y.add(NOSOK(s), T_(0.690 + s * 0.053, 1.125, 0.004))
    Y.add(lesha13.shtany(), T_(0.690, 1.125, 0.004))
    Y.light((0.2, 0.3, 1.0), "fff0d8", 1.6, 0.40)
    kino.look(vin=0.24, con=0.13, sat=1.08, bloom=0.10)
    return [Far((pl, X, v, ((0.1, 1.6, 0.4), 1.6)), soft=1.4, dim=0.95), Near((pl, Y, v, ((0.0, 1.35, 0.22), 1.15)), line=0.004, key=705)]


def NOSOK(s):
    import s10
    return s10._V["носок", int(s > 0)]


# ------------------------------------------------------------ «Потом ты смываешь грим»: ватный диск с красной улыбкой, цветная вода в раковине
VATA = mat2("ffffff", "f4f0f0", "b8b0c4", "605870", "ffffff", "e0d8e0", hard=0, hiw=0.05, line=0.25)
GRK, GRB, GRS, GRJ = (mat2(a, b, d, e, "ffffff", b, hard=0, hiw=0.25, line=0.0) for a, b, d, e in (("f06468", "dc4048", "8c2838", "48101c"), ("ffe8dc", "f4d0c4", "b08c98", "605060"), ("7898f0", "5074dc", "283c84", "10183c"), ("ffdc88", "f4c04c", "a07028", "543c10")))


def disk_(vid):
    """Использованный ватный диск: тиснёный край и мазки грима."""
    k = ("диск", vid)
    if k in _N:
        return _N[k]
    R, n = 0.0300, 74
    g = Geo()

    def F(u, v, s=1):
        r, a = R * np.asarray(u) ** 0.9, 2 * pi * np.asarray(v)
        z = 0.0026 * np.sqrt(np.clip(1 - np.asarray(u) ** 7, 0, 1)) + 0.00045 * np.sin(520 * r * np.cos(a)) * np.sin(520 * r * np.sin(a)) * (np.asarray(u) < 0.86) - 0.0007 * np.exp(-((np.asarray(u) - 0.88) / 0.03) ** 2)
        return r * np.cos(a), r * np.sin(a), s * z

    uu, vv = np.meshgrid(np.linspace(0.001, 1, 60), np.linspace(0, 1, 181), indexing="ij")
    for s in (1, -1):
        P = np.stack(F(uu, vv, s), -1).reshape(-1, 3)
        i, j = np.meshgrid(np.arange(59), np.arange(180), indexing="ij")
        a = (i * 181 + j).ravel()
        T_l = np.concatenate([np.stack([a, a + 181, a + 182], 1), np.stack([a, a + 182, a + 1], 1)])
        e = 1e-3
        N_ = np.stack([0 * uu, 0 * uu, np.full(uu.shape, float(s))], -1).reshape(-1, 3) + np.stack([np.cos(2 * pi * vv), np.sin(2 * pi * vv), 0 * vv], -1).reshape(-1, 3) * (np.clip(uu.reshape(-1, 1) - 0.9, 0, 1) * 9) + 0.16 * np.stack([shum(P, 2600, q) for q in (1, 2, 3)], -1)
        if s < 0:
            T_l = T_l[:, ::-1]
        K = np.full(len(P), VATA)
        if s > 0:
            x, y = P[:, 0] / R, P[:, 1] / R
            sh = shum(P, 330, 10 + vid) * 0.30 + shum(P, 1100, 20 + vid) * 0.16
            sm = np.abs(y - (0.95 * x * x - 0.42)) - 0.185 * np.sqrt(np.clip(1 - (x / 0.72) ** 2, 0, 1)) + 0.25 * sh  # отпечаток нарисованной улыбки
            be = np.hypot(x * 0.9, y) - 0.80 + 0.5 * sh
            si = np.hypot((x - 0.38) / 0.30, (y - 0.46) / 0.17) - 1 + sh * 1.4
            si2 = np.hypot((x + 0.36) / 0.26, (y - 0.48) / 0.15) - 1 + sh * 1.4
            K = np.where(be < 0, GRB, K)
            if vid != 1:
                K = np.where(sm < 0, GRK, K)
            if vid != 2:
                K = np.where((si < 0) | (si2 < 0), GRS, K)
        KT = K[T_l]
        g.add(P, T_l, np.where(KT[:, 1] == KT[:, 2], KT[:, 1], KT[:, 0]), N_)
    _N[k] = g.done()
    return _N[k]


def krugi(X, t, C):
    """Круги от капель на воде."""
    g = Geo()
    ok = False
    for (x, y, t0, m) in C:
        n = t - t0
        if 0 < n < 0.55:
            ok = True
            r = 0.010 + 0.062 * n
            g.tube([(x + r * cos(a), y + 0.9 * r * sin(a), 0.7372) for a in np.linspace(0, 2 * pi, 40)], 0.0012 * (1 - n / 0.55) + 0.0002, m, 6)
    if ok:
        X.add(g.done())


def razvody():
    """Смытый грим в воде: рваные красные, синие и жёлтые струи по спирали к сливу."""
    if "разводы" in _N:
        return _N["разводы"]
    nr, na = 110, 420
    r, a = np.meshgrid(np.linspace(0.004, 0.1165, nr), np.linspace(0, 2 * pi, na + 1), indexing="ij")
    fi = a + 5.2 * np.log(r / 0.1165 + 0.10)  # закрутка сильнее к середине
    q = np.stack([np.cos(fi), np.sin(fi), 14.0 * r], -1)
    s1, s2, s3 = (0.8 * shum(q, 3.0, k) + 0.6 * shum(q, 8.0, k + 9) + 0.35 * shum(q, 19.0, k + 19) for k in (31, 32, 33))
    sp = lambda k, f: np.abs(np.sin(0.5 * (k * fi) + f))
    K = np.full(r.shape, GRW)
    K = np.where(np.abs(s2 + 0.2) < 0.16, GRR, K)
    K = np.where(sp(3, 0.0) + 0.50 * s1 > 0.95, GRR, K)
    K = np.where(sp(3, 0.0) + 0.50 * s1 > 1.13, KRW, K)
    K = np.where(sp(2, 1.1) + 0.55 * s2 > 1.20, SIW, K)
    K = np.where(sp(1, 2.2) + 0.55 * s3 > 1.30, ZHW, K)
    K = np.where(r < 0.0125, SLIV, K)
    P = np.stack([r * np.cos(a), r * np.sin(a), 0.0004 * s1 - 0.004 * np.exp(-(r / 0.014) ** 2)], -1).reshape(-1, 3)
    N_ = np.stack([0.10 * s2, 0.10 * s3, np.ones_like(r)], -1).reshape(-1, 3)
    i, j = np.meshgrid(np.arange(nr - 1), np.arange(na), indexing="ij")
    b = (i * (na + 1) + j).ravel()
    T_l = np.concatenate([np.stack([b, b + na + 1, b + na + 2], 1), np.stack([b, b + na + 2, b + 1], 1)])
    KT = K.ravel()[T_l]
    g = Geo()
    g.add(P, T_l, np.where(KT[:, 1] == KT[:, 2], KT[:, 1], KT[:, 0]), N_)
    _N["разводы"] = g.done()
    return _N["разводы"]


GRW, GRR, KRW, SIW, ZHW, SLIV = (mat2(a, b, d, e, "ffffff", b, hard=0, hiw=0.9, line=0.0) for a, b, d, e in (("e8ccd4", "d8b4c0", "8c6c80", "4c3c50"), ("e08c98", "d07484", "804454", "40202c"), ("cc4854", "b83444", "701c30", "340c18"), ("6c84d0", "5068b8", "283870", "141c3c"), ("ecc884", "d8ac60", "886038", "44301c"), ("4c5868", "343c4c", "181c28", "0a0c14")))


def mytyo(t, T0, TK, T1, s10):
    """Диск с улыбкой в твоей руке — и раковина, где крутится красно-синяя вода."""
    n = t - T0
    pl = BO._Q["каф"]
    X, Y, R = Kucha(), Kucha(), Kucha()
    X.add(BO._Q["дверь"], T_(0.2, -0.12, 0)).add(s10._V["пол туалета"])
    Y.add(s10._V["раковина"]), Y.add(razvody(), T_(0, 0.22, 0.7352) @ np.diag([1.18, 0.86, 1.0, 1.0]) @ R_("z", 150 * t)), Y.add(s10._V["струя"])
    for q, (x, y, z, a, b) in enumerate(((-0.232, 0.150, 0.8605, 0, 30), (-0.226, 0.200, 0.8650, 9, 100))):
        Y.add(disk_((1, 2)[q]), T_(x, y, z + 0.0030) @ R_("x", a) @ R_("z", b))
    Y.add(BO._Q["нос"], T_(0.228, 0.140, 0.8860))
    ks = (s10.KRV, s10.KBV, s10.KRV, s10.KZV, s10.KBV, s10.KRV)
    q = np.random.default_rng(3)
    C = [(q.uniform(-0.055, 0.055), 0.20 + q.uniform(-0.05, 0.05), T0 + 0.30 + 0.17 * i, ks[i % 6]) for i in range(9)]
    krugi(Y, t, [(*q_[:3], GRW) for q_ in C])
    g = Geo()  # капли с лица
    g.box((0, 0, -9.0), (0.001, 0.001, 0.001), ks[0])
    for x, y, t0, m in C:
        h = 4.9 * (t0 - t) * (t0 - t + 0.50) if 0 < t0 - t < 0.30 else None
        if h is not None:
            g.lathe([(0.0040 * sin(a), -0.0040 * (1.7 if a > pi / 2 else 1.0) * cos(a)) for a in np.linspace(0, pi, 10)], m, T_(x, y, 0.74 + h), 14, 60)
    Y.add(g.done())
    if t < TK:
        u = 1 - (1 - cl(n / 0.42)) ** 2.4
        E = np.array([0.0, -0.20, 1.42])
        v = (E, np.array([0.0, 0.21, 1.00]), 41.0, 2.0 - 2.0 * u)
        C0 = vlerp(np.array([0.030, -0.020, 1.395]), np.array([-0.012, 0.130, 1.190]), u) + np.array([0.0016 * sin(9 * n), 0, 0.0016 * sin(7 * n)])
        d = un(C0 - E)
        zt = un(-d + np.array([0.10, 0, 0.22]))
        xt = un(np.cross([0, 0, 1.0], -d))
        xt = un(xt - zt * (xt @ zt))
        MD = np.eye(4)
        MD[:3, 0], MD[:3, 1], MD[:3, 2], MD[:3, 3] = xt, np.cross(zt, xt), zt, C0
        MD = MD @ R_("z", 10 - 16 * u)
        R.add(disk_(0), MD)
        h = H15.H("ткань").na(K_16(np.array([0.0195, -0.0125, 0]), (-0.84, 0.54, 0), (0, 0, 1)))
        m = pov(E, dz=-0.26, dy=-0.10, lean=8)
        h.ruka(m, MD, (0.75, -0.3, -0.6))
        m.v_scenu(R)
    else:
        k = io_(t, TK, T1)
        v = (np.array([0.07, 0.03 + 0.02 * k, 1.27 - 0.02 * k]), np.array([0.004, 0.215, 0.755]), 33.0 - 3.0 * k, -8.0 + 10 * k)
        m = None
    for Q in (X, Y, R):
        Q.light((-0.6, -0.2, 1.9), "fff0dc", 1.1, 0.24), Q.light((0.7, 0.2, 1.6), "9cc8ff", 0.9, 0.40)
    kino.look(vin=0.36, con=0.16, sat=1.10, bloom=0.03)
    k_ = ((0, 0.2, 1.0), 0.8)
    L = [Far((pl, X, v, ((0, 0.6, 1.2), 1.6)), soft=2.2, dim=0.85), Near((pl, Y, v, k_), line=0.004, key=866)]
    return L + ([v_sloy(pl, R, v, (tuple(C0), 0.35), 867, L=(-0.5, -0.5, 0.75), line=0.003)] if m is not None else [])


K_16 = H15.K_


# ------------------------------------------------------------ полотенце: махра, полоса по краю, следы смытого грима
MAHR = mat2("fffaf2", "ece4de", "a49cb4", "50485f", "ffffff", "d8d0d8", hard=0, hiw=0.03, line=0.30)
POLT = mat2("58b8ac", "3c948c", "1c4c50", "0c2428", "c8fff0", "34807c", hard=0, hiw=0.03, line=0.10)
SLK, SLS, SLR = (mat2(a, b, d, e, "ffffff", b, hard=0, hiw=0.03, line=0.0) for a, b, d, e in (("f08084", "e05c64", "8c3444", "481824"), ("94acf0", "6c88dc", "344884", "18203c"), ("ffd4cc", "f4b8b4", "a87888", "583c4c")))


def polotence16(A, B, t, dl=0.30, prog=0.045):
    """Полотенце между руками: верх провис, складки, ворс; грим смазан мокрыми пятнами, а не наклеен кусками."""
    A, B = np.asarray(A, "f8"), np.asarray(B, "f8")
    ax = un(B - A)
    nz = un(np.cross(ax, [0, 0, 1.0]))
    if nz[1] > 0:
        nz = -nz
    nu, nv = 200, 130
    u, v = np.meshgrid(np.linspace(0, 1, nu), np.linspace(0, 1, nv), indexing="ij")

    def P(u, v):
        s = np.sin(pi * u)
        kr = np.clip(np.minimum(u, 1 - u) / 0.10, 0, 1)  # у рук собрано
        w = (0.013 * np.sin(5.5 * pi * u + 0.6 + 0.5 * v) * (0.30 + v) + 0.009 * np.sin(2.2 * pi * u + 2.4 * v)) * (0.35 + 0.65 * kr)
        down = prog * s ** 1.0 + dl * v * (1 - 0.08 * np.cos(2 * pi * u))
        b = A + (B - A) * u[..., None]
        return b + nz * w[..., None] + np.array([0, 0, -1.0]) * down[..., None]

    Q = P(u, v)
    N = np.cross(np.gradient(Q, axis=0), np.gradient(Q, axis=1))
    N /= np.maximum(np.linalg.norm(N, axis=-1, keepdims=True), 1e-9)
    if (N @ nz).mean() < 0:
        N = -N
    p2 = np.stack([u * 0.27, v * dl, 0 * u], -1)
    vor = np.stack([shum(p2, 1500, 1), shum(p2, 1500, 2), shum(p2, 1500, 3)], -1) * 0.34
    if "мазки" not in _N:
        s1, s2 = shum(p2, 60, 5) * 0.55 + shum(p2, 210, 6) * 0.30, shum(p2, 75, 7) * 0.55 + shum(p2, 230, 8) * 0.30
        K = np.full(u.shape, MAHR)
        rot = np.abs(v - 0.46 - 0.55 * (u - 0.5) ** 2 * -1.6) - 0.050 * np.sqrt(np.clip(1 - ((u - 0.5) / 0.20) ** 2, 0, 1)) + 0.10 * s1  # рот, смазанный вбок
        K = np.where((np.hypot((u - 0.5) / 0.30, (v - 0.36) / 0.30) - 1 + 1.1 * s2 < 0), SLR, K)
        K = np.where((rot < 0) | (np.hypot((u - 0.70) / 0.06, (v - 0.44) / 0.035) - 1 + s1 < 0), SLK, K)
        for c in (0.36, 0.63):
            K = np.where(np.hypot((u - c) / 0.055, (v - 0.21) / 0.085) - 1 + 1.3 * s2 < 0, SLS, K)
        K = np.where((v > 0.80) & (v < 0.86) | (v > 0.885) & (v < 0.90), POLT, K)
        _N["мазки"] = K
    K = _N["мазки"].ravel()
    i, j = np.meshgrid(np.arange(nu - 1), np.arange(nv - 1), indexing="ij")
    a = (i * nv + j).ravel()
    T_l = np.concatenate([np.stack([a, a + nv, a + nv + 1], 1), np.stack([a, a + nv + 1, a + 1], 1)])
    q = Q.reshape(-1, 3)
    if (np.cross(q[T_l[:, 1]] - q[T_l[:, 0]], q[T_l[:, 2]] - q[T_l[:, 0]]) @ nz).mean() < 0:
        T_l = T_l[:, ::-1]
    KT = K[T_l]
    G = np.where(KT[:, 1] == KT[:, 2], KT[:, 1], KT[:, 0])
    g = Geo()
    n1 = (N + vor).reshape(-1, 3)
    g.add(q + nz * 0.0020, T_l, G, n1), g.add(q - nz * 0.0020, T_l[:, ::-1], np.full(len(T_l), MAHR), -(N + vor).reshape(-1, 3))
    for V_ in (Q[:, -1], Q[0], Q[-1], Q[:, 0]):  # подшитый край
        g.tube([tuple(x) for x in V_[::3]], 0.0029, MAHR, 8)
    return g.done()


def ruki_polotence(m, A, B):
    """Обе руки держат край щипком: большой спереди, четыре пальца за тканью, предплечья видны."""
    ax = un(np.asarray(B) - np.asarray(A))
    for sd, P, s in ((1, A, 1.0), (-1, B, -1.0)):
        h = H15.H("ткань", sd)
        K = H15.K_(np.asarray(P) + ax * s * 0.020 + np.array([0, 0, -0.012]), ax * s * 0.62 + np.array([0, 0.12, -0.60]), (0, -1.0, 0.10))
        if sd > 0:  # левая — зеркало: ось поперёк листа та же, что у правой в зеркале
            K = K.copy()
        W, f, b = h.na(K).mir_(np.eye(4))
        m.ruka(sd, W, [(h.imya, 1.0)], f, b, None, (-s * 0.85, -0.25, -0.55))


# ------------------------------------------------------------ на ладони Лёши: сложенная вчетверо сотня и нос поверх
NOS_K = 0.76


def dar(X, o, f, up, kach=0.0):
    """o — точка на ладони, f — к пальцам, up — от ладони. Купюра настоящего размера, сложена вчетверо, нос лежит на ней."""
    up = un(up - f * (up @ f))
    e = un(np.cross(f, up))

    def ku(u, w):
        s_, w = np.asarray(u) * 0.156, np.asarray(w)
        q = np.abs(s_ - 0.078)
        x_ = 0.039 - q + 0.0  # край со сгибом справа
        x_ = np.where(s_ < 0.078, s_ - 0.039, 0.117 - s_)
        ver = np.clip((s_ - 0.0755) / 0.005, 0, 1)
        y_ = np.where(w < 0.5, w * 0.066, 0.066 - w * 0.066) - 0.0165
        niz = np.clip((w - 0.47) / 0.06, 0, 1)
        z_ = 0.0016 + ver * (0.0030 + 0.0060 * np.clip((0.039 - x_) / 0.078, 0, 1) ** 1.6) + 0.0008 * (1 - 2 * ver) * niz * -1 + 0.0008 * np.sin(9 * np.abs(x_) * 20)
        z_ = z_ + 5.0 * (x_ ** 2 * 0.55 + y_ ** 2)
        return tuple(o[k] + e[k] * x_ + f[k] * y_ + up[k] * z_ for k in range(3))

    X.add(KD.kupyura(ku, 90, 24))
    c = o + up * (0.0062 + 0.025 * NOS_K) + e * (0.010 + 0.0008 * kach) + f * (0.001 + 0.0015 * kach)
    X.add(BO._Q["нос"], T_(*c) @ S_(NOS_K))
    return c


import s10_kadry as KD

"""30–43 с заново: проектор → диск с бегемотами → зал ржёт → босс из Парижа за своим столом: нет, нет… ладно, да → сейф под подпись."""
from osnova import *
import t05, t04, t04m
from t04m import *
from lepka import lep
import gorod7

F1 = at("ты уговариваешь") + 0.22  # папка доехала к боссу первый раз
BACK5 = (F1 + 0.10, F1 + 0.48)  # отодвинул обратно
F2 = (at("уговариваешь") + 0.72, at("босса") + 0.02)  # ты двигаешь её снова
OUI = at("босса") + 0.26  # ладонь легла на папку: да
T5 = t05.T5
GRN7 = mat2("2c5c54", "183a3c", "0a1824", "050a12", "9cd8c0", "204c4c", hard=0, line=0.5, hiw=0.4)
GRW7 = mat2("24504c", "143236", "08141e", "040810", "7cc0ac", "1c4044", line=0.4, hiw=0.25)
LEB7 = mat2("7c98c8", "4c6094", "1a2248", "0a0e22", "e0ecff", "506498", hard=0, tex=1, line=0.6, hiw=0.3)
LEBS = mat2("38507c", "20305a", "0c142e", "060a18", "a8c4f0", "2c4070", hard=0, line=0.6, hiw=0.8)
ROOM5 = {kab.MAHS: GRN7, kab.WALLK: GRW7}
SEAT5 = {kab.LEA: LEB7, kab.LEAS: LEBS, V5.LEA: LEB7, V5.LEAS: LEBS}


def namep(c):
    t05.name_(c)


if namep not in V5.EXTRA5:
    V5.EXTRA5.append(lambda tx: tx.add("parizh", 14, 3.6, namep, 60))
    namep_ = V5.EXTRA5[-1]


def plate5():
    """Латунная табличка «БОСС · ПАРИЖ» на подставке."""
    if "pl5" not in t04._D:
        tx = V5.atlas()
        g = Geo()
        g.box((0, 0, 0), (0.44, 0.030, 0.125), LEBS, ch=0.010)
        quad(g, (-0.208, -0.0165, -0.0535), (1, 0, 0), (0, 0, 1), 0.416, 0.107, V5.PLATE, tx.full("parizh"))
        for s in (-1, 1):
            g.tube([(s * 0.236, 0, -0.085), (s * 0.236, 0, 0.0)], 0.009, V5.BRS, 10)
            g.lathe([(0.018, -0.014), (0.018, 0.014), (0, 0.014)], V5.BRS, T_(s * 0.228, 0, 0) @ R_("y", 90), 16)
        g.box((0, 0, -0.088), (0.50, 0.05, 0.018), V5.BRS, ch=0.005)
        t04._D["pl5"] = g.done()
    return t04._D["pl5"]


def fold5(t):
    """Где папка: приехала, отодвинута, приехала снова."""
    y = mix(-4.35, -3.17, out(t, F1 - 0.42, F1, 2.2))
    y = mix(y, -3.36, io_(t, *BACK5))
    return np.array([-0.02 + 0.03 * io_(t, *BACK5), mix(y, -3.15, io_(t, *F2))])


def s4(t):
    """Босс из Парижа: отодвигает папку, качает головой, а потом кладёт на неё ладонь."""
    pl = p5.inplace("t5m", (-0.62, -0.68, 0.38))
    X = Heap()
    X.add(kab.boss(True), T_(*O7), ROOM5).add(t04.room(), T_(*O7), {t04.WAL7: GRW7, t04.FLR7: kab.FLOORK, t04.FLR7B: kab.MAHS}).add(kab.curtains(1.0, t), T_(*O7))
    tx = V5.atlas()
    M0 = T_(*L7(SH[0], -2.34, 0)) @ R_("z", 184)
    for d in V5.throne():
        X.add(d, M0, SEAT5)
    M = T_(*L7(SH[0], SH[1], 0)) @ R_("z", 180)
    X.add(plate5(), T_(*L7(0.035, -3.585, 0.872)) @ R_("z", -2) @ S_(0.80))
    fp = fold5(t)
    X.add(V5.folderm(tx), T_(*L7(fp[0], fp[1], 0.794 + 0.44 * (1 - out(t, F1 - 0.42, F1, 2.2)))) @ R_("z", mix(4, -2, io_(t, *BACK5))))
    y = io_(t, OUI - 0.14, OUI + 0.02)  # согласие
    m = kto("boss")
    br = 0.5 * sin(t * 1.9)
    p = seated(m, z=0.52, foot=0.35, lean=2 + 5 * io_(t, *BACK5) - 3 * io_(t, BACK5[1], F2[1]) + 5 * y + br, tw=-4 + 6 * y)
    a = io_(t, F1 + 0.02, F1 + 0.12) * (1 - io_(t, F2[1] - 0.10, OUI - 0.05))
    no = 0.30 * a * sin((t - F1) * 2 * pi * 2.1)  # «нет»: спокойно, два раза
    nod = 0.30 * sin(pi * cl((t - OUI) / 0.30)) + 0.16 * sin(pi * cl((t - OUI - 0.30) / 0.26))
    low = io_(t, F2[0], F2[1]) * (1 - io_(t, OUI, OUI + 0.30))  # глянул на папку
    p.look(own(M, L7(0.04 + no, -4.35, mix(1.28, 0.85, low) - nod)), 0.92, roll=2 - 3 * y)
    rest = np.array(L7(-0.21, -2.99, 0.858))
    on = np.array(L7(fp[0] - 0.02, fp[1] + 0.150, 0.858))
    k1 = io_(t, F1 - 0.16, F1) * (1 - io_(t, BACK5[1], BACK5[1] + 0.22))
    k2 = io_(t, OUI - 0.22, OUI)
    k = max(k1, k2)
    h = vlerp(rest, on, k) + np.array([0, 0, 0.07 * sin(pi * k) + 0.05 * sin(pi * cl((t - OUI + 0.22) / 0.22))])
    p.arm("R", own(M, h), el=(1, -0.45, -0.1), hand="flat", dir_=(-0.25, 1, -0.16), palm=(0, 0.05, -1))
    p.arm("L", own(M, L7(0.23, -3.00, 0.850)), el=(-1, -0.45, -0.1), hand="relax", dir_=(0.75, 0.75, -0.10), palm=(0, 0.05, -1))
    bl = 1.0 * (abs(t - OUI + 0.02) < 0.05)
    lep(X, tx, "boss", p, M, smile=-0.25 * a + 1.0 * io_(t, OUI, OUI + 0.25), up=0.15 * a + 0.55 * y, dn=0.45 * (1 - y), lid=max(0.10, bl, 0.35 * low))
    X.light(L7(-0.50, -3.60, 1.55), "ffd8a8", 1.9, 0.18)
    X.light(L7(1.2, -2.1, 1.7), "8f9cff", 1.6, 0.50)
    X.light(L7(-0.9, -1.9, 1.7), "ffcf8c", 1.8, 0.35)
    u = io_(t, F1, F2[1])
    z = io_(t, OUI - 0.10, T5)
    E = vlerp(L7(0.13, -4.12, 1.46), L7(0.05, -4.10, 1.44), u)
    A = vlerp(L7(0.03, -2.80, 0.93), L7(0.0, -2.80, 0.94), u)
    E, A = vlerp(E, L7(0.02, -4.03, 1.41), z), vlerp(A, L7(0.0, -2.80, 0.955), z)
    v = (np.asarray(E), np.asarray(A), 38, mix(-1.5, 0.5, u))
    sh = shake(t, [(OUI, 0.004, 5.0)])
    v = (v[0] + sh, v[1] + sh * 0.6, v[2], v[3])
    return [gorod7.okno(v, gorod7.parizh(), 6.0, turn=TUR5, zoom=1.0), Near((pl, X, v, (L7(0, -2.9, 1.0), 1.7)), line=0.010, key=94)]


TUR5 = -2.0
T0, DUR = t05.T0, t05.DUR
SHOTS = [(t05.s1, t05.T0, None), (t05.s2, t05.T2, None), (t05.s3, t05.T3, ("рывок", 0, 26, 0.10)), (s4, t05.T4, ("рывок", -34, 0, 0.11)), (t05.s5, t05.T5, ("рывок", 34, 0, 0.11))]
TITLES = []
top = t05.top

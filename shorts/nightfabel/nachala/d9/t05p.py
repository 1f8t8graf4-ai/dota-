"""38,2–41 с: босс из Парижа плоским рисунком. Отодвигает папку, качает головой, потом кладёт на неё ладонь: да. Сцена — ../d7/t05m.py."""
import t05m as q
from t05m import *
from lyudi9 import *

T4 = t05.T4


def boss5(t, v, M, fp):
    y = io_(t, OUI - 0.14, OUI + 0.02)  # согласие
    p = seated(kto("boss"), z=0.52, foot=0.35, lean=2 + 5 * io_(t, *BACK5) - 3 * io_(t, BACK5[1], F2[1]) + 5 * y + 0.5 * sin(t * 1.9), tw=-4 + 6 * y)
    a = io_(t, F1 + 0.02, F1 + 0.12) * (1 - io_(t, F2[1] - 0.10, OUI - 0.05))
    no = a * sin((t - F1) * 2 * pi * 2.1)  # «нет»: спокойно, два раза
    low = io_(t, F2[0], F2[1]) * (1 - io_(t, OUI, OUI + 0.30))  # глянул на папку
    p.look(own(M, L7(0.04, -4.35, 1.28)), 0.92, roll=0)
    k = max(io_(t, F1 - 0.16, F1) * (1 - io_(t, BACK5[1], BACK5[1] + 0.22)), io_(t, OUI - 0.22, OUI))
    h = vlerp(np.array(L7(-0.21, -2.99, 0.858)), np.array(L7(fp[0] - 0.02, fp[1] + 0.150, 0.858)), k) + np.array([0, 0, 0.07 * sin(pi * k) + 0.05 * sin(pi * cl((t - OUI + 0.22) / 0.22))])
    p.arm("R", own(M, h), el=(1, -0.45, -0.1), hand="flat", dir_=(-0.25, 1, -0.16), palm=(0, 0.05, -1))
    p.arm("L", own(M, L7(0.23, -3.00, 0.850)), el=(-1, -0.45, -0.1), hand="relax", dir_=(0.75, 0.75, -0.10), palm=(0, 0.05, -1))
    P = dict(dx=1.5 * no, look=0.35 * no, lookY=0.30 * low, tilt=0.02 - 0.03 * y, nod=1.0 * low + 1.1 * gorb(t, OUI, OUI + 0.30) + 0.6 * gorb(t, OUI + 0.30, OUI + 0.56), open=0.40 * morg(t, F1 - 0.25, OUI - 0.02) + 0.06 * y,
             furrow=a * 0.8, mouth="smile" if t > OUI + 0.04 else "sad" if a > 0.4 else "line", by=-0.35 * y)
    return Chel(v, "parizh", podborodok(p, M), P, [
        ruka(p, M, "R", -1, [("press", 1.0)], (-0.25, 1, -0.16), (0, 0.05, -1), pole=(-1, 0.25, -0.55)),
        ruka(p, M, "L", 1, [("relax", 0.6), ("press", 0.4)], (0.75, 0.75, -0.10), (0, 0.05, -1), pole=(1, 0.25, -0.55)),
    ], svet=okna(), L=LL, rim=KANT)


def kam5(t):
    u, z = io_(t, F1, F2[1]), io_(t, OUI - 0.10, T5)
    E, A = vlerp(L7(0.13, -4.12, 1.46), L7(0.05, -4.10, 1.44), u), vlerp(L7(0.03, -2.80, 0.93), L7(0.0, -2.80, 0.94), u)
    E, A = vlerp(E, L7(0.02, -4.03, 1.41), z), vlerp(A, L7(0.0, -2.80, 0.955), z)
    sh = shake(t, [(OUI, 0.004, 5.0)])
    return np.asarray(E) + sh, np.asarray(A) + sh * 0.6, 38, mix(-1.5, 0.5, u)


def s4(t):
    pl = p5.inplace("t5m", (-0.62, -0.68, 0.38))
    X = Kucha()
    X.add(kab.boss(True), T_(*O7), ROOM5).add(t04.room(), T_(*O7), {t04.WAL7: GRW7, t04.FLR7: kab.FLOORK, t04.FLR7B: kab.MAHS}).add(kab.curtains(1.0, t), T_(*O7))
    tx = V5.atlas()
    M0 = T_(*L7(SH[0], -2.34, 0)) @ R_("z", 184)
    for d in V5.throne():
        X.add(d, M0, SEAT5)
    M = T_(*L7(SH[0], SH[1], 0)) @ R_("z", 180)
    X.add(plate5(), T_(*L7(0.035, -3.585, 0.872)) @ R_("z", -2) @ S_(0.80))
    fp = fold5(t)
    X.add(V5.folderm(tx), T_(*L7(fp[0], fp[1], 0.794 + 0.44 * (1 - out(t, F1 - 0.42, F1, 2.2)))) @ R_("z", mix(4, -2, io_(t, *BACK5))))
    for a in ((L7(-0.50, -3.60, 1.55), "ffd8a8", 1.9, 0.18), (L7(1.2, -2.1, 1.7), "8f9cff", 1.6, 0.50), (L7(-0.9, -1.9, 1.7), "ffcf8c", 1.8, 0.35)):
        X.light(*a)
    v, tq = kam5(t), kadr(t)
    m = odin(("p", tq), lambda: boss5(tq, kam5(tq), M, fold5(tq)))
    X.shade = m.ten()
    return [gorod7.okno(v, gorod7.parizh(), 6.0, turn=TUR5, zoom=1.0), Near((pl, X, v, (L7(0, -2.9, 1.0), 1.7)), line=0.010, key=94), m.sloy(94, v)]


SHOTS, DUR, top, TITLES = [(s4, T4, ("рывок", -34, 0, 0.11))], T5, (lambda c, t: None), []

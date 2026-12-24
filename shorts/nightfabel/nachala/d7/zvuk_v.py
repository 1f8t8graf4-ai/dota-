"""Звук 0–78 с: python zvuk_v.py выход.wav. Первые 43 — zvuk_b, дальше клуб и кейс (t06), рюкзак, краска, нос, больница (t07)."""
import sys
import zvuk_b as ZB
from zvuk_b import *
from zvuk_minuta import gurgle, drop, burst
import t06, t07

DUR = t07.DUR


def klub(a, b, g_=0.0):
    """Клубный бит за стеной: глухая бочка и низ, без мелодии."""
    bt, i = t06.BT, 0
    while a + i * bt < b - 0.03:
        t = a + i * bt
        put(thud(74, 38, 0.26, 0.02), t, -7 + g_, 0, -20, Z.mu)
        put(env(band(np.tanh(2 * np.sin(2 * np.pi * NOTE["A2"] / 2 * tt(0.17))), 40, 260), (0, 0), (0.1, 1), (1, 0)), t + bt / 2, -13 + g_, 0, -22, Z.mu)
        put(env(wide(0.05, 3000, 7500), (0, 1), (1, 0)), t + bt / 2, -27 + g_, 0.3, -20, Z.mu)
        i += 1


def crowd(d):
    """Гул полного зала без слов."""
    x = tt(d)
    return unit(env(wide(d, 180, 1100) * (0.7 + 0.3 * np.sin(2 * np.pi * 0.7 * x)), (0, 0), (0.1, 1), (0.9, 1), (1, 0)))


def cork():
    return unit(lay((env(band(np.sin(2 * np.pi * np.cumsum(np.interp(tt(0.11) / 0.11, (0, 1), (260, 620))) / R), 150, 1600), (0, 0.2), (0.1, 1), (1, 0)), 0, 0), (burst(0.03, 700, 5200, 0.005), -2, 0), (thud(180, 70, 0.10), -4, 0)))


def fizz(d):
    """Пена: шипение с мелкими лопающимися пузырьками."""
    x = tt(d)
    q = np.random.default_rng(3)
    y = wide(d, 2600, 10000)
    k = np.convolve((q.random(len(y)) < 0.006).astype("f8"), np.exp(-np.arange(200) / 40), "same")
    return unit(env(y * (0.35 + 0.65 * np.clip(k, 0, 1)), (0, 0), (0.04, 1), (0.5, 0.7), (1, 0)))


def bill(p=1.0):
    """Пачка легла: сухой бумажный шлепок."""
    return unit(lay((thud(150 * p, 62 * p, 0.12), 0, 0), (cut_(3.05, 0.09), -3, 0), (slap(), -9, 0)))


def buzzer(d=0.34):
    """Телефон вибрирует на столе."""
    x = tt(d)
    y = np.sign(np.sin(2 * np.pi * 152 * x)) * (0.75 + 0.25 * np.sin(2 * np.pi * 24 * x))
    return unit(env(band(y, 90, 1500) + 0.12 * wide(d, 1500, 4000), (0, 0), (0.05, 1), (0.92, 1), (1, 0)))


def zip_(d=0.3):
    return unit(env(wide(d, 1400, 7000) * (0.3 + 0.7 * np.abs(np.sin(2 * np.pi * np.cumsum(np.linspace(60, 130, len(tt(d)))) / R))), (0, 0.3), (0.8, 1), (1, 0)))


def zv6():
    m = t06
    klub(m.T0, m.T4 + 0.02)
    put(crowd(m.T4 - m.T0), m.T0, -31, 0, None)
    # шампанское
    put(env(wide(m.POPT - m.T0 - 0.05, 300, 1400), (0, 0), (1, 1)), m.T0 + 0.05, -27, 0, -15)
    put(cork(), m.POPT, -4, 0, -10)
    put(sub(0.4, 110, 44), m.POPT, -8, 0, -12)
    put(fizz(m.T2 - m.POPT - 0.05), m.POPT + 0.03, -13, 0, -14)
    # кукла, вывеска
    jerk(m.T2, False, -15)
    put(env(wide(m.STOP - m.T2, 220, 1800), (0, 0.6), (0.7, 1), (1, 0.2)), m.T2, -15, 0.3, -13)
    put(lay((thud(112, 48, 0.24), 0, 0), (env(wide(0.12, 300, 1800), (0, 1), (1, 0)), -5, 0)), m.STOP, -6, 0, -12)
    put(zap(0.42, 100), m.NEON, -14, 0, -12)
    put(env(hum(m.T3 - m.NEON, (100, 200.2)), (0, 0), (0.1, 1), (1, 1)), m.NEON, -27, 0, None)
    # качает
    for i in range(3):
        put(whoosh(0.5, 160, 520, 0.5), m.T3 + 0.05 + 0.52 * i, -18, (-0.5, 0.5, -0.4)[i])
    put(lay((modes([1250, 2130], [0.05, 0.03], [1, 0.5], 0.2), 0, 0), (bubble(320, 0.09, 1.6), -5, 0.03)), m.T3 + 0.30, -14, 0.4, -13)
    put(fizz(1.2), m.T3 + 0.33, -21, 0.4, -15)
    put(gurgle(0.6), m.SLIP + 0.02, -10, 0, -13)
    put(lay((clack(1.2), 0, 0), (clack(1.4), -4, 0.05)), m.SLIP + 0.12, -16, 0, -14)
    put(lay((sub(0.55, 92, 36), 0, 0), (thud(130, 56, 0.2), -2, 0), (env(wide(0.16, 300, 1700), (0, 1), (1, 0)), -5, 0), (clack(0.9), -9, 0.06)), m.FALL, -3, -0.2, -11)
    put(zap(0.30, 60), m.FALL + 0.02, -17, 0, -13)
    # карта
    jerk(m.T4, True, -14)
    for i, t in enumerate(m.OFF):
        put(lay((clack(1.0), 0, 0), (thud(170, 80, 0.10), -3, 0.02)), t, -13, 0.4 * (-1) ** i, -14)
        put(lay((modes([1800, 2900], [0.03, 0.02], [1, 0.5], 0.1), 0, 0), (thud(180, 90, 0.08), -3, 0)), t + 0.28, -18, 0.4 * (-1) ** i, -14)
    put(whoosh(0.28, 500, 2600, 0.9), m.STAB - 0.27, -12, 0)
    put(lay((sub(0.7, 96, 34), 0, 0), (thud(170, 64, 0.16), -1, 0), (modes([420, 1130, 1890], [0.30, 0.18, 0.10], [1, 0.4, 0.2], 0.3), -13, 0.002)), m.STAB, -2, 0, -10)
    put(zap(0.40, 100), m.NEWS, -13, 0.2, -12)
    put(env(hum(m.T5 - m.NEWS, (110, 165.3, 220)), (0, 0), (0.5, 1), (1, 0.8)), m.NEWS, -21, 0, -15)
    put(lay((clack(0.6), 0, 0), (zap(0.3, 50), -6, 0)), m.MOS, -11, 0, -12)
    # кейс
    put(whoosh(0.24, 300, 1400, 0.9), m.SLAMC - 0.24, -13, 0)
    put(lay((sub(0.6, 88, 36), 0, 0), (clack(0.5), -3, 0), (modes([310, 520, 910], [0.14, 0.09, 0.05], [1, 0.6, 0.3], 0.4), -8, 0.003)), m.SLAMC, -3, 0, -11)
    put(lay((clack(1.1), 0, 0), (clack(1.2), -1, 0.05)), m.LID[0] - 0.03, -10, 0, -13)
    put(whoosh(m.LID[1] - m.LID[0], 240, 900, 0.7), m.LID[0], -17, 0)
    put(thud(120, 56, 0.16), m.LID[1] - 0.05, -12, 0, -13)
    put(zap(0.28, 100), m.NUM[0], -18, 0, -13)
    for k, (a, b) in enumerate((m.HALF1, m.HALF2)):
        for i in range(m.NB):
            t = a + (b - a - 0.22) * i / (m.NB - 1) + 0.22
            put(bill(1.08 - 0.012 * i), t, -11.5 - 2.5 * (i % 3 != 0), (-0.35, 0.35)[k], -14)
        put(lay((clack(0.8), 0, 0), (thud(110, 52, 0.18), 0, 0)), b, -8, (-0.3, 0.3)[k], -12)
    put(lay((slap(), 0, 0), (thud(150, 60, 0.18), 0, 0), (clack(1.2), -8, 0.02)), m.BDG, -5, 0.2, -12)
    # печать
    put(whoosh(0.26, 300, 1500, 0.92), m.FIRE - 0.25, -12, 0)
    put(lay((sub(0.7, 94, 34), 0, 0), (stamp(), -1, 0)), m.FIRE, -2, 0, -10)


def zv7():
    m = t07
    jerk(m.T0, False, -14)
    for i, t in enumerate(m.ON):
        put(lay((clack(0.5), 0, 0), (thud(96, 44, 0.24), 0, 0)), t, -8, (-0.2, 0, 0.2)[i], -9)
    a, b = m.SGN
    put(pencil(b - a, lambda t: 0.35 + 0.65 * np.abs(np.sin(2 * np.pi * 4.2 * t)) ** 1.3), a, -9, -0.1)
    for i in range(1, 3):
        put(whoosh(0.44, 200, 700, 0.5), m.ON[i] - 0.24, -17, 0)
    for i in range(9):
        put(bill(1.0), m.CASHT + 0.035 * i, -9 - (i % 2) * 2, 0.2, -12)
    put(env(wide(0.5, 200, 900), (0, 0), (0.2, 1), (1, 0)), m.NIL, -24, 0.1, -10)
    # рюкзак
    put(whoosh(0.28, 260, 1300, 0.9), m.BAG - 0.27, -13, 0)
    put(lay((sub(0.55, 92, 38), 0, 0), (env(wide(0.20, 180, 1400), (0, 1), (0.4, 0.3), (1, 0)), -3, 0), (clack(1.1), -10, 0.03)), m.BAG, -3, 0, -11)
    put(lay((modes([620, 980, 1700], [0.05, 0.03, 0.02], [1, 0.5, 0.3], 0.15), 0, 0), (thud(160, 80, 0.10), -2, 0)), m.N19, -13, 0, -13)
    put(zip_(m.FLAP[1] - m.FLAP[0] - 0.05), m.FLAP[0], -14, 0, -14)
    put(whoosh(0.36, 420, 1900, 0.6), m.DISK[0] - 0.02, -14, 0)
    put(whoosh(0.40, 700, 300, 0.7), m.SHOW[0], -15, 0)
    put(grunt(0.46, 60), m.SHOW[1] - 0.12, -11, 0, -11)
    # шубы и краска
    jerk(m.T3, False, -14)
    put(creak(0.4, 140), m.TIP - 0.55, -19, 0.5, -13)
    put(lay((splashs(1.2), 0, 0), (whoosh(0.4, 240, 1500, 0.4), -3, 0)), m.TIP + 0.02, -7, 0.4, -12)
    put(lay((sub(0.7, 90, 34), 0, 0), (splashs(1.3), 0, 0.02), (env(wide(0.5, 200, 2600), (0, 1), (0.3, 0.4), (1, 0)), -3, 0)), m.HIT, -2, 0, -11)
    put(splashs(1.0), m.HIT + 0.14, -8, -0.4, -12)
    q_ = np.random.default_rng(8)
    for i in range(16):
        put(drop(q_.uniform(260, 620)), m.HIT + 0.35 + 0.55 * q_.random(), -20 - 4 * q_.random(), q_.uniform(-0.5, 0.5), -13)
    # визитка
    put(lay((slap(), 0, 0), (cut_(3.05, 0.10), -4, 0)), m.SLAP, -8, 0.1, -13)
    a, b = m.WIP
    put(lay((env(wide(b - a, 240, 1500), (0, 0), (0.3, 1), (1, 0.3)), 0, 0), (motor(b - a, 80, 96), -9, 0)), a, -11, -0.2, -13)
    put(lay((thud(130, 60, 0.16), 0, 0), (clack(0.9), -5, 0)), b - 0.04, -7, 0, -12)
    # звонок, нос
    jerk(m.T5, True, -14)
    t = m.T5
    while t < m.ANS - 0.05:
        put(buzzer(min(0.34, m.ANS - t)), t, -9, 0, -14)
        t += 0.62
    put(clack(1.2), m.ANS, -11, 0, -13)
    put(lay((bubble(150, 0.20, 1.7), 0, 0), (whoosh(0.30, 300, 900, 0.6), -5, 0)), m.POP5, -9, 0, -12)
    put(creak(0.42, 190), m.POP5 + 0.36, -18, 0, -14)
    put(whoosh(0.36, 300, 2000, 0.95), m.NOSE - 0.36, -11, 0)
    put(lay((slap(), 0, 0), (thud(170, 72, 0.14), 0, 0)), m.NOSE, -5, 0, -13)
    # больница
    for i in range(6):
        put(lay((thud(120, 60, 0.09), 0, 0), (env(wide(0.06, 400, 2200), (0, 1), (1, 0)), -8, 0)), m.T6 + 0.06 + 0.29 * i, -13, 0.25 * (-1) ** i, -13)
    put(lay((clack(0.7), 0, 0), (env(wide(0.6, 90, 520), (0, 0), (0.3, 1), (1, 0.1)), -4, 0.02)), m.OPEN6, -9, 0, -10)
    put(thud(100, 48, 0.26), m.OPEN6 + 0.52, -10, 0, -10)
    put(env(hum(m.DUR - m.OPEN6, (110, 164.8, 220)), (0, 0), (0.4, 1), (1, 0.8)), m.OPEN6, -23, 0, -14)


def niz2():
    m, k = t06, t07
    bass(G(m.T5), m.HALF1[0], 0.5, -14)
    bass(G(m.HALF1[0]) + 0.25, m.T6, 0.25, -17)
    bass(G(m.T6), k.T0, 0.5, -14)
    bass(G(k.T0), k.T2, 0.5, -14)
    bass(G(k.T2) + 0.5, k.T3, 0.5, -14, ("C3", "C3", "A2", "E2"))
    bass(G(k.T3) + 0.25, k.T4, 0.25, -17)
    bass(G(k.T4) + 0.25, k.T5, 0.5, -14)
    bass(G(k.T5), k.T6, 0.5, -15)
    bass(G(k.T6), k.DUR, 0.5, -15, ("C3", "C3", "E2", "E2"))


def vse():
    ZB.vse(), zv6(), zv7(), niz2()


if __name__ == "__main__":
    x = V4.mix(vse, DUR)
    B.write(sys.argv[1], x)
    print("длина %.2f" % DUR, "громкость %.1f LUFS, пик %.1f dBTP" % B.loud(x))

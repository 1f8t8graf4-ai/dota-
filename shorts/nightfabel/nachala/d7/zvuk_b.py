"""Звук первых 43 секунд целиком: python zvuk_b.py выход.wav. Первые 18 — zvuk7, дальше торт, машинка, коробка, посёлок (t04) и проектор, бегемоты, Париж, сейф (t05)."""
import sys
import zvuk7 as Z7
from zvuk7 import *
from zvuk_minuta import laugh, putst, glitch, zap, bubble, splashs, grunt
import t04, t05

DUR = t05.DUR
wide = lambda *a: band(noise(a[0]), *a[1:])


def bass(a, b, s, g_, N_=("A2", "A2", "C3", "E2")):
    i, t = 0, a
    while t < b - 0.02:
        put(pluck(NOTE[N_[i % len(N_)]], 0.5, 4.5, 10, 0.8), t, g_, 0, -20, Z.mu)
        put(thud(88, 42, 0.20, 0.02), t, g_ - 1, 0, None, Z.mu)
        i, t = i + 1, t + s


def match(d=0.34):
    """Свеча вспыхнула: чирк и выдох огня."""
    return unit(lay((env(wide(0.07, 2600, 9500), (0, 0), (0.1, 1), (1, 0)), -4, 0), (env(wide(d, 160, 900), (0, 0), (0.2, 1), (1, 0)), 0, 0.03)))


def counting(d):
    """Счётная машинка: купюры трещат под роликом."""
    x = tt(d)
    k = np.abs(np.sin(2 * np.pi * 13.5 * x)) ** 6
    return unit(env(wide(d, 900, 6500) * (0.12 + k) + 0.25 * band(np.sin(2 * np.pi * 118 * x) + 0.5 * np.sin(2 * np.pi * 237 * x), 80, 700), (0, 0), (0.06, 1), (0.95, 1), (1, 0)))


def rolls(d):
    """Ролики кресла по доскам."""
    x = tt(d)
    return unit(env(wide(d, 90, 620) * (0.6 + 0.4 * np.abs(np.sin(2 * np.pi * 8.5 * x)) ** 4) + 0.15 * wide(d, 1200, 3600), (0, 0), (0.15, 1), (0.8, 0.7), (1, 0)))


def creak(d=0.5, f=92):
    """Кожа и пружина скрипят низко."""
    x = tt(d)
    p = np.cumsum(f * (1 + 0.35 * np.sin(np.pi * x / d))) / R
    y = (2 * (p % 1) - 1) * (0.5 + 0.5 * np.sin(2 * np.pi * 31 * x))
    return unit(env(band(y, 240, 1900), (0, 0), (0.2, 1), (0.7, 0.6), (1, 0)))


def buzz(d=0.12):
    """Отказ: сухой низкий гудок табло."""
    x = tt(d)
    return unit(env(band(np.sign(np.sin(2 * np.pi * 98 * x)) + np.sign(np.sin(2 * np.pi * 147 * x)), 80, 1500), (0, 0), (0.06, 1), (0.9, 1), (1, 0)))


def wheel_(d):
    """Штурвал сейфа: тяжёлая сталь по кругу."""
    return unit(lay((ratchet(d, 11), -4, 0), (env(wide(d, 120, 900), (0, 0), (0.3, 1), (1, 0.4)), -3, 0)))


def zv4():
    m = t04
    L_ = m.LAND
    put(env(city(DUR - m.T0), (0, 0), (0.02, 1), (0.98, 1), (1, 0)), m.T0, -38, 0, None)
    put(whoosh(0.32, 300, 1700, 0.92), L_ - 0.31, -13, 0)
    put(lay((sub(0.6, 92, 36), 0, 0), (env(wide(0.26, 180, 1500), (0, 1), (0.2, 0.5), (1, 0)), -4, 0), (slap(), -8, 0)), L_, -3, 0, -11)
    put(env(wide(0.22, 3000, 9500), (0, 1), (1, 0)), L_, -25, 0.2, -14)  # паутина
    put(lay((env(wide(0.18, 160, 1300), (0, 1), (0.3, 0.4), (1, 0)), 0, 0), (thud(130, 60, 0.12), -3, 0)), m.SPLAT, -9, -0.2, -13)
    for i, t in enumerate(m.LIT):
        put(match(), t, -9, (-0.2, 0.2)[i], -13)
    # машинка
    jerk(m.T2, False, -14)
    a, b = m.CNT
    put(counting(b - a), a, -8, 0, -15)
    put(lay((clack(0.7), 0, 0), (sub(0.5, 100, 42), 0, 0), (modes([420, 690, 1240], [0.12, 0.08, 0.04], [1, 0.6, 0.3], 0.4), -9, 0.004)), b, -5, 0, -11)
    for i in range(14):  # купюры веером
        put(flap(0.20 + 0.012 * i), b + 0.03 + 0.035 * i, -15 - 0.6 * i, 0.5 * (-1) ** i, -13)
    # кресло разворачивается, коробка, папка вылетает
    jerk(m.T3, True, -14)
    a, b = m.TURN
    put(creak(b - a, 88), a, -15, 0, -13), put(rolls(b - a), a, -14, 0, -13)
    put(lay((thud(118, 50, 0.24), 0, 0), (creak(0.24, 120), -10, 0.04)), b - 0.04, -8, 0, -12)
    put(lay((cut_(3.05, 0.20), 0, 0), (whoosh(0.30, 500, 2100, 0.8), -2, 0.02)), m.POP - 0.05, -9, 0, -13)
    put(lay((slap(), 0, 0), (sub(0.55, 98, 38), 1, 0)), m.SLM, -4, 0, -11)
    a, b = m.OPEN
    put(whoosh(b - a, 260, 1300, 0.75), a, -13, 0)
    put(lay((slap(), -2, 0), (thud(140, 56, 0.22), 0, 0)), b, -9, 0, -12)
    for i, t in enumerate(m.RISE):
        put(lay((clack(0.85 - 0.04 * i), 0, 0), (thud(150 - 8 * i, 56, 0.20), 0, 0)), t + 0.10, -9.5, (-0.35, 0.35)[i % 2], -12)
    put(whoosh(0.26, 300, 1500, 0.9), m.GATE - 0.25, -16, 0)
    put(lay((sub(0.55, 90, 36), 0, 0), (modes([210, 338, 560, 905], [0.22, 0.16, 0.09, 0.05], [1, 0.7, 0.4, 0.2], 0.6), -6, 0.003), (clack(0.6), -6, 0)), m.GATE, -4, 0, -10)
    # кресло подъезжает
    jerk(m.T5, False, -14)
    put(rolls(m.ARR - m.T5 + 0.1), m.T5 - 0.05, -9, 0.2, -13)
    put(lay((thud(104, 44, 0.28), 0, 0), (creak(0.34, 96), -9, 0.05)), m.ARR, -6, 0, -12)
    put(lay((modes([520, 840, 1510], [0.06, 0.04, 0.02], [1, 0.6, 0.3], 0.2), -3, 0), (clack(0.8), 0, 0), (thud(170, 70, 0.14), -2, 0)), m.FLP + 0.12, -8, 0, -12)


def zv5():
    m = t05
    put(whoosh(0.30, 700, 2300, 0.7), m.PUT - 0.30, -20, -0.2)
    put(lay((modes([900, 1480, 2350], [0.03, 0.02, 0.012], [1, 0.6, 0.3], 0.12), -3, 0), (clack(0.95), 0, 0), (thud(190, 90, 0.10), -2, 0)), m.PUT, -9, 0, -13)
    a, b = m.IN_
    put(env(motor(b - a, 96, 120), (0, 0), (0.1, 1), (0.9, 1), (1, 0)), a, -15, 0, -15)
    put(lay((clack(0.7), 0, 0), (thud(128, 54, 0.20), 0, 0)), b, -7, 0, -12)
    for d, g in ((0.0, -14), (0.12, -13), (0.24, -10)):
        put(clack(1.1), m.LAMP + d, g, 0, -13)
    put(env(hum(m.T2 - m.LAMP, (100, 200.3, 301)), (0, 0), (0.4, 0.8), (1, 1)), m.LAMP, -22, 0, None)
    put(whoosh(0.42, 260, 2600, 0.95), m.T2 - 0.42, -11, 0)
    # диск крутится, наклейка рвётся
    d = m.T3 - m.T2
    x = tt(d)
    f = np.interp(x / d, (0, 0.66, 1), (30, 4, 1))
    y = wide(d, 500, 3400) * (0.35 + 0.65 * np.abs(np.sin(np.pi * np.cumsum(f) / R)) ** 2)
    put(env(unit(y), (0, 1), (0.6, 0.5), (0.75, 0.1), (1, 0)), m.T2, -17, 0, -15)
    a, b = m.PEEL
    put(env(wide(b - a, 1300, 7500) * (0.4 + 0.6 * np.abs(np.sin(2 * np.pi * 46 * tt(b - a)))), (0, 0.4), (0.7, 1), (1, 0)), a, -14, 0, -13)
    put(lay((cut_(3.05, 0.24), 0, 0), (whoosh(0.30, 500, 2400, 0.7), -2, 0.02)), b - 0.08, -10, 0.2, -13)
    # зал: гул, помехи, вода, третий, смех
    jerk(m.T3, True, -15)
    put(env(hum(m.T4 - m.T3, (60, 120.4)), (0, 0), (0.08, 1), (0.95, 1), (1, 0)), m.T3, -27, 0, None)
    put(glitch(0.28), m.GL - 0.01, -17, 0, -14)
    for i, t in enumerate(m.UP):
        put(splashs(0.8), t, -14, (-0.35, 0.35)[i], -12)
        put(grunt(0.40, 62 - 5 * i), t + 0.16, -16, (-0.35, 0.35)[i], -11)
    putst(laugh(m.LAF - m.UP[1] - 0.4, 12), m.UP[1] + 0.4, -30)
    put(splashs(0.7), m.DUCK + 0.06, -13, 0, -12)
    q_ = np.random.default_rng(4)
    for i in range(46):
        put(bubble(q_.uniform(90, 330), q_.uniform(0.05, 0.12), q_.uniform(1.2, 1.9)), m.DUCK + 0.14 + 0.55 * q_.random(), -19 - 5 * q_.random(), q_.uniform(-0.4, 0.4), -14)
    put(lay((splashs(0.9), 0, 0), (thud(120, 50, 0.24), -2, 0)), m.BABY, -10, 0, -11)
    put(grunt(0.24, 118), m.BABY + 0.20, -17, 0, -12)
    putst(laugh(m.T4 - m.BABY + 0.35, 60), m.BABY + 0.22, -17)
    # Париж: папка бьёт в табло, NON, NON… OUI
    jerk(m.T4, False, -14)
    for i, t in enumerate(m.PUSH):
        put(env(cut_(3.02, 0.20), (0, 0), (0.6, 1), (1, 0.6)), t - 0.19, -14, 0, -14)
        put(lay((thud(136 - 10 * i, 52, 0.22), 0, 0), (slap(), -7, 0), (modes([330, 540], [0.10, 0.06], [1, 0.5], 0.3), -9, 0.003)), t, -6 + i, 0, -11)
        put(buzz(), t + 0.17, -17, 0, -14)
    n = 13
    put(lay((clack(0.6), 0, 0), (sub(0.5, 86, 40), 0, 0)), m.OUI, -6, 0, -11)
    for i in range(n):  # реле щёлкают вверх по башне
        put(modes([700 + 60 * i, 1500 + 90 * i], [0.016, 0.008], [1, 0.4], 0.06), m.OUI + 0.42 * i / n, -15, 0.2 * (-1) ** i, -13)
    put(env(hum(m.T5 - m.OUI, (110, 165, 220.4, 330)), (0, 0), (0.55, 1), (0.9, 0.9), (1, 0)), m.OUI, -20, 0, -14)
    # сейф
    jerk(m.T5, True, -14)
    a, b = m.DOOR
    put(wheel_(a - m.T5 + 0.12), m.T5 - 0.04, -8, 0, -12)
    put(lay((clack(0.5), 0, 0), (sub(0.4, 110, 46), 0, 0), (modes([240, 395, 640], [0.18, 0.12, 0.07], [1, 0.6, 0.3], 0.5), -7, 0.003)), a, -5, 0, -10)
    put(env(wide(b - a, 70, 420) + 0.25 * creak(b - a, 70)[: len(tt(b - a))], (0, 0), (0.4, 1), (1, 0.2)), a, -13, -0.2, -11)
    put(sub(0.6, 78, 32), b - 0.04, -6, -0.3, -10)
    a, b = m.OUT5
    put(env(cut_(3.00, max(0.2, b - a)), (0, 0.3), (0.5, 1), (1, 0)), a, -9, 0, -13)
    a, b = m.SIGN
    put(pencil(b - a, lambda t: 0.35 + 0.65 * np.abs(np.sin(2 * np.pi * 3.6 * t + 0.4)) ** 1.3), a, -7, 0.15)
    put(whoosh(0.22, 420, 1500, 0.6), b, -20, 0.2)


def niz():
    """Низкий ход под словами."""
    m, k = t04, t05
    bass(G(m.LAND) + 0.5, m.T2, 0.5, -14)
    bass(G(m.T2) + 0.25, m.T3, 0.25, -17)
    bass(G(m.T3) + 0.25, m.T5, 0.5, -14)
    bass(G(m.T5), m.DUR, 0.5, -14, ("A2", "A2", "E2", "E2"))
    bass(G(k.T0) + 0.25, k.T3, 0.5, -14)
    bass(G(k.T4) + 0.25, k.T5, 0.5, -14, ("C3", "C3", "D3", "E3") if "E3" in NOTE and "D3" in NOTE else ("C3", "C3", "C3", "E2"))
    put(env(hum(k.DUR - k.T5, (55, 82.6, 110.3)), (0, 0), (0.3, 1), (1, 0.9)), k.T5, -20, 0, None, Z.mu)


def vse():
    Z7.vse(), zv4(), zv5(), niz()


if __name__ == "__main__":
    x = V4.mix(vse, DUR)
    B.write(sys.argv[1], x)
    print("длина %.2f" % DUR, "громкость %.1f LUFS, пик %.1f dBTP" % B.loud(x))

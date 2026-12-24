"""Звук куска: python zvuk7.py выход.wav. Без голоса и без музыкальных «дзынь»: тяжёлые вещи, земля, мотор, выстрел, печати.

Времена берутся из сцен t01…t03. Всё синтез, кроме шелеста бумаги (BigSoundBank 0164, 0785, CC0); нужна папка SND.
"""
import os, sys

H_ = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [H_, os.path.join(H_, "../d5"), os.path.join(H_, "../d6/podpis"), os.path.join(H_, "../d6"), os.path.join(H_, "../d4"), os.path.join(H_, "..")]
import numpy as np
from osnova import at, to
import t01, t02, t03, kusok
import snd as Z
from snd import *
import zvuk as V4
from zvuk_zavtra2 import drop

DUR = kusok.DUR
G = lambda x: 0.25 * round(x / 0.25)


def sub(d=0.7, f0=70, f1=30):
    return lay((thud(f0, f1, d, 0.10), 0, 0), (thud(f0 * 1.6, f1 * 1.4, d * 0.4, 0.03), -5, 0))


def wet(d=0.40):
    """Мокрый широкий язык по доскам."""
    x = tt(d)
    y = band(noise(d), 420, 2600) * (0.55 + 0.45 * np.abs(np.sin(2 * np.pi * 23 * x + 3 * np.sin(2 * np.pi * 5 * x)))) + 0.5 * band(noise(d), 140, 520)
    return unit(env(y, (0, 0), (0.18, 0.9), (0.75, 1), (1, 0)))


def snort(d=0.5):
    y = band(noise(d), 120, 900) + 0.4 * band(noise(d), 900, 2600)
    return unit(env(y * (0.7 + 0.3 * np.sin(2 * np.pi * 31 * tt(d))), (0, 0), (0.12, 1), (0.4, 0.5), (1, 0)))


def diesel(d, r0, r1):
    """Дизель трактора: такты чаще, когда дали газ."""
    x = tt(d)
    f = np.interp(x / d, (0, 0.22, 0.34, 1), (r0, r0, r1, r1 * 1.06))
    p = np.cumsum(f) / R
    y = 0.8 * np.maximum(0, np.sin(2 * np.pi * p)) ** 5 + 0.5 * np.sin(2 * np.pi * 2 * p) + 0.3 * np.sin(2 * np.pi * 3 * p + 1)
    y = band(y, 34, 900) + 0.35 * band(noise(d), 180, 1500) * np.maximum(0, np.sin(2 * np.pi * p)) ** 3
    return unit(y)


def vse():
    mu = Z.mu
    # подпись: перо по бумаге, рука не видна
    H = t01.HIT
    put(env(city(DUR), (0, 0), (0.02, 1), (0.98, 1), (1, 0)), 0, -38, 0, None)
    put(pencil(t01.END, lambda t: 0.35 + 0.65 * np.abs(np.sin(2 * np.pi * 2.6 * t + 0.4)) ** 1.3), 0.0, -8, 0.15)
    put(whoosh(0.30, 320, 1900, 0.92), H - 0.29, -13, 0)
    put(lay((stamp(0.62), 0, 0), (sub(0.7, 88, 32), 1, 0), (cut_(3.05, 0.16), -10, 0.02)), H, -0.5, 0, -10)
    put(lay((drop(430), 0, 0), (slap(), -6, 0.01)), H + 0.05, -20, 0.3, -14)
    put(whoosh(0.32, 700, 1500, 0.35), H + 0.10, -24, 0)
    for i, (t, g) in enumerate(((0.03, -13), (0.13, -17), (0.30, -21))):  # ручку отбросило
        put(lay((modes([1650, 2900, 4300], [0.03, 0.02, 0.012], d=0.08), 0, 0), (thud(260, 120, 0.05), -6, 0)), H + t, g, 0.35 + 0.15 * i, -13)
    # лист заворачивается, под ним план; рамки щёлкают
    a, b = t01.CURL
    put(env(cut_(3.05, 0.45), (0, 0.3), (0.4, 1), (1, 0.5)), a + 0.05, -5, 0.2, -14)
    put(env(cut_(3.02, 0.40), (0, 0.4), (0.4, 1), (1, 0)), a + 0.42, -6, -0.1, -14)
    put(whoosh(b - a, 240, 1500, 0.72, 1.2), a, -9, 0)
    for i in range(3):
        t = at("три участка") - 0.05 + 0.13 * i
        put(lay((clack(0.75 - 0.05 * i), 0, 0), (thud(140 - 14 * i, 52, 0.20), 0, 0)), t, -9, (-0.35, 0, 0.35)[i], -12)
    put(whoosh(0.46, 280, 2300, 0.8, 1.1), t01.DIVE[0], -14, -0.2)
    # поле
    F, G0 = t02.F0, t02.G0
    put(env(diesel(G0 - F + 0.1, 15, 34), (0, 0.5), (0.1, 0.7), (0.3, 1), (0.92, 1), (1, 0)), F, -11, -0.3, -16)
    put(env(band(noise(G0 - F), 500, 5000), (0, 0), (0.1, 1), (0.9, 1), (1, 0)), F, -36, 0, None)
    put(whoosh(0.24, 420, 1700, 0.85), t02.HIT - 0.24, -17, 0.3)
    put(lay((soil(0.85), -2, 0), (sub(0.45, 96, 40), 0, 0), (clack(0.7), -8, 0)), t02.HIT, -6, 0.3, -12)
    q = np.random.default_rng(6)
    for i in range(17):  # комья бьют в стены
        t = t02.HIT + 0.20 + 0.036 * i + q.uniform(0, 0.02)
        if t < G0 - 0.06:
            put(lay((slap(), -3, 0), (thud(q.uniform(110, 190), 60, 0.10), -2, 0), (soil(q.uniform(0.9, 1.2)), -6, 0)), t, -17 - 5 * q.random(), 0.45, -14)
    # ферма
    A0 = t02.A0
    jerk(G0, False, -14)
    put(env(band(noise(A0 - G0), 2600, 7000) * (0.6 + 0.4 * np.sin(2 * np.pi * 8.5 * tt(A0 - G0))), (0, 0), (0.1, 1), (0.9, 1), (1, 0)), G0, -42, 0.4, None)
    for i, (a, b) in enumerate(t02.LK):
        put(wet(b - a + 0.06), a - 0.02, -4 + i, 0, -14)
        put(lay((thud(120, 58, 0.18), 0, 0), (clack(0.55), -9, 0)), a + 0.6 * (b - a), -10 + 2 * i, 0.2, -13)
    put(snort(), t02.LK[0][1] + 0.0, -12, -0.35, -13)
    put(whoosh(0.26, 500, 1900, 0.7), A0 - 0.22, -17, 0)
    # воинская часть: прежние шумы танка на новом времени
    jerk(A0, True, -14)
    K = t02.FR
    f = lambda k: float(np.interp(k, K.b, K.a))
    m = tankset(lambda x, k, g, pan=0.0, rev=-14, *z: put(x, f(k), g, pan, rev) if k >= 88 else None)
    B_, D_ = t02.BANG, t02.DROP
    put(env(m.engine(B_ - A0 - 0.3, 9, 13), (0, 0.4), (0.3, 0.8), (0.9, 1), (1, 0.4)), A0 + 0.3, -9, 0.2, -16)
    put(env(sub(1.1, 64, 27), (0, 1), (1, 0)), B_, -4, 0, -9)
    put(env(band(noise(1.1), 60, 700), (0, 1), (0.25, 0.4), (1, 0)), B_ + 0.02, -13, 0, -9)
    put(lay((sub(0.6, 84, 34), 0, 0), (clack(0.6), -7, 0)), D_, -8, 0, -11)
    for i, t in enumerate((t02.T3, t02.T2, t02.T1)):
        put(lay((clack(0.75 + 0.08 * i), 0, 0), (thud(170 - 20 * i, 60, 0.20), 0, 0)), t, -9, 0, -10)
    O = t02.OUT
    put(env(m.engine(O - t02.T3, 9, 24), (0, 0), (0.25, 0.7), (0.8, 1), (1, 0.5)), t02.T3, -11, 0, -18)
    put(env(m.tracks(O - t02.T3, 14, 34), (0, 0), (0.3, 0.7), (1, 1)), t02.T3, -17, 0.1, -15)
    put(env(sub(0.9, 58, 28), (0, 1), (1, 0)), t02.T1 + 0.18, -5, 0, -12)
    # табло падает и считает
    S = t03.SLAM
    put(whoosh(0.34, 300, 1900, 0.92), S - 0.33, -13, 0)
    put(lay((stamp(0.55), 0, 0), (sub(0.7, 86, 33), 1, 0), (modes([310, 505, 880, 1440], [0.20, 0.14, 0.08, 0.04], [1, 0.6, 0.4, 0.2], 0.6), -6, 0.004)), S, -2.5, 0, -9)
    put(spark(26, 0.5, 2400, 5200), S + 0.02, -23, 0, -12)
    put(env(hum(t03.T5 - S, (100, 200.4, 300.9)), (0, 0), (0.05, 1), (0.95, 1), (1, 0)), S, -31, 0, None)
    for i, (t, _) in enumerate(t03.TIC[1:]):
        put(lay((clack(0.72), 0, 0), (thud(150 - 16 * i, 52, 0.22), 0, 0)), t, -7.5, 0, -11)
    # папка падает, недели щёлкают, паутина тянется
    E = t03.FALL
    put(whoosh(0.32, 380, 1700, 0.85), E - 0.31, -17, 0)
    put(lay((slap(), 0, 0), (sub(0.45, 104, 42), 0, 0), (cut_(3.08, 0.24), -7, 0.02)), E, -5, 0, -12)
    a, b = at("у тебя было"), t03.T5
    n = int((b - a) / 0.09)
    for i in range(n):  # часы идут всё быстрее
        put(modes([2300 if i % 2 else 1850, 4100], [0.010, 0.006], d=0.05), a + (b - a) * (i / n) ** 0.8, -17 + 5 * i / n, 0.15 * (-1) ** i, -16)
    put(env(band(noise(b - a), 2800, 9000) * np.linspace(0.3, 1, int(R * (b - a)))[: len(tt(b - a))], (0, 0), (0.7, 1), (1, 0)), a, -33, 0.2, -14)
    for i, (t, _) in enumerate(t03.WEEK):
        put(lay((clack(0.8), 0, 0), (thud(134 - 8 * i, 50, 0.22), 0, 0)), t, -6, 0, -11)
    # стена печатей: первая крупно, дальше волной
    jerk(t03.T5, False, -13)
    h0, P = t03.HITS0, t03.BEAT
    put(env(cut_(3.05, 0.14), (0, 0), (0.5, 1), (1, 0)), t03.T5 + 0.04, -10, 0.2, -14)
    put(whoosh(0.20, 420, 1700, 0.85), h0 - 0.18, -17, 0)
    put(lay((stamp(0.80), 0, 0), (sub(0.4, 110, 44), 0, 0)), h0, -4, 0, -11)
    q = np.random.default_rng(9)
    for i in range(-3, 4):
        for j in range(-5, 6):
            r = float(np.hypot(i, j * 1.15))
            if r == 0:
                continue
            t0 = h0 + 0.085 * r + 0.018 * ((i * 7 + j * 13) % 5)
            for k in range(5):
                t = t0 + P * k
                if h0 + 0.28 < t < DUR - 0.15:
                    put(stamp(q.uniform(0.75, 1.1)), t, -18 - 0.9 * r, float(np.clip(i / 4, -0.8, 0.8)), -12)
    for k in range(1, 4):
        put(lay((stamp(0.80), 0, 0), (thud(118, 46, 0.24), -2, 0)), h0 + P * k, -9 - 1.5 * k, 0, -11)
    put(whoosh(0.8, 240, 1300, 0.7, 1.2), h0 + 0.30, -14, 0)
    g = t03.BIG
    put(lay((stamp(0.50), 0, 0), (sub(0.8, 82, 30), 1, 0)), g, 0, 0, -8)
    # низкий тревожный ход под всем, под танком — только гул
    def bass(a, b, s, g_):
        i, t = 0, a
        while t < b - 0.02:
            put(pluck(NOTE[("A2", "A2", "C3", "E2")[i % 4]], 0.5, 4.5, 10, 0.8), t, g_, 0, -20, mu)
            put(thud(88, 42, 0.20, 0.02), t, g_ - 1, 0, None, mu)
            i, t = i + 1, t + s
    bass(0.12, H - 0.3, 0.5, -14)
    bass(G(t01.CURL[0]), A0, 0.5, -14)
    put(env(hum(t02.OUT - A0, (55, 82.6, 110.3)), (0, 0), (0.2, 1), (0.95, 1), (1, 0)), A0, -24, 0, None, mu)
    bass(G(t03.ON) + 0.5, t03.T5, 0.5, -14)
    put(env(hum(DUR - t03.T5, (55, 82.6, 110.3)), (0, 0.3), (0.6, 1), (1, 0.8)), t03.T5, -21, 0, None, mu)


if __name__ == "__main__":
    x = V4.mix(vse, DUR, None, [(0.0, DUR, 0.0)])
    B.write(sys.argv[1], x)
    print("длина %.2f" % DUR, "громкость %.1f LUFS, пик %.1f dBTP" % B.loud(x))

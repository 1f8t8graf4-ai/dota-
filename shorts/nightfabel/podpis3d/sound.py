"""Звук объёмной пробы: кадры 90..206 большого ролика, шумы по кадрам и тот же ритм.

python sound.py выход.wav [чистый_голос_15с.wav]     SND — папка с 0164.wav и 0785.wav (BigSoundBank, CC0)
"""
import importlib.util, os, sys
import numpy as np

_p = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "podpis15m", "sound.py")
_s = importlib.util.spec_from_file_location("m15", _p)
M = importlib.util.module_from_spec(_s)
_s.loader.exec_module(M)
B, R, FPS, q = M.B, M.R, M.FPS, M.q
put, lay, thud, burst, modes, whoosh, unit, soft, band, noise, tt, clack, soil, crash, pitch = B.put, B.lay, B.thud, B.burst, B.modes, B.whoosh, B.unit, B.soft, B.band, B.noise, B.tt, B.clack, B.soil, B.crash, B.pitch
A0, B0 = 90, 206


def engine(d, f0, f1, n=6):
    """Дизель: хлопки цилиндров с дробью, обороты плывут от f0 к f1."""
    t = tt(d)
    f = f0 + (f1 - f0) * (t / d) ** 1.3
    ph = np.cumsum(f) / R
    x = np.zeros_like(t)
    for i in range(n):
        p = (ph + i / n + 0.012 * np.sin(2 * np.pi * (0.7 + i) * t)) % 1
        x += np.exp(-p * 9) * (0.75 + 0.25 * ((i * 7) % 3))
    x -= np.mean(x)
    return unit(band(x, 48, 420) + 0.32 * band(noise(d), 180, 1500) * (0.4 + 0.6 * (x - x.min()) / np.ptp(x)))


def tracks(d, f0, f1):
    """Лязг траков: короткие железные щелчки, чаще с ходом."""
    out = np.zeros(int(R * (d + 0.2)))
    t = 0.0
    while t < d:
        c = modes([q.uniform(900, 1300), q.uniform(1900, 2600), q.uniform(3400, 4700)], [0.035, 0.022, 0.014], det=0.03)
        i = int(t * R)
        c = c[: len(out) - i] * q.uniform(0.5, 1)
        out[i : i + len(c)] += c
        t += 1 / (f0 + (f1 - f0) * (t / d)) * q.uniform(0.85, 1.15)
    return unit(out[: int(R * d)])


def servo(d, a, b):
    """Привод башни: гул с лёгким воем."""
    t = tt(d)
    f = a + (b - a) * np.sin(np.pi * t / d)
    s = 2 * np.pi * np.cumsum(f) / R
    return unit(soft((np.sin(s) + 0.5 * np.sin(2 * s) + 0.25 * np.sin(3.01 * s)) * (0.7 + 0.3 * np.sin(2 * np.pi * 31 * t)) + 0.25 * band(noise(d), 500, 2400), 0.04, 0.06))


def shape(x, *k):
    """Огибающая по точкам [(доля, громкость)]."""
    return x * np.interp(np.linspace(0, 1, len(x)), [a for a, _ in k], [b for _, b in k])


def effects():
    # домик опускают, танк въезжает и тормозит
    put(whoosh(0.34, 420, 1900, 0.55), 88.0, -17, -0.35)
    put(shape(engine(1.0, 13, 8), (0, 1), (0.55, 0.9), (0.8, 0.45), (1, 0.25)), 89, -11.5, 0.45, -16)
    put(shape(tracks(0.72, 26, 8), (0, 1), (0.7, 0.8), (1, 0.3)), 90, -21, 0.45, -15)
    put(lay((modes([310, 520, 1240], [0.09, 0.06, 0.03]), 0, 0), (thud(120, 52, 0.22), -2, 0)), 110.5, -13, 0.3)
    put(whoosh(0.36, 300, 1200, 0.4), 97, -25, -0.3)
    # холостой ход до выстрела
    put(shape(engine(1.05, 8, 9), (0, 0.2), (0.15, 1), (1, 1)), 112, -18, 0.15, -18)
    # облёт: воздух мимо уха, башня поворачивается следом
    put(whoosh(0.72, 260, 1500, 0.62, 1.2), 104, -15, 0.0)
    put(whoosh(0.50, 700, 2600, 0.55), 108, -23, 0.6)
    put(servo(0.76, 96, 150), 107, -19.5, 0.15, -14)
    put(lay((modes([420, 910, 1880, 3100], [0.08, 0.06, 0.04, 0.02]), 0, 0), (thud(170, 70, 0.14), -3, 0)), 130.6, -9.5, 0, -10)
    # домик отдёргивают, ствол ищет тебя
    put(whoosh(0.24, 500, 2600, 0.45), 130.5, -17, 0.55)
    put(servo(0.12, 170, 210), 135, -23, 0, -14)
    put(clack(0.8), 137, -17, 0, -12)
    put(lay((modes([680, 1450, 2700], [0.05, 0.035, 0.02]), 0, 0), (thud(210, 90, 0.10), -5, 0)), 139.4, -15, 0, -10)
    # выстрел прямо в лицо, эхо, гильза
    put(lay((thud(280, 46, 0.46, 0.042), 0, 0), (burst(0.42, 90, 1700, 0.075), -5, 0), (burst(0.05, 1600, 9000, 0.007), -7, 0)), 142, -4.0, 0, -9)
    put(shape(whoosh(0.60, 1400, 240, 0.12, 1.4), (0, 1), (1, 0)), 143, -20, 0)
    put(modes([2350, 3720, 5200], [0.16, 0.10, 0.06]), 150.5, -26, 0.5, -10)
    put(modes([2210, 3560], [0.10, 0.06]), 155, -31, 0.55, -10)
    # подбитый домик скрипит, его ставят на дорогу
    put(shape(servo(0.24, 210, 260), (0, 0.3), (0.5, 1), (1, 0)), 149, -31, -0.2)
    put(whoosh(0.22, 420, 1300, 0.6), 153, -24, -0.2)
    put(lay((soil(1.0), -2, 0), (thud(150, 55, 0.26), 0, 0), (burst(0.07, 300, 1500, 0.012), -9, 0)), 164.8, -9.5, -0.05, -14)
    put(whoosh(0.30, 500, 1700, 0.45), 162.5, -24, 0.3)
    # танк газует и едет
    put(shape(engine(1.6, 9, 22), (0, 0.2), (0.28, 0.45), (0.36, 1), (1, 1)), 158.5, -8.5, 0, -16)
    put(shape(tracks(1.45, 10, 34), (0, 0.1), (0.24, 0.25), (0.34, 0.8), (1, 1)), 163, -18.5, 0.1, -15)
    # домик в щепки
    put(crash(), 176.6, -4.5, 0, -10)
    put(lay((thud(130, 40, 0.42, 0.045), 0, 0), (burst(0.30, 200, 3200, 0.055), -4, 0)), 177, -5.5, 0, -11)
    for i in range(16):
        put(modes([q.uniform(500, 1500), q.uniform(1700, 3300)], [0.030, 0.016], det=0.05), 178.5 + q.exponential(5.5), -21 - q.uniform(0, 8), q.uniform(-0.8, 0.8), -13)
    # проезжает над головой
    put(shape(lay((thud(74, 34, 0.9, 0.2), 0, 0), (band(noise(0.9), 40, 260), -5, 0)), (0, 0), (0.45, 1), (1, 0.7)), 186, -6.0, 0, None)
    put(whoosh(0.46, 200, 900, 0.7, 1.2), 189, -14, 0)


# ритм тот же: доигрывает до выстрела, после него — только гул мотора
B.effects, B.groove, B.tension = effects, (lambda a, *r: M._groove(84, 141) if a == 17 else None), (lambda *r: None)

if __name__ == "__main__":
    out, voice = sys.argv[1], (sys.argv[2] if len(sys.argv) > 2 else None)
    v, s, m = B.master(voice)
    i, e = int(3.05 * R), int(0.02 * R)  # до этого звучит хвост слова «внимательно»
    v[:i] = 0
    v[i : i + e] *= np.linspace(0, 1, e)[:, None]
    a, b = int(A0 / FPS * R), int(B0 / FPS * R)
    x = (v + s + m)[a:b].copy()
    e = int(0.004 * R)
    x[:e] *= np.linspace(0, 1, e)[:, None]
    x[-int(0.05 * R) :] *= np.linspace(1, 0, int(0.05 * R))[:, None]
    for _ in range(3):
        i, p = B.loud(x)
        x = B.limit(x * B.db((-15.0 if voice else -18.0) - i))
    B.write(out, x)
    print("громкость %.1f LUFS, пик %.1f dBTP" % B.loud(x))
    if os.getenv("PARTS"):
        for n, y in (("v", v), ("s", s), ("m", m)):
            B.write(f"{os.environ['PARTS']}_{n}.wav", y[a:b])

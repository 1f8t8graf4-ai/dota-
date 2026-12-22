"""Звук пробы: 15 секунд, шумы по кадрам и негромкий ритм.

Всё синтезировано здесь, кроме шелеста бумаги: записи BigSoundBank 0164 и 0785 (CC0).

python sound.py выход.wav [голос.wav]     SND — папка с 0164.wav и 0785.wav
"""
import os, subprocess, sys, tempfile
import numpy as np
from scipy.signal import butter, lfilter, sosfilt, sosfiltfilt, fftconvolve, resample

R, FPS, DUR = 48000, 30, 15.0
N = int(R * DUR)
q = np.random.default_rng(7)
db = lambda x: 10 ** (x / 20)
tt = lambda d: np.arange(int(R * d)) / R


def band(x, lo=None, hi=None, o=2):
    if lo and hi:
        s = butter(o, (lo, hi), "band", fs=R, output="sos")
    elif lo:
        s = butter(o, lo, "high", fs=R, output="sos")
    else:
        s = butter(o, hi, "low", fs=R, output="sos")
    return sosfilt(s, x)


noise = lambda d: q.standard_normal(int(R * d))
unit = lambda x: x / (np.abs(x).max() + 1e-9)


def soft(x, a=0.002, b=0.01):
    x = x.copy()
    n, m = min(len(x), int(R * a)), min(len(x), int(R * b))
    x[:n] *= np.linspace(0, 1, n)
    x[-m:] *= np.linspace(1, 0, m)
    return x


# ------------------------------------------------------------- из чего собраны шумы
def modes(fs, ds, am=None, d=None, det=0.0):
    """Удар по телу: затухающие собственные частоты."""
    d = d or max(ds) * 6
    t = tt(d)
    am = am or [1 / (i + 1) for i in range(len(fs))]
    x = sum(a * np.sin(2 * np.pi * f * (1 + det * q.uniform(-1, 1)) * t + q.uniform(0, 0.6)) * np.exp(-t / k) for f, k, a in zip(fs, ds, am))
    return unit(soft(x, 0.0006, 0.01))


def thud(f0=120, f1=48, d=0.24, fall=0.030):
    t = tt(d)
    f = f1 + (f0 - f1) * np.exp(-t / fall)
    return unit(soft(np.sin(2 * np.pi * np.cumsum(f) / R) * np.exp(-t / (d / 4.2)), 0.0010))


def burst(d, lo, hi, k):
    return unit(band(noise(d), lo, hi) * np.exp(-tt(d) / k))


def whoosh(d, f0, f1, peak=0.6, width=0.9):
    """Взмах: шум, полоса которого едет от f0 к f1."""
    n = noise(d)
    t = np.linspace(0, 1, len(n))
    c = np.linspace(np.log(f0), np.log(f1), 7)
    out = np.zeros_like(n)
    for i, lc in enumerate(c):
        f = float(np.exp(lc))
        w = np.clip(1 - np.abs(t * 6 - i), 0, 1)
        out += band(n, f / (1 + width * 0.5), min(f * (1 + width * 0.5), 20000)) * w / np.sqrt(f)
    e = np.where(t < peak, (t / peak) ** 2.2, np.clip((1 - t) / (1 - peak), 0, 1) ** 1.6)
    return unit(out * e)


def lay(*parts):
    """[(звук, дБ, сдвиг с), ...] — сложить в один."""
    L = max(int(s * R) + len(x) for x, g, s in parts)
    o = np.zeros(L)
    for x, g, s in parts:
        i = int(s * R)
        o[i : i + len(x)] += x * db(g)
    return o


def stamp(p=1.0):
    return lay((thud(150 * p, 52 * p, 0.26), 0, 0), (modes([320 * p, 560 * p, 905 * p, 1480 * p, 2150 * p], [0.040, 0.030, 0.022, 0.015, 0.010], det=0.02), -5, 0), (burst(0.05, 700, 5200, 0.009), -9, 0))


def clip_(p=1.0):
    return modes([3150 * p, 5420 * p, 7900 * p, 10300 * p], [0.045, 0.034, 0.022, 0.014], det=0.02)


def soil(p=1.0):
    t = 0.32
    g = np.zeros(int(R * t))
    for s in np.sort(q.exponential(0.07, 60)):
        i = int(s * R)
        if i < len(g) - 600:
            b = burst(0.012, 350, 2600, 0.0025)
            g[i : i + len(b)] += b * q.uniform(0.2, 1) * np.exp(-s / 0.10)
    return lay((thud(105 * p, 40 * p, 0.32, 0.04), 0, 0), (unit(band(g, 250, 3600)), -10, 0.004), (burst(0.09, 120, 700, 0.022), -5, 0))


def tractor(d, r0=12.5, r1=17.0):
    o = np.zeros(int(R * d))
    t = 0.0
    while t < d - 0.09:
        k = t / d
        b = lay((thud(210, 92, 0.075, 0.010), 0, 0), (burst(0.05, 260, 1500, 0.010), -9, 0))
        i = int(t * R)
        o[i : i + len(b)] += b[: len(o) - i] * q.uniform(0.75, 1)
        t += 1 / (r0 + (r1 - r0) * k) * q.uniform(0.95, 1.05)
    return unit(soft(o, 0.03, 0.12))


def moo(d=0.62):
    t = tt(d)
    k = t / d
    f = 188 + 46 * np.sin(np.pi * np.clip(k * 1.15, 0, 1)) - 40 * k + 3 * np.sin(2 * np.pi * 6.2 * t)
    ph = 2 * np.pi * np.cumsum(f) / R
    src = sum(np.sin(ph * h) / h**0.9 for h in range(1, 22))
    a = band(src, 230, 420) + 0.75 * band(src, 620, 900) + 0.20 * band(src, 1900, 2600)
    m = band(src, None, 330)
    op = np.clip((k - 0.16) / 0.22, 0, 1)
    x = m * (1 - op) * 0.9 + a * op
    e = np.clip(k / 0.10, 0, 1) * np.clip((1 - k) / 0.30, 0, 1) ** 0.8
    return unit((x + 0.015 * noise(d) * op) * e)


def bell(d):
    o = np.zeros(int(R * (d + 0.5)))
    b = modes([1510, 2740, 4180, 6090, 8350], [0.16, 0.11, 0.07, 0.04, 0.02], [1, 0.7, 0.5, 0.3, 0.12], 0.45)
    c = modes([1585, 2870, 4390, 6400], [0.14, 0.10, 0.06, 0.03], [1, 0.7, 0.45, 0.25], 0.45)
    s, i = 0.0, 0
    while s < d:
        j = int(s * R)
        x = (b, c)[i % 2] * q.uniform(0.85, 1)
        m = min(len(x), len(o) - j)
        o[j : j + m] += x[:m]
        s += 1 / 27
        i += 1
    return unit(o)


def clack(p=1.0):
    return lay((modes([1120 * p, 1930 * p, 3150 * p, 4400 * p], [0.020, 0.014, 0.010, 0.007], det=0.02), 0, 0), (thud(330 * p, 170 * p, 0.05, 0.008), -4, 0))


def cup(p=1.0):
    c = lambda: modes([1870 * p, 3120 * p, 4490 * p, 6350 * p, 8700 * p], [0.10, 0.075, 0.055, 0.035, 0.02], [1, 0.8, 0.55, 0.35, 0.2], det=0.01)
    return lay((c(), 0, 0), (c(), -9, 0.062), (c(), -16, 0.104), (thud(260, 150, 0.06, 0.01), -7, 0))


def crash():
    """Домик: удар, доски, пара стёкол."""
    P = [(thud(170, 50, 0.32), 0, 0), (burst(0.16, 300, 4200, 0.030), -4, 0)]
    for s in np.sort(q.exponential(0.13, 26)):
        p = q.uniform(0.7, 1.9)
        P.append((modes([410 * p, 760 * p, 1240 * p, 1980 * p], [0.030, 0.022, 0.015, 0.010], det=0.05), -5 - 20 * s - q.uniform(0, 7), s + 0.008))
    for s in (0.03, 0.09, 0.15, 0.24, 0.31):
        P.append((clip_(q.uniform(0.8, 1.2)), -15 - 14 * s, s))
    return unit(lay(*P))


def pencil(d, v):
    """Перо по бумаге: шум, громкость которого идёт за скоростью руки v(t)."""
    t = tt(d)
    return unit(band(noise(d), 1500, 7600) * (0.10 + v(t)) + 0.5 * band(noise(d), 380, 1300) * v(t))


def slap():
    return lay((burst(0.05, 500, 3400, 0.008), 0, 0), (thud(190, 85, 0.12, 0.015), -2, 0), (modes([880, 1620, 2700], [0.05, 0.035, 0.02]), -12, 0.004))


def rec(n):
    p = os.path.join(os.getenv("SND", "snd"), n)
    b = subprocess.run(["ffmpeg", "-v", "error", "-i", p, "-ac", "1", "-ar", str(R), "-f", "f32le", "-"], capture_output=True, check=True).stdout
    return np.frombuffer(b, "f4").astype("f8")


def pitch(x, k):
    return resample(x, int(len(x) / k))


# ------------------------------------------------------------- дорожки
fx, mu = np.zeros((N + R, 2)), np.zeros((N + R, 2))
send = np.zeros((N + R, 2))


def put(x, f, g, pan=0.0, rev=-14, bus=None, t=None):
    """x на кадр f, громкость g дБ, pan −1…1, rev — сколько уходит в комнату."""
    b = fx if bus is None else bus
    i = int(round((f / FPS if t is None else t) * R))
    if i < 0:
        x, i = x[-i:], 0
    m = min(len(x), len(b) - i)
    a = (pan + 1) * np.pi / 4
    y = x[:m, None] * np.array([np.cos(a), np.sin(a)]) * db(g) * 1.2
    b[i : i + m] += y
    if rev is not None:
        send[i : i + m] += y * db(rev)


def effects():
    page, paper = unit(rec("0164.wav")), rec("0785.wav")
    # роспись, удар «УВОЛЕН», перо падает и катится
    put(pencil(0.47, lambda t: np.abs(np.sin(2 * np.pi * 4.6 * t + 0.4)) ** 1.5), 0, -20, 0.05)
    put(whoosh(0.17, 500, 2400, 0.86), 12, -17, -0.1)
    put(stamp(0.92), 17, -2.5, -0.05, -10)
    put(clip_(1.0), 19.5, -25, -0.5)
    for f, g, p in ((20.6, -23, 0.9), (22.2, -25, 1.08), (23.4, -27, 1.15), (25.5, -30, 0.95)):
        put(clip_(p), f, g, q.uniform(-0.6, 0.6))
    put(cup(0.95), 18.6, -24, 0.1)
    put(modes([1640, 2900, 5150], [0.03, 0.02, 0.012]), 26, -19, 0.45)
    put(modes([1700, 3000, 5300], [0.02, 0.014, 0.01]), 29.4, -26, 0.5)
    put(whoosh(0.34, 380, 1500, 0.35), 26, -27, -0.2)
    # папку утаскивают со стола
    put(whoosh(0.26, 460, 1900, 0.72), 46.5, -17, -0.05)
    put(soft(unit(band(paper[int(3.1 * R) : int(3.36 * R)], 350, 5200)), 0.05, 0.09), 46.5, -21, 0)
    # три участка
    for f, p, g in ((56, 1.0, -7), (65, 0.92, -6), (73, 0.84, -4.5)):
        put(whoosh(0.16, 900, 260, 0.8), f - 5, -23)
        put(soil(p), f, g, 0, -11)
    for i in range(3):
        put(clip_(0.9 + 0.1 * i), 60 + 9 * i, -30, (-0.6, 0.6, 0.2)[i])
    # домик над теплицами, трактор
    put(whoosh(0.30, 420, 900, 0.5), 92, -24, -0.2)
    put(tractor(0.95), 93, -21.5, -0.1)
    # часть: шлагбаум, башня, выстрел
    put(whoosh(0.26, 420, 1000, 0.5), 122, -25, 0.1)
    put(lay((modes([700, 1260, 2310, 3650], [0.05, 0.04, 0.03, 0.02]), 0, 0), (thud(240, 110, 0.10), -3, 0)), 131, -11, 0.15)
    t = tt(0.32)
    put(unit(np.sin(2 * np.pi * np.cumsum(210 + 60 * t / 0.32) / R) * (0.6 + 0.4 * np.sign(np.sin(2 * np.pi * 34 * t))) * np.hanning(len(t))), 128, -31, 0.2)
    put(lay((thud(260, 58, 0.34, 0.035), 0, 0), (burst(0.30, 150, 2400, 0.055), -5, 0), (burst(0.05, 1800, 9000, 0.007), -10, 0)), 142, -6, 0.2, -9)
    put(whoosh(0.22, 1600, 500, 0.3), 143, -21, 0.3)
    # ферма
    put(whoosh(0.26, 420, 900, 0.5), 152, -25, -0.1)
    put(moo(), 163, -14.5, 0.1, -12)
    # рука мечется, падают часы
    for f in (178, 183.5, 192):
        put(whoosh(0.20, 450, 1200, 0.5), f, -24, q.uniform(-0.4, 0.4))
    put(whoosh(0.18, 1100, 300, 0.8), 183, -20)
    put(lay((thud(160, 55, 0.30), 0, 0), (modes([430, 985, 1740, 2660, 4100], [0.09, 0.07, 0.05, 0.035, 0.02]), -7, 0), (modes([1510, 2740, 4180], [0.22, 0.14, 0.09]), -19, 0.004)), 188, -4, 0, -9)
    # шеф хлопает по кнопке; отсчёт
    put(whoosh(0.15, 600, 1900, 0.85), 201.6, -20)
    put(slap(), 206, -7, 0, -11)
    for i, f in enumerate((208, 233, 257)):
        put(burst(0.14, 1200, 6000, 0.05), f, -29)
        put(clack(1.0 - 0.07 * i), f + 5, -8 + i, 0, -10)
    k = 0
    f = 213.0
    while f < 262:
        put(modes([(2350, 1880)[k % 2], (3900, 3300)[k % 2]], [0.011, 0.007]), f + 6.2, -24 + 2 * (f - 213) / 49, (-0.25, 0.25)[k % 2], -12)
        f += 6.15
        k += 1
    for f in (221, 225.5, 230, 234.5, 239, 244):
        put(whoosh(0.17, 520, 1400, 0.5), f, -23, q.uniform(-0.5, 0.5))
    n = int(R * (273 - 265.5) / FPS)
    b = bell((273 - 265.5) / FPS)
    b[n:] *= np.exp(-np.arange(len(b) - n) / R / 0.05)
    put(b, 265.5, -14, 0, -12)
    # домик разбивается
    put(whoosh(0.10, 900, 400, 0.8), 270, -19)
    put(crash(), 273, -4, 0, -10)
    # недели: листы и чашки
    for i in range(23):
        put(pitch(page, q.uniform(0.95, 1.35)), 286 + 3.35 * i - 1, -19 - 3 * (i % 2) + q.uniform(-1, 1), q.uniform(-0.5, 0.2), -16)
    for i, p in enumerate((1.0, 0.92, 1.06, 0.97, 1.1, 0.9)):
        put(cup(p), 285 + 14 * i, -15, (0.1, -0.3, 0.5, 0.3, -0.5, 0.4)[i], -13)
    # отдел: шесть печатей, папка едет по столу
    for i, f in enumerate((364, 372, 379, 387, 395, 403, 410.5)):
        s = band(paper[int((3.1 + 0.2 * i) * R) : int((3.29 + 0.2 * i) * R)], 300, 5200)
        put(soft(unit(s), 0.03, 0.07), f, -24, (0.1, -0.1)[i % 2], None)
    for i, (f, p) in enumerate(((369, 1.18), (376, 1.05), (384, 1.24), (392, 1.10), (400, 1.0), (408, 0.90))):
        put(whoosh(0.10, 600, 1800, 0.85), f - 3, -24, (-0.4, 0.4)[i % 2])
        put(stamp(p), f, (-10, -9, -8, -7, -6, -4)[i], (-0.35, 0.35)[i % 2], -11)
    put(whoosh(0.34, 420, 1500, 0.75), 409, -19)
    # папка шлёпается, открывается, перо касается строки
    put(lay((burst(0.07, 260, 2600, 0.013), 0, 0), (thud(140, 60, 0.20), -1, 0), (burst(0.12, 1500, 6000, 0.03), -14, 0.004)), 422, -6, 0, -10)
    put(clip_(1.02), 427.5, -29, -0.4)
    put(cup(0.95), 424, -29, 0.1)
    put(pitch(page, 0.72), 428, -12, -0.2, -13)
    s = band(paper[int(8.0 * R) : int(8.42 * R)], 500, 6500)
    put(soft(unit(s), 0.05, 0.15), 434, -24, -0.3)
    put(whoosh(0.30, 380, 800, 0.6), 437, -31, 0.4)
    put(modes([1500, 2600, 4200], [0.010, 0.007, 0.005]), 448.6, -21, 0.05)


# ------------------------------------------------------------- ритм: 120 ударов, доли на кадрах 3 + 15·i
def pluck(f, d=0.5, k=7.0, h=12, a=1.25):
    t = tt(d)
    x = sum(np.sin(2 * np.pi * f * i * t * (1 + 0.0004 * i * i)) / i**a * np.exp(-t * (k + 2.6 * i)) for i in range(1, h) if f * i < 9000)
    return unit(soft(x, 0.0025, 0.05))


NOTE = dict(E2=82.41, G2=98.0, A2=110.0, C3=130.81, D3=146.83, E3=164.81, F2=87.31, A3=220.0, B3=246.94, C4=261.63, D4=293.66, E4=329.63, F4=349.23, G4=392.0, A4=440.0)


def groove(a, b, full=1.0, bar0=0):
    """Бас, щипок на слабую долю, шейкер. a, b — кадры начала и конца."""
    bass = [["A2", 0, 0, "A2", "C3", 0, "D3", 0], ["A2", 0, 0, "A2", "G2", 0, "E2", 0], ["F2", 0, 0, "F2", "A2", 0, "C3", 0], ["E2", 0, 0, "E2", "G2", 0, "A2", 0]]
    chord = [("A3", "C4", "E4"), ("A3", "C4", "E4"), ("A3", "C4", "F4"), ("B3", "D4", "G4")]
    step = 7.5
    i = 0
    while True:
        f = 3 + step * i
        i += 1
        if f < a - 0.6:
            continue
        if f >= b:
            break
        j = int(round((f - 3) / step))
        bar, s = (j // 8 + bar0) % 4, j % 8
        n = bass[bar][s]
        if n:
            put(pluck(NOTE[n], 0.42, 5.5, 14, 1.05), f, -17, 0, -22, mu)
        if s in (2, 6) or (full > 1 and s in (3, 7)):
            for m, c in enumerate(chord[bar]):
                put(pluck(NOTE[c], 0.26, 15, 10, 1.3), f + 0.12 * m, -27 + (1 if s in (2, 6) else -3), (-0.35, 0.0, 0.35)[m], -14, mu)
        if s % 2 == 0:
            put(thud(125, 54, 0.16, 0.02), f, -21, 0, None, mu)
        for m in range(2):
            put(burst(0.05, 6500, 14000, 0.012), f + m * step / 2, -36 + (3 if m == 0 and s % 2 else 0) + 2 * (full > 1), 0.25, None, mu)


def tension(a, b):
    """Гул под отсчётом: тихо растёт до звонка."""
    d = (b - a) / FPS
    t = tt(d)
    k = t / d
    x = sum(np.sin(2 * np.pi * f * (1 + 0.02 * k**2) * t + p) * g for f, p, g in ((110, 0, 1), (110.7, 1, 0.8), (165.2, 2, 0.5), (220.6, 0.5, 0.35)))
    x = unit(x + 0.5 * band(noise(d), 300, 1100) * k**2) * (0.10 + 0.90 * k**1.7)
    put(soft(x, 0.12, 0.03), a, -21, 0, None, mu)


def shelf(x, f0, g, high=True):
    """Полка: всё выше (или ниже) f0 громче на g дБ."""
    A, w, q = 10 ** (g / 40), 2 * np.pi * f0 / R, 1 if high else -1
    c, k = np.cos(w), np.sqrt(2 * A) * np.sin(w)
    b = np.array([A * (A + 1 + q * (A - 1) * c + k), -2 * q * A * (A - 1 + q * (A + 1) * c), A * (A + 1 + q * (A - 1) * c - k)])
    a = np.array([A + 1 - q * (A - 1) * c + k, 2 * q * (A - 1 - q * (A + 1) * c), A + 1 - q * (A - 1) * c - k])
    return lfilter(b / a[0], a / a[0], x, axis=0)


def master(voice=None):
    effects()
    groove(17, 186)
    tension(207, 262)
    groove(282, 409, 1.2, 1)
    ir = noise(0.55) * np.exp(-tt(0.55) / 0.075)
    ir2 = noise(0.55) * np.exp(-tt(0.55) / 0.075)
    wet = np.stack([fftconvolve(send[:, 0], band(ir, 220, 6500))[: len(send)], fftconvolve(send[:, 1], band(ir2, 220, 6500))[: len(send)]], 1) / np.sqrt((ir**2).sum())
    v = np.zeros((N + R, 2))
    if voice:
        b = subprocess.run(["ffmpeg", "-v", "error", "-i", voice, "-ac", "1", "-ar", str(R), "-af", "highpass=f=75", "-f", "f32le", "-"], capture_output=True, check=True).stdout
        x = np.frombuffer(b, "f4").astype("f8")[: int(14.5 * R)]
        x = shelf(shelf(soft(x, 0.001, 0.35), 4200, 5.5), 8500, 3.5)  # голос из записи глуховат, возвращаем верх
        v[: len(x)] = x[:, None]
        m = np.sqrt(np.mean(x[np.abs(x) > 0.02] ** 2))
        v *= db(-13.0) / m
        # лёгкое сжатие, чтобы тихие слоги не тонули
        e = np.sqrt(sosfiltfilt(butter(1, 14, "low", fs=R, output="sos"), v[:, 0] ** 2).clip(0)) + 1e-5
        g = (np.maximum(e, db(-20)) / db(-20)) ** (-0.38)
        v *= (g * 1.45)[:, None]
        e = sosfiltfilt(butter(1, 3.0, "low", fs=R, output="sos"), (np.abs(v[:, 0]) > 0.02).astype("f8")).clip(0, 1)
        duck = np.clip(e * 1.8, 0, 1)
        # слова, которые листы и мычание забивали: «строить», «несколько недель»
        dip = np.zeros(N + R)
        for a, b, g in ((5.15, 5.85, -2.5), (10.45, 11.75, -6.0)):
            dip[int(a * R) : int(b * R)] = g
        dip = sosfiltfilt(butter(1, 5.0, "low", fs=R, output="sos"), dip)
    else:
        duck = dip = np.zeros(N + R)
    m = shelf(mu, 5000, 7.0) * db(5.5) * db(-5.0 * duck)[:, None]
    s = shelf(shelf(fx + wet * 0.9, 3800, 6.5), 70, 4.5, False) * db(-3.5 * duck + dip)[:, None]
    return v[:N], s[:N], m[:N]


def loud(x):
    p = os.path.join(tempfile.gettempdir(), f"podpis15-{os.getpid()}.wav")
    write(p, x)
    e = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", p, "-af", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True).stderr
    os.remove(p)
    z = e[e.rindex("Summary") :]
    val = lambda k: float(z.split(k)[1].split()[0])
    return val("I:"), val("Peak:")


def write(p, x):
    raw = np.clip(x, -1, 1).astype("<f4").tobytes()
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(R), "-ac", "2", "-i", "-", "-c:a", "pcm_s24le", p], input=raw, check=True)


def limit(x, top=db(-1.6)):
    """Мягкий ограничитель с опережением 3 мс."""
    a = np.abs(x).max(1)
    n = int(R * 0.003)
    a = np.max(np.lib.stride_tricks.sliding_window_view(np.pad(a, (n, n)), 2 * n + 1), 1)
    g = np.minimum(1, top / np.maximum(a, 1e-9))
    g = np.minimum(g, sosfiltfilt(butter(1, 60, "low", fs=R, output="sos"), g))
    return x * g[:, None]


if __name__ == "__main__":
    out, voice = sys.argv[1], (sys.argv[2] if len(sys.argv) > 2 else None)
    v, s, m = master(voice)
    x = v + s + m
    for _ in range(3):
        i, p = loud(x)
        x = limit(x * db((-15.0 if voice else -18.0) - i))
    write(out, x)
    i, p = loud(x)
    print("громкость", i, "LUFS, пик", p, "dBTP")
    if os.getenv("PARTS"):
        for n, y in (("v", v), ("s", s), ("m", m)):
            write(f"{os.environ['PARTS']}_{n}.wav", y)

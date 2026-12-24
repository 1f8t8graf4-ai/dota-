"""Звук минуты: живые записи, шумы из репозитория и синтез. Голоса и музыки нет.
python sound.py  →  R/minuta.wav (48 кГц, стерео)"""
import os, subprocess as sp, sys
from pathlib import Path
import numpy as np
from scipy import signal
from scipy.io import wavfile
import montage as mo

SR = 48000
A = Path(os.environ["NF_ASSETS"])
OUT = Path(os.environ["NF_OUT"])
SHORTS = Path(__file__).resolve().parents[3]
N = round(mo.TOTAL / 30 * SR)
mix = np.zeros((N, 2))
rng = np.random.default_rng(1221)
_src = {}


def read(name):
    """0574 — запись BigSoundBank (CC0), «sfx18/neon» — шум из репозитория, return — звук одобренных 18 секунд."""
    if name not in _src:
        p = A / "ret/return.wav" if name == "return" else (SHORTS / (name + ".mp3") if "/" in name else A / f"snd/{name}.wav")
        raw = sp.check_output(["ffmpeg", "-v", "error", "-i", str(p), "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"])
        _src[name] = np.frombuffer(raw, "<f4").reshape(-1, 2).astype("f8")
    return _src[name]


def filt(x, hp, lp):
    if hp:
        x = signal.sosfilt(signal.butter(2, hp, "high", fs=SR, output="sos"), x, axis=0)
    if lp and lp < 20000:
        x = signal.sosfilt(signal.butter(2, lp, "low", fs=SR, output="sos"), x, axis=0)
    return x


def level(x, db):
    """Громкость по самым сильным 70 мс."""
    e = np.sqrt(np.maximum(signal.oaconvolve((x**2).mean(1), np.ones(3360) / 3360, "same"), 0)).max()
    return x * 10 ** (db / 20) / max(e, 1e-6)


def fades(n, a, b):
    e = np.ones(n)
    a, b = min(n, max(1, round(a * SR))), min(n, max(1, round(b * SR)))
    e[:a] *= np.sin(np.linspace(0, np.pi / 2, a)) ** 2
    e[-b:] *= np.sin(np.linspace(np.pi / 2, 0, b)) ** 2
    return e[:, None]


def add(at, x, pan=0.0, pan2=None):
    i = round(at * SR)
    if i < 0:
        x, i = x[-i:], 0
    x = x[: max(0, N - i)]
    if not len(x):
        return
    p = np.linspace(pan, pan if pan2 is None else pan2, len(x))
    th = (np.clip(p, -1, 1) + 1) * np.pi / 4
    mix[i : i + len(x)] += x * np.stack([np.cos(th), np.sin(th)], 1) * 1.414


def cut(name, at, src, dur, db, a=0.012, b=0.08, pan=0.0, pan2=None, hp=50, lp=11000, speed=1.0):
    x = read(name)
    s0, s1 = round(src * SR), round((src + dur * speed) * SR)
    x = x[s0:s1]
    if speed != 1.0:
        n = int(len(x) / speed)
        t = np.linspace(0, len(x) - 1, n)
        x = np.stack([np.interp(t, np.arange(len(x)), x[:, c]) for c in (0, 1)], 1)
    x = level(filt(x, hp, lp), db) * fades(len(x), a, b)
    add(at, x, pan, pan2)


# ---------------------------------------------------------------- синтез
def T(d):
    return np.arange(int(d * SR)) / SR


def noise(t, lo, hi):
    x = signal.sosfilt(signal.butter(2, [lo, hi], "band", fs=SR, output="sos"), rng.normal(size=len(t)))
    return x / (x.std() + 1e-9)


def st(x, w=0.0):
    """Моно → стерео с лёгкой шириной."""
    if not w:
        return np.stack([x, x], 1)
    d = int(0.011 * SR)
    y = np.concatenate([np.zeros(d), x[:-d]])
    return np.stack([x + w * y, x - w * y], 1)


def room(a, b, db, lo=60, hi=240, air=0.12):
    """Тишина комнаты: низкий гул и чуть воздуха."""
    t = T(b - a)
    x = np.stack([noise(t, lo, hi) + air * noise(t, 900, 5200) for _ in (0, 1)], 1)
    add(a, level(x, db) * fades(len(t), 0.10, 0.12))


def tick(at, db=-38, pan=0.4, f=2300):
    t = T(0.09)
    x = (np.sin(2 * np.pi * f * t) * np.exp(-90 * t) + 0.7 * noise(t, 1500, 7000) * np.exp(-160 * t)) * (1 - np.exp(-2400 * t))
    add(at, level(st(x), db), pan)


def clock(a, b, db=-39, pan=0.45):
    k = 0
    while a + k * 0.5 < b:
        tick(a + k * 0.5, db - 2 * (k % 2), pan, 2300 if k % 2 else 1900)
        k += 1


def thud(at, db, f=70, d=0.55, body=0.5, pan=0.0):
    t = T(d)
    x = np.sin(2 * np.pi * (f * t + 26 * (1 - np.exp(-34 * t)) / 34)) * np.exp(-t * 5.2 / d) + body * noise(t, 140, 900) * np.exp(-t * 30) + 0.25 * body * noise(t, 900, 4200) * np.exp(-t * 75)
    add(at, level(st(x * (1 - np.exp(-900 * t))), db), pan)


def low(at, d, db, f0=52, f1=36, a=0.3, b=0.6):
    """Низкий провал под поворот сюжета."""
    t = T(d)
    f = f0 + (f1 - f0) * (t / d)
    ph = 2 * np.pi * np.cumsum(f) / SR
    x = np.sin(ph) + 0.35 * np.sin(2 * ph + 0.4) + 0.12 * np.sin(3 * ph) + 0.10 * noise(t, 50, 180)
    add(at, level(st(x, 0.15), db) * fades(len(t), a, b))


def air(at, d, db, lo=220, hi=2600, pan=-0.6, pan2=0.6):
    """Движение камеры: воздух, без «вжуха»."""
    t = T(d)
    e = np.sin(np.pi * np.clip(t / d, 0, 1)) ** 2.2
    x = (noise(t, lo, hi) * 0.7 + noise(t, lo / 3, lo * 1.4) * 0.8) * e
    add(at, level(st(x, 0.2), db), pan, pan2)


def club(a, b, db, lp=170, start=0.0, bpm=122):
    """Музыка клуба через стену: бочка и бас без мелодии."""
    d = b - a
    t = T(d)
    x = np.zeros(len(t))
    q = 60 / bpm
    k = int(np.ceil(start / q))
    while k * q - start < d:
        i = round((k * q - start) * SR)
        u = T(0.32)
        s = (np.sin(2 * np.pi * (50 * u + 60 * (1 - np.exp(-26 * u)) / 26)) * np.exp(-9 * u))[: len(t) - i]
        x[i : i + len(s)] += s
        j = i + round(q / 2 * SR)
        u = T(0.24)
        f = (43.65, 43.65, 51.91, 38.89)[(k // 4) % 4]
        s = (np.tanh(1.6 * np.sin(2 * np.pi * f * u)) * np.sin(np.pi * np.clip(u / 0.24, 0, 1)) ** 0.6 * 0.55)[: max(0, len(t) - j)]
        if len(s):
            x[j : j + len(s)] += s
        k += 1
    x = signal.sosfilt(signal.butter(3, lp, "low", fs=SR, output="sos"), x)
    add(a, level(st(x, 0.05), db) * fades(len(t), 0.05, 0.09))


def zap(at, d, db, pan=0.0):
    """Неон: треск зажигания и ровное гудение 100 Гц."""
    t = T(d)
    h = sum(np.sin(2 * np.pi * 100 * n * t + n) / n**0.7 for n in (1, 2, 3, 5, 7, 9, 12))
    x = 0.24 * h * np.clip(t / 0.03, 0, 1) + 1.2 * noise(t, 1800, 9000) * np.exp(-60 * t)
    add(at, level(st(x, 0.1), db) * fades(len(t), 0.001, min(0.3, d / 2)), pan)


def ring(at, d, db):
    """Телефон дрожит на столе."""
    t = T(d)
    e = (np.sin(2 * np.pi * 2.2 * t) > -0.2).astype(float)
    e = np.convolve(e, np.ones(900) / 900, "same")
    x = (np.sign(np.sin(2 * np.pi * 163 * t)) * 0.5 + noise(t, 300, 1900) * 0.55 * (0.5 + 0.5 * np.sin(2 * np.pi * 163 * t))) * e
    add(at, level(filt(st(x), 90, 2600), db), 0.1)


def scratch(at, d, db, pan=0.1, rate=7.5):
    """Перо по бумаге: штрихи разной силы."""
    t = T(d)
    e = np.abs(np.sin(np.pi * rate * t + 1.3 * np.sin(2 * np.pi * 1.7 * t))) ** 1.4 * (0.65 + 0.35 * np.sin(2 * np.pi * 2.3 * t))
    x = (noise(t, 1900, 7200) + 0.5 * noise(t, 500, 1500)) * e
    add(at, level(st(x), db) * fades(len(t), 0.02, 0.05), pan)


def build():
    s = lambda n, k=0.0: mo.START[n] / 30 + k
    end = N / SR

    # ---------------- улица: приезд, деньги, зеркало, дорога
    cut("1290", 0, 2.0, s("money") + 0.05, -25, 0.02, 0.10, hp=150, lp=8200)
    cut("1295", 0, 0.0, s("money") + 0.05, -31, 0.02, 0.10, lp=4300)
    cut("0291", 0.0, 1.9, 1.15, -21, 0.05, 0.55, -0.5, 0.0, hp=46, lp=1900)
    cut("0574", 0.0, 7.05, 1.45, -17.5, 0.04, 0.45, -0.6, 0.1, hp=90, lp=8600, speed=1.08)
    cut("1519", 0.60, 0.05, 0.80, -20, 0.02, 0.30, -0.2, 0.25, hp=110, lp=7600)
    thud(0.98, -25, 62, 0.35, 0.7)
    cut("0576", 1.05, 2.42, 0.40, -30, 0.02, 0.15, hp=80, lp=2400)

    # Одобренный звук Return под его же кадры.
    def ret(name, first, n, a=0.03, b=0.05):
        x = read("return")[round(first / 30 * SR) : round((first + n) / 30 * SR) + round(b * SR)]
        add(s(name), x * 1.5 * fades(len(x), a, b))

    ret("money", 54, 89)
    ret("mirror", 0, 54)
    ret("drive", 143, 241, b=0.12)
    air(s("mirror") - 0.12, 0.26, -30)
    air(s("drive") - 0.10, 0.24, -30, pan=0.5, pan2=-0.5)

    # ---------------- кабинет Макса → река → шеф
    air(s("max") - 0.20, 0.5, -25, 160, 1900, 0, 0)
    room(s("max"), s("river", 0.55), -38, 55, 260)
    cut("3027", s("max"), 18.0, 2.6, -40, 0.1, 0.5, hp=60, lp=620)
    cut("0785", s("max", 0.55), 1.46, 0.75, -32, 0.05, 0.14, -0.1, hp=160, lp=6400)
    cut("3027", s("river", 0.25), 7.7, 1.35, -24, 0.22, 0.30, hp=70, lp=7200)
    cut("0389", s("river", 0.20), 14.0, 1.45, -23, 0.25, 0.30, -0.7, 0.7, hp=75, lp=6600, speed=1.05)
    air(s("river", 0.12), 0.55, -27, 200, 2300, -0.7, 0.2)
    air(s("river", 1.18), 0.50, -27, 180, 2000, -0.1, 0.7)
    room(s("boss", -0.25), s("paradise"), -39, 50, 210, 0.08)
    cut("3027", s("boss", -0.2), 31.0, 6.4, -42, 0.2, 0.3, hp=60, lp=480)
    clock(s("boss", 0.30), s("paradise") - 0.1, -37)
    cut("sfx16/glass", s("boss", 0.86), 0.0, 0.5, -31, 0.004, 0.2, 0.5, hp=300)
    cut("0785", s("boss", 1.95), 2.5, 0.55, -31, 0.04, 0.14, 0.0, hp=150, lp=6000)
    air(s("cover") - 0.16, 0.34, -26, 150, 1500, 0, 0)

    # ---------------- папка, подпись
    cut("0576", s("cover", 0.40), 4.03, 0.42, -26, 0.03, 0.12, 0.2, -0.3, hp=110, lp=3600)
    cut("0164", s("cover", 0.52), 0.0, 0.5, -25, 0.02, 0.12, 0.1, -0.4, hp=200, lp=8000)
    thud(s("cover", 0.88), -23, 88, 0.30, 1.0, -0.4)
    cut("sfx16/marker", s("sign", 0.10), 0.1, 0.42, -29, 0.02, 0.10, -0.2, 0.3, hp=300, lp=7600)
    scratch(s("sign", 0.55), 1.20, -25.5)
    tick(s("sign", 1.80), -27, 0.2, 1500)

    # ---------------- макет: огни включаются группами
    air(s("paradise") - 0.12, 0.5, -26, 170, 2200, 0.2, -0.2)
    room(s("paradise"), s("voodoo"), -39, 60, 300, 0.25)
    for k, v in enumerate((0.28, 0.62, 0.95)):
        tick(s("paradise", v), -25, (-0.4, 0.45, 0.0)[k], 1250)
        t = T(1.2)
        f = (392.0, 493.9, 587.3)[k]
        x = sum(np.sin(2 * np.pi * f * n * t) * np.exp(-t * (3.2 + n)) / n**1.6 for n in (1, 2, 3, 4)) * (1 - np.exp(-60 * t))
        add(s("paradise", v), level(st(x, 0.25), -31), (-0.4, 0.45, 0.0)[k])
    cut("sfx8/river", s("paradise", 0.2), 0.1, 1.8, -37, 0.4, 0.5, hp=200, lp=5200)

    # ---------------- VOODOO: клуб через стену до самого звонка
    a, b = s("voodoo"), s("neon")
    club(a, b, -21, 240, 0.0)
    room(a, b, -37, 90, 700, 0.35)
    zap(a, b - a, -40)
    thud(s("voodoo", 0.52), -25, 95, 0.25, 0.9, 0.1)
    cut("sfx16/glass", s("voodoo", 1.20), 0.0, 0.5, -29, 0.004, 0.2, -0.5, hp=280)
    cut("0785", s("voodoo", 1.62), 4.2, 0.55, -31, 0.03, 0.12, hp=180, lp=6500)
    air(s("neon") - 0.12, 0.26, -27)
    a, b = s("neon"), s("italy")
    club(a, b, -25, 150, a - s("voodoo"))
    cut("1290", a, 11.6, b - a + 0.05, -28, 0.03, 0.08, hp=180, lp=8200)
    for i in range(6):
        zap(s("neon", 0.16 + 0.095 * i), 1.5 - 0.16 - 0.095 * i, -31 + 0.6 * i, -0.6 + 0.24 * i)
    cut("sfx18/neon", s("neon", 0.14), 0.0, 1.1, -27, 0.01, 0.3, hp=200)
    air(s("italy") - 0.10, 0.24, -27, pan=0.6, pan2=-0.6)
    a, b = s("italy"), s("vault")
    club(a, b, -30, 120, a - s("voodoo"))
    room(a, b, -38, 80, 420, 0.2)
    cut("0785", s("italy", 0.10), 5.2, 0.62, -24, 0.02, 0.16, -0.3, 0.3, hp=700, lp=11000, speed=1.35)
    cut("0576", s("italy", 0.34), 2.42, 0.42, -28, 0.03, 0.15, 0.2, hp=90, lp=2600, speed=0.82)
    air(s("japan") - 0.14, 0.28, -27, 160, 1700, 0, 0)
    thud(s("japan", 0.40), -16.5, 92, 0.36, 1.25, 0.1)
    cut("sfx8/seal", s("japan", 0.39), 0.0, 0.5, -24, 0.003, 0.2, 0.1, hp=120, lp=7000)
    cut("0164", s("japan", 0.62), 0.0, 0.40, -33, 0.02, 0.1, 0.3, hp=250, lp=7000)

    # ---------------- сейф, Миша, деньги, звонок
    a, b = s("vault"), s("offer")
    room(a, b, -36, 45, 190, 0.05)
    cut("sfx16/vaultopen", s("vault", -0.10), 0.0, 1.75, -20, 0.02, 0.4, 0.3, hp=45, lp=7200)
    low(s("vault", 0.35), 1.5, -25, 58, 44, 0.3, 0.6)
    tick(s("vault", 0.50), -31, 0.0, 700)
    a, b = s("offer"), s("half")
    air(a - 0.10, 0.24, -27)
    club(a, b, -21, 240, a - s("voodoo"))
    room(a, b, -37, 90, 700, 0.35)
    thud(s("offer", 0.93), -24, 98, 0.24, 1.0, 0.1)
    a, b = s("half"), s("vadim")
    club(a, b, -23, 200, a - s("voodoo"))
    room(a, b, -38, 90, 600, 0.3)
    thud(s("half", 0.17), -17.5, 84, 0.32, 1.1)
    cut("0785", s("half", 0.16), 0.19, 0.5, -24, 0.004, 0.2, hp=160, lp=7600)
    ring(s("half", 0.95), 1.05, -21)

    # ---------------- Вадим: клуб обрывается, тихая кухня
    a, b = s("vadim"), s("savings")
    tick(a + 0.02, -24, 0.0, 1100)
    room(a, b, -35.5, 95, 130, 0.10)
    cut("1290", a, 4.4, b - a, -39, 0.1, 0.1, hp=300, lp=4200)
    clock(a + 0.35, b, -38, -0.4)
    low(s("vadim", 1.60), 1.75, -27, 66, 55, 0.5, 0.5)
    a, b = s("savings"), s("full")
    room(a, b, -36, 95, 130, 0.10)
    clock(a + 0.10, b, -39, -0.4)
    cut("sfx16/bin", s("savings", 0.02), 0.0, 0.6, -28, 0.01, 0.25, -0.2, hp=500, lp=7000)
    cut("sfx13/coins", s("savings", 0.30), 0.1, 0.9, -31, 0.02, 0.4, 0.2, hp=300)
    cut("0785", s("savings", 0.75), 2.5, 0.7, -31, 0.05, 0.2, hp=180, lp=6500)
    a, b = s("full"), s("poison")
    air(a - 0.10, 0.24, -27)
    club(a, b - 0.05, -22, 220, a - s("voodoo"))
    thud(s("full", 0.62), -14.5, 74, 0.45, 1.2)
    cut("0785", s("full", 0.62), 0.19, 0.6, -21, 0.004, 0.25, hp=150, lp=7600)
    cut("sfx18/register", s("full", 0.98), 0.0, 0.85, -27, 0.01, 0.3, 0.2, hp=200)

    # ---------------- земля под посёлком: доска падает, под ней бочки
    a, b = s("poison"), s("night")
    drop = 1.72
    room(a, a + drop + 0.1, -40, 60, 260, 0.3)
    cut("sfx8/river", a, 0.2, 1.7, -39, 0.3, 0.3, hp=250, lp=4800)
    cut("sfx18/icecrack", a + drop - 0.24, 0.0, 0.5, -24, 0.01, 0.15, hp=120, lp=5200)
    air(a + drop, 0.42, -22, 120, 1500, 0, 0)
    thud(a + drop + 0.31, -9.5, 50, 0.95, 1.1)
    cut("sfx17/boom", a + drop + 0.29, 0.0, 1.9, -15, 0.004, 0.9, hp=32, lp=2600)
    cut("sfx16/bin", a + drop + 0.36, 0.0, 0.8, -23, 0.004, 0.4, 0.4, hp=150, lp=5000, speed=0.72)
    low(a + drop + 0.45, b - a - drop - 0.45 + 0.1, -21, 49, 41, 0.4, 0.2)
    for k, (v, p) in enumerate(((0.62, -0.5), (0.95, 0.4), (1.25, -0.1), (1.62, 0.6), (1.88, -0.4))):
        cut("sfx13/bubble", a + drop + v, 0.12 * k, 0.45, -28 - (k % 2) * 2, 0.02, 0.2, p, hp=110, lp=2400, speed=0.66)

    # ---------------- ночь у шефа, подпись
    a, b = s("night"), s("fired")
    room(a, b, -36, 48, 150, 0.05)
    low(a, b - a, -29, 46, 40, 0.5, 0.4)
    tick(a + 0.05, -23, -0.5, 900)
    clock(a + 0.40, b, -34)
    cut("sfx8/buzz", s("ink", 0.10), 0.0, 0.16, -31, 0.004, 0.06, -0.3, hp=200, lp=5000)
    cut("sfx16/marker", s("ink", 0.50), 0.35, 0.40, -23, 0.01, 0.10, -0.4, 0.4, hp=250, lp=7000)
    thud(s("ink", 0.86), -21, 46, 0.6, 0.4)

    # ---------------- уволен: коробка на столе, проезд к шефу, часы
    a = s("fired")
    room(a, s("farewell", 0.5), -37, 55, 240)
    thud(a + 0.03, -18, 82, 0.34, 1.1)
    cut("sfx17/papers", a + 0.16, 0.0, 0.7, -31, 0.02, 0.3, 0.2, hp=200, lp=7000)
    cut("3027", a, 18.0, 2.2, -40, 0.1, 0.5, hp=60, lp=620)
    cut("3027", s("farewell", 0.20), 9.4, 1.15, -24, 0.22, 0.30, hp=70, lp=7200)
    air(s("farewell", 0.10), 0.5, -27, 200, 2300, -0.7, 0.2)
    air(s("farewell", 0.98), 0.5, -27, 180, 2000, -0.1, 0.7)
    a = s("stays", -0.25)
    room(a, end, -38, 50, 210, 0.08)
    clock(s("stays", 0.05), end - 0.30, -33)
    cut("sfx16/glass", s("stays", 1.05), 0.0, 0.5, -30, 0.004, 0.2, 0.5, hp=300)
    low(s("stays", 1.0), end - s("stays", 1.0), -27, 55, 41, 0.7, 0.35)


def measure(p):
    r = sp.run(["ffmpeg", "-hide_banner", "-nostats", "-i", str(p), "-af", "ebur128=peak=true", "-f", "null", "-"], stderr=sp.PIPE, text=True).stderr
    r = r[r.rindex("Integrated"):]
    g = lambda k: float(r.split(k)[1].split()[0])
    return g("I:"), g("LRA:"), g("Peak:")


if __name__ == "__main__":
    build()
    x = signal.sosfilt(signal.butter(2, 28, "high", fs=SR, output="sos"), mix, axis=0)
    # Мягкий компрессор: тихие комнаты ближе к громкой улице, как в телефоне и нужно.
    e = np.sqrt(np.maximum(signal.oaconvolve((x**2).mean(1), np.ones(9600) / 9600, "same"), 1e-10))
    db = 20 * np.log10(e)
    g = -0.45 * np.maximum(db + 25, 0) + 0.52 * np.clip(-29 - db, 0, 15)
    g = np.convolve(g, np.ones(4800) / 4800, "same")
    x = x * 10 ** (g[:, None] / 20)
    raw = OUT / "minuta-raw.wav"
    wavfile.write(raw, SR, (np.clip(x, -1, 1) * 32767).astype("<i2"))
    i, lra, pk = measure(raw)
    out = OUT / "minuta.wav"
    gain = -15.2 - i
    sp.run(["ffmpeg", "-v", "error", "-y", "-i", str(raw), "-af", f"volume={gain:.2f}dB,alimiter=limit=0.72:attack=3:release=90:level=false", "-ar", str(SR), "-c:a", "pcm_s16le", str(out)], check=True)
    print("было", i, lra, pk, "стало", measure(out), round(N / SR, 2), "с")

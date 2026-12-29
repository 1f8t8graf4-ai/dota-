"""Звук черновика начала финала. python zvuk13.py выход.wav папка_d11 [сколько секунд]. Голоса нет."""
import sys, subprocess
import numpy as np

sys.path.insert(0, sys.argv[2])
from zvuk11 import rec, niz, fil, krai, ur, db, R, zap, vmeste

T1, T2, T3, T4, T5, T6, T7, T8, T9 = 0.0, 3.70, 6.10, 8.10, 10.90, 12.20, 18.80, 20.60, 21.70
KON = 27.1
D = float(sys.argv[3]) if len(sys.argv) > 3 else KON
o = np.zeros((int(KON * R) + 3 * R, 2))
rng = np.random.default_rng(3)
tt = lambda d: np.arange(int(d * R)) / R


def put(t, x, g, pan=0.0):
    i = int(max(t, 0) * R)
    m = min(len(x), len(o) - i)
    a = (pan + 1) * np.pi / 4
    o[i : i + m, 0] += x[:m] * db(g) * np.cos(a) * 1.41
    o[i : i + m, 1] += x[:m] * db(g) * np.sin(a) * 1.41


def fon(a, b, num, s, g, lo, hi, f0=0.05, f1=0.08, pan=0.0, ogib=None, k=1.0):
    x = rec(num, s, s + (b - a) * k + 0.05, k, lo, hi, 0.001, 0.001)[: int((b - a) * R)]
    if ogib is not None:
        x = x * np.interp(np.linspace(0, 1, len(x)), [p for p, _ in ogib], [q for _, q in ogib])
    put(a, krai(x, f0, f1), g, pan)


def zvon(f, d=0.09):
    t = tt(0.35)
    return krai(sum(a * np.sin(2 * np.pi * f * k * t) * np.exp(-t / (d / k**0.7)) for k, a in ((1, 1), (1.53, 0.6), (2.27, 0.45), (3.4, 0.2))) * (1 - np.exp(-t / 0.0006)), 0.0005, 0.05)


def kap():
    t = tt(0.22)
    f = 620 + 900 * (1 - np.exp(-t / 0.035))
    return krai(np.sin(2 * np.pi * np.cumsum(f) / R) * np.exp(-t / 0.045), 0.001, 0.05)


def gudok(d):
    t = tt(d)
    x = sum(np.tanh(2.5 * np.sin(2 * np.pi * f * t + p)) for f, p in ((415, 0), (522, 1)))
    return krai(ur(fil(x, 300, 3600)), 0.006, 0.05)


polet = lambda k=1.0, hi=5000: rec("0499", 13.30, 14.95, k, 60, hi, 0.12, 0.30)
pachka = lambda t, g=-14, pan=0.0: put(t, vmeste((rec("0362", 0.13, 0.42, 1.1, 150, 7000, 0.004, 0.10), 0, 0), (niz(105, 62, 0.16, 0.045), -2, 0.0)), g, pan)


def klub(a, b, faza=0.0):
    """Глухой клуб: люди за спиной и бит за стеной."""
    d = b - a
    for num, s, g, p in (("3515", 11.0, -24, -0.3), ("0480", 6.6, -27, 0.35)):
        z = fil(rec(num, s, s + min(d, 14)), 120, 1100)
        z = np.tile(z, int(np.ceil(d * R / len(z))))[: int(d * R)]
        put(a, krai(z, 0.05, 0.05), g, p)
    q = 0.46
    i = int(np.ceil((a - faza) / q))
    while faza + i * q < b - 0.05:
        t = faza + i * q
        put(t, niz(92, 44, 0.30, 0.08), -11)
        if t + q / 2 < b - 0.05:
            put(t + q / 2, fil(niz(180, 90, 0.10, 0.03), 80, 700), -20)
        i += 1


# 1. стол: капля с манжеты, лёд
klub(0, T2)
put(0.56, kap(), -13, -0.2)
for t, f, g in ((0.52, 2900, -19), (0.60, 3650, -23), (0.73, 4200, -28), (2.30, 3100, -25)):
    put(t, zvon(f), g, 0.1)
put(T2 - 0.16, polet(1.8, 5000), -17, 0.2)
# 2. зеркало: дорога, дождь, шаги отстают
fon(T2, T3, "0505", 30.0, -22, 40, 1600)
fon(T2, T4, "1295", 26.0, -28, 400, None)
fon(T2, T3, "0600", 1.0, -22, 50, 4000, 0.3, 0.05, 0, ((0, 0.2), (0.35, 0.5), (1, 1)), 0.95)
for i in range(7):
    t = T2 + 0.10 + 0.35 * i
    put(t, vmeste((rec("1318", 0.10, 0.40, 0.86 + 0.06 * (i % 2), 90, 5000), 0, 0), (rec("1290", 4.6, 4.95, 1.25, 500), -6, 0.01), (niz(92, 50, 0.20, 0.06), -5, 0)), -12 - 2.2 * i, 0.15)
# 3. сумка: газ, кожа, пачка
fon(T3, T4, "0505", 36.0, -23, 40, 1500)
fon(T3 + 0.30, T4 + 0.05, "0600", 1.6, -15, 50, 5000, 0.10, 0.05, 0, ((0, 0.35), (0.2, 1), (1, 0.9)), 0.95)
put(T3 + 0.40, vmeste((rec("1590", 0.03, 0.30, 0.7), 0, 0), (niz(80, 40, 0.3, 0.07), 0, 0)), -11)
put(T3 + 0.55, vmeste((rec("0576", 3.33, 3.80, 0.75), 0, 0), (rec("0666", 51.05, 51.5, 0.9), -9, 0), (niz(94, 42, 0.35, 0.08), 0, 0)), -9)
put(T3 + 0.75, rec("0014", 0.25, 1.05, 0.62, 200, 5000, 0.06, 0.12), -21)
pachka(T3 + 1.32, -11, 0.2)
# 4. руль: ладони, гудок
fon(T4, T5, "0505", 40.0, -23, 40, 1500)
fon(T4, T5, "0600", 2.6, -19, 50, 4000, 0.05, 0.05, 0, ((0, 0.9), (1, 0.7)), 0.95)
fon(T4, T5, "1295", 30.0, -30, 500, None)
for i, u in enumerate((0.36, 0.86, 1.50)):
    put(T4 + u, vmeste((rec("0320", 0.13, 0.36, 0.70, None, 5000), 0, 0), (niz(130, 60, 0.24, 0.06), 1, 0), (rec("1590", 0.03, 0.30, 0.8), -6, 0.01)), (-7, -7, -4)[i], 0.15)
    put(T4 + u + 0.02, gudok((0.13, 0.12, 0.42)[i]), (-21, -21, -18)[i], 0.1)
for i in range(3):  # машины у тротуара проносятся мимо
    put(T4 + 0.25 + 0.85 * i, polet(1.3, 2200), -25, -0.5)
# 5. утро: тихо, капля по стеклу, далёкие птицы
put(T5 - 0.12, polet(0.9, 6000), -17)
put(T5, niz(66, 30, 0.8, 0.22), -11)
x = krai(ur(fil(rng.standard_normal(int((T6 - T5) * R)), 150, 900)), 0.2, 0.1)
put(T5, x, -40)
for i, (a, f) in enumerate(((0.35, 3900), (0.46, 4300), (0.58, 4100), (0.98, 3700), (1.08, 4200))):
    t = tt(0.07)
    put(T5 + a, krai(np.sin(2 * np.pi * np.cumsum(f + 500 * np.sin(np.pi * t / 0.07)) / R) * np.sin(np.pi * t / 0.07), 0.005, 0.02), -34, 0.5)
# 6–9. клуб
klub(T6 - 0.10, KON)
put(T6 + 2.0, rec("0666", 51.05, 51.4, 0.95, 80, 4000), -23)  # кожа дивана
put(T6 + 2.2, rec("0014", 0.25, 1.05, 0.62, 200, 5000, 0.06, 0.12), -27)
put(T6 + 4.96, kap(), -13, -0.1)
for t, f, g in ((4.92, 2900, -18), (5.00, 3650, -22), (5.13, 4200, -27)):
    put(T6 + t, zvon(f), g, -0.05)
put(T7 - 0.14, polet(1.7, 4500), -18)
put(T7, niz(70, 34, 0.7, 0.2), -13)
put(T8 - 0.14, polet(1.9, 4500), -21)
put(T9 - 0.14, polet(1.7, 4500), -20)
for t, g in ((0.62, -15), (1.76, -17), (2.02, -14), (2.56, -17), (2.82, -13)):  # пальцы шагают по лаку
    put(T9 + t, vmeste((rec("0091", 0.05, 0.20, 1.6, 150, 5000), 0, 0), (niz(240, 130, 0.08, 0.02), -3, 0)), g, 0.15)
put(T9 + 3.05, rec("0493", 0.42, 0.95, 0.9, 150, 4000, 0.04, 0.2), -22, 0.2)
put(T9 + 4.35, vmeste((rec("0091", 2.27, 2.55, 0.8, None, 2500), 0, 0), (niz(88, 40, 0.35, 0.09), 2, 0)), -10, 0.1)
for j, (t, g) in enumerate(((4.62, -13), (4.80, -17), (5.20, -14))):  # сердце
    put(T9 + t, niz(74, 44, 0.22, 0.06), g)
n = int(D * R)
x = o[:n]
x[-int(0.06 * R) :] *= np.linspace(1, 0, int(0.06 * R))[:, None]
x = np.tanh(x)
p = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "f32le", "-ar", str(R), "-ac", "2", "-i", "-", "-af", "alimiter=limit=0.80:attack=3:release=60:level=false", sys.argv[1]], stdin=subprocess.PIPE)
p.communicate(x.astype("f4").tobytes())
print(D, "пик", round(float(abs(x).max()), 2), "по секундам", [round(20 * np.log10(x[i * R : (i + 1) * R].std() + 1e-9)) for i in range(int(D))])

"""Звук нарезки по словам: клуб → снимок, маркер → пропуск, печать → подъезд, дверь → снова клуб. Голоса нет."""
import os, sys, numpy as np, subprocess
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from zvuk11 import rec, niz, fil, krai, ur, db, R, vmeste
D = 6.4
T1, T2, T3, T4, UD, HL = 2.20, 3.36, 4.16, 5.02, 3.60, 4.76
n = int(D * R)
kl, o = np.zeros((n + R, 2)), np.zeros((n + R, 2))
def put(b, t, x, g, pan=0.0):
    i = int(t * R); m = min(len(x), len(b) - i); a = (pan + 1) * np.pi / 4
    b[i:i + m, 0] += x[:m] * db(g) * np.cos(a) * 1.41; b[i:i + m, 1] += x[:m] * db(g) * np.sin(a) * 1.41
def zvon(f, d=0.09):
    t = np.arange(int(0.35 * R)) / R
    x = sum(a * np.sin(2 * np.pi * f * k * t) * np.exp(-t / (d / k ** 0.7)) for k, a in ((1, 1), (1.53, .6), (2.27, .45), (3.4, .2)))
    return krai(x * (1 - np.exp(-t / 0.0006)), 0.0005, 0.05)
# клуб
for num, a, g, p in (("3515", 11.0, -24, -0.3), ("0480", 6.6, -27, 0.35)):
    put(kl, 0, fil(rec(num, a, a + 6.6), 120, 1100), g, p)
b = 0.46
for i in range(14):
    put(kl, i * b, niz(92, 44, 0.30, 0.08), -11)
    put(kl, i * b + b / 2, fil(niz(180, 90, 0.10, 0.03), 80, 700), -20)
s = np.arange(len(kl)) / R  # на вещах клуб глуше, в подъезде его нет, после двери возвращается
kl *= db(2.5) * np.interp(s, [0, T1 - .02, T1 + .03, T3 - .03, T3, T4 - .01, T4 + .02, 9], [1, 1, 0.55, 0.50, 0.0, 0.0, 1, 1])[:, None]
for t, f, g in ((0.34, 3100, -27), (0.62, 3900, -30), (1.02, 3300, -27), (1.44, 2900, -26), (1.96, 3150, -28), (T1 + .13, 3500, -30), (UD + .02, 3300, -24), (UD + .10, 4100, -28), (5.4, 3200, -29), (6.0, 3700, -30)):
    put(o, t, zvon(f), g, -0.25)
put(o, 0.42, rec("0493", 0.42, 0.95, 0.85, 80, 2200, 0.05, 0.2), -24, -0.1)  # подался вперёд
# снимок шлёпнулся
put(o, T1 + 0.115, vmeste((rec("0493", 7.40, 7.72, 1.1, fo=0.12), 0, 0), (niz(120, 62, 0.18, 0.05), -5, 0), (rec("2213", 0.16, 0.42, 1.2), -9, 0.01)), -13)
for t, k in ((2.62, 1.0), (2.90, 1.12)):  # росчерки маркера
    put(o, t - 0.02, rec("0807", 0.66, 0.90, 1.0 * k, 300, None, 0.01, 0.05), -12, -0.15)
# пропуск и печать
put(o, T2 + 0.085, vmeste((rec("0493", 7.40, 7.72, 1.35, fo=0.10), 0, 0), (rec("2213", 0.15, 0.6, 1.1), -6, 0.005), (niz(130, 70, 0.15, 0.04), -7, 0)), -12, 0.1)
put(o, UD - 0.004, vmeste((rec("1588", k=0.62), 0, 0), (rec("1523", 2.36, 2.80, 0.62, None, 2400), -4, 0), (niz(84, 30, 0.62, 0.13), 0, 0)), -10.5)
put(o, UD + 0.10, rec("0493", 7.40, 7.72, 1.2, fo=0.12), -22, 0.3)
# подъезд: шаги с отзвуком, дверь
def ekho(x, g=-9):
    y = np.zeros(len(x) + int(.7 * R)); y[:len(x)] += x
    for d, a in ((.043, .5), (.071, .42), (.113, .33), (.167, .25), (.23, .18), (.31, .12), (.42, .07)):
        i = int(d * R); y[i:i + len(x)] += fil(x, 150, 2600) * a * db(g + 9) * .8
    return y
for i, t in enumerate((4.20, 4.52)):
    put(o, t, ekho(rec("1589", 0.03, 0.22, 0.85, 90, 3200)), -17 - 2 * i, 0.12)
x = vmeste((rec("1501", 0.14, 0.80, 0.9, fo=0.3), 0, 0), (rec("0223", 0.03, 0.40, 0.85), -5, 0), (niz(76, 32, 0.6, 0.13), 0, 0), (rec("0445", 6.74, 7.15), -14, 0.03))
put(o, HL - 0.004, ekho(x, -15), -12.5)
put(o, T3 + 0.02, rec("0616", 0.6, 1.35, 1.35, 150, 5000, 0.05, 0.2), -26, -0.2)  # петли
x = (kl + o)[:n]
x[int(T4 * R):] = (kl + o * np.interp(s, [0, T4 - .02, T4 + .10, 9], [1, 1, 1, 1])[:, None])[int(T4 * R):n]
x[-int(.08 * R):] *= np.linspace(1, 0, int(.08 * R))[:, None]
pk = float(abs(x).max())
if pk > 0.86: x = np.tanh(x / pk * 1.15) / np.tanh(1.15) * 0.86
p = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "f32le", "-ar", str(R), "-ac", "2", "-i", "-", sys.argv[1]], stdin=subprocess.PIPE); p.communicate(x.astype("f4").tobytes())
print("пик", round(pk, 2))
for a, b_ in ((0, T1), (T1, T2), (T2, T3), (T3, T4), (T4, D)):
    q = x[int(a * R):int(b_ * R)]; print(a, b_, "дБ", round(20 * np.log10(np.sqrt((q ** 2).mean()) + 1e-9), 1), "пик", round(20 * np.log10(abs(q).max()), 1))

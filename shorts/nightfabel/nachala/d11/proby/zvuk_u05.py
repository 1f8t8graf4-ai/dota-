"""Звук сцен 6–7 (u05): клуб → стакан делает шажок и чокается → ладонь ложится на колено → моргание, всё глохнет → чужой мужик. python zvuk_u05.py выход.wav (нужна ZAP)"""
import os, sys, numpy as np, subprocess
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from zvuk11 import rec, niz, fil, krai, db, R, vmeste
D = 9.5
A1, A2, A3, ZAK, OTK, LIC = 2.10, 3.72, 5.46, 7.52, 7.80, 8.10
SH0, SH1, KOL = 2.62, 3.16, A2 + 1.18
n = int(D * R)
kl, o = np.zeros((n + R, 2)), np.zeros((n + R, 2))
def put(b, t, x, g, pan=0.0):
    i = int(t * R); m = min(len(x), len(b) - i); a = (pan + 1) * np.pi / 4
    b[i:i + m, 0] += x[:m] * db(g) * np.cos(a) * 1.41; b[i:i + m, 1] += x[:m] * db(g) * np.sin(a) * 1.41
def zvon(f, d=0.09, dl=0.35):
    t = np.arange(int(dl * R)) / R
    x = sum(a * np.sin(2 * np.pi * f * k * t) * np.exp(-t / (d / k ** 0.7)) for k, a in ((1, 1), (1.53, .6), (2.27, .45), (3.4, .2)))
    return krai(x * (1 - np.exp(-t / 0.0006)), 0.0005, 0.05)
# тот же клуб, что в сценах 4–5: такт продолжается
for num, a, g, p in (("3515", 20.5, -24, -0.3), ("0480", 16.1, -27, 0.35)):
    put(kl, 0, fil(rec(num, a, a + 9.9), 120, 1100), g, p)
b = 0.46
for i in range(21):
    put(kl, 0.16 + i * b, niz(92, 44, 0.30, 0.08), -11)
    put(kl, 0.16 + i * b + b / 2, fil(niz(180, 90, 0.10, 0.03), 80, 700), -20)
s = np.arange(len(kl)) / R  # к руке на колене клуб уходит, на закрытых веках почти тишина, с чужим лицом возвращается громче
kl *= db(2.5) * np.interp(s, [0, A1 - .02, A1 + .03, A2 - .02, A2 + .05, KOL, KOL + .1, ZAK, ZAK + .08, OTK - .02, OTK + .06, LIC, LIC + .25, 10], [0.62, 0.62, 0.55, 0.55, 0.42, 0.34, 0.22, 0.20, 0.03, 0.03, 0.34, 0.45, 0.95, 0.95])[:, None]
for t, f, g in ((0.5, 3300, -29), (1.3, 3700, -31), (SH0 + .1, 3500, -29), (SH1 + .20, 3900, -27), (SH1 + .34, 3300, -30)):  # лёд
    put(o, t, zvon(f), g, -0.2)
put(o, SH0, fil(rec("0616", 0.6, 1.2, 0.80, None, None, 0.08, 0.14), 180, 1500), -20, 0.05)  # донышко по столу
put(o, SH1, vmeste((zvon(2350, 0.30, 1.1), 0, 0), (zvon(3120, 0.22, 0.9), -5, 0.004), (niz(300, 180, 0.05, 0.015), -8, 0)), -13, -0.05)  # чокнулись
# рука идёт к колену: ткань рукава, потом мягкий хлопок ладони по брюкам
put(o, A2 + 0.22, rec("0493", 0.42, 0.95, 0.70, 80, 2200, 0.14, 0.30), -20, 0.25)
put(o, KOL, vmeste((niz(140, 70, 0.16, 0.05), 0, 0), (rec("0493", 7.40, 7.72, 0.80, 80, 2600, fo=0.14), -3, 0)), -12.5, 0.12)
for t in (A3 + 0.35, A3 + 1.15):  # палец по ткани
    put(o, t, rec("0493", 0.42, 0.95, 1.25, 400, 3600, 0.16, 0.30), -30, 0.12)
for i, t in enumerate((5.60, 6.46, 7.32)):  # сердце
    put(o, t, niz(74, 40, 0.22, 0.06), -12.5 + i), put(o, t + 0.17, niz(66, 38, 0.20, 0.05), -16 + i)
# веки: вниз глухо, открылись — короткий вдох зала; рывок взгляда вверх
put(o, ZAK, vmeste((niz(96, 34, 0.34, 0.10), 0, 0), (rec("0493", 0.42, 0.95, 0.60, 60, 900, 0.03, 0.2), -6, 0)), -13)
put(o, LIC - 0.04, rec("0493", 0.42, 0.95, 0.95, 120, 3000, 0.14, 0.14), -15, 0.0)
put(o, LIC + 0.22, vmeste((niz(110, 36, 0.70, 0.18), 0, 0), (zvon(620, 0.35, 0.9), -20, 0)), -9.5)
x = (kl + o)[:n]
if "STYK" not in os.environ:  # STYK=1: дальше сразу идёт сцена 8, хвост не гасить
    x[-int(.08 * R):] *= np.linspace(1, 0, int(.08 * R))[:, None]
pk = float(abs(x).max())
if pk > 0.86: x = np.tanh(x / pk * 1.15) / np.tanh(1.15) * 0.86
p = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "f32le", "-ar", str(R), "-ac", "2", "-i", "-", sys.argv[1]], stdin=subprocess.PIPE); p.communicate(x.astype("f4").tobytes())
print("пик", round(pk, 2))
for a, b_ in ((0, A1), (A1, A2), (A2, A3), (A3, ZAK), (ZAK, OTK), (OTK, D)):
    q = x[int(a * R):int(b_ * R)]; print(a, b_, "дБ", round(20 * np.log10(np.sqrt((q ** 2).mean()) + 1e-9), 1), "пик", round(20 * np.log10(abs(q).max()), 1))

"""Звук сцены 8 в новом виде (s06): замах и удар → стакан ползёт по столу к краю → мотор и педаль → звон об пол, клуб обрывается. python zvuk_s06.py выход.wav (нужна ZAP)"""
import os, sys, numpy as np, subprocess
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from zvuk11 import rec, niz, fil, krai, db, R, vmeste
from klub14zv import takt, gluho
D, GROM = 3.80, 0.95
UD, B1, LOK, KRAI, B2, NAZH, B3, OB = 0.56, 1.02, 1.18, 1.70, 2.24, 2.62, 3.14, 3.30
n = int(D * R)
kl, o = np.zeros((n + R, 2)), np.zeros((n + R, 2))
r = np.random.default_rng(5)
def put(b, t, x, g, pan=0.0):
    i = int(t * R); m = min(len(x), len(b) - i); a = (pan + 1) * np.pi / 4
    b[i:i + m, 0] += x[:m] * db(g) * np.cos(a) * 1.41; b[i:i + m, 1] += x[:m] * db(g) * np.sin(a) * 1.41
def zvon(f, d=0.09, dl=0.35):
    t = np.arange(int(dl * R)) / R
    x = sum(a * np.sin(2 * np.pi * f * k * t) * np.exp(-t / (d / k ** 0.7)) for k, a in ((1, 1), (1.53, .6), (2.27, .45), (3.4, .2)))
    return krai(x * (1 - np.exp(-t / 0.0006)), 0.0005, 0.05)
def shum(dl, d, lo, hi):
    t = np.arange(int(dl * R)) / R
    return krai(fil(r.normal(size=len(t)) * np.exp(-t / d), lo, hi), 0.0004, 0.03)
# клуб с того же места, где кончились сцены 6–7
for num, a, g, p in (("3515", 30.0, -24, -0.3), ("0480", 25.6, -27, 0.35)):
    put(kl, 0, fil(rec(num, a, a + 4.2), 120, 1100), g, p)
kl += takt(D, 0.10, 40)
s = np.arange(len(kl)) / R  # после удара клуб глохнет, на педали его нет, на звоне обрывается
kl = gluho(kl, np.interp(s, [0, UD - .02, UD + .03, B1, B2, 9], [0, 0, 1, 1, 0.7, 0.4]))
kl *= db(2.5) * np.interp(s, [0, UD - .02, UD + .03, B1, LOK, B2 - .02, B2 + .03, B3, B3 + .03, OB, OB + .01, 9], [0.95, 0.95, 0.30, 0.34, 0.45, 0.45, 0.06, 0.06, 0.45, 0.45, 0.0, 0.0])[:, None]
# замах, удар, кресло скрипнуло
put(o, 0.12, rec("0493", 0.42, 0.95, 0.95, 120, 3200, 0.10, 0.20), -19, 0.35)
put(o, 0.38, krai(fil(r.normal(size=int(0.20 * R)) * np.hanning(int(0.20 * R)) ** 2, 300, 2600), 0.02, 0.03), -17, 0.25)
put(o, UD, vmeste((niz(150, 42, 0.42, 0.09), 0, 0), (rec("0320", 0.13, 0.36, 0.70, None, 5200), -1, 0), (rec("0054", 2.27, 2.55, 0.8), -6, 0.004), (shum(0.06, 0.012, 500, 5000), -10, 0)), -4.5, 0.05)
put(o, UD + 0.16, vmeste((niz(110, 56, 0.26, 0.07), 0, 0), (rec("0493", 7.40, 7.72, 0.62, 60, 2000, fo=0.14), 0, 0)), -13, -0.3)
# ладонь хлопает по столу, стакан ползёт к краю, лёд звенит, донышко качнулось
put(o, LOK - 0.02, vmeste((niz(170, 74, 0.20, 0.05), 0, 0), (rec("0320", 0.13, 0.36, 0.9, None, 4200), -4, 0)), -9, -0.1)
put(o, LOK, rec("0616", 0.6, 1.2, 0.95, 160, 2600, 0.03, 0.22), -13, 0.05)
for t, f, g in ((LOK + .03, 3300, -20), (LOK + .13, 3800, -23), (LOK + .30, 3500, -25), (KRAI + .02, 2900, -19), (KRAI + .22, 3600, -25), (B2 - .16, 3250, -23)):
    put(o, t, zvon(f), g, 0.1)
put(o, KRAI + 0.05, rec("0616", 0.6, 1.2, 0.70, 140, 1800, 0.10, 0.20), -18, 0.1)
# та же педаль и тот же мотор, что в первой части
put(o, B2, fil(rec("0505", 26.0, 27.0), 40, 1300), -21)
put(o, NAZH, vmeste((rec("0091", 2.27, 2.55, 1.1), -5, 0), (rec("0054", 2.27, 2.55, 0.7), 0, 0), (niz(140, 60, 0.20, 0.05), 0, 0)), -9, -0.1)
g = rec("0600", 1.0, 1.0 + (B3 - B2 + 0.25), 0.95, 50, 5000, 0.10, 0.05)
put(o, B2 + 0.10, g * np.interp(np.arange(len(g)) / R, [0, NAZH - B2 - .10, NAZH - B2 + .12, 1.0], [0.18, 0.28, 1.0, 1.1]), -9)
# об пол
kr = [(shum(0.50, 0.050, 1800, 11000), 0, 0), (shum(0.10, 0.012, 300, 6000), 1, 0), (niz(210, 80, 0.12, 0.03), -4, 0)]
put(o, OB, vmeste(*kr), -7.5)
for i in range(46):
    t = 0.004 + 0.42 * r.random() ** 1.9
    put(o, OB + t, zvon(r.uniform(2600, 7600), r.uniform(0.02, 0.07), 0.25), -17 - 14 * t - r.uniform(0, 6), r.uniform(-0.6, 0.6))
x = (kl + o)[:n]
x[-int(.03 * R):] *= np.linspace(1, 0, int(.03 * R))[:, None]
pk = float(abs(x).max())
x = 0.93 * np.tanh(x * GROM / 0.93)  # тихое не трогаем, удар и звон прижимаем: общий уровень как в конце сцены 7
p = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "f32le", "-ar", str(R), "-ac", "2", "-i", "-", sys.argv[1]], stdin=subprocess.PIPE); p.communicate(x.astype("f4").tobytes())
print("пик", round(pk, 2))
for a, b_ in ((0, UD), (UD, B1), (B1, B2), (B2, NAZH), (NAZH, B3), (OB, D)):
    q = x[int(a * R):int(b_ * R)]; print(a, b_, "дБ", round(20 * np.log10(np.sqrt((q ** 2).mean()) + 1e-9), 1), "пик", round(20 * np.log10(abs(q).max()), 1))

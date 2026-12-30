"""Звук сцен 1–3 в новом виде (s00): клуб → отлёт → дождь, шаги и мотор → сумку бросает → два удара по рулю и гудок → зеркало → утро, тихо → пачки → пустая дорога.
python zvuk_s00.py выход.wav (нужна ZAP). STYK=1 — без затухания в конце, если дальше сразу сцена 4. Голоса нет."""
import os, sys, numpy as np, subprocess
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from zvuk11 import rec, niz, fil, krai, db, R, vmeste, zap
from klub14zv import takt, gluho
D = 473 / 30
O2, B1, B2, BM, B3, B3B, B4, C1, C2, C3 = 1.50, 3.28, 4.10, 5.26, 7.14, 9.10, 10.97, 12.15, 13.22, 14.22
VZG, POV, UD = 0.92, 5.98, 10.55
n = int(D * R)
kl, ul, o = (np.zeros((n + R, 2)) for _ in range(3))
r = np.random.default_rng(7)
def put(b, t, x, g, pan=0.0):
    i = int(t * R); m = min(len(x), len(b) - i); a = (pan + 1) * np.pi / 4
    b[i:i + m, 0] += x[:m] * db(g) * np.cos(a) * 1.41; b[i:i + m, 1] += x[:m] * db(g) * np.sin(a) * 1.41
def zvon(f, d=0.09):
    t = np.arange(int(0.35 * R)) / R
    x = sum(a * np.sin(2 * np.pi * f * k * t) * np.exp(-t / (d / k ** 0.7)) for k, a in ((1, 1), (1.53, .6), (2.27, .45), (3.4, .2)))
    return krai(x * (1 - np.exp(-t / 0.0006)), 0.0005, 0.05)
def shum(dl, lo, hi):
    return fil(r.normal(size=int(dl * R)), lo, hi)
def vzhuh(dl, lo, hi):
    m = int(dl * R)
    return krai(fil(r.normal(size=m) * np.hanning(m) ** 1.6, lo, hi), 0.01, 0.03) * 3
s = np.arange(n + R) / R
# клуб: гудит до отлёта, на отлёте шире, на улице обрывается
for num, a, g, p in (("3515", 8.0, -24, -0.3), ("0480", 3.6, -27, 0.35)):
    put(kl, 0, fil(rec(num, a, a + 3.6), 120, 1100), g, p)
kl += np.pad(takt(3.4, 0.06, 0), ((0, n + R - int(3.4 * R) - R), (0, 0)))
kl = gluho(kl, np.interp(s, [0, VZG - .05, VZG + .06, O2, O2 + .25], [0, 0, 1, 1, 0]))
kl *= db(2.5) * np.interp(s, [0, VZG - .05, VZG + .06, O2, O2 + .25, B1 - .02, B1 + .02, 99], [0.85, 0.85, 0.30, 0.30, 1.0, 1.0, 0, 0])[:, None]  # на взгляде клуб глохнет
for t, f, g in ((0.08, 3300, -23), (0.34, 3800, -26), (0.62, 3100, -24), (0.86, 3600, -23), (1.10, 3400, -30), (1.34, 3900, -34)):
    put(o, t, zvon(f), g, -0.25)
put(o, VZG, vmeste((niz(74, 34, 0.9, 0.22), 0, 0), (rec("1523", 2.36, 2.80, 0.62, None, 1400), -9, 0)), -10)  # он мёртв
put(o, O2 - 0.04, vzhuh(0.55, 250, 3200), -23, 0.3)
# дождь и мотор: снаружи, потом из салона
dozhd = shum(C1 - B1 + 0.1, 900, 9000)
put(ul, B1, dozhd, -37, -0.4), put(ul, B1, np.roll(dozhd, R // 3), -37, 0.4)
put(ul, B1, fil(shum(C1 - B1 + 0.1, 90, 600), None, 500), -33)
m = rec("0600", 1.0, 3.2, 0.95, 50, 5200, 0.02, 0.25)
put(ul, B1, m * np.interp(np.arange(len(m)) / R, [0, 0.3, 1.2, 2.2], [1.0, 1.0, 0.5, 0.25]), -13, 0.1)
for a, b, g in ((B2, B3, -17), (B3, B3B, -17), (B3B, B4, -14), (B4, C1, -18)):  # в салоне мотор глуше
    q = zap("0505")[int(26.0 * R):int((26.0 + b - a) * R)]
    put(ul, a, krai(fil(q / np.sqrt(np.mean(q * q) + 1e-12), 40, 700), 0.01, 0.01), g)
ul *= np.interp(s, [0, B2 - .01, B2 + .02, C1 - .02, C1 + .01, 99], [1, 1, 0.62, 0.62, 0, 0])[:, None]
for i in range(6):  # шаги по воде: первые рядом, дальше из-за стекла
    t = B1 + 0.07 + i * 0.5 / 1.55
    vn = t < B2
    put(o, t, vmeste((rec(("1588", "1589")[i % 2], 0.02, 0.26, 1.0 + 0.05 * (i % 3), None, 3600 if vn else 700), 0, 0), (krai(shum(0.16, 1200, 7000 if vn else 1800) * np.exp(-np.arange(int(0.16 * R)) / R / 0.04), 0.002, 0.03), -14, 0.01)), -15 - (0 if vn else 6) - 0.8 * i, -0.35 if vn else 0.0)
r2 = np.random.default_rng(3)  # капли по крыше в салоне
for t in np.sort(r2.uniform(B2 + 0.05, C1 - 0.1, 70)):
    put(o, t, krai(zvon(r2.uniform(900, 1900), 0.010), 0.0008, 0.03), -40 - r2.uniform(0, 6), r2.uniform(-0.6, 0.6))
# сумку бросает
put(o, BM + 0.04, vzhuh(0.40, 300, 3000), -25, -0.2)
put(o, POV - 0.16, rec("0616", 0.6, 1.2, 0.8, 140, 1700, 0.05, 0.20), -15, -0.2)
put(o, POV + 0.03, vmeste((niz(120, 52, 0.30, 0.08), 0, 0), (rec("0493", 7.40, 7.72, 0.62, 60, 2400, fo=0.14), 0, 0), (rec("0054", 2.27, 2.55, 0.9), -8, 0.02)), -9, 0.25)
put(o, POV + 0.22, rec("2213", 0.15, 0.6, 1.0), -17, 0.1)
put(o, POV + 0.62, rec("0493", 7.40, 7.72, 1.2, fo=0.12), -21, -0.1)
# кулак по рулю: глухой удар и короткий гудок
def gudok(dl):
    t = np.arange(int(dl * R)) / R
    x = sum(np.tanh(2.2 * np.sin(2 * np.pi * f * t)) for f in (415, 523))
    return krai(fil(x, 280, 3400), 0.012, 0.05)
put(o, B3 - 0.02, vzhuh(0.22, 500, 4200), -25, 0.2)
q = zap("0600")[int(1.0 * R):int((1.0 + UD - B3B) * R)]  # на крике мотор растёт к удару
put(o, B3B, krai(fil(q, 50, 1500), 0.05, 0.03) * np.linspace(0.3, 1.0, len(q)) ** 1.5, -16)
put(o, UD - 0.16, vzhuh(0.18, 300, 2600), -19, 0.2)
put(o, UD, vmeste((niz(150, 46, 0.34, 0.08), 0, 0), (rec("0320", 0.13, 0.36, 0.72, None, 4200), -2, 0), (rec("0054", 2.27, 2.55, 0.8), -7, 0.004)), -5.0)
put(o, UD + 0.01, gudok(0.42), -18, 0.05)
put(o, B4 - 0.03, vzhuh(0.28, 400, 4000), -22, -0.4)
# утро: вспышка, дальше почти тишина, капли и далёкий город
put(o, C1 - 0.02, vmeste((niz(66, 30, 1.1, 0.30), 0, 0), (krai(shum(0.9, 300, 5200) * np.exp(-np.arange(int(0.9 * R)) / R / 0.16), 0.004, 0.2), -8, 0)), -13)
put(o, C1, krai(fil(shum(D - C1, 70, 420), None, 380), 0.3, 0.02), -44)
for t, f in ((12.79, 1250), (13.19, 1420), (14.55, 1180), (15.22, 1360)):
    put(o, t, krai(zvon(f, 0.03), 0.001, 0.05), -33, 0.3)
put(o, C2 - 0.02, vzhuh(0.24, 500, 4600), -25, 0.2)
put(o, C2 + 0.12, rec("2213", 0.15, 0.6, 1.1), -19)
put(o, C3 + 0.02, niz(58, 28, 1.3, 0.40), -13)  # «друга нет»
x = (kl + ul + o)[:n]
if not os.environ.get("STYK"):
    x[-int(.25 * R):] *= np.linspace(1, 0, int(.25 * R))[:, None]
pk = float(abs(x).max())
x = 0.93 * np.tanh(x * 0.95 / 0.93)
p = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "f32le", "-ar", str(R), "-ac", "2", "-i", "-", sys.argv[1]], stdin=subprocess.PIPE); p.communicate(x.astype("f4").tobytes())
print("пик", round(pk, 2))
for a, b_ in ((0, VZG), (O2, B1), (B1, B2), (B2, B3), (B3, B3B), (B3B, B4), (B4, C1), (C1, C2), (C2, C3), (C3, D)):
    q = x[int(a * R):int(b_ * R)]; print(a, b_, "дБ", round(20 * np.log10(np.sqrt((q ** 2).mean()) + 1e-9), 1), "пик", round(20 * np.log10(abs(q).max()), 1))

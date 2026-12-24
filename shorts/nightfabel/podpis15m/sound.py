"""Звук рисованной версии: 15 секунд, шумы по кадрам и негромкий ритм.

Из чего собраны шумы, ритм и сведение — в ../podpis15/sound.py, здесь новые места и новые звуки.

python sound.py выход.wav [голос.wav]     SND — папка с 0164.wav и 0785.wav (BigSoundBank, CC0)
"""
import importlib.util, os, sys
import numpy as np

_p = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "podpis15", "sound.py")
_s = importlib.util.spec_from_file_location("base15", _p)
B = importlib.util.module_from_spec(_s)
_s.loader.exec_module(B)
R, FPS, q = B.R, B.FPS, B.q
unit, soft, band, noise, tt, lay, thud, modes, burst, whoosh, db = B.unit, B.soft, B.band, B.noise, B.tt, B.lay, B.thud, B.modes, B.burst, B.whoosh, B.db
stamp, clip_, soil, tractor, moo, clack, cup, crash, pencil, slap, put, pitch, rec = B.stamp, B.clip_, B.soil, B.tractor, B.moo, B.clack, B.cup, B.crash, B.pencil, B.slap, B.put, B.pitch, B.rec


# ------------------------------------------------------------- новые звуки
def horn(d=0.17, f=392):
    """Гудок трактора: две ноты, сипло."""
    t = tt(d)
    x = sum(np.sign(np.sin(2 * np.pi * f * k * t)) * g for k, g in ((1, 1), (1.26, 0.8)))
    return unit(soft(band(x, 260, 3200), 0.006, 0.03))


def slurp(d=0.30):
    """Язык по стене: мокрый шум, который едет вверх и чавкает."""
    n, k = noise(d), np.linspace(0, 1, int(R * d))
    o = np.zeros_like(n)
    for i, f in enumerate(np.geomspace(330, 1700, 9)):
        o += band(n, f * 0.86, f * 1.16) * np.clip(1 - np.abs(k * 8 - i), 0, 1)
    o *= 0.55 + 0.45 * np.sin(2 * np.pi * (15 + 12 * k) * tt(d)[: len(k)]) ** 2
    return unit(o * np.sin(np.pi * k) ** 0.6)


def hop(p=1.0):
    """Домик скачет: мягкий прыг с тоном вверх."""
    t = tt(0.16)
    f = 240 * p * (1 + 0.9 * t / 0.16)
    return lay((unit(np.sin(2 * np.pi * np.cumsum(f) / R) * np.exp(-t / 0.05)), 0, 0), (thud(150 * p, 70 * p, 0.12, 0.014), -3, 0))


def pop(p=1.0):
    t = tt(0.10)
    return unit(soft(np.sin(2 * np.pi * np.cumsum(420 * p + 900 * p * (t / 0.1) ** 0.6) / R) * np.exp(-t / 0.028), 0.001))


def punch(p=1.0):
    return lay((thud(170 * p, 44 * p, 0.36, 0.035), 0, 0), (burst(0.09, 260, 3800, 0.016), -5, 0), (burst(0.03, 2500, 9500, 0.005), -11, 0))


def shatter(d=0.5, n=34):
    """Осколки картинки: сухая россыпь."""
    P = [(burst(0.20, 1400, 9000, 0.045), -3, 0)]
    for s in np.sort(q.exponential(0.11, n)):
        if s < d:
            P.append((clip_(q.uniform(0.55, 1.35)), -9 - 22 * s - q.uniform(0, 7), s))
    return unit(lay(*P))


def marker(d):
    """Маркер по кругу: скрип и шорох."""
    t = tt(d)
    v = np.sin(np.pi * np.clip(t / d, 0, 1)) ** 0.5
    x = band(noise(d), 1100, 5200) * (0.5 + 0.5 * np.sin(2 * np.pi * 63 * t) ** 2)
    return unit(x * v)


# ------------------------------------------------------------- по кадрам
def effects():
    page, paper = unit(rec("0164.wav")), rec("0785.wav")
    cut = lambda a, d, lo=350, hi=5400, i=0.03, o=0.08: soft(unit(band(paper[int(a * R) : int((a + d) * R)], lo, hi)), i, o)
    # роспись, печать, капли, перо отлетает
    put(pencil(0.42, lambda t: np.abs(np.sin(2 * np.pi * 4.6 * t + 0.4)) ** 1.5), 0, -19, 0.05)
    put(whoosh(0.18, 500, 2600, 0.88), 11.6, -15, -0.05)
    put(stamp(0.90), 17, -2.0, 0, -10)
    for f, g, p in ((18.6, -26, 1.0), (19.8, -27, 1.12), (21.3, -30, 0.95)):
        put(clip_(p), f, g, q.uniform(-0.6, 0.6))
    put(whoosh(0.26, 600, 1500, 0.35), 20.5, -25, 0.4)
    # маркер обводит, лист уносят
    put(whoosh(0.20, 500, 1300, 0.7), 28, -23, 0.35)
    put(clack(1.15), 33.8, -19, -0.2)
    put(marker(0.27), 34.2, -17.5, 0)
    put(whoosh(0.16, 500, 1400, 0.4), 42, -25, 0.4)
    put(whoosh(0.32, 420, 2100, 0.75), 45.6, -15, -0.1)
    put(cut(3.1, 0.30), 46.5, -20, 0)
    # три полосы влетают
    for i, (f, p, g) in enumerate(((53.5, 1.06, -8), (56, 0.98, -7), (58.5, 0.88, -5))):
        put(whoosh(0.15, 700, 2000, 0.85), f - 4.4, -19, (-0.5, 0.5, 0)[i])
        put(slap(), f, g, (-0.25, 0.25, 0)[i], -12)
        put(clack(0.8 - 0.1 * i), f, g - 9, (-0.25, 0.25, 0)[i])
    # лупа: корова, танк, трактор, нырок
    put(whoosh(0.20, 420, 1000, 0.6), 62, -23, 0.3)
    for f, p in ((68, 1.0), (78, 1.12), (86, 1.25)):
        put(modes([1480 * p, 2960 * p, 4460 * p], [0.10, 0.06, 0.03]), f, -27, 0.1)
        put(whoosh(0.15, 500, 1200, 0.5), f - 4.5, -26, -0.2)
    put(whoosh(0.24, 420, 3000, 0.88), 88.2, -14, 0)
    # теплицы: мотор ближе, гудок, домик отдёрнули
    n = tractor(0.98, 13, 18)
    n *= np.interp(np.linspace(0, 1, len(n)), [0, 0.45, 0.62, 1], [0.35, 1, 1, 0.25])
    put(n, 91, -16.5, 0.05)
    put(horn(0.10), 98.3, -20, 0.25)
    put(horn(0.17), 102.2, -18.5, 0.1)
    put(whoosh(0.18, 500, 2200, 0.5), 104.5, -16, 0)
    # рывок вниз, часть: шлагбаум, башня, выстрел
    put(whoosh(0.20, 2200, 420, 0.55), 117, -13.5, 0)
    put(lay((modes([700, 1260, 2310, 3650], [0.05, 0.04, 0.03, 0.02]), 0, 0), (thud(240, 110, 0.10), -3, 0)), 131, -10, -0.15)
    t = tt(0.30)
    put(unit(np.sin(2 * np.pi * np.cumsum(210 + 60 * t / 0.30) / R) * (0.6 + 0.4 * np.sign(np.sin(2 * np.pi * 34 * t))) * np.hanning(len(t))), 131.5, -30, 0.2)
    # прицел слетается на домик, щёлкает и мигает
    put(whoosh(0.14, 2600, 700, 0.8), 132, -22, 0)
    put(clack(1.3), 136, -16, 0)
    for f in (139, 140, 141):
        put(modes([1760, 3520], [0.030, 0.015]), f, -22, 0, -16)
    put(lay((thud(260, 52, 0.40, 0.040), 0, 0), (burst(0.34, 150, 2600, 0.060), -5, 0), (burst(0.05, 1800, 9000, 0.007), -9, 0)), 142, -4.5, 0.1, -9)
    put(whoosh(0.24, 1600, 500, 0.3), 143, -20, -0.3)
    # рывок вниз, ферма: домик на траву, мычание, язык
    put(whoosh(0.20, 2200, 420, 0.55), 147, -13.5, 0)
    put(soil(1.15), 157, -10, -0.2, -12)
    put(moo(0.52), 161.6, -17.5, 0.1, -14)
    put(slurp(0.30), 166.2, -20, -0.15, -18)
    put(whoosh(0.22, 450, 2000, 0.6), 173, -19, -0.2)
    # снова три полосы, домик скачет, вопрос
    for i, f in enumerate((179, 180.5, 182)):
        put(whoosh(0.12, 700, 2000, 0.85), f - 3.6, -24, (-0.5, 0.5, 0)[i])
        put(slap(), f, -18, (-0.25, 0.25, 0)[i], -14)
    for i, f in enumerate((181.5, 188, 194.5)):
        put(hop((1.0, 1.19, 1.41)[i]), f, (-16, -13, -12)[i], (-0.1, -0.2, 0)[i], -13)
    put(pop(0.9), 183, -17, 0.35)
    # картинка трещит, кулак проходит насквозь
    for i, f in enumerate(np.cumsum([198, 1.6, 1.4, 1.2, 1.0, 0.8, 0.7, 0.5, 0.4])):
        put(lay((burst(0.05, 1800, 9500, 0.007), 0, 0), (modes([2100 * q.uniform(0.8, 1.2), 3900, 5600], [0.020, 0.012, 0.008], det=0.05), -4, 0)), f, -21 + 0.9 * i, q.uniform(-0.6, 0.6), -13)
    put(whoosh(0.16, 500, 2600, 0.92), 201.4, -14)
    put(punch(1.0), 206, -3.0, 0, -9)
    put(shatter(), 206.3, -11.5, 0, -10)
    for f, p, g in ((215, 1.25, -11), (220, 1.18, -11), (229, 1.08, -9)):
        put(punch(p), f, g, 0, -13)
    for f, p, g in ((236, 1.0, -7.5), (247, 0.93, -7), (257, 0.86, -6)):
        put(whoosh(0.09, 700, 2600, 0.85), f - 2.6, -20)
        put(clack(p), f, g, 0, -10)
        put(punch(p * 1.1), f, g - 4, 0, -13)
    k, f = 0, 238.75
    while f < 266:
        if min(abs(f - g) for g in (247, 257)) > 1.2:
            put(modes([(2350, 1880)[k % 2], (3900, 3300)[k % 2]], [0.011, 0.007]), f, -20 + 3 * (f - 238) / 28, (-0.25, 0.25)[k % 2], -12)
        f += 2.75
        k += 1
    # кулак по домику, окошко летит в камеру
    put(whoosh(0.22, 300, 2600, 0.94), 266.8, -11)
    put(crash(), 273, -2.5, 0, -10)
    put(punch(0.82), 273, -5, 0, -10)
    put(whoosh(0.26, 500, 2400, 0.9), 275.4, -15)
    # недели: листы, чашки, записки
    for i in range(23):
        put(pitch(page, q.uniform(0.95, 1.35)), 286 + 3.35 * i - 1, -22.5 - 3 * (i % 2) + q.uniform(-1, 1), (-0.45, 0.45)[i % 2] * q.uniform(0.4, 1), -16)
    for i in range(8):
        put(cup((1.0, 0.92, 1.06, 0.97, 1.1, 0.9, 1.03, 0.95)[i]), 291 + 9 * i, -21, (-0.5, 0.5, -0.3, 0.3, -0.6, 0.6, -0.4, 0.4)[i], -13)
    # отдел: шесть печатей, рук всё больше
    for i, f in enumerate((364, 371.5, 379, 387, 395, 403)):
        put(cut(3.1 + 0.2 * i, 0.19, 300, 5200), f, -24, (0.1, -0.1)[i % 2], None)
    for i, (f, p) in enumerate(((369, 1.18), (376, 1.08), (384, 1.20), (392, 1.06), (400, 0.98), (408, 0.88))):
        put(whoosh(0.10, 600, 1800, 0.85), f - 3, -24, (-0.4, 0.4)[i % 2])
        put(stamp(p), f, (-9, -8.5, -8, -7, -6, -4.5)[i], 0, -11)
        for j in range(i * 2):  # отстающие столы
            put(stamp(p * q.uniform(1.1, 1.5)), f + q.uniform(-0.8, 1.6), -19 - q.uniform(0, 4) + 0.6 * i, q.uniform(-0.9, 0.9), -12)
    # папка летит, падает, открывается, перо касается строки
    put(whoosh(0.30, 380, 2300, 0.55), 406.6, -13)
    put(whoosh(0.26, 1500, 420, 0.75), 414, -18)
    put(lay((burst(0.07, 260, 2600, 0.013), 0, 0), (thud(140, 58, 0.24), -1, 0), (burst(0.12, 1500, 6000, 0.03), -14, 0.004)), 422, -4, 0, -10)
    put(pitch(page, 0.72), 424.8, -11, -0.2, -13)
    put(cut(8.0, 0.36, 500, 6500, 0.05, 0.15), 427.5, -23, -0.3)
    put(whoosh(0.30, 380, 900, 0.5), 434, -25, 0.4)
    put(whoosh(0.56, 260, 3600, 0.94), 433.4, -21.5, 0)  # нарастает к первому слову следующего круга
    put(modes([1500, 2600, 4200], [0.010, 0.007, 0.005]), 448.8, -20, 0.05)


_groove, _tension = B.groove, B.tension


def groove(a, b, *r):
    """Ритм до кулака и от окна до папки."""
    _groove(*{(17, 186): (17, 204), (282, 409): (283, 409)}[(a, b)], *r)


B.effects, B.groove, B.tension = effects, groove, lambda a, b: _tension(209, 265)

if __name__ == "__main__":
    out, voice = sys.argv[1], (sys.argv[2] if len(sys.argv) > 2 else None)
    v, s, m = B.master(voice)
    x = v + s + m
    for _ in range(3):
        i, p = B.loud(x)
        x = B.limit(x * db((-15.0 if voice else -18.0) - i))
    B.write(out, x)
    print("громкость %.1f LUFS, пик %.1f dBTP" % B.loud(x))
    if os.getenv("PARTS"):
        for n, y in (("v", v), ("s", s), ("m", m)):
            B.write(f"{os.environ['PARTS']}_{n}.wav", y)

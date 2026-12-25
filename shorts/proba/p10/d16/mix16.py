#!/usr/bin/env python3
"""«Духless» v16 (d16, 06.12): звук черновика 2:05 по плану dlx8/сценарий-v16-06.12.md, раздел «Звук».
  python3 d16/mix16.py <выход.wav> [--voice <голос.wav>] [--nomusic]
- Время событий — по плану (d16/plan.js). Если голос записан (d16/vo16.js), план пересчитывается во время голоса
  так же, как картинка (DV.toPlan: опоры — начала и концы строк), поэтому звук встаёт сам.
- Голос — один файл на всё время ролика (васян + Макс из фильма, склейка d16/vo_join16.py). Без него — черновик без голоса.
- Музыка — свои треки Eleven Music, уже оплачены: music/nics-raw.mp3 (тёмный синтвейв 112 BPM), music/v14-raw.mp3 (тёмный эмбиент).
  Мусоровоз — гул; «недавно…» — остановка плёнки и перемотка; удар на стоп перемотки (К6→К7) — грув с сильной доли;
  рубильник (К17) — музыка гаснет, касса в тишине; VIP — грув снова; Юля и больница — грув глохнет, в туалете — «через стену»;
  голос Макса (К42) — тишина; «все разом хотят обратно» (К44) — удар трека и пульс вступления; К55 — гудки,
  «абонент недоступен» и отчётливый выстрел из пистолета за кадром, потом тишина; конец — дождь, бак, мусоровоз,
  тишина после «никто ничего не хочет» (К65); на «Буду» — пульс, на «Духless» — грув с удара.
- Звуки событий — синтез (без чужих сэмплов). Громкость −14 LUFS, пик не выше −1 дБ."""
import json, os, subprocess, sys
import numpy as np
from scipy.signal import butter, sosfilt

SR = 48000
HERE = os.path.dirname(os.path.abspath(__file__)); SHORTS = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
args = sys.argv[1:]; OUT = args[0]; NOMUS = '--nomusic' in args
VOICE = args[args.index('--voice') + 1] if '--voice' in args else None
rng = np.random.default_rng(16)


def jsvar(p):
    s = open(p, encoding='utf-8').read(); s = s[s.index('=') + 1:].strip().rstrip(';').strip()
    return None if s == 'null' else json.loads(s)


P = jsvar(os.path.join(HERE, 'plan.js')); V = jsvar(os.path.join(HERE, 'vo16.js'))
END = max(s['b'] for s in P['shots'])
ANC = [(0.0, 0.0)]
if V:
    for i, l in enumerate(P['lines']):
        if i < len(V['lines']) and V['lines'][i]: r = V['lines'][i]; ANC += [(r['a'], l['a']), (r['b'], l['b'])]
    ANC.append((V['dur'], END + .4)); DUR = V['dur']
else:
    DUR = END + .4
ANC = np.array(ANC)
R = (lambda tp: float(np.interp(tp, ANC[:, 1], ANC[:, 0]))) if V else (lambda tp: float(tp))
N = int(round(DUR * 30)) * SR // 30
LINES = [(V['lines'][i]['a'], V['lines'][i]['b']) if V else (l['a'], l['b']) for i, l in enumerate(P['lines'])]
WORDS = V['words'] if V else P['words']
SHOT = {s['k']: (s['a'], s['b']) for s in P['shots']}


def word(li, q, n=0):  # время слова строки li (по голосу, если он есть)
    k = 0
    for w in WORDS:
        if w.get('li') == li and w['w'].lower().strip('«»"—.,:;!?…').startswith(q):
            if k == n: return w['a'], w['b']
            k += 1
    raise SystemExit(f'нет слова {q} в строке {li}')


# ---------------- основа ----------------
def T(d): return np.arange(int(d * SR)) / SR
def nz(d): return rng.standard_normal(int(d * SR))
def norm(x, a=1.0):
    m = np.abs(x).max(); return a * x / m if m > 0 else x
def _sos(kind, f): return butter(2, f, btype=kind, fs=SR, output='sos')
def lp(x, f): return sosfilt(_sos('low', min(f, SR / 2.2)), x, axis=0)
def hp(x, f): return sosfilt(_sos('high', f), x, axis=0)
def bp(x, lo, hi): return sosfilt(_sos('band', [lo, min(hi, SR / 2.2)]), x, axis=0)
def edge(x, a=.004, b=.03):
    n = len(x); e = np.ones(n); ka, kb = max(1, int(a * SR)), max(1, int(b * SR))
    e[:ka] = np.linspace(0, 1, min(ka, n))[:min(ka, n)]; e[-kb:] *= np.linspace(1, 0, min(kb, n))[-min(kb, n):]
    return x * (e if x.ndim == 1 else e[:, None])
def sweep(f0, f1, d, curve=1.0):
    t = T(d); k = (t / d) ** curve; return 2 * np.pi * np.cumsum(f0 + (f1 - f0) * k) / SR
def st(y, pan=0.0):
    if y.ndim == 2: return y
    l, r = np.cos((pan + 1) * np.pi / 4), np.sin((pan + 1) * np.pi / 4); return np.stack([y * l * 1.414, y * r * 1.414], 1)
def put(mix, y, t, g=1.0, pan=0.0):
    y = st(y, pan); i = int(round(t * SR))
    if i < 0: y = y[-i:]; i = 0
    n = min(len(y), len(mix) - i)
    if n > 0: mix[i:i + n] += (y[:n] * g).astype(mix.dtype)
def load(p, ss=0.0, dur=None):
    cmd = ['ffmpeg', '-v', 'error', '-ss', f'{ss:.4f}', '-i', p] + (['-t', f'{dur:.4f}'] if dur else []) + ['-ac', '2', '-ar', str(SR), '-f', 'f32le', '-']
    return np.frombuffer(subprocess.run(cmd, capture_output=True, check=True).stdout, np.float32).reshape(-1, 2).astype(np.float64)
def lufs(x):
    p = subprocess.run(['ffmpeg', '-hide_banner', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '-', '-af', 'ebur128', '-f', 'null', '-'],
                       input=np.asarray(x, np.float32).tobytes(), capture_output=True)
    for l in p.stderr.decode().splitlines()[::-1]:
        if l.strip().startswith('I:'): return float(l.split()[1])
    return -70.0
def gain_to(x, t): return x * 10 ** ((t - lufs(x)) / 20)
def room(y, mix=.25, dec=.4, lo=300, hi=6000):
    y = st(y); n = int(dec * SR); ir = bp(rng.standard_normal(n), lo, hi) * np.exp(-np.arange(n) / (n / 5)); ir /= np.abs(ir).sum() / 6
    L = len(y) + n; F = np.fft.rfft(ir, L); wet = np.stack([np.fft.irfft(np.fft.rfft(y[:, c], L) * F, L) for c in range(2)], 1)
    out = np.zeros((L, 2)); out[:len(y)] += y * (1 - mix); out += wet * mix; return out
def env(points, n):  # [(t, v)] → огибающая длины n
    t = np.arange(n) / SR; return np.interp(t, [p[0] for p in points], [p[1] for p in points])


# ---------------- звуки (синтез) ----------------
def boom(d=1.2, f0=75, f1=34, a=1.0, snap=.35):
    t = T(d); y = np.sin(2 * np.pi * np.cumsum(f1 + (f0 - f1) * np.exp(-t / .14)) / SR) * np.exp(-t / .4) * np.minimum(1, t / .003)
    cl = bp(rng.standard_normal(len(t)), 300, 5000) * np.exp(-t / .012); return a * (norm(y) + snap * norm(cl))
def thud(a=.5, f=62, tau=.07):
    t = T(.45); y = np.sin(2 * np.pi * np.cumsum(f + 95 * np.exp(-t / .02)) / SR) * np.exp(-t / tau) + .3 * bp(rng.standard_normal(len(t)), 300, 2500) * np.exp(-t / .012)
    return a * norm(y)
def whoosh(d=.35, lo=300, hi=5000, a=1.0):
    m = int(d * SR); x = rng.standard_normal(m); fq = np.fft.rfftfreq(m, 1 / SR); X = np.fft.rfft(x); out = np.zeros(m); seg = 12; ln = m // seg
    for j in range(seg):
        c = lo * (hi / lo) ** (j / (seg - 1)); w = np.exp(-.5 * ((np.log(fq + 1) - np.log(c)) / .5) ** 2); y = np.fft.irfft(X * w, m); out[j * ln:(j + 1) * ln] = y[j * ln:(j + 1) * ln]
    u = np.linspace(0, 1, m); out *= np.sin(np.pi * np.clip(u / .7, 0, 1) * .5) * np.clip((1 - u) / .3, 0, 1); return a * norm(lp(out, 9000))
def click(d=.06, lo=2000, hi=9000, a=.5, tau=.004):
    t = T(d); return a * norm(bp(rng.standard_normal(len(t)), lo, hi) * np.exp(-t / tau))
def partials(fs, d, taus, amps, a=.5, att=.001):
    t = T(d); y = sum(am * np.sin(2 * np.pi * f * t + rng.random() * 6) * np.exp(-t / ta) for f, ta, am in zip(fs, taus, amps)); return a * norm(y * np.minimum(1, t / att))
def metal(f=180, d=.9, a=.6):  # неровный металлический удар (пресс, крышка бака)
    r = [1, 2.37, 3.81, 5.62, 7.9, 10.3]; y = partials([f * k for k in r], d, [.5, .3, .2, .14, .09, .06], [1, .7, .55, .4, .3, .2], 1)
    return a * norm(y + .6 * thud(1, f * .4, .09)[:len(y)] if len(y) <= int(.45 * SR) else y + .6 * np.pad(thud(1, f * .4, .09), (0, len(y) - int(.45 * SR))))
def crackle(d, rate=30, lo=1500, hi=9000, a=.3, decay=None):
    y = np.zeros(int(d * SR)); n = max(1, int(d * rate))
    for k in range(n):
        tt = rng.random() * d if decay is None else -decay * np.log(1 - rng.random() * (1 - np.exp(-d / decay)))
        j = int(tt * SR); m = int(.006 * SR)
        if j + m < len(y): y[j:j + m] += bp(rng.standard_normal(m), lo, hi) * np.exp(-np.arange(m) / (m / 6)) * (.3 + rng.random())
    return a * norm(y)
def rustle(d, a=.25, lo=2500, hi=9000):  # пакеты, плёнка: хруст полиэтилена
    t = T(d); x = bp(rng.standard_normal(len(t)), lo, hi); m = np.abs(lp(rng.standard_normal(len(t)), 30)); m = (m / m.max()) ** 2.5
    return a * norm(x * m * np.sin(np.pi * t / d) ** .5)
def hum(d, f=50, a=.1, whine=None, hiss=.15):
    t = T(d); y = sum(np.sin(2 * np.pi * f * k * t) / k for k in (1, 2, 3, 4)) * .5
    if whine: y += .35 * np.sin(2 * np.pi * np.cumsum(whine * (1 + .01 * np.sin(2 * np.pi * .7 * t))) / SR)
    y += hiss * bp(rng.standard_normal(len(t)), 800, 6000); return a * norm(y) * np.minimum(1, t / .3) * np.minimum(1, (d - t) / .3)
def hyd(d=.7, f0=260, f1=470, a=.5):  # рывок гидравлики: вой насоса вверх, стон металла, шипение
    t = T(d); w = np.sin(sweep(f0, f1, d, .6)) + .4 * np.sin(2 * sweep(f0, f1, d, .6)); g = np.sin(sweep(70, 55, d)) * .8
    h = hp(rng.standard_normal(len(t)), 2500) * .25; e = np.minimum(1, t / .05) * np.minimum(1, (d - t) / .12)
    return a * norm((bp(w, 150, 3000) + g + h) * e)
def hiss(d=.6, a=.3, lo=2500):
    t = T(d); return a * norm(hp(rng.standard_normal(len(t)), lo) * np.minimum(1, t / .015) * np.exp(-t / (d / 2.5)))
def beeper(d, f=1080, a=.12, on=.45):
    t = T(d); g = ((t % (2 * on)) < on).astype(float); g = np.convolve(g, np.ones(240) / 240, 'same')
    y = np.sign(np.sin(2 * np.pi * f * t)) * .4 + np.sin(2 * np.pi * f * t); return a * norm(bp(y, 600, 4000) * g)
def coin_spin(d=1.3, a=.3):  # монета кружится и ложится
    t = T(d); r = 7 + 38 * (t / d) ** 2; ph = 2 * np.pi * np.cumsum(r) / SR; g = (.5 + .5 * np.cos(ph)) ** 6
    y = partials([3950, 5520, 7330], d, [d, d, d], [1, .6, .3], 1) * g * (1 - .4 * t / d); return a * norm(y)
def coin_land(a=.35):
    y = partials([3600, 5100, 6800, 9100], .5, [.12, .08, .06, .04], [1, .6, .4, .2], 1); return a * norm(y)
def tape_rewind(d=.8, a=.3):
    t = T(d); f = 700 + 2600 * (t / d) ** .7 + 300 * np.sin(2 * np.pi * 13 * t); y = np.sin(2 * np.pi * np.cumsum(f) / SR) * .5
    y += bp(rng.standard_normal(len(t)), 1200, 7000) * .6 * (.6 + .4 * np.sin(2 * np.pi * 21 * t)); return a * norm(y * np.minimum(1, t / .04) * np.minimum(1, (d - t) / .06))
def paper(d=.4, a=.25, lo=900, hi=7000):
    t = T(d); x = bp(rng.standard_normal(len(t)), lo, hi); return a * norm(x * np.sin(np.pi * t / d) ** 1.4)
def slap(a=.4):
    t = T(.2); y = bp(rng.standard_normal(len(t)), 500, 6000) * np.exp(-t / .02) + .7 * np.sin(2 * np.pi * np.cumsum(90 + 60 * np.exp(-t / .01)) / SR) * np.exp(-t / .03)
    return a * norm(y)
def vibe(d=1.0, a=.3, f=165):  # вибрация телефона на твёрдом
    t = T(d); g = ((t % .55) < .38).astype(float); g = np.convolve(g, np.ones(480) / 480, 'same')
    y = np.sign(np.sin(2 * np.pi * f * t)) * .5 + bp(rng.standard_normal(len(t)), 600, 3000) * (np.sin(2 * np.pi * f * t) > .6) * .8
    return a * norm(bp(y, 90, 5000) * g)
def chime(f1=1568, f2=2093, a=.14):  # нейтральное уведомление (не звук Apple)
    y = np.zeros(int(.7 * SR)); p1 = partials([f1, f1 * 2.01], .5, [.18, .08], [1, .25], 1, .004); p2 = partials([f2, f2 * 2.01], .55, [.22, .1], [1, .25], 1, .004)
    y[:len(p1)] += p1; j = int(.11 * SR); y[j:j + len(p2)] += p2[:len(y) - j]; return a * norm(y)
def scratch(d=.6, a=.12):
    t = T(d); x = bp(rng.standard_normal(len(t)), 1800, 7500); e = np.abs(np.sin(2 * np.pi * 6.5 * t + 2 * np.sin(2 * np.pi * 1.9 * t))) ** 1.5
    return a * norm(x * e * np.minimum(1, t / .03) * np.minimum(1, (d - t) / .05))
def squeak(d=.13, f0=1700, f1=2500, a=.08):  # маркер по бумаге
    t = T(d); y = np.sin(sweep(f0, f1, d) + .3 * np.sin(2 * np.pi * 45 * t)) + .5 * bp(rng.standard_normal(len(t)), 2000, 6000)
    return a * norm(y * np.sin(np.pi * t / d) ** .7)
def tap(a=.3): return thud(a, 140, .025)
def creak(d=.5, a=.12, rate=38):
    t = T(d); g = (np.sin(2 * np.pi * np.cumsum(rate + 12 * np.sin(2 * np.pi * 1.3 * t)) / SR) > .7).astype(float)
    return a * norm(bp(rng.standard_normal(len(t)) * g, 250, 1600) * np.sin(np.pi * t / d))
def chirp(a=.05, f=3200):
    t = T(.16); y = np.sin(2 * np.pi * np.cumsum(f + 1400 * np.sin(2 * np.pi * 11 * t)) / SR) * np.sin(np.pi * t / .16); return a * y
def birds(d, n=6, a=.05):
    y = np.zeros(int(d * SR))
    for k in range(n):
        c = chirp(1, 2600 + 1800 * rng.random()); j = int(rng.random() * (len(y) - len(c) - 1))
        for r in range(1 + int(rng.random() * 3)):
            jj = j + int(r * .19 * SR)
            if jj + len(c) < len(y): y[jj:jj + len(c)] += c * (.5 + .5 * rng.random())
    return a * norm(y)
def car_pass(d=1.4, a=.3):
    t = T(d); x = rng.standard_normal(len(t)); c = np.exp(-((t - d / 2) / (d / 5)) ** 2)
    y = bp(x, 150, 2500) * c + .4 * np.sin(sweep(130, 90, d)) * c; return a * norm(y)
def pop(a=.4):
    t = T(.25); y = np.sin(2 * np.pi * np.cumsum(240 + 600 * np.exp(-t / .006)) / SR) * np.exp(-t / .02); return a * norm(y)
def wings(d=1.0, a=.15):
    t = T(d); x = bp(rng.standard_normal(len(t)), 200, 2000); e = (np.sin(2 * np.pi * 11 * t) > .2) * np.exp(-t / (d / 2)); return a * norm(x * e)
def breaker(a=.6):  # рубильник: удар, искра, гул гаснет вниз
    d = 1.4; t = T(d); y = metal(110, .6, 1)[:len(t)]; y = np.pad(y, (0, len(t) - len(y)))
    arc = bp(rng.standard_normal(len(t)), 2000, 9000) * np.exp(-t / .03) * .6
    h = (np.sin(sweep(100, 35, d, .5)) + .4 * np.sin(2 * sweep(100, 35, d, .5))) * np.exp(-t / .5) * .5
    return a * norm(y + arc + h)
def kaching(a=.4):  # касса: ящик выезжает, «дзынь», упор
    d = .9; t = T(d); bell = partials([2093, 2618, 4186 * .995, 5274], d, [.35, .25, .2, .12], [1, .5, .4, .2], 1)
    sl = np.zeros(len(t)); m = int(.22 * SR); sl[:m] = bp(rng.standard_normal(m), 300, 3000) * np.linspace(.3, 1, m)
    stp = np.zeros(len(t)); s2 = thud(1, 90, .04); j = int(.22 * SR); stp[j:j + len(s2)] = s2[:len(t) - j]
    return a * norm(.8 * bell + .5 * sl + .7 * stp)
def ticker(d=.8, rate=28, a=.08):
    y = np.zeros(int(d * SR)); k = 0.0
    while k < d - .01:
        c = click(.008, 3000, 9000, 1, .0015); j = int(k * SR); y[j:j + len(c)] += c; k += 1 / rate
    return a * norm(y)
def clink(a=.3):
    return a * norm(partials([2380, 3170, 5110, 7300, 9400], .9, [.35, .3, .18, .12, .08], [1, .8, .6, .4, .2], 1, .0005))
def ice(d=.8, n=7, a=.12):
    y = np.zeros(int(d * SR))
    for k in range(n):
        c = partials([1800 + 900 * rng.random(), 3900 + 1500 * rng.random()], .12, [.04, .03], [1, .6], 1, .0005); j = int(rng.random() * (len(y) - len(c)))
        y[j:j + len(c)] += c * (.4 + .6 * rng.random())
    return a * norm(y)
def thoom(a=.4):
    t = T(1.0); y = np.sin(sweep(55, 40, 1.0)) * np.exp(-t / .35) * np.minimum(1, t / .02) + .25 * bp(rng.standard_normal(len(t)), 400, 3000) * np.exp(-t / .2) * np.minimum(1, t / .08)
    return a * norm(y)
def beep(f=1600, d=.09, a=.1):
    t = T(d); return a * np.sin(2 * np.pi * f * t) * np.minimum(1, t / .004) * np.minimum(1, (d - t) / .008)
def printer(d=.9, a=.12):
    t = T(d); y = bp(rng.standard_normal(len(t)), 700, 4000) * (.6 + .4 * np.sign(np.sin(2 * np.pi * 55 * t))) + .3 * np.sin(2 * np.pi * 220 * t)
    return a * norm(y * np.minimum(1, t / .02) * np.minimum(1, (d - t) / .05))
def wind(d, a=.05, lo=80, hi=900):
    t = T(d); x = bp(rng.standard_normal(len(t)), lo, hi); x *= .6 + .4 * np.sin(2 * np.pi * .17 * t + 1)
    return a * norm(x) * np.minimum(1, t / .4) * np.minimum(1, (d - t) / .4)
def rattle(d=.5, rate=9, a=.15):
    y = np.zeros(int(d * SR)); k = 0.0
    while k < d - .05:
        c = partials([2600 + 400 * rng.random(), 4100], .04, [.012, .008], [1, .5], 1); j = int(k * SR); y[j:j + len(c)] += c; k += (1 / rate) * (.75 + .5 * rng.random())
    return a * norm(y)
def plop(a=.2): return thud(a, 95, .05)
def splash(d=.9, a=.4):
    t = T(d); x = lp(rng.standard_normal(len(t)), 3500) * np.exp(-t / .18) * np.minimum(1, t / .01)
    b = np.zeros(len(t))
    for k in range(9):
        m = int(.05 * SR); f0 = 500 + 900 * rng.random(); s = np.sin(sweep(f0, f0 * 2.2, .05)) * np.exp(-np.arange(m) / (m / 3)); j = int(rng.random() * max(1, min(.6 * SR, len(t) - m - 1))); b[j:j + m] += (s * .4)[:len(b[j:j + m])]
    return a * norm(x + b)
def drips(d=1.2, n=5, a=.12):
    y = np.zeros(int(d * SR))
    for k in range(n):
        m = int(.06 * SR); f0 = 900 + 900 * rng.random(); s = np.sin(sweep(f0, f0 * 1.9, .06)) * np.exp(-np.arange(m) / (m / 4)); j = int((k + rng.random() * .6) / n * (len(y) - m)); y[j:j + m] += s
    return a * norm(y)
def cup(a=.2): return a * norm(partials([1250, 2930, 4460], .4, [.12, .07, .05], [1, .6, .4], 1, .0006))
def chalk(d=.35, a=.16):
    t = T(d); x = bp(rng.standard_normal(len(t)), 1000, 6000); e = (.5 + .5 * np.sign(np.sin(2 * np.pi * 34 * t + 3 * np.sin(2 * np.pi * 5 * t)))) * np.sin(np.pi * t / d) ** .6
    return a * norm(x * e)
def squelch(a=.15):  # клоунский ботинок: шлёп + резиновый писк
    t = T(.25); y = np.sin(sweep(700, 950, .25, .5)) * np.sin(np.pi * t / .25) * .6 + bp(rng.standard_normal(len(t)), 200, 1500) * np.exp(-t / .03)
    return a * norm(y)
def kids(d, a=.04):
    t = T(d); x = bp(rng.standard_normal(len(t)), 500, 3200); x *= .5 + .5 * np.abs(np.sin(2 * np.pi * 2.3 * t + 4 * np.sin(2 * np.pi * .7 * t)))
    return a * norm(x) * np.minimum(1, t / .5) * np.minimum(1, (d - t) / .5)
def water(d=1.2, a=.2):
    t = T(d); x = bp(rng.standard_normal(len(t)), 500, 5000) * (.7 + .3 * np.abs(lp(rng.standard_normal(len(t)), 25)) * 6)
    g = np.zeros(len(t))
    for k in range(6):
        m = int(.07 * SR); f0 = 300 + 400 * rng.random(); s = np.sin(sweep(f0, f0 * 1.6, .07)) * np.sin(np.pi * np.arange(m) / m); j = int(rng.random() * (len(t) - m)); g[j:j + m] += s * .5
    return a * norm(x * np.minimum(1, t / .1) * np.minimum(1, (d - t) / .2) + g)
def rumble(d, a=.2, lo=30, hi=220):
    t = T(d); return a * norm(bp(rng.standard_normal(len(t)), lo, hi)) * np.minimum(1, t / .4) * np.minimum(1, (d - t) / .4)
def horn(d=.9, a=.2):
    t = T(d); y = sum(np.sign(np.sin(2 * np.pi * f * t)) * .3 + np.sin(2 * np.pi * f * t) for f in (311, 370)); return a * norm(bp(y, 200, 3000) * np.minimum(1, t / .06) * np.minimum(1, (d - t) / .15))
def doors(a=.4):  # двери электрички: шипение и удар резиной
    t = T(1.0); h = hp(rng.standard_normal(len(t)), 1800) * np.minimum(1, t / .02) * np.exp(-t / .35); s = np.zeros(len(t)); th = thud(1, 75, .06); j = int(.55 * SR); s[j:j + len(th)] = th
    return a * norm(.7 * h + .8 * s)
def clatter(d=2.5, a=.3, rate0=1.6, rate1=4.0):  # стыки рельсов: тук-тук, уходит
    y = np.zeros(int(d * SR)); k = 0.0
    while k < d - .3:
        r = rate0 + (rate1 - rate0) * k / d
        for dd in (0, .09):
            c = thud(1, 70, .04); j = int((k + dd) * SR)
            if j + len(c) < len(y): y[j:j + len(c)] += c * (1 - k / d)
        k += 1 / r
    return a * norm(y + .3 * rumble(d, 1)[:len(y)] * np.linspace(1, .2, len(y)))
def tick(a=.15): return a * norm(partials([2900, 4300], .08, [.015, .01], [1, .5], 1) + .5 * thud(1, 300, .01)[:int(.08 * SR)])
def scanner(d=.9, a=.15):
    t = T(d); y = np.sin(sweep(300, 2200, d, .7)) * (.6 + .4 * np.sin(2 * np.pi * 18 * t)) + .4 * bp(rng.standard_normal(len(t)), 1500, 6000)
    return a * norm(y * np.sin(np.pi * t / d))
def buzzer(a=.15):
    y = np.zeros(int(.4 * SR)); t = T(.14); b = np.sign(np.sin(2 * np.pi * 220 * t)) * np.minimum(1, (0.14 - t) / .01)
    y[:len(b)] += b; j = int(.2 * SR); y[j:j + len(b)] += b; return a * norm(lp(y, 3000))
def rip(d=.45, a=.3):
    t = T(d); x = bp(rng.standard_normal(len(t)), 800, 7000) * (np.abs(lp(rng.standard_normal(len(t)), 120)) * 8) ** 1.2
    return a * norm(x * np.minimum(1, t / .02) * np.minimum(1, (d - t) / .05))
def bulb(a=.25):  # лампочка мигает и гаснет
    t = T(.5); b = np.sin(2 * np.pi * 100 * t) * (np.sin(2 * np.pi * 17 * t) > 0) * np.minimum(1, (.42 - t) / .02).clip(0)
    y = .5 * bp(b, 80, 3000); p = click(.03, 3000, 9000, 1); j = int(.42 * SR); y[j:j + len(p)] += p; return a * norm(y)
def flaps(d=.8, a=.2):
    y = np.zeros(int(d * SR)); k = 0.0
    while k < d - .02:
        c = click(.012, 1500, 6000, 1, .002); j = int(k * SR); y[j:j + len(c)] += c * (.5 + .5 * rng.random()); k += 1 / (34 - 18 * k / d)
    return a * norm(y)
def pa_chime(a=.12):
    y = np.zeros(int(1.0 * SR)); a1 = partials([784, 1568], .6, [.3, .12], [1, .2], 1, .01); a2 = partials([659, 1318], .7, [.35, .12], [1, .2], 1, .01)
    y[:len(a1)] += a1; j = int(.3 * SR); y[j:j + len(a2)] += a2[:len(y) - j]; return a * norm(y)
def slam(a=.6):
    y = thud(1, 70, .08); y = np.pad(y, (0, int(.4 * SR))); g = clink(.5)[:int(.5 * SR)]; j = int(.03 * SR); y[j:j + len(g)] += g * .5
    return a * norm(y)
def snap(a=.25): return a * norm(click(.03, 1500, 8000, 1, .003) + .3 * thud(1, 200, .01)[:int(.03 * SR)])
def ringback(d, a=.1):
    t = T(d); on = (t % 4.0) < .8; y = np.sin(2 * np.pi * 425 * t) * on; k = int(.01 * SR)
    return a * bp(y * np.convolve(on.astype(float), np.ones(k) / k, 'same'), 300, 3400)
def sit(a=.09):  # «абонент недоступен»: три тона
    y = np.zeros(int(.5 * SR))
    for k, f in enumerate((950, 1400, 1800)):
        b = beep(f, .12, 1); j = int(k * .14 * SR); y[j:j + len(b)] += b
    return a * bp(y, 300, 3400) / .9
def gunshot(a=1.0):  # отчётливый выстрел из пистолета за кадром: щелчок, тело, отражения от домов, хвост
    d = 2.8; t = T(d); n = len(t)
    cr = hp(rng.standard_normal(n), 700) * np.exp(-t / .016) * np.minimum(1, t / .0006)
    body = np.sin(2 * np.pi * np.cumsum(46 + 80 * np.exp(-t / .025)) / SR) * np.exp(-t / .09) * np.minimum(1, t / .0008)
    mid = bp(rng.standard_normal(n), 250, 2600) * np.exp(-t / .055)
    dry = lp(norm(cr) * 1.0 + norm(body) * .85 + norm(mid) * .7, 7000); L = dry.copy(); Rr = dry.copy()
    for k, (dl, g, f) in enumerate([(.12, .45, 3800), (.25, .32, 2500), (.43, .22, 1700), (.68, .14, 1200), (.98, .08, 900)]):
        j = int(dl * SR); e = lp(dry, f) * g
        if k % 2: L[j:] += e[:n - j] * .55; Rr[j:] += e[:n - j]
        else: L[j:] += e[:n - j]; Rr[j:] += e[:n - j] * .55
    tail = lp(rng.standard_normal(n), 1300) * np.exp(-t / .6) * np.minimum(1, t / .03) * .14
    y = np.stack([L + tail, Rr + tail * .9], 1); return a * y / np.abs(y).max()
def ring(d=1.6, a=.02):  # звон в ушах после выстрела
    t = T(d); return a * np.sin(2 * np.pi * 6900 * t) * np.minimum(1, t / .1) * np.exp(-t / (d / 2.5))
def flicker(d=.6, a=.2):
    t = T(d); g = (rng.random(len(t) // 480 + 1) > .45).repeat(480)[:len(t)].astype(float); g = np.convolve(g, np.ones(96) / 96, 'same')
    return a * norm(bp(np.sin(2 * np.pi * 100 * t) * .5 + rng.standard_normal(len(t)) * .5, 90, 6000) * g)
def wiper(a=.15):
    t = T(.5); y = np.sin(sweep(500, 640, .5)) * np.sin(np.pi * t / .5) ** 2 * .4 + bp(rng.standard_normal(len(t)), 800, 4000) * np.sin(np.pi * t / .5) * .5
    th = thud(1, 120, .03); y[-len(th):] += th[:len(y)] * .3 if len(th) <= len(y) else 0; return a * norm(y)
def monitor(d, a=.07, per=.95, f=1040):
    y = np.zeros(int(d * SR)); k = 0.0
    while k < d - .12:
        b = beep(f, .1, 1); j = int(k * SR); y[j:j + len(b)] += b; k += per
    return a * y
def siren_blip(a=.25):
    t = T(.45); y = np.sin(sweep(480, 1500, .45, .6)); y = y + .3 * np.sign(y); return a * norm(bp(y, 300, 4000) * np.sin(np.pi * t / .45) ** .5)
def rain(d, a=.08, lo=500, hi=9000, drops=40):
    t = T(d); x = bp(rng.standard_normal(len(t)), lo, hi); y = norm(x) * .6
    for k in range(int(d * drops)):
        m = 500; j = int(rng.random() * (len(t) - m)); y[j:j + m] += bp(rng.standard_normal(m), 1800, 9000) * np.exp(-np.arange(m) / 60) * rng.random() * 2
    return a * norm(y) * np.minimum(1, t / .3) * np.minimum(1, (d - t) / .3)
def plinks(d, rate=14, a=.06):  # дождь по крышке бака
    y = np.zeros(int(d * SR))
    for k in range(int(d * rate)):
        c = partials([1700 + 1500 * rng.random(), 3700], .06, [.02, .012], [1, .5], 1); j = int(rng.random() * (len(y) - len(c))); y[j:j + len(c)] += c * rng.random()
    return a * norm(y)
def splashsteps(d, rate=2.2, a=.15):
    y = np.zeros(int(d * SR)); k = .1
    while k < d - .3:
        s = lp(rng.standard_normal(int(.15 * SR)), 2500) * np.exp(-np.arange(int(.15 * SR)) / (.04 * SR)); j = int(k * SR); y[j:j + len(s)] += s; k += 1 / rate
    return a * norm(y)
def title_hit(a=.8):
    d = 3.0; t = T(d); y = boom(d, 65, 30, 1, .25)[:len(t)]; sh = hp(rng.standard_normal(len(t)), 3000) * np.exp(-t / .5) * np.minimum(1, t / .01) * .25
    return a * norm(y + sh)
def swell(d=.9, a=.2):  # обратная тарелка перед ударом
    t = T(d); x = hp(rng.standard_normal(len(t)), 2500) * (t / d) ** 3; return a * norm(x)


# ---------------- музыка ----------------
NICS = os.path.join(SHORTS, 'music', 'nics-raw.mp3'); V14 = os.path.join(SHORTS, 'music', 'v14-raw.mp3')
BAR = 240 / 112; D0 = 17.15; HIT = 68.58           # nics-raw: вход грува и удар после провала (замер mus_cut.py)


def tapestop(x, d):  # остановка плёнки: скорость падает до нуля за d
    n = len(x); m = int(d * SR); sp = np.linspace(1, 0, m) ** 1.3; pos = np.cumsum(sp); pos = pos[pos < n - 1]
    return np.stack([np.interp(pos, np.arange(n), x[:, c]) for c in range(2)], 1)


_NI = None
def nics():
    global _NI
    if _NI is None: _NI = load(NICS)
    return _NI
def loop(start, r0, r1, d):  # d секунд трека nics-raw с позиции start, по кругу внутри [r0, r1) — по тактам, без провала трека
    x = nics(); need = int(d * SR); out = []; tot = 0; t = start; f = int(.004 * SR)
    while tot < need:
        seg = x[int(t * SR):int(r1 * SR)].copy()
        if len(seg) == 0: t = r0; continue
        seg[:f] *= np.linspace(0, 1, f)[:, None]; seg[-f:] *= np.linspace(1, 0, f)[:, None]; out.append(seg); tot += len(seg); t = r0
    return np.concatenate(out)[:need]
GRV = (D0, D0 + 21 * BAR); INTRO = (0.0, D0)


def music_bed():
    mus = np.zeros((N, 2)); cut = np.full(N, 18000.0)
    def place(x, t0, g=1.0, fi=.02, fo=.06):
        if len(x): put(mus, edge(x, fi, fo), t0, g)
    def lpf(p0, f0, p1, f1):
        i0, i1 = int(R(p0) * SR), int(R(p1) * SR)
        if i1 > i0: cut[i0:i1] = np.exp(np.linspace(np.log(f0), np.log(f1), i1 - i0))
        cut[i1:] = f1
    # 00 · мусоровоз: тёмный гул эмбиента, к концу «недавно…» — остановка плёнки
    a0, b0 = R(0), LINES[3][0] + (LINES[3][1] - LINES[3][0]) * .65
    x = load(V14, 19.2, b0 - a0 + .5)[:int((b0 - a0) * SR)]; place(x, a0, .9, .8, .02)
    place(tapestop(load(V14, 19.2 + (b0 - a0), 1.2), .55), b0, .9, .001, .05)
    # перемотка: кусок грува задом наперёд втрое быстрее
    rw0, rw1 = LINES[3][1], R(SHOT[7][0]); d = max(.3, rw1 - rw0); g = loop(D0 + 4 * BAR, *GRV, d * 3)[::-1]
    g = np.stack([np.interp(np.arange(0, len(g) - 1, 3), np.arange(len(g)), g[:, c]) for c in range(2)], 1)[:int(d * SR)]
    place(lp(g, 6000), rw0, .55, .05, .03)
    # 01 · грув с сильной доли на стоп перемотки (К7), до рубильника (К17); рубильник — грув гаснет плёнкой
    t7, sw = R(SHOT[7][0]), R(SHOT[17][0]); place(loop(D0, *GRV, sw - t7 + .02), t7, 1.0, .005, .03)
    pos = D0 + ((sw - t7) % (GRV[1] - GRV[0])); place(tapestop(loop(pos, *GRV, 1.0), .4), sw, 1.0, .001, .04)
    # VIP (К20): грув снова, с сильной доли, сначала глухо — до голоса Макса (К42)
    t20, t42 = R(SHOT[20][0]), R(SHOT[42][0]); place(loop(D0 + 8 * BAR, *GRV, t42 - t20 - .1), t20, .85, .3, .12)
    lpf(SHOT[20][0], 2400, SHOT[20][0] + 1.5, 9000)
    lpf(SHOT[24][0], 9000, SHOT[24][0] + .6, 1300)      # Юля
    lpf(SHOT[29][0], 1300, SHOT[29][0] + .6, 800)       # больница
    lpf(SHOT[35][0], 800, SHOT[35][0] + .4, 330)        # туалет — через стену
    lpf(SHOT[40][0], 330, SHOT[40][0] + .5, 1700)       # перрон
    # 03 · удар трека на «все разом хотят обратно» (К44) и пульс вступления до К55
    t44, t55 = R(SHOT[44][0]), R(SHOT[55][0]); x = nics()[int((HIT - .02) * SR):int((HIT + 3.6) * SR)]; place(x, t44 - .02, 1.0, .002, 1.2)
    place(loop(0.0, *INTRO, t55 + .35 - t44 - .2), t44 + .2, .9, .6, .25)
    lpf(SHOT[44][0], 1700, SHOT[44][0] + .05, 18000)
    # 04 · без музыки под гудки и выстрел; тёмный гул под машину, больницу и дождь
    t56, t65 = R(SHOT[56][0]), R(SHOT[65][0]); place(load(V14, 51.2, t65 - t56), t56 + .3, .7, 1.2, .5)
    lpf(SHOT[56][0], 18000, SHOT[56][0] + .1, 1500)
    lpf(SHOT[63][0], 1500, SHOT[63][0] + .3, 500)       # в баке — глухо
    lpf(SHOT[64][0], 500, SHOT[64][0] + .1, 18000)
    # «Буду» — пульс вступления, «Духless» — грув с удара до конца
    bud = word(30, 'буду')[0]; t69 = R(SHOT[69][0])
    place(loop(4 * BAR, *INTRO, t69 - bud + .1), bud, .8, .9, .1)
    place(loop(D0, *GRV, DUR - t69), t69, 1.0, .002, .9)
    # фильтр: смесь копий, заранее пропущенных через срезы (без щелчков)
    bands = [18000.0, 6000.0, 2400.0, 1200.0, 600.0, 300.0]
    pre = [mus] + [lp(lp(mus, f), f * 1.2) for f in bands[1:]]
    lc = np.log(np.clip(cut, bands[-1], bands[0])); lb = np.log(np.array(bands))
    pos = np.interp(-lc, -lb, np.arange(len(bands))); k0 = np.clip(np.floor(pos).astype(int), 0, len(bands) - 2); w = pos - k0
    out = np.zeros_like(mus)
    for k in range(len(bands) - 1):
        m = k0 == k
        if m.any(): out[m] = pre[k][m] * (1 - w[m, None]) + pre[k + 1][m] * w[m, None]
    return out


# ---------------- сборка ----------------
mix = np.zeros((N, 2)); sfx = np.zeros((N, 2))
def at(tp, y, g=1.0, pan=0.0): put(sfx, y, R(tp), g, pan)
def span(p0, p1): return R(p0), max(.05, R(p1) - R(p0))

# 00 · мусоровоз
a, d = span(0, SHOT[6][0] + 1.0); put(sfx, hum(d, 50, .16, 340, .2), a)
for p in (1.2, 2.7): at(p, hyd(.7), .5); at(p + .02, metal(150, .9, .45), 1, -.1)
at(1.25, crackle(.9, 40, 1200, 8000, .25, .35), 1, .2)
a, d = span(SHOT[2][0], SHOT[3][0]); put(sfx, beeper(d, 1080, .1), a, 1, .4)
at(3.2, metal(420, .4, .18), 1, .3); at(3.25, rattle(.6, 11, .1), 1, .3)
at(3.6, rustle(.6, .35), 1, -.2); at(0.05, thud(.35, 55, .12)); at(0.85, thud(.25, 55, .12))
at(4.2, rattle(1.5, 18, .05), 1)                                       # телефон трясётся
at(7.4, crackle(.4, 40, 3000, 9000, .1))                               # пыль на стекло
at(7.95, paper(.5, .14, 1500, 8000), 1, -.3)                            # пропуск сползает
at(8.8, click(.05, 1500, 5000, .08))                                    # экран гаснет
at(9.85, coin_spin(1.0, .22)); at(10.85, coin_land(.2))
# К6: перемотка и удар на стоп
put(sfx, tape_rewind(max(.3, R(SHOT[7][0]) - LINES[3][1]), .22), LINES[3][1])
at(SHOT[7][0] - .9, swell(.9, .16)); at(SHOT[7][0], boom(1.4, 72, 32, .75))

# 01 · все хотят
a, d = span(SHOT[7][0], SHOT[9][0]); put(sfx, wind(d, .03, 200, 2500), a)
for p in (12.9, 13.4, 13.9): at(p, paper(.45, .2), 1, rng.uniform(-.3, .3))
for p in (14.9, 15.4, 15.9): at(p, chime(1568 if p < 15.5 else 1760, 2093, .11), 1, .1)
at(14.85, vibe(1.4, .2))
at(16.8, scratch(.6, .12)); [at(17.9 + k * .19, squeak(.12, 1700 + 60 * k, 2400, .09)) for k in range(5)]
at(19.4, click(.05, 1500, 6000, .15)); at(19.7, tap(.3)); at(19.85, tap(.25)); at(20.0, creak(.55, .14))
at(20.3, whoosh(.35, 300, 4000, .14)); at(21.4, chime(2349, 2793, .06))
a, d = span(SHOT[12][0], SHOT[13][0]); put(sfx, birds(d, 8, .05), a); put(sfx, rain(d, .03, 3000, 9000, 4), a, 1, .3)
at(22.4, car_pass(1.4, .16), 1, -.4); at(22.8, pop(.25)); at(23.2, wings(1.0, .14), 1, .3)
at(24.2, scratch(.75, .16)); at(25.0, whoosh(.4, 120, 1200, .2))
at(25.55, car_pass(1.0, .3), 1, .3); at(26.4, rustle(.4, .3)); at(26.55, whoosh(.3, 200, 3000, .18))
at(28.3, breaker(.7)); at(28.9, kaching(.45)); at(29.3, ticker(.8, 30, .07)); at(29.6, coin_spin(1.0, .16), 1, .1)
at(30.1, boom(1.0, 80, 38, .55)); at(30.6, coin_land(.2)); at(30.85, whoosh(.3, 150, 2000, .2))
at(31.2, ice(.9, 7, .1), 1, .2); at(33.2, clink(.32), 1, .1)
at(33.6, chime(1319, 1760, .1), 1, -.2); at(34.4, kaching(.25), 1, .2); at(35.0, vibe(.6, .14))
for p in (35.9, 36.2, 36.5): at(p, thoom(.3), 1, (p - 36.2) * 2)
at(36.95, click(.05, 1500, 6000, .2)); at(37.2, beep(1600, .08, .09)); at(37.32, beep(1600, .08, .09))
at(37.6, printer(.8, .1)); at(38.2, whoosh(.4, 120, 1200, .2))

# 02 · ничего не нужно
a, d = span(SHOT[24][0], SHOT[25][0]); put(sfx, wind(d, .05, 150, 1500), a)
at(39.9, rattle(.5, 9, .14)); at(40.6, plop(.18)); at(41.4, click(.04, 2000, 7000, .1)); at(41.7, squeak(.25, 1900, 2300, .06))
at(42.4, metal(520, .35, .16)); at(42.7, splash(.9, .45)); at(43.4, drips(1.0, 5, .14))
a, d = span(SHOT[27][0], SHOT[28][0]); put(sfx, kids(d, .012), a)                 # кафе: гул голосов
at(46.3, cup(.2))
for p in (46.6, 47.0, 47.3): at(p, chalk(.3, .16)); at(p - .02, whoosh(.2, 300, 4000, .08))
for k, p in enumerate((49.0, 49.3, 49.6)): at(p, squelch(.12), 1, -.15 if k % 2 else .15)
at(50.45, whoosh(.4, 200, 2500, .14)); a, d = span(SHOT[30][0] + .6, SHOT[34][1]); put(sfx, kids(d, .022), a)
at(52.0, snap(.22)); at(52.4, paper(1.2, .08, 2000, 8000)); at(53.8, tap(.08))
at(54.2, rustle(.5, .1, 800, 4000)); at(56.0, kids(.6, .015))
a, d = span(SHOT[35][0], SHOT[40][0]); put(sfx, hum(d, 100, .03, None, .3), a)        # туалет: лампа гудит
at(56.8, room(water(1.3, .25), .3, .5)); at(57.6, squelch(.05))
at(59.0, tap(.08)); at(59.3, tap(.07)); at(61.0, creak(.6, .1, 22)); at(62.9, paper(.4, .08, 1500, 7000))
at(64.2, rustle(.7, .05, 600, 3000)); at(65.4, bulb(.15))
at(66.05, whoosh(.45, 150, 3000, .2)); at(66.4, horn(1.0, .1), 1, .5); a, d = span(SHOT[40][0], SHOT[44][0]); put(sfx, wind(d, .05, 100, 1200), a)
at(67.1, tick(.12)); at(66.5, rumble(4.5, .18, 30, 160)); at(71.2, rumble(2.0, .12, 30, 200))
at(73.35, doors(.42)); at(73.9, clatter(2.6, .3)); at(75.25, whoosh(.3, 200, 3500, .16))

# 03 · все разом хотят обратно
at(75.4, boom(1.3, 70, 32, .7)); at(76.0, thud(.45, 55, .1)); at(76.6, slap(.35))
at(78.2, slap(.35)); at(78.45, paper(.4, .15)); at(79.6, squeak(.5, 1600, 1900, .08))
at(80.7, scanner(.9, .12)); at(81.3, crackle(1.8, 26, 2500, 8000, .12)); a, d = span(80.6, 83.5); put(sfx, hum(d, 41, .08, None, .05), a)
at(83.6, click(.04, 1500, 6000, .15)); at(83.8, buzzer(.12)); at(84.1, metal(300, .4, .2)); at(84.4, rattle(.4, 7, .06))
a, d = span(84.8, 86.8); put(sfx, kids(d, .03), a)                                     # толпа напирает
at(86.8, rip(.45, .28)); at(87.1, bulb(.22)); at(87.5, flaps(.8, .18)); at(88.9, tick(.14)); at(89.4, pa_chime(.1))
at(90.6, slam(.55)); at(91.0, splash(.5, .14)); at(91.05, ice(.5, 4, .08))
at(92.0, snap(.25)); at(92.05, paper(.8, .12, 1500, 8000)); at(95.0, click(.05, 800, 3000, .12))
# К55: гудки, «абонент недоступен», отчётливый выстрел за кадром, тишина
l24 = LINES[24]; rb0 = max(R(95.8), l24[0] + .25)
put(sfx, ringback(max(.6, min(1.0, l24[1] + .05 - rb0)), .11), rb0)
put(sfx, sit(.08), l24[1] + .02); SHOTT = l24[1] + .5
put(sfx, gunshot(.95), SHOTT); put(sfx, ring(1.8, .015), SHOTT + .15)
at(98.0, flicker(.5, .14)); at(98.5, thoom(.2))

# 04 · никто
a, d = span(SHOT[57][0], SHOT[58][0]); put(sfx, rumble(d, .2, 30, 200), a); put(sfx, rain(d, .04, 400, 4000, 15), a)
at(100.3, wiper(.12)); at(100.6, paper(.3, .1, 300, 2500))
a, d = span(SHOT[58][0], SHOT[60][0]); put(sfx, hum(d, 100, .035, None, .25), a)
at(101.0, whoosh(1.2, 150, 2500, .18)); at(102.4, monitor(3.0, .05)); at(102.8, click(.05, 800, 3000, .1))
at(103.8, thud(.7, 50, .12)); at(103.95, slap(.2)); at(104.8, flicker(.4, .08))
at(105.45, siren_blip(.2)); a, d = span(SHOT[60][0], SHOT[63][0]); put(sfx, rain(d, .13, 400, 9000, 50), a)
at(106.2, splashsteps(1.3, 2.4, .1))
at(108.3, plinks(1.1, 16, .08)); at(108.5, metal(95, 1.0, .55)); at(108.75, metal(110, .6, .3)); at(108.9, splash(.4, .12))
at(109.4, whoosh(.4, 150, 2500, .18))
a, d = span(SHOT[63][0], SHOT[64][0]); put(sfx, lp(rain(d, .1, 300, 6000, 20), 900), a); at(109.9, creak(1.0, .12, 18)); at(110.6, drips(.8, 3, .1))
a, d = span(SHOT[64][0], SHOT[65][0] + .3); put(sfx, hum(d, 50, .14, 340, .2), a); put(sfx, beeper(d, 1080, .07), a, 1, .4)
at(113.3, hiss(.9, .3)); at(113.35, metal(150, .7, .3)); at(114.6, thoom(.12))
at(117.1, vibe(1.5, .22)); at(118.9, click(.05, 1500, 6000, .12))
bud = word(30, 'буду'); put(sfx, hyd(1.2, 470, 260, .3), bud[1] + .05); put(sfx, birds(4.0, 8, .04), bud[1] + .3)
at(121.7, hiss(1.2, .16, 1500)); at(121.6, rumble(2.2, .12, 30, 200))
at(SHOT[69][0] - .7, swell(.7, .2)); at(SHOT[69][0], title_hit(.8)); at(124.0, whoosh(.35, 300, 4000, .16))

# переходы (DV.tr): «шторка» поезда К43→К44, синяя вспышка К59→К60, нырки
at(SHOT[44][0] - .22, whoosh(.45, 200, 3000, .16)); at(SHOT[60][0] - .05, boom(.6, 90, 45, .25))
at(SHOT[15][0] - .3, whoosh(.35, 150, 2500, .14)); at(SHOT[63][0] - .3, whoosh(.35, 150, 2500, .14))

# ---------- голос ----------
duck = np.zeros(N)
if VOICE:
    v = load(VOICE)[:N]; v = gain_to(v, -16.0); put(mix, v, 0)
    e = np.sqrt(np.convolve(v[:, 0] ** 2, np.ones(1440) / 1440, 'same')); thr = np.percentile(e[e > 1e-4], 30); act = np.clip(e / thr, 0, 1)
    aa, ar = 1 - np.exp(-1 / (.015 * SR)), 1 - np.exp(-1 / (.25 * SR)); s = 0.0; dk = np.empty(len(act))
    for k in range(len(act)): x = act[k]; s += (x - s) * (aa if x > s else ar); dk[k] = s
    duck[:len(dk)] = dk
# ---------- музыка ----------
if not NOMUS:
    mus = music_bed(); mus = gain_to(mus, -17.0 if VOICE else -15.5)
    sil = env([(0, 1), (R(SHOT[16][0]) - .02, 1), (R(SHOT[16][0]), 1.35), (R(SHOT[17][0]) - .02, 1.35), (R(SHOT[17][0]), 1), (R(SHOT[42][0]) - .15, 1), (R(SHOT[42][0]), 0), (R(SHOT[44][0]) - .05, 0), (R(SHOT[44][0]) - .02, 1),
               (R(SHOT[55][0]) + .1, 1), (R(SHOT[55][0]) + .5, 0), (R(SHOT[56][0]) + .3, 0), (R(SHOT[56][0]) + 1.5, 1),
               (R(SHOT[65][0]) - .1, 1), (R(SHOT[65][0]) + .4, 0), (word(30, 'буду')[0] - .05, 0), (word(30, 'буду')[0], 1), (DUR, 1)], N)
    mix += mus * (sil * 10 ** (-5.0 * duck / 20))[:, None]
mix += sfx * (10 ** (-2.0 * duck / 20))[:, None]
mix = gain_to(mix, -14.0); pk = np.abs(mix).max(); lim = 10 ** (-1.0 / 20)
if pk > lim:  # мягкий лимитер пиков: заранее на 3 мс, отпускает за 80 мс
    from scipy.ndimage import minimum_filter1d
    need = np.minimum(1, lim / (np.abs(mix).max(1) + 1e-9)); k = int(.003 * SR); need = minimum_filter1d(need, 2 * k + 1, origin=-k // 2)
    sm = np.empty(len(need)); s = 1.0; rel = 1 - np.exp(-1 / (.08 * SR))
    for i in range(len(need)):
        x = need[i]; s = x if x < s else s + (x - s) * rel; sm[i] = s
    mix *= sm[:, None]
import soundfile as sf
sf.write(OUT, mix.astype(np.float32), SR, subtype='PCM_24')
print(OUT, f'{DUR:.2f} с', 'LUFS', round(lufs(mix), 1), 'пик', round(20 * np.log10(np.abs(mix).max()), 1), 'дБ', '(голос)' if VOICE else '(без голоса)', '(без музыки)' if NOMUS else '')

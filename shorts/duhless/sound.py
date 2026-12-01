# Звук ролика «Духless»: своя музыка синтезом + звуки по событиям (без голоса).
# python3 sound.py -> out/mix.wav
import json, numpy as np
from scipy.signal import butter, sosfilt
import wave
SR = 48000
TL = json.load(open('tl.json')); DUR = TL['dur']; N = int(DUR * SR) + SR
SC = {s['id']: s for s in TL['scenes']}
WS = {s['id']: [w for w in TL['words'] if w['sc'] == s['id']] for s in TL['scenes']}
def K(sid, i): return WS[sid][min(i, len(WS[sid]) - 1)]['t0']
rng = np.random.default_rng(7)
mus = np.zeros((N, 2)); fx = np.zeros((N, 2))
def tt(d): return np.arange(int(d * SR)) / SR
def add(buf, t0, x, g=1.0, pan=0.0):
    i = int(t0 * SR); x = np.asarray(x)
    if x.ndim == 1: x = np.stack([x * (1 - pan) ** .5 * 1.0, x * (1 + pan) ** .5 * 1.0], 1) / 2 ** .5 * 2 ** .5 / 1.0 if False else np.stack([x * np.sqrt((1 - pan) / 2) * 1.41, x * np.sqrt((1 + pan) / 2) * 1.41], 1)
    j = min(N, i + len(x)); buf[i:j] += x[:j - i] * g
def lp(x, f): return sosfilt(butter(2, f, 'low', fs=SR, output='sos'), x)
def hp(x, f): return sosfilt(butter(2, f, 'high', fs=SR, output='sos'), x)
def bp(x, a, b): return sosfilt(butter(2, [a, b], 'band', fs=SR, output='sos'), x)
def env(n, a=.005, r=.2):
    t = np.arange(n) / SR; e = np.minimum(1, t / a) * np.exp(-t / r); return e
NOTE = lambda m: 440 * 2 ** ((m - 69) / 12)

# ---------- инструменты ----------
def kick(g=1.):
    t = tt(.45); f = 48 + 110 * np.exp(-t * 28); ph = 2 * np.pi * np.cumsum(f) / SR
    return np.sin(ph) * np.exp(-t * 7.5) * g + lp(rng.standard_normal(len(t)), 3000) * np.exp(-t * 90) * .15 * g
def hat(g=.2):
    t = tt(.08); return hp(rng.standard_normal(len(t)), 7000) * np.exp(-t * 60) * g
def sub(m, d, g=.35):
    t = tt(d); x = np.sin(2 * np.pi * NOTE(m) * t) + .3 * np.sin(4 * np.pi * NOTE(m) * t)
    return x * np.minimum(1, t / .01) * np.minimum(1, (d - t) / .05) * g
def pad(ms, d, g=.12, bright=1800):
    t = tt(d); x = np.zeros(len(t))
    for m in ms:
        for det in (-.12, .0, .11):
            f = NOTE(m) * 2 ** (det / 12); x += ((2 * ((f * t) % 1) - 1))
    x = lp(x / len(ms) / 3, bright)
    a = np.minimum(1, t / .6) * np.minimum(1, (d - t) / .6)
    return x * a * g
def pluck(m, g=.18, d=.9):
    t = tt(d); f = NOTE(m)
    x = np.sin(2 * np.pi * f * t) + .4 * np.sin(4 * np.pi * f * t) * np.exp(-t * 6) + .15 * np.sin(6 * np.pi * f * t) * np.exp(-t * 10)
    return x * np.exp(-t * 4.5) * np.minimum(1, t / .003) * g
def whoosh(d=.45, g=.35, f0=600, f1=4000):
    n = int(d * SR); x = rng.standard_normal(n); out = np.zeros(n); seg = 512
    for i in range(0, n, seg):
        k = i / n; f = f0 * (f1 / f0) ** k; out[i:i + seg] = bp(x[i:i + seg + 0], max(60, f * .6), min(20000, f * 1.6))[:len(out[i:i + seg])]
    e = np.sin(np.pi * np.linspace(0, 1, n)) ** 2
    return out * e * g
def boom(g=.9):
    t = tt(2.2); f = 34 + 60 * np.exp(-t * 6); x = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 1.6)
    return (x + lp(rng.standard_normal(len(t)), 900) * np.exp(-t * 5) * .5) * g
def tick(g=.25):
    t = tt(.03); return bp(rng.standard_normal(len(t)), 2000, 6000) * np.exp(-t * 250) * g
def heart(g=.6):
    t = tt(.35); return np.sin(2 * np.pi * (42 + 40 * np.exp(-t * 20)) * t) * np.exp(-t * 14) * g
def vibrate(d=.5, g=.25):
    t = tt(d); return np.sin(2 * np.pi * 160 * t) * (np.sin(2 * np.pi * 30 * t) > 0) * np.minimum(1, (d - t) / .03) * g
def riser(d, g=.3):
    t = tt(d); x = hp(rng.standard_normal(len(t)), 1500) * (t / d) ** 2
    s = np.sin(2 * np.pi * np.cumsum(200 + 900 * (t / d) ** 2) / SR) * (t / d) ** 3 * .3
    return (x + s) * g

BEAT = 60 / 100
CH = [[57, 60, 64], [53, 57, 60], [48, 52, 55, 60], [55, 59, 62]]   # Am F C G
ROOT = [33, 29, 36, 31]
def bar_of(t): return int(t / (4 * BEAT)) % 4

c1 = SC['s6']['t0']; c2 = SC['s10']['t0']; c3 = SC['s13']['t0']
s5 = SC['s5']['t0']; off = K('s5', 8)
# Глава 1 — гладкий клубный пульс
t = 0.0
while t < c1:
    b = bar_of(t); late = t > s5; gain = (1.25 if late else 1.0) * (0.15 if t > off else 1)
    add(mus, t, kick(.55 * gain))
    add(mus, t + BEAT / 2, hat(.12 * gain), pan=.3)
    for e in range(2): add(mus, t + e * BEAT / 2, sub(ROOT[b], BEAT / 2 - .02, .28 * gain))
    if abs((t / BEAT) % 4) < .01: add(mus, t, pad(CH[b], 4 * BEAT + .3, .10 * (gain if t < off else .5), 2400 if late else 1600))
    t += BEAT
# клуб глохнет на «утром не говорят» — мягкий пад
add(mus, off, pad([45, 52, 57, 60], c1 - off + .6, .09, 700))
# Глава 2 — холодно и светло: пэд + переборы
t = c1; arp = [0, 7, 12, 15, 12, 7]
while t < c2:
    b = bar_of(t)
    if abs((t / BEAT) % 4) < .01 or t == c1: add(mus, t, pad(CH[b], 4 * BEAT + .4, .11, 1200))
    for i in range(2): add(mus, t + i * BEAT / 2, pluck(CH[b][0] + 12 + arp[int(t / BEAT * 2 + i) % 6], .10), pan=.4 * ((i % 2) * 2 - 1))
    t += BEAT
# Глава 3 — гул и сердце
drone_d = c3 - c2 + .5; add(mus, c2, pad([33, 40, 45], drone_d, .16, 500))
feel = K('s12', 15); t = c2
while t < c3:
    if not (feel - 1.2 < t < feel + .9): add(mus, t, heart(.55)); add(mus, t + .28, heart(.35))
    t += 1.15
add(mus, feel + .9, heart(.9))
# Глава 4 — напряжение до названия, удар, тишина с вопросом
title = K('s14', 7); add(mus, c3, pad([45, 48, 52, 56], title - c3, .12, 900)); add(fx, title - 3.2, riser(3.2, .25))
add(fx, title, boom(.95)); add(mus, title, pad([45, 52, 57, 60, 64], DUR - title + .5, .12, 2000))
t = SC['s15']['t0']
while t < DUR - .5: add(mus, t, pluck(69 + [0, 3, 7, 10][int(t / BEAT) % 4], .08, 1.2), pan=.2); t += BEAT

# ---------- звуки по событиям ----------
for s in TL['scenes'][1:]: add(fx, s['t0'] - .22, whoosh(.45, .22), pan=0)
for a, b, n in [(K('s0', 2), K('s0', 4), 18), (K('s10', 2) - .1, K('s10', 3) + .2, 10)]:
    for i in range(n): add(fx, a + (b - a) * (1 - (1 - i / n) ** 2), tick(.3))
add(fx, K('s0', 8), boom(.45))
for i in range(14): add(fx, SC['s4']['t0'] + .1 + i * .09, tick(.18), pan=-.2)          # принтер чека
for i in range(6): add(fx, K('s4', 7) + .1 + i * .35, hp(rng.standard_normal(1200), 3000) * np.exp(-np.arange(1200) / 200) * .3, pan=(i % 3 - 1) * .6)  # вспышки
add(fx, K('s3', 5), whoosh(.3, .18, 300, 1200))                                          # канат
add(fx, K('s7', 9) + .1, whoosh(1.0, .35, 200, 1500), pan=.5)                           # машина мимо неё
add(fx, K('s11', 6) - .3, whoosh(1.4, .35, 150, 1200), pan=-.4)                          # машина у остановки
for k in (7, 10): add(fx, K('s13', k), vibrate(.45, .22))
add(fx, K('s14', 7) + .5, kick(.7))                                                      # штамп
add(fx, K('s9', 7), boom(.35))

mix = mus * .9 + fx
mix = np.tanh(mix * 1.1) / np.tanh(1.1)
fade = np.ones(N); fe = int(1.2 * SR); end = int(DUR * SR); fade[end - fe:end] = np.linspace(1, 0, fe); fade[end:] = 0
mix *= fade[:, None]; mix = mix[:end]
pk = np.abs(mix).max(); mix = mix / pk * .89
w = wave.open('out/mix.wav', 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix * 32767).astype('<i2').tobytes()); w.close()
print('ok', round(DUR, 2), 'с')

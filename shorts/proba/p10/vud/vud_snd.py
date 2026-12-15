#!/usr/bin/env python3
"""«Духless» · проба клуба VOODOO — звук синтезом (15.12), один на оба варианта.
0–3,55 с: хаус 124 BPM изнутри зала (на спуске по ступенькам сначала глуше); 3,55 — рубильник: клац, музыка обрывается,
саб «проседает», зал звенит; две искры умирающей вывески; лампы щёлкают по очереди и всё дальше; дроссели трубок;
клац прожектора и его гул; пустой бетонный зал: гул, капли, скрип провода.
  python3 vud_snd.py <выход.wav>   (после — громкость −14 LUFS через ffmpeg loudnorm, см. README)"""
import sys
import numpy as np
from scipy.signal import fftconvolve, butter, sosfilt

SR, DUR, BPM = 48000, 8.0, 124.
CUT, BEAT = 3.55, 60 / 124.
N = int(SR * DUR)
rng = np.random.default_rng(3)
tt = np.arange(N) / SR


def bp(x, lo, hi, o=2):
    return sosfilt(butter(o, [lo, hi], 'band', fs=SR, output='sos'), x)


def lp(x, f, o=2):
    return sosfilt(butter(o, f, 'low', fs=SR, output='sos'), x)


def hp(x, f, o=2):
    return sosfilt(butter(o, f, 'high', fs=SR, output='sos'), x)


def place(buf, x, t0, g=1.):
    i = int(t0 * SR)
    if i >= len(buf): return
    n = min(len(x), len(buf) - i)
    buf[i:i + n] += x[:n] * g


def env(n, a=.002, d=.2):
    t = np.arange(n) / SR
    return np.minimum(1, t / a) * np.exp(-t / d)


def ir(rt60, n_sec, seed, pre=.012, bright=4000):
    r = np.random.default_rng(seed)
    n = int(n_sec * SR); t = np.arange(n) / SR
    out = []
    for ch in range(2):
        x = r.normal(0, 1, n) * np.exp(-6.9 * t / rt60)
        x = lp(x, bright) * .6 + lp(x, bright / 4) * .4
        x[:int(pre * SR)] = 0
        for k in range(6):                                  # ранние отражения
            j = int((pre + .004 + .009 * k + .003 * r.random()) * SR); x[j] += .8 * .75 ** k
        out.append(x / np.sqrt((x * x).sum()))
    return out


def conv(x, h):
    return [fftconvolve(x, hc)[:N] for hc in h]


# ---------------- музыка клуба ----------------
mus = np.zeros(N)
kick_n = int(.42 * SR)
tk = np.arange(kick_n) / SR
kick = np.sin(2 * np.pi * np.cumsum(46 + 92 * np.exp(-tk * 30)) / SR) * env(kick_n, .001, .16)
kick += hp(rng.normal(0, 1, kick_n), 3000) * env(kick_n, .0005, .004) * .5
clap_n = int(.25 * SR)
clap = np.zeros(clap_n)
for k, o in enumerate((0, .011, .022)):
    place(clap, bp(rng.normal(0, 1, clap_n), 900, 3200) * env(clap_n, .0008, .012 if k < 2 else .09), o)
hat_n = int(.09 * SR)
hat = hp(rng.normal(0, 1, hat_n), 8000) * env(hat_n, .0005, .025)
roots = [55., 55., 65.41, 49.0]                              # A1 A1 C2 G1 — по такту
nb = int(CUT / BEAT) + 2
for b in range(nb):
    t0 = b * BEAT
    place(mus, kick, t0, .95)
    if b % 2 == 1: place(mus, clap, t0, .35)
    place(mus, hat, t0 + BEAT / 2, .22)
    for q in (.25, .75): place(mus, hat, t0 + BEAT * q, .07)
    f = roots[(b // 4) % 4]; n = int(.22 * SR); t = np.arange(n) / SR
    saw = sum(np.sin(2 * np.pi * f * h * t) / h for h in range(1, 9))
    bass = lp(saw, 420) * env(n, .003, .12) + np.sin(2 * np.pi * f * t) * env(n, .003, .16) * .8
    place(mus, bass, t0 + BEAT / 2, .55)
    if b % 2 == 0:                                         # стаб Am7
        n = int(.5 * SR); t = np.arange(n) / SR
        ch = sum(np.sin(2 * np.pi * fr * (1 + dt) * t * h) / h for fr in (220, 261.6, 329.6, 392) for dt in (-.004, .004) for h in (1, 2, 3))
        place(mus, lp(ch, 1700) * env(n, .004, .17), t0 + BEAT * .75, .085)
crowd = bp(rng.normal(0, 1, N) * .3, 300, 2600) * (.6 + .4 * np.sin(tt * 1.3) ** 2)
mus += crowd * .05
mus[int(CUT * SR):] = 0
# спуск по ступенькам: первые 1,6 с глуше
lpd = lp(mus, 900, 2); w = np.clip(tt / 1.6, 0, 1) ** 1.5
mus = lpd * (1 - w) + mus * w
room = conv(mus, ir(.7, 1.2, 1, .008, 6000))
L = mus * .8 + room[0] * .5; Rr = mus * .8 + room[1] * .5

# ---------------- рубильник и пустой зал ----------------
dry = np.zeros(N); wet_src = np.zeros(N)


def clack(g=1., f1=2300, f2=4700, body=110):
    n = int(.35 * SR); x = np.zeros(n)
    for o, a in ((0, 1.), (.024, .6)):
        imp = np.zeros(n); imp[int(o * SR)] = 1
        x += a * (bp(imp, f1 * .9, f1 * 1.1, 2) * 60 + bp(imp, f2 * .9, f2 * 1.1, 2) * 40)
    t = np.arange(n) / SR
    x += np.sin(2 * np.pi * body * t) * env(n, .001, .05) * .9
    return x * g


place(dry, clack(1.), CUT, .9); place(wet_src, clack(1.), CUT, 1.)
n = int(.45 * SR); t = np.arange(n) / SR                 # саб проседает
place(dry, np.sin(2 * np.pi * np.cumsum(62 * np.exp(-t * 6) + 18) / SR) * env(n, .002, .18), CUT + .005, .8)
for z, g in ((3.70, .5), (3.77, .3)):                      # искры вывески
    m = int(.05 * SR)
    zap = hp(rng.normal(0, 1, m) * (rng.random(m) < .08), 2500) * 3 + np.sin(2 * np.pi * 120 * np.arange(m) / SR) * .4
    place(dry, zap * env(m, .001, .02), z, g); place(wet_src, zap * env(m, .001, .02), z, g * .7)
for i, tb in enumerate((4.10, 4.29, 4.48, 4.67)):          # лампы — всё дальше
    c = clack(1., 3100, 6200, 180) * .5
    place(dry, c, tb, .55 * .62 ** i); place(wet_src, c, tb, .7)
for tf in (4.85, 4.95, 5.0, 5.1):                          # дроссели трубок
    m = int(.06 * SR); place(wet_src, bp(rng.normal(0, 1, m), 1500, 5000) * env(m, .001, .01), tf, .5)
place(dry, clack(1.3, 1800, 3900, 85), 5.05, .5); place(wet_src, clack(1.3, 1800, 3900, 85), 5.05, .75)
hall = conv(wet_src, ir(2.6, 3.4, 2, .02, 5200))
L += dry * .7 + hall[0] * .9; Rr += dry * .7 + hall[1] * .9
# тон пустого зала: гул, город за стеной, гудение трубок и прожектора, капли, скрип
on = np.clip((tt - 4.1) / .4, 0, 1)
tone = lp(rng.normal(0, 1, N), 90, 4) * .35 + lp(rng.normal(0, 1, N), 400) * .02
hum = sum(np.sin(2 * np.pi * f * tt) * a for f, a in ((100, .5), (200, .25), (300, .12))) * np.clip((tt - 5.0) / .3, 0, 1)
hum += np.sin(2 * np.pi * 50 * tt) * .35 * np.clip((tt - 5.05) / .05, 0, 1)
amb = tone * on * 1.5 + hum * .028 + bp(rng.normal(0, 1, N), 900, 4000) * .004 * on
for td in (5.62, 6.9, 7.72):
    m = int(.25 * SR); t = np.arange(m) / SR
    drop = np.sin(2 * np.pi * np.cumsum(1900 * np.exp(-t * 18) + 900) / SR) * env(m, .0005, .03)
    place(wet_src, drop, td, 0.)
    d2 = np.zeros(N); place(d2, drop, td, .28); h2 = conv(d2, ir(2.6, 3.4, 5, .02, 5200))
    L += h2[0] * .8 + d2 * .12; Rr += h2[1] * .8 + d2 * .12
m = int(.9 * SR); t = np.arange(m) / SR
creak = bp(np.sin(2 * np.pi * (340 + 60 * np.sin(t * 7)) * t) * (rng.random(m) < .3), 300, 1400) * np.sin(np.pi * t / .9) ** 2
d2 = np.zeros(N); place(d2, creak, 6.35, .05); h2 = conv(d2, ir(2.6, 3.4, 6, .02, 5200))
L += amb + h2[0] * .6; Rr += amb * .97 + h2[1] * .6
st = np.stack([L, Rr], 1)
fade = np.ones(N); k = int(.3 * SR); fade[-k:] = np.linspace(1, .55, k)
st *= fade[:, None]; st /= np.abs(st).max() / .9
import wave
with wave.open(sys.argv[1], 'wb') as f:
    f.setnchannels(2); f.setsampwidth(2); f.setframerate(SR)
    f.writeframes((st * 32767).astype('<i2').tobytes())
print('ok', sys.argv[1])

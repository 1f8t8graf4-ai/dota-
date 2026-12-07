#!/usr/bin/env python3
"""«Духless» 10.5 (07.12): звук целиком — голос (васян + герои + Макс из фильма) + звуки событий ElevenLabs (d16/sfx) + трек Андрея.
  python3 d16/mix17.py <голос.wav> <голос.words.json> <трек.mp3> <выход.wav> [--nomusic] [--nosfx]
- Голос — сборка asm17c (реплики героев своими голосами); время звуков — по словам голоса (words.json сборки).
- Трек Андрея (1:43, ≈ 103 BPM) переставлен кусками по тактам под сюжет: вступление под мусоровоз → «недавно…» — плёнка
  останавливается, перемотка → удар и раскач на «Ты открываешь глаза»; больница — провал трека; туалет — «через стену»;
  цитата Макса из фильма — тишина; «все разом хотят обратно» — удар и раскач снова; рубильник — музыка обрывается;
  гудки и выстрел — тишина; Лёша в реанимации — хвост трека тихо; «никто ничего не хочет» — тишина; «Кроме Юли» — вступление;
  «Духлесс» — удар и раскач на выход.
- Под голосом музыка проседает (до −6 дБ), в паузах почти вровень. Итог −14 LUFS, пик не выше −1 дБ."""
import json, os, re, subprocess, sys
import numpy as np
from scipy.signal import butter, sosfilt
SR = 48000; HERE = os.path.dirname(os.path.abspath(__file__)); SFXD = os.path.join(HERE, 'sfx')
a = sys.argv[1:]; VOICE, WORDS, MUSIC, OUT = a[:4]; NOMUS = '--nomusic' in a; NOSFX = '--nosfx' in a
def load(p, ch=2):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-ac', str(ch), '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).reshape(-1, ch).copy()
def db(x): return 10 ** (x / 20)
def lp(x, f): return sosfilt(butter(2, f, 'low', fs=SR, output='sos'), x, axis=0)
def hp(x, f): return sosfilt(butter(2, f, 'high', fs=SR, output='sos'), x, axis=0)
def fades(y, fi=.005, fo=.02):
    y = y.copy(); n = min(int(fi * SR), len(y) // 2); m = min(int(fo * SR), len(y) // 2)
    if n: y[:n] *= np.linspace(0, 1, n)[:, None]
    if m: y[-m:] *= np.linspace(1, 0, m)[:, None]
    return y
def act_norm(y, t=-20.0):    # громкость по звучащей части (без тишины) → t дБFS RMS
    e = np.sqrt(np.mean(y ** 2, 1)); fr = int(.02 * SR); E = np.array([e[i:i + fr].mean() for i in range(0, len(e) - fr, fr)]) if len(e) > fr else e
    ref = np.sqrt(np.mean(np.sort(E)[-max(1, len(E) // 3):] ** 2)) or 1e-6
    return y * (db(t) / ref)
V = load(VOICE); W = json.load(open(WORDS))['words']; DUR = len(V) / SR
def line(who, part):                         # реплика героя целиком (а, б)
    c = [w for w in W if w['who'] == who and part.lower() in w['w'].lower()]
    if not c: raise SystemExit('нет реплики: ' + who + ' ' + part)
    return c[0]['a'], c[0]['b']
def tw(word, n=0, who=None, end=False):      # время слова (начало или конец) по карте голоса
    cl = lambda s: re.sub(r'[^\wё-]', '', s.lower())
    c = [w for w in W if cl(w['w']).startswith(cl(word)) and (who is None or w['who'] == who)]
    if len(c) <= n: raise SystemExit('нет слова: ' + word)
    return c[n]['b' if end else 'a']
TOT = DUR + 2.5; N = int(TOT * SR)
mix_s = np.zeros((N, 2), np.float32); mix_m = np.zeros((N, 2), np.float32)
def put(buf, y, t, g=0.0):
    i = int(t * SR); j = min(N, i + len(y))
    if j > i >= 0: buf[i:j] += y[:j - i] * db(g)
# ---------- звуки событий ----------
SFX = {}
def sfx(name, t, g=0.0, dur=None, fi=.005, fo=.08, loop=False, f=None):
    if name not in SFX: SFX[name] = act_norm(load(os.path.join(SFXD, name + '.mp3')))
    y = SFX[name]
    if dur:
        n = int(dur * SR)
        if loop and n > len(y): y = np.concatenate([y] * (n // len(y) + 1))
        y = y[:n]
    if f: y = f(y)
    put(mix_s, fades(y, fi, fo), t, g)
PH = lambda y: lp(hp(y, 320), 3300) * 1.6
if not NOSFX:
    B0 = tw('Ты', 1)                                              # «Ты открываешь глаза» (B)
    sfx('truck_idle', 0.0, -15, dur=B0 - .6, fi=.6, fo=1.2, loop=True)
    sfx('hydraulic', tw('ползёт') - .7, -9)
    sfx('press', tw('ползёт') - .1, -6, dur=5.0, fo=1.0)
    sfx('impact', tw('денег', end=True) - .05, -8)
    sfx('rewind', tw('недавно') - .2, -9, dur=1.6, fo=.3)
    sfx('whoosh', B0 - .45, -10)
    sfx('impact', B0 - .02, -4)
    sfx('office', B0 + .2, -21, dur=tw('Друг') - B0, fi=.8, fo=1.0, loop=True)
    sfx('paper', tw('подпись') - .3, -12)
    sfx('pen', tw('подписываешь') + .2, -10)
    sfx('register', tw('снял'), -10)
    sfx('champagne', tw('зовёшь') + .3, -13)
    sfx('money', tw('вкладываете'), -12, dur=1.8, fo=.4)
    sfx('paint', tw('обливает') + .1, -8)
    sfx('horn', tw('клоуном') + .05, -11)
    sfx('kids', tw('Там') - .3, -16, dur=tw('туалете') - tw('Там') + .2, fi=.6, fo=.8, loop=True)
    sfx('bill', tw('бросает', 1) + .1, -10)
    sfx('kick', tw('пинок') - .05, -6)
    sfx('sink', tw('туалете') - .1, -19, dur=tw('Его') - tw('туалете') + .3, fi=.4, fo=.8, loop=True)
    sfx('station', tw('Питер') - .6, -18, dur=line('Юля', 'больным')[1] - tw('Питер') + .8, fi=1.0, fo=1.0, loop=True)
    yk = [w for w in W if w['who'] == 'Юля' and w['w'].startswith('По-моему')][0]
    sfx('train', yk['b'] + .15, -11, fo=1.2)
    sfx('impact', tw('вдруг') - .2, -4)
    sfx('club_in', tw('Миша', 1) + .2, -15, dur=tw('нет,') - tw('Миша', 1) - .1, fi=.4, fo=.03, loop=True)
    sfx('breaker', tw('нет,') - .05, -6)
    sfx('plane', tw('самолёт'), -13, fo=1.5)
    sfx('car', tw('ищешь') - .2, -13)
    sfx('bag', tw('сумку') + .1, -8)
    sfx('ring', tw('Утром') + .1, -15, dur=1.0, fo=.1, f=PH)
    sfx('busy', tw('трубку', 1) - .05, -13, dur=1.6, fo=.2, f=PH)
    sfx('shot_far', tw('никогда.', end=True) + .12, -6)
    sfx('monitor', tw('везёшь') - .2, -18, dur=tw('мчишься') - tw('везёшь'), fi=.6, fo=.8, loop=True)
    sfx('bag', tw('Сумка') + .1, -15)
    sfx('car', tw('мчишься') - .2, -13)
    sfx('protest', tw('акцию,') + .2, -18, dur=4.5, fi=.5, fo=1.0, loop=True)
    sfx('rain', tw('засыпаешь') - .4, -17, dur=tw('рассвете') - tw('засыпаешь') + .4, fi=.6, fo=.8, loop=True)
    sfx('dumpster', tw('баке') - .1, -9)
    sfx('hydraulic', tw('прессом') - .6, -10)
    sfx('press', tw('прессом') - .05, -8, dur=2.2, fo=.8)
    sfx('dawn', tw('рассвете') - .3, -17, dur=3.2, fi=.6, fo=1.0, loop=True)
    sfx('dump', tw('вываливает'), -8)
    sfx('landfill', tw('свалку') - .2, -17, dur=tw('никто') - tw('свалку') + .6, fi=.8, fo=1.0, loop=True)
    sfx('siren', tw('разогнали') - .3, -18, dur=3.0, fi=.4, fo=1.0)
    sfx('vibrate', tw('звонит'), -12)
    sfx('impact', tw('Духлесс') - .03, -3)
# ---------- музыка: куски трека по тактам ----------
BAR = 4 * 60 / 103.4
if not NOMUS:
    M = load(MUSIC)
    def seg(t, T, d, g=0.0, fi=.02, fo=.05, filt=None):
        y = M[int(T * SR):int((T + d) * SR)]
        if filt: y = filt(y)
        put(mix_m, fades(y, fi, fo), t, g)
    def tape_stop(t, T, d=.6, g=0.0):        # плёнка останавливается: скорость 1 → 0, тон вниз
        n = int(d * SR); r = np.linspace(1, 0, n); pos = T * SR + np.cumsum(r); idx = np.clip(pos.astype(int), 0, len(M) - 2)
        y = M[idx] * (1 - (pos - idx))[:, None] + M[idx + 1] * (pos - idx)[:, None]
        put(mix_m, fades(y, .003, .08), t, g)
    B0 = tw('Ты', 1); T0 = 21.0 - B0                                   # раскач трека (21,0 с) — ровно на «Ты открываешь глаза»
    st = tw('недавно') + .45
    seg(0.0, T0, st - 0.0, -3, fi=1.2, fo=.01); tape_stop(st, T0 + st, .6, -3)
    seg(B0, 21.0, 35.8, 0, fi=.01)                                         # раскач 1
    seg(B0 + 35.8, 56.8, 9.2, -1)                                          # провал трека — больница
    tt = B0 + 45.0; te = tw('Питер') - .2
    seg(tt, 66.0, te - tt, -6, filt=lambda y: lp(lp(y, 450), 450))          # туалет — «через стену»
    tf = [w for w in W if w['who'] == 'Макс (фильм)'][0]['a']
    seg(te, 66.0 + (te - tt), tf - te - .15, -2, fo=1.4)                    # вокзал, вопрос Юли — гаснет к цитате Макса
    q2 = [w for w in W if w['who'] == 'Макс (фильм)'][1]['a']
    yk = [w for w in W if w['who'] == 'Юля' and w['w'].startswith('По-моему')][0]
    seg(yk['a'] - .2, 93.5, q2 - yk['a'] - .1, -9, fi=1.0, fo=1.6)            # хвост трека тихо до места второй цитаты
    vd = tw('вдруг') - .2; bk = tw('нет,') - .05
    seg(vd, 21.0, bk - vd, 0, fi=.01, fo=.01); tape_stop(bk, 21.0 + bk - vd, .35, -2)   # раскач 2 — рубильник обрывает
    r1 = bk + 1.2; r2 = tw('трубку', 1) - .15
    seg(r1, 57.0, r2 - r1, -3, fi=.8, fo=.12)                               # ночь, поиск, Вадим — напряжённый провал
    l1 = tw('везёшь') - .3; l2 = [w for w in W if w['who'] == 'Юля' and w['w'].startswith('«Твоё')][0]['a'] - .1
    seg(l1, 103.0 - (l2 - l1), l2 - l1, -7, fi=1.6, fo=1.0)                 # Лёша, сумка, Юля — хвост трека
    k1 = tw('Кроме') - .1; k2 = tw('Духлесс') - .03
    seg(k1, 1.5, k2 - k1, -6, fi=1.2, fo=.02)                               # «Кроме Юли» — вступление
    seg(k2, 21.0, TOT - k2, 0, fi=.01, fo=2.4)                              # «Духлесс» — удар и раскач на выход
# ---------- сведение: музыка проседает под голосом ----------
vm = np.sqrt(np.mean(V ** 2, 1)); fr = int(.01 * SR); ve = np.repeat([vm[i:i + fr].mean() for i in range(0, len(vm), fr)], fr)[:len(vm)]
env = np.zeros(N, np.float32); act = (ve > db(-42)).astype(np.float32)
att, rel = np.exp(-1 / (.03 * SR / fr)), np.exp(-1 / (.35 * SR / fr)); a_ = act[::fr]; e = np.zeros_like(a_); s = 0.0
for i, x in enumerate(a_): s = x + (s - x) * (att if x > s else rel); e[i] = s
env[:len(V)] = np.repeat(e, fr)[:len(V)]
mix_m *= db(-6 * env)[:, None]
voice = np.zeros((N, 2), np.float32); voice[:len(V)] = V
def lufs(x, tmp):
    import soundfile as sf; sf.write(tmp, x, SR)
    r = subprocess.run(['ffmpeg', '-v', 'info', '-nostats', '-i', tmp, '-af', 'ebur128', '-f', 'null', '-'], capture_output=True, text=True).stderr
    return float(re.findall(r'I:\s+(-?[\d.]+) LUFS', r)[-1])
tmp = OUT + '.tmp.wav'
gv = -16 - lufs(voice, tmp)
mus_g = (-25 - lufs(mix_m, tmp)) if mix_m.any() else 0                      # музыка ≈ на 9 дБ тише голоса
y = voice * db(gv) + mix_m * db(mus_g) + mix_s
g = -14 - lufs(y, tmp); y *= db(g)
import soundfile as sf; sf.write(tmp, y, SR)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', tmp, '-af', 'alimiter=limit=0.89:attack=3:release=60:level=disabled', '-ar', str(SR), '-c:a', 'pcm_s16le', OUT], check=True)
os.remove(tmp)
r = subprocess.run(['ffmpeg', '-v', 'info', '-nostats', '-i', OUT, '-af', 'ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True).stderr
print('готово', OUT, round(TOT, 1), 'с;', re.findall(r'I:\s+(-?[\d.]+) LUFS', r)[-1], 'LUFS; пик', re.findall(r'Peak:\s+(-?[\d.]+) dBFS', r)[-1], 'дБ')

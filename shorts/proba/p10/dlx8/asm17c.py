# (07.12) Голос 10.5 с героями. Пример: python3 dlx8/asm17c.py <vo17> <реплики> <выход> <Макс_добился_сам_не_инвалид.wav> юля=larisa макс=evgeniy шеф=alexei лёша=nastya
# Голос 10.5 с голосами героев: реплики в начитке васяна заменяются записями героев (Юля, Лёша, шеф, диспетчер, Макс).
# python3 asm17c.py <папка начитки vo17> <папка реплик cast17> <выход> <Макс из фильма.wav> [юля=larisa] [макс=evgeniy] [шеф=alexei] [лёша=nastya]
import json, re, subprocess, sys, numpy as np, soundfile as sf
VO, CA, OUT, MAX1 = sys.argv[1:5]; SR = 44100
opt = dict(a.split('=') for a in sys.argv[5:]); YU = opt.get('юля', 'larisa'); MX = opt.get('макс', 'evgeniy'); BS = opt.get('шеф', 'alexei'); LE = opt.get('лёша', 'nastya')
def load(p, af=None):
    cmd = ['ffmpeg', '-v', 'error', '-i', p] + (['-af', af] if af else []) + ['-ac', '1', '-ar', str(SR), '-f', 'f32le', '-']
    return np.frombuffer(subprocess.run(cmd, capture_output=True, check=True).stdout, np.float32).copy()
def lufs(y):
    sf.write(OUT + '/_m.wav', y, SR)
    r = subprocess.run(['ffmpeg', '-v', 'info', '-nostats', '-i', OUT + '/_m.wav', '-af', 'ebur128', '-f', 'null', '-'], capture_output=True, text=True).stderr
    return float(re.findall(r'I:\s+(-?[\d.]+) LUFS', r)[-1])
def norm(y, t=-16.0): return y * 10 ** ((t - lufs(y)) / 20)
def trim(y, th=.012):
    i = np.where(np.abs(y) > th)[0]
    return y[max(0, i[0] - int(.02 * SR)):i[-1] + int(.06 * SR)] if len(i) else y
def fade(y, ms=6):
    n = min(int(ms / 1000 * SR), len(y) // 2); y = y.copy()
    if n: y[:n] *= np.linspace(0, 1, n); y[-n:] *= np.linspace(1, 0, n)
    return y
gap = lambda s: np.zeros(int(s * SR), np.float32)
PHONE = 'highpass=f=320,lowpass=f=3300,acompressor=threshold=-20dB:ratio=4,volume=2'
KID = 'rubberband=pitch=1.19:formant=shifted'
def clip(name, af=None, lvl=-16.0): return fade(norm(trim(load(f'{CA}/{name}.mp3', af)), lvl))
def quiet(y, lo, hi):       # самая тихая точка между lo и hi (секунды)
    lo, hi = int(lo * SR), int(hi * SR)
    if hi - lo < int(.02 * SR): return (lo + hi) // 2
    win = int(.01 * SR); st = int(.002 * SR); e = [np.sqrt(np.mean(y[k:k + win] ** 2)) for k in range(lo, hi - win, st)]
    return lo + int(np.argmin(e)) * st + win // 2
def find(W, words):         # индекс первого слова последовательности (сравниваем без знаков)
    cl = lambda s: re.sub(r'[^\wё-]', '', s.lower())
    ws = [cl(w['w']) for w in W]; q = [cl(x) for x in words.split()]
    for i in range(len(ws) - len(q) + 1):
        if ws[i:i + len(q)] == q: return i, i + len(q) - 1
    raise SystemExit('не нашёл: ' + words)
def splice(y, W, reps, base=0.0):
    """reps: [(слова реплики, клип, кто)] → новый звук и карта слов [{a,b,w,who}]"""
    y = norm(y); spans = sorted([(*find(W, s), c, who) for s, c, who in reps])
    out, mp, pos, t0 = [], [], 0, 0.0
    def emit_words(i0, i1, s0, s1, off):   # слова начитки из исходного куска [s0,s1) → новое время
        for w in W[i0:i1 + 1]:
            if w['a'] >= s0 / SR - 1e-3 and w['b'] <= s1 / SR + .05: mp.append({'a': round(w['a'] - s0 / SR + off, 3), 'b': round(w['b'] - s0 / SR + off, 3), 'w': w['w'], 'who': 'васян'})
    prev_i = 0
    for i, j, c, who in spans:
        s0 = quiet(y, W[i - 1]['b'], W[i]['a']) if i > 0 else max(0, int((W[i]['a'] - .03) * SR))
        s1 = quiet(y, W[j]['b'], W[j + 1]['a']) if j + 1 < len(W) else min(len(y), int((W[j]['b'] + .15) * SR))
        piece = fade(y[pos:s0]); emit_words(prev_i, i - 1, pos, s0, base + sum(len(o) for o in out) / SR); out.append(piece)
        out.append(gap(.09)); t = base + sum(len(o) for o in out) / SR
        mp.append({'a': round(t, 3), 'b': round(t + len(c) / SR, 3), 'w': ' '.join(x['w'] for x in W[i:j + 1]), 'who': who})
        out.append(c); out.append(gap(.11)); pos = s1; prev_i = j + 1
    emit_words(prev_i, len(W) - 1, pos, len(y), base + sum(len(o) for o in out) / SR); out.append(fade(y[pos:]))
    return np.concatenate(out), mp
A = load(f'{VO}/d17a.wav'); WA = json.load(open(f'{VO}/d17a.words.json'))['words']
C = load(f'{VO}/d17c.wav'); WC = json.load(open(f'{VO}/d17c.words.json'))['words']
i = [k for k, w in enumerate(WC) if w['w'].startswith('нужен')][0]; cut = quiet(C, WC[i]['b'] - .06, WC[i + 1]['a'] + .06)
WC1 = [w for w in WC if w['b'] <= cut / SR + .01]; WC2 = [dict(w, a=round(w['a'] - cut / SR, 3), b=round(w['b'] - cut / SR, 3)) for w in WC if w['a'] >= cut / SR - .01]
C1, C2 = C[:cut], C[cut:]
M1 = fade(norm(trim(load(MAX1, None), .01)))
yA = [('Помогите! Давит!', clip(f'm1_{MX}', None, -15), 'Макс'), ('Дышите глубже', clip('d1_mariia', PHONE, -17), 'диспетчер')]
yC1 = [('По-моему калека это ты Макс', clip(f'y3_{YU}'), 'Юля')]
yC2 = [('Вы уволены Макс', clip(f'b1_{BS}'), 'шеф'), ('Получишь завтра Помучайся', clip(f'm2_{MX}', None, -15.5), 'Макс'),
       ('Твоё место на помойке', clip(f'y4_{YU}', None, -15.5), 'Юля'), ('Заберёшь меня', clip(f'y5_{YU}', PHONE, -17), 'Юля'), ('Буду', clip(f'm3_{MX}', None, -17), 'Макс')]
for k in ('d17b', 'd17b2', 'd17b3'):
    B = load(f'{VO}/{k}.wav'); WB = json.load(open(f'{VO}/{k}.words.json'))['words']
    yB = [('слабый жадный высокомерный', clip(f'y1_{YU}'), 'Юля'), ('А ты смешной Хороший клоун должен много зарабатывать', clip(f'l1_{LE}', KID), 'Лёша'),
          ('в твоём идеальном мире есть место больным', clip(f'y2_{YU}'), 'Юля')]
    seq, MP, t = [], [], 0.0
    def add(y, m=None):
        global t
        seq.append(y)
        if m: MP.extend(m)
        t += len(y) / SR
    a_, ma = splice(A, WA, yA, t); add(a_, ma); add(gap(.35))
    b_, mb = splice(B, WB, yB, t); add(b_, mb); add(gap(.3))
    MP.append({'a': round(t, 3), 'b': round(t + len(M1) / SR, 3), 'w': 'Я всего добился сам. Я не виноват, что я не инвалид и не урод.', 'who': 'Макс (фильм)'}); add(M1); add(gap(.3))
    c1, mc1 = splice(C1, WC1, yC1, t); add(c1, mc1); add(gap(.3))
    MP.append({'a': round(t, 3), 'b': round(t + 4.0, 3), 'w': '(вторая цитата Макса из фильма — ждём запись экрана 00:54:05–00:54:20)', 'who': 'Макс (фильм)'}); add(gap(4.0)); add(gap(.3))
    c2, mc2 = splice(C2, WC2, yC2, t); add(c2, mc2)
    y = np.concatenate(seq); y = y / max(1, np.max(np.abs(y)) / .97)
    sf.write(f'{OUT}/{k}-герои.wav', y, SR); json.dump({'dur': round(len(y) / SR, 3), 'words': MP}, open(f'{OUT}/{k}-герои.words.json', 'w'), ensure_ascii=False, indent=0)
    print(k, 'длина', round(len(y) / SR, 2), 'с; реплик героев', sum(1 for m in MP if m['who'] not in ('васян',)))

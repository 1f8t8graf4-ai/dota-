# Сводка по Династии: где ложатся склейки — на доли, на слова, на звуки-удары.
# python3 -I tools/dyn/beat_pool.py <папка с json/npz> <папка с роликами> id1 id2 ...
import sys, json, subprocess, numpy as np
D, VD = sys.argv[1], sys.argv[2]; ids = sys.argv[3:]
rng = np.random.default_rng(7)

def nearest(e, g):
    g = np.asarray(g); k = np.searchsorted(g, e)
    c = [g[m] for m in (k - 1, k) if 0 <= m < len(g)]
    return min((e - x for x in c), key=abs)

def next_after(e, g):
    g = np.asarray(g); k = np.searchsorted(g, e - 1e-6)
    return (g[k] - e) if k < len(g) else np.nan

def audio_onsets(v, hi=True):
    SR = 22050
    a = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', v, '-vn', '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'],
                                     capture_output=True).stdout, '<f4').astype(np.float64)
    hop, nf = 256, 1024
    fr = (len(a) - nf) // hop
    idx = np.arange(nf)[None, :] + hop * np.arange(fr)[:, None]
    S = np.abs(np.fft.rfft(a[idx] * np.hanning(nf), axis=1)); fq = np.fft.rfftfreq(nf, 1 / SR)
    # «удар/свист»: широкий шум сверху 2–9 кГц — так звучат whoosh и impact, голос там слабее
    band = (fq >= 2000) & (fq <= 9000)
    e = np.log(S[:, band].sum(1) + 1e-6)
    o = np.maximum(0, np.diff(e, prepend=e[0]))
    o = np.convolve(o, np.ones(3) / 3, 'same')
    th = np.percentile(o, 97)
    pk = [i for i in range(2, len(o) - 2) if o[i] >= th and o[i] == o[i - 2:i + 3].max()]
    return np.array(pk) * hop / SR

tot = {'ph': [], 'nw': [], 'nw_null': [], 'snd': [], 'snd_null': [], 'cut_shot': []}
for i in ids:
    r = json.load(open(f'{D}/{i}.json'))
    beats = np.array(r['beats']); P = np.median(np.diff(beats))
    cuts = np.array(r['cuts']); hits = np.array(r['hits']); W = np.array(r.get('words', []))
    # фаза склеек внутри доли (0 = на доле)
    tot['ph'] += [((nearest(c, beats) / P) + 0.5) % 1 - 0.5 for c in cuts]
    # склейка чуть раньше слова: следующее слово через 0–250 мс
    nw = np.array([next_after(c, W) for c in cuts]); nw = nw[~np.isnan(nw)]
    tot['nw'].append(float(((nw >= 0) & (nw <= 0.25)).mean()))
    nul = []
    for _ in range(200):
        sh = cuts + rng.uniform(-0.7, 0.7); x = np.array([next_after(c, W) for c in sh]); x = x[~np.isnan(x)]
        nul.append(((x >= 0) & (x <= 0.25)).mean())
    tot['nw_null'].append(float(np.mean(nul)))
    # звук-удар рядом с ударом картинки
    on = audio_onsets(f'{VD}/{i}.mp4')
    hs = np.array([abs(nearest(h, on)) <= 0.06 for h in hits]).mean()
    nul = []
    for _ in range(200):
        sh = hits + rng.uniform(-0.7, 0.7); nul.append(np.array([abs(nearest(h, on)) <= 0.06 for h in sh]).mean())
    tot['snd'].append(float(hs)); tot['snd_null'].append(float(np.mean(nul)))
    print(i, 'BPM', round(r['bpm'], 1), '| склейка за 0–250 мс до слова:', round(tot['nw'][-1], 2), 'случайно', round(tot['nw_null'][-1], 2),
          '| звук-удар ±60 мс у удара картинки:', round(hs, 2), 'случайно', round(np.mean(nul), 2), '| звуковых ударов:', len(on))
ph = np.array(tot['ph'])
h, _ = np.histogram(ph, bins=8, range=(-0.5, 0.5))
print('фаза склеек в доле (8 корзин, середина = на доле):', h.tolist(), 'всего', len(ph))
print('доля склеек в ±1/8 доли от доли:', round(float((np.abs(ph) <= 0.125).mean()), 3), '(случайно 0.25)')

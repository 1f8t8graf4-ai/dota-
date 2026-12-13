# Сетка бита у трека целиком: python3 -I tools/dyn/beats.py <трек> [начало конец]
import sys, json, subprocess, numpy as np
p = sys.argv[1]; SR = 22050
a = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'],
                                 capture_output=True).stdout, '<f4').astype(np.float64)
hop, nf = 256, 2048
fr = (len(a) - nf) // hop
idx = np.arange(nf)[None, :] + hop * np.arange(fr)[:, None]
S = np.abs(np.fft.rfft(a[idx] * np.hanning(nf), axis=1)); fq = np.fft.rfftfreq(nf, 1 / SR)
lo = np.log(S[:, (fq >= 35) & (fq <= 120)].sum(1) + 1e-6); o = np.maximum(0, np.diff(lo, prepend=lo[0]))
fl = np.log(S[:, (fq >= 30) & (fq <= 8000)] + 1e-6); flux = np.maximum(0, np.diff(fl, axis=0, prepend=fl[:1])).mean(1)
fo = SR / hop
def norm(x):
    x = np.convolve(x, np.hanning(5) / np.hanning(5).sum(), 'same'); return x / (x.std() + 1e-9)
on = norm(o) + 0.5 * norm(flux)
oc = on - on.mean(); ac = np.correlate(oc, oc, 'full')[len(oc) - 1:]
bpms = np.arange(60, 200.1, 0.05); lags = 60 / bpms * fo
sc = np.interp(lags, np.arange(len(ac)), ac) * np.exp(-0.5 * (np.log2(bpms / 115) / 0.9) ** 2)
order = np.argsort(-sc)
bpm = float(bpms[order[0]]); P = 60 / bpm * fo
nn = len(on); score = on.copy(); back = -np.ones(nn, int)
taus = np.arange(int(P * 0.5), int(P * 2) + 1); pen = -100 * np.log(taus / P) ** 2
for t in range(nn):
    pr = t - taus; m = pr >= 0
    if m.any():
        c = score[pr[m]] + pen[m]; j = np.argmax(c)
        if c[j] > 0: score[t] = on[t] + c[j]; back[t] = pr[m][j]
t = nn - 1 - int(P) + int(np.argmax(score[nn - 1 - int(P):])); bt = [t]
while back[t] >= 0: t = back[t]; bt.append(t)
beats = np.array(bt[::-1]) / fo
# сильные доли: где громче удар в басу (первая доля такта)
bi = (beats * fo).astype(int); bi = bi[bi < nn]
lov = np.convolve(o, np.ones(3), 'same')[bi]
# фаза такта из 4: какая из 4 позиций самая сильная
ph = [float(lov[k::4].mean()) for k in range(4)]
down = int(np.argmax(ph))
print(json.dumps({'bpm': round(bpm, 2), 'period': round(60 / bpm, 4), 'n': len(beats), 'conf': round(float(on[bi].mean() / on.mean()), 2),
                  'bar_phase_strength': [round(x, 2) for x in ph], 'downbeat_index_mod4': down}))
if len(sys.argv) > 3:
    s0, s1 = float(sys.argv[2]), float(sys.argv[3])
    sel = [(round(b - s0, 3), (k % 4 == down)) for k, b in enumerate(beats) if s0 - 0.01 <= b <= s1]
    print('доли в окне (от начала окна, сек; True = первая доля такта):')
    print(sel)
json.dump({'bpm': bpm, 'beats': beats.tolist(), 'down': down}, open(sys.argv[1].split('/')[-1] + '.beats.json', 'w'))

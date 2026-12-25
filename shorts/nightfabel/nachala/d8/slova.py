"""Время каждого слова текста по голосу: распознаём голос с временем слов и сопоставляем с tekst.txt.

python slova.py голос.wav slova.json — любой голос (черновой Piper или чистовой), картинка встаёт по словам сама.
"""
import json, re, subprocess, sys
from difflib import SequenceMatcher
from pathlib import Path
import numpy as np
from faster_whisper import WhisperModel

HERE = Path(__file__).resolve().parent
norm = lambda w: w.lower().replace("ё", "е")
lines = [l.strip() for l in (HERE / "tekst.txt").read_text(encoding="utf-8").splitlines() if l.strip()]
ref = []  # (слово как в тексте, номер строки)
for n, l in enumerate(lines):
    for w in re.findall(r"[\w-]+", l.replace("Духless", "Духлесс")):
        ref.append((w, n))
a = subprocess.run(["ffmpeg", "-v", "error", "-i", sys.argv[1], "-ac", "1", "-ar", "16000", "-f", "s16le", "-"], capture_output=True).stdout
x = np.frombuffer(a, np.int16).astype(np.float32) / 32768
m = WhisperModel("mobiuslabsgmbh/faster-whisper-large-v3-turbo", device="cpu", compute_type="int8", cpu_threads=4)
seg, _ = m.transcribe(x, language="ru", beam_size=1, word_timestamps=True)
hyp = []
for s in seg:
    for w in s.words:
        for p in re.findall(r"[\w-]+", w.word):
            hyp.append((norm(p), w.start, w.end))
sm = SequenceMatcher(a=[norm(w) for w, _ in ref], b=[h[0] for h in hyp], autojunk=False)
T = [None] * len(ref)
for i, j, k in sm.get_matching_blocks():
    for q in range(k):
        T[i + q] = (hyp[j + q][1], hyp[j + q][2])
# пропуски — делим поровну между соседями
for i in range(len(T)):
    if T[i] is None:
        a0 = next((T[k][1] for k in range(i - 1, -1, -1) if T[k]), 0.0)
        j = next((k for k in range(i + 1, len(T)) if T[k]), None)
        b0 = T[j][0] if j is not None else a0 + 0.4
        n = (j if j is not None else len(T)) - i + 1
        T[i] = (a0 + (b0 - a0) * 1 / n, a0 + (b0 - a0) * 2 / n)
miss = sum(1 for i in range(len(ref)) if not any(i >= b[0] and i < b[0] + b[2] for b in sm.get_matching_blocks()))
out = [dict(w=w, n=n, a=round(t[0], 3), b=round(t[1], 3)) for (w, n), t in zip(ref, T)]
Path(sys.argv[2]).write_text(json.dumps(dict(dur=len(x) / 16000, words=out), ensure_ascii=False, indent=0), encoding="utf-8")
print("слов", len(out), "не найдено", miss, "длина", round(len(x) / 16000, 2))

import json, re, subprocess, difflib, numpy as np, sys
from faster_whisper import WhisperModel
m = WhisperModel("small", device="cpu", compute_type="int8", cpu_threads=2)
a = np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",sys.argv[1],"-ac","1","-ar","16000","-f","f32le","-"],capture_output=True).stdout,"f4")
seg, _ = m.transcribe(a, language="ru", word_timestamps=True, vad_filter=False, beam_size=3, initial_prompt="Миша Вуду, Вадим, Макс Андреев, Духлесс.")
R = [(w.word.strip(), round(float(w.start),2), round(float(w.probability),2)) for s in seg for w in s.words]
nn = lambda s: re.sub("[^а-я0-9]", "", s.lower().replace("ё", "е"))
L = json.load(open("golos.json")); A, B = [nn(w[0]) for w in L], [nn(w[0]) for w in R]
for t, i, j, u, v in difflib.SequenceMatcher(None, A, B, False).get_opcodes():
    if t != "equal": print("текст:", " ".join(A[i:j]), "| слышно:", " ".join(B[u:v]), "| с", round(L[min(i, len(L)-1)][1], 1))
print("неуверенно:", [x for x in R if x[2] < 0.45])

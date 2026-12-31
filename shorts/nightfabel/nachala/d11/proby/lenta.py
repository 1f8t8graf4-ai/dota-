"""Просчёт сцен 1–8 одним процессом на сцену: движок собирается один раз, проходов на кадр столько, сколько нужно движению.
  python lenta.py папка масштаб s05 s06 s04 s00        (окружение: . okr.sh, NOCAP=1 G14=1)
Куски по 40 кадров; готовые не пересчитываются: правишь кадр — удали его кусок и запусти снова."""
import os, subprocess, sys, time
from multiprocessing import Pool, TimeoutError

os.environ.update(NOCAP="1", G14="1")
sys.path.insert(0, os.environ["D11"])
import schet

G = schet.G
import vremya14
KADROV = {k: round(v * 30) for k, v in vremya14.DUR.items()}
# (с кадра, по кадр, проходов); что не названо, считается в три прохода
BYSTRO = {}
for m_ in KADROV:  # быстрые места называет сама сцена: BYSTRO = [(с секунды, по секунду, проходов)]
    BYSTRO[m_] = []


def prohodov(m, n):
    import importlib
    return next((p for a, b, p in getattr(importlib.import_module(m), "BYSTRO", []) if a * 30 <= n < b * 30), 3)


def job(a):
    m, n, z = a
    G.NMIN = G.NMAX = prohodov(m, n)
    return schet.job((m, n / 30, z))


def porciya(nado, m, N, z, o, w):
    p = Pool(int(os.environ.get("PR", 4))); R = p.imap(job, [(m, n, z) for _, a, b in nado for n in range(a, b)], 1)
    for i, a, b in nado:
        s, f = time.time(), f"{o}/{m}-{i:02d}.mp4"
        ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{w}x{w * 16 // 9}", "-r", "30", "-i", "-", *FF, f + ".tmp.mp4"], stdin=subprocess.PIPE)
        for _ in range(a, b):
            try:
                k = R.next(timeout=float(os.environ.get("ZHDU", 420)))
            except TimeoutError:  # рабочего убило: он молчит вечно. Гасим всех и выходим, готовые куски целы
                print("рабочий пропал, выхожу", flush=True); ff.kill(); [q.kill() for q in p._pool]; os._exit(3)
            ff.stdin.write(k.tobytes())
        ff.stdin.close()
        assert ff.wait() == 0
        os.rename(f + ".tmp.mp4", f)
        print(time.strftime("%H:%M"), m, f"{b}/{N}", f"{(time.time() - s) / (b - a):.1f} с на кадр", flush=True)
    p.close(); p.join()


def main():
    o, z = os.path.abspath(sys.argv[1]), float(sys.argv[2])
    w = int(round(1080 * z / 2) * 2)
    for m in sys.argv[3:]:
        N, K = KADROV[m], 40
        kus = [(i, a, min(a + K, N)) for i, a in enumerate(range(0, N, K))]
        nado = [q for q in kus if not os.path.exists(f"{o}/{m}-{q[0]:02d}.mp4")]
        if nado:
            schet.build(G.clip(m), [n / 30 for _, a, b in nado for n in range(a, b)])
            c = int(os.environ.get("PORC", 2))
            for g in range(0, len(nado), c):  # на каждые два куска новые рабочие: память у них растёт, а подменять их на ходу нельзя, виснут
                porciya(nado[g:g + c], m, N, z, o, w)
        open(f"{o}/{m}.txt", "w").write("".join(f"file {m}-{i:02d}.mp4\n" for i, _, _ in kus))
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", f"{o}/{m}.txt", "-c", "copy", f"{o}/{m}.mp4"], check=True)
        print(m, "готова", flush=True)


FF = ["-vf", "scale=out_color_matrix=bt709:out_range=tv", "-c:v", "libx264", "-crf", os.environ.get("CRF", "13"), "-preset", "medium", "-pix_fmt", "yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-movflags", "+faststart"]
if __name__ == "__main__":
    main()

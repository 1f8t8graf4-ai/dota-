"""Чистовой просчёт по кадрам: python chist.py папка процессов модуль:кадр_с:кадр_по [масштаб]
Кадр общей ленты ложится файлом 00001.jpg, готовые пропускаются: счёт можно оборвать и продолжить, а переделанную сцену — досчитать отдельно.
Нужны KARTA и GOLOS, как у schet.py; NMIN/NMAX — проходов на кадр."""
import os, sys, time

if len(sys.argv) > 3 and sys.argv[3].startswith("mir:"):  # быстрые пролёты над участками: проходов больше, чтобы смаз не шёл полосами
    os.environ["NMAX"] = str(max(14, int(os.environ.get("NMAX", 14))))
import schet as S
from schet import cv2

Q = [cv2.IMWRITE_JPEG_QUALITY, 97, cv2.IMWRITE_JPEG_SAMPLING_FACTOR, cv2.IMWRITE_JPEG_SAMPLING_FACTOR_444]


def odin(a):
    k, i, z, f = a
    im = S.job_k((k, i, z))
    cv2.imwrite(f + ".t.jpg", im, Q)
    os.replace(f + ".t.jpg", f + ".jpg")
    return i


if __name__ == "__main__":
    from multiprocessing import Pool

    d, n, q = sys.argv[1], int(sys.argv[2]), sys.argv[3]
    z = float(sys.argv[4]) if len(sys.argv) > 4 else 1.0
    k, a, b = q.split(":")
    os.makedirs(d, exist_ok=True)
    A = [(k, i, z, os.path.join(d, "%05d" % i)) for i in range(int(a), int(b), int(os.environ.get("SHAG", 1)))]  # SHAG=3 — черновик через три кадра
    A = [x for x in A if not os.path.exists(x[3] + ".jpg")]
    if A:
        s0 = time.time()
        S.build(S.G.clip(k), [S.KARTA["t"][x[1]] for x in A])
        s1 = time.time()
        with Pool(n) as p:
            for j, _ in enumerate(p.imap_unordered(odin, A, 1)):
                if j % 30 == 29:
                    print(f"{k}: {j + 1}/{len(A)}, {time.time() - s1:.0f} с", flush=True)
        print(f"{k}: готово, {len(A)} кадров, сборка {s1 - s0:.0f} с, счёт {time.time() - s1:.0f} с", flush=True)

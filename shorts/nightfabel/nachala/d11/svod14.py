"""Сведение второй подачи текста (титры titry-vtoroy.txt): та же обработка фона, что в svod13, голос сырой.
Запись идёт на 25 секунд дольше, поэтому трек продлён целыми фразами по четыре такта: две в громкой части, одна в тихой, две после удара.
Удар — на «полигон», тихая часть — с «снег», в зеркале трек глохнет, перед «Живым» смолкает.

  python svod14.py голос.wav звуки.wav трек.mp3 с_музыкой.wav без_музыки.wav"""
import sys
import numpy as np
import svod13 as S

R, TAKT, PER = S.R, S.TAKT, S.PER
UDAR, ZERK, TISH, HVOST, KON = 85.84, 125.30, 128.95, 132.30, 138.27
S.UDAR = UDAR
Q0 = 73.85  # где в ролике начинается тихая часть
S.HOD = [(0, 9), (1.9, 8), (18.2, 7.5), (18.44, 0), (Q0 - 0.1, -0.5), (Q0 + 0.3, 6), (84.3, 6.5), (84.8, 4), (84.95, -60), (UDAR - 0.03, -60), (UDAR - 0.01, 1), (UDAR + 1.34, 0), (UDAR + 7.04, 0), (UDAR + 7.34, 6), (UDAR + 9.64, 6),
         (UDAR + 9.94, 0), (ZERK, -0.5), (ZERK + 0.25, 1.5), (TISH - 0.3, 1.0), (TISH, -60), (HVOST - 0.1, -60), (HVOST + 0.5, 5), (HVOST + 1.2, 7), (KON - 1.4, 6), (KON - 0.2, -20), (KON, -60)]
S.GLUH = [(0, 0), (ZERK - 0.05, 0), (ZERK + 0.25, 1), (HVOST + 1.0, 1), (HVOST + 1.3, 0)]


def povtor(A, a, n):
    """n раз сыграть четыре такта перед точкой a ещё раз; → дорожка и насколько она стала длиннее."""
    s = 0.0
    for _ in range(n):
        A, _s = S.sshit(A, a + s, a + s - PER)
        s += PER
    return A, s


def muzyka(p, n):
    q = S.chit(p)
    i0 = max(0, int(np.argmax(np.abs(q.mean(1)) > 0.01)) - int(0.004 * R))
    x = np.convolve(np.abs(q[int(65.88 * R) : int(66.12 * R)].mean(1)), np.ones(96) / 96, "same")
    d2 = 65.88 + int(np.argmax(x > 0.45 * x.max())) / R
    A = q[: int((d2 + 2) * R)]
    A, s1 = povtor(A, 1.92 + 16 * TAKT, 2)
    A, s2 = povtor(A, d2 + s1 - 0.5 * TAKT, 1)  # тихая фраза ещё раз
    B, s3 = povtor(q[int(d2 * R) - 48 :], 1.92 + 37 * TAKT - d2, 2)
    o = np.zeros((n, 2), "f4")
    k = int(UDAR * R) - 48
    A = A[i0 : i0 + k]
    o[: len(A)] = A
    o[k : k + len(B)] = B[: n - k]
    h = int(HVOST * R)
    H = q[int(94.23 * R) :][: n - h]
    o[h:] = 0
    o[h : h + len(H)] = H
    print("до удара дорожки хватает на %.2f из %.2f; громкое после удара до %.2f" % (len(A) / R, k / R, UDAR + (89.0 - d2) + s3))
    return o


S.muzyka = muzyka
if __name__ == "__main__":
    S.main(*sys.argv[1:6])

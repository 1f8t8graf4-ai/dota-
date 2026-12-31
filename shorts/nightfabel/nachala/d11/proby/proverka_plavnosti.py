"""Проверка плавности готовой сцены: ищет кадры-запинки, где часть картинки стоит, а до и после движется.
  python proby/proverka_plavnosti.py film/s05.mp4 …   Склейки и резкие толчки пропускает: запинкой считается место, где стоящие кадры повторяются."""
import sys, cv2, numpy as np
for F in sys.argv[1:]:
    c = cv2.VideoCapture(F)
    G = []
    while True:
        ok, im = c.read()
        if not ok:
            break
        G.append(cv2.resize(cv2.cvtColor(im, cv2.COLOR_BGR2GRAY), (90, 160), interpolation=cv2.INTER_AREA).astype("f4"))
    G = np.array(G)
    D = np.abs(np.diff(G, axis=0))
    n = len(D)
    B = D[:, :160, :].reshape(n, 8, 20, 6, 15).mean((2, 4)).reshape(n, -1)  # 48 клеток
    cut = D.mean((1, 2)) > 18
    Z = np.zeros(n, int)
    for i in range(1, n - 1):
        if cut[i - 1 : i + 2].any():
            continue
        a, b, d = B[i - 1], B[i], B[i + 1]
        s = (np.minimum(a, d) > 1.2) & (b < 0.45 * np.minimum(a, d))
        Z[i] = s.sum()
    M = []
    for i in np.where(Z >= 2)[0]:
        if M and i - M[-1][1] <= 6:
            M[-1][1] = i; M[-1][2] += 1; M[-1][3] = max(M[-1][3], Z[i])
        else:
            M.append([i, i, 1, Z[i]])
    M = [m for m in M if m[2] >= 3]
    print(F.split("/")[-1], "запинок:", len(M), "; ".join(f"{(m[0]+1)/30:.2f}–{(m[1]+1)/30:.2f} с ({m[2]} кадров, клеток до {m[3]} из 48)" for m in M))

"""Проверка готовых хватов (hvaty15.json): большой палец обязан стоять с другой стороны вещи, чем остальные.
  python proby/proverka_hvatov.py      — печатает угол вокруг вещи от большого до указательного и среднего.
Судим по указательному, меньше 60° — хват сломан: в кулаке вокруг тонкого прута средний сам заходит под большой, это нормально.
Граница взята по хватам, просмотренным глазами: у сломанных 35 и 40°, у хороших 78–106°. Вырезку в настоящую величину всё равно смотреть.
Касание этого не ловит: у старого «прута» подушечки лежали на вещи, но большой был рядом с указательным."""
import json, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import hvat15 as H

D = json.load(open(H.FN))
ploho = []
for n in D:
    if n not in H.ZAK or n in ("лист", "ткань", "пачка"):  # у листа стороны проверяет сам подбор
        continue
    c, R, h, sdf = np.array(D[n]["c"]), np.array(D[n]["R"]), D[n]["h"], H.ZAK[n]["sdf"]()
    A = {}
    for i, f in enumerate(H.FI):
        Q = (H.palec(i, D[n]["A"][f])[0] * h - c) @ R
        q = Q[sdf(Q) < 0.004]
        if len(q):
            A[f] = np.arctan2(q[:, 1].mean(), q[:, 0].mean())
    d = [np.degrees(abs((A["thumb"] - A[f] + np.pi) % (2 * np.pi) - np.pi)) for f in ("index", "middle") if f in A and "thumb" in A]
    ok = bool(d) and d[0] >= 60
    print("годится" if ok else "СЛОМАН ", n, [round(x) for x in d])
    ok or ploho.append(n)
print("сломаны:", ploho or "нет")

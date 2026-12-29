"""Чистый кадр обложки: python oblozhka_kadr.py масштаб выход.png "-7.6,4.3,3.75,41" (сцена obl01, язык из YAZ); заголовок кладёт oblozhka_titul.py."""
import os, sys

import schet as S, cv2, numpy as np
import p01
z, out = float(sys.argv[1]), sys.argv[2]
S.G.OPEN = 0.02
c = S.G.clip("obl01"); t = p01.HIT + 0.9
S.build(c, [t])
R = []
for k in sys.argv[3:]:
    os.environ["KAM"] = k
    R.append(S.G.frame("obl01", t, z, False, int(round(1080 * z / 2) * 2)))
cv2.imwrite(out, np.hstack(R))

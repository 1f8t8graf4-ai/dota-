"""Чужой мужик тем же пером, что новый Вадим: свет на лице нарисован, одежда ровными тонами, кудри крупными прядями, рот по буквам."""
import inspect
import numpy as np
import muzh12 as MZ, grafika14 as GR, golovy10 as G10, obem11 as Ob
from risunok import SKIN, mixc

W = MZ.W
GR.VOZD[W] = ("ffb45c", "ff3448", 0.85)
G10.GOL[W] = GR._s_vozduhom(W, G10.GOL[W], 70, 44)
SKIN[W].update(hi="f4bc8c", base="dda67c", mid="bc7c60", shade="86483f", glow="ffd49c")
b_ = SKIN[W]["base"]
GR.ROVNO[W] = Ob.mat2(b_, b_, mixc(b_, "7a4650", 0.14), "5c2c38", b_, mixc(b_, "7a4650", 0.10), hard=0, hiw=0.0, line=0.45, tex=1)
GR.TEMN = np.concatenate([GR.TEMN, np.ones((0, 3))])
Ob.MAT[W]["kozha"] = GR.ROVNO[W]
Ob.MAT[W]["volos"] = GR.ROVNO[W]
GR.KTO = (*GR.KTO, W)
for n_ in ("tkan", "rub"):
    GR.TKANI[Ob.MAT[W][n_]] = 1
MZ.KUD = Ob.mat2("4c3a38", "2c2024", "120c10", "070508", "b08c80", "382a2c", hard=0, hiw=0.40, line=0.35)
s_ = inspect.getsource(MZ._kudri)
for a_, b2_ in (("r.uniform(8.5, 13.0)", "r.uniform(14.0, 21.0)"), ("/ 12.0", "/ 14.0"), ("r.uniform(3.1, 4.3)", "r.uniform(5.0, 7.0)"), ("r.uniform(0.75, 1.25)", "r.uniform(0.38, 0.62)"), ("y += 8.0", "y += 9.5"), ("r.uniform(2.0, 9.0)", "r.uniform(1.0, 7.0)")):
    assert a_ in s_, a_
    s_ = s_.replace(a_, b2_)
exec(s_, MZ.__dict__)

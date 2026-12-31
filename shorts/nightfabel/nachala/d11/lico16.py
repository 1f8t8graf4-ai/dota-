"""Лицо Юли мягче (31.12, «почему она криповая»): без ломаных граней на лбу и щеке, взгляд живой, брови ровные. Подключать последним."""
import obsch14, bolnitsa14, figury15
import golovy10 as G10, yulya11 as YU, obem11 as Ob
from risunok import *

W = YU.W
_g16 = G10.GOL[W]
SILA16 = 0.42


def _golova(p, st, sv):
    P0, l0 = Pero.P, YU.lob

    def P(s, col, *z, a=1.0, blur=0.0, **k):
        if a < 0.5 and 0 < blur < 1.7:  # грань: тише и мягче
            a, blur = a * SILA16, 3.2 + 1.5 * blur
        return P0(s, col, *z, a=a, blur=blur, **k)

    Pero.P, YU.lob = P, lambda *q, **k: None
    st = {**st, "bi": st.get("bi", 0) + 0.42, "bo": st.get("bo", 0) - 0.04}  # брови домиком делали её жалкой
    try:
        return _g16(p, st, sv)
    finally:
        Pero.P, YU.lob = P0, l0


G10.GOL[W] = _golova
Ob.MAT[W]["volos"] = Ob.mat2("4a302a", "33221d", "221613", "120a0a", "a87c6a", "2c1d1a", hard=0, hiw=0.30, line=0.14, tex=1)  # тень в волосах коричневая, а не чёрная

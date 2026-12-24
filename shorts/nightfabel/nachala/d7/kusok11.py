"""Одиннадцатый кусок «Подписи»: «Давит!» → «Дышите глубже» → Юля звонит → полиция → три секунды → «МАКС АНДРЕЕВ» → «ДУХLESS»."""
import baza
import t13

A = t13.T0
SHOTS, DUR, top = t13.SHOTS, t13.DUR, t13.top
TITLES = [(q, min(e, DUR)) for q, e in baza.TITLES if A - 0.05 < q[0][1] < DUR]

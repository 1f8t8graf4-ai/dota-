"""Десятый кусок «Подписи»: «ЛЁШЕ» → монитор → контакты → табличка у бака → крышка → мусоровоз."""
import baza
import t12

A = t12.T0
SHOTS, DUR, top = t12.SHOTS, t12.DUR, t12.top
TITLES = [(q, min(e, DUR)) for q, e in baza.TITLES if A - 0.05 < q[0][1] < DUR]

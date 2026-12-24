"""Третий кусок «Подписи»: проектор → наклейка слетает → бегемоты на экране → «ПАРИЖ»: OUI → сейф под подпись."""
import baza
import t05

A = t05.T0
SHOTS, DUR, top = t05.SHOTS, t05.DUR, t05.top
TITLES = [(q, min(e, DUR)) for q, e in baza.TITLES if A - 0.05 < q[0][1] < DUR]

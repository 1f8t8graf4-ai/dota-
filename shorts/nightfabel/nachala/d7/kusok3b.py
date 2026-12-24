"""Третий кусок «Подписи»: проектор → бегемоты → босс из Парижа человеком → сейф под подпись."""
import baza
import t05m as t05

A = t05.T0
SHOTS, DUR, top = t05.SHOTS, t05.DUR, t05.top
TITLES = [(q, min(e, DUR)) for q, e in baza.TITLES if A - 0.05 < q[0][1] < DUR]

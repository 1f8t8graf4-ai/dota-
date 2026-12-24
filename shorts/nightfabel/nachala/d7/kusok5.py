"""Пятый кусок «Подписи»: три пятна → рюкзак Юли → шубы → визитка → нос → больница."""
import baza
import t07

A = t07.T0
SHOTS, DUR, top = t07.SHOTS, t07.DUR, t07.top
TITLES = [(q, min(e, DUR)) for q, e in baza.TITLES if A - 0.05 < q[0][1] < DUR]

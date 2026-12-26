"""122–134 с (общая шкала): Вадим в зеркале и его пропуск в луже — рисунком, остальное как в ../d7/kusok9.py."""
import baza
import t11p as t11

A = t11.q.T0
SHOTS, DUR, top = t11.SHOTS, t11.DUR, t11.top
TITLES = [(q, min(e, DUR)) for q, e in baza.TITLES if A - 0.05 < q[0][1] < DUR]

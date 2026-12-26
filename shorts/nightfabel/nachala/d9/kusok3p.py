"""30–43 с: босс из Парижа плоским рисунком, остальное как в ../d7/kusok3b.py."""
import baza
import kusok3b as k
import t05p as q

SHOTS = [({k.t05.s4: q.s4}.get(f, f), a, e) for f, a, e in k.SHOTS]
DUR, top, TITLES = k.DUR, k.top, k.TITLES

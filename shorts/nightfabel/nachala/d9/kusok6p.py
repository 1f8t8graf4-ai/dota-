"""78–92 с (общая шкала): шеф находит пакет плоским рисунком, остальное как в ../d7/kusok6b.py."""
import baza
import kusok6b as k
import t09p as q

SHOTS = [({k.t09m.s5a: q.s5a}.get(f, f), a, e) for f, a, e in k.SHOTS]
DUR, top, TITLES = k.DUR, k.top, k.TITLES

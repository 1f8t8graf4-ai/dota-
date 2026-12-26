"""92–107 с (общая шкала): «ШЕФ ВСЁ ЗНАЕТ» и «Не глядя?», остальное как в ../d7/kusok7b.py."""
import baza
import kusok7b as k
import t09p as q

SHOTS = [({k.t09m.s5b: q.s5b, k.t09m.s6a: q.s6a}.get(f, f), a, e) for f, a, e in k.SHOTS]
DUR, top, TITLES = k.DUR, k.top, k.TITLES

"""107–122 с (общая шкала): шеф у таблички, Миша с сумкой, «заодно», Вадим у стекла — плоским рисунком, остальное как в ../d7/kusok8b.py."""
import t10p as p
import t09p as s
import kusok8b as k

SHOTS = [({k.t09m.s1c: s.s1c, k.t10.s5: p.s5, k.t10.s8: p.s8, k.t10.s9: p.s9}.get(f, f), a, e) for f, a, e in k.SHOTS]
DUR, top, TITLES = k.DUR, k.top, k.TITLES

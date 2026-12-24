"""92–107 с заново: шеф человеком — папка «всё знает», коробка «на пенсию», «не глядя?»."""
import baza
import t09, t09m

A = t09.T0
SHOTS, DUR, top = [({t09.s5: t09m.s5b, t09.s6: t09m.s6a}.get(f, f), a, q) for f, a, q in t09.SHOTS], t09.DUR, t09.top
TITLES = [(q, min(e, DUR)) for q, e in baza.TITLES if A - 0.05 < q[0][1] < DUR]

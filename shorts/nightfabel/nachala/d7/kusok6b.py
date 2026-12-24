"""78–92 с заново: пакет находит сам шеф."""
import baza
import t08, t09m

A = t08.T0
SHOTS, DUR, top = [(t09m.s5a if f is t08.s5 else f, a, q) for f, a, q in t08.SHOTS], t08.DUR, t08.top
TITLES = [(q, min(e, DUR)) for q, e in baza.TITLES if A - 0.05 < q[0][1] < DUR]

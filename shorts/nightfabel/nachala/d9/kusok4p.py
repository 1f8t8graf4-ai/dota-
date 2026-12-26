"""23,5–30,3 с плоским шефом, с титрами черновика."""
import baza
import t04p as q

SHOTS, DUR, top = q.SHOTS, q.DUR, q.top
TITLES = [(a, min(e, DUR)) for a, e in baza.TITLES if q.SHOTS[0][1] - 0.05 < a[0][1] < DUR]

"""45,3–49,5 с с Мишей вместо куклы, с титрами черновика."""
import baza
import t06n as q

A = q.SHOTS[0][1]
SHOTS, DUR, top = q.SHOTS, q.DUR, q.top
TITLES = [(a, min(e, DUR)) for a, e in baza.TITLES if A - 0.05 < a[0][1] < DUR]

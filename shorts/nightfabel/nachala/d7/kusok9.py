"""Девятый кусок «Подписи»: сумка за спиной → газ → с места в дождь → силуэт в зеркале → бейдж в луже."""
import baza
import t11

A = t11.T0
SHOTS, DUR, top = t11.SHOTS, t11.DUR, t11.top
TITLES = [(q, min(e, DUR)) for q, e in baza.TITLES if A - 0.05 < q[0][1] < DUR]

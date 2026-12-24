"""Седьмой кусок «Подписи»: лупа и подпись → три участка вычеркнуты → бочки под ними → стол шефа → очки → кресло в лупе."""
import baza
import t09

A = t09.T0
SHOTS, DUR, top = t09.SHOTS, t09.DUR, t09.top
TITLES = [(q, min(e, DUR)) for q, e in baza.TITLES if A - 0.05 < q[0][1] < DUR]

"""Восьмой кусок «Подписи»: кресло в темноту → голый клуб → очередь ключей → ночная дорога → деньги → сумка → «втянул!»."""
import baza
import t10

A = t10.T0
SHOTS, DUR, top = t10.SHOTS, t10.DUR, t10.top
TITLES = [(q, min(e, DUR)) for q, e in baza.TITLES if A - 0.05 < q[0][1] < DUR]

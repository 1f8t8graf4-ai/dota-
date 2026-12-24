"""Четвёртый кусок «Подписи»: клуб → Миша Вуду → новый клуб в Москве → 600 000 $ пополам → «УВОЛЕН» на пропуск Вадима."""
import baza
import t06

A = t06.T0
SHOTS, DUR, top = t06.SHOTS, t06.DUR, t06.top
TITLES = [(q, min(e, DUR)) for q, e in baza.TITLES if A - 0.05 < q[0][1] < DUR]

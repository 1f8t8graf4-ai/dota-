"""Шестой кусок «Подписи»: Лёша на рисунке → капельница → тени → пакет под папкой → окно башни."""
import baza
import t08

A = t08.T0
SHOTS, DUR, top = t08.SHOTS, t08.DUR, t08.top
TITLES = [(q, min(e, DUR)) for q, e in baza.TITLES if A - 0.05 < q[0][1] < DUR]

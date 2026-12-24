"""Второй кусок «Подписи»: торт «29» → башня и полмиллиона → шеф просит последний кредит → посёлок → кресло твоё."""
import baza
import t04m as t04

A = t04.T0  # начало куска в секундах ролика
SHOTS = t04.SHOTS
DUR = t04.DUR
TITLES = [(q, min(e, DUR)) for q, e in baza.TITLES if A - 0.05 < q[0][1] < DUR]


def top(c, t):
    t04.top(c, t)


if __name__ == "__main__":
    for f, a, tr in SHOTS:
        print(f"{a:6.2f}  {f.__module__}.{f.__name__}  {tr}")
    print("с %.2f по %.2f" % (A, DUR), TITLES[0], TITLES[-1])

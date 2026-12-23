"""Первые секунды «Подписи» заново: подпись и печать → три участка → секунды, недели, кредитный отдел."""
from osnova import CUT_END
import baza
import t01, t02, t03


def tail(q, a, tr):
    """Сцены модуля q; первая входит переходом tr."""
    return [(f, max(t, a), tr if i == 0 else e) for i, (f, t, e) in enumerate(q.SHOTS)]


SHOTS = t01.SHOTS + tail(t02, t02.F0, None) + tail(t03, t03.T4, ("рывок", 0, 30, 0.10))
DUR = CUT_END
TITLES = [(q, min(e, DUR)) for q, e in baza.TITLES if q[0][1] < t03.BIG]


def top(c, t):
    t02.top(c, t)
    t03.top(c, t)


if __name__ == "__main__":
    for f, a, tr in SHOTS:
        print(f"{a:6.2f}  {f.__module__}.{f.__name__}  {tr}")
    print("длина %.2f" % DUR, TITLES[-1])

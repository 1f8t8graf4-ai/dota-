"""Места черновика без людей и куклы — подложки под новых героев. WHERE=klub|parizh|shef"""
import os
import baza


def krupa(q):
    """Пылинка далеко за кадром вместо убранной вещи."""
    g = q.Geo(); g.box((0, 0, -500), (0.01, 0.01, 0.01), q.STL if hasattr(q, 'STL') else q.kab.MAHS); return g.done()

W_ = os.environ.get("WHERE", "klub")
if W_ == "klub":
    import t06 as q
    q.show_doll = lambda *a, **k: None
    SH_ = [(q.s2, q.T2, None)]
elif W_ == "parizh":
    import t05m as q
    q.lep = lambda *a, **k: None
    q.V5.folderm = lambda tx: krupa(q)
    q.plate5 = lambda: krupa(q)
    SH_ = [(q.s4, q.t05.T4, None)]
else:
    import t04m as q
    q.lep = lambda *a, **k: None
    q.spec8 = lambda: krupa(q)
    q.V5.folderm = lambda tx: krupa(q)
    q.plate7 = lambda: (krupa(q), krupa(q))
    SH_ = [(q.s3, q.T3, None)]
SHOTS, DUR, TITLES = SH_, 200.0, []


def top(c, t):
    pass

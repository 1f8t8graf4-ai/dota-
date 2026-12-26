"""43–61,5 с: Миша Вуду и Вадим плоским рисунком, остальное как в ../d7/kusok4.py."""
import t06p as q  # раньше сцен: меняет фото на пропуске
import kusok4 as k

SHOTS = [({k.t06.s2: q.s2, k.t06.s3: q.s3, k.t06.s5: q.s5}.get(f, f), a, e) for f, a, e in k.SHOTS]
DUR, top, TITLES = k.DUR, k.top, k.TITLES

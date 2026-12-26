"""«Что ж ты подмахнул не глядя?» — та же лупа на том же листе, что в p11."""
from p11 import *
import baza

T0, DUR = TZ, at("Неправда") - 0.05
SHOTS = [(sz, T0, ("рывок", 30, 0, 0.11))]
TITLES = [(q, min(e, DUR)) for q, e in baza.TITLES if T0 - 0.1 < q[0][1] < DUR - 0.1]

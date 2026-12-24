"""Кусок 18–30 с с новым шефом из lepka2.py — для сравнения, пока Андрей не принял новую форму.

bash pusk.sh лист kusok2bn 23.5,28.5 shef.jpg 0.6667 2
После «да» Андрея новый шеф ставится во все сцены (t04m, t05m, t09m) заменой импорта lepka → lepka2.
"""
import lepka2, t04m

for _k in ("lep", "headH", "hinge8", "spec8", "art7"):
    setattr(t04m, _k, getattr(lepka2, _k))
from kusok2b import *

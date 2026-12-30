"""Кожа рук без лака (30.12): узкий жёлтый блик по костяшкам читался глянцем. Краски те же, блик почти в тон кожи, ноготь тише."""
import numpy as np
import ruki14 as R

for w_ in R.KTO:
    if w_ not in R.Ob.MAT:
        continue
    n = R.Ob.MAT[w_]["kist"]
    a = R.KRASKA[n]
    a[5] = a[0] + (a[5] - a[0]) * 0.10  # блик
    a[6] = a[6] + (a[1] - a[6]) * 0.45  # ноготь

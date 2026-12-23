"""Проба одного пункта: python go.py лист t5 …; TP — какой файл."""
import importlib, os
import podpis
_m = importlib.import_module(os.environ.get("TP", "p5"))
SHOTS = [(a, b if i else 0.0, c if i else None) for i, (a, b, c) in enumerate(getattr(_m, "SHOTS" + os.environ.get("TP", "p5")[1:]))]
TITLES, DUR = podpis.TITLES, 70.0

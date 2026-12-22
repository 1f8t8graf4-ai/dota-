"""Титры большого ролика: берутся из ../podpis15m/run.py как есть."""
import importlib.util, os, sys

_d = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "podpis15m")
if _d not in sys.path:
    sys.path.append(_d)
_s = importlib.util.spec_from_file_location("run_m", os.path.join(_d, "run.py"))
_m = importlib.util.module_from_spec(_s)
_s.loader.exec_module(_m)
titles = _m.titles

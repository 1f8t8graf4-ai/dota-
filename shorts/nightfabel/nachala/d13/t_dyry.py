"""Проверка поз на дыры в пиджаке: python через bl.sh t_dyry.py файлы…"""
import sys, time
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from klub13 import *  # noqa

stage("0e1836", 0.5, 0.5)
kit.place = "vadim"
m = M("proba", c="808080")
ma = {k: m for k in ("kozha", "kist", "nogot", "tkan", "rub", "gal", "pug", "bryuki", "vnut", "nosok", "tufli", "podoshva")}
for f in sys.argv[sys.argv.index("--") + 1 :]:
    t = time.time()
    c = Chel(f, ma, where="vadim", golova=False)
    print(Path(f).name, "вершин", len(c.pid.data.vertices), "%.1f с" % (time.time() - t), flush=True)

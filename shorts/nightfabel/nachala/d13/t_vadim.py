"""Проба: Вадим по пояс в мягком свете. -- выход вид ширина лучи"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from golova13 import *

a = sys.argv[sys.argv.index("--") + 1 :]
stage("0b1222", 0.25)
s = kit.s
s.cycles.transparent_max_bounces = 24
L = lib()
lib2()
f = R13 / "vadim0.npz"
T_ = "dba686"
mats = {
    "kozha": kozha("sheya", T_), "kist": kozha("kist", T_), "nogot": M("nogot", c="e0b09a", rough=0.3, sss=0.1),
    "tkan": M("sukno", c="22365a", key="poly_wool_herringbone", rep=0.10, grain=0.7, r=(0.6, 0.85), bump=0.9, sheen=0.35, sheenr=0.4, spec=0.25),
    "rub": M("rubaha", c="dfe4ea", key="cotton_jersey", rep=0.08, grain=0.1, r=(0.6, 0.8), bump=0.3, sss=0.05),
    "gal": M("galstuk", c="7a1420", key="crepe_satin", rep=0.07, grain=0.4, r=(0.32, 0.5), bump=0.6, sheen=0.2),
    "pug": M("pug", c="101828", rough=0.25),
}
c = Chel(f, mats, golova=False)
kit.place = "actor"
golova13(R13 / "gv.npz", c.H)
flush()
area("Key", (-1.0, -0.6, 1.8), (0, 0.5, 1.2), "ffd0a0", 22, 0.7, 0.9)
area("Rim", (0.9, 1.4, 1.7), (0, 0.5, 1.2), "7aa8ff", 26, 0.3, 1.0, "rim")
area("Fill", (0.9, -1.2, 1.3), (0, 0.5, 1.1), "9ab0ff", 7, 0.8, 0.8)
if a[1] == "lico":
    camera((0.06, -0.62, 1.27), (0.02, 0.45, 1.235), 17)
elif a[1] == "bok":
    camera((0.75, -0.42, 1.27), (0.02, 0.45, 1.235), 17)
else:
    camera((0.10, -1.05, 1.28), (0.0, 0.45, 1.06), 34)
preview(a[0], int(a[2]), int(a[3]))
